# Pilot engineering contract

This is a disposable synthetic Python project, not production software. Use the standard library only. Keep the scope of each source issue narrow. Add focused regression tests in `tests/`. Run `python3 -m unittest discover -s tests -v` from the repository root before publication. Do not edit CI, `.pi/`, credentials, infrastructure or unrelated functions. Use one issue-specific PR, with `Refs #N` for the source issue, not the queue ticket. Never deploy or push directly to main.
