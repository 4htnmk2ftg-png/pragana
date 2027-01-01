function simulate() {
  let state=20270101;
  const rng=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return (state+0.5)/4294967296;};
  const binomial=(n,p)=>{let k=0;for(let i=0;i<n;i++)if(rng()<p)k++;return k;};
  const M=1000, delta=20, tauP=20, trials=2000;
  const rows=[];
  for(const tauD of [20,15,30])for(const t of [25,40,60,100,140]){
    const p=1-Math.exp(-t/tauP),q=1-Math.exp(-(t-delta)/tauD);
    let n=0,sum=0,sq=0,csum=0,csq=0,invalid=0;
    for(let i=0;i<trials;i++){
      const P=binomial(M,p),D=binomial(M,q);
      if(P===M||D===M){invalid++;continue;}
      const estimate=tauP*Math.log((M-D)/(M-P));
      const corrected=-tauP*Math.log((M-P)/M)+tauD*Math.log((M-D)/M);n++;sum+=estimate;sq+=(estimate-delta)**2;csum+=corrected;csq+=(corrected-delta)**2;
    }
    rows.push({tauD,t,expected_model_estimate_ms:+(tauP*Math.log((1-q)/(1-p))).toFixed(2),mean_ms:n?+(sum/n).toFixed(2):null,rmse_ms:n?+Math.sqrt(sq/n).toFixed(2):null,calibrated_mean_ms:n?+(csum/n).toFixed(2):null,calibrated_rmse_ms:n?+Math.sqrt(csq/n).toFixed(2):null,invalid_pct:100*invalid/trials});
  }
  return rows;
}
console.log(JSON.stringify(simulate(),null,2));