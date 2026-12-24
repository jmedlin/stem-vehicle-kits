// Draws a kit's real model as clean, outlined pictures. No dependencies.
import fs from 'node:fs'; import zlib from 'node:zlib';
export const IN=25.4;
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],mul=(a,s)=>a.map(v=>v*s),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
 cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l)};
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
export function load(file){
  const d=JSON.parse(fs.readFileSync(file)),raw=s=>{const b=Buffer.from(s,'base64');return b.buffer.slice(b.byteOffset,b.byteOffset+b.length)};
  const shapes={};for(const[k,s]of Object.entries(d.shapes)){const idx=new Uint32Array(raw(s.indices)),P=new Float32Array(raw(s.positions)),N=new Float32Array(raw(s.normals)),face=new Uint16Array(idx.length/3);
    s.faces.forEach((f,i)=>{for(let t=f.first;t<f.first+f.count;t++)face[t]=i});shapes[k]={P,N,idx,face}}
  const bodies={};for(const b of d.bodies){const m=b.matrix,s=shapes[b.shape],n=s.P.length/3,P=new Float32Array(n*3),N=new Float32Array(n*3);
    for(let i=0;i<n;i++){const[x,y,z]=[s.P[3*i],s.P[3*i+1],s.P[3*i+2]],[u,v,w]=[s.N[3*i],s.N[3*i+1],s.N[3*i+2]];
      for(let r=0;r<3;r++){P[3*i+r]=m[r]*x+m[4+r]*y+m[8+r]*z+m[12+r];N[3*i+r]=m[r]*u+m[4+r]*v+m[8+r]*w}}
    bodies[b.id.split('#').pop()]={P,N,idx:s.idx,face:s.face,color:b.color,file:b.file,shape:b.shape,material:b.material}}
  return bodies}
/** A bent tube along points (inches), for bands, cords, wires and hoses */
export function tube({points,d=.1,closed=false,color='#c98f4a'}){
  let p=points.map(q=>mul(q,IN));for(let k=0;k<3;k++){const q=[],n=p.length;for(let i=0;i<n;i++){const a=p[i],b=p[(i+1)%n];if(!closed&&i==n-1)break;if(!closed&&i==0)q.push(a);q.push(add(mul(a,.75),mul(b,.25)),add(mul(a,.25),mul(b,.75)));if(!closed&&i==n-2)q.push(b)}p=q}
  const n=p.length,S=12,P=[],N=[],idx=[],face=[];let u=null;
  for(let i=0;i<n;i++){const t=unit(sub(p[closed?(i+1)%n:Math.min(i+1,n-1)],p[closed?(i+n-1)%n:Math.max(i-1,0)]));if(!u)u=unit(cross(t,Math.abs(t[2])<.9?[0,0,1]:[1,0,0]));u=unit(sub(u,mul(t,dot(u,t))));const v=cross(t,u);
    for(let s=0;s<S;s++){const a=2*Math.PI*s/S,q=add(mul(u,Math.cos(a)),mul(v,Math.sin(a)));P.push(...add(p[i],mul(q,d*IN/2)));N.push(...q)}}
  for(let i=0;i<(closed?n:n-1);i++)for(let s=0;s<S;s++){const a=i*S+s,b=i*S+(s+1)%S,c=((i+1)%n)*S+s,e=((i+1)%n)*S+(s+1)%S;idx.push(a,b,c,b,e,c);face.push(0,0)}
  return{P:Float32Array.from(P),N:Float32Array.from(N),idx:Uint32Array.from(idx),face:Uint16Array.from(face),color}}
export const box=b=>{const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=0;i<b.P.length;i++){const r=i%3,v=b.P[i];if(v<lo[r])lo[r]=v;if(v>hi[r])hi[r]=v}return{lo,hi,mid:lo.map((v,i)=>(v+hi[i])/2)}};
/** items: [{mesh, off:[in], fade}] · view: {toward, up, zoom, shift:[u,v]} · returns {png, at(pointMm)} */
export function draw(items,{toward,up=[0,0,1],zoom=1,shift=[0,0]},W,H,{pad=.08,fit=null,ss=2,extra=[]}={}){
  const f=unit(toward),r=unit(cross(up,f)),u=cross(f,r);let lo=[1e9,1e9],hi=[-1e9,-1e9];
  const grow=q=>{const a=dot(q,r),b=dot(q,u);lo=[Math.min(lo[0],a),Math.min(lo[1],b)];hi=[Math.max(hi[0],a),Math.max(hi[1],b)]};
  for(const it of(fit||items)){const o=mul(it.off||[0,0,0],IN),P=it.mesh.P;for(let i=0;i<P.length;i+=3)grow([P[i]+o[0],P[i+1]+o[1],P[i+2]+o[2]])}
  for(const q of extra)grow(mul(q,IN));
  const w=W*ss,h=H*ss,sc=Math.min(w*(1-2*pad)/(hi[0]-lo[0]),h*(1-2*pad)/(hi[1]-lo[1]))*zoom,cx=(lo[0]+hi[0])/2+shift[0]*IN,cy=(lo[1]+hi[1])/2+shift[1]*IN;
  const X=q=>w/2+(dot(q,r)-cx)*sc,Y=q=>h/2-(dot(q,u)-cy)*sc;
  const Z=new Float32Array(w*h).fill(-1e9),B=new Uint16Array(w*h),F=new Uint32Array(w*h),NX=new Float32Array(w*h),NY=new Float32Array(w*h),NZ=new Float32Array(w*h);
  items.forEach((it,bi)=>{const{P,N,idx,face}=it.mesh,o=mul(it.off||[0,0,0],IN),n=P.length/3,sx=new Float32Array(n),sy=new Float32Array(n),sz=new Float32Array(n);
    for(let i=0;i<n;i++){const q=[P[3*i]+o[0],P[3*i+1]+o[1],P[3*i+2]+o[2]];sx[i]=X(q);sy[i]=Y(q);sz[i]=dot(q,f)}
    for(let t=0;t<idx.length;t+=3){const a=idx[t],b=idx[t+1],c=idx[t+2],ar=(sx[b]-sx[a])*(sy[c]-sy[a])-(sx[c]-sx[a])*(sy[b]-sy[a]);if(Math.abs(ar)<1e-6)continue;
      const x0=Math.max(0,Math.floor(Math.min(sx[a],sx[b],sx[c]))),x1=Math.min(w-1,Math.ceil(Math.max(sx[a],sx[b],sx[c]))),y0=Math.max(0,Math.floor(Math.min(sy[a],sy[b],sy[c]))),y1=Math.min(h-1,Math.ceil(Math.max(sy[a],sy[b],sy[c])));
      for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const px=x+.5,py=y+.5,wb=((px-sx[a])*(sy[c]-sy[a])-(sx[c]-sx[a])*(py-sy[a]))/ar,wc=((sx[b]-sx[a])*(py-sy[a])-(px-sx[a])*(sy[b]-sy[a]))/ar,wa=1-wb-wc;if(wa<-1e-4||wb<-1e-4||wc<-1e-4)continue;
        const z=wa*sz[a]+wb*sz[b]+wc*sz[c],k=y*w+x;if(z<=Z[k])continue;Z[k]=z;B[k]=bi+1;F[k]=face[t/3];
        NX[k]=wa*N[3*a]+wb*N[3*b]+wc*N[3*c];NY[k]=wa*N[3*a+1]+wb*N[3*b+1]+wc*N[3*c+1];NZ[k]=wa*N[3*a+2]+wb*N[3*b+2]+wc*N[3*c+2]}}});
  const L1=unit(add(add(mul(f,.6),mul(u,.9)),mul(r,-.5))),L2=unit(add(f,mul(r,.7))),C=new Float32Array(w*h*4);
  for(let k=0;k<w*h;k++){if(!B[k])continue;const it=items[B[k]-1];let n=unit([NX[k],NY[k],NZ[k]]);if(dot(n,f)<0)n=mul(n,-1);const s=.56+.36*Math.max(0,dot(n,L1))+.16*Math.max(0,dot(n,L2));let c=hex(it.color||it.mesh.color).map(v=>Math.min(255,v*s));if(it.fade)c=c.map(v=>v+(250-v)*it.fade);C.set([...c,255],k*4)}
  // Outlines: thick round each new part, thin on its creases
  const mark=(k,rad,c)=>{const x=k%w,y=(k/w)|0;for(let j=-rad;j<=rad;j++)for(let i=-rad;i<=rad;i++){if(i*i+j*j>rad*rad+.5)continue;const X=x+i,Y=y+j;if(X<0||Y<0||X>=w||Y>=h)continue;const q=(Y*w+X)*4;C[q]=c[0];C[q+1]=c[1];C[q+2]=c[2];C[q+3]=255}};
  const thin=[],thick=[],gap=2.2;
  for(let y=0;y<h-1;y++)for(let x=0;x<w-1;x++){const k=y*w+x;for(const q of[k+1,k+w]){if(!B[k]&&!B[q])continue;const front=Z[k]>=Z[q]?k:q,it=items[B[front]-1];
    if(B[k]!=B[q]||Math.abs(Z[k]-Z[q])>gap+30/sc)thick.push([front,it.fade?0:1]);
    else if(F[k]!=F[q]&&NX[k]*NX[q]+NY[k]*NY[q]+NZ[k]*NZ[q]<.9)thin.push([front,it.fade?0:1])}}
  for(const[k,n]of thin)mark(k,n?1:0,n?[70,62,55]:[150,143,136]);
  for(const[k,n]of thick)if(!n)mark(k,1,[122,114,107]);for(const[k,n]of thick)if(n)mark(k,Math.round(ss*1.25),[30,26,24]);
  const out=Buffer.alloc((W*4+1)*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){let a=0,c=[0,0,0];for(let j=0;j<ss;j++)for(let i=0;i<ss;i++){const q=((y*ss+j)*w+x*ss+i)*4;a+=C[q+3];for(let m=0;m<3;m++)c[m]+=C[q+m]*C[q+3]/255}
    const o=y*(W*4+1)+1+x*4,g=a/255;for(let m=0;m<3;m++)out[o+m]=g?c[m]/g:255;out[o+3]=a/(ss*ss)}
  const T=new Int32Array(256).map((_,n)=>{for(let k=0;k<8;k++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n}),crc=b=>{let c=-1;for(const v of b)c=T[(c^v)&255]^(c>>>8);return(c^-1)>>>0},chunk=(t,d)=>{const b=Buffer.concat([Buffer.from(t),d]),l=Buffer.alloc(4),e=Buffer.alloc(4);l.writeUInt32BE(d.length);e.writeUInt32BE(crc(b));return Buffer.concat([l,b,e])};
  const ih=Buffer.alloc(13);ih.writeUInt32BE(W);ih.writeUInt32BE(H,4);ih.set([8,6,0,0,0],8);
  return{png:Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),chunk('IHDR',ih),chunk('IDAT',zlib.deflateSync(out,{level:7})),chunk('IEND',Buffer.alloc(0))]),at:q=>[X(q)/ss,Y(q)/ss]}}
