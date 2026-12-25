// CAD=path/to/cad node meshes.mjs OUTDIR [MODELDIR]: writes each finished kit's meshes, colors and materials for render.py
import fs from'node:fs';import os from'node:os';import path from'node:path';import{fileURLToPath}from'node:url';
import{load,box,tube}from'../guide-generator/render.mjs';import{kitProject,built}from'../guide-generator/exports.mjs';
const OUT=path.resolve(process.argv[2]),src=process.argv[3]||fileURLToPath(new URL('../model',import.meta.url));fs.mkdirSync(OUT,{recursive:true});
const kits=['dragster','sail_car','locomotive','helicopter','night_bus','dump_truck','tank','paddle_boat','moon_rover','cable_car'];
// The hose and the wires bend, so they aren't in the model. Each guide's cover draws them, from its data file
const K=new URL('../guide-generator/kits/',import.meta.url),data=Object.fromEntries(fs.readdirSync(K).map(f=>JSON.parse(fs.readFileSync(new URL(f,K)))).map(d=>[d.assembly.replace('.asm',''),d]));
const b64=a=>Buffer.from(a.buffer,a.byteOffset,a.byteLength).toString('base64');
for(const kit of kits){const w=fs.mkdtempSync(path.join(os.tmpdir(),'mesh-')),M=load(built(kitProject(src,kit,w),w,w+'/log.txt')),hero=data[kit].hero||{};
  for(const n of hero.hide||[])delete M[n];(hero.extras||[]).forEach((e,i)=>M['bent_'+i]={...tube(e),file:null});
  const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9],parts=Object.entries(M).map(([name,m])=>{const b=box(m);for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],b.lo[i]);hi[i]=Math.max(hi[i],b.hi[i])}
    return{name,file:m.file||'',material:!m.file?'Silicone':/material "([^"]+)"/.exec(fs.readFileSync(`${src}/${m.file}.txt`,'utf8'))?.[1]||'',color:m.color,P:b64(m.P),N:b64(m.N),idx:b64(Uint32Array.from(m.idx))}});
  fs.writeFileSync(`${OUT}/${kit}.json`,JSON.stringify({kit,lo,hi,parts}));console.log(kit,parts.length,'parts',hi.map((v,i)=>(v-lo[i]).toFixed(0)).join(' x '),'mm, z',lo[2].toFixed(1),'x mid',((lo[0]+hi[0])/2).toFixed(0),'y mid',((lo[1]+hi[1])/2).toFixed(0))}
