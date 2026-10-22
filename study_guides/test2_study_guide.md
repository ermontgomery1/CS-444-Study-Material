# Test 2 Study Guide

## Quick Reference: Last-Minute Review

### High-value distinctions

- **CWE vs. CVE:** CWE is a category of weakness; CVE identifies a specific disclosed vulnerability.
- **Authentication vs. authorization:** Authentication asks who you are; authorization asks what you may do. Check authorization on every protected action/resource.
- **CVSS vs. EPSS:** CVSS estimates severity; EPSS estimates likelihood of exploitation in the next 30 days. Use both to prioritize.
- **SBOM vs. transparency:** An SBOM lists components and relationships, but transparency also involves provenance, reproducibility, and verifiability.
- **OpenSSF:** **Scorecard** assesses project practices; **SLSA** addresses build integrity/provenance; **S2C2F** guides safe dependency consumption.

### CWE recognition cues

| If you see... | Think... |
|---|---|
| Untrusted data rendered into a web page | **CWE-79** (XSS) |
| Input changing a database query | **CWE-89** (SQL injection) |
| Input changing an OS command | **CWE-78** (OS command injection) |
| A user-controlled path escaping its directory | **CWE-22** (path traversal) |
| An authenticated user performing an action without a permission check | **CWE-862** (missing authorization) |
| A browser tricked into sending an authenticated request | **CWE-352** (CSRF) |
| Reading/writing beyond a buffer | **CWE-125** (out-of-bounds read) / **CWE-787** (out-of-bounds write) |
| Using memory after it has been freed | **CWE-416** (use after free) |
| Upload accepted without safe type restrictions | **CWE-434** (unrestricted dangerous file upload) |

### Testing: pick the right tool

| Method | Best quick description | Main advantage | Main limitation |
|---|---|---|---|
| **SAST** | Whitebox; inspects code without executing it. | Early feedback; broad code/API pattern coverage; no running app needed. | False positives; misses runtime context, business logic, and some auth/workflow issues. |
| **DAST** | Blackbox; attacks a running app from outside. | Tests the deployed stack and can show exploitable behavior/misconfiguration. | Needs a deployed, navigable app; coverage can be limited; usually does not pinpoint code. |
| **IAST** | In-app agent observes code/data flow during runtime tests. | Contextual findings with code location; pairs well with functional tests. | Requires supported runtime/agent; only covers executed paths; adds overhead. |
| **Penetration test** | Human or guided attack simulation against a system. | Finds operational/configuration and attack-chain issues. | Skill- and time-intensive; ad hoc tests may not be repeatable. |

**Testing basics:** Blackbox = inputs/outputs; whitebox = internal/code knowledge. Unit = component; system = whole application. Include both functional checks (does the control work?) and adversarial checks (can it be bypassed?). Write repeatable steps, expected results, and actual results.

### Secure design in one pass

- **Least privilege:** Only necessary permissions, for only as long as needed.
- **Fail-safe defaults:** On error, deny access and preserve a secure state.
- **Complete mediation:** Recheck authorization on every protected access.
- **Separation of duties:** Sensitive actions require independent checks.
- **Minimize trust:** Validate inputs and results at trust boundaries.
- **Least common mechanism:** Reduce shared state/mechanisms between users.
- **Economy of mechanism:** Keep security controls simple and verifiable.
- **Open design:** Do not rely on secrecy of the design; protect keys/secrets.
- **Defense in depth:** Layer independent safeguards.
- **Traceability:** Link each security requirement to design, code, and tests.

### Secure coding rules to remember

1. **Allowlist** expected input; do not rely on a denylist.
2. Validate on the **server** even when the client validates too.
3. Use **context-aware output encoding** to prevent XSS.
4. Use **parameterized queries** and safe process APIs; never build executable commands by concatenating untrusted input.
5. Default to **authenticated and protected** routes; explicitly expose only intended public resources.
6. Check object-level **authorization**; an opaque ID is not a substitute for permission checks.
7. Use **anti-CSRF tokens** for state-changing requests.
8. Use vetted cryptography and dedicated **password hashing** with unique salts.
9. Check buffer bounds and lifetimes; never use freed memory.

**Memory hook:** Keep *code separate from data*, *identity separate from permission*, and *client-side checks separate from trust*—the server remains responsible for validation and authorization.

## 1. Software Supply Chain Security

### Core concepts

- **Software supply chain:** Everything involved in building and delivering software: source code, open-source and commercial components, build tools, the CI/CD pipeline, package registries, and distribution channels.
- **Transparency:** Disclosing what is inside a product, its potential risks, and its provenance. This can include who made the hardware, firmware, and operating system, as well as what is pre-installed.
- **Provenance:** Verifiable information about where a software artifact came from, who built it, what source was used, and how it was built.
- **Reproducible builds:** Building the same source in the same build environment produces bit-for-bit identical artifacts. This helps confirm that a binary came from the claimed source.
- **Verifiability:** Consumers can independently check claims about an artifact, for example by checking signatures, hashes, and provenance attestations, instead of relying only on a vendor's word.

### Software Bills of Materials (SBOMs)

A **Software Bill of Materials (SBOM)** is a formal record of the components used to build software and the relationships among them. It is like an ingredients list for a software product. It may be provided directly to purchasers or published publicly.

An SBOM contributes to transparency, but **an SBOM alone is not enough**. Reproducibility and verifiability are also important.

**Minimum SBOM fields**

- Author and timestamp
- Lifecycle phase
- Component name and supplier
- Version and hash
- License
- Sub-components and dependencies

A **transitive dependency** is a dependency of a dependency, or a component pulled into software indirectly. SBOMs record dependency relationships so these components are visible too.

**SBOM use cases**

| Audience | Common uses |
|---|---|
| Developers | Find vulnerable components; track support status and licenses; manage dependencies and integration; identify transitive dependencies. |
| Consumers | Understand security implications; check support and licenses; verify the source; make informed purchasing decisions. |

### Other bills of materials

| Type | What it inventories |
|---|---|
| **HBOM (Hardware-BOM)** | Hardware components such as chips, boards, and firmware, plus their suppliers. |
| **AI-BOM / ML-BOM** | AI/ML models, datasets, training sources, frameworks, versions, and provenance. |
| **CBOM (Cryptography-BOM)** | Cryptographic assets such as algorithms, keys, certificates, protocols, and libraries. It can help identify weak or quantum-vulnerable cryptography. |
| **OBOM (Operational-BOM)** | The runtime and operational environment, including deployment configuration, infrastructure, services, and runtime dependencies. |

### Supply-chain risks and measurements

Supply-chain attacks can target every stage of the SDLC/DevOps pipeline:

1. **Code:** Compromised developer accounts or source repositories.
2. **Dependencies:** Malicious or vulnerable third-party packages.
3. **Build:** Compromised build servers or CI pipelines.
4. **Release:** Tampered artifacts or package registries.
5. **Deploy and operate:** Compromised deployment or update channels.

- **Malicious package:** A package published to an open-source registry with intentionally malicious code. Sonatype reported 245,000 malicious packages in 2023, twice the prior year's number.
- **Unmaintained package:** An open-source package that no longer receives updates or security fixes. Sonatype reported that 18.6% of Java and JavaScript packages were unmaintained.
- **OSSRA (Open Source Security and Risk Analysis):** An annual Synopsys (now Black Duck) report that audits commercial codebases for open-source usage, known vulnerabilities, license conflicts, and outdated components.

### Prioritizing vulnerability risk

| Measure | What it tells you | How it is used |
|---|---|---|
| **CVSS (Common Vulnerability Scoring System)** | Vulnerability severity on a 0-10 scale, based on exploitability and impact metrics. | Helps prioritize which weaknesses to fix. |
| **EPSS (Exploit Prediction Scoring System)** | Estimated probability that a vulnerability will be exploited in the wild in the next 30 days. | Used with CVSS to prioritize weaknesses. |

### OpenSSF Scorecard

**OpenSSF Scorecard** is an automated tool from the Open Source Security Foundation that rates open-source projects from 0 to 10 across security checks. Checks include vulnerabilities, dependency updates, maintenance, security policies, licenses, CI testing, fuzzing, static analysis, binary artifacts, branch protection, code review, pinned dependencies, token permissions, packaging, and signed releases.

| Check | What it examines |
|---|---|
| **Pinned dependencies** | Whether dependencies, including CI actions and container images, are locked to a specific version or hash, preventing silent upstream changes. |
| **Branch protection** | Whether default or release branches require reviews and status checks before merging, and block force-pushes and deletion. |
| **Dangerous workflow** | Whether CI workflows use risky patterns, such as running untrusted pull-request code with privileged triggers or injecting untrusted input into scripts. |
| **Token permissions** | Whether CI workflow tokens follow least privilege, with read-only access by default. |
| **Signed releases** | Whether release artifacts are cryptographically signed so consumers can verify them. |
| **Binary artifacts** | Whether binaries are checked into the repository; these cannot be reviewed like source code and may conceal malicious code. |
| **Maintained** | Whether the project is actively maintained, based on recent commits and issue activity. |
| **CII Best Practices Badge** | Whether the project has earned the OpenSSF (formerly CII) badge for following open-source security best practices. |

### Supply-chain security frameworks

- **SLSA (Supply-chain Levels for Software Artifacts, pronounced "salsa"):** An OpenSSF framework of progressively stronger build-integrity and provenance guarantees, intended to prevent artifacts from being tampered with between source and consumer.

  | Level | Guarantee |
  |---|---|
  | **L0** | No guarantees. |
  | **L1** | Provenance exists and describes how the artifact was built. |
  | **L2** | A hosted build platform produces signed provenance. |
  | **L3** | A hardened build platform isolates builds and protects provenance from forgery. |

- **S2C2F (Secure Supply Chain Consumption Framework):** A framework created by Microsoft and now under OpenSSF for safely consuming open-source dependencies. Its practices are **ingest, inventory, update, enforce, audit, scan, rebuild, fix, and upstream**, organized into maturity levels 1-4.

### NIST Secure Software Development Framework

The **NIST Secure Software Development Framework (SSDF)** groups secure-development practices into four areas:

| Practice group | Focus |
|---|---|
| **Prepare the Organization (PO)** | Prepare the organization's people, processes, and technology for secure development. |
| **Protect the Software (PS)** | Protect software components from tampering and unauthorized access. |
| **Produce Well-Secured Software (PW)** | Produce releases with as few security vulnerabilities as possible. |
| **Respond to Vulnerabilities (RV)** | Find and fix vulnerabilities in releases and prevent similar issues from recurring. |

### OpenSSF: exam focus

**OpenSSF (Open Source Security Foundation)** coordinates projects and practices that improve the security of open-source software and its supply chain. Know how these items differ:

| OpenSSF item | Main purpose |
|---|---|
| **Scorecard** | Assesses the security posture of an open-source project through automated checks. |
| **SLSA** | Provides levels of assurance for build integrity and artifact provenance. |
| **S2C2F** | Guides organizations in safely consuming and maintaining open-source dependencies. |

Scorecard is a set of project health/security checks, not a guarantee that a project is vulnerability-free. SLSA focuses on how software is built; S2C2F focuses on how dependencies are consumed.

## 2. CWE Top 25 and Common Weaknesses

**CWE (Common Weakness Enumeration)** is a catalog and classification system for types of software weaknesses. A CWE describes a weakness category; a **CVE** identifies a particular publicly disclosed vulnerability. The provided Lecture 6 slides describe the ten entries below in detail as examples from the CWE Top 25 topic; they do not enumerate all 25. Rankings can vary by edition, so use the professor's assigned edition if the complete list is required.

| Rank in lecture | CWE | Weakness | What can go wrong / prevention |
|---:|---|---|---|
| 1 | **CWE-79** | Improper Neutralization of Input During Web Page Generation (cross-site scripting, or XSS) | Untrusted data is included in a page without context-appropriate output encoding, so the browser may treat it as executable content. Encode output for its HTML/attribute/JavaScript context. |
| 2 | **CWE-787** | Out-of-bounds Write | A program writes beyond the beginning or end of an allocated buffer, potentially corrupting memory. Check bounds and use memory-safe operations/languages. |
| 3 | **CWE-89** | Improper Neutralization of Special Elements in an SQL Command (SQL injection) | Untrusted input changes a database query's meaning. Use parameterized queries or prepared statements rather than concatenating input into SQL. |
| 4 | **CWE-352** | Cross-Site Request Forgery (CSRF) | A victim's authenticated browser is tricked into making an unwanted request. Use anti-CSRF tokens and appropriate cookie protections; verify sensitive actions. |
| 5 | **CWE-22** | Improper Limitation of a Pathname to a Restricted Directory (path traversal) | A crafted path escapes its intended directory. Canonicalize and validate paths, enforce an allowed base directory, and prefer indirect object references where appropriate. |
| 6 | **CWE-125** | Out-of-bounds Read | A program reads outside an intended buffer, which can cause crashes or expose data. Validate indexes and lengths before reading. |
| 7 | **CWE-78** | Improper Neutralization of Special Elements in an OS Command (OS command injection) | Untrusted input changes a command executed by the operating system. Avoid shell command construction; use safe APIs and pass validated arguments separately. |
| 8 | **CWE-416** | Use After Free | A program uses a pointer after its memory has been freed, causing unpredictable behavior or memory corruption. Use safe ownership/lifetime patterns and avoid stale references. |
| 9 | **CWE-862** | Missing Authorization | The application verifies identity but does not verify that the user is permitted to perform the requested action. Check authorization for each protected action and resource. |
| 10 | **CWE-434** | Unrestricted Upload of File with Dangerous Type | An application accepts dangerous files without adequate checks, potentially allowing execution or other harm. Restrict allowed types and sizes, validate content, and store uploads safely. |

**Recognition cues:** Untrusted text rendered into a page suggests CWE-79; input used to assemble a query suggests CWE-89; input used to form a command suggests CWE-78; a user-controlled filename suggests CWE-22; and a logged-in user accessing another user's data without a permission check suggests CWE-862.

**Related lecture terms:** **Exploit Database (Exploit-DB)** is a public archive of exploit examples and proof-of-concept code associated with known weaknesses. A **dangling pointer** still refers to memory that has been freed; using it can cause a CWE-416 use-after-free. A **web shell** is a malicious server-side script that can expose command execution through web requests, which is one reason dangerous uploads must be rejected and stored safely.

## 3. Security Testing

### Testing dimensions

Security testing can be described along three dimensions:

- **Blackbox vs. whitebox**
- **System vs. unit test cases**
- **Runtime vs. compile time**

These dimensions describe different aspects of a test and can be combined. **Blackbox** testing observes the application through inputs and outputs without source-code knowledge; **whitebox** testing uses code or internal knowledge. **System** tests exercise the whole application, while **unit** tests focus on a component. **Runtime** tests examine executing software; **compile-time/static** analysis examines code without executing it.

When planning a repeatable security test case, record:

- A unique, explanatory identifier (optionally mapped to a standard such as ASVS or CWE)
- Repeatable input and steps
- Expected output
- Actual result

Include both **functional security tests** (do security mechanisms work as specified?) and **adversarial tests** (how might an attacker misuse or bypass them?).

### Penetration testing

**Penetration testing** evaluates a computer system or network by simulating an attack from a malicious source. It is typically performed in a real production environment and focuses on operational and configuration issues. It is the most commonly used software security practice, but is often opportunistic and requires substantial security knowledge and skill.

| Approach | Description |
|---|---|
| **Ad hoc penetration testing** | Has no repeatable framework. It is opportunistic and cannot be reliably verified or reproduced. |
| **Systematic penetration testing** | Follows a framework or guideline and uses planned test cases, making the process repeatable and verifiable. Examples include OWASP ASVS and the OWASP Web Security Testing Guide. |

**OWASP ASVS (Application Security Verification Standard)** is a catalog of web-application security requirements, organized into chapters (for example, V5: Validation, Sanitization and Encoding) and three levels: **L1** minimum, **L2** standard, and **L3** critical applications. It can be used to plan security test cases.

For the lecture's approximate breakdown, **L1** covers basic, minimal requirements (about 20%); **L2** adds protection against less common attacks (about 50%); and **L3** is the highest level for critical applications, emphasizing stronger or redundant defenses (about 30%). Treat the percentages as the course flashcard's approximate figures.

**OWASP Web Security Testing Guide (WSTG)** is a detailed guide to testing web application security. Its scenarios cover areas such as information gathering, configuration, authentication, authorization, session management, input validation, error handling, cryptography, business logic, and client-side testing. Scenario IDs include examples such as `WSTG-INPV-05`.

- **Functional security testing:** Checks that security mechanisms such as authentication, access control, and encryption are implemented correctly.
- **Adversarial security testing:** Uses a risk-based approach that considers and simulates an attacker's methods, such as attempting injection.

### SAST, DAST, and IAST at a glance

| Technique | Perspective and timing | How it works |
|---|---|---|
| **SAST (Static Application Security Testing)** | Whitebox; analyzes code without running it, sometimes without compiling it. | Searches for bug patterns or data/control-flow issues. |
| **DAST (Dynamic Application Security Testing)** | Blackbox; tests a completed, running application from the outside. | Repeatedly simulates attacks through the application's front end. |
| **IAST (Interactive Application Security Testing)** | Inside-out; observes a running application while automated tests or people interact with it. | Instruments the application with agents and combines code visibility with runtime HTTP traffic and execution context. |

#### SAST

SAST looks for **bug patterns**: error-prone coding practices caused by a poor design pattern, misunderstanding language semantics, or common mistakes. It is increasingly used to find vulnerabilities and can be configured with rulesets, such as OWASP Top 10 rules.

| Strengths | Weaknesses |
|---|---|
| Runs early in the SDLC, such as in an IDE or CI pipeline. | Can have a higher false-positive rate because it lacks runtime context. |
| Covers a wide range of API misuse. | May miss authentication and workflow issues. |
| Does not require a running environment. | Requires rule tuning and is weak at business-logic flaws, runtime configuration, and CSRF or authentication problems without explicit patterns. |

Static-analysis results need human judgment:

- **False positive:** The tool reports a bug that the program does not actually contain. Tools make assumptions and approximations, for example by assuming both branches of a conditional can run, so alerts need review.
- **False negative:** The software contains a bug that the tool does not report. Reducing false positives can increase the risk of false negatives.
- **Harmless bug:** A real finding that is not important enough to act on. Tools may let users filter out certain findings or permanently suppress a warning.

#### DAST

DAST systematically and repeatedly simulates attacks against a completed, running application. It is an **outside-in** approach and a form of automated penetration testing.

Typical DAST workflow:

1. Build an **attack surface map** of entry points, including URLs, APIs, parameters, and forms, where input reaches the application.
2. Use a **spider (crawler)** to follow links through HTML pages and discover entry points.
3. Select attack strings from a **payload bank** and send them to the discovered entry points.

**ZAP (Zed Attack Proxy)** is a free, open-source DAST tool and intercepting proxy originally from OWASP. It can spider an application and repeatedly send payloads or bad input to look for vulnerabilities.

**Client-side bypassing** means getting around validation that runs only in the browser, such as JavaScript checks or HTML form limits, by intercepting and editing requests (for example, with a proxy like ZAP). Therefore, input must also be validated on the server.

| Strengths | Weaknesses |
|---|---|
| Finds exploitable vulnerabilities with minimal user interaction. | Does not identify the exact code location of a vulnerability. |
| Tests the real deployed stack, including proxies, WAFs, and headers. | Reports may require security expertise to interpret and can contain false positives. |
| Produces evidence of exploitability. | Needs a deployed environment; authentication and crawl scripts may be needed. |
| Useful for detecting misconfigurations. | Can take a long time, and coverage is limited by what the scanner can navigate. |

#### IAST

IAST combines SAST and DAST. It instruments application code with embedded agents and analyzes the application from inside at runtime while a human or automated test interacts with it. Like SAST, it can see code; like DAST, it observes HTTP traffic. It also extracts execution context, data flow, and control flow.

- **Instrumentation:** Adding monitoring code or an agent to a running application so it can observe data flow, control flow, and calls at runtime.
- **Taint analysis (source to sink):** Tracks untrusted input (**source**), such as an HTTP parameter, as it flows through a program toward a potentially dangerous operation (**sink**), such as a SQL query, without being sanitized. SAST performs this analysis statically; IAST can perform it at runtime.

| Strengths | Weaknesses |
|---|---|
| Typically produces fewer false positives, though it can produce duplicates. | Requires an agent and a supported runtime. |
| Identifies the vulnerability's code location, like SAST. | Only covers code paths that actually run, so unexecuted paths may be missed. |
| Provides precise data flow and runtime context. | Adds runtime overhead and deployment complexity. |
| Supports custom rules and filtering. | May miss cross-service or workflow logic, as well as TLS, header, and other configuration issues. |
| Works well with existing functional tests; alerts are likely exploitable and actionable. | Considered an emerging approach; claims about it may exceed the available research. |

#### Manual review and choosing a testing approach

Automated tools can run quickly and frequently, but their alerts require review and tools can miss issues. **Manual code review** can apply context and security expertise, including to business logic, but depends on reviewer skill and takes time. It complements rather than replaces automated analysis and runtime testing.

| If the main question is... | A useful starting point |
|---|---|
| "Could this code contain a known unsafe pattern?" | SAST, early in development; confirm findings in context. |
| "Can an external user exploit the deployed application?" | DAST or a systematic penetration test; provide a reachable, configured environment and enough navigation/authentication coverage. |
| "Which executed code path and data flow caused this runtime finding?" | IAST, provided the application/runtime is supported and tests execute the relevant path. |
| "Does the security control meet a requirement, and can an attacker bypass it?" | Plan functional and adversarial test cases; combine whitebox and blackbox methods as appropriate. |

No one method provides complete coverage. Choose based on the risk, development stage, available environment, and the type of issue being sought.

## 4. Secure Design Principles

Secure design aims to prevent weaknesses by making security part of the architecture and requirements, rather than relying only on later testing.

| Principle | Meaning / application |
|---|---|
| **Least privilege** | Give each user, process, or component only the permissions it needs, and only for as long as needed. |
| **Authentication and authorization** | Use authentication that cannot be bypassed or tampered with, then separately check whether the authenticated identity may perform each action. Re-authenticate or require stronger authentication for especially sensitive operations when appropriate. |
| **Fail-safe defaults** | Deny access when a security check fails or cannot be completed. On failure, restore a secure state and undo incomplete changes; do not expose stack traces or sensitive details. |
| **Complete mediation** | Check authorization for every access to a protected resource instead of relying on a previous decision that may be stale. |
| **Separation of duties** | Do not let one condition or individual alone authorize a sensitive action; require independent checks or approvals where appropriate. |
| **Minimize trust** | Validate inputs and security-relevant results, especially across trust boundaries—the points where data or control crosses between parts of a system with different trust levels, such as a browser-to-server request. |
| **Account for external components** | Integrated software brings its own weaknesses, limitations, maintenance needs, and threat model; assess dependencies rather than assuming they are safe. |
| **Least common mechanism** | Avoid sharing mechanisms or state between users when separation is possible; shared mechanisms can become paths for cross-user compromise. |
| **Economy of mechanism** | Keep security controls simple and small enough to understand, verify, and maintain. |
| **Psychological acceptability** | Make security features logical and straightforward so users can use them correctly. |
| **Open design** | Do not depend on secrecy of the design or implementation. Security should rely on protected secrets such as keys or passwords, not an attacker's ignorance. |
| **Abstraction, layering, and modularity** | Hide internals behind clear interfaces and organize layers with limited interactions. This reduces coupling and supports testing one layer at a time. |
| **Complete traceability** | Connect each security requirement to its design, implementation, and test: **requirement → design → code → test**. |
| **Design for iteration** | Make the design changeable so it can adapt when requirements or the deployment environment change, without creating unnecessary security regressions. |
| **Defense in depth** | Use multiple independent safeguards so that if one fails, another can still protect the asset. |

## 5. Secure Coding Philosophies and Practices

Lecture 11 emphasizes a few recurring philosophies: **treat input as untrusted, make safe behavior the default, use purpose-built APIs instead of hand-built security logic, and apply defenses at more than one layer.**

| Practice | Exam takeaway |
|---|---|
| **Allowlist input** | Define what valid input looks like and accept only that. Prefer an allowlist to a denylist: blocking a few known-bad characters can be bypassed with alternatives. Validate on the server, even if the client also validates. |
| **Encode output for its context** | Neutralize data when rendering it into a page to prevent XSS. Use a suitable encoding library rather than trying to remove a few suspicious strings. |
| **Parameterize SQL and commands** | Keep code separate from data. Use parameterized queries/prepared statements for SQL and safe process APIs for OS commands; do not concatenate untrusted input into executable strings. |
| **Use strong, maintained cryptography** | Use vetted libraries and appropriate modern algorithms/modes. Passwords should be stored with a dedicated password-hashing function and unique salts, not reversible encryption or a fast general-purpose hash alone. Use authenticated encryption for data that must be decrypted. |
| **Avoid untrusted redirects** | Do not redirect to a URL supplied by a user unless it matches an explicit allowlist; otherwise an open redirect can send users to an attacker-controlled site. |
| **Avoid direct object references** | Do not trust a client-supplied file path or object identifier as proof of access. An opaque, indirect reference can hide the real identifier, but the server must still check authorization for the requested object. Exposing an identifier without that check can cause an insecure direct object reference (IDOR). |
| **Authenticate by default** | Protect routes, data, and services by default; explicitly mark only intended resources as public. This is safer than leaving everything open unless developers remember to add protection. |
| **Use anti-CSRF protections** | Bind an unpredictable token to the user's session and require it for state-changing requests; reject missing or invalid tokens. |
| **Manage memory safely** | Check buffer sizes and array bounds, pass constant format strings rather than user-controlled format strings, release memory safely, and never use memory after it is freed. Memory protections such as Address Space Layout Randomization (ASLR) and stack canaries/Stack Smashing Protection (SSP) add defense in depth; they do not replace safe code. |
| **Use client and server validation** | Client-side validation improves usability, but can be bypassed. Repeat validation on the server before processing or storing input. |

**Lecture 11 crypto recall:** The flashcard gives “SHA-256 or stronger with a salt” for password storage, and lists AES-256-CBC with a dynamic key/IV (key kept in a Hardware Security Module, or **HSM**) and RSA-2048 for data that must be decrypted later. For real password storage, do not use plain SHA-256 even with a salt; use a dedicated, deliberately slow password-hashing function. For encryption, use vetted modern constructions and follow current guidance; CBC also needs integrity protection.

An **ORM** and strict input validation can complement parameterized SQL, but they are not substitutes for safe query construction. A **salt** is unique random data added before password hashing so identical passwords do not produce identical hashes.

These practices reinforce the design principles above: server-side validation supports complete mediation and minimizing trust; parameterized queries and output encoding reduce injection risk; and default authentication plus per-object authorization supports fail-safe defaults and least privilege.
