// Pagina di Minicompo: apertura legata allo scorrimento e scelta dei colori. Usa three.js r128 (three.min.js, licenza MIT).
(()=>{'use strict';
const BASE=new URL('.',document.currentScript.src).href,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const T=JSON.parse($('#dati').textContent),calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const webgl=(()=>{try{return !!document.createElement('canvas').getContext('webgl')}catch{return false}})();
const segue=webgl&&!calmo; // l'apertura segue lo scorrimento solo se il 3D può partire
const apre=$('.apre'),testi=$$('.testi>div'),pA=$('.apre .palco'),pC=$('.colori .palco');
if(!segue)document.documentElement.classList.remove('js');

/* colori */
let sel=0;const mat=[];
function colora(i){sel=i;const c=T.colori[i];$('.colori').style.setProperty('--sf',c[1]);
 $$('.scelte button').forEach((b,k)=>b.setAttribute('aria-pressed',k===i));
 $$('.fili li').forEach((li,k)=>{li.querySelector('i').style.background=c[2+k][0];li.querySelector('b').textContent=c[2+k][1]});
 mat.forEach((m,k)=>m.color.set(c[2+k][0]).convertSRGBToLinear());disegna()}
$$('.scelte button').forEach((b,i)=>b.onclick=()=>colora(i));

/* scena */
let r=null,cam,scena,gruppo,terra,cv,pose=[],np=1,suolo,cima,alto=500,chiede=false,dove=pA;
const stretto=matchMedia('(max-width:900px)');let passo=0,s=0,sV=0,cAz=40,cEl=15,ap=1,apV=1;
// passo dello scorrimento, posa del modello (0-14), angolo della camera, altezza della camera
const K=[[0,0,-53,18],[.4,0,-53,18],[1,0,-40,-46],[1.4,0,-40,-46],[1.75,0,-52,-16],[2.3,4,-52,-13],[2.65,4,42,-13],[3.25,8,50,-13],[3.6,8,-24,13],[4.15,9,-20,16],[4.45,9,-46,15],[5,14,-54,15],[5.4,14,-54,15]];
const dolce=x=>x*x*(3-2*x);
function chiave(x){let i=0;while(i<K.length-2&&x>K[i+1][0])i++;const a=K[i],b=K[i+1],f=dolce(Math.max(0,Math.min(1,(x-a[0])/(b[0]-a[0]))));return[1,2,3].map(k=>a[k]+(b[k]-a[k])*f)}
let A,B,Q,U;
function posa(t){const i=Math.min(np-2,Math.floor(t)),f=t-i;for(const m of pose){A.copy(m.p[i]).lerp(m.p[i+1],f);Q.copy(m.q[i]).slerp(m.q[i+1],f);m.o.matrix.compose(A,Q,U);m.o.matrixWorldNeedsUpdate=true}
 const z=suolo[i]+(suolo[i+1]-suolo[i])*f;gruppo.position.z=-z;alto=cima[i]+(cima[i+1]-cima[i])*f-z}
function disegna(){if(r&&!chiede){chiede=true;requestAnimationFrame(quadro)}}
function quadro(){chiede=false;let t,az,el,ancora=false;
 if(dove===pA){s+=(sV-s)*.16;if(Math.abs(sV-s)>.0015)ancora=true;else s=sV;[t,az,el]=chiave(s)}
 else{ap+=(apV-ap)*(calmo?1:.075);if(Math.abs(apV-ap)>.002)ancora=true;else ap=apV;t=ap*(np-1);az=cAz;el=cEl}
 posa(t);az*=Math.PI/180;el*=Math.PI/180;const w=dove.clientWidth;let h=dove.clientHeight;if(!w||!h)return;
 // sul telefono il modello sta sotto il testo: lo spazio libero cambia dalla prima schermata ai passi
 let y=0;if(dove===pA&&stretto.matches){const f=dolce(Math.max(0,Math.min(1,(s-.3)/.7)));y=36*(1-f)+16*f;h-=y+22+testi[0].offsetHeight*(1-f)+passo*f}r.setViewport(0,y,w,h);
 cam.aspect=w/h;const f=Math.tan(cam.fov*Math.PI/360),L=460*Math.abs(Math.sin(az)),d=Math.max((460*Math.abs(Math.cos(az))+(110+110*Math.min(1,Math.max(0,t-9)/4))*Math.abs(Math.sin(az)))/f/cam.aspect,(alto*.5*Math.cos(el)+L*Math.abs(Math.sin(el)))/f)*1.14+L*Math.cos(el)*.55;
 const c=new THREE.Vector3(0,0,alto*.49);cam.position.set(Math.cos(az)*Math.cos(el),Math.sin(az)*Math.cos(el),Math.sin(el)).multiplyScalar(d).add(c);cam.lookAt(c);cam.updateProjectionMatrix();
 terra.visible=el>.02;r.render(scena,cam);if(ancora)disegna()}
function misura(){if(!r)return;passo=Math.max(...testi.slice(1).map(d=>d.offsetHeight));r.setSize(dove.clientWidth,dove.clientHeight,false);disegna()}
const copia=document.createElement('canvas');copia.className='su';copia.setAttribute('aria-hidden','true');
function metti(p){if(!r||p===dove)return;
 // quando la scena passa ai colori, nella prima sezione resta una copia ferma dell'ultima immagine
 if(dove===pA){s=sV;quadro();copia.width=cv.width;copia.height=cv.height;copia.getContext('2d').drawImage(cv,0,0);pA.append(copia)}
 dove=p;p.append(cv);pA.classList.add('vivo');p.classList.add('vivo');mat.forEach((m,k)=>m.color.set(T.colori[p===pA?0:sel][2+k][0]).convertSRGBToLinear());misura();quadro();if(p===pA)copia.remove()}

/* scorrimento */
let ora=-1;
function scorre(){if(segue){const b=apre.getBoundingClientRect(),p=Math.max(0,Math.min(1,(64-b.top)/(b.height-innerHeight)));sV=p*5.4;const n=Math.min(5,Math.round(sV));
  if(n!==ora){ora=n;testi.forEach((d,i)=>d.classList.toggle('ora',i===n))}apre.classList.toggle('mosso',sV>.12)}
 if(r){const c=pC.getBoundingClientRect();metti(!segue||c.top<innerHeight*.98?pC:pA);disegna()}}
addEventListener('scroll',scorre,{passive:true});addEventListener('resize',()=>{scorre();misura()});
testi[0].addEventListener('focusin',()=>{if(segue&&ora>0)scrollTo({top:0})});scorre();colora(0);

/* girare con il dito, aprire e chiudere */
let giu=null;pC.addEventListener('pointerdown',e=>{if(r){giu=[e.clientX,e.clientY];pC.setPointerCapture(e.pointerId)}});
pC.addEventListener('pointermove',e=>{if(!giu)return;cAz-=(e.clientX-giu[0])*.45;if(e.pointerType==='mouse')cEl=Math.max(-70,Math.min(80,cEl+(e.clientY-giu[1])*.35));giu=[e.clientX,e.clientY];disegna()});
for(const n of['pointerup','pointercancel'])pC.addEventListener(n,()=>{giu=null});
const bA=$('#apri');bA.onclick=()=>{apV=apV?0:1;bA.textContent=apV?T.chiudi:T.apri;disegna()};

$$('.menu a').forEach(a=>a.onclick=()=>{$('.menu').open=false});

/* modello */
const u8=x=>{const b=atob(x),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a};
function monta(D){const v=()=>new THREE.Vector3();A=v();B=v();Q=new THREE.Quaternion();U=new THREE.Vector3(1,1,1);
 cv=document.createElement('canvas');cv.setAttribute('aria-hidden','true');r=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true});r.setPixelRatio(Math.min(devicePixelRatio,2));r.outputEncoding=THREE.sRGBEncoding;r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;
 scena=new THREE.Scene();cam=new THREE.PerspectiveCamera(26,1,200,12000);cam.up.set(0,0,1);gruppo=new THREE.Group();scena.add(gruppo,new THREE.HemisphereLight('#ffffff','#b9b2a6',.72));
 const l=new THREE.DirectionalLight('#fff6e8',.78);l.position.set(900,-900,1900);l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.radius=5;l.shadow.bias=-.0006;l.shadow.normalBias=1.2;Object.assign(l.shadow.camera,{left:-800,right:800,top:900,bottom:-800,near:300,far:4200});scena.add(l);
 const k=new THREE.DirectionalLight('#dfeaff',.34);k.position.set(-1200,900,-300);scena.add(k);
 terra=new THREE.Mesh(new THREE.PlaneGeometry(9000,9000),new THREE.ShadowMaterial({opacity:.2}));terra.receiveShadow=true;scena.add(terra);
 for(let i=0;i<3;i++)mat.push(new THREE.MeshStandardMaterial({roughness:.72,metalness:0}));
 const geo=D.shapes.map(x=>{const g=new THREE.BufferGeometry(),q=new Int16Array(u8(x.p).buffer),p=new Float32Array(q.length);for(let i=0;i<q.length;i++)p[i]=q[i]/50;
  g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(new Int8Array(u8(x.n).buffer),3,true));const ib=u8(x.i).buffer;g.setIndex(new THREE.BufferAttribute(x.w?new Uint32Array(ib):new Uint16Array(ib),1));g.computeBoundingBox();return g});
 const altri={},M=new THREE.Matrix4(),bb=new THREE.Box3();np=D.pose;suolo=Array(np).fill(1e9);cima=Array(np).fill(-1e9);
 for(const b of D.bodies){const met=/^#(c9cdd2|9aa0a6|b9bec4|b4b9be|c0963c|8c9299)$/.test(b.c);
  const o=new THREE.Mesh(geo[b.s],typeof b.c==='number'?mat[b.c]:altri[b.c]||(altri[b.c]=new THREE.MeshStandardMaterial({color:new THREE.Color(b.c).convertSRGBToLinear(),roughness:met?.42:.78,metalness:met?.35:0})));
  o.matrixAutoUpdate=false;o.castShadow=o.receiveShadow=true;gruppo.add(o);const una=b.m.length<2;
  b.m.forEach((m,i)=>{M.fromArray(m);bb.copy(geo[b.s].boundingBox).applyMatrix4(M);for(let j=una?0:i;j<(una?np:i+1);j++){suolo[j]=Math.min(suolo[j],bb.min.z);cima[j]=Math.max(cima[j],bb.max.z)}});
  if(una){o.matrix.fromArray(b.m[0]);o.matrixWorldNeedsUpdate=true}else{const p=[],q=[];for(const m of b.m){const a=v(),c=new THREE.Quaternion();M.fromArray(m).decompose(a,c,v());p.push(a);q.push(c)}pose.push({o,p,q})}}
 s=sV;dove=null;const c=pC.getBoundingClientRect(),p=!segue||c.top<innerHeight*.98?pC:pA;dove=p;p.append(cv);p.classList.add('vivo');mat.forEach((m,j)=>m.color.set(T.colori[p===pA?0:sel][2+j][0]).convertSRGBToLinear());
 new ResizeObserver(misura).observe(pA);new ResizeObserver(misura).observe(pC);misura();quadro();requestAnimationFrame(()=>cv.classList.add('su'));bA.hidden=false;document.documentElement.dataset.modello='pronto'}
const script=u=>new Promise((ok,no)=>{const x=document.createElement('script');x.src=u;x.onload=ok;x.onerror=no;document.head.append(x)});
async function carica(){try{const[,m]=await Promise.all([script(BASE+'three.min.js'),fetch(BASE+'modello.json').then(x=>{if(!x.ok)throw Error(x.status);return x.json()})]);monta(m)}
 catch(e){console.error(e);document.documentElement.classList.remove('js');$('#avviso').textContent=T.errore;document.documentElement.dataset.modello='no'}}
if(!webgl){document.documentElement.dataset.modello='no'}else if(document.readyState==='complete')carica();else addEventListener('load',carica);
})();
