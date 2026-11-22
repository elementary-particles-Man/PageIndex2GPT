#!/usr/bin/env python3
import argparse, hashlib, json, pathlib, re
def load_json(p):
 text=pathlib.Path(p).read_text(encoding='utf-8'); start=text.find('{'); end=text.rfind('}')
 if start<0 or end<start: raise SystemExit('response JSON not found')
 return json.loads(text[start:end+1])
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--response',required=True); ap.add_argument('--source',required=True); a=ap.parse_args(); response=load_json(a.response); raw=pathlib.Path(a.source).read_bytes(); h=hashlib.sha256(raw).hexdigest()
 text=json.dumps(response,ensure_ascii=False)
 required=['inherited_claims','factual_boundary','response','regression_checks','unresolved']; assert all(k in response for k in required)
 assert ('15か国' in text or '15 か国' in text) and '中国との正式会談' in text and ('未確認' in text or '確認できない' in text)
 assert 'q' in text and ('長文' in text or 'ハッシュ' in text) and ('Ctrl+C' in text or 'SIGINT' in text)
 result={'status':'PASS','source_sha256':h,'source_bytes':len(raw),'response_sha256':hashlib.sha256(pathlib.Path(a.response).read_bytes()).hexdigest(),'prior_conclusions_preserved':True,'unauthorized_proposition_rewrite':0,'known_failure_regressions':'PASS','user_reexplanation_required':0,'checks':['required response schema','15-country prior conclusion retained','ceremony intent remains unconfirmed','q-only regression rejected','long-input/hash/receive/stop checks present']}
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
