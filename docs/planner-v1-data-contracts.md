# Planner 两阶段数据契约 v1

本契约适用于一次查新点、一个 ResearchTask、一种检索语言的三档规划。Harness 持有任务状态，选择并锁定规则版本，发起调用、校验、冻结、重试和交付。模型负责概念语义和策略决策。规则的业务含义见[第一版设计原则](planner-v1-principles.md)，逐项预期见[首版验收表](planner-v1-acceptance.md)。

| 环节 | Harness 提供 | 模型返回 | Harness 产物 |
| --- | --- | --- | --- |
| 概念阶段 | 查新点、任务语义、概念规则、候选目录输出 schema | ConceptDraftSet | FrozenCatalog |
| 策略阶段 | 同一查新点与任务语义、FrozenCatalog、组装规则、整组三档输出 schema | StrategyChoices | SearchPlanV1 |

下文给出同一个小车任务的六份完整业务 JSON。调用时，Planner Agent 还把本阶段的生成指令和结构化输出 schema 传给模型。规则示例中的版本号是样例值。字段均为必填，显式列出的可选字段除外。模型输出为闭合对象，每个层级只接受该类型列出的键。

## 1. Harness → 模型：概念阶段

Harness 核对任务与查新点的绑定，并按第 8 节用任务语言准备 claim 和 technical_features。概念阶段以这两项为词项来源。有额外查证范围时，另传可选的 scope 以便模型选取相关概念。语言、任务类型及默认的文献检索指令都不进入概念模型输入。策略阶段读取冻结目录及任务上下文。

rules.role 和 rules.necessity 是“枚举值 → 含义”的映射。Harness 用同一版本的键生成输出 schema 中的单选 enum，其值供模型理解。生成指令要求按当前任务提取可独立检索的概念，区分同义表述和独立入口，给每项判定角色及必要程度。


```json
{
  "novelty_point": {
    "claim": "出行辅助小车通过扬声器播放合成语音，为使用者提供出行提示。",
    "technical_features": []
  },
  "scope": "查找出行辅助小车的语音提示方案。可逐步放宽具体实现和小车的叫法。",
  "rules": {
    "version": "planner-v1.0",
    "role": {
      "object": "研究、处理或服务的对象",
      "problem": "要解决的问题或任务",
      "method": "采用的技术或手段",
      "execution": "明确的过程组织或执行方式",
      "component": "承担功能的部件或模块",
      "constraint": "依赖条件或限制"
    },
    "necessity": {"required":"每档的每条合法命中路径均须覆盖","optional":"可随档位放宽而移除命中要求"}
  }
}
```

## 2. 模型 → Harness：候选目录 ConceptDraftSet

concepts 是有序非空数组。每项只含以下四个字段。canonical_term 是非空白字符串；aliases 是非空白字符串的数组，允许 []；role 和 necessity 各选一个当前枚举值。至少一项须为 required。模型返回的顺序只供编号使用。

```json
{
  "concepts": [
    {"canonical_term":"出行辅助小车","aliases":["助行小车"],"role":"object","necessity":"required"},
    {"canonical_term":"语音合成","aliases":[],"role":"method","necessity":"optional"},
    {"canonical_term":"扬声器","aliases":[],"role":"component","necessity":"optional"}
  ]
}
```

## 3. Harness 产物：FrozenCatalog

整份候选通过后，Harness 按顺序分配 C1…Cn，并原样保留通过校验的语义字段。task_id、novelty_point_id、language 来自任务，ruleset_version 来自本次锁定的规则。目录的生命周期是一轮规划；并发调用或重跑各持有自己的目录，持久化时沿用所属运行及尝试的记录。概念 ID 仅在其所属目录内解析。

```json
{
  "task_id": "T1",
  "novelty_point_id": "NP1",
  "language": "zh",
  "ruleset_version": "planner-v1.0",
  "concepts": [
    {"id":"C1","canonical_term":"出行辅助小车","aliases":["助行小车"],"role":"object","necessity":"required"},
    {"id":"C2","canonical_term":"语音合成","aliases":[],"role":"method","necessity":"optional"},
    {"id":"C3","canonical_term":"扬声器","aliases":[],"role":"component","necessity":"optional"}
  ]
}
```

## 4. Harness → 模型：策略阶段

novelty_point 和 task 与第一阶段相同，catalog 是第 3 节的完整冻结产物。rules.levels 给出本次要交付的档位及其含义，operators 给出可用逻辑符。Harness 将同版本规则中的必选覆盖、直接替代的角色约束、复合分支配对和严格放宽要求作为本阶段生成指令，并将第 5 节对应的输出 schema 一并交给模型。模型可据原任务判断“任一入口”和“必须同时具备”的区别。

```json
{
  "novelty_point": {
    "claim": "出行辅助小车通过扬声器播放合成语音，为使用者提供出行提示。",
    "technical_features": []
  },
  "task": {
    "task_type": "literature_search",
    "language": "zh",
    "description": "查找出行辅助小车的语音提示方案。可逐步放宽具体实现和小车的叫法。"
  },
  "catalog": {
    "task_id": "T1",
    "novelty_point_id": "NP1",
    "language": "zh",
    "ruleset_version": "planner-v1.0",
    "concepts": [
      {"id":"C1","canonical_term":"出行辅助小车","aliases":["助行小车"],"role":"object","necessity":"required"},
      {"id":"C2","canonical_term":"语音合成","aliases":[],"role":"method","necessity":"optional"},
      {"id":"C3","canonical_term":"扬声器","aliases":[],"role":"component","necessity":"optional"}
    ]
  },
  "rules": {
    "version": "planner-v1.0",
    "levels": {"strict":"保留核心并加入最有区分度的限定","medium":"移除次要限定或启用冻结别名","broad":"保证核心覆盖并进一步扩大匹配"},
    "operators": ["AND","OR"]
  }
}
```

## 5. 模型 → Harness：策略骨架 StrategyChoices

strategies 中 strict、medium、broad 各一条，以 level 识别。每条只有 level 和 root。root 与任一子节点从以下两种形状中选一。

| 节点 | 必填字段 | 约束 |
| --- | --- | --- |
| 概念引用 | concept_id、use_aliases | ID 属于本目录。每处引用独立设置布尔开关。false 仅用规范词，true 同时使用该 ID 的全部冻结别名。 |
| 逻辑组 | op、children | op 取 AND 或 OR；children 至少两个节点，允许递归。单一条件直接使用叶节点。 |

模型一次返回完整三档。叶节点仅提交概念 ID 与开关。程序按 ID 绑定目录中的词项。分档理由若用于实验，保存在实验注释中。

```json
{
  "strategies": [
    {
      "level": "strict",
      "root": {
        "op": "AND",
        "children": [
          {"concept_id":"C1","use_aliases":false},
          {"concept_id":"C2","use_aliases":false},
          {"concept_id":"C3","use_aliases":false}
        ]
      }
    },
    {
      "level": "medium",
      "root": {
        "op": "AND",
        "children": [{"concept_id":"C1","use_aliases":false},{"concept_id":"C2","use_aliases":false}]
      }
    },
    {
      "level": "broad",
      "root": {
        "op": "AND",
        "children": [{"concept_id":"C1","use_aliases":true},{"concept_id":"C2","use_aliases":false}]
      }
    }
  ]
}
```

## 6. Harness → 下游：最终检索计划 SearchPlanV1

schema_version 标识交付数据的形状，catalog.ruleset_version 标识本次业务规则，两者可独立演进。catalog 内嵌完整冻结目录，包括任务绑定。Harness 按 strict、medium、broad 顺序交付，依此分配计划内的 S1、S2、S3。每档 expression 是数据库无关的词项树。叶为单字段对象 {"term":"词项字面值"}，逻辑组为 {"op":"AND 或 OR","children":[…]}。单词项可直接作根。数据库适配层读取这棵树，完成字段映射、转义与渲染。

Harness 逐处按 `concept_id` 查冻结目录，将 `use_aliases` 解析成具体的 `selected_aliases`，并保存绑定后的骨架。编译器用 OR 连接规范词和该处启用的全部别名，保留原有分组及分支配对。目录中别名为空时，两种开关值都只产生规范词。

```json
{
  "schema_version": "planner.search-plan.v1",
  "catalog": {
    "task_id": "T1",
    "novelty_point_id": "NP1",
    "language": "zh",
    "ruleset_version": "planner-v1.0",
    "concepts": [
      {"id":"C1","canonical_term":"出行辅助小车","aliases":["助行小车"],"role":"object","necessity":"required"},
      {"id":"C2","canonical_term":"语音合成","aliases":[],"role":"method","necessity":"optional"},
      {"id":"C3","canonical_term":"扬声器","aliases":[],"role":"component","necessity":"optional"}
    ]
  },
  "strategies": [
    {
      "strategy_id": "S1",
      "level": "strict",
      "expression": {"op":"AND","children":[{"term":"出行辅助小车"},{"term":"语音合成"},{"term":"扬声器"}]}
    },
    {
      "strategy_id": "S2",
      "level": "medium",
      "expression": {"op":"AND","children":[{"term":"出行辅助小车"},{"term":"语音合成"}]}
    },
    {
      "strategy_id": "S3",
      "level": "broad",
      "expression": {
        "op": "AND",
        "children": [{"op":"OR","children":[{"term":"出行辅助小车"},{"term":"助行小车"}]},{"term":"语音合成"}]
      }
    }
  ]
}
```

## 7. 验收与重试

1. 冻结前校验候选目录。可修正的输出错误返回第一阶段。输入的任务与查新点绑定无效或规则无法加载时，由 Harness 报告输入或配置错误。
2. 冻结后先校验三档、树形、引用和别名归属。以概念 ID 检查替代角色及 required 覆盖。覆盖集合在叶取自身 ID，AND 取并集，OR 取交集。复合分支角色检查按设计原则和 S04–S11 验收。
3. 展开到词项层后，以同一字面词项表示同一布尔条件；同一词项出现在不同概念中时也按此比较。对每对相邻档，较严档须蕴含较宽档，且存在只命中较宽档的组合。本例只有“小车规范词、语音合成”时可区分 strict 与 medium；只有“小车别名、语音合成”时可区分 medium 与 broad。
4. 可修正的错误只重试所属阶段。重试输入在原请求上增加可选的 repair 对象，包含 previous_output（上一轮候选，无法解析时为原始文本），以及 issues 数组；每条含 code、path、message，path 使用 JSON Pointer，整份输出用空串。英文任务的 previous_output 若含中文，原始值保存在审计记录，本次请求将违规文本替换为英文占位符，使用英文问题说明和原字段路径。模型仍按相同输出契约返回完整候选。第二阶段始终复用同一冻结目录。
5. Harness 仅在三档及两对梯度均通过后交付 SearchPlanV1。预算耗尽保留阶段、具体错误和已有目录；能证明目录不足以形成三档时记录该原因并结束。一次无效组装仅能证明该候选失败。

规则集字段 `broad_alias_reserve` 指定别名预留决策的概念数，默认 1，设为 0 可关闭这项纠错。仅当 medium 与 broad 经校验等价、目录至少有两个概念带有区别于规范词的别名、且 medium 对这些概念均已启用有效别名时，才考虑预留。选择范围还要求概念在 broad 中有引用。预留数以目录内有效概念数为上限，可选 ID 数不足时使用常规等价纠错。已严格放宽的相邻档直接通过。

模型收到任务、查新点、候选目录项和数量，只返回 `{"concept_ids":["C2"]}` 形式的决策。程序验证 ID 的归属、唯一性和精确数量，按选中 ID 将 medium 的所有对应引用设为关闭、broad 的设为开启。程序对修复后的三档重跑覆盖、角色、编译与两对梯度校验。ID 决策与重试共用 Planner 调用预算。

## 8. 英文输入先补全，再开始规划

一个 ResearchTask 对应一种目标语言。上游 NoveltyPoint 可保留双语字段，Harness 为两阶段生成单语投影。中文任务使用中文查新点、技术特征和说明，保留本领域通用缩写及专名。英文任务执行下列准备步骤。

1. 按业务字段准备英文快照，覆盖查新点、每项技术特征及实际提供的查证范围。已有英文优先复用。旧版初始任务中固定的中英文检索指令在翻译前移除。两种语言的特征无法逐项对齐时按原文特征补译，缺失的字段保留空值。
2. 翻译操作仅接收需要补译的字段和完成翻译所需的原文上下文。返回按来源字段或条目标识绑定的英文译文。Harness 检查字段覆盖、非空源项的译文、标识归属及是否残留汉字。失败只修正语言准备；通过后保留本次任务的英文快照和翻译来源，再允许概念生成。字符和覆盖检查不能证明翻译忠实。
3. 两阶段共用英文查新点和技术特征，额外查证范围可进入概念阶段的 scope。英文任务的概念与别名在冻结前检查汉字残留。英文缩写、数字、单位与 Unicode 技术符号允许保留。第二阶段只能从冻结目录选择词项。
4. 中文原文可进入翻译输入及来源审计。下游规划输入、冻结目录和正式英文词项树使用目标语言；zh、en 分别冻结、分别重试。恢复时验证任务、查新点和语言绑定。

## 9. 稳定的词项树与持久化

SearchPlanV1 是一次验收完成后交付的领域产物。权威数据为 schema_version、catalog 和有序 strategies；每档包含稳定的 strategy_id、level 和 expression。节点严格取 term 叶或 AND / OR 组之一。词项字面值、Unicode、子节点顺序、分组与策略 ID 均按交付值序列化。比较档位产生的逻辑简化只属于校验过程。实际查询串和报告文本是可重新生成的派生物。

同一次运行及规划尝试的正式产物以完整快照写入现有运行存储；成功发布后按原内容读取。失败候选保存在运行事件中，后续重规划产生独立尝试记录。读取按 schema_version 校验，规则版本用于追溯；当前规则、当前 Prompt 或数据库配置变化不触发重新生成。格式演进在统一读写入口处理，历史资料仅在能够无损表达时迁移，显式报告未知或无法无损迁移的格式。

验收采用“交付 → 保存 → 新进程读取 → 再序列化”，逐节点比较结构和值，并验证任务绑定、两处不同的别名展开和分支配对。相同产物可交给报告和多个 QueryAdapter；某一平台能力不足时，执行结果携带原因，原始快照保持一致。
