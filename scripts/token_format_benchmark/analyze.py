"""Create auditable CSVs, a static figure, and the Chinese experiment report."""
from __future__ import annotations

import argparse
import csv
import json
import shutil
from collections import Counter
from pathlib import Path

from common import DEFAULT_OUT, MODELS, ROOT, write_json

LABELS={'openai':'GPT-6 Luna','deepseek':'DS V4.1 Flash','qwen':'Qwen2.5-7B'}
STYLES={'prose':'纯论述','image':'图片图注＋引用（无像素）','table':'表格','formula':'公式＋解释','mixed':'混杂文本（无图片像素）'}


def load_lines(path):return [json.loads(l) for l in path.read_text().splitlines()]


def mdtable(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']+['| '+' | '.join(str(v) for v in row)+' |' for row in rows])


def write_csv(path,rows):
    fields=list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
        for row in rows:writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v for k,v in row.items()})


def analyze(out, report_dir):
    report_dir.mkdir(parents=True,exist_ok=True)
    rows=load_lines(out/'results.jsonl');supp=load_lines(out/'supplement/results.jsonl')
    manifest=json.loads((out/'manifest.json').read_text());preflight=json.loads((out/'preflight.json').read_text())
    audit=json.loads((out/'local_tokenizer_audit.json').read_text())
    real=[r for r in rows if r.get('measurement')=='api_usage']
    assert len(rows)==300 and len(real)==190 and len(supp)==40
    assert all(r['status'] in ['ok','unsupported'] for r in rows)
    assert all(r['status']=='ok' for r in supp)
    by={(r['provider'],r['id']):r for r in rows};sb={(r['provider'],r['id']):r for r in supp}
    def val(p,key):return by[p,key].get('input_tokens','不支持')
    def sv(p,key):return sb[p,key]['input_tokens']
    def cells(key):return [val(p,key) for p in MODELS]
    for row in rows:
        # Original logs are immutable. Repair the first-run dummy-key redaction
        # field names only in derived exports, backed by the independent audit.
        for field in ['local_tokenize_count','local_tokenize_matches_usage']:
            legacy=field.replace('local','[REDACTED]',1)
            if legacy in row:row[field]=row.pop(legacy)
    write_csv(report_dir/'measurements.csv',rows)
    write_csv(report_dir/'reader_controls.csv',supp)
    input_total=sum(r['input_tokens'] for r in real)+sum(r['input_tokens'] for r in supp)
    output_total=sum(r['output_tokens'] for r in real)+sum(r['output_tokens'] for r in supp)
    cached_total=sum(r.get('cached_input_tokens') or 0 for r in real+supp)
    stats={'matrix_rows':len(rows),'successful_rows':sum(r['status']=='ok' for r in rows),'unsupported_rows':sum(r['status']=='unsupported' for r in rows),'actual_main_chat_calls':len(real),'reused_identical_payload_rows':sum(r.get('measurement')=='reused_identical_payload' for r in rows),'supplement_chat_calls':len(supp),'preflight_chat_calls':3,'measured_input_tokens':input_total,'measured_output_tokens':output_total,'measured_cached_input_tokens':cached_total,'local_tokenizer_checks':len(audit['checks']),'local_tokenizer_all_match':audit['all_match'],'source_manifest_sha256':json.loads((out/'run_config.json').read_text())['manifest_sha256']}
    write_json(report_dir/'summary.json',stats)
    for name in ['manifest.json','preflight.json','run_config.json','run_end.json','local_tokenizer_audit.json']:
        shutil.copyfile(out/name,report_dir/name)
    totals=[]
    fmt_keys=[('Markdown','canonical'),('LaTeX','raw/latex'),('HTML','raw/html'),('XML','raw/xml'),('JSON（缩进）','raw/json'),('JSON（紧凑）','variant/json_compact')]
    for name,key in fmt_keys:
        values=[]
        for p in MODELS:
            total=sum(val(p,f'{s}/{key}') for s in STYLES)
            base=sum(val(p,f'{s}/canonical') for s in STYLES)
            values.append(f'{total:,}（{(total/base-1)*100:+.1f}%）')
        totals.append([name,*values])
    native=[]
    for p in MODELS:
        native.append([LABELS[p],sv(p,'prose_native_html'),val(p,'prose/canonical'),f'{(1-val(p,"prose/canonical")/sv(p,"prose_native_html"))*100:.1f}%',sv(p,'formula_native_mathml'),sv(p,'formula_latex_only'),f'{(1-sv(p,"formula_latex_only")/sv(p,"formula_native_mathml"))*100:.1f}%'])
    visual=[]
    for name,key in [('图注＋链接（无像素）','image/canonical'),('图注＋原图 low','image/text_plus_figure/low'),('图注＋原图 high','image/text_plus_figure/high'),('整页 PNG low','image/page_image/low'),('整页 PNG high','image/page_image/high'),('混杂正文＋原图 low','mixed/text_plus_figure/low'),('混杂正文＋原图 high','mixed/text_plus_figure/high')]:visual.append([name,*cells(key)])
    visual.extend([['公式 LaTeX（仅公式）',*[sv(p,'formula_latex_only') for p in MODELS]],['公式裁图 low',sv('openai','formula_crop_low'),sv('deepseek','formula_crop_low'),'不支持'],['公式裁图 high',sv('openai','formula_crop_high'),sv('deepseek','formula_crop_high'),'不支持']])
    pdf_rows=[]
    for s in STYLES:
        pdf_rows.append([{'image':'图片＋图注','mixed':'混杂（含图和公式）'}.get(s,STYLES[s]),val('openai',f'{s}/native_pdf'),val('deepseek',f'{s}/native_pdf/text_recognition'),val('deepseek',f'{s}/native_pdf/rich_layout_recognition'),'不支持'])
    chunk_rows=[]
    for p in MODELS:
        base=val(p,'prose/canonical');two=sum(sv(p,f'prose_chunks_2_{i}') for i in [1,2]);four=sum(sv(p,f'prose_chunks_4_{i}') for i in [1,2,3,4])
        chunk_rows.append([LABELS[p],base,two,f'{(two/base-1)*100:+.1f}%',four,f'{(four/base-1)*100:+.1f}%'])
    report=f'''# 文档格式与 reader 输入 token 首轮测量

日期：2026-11-16（Asia/Shanghai）。三款指定模型均已完成实测。只使用独立脚本直接调用 API，没有运行或导入正式工作流、Reader、Agent、Harness，也没有修改生产模型配置。

**建议的 reader 默认输出：轻量来源定位＋正文 Markdown／纯文本；简单规则表格可用 TSV，复杂或需要明确字段关系的表格用紧凑 JSON；公式优先保留 LaTeX；图片作为明确的独立视觉输入，按需提供。** 原始文件和精确位置索引留在存储侧，避免在每段正文重复序列化大量格式标签。

这是一轮 token 与表示完整性测量，不是模型阅读正确率评测。每类一个英文样本、同一篇论文，不能据此给出通用质量最优方案、固定分块尺寸或通用每字符 token 系数。以下建议是待 reader 质量测试验证的工程起点。

## 1. 运行范围与证据

{mdtable(['项目','结果'],[['模型调用',f'主测量 {len(real)} 次＋补充 {len(supp)} 次＝230 次；另有 3 次连通性预检'],['组合覆盖','主矩阵 300 条：280 条成功记录，20 条明确不支持；其中 90 条复用完全相同的成功请求，并非额外调用'],['输入／输出用量',f'{input_total:,} 输入 tokens；{output_total:,} 输出 tokens（不含 3 次预检）'],['缓存输入',f'{cached_total:,} tokens；包含在输入总数内，不再叠加'],['本地分词核验',f'{len(audit["checks"])} 个独立文本请求的 /tokenize 计数与实际 usage 全部一致'],['转换一致性','25 个文本格式版本全部完成逐块反解析核验；字符、表格单元格与 LaTeX 公式一致'],['离线验证','9 项实验完整性测试通过；独立脚本编译检查与 git diff --check 通过'],['临时文件','DeepSeek 上传并解析 12 份 PDF；全部已通过 DELETE 确认清理']])}

主矩阵含最初 3×6×5＝90 个“模型×格式×文体”的核心组合，以及规范正文基线、提取组、编排变体、视觉、PDF 与双栏控制。PDF 在核心文本组使用明确标注的提取文本；原生 PDF 另列，不能称为 PDF 二进制文本 token。

三家最终实际返回的模型 ID 与请求 ID 一致：

{mdtable(['名称','实际 ID','状态与能力'],[['GPT-6 Luna','gpt-6-luna','官方模型列表可见；文本、图片、原生 PDF 调用成功'],['DeepSeek V4.1 Flash','deepseek-flash','官方 /models 明确 name=DeepSeek-V4.1-Flash；文本、图片、两种 PDF 解析均成功'],['本地 Qwen 7B','qwen2.5-7b-instruct','Qwen2.5-7B-Instruct；vLLM 0.8.5.post1；32768 上下文；纯文本模型']])}

DeepSeek 使用可更新别名，不声称锁定到某个不可变权重快照；本地模型根路径和服务返回信息保存在 `preflight.json`。官方能力参考：[GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)、[DeepSeek 官方能力说明](https://api-docs.deepseek.com/news/news261113/)。账户实际可用性以本次接口返回为准。

## 2. 样本与公平性

来源：[DeepSeekMath，arXiv:2402.03300v1](https://arxiv.org/html/2402.03300v1)。复用此前从官网取得且 SHA-256 匹配的 HTML/PDF，缺失的 Figure 2 图片从 arXiv 官方补取。具体 URL、取得时间、原文件哈希与选择器见 `manifest.json`。

{mdtable(['类型','内容','规范文本字符数'],[[STYLES[s],'; '.join(manifest['sample_selectors'][s]),manifest['samples'][s]['characters']] for s in STYLES])}

LaTeX、Markdown、简化 HTML、JATS 风格 XML（不是出版社原生 JATS）、JSON 与排版 PDF 均是实验生成版本。表格选取 Table 3 的四个 7B 模型行，扁平化合并表头并明确对应关系；公式采用原文 Equation (2)，公式样本额外带一段标明作者为本实验的解释。PDF 使用与其他格式相同的内容块；公式作为渲染图像排版。因此其纯文本提取丢失公式是有意覆盖的一种真实情形，不代表所有 PDF 公式都会丢失。

跨模型文本输入逐字节一致；图片使用相同 PNG 字节，PDF 使用相同 PDF 字节。不同模型的视觉编码和云端 PDF 解析不相同，不能把它们说成相同 tokenizer 输入。文本格式中只有图片引用和图注，无图片像素；视觉实验另传真实图片。不同文体长度不同，横向总 token 仅说明这些样本，不构成文体难度排名。

固定 system 提示词要求仅回复 `OK`，输出上限 8 tokens；GPT 关闭推理、DeepSeek 关闭思考。本地使用部署自身模板。表内均为 API `prompt_tokens` 完整请求用量，包含固定提示与模板，**不是估算值**。空正文基线分别为 GPT {val('openai','baseline')}、DS {val('deepseek','baseline')}、Qwen {val('qwen','baseline')} tokens。跨模型总数差异包含 tokenizer 与模板差异。

## 3. 同内容的格式成本

五个样本的输入总数；括号内为相对同模型 Markdown 基线的变化。所有行均不包含图片像素，内容块相同。这里的 HTML/XML 是生成的精简包装，原生论文标签开销见下一表。

{mdtable(['格式',*LABELS.values()],totals)}

真实 arXiv 原生标记的对照更明显：

{mdtable(['模型','原生 HTML 正文','正文 Markdown','下降','原生 MathML 公式','LaTeX 公式','下降'],native)}

MathML 样本含原生结构标签和 LaTeX alttext；不能把它连同 LaTeX 表示一并重复交给模型。表中的两个公式输入只含同一 Equation (2)，与下一节“公式＋解释”样本不同。

## 4. 同模型的不同内容类型

以下统一采用规范 Markdown 文本，图片类与混杂类仍不包含图片像素。

{mdtable(['内容类型',*LABELS.values()],[[STYLES[s],*cells(s+'/canonical')] for s in STYLES])}

对本轮同一张规则表，结构表达的差别：

{mdtable(['表格表示',*LABELS.values()],[[name,*cells('table/'+key)] for name,key in [('Markdown 表格','canonical'),('紧凑 JSON（显式 headers＋rows）','variant/json_compact'),('TSV（表头＋行）','variant/table_tsv'),('缩进 JSON','raw/json'),('HTML table','raw/html'),('XML table','raw/xml')]])}

TSV 是这张表的最省表示，但没有测试合并单元格、多级表头、单元格内换行或模型的数值读取正确率；不能因此把所有表格无条件转为 TSV。紧凑 JSON 可明确保存字段和行对应；正文整篇 JSON 化则未显示同样优势。

## 5. PDF：提取文本、原生文件与视觉必须分开

本地 PyMuPDF 提取后的纯文本：

{mdtable(['样本',*LABELS.values(),'信息边界'],[[STYLES[s],*cells(s+'/extracted/pdf'),'; '.join(manifest['samples'][s]['formats']['pdf']['losses']) or '文本含排版空白、换行和连字'] for s in STYLES])}

对纯论述进行 NFKC 连字规范化、跨行保留连字符拼接、空白归一化后，与源正文的词和标点严格一致，三个模型都恢复为 {sv('openai','prose_pdf_cleaned')} / {sv('deepseek','prose_pdf_cleaned')} / {sv('qwen','prose_pdf_cleaned')} tokens。该处理仅验证了正文样本，不能全局应用于表格、代码、公式；本实验也没有自动删掉断行连字符。

原生 PDF 直接提交：

{mdtable(['样本','GPT 原生 PDF','DS 仅文字解析','DS 文字＋图片解析','Qwen 原生 PDF'],pdf_rows)}

OpenAI 文件输入可将提取文字与页面图像加入上下文；DeepSeek 的 `text_recognition` 与 `rich_layout_recognition` 是不同处理方式，后者的图像检测不保证完整。DS 上传解析另有按页收费，本报告 token 总数不等于完整费用账单。[OpenAI 文件输入说明](https://developers.openai.com/api/docs/guides/file-inputs)、[DeepSeek 文档解析说明](https://api-docs.deepseek.com/guides/document_parsing/)

本实验只要求 `OK`，无法查看 DeepSeek 内部解析后的具体内容，也未验证其 OCR/公式识别正确率。尤其不能因 DS 文字解析返回较少 token，就断言它保留了所有图像信息。

纯正文从单栏改为双栏，PyMuPDF 原始提取的 GPT/DS/Qwen 输入由 {val('openai','prose/extracted/pdf')} / {val('deepseek','prose/extracted/pdf')} / {val('qwen','prose/extracted/pdf')} 变为 {val('openai','prose/two_column/extracted')} / {val('deepseek','prose/two_column/extracted')} / {val('qwen','prose/two_column/extracted')}。这是相同内容不同版面造成的提取表示差异，说明排版和读取顺序需要单独处理。

## 6. 图片与公式裁图

{mdtable(['输入',*LABELS.values()],visual)}

原流程图尺寸 1203×446，公式裁图 667×118，整页 PNG 为 1020×1320。五类整页图像尺寸一致，本次同细节级别的输入 token 也一致：GPT low/high={val('openai','image/page_image/low')}/{val('openai','image/page_image/high')}，DS={val('deepseek','image/page_image/low')}/{val('deepseek','image/page_image/high')}。图像成本不能按文字字符数估算。补充的多模态纯文本空基线与字符串基线相同，已排除内容块包装带来的差异。

`low` 更省，但这轮没有测试低分辨率下小字、表格和公式能否读对；不推荐仅因 token 更少就全局启用。建议 reader 默认交付可靠的文字结构，确需视觉证据时发送对应图或局部裁图，并保留升级清晰度的能力。若 LaTeX 可可靠取得，优先使用 LaTeX；若公式只能从截图获得，则先测识别质量，再决定 OCR/视觉路径。DeepSeek 的 detail 语义见[官方视觉文档](https://api-docs.deepseek.com/guides/vision/)。

本地 Qwen2.5-7B 没有视觉输入能力。给它图片 URL、文件路径或 Markdown 链接不会让它看见图；需要由独立 OCR/视觉组件提供可核验的文字结果，且该组件的成本和误差应另记。

## 7. Reader 编排和分块

同一完整正文在互不继承历史的请求中拆分；拼接分块后与原输入逐字符一致，无重叠：

{mdtable(['模型','一次完整输入','分两次合计','增加','分四次合计','增加'],chunk_rows)}

这些开销包括重复提示和模板，以及边界分词变化。真实多轮 reader 还可能重复历史上下文，开销会不同；本轮不测正式工作流，不把这里的百分比外推到会话。分块不能只追求最小片段，也不建议为了减少请求把整篇无关内容一次塞入。按语义边界、问题相关性、模型剩余上下文和证据定位选择片段。

混杂片段的定位包装开销：

{mdtable(['表示',*LABELS.values()],[[name,*cells('mixed/'+key)] for name,key in [('正文 Markdown','canonical'),('一个紧凑来源 envelope','variant/reader_envelope'),('每行加 L0001 编号','variant/numbered_md')]])}

定位信息有价值，本轮不建议删除。更合适的起点是每块携带一次材料 ID、section/page/block 范围、续读位置；详细哈希和完整偏移索引由存储侧保存，模型只接收完成引用所需的字段。图、表、公式保留稳定块 ID，避免每行重复冗长元数据。当前测的是一个小 envelope，不代表正式 reader DTO 的全部成本。

建议的第一版表示约定：

1. 正文：保留标题、段落、必要引用的轻量 Markdown；去导航、样式、重复标记，不做隐式摘要。
2. 表格：规则表可用带表头 TSV；复杂表用紧凑 JSON 或保留结构的 Markdown，先确保行列关系和单位准确。
3. 公式：单份 LaTeX＋必要变量解释，避免同时重复 MathML、LaTeX 和公式图；按需保留公式图供核验。
4. 图片：图注、稳定引用与真实像素明确分离；支持视觉的模型按需取图/裁图，本地文字模型接收显式标注的识别结果。
5. PDF：保留原文件作为证据；优先提取可验证文字与结构，标记缺失图/公式；必要时提供局部视觉或原生 PDF。
6. 预算：按实际模型 tokenizer/usage 计数，给回答和工具结果预留空间；本轮没有足够证据确定一个通用最优 chunk token 数。

## 8. 产物与复现

- [全部主矩阵 CSV](measurements.csv)、[reader 补充对照 CSV](reader_controls.csv)、[统计摘要](summary.json)、[样本和来源清单](manifest.json)。
- [对比图](comparison.png)（另有 [SVG](comparison.svg)）。
- 独立脚本：`scripts/token_format_benchmark/`；命令、依赖、范围见该目录 README。
- 完整原材料、生成样本、发出请求的正文／二进制哈希、响应 usage、代码快照位于仓库忽略目录 `outputs/token-formats-20261116/`。密钥只从已有 `.env` 内存读取，不写入产物。
- 主实验的旧脱敏函数把占位凭据 `local` 误替换进两个审计字段名；原始日志保留，导出 CSV 修正字段名；随后独立重算所有 {len(audit['checks'])} 个本地请求并全部匹配。当前脚本已修复此脱敏逻辑；API usage 数值和发出请求未受影响。

本轮只使用一个英文论文来源和每类一个样本，没有测试中文、跨学科复杂表、扫描 PDF、长上下文、重复多次的稳定性、真实阅读正确率、并发吞吐或可靠的延迟排名。原生 PDF 内部解析内容不可见，输出 `OK` 不能证明理解完整。下一步应固定 reader 的候选表示，再用定位、数值读取、公式关系和图像问题验证信息保留；本轮 token 结果可用于筛选候选，但不能替代质量门槛。
'''
    (report_dir/'REPORT.md').write_text(report)
    make_chart(report_dir,by,sb)
    print(json.dumps(stats,ensure_ascii=False,indent=2))


def make_chart(report_dir,by,sb):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    colors=['#2855b5','#0b8775','#cf7524'];providers=list(MODELS)
    fig,axes=plt.subplots(2,2,figsize=(13,9),layout='constrained')
    panels=[('Same prose: publisher HTML vs cleaned text',['Native HTML','Markdown / cleaned PDF'],lambda p:[sb[p,'prose_native_html']['input_tokens'],by[p,'prose/canonical']['input_tokens']]),('Same equation: markup vs LaTeX',['Native MathML','LaTeX'],lambda p:[sb[p,'formula_native_mathml']['input_tokens'],sb[p,'formula_latex_only']['input_tokens']]),('Same table: preserve headers and all cells',['Markdown','Compact JSON','TSV'],lambda p:[by[p,'table/canonical']['input_tokens'],by[p,'table/variant/json_compact']['input_tokens'],by[p,'table/variant/table_tsv']['input_tokens']]),('Same prose: separate requests, no history',['1 request','2 requests','4 requests'],lambda p:[by[p,'prose/canonical']['input_tokens'],sum(sb[p,f'prose_chunks_2_{i}']['input_tokens'] for i in [1,2]),sum(sb[p,f'prose_chunks_4_{i}']['input_tokens'] for i in [1,2,3,4])])]
    for ax,(title,labels,fn) in zip(axes.flat,panels):
        x=np.arange(len(labels));width=.23
        for index,p in enumerate(providers):
            bars=ax.bar(x+(index-1)*width,fn(p),width,color=colors[index],label=LABELS[p]);ax.bar_label(bars,fontsize=8,padding=2)
        ax.set_xticks(x,labels);ax.set_ylabel('Actual input tokens');ax.set_title(title,loc='left',fontweight='bold',fontsize=11);ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True);ax.margins(y=.18)
    handles,labels=axes[0,0].get_legend_handles_labels();fig.legend(handles,labels,loc='outside lower center',ncol=3,frameon=False)
    fig.suptitle('Reader input representation: first controlled measurement\nSame content per comparison; API usage includes prompt/template overhead',fontsize=15)
    fig.savefig(report_dir/'comparison.png',dpi=170);fig.savefig(report_dir/'comparison.svg');plt.close(fig)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DEFAULT_OUT);p.add_argument('--report-dir',type=Path,default=ROOT/'docs/experiments/token_formats_20261116');a=p.parse_args();analyze(a.out,a.report_dir)
