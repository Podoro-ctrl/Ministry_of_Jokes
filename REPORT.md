***FACTOR XI (LOGS)*** `@jonlongf`
**The Rule:** This  rule treats logs as event streams. Logs cannot be written to a file; they should only be written to stdout or stderr. Violations of Rule XI might include writing logs to local files, doing in-process log batching, or embedding log management within the app itself.

**The "Good Violation:** An instance where a violation of Rule XI might be appropriate is when using an extremely high-volume system where stdout is the bottleneck. 

**The Rationale:** If logs can be hundreds of MB or GB per minute, like with fraud detection or clickstream, writing all of that to stdout can overwhelm the container runtime's logging driver and thus introduce latency into the critical path. Violating the rule is a pragmatic decision because it significantly improves performance and makes it easier to build specialized analytics pipelines.

**The Forward-Thinking:** However, the trade-offs include greater operational complexity, increased difficulty when running locally with full behavior, and vendor lock-in.

***FACTOR V (Build,Release,Run)*** `@al47`
**The Rule:** This rule states that the build, release, and run stages must be strictly separated.Builds should produce an immutable artifact, releases should combine that artifact with config, and the running application must never modify its own code.

**The "Good Violation:** An example of a good violation is when the artifact is constantly learning (i.e machine learning). Instead of going through the CI/CD pipeline for every small model update, the application can download new models at runtime.

**The Rationale:** For many modern applications such as machine learning, live service, etc, separating the build, release, and run stages can be impractical

**The Forward:** To follow the 12 factor alignment, we can keep a registry of the runtime changes. These can then later be used for reference to startups, clean builds, etc.

***FACTOR II (Dependencies)*** `@liansia`
**The Rule:** This rule says that an application should explicitly declare all its dependencies and run them in an isolated environment, never relying on undeclared, global system libraries or tools.

**The "Good Violation:** An example is when you have multiple services that all need heavy native tools like ffmpeg or ImageMagick for media processing. Instead of bundling these tools inside every app/container, you install them once in a shared base image or VM and let all apps assume “ffmpeg is available on this platform.”

**The Rationale:** This is pragmatic because it reduces image size, speeds up builds and deployments, and lets operations teams patch or upgrade the tools in one central place instead of across many services.

**The Trade-off:** The team accepts hidden coupling to the platform, weaker reproducibility, and reduced portability, since a change to the shared environment can unexpectedly affect many applications and is harder to recreate elsewhere.

**The Forward:** You can keep this approach flexible by documenting these system-level tools as explicit requirements, validating them at startup, routing usage through a small abstraction layer, and versioning the base image so it’s easy to later move those tools into app-level dependencies or separate services when scaling or portability demands it.

***FACTOR X (DEV/PROD PARITY)*** `@trimedio`
**The Rule:** This rule says development, staging, and production should be as similar as possible. Code, dependencies, and services should match so the app behaves the same in each environment.

**The "Good Violation:** A small internal web app for a student team uses SQLite in development and testing, but production runs on a managed Postgres database in the cloud. Developers never run Postgres locally.

**The Rationale:** Using SQLite in dev is much easier for this team. It avoids installing Docker or a local Postgres instance and keeps setup very simple for new members. The team can clone the repo, run the app, and start building features without fighting environment issues.

**The Tradeoff:** The team accepts that some bugs will only show up in production: differences in SQL syntax, indexing behavior, transaction semantics, or performance characteristics between SQLite and Postgres. They also lose the chance to practice realistic debugging and migration workflows in dev, and they risk subtle data issues when features depend on Postgres-specific behavior.

**The Forward:** However, the trade-offs are that some database bugs and performance issues will only appear in production because SQLite and Postgres behave differently. To stay flexible, the team uses an ORM and stores database settings in environment variables. Later, if the app grows or becomes more important, they can switch dev to Postgres (for example with docker-compose) by only changing config, not the main application code.

## FINAL REPORT
## Section A: Architectural Blueprint
**Diagram:**
![BB](https://github.iu.edu/FA25-SE1-Team20/FA25-SE1-Team20-moj/assets/29674/af7816a7-3ad1-4023-adda-66f24324bc8b)

**Component Definition:**
- **web:** This is the main application server, so it handles routes, auth, form validation, and ensures calls to the DB and AI service. It commmunicates with db via a database connection and with ai-service via HTTP.
- **db:** This is for persistent storage of users, jokes, ratings, actions, etc. It communicates with the web over a DB connection.
- **ai-service:** This is a separate microservice that performs AI analysis. It communicates with the web over HTTP.
- **frontend:** This is the user-facing UI in the browser. It renders pages, submits forms, and displays results and flash messages. It communicates with web over HTTP (GET/POST).

## Section B: Security and Auditing Narrative

### Authentication
The application uses flask login to manage user authentication and session handling. Flask login is secure and well supported for mechanisms such as authhenticating user across requests.

User credentials are protected through password hashing. As shown in the source code for `models.py`. The password is never stored in plain text and during credential verification, the hashed password is compared to the stored hash. Never exposing the raw password.

Upon authentication, the `login_user` function establishes a session for the user. Flask login stores the user's ID in a secure cookie, this makes sure that the session is secure and prevents data exposure.

### Authorization
The application enforces RBAC (Role-Based Access Control) using a custom decorator. Administrative routes are protected by an `admin_required` decorator, which restricts access exclusively to authenticated users with the `admin` role.

The decorator executes before the route handler and performs two checks: it verifies that the user is authenticated and confirms that the user’s role is set to `"admin"`. If either condition fails, the request is immediately rejected with a `403 Forbidden` response, preventing unauthorized access or privilege escalation.

For code, check `moj/decorators.py`.

The application maintains a persistent audit trail using a dedicated UserAction database model. Security relevant events such as user logins and administrative actions are recorded with a timestamp, the acting user, the action type, and the affected resource.

Administrative actions, including editing jokes or modifying user roles, require a justification that is stored alongside the audit record. These logs are persisted in the database and are viewable through the admin panel as well as individual user activity pages, providing transparency and accountability.

Example audit log entry is shown below:

2025-12-12 12:00:00 | user=admin | action=ADMIN_EDIT_JOKE | target=Joke:12 | justification="Inappropriate content"


## Section C: Engineering Pragmatism Review

**12-Factor Justification**
- **Config (Factor III):** The rule says config lives in the environment, not in code. `moj/config.py` pulls `SECRET_KEY`, `DATABASE_URL`, and `AI_SERVICE_URL` from env vars; we knowingly keep a default secret and SQLite fallback to keep local setup painless. Because A13 moved the admin check into `moj/decorators.py`, the only hard-coded role string is centralized—changing it for production is a single edit instead of three route patches.
- **Backing Services (Factor IV):** The rule treats data stores and external services as attached resources. Compose wires Postgres and the AI scorer at runtime (`docker-compose.yml`), and the app reads their URLs from config (`moj/config.py`). With RBAC centralized, we can swap SQLite for Postgres or point to a new AI endpoint without touching each admin route (`moj/routes.py`), which keeps the service portable.
- **Dev/Prod Parity (Factor X):** The rule asks for environments that behave alike. We run the same Flask code and tests everywhere, using in-memory SQLite for speed in tests (`tests/test_admin_user.py`) and Postgres in Compose for realism. A13’s decorator keeps the 403/200 contract identical across both engines, and the admin tests enforce that parity.

**Decoupling (API-First)**
- **The Rule:** Start from the contract so clients stay loosely coupled. We expose JSON like `/api/jokes` (`moj/routes.py`) and call the AI scorer over HTTP (`moj/routes.py`, `ai-service/ai_rater.py`), so templates are just one consumer. Versus a monolith, this lets us trade out the AI provider or add a mobile app that reuses the same endpoints once token auth is layered in—no need to rewrite server-side HTML flows, just honor the existing contract.
