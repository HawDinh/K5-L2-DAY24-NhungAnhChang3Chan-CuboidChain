"""Report real missing lab evidence and optionally run reports after round 1 is ready.

This checks structure only. It does not manufacture snapshots, approve rules,
attribute AI work to a human reviewer, or issue a Release decision.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from labkit.__main__ import check_submission


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT/'ket-qua/completion_status.json')
    parser.add_argument('--run-round1-reports', action='store_true')
    parser.add_argument('--data-vf', type=Path)
    args = parser.parse_args()
    result = {'status': 'hold_pending_content_and_process_review',
              'scope': 'structure_only_not_quality_or_human_signoff', 'checkpoints': {}}
    for checkpoint in ('round-1', 'qc', 'submit'):
        issues = check_submission(ROOT/'ket-qua', checkpoint)
        result['checkpoints'][checkpoint] = {
            'structure_passed': not issues,
            'issues': [issue.replace(str(ROOT), '<repo>') for issue in issues]}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    for checkpoint, entry in result['checkpoints'].items():
        print(f"{checkpoint}: {len(entry['issues'])} missing/invalid items")
    print('Written:', args.out)
    if args.run_round1_reports:
        if not result['checkpoints']['round-1']['structure_passed']:
            parser.exit(2, 'Round 1 evidence is incomplete. No metric report generated.\n')
        if not args.data_vf or not any(args.data_vf.glob('sequence_*/lidar/*.bin')):
            parser.exit(2, 'Provide --data-vf pointing to the coach dataset root.\n')
        commands = [
            ['scripts/script_eval.py', 'ket-qua/checks.py', 'ket-qua/audit_log_r1.csv',
             '--snapshots', 'ket-qua/snapshots', '--schedule', 'ket-qua/schedule.csv',
             '--data-vf', str(args.data_vf), '--round', '1', '--flags-out',
             'ket-qua/flags_eval_r1.csv', '--out', 'ket-qua/script_eval_r1.json'],
            ['scripts/audit_report.py', 'ket-qua/audit_log_r1.csv', '--schedule',
             'ket-qua/schedule.csv', '--out', 'ket-qua/audit_report_r1.json']]
        for command in commands:
            subprocess.run([sys.executable, '-X', 'utf8', *command], cwd=ROOT, check=True)
        print('Reports generated from supplied evidence. Human/content review is still required.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
