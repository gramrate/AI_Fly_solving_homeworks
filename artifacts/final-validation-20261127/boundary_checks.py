"""Reproduce the negative MCP and skill-discovery checks without an API key."""
import json
import sys
import tempfile
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'source'))
from agent.mcp_client import MCPTools
from agent.skills import discover

checks={}
started=time.monotonic()
stalled=MCPTools({'stall':{'command':sys.executable,'args':['-c','import time; time.sleep(30)'],'allow_tools':['never'],'timeout':0.1}})
checks['mcp_timeout']={'tools':list(stalled.discover()),'errors':stalled.errors,'elapsed_seconds':round(time.monotonic()-started,3)}
assert not checks['mcp_timeout']['tools'] and stalled.errors and checks['mcp_timeout']['elapsed_seconds']<5
cards=MCPTools({'cards':{'command':sys.executable,'args':[str(ROOT/'source/servers/cards.py')],'allow_tools':['get_card'],'read_only_tools':['get_card'],'timeout':10}})
assert set(cards.discover())=={'mcp_cards_get_card'}
missing=cards.call('mcp_cards_get_card',{'card_id':'../../etc/passwd'})
assert missing.get('error') and 'Unknown card' in str(missing)
checks['mcp_path_as_id']={'denied':True,'result':missing}
with tempfile.TemporaryDirectory() as directory:
    root=Path(directory)
    for name in ('good','bad'):(root/name).mkdir()
    (root/'good/SKILL.md').write_text('---\nname: good\ndescription: Test discovery\n---\nRead only.')
    (root/'bad/SKILL.md').write_text('not valid frontmatter')
    skills,errors=discover(root)
    assert list(skills)==['good'] and errors
    checks['invalid_skill_isolation']={'discovered':list(skills),'error_count':len(errors)}
print(json.dumps(checks,ensure_ascii=False,indent=2))
