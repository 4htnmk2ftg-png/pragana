import gzip, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from scipy.stats import binomtest
import sys
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/oml')
with gzip.open(P/'GSE72056.txt.gz','rt') as f:
    cell=np.array(next(f).rstrip().split('\t')[1:])
    patient=np.array(next(f).rstrip().split('\t')[1:])
    mal=np.array(next(f).rstrip().split('\t')[1:],dtype=int)
    normal=np.array(next(f).rstrip().split('\t')[1:],dtype=int)
    genes=[]; expr=[]
    for line in f:
        g,v=line.split('\t',1)
        genes.append(g); expr.append(np.fromstring(v,sep='\t',dtype=np.float32))
X=np.stack(expr); del expr
gene=np.array(genes)
uniq=~pd.Index(gene).duplicated(keep=False)
# ambiguous duplicate symbols excluded conservatively
X=X[uniq,:]; gene=gene[uniq]
n=gene.size
print('Loaded:',X.shape, 'malignant:',sum(mal==2), 'nonmalignant:',sum(mal==1),flush=True)
def atlas_max(fn, unit, group):
    a=pd.read_csv(P/fn,sep='\t',compression='zip',usecols=['Gene name',group,unit])
    a=a.dropna(subset=['Gene name',unit])
    v=a.groupby('Gene name')[unit].max()
    num=a[group].nunique()
    return pd.Series(gene).map(v).to_numpy(),num
hpa,nt=atlas_max('hpa_tissue.zip','nTPM','Tissue')
if (P/'hpa_cell.zip').exists():
    hc,nc=atlas_max('hpa_cell.zip','nCPM','Cell type')
else:
    hc=np.full(n,np.nan);nc=0
# detection defined as >0 in original processed expression scale, no cross-platform numeric subtraction
normal_groups=[np.flatnonzero((mal==1)&(normal==t)) for t in np.unique(normal[mal==1])]
normal_groups=[g for g in normal_groups if len(g)>0]
def frac(ix,cut=0): return (X[:,ix]>cut).mean(axis=1)
normal_max=np.max(np.stack([frac(ix) for ix in normal_groups]),axis=0)
normal_all=frac(np.flatnonzero(mal==1))
atlas_ok=np.isfinite(hpa)&np.isfinite(hc)
atlas_strict=atlas_ok&(hpa<1)&(hc<1)
atlas_zero=atlas_ok&(hpa==0)&(hc==0)
hpa_only=np.isfinite(hpa)&(hpa<1)
print('Atlas mapped', int(np.isfinite(hpa).sum()),int(np.isfinite(hc).sum()),'groups',nt,nc,flush=True)

# Within each patient: define transcriptional clusters from the 500 most variable genes; 
# 3 groups if each contains >=10 cells, else 2 groups; skip tiny clusters.
results=[]; metrics=[]; all_groups=[]
all_cluster=0
for p in sorted(np.unique(patient),key=int):
    ids=np.flatnonzero((patient==p)&(mal==2))
    if len(ids)<40: continue
    A=X[:,ids].T
    hi=np.argsort(A.var(axis=0))[-500:]
    low=PCA(n_components=min(15,len(ids)-1),random_state=123).fit_transform(A[:,hi])
    for k in (3,2):
        cl=KMeans(n_clusters=k,random_state=123,n_init=20).fit_predict(low)
        if min(np.bincount(cl))>=10: break
    else:
        print('skipped tiny clusters',p, np.bincount(cl),flush=True); continue
    groups=[ids[cl==j] for j in range(k)]
    all_groups+=groups; all_cluster+=k
    prop=np.stack([frac(ix) for ix in groups])
    minimum=prop.min(axis=0)
    bulk=frac(ids)
    counts={}
    for coverage in [1,.95,.9,.8,.7,.5]:
        a=minimum>=coverage
        b=a&(normal_max<=.05)
        c=b&hpa_only
        d=b&atlas_strict
        e=b&atlas_zero
        counts[str(coverage)]=dict(intersection=int(a.sum()),local_normal=int(b.sum()),tissue_atlas=int(c.sum()),both_atlas=int(d.sum()),zero_atlas=int(e.sum()))
    # training/validation split within each cluster (descriptive internal robustness only)
    rng=np.random.default_rng(123)
    train=[]; test=[]
    for ix in groups:
        tmp=rng.permutation(ix); nt1=int(.7*len(ix));train.append(tmp[:nt1]);test.append(tmp[nt1:])
    tr=np.min(np.stack([frac(ix) for ix in train]),axis=0)
    te=np.min(np.stack([frac(ix) for ix in test]),axis=0)
    train_mask=(tr>=.8)&(normal_max<=.05)&atlas_strict
    test_mask=train_mask&(te>=.8)
    results.append(dict(patient=p,cells=len(ids),groups=[len(g) for g in groups],counts=counts,internal_holdout={'train':int(train_mask.sum()),'replicated':int(test_mask.sum())}))
    for i in np.flatnonzero((minimum>=.5)&(normal_max<=.05)&hpa_only):
        metrics.append(dict(patient=p,gene=gene[i],min_cluster_prevalence=round(float(minimum[i]),6),all_tumor_prevalence=round(float(bulk[i]),6),max_TME_normal_prevalence=round(float(normal_max[i]),6),max_HPA_tissue_nTPM=float(hpa[i]),max_HPA_cell_nCPM=float(hc[i]) if np.isfinite(hc[i]) else None))
    print('patient',p,'cells',len(ids),'groups',[len(g) for g in groups], 'at .8',counts['0.8'],flush=True)
# pan-patient group-level intersection diagnostic
mn=np.min(np.stack([frac(ix) for ix in all_groups]),axis=0)
shared=[]
for t in [1,.95,.9,.8,.7,.5]:
    a=mn>=t;b=a&(normal_max<=.05);c=b&hpa_only;d=b&atlas_strict
    shared.append(dict(coverage=t,intersection=int(a.sum()),normal_tme=int(b.sum()),atlas_tissue=int(c.sum()),both_atlas=int(d.sum())))
out=dict(dataset='GSE72056 processed matrix',total_cells=len(cell),patients=int(len(np.unique(patient))),malignant_cells=int((mal==2).sum()),normal_cells=int((mal==1).sum()),unresolved=int((mal==0).sum()),unique_gene_rows=n,tissue_types=nt,normal_cell_types=nc,atlas_overlap_tissue=int(np.isfinite(hpa).sum()),atlas_overlap_both=int(atlas_ok.sum()),eligible_patients=len(results),eligible_malignant_cells=sum(r['cells'] for r in results),total_clusters=all_cluster,normal_tme_group_sizes=[len(x) for x in normal_groups],patient_results=results,shared=shared,metrics=metrics)
(P/'results.json').write_text(json.dumps(out,indent=2))
pd.DataFrame(metrics).to_csv(P/'candidate_screen.csv',index=False)
print(json.dumps({k:v for k,v in out.items() if k not in ['patient_results','metrics']},indent=2))
print('candidate rows',len(metrics))
