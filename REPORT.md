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

***FACTOR ??? (???)*** `@trimedio`
**The Rule:**

**The "Good Violation:**

**The Rationale:**

**The Forward:**
