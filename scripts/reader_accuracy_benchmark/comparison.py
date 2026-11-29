"""Generate the concise model-format comparison from measured CSVs only."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT/'docs/reader-input-principles.md'


def build():
    old = {(r['provider'], r['kind'], r['representation']): r for r in csv.DictReader(
        (ROOT/'docs/experiments/reader_accuracy_20261116/aggregate.csv').open())}
    prose = {(r['provider'], 'prose', r['representation']): r for r in csv.DictReader(
        (ROOT/'docs/experiments/prose_accuracy_20261116/aggregate.csv').open())}
    data = {**old, **prose}
    def cell(provider, kind, rep, baseline):
        if rep is None: return '不支持'
        r, b = data[provider, kind, rep], data[provider, kind, baseline]
        acc, tok = float(r['accuracy'])*100, float(r['mean_input_tokens'])
        text = f'{acc:.1f}% / {tok:.1f}'
        if rep == baseline: return text + '（基准）'
        delta_acc = acc-float(b['accuracy'])*100
        delta_tok = tok-float(b['mean_input_tokens'])
        pct_tok = delta_tok/float(b['mean_input_tokens'])*100
        return text + f'<br>Δ {delta_acc:+.1f} pp / {delta_tok:+.1f} tokens（{pct_tok:+.1f}%）'
    lines = [
        '# 三款模型对文档格式的接受程度', '',
        '每格第一行：**阅读正确率 / 平均输入 tokens**；第二行：**相对该行基准的准确率变化（pp＝百分点）/ token 增减（括号为增减比例）**。正号表示增加，负号表示减少；差值按未取整数据计算。', '',
        '| 内容与格式 | 比较基准 | GPT-6 Luna | DS V4.1 Flash | 本地 Qwen2.5-7B |',
        '| --- | --- | --- | --- | --- |',
    ]
    specs = [
        ('正文：Markdown', 'prose', 'markdown', 'markdown'),
        ('正文：LaTeX 源码', 'prose', 'latex', 'markdown'),
        ('正文：简化 HTML 源码', 'prose', 'html', 'markdown'),
        ('正文：生成 XML 源码', 'prose', 'xml', 'markdown'),
        ('正文：紧凑 JSON', 'prose', 'json_compact', 'markdown'),
        ('正文：PDF 提取文本', 'prose', 'pdf_text', 'markdown'),
        ('正文：PDF 文件（DS 图文解析）¹', 'prose', {'openai':'native_pdf', 'deepseek':'native_pdf_rich', 'qwen':None}, 'markdown'),
        ('正文：PDF 文件（DS 文字解析）¹', 'prose', {'openai':'native_pdf', 'deepseek':'native_pdf_text', 'qwen':None}, 'markdown'),
        ('表格：Markdown', 'table', 'markdown', 'markdown'),
        ('表格：TSV', 'table', 'tsv', 'markdown'),
        ('表格：JSON 表头＋行数组', 'table', 'json_compact', 'markdown'),
        ('表格：JSON 每行写字段名＊', 'table', 'json_records', 'json_compact'),
        ('表格：HTML', 'table', 'html', 'markdown'),
        ('公式：LaTeX', 'formula', 'latex', 'latex'),
        ('公式：单行表达式', 'formula', 'linear', 'latex'),
        ('公式：MathML', 'formula', 'mathml', 'latex'),
        ('公式：PDF 提取文本（公式已丢失）', 'formula', 'pdf_text', 'latex'),
        ('流程图：局部图片 high', 'image', {'openai':'crop_high','deepseek':'crop_high','qwen':None}, 'crop_high'),
        ('流程图：局部图片 low', 'image', {'openai':'crop_low','deepseek':'crop_low','qwen':None}, 'crop_high'),
        ('流程图：整页图片 low', 'image', {'openai':'page_low','deepseek':'page_low','qwen':None}, 'crop_high'),
        ('流程图：PDF 文件¹', 'image', {'openai':'native_pdf','deepseek':'native_pdf_rich','qwen':None}, 'crop_high'),
        ('流程图：自动节点／边 JSON²', 'image', 'auto_graph', 'auto_graph'),
        ('流程图：自动转录＋显式连线＊²', 'image', 'auto_graph_explicit_edges', 'auto_graph'),
    ]
    names = {'markdown': '同内容 Markdown', 'json_compact': '表头＋行数组 JSON',
             'latex': '同公式 LaTeX', 'crop_high': '局部图片 high', 'auto_graph': '自动节点／边 JSON'}
    for label, kind, rep, base in specs:
        cells = [cell(p, kind, rep.get(p) if isinstance(rep, dict) else rep, base)
                 for p in ['openai','deepseek','qwen']]
        lines.append('| ' + ' | '.join([label, names[base], *cells]) + ' |')
    lines += ['',
        '**怎么选（按这批样本）：**', '',
        '- **GPT-6 Luna：正文用 Markdown，规则表格用 TSV，短公式用单行表达式。** 这三种都答对了；表格比 Markdown 少用 43 tokens，短公式比 LaTeX 少用 19 tokens。流程图重视准确率就用高细节裁图：低细节虽然少用 805 tokens，但准确率从 100% 降到 85.4%。',
        '- **DS V4.1 Flash：正文、表格、短公式也分别用 Markdown、TSV、单行表达式。** 后两者在答对的同时，比 Markdown 表格和 LaTeX 公式分别少用 39.7、10 tokens。PDF 优先考虑图文解析，本次正文为 100%，仅文字解析为 66.7%；流程图直接给高细节裁图，准确率从 PDF 图文解析的 62.5% 提高到 100%，多用 311 tokens。',
        '- **本地 Qwen：正文用 Markdown；表格宁可多写字段名；短公式用单行表达式。** 正文换格式没提高准确率，都是 96.3%。表格逐行写字段名比数组写法多用 74 tokens，准确率从 59.3% 提高到 74.1%；短公式比 LaTeX 少用 21.7 tokens，准确率从 81.2% 提高到 91.7%。它不能直接看图或读 PDF，必须先提取内容；表格比较、公式推导和箭头方向仍需复核。',
        '',
        '- 文本格式均以文字／源码提交；图片链接不等于图片输入。¹ GPT 直接提交 PDF，两行正文 PDF 复用同一组 GPT 结果；DS 按行标注解析方式，流程图使用图文解析；本地 Qwen 不支持文件／图片输入。',
        '- 输入 tokens 含问题和提示；上表所有数值来自问答测试。² 自动图结构仅列下游阅读，每图另有 DS 提取成本：平均 637 输入＋425 输出 tokens；PDF 解析费另计。token 增减不等于费用增减。',
        '- 正文每格为 3 段材料×2 次读取，共 54 个可回答问题（24 项事实、30 项关系），另测 6 个缺失问题；表格为 54 题，公式／流程图为 48 题。正确率包含比较／推导题，已丢失的信息即使猜中也不计正确。',
        '- 样本为一篇英文论文及改写变体；正文关系题采用选择题，不代表开放式总结或长文理解能力。100% 仅表示本批题目全对。＊为同批样本追加测试，未做独立新样本验证。',
        '',
        '数据：[正文补测](experiments/prose_accuracy_20261116/README.md)、[表格／公式／图片测试](experiments/reader_accuracy_20261116/REPORT.md)。',
    ]
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    DOC.write_text(build(), encoding='utf-8')
    print(DOC)
