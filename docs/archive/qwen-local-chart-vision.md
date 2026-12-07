# 本地 Qwen 读论文图表的模型选择

2026-11-22，本地服务 `/v1/models` 返回 `qwen2.5-7b-instruct` 和 `max_model_len=65536`，`/version` 返回 `0.8.5.post1`。项目配置同样声明 65,536，视觉能力标记为关闭。部署手册记录的硬件是单张 RTX 3090 24 GiB，手册中的 32,768 是较早的部署值。[模型配置](../backend/src/novelty_agent_framework/config/models.example.json) · [部署手册](./Novelty_本地LLM使用手册.md)

对“偶尔读论文图表”这个用途，建议先试 **Qwen3.5-4B BF16**，在这张卡上为长请求留出显存。希望维持约 7B 的规模时，可试 **Qwen3-VL-8B-Instruct 的 4 位权重量化版**。更看重复杂图表推理时，可评估 **Qwen3.5-9B 的 4 位版**。以下显存数字是配置推算，候选模型尚未在本机实测。

| 模型 | 上下文依据 | 论文图表能力与选择依据 |
| --- | --- | --- |
| Qwen3-VL-8B-Instruct | 原生 262,144，覆盖 65,536 | 官方测试 ChartQA 89.6，CharXiv 图表描述 83.0、推理 46.4，适合先验证图例、读数及系列对比。[模型卡](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) · [技术报告表 4](https://arxiv.org/pdf/2511.21631#page=18) |
| Qwen3.5-9B | 原生 262,144，自带视觉编码器 | 官方 CharXiv 推理得分 73.0。涉及多幅子图与推理时值得优先试。该分数来自官方评测，具体量化版本需用目标论文验证。[模型卡与评测](https://huggingface.co/Qwen/Qwen3.5-9B#vision-language) |
| Qwen3.5-4B | 原生 262,144，自带视觉编码器 | 同一份官方评测中 CharXiv 推理得分 70.8。权重较小，适合在单卡上保留显存给视觉推理及长上下文。[模型卡](https://huggingface.co/Qwen/Qwen3.5-4B) · [同表对比](https://huggingface.co/Qwen/Qwen3.5-9B#vision-language) |
| Qwen2.5-VL-7B-Instruct | 已发布配置填 128,000，第三阶段预训练序列长 32,768 | 支持图表。模型卡的长文本段落仍按 32,768 介绍，并给出 4 倍 YaRN 外推示例，提示会显著影响时空定位。如果要求有明确原生 64K 图文窗口的依据，应优先选择上面三款。[实际配置](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct/raw/main/config.json) · [训练报告表 2](https://arxiv.org/html/2502.13923v1#S2.T2) · [官方长文本说明](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct#processing-long-texts) |

## 单卡运行 65,536 token

沿用 vLLM 接口时，需要单独准备支持新模型的推理环境。Qwen3-VL 官方要求 vLLM 至少 0.11.0，Qwen3.5 有单独的部署说明。对照之下，当前服务所属的 vLLM 0.8.5 系列已经列出 Qwen2.5-VL 架构。[Qwen3-VL 部署说明](https://github.com/QwenLM/Qwen3-VL#deployment) · [Qwen3.5 部署说明](https://huggingface.co/Qwen/Qwen3.5-4B#vllm) · [vLLM 0.8.5 支持清单](https://docs.vllm.ai/en/v0.8.5/models/supported_models.html)

- **8B** 的 BF16 权重约 16.33 GiB。一条 65,536 token 序列的 BF16 KV 缓存约 9 GiB，由 36 层、8 个 KV 头、128 维，以及 K、V 两份 16 位张量推算。两项合计已超过 24 GiB。沿用 vLLM 可评估第三方发布的 7.55 GB AWQ 4 位权重，vLLM 将 Ampere 列为支持 AWQ 的架构。使用 llama.cpp 时也有 Qwen 官方 GGUF 版本和对应的视觉投影文件。[权重索引](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/raw/main/model.safetensors.index.json) · [架构配置](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/raw/main/config.json) · [AWQ 发布者](https://huggingface.co/cyankiwi/Qwen3-VL-8B-Instruct-AWQ-4bit) · [vLLM 硬件支持](https://docs.vllm.ai/en/latest/features/quantization/#supported-hardware) · [官方 GGUF](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF)
- **Qwen3.5 4B 和 9B** 的官方权重分别约 8.68 和 17.98 GiB。两者采用混合注意力，8 个全注意力层在单序列 65,536 token 下的 BF16 KV 都约为 2 GiB。此外需为线性注意力状态、视觉编码与推理工作区留出显存。4B 可先试官方 BF16，9B 可试 Intel 发布并给出 vLLM 用法的 INT4 版本。[4B 架构](https://huggingface.co/Qwen/Qwen3.5-4B/raw/main/config.json) · [4B 权重](https://huggingface.co/Qwen/Qwen3.5-4B/raw/main/model.safetensors.index.json) · [9B 架构](https://huggingface.co/Qwen/Qwen3.5-9B#model-overview) · [9B 权重](https://huggingface.co/Qwen/Qwen3.5-9B/raw/main/model.safetensors.index.json) · [Intel 的 INT4 版本](https://huggingface.co/Intel/Qwen3.5-9B-int4-AutoRound)

在 vLLM 中，`--max-model-len 65536` 对应每个请求的总预算。图片也占用 token，因此在同一个请求里，系统提示、正文、图像 token 与预留输出都要计入。若要求保留原先接近满窗的纯文本容量，可把图表单独送入视觉模型，再把包含图号、数值及单位的简短结果交给正文分析。验收时可选一张多曲线论文图，让模型在接近现有长度的正文中指出指定图例在某个横坐标上的读数，同时核对数值、单位和序列名称。[vLLM 上下文参数](https://docs.vllm.ai/en/latest/configuration/engine_args/#--max-model-len) · [Qwen 多模态输入示例与视觉 token](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct#quickstart)
## 让阅读流程看到图表

MinerU 解析器已为论文插图保留图片路径、页码、图注和边界框。导出的正文通常只有图注或脚注，模型客户端已经能发送 `image_url`，现有整页 OCR 提示则要求转写文字。可以在阅读器需要核对图表时，按图号取出图像，连同图注和具体问题一起发送。保留页码和图号，后续 Reviewer 就能回查该读数。首轮可从一张真实论文图开始，验收模型能否读对指定曲线的名称、轴单位和数值，允许按刻度近似。[MinerU 图像提取](../backend/src/novelty_agent_framework/processing/mineru_parser.py) · [图像消息客户端](../backend/env/model_client.py) · [OCR 提示](../backend/src/novelty_agent_framework/processing/textify.py)
