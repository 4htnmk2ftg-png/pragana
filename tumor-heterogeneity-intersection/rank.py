# Reuse identical data loading and cluster definition from comparison.
from pathlib import Path
import sys
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/oml')
exec((Path(__file__).parent/'compare.py').read_text().split('def compare(a,b,universe):')[0])
from scipy.stats import wilcoxon
# actual patients, groups and data; no inference of protein selectivity
gids=np.flatnonzero(mmin==1)
sel=np.flatnonzero(np.isin(patient,list(perpatient))&(mal==2))
# max normal prevalence / abundance by group
ngmean=np.stack([X[:,ix].mean(axis=1) for ix in normal_groups]).max(axis=0)
malmean=X[:,sel].mean(axis=1)
mingmean=np.stack([X[:,ix].mean(axis=1) for ix in allgroups]).min(axis=0)
rows=[]
for i in gids:
 rows.append(dict(gene=gene[i],malignant_min_prevalence=float(mmin[i]),normal_max_prevalence=float(nmax[i]),normal_pooled_prevalence=float(npool[i]),normal_min_prevalence=float(nmin[i]),mal_mean_processed=float(malmean[i]),mal_min_group_mean_processed=float(mingmean[i]),normal_max_group_mean_processed=float(ngmean[i]),difference_processed=float(mingmean[i]-ngmean[i]),hpa_cell_max=float(np.nanmax(hv[i])) if np.isfinite(hv[i]).any() else None,hpa_tissue_max=float(np.nanmax(tv[i])) if np.isfinite(tv[i]).any() else None,hpa_cell_complete=bool(hvalid[i]),hpa_tissue_complete=bool(tvalid[i]),hpa_cell_fraction_ge1=float(hfrac[i]) if hvalid[i] else None))
rows=sorted(rows,key=lambda r:(r['normal_max_prevalence'],-r['difference_processed'],r['gene']))
# Test intrinsic point: leave one patient out, compare ranking by min detection vs pooled detection with both using same deterministic tie breakers.
# Training ranking is independent of held out malignant data. Clustering per patient uses its own cells only.
loo=[]
for p, test_min in perpatient.items():
 tr=np.flatnonzero(np.isin(patient,[x for x in perpatient if x!=p])&(mal==2))
 tr_min=np.min(np.stack([v for k,v in perpatient.items() if k!=p]),axis=0)
 tr_mean=frac(tr)
 # Ranking by worst group vs pooled. Tie break equally using other criterion would favor one; use same gene-name ordering.
 # Matching prevalence primary, average processed expression tie break for both.
 tr_ab=X[:,tr].mean(axis=1)
 rank_i=np.lexsort((gene,-tr_ab,-tr_min))
 rank_p=np.lexsort((gene,-tr_ab,-tr_mean))
 for k in [16,50,100,172]:
  a,b=rank_i[:k],rank_p[:k]
  loo.append(dict(patient=p,k=k,intersection_avg=float(test_min[a].mean()),pooled_avg=float(test_min[b].mean()),intersection_all_detected=float((test_min[a]==1).mean()),pooled_all_detected=float((test_min[b]==1).mean()),intersection_ge80=float((test_min[a]>=.8).mean()),pooled_ge80=float((test_min[b]>=.8).mean()),overlap=int(np.intersect1d(a,b).size)))
summ=[]
for k in [16,50,100,172]:
 group=[r for r in loo if r['k']==k]
 r={'k':k}
 for key in ['intersection_avg','pooled_avg','intersection_all_detected','pooled_all_detected','intersection_ge80','pooled_ge80','overlap']:r[key]=float(np.mean([x[key] for x in group]))
 a=[x['intersection_avg'] for x in group];b=[x['pooled_avg'] for x in group];r['wins']=sum(x>y for x,y in zip(a,b));r['ties']=sum(x==y for x,y in zip(a,b));r['wilcoxon_two_sided']=float(wilcoxon(a,b).pvalue) if any(x!=y for x,y in zip(a,b)) else 1.
 summ.append(r)
out={'genes':rows,'loo':loo,'summary':summ}
(P/'rank_results.json').write_text(json.dumps(out,indent=2));pd.DataFrame(rows).to_csv(P/'rank_candidates.csv',index=False);print(json.dumps({'genes':rows,'summary':summ},indent=2))
