(()=>{const N=window.NK;document.getElementById('go').click();window.OV=document.createElement('div');OV.id='zz';OV.style.cssText='position:fixed;inset:0;z-index:9999;background:#222;display:flex;flex-wrap:wrap;align-content:flex-start';document.body.append(OV);
const st=document.createElement('style');st.textContent='#zz canvas{position:static!important;width:158px!important;height:250px!important;inset:auto!important}';document.head.append(st);
const cv0=N.renderer.domElement;
window.shot=(x,z,zoom,w=158,h=250,yaw=null,y=.9,el=null)=>{const c=N.cam,p=c.position.clone(),q=c.quaternion.clone(),z0=c.zoom;const dir=p.clone().sub(N.target).normalize();if(yaw!==null){const r=Math.hypot(dir.x,dir.z);dir.x=Math.sin(yaw)*r;dir.z=Math.cos(yaw)*r}if(el!==null){dir.y=el;dir.normalize()}
 const t=N.target.clone().set(x,y,z);c.position.copy(t).addScaledVector(dir,50);c.lookAt(t);c.zoom=zoom;c.updateProjectionMatrix();N.renderer.render(N.scene,c);const k=document.createElement('canvas');k.width=w;k.height=h;const s=cv0.height/h;k.getContext('2d').drawImage(cv0,cv0.width/2-w*s/2,0,w*s,cv0.height,0,0,w,h);OV.append(k);c.zoom=z0;c.position.copy(p);c.quaternion.copy(q);c.updateProjectionMatrix()};
window.clr=()=>OV.innerHTML='';
window.freeze=(e,k,t)=>{for(const n in e.acts){const a=e.acts[n];a.setEffectiveWeight(n===k?1:0);if(n===k)a.time=t*a.getClip().duration}e.mixer.update(0);e.g.updateMatrixWorld(true)};
/* Figur hoch in die Luft stellen: dort verdeckt nichts die Sicht */
window.air=(e,x,z,a)=>{e.g.position.set(x,60,z);e.g.rotation.set(0,a,0);e.g.updateMatrixWorld(true)};})()
