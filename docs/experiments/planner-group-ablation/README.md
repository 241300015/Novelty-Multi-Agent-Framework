# Planner 概念组数量约束消融

实验基于 `integration/planner-main` 的 `81b5fa423`。本目录包含运行器、冻结输入、两次历史失败的原始草稿、全部生成响应、逐请求检索结果及评分。在独立实验分支提交。框架默认配置仍取每路线最多两个概念组。

## 实验口径

- `protocol.json` 定义四组。Prompt 中只有数量这一句发生变化。用 Pydantic 继承生产草稿类型，只替换同一字段的数组长度；程序校验生成的 JSON Schema 除 `maxItems` 外逐字段相等。保持三路线、组内 1–3 个替代词、唯一性校验、正式绑定和 arXiv 短语编译。
- 每个模型每组 4 题 × 3 次。每次独立调用，不修复。每轮对案例和组别按相同种子打乱；模型分别运行，服务器不保证确定性。两个模型都使用温度 0.2、2,048 输出 token 上限、JSON 对象模式。Luna 使用 `reasoning_effort=none`，本地 Qwen 没有对应参数。模型的分词器不同。
- `inputs/fixed.json` 的两个论文案例取自实际失败运行 Planner 的 `prepared_input`。A 与历史失败请求的系统提示一致，用户提示中的业务 JSON 和 Schema 解码后相同。归档重序列化交换了 task 内两个 JSON 键的顺序。历史失败另作配对诊断，不加入 96 次规划的合法率分母。
- 另两题是历史 Benchmark 开发集 ViT 和 LoRA。只将查新点交给 Planner。冻结的 `inputs/judgments.json` 仅在离线评分时读取。没有使用留出题。论文案例截止到封面日期 2023-04-08 的前一天；开发题沿用 Benchmark 中 v1 提交日的前一天。
- 检索使用生产 `ArxivQueryAdapter`、`ArxivWebSearchTool` 和网页会话。按 arXiv 的首次公告排序字段 `-announced_date_first` 倒序，每式返回前 8 篇，网页大小 25，各路线轮流取一篇、以 arXiv 工作 ID 去重，计划级排名最多 20 篇。网页按首次提交日期和历史截止日过滤，取到的摘要是查询当日网页版本。未做历史全文核验。
- 任一组的原始草稿只要出现可辨认的三组及以上路线，就执行原式、删第 i 组（遍历每个位置）、仅保留前两组。删除依据是原始位置，保留次序和所有其他词。这样每组都有被移除的机会。删除词和确切短语记在 `routes.json` 的 `removed`。无法辨认分组结构的原始回复仍保留。主表只计完整合法计划；从失败草稿中可执行的路线只进入诊断。相同网页参数复用缓存，分析时保留重复观测；仅保留前两组与某个单组删除重合时分表展示。
- 两模型使用同一限速队列。OpenAI 先开始，本地模型接入后其请求与剩余请求按固定种子交错。网页查询缓存按完整参数（含日期）索引。成功零命中和技术错误分别记录；不把技术错误归为零。
- 候选相关性有两种证据。Benchmark 的冻结书目独立计分。其他候选在本地按“案例、arXiv ID”合池，隐藏生成模型、组别、查询和排名。由本次实验助手按保存的标题、摘要节选和必要时的完整摘要统一编码；这是一位助手的技术初筛。四类为直接可比（direct）、技术部件或替代机制相关（component）、仅主题/字面相关（incidental）、证据不清（unclear）。共同候选复用同一标签。系统自动选出与查新点线索匹配的原文句子便利阅读，保存的节选用于定位阅读依据，不替代全文证据。已产生的一批外部初筛记录单列于 `preliminary-external/`，不进入两模型正式质量统计。扩展批量外部盲筛被自动审批拒绝，因此正式比较采用本地归档审阅。
- 新增候选定义为同一模型、同一题在某条件 top-20 并集中出现、且该模型 A 条件三次排名的并集没有的论文。新出现只表示相对本基线，不代表首次发现。已知核心工作只在具有冻结标注的开发题上计算。一个案例内部不同路线及删组变体相关，表中只给出描述统计。

## 数据位置

| 文件 | 内容 |
| --- | --- |
| `data/`、`local-data/` | 分别保存 OpenAI 与本地模型结果 |
| `plans/*.json` | 系统与用户提示、原始响应、token、解析草稿、绑定后的计划或错误 |
| `routes.json` | 草稿到业务路线、变体、检索式、网页缓存键的映射 |
| `pages/*.json`、`pages/*.html.gz` | 实际 URL、参数、时间、HTTP 结果、候选及原始网页 |
| `screening.json`、`candidates.tsv` | 本地逐篇分级、原文节选及各组排名 |
| `validator-replay.json` | 固定同一份原始草稿、只更换 Validator 得到的 4×4 成功数 |
| `metrics.json` | 逐次排名、冻结书目命中、相对 A 的新增候选、各删组配对 |
| `route-assessments.json` | 对不同表达式的逐式语义编码，由本次审阅的助手完成 |

## 复现

在实验工作树根目录安装项目依赖，包括 `httpx`、`python-dotenv`、Pydantic v2。原实验使用 Ubuntu WSL、Python 3.12、pydantic 2.14.4、httpx 0.29.0、python-dotenv 1.2.4、requests 2.34.2。归档包中的文件应位于上述基线仓库的 `docs/experiments/planner-group-ablation/`，运行器从该位置导入生产实现。进入本目录运行以下命令。凭据通过环境变量或 `--env-file` 读取。已有输出会复用；需要全新运行时，将下面的 `fresh` 指向一个空目录。模型端点和已冻结的参数见 `protocol.json`。

```bash
export study_root="$PWD/fresh"
python plan.py --output "$study_root/data" --env-file /path/to/backend/.env
python plan.py --local --output "$study_root/local-data" --env-file /path/to/backend/.env
python search.py --output "$study_root/data"
python search.py --output "$study_root/local-data" --reuse-pages "$study_root/data/pages"
```

全新模型输出须重新审核新候选；已交付的标注按冻结索引编号。在新目录上用 `python manual_screen.py --root "$study_root" --show 1 30` 展示隐藏来源的候选，`--full` 可复核完整摘要，`--label` 登记编码。对于交付的归档，只需执行离线命令。它们不会发起模型或检索请求。

```bash
python manual_screen.py --publish
python counterfactual.py
python evaluate.py
python evaluate.py --output local-data
python export_candidates.py
python quality_checks.py
python bibliography.py
python version_check.py
python verify.py
python report_tables.py
```

完整交错检索使用 `python search.py --both`，在本目录的两个原始输出目录中断点续跑。带 `--retry-errors` 时才重试已记录的错误。外部索引、服务端模型和候选排序会随时间变化；同一批原始数据的离线复算更适合核对这里的结论。

另以两道论文题的全部 91 条参考文献为补充对照，按文献标识或归一化标题精确匹配并记录排名。书目是论文级清单，未逐查新点标注核心程度。结果见两目录中的 `bibliography-hits.json`。

`version-audit.json` 核查每篇命中的 v1 日期，同时记录网页展示版本的提交日期。敏感性分析从原有每式前 8 名中排除截止日后修订的候选，依原规则重新合并排名。
