# DischargeDock

> **Make hospital-to-home recovery a coordinated workflow—not a paper handoff.**

A multilingual recovery orchestration layer that turns discharge instructions into patient tasks, caregiver coordination and explainable clinical escalation.

[![Concept](https://img.shields.io/badge/stage-hackathon%20concept-6B8CFF)](PROPOSAL.md)
[![License](https://img.shields.io/badge/license-MIT-102A43)](LICENSE)

## Startup snapshot

| | |
|---|---|
| **Category** | Healthtech × Care coordination |
| **Primary customer** | Hospitals, day-surgery centers, specialty clinics and care-management organizations |
| **Economic buyer** | Hospital quality leader, care transition team or specialty service line |
| **Business model** | Per discharged episode with annual platform minimum; implementation and pathway configuration tier |
| **Defensible asset** | Procedure-specific workflow data, clinician-configured escalation logic and embedded follow-up operations—not a generic patient chatbot. |

## Product loop

**Import plan → Explain simply → Coordinate tasks → Detect red flags → Close recovery**

## Repository contents

- [`PROPOSAL.md`](PROPOSAL.md) — problem, solution, architecture, features, stack and implementation plan
- [`BUSINESS_MODEL.md`](BUSINESS_MODEL.md) — customer, pricing, GTM, moat and fundability milestones
- [`VALIDATION_PLAN.md`](VALIDATION_PLAN.md) — interviews, assumptions, concierge pilot and metrics
- [`index.html`](index.html) — deployable visual concept brief

## System architecture

```mermaid
flowchart LR
  subgraph S[Signal sources]
    S1[FHIR discharge summary]
    S2[Clinician-authored pathway]
    S3[Patient check-ins]
    S4[Caregiver updates]
  end
  subgraph P[Platform]
    P1[Consent + identity]
    P2[Plan transformer]
    P3[Task scheduler]
    P4[Notification gateway]
  end
  subgraph I[Intelligence]
    I1[Rules engine]
    I2[Trend detection]
    I3[Language simplifier]
    I4[Escalation priority]
  end
  subgraph O[Experiences and outcomes]
    O1[Patient PWA]
    O2[Caregiver view]
    O3[Care-team console]
    O4[Follow-up summary]
  end
  S --> P --> I --> O
```

## Run the concept site

```bash
python3 -m http.server 4173 --bind 0.0.0.0
```

Then open `http://localhost:4173`.

## Hackathon honesty

This repository is a startup-ready proposal package, not a claim of production deployment. Demo inputs should be synthetic or explicitly consented. Commercial, regulatory, trademark and field-performance assumptions require validation.

## License

MIT for the repository materials. Product name is a working codename pending legal review.
