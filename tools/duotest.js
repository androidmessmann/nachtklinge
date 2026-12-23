/* Messung Mission 9: ?m=9#test öffnen, dann: await fetch('tools/duotest.js').then(r=>r.text()).then(t=>(0,eval)(t)) ; runde() / meas9()
   Aktionen: R/B = Figur wählen, go = hinlaufen, tap = echte Tipps auf ein Ding, k = klopfen, w = warten, bis = warten bis Bedingung (höchstens 60 s) */
if(!document.getElementById('brief').hidden)document.getElementById('go').click();
window.G9=()=>NK.guards;
window.sel=b=>{NK.S.cine=null;if(!!NK.ryn.isB!==b)NK.duoSwap()};
window.fin=(max=40)=>{let k=0;const R=NK.ryn;while((R.path.length||R.job||R.intent)&&!NK.S.over&&k++<max*20)NK.step(1);return k<max*20};
window.walkTo=(x,z,run)=>{NK.ryn.job=null;NK.ryn.intent=null;const ok=NK.go(x+.5,z+.5,run);if(!ok)return 'kein Weg '+x+','+z;return fin()?'':'hängt '+x+','+z};
/* zwei Test-Tipps kurz hintereinander zählen sonst als Doppeltipp (Rennen) */
if(!window.FK){window.FK=1;const pn=performance.now.bind(performance);performance.now=()=>pn()+window.FK}
window.tapAt=(x,y,z)=>{NK.S.cine=null;window.FK+=400;NK.target.set(x,0,z);NK.frame(performance.now());const p=NK.scr(x,y,z);NK.tap(p[0],p[1]);return fin()?'':'hängt'};
window.until=(f,m=60)=>{let k=0;while(!f()&&!NK.S.over&&k++<m*20)NK.step(1);return f()};
window.look=(g,x,z)=>Math.abs(Math.atan2(Math.sin(Math.atan2(x-g.x,z-g.z)-g.a),Math.cos(Math.atan2(x-g.x,z-g.z)-g.a)));
/* Eine ganze Runde mit Beobachten; t0 = Startzeit. frei(Punkte): Hofrunde weit weg oder mit Rücken zum Weg */
window.runde=(t0=0,log)=>{const L=[],G=G9();document.getElementById('restart').click();NK.step(1+Math.round(t0*20));
 const st=n=>{L.push(n+' '+NK.S.t.toFixed(0)+'s'+(NK.S.over?' AUS '+document.getElementById('hint').textContent.slice(0,40)+' '+JSON.stringify([NK.ryn.isB?'B':'R',NK.ryn.x.toFixed(1),NK.ryn.z.toFixed(1),G.map(g=>[g.x.toFixed(1),g.z.toFixed(1),g.state,g.a.toFixed(1)])]):'')+' g'+NK.S.spotted);return NK.S.over},
 A=(...a)=>{const e=a[0]==='tap'?tapAt(...a.slice(1)):walkTo(...a);if(e)L.push(e)},
 /* Weg der Hofrunde vorausrechnen: bleibt sie in den nächsten T Sekunden (hier 7) weit weg oder abgewandt? */
 frei=(...P)=>until(()=>{const g=G[1];if(g.down)return true;if(g.state!=='patrol')return false;const T=P.T||7,o=NK.guards[1].def.wp;let x=g.x,z=g.z,wi=g.wi,w=g.wait;for(let s=0;s<T;s+=.5){let ta=o[wi];if(w>0){w-=.5;if(w<=0)wi=(wi+1)%o.length}else{const dx=ta[0]-x,dz=ta[1]-z,D=Math.hypot(dx,dz),m=.62;if(D<=m){x=ta[0];z=ta[1];w=ta[2]||1.6}else{x+=dx/D*m;z+=dz/D*m}}
   if(P.some(([a,b])=>Math.hypot(x-a-.5,z-b-.5)<5.6&&!(x>g.x+.01&&a+.5<g.x-2.5&&g.bt<2.5||x<g.x-.01&&a+.5>g.x+2.5&&g.bt<2.5)))return false}return true},120),
 S9=(a,b)=>until(()=>{const t=NK.S.t%11.5;return t>=a&&t<b&&!(G[2].state!=='patrol')},30),rk=()=>G[3].state==='patrol'&&!G[3].path.length,K=(a,b)=>until(()=>{const t=NK.S.t%11;return rk()&&t>=a&&t<b},60);
 sel(true);A(11,15);{const q=[[5,12],[3,12]];q.T=8;frei(...q)}NK.duoKnock();A(13,14);sel(false);until(()=>G[0].x>9&&G[0].state!=='patrol',9);
 A(3,12);if(st('Hof'))return L;
 frei([3,12],[9,12]);A(9,12);frei([9,12],[11,12]);A('tap',11.5,.6,13.5);A(9,12);if(st('Tür'))return L;sel(true);until(()=>G[0].state==='patrol'&&look(G[0],13.5,14.5)>1);frei([11,12],[13,12]);A(13,12);if(st('Bram drin'))return L;
 frei([13,12],[6,6],[9,9]);A(6,6);if(st('Bram Heu'))return L;frei([6,6],[2,6]);A('tap',NK.DU.cart,.9,4);A(1,2);if(st('Wagen 1 '+NK.DU.cart))return L;
 sel(false);frei([9,12],[6,6]);A(6,6);if(st('Ryn Heu'))return L;frei([6,6],[2,6],[2,3]);A('tap',NK.LAT[0].x,.8,2.9);A(1,2);if(st('Riegel 1 '+NK.LAT[0].done))return L;
 sel(true);frei([2,6]);S9(6,6.5);A('tap',NK.DU.cart,.9,4);if(st('Wagen 2 '+NK.DU.cart))return L;
 A(1,2);sel(false);frei([2,6]);A('tap',NK.LAT[1].x,.8,2.9);A(1,2);if(st('Riegel 2 '+NK.LAT[1].done))return L;
 for(const b of[false,true]){sel(b);frei([2,6],[6,6]);A(6,6);if(st('raus '+b))return L}
 sel(true);frei([6,6],[9,8],[13,9]);A(13,9);frei([13,9],[16,9]);A(16,9);until(()=>NK.DU.g>=1,5);if(st('Winde '+NK.DU.g))return L;
 sel(false);frei([6,6],[9,8],[13,9]);A(13,9);until(()=>{frei([13,9],[18,9]);const t=NK.S.t%11;return t>7.5&&t<8.5});A('tap',NK.DUO.hook[0],1.1,NK.DUO.hook[1]-.4);A(16,5);if(st('Haken '+NK.DU.hook))return L;
 K(7.5,8.5);A(19,3);if(st('Heu Turm'))return L;
 const lure=()=>{sel(true);until(rk,60);until(()=>Math.hypot(G[1].x-19.5,G[1].z-9.5)>7.5,90);A(19,9);NK.duoKnock();A(16,9);until(()=>G[3].z>6.6,12);sel(false)};lure();if(st('gelockt'))return L;
 A('tap',21.5,.1,3.5);NK.step(110);if(st('oben '+NK.S.got))return L;lure();A('tap',21.5,.1,5);NK.step(56);A(19,3);if(st('unten'))return L;
 K(7.5,8.3);A(16,5);K(7.5,8.5);frei([18,9],[13,9]);A(13,9);if(st('aus Glockenhof'))return L;
 for(const b of[false,true]){sel(b);frei([18,9],[13,9]);A(13,9);frei([13,9],[13,12],[11,12]);until(()=>G[0].state==='patrol'&&look(G[0],13.5,14.5)>1);A(13,14);if(st('Tür raus '+b))return L}
 A(18,15);sel(false);A(18,15);NK.step(5);st('Ende '+NK.duoStep());return L};
window.kurz=l=>l[l.length-1].slice(0,150);
/* Blind losgelaufen: je Abschnitt n Startzeiten über 60 s. R/B = Orte der beiden, a = wer handelt, s = Zustand */
window.RST9=(t0,s)=>{document.getElementById('restart').click();NK.ryn.x=-20;NK.bram.x=-20;NK.ryn.path=[];if(s.door){const D=NK.DOORS['11,13'];D.unl=D.open=true}if(s.cart)NK.DU.cart=s.cart+.5;if(s.lat)for(let k=0;k<s.lat;k++)NK.LAT[k].done=true;if(s.hook){NK.DU.hook=true;NK.DU.g=1}NK.step(1+Math.round(t0*20));
 Object.assign(NK.ryn,{x:s.R[0]+.5,z:s.R[1]+.5,path:[]});Object.assign(NK.bram,{x:s.B[0]+.5,z:s.B[1]+.5,path:[]});for(const g of NK.guards)g.meter=0;NK.S.spotted=0;NK.S.exitHint=true};
window.SEG9={
 Tor:[{R:[3,14],B:[11,15]},()=>{sel(true);NK.duoKnock();walkTo(13,14);sel(false);NK.step(30);walkTo(3,12)}],
 Tuer:[{R:[3,12],B:[13,14]},()=>{walkTo(9,12);tapAt(11.5,.6,13.5);walkTo(9,12)}],
 BramRein:[{door:1,R:[9,12],B:[13,14]},()=>{sel(true);walkTo(13,12)}],
 HofStall:[{door:1,R:[9,12],B:[13,12]},()=>{sel(true);walkTo(6,6)}],
 Wagen1:[{door:1,R:[9,12],B:[6,6]},()=>{sel(true);tapAt(NK.DU.cart,.9,4);walkTo(1,2)}],
 Riegel1:[{door:1,cart:6,R:[6,6],B:[1,2]},()=>{tapAt(NK.LAT[0].x,.8,2.9);walkTo(1,2)}],
 Wagen2:[{door:1,cart:6,lat:1,R:[1,2],B:[1,2]},()=>{sel(true);tapAt(NK.DU.cart,.9,4);walkTo(1,2)}],
 Riegel2:[{door:1,cart:10,lat:1,R:[1,2],B:[1,2]},()=>{tapAt(NK.LAT[1].x,.8,2.9);walkTo(1,2)}],
 Winde:[{door:1,cart:10,lat:2,R:[1,2],B:[13,9]},()=>{sel(true);walkTo(16,9)}],
 Haken:[{door:1,cart:10,lat:2,R:[13,9],B:[16,9]},()=>{NK.DU.g=1;tapAt(NK.DUO.hook[0],1.1,NK.DUO.hook[1]-.4);walkTo(16,5)}],
 ZumGitter:[{door:1,cart:10,lat:2,R:[13,9],B:[16,9]},()=>{walkTo(20,9)}],
 HakenNah:[{door:1,cart:10,lat:2,R:[20,9],B:[16,9]},()=>{NK.DU.g=1;tapAt(NK.DUO.hook[0],1.1,NK.DUO.hook[1]-.4);walkTo(16,5)}],
 HeuTurm:[{door:1,cart:10,lat:2,hook:1,R:[16,5],B:[16,9]},()=>{walkTo(19,3)}],
 Locken:[{door:1,cart:10,lat:2,hook:1,R:[19,3],B:[16,9]},()=>{sel(true);walkTo(19,9);NK.duoKnock();walkTo(16,9);until(()=>NK.guards[3].z>6.6,8);sel(false);tapAt(21.5,.1,3.5);NK.step(110);if(!NK.S.got)NK.S.spotted=1}]};
window.meas9=(ks,n=30)=>{const o={};for(const k of ks||Object.keys(SEG9)){let c=0,row='';for(let i=0;i<n;i++){RST9(i*2,SEG9[k][0]);SEG9[k][1]();NK.step(20);const q=NK.S.over?'x':NK.S.spotted?'-':'#';if(q==='#')c++;row+=q}o[k]=Math.round(c/n*100)+' '+row}return o};
/* Zufallstest: tippen, wechseln, folgen, klopfen, schieben, tragen; meldet jede Figur, die danach nicht mehr laufen kann. sec = Laufzeit, seed = Startzahl */
/* braucht CAMD = NK.cam.position minus NK.target nach einem NK.frame() */
window.fuzz9=(sec=40,seed=7)=>{let sd=seed;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,G=NK.guards,out=[],T0=Date.now();let runs=0,chk=0,over=0;const cells=[[1,2],[4,3],[6,6],[9,3],[12,4],[13,7],[8,4],[2,3]],ST=[{door:1},{door:1,cart:6},{door:1,cart:6,lat:1},{door:1,cart:10,lat:1},{door:1,cart:10,lat:2}];
 while(Date.now()-T0<sec*1000&&out.length<8){runs++;const st={...ST[runs%5],R:cells[rnd()*8|0],B:cells[rnd()*8|0]},log=[JSON.stringify(st)];try{RST9(1,st);if(!NK.walk(...st.R)||!NK.walk(...st.B))continue;
  G.forEach((g,i)=>{g.down=true;g.downT=1e9;if(i!==2){g.x=26;g.z=11}});G[2].x=11+rnd()*2;G[2].z=3.5;
  for(let k=0;k<14;k++){const q=rnd();if(q<.2){NK.duoSwap();log.push('W')}else if(q<.27){NK.duoFollow();log.push('F')}else if(q<.33){NK.duoKnock();log.push('K')}else{const R=NK.ryn,tg=q<.5?[NK.DU.cart,.9,4]:q<.7?[NK.LAT[rnd()*2|0].x,.8,2.9]:q<.8?[G[2].x,.3,G[2].z]:[R.x+rnd()*8-4,.1,R.z+rnd()*8-4];
    NK.target.set(R.x,0,R.z);NK.cam.position.copy(NK.target).add(CAMD);NK.cam.lookAt(NK.target);NK.cam.updateMatrixWorld();window.FK+=500;const p=NK.scr(...tg);NK.tap(p[0],p[1]);log.push(tg.map(v=>v.toFixed(1)).join())}NK.step(rnd()*90|0)}
  if(NK.S.over){over++;continue}
  for(let s=0;s<2;s++){const R=NK.ryn;let mv=false;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1],[2,0],[-2,0]]){if(!NK.walk(R.x+a|0,R.z+b|0))continue;const x0=R.x,z0=R.z;R.path=[];R.job=R.intent=null;NK.go(x0+a,z0+b);NK.step(12);if(Math.hypot(NK.ryn.x-x0,NK.ryn.z-z0)>.2){mv=true;break}}chk++;
   if(!mv)out.push([R.isB?'B':'R',R.x,R.z,NK.DU.cart,!!NK.S.carry,log[0]+' … '+log.slice(-5).join(' | ')]);NK.duoSwap()}}catch(e){out.push(['FEHLER',String(e),log.join(' | ').slice(-300)])}}
 return{runs,chk,over,out}};
/* Hofrunde zu zweit umhauen: Reihenfolge ord (4 = Begleiter, 1 = Anführer), 30 Startzeiten; # = beide ohne Entdeckung */
window.ko9=ord=>{const G=NK.guards;let both=0,row='';for(let i=0;i<30;i++){RST9(4+i*1.7,{door:1,R:[9,12],B:[13,14]});G[0].down=true;G[0].downT=1e9;const a=G[ord[0]],b=G[ord[1]];
 const hit=g=>{NK.ryn.path=[];NK.ryn.intent={k:'ko',g,rp:0};let n=0;while(!g.down&&!NK.S.over&&n++<160){NK.step(1);if(!NK.ryn.intent&&!g.down)break}};
 until(()=>Math.hypot(a.x-9.5,a.z-12.5)<4.3&&look(a,9.5,12.5)>1.6,40);hit(a);const k1=a.down;if(k1&&!NK.S.over)hit(b);NK.step(20);const s=NK.S.over?'x':a.down&&b.down&&!NK.S.spotted?'#':NK.S.spotted?'-':k1?'1':'0';if(s==='#')both++;row+=s}return both+'/30 '+row};

/* Beide Hofwachen umhauen (erst Begleiter, dann Anführer) und messen, nach wie vielen Sekunden der Erste wieder steht; „!“ = war schon entdeckt, als der Zweite fiel.
   tragen=true: Bram (wartet bei der Winde) räumt danach beide ins nächste Heu; Ausgabe dann Sekunden bis beide verstaut sind oder x */
window.wach9=(n=20,tragen=false)=>{const G=NK.guards,row=[];for(let i=0;i<n;i++){RST9(4+i*2.6,{door:1,cart:10,lat:2,R:[9,12],B:[16,9]});G[0].down=true;G[0].downT=1e9;
 const hit=g=>{NK.ryn.path=[];NK.ryn.intent={k:'ko',g,rp:0};let k=0;while(!g.down&&!NK.S.over&&k++<160){NK.step(1);if(!NK.ryn.intent&&!g.down)break}};sel(false);
 until(()=>Math.hypot(G[4].x-9.5,G[4].z-12.5)<4.3&&look(G[4],9.5,12.5)>1.6,40);hit(G[4]);if(G[4].down&&!NK.S.over)hit(G[1]);
 if(NK.S.over||!G[1].down||!G[4].down){row.push('·');continue}const f=G[1].found||G[4].found?'!':'',t0=NK.S.t;walkTo(9,12);
 if(tragen){sel(true);let ok=true;for(const g of[G[4],G[1]]){if(NK.S.over||!g.down){ok=false;break}NK.go(g.x,g.z);NK.ryn.job={k:'carry',g};fin();if(NK.S.carry!==g){ok=false;break}
   const h=NK.HIDES.filter(h=>NK.M.map[h.z|0][h.x|0]==='x'&&h.z>5&&!(Math.hypot(h.x-9.5,h.z-12.5)<.5)).sort((a,b)=>Math.hypot(a.x-g.x,a.z-g.z)-Math.hypot(b.x-g.x,b.z-g.z))[0];walkTo(h.x-.5,h.z-.5);NK.step(3);if(!g.stored){ok=false;break}}
  row.push((ok?'':'x')+(NK.S.t-t0).toFixed(0)+f)}
 else{let k=0;while(G[1].down&&G[4].down&&!NK.S.over&&k++<2400)NK.step(1);row.push((NK.S.over?'x':'')+(NK.S.t-t0).toFixed(0)+f)}}return row.join(' ')};

/* Wer entdeckt wen wo? key = Abschnitt aus SEG9, off = Wachen, die ausgeschaltet im Heu liegen */
window.wer9=(key,off=[],n=24)=>{const G=NK.guards,c={};let ok=0;for(let i=0;i<n;i++){RST9(i*60/n,SEG9[key][0]);for(const k of off)Object.assign(G[k],{down:true,downT:1e9,stored:true,found:true,x:26,z:15});const s0=NK.step;let who=null;NK.step=m=>{for(let q=0;q<m;q++){s0(1);if(who===null){const w=G.findIndex(g=>!g.down&&g.state==='alert');if(w>=0)who=w+'@'+[NK.ryn,NK.bram].map(o=>(o.isB?'B':'R')+o.x.toFixed(0)+','+o.z.toFixed(0)).join('/')}}};SEG9[key][1]();NK.step(20);NK.step=s0;if(who===null&&!NK.S.over)ok++;else c[who]=(c[who]||0)+1}return[ok+'/'+n,c]};

/* Ist jedes Versteck sicher, wenn man 90 s darin sitzt? # = ja, x = entdeckt */
window.sitz9=(n=5)=>{const o={};for(const h of NK.HIDES){let r='';for(let i=0;i<n;i++){const c=[h.x|0,h.z|0];RST9(i*7,{door:1,cart:10,lat:2,R:c,B:c[0]===16&&c[1]===9?[9,12]:[16,9]});let k=0;while(k++<1800&&!NK.S.over&&!NK.S.spotted)NK.step(1);r+=NK.S.over||NK.S.spotted?'x':'#'}o[h.x+','+h.z]=r}return o};
