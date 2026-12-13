# 点级 Reviewer 的证据判断与阅读笔记小实验

## 先查资料，再划分权限

阅读了李博杰《深入理解 AI Agent：设计原理与工程实践》中文仓库的以下部分。行号对应本次读取的 Git blob，链接跟随上游主分支。

- [第 2 章 1070–1100 行](https://github.com/bojieli/ai-agent-book/blob/main/book/chapter2.md#L1070-L1100)，blob `e049db8066159e9bbaa5e24242a2549c0b6f5406`。按后续问题提取信息，保留源对象定位、限定条件和分歧，在隔离上下文中处理长材料，按需追加原文。
- [第 10 章 57–72 行](https://github.com/bojieli/ai-agent-book/blob/main/book/chapter10.md#L57-L72)、[管理者模式](https://github.com/bojieli/ai-agent-book/blob/main/book/chapter10.md#L289-L365)与[验证预算](https://github.com/bojieli/ai-agent-book/blob/main/book/chapter10.md#L531-L541)，blob `7e76fa6e89c5cb3b91e1cd7df34fa59ee25588e1`。把局部检查、决定是否采信和最终验收分别授权，并把交接与查验计入成本。

下列参数和分组由本项目选择。原流程已经有单卡意见和点级裁定。过度约束来自两个位置，单卡比较只能整卡取舍，点级在写依据前就必须先选择结论类型。

## 生产改动

1. 单卡负责给出局部支持程度和特征比较。点级根据证据判断这些意见的权重。点级核对原文后可以单独搁置当前卡、Work 和特征的比较，其余比较继续保留。只有成功回读且还有其他比较时才提供该动作。未通过核对的比较不能直接被改写成新的事实。搁置记录保存在 summary_harness_state.withheld_features 和 decisions。
2. 正常菜单只决定何时起草。最终请求中的字段顺序是 verdict_reason、status、verdict、confidence、supplement_request。先写可供读者核查的依据和缺口，再给裁定。证据不足时 verdict 和 confidence 均为空。全卡丢弃、冲突未解时仍限制为证据不足。原始卡片、Evidence 引用和 Gate A 保留。
3. 这是生成约束，无法确保每个模型必然遵守键顺序或消除自相矛盾。既有报告及历史记录不改写。新提示版本为 7。

## 旧请求回放

使用前轮 A–G 真实汇总中存在 summary_result 的 23 份记录，排除中断和未完成的条目。旧格式有 18 份仅允许证据不足，5 份仅允许裁定。23 份的首字段都是 status。新 Luna 请求 schema 的首字段全部为 verdict_reason，在原有保留卡片集合下 23 份均可明确选择证据不足。4 份旧记录对证据不足提供了数值置信度，回放副本以 null 适配，原件未变。这是对输出契约的反事实测试，不是 23 次模型重跑。脚本为 scripts/replay_reviewer_reason_first.py，参数依次为上轮七组目录和冻结 Luna 输入目录。

## 隔离阅读实验

实验入口 scripts/reviewer_reading_pilot.py，参数依次为上轮 G 组目录、冻结的 novelty-points.json 和全新输出目录。默认只构建原文索引。显式 --live 运行，--resume-from 支持核对前次成功响应及输入后复用。配置 config/profiles/reviewer-reading-pilot.json。实验结果不进入正式报告。

固定 G 组四份材料共 176000 字符，按已有读取范围切为 225 段，每段最大 900 字符。程序维护论文、命名空间、Work、卡片、原始读取 ID、文件哈希、字符区间与片段哈希。已逐段从源文件重读校验。NP-1 关注时间依赖的明确否定，NP-4 关注未披露是否被当成已证实差异。

每份文献独立提取一次，按特征提供事实、限制及段号。四个点级条件共用相同的裁定提示和结构。raw 使用原文及单卡意见，notes 使用笔记及单卡意见，reread 先读笔记及单卡意见再允许自主选择最多六段回读，blind 使用同一笔记并隐藏单卡意见。raw 是专设的长输入对照，生产汇总本来就只接收单卡交接。比较时需同时统计提取、选择、回读和裁定成本。

第一篇 NP-1 D1 实际输入 20473 Token，输出 240 Token。64000 字符原文形成 3 条笔记，序列化含段号 453 字符，11 个引用指向 9 段。原文中用于图摘要分析的重构误差与图自编码器训练目标得到了区分。D1-S62 只能提供方法背景，不能证明整篇文献缺少循环网络。建议将局部未见与明确否定分开标注，并为未见事项记录搜索范围。

初次运行保留在 outputs/reading-pilot-14。D1 用量估算 ¥0.01928916，D2 在 TLS 握手中断，未收到用量，计费未知，保守预留 ¥0.0271701。未将未完成的组计入效果对比。
