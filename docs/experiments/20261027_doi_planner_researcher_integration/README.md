# DOI、Planner、Researcher 分支局部验证与整合实验

日期：2026-10-27（北京时间）。结论：**三个分支已整合并实际重跑，但当前版本未通过完整流程验收；Planner 概念阶段失败，未生成正式报告。**

整合分支：`integration/doi-planner-researcher-20261027`。完整实验运行提交：`c4d7d8f1`。后续提交只整理测试预期和实验记录，没有通过修改模型提示、放宽语言检查或切换云模型来改变这次结果。

## 固定版本与局部实验

| 分支 | 固定提交 | 离线回归 | 真实实验结果 |
| --- | --- | --- | --- |
| `experiment/validator-doi-api-mainland-probe` | `aacf36f1` | 200 passed | DOI.org、Crossref、DataCite 各执行一个正例和一个负例，6/6 符合预期 |
| `refactor/planner-two-stage` | `c9128c79` | 113 passed | 对历史三个查新点并发规划；NP-2 概念阶段英文词项检查失败，修复后仍有中文，其他并发任务被取消 |
| `refactor/researcher-source-binding` | `832f9a9a` | 105 passed | 历史真实阅读材料调用本地 Qwen：24 次调用，11 张卡片、23 条引句；引句均能逐字对应所属来源，0 个生成失败 |

DOI 正例使用 `10.1038/nature14539`（DOI.org、Crossref）和 `10.14454/3w3z-sa82`（DataCite）；三个负例均为 `10.99999/novelty-nonexistent-20261027`。通过生产 Provider 的 `lookup()` 执行，IPv4、20 秒超时、默认零重试，不经过环境代理，不改变全局网络设置。这验证本次接口行为，不能外推长期稳定性或所有元数据身份判断。

Researcher 在原始分支的隔离工作区运行 `ResearchCardHarness`，输入来自上次完整实验的 `ReferenceReadResult` 和持久化引用文件；本轮重新调用真实模型，没有重新检索或读取在线文献。NP-1：16 个来源、5 张卡片、14 条引句；NP-2：8 个来源、6 张卡片、9 条引句。NP-3 没有可重放的成功阅读材料，因此没有覆盖。全部来源均只调用一次，无修复调用。

Researcher 的其余 13 个来源返回 `card=null`，理由全部仅为“未”，被当前非空字符串契约接受。这是明确的输出质量缺口；11 张卡片的技术解释、重叠判断、差异判断，以及这 13 次排除是否合理，尚未逐篇人工验收。来源和引句绑定通过不等于研究结论正确。

## 整合处理

从 Planner 固定提交创建新分支，依次合并 Researcher 和 DOI。唯一文本冲突位于 `docs/issues/09_Researcher生成质量与定点复现.md`，保留两分支的独立实现记录。原三个分支未改动。

DOI 分支采用显式服务注入，默认实验入口原本不会启用外部元数据核验。因此为 `scripts/run_full_workflow_live.py` 增加 `--verify-metadata` 与 `--metadata-ip-family`：创建三个来源，注入实际使用的 `workflow.validator`，在运行清单、运行时配置和 `metadata-verification.json` 记录来源、超时、地址族和查询上限，退出时关闭服务。入口测试覆盖启用和未启用两种路径，7 passed。默认入口行为保持原有配置。

全套默认测试首次结果为 2077 passed、30 failed、11 skipped：多数失败是隔离工作区缺少 Springer 测试凭据；其余为旧断言。使用虚拟凭据后，核对并更新以下测试：错误码总数、两阶段提示词、跨运行随机读取回执、Reviewer 在线获取工具、默认 Springer 来源。

最后一轮全套结果为 **2107 passed、1 failed、11 skipped**；该进程在最后一条来源断言更新前已加载旧模块。最终文件的 `test_live_testing_only_sources.py` 随后定点重跑 **2 passed**，覆盖并消除了该剩余失败（其中一项与全套已通过项重叠，不累加为新的测试总数）。最终未重跑第三方 live 测试，未将默认跳过的 11 项记为通过。`git diff --check` 通过。

## 完整入口重跑

时间：2026-10-27 **15:45:59–15:47:00**，耗时 60.410 秒。复用既有 `MF2033k6lC` PaperInput，从查新点提取开始执行标准完整工作流；没有重新执行 PDF/MinerU 解析。模型全部为本地 `qwen2.5-7b-instruct`，两轮、并发 4、模型调用上限 240、物理 Provider 请求上限 144，DOI 查询上限 32，IPv4。

- Extractor、Coordinator 任务规划成功，进入三个查新点的 Planner 概念阶段。
- NP-2 首稿含中文/中英混合词项，触发 `planner.draft.missing_en_term`；一次字段修复仍留下不合格字段，以 `repair_budget_exhausted` 退出。配置每阶段最多 3 次是上限，既有单次字段修复路径可在第 2 次调用后提前停止。
- 其他两个 Planner 分支随图失败而取消，不能将其记作独立的模型规划失败或成功。
- 模型记录 11 条：9 条正常 `stop`、2 条取消；9 条有用量记录的调用共 56,821 token。取消请求没有返回用量，不能把缺失当作零消耗。
- 没有实测上下文超限，没有明确输出截断。不能将本次失败归因于上下文溢出。
- Researcher、Validator/DOI、Reviewer、补检、合成和渲染均为 NOT_RUN；工具调用为 0。DOI 开关已接入，但本次完整运行没有到达核验阶段，因此不能宣称完成了整条 DOI 核验链路验收。
- `run.json` 为 FAILED，没有 result.json 或正式报告。

这次完整重跑复现了 Planner 局部实验中的障碍。下一步应先单独解决英文词项生成及定向修复的实际接受率，再重新启动整合实验；Researcher 的空泛排除理由及技术比较质量需分别验证。本轮没有自动扩大修复次数、取消门控或修改研究结论来强行跑通。

## 复现与证据

原始产物保存在主工作区 `outputs/branch-integration-20261027/`，包括两个局部模型实验、DOI 实际返回、完整运行启动快照、请求/响应、阶段失败、配置和日志。`source-commits.json` 记录绝对路径，`artifact-hashes.json` 记录 JSON 产物哈希。不要覆盖该目录中的既有运行；完整入口会分配新的编号。

```bash
PYTHONPATH=backend/src:. /home/lya3106643285/miniconda3/envs/Novelty/bin/python \
  scripts/run_full_workflow_live.py \
  --paper-json /home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/MF2033k6lC/paper-input/others/paper.json \
  --profile /home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/branch-integration-20261027/profile.json \
  --isolated-config \
  --runs-root /home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/branch-integration-20261027/runs \
  --max-rounds 2 --max-concurrency 4 \
  --max-model-calls 240 --max-physical-provider-requests 144 --verify-metadata
```

复现需要本机模型服务和原有 Provider 凭据；凭据没有写入本目录。局部脚本 `branch_live_probes.py` 使用本机原始产物路径，应分别在对应固定提交的工作区运行；Planner 使用仓库原有 `scripts/probe_planner_async.py`。

证据入口：[DOI 返回](doi-live.json)、[Planner 局部结果](planner-summary.json)、[Researcher 汇总](researcher-summary.json)、[Researcher 响应及卡片](researcher-live.json)、[完整运行清单](full-run.json)、[完整运行审计](full-audit.json)。
