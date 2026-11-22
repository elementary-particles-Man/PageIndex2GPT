import hashlib, pathlib, sys
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'scripts'))
from exporter_parser import parse
fixture=b'# T\n\n**Created:** 2026/01/01 00:00:00  \n\n## Prompt:\n2026/01/01 00:00:01\n\nhello\n\n```markdown\n## Response:\nnot a marker\n```\n\n## Response:\n2026/01/01 00:00:02 \xc2\xb7 model-x\n\nworld\n'
x=parse(fixture); assert x['detected_format']=='chatgpt-exporter-markdown' and len(x['messages'])==2
assert [m['role'] for m in x['messages']]==['user','assistant'] and x['messages'][1]['model_raw']=='model-x'
assert all(0<=m['byte_start']<=m['body_byte_start']<=m['body_byte_end']<=len(fixture) for m in x['messages'])
assert x['source_sha256']==hashlib.sha256(fixture).hexdigest() and x['parse_warnings']==[]
print('PASS phase1 parser fixture/marker exclusion/byte ranges')
