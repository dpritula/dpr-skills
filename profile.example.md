# dpr profile

The user's standing preferences, read by the dpr skills (`/dpr-idea`, `/dpr-discovery`, `/dpr-feature`, ...). They decide the recommended option when they fit the project; the alternatives always stay. A project's own `CLAUDE.md`, docs and ADRs win over this file. Keep it short: stable preferences only, no project facts.

## Team and process
- Team: solo (sometimes a small team) plus AI agents.
- Spec-driven development with OpenSpec and tests, always; small changes, one capability per change.
- Tests ship with every change: unit tests for the domain core, integration tests against real services in containers, golden or conformance tests where outputs must stay stable; every spec scenario has a test.
- One phase per session; strong models for grilling and review, cheaper ones for implementation.
- Commits and pushes only on the user's command; Conventional Commits.
- Token economy is a priority, and the larger the project, the higher it ranks.

## Projects
- Root: `~/Projects`. One folder per project.
- Folder names: PascalCase English that says what the product is (e.g. `InvoiceTracker`); a variant or platform part gets an underscore suffix (e.g. `InvoiceTracker_mobile_app`).

## Languages
- Chat: Russian.
- Artifacts (code, comments, specs, docs, commits): English.

## Idea research
- English-language sources first (mature markets and audiences); a local scout for Russian- and Ukrainian-language sources in every search. A local idea is welcome when its demand is well confirmed.
- Local sites for that scout: <professional communities, tech and business media, freelance boards of your market>.

## Architecture and design
- Simple, but not primitive: flexible enough to grow without the architecture becoming the problem.
- Default shape: modular monolith, modules by domain area, layers inside (domain / application / infrastructure), ports and adapters at the external boundaries, DI.
- OOP in the core (Fowler, GoF), SOLID, patterns only with a reason; stack idioms at the edges (UI, scripts, infrastructure).
- Deferred complexity gets an evolution trigger and a cheap step now.

## Environment
- Development and tests on Windows with Docker Desktop (WSL2): scripts and tooling must be cross-platform (no bash-only npm scripts).

## Stack
- No fixed preferences yet. Discovery adds them when they turn out to be stable.

## Estimates
- Own project: rough timeline and the cost of infrastructure and services.
- Client project: timeline and the cost of infrastructure and paid vendors. Never the cost of labour.
