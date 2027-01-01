# Legal gate tests (pandaswise.com)

Scripts used for the `legal-gate-2027-01` remediation branch. They do not deploy anything.

```bash
npm install
LEGAL_GATE_NO_QUEUE=1 python3 build.py
npm run consent-test
npm run a11y-scan
npm run legal-pages
```

Results JSON files in this folder are evidence from the sprint run.
