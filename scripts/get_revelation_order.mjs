import * as m from '/home/claude/pkg/qm/package/dist/hafs.js';
const out=[];for(let s=1;s<=114;s++){const i=m.getSurahInfo(s);out.push({s,ayahs:i[1],order:i[2],meccan:i[5]});}
console.log(JSON.stringify(out));
