// Makes and reopens the STEP, laser, STL and 3MF files of one kit
import fs from 'node:fs';import path from 'node:path';import zlib from 'node:zlib';import{execFileSync}from'node:child_process';
const CAD=process.env.CAD||'cad',SHEET=304.8,EDGE=6.35,BED=256;
const cad=(project,args,log)=>{let s='';try{s=execFileSync(CAD,[project,...args],{encoding:'utf8',stdio:['ignore','pipe','pipe'],maxBuffer:1<<28,timeout:900000})}catch(e){s=(e.stdout||'')+(e.stderr||'')}fs.appendFileSync(log,'\n== '+args.join(' ')+'\n'+s);const bad=s.split('\n').filter(l=>/^(ERROR|PROBLEM)/.test(l)||/FAULT/.test(l));return{s,bad}};
/** A project with only this kit in it, so that its files hold nothing of the others */
export function kitProject(src,name,work){
  const dst=path.join(work,'project');fs.mkdirSync(dst,{recursive:true});const main=fs.readFileSync(`${src}/${name}.asm.txt`,'utf8');fs.writeFileSync(dst+'/main.asm.txt',main);
  const seen=new Set(),pull=t=>{for(const[,f]of t.matchAll(/(?:part|assembly|import)\("([^"]+)"/g))if(!seen.has(f)){seen.add(f);const p=`${src}/${f}.txt`;fs.copyFileSync(p,`${dst}/${f}.txt`);pull(fs.readFileSync(p,'utf8'))}};pull(main);
  fs.writeFileSync(dst+'/build_it.tab.txt',JSON.stringify({title:'Build it',about:'Kit files',show:'build',format:'4.156',...([...seen].some(f=>/^\s*made by laser/m.test(fs.readFileSync(`${dst}/${f}.txt`,'utf8')))?{cut:{laser:{sheet:['11.5 in','11.5 in'],margin:'0.1 in'}}}:{})}));
  return dst}
export const built=(project,work,log)=>{const f=work+'/built.json',r=cad(project,['--built',f],log);if(!fs.existsSync(f))throw Error('No model: '+r.bad.join('\n'));return f};
export const how=(project,file)=>{const t=fs.readFileSync(`${project}/${file}.txt`,'utf8');return{by:/^\s*bought/m.test(t)?'buy':/^\s*made by (\w+)/m.exec(t)?.[1]||'?',buy:/designation "([^"]*)"/.exec(t)?.[1],title:/part "([^"]+)"/.exec(t)?.[1]}};
// ---- laser
const numbers=s=>s.match(/-?\d*\.?\d+(?:e-?\d+)?/gi).map(Number);
function loops(svg,problems){const out=[];for(const[,a]of svg.matchAll(/<path\s([^>]*)>/g)){const d=/\bd="([^"]+)"/.exec(a)[1],stroke=/stroke="([^"]+)"/.exec(a)?.[1],fill=/fill="([^"]+)"/.exec(a)?.[1];if(/[^MLHVZmlhvz\d\s.,e-]/.test(d))problems.push('Laser: a path has a curve that the DXF writer does not read');
    for(const part of d.split(/(?=M)/)){const p=[];for(const[,c,v]of part.matchAll(/([MLHV])([^MLHVZ]*)/g)){const n=numbers(v);if(c=='H')p.push([n[0],p.at(-1)[1]]);else if(c=='V')p.push([p.at(-1)[0],n[0]]);else for(let i=0;i<n.length;i+=2)p.push([n[i],n[i+1]])}
      if(p.length>1)out.push({p:p.map(([x,y])=>[x*25.4/96,y*25.4/96]),layer:fill&&fill!='none'?'ENGRAVE':stroke=='#0000ff'?'CUT_INSIDE':'CUT_OUTLINE'})}}return out}
const area=p=>Math.abs(p.reduce((s,a,i)=>{const b=p[(i+1)%p.length];return s+a[0]*b[1]-b[0]*a[1]},0)/2);
function round(p){if(p.length<14)return null;const q=Math.hypot(p[0][0]-p.at(-1)[0],p[0][1]-p.at(-1)[1])<1e-3?p.slice(0,-1):p,c=[0,1].map(k=>(Math.min(...q.map(v=>v[k]))+Math.max(...q.map(v=>v[k])))/2),r=q.map(v=>Math.hypot(v[0]-c[0],v[1]-c[1])),m=Math.max(...r);return m-Math.min(...r)<.03?{c,r:m}:null}
export function laser(project,dir,work,log,problems){
  const r=cad(project,['--svg',work+'/s.svg'],log),files=fs.readdirSync(work).filter(f=>/^s(-\d+)?.*\.svg$/.test(f)).sort();if(!files.length){problems.push('Laser: no sheets');return[]}problems.push(...r.bad);fs.mkdirSync(dir,{recursive:true});
  const info=[];
  files.forEach((f,i)=>{const src=fs.readFileSync(work+'/'+f,'utf8'),w=/width="([\d.]+)mm" height="([\d.]+)mm"/.exec(src);if(+w[1]>SHEET||+w[2]>SHEET)problems.push('Laser: a sheet is larger than 12 x 12 in');
    const pad=EDGE*96/25.4,full=SHEET*96/25.4,name=`sheet-${i+1}`,svg=src.replace(/<svg [^>]*>/,`<svg xmlns="http://www.w3.org/2000/svg" width="12in" height="12in" viewBox="${-pad} ${-pad} ${full} ${full}">`);fs.writeFileSync(`${dir}/${name}.svg`,svg);
    // The same sheet as DXF, in mm, with (0, 0) at the sheet's lower left
    const L=loops(src,problems),out=['0','SECTION','2','HEADER','9','$ACADVER','1','AC1009','9','$INSUNITS','70','4','9','$MEASUREMENT','70','1','0','ENDSEC','0','SECTION','2','TABLES','0','TABLE','2','LAYER','70','3'];
    for(const[n,c]of[['CUT_INSIDE',5],['CUT_OUTLINE',1],['ENGRAVE',3]])out.push('0','LAYER','2',n,'70','0','62',c,'6','CONTINUOUS');out.push('0','ENDTAB','0','ENDSEC','0','SECTION','2','ENTITIES');
    const n=v=>+v.toFixed(4),fx=v=>n(v+EDGE),fy=v=>n(SHEET-EDGE-v);
    for(const l of L){const o=round(l.p);if(o){out.push('0','CIRCLE','8',l.layer,'10',fx(o.c[0]),'20',fy(o.c[1]),'30',0,'40',n(o.r));continue}out.push('0','POLYLINE','8',l.layer,'66',1,'70',1,'10',0,'20',0,'30',0);let q=l.p;if(Math.hypot(q[0][0]-q.at(-1)[0],q[0][1]-q.at(-1)[1])<1e-3)q=q.slice(0,-1);for(const[x,y]of q)out.push('0','VERTEX','8',l.layer,'10',fx(x),'20',fy(y),'30',0);out.push('0','SEQEND')}
    out.push('0','ENDSEC','0','EOF');fs.writeFileSync(`${dir}/${name}.dxf`,out.join('\n')+'\n');
    const xs=L.flatMap(l=>l.p.map(p=>p[0]+EDGE)),ys=L.flatMap(l=>l.p.map(p=>p[1]+EDGE)),c=k=>L.filter(l=>l.layer==k);info.push({name,parts:c('CUT_OUTLINE').length,holes:c('CUT_INSIDE').length,engraved:c('ENGRAVE').length,x:[Math.min(...xs),Math.max(...xs)],y:[Math.min(...ys),Math.max(...ys)],area:c('CUT_OUTLINE').reduce((s,l)=>s+area(l.p),0)-c('CUT_INSIDE').reduce((s,l)=>s+area(l.p),0)})});
  return info}
// Reads a DXF back: its extent in mm, and its cut area
export function readDxf(f){const t=fs.readFileSync(f,'utf8').split(/\r?\n/),E=[];let e=null;for(let i=0;i+1<t.length;i+=2){const c=t[i].trim(),v=t[i+1].trim();if(c=='0'){if(v=='VERTEX')e.p.push([0,0]);else if(v!='SEQEND')E.push(e={type:v,p:[]});continue}if(!e)continue;if(c=='8')e.layer=v;else if(e.type=='CIRCLE'&&/^(10|20|40)$/.test(c))e[c]=+v;else if(e.p.length&&c=='10')e.p.at(-1)[0]=+v;else if(e.p.length&&c=='20')e.p.at(-1)[1]=+v}
  const cuts=E.filter(x=>x.type=='CIRCLE'||x.p.length),X=[],Y=[];let A=0;for(const x of cuts){let a;if(x.type=='CIRCLE'){a=Math.PI*x[40]**2;X.push(x[10]-x[40],x[10]+x[40]);Y.push(x[20]-x[40],x[20]+x[40])}else{a=area(x.p);x.p.forEach(p=>{X.push(p[0]);Y.push(p[1])})}if(x.layer!='ENGRAVE')A+=(x.layer=='CUT_OUTLINE'?1:-1)*a}
  return{count:cuts.length,x:[Math.min(...X),Math.max(...X)],y:[Math.min(...Y),Math.max(...Y)],area:A}}
// ---- prints
export function readStl(f){const b=fs.readFileSync(f),n=b.readUInt32LE(80);if(b.length!=84+50*n)throw Error(f+' is not a binary STL');const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9],T=[];for(let i=0;i<n;i++){const t=[];for(let v=0;v<3;v++){const p=[0,1,2].map(k=>b.readFloatLE(84+50*i+12+12*v+4*k));p.forEach((x,k)=>{lo[k]=Math.min(lo[k],x);hi[k]=Math.max(hi[k],x)});t.push(p)}T.push(t)}
  let flat=0,vol=0;for(const[a,p,q]of T){const u=[p[0]-a[0],p[1]-a[1]],v=[q[0]-a[0],q[1]-a[1]];if([a,p,q].every(x=>Math.abs(x[2]-lo[2])<.01))flat+=Math.abs(u[0]*v[1]-u[1]*v[0])/2;vol+=(a[0]*(p[1]*q[2]-p[2]*q[1])-a[1]*(p[0]*q[2]-p[2]*q[0])+a[2]*(p[0]*q[1]-p[1]*q[0]))/6}
  return{size:hi.map((v,i)=>v-lo[i]),low:lo[2],flat,vol,triangles:n}}
function unzip(f){const b=fs.readFileSync(f),out={};let e=b.length-22;while(b.readUInt32LE(e)!=0x06054b50)e--;let o=b.readUInt32LE(e+16);for(let i=b.readUInt16LE(e+10);i--;){const m=b.readUInt16LE(o+10),s=b.readUInt32LE(o+20),nl=b.readUInt16LE(o+28),h=b.readUInt32LE(o+42),name=b.toString('utf8',o+46,o+46+nl),st=h+30+b.readUInt16LE(h+26)+b.readUInt16LE(h+28),raw=b.subarray(st,st+s);out[name]=(m?zlib.inflateRawSync(raw):raw).toString();o+=46+nl+b.readUInt16LE(o+30)+b.readUInt16LE(o+32)}return out}
export function read3mf(f){const z=unzip(f),x=z['3D/3dmodel.model'],obj={};if(!/unit="millimeter"/.test(x))throw Error(f+' is not in mm');
  for(const[,id,name,body]of x.matchAll(/<object id="(\d+)"[^>]*?name="([^"]*)"[^>]*>([\s\S]*?)<\/object>/g))obj[id]={name,v:[...body.matchAll(/<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"/g)].map(m=>[+m[1],+m[2],+m[3]])};
  const items=[];for(const[,a]of x.matchAll(/<item ([^>]*)\/?>/g)){const o=obj[/objectid="(\d+)"/.exec(a)[1]],t=/transform="([^"]+)"/.exec(a)?.[1].split(/\s+/).map(Number)||[1,0,0,0,1,0,0,0,1,0,0,0],lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(const v of o.v)for(let k=0;k<3;k++){const q=v[0]*t[k]+v[1]*t[3+k]+v[2]*t[6+k]+t[9+k];lo[k]=Math.min(lo[k],q);hi[k]=Math.max(hi[k],q)}items.push({name:o.name,lo,hi})}
  return{items,lo:[0,1,2].map(k=>Math.min(...items.map(i=>i.lo[k]))),hi:[0,1,2].map(k=>Math.max(...items.map(i=>i.hi[k]))),support:/enable_support" value="1"/.test(z['Metadata/model_settings.config']||'')}}
export function prints(project,rows,name,dirs,work,log,problems){
  for(const d of[dirs.stl,dirs.print])fs.mkdirSync(d,{recursive:true});const r=cad(project,['--3mf',`${dirs.print}/${name}.3mf`],log);problems.push(...r.bad);
  const plates=fs.readdirSync(dirs.print).filter(f=>f.endsWith('.3mf')).sort().map(f=>({file:f,...read3mf(dirs.print+'/'+f)}));
  for(const p of plates){if(p.lo[0]<0||p.lo[1]<0||p.hi[0]>BED||p.hi[1]>BED||p.hi[2]>250)problems.push(`${p.file} does not fit the ${BED} mm bed`);for(const i of p.items){if(Math.abs(i.lo[2])>.02)problems.push(`${p.file}: ${i.name} is not on the bed`);if(i.lo[0]<18&&i.lo[1]<28)problems.push(`${p.file}: ${i.name} is in the front left corner that P1 and X1 printers keep clear`)}
    p.items.forEach((a,i)=>p.items.slice(i+1).forEach(b=>{if([0,1].every(k=>a.lo[k]<b.hi[k]&&b.lo[k]<a.hi[k]))problems.push(`${p.file}: check that ${a.name} and ${b.name} are apart`)}))}
  const on=plates.reduce((s,p)=>s+p.items.length,0),want=rows.reduce((s,r)=>s+r.count,0);if(on!=want)problems.push(`The 3MF files hold ${on} parts, but the kit has ${want} printed parts`);
  const stl=rows.map(r=>{const f=`${r.slug}_x${r.count}.stl`,c=cad(project,['--stl',`${dirs.stl}/${f}`,'--on-bed','--body',r.body],log);problems.push(...c.bad);const s=readStl(`${dirs.stl}/${f}`);if(Math.abs(s.low)>.02)problems.push(f+' does not start at height 0');if(s.flat<15)problems.push(`${f} has only ${s.flat.toFixed(1)} mm2 flat on the bed`);
    const twin=plates.flatMap(p=>p.items).filter(i=>i.name==r.title);if(twin.length&&!twin.some(i=>Math.abs(i.hi[2]-i.lo[2]-s.size[2])<.1))problems.push(`${f} lies another way than in the 3MF`);return{file:f,...s,material:r.material}});
  return{plates,stl}}
export function step(project,file,bodies,work,log,problems){
  const r=cad(project,['--step',file],log);problems.push(...r.bad);const t=fs.readFileSync(file,'utf8'),copies=(t.match(/NEXT_ASSEMBLY_USAGE_OCCURRENCE\(/g)||[]).length,solids=(t.match(/MANIFOLD_SOLID_BREP\(/g)||[]).length,n=Object.keys(bodies).length;
  if(copies!=n)problems.push(`The STEP places ${copies} parts, but the kit has ${n}`);
  // Read it back as a new design, to compare each part's place and size
  const back=work+'/back';fs.mkdirSync(back+'/project',{recursive:true});fs.copyFileSync(file,work+'/assembly.step');cad(back+'/project',['--manifest','new','--import',work+'/assembly.step'],log);cad(back+'/project',['--built',work+'/back.json'],log);
  return{copies,solids,back:fs.existsSync(work+'/back.json')?work+'/back.json':null}}
