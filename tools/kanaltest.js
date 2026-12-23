/* Messung Mission 8: mit ?m=8#test öffnen, dann in der Konsole: await fetch('tools/kanaltest.js').then(r=>r.text()).then(eval);meas()
   Je Abschnitt n Startzeiten im 2-s-Abstand, blind losgelaufen: # geschafft, - gesehen, x gefasst */
document.getElementById('go').click();
window.RST=(t0,low,got,p)=>{document.getElementById('restart').click();const R=NK.ryn;if(low){NK.KS.low=true;NK.S.lowd=true;const b=NK.guards[0];b.x=13.5;b.z=14.5}NK.S.got=!!got;R.x=p[0]+.5;R.z=p[1]+.5;R.raft=true;NK.step(Math.round(t0*20)+1);R.raft=false;NK.S.wet=0;NK.S.spotted=0};
window.W0=NK.WHEEL.findIndex(w=>!w.second);window.W1=1-W0;
window.seg=wps=>{const R=NK.ryn;for(const w of wps){if(w.wheel!==undefined){R.intent={k:'wheel',w:NK.WHEEL[w.wheel]};NK.step(130)}else if(w.wait)NK.step(w.wait*20);else{const p=NK.pathNear(R.x,R.z,w[0]+.5,w[1]+.5);if(!p)return 'kein Weg '+w;R.path=p;for(let k=0;k<900&&R.path.length&&!NK.S.over;k++)NK.step(1)}if(NK.S.over)return 'aus'}NK.step(40);return NK.S.over?'aus':NK.S.spotted?'gesehen':'ok'};
window.SEG={A:[0,0,[1,13],[[7,15]]],B:[0,0,[7,15],[[8,13],[9,12],[3,9],[5,7]]],B2:[0,0,[7,15],[[12,12]]],C:[0,0,[5,7],[[15,7]]],C2:[0,0,[15,7],[[12,9],{wheel:W0},[15,7],{wait:9}]],
 D:[1,0,[15,7],[[15,12],[18,13],[18,9]]],E:[1,0,[18,9],[[23,11],[22,9]]],F:[1,0,[22,9],[[25,6],[22,0]]],G:[1,0,[22,0],[[16,0]]],H:[1,0,[16,0],[[10,0]]],I:[1,0,[10,0],[[5,0]]],J:[1,0,[5,0],[[2,1],{wait:22}]],K:[1,1,[5,0],[[1,2],{wheel:W1},[5,3]]]};
window.meas=(ks,n=30)=>{const o={};for(const k of ks||Object.keys(SEG)){const[l,g,p,w]=SEG[k];let c=0,row='';for(let i=0;i<n;i++){RST(i*2,l,g,p);const q=seg(w);if(q==='ok')c++;row+=q==='ok'?'#':q==='aus'?'x':q==='gesehen'?'-':'?'}o[k]=Math.round(c/n*100)+' '+row}return o};
