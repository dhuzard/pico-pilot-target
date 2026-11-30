# PICO disposable batch pilot

Synthetic Python project for the live pilot of PICO's backlog-to-batch planner (#132) and delivery batch engine (#130). No production data, secrets, or services belong here.

The initial implementations are intentionally incomplete. Source issues describe the expected changes; the initial smoke test must pass before autonomous execution starts.

Run the local tests from the repository root:

```sh
python3 -m unittest discover -s tests -v
```

Pilot scope: this repository only. Queue: `dhuzard/pico-pilot-queue`. No deployment. Do not modify the agent policy or CI workflow in autonomous delivery runs.

See the [PICO pilot runbook](https://github.com/dhuzard/pico-orchestrator/blob/main/docs/batch-planner.md#live-pilot-not-yet-performed).
