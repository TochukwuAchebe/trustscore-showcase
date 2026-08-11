# TrustScore Showcase

Status: public sanitized showcase.

Last updated: 11 August 2026.

> Public sanitized showcase version based on real product experience.

TrustScore is presented as an ML-assisted credit decisioning reference architecture. It demonstrates alternative data, bureau data, behavioural indicators, consent, explainability, auditability, compliance, and decision rules using fictional data only.

## Latest Related Evidence

The latest BuildAI evaluation work reinforces the same trust pattern used here: record provenance, make quality evidence visible, preserve human review for consequential actions, and do not convert missing data into a success claim. This repository remains a fictional reference architecture.

## What This Shows

- Consent-first data ingestion
- Alternative and bureau data signals
- Behavioural indicators
- Feature engineering
- Score calculation
- Decision rules
- Explainability
- Auditability
- Fairness and compliance considerations

## Architecture

```mermaid
flowchart LR
  Applicant["Applicant"] --> Consent["Consent capture"]
  Consent --> Ingestion["Data ingestion"]
  Ingestion --> Bureau["Bureau data"]
  Ingestion --> Alternative["Alternative data"]
  Ingestion --> Behaviour["Behavioural indicators"]
  Bureau --> Features["Feature pipeline"]
  Alternative --> Features
  Behaviour --> Features
  Features --> Model["Scoring model"]
  Model --> Rules["Decision rules"]
  Rules --> Decision["Decision and explanation"]
  Decision --> Audit["Audit log"]
  Decision --> API["Decision API"]
```

## Repository Structure

```text
api/
  openapi.yaml
data/
  mock_applications.csv
docs/
  architecture.md
  model-workflow.md
  fairness-and-compliance.md
  risk-register.md
examples/
  scoring.py
tests/
  test_scoring.py
```

## Privacy Note

This repository contains fictional examples only. It does not include real credit data, bureau data, customer data, production models, lender policies, or proprietary scoring logic.
