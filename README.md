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

## Advanced workflow

Compare FCFS, shortest-job-first and round-robin on a shared workload, report waiting/turnaround metrics and calculate context switches.

The advanced workflow loads a structured scenario, executes the domain-specific pipeline, and returns a reproducible JSON report. It can be run independently of the original demonstration.

```sh
python workflow_cli.py --input examples/scenario.json --output report.json
python test_workflow.py
```

### Extended structure

| File | Responsibility |
|---|---|
| `workflow.py` | Domain-specific workflow and report logic |
| `workflow_cli.py` | JSON scenario validation, CLI and atomic report writing |
| `examples/scenario.json` | Reproducible input fixture |
| `test_workflow.py` | Functional behavior, direct execution, CLI integration and malformed input tests |

The scenario data is illustrative and can be changed locally. The original and extended test suites run independently in continuous integration.

## Interactive development workbench

Launch the local HTTP service to edit the scenario and view live execution results in a web interface.

    python dashboard_server.py --port 8000

Open http://127.0.0.1:8000. The interface loads the sample scenario, validates JSON and invokes the domain-specific workflow through the local API. Results can be exported as JSON. The service binds to loopback and is intended for local development.

### Local API

| Method | Endpoint | Response |
|---|---|---|
| GET | /api/info | Project metadata |
| GET | /api/scenario | Example input |
| POST | /api/run | Workflow execution report |

Integration verification: python test_dashboard.py. The test starts an isolated local HTTP server, loads the frontend and scenario, submits a real workflow request, and checks invalid request handling.

