/* Testhilfen für Mission 10 (im Browser laden: ?m=10&k=1..4#test, dann per fetch + eval).
   shot(x,z,zoom)  – Bild einer Stelle einrichten (danach Bildschirmfoto)
   runde(t0)       – spielt das Kapitel mit Abwarten durch
   mess(n)         – jeder Abschnitt n-mal zu verschiedenen Startzeiten, blind losgelaufen
   sitz()          – wie sicher ist langes Sitzen in jedem Versteck
   fuzz(sek,seed)  – zufällige Tipps, sucht festsitzende Figuren und Fehler */
window.requestAnimationFrame=()=>0;
const N=NK,$i=id=>document.getElementById(id);
let NW=performance.now()+60000;
const RST=(t=0)=>{$i('restart').click();N.S.t=0;if(t)N.step(Math.round(t/.05))};
const go0=()=>{if(!$i('brief').hidden)$i('go').click()};
const cine=()=>{let n=0;while(N.S.cine&&n++<4000)N.cineTick(.05)};
const step=s=>{for(let k=0;k<Math.round(s/.05)&&!N.S.over;k++){if(N.S.cine)cine();N.step(1)}};
const draw=(n=1)=>{for(let k=0;k<n;k++){NW+=33;N.frame(NW)}};
const shot=(x,z,zoom=1)=>{const w=N.S.t;const c=N.cam,cv=$i('c'),h=14/zoom,a=cv.clientWidth/cv.clientHeight;for(let k=0;k<3;k++){N.target.set(x,0,z);const s=N.S.cine;N.frame(NW)}
 c.left=-h*a/2;c.right=h*a/2;c.top=h/2;c.bottom=-h/2;c.updateProjectionMatrix();const D=new THREE.Vector3(1,1.35,1).normalize();N.target.set(x,0,z);c.position.copy(N.target).addScaledVector(D,50);c.lookAt(N.target);N.renderer.render(N.scene,c)};
/* beide laufen lassen, bis sie stehen; false = vorbei */
const idle=(max=25)=>{let n=0;while(!N.S.over&&n++<max*20){if(N.S.cine)cine();N.step(1);if(!N.ryn.path.length&&!N.ryn.moving&&!N.bram.moving&&!N.bram.path.length&&!N.ryn.job&&!N.bram.job)return true}return !N.S.over};
const ist=b=>{if(!!N.ryn.isB!==b)N.duoSwap()};
/* nächste Wache, die zu nah dran ist oder schaut? */
const ruhig=(pts,sec)=>true;
const seen0=()=>N.S.spotted;
/* Abschnitte: [Name, Startfelder [x,z] (gesteuerte Figur, Begleiter), Zielfeld, rennen, Vorbereitung] */
const SEG={1:[['Kanal West bis Kainische 9',[2.5,12.5],[9.5,9.5]],['Kai in den Westraum',[9.5,9.5],[11.5,6.5].map((v,i)=>i?7.5:11.5)],['Westraum zum Ostraum',[11.5,7.5],[14.5,7.5]],['Kanal bis Nische 17',[14.5,12.5],[17.5,9.5]],['Nische 17 in den Ostraum',[17.5,9.5],[24.5,5.5]],['Ostraum West–Mitte',[14.5,7.5],[19.5,1.5]],['Mitte zur Treppe',[19.5,1.5],[24.5,2.5]],['Nische 24 zur Treppe',[24.5,5.5],[24.5,3.5]]],
 2:[['Start bis Nische 9',[1.5,15.5],[1.5,9.5]],['Nische 9 bis 5',[1.5,9.5],[1.5,5.5]],['Nische 5 zu 10,2',[1.5,5.5],[10.5,2.5]],['Start bis 10,12',[1.5,15.5],[10.5,12.5]],['10,12 bis 10,7',[10.5,12.5],[10.5,7.5]],['10,7 bis 10,2',[10.5,7.5],[10.5,2.5]],['Tür in den Gang 12,1',[10.5,2.5],[12.5,1.5]],['Gang 12,1 bis 16,7',[12.5,1.5],[16.5,7.5]],['Gang 16,7 bis 16,12',[16.5,7.5],[16.5,12.5]],['Tür in den Vorraum',[16.5,12.5],[18.5,15.5]],['Vorraum 18,15 bis 26,9',[18.5,15.5],[26.5,9.5]],['26,9 bis 26,4',[26.5,9.5],[26.5,4.5]],['18,15 bis 18,5',[18.5,15.5],[18.5,5.5]],['18,5 bis 18,1',[18.5,5.5],[18.5,1.5]],['26,4 zur Treppe',[26.5,4.5],[23.5,1.5]],['18,1 zur Treppe',[18.5,1.5],[22.5,1.5]]],
 3:[['Start bis Nische 1,13',[1.5,17.5],[1.5,13.5]],['Nische 9,17 zur Türnische',[9.5,17.5],[10.5,12.5]],['Start bis 9,17',[1.5,17.5],[9.5,17.5]],['Tür zur Kurbel',[10.5,12.5],[1.5,14.5]],['Nische 10 zu 17,12',[10.5,12.5],[17.5,12.5]]]};
const set=(x,z)=>{for(const o of[N.ryn,N.bram])Object.assign(o,{x,z,path:[],job:null,moving:false,hid:true,bed:true,run:false});N.S.trail=[{x,z}];N.bram.ti=0};
function lauf(q,t,run,pre){RST(0);if(pre)pre();ist(false);set(q[1][0],q[1][1]);N.S.follow=true;N.ryn.x=q[1][0];step(t);if(N.S.over)return'sitz';const s0=N.S.spotted;for(const k in N.DOORS)if(N.CP.n===2){N.DOORS[k].open=N.DOORS[k].unl=true}
 N.S.trail=[{x:N.ryn.x,z:N.ryn.z}];N.bram.ti=0;N.go(q[2][0],q[2][1],run);const ok=idle(30);if(ok)step(1);return N.S.spotted>s0?'gesehen':ok?'ok':N.S.over&&N.CP.n<3?'ok':'aus'}
function mess(n=20,run=false,pre,nur){const o={};for(const q of SEG[N.CP.n]){if(nur&&!q[0].includes(nur))continue;let g=0,s=0;for(let k=0;k<n;k++){const r=lauf(q,1+k*2.9,run,pre);if(r==='ok')g++;if(r==='sitz')s++}o[q[0]]=Math.round(g/n*100)+(s?' (sitz '+s+')':'')}return o}
/* Wer entdeckt wo? */
function wer(nur,n=20,run=false,pre){const o={};const st=N.step;for(const q of SEG[N.CP.n]){if(!q[0].includes(nur))continue;for(let k=0;k<n;k++){let hit='ok';N.step=m=>{for(let i=0;i<m;i++){st(1);const j=N.guards.findIndex(g=>g.state==='alert');if(hit==='ok'&&j>=0){const g=N.guards[j];hit='W'+j+(Math.hypot(g.last.x-N.bram.x,g.last.z-N.bram.z)<.4?' Bram ':' Ryn ')+(g.last.x|0)+','+(g.last.z|0)}}};lauf(q,1+k*2.9,run,pre);o[hit]=(o[hit]||0)+1}}N.step=st;return o}
/* Verstecke: 90 s sitzen */
function sitz(){const o={};let wer='NEIN';for(const h of N.HIDES){if(h.z<10&&N.CP.n===3)continue;RST(0);const b=N.S.spotted;set(h.x,h.z);N.S.follow=true;step(90);o[h.x+','+h.z]=N.S.spotted>b||N.S.over?wer:'ok'}return o}
/* Tipps auf Verstecke: 9 Punkte je Vorhang landen im Versteck? */
function tipps(){let g=0,n=0;const bad=[];for(const h of N.HIDES){if(N.CP.n===3&&h.z<10)continue;RST(0);N.bram.x=N.bram.z=h.z;const nb=[[0,1],[1,0],[-1,0],[0,-1]].map(([a,b])=>[h.x+a,h.z+b]).find(([x,z])=>N.walk(x|0,z|0));set(nb[0],nb[1]);N.S.follow=false;draw(2);for(let k=0;k<80;k++)draw();
  for(const[u,v]of[[.2,.2],[.5,.5],[.8,.3],[.5,.85]]){const p=h.q.map(c=>N.scr(...c)),x=(p[0][0]*(1-u)+p[1][0]*u)*(1-v)+(p[3][0]*(1-u)+p[2][0]*u)*v,y=(p[0][1]*(1-u)+p[1][1]*u)*(1-v)+(p[3][1]*(1-u)+p[2][1]*u)*v;N.ryn.path=[];N.tap(x,y);n++;const e=N.ryn.path[N.ryn.path.length-1]||{};if(e.x===h.x&&e.z===h.z)g++;else bad.push([h.x,h.z,u,v,e.x,e.z])}}return{g,n,bad}}
/* Durchspielen mit Abwarten: probiert von einem Versteck aus so lange Startzeiten, bis der Abschnitt gelingt (wie ein geduldiger Spieler) */
const MERK=['x','z','a','ta','base','path','moving','wi','wait','state','meter','down','found','last','rp','lost','timer','sus','bt','backT','backA','lv','downT','ti','hid','bed','sw','dive','y0','job','run','running','isB','dt'];
function merke(){return{S:Object.assign({},N.S,{trail:N.S.trail.slice()}),f:[N.ryn,N.bram,...N.guards].map(o=>Object.fromEntries(MERK.map(k=>[k,Array.isArray(o[k])?o[k].map(p=>({...p})):o[k]])))}}
function zurueck(m){for(const k in N.S)delete N.S[k];Object.assign(N.S,m.S,{trail:m.S.trail.slice()});[N.ryn,N.bram,...N.guards].forEach((o,i)=>{for(const k of MERK)o[k]=Array.isArray(m.f[i][k])?m.f[i][k].map(p=>({...p})):m.f[i][k]})}
function weg(x,z,opt={}){const s0=N.S.spotted;for(let w=0;w<60;w++){const m=merke();N.go(x,z,!!opt.run);const ok=idle(30);if(ok)step(.5);if((ok||N.S.over&&opt.end)&&N.S.spotted===s0&&!N.guards.some(g=>g.state==='alert')&&(opt.end||N.ryn.x===x&&N.ryn.z===z))return w;zurueck(m);step(.7);if(N.S.over)return'tot'}return'NIE'}
function runde(t0=0){RST(t0);const P=N.CP.n===1?[[9.5,9.5],[11.5,7.5],[14.5,7.5],[19.5,1.5],[24.5,2.5]]:[[1.5,9.5],[1.5,5.5],[10.5,2.5],[12.5,1.5],[16.5,7.5],[16.5,12.5],[18.5,15.5],[26.5,9.5],[26.5,4.5],[23.5,1.5]],o=[];for(const[x,z]of P){if(N.CP.n===2)for(const k in N.DOORS)N.DOORS[k].open=true;o.push([x,z,weg(x,z,{end:x===P[P.length-1][0]&&z===P[P.length-1][1]}),Math.round(N.S.t)]);if(typeof o[o.length-1][2]==='string')break}return o}
function fuzz(sec=60,seed=1){let s=seed*9301+7,r=()=>(s=(s*16807)%2147483647)/2147483647,taps=0,fest=0,L=[];const w=$i('c').clientWidth,h=$i('c').clientHeight;for(let e=0;e<4;e++){RST(0);let t=0,still=0;while(t<sec/4&&!N.S.over){draw(1);const q=r();if(q<.07)N.duoSwap();else if(q<.11)N.duoFollow();else if(q<.14)N.duoKnock();else if(q<.16)N.cpLure(r()<.5?'bell':'horse');else{const a={x:N.ryn.x,z:N.ryn.z};N.tap(r()*w,r()*h);taps++;if(N.LOCK)for(let k=0;k<8&&N.LOCK;k++){N.frame(NW+=33);N.tryPin()}if(N.LOCK)N.closeLock()}step(.4+r());t+=1;const R=N.ryn;if([[1,0],[-1,0],[0,1],[0,-1]].every(([a,b])=>!N.walk((R.x|0)+a,(R.z|0)+b))){fest++;L.push([R.x,R.z])}}}return{taps,fest,L}}
Object.assign(window,{RST,go0,cine,step,draw,shot,idle,ist,lauf,mess,sitz,wer,tipps,merke,zurueck,weg,runde,fuzz,SEG,set})
/* Schloss knacken wie ein guter Spieler */
function knack(){for(let i=0;i<200&&!N.LOCK;i++)N.step(1);for(let i=0;i<9000&&N.LOCK;i++){draw(1);if(!N.LOCK)break;const k=N.LOCK.D.set,u=N.LOCK.t*[.5,.62,.74,.86,.98][k]+N.LOCK.ph[k],y=Math.abs((u%1)*2-1);if(Math.abs(y-.5)<.05)N.tryPin()}cine()}
/* Kapitel 3 ganz: Wachen aus = nur Rätselablauf prüfen; mit Wachen = Vorzimmer abwarten. q = Protokoll */
function runde3(ohne=true){RST(0);const L=[],log=k=>L.push([k,Math.round(N.S.t),N.cpTurn().t,!!N.S.over]);if(ohne)N.guards.forEach(g=>Object.assign(g,{down:true,found:true,downT:1e9,stored:true}));
 const job=(b,x,z,k)=>{ist(b);N.go(x,z);N.ryn.job={k};idle(40);cine()};
 job(false,11.5,12.5,'key');log('key');ist(false);N.go(9.5,14.5);idle();ist(true);N.go(11.5,12.5);N.ryn.job={k:'pins'};knack();log('pins, Tür '+N.CQ.door.open);
 ist(false);N.go(11.5,10.5);idle();N.go(11.5,7.5);idle();L.push('Halt vor Lichtwand 1: z='+N.ryn.z);
 for(const[x,z]of[[9.5,7.5],[10.5,5.5]]){job(true,1.5,14.5,'crank');L.push('Kurbel '+N.S.mir);ist(false);L.push(['Schatten',x,z,weg(x,z)])}
 job(true,1.5,14.5,'crank');ist(false);for(let w=0;w<60;w++){const m=merke();N.go(11.5,2.5);N.ryn.job={k:'gem'};let i=0;while(!N.S.over&&!N.S.got&&i++<400)N.step(1);if(N.S.got){L.push('Diadem nach '+w);break}zurueck(m);N.step(14)}
 cine();log('gem');N.go(21.5,13.5);idle();N.ryn.job={k:'cell'};idle();cine();log('Zelle');return L}
/* Mondlicht blind: wie oft klappt jeder Sprung (n Startzeiten)? */
function mond(n=30){const o={};for(const[nm,a,b,mir]of[['Tür-Schatten 1',[11.5,10.5],[9.5,7.5],1],['Tür-Schatten 1b',[11.5,10.5],[14.5,7.5],1],['Schatten 1-2',[9.5,7.5],[10.5,5.5],2],['Schatten 1-2b',[14.5,7.5],[13.5,5.5],2],['Diadem',[10.5,5.5],0,3]]){let g=0;for(let k=0;k<n;k++){RST(0);N.guards.forEach(q=>Object.assign(q,{down:true,found:true,downT:1e9,stored:true}));Object.assign(N.S,{key:true,pin:true,mir});N.CQ.door.open=N.CQ.door.unl=true;set(1.5,14.5);N.ryn.x=a[0];N.ryn.z=a[1];N.S.follow=false;step(k*.7);if(N.S.over)continue;if(b){N.go(b[0],b[1]);idle();step(6);if(!N.S.over&&N.ryn.x===b[0]&&N.ryn.z===b[1])g++}else{N.go(11.5,2.5);N.ryn.job={k:'gem'};let i=0;while(!N.S.over&&!N.S.got&&i++<400)N.step(1);if(N.S.got)g++}}o[nm]=Math.round(g/n*100)}return o}
/* Ritter an der Zelle: Bram klopft bei (14.5,15.5), Ryn aus Nische a zur Zelle */
function ritter(a=[17.5,12.5],kn=[14.5,15.5],n=20){let g=0,L={};for(let k=0;k<n;k++){RST(0);Object.assign(N.S,{key:true,pin:true,got:true});N.CQ.door.open=N.CQ.door.unl=true;const b=N.S.spotted;set(17.5,17.5);N.S.follow=false;N.ryn.x=a[0];N.ryn.z=a[1];step(k*2.9);if(N.S.over||N.S.spotted>b){L.sitz=(L.sitz||0)+1;continue}
 ist(true);N.go(kn[0],kn[1]);idle();N.duoKnock();N.S.kn=0;N.go(17.5,17.5,true);ist(false);step(2.2);N.go(21.5,13.5);N.ryn.job={k:'cell'};let i=0;while(!N.S.over&&!N.S.free&&N.S.spotted===b&&i++<400)N.step(1);if(N.S.free&&N.S.spotted===b)g++;else{const s=N.S.over?'over':N.S.spotted>b?(N.guards.findIndex(q=>q.state==='alert')+' '+(near2(N.guards)||'')):'zeit';L[s]=(L[s]||0)+1}N.S.cine=null}return[Math.round(g/n*100),L]}
function near2(gs){const g=gs.find(q=>q.state==='alert');if(!g||!g.last)return'';const B=N.ryn.isB?N.ryn:N.bram;return Math.hypot(g.last.x-B.x,g.last.z-B.z)<.6?'Bram':'Ryn '+(g.last.x|0)+','+(g.last.z|0)}
Object.assign(window,{knack,runde3,mond,ritter})
/* Startplatz: 3 min einfach stehen bleiben (Texte lesen) */
function start(){RST(0);const b=N.S.spotted;step(180);return N.S.spotted>b||N.S.over?'NEIN '+Math.round(N.S.t):'ok'}
Object.assign(window,{start})
/* Kapitel 2 mit echtem Tippen auf die Türen; lure = 'bell'/'horse'/'' in Halle, l2 = im Gang */
function runde2(lure='',l2=''){RST(0);const R=[],st=()=>N.guards.map(g=>g.lv?g.lv[0]:'-').join(''),z=()=>[N.S.bell,N.S.horse,st(),N.S.spotted,!!N.S.over].join(' ');
 const tuer=key=>{const D=N.DOORS[key],[i,j]=key.split(',').map(Number);for(let w=0;w<60;w++){const m=merke();draw(60);const p=N.scr(i+.5,.6,j+.5);N.tap(p[0],p[1]);for(let q=0;q<80&&!D.open&&!N.S.over;q++)N.step(1);if(D.open){const v=j<8?[10.5,2.5]:[16.5,12.5];N.go(v[0],v[1]);idle();step(1)}if(D.open&&N.S.spotted===m.S.spotted&&!N.S.over)return w;zurueck(m);D.open=false;N.step(14)}return'NIE'};
 const geh=(...P)=>{for(const q of P){R.push(q+': '+weg(q[0],q[1],{end:q[0]===23.5}));step(3);R.push(z())}};
 if(lure){N.cpLure(lure);cine();step(10)}geh([1.5,9.5],[1.5,5.5],[10.5,2.5]);R.push('Tür 1: '+tuer('11,3'));geh([10.5,2.5],[12.5,1.5]);if(l2){N.cpLure(l2);cine();step(10)}geh([16.5,7.5],[16.5,12.5]);R.push('Tür 2: '+tuer('17,14'));geh([16.5,12.5],[18.5,15.5],[26.5,9.5],[26.5,4.5],[23.5,1.5]);return R}
Object.assign(window,{runde2})
/* Schlenderprobe: beide Knöpfe sofort drücken und ohne Verstecken durchlaufen – wie viele von n Startzeiten kommen an? (soll wenig sein) */
function bummel(n=20){let g=0;const wo={};for(let k=0;k<n;k++){RST(k*2.3);const b=N.S.spotted;for(const q in N.DOORS)N.DOORS[q].open=true;N.S.follow=true;N.cpLure('bell');cine();N.cpLure('horse');cine();step(6);
 for(const[x,z]of[[10.5,3.5],[14.5,3.5],[14.5,14.5],[18.5,14.5],[23.5,13.5],[23.5,1.5]]){if(N.S.over)break;N.go(x,z);idle();step(1.5)}
 const s=N.S.spotted>b||N.S.over&&N.ryn.z>3;if(!s)g++;else{const r=N.ryn.x<11.5?'Halle':N.ryn.x<17.5?'Gang':'Vorraum';wo[r]=(wo[r]||0)+1}}return[g+'/'+n,wo]}
/* Diadem: Tipps rund um den Sockel */
function gemtipps(){let ok=0,n=0,bad=[];for(let a=-1.5;a<=1.5;a+=.5)for(let b=0;b<=1.6;b+=.4){RST(0);N.guards.forEach(q=>Object.assign(q,{down:true,found:true,downT:1e9,stored:true}));Object.assign(N.S,{key:true,pin:true,mir:3});N.CQ.door.open=true;N.S.follow=false;N.ryn.x=10.5;N.ryn.z=5.5;draw(40);const p=N.scr(N.CQ.gem.x+a,b>1?1.2:0,1.5+(b>1?.1:b));N.tap(p[0],p[1]);n++;const J=N.ryn.job;if(J&&J.k==='gem')ok++;else bad.push([a,b])}return[ok,n,bad]}
Object.assign(window,{bummel,gemtipps})
