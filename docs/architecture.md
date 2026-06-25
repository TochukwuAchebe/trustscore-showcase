# System Architecture

Status: reference architecture

## Components

- Consent capture
- Data ingestion
- Feature pipeline
- Scoring model
- Decision rules
- Explanation engine
- Audit log
- Decision API
- Admin/policy review

## Data Boundary

```mermaid
flowchart TB
  Consent["Consent record"] --> Data["Permitted data sources"]
  Data --> Features["Approved features"]
  Features --> Score["Score and risk band"]
  Score --> Rules["Decision rules"]
  Rules --> Explanation["Reason codes"]
  Rules --> Audit["Audit event"]
```

## Key Non-Functional Requirements

- Traceable decisions
- Explainable outputs
- Role-based access
- Data minimization
- Consent enforcement
- Model monitoring
- Fairness review
