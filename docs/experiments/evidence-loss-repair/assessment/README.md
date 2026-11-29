# 终局回放的独立证据复核

在正式实验工作树运行 `python scripts/evidence_loss/evaluate.py queue`，可在本地输出目录取得逐项盲评队列与已读材料。盲编号按案例、作品、主张文本及引文锚点计算。队列隐藏实验臂、顺序、重复号、K、原提示与候选路线字段。相同主张和锚点只独立审核一次。每个判断在各自真实回放中的映射都保留。

使用 [预冻结评价规则](../replay-rubric.json) 对技术主张和无卡理由分开判读。终局快照只含摘要，判定范围是相应首版摘要实际返回的文字。作者声称的成果、局部技术关联、准确的差异或范围、恰当的未证实判断及缺少支持的主张分别记录。构卡失败的草稿与纠正亦保留。只有成功构建且能在原 Reader 记录中重现字符和身份绑定的支持可以计入收益。

将 agent-reviewed 判读写入 `assessment/decisions*.json`，以盲编号为键，字段为 `grade`、`why`、`feature_ids`、`source_read_ids`。对于无依据、过强、错归属或边界违例，另填写明确的 `issue_tag`。程序允许单列 `no_evidence_overrestrictive`、`no_evidence_reasonable`、`no_evidence_uncertain`。确有待核实的技术判断仍用 `unknown`。

`python scripts/evidence_loss/evaluate.py report` 发布逐条审计、独立回放和 R0/R1 配对，再依预注册规则生成 [条件任务决定](gate.json)。公开数据包含模型著述、审阅结果、正式证据的版本、定位与哈希。原有第三方文本及精确请求留在本机归档。可用 `python scripts/evidence_loss/evaluate.py gate` 仅以远端提交的数据重算决定与配对。本评阅为 agent-reviewed，额外模型 API 调用为零。
