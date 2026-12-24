import{fileURLToPath}from'node:url';
// node new_kit.mjs ASSEMBLY kits/NAME.json: starts a kit's data file, with its parts and counts read from the model
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import{load}from'./render.mjs';import{kitProject,built,how}from'./exports.mjs';
const[name,out]=process.argv.slice(2);if(fs.existsSync(out))throw Error(out+' exists already');
const w=fs.mkdtempSync(path.join(os.tmpdir(),'new-')),P=kitProject(fileURLToPath(new URL('../model',import.meta.url)),name,w),M=load(built(P,w,w+'/log.txt')),S={};for(const[n,b]of Object.entries(M))(S[b.shape]??={n:[],f:b.file}).n.push(n);
const title=/assembly "([^"]+)"/.exec(fs.readFileSync(P+'/main.asm.txt','utf8'))[1],seen={};
const parts=Object.values(S).map(s=>{let t=how(P,s.f).title.replace(/, [\d./ ]+ (in|inch|mm).*$/,'');seen[t]=(seen[t]||0)+1;if(seen[t]>1)t+=' '+seen[t];return{name:t,count:s.n.length,bodies:[s.n[0]]}});
fs.writeFileSync(out,JSON.stringify({assembly:name,title,parts,tools:[],steps:[]},null,1));console.log(out,parts.length,'different parts');
