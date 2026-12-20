# ATLAS v0.1 — Risk intelligence specification

## Objective
Provide program leaders with reproducible, explainable project risk assessments using synthetic project snapshots.

## Input contract
Project name; schedule delay in days (nonnegative); unresolved blockers (nonnegative integer); test coverage and capacity utilization (0–100 percent).

## Requirements
- FR-001: Validate input values and reject nonfinite or out-of-range measurements.
- FR-002: Calculate risk contributions: delay × 2, blockers × 8, (100 − coverage) × 0.5, max(0, utilization − 80) × 0.8.
- FR-003: Cap total score at 100. Critical >=65; high >=40; moderate >=20; otherwise low.
- FR-004: Return individual contributions and recommendations tied to nonzero factors.
- FR-005: Rank portfolio projects by descending risk score.
- FR-006: Retain human decision authority; never authorize releases or change project records.

## Acceptance
A project with 5 delay days, 2 blockers, 85% coverage and 90% utilization scores 41.5 (high). Empty portfolios return an empty ranking. Invalid measurements are rejected.

## Limitations
Weights and thresholds are illustrative, not calibrated against historical outcomes. Coverage is a proxy, not proof of quality. No LLM, live integrations, predictive claims or employer data.
