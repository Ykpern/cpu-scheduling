# CPU Scheduling Simulator

Compare non-preemptive FCFS and shortest-job-first scheduling with round-robin. The simulator reports execution timeline, waiting time and turnaround time. All arrivals occur at time zero.

## Run

```sh
python app.py workload.json --policy rr --quantum 2
```

## Test

```sh
python test_app.py
```

This educational prototype uses Python 3.10+ and the standard library.
