import gzip,json,sys
from pathlib import Path
import numpy as np,pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/oml')
with gzip.open(P/'GSE72056.txt.gz','rt') as f:
 cell=np.array(next(f).rstrip().split('\t')[1:]); patient=np.array(next(f).rstrip().split('\t')[1:])
 mal=np.array(next(f).rstrip().split('\t')[1:],dtype=int); normal=np.array(next(f).rstrip().split('\t')[1:],dtype=int)
 gene=[]; expr=[]
 for line in f:
  g,v=line.split('\t',1);gene.append(g);expr.append(np.fromstring(v,sep='\t',dtype=np.float32))
X=np.stack(expr);del expr
gene=np.array(gene);uniq=~pd.Index(gene).duplicated(keep=False);X=X[uniq];gene=gene[uniq]
def frac(ix):return (X[:,ix]>0).mean(axis=1)
normal_groups=[np.flatnonzero((mal==1)&(normal==t)) for t in np.unique(normal[mal==1])]
npres=np.stack([frac(ix) for ix in normal_groups]); nmin=npres.min(axis=0);nmax=npres.max(axis=0)
allgroups=[]; perpatient={}
for p in sorted(np.unique(patient),key=int):
 ids=np.flatnonzero((patient==p)&(mal==2))
 if len(ids)<40:continue
 A=X[:,ids].T;hi=np.argsort(A.var(axis=0))[-500:];low=PCA(n_components=min(15,len(ids)-1),random_state=123).fit_transform(A[:,hi])
 for k in (3,2):
  cl=KMeans(n_clusters=k,random_state=123,n_init=20).fit_predict(low)
  if min(np.bincount(cl))>=10:break
 else:continue
 groups=[ids[cl==j] for j in range(k)];allgroups+=groups; perpatient[p]=np.stack([frac(ix) for ix in groups]).min(axis=0)
mmin=np.stack([frac(ix) for ix in allgroups]).min(axis=0)
# Also compare all malignant vs all nonmalignant pooled, rather than giving small groups equal power.
mpool=frac(np.flatnonzero(mal==2));npool=frac(np.flatnonzero(mal==1))
def atlas(fn,unit,group):
 a=pd.read_csv(P/fn,sep='\t',compression='zip',usecols=['Gene name',group,unit]).dropna()
 b=a.groupby(['Gene name',group])[unit].max().unstack()
 b=b.reindex(gene)
 vals=b.to_numpy()
 valid=np.isfinite(vals).all(axis=1)
 return vals,valid,b.columns.tolist()
hv,hvalid,hcols=atlas('hpa_cell.zip','nCPM','Cell type')
tv,tvalid,tcols=atlas('hpa_tissue.zip','nTPM','Tissue')
print('atlas full records',hvalid.sum(),tvalid.sum(),'groups',len(hcols),len(tcols),flush=True)
common=hvalid&tvalid
hfrac=(hv>=1).mean(axis=1);tfrac=(tv>=1).mean(axis=1)
hun=(hv>=1).any(axis=1);tun=(tv>=1).any(axis=1)
def compare(a,b,universe):
 a=a&universe;b=b&universe
 union=(a|b).sum();inter=(a&b).sum()
 return dict(malignant=int(a.sum()),healthy=int(b.sum()),shared=int(inter),malignant_minus_healthy=int((a&~b).sum()),healthy_minus_malignant=int((b&~a).sum()),jaccard=float(inter/union) if union else None)
out={'genes':len(gene),'groups':len(allgroups),'normal_groups':len(normal_groups),'atlas_full_cells':int(hvalid.sum()),'atlas_full_tissues':int(tvalid.sum()),'atlas_common':int(common.sum()),'local':[],'atlas':[],'pooled':[]}
for q in (1,.95,.9,.8,.7,.5):
 a=mmin>=q
 loc=compare(a,nmin>=q,np.ones(len(gene),bool))
 loc.update(q=q,malignant_minus_normal_union=int((a&(nmax==0)).sum()),malignant_normal_max_le5pct=int((a&(nmax<=.05)).sum()))
 out['local'].append(loc)
 po=compare(mpool>=q,npool>=q,np.ones(len(gene),bool));po.update(q=q);out['pooled'].append(po)
 # Atlas intersection: >=1 in every cell type / tissue, or in fraction q of types, not individual cells.
 ac=compare(a,hfrac>=q,common);at=compare(a,tfrac>=q,common)
 ac.update(q=q,malignant_minus_healthy_union=int((a&common&~hun).sum()))
 at.update(q=q,malignant_minus_healthy_union=int((a&common&~tun).sum()))
 out['atlas'].append(dict(q=q,cell_types=ac,tissues=at,absent_in_both=int((a&common&~hun&~tun).sum()),malignant_not_mappable=int((a&~common).sum())))
out['perpatient']=[]
for p,pm in perpatient.items():
 for q in (1,.8,.5):
  a=pm>=q
  loc=compare(a,nmin>=q,np.ones(len(gene),bool))
  ac=compare(a,hfrac>=q,common)
  out['perpatient'].append(dict(patient=p,q=q,local=loc,atlas_cells=ac,absent_all_normal_types_and_tissues=int((a&common&~hun&~tun).sum()),absent_all_normal_types_and_tissues_local_le5pct=int((a&common&~hun&~tun&(nmax<=.05)).sum())))
print(json.dumps(out,indent=2));(P/'compare_results.json').write_text(json.dumps(out,indent=2))
