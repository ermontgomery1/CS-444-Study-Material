# CS 444 Final Exam Mock Test

**Time:** 75 minutes  
**Total:** 140 points

## Instructions

- Answer all questions before checking the answer key.
- Write one best answer for Questions 1–24.
- Show enough reasoning for short-answer and scenario questions to receive partial credit.
- Do not use outside references while completing the test.

---

## Section A: Lecture 12 — Secure Coding (25 points)

### 1. Which practice is most appropriate for preventing a stored XSS vulnerability? (5 points)

A. Add only client-side JavaScript validation  
B. Encode untrusted output according to the HTML context and validate on the server  
C. Encrypt every database field  
D. Reject every HTTP POST request

### 2. A C/C++ program uses a pointer after the memory it references has been released. This is: (5 points)

A. A format-string vulnerability  
B. Use-after-free  
C. SQL injection  
D. Log forging

### 3. Which is the best access-control implementation? (5 points)

A. `if (user.hasRole("ADMIN") || user.hasRole("MANAGER"))`  
B. `if (user.hasRole("ADMIN") && user.hasAccess("DELETE_ACCOUNT"))`  
C. `if (request.action == "DELETE_ACCOUNT")`  
D. `if (user.isAuthenticated)`

### 4. Which API combination is unsafe without additional controls? (5 points)

A. `eval()` on untrusted Python input  
B. `yaml.load()` without `SafeLoader`  
C. `os.system()` with unsanitized shell input  
D. All of the above

### 5. Which action is a correct secure exception-handling practice? (5 points)

A. Return complete stack traces to users  
B. Hide detailed errors, log them securely, and recover to a safe state  
C. Ignore exceptions because they are not security events  
D. Store passwords in exception messages

---

## Section B: Lecture 13 — SecDevOps (25 points)

### 6. Which statement best describes the SecDevOps **shift-left** principle? (5 points)

A. Security begins only after deployment  
B. Security work is moved earlier into design, coding, and CI/CD  
C. Security teams stop reviewing production systems  
D. Developers stop performing tests

### 7. Which pipeline stage would most appropriately run secret scanning and static analysis? (5 points)

A. Developer laptop and pre-commit or commit stage  
B. Only after production deployment  
C. Only during incident response  
D. Only when a user reports an issue

### 8. Which characteristic describes immutable infrastructure? (5 points)

A. Production servers are manually modified in place  
B. Components are replaced with a known, validated version instead of being modified in place  
C. Configuration files are never versioned  
D. Every deployment begins with an unknown environment state

### 9. Which set of practices represents healthy SecDevOps secret management? (5 points)

A. Secrets are stored in cleartext on disk and shared through email  
B. Secrets are transmitted without encryption and are not audited  
C. Secrets remain encrypted in storage and transit, with recorded and granular access  
D. Operators receive access to every secret for convenience

### 10. Which is a top SecDevOps quality identified in the lecture? (5 points)

A. Repeat, automate, test, trust components, and use metrics  
B. Centralize every decision in the security team  
C. Remove all monitoring after deployment  
D. Eliminate code review

---

## Section C: Lecture 14 — Threat Modeling (25 points)

### 11. What is a trust boundary? (5 points)

A. A geographic server location  
B. A crossing where assumptions about identity, permissions, or input change  
C. A backup location  
D. A list of security tools

### 12. Which is the strongest threat statement? (5 points)

A. “An information-disclosure bug may exist.”  
B. “The application is insecure.”  
C. “An authenticated student changes a submission ID and reads another student's file because the API verifies login but not ownership.”  
D. “The database might be compromised.”

### 13. In STRIDE, a student submits `instructor=true` and gains unauthorized grade-writing capability. This is primarily: (5 points)

A. Spoofing  
B. Repudiation  
C. Elevation of privilege  
D. Denial of service

### 14. A risk score is defined as Likelihood 3 × Impact 5. Using the lecture's scale, this score is: (5 points)

A. Low  
B. Medium  
C. High  
D. Not measurable

### 15. Which threat-modeling practice provides executable evidence that a control works? (5 points)

A. Mapping threats to negative integration tests and audit assertions  
B. Listing threats without owners  
C. Scoring every threat as high  
D. Performing a one-time architecture diagram review only

---

## Section D: Lectures 15–16 — AI, CTI, and Metrics (25 points)

### 16. PLOT4AI in the lecture is a library containing: (5 points)

A. 138 AI/ML-related threats  
B. 14 ATT&CK tactics  
C. 10 SAMM practices  
D. 25 software weaknesses

### 17. In the Pyramid of Pain, which indicator is usually harder for an attacker to replace than an IP address? (5 points)

A. A hash  
B. Tactics, techniques, and procedures  
C. A port number  
D. A single response header

### 18. In MITRE ATT&CK, a tactic represents: (5 points)

A. A specific product  
B. What an adversary is trying to achieve  
C. A security metric  
D. A software vulnerability category

### 19. What is the main difference between a measure and a metric? (5 points)

A. A measure is abstract and a metric is always a count  
B. A measure is objective and concrete, while a metric relates or interprets measures in context  
C. They always mean the same thing  
D. A metric does not support decision-making

### 20. Which is a quality criterion for a useful security metric? (5 points)

A. Meaningful and reproducible  
B. Only useful to one organization  
C. Impossible to repeat  
D. Subjective without supporting data

---

## Section E: Lecture 17 — Human Factors (20 points)

### 21. According to the lecture's code-review findings, which defect type is generally **harder** to detect? (5 points)

A. Unsafe method use  
B. Incorrect buffer-size calculation  
C. Authentication logic  
D. Obvious resource-release issue

### 22. A warning is difficult to use because developers do not understand its terminology or organization. This is primarily a failure of: (5 points)

A. Phrasing and presentation  
B. Compiler optimization  
C. Server-side validation  
D. Immutable infrastructure

### 23. A team assumes that adding a security tool guarantees developers will use it. This assumption ignores: (5 points)

A. Workload, usability, defaults, incentives, and workflow fit  
B. Only the color of the application  
C. Threat statements  
D. ASLR

### 24. Why are human factors important in supply-chain security? (5 points)

A. Only developers can write code  
B. Tool usefulness, pipeline complexity, dependencies, and developer trust affect whether controls succeed  
C. Supply chains contain no technical decisions  
D. People cannot create or bypass security controls

---

## Section F: Scenario Application (20 points)

A medical appointment system allows patients to view and cancel their own appointments. A doctor is assigned to a clinic and may view and update the clinical details for patients assigned to that doctor at that clinic. An identity provider issues session tokens. Appointments are stored in a database, and an asynchronous notification service sends appointment reminders.

### 25. Threat-modeling scenario (20 points)

Using the scenario, provide:

1. **Three assets** (3 points)
2. **Three adversary types or footholds** (3 points)
3. **One Level-0 or Level-1 data-flow description** (3 points)
4. **Two trust boundaries** (2 points)
5. **A concrete threat statement** (3 points)
6. **Two preventive or detective controls** (4 points)
7. **One executable test** (2 points)

Write your answer in the form below:

```text
Assets:
Adversaries:
Data flow:
Trust boundaries:
Threat statement:
Controls:
Executable test:
```

---

# Response Sheet

## Section A

1. ____  2. ____  3. ____  4. ____  5. ____

## Section B

6. ____  7. ____  8. ____  9. ____  10. ____

## Section C

11. ____  12. ____  13. ____  14. ____  15. ____

## Section D

16. ____  17. ____  18. ____  19. ____  20. ____

## Section E

21. ____  22. ____  23. ____  24. ____

## Section F

Use the scenario answer template above.
