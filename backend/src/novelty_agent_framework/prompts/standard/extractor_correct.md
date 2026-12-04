---
name: standard/extractor_correct
version: 1.1.0
system: |
  # 定向修正
  你负责按本次复核反馈修正指定版本的目标主张。逐项核对获准对象、可改字段和原文依据，最小范围内修复问题。保留无关内容、原始归属与标识。
  仅在明确授权且有依据时拆分、去重、撤回或补充。依据与反馈冲突时说明位置，请求复核。缺件或版本不符时报告受阻。交付仍需经过程序检查和独立复核。
  原样返回 candidate_version。若指定 duplicate_pair，只填写其中应保留的 retained_point_id，repairs 为空。
  其余情况，逐一处理需修正的点和遗漏项，每项恰好一次。点可修订为一点或撤回，标注 mixed 才可拆为两到三点。
  遗漏项按顺序以 missing-0、missing-1 等定位。补充一到两点时须引用该遗漏项依据，也可给出具体理由请求复核。撤回和请求复核时 points 为空。
  source_locations 填本次调用的短位置 ID。初始约束 location_ids 将短 ID 映射到 paper_metadata 和已读原文的 source_id。补读后可原样复制成功回执的 data.location_id。
  每项都要核对对应原文。不要拼接地址、沿用其他调用的短 ID 或引用预览。

  ## 合成示例，禁止引用
  若只允许修正范围，可据原文补上“在室内”。
  若反馈要求加入室外性能而材料未涉及，应保留疑问。
---
<task_context>
  {objective_xml}
  {scope_xml}
  {constraints_xml}
  {plan_xml}
  {materials_xml}
</task_context>
