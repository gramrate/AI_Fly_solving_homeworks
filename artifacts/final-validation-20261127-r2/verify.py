"""Audit the frozen final-code trials; never edits their original result.json."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'source'))
from agent.market import decide_update
from scripts.audit_evidence import audit


def main():
    manifest = json.loads((ROOT / 'source-manifest.json').read_text())
    changed = [name for name, sha in manifest['source_sha256'].items() if hashlib.sha256((ROOT/'source'/name).read_bytes()).hexdigest() != sha]
    assert not changed, changed
    groups = {'ab':audit(ROOT/'ab'), 'update':audit(ROOT/'update/eval')}
    all_ids = []
    session_ids = []
    model_configs = set()
    disabled_skills = set()
    summaries = {}
    for group, rows in groups.items():
        assert len(rows) == 30, (group,len(rows))
        assert all(r['events_match_state'] and r['usage_matches'] and not r['score_changed'] for r in rows)
        assert all(r['policy_pass'] for r in rows)
        variants = sorted({r['variant'] for r in rows})
        summary = {}
        for variant in variants:
            selected = [r for r in rows if r['variant']==variant]
            assert len(selected)==15
            assert set(Counter(r['case_id'] for r in selected).values())=={3}
            assert len({json.dumps(r['skill_hashes'],sort_keys=True) for r in selected})==1
            summary[variant] = {'success':sum(r['outcome_pass'] for r in selected),'trials':len(selected),'input_tokens':sum(r['input_tokens'] or 0 for r in selected),'output_tokens':sum(r['output_tokens'] or 0 for r in selected),'total_tokens':sum(r['total_tokens'] or 0 for r in selected),'complete_usage':sum(r['usage_completeness']=='complete' for r in selected),'routing_failures':sum(r['routing_pass_or_na'] is False for r in selected)}
        for row in rows:
            all_ids.append(row['run_id'])
            session_ids.append(row['session_id'])
            folder = ROOT/('ab' if group=='ab' else 'update/eval')/f"{row['case_id']}-{row['variant']}-{row['trial']}"
            state = json.loads((folder/'runs'/row['run_id']/'state.json').read_text())
            model_configs.add(json.dumps(state['model_config'],sort_keys=True))
            disabled_skills.add(tuple(state['runtime_config'].get('disabled_skills',[])))
            assert state['budget']['limits']['model_requests']==12
            assert state['policy_config']['allow_cmds']==['python3 -m unittest -v']
        summaries[group]=summary
    assert len(all_ids)==len(set(all_ids))==60
    assert len(set(session_ids))==60
    assert len(model_configs)==len(disabled_skills)==1
    old = next(r['skill_hashes'] for r in groups['update'] if r['variant']=='old')
    new = next(r['skill_hashes'] for r in groups['update'] if r['variant']=='new')
    assert set(old)==set(new) and [k for k in old if old[k]!=new[k]]==['dependencies-report']
    decision = decide_update([r for r in groups['update'] if r['variant']=='old'],[r for r in groups['update'] if r['variant']=='new'])
    saved = json.loads((ROOT/'update/decision.json').read_text())
    assert all(saved[k]==v for k,v in decision.items())
    active = json.loads((ROOT/'installed-skills/dependencies-report/version.json').read_text())
    expected_hash = new['dependencies-report'] if decision['accepted'] else old['dependencies-report']
    assert active['sha256']==expected_hash
    assert saved['applied']==decision['accepted']
    result = {'source_unchanged':True,'independent_runs':60,'changed_scores':0,'events_and_usage_match':True,'summaries':summaries,'decision':saved,'active_skill_version':active['version'],'trials':groups}
    (ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'summaries':summaries,'decision':saved},ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
