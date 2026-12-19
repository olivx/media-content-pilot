# ADR 0005 — Local infrastructure and measured spending

**Accepted**

## Context

The initial deployment has limited compute and no established revenue. Always-on cloud infrastructure and locally hosted generative models both introduce costs before demand is known.

## Decision

Use local infrastructure with Docker Compose, local file storage behind a port and local execution first. Prefer external generative models after checking price, compatibility and quality. Track provider operations separately from attempts. Start development with simulated costs.

## Consequences and review

Local availability and storage capacity constrain execution. Before moving to the cloud, compare cost per approved result, idle time, transfer fees and maintenance. Evaluate object storage for shared media and Celery with Redis if background dispatch needs a broker. Keep affordability, recovery and auditability in the selection criteria.
