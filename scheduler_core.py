import argparse
import json
from collections import deque
from pathlib import Path

def schedule(jobs, policy='fcfs', quantum=2):
    if not jobs or any((v <= 0 for v in jobs.values())) or quantum <= 0:
        raise ValueError('Positive bursts and quantum required')
    ordered = list(jobs)
    if policy == 'sjf':
        ordered.sort(key=jobs.get)
    q = deque(ordered)
    left = dict(jobs)
    time = 0
    timeline = []
    finish = {}
    while q:
        job = q.popleft()
        duration = min(left[job], quantum) if policy == 'rr' else left[job]
        timeline.append({'job': job, 'start': time, 'end': time + duration})
        time += duration
        left[job] -= duration
        if left[job]:
            q.append(job)
        else:
            finish[job] = time
    waits = {j: finish[j] - jobs[j] for j in jobs}
    return {'timeline': timeline, 'waiting': waits, 'turnaround': finish, 'average_wait': round(sum(waits.values()) / len(jobs), 2)}
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('jobs', type=Path)
    p.add_argument('--policy', choices=['fcfs', 'sjf', 'rr'], default='fcfs')
    p.add_argument('--quantum', type=int, default=2)
    a = p.parse_args()
    print(json.dumps(schedule(json.loads(a.jobs.read_text()), a.policy, a.quantum), indent=2))
