"""Compare independently generated solutions using deterministic local tests."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def evaluate(candidate, task):
    candidate = Path(candidate).resolve()
    if not candidate.is_file():
        raise ValueError(f'Candidate does not exist: {candidate}')
    spec = ROOT / 'tasks' / f'{task}.json'
    cases = json.loads(spec.read_text())['cases']
    results = []
    for case in cases:
        start = time.monotonic()
        try:
            proc = subprocess.run([sys.executable, str(ROOT / 'runner.py'), str(candidate)], input=json.dumps(case['input']), text=True, capture_output=True, timeout=3)
            if proc.returncode:
                status = 'execution_error'
            else:
                try:
                    status = 'pass' if json.loads(proc.stdout) == case['expected'] else 'incorrect'
                except ValueError:
                    status = 'invalid_output'
        except subprocess.TimeoutExpired:
            status = 'timeout'
        results.append({'case': case['name'], 'status': status, 'seconds': round(time.monotonic()-start, 4)})
    passed = sum(r['status']=='pass' for r in results)
    return {'candidate': candidate.name, 'task': task, 'passed': passed, 'total': len(results), 'score': passed/len(results), 'cases': results}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('candidates', nargs='+')
    parser.add_argument('--task', choices=['deduplicate','rolling_mean'], default='deduplicate')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = [evaluate(c, args.task) for c in args.candidates]
    output = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(output+'\n')
    print(output)

if __name__ == '__main__':
    main()
