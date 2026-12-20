# ATLAS | Agentic Project & Portfolio Intelligence

![Status](https://img.shields.io/badge/status-risk_prototype-blue)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Architecture](https://img.shields.io/badge/architecture-agentic-teal)

> From project data to actionable intelligence.

By Waynewright S. Hope you enjoy this journey - - making this public 
ATLAS is an independent engineering initiative exploring how agentic AI can improve project delivery intelligence, risk assessment, dependency management and executive decision support.

**Development status:** Risk intelligence prototype published. Deterministic scoring and portfolio ranking are implemented; agent orchestration and other capabilities remain planned.

## The problem

Traditional project dashboards report what happened. ATLAS aims to investigate contributing factors, identify emerging delivery risks and recommend evidence-backed interventions using deterministic analytical tools and LLM-based reasoning.

## Planned capabilities

| Capability | Purpose | Status |
| --- | --- | --- |
| Risk intelligence | Assess delivery risk and contributing factors | Prototype published |
| Dependency analysis | Identify blockers and cascading impacts | Planned |
| Milestone intelligence | Evaluate schedule variance and delivery health | Planned |
| Capacity analysis | Identify resource constraints | Planned |
| Release readiness | Evaluate evidence against release gates | Planned |
| Executive intelligence | Produce structured findings and recommendations | Planned |

## Target architecture

```mermaid
flowchart TD
    A[Project data and user objective] --> B[Input validation]
    B --> C[Agent orchestrator]
    C --> D[Risk analysis]
    C --> E[Dependency analysis]
    C --> F[Milestone analysis]
    C --> G[Release readiness]
    D --> H[Evidence and validation]
    E --> H
    F --> H
    G --> H
    H --> I[LLM synthesis]
    I --> J[Executive intelligence report]
    J --> K[Human review]
```

Deterministic tools will perform reproducible calculations. The agent will select tools, interpret results and synthesize recommendations. External actions will require appropriate authorization.

## Proposed technology stack

| Layer | Technology |
| --- | --- |
| Language | Python 3.11+ |
| Data contracts | Pydantic |
| Agent orchestration | LangGraph (candidate) |
| API | FastAPI |
| Testing | Pytest |
| Observability | OpenTelemetry |
| CI/CD | GitHub Actions |
| Packaging | Docker |

Technology selections will be validated through implementation and recorded in architecture decision records.

## Development roadmap

- [ ] **v0.1 — Analytical foundation:** data contracts, synthetic fixtures, risk and dependency tools, unit tests.
- [ ] **v0.2 — Agentic reasoning:** LLM integration, tool selection and structured outputs.
- [ ] **v0.3 — Persistent intelligence:** historical data, retrieval and trend analysis.
- [ ] **v0.4 — Multi-agent orchestration:** specialized agents, shared state and human approval.
- [ ] **v0.5 — Operational readiness:** evaluation, observability, security and APIs.
- [ ] **v1.0 — Portfolio release:** interactive demonstration, deployment and documentation.

## Planned repository structure

```text
atlas-ai-agent/
├── src/atlas/
│   ├── agents/
│   ├── models/
│   └── tools/
├── tests/
├── evaluations/
├── examples/
├── docs/
│   └── adr/
├── .github/workflows/
├── pyproject.toml
└── README.md
```

## Engineering principles

- Specification-driven and test-driven development.
- Explicit data contracts and reproducible analytical results.
- Evidence-backed recommendations with transparent limitations.
- Model-agnostic interfaces and modular architecture.
- Evaluation of accuracy, grounding, latency and cost.
- Human oversight for consequential decisions.
- Secure credential handling and synthetic demonstration data.
- Meaningful incremental commits and documented architectural decisions.

## Getting started

Python 3.11+; no external dependencies for the prototype.

```python
from atlas import Project, assess
print(assess(Project('Aurora', 5, 2, 85, 90)))
```

Run `python -m unittest -v` from the repository root. See the [functional specification](docs/functional-specification.md) for scoring assumptions and limitations.

## Project independence

ATLAS is a personal engineering project. It will use independently developed code, public resources and synthetic data, not employer-owned source code, confidential documents or production data.

## Development log

| Date | Milestone |
| --- | --- |
| 2026-12-19 | Repository established and initial engineering vision documented |
| 2026-12-20 | Risk engine, portfolio ranking, synthetic fixtures and six unit tests published |

---

**Agentic AI Engineering Lab** · Project 001 · Maintained by [Blass2000](https://github.com/Blass2000).
