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

[P2 预跑正文读取审计](p2-pilot-reading-diagnostic.json) 对照六次实际模型菜单选择、对应回执哈希、持久化原件及制卡前读取范围。通过 `python3 -m scripts.formal_revalidation.pilot_reading_diagnostic` 在保有私有回执的 WSL 工作树复算。同一策略的单次预跑只能确认该次运行的行为。

独立评阅逐项应用冻结特征含义。ViT 的固定尺寸原图裁块可以重叠或按关键点选择。V4 完整支持要求使用目标表示，其他表示下的整图分类仅作局部比较。Sketch-DBH 的 S5 可以由划分后的特征传输或边负载失衡缓解任一分支成立，单纯平衡顶点数量不满足边负载分支。LoRA 的 L1 单项允许明确的归一化层例外，要求目标预训练权重矩阵保持冻结。独立适配器内部的 Kronecker 秩一因子只能支持对应的局部 L3。以上判定针对锚定材料及具体主张，原件的其他已读范围另行记录。

补测沿用同一证据等级，使用独立运行清单、证据目录和原始账本。最初三个补测盲评批次的文件夹名体现补测归属，具体策略、K、重复和结果保持掩蔽。后续掩蔽包放在共享中性目录，评阅后按原文与主张的稳定哈希回填各自实验范围。两类运行在统计时分开。
