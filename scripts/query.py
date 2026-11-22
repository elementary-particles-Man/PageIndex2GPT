#!/usr/bin/env python3
import argparse, hashlib, json, os, pathlib
def root(): return pathlib.Path(os.environ.get('GPTMEM_ROOT',pathlib.Path.home()/'GPTMem'))
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--source-sha',required=True); ap.add_argument('--literal'); ap.add_argument('--node-id'); ap.add_argument('--ordinal',type=int); ap.add_argument('--official',action='store_true'); a=ap.parse_args(); r=root(); key=a.source_sha[:16]; tree=json.loads((r/'pageindex'/key/('official-tree.json' if a.official else 'tree.json')).read_text()); mapping=json.loads((r/'pageindex'/key/('official-mapping.json' if a.official else 'mapping.json')).read_text())['nodes']; src=next(iter(sorted((r/'sources'/a.source_sha).glob('original.*'))),None); data=src.read_bytes(); assert hashlib.sha256(data).hexdigest()==a.source_sha; results=[]
 official_text={}
 if a.official:
  def collect(nodes):
   for n in nodes:
    official_text[n['node_id']]=n.get('text',''); collect(n.get('nodes',[]))
  collect(tree.get('structure',[]))
 for pid,m in mapping.items():
  if a.node_id and m['stable_node_id']!=a.node_id: continue
  if a.ordinal and m['ordinal']!=a.ordinal: continue
  body=data[m['body_byte_start']:m['body_byte_end']]
  if a.literal is not None:
   if a.official and a.literal not in official_text.get(pid,''): continue
   elif a.literal.encode('utf-8') not in body: continue
  results.append({'pageindex_node_id':pid,**m,'body_utf8':body.decode('utf-8','replace')})
 print(json.dumps({'tree_namespace':tree.get('tree_namespace','official-pageindex'),'official':a.official,'results':results},ensure_ascii=False,indent=2))
if __name__=='__main__': main()
