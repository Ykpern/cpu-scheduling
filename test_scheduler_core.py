from scheduler_core import schedule
j = {'A': 5, 'B': 2}
assert schedule(j, 'fcfs')['waiting'] == {'A': 0, 'B': 5}
assert schedule(j, 'sjf')['waiting'] == {'A': 2, 'B': 0}
assert schedule(j, 'rr', 2)['turnaround'] == {'B': 4, 'A': 7}
print('3 checks passed')
