# Architecture by default

Shared by `/dpr-discovery` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/architecture.md`). The project's ADRs and `CLAUDE.md` win over it, then the user's profile.

The default for M/L/XL: simple, but not primitive, so features can pile on without the architecture becoming the problem.

- **Modular monolith.** One deployable; modules by domain area (DDD-lite bounded contexts), each with a narrow public API; no module reaches into another's internals or tables.
- **Layers inside a module:** domain (entities, value objects, domain services, rules), application (use cases, transactions, orchestration), infrastructure (persistence, external services, delivery: HTTP, CLI, jobs).
- **Ports and adapters at the external boundaries:** database, queues, vendors and the clock sit behind interfaces, injected (DI). These seams make the evolution triggers cheap.
- **One composition root, wired per module:** each module is built in its own wiring file; the root only connects the modules and sets the order of start and stop. What a module needs from another one comes as an argument. Split from the second or third module on, not in a tiny project.
- **OOP in the core** (Fowler, GoF): a rich domain model; PoEAA patterns where they fit (Domain Model, Service Layer, Repository, Unit of Work, Data Mapper, Value Object); GoF patterns where a real variation point exists (Strategy, Factory, Adapter, Decorator, Observer, Command, Template Method); SOLID; composition over inheritance. No pattern without a reason.
- **Idioms at the edges:** UI, scripts, infrastructure code and data pipelines follow the stack's own idioms (hooks in React, plain functions in scripts); fighting the framework costs people and agents more than it gives. When choosing a stack, good OOP support is a plus.
- **Always from day one:** strict typing; validation at the boundaries; explicit error handling; configuration from the environment (12-factor); versioned migrations; structured logs with request ids; tests per module.
- **Not by default:** microservices, event sourcing, CQRS, a message broker, Kubernetes, a separate read store, GraphQL federation. Each needs a stated requirement or becomes an evolution trigger.
