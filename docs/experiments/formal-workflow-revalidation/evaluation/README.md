# 独立证据评阅

评价规则、目标技术特征及历史资料哈希见 [protocol.json](protocol.json)。规则在该实验首次新请求前冻结。历史判定仅在主张、作品、实际读取版本、原文范围及引文哈希相同的条件下复用。新主张由独立 Agent 复核，用于本次实验的证据审计。冻结候选抽样与最终采纳主张逐条核查是两个层次。

用以下命令生成评阅索引。

```bash
python3 -m scripts.formal_revalidation.evaluate
```

生成器从锁定的历史 Git 对象核验归档哈希，从新运行的本地原始产物读取记录。它将主张按稳定标识写入私有盲评队列。队列隐藏模型、策略、K、重复号、运行标识和已知前作标签。独立评阅结论以 `decisions*.json` 记录，标明等级、涉及的确切技术特征及理由。P1 公开账本仅记录主张哈希、作品标识、结论和引用定位，不纳入完整论文内容或模型请求正文。

- [metrics.json](metrics.json) 按物理运行标识统计完成状态、证据采纳、技术特征、主张误差及报告引用核对。未完成的独立质量评阅保留为空值。已复核且支持的作品下界单独记录。
- [claim-audit.jsonl](claim-audit.jsonl) 将独立判定还原到各物理运行，保留作品、版本、原文哈希、实际读取范围及证据坐标。
- [historical-events.jsonl](historical-events.jsonl) 保留 35 条历史未成卡事件和 7 条 Validator 身份误排除事件，并按案例、策略、请求 K 和重复号映射到新物理运行。DistDGL 的改写引文计入 35 条之内。每条事件的读取、构建、Validator 和 Reviewer 结果分别记录。仍未执行的配对保持待观察。
- [frozen-source-sample.json](frozen-source-sample.json) 按历史排名分层选择的原文核查样本，保留已有的原文支持标签及覆盖限制。
- [historical-identity-offline.json](historical-identity-offline.json) 复算七张历史身份误排除卡。当前正式 Validator 在七张卡上均确认了旧文献版本，日期和实际引用的 v1 一致。
- [distdgl-offline.json](distdgl-offline.json) 使用旧物理运行的原始回执验证当前生产路径。首次重复的历史卡按实际引用 v1 保留 2020 年，并通过与 v3 发现题录的身份核验。第二次重复用固定程序选择同一旧读录中的原文范围，通过当前构建及 Validator。此项诊断只验证程序行为，模型取舍及 Reviewer 采纳仍需真实复验。

DistDGL 诊断使用 WSL 本地历史原始产物和文献 store。安装项目依赖后即可运行。

```bash
PYTHONPATH=backend/src python -m scripts.formal_revalidation.historical_distdgl
```
