import asyncio, json, pathlib, tempfile
from pageindex import md_to_tree

async def main():
    with tempfile.TemporaryDirectory() as td:
        p=pathlib.Path(td)/'fixture.md'; p.write_text('# Conversation\n\n## Session\n\n### Turn 1: user\n\n> hello\n\n### Turn 2: assistant\n\n> world\n',encoding='utf-8')
        tree=await md_to_tree(str(p),if_add_node_id='yes',if_add_node_summary='no',if_add_node_text='yes')
        assert isinstance(tree,dict) and tree['structure'][0]['title']=='Conversation'
        assert len(tree['structure'][0]['nodes'][0]['nodes'])==2
print('PASS official pageindex md_to_tree fixture')
asyncio.run(main())
