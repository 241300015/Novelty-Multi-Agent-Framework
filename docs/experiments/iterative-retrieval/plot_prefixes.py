"""Produce the two matched execution-order contrasts from the frozen prefix table."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE=Path(__file__).resolve().parent
if __name__=="__main__":
    available={f.name for f in font_manager.fontManager.ttflist}
    plt.rcParams.update({"font.family":next((f for f in ("Noto Sans CJK SC","WenQuanYi Zen Hei","Noto Serif SC") if f in available),"sans-serif"),
                         "axes.spines.top":False,"axes.spines.right":False,"font.size":10,"axes.unicode_minus":False})
    values={}
    for line in (HERE/"feedback/results/aggregates.jsonl").read_text().splitlines():
        r=json.loads(line)
        if r["case"]=="all" and type(r["cap"]) is int:
            values[r["cohort"],r["model"],r["strategy"],r["cap"]]=(r["starts_positive"],r["starts"])
    fig,axes=plt.subplots(2,2,figsize=(9.3,6.7),sharex=True,sharey=True,layout="constrained")
    panels=[
        ("fixed","同一查询集合",("H1-strict-first","先三组"),("H1-broad-first","先两组")),
        ("system","同一份 F 计划",("FB6-original","每路线先查主式"),("FB6-new","先完成一条路线")),
    ]
    for row,(model,name) in enumerate([("luna","Luna"),("qwen","Qwen")]):
        for col,(cohort,title,*labels) in enumerate(panels):
            ax=axes[row,col]
            for (code,label),color,marker,style in zip(labels,["#17537e","#b74919"],["o","s"],["-","--"]):
                seq=[values[cohort,model,code,k] for k in range(1,13)]
                ax.plot(range(1,13),[v for v,n in seq],color=color,marker=marker,markersize=5 if style=="-" else 3,
                        linewidth=1.8,linestyle=style,label=label)
            ax.set_title(f"{name} · {title}（{seq[0][1]} 次启动）",loc="left",fontsize=12)
            ax.set(xlim=(.7,12.3),ylim=(-.4,12.6),xticks=[1,3,4,6,9,12],yticks=[0,3,6,9,12])
            ax.grid(axis="y",alpha=.23)
            ax.legend(frameon=False,loc="upper left" if row==1 else "lower right",fontsize=9)
    fig.supylabel("前 20 名至少含一篇相关论文的启动次数")
    fig.supxlabel("每次启动可用的累计查询次数")
    fig.savefig(HERE/"feedback-prefixes.png",dpi=170,bbox_inches="tight")
