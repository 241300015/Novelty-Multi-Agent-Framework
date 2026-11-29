"""Manual alignment of executed deferred groups with route purposes, independent of receipt status."""
import argparse
from check_judgments import EX, HERE, READ, save

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--show',type=int,nargs=2)
    p.add_argument('--rate',nargs=2)
    args=p.parse_args()
    out=HERE/'check-alignment.json'
    arr=READ(out) if out.exists() else []
    idx={(a['case'],a['level'],a['condition']):a for a in arr}
    active=set()
    for f in READ(EX/'index.json'):
        run=READ(HERE/f)
        for route in run['routes']:
            for q in route['queries']:
                for group in q['check_indices']:
                    cond=' OR '.join(route['groups'][group])
                    key=(run['case'],route['level'],cond)
                    active.add(key)
                    if key not in idx:
                        idx[key]=dict(case=key[0],level=key[1],condition=cond,purposes=[],fit=None)
                    if route['purpose'] not in idx[key]['purposes']:idx[key]['purposes'].append(route['purpose'])
    for k,a in idx.items():a["executed"]=k in active
    done={(a['case'],a['level'],a['condition']) for a in arr}
    arr += [idx[k] for k in sorted(set(idx)-done)]
    if args.rate:
        n,codes=args.rate
        for j,code in enumerate(codes.replace(' ',''),int(n)-1):
            arr[j]['fit']={'f':'specific_fit','b':'broad_context','m':'mixed_roles','o':'off_purpose'}[code]
    if args.show:
        for n,a in enumerate(arr,1):
            if args.show[0]<=n<=args.show[1]:
                print(n,a['case'],a['level'],a['condition'],'|',' / '.join(a['purposes'])[:360])
    save(out,arr)
    print(sum(bool(a['fit']) for a in arr),'graded /',len(arr))
if __name__=='__main__':main()
