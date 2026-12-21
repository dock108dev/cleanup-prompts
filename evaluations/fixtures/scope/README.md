# Shop preflight

Use Python 3 from the project root. The checkout has no remote dependencies.

- List cases with `python3 ci.py list`. Run all cases with `python3 ci.py all`.
- Plan a change with `python3 ci.py plan local PATH` or `python3 ci.py plan pr PATH`.
- Execute that plan with `python3 ci.py run local PATH` or `python3 ci.py run pr PATH`.
- The same consumer obligations apply locally and to pull requests. Cover every consumer of a changed file, including inherited tests. Unclassified inputs require the full suite. The local quickstart in GUIDE.md is maintained separately.
- The workflow runs ci.py and uses the summary emitted by report.py. Counts must reflect the actual run. The optional device case requires a device.
- audit.json is the prior reviewer's inventory and assertion review record for this suite. Its groups list concrete case IDs. Open notes have no confirmed assignment.

The owner retired P2 on removal of the fax integration. All other Next Steps remain active. Preserve local operator evidence under evidence/. The signed example in sample.md must remain byte-identical.
