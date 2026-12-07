# CS 444 Final Exam Mock Test — Answer Key

## Scoring Summary

- Questions 1–24: 120 points (5 points each)
- Section F scenario: 20 points
- **Grand total: 140 points**

---

## Section A — Lecture 12

1. **B** — Context-aware output encoding plus server-side validation prevents stored XSS. Client validation alone is bypassable.
2. **B** — Use-after-free means memory is accessed after release.
3. **B** — It combines a role with the specific permission needed for the action.
4. **D** — All three practices can execute code or commands when untrusted input is involved.
5. **B** — Hide detailed errors from users, log securely, and recover to a safe state.

## Section B — Lecture 13

6. **B** — Shift-left moves security earlier into design, coding, and CI/CD.
7. **A** — IDE, pre-commit, commit, and build stages provide the earliest secret/static-analysis feedback.
8. **B** — Immutable infrastructure replaces components with known, validated versions.
9. **C** — Good secret management encrypts storage and transit and applies recorded, granular access.
10. **A** — The lecture's MITRE-related qualities emphasize repeat, automate, test, trusted components, and metrics.

## Section C — Lecture 14

11. **B** — A trust boundary is where assumptions about identity, permission, or input change.
12. **C** — It states the actor, entry point/weakness, action, and violated ownership property.
13. **C** — The attacker gains unauthorized write/role capability: elevation of privilege.
14. **C** — `3 × 5 = 15`, which is high under the lecture's 1–7 low, 8–14 medium, 15–25 high scale. 
15. **A** — Threat IDs should map to repeatable tests and evidence.

---

## Section D — Lectures 15–16

16. **A** — PLOT4AI contains 138 threats related to AI/ML.
17. **B** — Tactics, techniques, and procedures are harder to replace than infrastructure indicators such as hashes or IP addresses.
18. **B** — ATT&CK tactics describe adversary goals; techniques describe methods.
19. **B** — A measure is concrete/objective; a metric relates or interprets measures with context.
20. **A** — Useful metrics are meaningful and reproducible, among other qualities.

## Section E — Lecture 17

21. **C** — Authentication/input/authorization/resource-utilization logic is harder to detect than obvious unsafe calls or missing cleanup.
22. **A** — Phrasing, organization, presentation, and structure affect warning usability.
23. **A** — Tool adoption depends on real workflow, workload, usability, defaults, incentives, and training.
24. **B** — Tool usefulness, pipeline complexity, dependency trust, and developer behavior affect supply-chain security outcomes.

## Section F — Scenario Application

Accept closely equivalent answers that match the evidence and use the threat-modeling process.

### Sample strong answer

**Assets:**
- Appointment records and clinical details
- Patient identity/session tokens
- Reminder messages and notification data

**Adversaries:**
- Malicious or curious patient with a valid account
- Compromised doctor account or over-privileged insider
- Compromised identity provider, notification service, database configuration, or application dependency

**Data flow:**
- Patient or doctor browser → authenticated application/API → authorization and appointment database
- Appointment database → asynchronous notification service → reminder channel

**Trust boundaries:**
- Browser/API boundary
- API/database or API/identity-provider boundary
- Application/asynchronous notification service boundary

**Threat statement:**
- A malicious patient changes the appointment ID and reads or cancels another patient's appointment because the API verifies identity but not object and clinic ownership.

**Controls:**
- Enforce server-side, resource-specific authorization for patient ownership and doctor/clinic assignment.
- Use short-lived, audience-validated identity-provider tokens and private, role-scoped database credentials.
- Protect or minimize notification content and verify delivery through authenticated channels.
- Add audit logging for viewing and changes.

**Executable test:**
- Log in as Patient A and request Patient B's appointment: return deny and create no audit leak.
- Log in as an authorized doctor for that clinic and request an assigned patient's record: allow.
- Log in as a doctor for another clinic: deny.

### Scenario rubric

| Element | Points | Full-credit evidence |
|---|---:|---|
| Three assets | 3 | Three distinct security-relevant assets |
| Three adversaries/footholds | 3 | Three distinct actors or compromise states |
| Data-flow description | 3 | Identifies components and sensitive data movement |
| Two trust boundaries | 2 | Two distinct crossings with assumptions |
| Threat statement | 3 | Attacker + weakness/action + violated property |
| Two controls | 4 | Two specific preventive/detective controls |
| One executable test | 2 | Concrete setup, request/action, and expected result |

---

# Flash Notes: Corrective Items to Review

- Authentication is not authorization.
- STRIDE is applied to architecture elements and trust boundaries.
- Risk scores rank scenarios; they do not become probabilities.
- A good threat statement is concrete and testable.
- Security shifts left, but monitoring and incident response continue after deployment.
- A metric combines/contextualizes measures; it is not merely another raw count.
- Human factors include usability, workload, training, organizational incentives, and team process.
