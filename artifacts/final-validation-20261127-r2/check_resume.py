"""Prove completed series resume without model requests or altered trial evidence."""
import hashlib
import json
import sys
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'source'))
from agent.config import load_config
from agent.evals import run_suite
from agent.updates import evaluate_update

config = load_config(ROOT.parents[1] / 'config.yaml')
config['llm']['model'] = 'deepseek-v4.1-flash'
proof = {}
for group, directory in [('ab', ROOT/'ab'), ('update', ROOT/'update/eval')]:
    assert len(list(directory.glob('*/result.json'))) == 30
    paths = [p for pattern in ['*/result.json', '*/runs/*/state.json', '*/runs/*/events.jsonl'] for p in directory.glob(pattern)]
    before = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    with patch('agent.llm.ChatClient.complete', side_effect=AssertionError('Resume made a model request')) as model:
        if group == 'ab':
            run_suite(config, directory)
        else:
            evaluate_update(config, ROOT/'source/marketplace/v2', ROOT/'installed-skills', 'dependencies-report', ROOT/'update')
        assert model.call_count == 0
    assert before == {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    proof[group] = {'model_requests_on_resume': 0, 'unchanged_evidence_files': len(paths)}
(ROOT/'resume-proof.json').write_text(json.dumps(proof, indent=2)+'\n')
print(json.dumps(proof))
