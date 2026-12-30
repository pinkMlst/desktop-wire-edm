
const fs=require('fs'); const L=fs.readFileSync('project files','utf8').split('\n');
const META=eval('('+L[2].replace(/^const META: any = /,'').replace(/;$/,'')+')');
const V64=L[3].match(/"(.*)"/)[1], I64=L[4].match(/"(.*)"/)[1];
const u16=s=>{const b=Buffer.from(s,'base64'); return new Uint16Array(b.buffer,b.byteOffset,b.length/2);};
const vq=u16(V64), iq=u16(I64);
console.log('keys',Object.keys(META), 'items',META.items.length,'vq',vq.length/3,'iq',iq.length/3,'nv',META.nv,'nt',META.nt);
let bad=0;
for(const it of META.items){ if((it.vo+it.vn)*3>vq.length||(it.io+it.tn)*3>iq.length){console.log('range',it.n);bad++;}
 for(let t=0;t<it.tn*3;t++){ if(iq[it.io*3+t]>=it.vn){console.log('idx',it.n,iq[it.io*3+t],it.vn);bad++;break;} } }
console.log('bad',bad);
console.log('wires',META.wires&&META.wires.length,'cables',META.cables.length,'labels',META.labels.length,'span',JSON.stringify(META.span));
for(const c of META.cables){ if(!c.nodes||c.nodes.length<2||c.nodes.some(n=>n.length<8||n.slice(0,3).some(v=>!isFinite(v)))) console.log('badcable',c.n); if(!c.cols||!c.cols.length) console.log('nocols',c.n);}
for(const l of META.labels){ if(l.length<5||l.slice(1,4).some(v=>!isFinite(v))) console.log('badlabel',JSON.stringify(l)); }
const names=new Set(META.items.map(i=>i.n)); console.log('dup', META.items.length-names.size);
console.log(JSON.stringify(META.labels.slice(0,3)));
