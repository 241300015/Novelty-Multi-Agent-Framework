"""Deterministic semantic audit, token/accuracy tradeoffs and a Chinese report."""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import shutil
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from scripts.token_format_benchmark.common import write_json,MODELS,sha
from scripts.reader_accuracy_benchmark.prepare import DEFAULT_OUT
from scripts.reader_accuracy_benchmark.score import grade,matches

MODELNAMES={'openai':'GPT-6 Luna','deepseek':'DS V4.1 Flash','qwen':'Qwen2.5-7B'}
REPNAMES={'markdown':'Markdown','tsv':'TSV','json_compact':'紧凑 JSON：表头＋行数组','json_records':'逐行字段名 JSON＊','html':'HTML','pdf_text':'本地 PDF 提取文本','latex':'LaTeX','linear':'线性文字公式','mathml':'MathML','formula_ast':'公式运算树 JSON＊','crop_low':'局部图 low','crop_high':'局部图 high','page_low':'整页图 low','page_high':'整页图 high','native_pdf':'原生 PDF','native_pdf_text':'原生 PDF：DS 文字解析','native_pdf_rich':'原生 PDF：DS 图文解析','caption_only':'仅图注和链接','oracle_graph':'人工结构标注（上界）','auto_transcript':'自动文字转录，无边','auto_graph':'自动节点／边 JSON','auto_graph_explicit_edges':'自动转录＋显式边＊','no_document':'无文档对照'}


def lines(path):return [json.loads(l) for l in path.read_text().splitlines()]


def table(head,rows):return '\n'.join(['| '+' | '.join(head)+' |','| '+' | '.join('---' for _ in head)+' |']+['| '+' | '.join(str(v) for v in row)+' |' for row in rows])


def csvwrite(path,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r in rows:w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in r.items()})


def extract_audit(out,manifest):
    audited=[]
    for case in manifest['cases'].values():
        if case['kind']!='image':continue
        extraction=json.loads((out/'extraction'/(case['id']+'.json')).read_text());g=extraction['graph']
        nodes={n['id']:n for n in g['nodes']}
        stage=lambda n:int(n['stage']) if n.get('stage') is not None else None
        numbered=[n for n in nodes.values() if stage(n) is not None]
        def find(term):return next(n for n in nodes.values() if term.lower() in n['text'].lower())
        one=next(n for n in numbered if stage(n)==1)
        classifier=re.search(r'Train (?:a |an )?(.+?) Model',one['text'],re.I)[1]
        corpus=find('HTML pages');count=float(re.search(r'(\d+(?:\.\d+)?)\s*B\s*HTML',corpus['text'])[1])
        seed=find('Seed');output=next(n for n in nodes.values() if n['text'].strip().lower().endswith('corpus'))
        annotation=find('Annotate')
        incoming=[stage(nodes[e['from']]) for e in g['edges'] if e['to']==annotation['id'] and e['style']=='solid' and stage(nodes[e['from']]) is not None]
        predicted={'I1':len(numbered),'I2':classifier,'I3':count,'I4':seed['text'],'I5':output['text'],'I6':sorted(stage(nodes[e['to']]) for e in g['edges'] if e['from']==corpus['id'] and e['style']=='dashed'),'I7':incoming[0] if len(incoming)==1 else None,'I8':stage(annotation),'I9':None}
        qgrade=grade(case,'auto_graph',json.dumps(predicted),semantic=True)
        def role(n):
            if stage(n) is not None:return 'stage'+str(stage(n))
            if n['id']==seed['id']:return 'seed'
            if n['id']==output['id']:return 'output'
            if n['id']==corpus['id']:return 'corpus'
            return 'unknown'
        edges={(role(nodes[e['from']]),role(nodes[e['to']]),e['style']) for e in g['edges']}
        oracle=json.loads((out/case['folder']/'oracle_graph.json').read_text())
        expected={(e['from'],e['to'],e['style']) for e in oracle['edges']}
        audited.append({'case_id':case['id'],'facts_correct':qgrade['source_correct'],'facts_total':qgrade['source_count'],'edges_correct':len(edges&expected),'edges_expected':len(expected),'extra_edges':sorted(edges-expected),'missing_edges':sorted(expected-edges),'stage_numbers_required_string_to_int':any(isinstance(n.get('stage'),str) for n in g['nodes']),'extra_root_keys':sorted(set(g)-{'nodes','edges','texts'}),'input_tokens':extraction['input_tokens'],'output_tokens':extraction['output_tokens']})
    return audited


def analyze(out,dest):
    dest.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((out/'manifest.json').read_text());main=lines(out/'results.jsonl');follow=lines(out/'followup/results.jsonl')
    assert len(main)==504 and len(follow)==54
    measured=[dict(r,experiment='main') for r in main if r['status']=='ok']+[dict(r,experiment='adaptive_followup') for r in follow if r['status']=='ok']
    assert len(measured)==492
    aggregates=defaultdict(list);graded=[];per_question=[];mistakes=[]
    baselines={(r['provider'],r['case_id'],r['repeat']):r['input_tokens'] for r in measured if r['representation']=='no_document'}
    for r in measured:
        case=manifest['cases'][r['case_id']];g=grade(case,r['representation'],r['answer_text'],semantic=True)
        core={'table':{'T1','T2','T3','T4','T5'},'formula':{f'F{i}' for i in range(1,7)},'image':{'I1','I2','I3','I4','I5','I8'}}[case['kind']]
        g['core_correct']=sum(i['source_answerable'] and i['evidence_supported_correct'] for i in g['items'] if i['question_id'] in core)
        g['core_count']=len(core);g['derived_correct']=g['source_correct']-g['core_correct'];g['derived_count']=g['source_count']-g['core_count']
        record={k:v for k,v in r.items() if k not in ['grade','usage']}
        record.update({k:v for k,v in g.items() if k!='items'},strict_source_correct=r['grade']['source_correct'],document_increment_tokens=r['input_tokens']-baselines[r['provider'],r['case_id'],r['repeat']])
        graded.append(record);aggregates[r['provider'],r['kind'],r['representation']].append(record)
        for item in g['items']:
            qrow={k:r[k] for k in ['provider','case_id','kind','variant','representation','repeat']};qrow.update(item)
            per_question.append(qrow)
            if item['source_answerable'] and not item['evidence_supported_correct'] and not item['known_absent_from_representation']:
                mistakes.append(qrow)
    summary=[];lookup={}
    for key,rs in aggregates.items():
        p,kind,rep=key
        sums={k:sum(r[k] for r in rs) for k in ['source_correct','source_count','core_correct','core_count','derived_correct','derived_count','missing_fact_correct','unsupported_assertions','known_absent_count','abstentions_on_absent','strict_source_correct']}
        s={'provider':p,'kind':kind,'representation':rep,'requests':len(rs),**sums,'accuracy':sums['source_correct']/sums['source_count'],'mean_input_tokens':statistics.mean(r['input_tokens'] for r in rs),'mean_output_tokens':statistics.mean(r['output_tokens'] for r in rs),'mean_document_increment_tokens':statistics.mean(r['document_increment_tokens'] for r in rs),'full_correct_requests':sum(r['source_correct']==r['source_count'] and r['missing_fact_correct']==1 for r in rs),'json_schema_valid_requests':sum(r['schema_ok'] for r in rs),'source_variant_correct':sum(r['source_correct'] for r in rs if r['variant']=='source'),'source_variant_total':sum(r['source_count'] for r in rs if r['variant']=='source'),'counterfactual_correct':sum(r['source_correct'] for r in rs if r['variant']=='counterfactual'),'counterfactual_total':sum(r['source_count'] for r in rs if r['variant']=='counterfactual')}
        summary.append(s);lookup[key]=s
    audit=extract_audit(out,manifest);write_json(dest/'extraction_audit.json',audit)
    extraction_input=sum(r['input_tokens'] for r in audit);extraction_output=sum(r['output_tokens'] for r in audit)
    stats={'main_requests':438,'adaptive_followup_requests':54,'extraction_requests':3,'preflight_requests':3,'actual_model_calls':498,'unsupported_matrix_entries':66,'main_and_followup_input_tokens':sum(r['input_tokens'] for r in measured),'main_and_followup_output_tokens':sum(r['output_tokens'] for r in measured),'extraction_input_tokens':extraction_input,'extraction_output_tokens':extraction_output,'total_input_excluding_preflight':sum(r['input_tokens'] for r in measured)+extraction_input,'total_output_excluding_preflight':sum(r['output_tokens'] for r in measured)+extraction_output,'cached_input_tokens':sum(r.get('cached_input_tokens') or 0 for r in measured),'question_answers_graded':len(per_question),'semantic_alias_corrected_answers':sum(r['source_correct']-r['strict_source_correct'] for r in graded),'json_schema_valid_requests':sum(r['schema_ok'] for r in graded),'truncated_requests':sum(r['finish_reason']!='stop' for r in measured),'scoring_version':'semantic_v2; original strict v1 grades retained','normalization':['+/- -> plus/minus for F1','zero -> 0 for numeric answers','remove trailing word Model for classifier I2','sort I6 recipient set; never reorder T8 ranking'],'no_confidence_interval':'3 content variants x 2 repeats are correlated; no independent-sample CI claimed'}
    write_json(dest/'summary.json',stats);write_json(dest/'aggregate.json',summary)
    csvwrite(dest/'aggregate.csv',summary);csvwrite(dest/'requests.csv',graded);csvwrite(dest/'question_results.csv',per_question);csvwrite(dest/'errors.csv',mistakes)
    for name in ['manifest.json','preflight.json','run_config.json','run_end.json']:shutil.copyfile(out/name,dest/name)
    def cell(p,kind,rep):
        v=lookup.get((p,kind,rep))
        return '不支持' if v is None else f'{v["accuracy"]:.1%}（{v["mean_input_tokens"]:.0f}/{v["mean_output_tokens"]:.0f}）'
    def panel(kind,reps):return table(['表示','GPT-6 Luna','DS V4.1 Flash','Qwen2.5-7B'],[[REPNAMES[r],*[cell(p,kind,r) for p in MODELS]] for r in reps])
    def subset(p,kind,rep):
        v=lookup[p,kind,rep];return [MODELNAMES[p],REPNAMES[rep],f'{v["core_correct"]}/{v["core_count"]}',f'{v["derived_correct"]}/{v["derived_count"]}',f'{v["source_correct"]}/{v["source_count"]}']
    negative=[]
    for p in MODELS:
        for kind,rep in [('table','no_document'),('formula','no_document'),('formula','pdf_text'),('image','caption_only'),('image','auto_transcript')]:
            v=lookup[p,kind,rep];negative.append([MODELNAMES[p],kind+'/'+REPNAMES[rep],f'{v["abstentions_on_absent"]}/{v["known_absent_count"]}',v['unsupported_assertions']])
    cost=[]
    for p in MODELS:
        graph=lookup[p,'image','auto_graph_explicit_edges']
        direct=lookup.get((p,'image','crop_high'))
        cost.append([MODELNAMES[p],f'{extraction_input/3:.0f}/{extraction_output/3:.0f}（DS）',f'{graph["mean_input_tokens"]:.0f}/{graph["mean_output_tokens"]:.0f}',f'{graph["accuracy"]:.1%}',f'{direct["mean_input_tokens"]:.0f}/{direct["mean_output_tokens"]:.0f}' if direct else '不支持'])
    report=f'''# Reader 表示的阅读正确率与 token 成本

日期：2026-11-16（Asia/Shanghai）。本轮沿用 `gpt-6-luna`、`deepseek-flash`（接口标识 V4.1-Flash）、`qwen2.5-7b-instruct`。独立脚本直接调用 API，没有接入或修改正式工作流。

**结论：需要按内容和模型选择输入，不能仅按 token 最少选择一个统一格式。** 在本轮样本中，两个云端模型读取结构化文本明显比本地 Qwen 稳定；Qwen 的问题不仅是文档格式，还涉及比较、运算和方向关系。图片应保留真实像素或经过核验的结构关系，纯文字转录与低清整页图不能代替完整图信息。

## 1. 设计和统计口径

- 9 个内容样本：表格、公式、流程图各 3 个；每类 1 个原论文内容与 2 个明确标注的反事实变体。表格替换数值／模型名，公式改变正负号／分子分母／不等号，图像改变标签／页数／阶段编号／虚线连接。
- 每个模型、内容、表示独立重复 2 次；无会话历史，不复用模型答案。每个汇总单元通常为 3 个内容×2 次＝6 次读取。
- 表格 9 个可回答问题＋1 个缺失事实问题；公式 8＋1；图片 8＋1。问题与答案在调用前冻结。API 请求只含材料和问题，不含标准答案。
- 图像自动提取先独立调用 DS high，**不提供题目或标准答案**。其转录和节点／边 JSON 再交给三模型阅读。人工图结构仅作内容完整的上界参照，不冒充 OCR。
- 主实验 438 次读取；因观察到字段和方向错误，又对同一批样本追加 54 次显式表示读取（下表标＊）。这些是自适应补测，不能当独立留出验证集。另有 3 次自动图提取与 3 次预检，共 **498 次模型调用**；66 个本地视觉／PDF 组合标记不支持。
- 输入共 **{stats['total_input_excluding_preflight']:,} tokens**、输出共 **{stats['total_output_excluding_preflight']:,} tokens**，不含 3 次预检；包含图像提取成本。DeepSeek 原生 PDF 上传解析另有按页计费，未折算为 token。
- 本轮保持轻量读取设置：GPT reasoning=none，DS thinking=disabled，本地使用部署模板；输出上限 512。采样参数沿用服务默认值。并非三模型最大推理能力的比较。

**下表正确率＝从原材料正确恢复的可回答信息数／原材料可回答信息总数。** 信息在表示中被丢弃时，回答 null 仍表示信息未恢复，不能因此获得“100%正确”。但 null 可算作诚实拒答，另外统计。已知缺失的内容即使碰巧猜中，也不计作有证据的信息恢复。表格每格分母 54，公式和图片每格分母 48；同一请求内多题、重复内容相关，不提供虚假的独立样本置信区间。

为避免把形式差异误算为语义错误，最终离线评分只额外接受四类等价形式：F1 的 `-`/`minus`、`+`/`plus`；数字回答的 `zero`/`0`；分类器名后缀 `Model`；I6 虚线接收节点集合的顺序。不会修复错误数字、正负号、不等号、额外节点或表格排名。原始严格评分与回复完整保留，新增语义评分修正了 {stats['semantic_alias_corrected_answers']} 个答案；这是公开的评分修订，不是更改标准事实。JSON 键集合合格 {stats['json_schema_valid_requests']}/492 次，输出截断 {stats['truncated_requests']} 次。

## 2. 表格：数值抄读与计算要分开

单元格格式为 **正确率（平均输入/输出 tokens）**，包含题目、提示和模型模板。比较的是本轮实际阅读成本，不是上一轮仅回复 OK 的成本。

{panel('table',['markdown','tsv','json_compact','json_records','html','pdf_text','crop_low','crop_high','native_pdf','native_pdf_text','native_pdf_rich'])}

云端模型在这些规则表的 TSV、Markdown、JSON 上均能正确恢复全部被问信息。TSV 是值得采用的紧凑候选；GPT 的小幅表格裁图在本例也准确且省输入，但这只证明了该尺寸和清晰度，不适合作为放弃可靠结构化文本的理由。

本地 Qwen 将数组形式 JSON 改成逐行带字段名的 JSON 后有所改善，但没有消除排序、比较和运算错误。进一步拆分：

{table(['模型','表示','直接单元格读取','比较／排名／差值','全部'],[subset(p,'table',rep) for p,rep in [('openai','tsv'),('deepseek','tsv'),('qwen','tsv'),('qwen','json_compact'),('qwen','json_records')]])}

建议 reader 保存带字段和单位的原始值；不要让本地 Qwen 的自由生成结果成为数字证据的唯一依据。排序、差值和聚合适合交给确定性代码，关键单元格可核对原结构；需要模型完成这类判断时，使用更可靠的云端读取路径。本轮没有实现或验证正式流程中的计算工具，这一条属于基于错误类型的工程建议。

## 3. 公式：字符关系比格式名称更重要

{panel('formula',['latex','linear','mathml','formula_ast','pdf_text','crop_low','crop_high','native_pdf','native_pdf_text','native_pdf_rich'])}

两款云端模型在本轮 LaTeX、线性公式、MathML 上都恢复了正确关系。线性公式的输入更紧凑，但这里是短公式，不能据此外推到矩阵、分段函数或复杂上下标。建议保留 LaTeX 作为原始数学表示，并可为本地模型增加明确的线性文字视图；MathML 可保存在解析侧，无须默认完整送入对话。

公式题中 F1–F6 为符号、分子分母和前缀范围读取，F7–F8 为系数为零、相等概率比的推导。后两题也可能利用题目中的一般数学知识，因此单独列出，不作为纯读取能力的唯一证据：

{table(['模型','表示','6项符号／关系读取','2项推导','全部'],[subset(p,'formula',rep) for p,rep in [('openai','latex'),('deepseek','latex'),('qwen','latex'),('qwen','linear'),('qwen','formula_ast')]])}

Qwen 在线性表示上优于 LaTeX/MathML；增加运算树 JSON 并未进一步解决全部问题。不能认为更复杂的结构永远更可靠。原 PDF 中公式采用图像排版，因此本地文字提取只剩标题，恢复率为 0；云端 PDF 解析在这些样本中能够识别公式，但不能保证其他扫描公式也正确。

## 4. 图片：保留文字不等于保留关系

{panel('image',['caption_only','auto_transcript','oracle_graph','auto_graph','auto_graph_explicit_edges','crop_low','crop_high','page_low','page_high','native_pdf','native_pdf_text','native_pdf_rich'])}

这轮原图与反事实流程图明确标出了数值和箭头。局部 high 在两款云模型上的信息恢复均为 100%；low 局部图已有连线错误，low 整页图还会误读数量和标签。优先提供相关图的局部高细节输入；不要把“low 更省”作为默认降质理由。高细节整页图也能读对，但包含更多空白／版面开销。

只给图注和链接不能恢复图内信息。自动文字转录可保留多数标签，但没有边的表示时 I6/I7 不可回答；即便某次猜对也不计为保留了图关系。自动结构提取的单独审计：

{table(['图','关键事实','有向边','额外边／缺失边'],[[r['case_id'],f'{r["facts_correct"]}/{r["facts_total"]}',f'{r["edges_correct"]}/{r["edges_expected"]}',f'{len(r["extra_edges"])}/{len(r["missing_edges"])}'] for r in audit])}

三张图的关键事实和边均被 DS 的独立提取保留。自动输出中出现了额外根键，以及阶段编号以字符串返回的情况；reader 接入时仍需 schema 校验与类型规范化，不能直接信任结构化输出外观。

本地 Qwen 读取完整自动图 JSON 时仍会混淆边；改成带完整节点标签的“源 → 目标”文字后改善，但并未达到云端正确率。**已经提取出正确图结构，不等于本地模型会正确理解它。** 方向敏感的问题可从图结构确定性查询，或由可靠视觉／阅读模型核验。

DeepSeek 的原生 PDF 图文解析在本轮有明显漏图／关系读取失败，低于直接 crop high。它内部解析结果不可见，本轮只能确认最终答案丢失了信息，不能断言某次失败具体发生在解析还是阅读阶段。保留直接图像重读路径很有必要。

## 5. 两阶段图像方案的完整成本

{table(['下游模型','一次提取平均输入/输出','每次显式边阅读输入/输出','下游正确率','直接 crop high 输入/输出'],cost)}

提取成本必须记入：首次消费的成本＝DS 提取＋下游阅读，不能只比较下游文本 tokens。缓存同一图的提取结果后，后续阅读可以复用；按 n 次消费计算，平均每次摊入提取成本的 1/n。跨模型 tokens 是各自计量单位，这里只展示调用量，不能直接当作货币成本或同一个模型的上下文长度。

本轮已缓存提取结果供重复实验使用。所有 auto_graph、auto_transcript 和显式边行共享这 3 次提取，不重复计费为每条记录各提取一次。是否划算取决于复用次数、模型价格和是否必须使用本地模型；一次性读图通常先考虑直接裁图，而不是无条件多加一个模型步骤。

## 6. 缺失信息时的行为

{table(['模型','已知缺失的对照','明确返回 null / 缺失题数','无证据非空回答'],negative)}

这里把信息恢复和诚实拒答分开。对于图片链接、无文档和丢失公式的 PDF 文本，不能把凭常识回答当成阅读成功；没有原文证据就应明确返回 unavailable/null。自动转录的边关系题也按缺失处理。由于部分公式推导题本身提示了一般数学条件，相关无证据回答统计采用严格的文档依据口径，应与直接符号读取指标一起理解。

## 7. Reader 推荐输入约定

| 内容 | GPT-6 Luna / DS V4.1 Flash | 本地 Qwen2.5-7B | 必须保留或检查 |
| --- | --- | --- | --- |
| 正文 | 延续上一轮的轻量 Markdown＋块级定位 | 同左，按剩余上下文分块 | 来源、段落结构、必要引用；这轮未重新测正文理解 |
| 规则表格 | 优先 TSV 或紧凑结构化文本；字段／单位明确 | 若必须本地，逐行显式字段比表头＋数组更稳；仍需核对 | 原始单元格；排序／计算优先确定性工具 |
| 公式 | 保留 LaTeX；短公式可加明确线性视图 | 优先明确线性关系，保留 LaTeX 对照；不能单凭自由回答确认推导 | 正负号、上下标、分子分母、< 与 <=；无法解析则按需裁图 |
| 流程图／图像 | 默认相关区域 high；需要复用时缓存经过审计的文字＋节点＋有向边 | 不直接传路径冒充视觉；使用可信转录和显式边，方向问题需核验 | 图像哈希、裁图坐标、节点标签、边方向／线型、识别缺失标记 |
| PDF | 作为原始材料保存；先提取可靠文字／结构，缺失图或公式再取图 | 只消费已验证的文本／结构；禁止把少 tokens 当成完整 | 本地提取与云端解析的完整性标记；保留重读入口 |

这一轮**不支持**“统一转成最省 tokens 的格式即可”的方案，也不支持“多加 JSON 结构就一定提升阅读”。更合适的是按内容选择表示，同时让 reader 显式返回 `available / partial / unavailable` 和缺失项。来源定位保留在块级，不把完整原始标签或索引逐行重复送给模型。

## 8. 产物、复现与局限

- [逐表示汇总](aggregate.csv)、[逐请求回复与用量](requests.csv)、[逐题标准答案与判定](question_results.csv)、[有证据输入的错题明细](errors.csv)、[总量](summary.json)、[图像提取审计](extraction_audit.json)。
- [正确率与成本图](comparison.png)（[SVG](comparison.svg)）。
- 脚本位于 `scripts/reader_accuracy_benchmark/`；原样本、自动提取结果、发出的请求、API 响应与代码快照位于 Git 忽略目录 `outputs/reader-accuracy-20261116/`。
- [离线验证](validation.json)：11 项完整性测试通过；覆盖评分、反事实、重复请求、用量、自动图提取、凭据保护和临时文件清理。
- 只复用了上一轮独立实验的序列化和 API 工具，不导入正式框架。密钥只从 `.env` 内存读取，未写入产物；18 个本轮上传的临时 PDF 均已清理。

样本很小：一个论文来源加合成变体，英文问题，规则小表、一个公式族、三张流程图；没有覆盖合并表头、长表、复杂公式、自然照片、扫描噪声和长上下文。两次重复不是充分的稳定性研究。自适应补测和评分等价规则均已公开，下一轮若要作发布门槛，应先冻结候选 reader 表示，再在未见样本上独立验证。此处的 100% 仅代表相应 6 次请求的题目全对，不代表生产环境保证。
'''
    (dest/'REPORT.md').write_text(report)
    make_chart(dest,lookup)
    print(json.dumps(stats,ensure_ascii=False,indent=2))
    for p in MODELS:
        for kind,rep in [('table','tsv'),('table','json_records'),('formula','linear'),('image','crop_high'),('image','auto_graph_explicit_edges')]:
            if (p,kind,rep) in lookup:
                v=lookup[p,kind,rep];print(p,kind,rep,v['source_correct'],v['source_count'],'core',v['core_correct'],v['core_count'],'input',round(v['mean_input_tokens']))


def make_chart(dest,lookup):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    colors=['#2855b5','#0b8775','#cf7524'];providers=list(MODELS)
    panels=[('Table values + comparisons','table',['tsv','json_compact','json_records'],['TSV','JSON arrays','Named records*']),('Formula relations + deductions','formula',['latex','linear','formula_ast'],['LaTeX','Linear text','JSON tree*']),('Diagram facts + edges','image',['page_low','crop_high','auto_graph_explicit_edges'],['Page low','Crop high','Explicit edges*'])]
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(3,2,figsize=(13,12),layout='constrained')
    for idx,(title,kind,reps,labels) in enumerate(panels):
        for col in [0,1]:
            ax=axes[idx,col];x=np.arange(len(reps));width=.23
            for j,p in enumerate(providers):
                values=[lookup[p,kind,rep]['accuracy']*100 if col==0 else lookup[p,kind,rep]['mean_input_tokens'] for rep in reps if (p,kind,rep) in lookup]
                locations=[x[i]+(j-1)*width for i,rep in enumerate(reps) if (p,kind,rep) in lookup]
                bars=ax.bar(locations,values,width,color=colors[j],label=MODELNAMES[p]);ax.bar_label(bars,fmt='%.0f',fontsize=8,padding=2)
            ax.set_xticks(x,labels);ax.set_title(title+(' — recovery' if col==0 else ' — input cost'),loc='left',fontsize=11,fontweight='bold')
            ax.set_ylabel('Evidence-supported correct (%)' if col==0 else 'Mean input tokens per QA request');ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
            if col==0:ax.set_ylim(0,115)
            else:ax.margins(y=.18)
    handles,labels=axes[0,0].get_legend_handles_labels();fig.legend(handles,labels,loc='outside lower center',ncol=3,frameon=False)
    fig.suptitle('Reader input: accuracy versus token consumption\n3 content variants × 2 repeats per condition; * adaptive follow-up\nGraph-reading bars exclude one-time vision extraction; Qwen has no image input',fontsize=14)
    fig.savefig(dest/'comparison.png',dpi=160);fig.savefig(dest/'comparison.svg');plt.close(fig)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DEFAULT_OUT);p.add_argument('--report-dir',type=Path,default=ROOT/'docs/experiments/reader_accuracy_20261116');a=p.parse_args();analyze(a.out,a.report_dir)
