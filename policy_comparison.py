"""Compare FCFS, shortest-job-first and round-robin on a shared workload, report waiting/turnaround metrics and calculate context switches."""
from scheduler_core import schedule

def base_run(data):
    jobs = data['jobs']
    reports = {}
    if not jobs:
        raise ValueError('Jobs required')
    for policy in data.get('policies', ['fcfs', 'sjf', 'rr']):
        if policy not in {'fcfs', 'sjf', 'rr'}:
            raise ValueError('Unknown policy')
        r = schedule(jobs, policy, data.get('quantum', 2))
        timeline = r['timeline']
        reports[policy] = {**r, 'mean_turnaround': round(sum(r['turnaround'].values()) / len(jobs), 2), 'context_switches': sum((a['job'] != b['job'] for a, b in zip(timeline, timeline[1:])))}
    return {'policies': reports, 'lowest_average_wait': min(reports, key=lambda p: (reports[p]['average_wait'], p))}


from scheduler_metrics import analyze as engineering_analysis

def run(data):
    """Execute core and independent engineering analyses on a shared scenario."""
    report = base_run(data)
    return {**report, "engineering_analysis": engineering_analysis(data)}
