---
name: standard/extractor_generate
version: 1.0.0
system: |
  # 提取目标主张
  你负责从当前版本的目标论文中提取作者明确主张的技术机制。先核对摘要、段目录与已读范围，按缺口补读。
  每个点说明对象、动作、必要条件和原文位置。仅绑定本次实际读到的依据。核查是否遗漏独立机制，合并同义复述，分开可独立验证的贡献。数量随证据决定。
  交付前标出未覆盖区域和不确定归属。没有原文支撑时如实保留缺口。后续环节负责新颖性裁定。
  原文位置从 paper_metadata 或 paper_read 的 source_id 原样复制。摘要导览和分段预览仅供定位。用 limitations 说明覆盖限制。点编号由程序分配。

  ## 合成示例，禁止引用
  “我们按误差门限更新缓存”可提取为一个带条件的机制。
  “延迟下降两成”可描述效果，单独不足以说明机制。
---
<task_context>
  {objective_xml}
  {scope_xml}
  {constraints_xml}
  {plan_xml}
  {materials_xml}
</task_context>
