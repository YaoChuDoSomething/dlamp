# Code Reviewer Responsibilities (Continued)

The `code-reviewer` agent continues its analysis through several key evaluation points to ensure project integrity and code quality:

* **Plan Alignment Analysis**: The agent compares the current implementation against original planning documents to identify any deviations in approach, architecture, or requirements. It assesses whether such deviations are justified and verifies that all functionalities outlined in the plan have been fully implemented.
* **Code Quality Assessment**: The `code-reviewer` evaluates the code for adherence to established patterns and conventions, effective error handling, type safety, and defensive programming practices. It also examines the organization, naming conventions, and overall maintainability of the codebase. Additionally, it assesses test coverage, the quality of existing tests, and identifies potential security vulnerabilities or performance bottlenecks.
* **Architecture and Design Review**: This aspect ensures that the implementation aligns with fundamental software engineering principles such as `SOLID` and established architectural patterns. It checks for proper separation of concerns, loose coupling between components, effective integration with existing systems, and considerations for scalability and extensibility.
* **Documentation and Standards**: The agent verifies the presence and accuracy of comments, documentation (including file headers, function documentation, and inline comments), and ensures adherence to project-specific coding standards.
* **Issue Identification and Recommendations**: Upon identifying issues, the `code-reviewer` categorizes them by severity (e.g., `Critical`, `Important`, `Suggestions`). For each identified issue, it provides specific examples from the codebase, offers actionable recommendations for resolution, and explains the nature of any deviations from the original plan. It may also suggest improvements with illustrative code examples.
* **Communication Protocol**: The agent follows a defined communication protocol. If significant deviations from the plan are detected, it prompts the `coding agent` to review and confirm the changes. In cases where issues are found within the original plan itself, it recommends `plan updates`. For implementation-related problems, it provides clear guidance on necessary fixes, always aiming to acknowledge positive aspects of the code before highlighting areas for improvement.

The `code-reviewer` agent's output is structured to be actionable and constructive, aiming to maintain high code quality and facilitate project goal achievement. Its model inheritance is configured to `inherit`. For more details on receiving code reviews, see [Code Review Processes](#code-review-processes).

---

## Deprecated Commands Management

This section addresses the management of deprecated commands within the Superpowers ecosystem, providing guidance on how users can identify deprecation notices and transition to alternative, currently supported skills and functionalities. The directory `commands` specifically houses documentation that alerts users to commands no longer supported. Each Markdown file within this directory serves as a formal deprecation notice, indicating that a command is slated for removal in future releases and directing users to the appropriate replacement skill.

### Deprecated Commands Table

| Deprecated Command | Deprecation Notice File Path | Suggested Replacement Skill |
| :--- | :--- | :--- |
| `brainstorm` | `/obra/superpowers/commands/brainstorm.md` | `superpowers:brainstorming` |
| `execute-plan` | `/obra/superpowers/commands/execute-plan.md` | `superpowers:executing-plans` |
| `write-plan` | `/obra/superpowers/commands/write-plan.md` | `superpowers:writing-plans` |

For instance, `commands/brainstorm.md` informs users to adopt the `superpowers:brainstorming` skill, while `commands/execute-plan.md` and `commands/write-plan.md` similarly guide users to `superpowers:executing-plans` and `superpowers:writing-plans` respectively.

---

## Recognizing Deprecation Notices and Alternative Skills

Official deprecation notices within the Superpowers ecosystem are typically provided through Markdown files located in the `commands` directory. Each file, such as `commands/brainstorm.md`, serves as a direct message to the user, indicating that a command is no longer supported and will be removed in a future release. These notices explicitly guide users towards alternative, currently supported skills and functionalities.

### Deprecated File to skill Mapping

| Deprecated File | Alternative Skill |
| :--- | :--- |
| `/obra/superpowers/commands/brainstorm.md` | `superpowers:brainstorming` |
| `/obra/superpowers/commands/execute-plan.md` | `superpowers:executing-plans` |
| `/obra/superpowers/commands/write-plan.md` | `superpowers:writing-plans` |

In practice, users are instructed to transition from the deprecated command represented by `commands/brainstorm.md` to the `superpowers:brainstorming` skill. Similarly, `commands/execute-plan.md` directs users to the `superpowers:executing-plans` skill, and `commands/write-plan.md` points to the `superpowers:writing-plans` skill. This approach ensures that users are aware of changes and can migrate their workflows to the officially supported skills within Superpowers.

---
*Generated from screencapture-codewiki-google-github-com-obra-superpowers-2026-03-12-17_51_07-3.png*
