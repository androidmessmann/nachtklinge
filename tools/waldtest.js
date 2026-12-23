/* Test Mission 2: ?m=2#test öffnen, dann: await fetch('tools/waldtest.js').then(r=>r.text()).then(t=>(0,eval)(t)) */
if(!document.getElementById('brief').hidden)document.getElementById('go').click();
window.requestAnimationFrame=()=>0;if(!window.FK){window.FK=1;const pn=performance.now.bind(performance);performance.now=()=>pn()+window.FK}
window.NW=performance.now()+60000;window.play=s=>{for(let k=0;k<Math.round(s*20);k++){NW+=50;NK.frame(NW)}};
/* echter Tipp auf einen Punkt der Welt; Kamera folgt sonst nicht in step() */
window.tp=(x,y,z,look=true)=>{NK.S.cine=null;if(look){NK.target.set((x+NK.ryn.x)/2,(NK.ryn.y0||0)*.8,(z+NK.ryn.z)/2);NK.cam.position.copy(NK.target).addScaledVector(DIRV,50);NK.cam.lookAt(NK.target);NK.cam.updateMatrixWorld()}window.FK+=600;const p=NK.scr(x,y,z);NK.tap(p[0],p[1])};
play(.05);window.DIRV=NK.cam.position.clone().sub(NK.target).normalize();
window.off=(...k)=>NK.guards.forEach((g,i)=>{if(!k.length||k.includes(i)){g.down=true;g.downT=1e9;g.found=true;g.x=1;g.z=24}});
/* Ausgangslage: t0 Sekunden Vorlauf, Ryn/Bram an Ort und Stelle; brg = Brücke schon unten, wait = Bram wartet im Busch */
window.RST2=(t0,s)=>{document.getElementById('restart').click();NK.ryn.x=-20;NK.bram.x=-20;NK.S.gSeen=true;NK.S.cine=null;NK.S.trail=[];NK.step(1+Math.round(t0*20));
 Object.assign(NK.ryn,{x:s.R[0]+.5,z:s.R[1]+.5,path:[],y0:0});Object.assign(NK.bram,{x:(s.B||s.R)[0]+.5,z:(s.B||s.R)[1]+.5,path:[]});NK.S.trail=[{x:NK.ryn.x,z:NK.ryn.z}];NK.bram.ti=0;
 if(s.wait){NK.S.bw='wait';NK.bram.hid=NK.bram.bed=true}if(s.brg){NK.CN.down=true;NK.CN.a=0}if(s.tw!==undefined){NK.ryn.tw={ph:'top',k:s.tw,to:s.tw,u:0}}for(const g of NK.guards)g.meter=0;NK.S.spotted=0};
window.fin=(max=40)=>{let k=0;const R=NK.ryn;while((R.path.length||R.intent||R.tw&&R.tw.ph!=='top')&&!NK.S.over&&k++<max*20){NK.step(1);if(NK.S.cine)break}return k<max*20};
/* Brückenfall ohne Kamerafahrt abspielen (step() kennt keine Kamerafahrten) */
window.cine=()=>{let k=0;while(NK.S.cine&&k++<200){NW+=50;NK.frame(NW)}};
window.wk2=(x,z,run)=>{NK.ryn.intent=null;const ok=NK.go(x+.5,z+.5,run);if(!ok)return false;return fin()};
/* Abschnitte: Ausgangslage + Schritte. Schritt = [x,z,rennen] gehen | 'up' klettern | Zahl = zur Krone k | 'down' | 'rope' | 'call' */
window.SEG2={
 west:[{R:[2,2]},[[3,7],[5,11],[11,12],[16,12]]],
 mitte:[{R:[2,2]},[[9,3],[12,6],[13,9],[16,12]]],
 ost:[{R:[2,2]},[[9,3],[15,4],[20,7],[22,10],[16,12]]],
 hoch:[{R:[16,12]},['up']],
 ast1:[{R:[15,11],wait:1,tw:0},[1]],ast2:[{R:[15,11],wait:1,tw:1},[2]],ast3:[{R:[15,11],wait:1,tw:2},[3]],
 seil:[{R:[15,11],wait:1,tw:3},['down','rope',[19,17]]],
 rufen:[{R:[19,17],B:[15,11],wait:1,brg:1},['call']],
 dorf1:[{R:[19,17],brg:1},[[22,21],[23,22]]],dorf2:[{R:[23,22],brg:1},[[24,23],[24,24]]],dorf2R:[{R:[23,22],brg:1},[[24,24,1]]],
 west1:[{R:[2,2]},[[2,6]]],west2:[{R:[2,6]},[[4,7]]],west3:[{R:[4,7]},[[6,10],[8,11]]],west4:[{R:[8,11]},[[16,12]]],
 ost1:[{R:[2,2]},[[9,3],[13,3]]],ost2:[{R:[13,3]},[[19,5]]],ost3:[{R:[19,5]},[[20,8]]],ost4:[{R:[20,8]},[[21,11],[16,12]]]};
window.act2=a=>{const R=NK.ryn,w=R.tw;if(Array.isArray(a))return wk2(a[0],a[1],a[2]);
 if(a==='up'){const f=NK.CAN.foot[0];NK.go(f[0]+.5,f[1]+.5);R.intent={k:'tree',e:0};return fin()}
 if(typeof a==='number'){Object.assign(w,{ph:'go',to:a,u:0});return fin()}
 if(a==='down'){w.ph='down';w.u=0;return fin()}
 if(a==='rope'){const s=NK.CAN.stand;NK.go(s[0]+.5,s[1]+.5);R.intent={k:'rope'};const ok=fin();cine();return ok}
 if(a==='call'){NK.canCall();let k=0;while(NK.S.bw&&!NK.S.over&&k++<600)NK.step(1);return !NK.S.bw}};
window.seg2=(name,n=30,span=60)=>{let ok=0,see=0,m='';for(let i=0;i<n;i++){RST2(i*span/n,SEG2[name][0]);let g=true;for(const a of SEG2[name][1]){if(NK.S.over)break;if(act2(a)===false&&!NK.S.over){g=false;break}}
  const won=NK.S.over&&NK.ryn.x>23&&NK.ryn.z>23.5;if(NK.S.spotted)see++;const s=g&&!NK.S.spotted&&(!NK.S.over||won);ok+=s;m+=s?'+':won?'e':NK.S.over?'x':NK.S.spotted?'!':'?'}return name+' '+ok+'/'+n+' '+m};
/* Langes Sitzen in Verstecken: wer wird in 90 s entdeckt? */
window.sitz2=(x,z,n=8,o={brg:1})=>{let ok=0;for(let i=0;i<n;i++){RST2(i*7,{R:[x,z],B:[x,z],...o});NK.ryn.hid=true;NK.step(1800);ok+=!NK.S.spotted&&!NK.S.over}return x+','+z+' '+ok+'/'+n};
/* Wer entdeckt wo? Zählt Alarmgeber und Ort je Abschnitt */
window.wer2=(name,n=30,span=60)=>{const c={};for(let i=0;i<n;i++){RST2(i*span/n,SEG2[name][0]);const st=NK.step;let hit='ok';NK.step=k=>{for(let q=0;q<k;q++){st(1);if(hit==='ok'){const j=NK.guards.findIndex(g=>g.state==='alert');if(j>=0){const g=NK.guards[j];hit='W'+j+' '+(Math.hypot(g.last.x-NK.bram.x,g.last.z-NK.bram.z)<.4?'Bram ':'Ryn ')+(g.last.x|0)+','+(g.last.z|0)}else if(NK.S.over)hit='über'}}};
 for(const a of SEG2[name][1]){if(NK.S.over)break;act2(a)}NK.step=st;c[hit]=(c[hit]||0)+1}return name+' '+JSON.stringify(c)};
Object.assign(SEG2,{seilA:[{R:[15,11],wait:1,tw:3},['down',[22,17]]],seilB:[{R:[22,17],B:[15,11],wait:1},['rope',[19,17]]],dorfA:[{R:[19,17],brg:1},[[23,19]]],dorfB:[{R:[23,19],brg:1},[[22,21],[23,22]]]});
/* Ganze Mission in einem Stück: an jedem sicheren Platz so lange warten (2-s-Schritte), bis der nächste Abschnitt gut geht. Zufall fest, deshalb wiederholbar */
window.ETAPPEN={mitte:[[[9,2]],[[13,6]],[[14,9]],['up'],[1],[2],[3],['down',[22,17]],['rope',[19,17]],['call'],[[23,19]],[[22,21],[23,22]],[[24,23],[24,24]]],
 west:[[[2,6]],[[4,7]],[[5,10]],[[8,11]],[[12,11]],['up'],[1],[2],[3],['down',[22,17]],['rope',[19,17]],['call'],[[23,19]],[[22,21],[23,22]],[[24,23],[24,24]]],
 ost:[[[9,2]],[[14,3]],[[19,5]],[[20,8]],[[22,9]],[[20,11]],['up'],[1],[2],[3],['down',[22,17]],['rope',[19,17]],['call'],[[23,19]],[[22,21],[23,22]],[[24,23],[24,24]]]};
window.runde2=(weg,maxw=40)=>{const mr=Math.random,W=[],E=ETAPPEN[weg];let log='';
 const spiel=()=>{let s=12345;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;RST2(0,{R:[2,2]});for(let i=0;i<W.length;i++){NK.step(W[i]*20+1);if(NK.S.over||NK.S.spotted)return false;for(const a of E[i]){if(act2(a)===false&&!NK.S.over)return false;if(NK.S.over)break}
   const won=NK.S.over&&NK.ryn.x>23&&NK.ryn.z>23.5;if(NK.S.spotted||NK.S.over&&!won)return false}
  if(!NK.S.over){NK.step(30);if(NK.S.over||NK.S.spotted)return false}return true};
 for(let e=0;e<E.length;e++){let ok=false;for(let w=0;w<=maxw;w+=2){W[e]=w;if(spiel()){ok=true;break}}if(!ok){Math.random=mr;return weg+' hängt bei '+JSON.stringify(E[e])+' Wartezeiten '+W}}Math.random=mr;return weg+' geschafft, Wartezeiten '+W+' Spielzeit '+Math.round(NK.S.t)+' s'};
/* Zufallstest: tippt wild herum (auch Bäume, Seil, Knopf) und prüft, dass Ryn und Bram immer noch irgendwohin kommen und nie jemand feststeckt */
window.fuzz2=(sec=600,seed=1)=>{const mr=Math.random;let s=seed*7919+1;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;RST2(0,{R:[2,2]});const bad=[];let taps=0,runs=0;
 const T=[[16.5,1.3,11.5],[16.5,2.9,11.5],[15.5,2.9,17.5],[18.5,2.9,19.5],[23.5,2.9,17.5],[23.5,1.3,17.5],[23.5,.1,18.5],[16.5,.1,12.5],[20.5,.8,16.5],[19,.1,14.5]];
 for(let t=0;t<sec;t+=1.5){off();if(NK.S.over){RST2(0,{R:[2,2]});runs++}cine();const R=NK.ryn;
  if(Math.random()<.45){const q=T[Math.random()*T.length|0];tp(q[0],q[1],q[2],Math.random()<.8)}else tp(R.x+Math.random()*12-6,0,R.z+Math.random()*12-6);taps++;
  if(!document.getElementById('ruf').hidden&&Math.random()<.2)document.getElementById('ruf').click();
  for(let k=0;k<30;k++){NW+=0;NK.step(1)}if(Math.random()<.05)play(.1);
  for(const[n,o]of[['Ryn',R],['Bram',NK.bram]]){if(o.tw)continue;const c=NK.walk(o.x|0,o.z|0);if(!c||!isFinite(o.x))bad.push(n+' auf '+o.x.toFixed(1)+','+o.z.toFixed(1)+' t'+t)}
  if(!R.tw&&!NK.CN.down&&!NK.S.bw&&Math.abs(R.z-NK.bram.z)>9&&(R.z>16)!==(NK.bram.z>13))bad.push('getrennt ohne Warten t'+t)}
 Math.random=mr;return JSON.stringify({taps,runs,ende:[NK.S.bw,NK.CN.down],bad:bad.slice(0,5),n:bad.length})};
