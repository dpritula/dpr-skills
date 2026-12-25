# Discovery agenda

The full checklist. For each project pick the relevant blocks and their order; problem and goals always come first. A block that does not apply is recorded as "N/A: <reason>". Probes are prompts for you, not questions to read out: skip what the input already settles, merge what fits one card, and add what the project needs. With `docs/idea.md` (SKILL.md step 0), block 1 and the analogues of block 3 are prefilled from it: confirm, do not re-ask.

## Blocks

### 1. Problem and goals
- The problem, for whom, how it is solved today; why now.
- The value: what changes for the users; what makes it better than the alternatives.
- Success metrics for the first release and for a year (usage, revenue, time saved); what "done" means for the MVP.
- Constraints: deadlines, budget, regulation, existing contracts.
- Validation (own project above all; for a client, ask what evidence they have): the evidence of demand so far (own daily use, interviews, a waitlist, pre-sales, paying users of analogues); the riskiest assumption; the cheapest test before the main build (5–10 interviews, a landing page with a waitlist, a concierge or manual MVP, a clickable prototype, pre-sales); its success threshold and kill criteria. A tool the user builds for their own daily use is validated by that use: say so and keep it short.

### 2. Users, scenarios and domain
- Roles and personas; who pays, who uses, who administers.
- Key scenarios end to end (3–7 journeys); the one that must be excellent.
- Domain glossary: the terms and what they mean here; synonyms to avoid.
- Business rules: invariants, calculations, state machines, approvals, deadlines.
- Monetization, only where it shapes the architecture (plans and limits, billing, trials).

### 3. Scope and analogues
- MVP / later / non-goals; the smallest release that proves the value.
- Analogues and competitors (standard search when useful): what to copy, what to avoid, what differentiates.
- Build vs buy: the parts an existing product or SaaS covers well.

### 4. UI/UX and platforms
Often stated in the input: confirm instead of asking.
- Platforms: web, mobile (native, cross-platform, PWA), desktop, CLI, API-only; offline needs.
- Key screens or flows; responsive; accessibility level; languages (i18n/l10n), time zones, currencies.
- Design system or UI kit; branding constraints.
- Product rules: confirmations for destructive actions, progress feedback for long operations, audit trail of user actions, settings with hints and defaults, empty and error states.

### 5. Data
- Core entities and relationships; ownership (user, team, tenant).
- Volume now and in a year; growth drivers; retention and deletion.
- Personal and sensitive data; residency.
- Import/export, search, reporting and analytics; history and versioning.
- Migrations and seed data.

### 6. Architecture and stack
- Start from `## Architecture baseline`; deviate only for a stated requirement.
- Language, framework, database, hosting; each option with its agent impact (`## Agent-friendliness`) and the profile's preferences.
- Module boundaries by domain area; what is in the core, what is at the edges.
- Evolution triggers for every deferred complexity (`## Evolution triggers`).
- Prototype code (if any): keep, refactor or rewrite.

### 7. Integrations
- External APIs, payments, identity providers, email/SMS/push, webhooks, file storage.
- For each: why, the failure mode (timeouts, retries, idempotency, outage behaviour), limits and cost, lock-in and the port that isolates it.

### 8. Load and performance
- Users and active users now and in a year (<100 / 1k / 100k / 1M+); peak patterns.
- Requests per second, background jobs, data volume, file sizes.
- Latency targets for the key scenarios; real-time needs.

### 9. Security and privacy
Lite threat model, proportional to risk:
- Assets worth protecting; who might attack and why.
- Authentication (method, MFA, sessions) and authorization (roles, ownership, multi-tenancy isolation).
- The relevant OWASP Top 10 risks; input validation at the boundaries.
- Secrets management; encryption in transit and at rest; personal data and GDPR (or local law); audit log.
- Abuse: rate limits, spam, scraping, fraud.

### 10. Reliability and operations
- Availability target; RPO/RTO; backups and restore drills.
- Environments; CI/CD; deploys and rollback; migrations without downtime where needed.
- Logging, metrics, alerts, error tracking; who gets woken up (for a solo developer, usually nobody: design for it).

### 11. Costs
- Monthly ranges now and in a year: hosting, database, storage, vendors, LLM.
- Own project: infrastructure and services. Client: plus paid vendors. Never labour.
- Prices from current price lists, dated, with sources; free tiers and their cliffs.

### 12. AI-assisted development and token economy
A priority that grows with the project's size.
- Workflow: spec-driven development with tests is the default, not a question (OpenSpec unless the profile or the project says otherwise); phase per session, the dpr chain; model per phase (strong for grilling and review, cheaper for implementation). Ask only how, not whether.
- Testing strategy: which layers need unit tests (always the domain core), integration tests against real services (containers rather than mocks), contract, golden or conformance tests where outputs must stay stable, e2e for the key scenarios and when; every spec scenario maps to a test; tests that enforce project conventions (e.g. every endpoint declares access and audit). Tests are part of each change, never a later phase.
- Repo and docs structure: one source per fact (specs hold requirements, docs explain and link, ADRs hold decisions); a compact `CLAUDE.md` that links instead of retelling.
- Code shaped for small contexts: modules with narrow public APIs, small files, explicit types, conventional layout.
- Tests: fast, deterministic, quiet reporters; per-module test runs.
- Conventions the dpr skills read: roadmap location, commit rules.
- Token rules: the standard list (`~/.claude/dpr/shared/token-rules.md`) goes into the project's `CLAUDE.md` by itself; discuss only what this project adds or changes.

### 13. LLM in the product
Only if the product uses an LLM.
- Tasks for the model; model choice per task; prompt caching; batching.
- Cost per request and per active user; limits and quotas.
- Quality: evals, fallbacks, human review; safety and prompt injection; data sent to the provider.

### 14. Edge cases and risks sweep
Before closing the agenda, check the plan against: empty and missing data; limits and very large inputs; concurrency and repeated actions (idempotency); partial failure and retries; restart and recovery; time zones and date boundaries; deleting or changing related entities; denied access; invalid input; vendor outage; the bus factor of a solo developer.

## Architecture baseline

The default for M/L/XL: simple, but not primitive, so features can pile on without the architecture becoming the problem.

- **Modular monolith.** One deployable; modules by domain area (DDD-lite bounded contexts), each with a narrow public API; no module reaches into another's internals or tables.
- **Layers inside a module:** domain (entities, value objects, domain services, rules), application (use cases, transactions, orchestration), infrastructure (persistence, external services, delivery: HTTP, CLI, jobs).
- **Ports and adapters at the external boundaries:** database, queues, vendors and the clock sit behind interfaces, injected (DI). These seams make the evolution triggers cheap.
- **OOP in the core** (Fowler, GoF): a rich domain model; PoEAA patterns where they fit (Domain Model, Service Layer, Repository, Unit of Work, Data Mapper, Value Object); GoF patterns where a real variation point exists (Strategy, Factory, Adapter, Decorator, Observer, Command, Template Method); SOLID; composition over inheritance. No pattern without a reason.
- **Idioms at the edges:** UI, scripts, infrastructure code and data pipelines follow the stack's own idioms (hooks in React, plain functions in scripts); fighting the framework costs people and agents more than it gives. When choosing a stack, good OOP support is a plus.
- **Always from day one:** strict typing; validation at the boundaries; explicit error handling; configuration from the environment (12-factor); versioned migrations; structured logs with request ids; tests per module.
- **Not by default:** microservices, event sourcing, CQRS, a message broker, Kubernetes, a separate read store, GraphQL federation. Each needs a stated requirement or becomes an evolution trigger.

## Evolution triggers

Record each deferred complexity as: trigger (a measurable condition) → step → what to do now so the step stays cheap. Examples:

| Trigger | Step | Now |
|---|---|---|
| background work > N jobs/min or jobs block requests | a queue and workers | jobs behind a port, idempotent handlers |
| read load > N rps on hot data | cache, then read replicas | reads through repositories |
| a module needs its own scaling or release cycle | extract it into a service | narrow module API, no shared tables |
| full-text needs beyond the database | a search engine | search behind a port |
| more than one team on the code | stricter module ownership | module boundaries enforced by lint or tests |

## Agent-friendliness

Criteria for the agent impact line on stack, architecture and tooling options:

- Mainstream, stable, well-documented technology the models know well; avoid fresh releases and niche tools without a reason.
- Strict static types and schemas (codegen from schemas where it removes hand-written glue).
- Conventional project layout; small files and modules with narrow public APIs, so a task fits a small context.
- Fast, deterministic tests with quiet reporters; per-module runs.
- Little magic (metaprogramming, implicit wiring, global state).
- CLI-first tooling: builds, migrations, deploys run from the command line.

## Output size

`docs/discovery.md` without its Audit: about 150 lines for M, 250 for L, 400 for XL. A guide, not a hard limit: bullet points and tables, no prose. Over the target, cut what the roadmap does not need.
