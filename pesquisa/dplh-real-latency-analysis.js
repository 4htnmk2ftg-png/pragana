// Node.js: node dplh-real-latency-analysis.js time_to_first_spike.csv layer_info.csv
// Files from AllenInstitute/neuropixels_platform_paper/data/
const fs=require('node:fs');
const read=f=>fs.readFileSync(f,'utf8').trimEnd().split(/\r?\n/).slice(1).map(l=>l.split(','));
const lat=read(process.argv[2]),layers=read(process.argv[3]);
const L=new Map(layers.map(([id,d,k])=>[id,Number(k)]));
const S=[],D=[],all=[];let sj=0,dj=0,unmatched=0,missing=0;
for(const [id,x] of lat){const k=L.get(id);if(k===undefined)unmatched++;if(k>=2&&k<=4)sj++;else if(k>=5&&k<=6)dj++;if(x===undefined||x.trim()===''){missing++;continue;}const v=Number(x)*1000;if(!Number.isFinite(v))throw Error('Invalid latency');all.push(v);if(k>=2&&k<=4)S.push(v);else if(k>=5&&k<=6)D.push(v);}
for(const a of [all,S,D])a.sort((a,b)=>a-b);
const q=(a,p)=>{const j=(a.length-1)*p,i=Math.floor(j);return a[i]+(a[Math.ceil(j)]-a[i])*(j-i)};
const stats=a=>({n:a.length,mean:a.reduce((s,v)=>s+v,0)/a.length,q25:q(a,.25),median:q(a,.5),q75:q(a,.75),min:a[0],max:a.at(-1)});
const cdf=(a,t)=>{let lo=0,hi=a.length;while(lo<hi){const m=(lo+hi)>>1;if(a[m]<=t)lo=m+1;else hi=m;}return lo/a.length;};
const grid=Array.from({length:171},(_,i)=>30+i),diff=grid.map(t=>[t,cdf(S,t)-cdf(D,t)]);
const fits=Array.from({length:61},(_,i)=>i-30).map(delta=>({delta,mse:grid.reduce((s,t)=>s+(cdf(D,t)-cdf(S,t-delta))**2,0)/grid.length})).sort((a,b)=>a.mse-b.mse);
console.log(JSON.stringify({totalRows:lat.length,uniqueIds:new Set(lat.map(x=>x[0])).size,missing,unmatched,totalSuperficial:sj,totalDeep:dj,all:stats(all),superficial:stats(S),deep:stats(D),quantileDifferences:[.1,.25,.5,.75,.9].map(p=>({p,superficial:q(S,p),deep:q(D,p),deepMinusSuperficial:q(D,p)-q(S,p)})),cdf:[40,50,60,70,80,90,100,110,120,130,150,200].map(t=>({t,superficial:cdf(S,t),deep:cdf(D,t),difference:cdf(S,t)-cdf(D,t)})),min:diff.reduce((a,b)=>a[1]<b[1]?a:b),max:diff.reduce((a,b)=>a[1]>b[1]?a:b),bestShift:fits[0],zeroShift:fits.find(x=>x.delta===0)},null,2));