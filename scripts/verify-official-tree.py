#!/usr/bin/env python3
import argparse, hashlib, json, os, pathlib, re
def root(v): return pathlib.Path(v or os.environ.get('GPTMEM_ROOT',pathlib.Path.home()/'GPTMem'))
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--source-sha',required=True); ap.add_argument('--gptmem-root'); ap.add_argument('--output-dir'); a=ap.parse_args(); r=root(a.gptmem_root); h=a.source_sha; out=pathlib.Path(a.output_dir) if a.output_dir else r/'pageindex'/h[:16]; tree=json.loads((out/'official-tree.json').read_text()); env=json.loads((out/'environment.json').read_text()); sm=json.loads(next((r/'normalized').glob('*-'+h[:12])).joinpath('source-map.json').read_text()); source=next((r/'sources'/h).glob('original.*')); data=source.read_bytes(); assert hashlib.sha256(data).hexdigest()==h and env['index_status']=='PASS'
 by_stable={m['node_id']:m for m in sm['messages']}; mappings={}; all_nodes=[]
 def walk(nodes):
  for n in nodes or []:
   all_nodes.append(n); text=n.get('text','') if isinstance(n,dict) else ''; found=re.findall(r'msg-\d{6}-[0-9a-f]{8}',text)
   if len(set(found))==1: mappings[n['node_id']]=by_stable[found[0]]
   walk(n.get('nodes',[]) if isinstance(n,dict) else [])
 walk(tree.get('structure',[])); assert len(sm['messages'])==198 and len(mappings)==198
 for m in mappings.values(): assert 0<=m['byte_start']<m['byte_end']<=len(data) and m['byte_start']<=m['body_byte_start']<=m['body_byte_end']<=m['byte_end'] and data[m['byte_start']:m['byte_end']].startswith(m['raw_marker'].encode())
 result={'mapping_schema_version':'official-pageindex-v1','official_tree_sha256':hashlib.sha256((out/'official-tree.json').read_bytes()).hexdigest(),'source_sha256':h,'official_node_count':len(all_nodes),'mapped_message_count':len(mappings),'unmapped_official_node_count':len(all_nodes)-len(mappings),'unmapped_reasons':{'structural_nodes_without_embedded_message_id':len(all_nodes)-len(mappings)},'nodes':{k:{'stable_node_id':v['node_id'],'ordinal':v['ordinal'],'role':v['role'],'source_sha256':h,'byte_start':v['byte_start'],'byte_end':v['byte_end'],'body_byte_start':v['body_byte_start'],'body_byte_end':v['body_byte_end']} for k,v in mappings.items()},'status':'PASS'}
 (out/'official-mapping.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({'status':'PASS','official_nodes':len(all_nodes),'mapped_messages':len(mappings),'unmapped':len(all_nodes)-len(mappings)},ensure_ascii=False))
if __name__=='__main__': main()
