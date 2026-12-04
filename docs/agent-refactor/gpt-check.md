# GPT 部署、单任务与费用

2026-12-04（北京时间）。使用 `https://api.openai.com/v1/chat/completions`、`gpt-6-luna` 和 `reasoning_effort=none`。仅发公开合成文本。用户提供的配置只在本树载入。未将 17 篇候选论文送往 GPT。

## 协议

[基础实测](baseline.md)之后再次跑加强版。两跳依赖、普通 JSON、携带工具时禁用调用、严格结构、多调用、状态与追问共六组通过。12 次返回合计输入 2082、输出 226 token。原件为 `outputs/refactor/probes/gpt-protocol-final.json`，SHA-256 为 `7d095e25ad7c2735995c41bd2482845cd8ccb4b4ad596b64dcb5f0b24e6ae0ee`。

另跑 [历史探针](../../scripts/probe_agent_protocol.py) 的 `--history-probe both`。18:36 两组各 4 次返回 HTTP 200，响应模型和思考设置均符合上述范围。原件 `outputs/refactor/probes/gpt-history.json`，SHA-256 为 `3f703a629e14fac2e8b014a56cc4902f5ed33dbbcb49c7ed761ba60d27dba6a1`。

| 前两组已配对工具消息之后的改动 | 实发对照和后续验证 |
|---|---|
| 删除第一条工具结果的过期状态，在第二条附新状态 | 第一条从 95 缩至 44 字节。第三次读取使用新状态和随机值，最终核对值正确 |
| 使用正式整理投影缩短第一条检索预览，保留原调用组 | 第一条从 1523 缩至 377 字节。第三次读取依赖保留片段与新随机值，最终核对值正确 |

上述记录支持该公开 Chat 部署改写已发前缀。历史状态测试改动了工具正文，无法据此确认替换独立 user 状态。角色仍需显式选择整理。未证实服务端编辑、私有推理续接、模板版本、长上下文极限或自然语言摘要无遗漏。模型、模板、协议或选项变动后应复测。

## 工具组之后的独立 user 状态

12 月 4 日 23:02，另获准用 `--runtime-status` 运行三次合成请求。每次输出上限 128 token。三次均为 HTTP 200。第二次实发顺序为 `system → user → assistant → tool → tool → user`。两个调用的原生实参、ID 和返回值逐项匹配。最后一条标明 `origin=runtime`，明确无任务修改和授权。模型正确读回运行时标签及两个工具值。第三次接上助手回答和模拟用户追问，模型按来源分别返回了新旧随机值。

[正式配置](../../config/profiles/openai-gpt6-luna.json)据此允许显式选择 `append`。`replace` 尚无独立状态的实测记录，保持关闭。该探针检查短文本协议，不评价论文质量、长历史表现或缓存收益。原件为 `outputs/refactor/probes/gpt-runtime-status.json`，SHA-256 为 `755415af03320d3864d8de35514ec865c295f5e5d23b60b5f41a5eb72bf10f5f`。

实际输入为 211、349、432，输出为 47、27、21 token，缓存读写均为零。沿用本页估算口径，这三次合计 0.00014670 美元。单列在下文较早的 18 组清单之外，计入[项目合计](b-live.md)。

## 同输入的单任务对照

[摘要](gpt-task-check.json)保留启动、请求、产物及轨迹头摘要。使用[复核脚本](../../scripts/summarize_agent_fixture.py)匹配快照与已提交阶段，核对请求体、返回模型和完成状态，再从材料重算 Gate A。

```bash
python scripts/summarize_agent_fixture.py outputs/refactor/gpt-paired-{legacy,standard}
```

| 观测 | legacy | standard |
|---|---:|---:|
| 实发请求 / 检索路线 / 读取 | 5 / 3 / 2 | 6 / 3 / 1 |
| 引文 / Gate A 通过卡 | 1 / 1 | 1 / 1 |
| 输入 / 输出 token | 6033 / 207 | 22885 / 516 |
| 缓存读取 token / 输入占比 | 4113 / 68.18% | 20211 / 88.32% |
| 有缓存读取的请求 | 3/5 | 6/6 |
| 模型耗时合计，毫秒 | 9283 | 13057 |

这是各一次的开发对照，缓存可能已预热。标准组相邻实发请求的共同消息数依次为 2、4、6、8、10。它的缓存占比和总输入均更高。服务端实际共同前缀长度、首 token 延迟不可见。不能从该样例外推性能、精度或覆盖。整篇和失败记录见[全图检查](gpt-paper-check.md)。

## 用量口径

[分组用量](gpt-usage.json)覆盖下列明确列出的 18 组记录。共 136 次，其中 135 次有完整用量，输入 287142、输出 10954 token。缓存读 191239、写 81618。本次使用 Chat Completions，按[缓存计费说明](https://developers.openai.com/api/docs/guides/prompt-caching)的默认 30 分钟写入费率，已知部分估计为 **0.01902014 美元**。脚本另列的 0.02922239 美元仅演示改用 Responses API 的 12 小时写入价时会怎样，不计入本次费用。`gpt-task-01` 的一次请求因函数参数根结构被服务拒绝，用量缺失。随后保留对象根，在本地按地址组合校验。未纳入该清单的早期连通性检查没有推算费用。上述金额不能充当账户总额或正式实验预算。

在保存原件的工作树，可用下列命令离线复算。

脚本先验轨迹与派发标识，再比对响应中已有的计量字段及用量总和。早期轨迹没有单列缓存写入，有些也没有单列缓存读取。这类字段来自对应调用记录，复核时须与已提交的分组记录摘要对照。新轨迹将可得的缓存读写分列。探针只有单文件记录，不能独立核对服务账单。

```bash
python scripts/estimate_agent_smoke_cost.py \
  outputs/refactor/probes/{gpt,gpt-verified,gpt-protocol-final,gpt-history,gpt-arxiv}.json \
  outputs/refactor/gpt-{legacy-01,task-01,task-02,status-01,paired-legacy,paired-standard} \
  outputs/refactor/gpt-paper/{live,live-planner-fix,reviewer-live,reviewer-live-fix,expanded,unordered,reader-fix}
```

[估算脚本](../../scripts/estimate_agent_smoke_cost.py)按显式选择的探针与运行目录复算，排除归档副本和模拟传输，按客户端调用标识拒绝重复。采用 [OpenAI 模型页](https://developers.openai.com/api/docs/models/gpt-6-luna)与[价格页](https://developers.openai.com/api/docs/pricing)在检查日列示的短文本标准美元单价。每百万普通输入、缓存读取、输出分别按 0.10、0.01、0.50 计算。写入从普通输入中扣除，按全部为 30 分钟（0.125）或全部为 12 小时（0.25）列出两个情景。未计折扣、税费和汇率。没有用量的调用不能按免费处理。账户账单和项目人民币金额仍未知。
