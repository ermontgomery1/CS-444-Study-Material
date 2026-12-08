# CS 444 Final Exam Study Guide

## Quick Exam Map

| Lecture | Main topics | Likely exam focus |
|---|---|---|
| 12 | Secure coding | Safe memory, validation, access control, logging, exceptions, unsafe APIs, standards |
| 13 | SecDevOps | Terminology, manifesto, shift-left pipeline, secrets, immutable infrastructure, challenges |
| 14 | Threat modeling | Process, vocabulary, DFDs, trust boundaries, STRIDE, threat statements, risk, testing |
| 15 | AI/ML security and CTI | PLOT4AI, OWASP threats, AI harm, MLSecOps, Pyramid of Pain, CTI, ATT&CK |
| 16 | Security metrics | Measures vs. metrics, quality criteria, metric types, SAMM |
| 17 | Human factors | Developer behavior, reviews, warnings, advice, collaboration, security culture |

---

## Key Terms Glossary

| Term | Definition |
|---|---|
| **ASLR** | Address Space Layout Randomization: randomizes memory locations to make exploiting fixed addresses harder. |
| **Abuse case** | A malicious use of a legitimate feature or requirement that shows how an attacker could misuse the system. |
| **Attack surface** | The set of accessible entry points, interfaces, data flows, and components that an attacker could reach or influence. |
| **Attack tree** | A diagram of paths to a security goal; **AND** means every child condition is needed, while **OR** means alternative paths can achieve the goal. |
| **Asset** | Something with confidentiality, integrity, availability, accountability, or other value that must be protected. |
| **Authorization** | The decision about whether an authenticated actor may perform a specific action on a specific resource. |
| **Authentication** | The process of establishing or verifying who or what an actor is. |
| **CI/CD** | Continuous integration/continuous delivery or deployment: automated build, test, and release practices that move software to environments rapidly. |
| **Control** | A safeguard that prevents, detects, limits, or responds to a threat. Controls may be preventive or detective. |
| **CTI** | Cyber Threat Intelligence: contextual, timely, and actionable information used to make defensive decisions. |
| **DAST** | Dynamic Application Security Testing: testing a running application by sending requests or attack patterns to it. |
| **DFD** | Data Flow Diagram: a visual model of processes, external entities, data stores, and data flows in a system. |
| **DevOps** | A culture and set of practices that integrates development and operations to deliver software quickly and reliably. |
| **DevOpsSec** | A model in which security is added later, often around release and production feedback. |
| **DevSecOps** | A model that integrates security with development and operations throughout integration and delivery. |
| **DotEnv** | A convention/tool for storing environment variables, often using a local `.env` file; secrets stored this way should still be protected and should not be committed. |
| **DREAD** | An older risk-prioritization mnemonic for **Damage potential, Reproducibility, Exploitability, Affected users, and Discoverability**. It produces ordinal scores, not probabilities. |
| **Fuzzing** | Supplying malformed or unexpected inputs to an application or parser to find crashes and vulnerabilities. |
| **Golden image** | A validated, versioned infrastructure or machine-image baseline used to build replacement instances consistently. |
| **IaaS** | Infrastructure as a Service: cloud resources such as virtual machines, storage, and networks that the customer still must configure and secure. |
| **Immutable infrastructure** | An infrastructure pattern in which deployed components are replaced from known-good images rather than modified in place. |
| **Log forging / log injection** | Altering log contents through attacker-controlled text, such as inserting fake records or escape sequences. |
| **MITRE** | A U.S. not-for-profit research organization that maintains cybersecurity knowledge frameworks, including ATT&CK and D3FEND. |
| **MITRE ATT&CK** | Adversary Tactics, Techniques, and Common Knowledge: a knowledge base describing adversary goals (**tactics**) and ways to achieve them (**techniques**). |
| **MITRE ATLAS** | Adversarial Threat Landscape for Artificial-Intelligence Systems: a knowledge base of adversary techniques against AI/ML systems. |
| **MITRE D3FEND** | A knowledge graph of defensive techniques that can counter or detect specific ATT&CK behaviors. |
| **Misuse case** | A deliberately harmful behavior used during requirements elicitation to describe how a system should prevent or handle abuse. |
| **MLSecOps** | Continuous security of the ML lifecycle, including data, training, models, pipelines, deployment, monitoring, and updates. |
| **OSINT** | Open-Source Intelligence: intelligence collected from publicly available sources such as advisories, articles, forums, and breach reports. |
| **PASTA** | Process for Attack Simulation and Threat Analysis: a risk-centric threat-modeling methodology that connects business objectives, architecture, attacks, weaknesses, and risk. |
| **PLOT4AI** | A practical threat library containing 138 questions/threat scenarios for identifying risks in AI/ML projects. |
| **Pyramid of Pain** | A model showing that indicators from hashes and IP addresses are easier for attackers to replace than tools and behaviors/TTPs. |
| **RASP** | Runtime Application Self-Protection: security controls embedded in or attached to a running application that observe behavior and can block attacks. |
| **Risk** | In this course, an ordinal triage concept commonly expressed as likelihood multiplied by impact; it should be based on evidence and is not a probability or guaranteed loss. |
| **SAST** | Static Application Security Testing: analyzing source code or binaries without executing the application. |
| **SCA** | Software Composition Analysis: identifying and assessing third-party and open-source dependencies for risk. |
| **SAMM** | OWASP Software Assurance Maturity Model: an organization-level framework for measuring and improving software-security practices. |
| **SecDevOps** | Security-led DevOps in which security is the organizing principle and is integrated early and continuously. |
| **Shift left** | Moving security checks, design decisions, and feedback earlier into development and CI/CD. |
| **SIEM** | Security Information and Event Management: collects, correlates, and analyzes security events and logs. |
| **SOC** | Security Operations Center: people and processes responsible for monitoring, detecting, investigating, and responding to security events. |
| **STRIDE** | A threat taxonomy: **Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege**. |
| **Threat** | A potential cause of harm or the possibility of an unwanted action exploiting a weakness. |
| **Threat statement** | A concrete statement linking attacker, entry point or weakness, action, and violated asset or security invariant. |
| **Threat hunting** | A proactive red-versus-blue search for evidence that an attacker may already be present. |
| **Threat model** | A structured representation of scope, assets, actors, architecture, assumptions, threats, controls, risk, and verification. |
| **TTP** | Tactics, Techniques, and Procedures: attacker goals, methods, and repeated operational behavior. |
| **Trust boundary** | A boundary across which identities, privileges, data assumptions, or protection mechanisms change. |
| **Weakness** | A defect or missing safeguard that a threat might exploit. |

---

# Lecture 12: Secure Coding, Part 3

## 1. Safe Memory Management

Safe memory practices are especially important in C and C++:

- Limit input size by using bounded functions.
- Verify that input length matches allocated memory.
- Always check array, buffer, and allocation boundaries.
- Never use untrusted input directly as format-string arguments.
- Release memory safely and promptly.
- Never use memory after it has been freed.
- Use memory-safety and exploit-mitigation compiler flags, including:
  - ASLR
  - Stack Smashing Protector (SSP)

**Key distinction:** A buffer overflow is often caused by writing beyond allocated storage, while use-after-free occurs when a program continues using memory after it is released.

## 2. Client-Side and Server-Side Validation

Validation is an example of **defense in depth**.

| Layer | Example | Limitation |
|---|---|---|
| Client-side | JavaScript checks that a review contains only alphanumeric characters | An attacker can bypass the UI and submit requests directly |
| Server-side | Revalidate and sanitize the review before storage | The server is the trust boundary and must not rely on client checks |

**Key rule:** Client-side validation improves usability and provides fast feedback, but it is not security. Security validation must be performed again on the server.

## 3. Access Control and Least Privilege

Prefer checking **specific access permissions** rather than broad roles alone.

### Weak example

```text
if user has role ADMIN or MANAGER:
    deleteAccount()
```

Role checks are coarse and can grant privileges for the wrong action or context.

### Better example

```text
if user has role ADMIN AND user has DELETE_ACCOUNT permission:
    deleteAccount()
```

### Least privilege

- Give a user or component only the privileges it needs.
- Keep privileges for only as long as needed.
- Prefer capability or permission checks at the protected action.
- A valid login is **authentication**; confirming permission is **authorization**.

## 4. Logging and Monitoring

Good logging:

- Uses a logging framework such as SLF4J with Logback or Apache Log4j2.
- Records useful identifying information such as timestamps, source IP, and user ID.
- Does not log passwords, secrets, private data, or other sensitive information.
- Encodes untrusted log data to prevent **log injection**, also called **log forging**.
- Balances quantity: too little logging misses events, while too much logging creates noise and cost.

## 5. Error and Exception Handling

Secure exception handling should:

1. Hide detailed errors from users, including stack traces and system information.
2. Log details securely for operators and developers.
3. Catch exceptions and prevent crashes or undefined states.
4. Centralize and sanitize error handling.
5. Recover to a safe, known state, such as resetting data or sessions.

**Goal:** Fail safely and avoid leaking information that could help an attacker.

## 6. Known Unsafe Functions

### C/C++ examples

| Unsafe or risky API | Concern |
|---|---|
| `gets()` | Reads unlimited input |
| `strcpy()` / `strcat()` | Do not perform bounds checking |
| `sprintf()` | Can overflow a buffer |
| `scanf("%s", ...)` / `sscanf()` without widths | Accept uncontrolled input |
| `strncpy()` misuse | May leave a string non-NUL-terminated |
| `strdup()` misuse | Requires correct lifetime and memory management |
| `malloc()` / `realloc()` misuse | Incorrect allocation sizes or overflow risk |
| `system()` / `popen()` with concatenated input | Potential command injection |
| `atoi()` / `atof()` | Undefined or unreliable handling of bad input |
| `memcpy()` / `memmove()` | Possible integer-overflow mistakes |

### Python examples

| API or practice | Concern |
|---|---|
| `eval()` or `exec()` on untrusted input | Arbitrary code execution |
| `pickle` / `cPickle` on untrusted data | Unsafe deserialization can execute code |
| `os.system()` or `subprocess.call(..., shell=True)` | Command injection when input is unsanitized |
| `yaml.load()` without `SafeLoader` | Arbitrary object construction |
| Python 2 `input()` | Interprets input; legacy risk |

### JavaScript

- Avoid `eval()` and `new Function()` on untrusted strings because they can execute attacker-controlled code.

## 7. Miscellaneous Secure Coding Practices

- Control technical debt and code complexity.
  - Structural complexity concerns the program's structure.
  - Cognitive complexity concerns how difficult code is to understand.
- Read documentation instead of guessing an API's behavior.
- Inspect copied Internet code; it may be outdated or malicious.
- Never hardcode secrets.
- Configure compilers for the highest practical security level.
- Address compiler warnings; do not treat warnings as irrelevant.
- Do not trust a file only because of its header, signature, or extension.
  - Headers can hide steganography or compressed malware.
  - Parsers may trust content after a basic header check.
- Be careful with object-oriented overrides.
  - A malicious subclass may override `finalize()` and affect garbage collection or memory behavior.
  - Mark security-sensitive methods as `final` when they must not be overridden.
- Check concurrent code for race conditions and shared-memory information leaks.
- Native wrappers can expose higher-risk C/C++ behavior.
  - Example: Java/Android code using JNI.
  - Never trust remote procedure calls or native calls without validation and authorization.
- Object cloning may be insecure under default implementation.
  - A shallow copy may omit security checks.
  - Implement cloning logic explicitly where needed.

## 8. Secure Coding Standards

| Standard or guide | Purpose |
|---|---|
| SEI | Comprehensive language-specific secure coding rules from Carnegie Mellon |
| MISRA C/C++ | Safety and reliability guidance, especially in automotive and embedded systems |
| OWASP Secure Coding Practices | Language-agnostic checklist for input validation, output encoding, authentication, and other controls |
| OWASP Developer Guide | Practical secure-development guidance |
| ISO/IEC 27034 | Application security framework |
| ISO/IEC TS 17961 | C secure coding |
| Microsoft Secure Coding Guidelines | Secure .NET and C# development |
| Google/Android guidelines | Android and web secure-development practices |

### Lecture 12 Review

- Validate on the server.
- Apply least privilege and resource-specific authorization.
- Avoid known unsafe functions.
- Log safely and monitor properly.
- Fail safely.
- Use bounded memory operations and defend against memory misuse.
- Treat files, native calls, and copied code as untrusted.

---

# Lecture 13: SecDevOps

## 1. DevOps and Security Terminology

**DevOps** integrates development and operations to deliver software quickly and reliably.

- **DevOpsSec:** Security is integrated with DevOps.
- **DevSecOps:** Security is integrated throughout development and operations.
- **SecDevOps:** Security is the organizing principle and receives early, continuous integration.

Terminology varies; the important point is the timing and level of collaboration.

| Model | Integration timing | Collaboration | Vulnerability-fix focus |
|---|---|---|---|
| SecDevOps | Early in the lifecycle | Close collaboration in a common team | Design and coding phases |
| DevSecOps | During integration | Security and development teams collaborate | Integration testing and code review |
| DevOpsSec | Later, around production and release feedback | Teams collaborate less | Before release or through feedback |

Security flaws should receive the same attention as code defects, rather than being treated as a separate process.

## 2. SecDevOps Culture

- Break down silos.
- Build a unified team.
- Make security approachable.
- Train others and share knowledge.
- Promote transparency.
- Use a two-pizza team or small, manageable ownership groups.

## 3. SecDevOps Manifesto

The SecDevOps manifesto favors:

| Favored | Instead of |
|---|---|
| Leaning in | Always saying no |
| Data and security science | Fear, uncertainty, and doubt |
| Open contribution and collaboration | Security-only requirements |
| Consumable security services with APIs | Mandated controls and paperwork |
| Business-driven security scores | Rubber-stamp security |
| Red and blue team exploit testing | Reliance only on scans and theoretical vulnerabilities |
| 24×7 proactive monitoring | Waiting for incident notification |
| Shared threat intelligence | Keeping security information isolated |
| Compliance operations | Clipboards and disconnected checklists |

## 4. Automation and Processes

Automate:

- Development and production environments.
- Software and security testing.
- Deployment.
- Monitoring and alerting.
- Repetitive feedback and remediation.

Build the pipeline incrementally and expect some failure. Reserve human judgment for sensitive or complex areas such as:

- Access control
- Business logic
- Complex state-changing actions

## 5. Key SecDevOps Goals

- Optimize the use of scarce security personnel.
- Automate work that does not require human judgment.
- Improve consistency.
- Track work status and completion.
- Increase metrics and visibility.
- Reduce development friction through **shift left**.

## 6. SecDevOps Tools

Examples include:

- Version-control systems
- CI/CD systems such as Jenkins
- Container platforms such as Docker
- Configuration management such as Ansible
- Infrastructure as Code such as Terraform
- Monitoring and observation tools such as Splunk
- Continuous feedback and issue tracking
- Asset/configuration inventories
- Change-management systems
- Code review tools
- Linters
- Build and release systems
- Virtualization and backup systems
- Load balancers
- System security monitoring
- Behavior detection and protection

## 7. Reference SecDevOps Pipeline

### Shift left: developer laptop

The developer machine is the first line of defense:

- Required Git pre-commit hooks.
- IDE static analysis.
- Secret scanning.
- Security-engineer peer review.
- Lightweight threat modeling for sensitive areas.

Moving security left reduces late, expensive fixes.

### Commit stage

After a commit:

- Run basic automated tests quickly.
- Run unit and integration tests.
- Run security checks in parallel.
- Identify third-party dependency risk.
- Use incremental static scanning.
- Alert on changes to high-risk areas.
- Digitally sign binaries.

### CI stage

A CI server may include a dedicated security worker:

- Check dependencies.
- Examples: OWASP Dependency Check, Node Security Project, Bundler-Audit, and SRC:CLR.
- Send custom alerts to on-call teams.
- Watch for dangerous security changes, such as password-hashing changes or new password policies.

### CD stage

After a successful commit and passing build:

- Provision IaaS and configuration-management environments using the latest known-good state.
- Make the environment as close to production as practical.
- Run:
  - Comprehensive fuzzing
  - DAST
  - Static analysis
  - Manual security testing
- Establish baselines to detect drift and anomalies.

Heavyweight checks can run as parallel, out-of-band processes.

### Post-acceptance

After passing security checks and deployment:

- Monitoring and alerting
- Runtime application self-protection (RASP)
- Red teaming
- Bug bounties
- External assessments
- Web application firewalls
- Vulnerability management

## 8. Cloud and IaaS Security

Using cloud or IaaS does not remove the customer's security responsibility.

Consider:

- Network security
- Data security
- Auditing capabilities
- Compliance: SOC, PCI, HIPAA, and others
- Encryption capabilities
- Third-party certificates and audits
- Secret storage
- Built-in platform security features

## 9. Secret Management

Systems commonly need database passwords, API keys, microservice credentials, and other shared secrets.

Secret-management options include DotEnv and secret vaults.

### “InSane” Secret Management Principles

- Do not write secrets to disk in cleartext.
- Do not transmit secrets in cleartext.
- Record secret access.
- Limit operator access.
- Use granular access control.
- Mutually authenticate secret-distribution infrastructure.
- Use version control for secret-management configuration and, carefully, secret versions.

## 10. Immutable Infrastructure

**Immutable infrastructure** replaces components during deployment instead of modifying them in place.

- Start from a **golden image** stored in a version catalog.
- Security teams validate images and enforce OS-hardening policies.
- Teams know exactly what should be installed.
- Automation can identify anomalies.
- Tags help manage infrastructure resources.

## 11. Additional SecDevOps Practices

- Chaos testing: intentionally break systems to test resilience.
- Network segmentation.
- Policy as code.
- Compliance as code.
- Software composition analysis.
- Container scanning.

## 12. Top SecDevOps Qualities

According to the MITRE-related qualities in the lecture:

1. Repeat everything.
2. Automate everything.
3. Test everything.
4. Use trusted components.
5. Use metrics to improve.

## 13. SecDevOps Challenges

- Culture of resistance
- Skill shortage
- Organizational silos
- More developers than security engineers
- Tooling overload
- Too many findings to fix

---

# Lecture 14: Threat Modeling, Part 1

## 1. Core Threat-Modeling Vocabulary

| Term | Meaning | CourseHub example |
|---|---|---|
| Asset | Something worth protecting | Grades, assignments, access tokens |
| Threat | A potential cause of harm | A student reads another student's upload |
| Weakness | A flaw or missing safeguard | Missing ownership check in a read handler |
| Attack surface | Reachable entry points | REST API, upload parser, signed URLs |
| Trust boundary | Crossing where assumptions change | Browser → API, API → object store |
| Control | Mechanism that reduces risk | Authorization, audit logging |

## 2. Threat vs. Threat Model

- A **threat** describes something that may cause harm.
- A **threat model** structures assumptions, assets, attackers, entry points, weaknesses, controls, and risk.

Threat-model examples for a GitHub repository could include:

- Unauthorized access
- Too many collaborators
- A compromised GitHub account or platform
- Sensitive information being pushed
- Theft of developer hardware

Lecture models mentioned include:

- **DREAD:** A legacy ordinal risk-scoring mnemonic: **Damage potential, Reproducibility, Exploitability, Affected users, and Discoverability**.
- **PASTA:** **Process for Attack Simulation and Threat Analysis**, a seven-stage, risk-centric methodology that links business objectives to technical threats and attack simulation.
- **Trike:** A threat-modeling framework that focuses on system activities, actor permissions, intended behavior, and risk; it emphasizes authorization and a risk-based view of threats.
- **Personae Non Gratae (PNG):** A threat-modeling approach that begins with personas that represent undesirable or hostile users and asks how their motives and capabilities could violate system goals.
- **Attack-defense trees:** Security goal trees that combine offensive attack branches with defensive countermeasure branches. **AND** means multiple conditions are all required; **OR** means alternatives can achieve the goal.
- Abuse cases and misuse cases
- STRIDE
- DFD and trust-boundary analysis

## 3. Four-Step Threat-Modeling Process

1. **What are we working on?**
   - Scope
   - Assets
   - Architecture
   - Assumptions
2. **What can go wrong?**
   - Attackers
   - Trust boundaries
   - STRIDE
3. **What will we do about it?**
   - Prevent
   - Detect
   - Accept or transfer risk
4. **Did we do a good enough job?**
   - Coverage
   - Tests
   - Evidence
   - Review

Iterate when code, data flows, permissions, infrastructure, or assumptions change.

## 4. CourseHub Case Study

### Functional requirements

- Students upload and download submissions.
- TAs view submissions for assigned courses.
- Faculty enter and publish grades.
- Files are scanned by a background worker.

### Security requirements

- Grades remain confidential and tamper-resistant.
- Course and object isolation is enforced.
- Uploaded files cannot compromise processing.
- Changes are attributable and auditable.

### Assumptions to challenge

- Is this a single institution or multiple institutions?
- Can users participate in multiple courses?
- Can a student or TA hold dual roles?
- Which services are third-party dependencies?

## 5. Assets and Security Invariants

### Key assets

- Grades
- Submissions
- Access tokens
- Logs and audit records
- Object-store data

### CourseHub invariants

- **INV-01 Submission isolation:** A user may read a submission only if it belongs to that user or the user is authorized course staff.
- **INV-02 Grade integrity:** Only authorized faculty may publish or modify final grades.
- **INV-03 File handling:** Uploaded content must never execute as trusted server code.
- **INV-04 Traceability:** Every grade modification records actor, time, object, and result.

## 6. Architecture and Data Flow

A Level-0 context diagram identifies the application and external parties:

- Students
- TAs
- Faculty
- Campus identity provider
- Notification service
- CourseHub system

A Level-1 DFD follows sensitive data through:

- Browser
- API and authorization
- Upload service
- Grade service
- Grade database
- Object store
- Scan worker

A simplified DFD may omit important components such as:

- Identity provider
- Asynchronous queue
- Administrative channel
- Logs
- Secrets
- Network policies

## 7. Trust Boundaries

| Crossing | Assumption | Failure mode |
|---|---|---|
| Browser → API | Identity, session, input provenance | Forged identity, unauthorized object ID |
| API → grade DB | Service role and query scoping | Over-privileged account, cross-course read |
| Upload → object store | Private ACL and naming | Guessable/public files, link leakage |
| Queue → scan worker | Message integrity and workload isolation | Malformed message, hostile parser |
| App → identity provider | Issuer, audience, key rotation | Forged or wrong-audience token |

## 8. Adversary Types

Do not assume every adversary is an unauthenticated hacker.

| Adversary | Capability/example |
|---|---|
| Anonymous attacker | Calls public routes, exhausts resources, attacks login |
| Malicious student | Uses a valid session to access other submissions or grades |
| Over-privileged insider | Uses legitimate staff credentials broadly |
| Compromised dependency | Identity provider, worker, library, or credential is compromised |
| Environmental failure | Misconfiguration, expired certificate, public bucket, missing alerting |

Always state the adversary's capability and foothold before scoring risk.

## 9. STRIDE

STRIDE should be applied to DFD elements, entry points, flows, data stores, and boundaries.

| Category | Meaning | CourseHub example |
|---|---|---|
| **S**poofing | Pretending to be someone or something else | Stolen student session |
| **T**ampering | Unauthorized modification | Client-supplied role or altered grade |
| **R**epudiation | Denying or obscuring an action | No protected audit record for a grade change |
| **I**nformation disclosure | Unauthorized access to information | Cross-user submission read |
| **D**enial of service | Disrupting availability | Upload/processing resource exhaustion |
| **E**levation of privilege | Gaining unauthorized capabilities | Student submits `instructor=true` |

## 10. Threat Statements

Use a concrete format:

> **[Attacker]** plus **[entry point or weakness]** takes **[action]** and violates **[asset or invariant]**.

### Weak statement

> “There may be information disclosure.”

### Strong statement

> “An authenticated student changes `submission_id` and reads another student's file because the API verifies login but not resource ownership.”

## 11. Abuse Case, Misuse Case, and Threat Statement

- **Abuse case:** A malicious use of the system that maps to a legitimate requirement.
- **Misuse case:** A deliberately harmful behavior used during requirement elicitation.
- **Threat statement:** A precise statement of attacker, weakness, action, and violated property.

Example:

- Legitimate use: faculty publishes grades for an assigned course.
- Abuse case: a student tries to alter a grade through a hidden endpoint.
- Threat statement: if the grade API trusts a client role field, a student can submit `instructor=true` and modify grades.

A strong abuse case should identify violated invariants, affected flows, and testable defenses.

## 12. Attack Trees

- **AND:** Every child condition is required.
- **OR:** Different alternatives may achieve the goal.
- Refine each branch until it names identifiable prerequisites.

Example goal: unauthorized grade modification.

- AND: obtain a write path AND bypass policy.
- The write path could use a known API endpoint.
- Policy bypass could use a faulty role or course check.

## 13. Broken Object-Level Authorization Example

Vulnerable pseudo-code:

```text
get_submission(user, submission_id)
    assert user.is_authenticated
    return database.find_by_id(submission_id)
```

Safer pseudo-code:

```text
get_submission(user, submission_id)
    document = database.find_by_id(submission_id)
    require can_read(user, document)
    return document
```

The authorization check must verify ownership or authorized course membership. A role check or opaque ID alone is insufficient.

## 14. File Upload Attack Surface

| Stage | Potential threat |
|---|---|
| Receive | Extension spoofing, excessive size |
| Store | Public ACL, overwrite, untrusted naming |
| Process | Parser exploit, decompression bomb |
| Serve | XSS, content-type mistake, link leakage |

A complete defense separates:

- Upload privilege
- Storage privilege
- Processing privilege
- Download authorization

## 15. Risk Scoring

**Risk = Likelihood × Impact** is a triage method, not a probability or expected financial loss.

- **Likelihood:** attacker access, prerequisites, exposure, existing controls, and history.
- **Impact:** confidentiality, integrity, availability, safety, operational, and institutional consequences.

### Illustrative 5×5 scale

| Score range | Triage |
|---|---|
| 1–7 | Low |
| 8–14 | Medium |
| 15–25 | High |

Define scoring anchors, record uncertainty and evidence, identify a risk owner, and set a review date.

## 16. Example Risk Decisions

| ID | Scenario | Likelihood | Impact | Score | Response |
|---|---|---:|---:|---:|---|
| T01 | Unauthorized submission read | 4 | 4 | 16 | Implement object-level authorization |
| T02 | Unauthorized grade modification | 3 | 5 | 15 | Enforce privilege and course assignment; add audit controls |
| T03 | Hostile file parser input | 3 | 4 | 12 | Sandbox, scan, and size-limit uploads |
| T04 | Weak grade-change logging | 3 | 3 | 9 | Harden the audit trail |
| T06 | Accidental public object | 2 | 5 | 10 | Private defaults and configuration tests |

## 17. Threat Catalog

A useful catalog maps each threat to control and verification evidence.

| Threat | Preventive/detective controls | Verification |
|---|---|---|
| T01 IDOR | Server-side object and course authorization | Cross-user tests return 403/404 |
| T02 grade tampering | Instructor/course-role enforcement and audit logs | Negative tests for students and unrelated TAs |
| T03 malicious upload | Allowlist, content validation, quarantine, sandbox | Malicious samples and decompression limits |
| T04 repudiation | Protected append-only logs with actor/time/object/result | Verify success and denial events |
| T06 public file | Private ACL and short-lived URLs | Automated bucket and expiry checks |

## 18. Defense in Depth for Uploads

1. **Allowlist** expected formats.
2. **Constrain** size, count, expansion, and quotas.
3. **Isolate** storage and processing with least privilege.
4. **Inspect** file type and content; quarantine or transform when needed.
5. **Gate retrieval** with authorization and safe content disposition.

No single upload check is sufficient.

## 19. Convert Threats into Executable Tests

### Authorization property

- Student A requests Submission B: deny.
- Student A requests Submission A: allow.

### Grade integrity property

- A student attempts to patch a grade: deny.
- The assigned faculty member patches the grade: allow.

Good coverage includes:

- Role × resource × course test matrices
- Negative integration tests
- Audit-event assertions
- Configuration checks

## 20. Threat Modeling and Testing

Threat modeling complements, but does not replace, testing.

| Practice | Timing | Primary question |
|---|---|---|
| Threat modeling | Before/during design | What could go wrong in this architecture? |
| SAST/SCA | During build | What code or dependency weaknesses exist? |
| DAST/penetration test | Against a running system | What can be observed or exploited? |
| Monitoring/incident response | After deployment | What is happening and how should it be handled? |

Highest value comes from mapping the **same threat IDs** across requirements, code, tests, and monitoring.

## 21. Operational Threat Modeling Workflow

1. **Plan:** scope, assets, owners, and risk appetite.
2. **Design:** create DFDs and identify threats and controls.
3. **Build:** implement security invariants and policy checks.
4. **Test:** collect control evidence and close risk items.
5. **Operate:** reassess as flows, roles, and dependencies change.

Reassess after:

- A new third-party integration
- A new privilege
- New sensitive data
- A production incident
- A major architecture change

---

# Lecture 15: Threat Models for AI/ML/LLM and Cyber Threat Intelligence

## 1. AI/ML/LLM Threat-Modeling Resources

- **Threat Modeling Process:** OWASP guidance for identifying scope, risks, mitigations, and validation activities.
- **OWASP Threat Dragon:** An open-source threat-modeling tool for drawing data-flow diagrams and recording threats and mitigations.
- Threat Modeling Manifesto
- **pbom.dev:** A resource for producing and understanding a process bill of materials (PBOM), which records process and AI/ML lifecycle components and dependencies.
- PLOT4AI
- MITRE ATLAS
- AI Incident Database
- **AI Harm Taxonomy:** A framework for categorizing harms caused by AI systems, including harms to individuals, groups, society, organizations, and the environment or resources. It helps distinguish when harm is direct or indirect, intentional or incidental, physical or nonphysical, and temporary or long-lasting.

Machine-learning threats should consider the complete lifecycle:

- Data collection
- Training
- Model storage
- Serving
- Updating and retraining
- Monitoring
- Dependencies and infrastructure

## 2. PLOT4AI

PLOT4AI is a threat library for AI/ML projects containing **138 threats**.

Use it to examine:

- Whether the AI system uses people as experiments or decision subjects.
- Whether training or operational data is sensitive or user-controlled.
- Whether model behavior can harm users or groups.
- Whether models, data, APIs, infrastructure, or dependencies can be attacked.
- Whether transparency and accountability controls exist.

## 3. OWASP AI/ML/LLM Resources

Review both the OWASP Top Ten for Generative AI/LLMs and the OWASP Machine Learning Security Top Ten, and study their example scenarios directly.

For the **GenAI/LLM Top Ten**, know the threat categories and how an example maps to assets and controls. Common categories include:

- Prompt injection
- Sensitive information disclosure
- Supply-chain compromise
- Data and model poisoning
- Improper output handling
- Excessive agency
- System-prompt leakage
- Vector and embedding weaknesses
- Misinformation and hallucination
- Unbounded consumption

For the **Machine Learning Security Top Ten**, know the categories covering:

- Input manipulation and adversarial examples
- Data poisoning and model poisoning
- Model inversion and membership inference
- Model theft and supply-chain attacks
- Transfer-learning attacks
- Model skewing
- Output-integrity failures
- Neural-network-specific attacks

**Exam study method:** For each category, identify the harmed asset or property, construct a simple threat or misuse scenario, and name at least one mitigation. Do not memorize category numbers as a substitute for understanding the scenario.

## 4. Threat Modeling for Machine Learning Systems

Relevant resources and approaches include:

- MITRE ATLAS
- AI Incident Database
- AI Harm Taxonomy

Machine-learning threats should consider the complete lifecycle:

- Data collection
- Training
- Model storage
- Serving
- Updating and retraining
- Monitoring
- Dependencies and infrastructure

## 5. MLSecOps / LLM SecOps / AI SecOps

SecOps questions for AI systems include:

- Can model training data be poisoned?
- Is training performed using user input?
- Are online data and model stores protected?
- Is training data sensitive or biased?
- Can a model reveal sensitive data or confidence scores?
- Where does training data come from?
- Are CI/CD flow-control mechanisms sufficient?

MLSecOps integrates continuous data, model, pipeline, deployment, and runtime security.

## 6. Potential AI-Specific Threats

- Model theft or extraction
- Training-data poisoning
- Supply-chain compromise of models or datasets
- Unsafe or insecure generated code
- Prompt or instruction manipulation
- Sensitive-data leakage
- Excessive confidence or misleading output
- Bias or unfair decisions
- Unsafe tool or API actions
- Model drift and degraded behavior

## 7. Pyramid of Pain

The Pyramid of Pain describes how difficult indicators are for an attacker to replace.

| Layer | Example indicator | Relative difficulty for attacker |
|---|---|---|
| Low / easiest to bypass | Hash values | Low |
| | IP addresses | Low–moderate |
| | Domain names | Moderate |
| Higher | Network and host artifacts | Higher |
| | Tools and open-source/custom utilities | High |
| High / hardest | TTPs: attack patterns and behaviors | Highest |

Reactive defenses include antimalware, firewalls, and endpoint protections. Proactive defenses rely on threat intelligence and understanding behavior.

**Study point:** Blocking hashes or IP addresses may only force an attacker to change trivial indicators. Detecting tools and TTPs is harder for the attacker to evade.

## 8. Cyber Threat Intelligence (CTI)

**CTI** is actionable information relevant to defending against a cyberattack.

It is:

- Proactive rather than purely reactive.
- Based on diverse sources.
- Used to improve decisions, not merely to collect data.

### Practical examples

- Which ransomware groups or families are likely to attack a cryptocurrency business?
- What action should be taken when several requests come from a suspicious IP?

Related functions:

- Security operations center (SOC)
- Security information and event management (SIEM)

## 9. CTI Actionability

Actionable CTI should consider:

- Accuracy
- Relevance
- Timeliness
- Ingestibility
- Quality
- Trustworthiness
- Context
- Priority

## 10. Threat Hunting

Threat hunting is a red-versus-blue activity that searches for signs attackers may already be present.

Types mentioned in the lecture:

- Structured
- Unstructured
- Hypothesis-driven
- Situational
- Capture the flag

## 11. Open-Source Intelligence (OSINT)

OSINT sources include:

- Vulnerability reports
- Emerging malware reports
- Security alerts
- New suspicious activities
- Darknet information
- Breached data
- Technical reports

## 12. Knowledge Bases

Important cyber knowledge bases include:

- **Lockheed Martin Cyber Kill Chain:** A model of phases in a cyber intrusion, commonly used to understand where an attack progresses and where defenders can interrupt it.
- **MITRE ATT&CK:** A knowledge base of adversary tactics and techniques observed in the real world.
- **MITRE D3FEND:** A knowledge graph of defensive techniques mapped to ATT&CK behaviors.

## 13. MITRE ATT&CK

ATT&CK organizes adversary behavior from initial access through impact.

The Enterprise framework has **14 high-level tactics**. Know that tactics answer **“what is the adversary trying to achieve?”** and techniques answer **“how might they achieve it?”**

### 14 tactics to review

1. Reconnaissance
2. Resource Development
3. Initial Access
4. Execution
5. Persistence
6. Privilege Escalation
7. Defense Evasion
8. Credential Access
9. Discovery
10. Lateral Movement
11. Collection
12. Command and Control
13. Exfiltration
14. Impact

Review several example techniques, their relationships to data sources and mitigations, and how detections differ from indicators.

## 14. CTI Extraction

### Structured sources

- Open or commercial threat databases
- Community-driven data
- Example: AlienVault OTX / LevelBlue Open Threat Exchange

### Unstructured sources

- Online articles
- Forums
- Social media
- Technical incident reports
- Intrusion analysis reports

A mature CTI process converts these sources into contextual, prioritized, and ingestible intelligence.

---

# Lecture 16: Security Metrics

## 1. Measure vs. Metric

| Measure | Metric |
|---|---|
| Objective | Subjective or interpretive |
| Tangible and concrete | Higher-level and abstract |
| Usually a number | Relationship among several measures |
| Direct observation or count | Context-dependent interpretation |

**Metric = function of a set of measures**

Examples:

- Lines of code versus project size
- Time spent versus effort
- CGPA versus overall merit

## 2. Measuring Security

There is no universally simple definition of a security measure or metric. Possible measures depend on what is being protected and why.

Why measure security?

- Inform practitioners.
- Select software or hardware.
- Prioritize work.
- Improve system and architecture design.
- Estimate cybersecurity readiness.
- Track improvement over time.

## 3. Lord Kelvin and Security

The lecture quotes the idea that improvement requires measurement:

> “If you cannot measure it, you cannot improve it.”

This is useful, but security metrics are hard because they often involve unknown risks and intelligent adversaries.

## 4. Quality Criteria for Security Metrics

The Computer and Information Security Handbook quality criteria include metrics that are:

- Meaningful
- Reproducible
- Objective and unbiased
- Able to show progression over time
- Applicable across a broad range of organizations
- Informative about order and dependencies
- Helpful for identifying needs

Additional concerns from the Comp&Sec 2013 / Yasasin et al. discussion include the reliability of the metric and the real context behind the values.

## 5. Common Industry Metrics

- Number of malware detections
- Number of incidents
- Number of near-misses
- Cost of breaches
- Cost of security resources
- Degree of compliance

Be prepared to explain that these are often lagging indicators and that a count alone does not prove security.

## 6. Management Questions

Security metrics help answer:

- How many controls are enough to be “safe”?
- When is the organization safe?
- How can the cost of controls be justified?
- Is the organization receiving good value?
- How does posture compare to peers or best practices?
- Which controls should be implemented first?
- What dependencies exist between controls?
- Is improvement coming from tools or culture?
- Is the attack surface actually reduced?

## 7. Why Measuring Security Is Hard

The SOS 2012 research in the lecture lists difficult factors:

- Behavior of intelligent adversaries
- Intensity of adversarial effort
- Attractiveness of the target
- Composition of system-development process choices
- Composition of architecture and design decisions

Security outcomes depend on people, environment, time, dependencies, and uncertain attacker behavior.

## 8. Security Metric Types

| Type | Example measures |
|---|---|
| Process | Review coverage, remediation time, testing frequency, policy compliance |
| Network | Firewall changes, alert volume, patch coverage, blocked attacks |
| Software | Vulnerability density, unresolved findings, code coverage, dependency risk |
| People | Training completion, unsafe behavior, warning response, staffing and skill availability |
| Other | Compliance, cost, incident impact, resource utilization |

## 9. CSUR Survey of Security Metrics

The 2016 ACM Computing Surveys paper should be studied for:

- How authors classify and organize metrics
- The difference between measures and metrics
- Methodologies used to evaluate metrics
- Limitations and open challenges
- Practical applicability
- Whether a metric leads to a meaningful decision

## 10. Software Assurance

Lecture topics include:

- OWASP Software Assurance Maturity Model (SAMM)
- Secure software contracts

### OWASP SAMM

OWASP SAMM is a maturity model for improving software security practice across an organization.

Know the following concepts:

- It organizes security assurance into business and practice areas.
- It provides maturity levels.
- It supports self-assessment and improvement planning.
- It is broader than a single technical control.
- It emphasizes measurable progression and repeatable practices.

### SAMM uses

- Evaluate current practices.
- Compare them to a target maturity.
- Identify gaps and dependencies.
- Prioritize an improvement roadmap.
- Track progress over time.

## 11. Metric Quality Checklist

Before trusting a metric, ask:

- Does it measure the intended concept?
- Can it be repeated?
- Is data collection unbiased?
- Does it change in the right direction over time?
- Can it compare organizations or teams fairly?
- Does it reveal dependencies?
- Does it support a decision or improvement action?
- Does it have enough context and quality data?

---

# Lecture 17: Human Factors

## 1. Human Factors in Supply Chains

Human and organizational factors affect software-supply-chain security:

- Usefulness of security tools
- Complexity of CI/CD pipelines
- Dependencies and hierarchies among components
- Trustworthiness of developers

A technically strong control may fail if people find it impractical or cannot understand it.

## 2. Missing Security Defects in Code Review

The ICSE 2021 research in the lecture found that reviewers identify some types more easily than others.

### Easier to identify

- Unsafe method use
- Incorrect buffer-size calculations
- Resource-release issues

### Harder to identify

- Input validation
- Authentication
- Resource utilization

### Factors with negative correlation

- File size
- Directory size
- Prior review volume

### Factors with positive correlation

- Review time
- Number of reviews involving the author

## 3. Human Errors

The TSE 2022 work studied human errors. The exam may test the general lesson that developer mistakes are predictable and influenced by process, cognition, and environment rather than being only individual carelessness.

## 4. Security Mindset of Computer Science Students

Research in the LNCS 2021 lecture material found:

- Large variation in security mindset.
- Full-time developers may differ from students, but non-CS participants can also show varying awareness.
- Some people do not think they are an attacker's target.
- Security and privacy are not always considered part of functional requirements.
- Perceived usefulness of an API or feature can lower the perceived need for a security guardrail.
- Developers sometimes trust other people's code too much.

## 5. Security Warnings

### ICSE 2020 findings

Useful warning design depends on:

- Warning type
- Warning timing
- Context
- Individual developer preferences

### CHI 2021 findings

Warnings may fail when:

- The developer does not understand the alert.
- Phrasing and presentation do not match developer needs.
- Information organization is unclear.
- More experienced developers may benefit less from poor warnings or ignore familiar alerts.

**Exam idea:** Security warnings need to be understandable, relevant, timely, actionable, and appropriately targeted.

## 6. Challenges in Developing Secure Software

The EuroSec 2021 research identified:

- High-confidence and low-confidence developer personality patterns
- A strong association between open-mindedness and vulnerability spotting/fixing ability
- Knowledge
- Experience
- Learning strategy

The CSCW 2017 work noted that security can be viewed as:

- A quality issue
- A business value
- A compliance obstacle
- A technical challenge
- A liability problem
- A technical feature
- A sales pitch

These views shape whether teams prioritize security.

## 7. Actionability of Developer Advice

Developer advice is often:

- Scattered
- Difficult to find
- Inconsistent
- Of uncertain quality
- Debatable

Useful advice should be understandable and directly actionable in the relevant context.

## 8. Unhelpful Assumptions

The CCS 2023 lecture warns against assumptions such as:

- Clearly security-sensitive code will be written securely.
- Organizations can easily adopt new secure coding practices and tools.
- If a tool exists, it will be used.
- Secure coding is only an individual responsibility.
- Agile is unsuited to secure development.
- Keeping software updated is always good.
- Defaults are always secure.
- All developers know or want to code securely.
- API/library developers are security experts.
- Organizations prioritize software security.

These assumptions ignore organizational incentives, workload, usability, defaults, and training.

## 9. Developer Familiarity with Attacks and Defenses

The SPW 2022 material says developer familiarity is limited.

- Familiar examples such as XSS and SQL injection are easier for developers to recognize.
- Less familiar attack and defense categories may be missed.

## 10. Collaboration Factors

The SecDev 2021 material identifies factors that affect collaboration, but the study guide should focus on the central lesson:

- Security depends on team process, not only individual expertise.
- Developers, security personnel, and operations need usable channels for cooperation.
- Tool and policy design must account for real developer workflows.

## 11. Code Review Perspectives

The FSE 2022 findings include:

- Earlier code-review phases may lack security focus unless security is explicitly requested.
- Developers may lack security training.
- Teams may not have reliable verification mechanisms for third-party security tools.

## 12. Human-Factors Exam Themes

Be ready to explain:

1. Why easy-to-use tools receive more attention than difficult or intrusive ones.
2. Why developers miss specific classes of defects.
3. Why warnings fail.
4. How workload, training, defaults, and organizational incentives shape behavior.
5. Why security is a team and process concern.
6. Why a tool's existence does not guarantee its use.

---

# Final Exam Practice

## Threat Modeling Hypothetical Scenario

For a hypothetical system, produce:

1. **Scope**: system boundary, data, users, and third-party services.
2. **Assets**: identify what is confidential, integrity-sensitive, available, or attributable.
3. **Actors**: anonymous users, legitimate users, privileged users, insiders, and compromised dependencies.
4. **Architecture**: create a simple context or level-1 DFD.
5. **Trust boundaries**: identify browser/API, API/database, service/queue, app/identity-provider, and external crossings.
6. **STRIDE threats**: evaluate spoofing, tampering, repudiation, disclosure, denial of service, and elevation of privilege.
7. **Threat statements**: state attacker, weakness, action, and violated invariant.
8. **Controls**: specify preventive and detective controls.
9. **Verification**: write negative tests, integration tests, configuration checks, and audit assertions.
10. **Risk**: use likelihood and impact to rank scenarios.
11. **Ownership**: identify who fixes and monitors the risk.
12. **Reassessment**: define triggers for updating the model.

## Short-Answer Reminders

- **Authentication** asks “Who are you?”; **authorization** asks “May you perform this action on this resource?”
- **Shift left** moves checks earlier into development and CI/CD.
- **Immutable infrastructure** replaces rather than modifies deployed components.
- **Golden image** is a versioned, validated baseline for infrastructure.
- **STRIDE** is a threat taxonomy applied to architecture elements.
- **DREAD** and likelihood/impact are risk prioritization approaches, but ordinal scores are not probabilities.
- **CTI** is information used to make defensive decisions.
- **OSINT** is threat intelligence obtained from publicly available sources.
- **TTP** means tactics, techniques, and procedures.
- **A measure** is concrete and objective; **a metric** adds higher-level, contextual interpretation.
- **SAMM** is an organizational software-security maturity model.

## Last-Minute Memorization Set

- **Lecture 12:** server-side validation, least privilege, safe APIs, logging, exception handling, memory safety.
- **Lecture 13:** shift left, automation, reference pipeline, secrets, immutable infrastructure, manifesto.
- **Lecture 14:** asset, threat, weakness, attack surface, trust boundary, control, STRIDE, threat statement, risk, test evidence.
- **Lecture 15:** PLOT4AI 138 threats, OWASP AI/ML/LLM Top Tens, AI harm taxonomy, MLSecOps, Pyramid of Pain, CTI, MITRE ATT&CK 14 tactics.
- **Lecture 16:** measures vs. metrics, metric quality, metric types, hard-to-measure security, OWASP SAMM.
- **Lecture 17:** useful warnings, review difficulty, developer mindset, trust, training, advice, tools, organizational factors.