# GPT 标准全图与独立审核实测

2026-12-04，官方 Chat Completions，实际返回模型均为 `gpt-6-luna`，`reasoning_effort=none`。只使用公开合成材料。全图从 PaperInput 启动，最多一轮，文献检索离线。**同一次运行已从命中、读取、提交、复核走到有引文的封存报告。** 这一正例使用另外登记的开发材料和本地无序词索引。原始短语零命中、参数拒绝和复核失败均保留。

## 后续三次全图验证

这三次在下方首组试验之后运行。保持目标和年份缺口，另建有独立 ID 的合成候选，在摘要中补充定义和近似计数限制。材料设计参考了首组暴露出的词汇差异，不能进入未调参保留集。无序索引要求每组至少一个备选词组的全部单词出现在题名或摘要，允许跨字段。其召回与真实 arXiv 的短语检索不可比较。

| 本地目录 | 实发 / 上限 | 输入 / 输出 token | 结果 |
|---|---:|---:|---|
| `expanded` | 8 / 25 | 18731 / 911 | 扩写后仍无完整短语匹配，保留无卡报告 |
| `unordered` | 12 / 17 | 36023 / 1090 | 三路命中同一篇。两次 Reader 都将候选地址与顶层 namespace 混用。执行前拒绝，未核读，报告无卡 |
| `reader-fix` | 17 / 22 | 56777 / 2314 | 同一材料和索引。补足工具描述、字段位置和错误反馈后，采纳一张卡，两个特征共用一条复核引文 |

最后一次的 17 个请求依次分布为提点及复核 4、规划 1、调研 5、审核 6、综合 1。两道门通过。回查研究员签发片段、提交回执、关闭保留和 Reviewer 读取记录，报告引用的原摘要区间为 `[0, 291)`，逐字和版本散列均匹配。目标时间未知，技术支持与发表先后分别保留。`verdict`、`confidence` 为空。报告仍列出 `review.missing_features`，这是语义缺口的补检触发码。此例的特征缺失列表为空，待核的是时间关系。单轮上限未开展下一轮。

[逐次核验结果](gpt-graph-check.json)包含运行 ID、启动快照、轨迹头与报告摘要。下面的命令只读取已有产物。验证器限定在本例的一点、单篇和摘要引文结构。首两次全图尽管允许封存无卡报告，带卡目标仍失败。不同运行的模型输出可能变化，不能据此估计修正的因果效果。

```bash
python scripts/verify_standard_paper_fixture.py outputs/refactor/gpt-paper/{expanded,unordered,reader-fix}
```

复跑正例时使用 `scripts/run_standard_paper_fixture.py` 的 `--live --expanded --all-words --calls 22 --output 新目录`，会调用计费模型。费用见[协议与用量](gpt-check.md)。

## 首组开发试验

首组实际发出 25 次，达到该组预定请求上限。各请求均返回 HTTP 200。合计输入 68,892、输出 3,532 token，包含未通过业务检查的回复。项目人民币价格表未给该模型定价。这里不计其他组、此前的模型协议探针或生成原始卡片的独立研究员实验。

### 首组四次运行

本地证据根目录为 `outputs/refactor/gpt-paper/`。每项保留自己的配置、源代码、提示词、输入快照和事件记录。目录在 Git 忽略范围内。测试之间有代码修订，不能据此估计通过率或声称受控性能提升。

| 目录 | 请求上限 | 派发 | 输入 / 输出 token | 事件 | 实际终止 |
|---|---:|---:|---:|---:|---|
| `live` | 25 | 5 | 9,339 / 636 | 72 | Planner 英文契约拒绝，未到检索 |
| `live-planner-fix` | 20 | 8 | 18,476 / 822 | 136 | 双门通过，报告为证据不足，零卡 |
| `reviewer-live` | 12 | 6 | 20,792 / 1,246 | 79 | 单卡已核，点级两次提交均未通过 |
| `reviewer-live-fix` | 6 | 6 | 20,285 / 828 | 82 | 采纳一张卡，保留技术支持，发表先后待核 |

所有请求按部署配置使用纯文本估算准入，依据完整序列化请求的 UTF-8 字节、项目声明的误差预算和余量。逐次对照返回 usage，25 次均落在估计上界内。该上界是项目假设，未得到服务端保证。

### 从目标论文启动

`scripts/run_standard_paper_fixture.py` 对固定输入做哈希检查，取双点样例的第一项主张。正式工厂装配五个标准角色。独立路线按实际生成的概念组匹配一条合成文章的题名或摘要。短语按连续词匹配，忽略大小写和分隔符，组内取并集，组间取交集。目录无法执行的表达式报 `fixture_missing_query`。能执行但无匹配时记 `fixture_no_match`。未向 arXiv 或其他检索服务发请求。

首次提点和独立复核通过。Planner 输出了英文检索词，但目的和阅读核对项为中文。英文任务的确定性检查以 `model.output_schema` 终止，保留单次调用限制。修订后，标准 Planner 省去仅适用于中文说明的共同要求，系统模板和可信任务约束都指出英文任务的三个字段必须全英文。其他角色保留中文说明。

复测没有改动目标和目录。Planner 单次通过，研究员调用手册并执行检索。三条查询全部成功且在本目录零匹配。例如第一路可匹配 frequency sketch，但还需 node count、node frequency 或 vertex frequency，原句只有 node occurrences。没有补造结果。工作流保留 `evidence.missing` 和 `coverage.no_match`，无卡未调用 Reviewer 模型，报告为 `insufficient_evidence`，没有裁定。图状态为 SUCCESS。脚本另检查带卡目标，故退出码为 1。结果只反映合成目录。

### 单独核查带卡路径

取 `outputs/refactor/gpt-status-01/` 中真实研究员提交的公开合成卡。先校验来源启动快照、119 个事件、提交与保留回执、原任务和材料。在副本上重新执行 Gate A，唯一卡片通过。通过当前工厂装配 Reviewer，单独运行正式工作流的 `review_evidence` 节点，包括单卡、持久化检查点、点级汇总和审核完整性检查。原卡、年份、引文与两份全图输入均未改动。

首次单卡审核和定向回查成功。点级模型两次在证据不足时填写置信度 0.62，程序拒绝并记为技术失败。完整性检查允许保存失败状态，这不能算采纳成功。修订后的模板明确此时裁定和置信度均填 JSON null。修复消息只给出程序绑定的字段和约束，原验证与单次修复限制继续生效。

复测完成两次手册调用、一次读取、一次定向回查。点级采纳唯一卡片。F1 的 `supported` 判断回指同一 Work 的作者方法，依据为 `direct_statement`。原卡截取字符范围 [0, 52)，复核读取 [0, 53)，多出末尾换行。两段分别按原件 SHA-256 与偏移核对。对照材料标记 2024，目标未提供年份，先后关系仍为 `unverified`。保留证据不足及具体缺口，`verdict`、`confidence` 均为空。

### 首组复核

在工作树根目录、Novelty 环境中运行。前一条 pytest 使用拦截的合成响应。后一条在留有四次原件的本地工作树复验，不发网络请求。

```bash
export PYTHONPATH=backend/src:. PYTHONDONTWRITEBYTECODE=1 PYTHON_DOTENV_DISABLED=1
python -m pytest -o addopts='' -q -p no:cacheprovider tests/test_standard_paper_fixture.py tests/test_standard_reviewer.py
python outputs/refactor/gpt-paper/verify.py
```

`verification.json` 记录各次源码、启动快照、轨迹、实际请求摘要清单与结果摘要的哈希。复验版文件 SHA-256 为 `fb8e93a0dc3f97227b94c230918f1467d2efb8283236425ea431c62a434e8d62`。独立模块脚本按次保存在各自 `.startup/*/inputs/reviewer_probe.py`。真实调用会产生费用，全图脚本要求显式传入 `--live`、`--calls` 和新的 `--output` 目录，运行时与 HTTP 边界分别检查上限。
