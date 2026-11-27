"""Run/resume either final validation series against the archived code snapshot."""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'source'))
from agent.config import load_config
from agent.evals import run_suite
from agent.updates import evaluate_update

parser = argparse.ArgumentParser()
parser.add_argument('comparison', choices=['ab','update'])
parser.add_argument('--config', default=str(ROOT.parents[1]/'config.yaml'))
args = parser.parse_args()
config = load_config(args.config)
config['llm']['model'] = 'deepseek-v4.1-flash'
if args.comparison == 'ab':
    run_suite(config, ROOT/'ab')
else:
    print(evaluate_update(config, ROOT/'source/marketplace/v2', ROOT/'installed-skills', 'dependencies-report', ROOT/'update'))
