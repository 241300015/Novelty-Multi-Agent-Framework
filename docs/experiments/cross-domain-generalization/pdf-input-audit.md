# 跨领域实验 PDF 输入审计

样本读取自 WSL 本地正式基线 `625100e9824de16f8d30e14767e8a62fe84196b4` 的 `examples/paper-samples/`。逐文件核对 Git blob，计算 SHA-256，并以独立的临时路径 `input/paper.pdf` 调用正式 `DefaultPaperProcessor` 的处理及转换接口。

覆盖 17 份 PDF、17 个不同哈希、401 页。13 份以英文为主，4 份以中文为主。所有输入均可打开、无密码、无需 PyMuPDF 自动修复，正式文本层回退链路均通过，页数与原始 PDF 一致。

| 样例 | 文件 | 语言 | 页数 | 字节 | P2 新增 |
| --- | --- | --- | ---: | ---: | ---: |
| S01 | `01-Land-Use.pdf` | en | 53 | 4455918 | 0 |
| S02 | `02-Activity-Recognition.pdf` | en | 10 | 1069787 | 0 |
| S03 | `03-Intrusion-Detection.pdf` | en | 6 | 522687 | 0 |
| S04 | `04-LightGCN.pdf` | en | 10 | 1294898 | 0 |
| S05 | `05-N-BEATS.pdf` | en | 31 | 1099359 | 0 |
| S06 | `06-MobileNetV2.pdf` | en | 14 | 1539146 | 2 |
| S07 | `07-Attention-UNet.pdf` | en | 10 | 3653582 | 0 |
| S08 | `08-Fake-News-Detection.pdf` | en | 6 | 313844 | 0 |
| S09 | `12-DDP-GCN.pdf` | en | 24 | 6774174 | 0 |
| S10 | `13-Keyword-Spotting.pdf` | en | 5 | 1047721 | 0 |
| S11 | `14-TabNet.pdf` | en | 13 | 1558089 | 0 |
| S12 | `15-Music-Transformer.pdf` | en | 14 | 1008910 | 0 |
| S13 | `2024.emnlp-main.456.pdf` | en | 22 | 712396 | 2 |
| S14 | `jsjyyyj.2022.02.0052.v2.pdf` | zh-CN | 7 | 1444326 | 0 |
| S15 | `sichuan-basin-cropland-remote-sensing.pdf` | zh-CN | 12 | 2712006 | 2 |
| S16 | `MF2033k6lC.pdf` | zh-CN | 90 | 2046268 | 2 |
| S17 | `MG19333vrw.pdf` | zh-CN | 74 | 2023977 | 2 |

源目录 README 说明 09–11 未随该批样本提供，原有 A 的同内容副本已经合并为当前一份 `MF2033k6lC.pdf`。原有 B 的历史 PaperInput JSON 仅用于辅助核对。当前样本文件之间未出现重复内容。P1 与 P3 各运行 17 次，P2 五份样本各新增两次。

## 正式原始 PDF 入口

`NoveltyWorkflowService.create_file_run` 将原始字节放入独立运行的 `input/paper.pdf`，随后 `execute_file` 用任务 ID 调用 `DefaultPaperProcessor.process`，再转为 `PaperInput` 送入正式工作流和 Extractor Harness。正式实验每次从源 PDF 独立执行这些步骤。题名、主题、可能的文献标识和日期由评价端保管，程序抽取的正文和题名来自源 PDF。

默认 `mineru` 解析由项目 `scripts/mineru_worker.py` 调用独立 MinerU 环境。WSL 上实测版本为 MinerU 3.4.5、PyMuPDF 1.28.2、Torch 2.13.0+cu130，MinerU 用 NVIDIA GeForce RTX 4060 Laptop GPU（8,188 MiB），加载已缓存的 PDF-Extract-Kit-1.0 模型快照 `ed6b654c018d742e65a17671e379c5e6ecc87ec9`。在现有 WSL 环境通过 `mineru_python` 显式指向 `$HOME/miniconda3/envs/mineru/bin/python`。

MinerU 使用 `pipeline/auto/ch/medium` 和本地缓存，预检设置 `MINERU_MODEL_SOURCE=local HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`。MinerU CLI 在临时回环端口启动辅助进程，无需外部 OCR 服务。S04 的默认 worker 探针成功处理 10/10 页，从启动回环服务到完成约 27.4 秒。

正式适配器进一步在 S15 和 S16 上完成 `process → to_paper_input`，两次分别处理 12/12、90/90 页，耗时 30.061、57.369 秒。整张显卡采样峰值分别为 2,581、5,274 MiB，因此完整实验可以共享一把只覆盖 PDF 解析的锁。S15 的参考文献分节仍有识别警告，S16 输出 91 条参考文献。采样结果保存在 `mineru-default-probe-evidence.json`。

PyMuPDF 回退时，N-BEATS 的启发式标题落在会议页眉、Fake News Detection 落在作者机构行、四川遥感案例落在卷期行，个别文本连行恢复也会截短题名。上述属于回退诊断。正式结果应以每次实际解析来源及警告评估。

## 复现

在同一 WSL worktree 中使用项目 Python 环境执行以下命令。脚本校验 HEAD 跟踪的样本集合，并对源 PDF 的字节重新计算证据。

```bash
PYTHONPATH=.:backend/src python /path/to/audit_pdf_inputs.py --repository "$PWD" --commit HEAD --output /path/to/sample-manifest.json
```

已有测试 `test_real_pdf_processing_enters_current_task_api`、`test_pdf_service_constructs_workflow_before_processing`、`tests/test_mineru_parser.py` 和 `tests/test_processing_ocr.py` 合计通过 16 项。

复现实验使用 `sample-manifest.json` 中的文件路径和哈希。评价端可通过 `evaluator-target-identities.json` 查阅 PDF 页首身份和日期依据。该文件将初次 arXiv 发布戳与后续版本戳、期刊期次、会议日期、提交日期、PDF 生成日期分开记录。
