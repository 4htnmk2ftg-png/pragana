from pathlib import Path
import sys
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/oml')
exec((Path(__file__).parent/'compare.py').read_text().split('def compare(a,b,universe):')[0])
ngmean=np.stack([X[:,ix].mean(axis=1) for ix in normal_groups]).max(axis=0)
mingmean=np.stack([X[:,ix].mean(axis=1) for ix in allgroups]).min(axis=0)
diff=mmin-nmax
rows=[]
for i in np.flatnonzero(mmin>=.5):
 rows.append(dict(gene=gene[i],malignant_min=float(mmin[i]),normal_max=float(nmax[i]),normal_pooled=float(npool[i]),delta=float(diff[i]),expression_delta=float(mingmean[i]-ngmean[i]),hpa_cell_max=float(np.nanmax(hv[i])) if hvalid[i] else None,hpa_tissue_max=float(np.nanmax(tv[i])) if tvalid[i] else None))
rows=sorted(rows,key=lambda r:(-r['delta'],-r['expression_delta'],r['gene']))
out=dict(top_by_threshold={str(q):[r for r in rows if r['malignant_min']>=q][:10] for q in [1,.95,.9,.8,.7,.5]})
(P/'tradeoff_results.json').write_text(json.dumps(out,indent=2));pd.DataFrame(rows).to_csv(P/'tradeoff_candidates.csv',index=False);print(json.dumps(out,indent=2))
