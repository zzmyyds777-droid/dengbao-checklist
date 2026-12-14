"""生成等保2.0二级自查清单（Markdown/CSV），并统计自查结果。"""
import argparse, csv, io, sys
from .data import ITEMS

def render_markdown(system=""):
    lines=[f"# 等保2.0二级自查清单{(' - '+system) if system else ''}","",
           "> 主题级自查工具，不替代正式等级测评。判定：符合 / 部分符合 / 不符合 / 不适用。",""]
    cur=None
    for code,domain,topic,point in ITEMS:
        if domain!=cur:
            cur=domain; lines += [f"## {domain}","", "| 编号 | 控制主题 | 自查要点 | 判定 | 证据/说明 |","|---|---|---|---|---|"]
        lines.append(f"| {code} | {topic} | {point} |  |  |")
    return "\n".join(lines)+"\n"

def render_csv():
    buf=io.StringIO(); w=csv.writer(buf)
    w.writerow(["编号","安全域","控制主题","自查要点","判定","证据/说明"])
    for code,domain,topic,point in ITEMS:
        w.writerow([code,domain,topic,point,"",""])
    return buf.getvalue()

def summarize(path):
    counts={}
    with open(path,encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            v=(row.get("判定") or "").strip() or "未判定"
            counts[v]=counts.get(v,0)+1
    total=sum(counts.values())
    ok=counts.get("符合",0)
    print(f"总计 {total} 项")
    for k,v in counts.items(): print(f"  {k}: {v}")
    if total: print(f"符合率: {ok/total:.1%}")

def main(argv=None):
    p=argparse.ArgumentParser(prog="dengbao-checklist",description="等保2.0二级自查清单生成器")
    sub=p.add_subparsers(dest="cmd",required=True)
    g=sub.add_parser("generate",help="生成自查清单")
    g.add_argument("--format",choices=["md","csv"],default="md")
    g.add_argument("--system",default="",help="系统名称")
    g.add_argument("-o","--output",help="输出文件，默认打印到终端")
    s=sub.add_parser("summary",help="统计填好的CSV清单")
    s.add_argument("file")
    a=p.parse_args(argv)
    if a.cmd=="generate":
        text=render_markdown(a.system) if a.format=="md" else render_csv()
        if a.output:
            open(a.output,"w",encoding="utf-8").write(text); print(f"已写入 {a.output}（{len(ITEMS)} 项）")
        else: sys.stdout.write(text)
    else:
        summarize(a.file)

if __name__=="__main__":
    main()
