<a id="readme-top"></a>

<img width="100%" src="assets/pipeline/hero.svg" alt="Nexus Knox. Nothing I build ships until it has earned it. A pipeline animation runs through six stages: whoami, build, test, evaluate, ship and next." />

<p align="center"><a href="#whoami"><code>01 whoami</code></a> → <a href="#build"><code>02 build</code></a> → <a href="#test"><code>03 test</code></a> → <a href="#evaluate"><code>04 evaluate</code></a> → <a href="#ship"><code>05 ship</code></a> → <a href="#next"><code>06 next</code></a></p>

<!-- AVAILABILITY: edit the line below, then delete this comment's opening and closing markers to show it.
<p align="center"><b>📍 Based in YOUR CITY, Kenya</b> · 🟢 Open to freelance work and junior roles</p>
-->

<a id="whoami"></a>
<img width="100%" src="assets/pipeline/stage-1.svg" alt="Stage 1 of 6: whoami" />

<img width="100%" src="assets/pipeline/whoami.svg" alt="Terminal running whoami: evaluating LLM outputs, auditing training labels, shipping full-stack apps, building Windows tools that never lose a file, status: building in public." />

I'm Nexus Knox, a software engineer who builds full-stack apps and AI tools, and then tests whether they deserve to be trusted. I'm drawn to AI evaluation, software testing, problem solving, and the mathematics and computing underneath them. Most of my work starts with one question: *how would I know if this is wrong?*

<a id="build"></a>
<img width="100%" src="assets/pipeline/stage-2.svg" alt="Stage 2 of 6: build" />

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,fastapi,ts,nextjs,react,tailwind,flask,postgres,supabase,docker,linux,git,githubactions,vscode&perline=14" alt="Toolbox: Python, FastAPI, TypeScript, Next.js, React, Tailwind CSS, Flask, PostgreSQL, Supabase, Docker, Linux, Git, GitHub Actions, VS Code" />
</p>

Python first. FastAPI and Next.js for full-stack work, PostgreSQL for data, and Docker and GitHub Actions so things run the same way twice.

<a id="test"></a>
<img width="100%" src="assets/pipeline/stage-3.svg" alt="Stage 3 of 6: test" />

Four rules I build by, each with a repository that shows it in practice:

- **Prove the grader before trusting it.** [`swe-taskforge`](https://github.com/nexusknox/swe-taskforge) treats a coding challenge as unproven until its reference solution passes repeatedly and its deliberately broken starter fails for the intended reasons.
- **Audit the rubric before it grades.** [`rubricguard`](https://github.com/nexusknox/rubricguard) reports where an AI-evaluation rubric would mis-grade: unchecked requirements, contradictions, ambiguous wording.
- **Reproduce a failure before fixing it.** [`integration-failure-lab`](https://github.com/nexusknox/integration-failure-lab) gives every failure scenario a reproduction test, a root-cause write-up and a verified fix.
- **Data counts only if it is proven.** [`bugfix-dataset`](https://github.com/nexusknox/bugfix-dataset) counts a bug record as verified only when its new tests fail without the fix and pass with it.

<a id="evaluate"></a>
<img width="100%" src="assets/pipeline/stage-4.svg" alt="Stage 4 of 6: evaluate" />

<img width="100%" src="assets/eval-scan.svg" alt="Animated evaluation report" />

| Criterion | Verdict | Evidence |
|:--|:--:|:--|
| Builds things that actually run | ✅ | <!-- COUNT:START -->23<!-- COUNT:END --> public projects, <!-- LIVE:START -->5<!-- LIVE:END --> deployed live |
| Doesn't trust model output blindly | ✅ | Schema validation of model output in every AI app; prompt-injection guards wherever untrusted text reaches the model |
| Tests before shipping | ✅ | 55–65 pytest tests each on four full-stack APIs, run against real PostgreSQL, plus GitHub Actions CI; every desktop tool tested on temporary folders |
| Knows when an AI judge is biased | ✅ | Position-bias check in `llm-response-evaluator` |
| Measures data quality, not vibes | ✅ | Cohen's kappa in `labellint` |
| Handles real files without losing any | ✅ | <!-- DESKTOP:START -->6<!-- DESKTOP:END --> Windows tools that never permanently delete a file: preview and one-click undo where files are renamed or moved, Recycle Bin instead of delete, and all-or-nothing renames in `bulk-renamer` |
| Proves a grader is right before trusting it | ✅ | `swe-taskforge` checks that the reference passes and the starter fails for the intended reason; `rubricguard` audits rubrics before they grade |
| Reproduces failures before fixing them | ✅ | Six integration failures in `integration-failure-lab`, each with a reproduction test, root cause and verified fix |

<a id="ship"></a>
<img width="100%" src="assets/pipeline/stage-5.svg" alt="Stage 5 of 6: ship" />

Small, tested commits; CI on my recent repositories; a tagged release when something is ready.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nexusknox/nexusknox/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/nexusknox/nexusknox/output/github-snake.svg" />
  <img alt="contribution snake" src="https://raw.githubusercontent.com/nexusknox/nexusknox/output/github-snake-dark.svg" />
</picture>

<a id="next"></a>
<img width="100%" src="assets/pipeline/stage-6.svg" alt="Stage 6 of 6: next" />

**Recently released.** Both were listed here as planned, and are now public:

| Project | Status | What it does |
|:--|:--|:--|
| [PipelineDoctor](https://github.com/nexusknox/pipelinedoctor) | v0.1.0 | Explains why a GitHub Actions run failed, from its log, and checks the diagnosis against the repository at the commit the run used. |
| [SecureCode Benchmark](https://github.com/nexusknox/securecode-benchmark) | v0.1.0 | Measures security scanners on vulnerable and fixed Python code whose answer key is proven by working exploits; publishes Bandit's measured results. |

<p align="center">
  <a href="mailto:ivanedens55@gmail.com"><img src="assets/pipeline/contact-email.svg" alt="Email Nexus Knox at ivanedens55@gmail.com" /></a>
  <a href="https://linkedin.com/in/ivan-Kipkoech"><img src="assets/pipeline/contact-linkedin.svg" alt="Nexus Knox on LinkedIn" /></a>
</p>

<a href="#readme-top"><img width="100%" src="assets/pipeline/footer.svg" alt="Pipeline complete, exit 0. Back to the top of the profile." /></a>
