// node info.mjs NAME [project]: lists a kit's bodies with centers and sizes in inches, to write its data from
import{fileURLToPath}from'node:url';
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import{load,box,IN}from'./render.mjs';import{kitProject,built,how}from'./exports.mjs';
const w=fs.mkdtempSync(path.join(os.tmpdir(),'info-')),P=kitProject(process.argv[3]||fileURLToPath(new URL('../model',import.meta.url)),process.argv[2],w),M=load(built(P,w,w+'/log.txt'));
for(const[n,b]of Object.entries(M)){const x=box(b);console.log(n.padEnd(24),b.file.padEnd(26),how(P,b.file).by.padEnd(6),'mid',x.mid.map(v=>(v/IN).toFixed(2)).join(','),' size',x.lo.map((v,i)=>((x.hi[i]-v)/IN).toFixed(2)).join('x'),b.color,b.material)}
