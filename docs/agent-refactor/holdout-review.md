# 配对研究登记、匿名评审和复算

适用于[本批方案](holdout-protocol.md)。运行和评审分开。登记、收尾与评分命令只读本地输入，不向模型、检索服务或评审者发送材料。首次登记和每次收尾都用新目录。保管员另存登记和索引摘要，并记录时间、批准范围和保管人。仅有本地散列不能证明评审者独立、未接触数据或登记发生时间。

## 运行前登记

从工作树根运行。先完成四份候选筛查与同源排除。每个候选目录均须保留出版版、来源、页表、选段、实际输入、同源清单、预标和准入记录。预标由保管员填写 `labels.json`，含 `strata` 和 `points`。每个点填机制、条件与定位，列出能由给定材料独立支持的组成特征和确切摘要区间。没有已知可支持项时保留该点，特征表填空。独立定位核查见 [verify_holdout_labels.py](verify_holdout_labels.py)。

`eligibility.json` 逐篇填写 `paper_id`、`pdf_sha256`、`input_sha256`、`decision`、`license`、`history`、`basis` 和 `reviewer`。只接受明确的 `include` 或 `exclude`。被排除论文的文件、同源规则和原因仍锁定，排程和评分中均剔除。不得把未决改填通过。当前执行器使用同一预算总账，生成登记时独占创建，禁止复制登记或另建账本续跑。

```bash
export PYTHONPATH=backend/src:.
BASE=outputs/refactor/holdout-study
REG="$BASE/registration.json"
python scripts/holdout_study.py freeze --output "$REG"
# REG_SHA 取自另行保存的上一条命令的输出
python scripts/holdout_study.py verify --registration "$REG" --registration-sha256 "$REG_SHA"
```

登记将完整执行源码、价格与模板、共同协议、每篇输入及标注、来源快照和两份条件配置绑定。两份条件文件只记录执行模式，实际角色和上限由同样锁定的运行程序给出。Study 中的协议摘要覆盖协议、资产与样本指针的规范化组合。登记主文件与独立索引均另按原始文件字节校验。程序核对 `schedule.json` 和 `study.json`。只按已登记顺序另行启动。收尾源码首版有留档，采集时列出后续差异，评分时另保存代码指纹。

### 修订已启动的研究

保留原登记、协议、输入、排程、总账和全部运行目录。先停止旧派发，用原登记对应的归档源码单独清点旧格。把改动原因、已接触的输出、授权范围、两组共同变更和统计解释写入修订说明。以下命令只生成一次新登记，不占用运行格。变量 `AMENDMENT` 指向工作树内的修订说明，`REG` 和 `REG_SHA` 仍指原登记及其独立存证。

```bash
NEW=outputs/refactor/holdout-study-v2/registration.json
python scripts/holdout_study.py freeze --output "$NEW" \
  --revises "$REG" --previous-sha256 "$REG_SHA" --amendment "$AMENDMENT"
```

修订只接受原目录和上面的新目录。原格必须构成已封存的连续前缀，总账不得有待结算或阻断记录。程序锁定旧启动、回执、检索摘要、逐次账目和修订时余额，核验原研究和样本，并另锁当前执行源码。原格的完整轨迹和实物仍由旧版收尾核验。新格按新登记摘要独立计量，所有支出与未知项继续占用同一个原总账。研究中的金额上限始终是共同限额，可用金额以总账余额为准。禁止在归档代码里继续派发旧格。

另存新摘要后，将后续命令的 `REG`、`REG_SHA` 和 `BASE` 切换到新登记。旧结果和新结果分别报告，列出重做的格子与先前接触。重做不能增加独立论文数，修订后的观察也不能恢复首次接触前的盲态。目录独占创建和散列校验不能替代外部存证、权限控制或对运行进程的协调。

## 保管员逐格清点

```bash
ARGS=(--registration "$REG" --registration-sha256 "$REG_SHA")
python scripts/holdout_study_close.py collect "${ARGS[@]}" --output "$BASE/check-1"
# 增量复核时附 --carry 上轮已填写的 mapping.json，并换新输出目录
```

`private.json` 和 `mapping.json` 均含组别，仅供保管员使用。前者列实际派发、费用、核查表、已封存的候选引文和比较、运行时间及检索记录。没有最终回执的已占格保持待核，不允许生成最终索引。未启动格单列，不能填零。没有实际工作流 ID 的入口失败使用 `launch:` 加完整派发标识。再次采集只沿用来源未变的映射。

在 `mapping.json` 每个实际启动项中完成以下工作。保留 `basis_sha256`。对照原始任务、报告、叙述、卡片、反证、部分评审及版本记录，不能只凭结构化候选决定采纳。

| 字段 | 保管员填写或核对 |
|---|---|
| `output_status` | 有报告时保留 `report`。无报告时只有经核实确无产出才填 `verified_empty`，否则保留 `unknown`。 |
| `tasks` | 每个启动的调研尝试都保留。核对状态，未完成填原因。缺失的用量保留未知，不能用零代替。 |
| `citations` | 每个 Q 的 `adopted` 填布尔值，`reason` 写采纳、拒绝或重复理由。跨特征使用同一句须分次保留。 |
| `other_citations` | 补录未被自动枚举的采纳位置，新增不重复的 Q 编号，填 `locator` 和 `reason`。 |
| `materials` | 核对每个 Q 的原句、定位、版本、作者和上下文。包括未采纳和反证。封存的非空字段不能改写。补录注明原件和依据。可供独立核验填 `availability="provided"`，需有 `source.external_id`、`source.abstract` 与定位。材料确不可得填 `unavailable`，并写 `note`。 |
| `comparisons` | 每个 C 关联零个或多个 R 并填 `reason`。支持和部分支持至少对应一个 R。重复关系可指向同一个 R，保留重复原因。 |
| `claims` | 枚举所有声称支持的关系，含正文隐含和无充分证据者。按机制、对象、操作与条件对齐。拆分合并点，逐条填写 R。 |
| `packet_text` | 校读自动生成的匿名 JSON，保留原判定、比较、原句和限制。删除可识别实现、执行顺序、文件路径和费用的信息。不能安全脱敏或不能合法展示时暂停交付。 |
| `inventory_note`、`drift_note`、`screened` | 记录完整性、遗漏、对齐与终态依据。实时组另写索引变化、同查询可比性、限流及缺失。无相同请求则写无法比较。审毕将 `screened` 置为真。 |

一条 R 的示例只说明数据格式。

```json
{
  "R1": {
    "point": "P1",
    "feature": "__extra__",
    "text": "可供匿名核查的具体支持声称及条件",
    "basis": "私有报告位置及对齐理由",
    "quotations": ["Q1"]
  }
}
```

无引文仍保留关系，`quotations` 为空数组。参考点明确但无对应预标特征时只将 `feature` 填作 `__extra__`。连参考点也无法对齐时两项都填该值。额外关系参与精确率。保管员的特征建议留在私有索引，评审者独立核查是否命中标注。

## 锁定并分发匿名材料

```bash
LOCKED="$BASE/locked"
python scripts/holdout_study_close.py lock "${ARGS[@]}" \
  --mapping "$BASE/check-1/mapping.json" --output "$LOCKED"
```

锁定前会重新核对档案和全部映射。保管员将输出的 `LOCK_SHA` 另存。锁含独立索引、分母、试验模板、匿名包及空表的摘要。若启动失败造成档案缺失，或采纳和卡片清单存在无法满足的约束，单列 `index_gaps` 并保存部分索引，不能用于正式放行。另有真实失败、未评和未启动清单。

只向获准的评审者提供其各自目录中的 `packets.json` 和 `blank.json`、共同评分说明及可合法核对的去标识原件。AI 的两个目录为 `ai/a`、`ai/b`，人工的两个目录为 `human/a`、`human/b`。未开展人评时保留两套原始空表。程序仅检查部分明显标识，不能保证匿名。保管员还须逐项检查原句、地址、元数据和文风暴露，并记录无法消除的风险。禁止交叉阅票、混用身份或给评审者看私有映射、账本、解盲结果和另一方票据。

## 评审与裁决

每位评审复制本人的空表，在独立文件中提交。保留 `panel`、`reviewer`、每份 `blind_id` 和角色。按证据来源、版本和时序核对每次判断。原件缺失写明限制。不能确认的支持不予认可，不把缺证升级为业务否定。

1. 对每个点的每个 R 在 `approved` 填真或假。分别复核归属、必要条件、反证、时间、未知处理与结论一致性。
2. 在 `matches` 独立填每个 R 的命中项，如 `{"point":"P1","feature":"F1"}`。认可关系但未命中任何预标特征，或不认可该关系，均填字符串 `"none"`。每个原子关系至多命中一项，必要时在锁定前拆分。
3. 每点 `flags` 选适用问题代码。无问题填空数组。可选 `unsupported_positive`、`unsupported_negative`、`missed_gap`、`attribution`、`conditions`、`counterevidence`、`chronology`、`unknown_handling`、`verdict_mismatch`。
4. `source_refs` 填非空依据位置。用 `rationale` 逐项解释判断、特征匹配及不确定性。保留首票，不能以裁决替换。

保管员另复制 `checks-blank.json`。对每次采纳在 `exact`、`version`、`locator`、`chain` 分别填真、假或未知的 `null`，有判断须填 `basis`。据实登记 T01–T08 与依据摘要、硬违规次数、协议配对、非法重放、恢复、拒绝、修复与熔断。硬违规键为 `unauthorized`、`wrong_point`、`over_budget`、`false_success`。比率填 `hits` 和 `total`。未知保留空缺，零需有核查依据。

```bash
SCORE=(--lock "$LOCKED/lock.json" --lock-sha256 "$LOCK_SHA" --checks "$BASE/checks.json")
python scripts/holdout_study_close.py score "${SCORE[@]}" --panel ai \
  --ballots "$BASE/ai-a.json" "$BASE/ai-b.json" --output "$BASE/ai-first"
# 有分歧时另填 ai-first/disputes-blank.json，保留全部原票再计算
python scripts/holdout_study_close.py score "${SCORE[@]}" --panel ai \
  --ballots "$BASE/ai-a.json" "$BASE/ai-b.json" "$BASE/ai-judge.json" --output "$BASE/ai-final"
# 待人评期间可单独核算执行指标，不提供空白票文件
python scripts/holdout_study_close.py score "${SCORE[@]}" --panel human --output "$BASE/human-pending"
```

裁决者回查原件，解释每项分歧。不能修改双方一致的判断、问题标记或特征匹配。若发现共同错误，保留原结果并另行记录更正依据。主助手参与实现和保管，知晓组别，其裁决属于 AI。人评另行独立组织。

## 如何解读

`assessment.json` 按阶段单列协议、费用、每篇差值及按论文配对重采样的 95% 区间。主质量只纳入有真实报告且已完成两票及所需裁决者。精确率按预登记对齐点统计，覆盖依据独立确认的特征匹配。分母为零记不适用。两组有效点集合不同则该篇该指标不可配对，另列每份全部关系的比率。完成率保留实际启动的失败。仅在 `coverage_including_verified_empty` 敏感性分析中，已核实空产出的非空目标记零。未启动、未知产出和未决评审继续缺失。

报价和余额以共享账本的精确金额为准。评分表按报告向上取整到微美元，另存精确金额、未决与预留。模型实发和检索请求分别计数。无法核实的任务分摊、计量与恢复记录保持未知。采集后如变更评分程序，核对保存的执行版本、收尾差异和评分源码摘要。AI 评审单独报告，本批不能据此切换默认模式。
