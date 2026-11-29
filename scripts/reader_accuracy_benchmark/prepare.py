"""Controlled reading-accuracy fixtures. No application/workflow imports or LLM calls."""
from __future__ import annotations

import argparse
import copy
import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts/token_format_benchmark'))
from scripts.token_format_benchmark.common import canonical, sha, utcnow, write_json
from scripts.token_format_benchmark.prepare import to_html, to_tex, to_xml, render_pdf

SOURCE = ROOT / 'outputs/token-formats-20261116'
DEFAULT_OUT = ROOT / 'outputs/reader-accuracy-20261116'


def table_questions(table):
    rows=table['rows'];names=[r[0] for r in rows]
    nums=[[float(v.rstrip('%')) for v in r[2:]] for r in rows]
    questions=[
        ('T1',f'What is {names[0]}\'s GSM8K+Python score?',nums[0][0]),
        ('T2',f'What is {names[1]}\'s miniF2F-valid score?',nums[1][2]),
        ('T3',f'What is {names[2]}\'s miniF2F-test score?',nums[2][3]),
        ('T4',f'What is {names[3]}\'s MATH+Python score?',nums[3][1]),
        ('T5',f'What is {names[2]}\'s GSM8K+Python score?',nums[2][0]),
        ('T6','Which model has the highest MATH+Python score? Return its exact name.',names[max(range(4),key=lambda i:nums[i][1])]),
        ('T7',f'Compute {names[3]} MATH+Python minus {names[0]} MATH+Python, in percentage points.',round(nums[3][1]-nums[0][1],6)),
        ('T8','List all four model names in descending order of GSM8K+Python score.',[names[i] for i in sorted(range(4),key=lambda i:nums[i][0],reverse=True)]),
        ('T9',f'Compute {names[0]} miniF2F-valid minus its miniF2F-test, in percentage points.',round(nums[0][2]-nums[0][3],6)),
        ('T10',f'What is the MATH+Python score for the 13B version of {names[0]}? Return null if absent.',None),
    ]
    return [{'id':k,'question':q,'answer':a,'type':'number' if isinstance(a,(int,float)) else 'ordered_list' if isinstance(a,list) else 'missing' if a is None else 'string'} for k,q,a in questions]


def formula_data(index):
    settings=[('minus','beta','theta','ref','<=','<'),('plus','alpha','ref','theta','<','<='),('minus','gamma','new','old','<=','<=')]
    sign,coef,num,den,reward_rel,policy_rel=settings[index]
    symbol='-' if sign=='minus' else '+'
    rel=lambda x:r'\leq ' if x=='<=' else '<'
    policy=lambda p:rf'\pi_{{{p if p!="theta" else chr(92)+"theta"}}}(o_{{t}}|q,o_{{{rel(policy_rel)}t}})'
    tex=rf'r_{{t}}=r_{{\varphi}}(q,o_{{{rel(reward_rel)}t}}){symbol}\{coef}\log\frac{{{policy(num)}}}{{{policy(den)}}}'
    linear=f'r_t = reward_phi(q, o_{reward_rel}t) {symbol} {coef} * log(policy_{num}(o_t | q, o_{policy_rel}t) / policy_{den}(o_t | q, o_{policy_rel}t))'
    def pol(p):
        return f'<mrow><msub><mi>π</mi><mi>{"θ" if p=="theta" else p}</mi></msub><mo>(</mo><msub><mi>o</mi><mi>t</mi></msub><mo>|</mo><mi>q</mi><mo>,</mo><msub><mi>o</mi><mrow><mo>{html.escape(policy_rel.replace("<=","≤"))}</mo><mi>t</mi></mrow></msub><mo>)</mo></mrow>'
    mathml=f'<math xmlns="http://www.w3.org/1998/Math/MathML" display="block"><mrow><msub><mi>r</mi><mi>t</mi></msub><mo>=</mo><msub><mi>r</mi><mi>φ</mi></msub><mo>(</mo><mi>q</mi><mo>,</mo><msub><mi>o</mi><mrow><mo>{html.escape(reward_rel.replace("<=","≤"))}</mo><mi>t</mi></mrow></msub><mo>)</mo><mo>{symbol}</mo><mi>{dict(beta="β",alpha="α",gamma="γ")[coef]}</mi><mi>log</mi><mfrac>{pol(num)}{pol(den)}</mfrac></mrow></math>'
    qs=[('F1','Is the correction term added to or subtracted from the reward term? Answer plus or minus.',sign),('F2','Which policy is in the numerator of the ratio? Return only the subscript name: theta, ref, new, or old.',num),('F3','Which policy is in the denominator? Return only its subscript name.',den),('F4','In the reward term, does the prefix include position t? Return the written relation, < or <=.',reward_rel),('F5','In the policy conditioning prefix, return the written relation, < or <=.',policy_rel),('F6','What is the coefficient directly multiplying log? Return its Greek letter name in English.',coef),('F7','When that coefficient is zero, what remains? Return reward_term, correction_term, or zero.','reward_term'),('F8','If numerator and denominator probabilities are equal and nonzero, what is the value of the logarithm?',0),('F9','What numeric value is assigned to the coefficient? Return null if no value is given.',None)]
    questions=[{'id':k,'question':q,'answer':a,'type':'number' if isinstance(a,(int,float)) else 'missing' if a is None else 'string'} for k,q,a in qs]
    return tex,linear,mathml,questions


def graph_data(index):
    settings=[(40,'FastText','Math Seed','Math Corpus',[1,2,3,4],[2,4]),(73,'HashBloom','Thermo Seed','Thermo Corpus',[1,4,2,3],[1,2]),(17,'TokenRank','Astro Seed','Astro Corpus',[1,3,4,2],[3,4])]
    count,model,seed,output,order,dashed=settings[index]
    labels=[f'Train a {model} Model','Recall Related Webpages\nFrom Common Crawl','Discover Related Domains','Annotate Related URL Paths\nFrom Labelers']
    nodes=[{'id':f'stage{stage}','stage':stage,'text':f'{stage}. '+label} for stage,label in zip(order,labels)]
    nodes.extend([{'id':'seed','stage':None,'text':seed},{'id':'output','stage':None,'text':output},{'id':'corpus','stage':None,'text':f'Deduplicated Common Crawl\n{count}B HTML pages'}])
    chain=['seed',f'stage{order[0]}',f'stage{order[1]}','output',f'stage{order[2]}',f'stage{order[3]}','seed']
    edges=[{'from':a,'to':b,'style':'solid'} for a,b in zip(chain,chain[1:])]+[{'from':'corpus','to':f'stage{s}','style':'dashed'} for s in dashed]
    graph={'nodes':nodes,'edges':edges,'texts':[n['text'] for n in nodes]}
    qs=[('I1','How many numbered stages are visible?',4),('I2','Which classifier is trained at stage 1? Return only its name.',model),('I3','How many billions of HTML pages are shown for the central corpus? Return the number in billions.',count),('I4','What is the label of the left seed?',seed),('I5','What is the label of the right output corpus?',output),('I6','Which numbered stages receive dashed arrows from the central corpus? Return their numbers as an ascending array.',sorted(dashed)),('I7','Which numbered stage sends a solid arrow directly into the URL-path annotation stage?',order[2]),('I8','What is the stage number of URL-path annotation?',order[3]),('I9','How many GPUs were used? Return null if not shown.',None)]
    questions=[{'id':k,'question':q,'answer':a,'type':'number' if isinstance(a,(int,float)) else 'ordered_list' if isinstance(a,list) else 'missing' if a is None else 'string'} for k,q,a in qs]
    return graph,questions,order


def draw_graph(graph,order,path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
    fig,ax=plt.subplots(figsize=(12,5));ax.set(xlim=(0,12),ylim=(0,5));ax.axis('off')
    positions={f'stage{s}':p for s,p in zip(order,[(3.0,4.2),(9.0,4.2),(9.0,.8),(3.0,.8)])}
    positions.update(seed=(.9,2.5),output=(11.1,2.5),corpus=(6,2.5))
    patches={}
    for node in graph['nodes']:
        x,y=positions[node['id']]
        width=3.5 if node['stage'] is not None or node['id']=='corpus' else 1.25
        patch=FancyBboxPatch((x-width/2,y-.38),width,.76,boxstyle='round,pad=0.08',facecolor='white',edgecolor='#345' if node['stage'] is not None else 'none',zorder=2)
        ax.add_patch(patch);patches[node['id']]=patch
    for edge in graph['edges']:
        a=positions[edge['from']];b=positions[edge['to']]
        ax.add_patch(FancyArrowPatch(a,b,patchA=patches[edge['from']],patchB=patches[edge['to']],arrowstyle='-|>',mutation_scale=16,linewidth=1.8,color='#777' if edge['style']=='dashed' else '#111',linestyle='--' if edge['style']=='dashed' else '-',shrinkA=2,shrinkB=4,zorder=3))
    for node in graph['nodes']:
        x,y=positions[node['id']]
        text=node['text'].replace(' Webpages','\nWebpages').replace(' Related Domains','\nRelated Domains')
        if node['id'] in ['seed','output']:text=text.replace(' ','\n')
        ax.text(x,y,text,ha='center',va='center',fontsize=11.5,zorder=3,bbox={'facecolor':'white','edgecolor':'none','pad':2})
    fig.savefig(path,dpi=150,bbox_inches='tight',pad_inches=.12);plt.close(fig)


def prepare(out):
    import pymupdf
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    if (out/'manifest.json').exists():raise RuntimeError('Dataset exists; use a new directory')
    out.mkdir(parents=True,exist_ok=True)
    original_table=json.loads((SOURCE/'samples/table.blocks.json').read_text())[0]
    manifest={'schema_version':1,'prepared_at':utcnow(),'source_run':str(SOURCE),'source_manifest_sha256':sha((SOURCE/'manifest.json').read_bytes()),'cases':{},'repeats':2,'source':'arxiv:2402.03300v1; original source plus explicit synthetic counterfactuals','oracle_description_is_not_automatic_ocr':True}
    for kind in ['table','formula','image']:
        for index in range(3):
            case_id=f'{kind}_{index}';folder=out/'cases'/case_id;(folder/'assets').mkdir(parents=True)
            if kind=='table':
                table=copy.deepcopy(original_table)
                if index:
                    numbers=[[[71.3,42.6,11.8,10.2],[88.4,55.1,43.7,44.5],[56.2,78.9,52.0,39.6],[62.1,34.4,64.2,53.7]],[[18.4,82.7,34.8,36.1],[76.2,21.4,77.3,66.2],[48.9,39.5,10.6,12.1],[90.3,61.8,43.2,32.9]]][index-1]
                    names=[['Model-R4','Model-K7','Model-P2','Model-T9'],['Model-Z5','Model-H8','Model-C3','Model-V6']][index-1]
                    table['rows']=[[name,'7B',*[f'{n:.1f}%' for n in row]] for name,row in zip(names,numbers)]
                    table['caption']='Controlled benchmark table. Scores are percentages.'
                blocks=[table];questions=table_questions(table)
            elif kind=='formula':
                tex,linear,mathml,questions=formula_data(index)
                blocks=[{'type':'paragraph','text':'Displayed reward relation:'},{'type':'formula','latex':tex}]
                (folder/'linear.txt').write_text(linear);(folder/'mathml.xml').write_text(mathml)
                fig=plt.figure(figsize=(8,1));fig.text(.02,.38,'$'+tex+'$',fontsize=16)
                fig.savefig(folder/'assets/equation.png',dpi=180,bbox_inches='tight',pad_inches=.15);plt.close(fig)
            else:
                graph,questions,order=graph_data(index)
                if index==0:shutil.copyfile(SOURCE/'assets/pipeline.png',folder/'assets/diagram.png')
                else:draw_graph(graph,order,folder/'assets/diagram.png')
                write_json(folder/'oracle_graph.json',graph)
                caption='An iterative web-page collection pipeline.'
                blocks=[{'type':'image','src':'assets/diagram.png','caption':caption}]
            write_json(folder/'blocks.json',blocks)
            formats={'markdown':canonical(blocks),'json_compact':json.dumps({'blocks':blocks},ensure_ascii=False,separators=(',',':')),'html':to_html(blocks),'latex':to_tex(blocks),'xml':to_xml(blocks)}
            if kind=='table':formats['tsv']=table['caption']+'\n'+'\n'.join('\t'.join(r) for r in [table['headers'],*table['rows']])+'\n'
            if kind=='formula':formats['latex']='$$\n'+tex+'\n$$'
            if kind=='image':formats['caption_only']=canonical(blocks)
            for name,text in formats.items():(folder/(name+'.txt')).write_text(text)
            pages=render_pdf(blocks,folder/'document.pdf',folder)
            assert pages==1,case_id
            doc=pymupdf.open(folder/'document.pdf');page=doc[0]
            (folder/'pdf_text.txt').write_text(page.get_text(sort=True))
            page.get_pixmap(dpi=120).save(folder/'page.png')
            bbox=pymupdf.Rect()
            for block in page.get_text('dict')['blocks']:bbox|=pymupdf.Rect(block['bbox'])
            bbox=pymupdf.Rect(bbox.x0-5,bbox.y0-5,bbox.x1+5,bbox.y1+5)&page.rect
            page.get_pixmap(dpi=150,clip=bbox).save(folder/'crop.png');doc.close()
            if kind=='formula':shutil.copyfile(folder/'assets/equation.png',folder/'crop.png')
            if kind=='image':shutil.copyfile(folder/'assets/diagram.png',folder/'crop.png')
            if kind=='table':representations=['markdown','tsv','json_compact','html','pdf_text','crop_low','crop_high','native_pdf','no_document']
            elif kind=='formula':representations=['latex','linear','mathml','pdf_text','crop_low','crop_high','native_pdf','no_document']
            else:representations=['caption_only','oracle_graph','auto_transcript','auto_graph','crop_low','crop_high','page_low','page_high','native_pdf','no_document']
            record={'id':case_id,'kind':kind,'variant':'source' if index==0 else 'counterfactual','folder':str(folder.relative_to(out)),'representations':representations,'questions':questions,'source_answerable':[q['id'] for q in questions if q['answer'] is not None],'files':{str(p.relative_to(folder)):sha(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}}
            manifest['cases'][case_id]=record
    write_json(out/'manifest.json',manifest)
    print(json.dumps({'cases':len(manifest['cases']),'questions':sum(len(c['questions']) for c in manifest['cases'].values()),'out':str(out)}))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DEFAULT_OUT);prepare(p.parse_args().out)
