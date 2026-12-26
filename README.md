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

## Design and implementation

**Domain:** Scheduling algorithm simulation

Run FCFS, SJF and round-robin over jobs with fixed bursts, record execution spans and derive waiting/turnaround values.

## Data contract and behavior

The workload is a JSON dictionary mapping job identifiers to positive burst durations; all arrivals are at zero.

## Repository structure

| File | Responsibility |
|---|---|
| app.py | Core implementation and application entry point |
| README.md | Usage and project documentation |
| test_app.py | Automated functional checks |
| .github/workflows/tests.yml | GitHub Actions workflow |

## Test coverage

Expected waits for FCFS/SJF and expected completion times under a two-unit round-robin quantum.

The test suite runs locally without third-party dependencies or production credentials. Continuous integration executes the same project-level test command.

## Engineering trade-offs and next steps

This repository is a self-contained implementation prototype. For a larger or production deployment: Support arrival times, context-switch overhead and priority scheduling.
