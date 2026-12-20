"""Read-only verifier for the Analog SPICE SFT release."""
import collections,gzip,hashlib,json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
m=json.loads((root/'manifest.json').read_bytes())
h=lambda b:hashlib.sha256(b).hexdigest()
need=lambda ok,message:None if ok else sys.exit(message)
for name,entry in m['files'].items():
 p=(root/name).resolve()
 need(p.is_relative_to(root) and p.is_file(),f'missing or invalid path: {name}')
 b=p.read_bytes()
 need(len(b)==entry['bytes'] and h(b)==entry['sha256'],f'file mismatch: {name}')
roles=collections.Counter();licenses=collections.Counter();families=set();ids=[];seen=set()
sources={r['id']:r for r in m['sources']}
for shard in m['shards']:
 n=0
 with gzip.open(root/shard['file'],'rt',encoding='utf-8') as f:
  for line in f:
   r=json.loads(line)
   need(set(r)==set(m['record_fields']),'record schema mismatch')
   need(r['id'] not in seen and r['prompt'] and r['target'],'duplicate or empty record')
   need(r['source_id'] in sources and r['license']==sources[r['source_id']]['license'],'source license mismatch')
   seen.add(r['id']);ids.append(r['id']);n+=1;roles[r['task_kind']]+=1;licenses[r['license']]+=1;families.add(r['family'])
 need(n==shard['rows'],'shard row count mismatch')
need(len(ids)==m['rows'] and roles==m['task_counts'] and licenses==m['license_counts'] and len(families)==m['family_labels'],'release totals mismatch')
need(h('\n'.join(ids).encode())==m['ordered_id_sha256'],'roster or order mismatch')
print(f"PASS {len(ids)} rows; {len(m['shards'])} shards; {len(families)} family labels")
