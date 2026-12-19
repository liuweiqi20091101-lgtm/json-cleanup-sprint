import os
code = """const fs=require('fs');
const rows=JSON.parse(fs.readFileSync(0,'utf8'));
const seen=new Set(),out=[];
for(const r of rows)if(!seen.has(r.id)){seen.add(r.id);out.push(r);}
out.sort((a,b)=>a.id-b.id);
process.stdout.write(JSON.stringify(out));
"""
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(code)
except OSError:
    pass
print(code)
