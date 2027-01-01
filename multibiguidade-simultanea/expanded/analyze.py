"""Recalcula os resultados a partir de pares.csv. Python 3.10+ e NumPy.
A reamostragem preserva as duas respostas de cada par. Não usa rede.
"""
from pathlib import Path
import csv, json
import numpy as np
from collections import Counter
ROOT=Path(__file__).resolve().parent
B=50000
def rcols():
    with open(ROOT/'pares.csv', encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    for x in rows:
        for k in list(x):
            if k not in ['fonte','simultanea_por']:x[k]=int(x[k])
        for k in ['D','S']:
            votes=[x[f'votos_{k}{j+1}'] for j in range(x['unidades'])]
            assert all(0<=v<=3 for v in votes)
            assert x['acertos_'+k]==sum(v>=2 for v in votes)
            assert x['erros_'+k]>=0 and 1<=x['palavras_'+k]<=35
    assert len(rows)==len({x['caso'] for x in rows})==1016
    return rows
def interval(ds,labels,seed):
    # Reamostrar blocos inteiros. O denominador é o total de pares sorteados.
    _,ind=np.unique(labels,return_inverse=True)
    totals=np.bincount(ind,weights=ds)
    counts=np.bincount(ind)
    rng=np.random.default_rng(seed); g=len(totals)
    out=np.zeros(B)
    for a in range(0,B,1000):
        ix=rng.integers(0,g,(min(B-a,1000),g),dtype=np.int32)
        out[a:a+len(ix)]=totals[ix].sum(axis=1)/counts[ix].sum(axis=1)
    return [float(y) for y in np.percentile(out,[2.5,97.5])]
def study(rows,with_boot=True):
    n=len(rows); t=sum(a['unidades'] for a in rows)
    g=[a['bloco'] for a in rows]
    r=dict(n=n,blocos=len(set(g)),total=t)
    for k in 'DS':
        h=np.array([a['acertos_'+k] for a in rows]);e=np.array([a['erros_'+k] for a in rows])
        units=np.array([a['unidades'] for a in rows])
        r[k]=dict(h=int(sum(h)),erros=int(sum(e)),saldo=int(sum(h-e)),omitidas=int(t-sum(h)),media=float((h-e).mean()),
                   cobertura=float(sum(h)/t),completas=int(sum((h==units)&(e==0))),multiplas=int(sum((h>=2)&(e==0))),
                   com_erro=int(sum(e>0)),palavras=float(np.mean([a['palavras_'+k] for a in rows])),
                   distribuicao=[int(sum(h==j)) for j in range(6)])
    r['multi_n']=sum(x['unidades']>=2 for x in rows)
    r['unanimidade']=sum(x[f'votos_{k}{j+1}'] in [0,3] for x in rows for k in 'DS' for j in range(x['unidades']))
    for weight in [0,1,2]:
        delta=np.array([x['acertos_S']-x['acertos_D']-weight*(x['erros_S']-x['erros_D']) for x in rows])
        p=dict(dif=int(sum(delta)),media=float(delta.mean()),S=int(sum(delta>0)),D=int(sum(delta<0)),empates=int(sum(delta==0)))
        if with_boot:
            p['ic']=interval(delta,g,60291)
            if weight==1:p['pares']=interval(delta,list(range(n)),71109)
        r[str(weight)]=p
    return r
def sets(rows):
    main=[a for a in rows if a['incluir']]
    novo=[a for a in main if a['fonte']!='original']
    base=[a for a in main if a['fonte']=='original'];orig={x['bloco'] for x in base}
    return dict(total=main,novos=novo,originais=base,sem_base=[x for x in novo if x['bloco'] not in orig],
                unico=[x for x in novo if x['unico']],recente=[x for x in novo if x['fonte']=='recente'],
                busca=[x for x in novo if x['fonte'] not in ['recente','original']],
                continuo=[x for x in novo if x['fonte']!='trechos_separados'],
                todos=rows,sim_X=[a for a in main if a['simultanea_por']=='X'],sim_Y=[a for a in main if a['simultanea_por']=='Y'],
                unitario=[a for a in main if a['unidades']==1],multi=[a for a in main if a['unidades']>=2],
                tres=[a for a in main if a['unidades']>=3],mesmo_tamanho=[a for a in main if abs(a['palavras_S']-a['palavras_D'])<=2])
if __name__=='__main__':
    r=rcols();groups=sets(r)
    out={k:study(a, k in ['total','novos','originais','sem_base','unico','continuo','todos']) for k,a in groups.items() if a}
    (ROOT/'resultados.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Recorte, pares, sentidos, acertos D/S, extrapolações D/S, diferença média, intervalo por blocos')
    for k,x in out.items():
        print(k,x['n'],x['total'],x['D']['h'],x['S']['h'],x['D']['erros'],x['S']['erros'],round(x['1']['media'],4),x['1'].get('ic',''))
