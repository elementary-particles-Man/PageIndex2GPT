#!/usr/bin/env python3
import argparse, asyncio, datetime as dt, hashlib, importlib.metadata, json, os, pathlib, sys
def root(v): return pathlib.Path(v or os.environ.get('GPTMEM_ROOT',pathlib.Path.home()/'GPTMem'))
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--source-sha',required=True); ap.add_argument('--gptmem-root'); ap.add_argument('--output-dir'); a=ap.parse_args(); r=root(a.gptmem_root); h=a.source_sha; src=next(iter(sorted((r/'sources'/h).glob('original.*'))),None); nd=next(iter(sorted((r/'normalized').glob('*-'+h[:12]))),None)
 if not src or not nd: raise SystemExit('source or normalized input not found')
 raw=src.read_bytes(); actual=hashlib.sha256(raw).hexdigest()
 if actual!=h: raise SystemExit(f'source SHA mismatch: expected {h}, got {actual}')
 out=pathlib.Path(a.output_dir) if a.output_dir else r/'pageindex'/h[:16]; out.mkdir(parents=True,exist_ok=True); started=dt.datetime.now(dt.timezone.utc).isoformat(); tree=None; error=None
 try:
  from pageindex import md_to_tree
  tree=asyncio.run(md_to_tree(str(nd/'conversation.md'),if_add_node_id='yes',if_add_node_summary='no',if_add_doc_description='no',if_add_node_text='yes'))
 except Exception as e: error=f'{type(e).__name__}: {e}'
 if tree is not None: (out/'official-tree.json').write_text(json.dumps(tree,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 env={'index_status':'PASS' if tree is not None else 'FAIL','sdk':'pageindex','sdk_version':importlib.metadata.version('pageindex'),'python':sys.version,'python_executable':str(pathlib.Path(sys.executable).resolve()),'input_markdown':str(nd/'conversation.md'),'input_markdown_sha256':hashlib.sha256((nd/'conversation.md').read_bytes()).hexdigest(),'source_sha256':h,'source_size':len(raw),'output_tree_sha256':hashlib.sha256((out/'official-tree.json').read_bytes()).hexdigest() if tree is not None else None,'generated_at':dt.datetime.now(dt.timezone.utc).isoformat(),'started_at':started,'error':error,'summary_requested':False,'command':'python3 PageIndex2GPT/scripts/run-official-pageindex.py --source-sha '+h}
 (out/'environment.json').write_text(json.dumps(env,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(json.dumps({'status':env['index_status'],'output_dir':str(out),'tree_sha256':env['output_tree_sha256'],'sdk_version':env['sdk_version'],'error':error},ensure_ascii=False))
 if error: raise SystemExit(1)
if __name__=='__main__': main()
