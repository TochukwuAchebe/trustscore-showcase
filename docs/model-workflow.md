# Model Workflow

Status: illustrative workflow

```mermaid
flowchart LR
  Raw["Raw mock inputs"] --> Validate["Validate consent and completeness"]
  Validate --> Features["Feature engineering"]
  Features --> Score["Score model"]
  Score --> Rules["Policy rules"]
  Rules --> Explain["Reason codes"]
  Explain --> Audit["Audit record"]
```

## Example Feature Groups

- Repayment history
- Income stability
- Account activity consistency
- Existing obligations
- Application completeness
- Consent and verification status

## Decision Bands

| Score band | Example decision |
| --- | --- |
| 750+ | Approve |
| 650-749 | Manual review |
| 550-649 | Conditional offer |
| Below 550 | Decline |

These bands are illustrative and not real lending policy.
