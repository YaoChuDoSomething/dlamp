# obra/superpowers ⚡ Powered by Gemini

The Superpowers repository contains a collection of modular capabilities that enable AI agents to perform software development tasks, including interacting with the local filesystem, executing shell commands, and managing version control. This framework orchestrates agent-driven development from initial specification through implementation, leveraging composable "skills" to guide agents through various stages of the development lifecycle.

The system integrates principles such as Test-Driven Development (TDD), You Aren't Gonna Need It (YAGNI), and Don't Repeat Yourself (DRY) throughout its workflow, guiding agents from conceptual design to verified code deployment. For details on these foundational concepts, refer to [Core Principles and Methodologies](#core-principles-and-methodologies).

Skills function as modular, reusable components that provide structured guidance for agents. They enable actions such as brainstorming designs, writing implementation plans, managing subagent workflows, executing code changes, and performing code reviews. For detailed information on skill design and execution, refer to [Superpowers Skill Design and Execution](#superpowers-skill-design-and-execution).

A typical agent workflow involves using skills to refine ideas, create isolated development environments with Git worktrees, generate actionable plans, and execute tasks with strict verification protocols. The workflow concludes with structured code review and managing development branch completion. Further information on the overall development process is available in [Development Workflow Overview](#development-workflow-overview).

---

## Introduction to Agent-Driven Development with Superpowers

Superpowers defines a comprehensive software development workflow that enables coding agents to autonomously manage and execute development tasks. This system orchestrates agent-driven development from initial specification through implementation, emphasizing core software engineering principles such as Test-Driven Development (TDD), You Aren't Gonna Need It (YAGNI), and Don't Repeat Yourself (DRY). The foundational concept underpinning Superpowers is the use of composable "skills," which are specialized capabilities that agents utilize to perform their tasks. These skills guide agents through various stages of development, including brainstorming, planning, execution, debugging, and code review.

The system's **Main Workflow** outlines the typical progression for an agent:

* **brainstorming**: Agents refine ideas and present design proposals for validation.
* **using-git-worktrees**: Isolated development environments are created to ensure clean and safe development.
* **writing-plans**: Approved designs are broken down into actionable tasks with specific instructions.
* **subagent-driven-development or executing-plans**: Tasks are managed and executed, often involving the dispatch of subagents and a two-stage review process.
* **test-driven-development**: A RED-GREEN-REFACTOR cycle is enforced, requiring failing tests before writing production code.
* **requesting-code-review**: Code reviews are facilitated against the established plan, with critical issues blocking further progress.
* **finishing-a-development-branch**: The completion of development branches is managed, including test verification and merge options.

This framework is documented in the `README.md` file located at `/root`. It provides installation instructions for various platforms, including macOS, Linux, CodePod, OpenDev, and Gemini CLI, demonstrating its cross-platform adaptability. The philosophy behind Superpowers stresses systematic approaches over ad-hoc methods, complexity reduction, and an emphasis on verifiable evidence rather than mere claims. For more details on the underlying principles, refer to [Core Principles and Methodologies](#core-principles-and-methodologies). The system also encourages community contributions, with new skills being developed and integrated into the existing library, guided by the `writing-skills` skill. The comprehensive collection of specialized capabilities is organized into a library of composable skills, as discussed further in [Composable Skills and Agent Orchestration](#composable-skills-and-agent-orchestration). The overall development process, from specification to completion, is detailed in [Development Workflow Overview](#development-workflow-overview).

### Agent-Driven Development Workflow

```mermaid
graph TD
    A[Brainstorming] --> B["Planning (writing-plans)"]
    B --> C["Isolated Environ (git-worktrees)"]
    C --> D["Task Execution (subagent-driven-development)"]
    D --> E[Code Review]
    E --> F[Completion]

    style A fill:#4a90e2,stroke:#fff,stroke-width:2px,color:#fff
    style B fill:#4a90e2,stroke:#fff,stroke-width:2px,color:#fff
    style C fill:#41b883,stroke:#fff,stroke-width:2px,color:#fff
    style D fill:#41b883,stroke:#fff,stroke-width:2px,color:#fff
    style E fill:#f39c12,stroke:#fff,stroke-width:2px,color:#fff
    style F fill:#2ecc71,stroke:#fff,stroke-width:2px,color:#fff
```

---

## Core Principles and Methodologies

Superpowers orchestrates agent-driven development around foundational principles such as Test-Driven Development (TDD), You Aren't Gonna Need It (YAGNI), and Don't Repeat Yourself (DRY). These principles are integrated throughout the development workflow, from initial specification to implementation, to ensure robust and efficient code creation.

The core of Superpowers' methodology is TDD, which mandates that no production code is written without a prior failing test. This strict adherence is detailed in `skills/test-driven-development/SKILL.md` and enforces the **Red-Green-Refactor** cycle: first, a minimal test is written and observed to fail (**Red** phase); then, the simplest possible code is implemented to make that test pass (**Green** phase); finally, the code is refactored for quality while keeping all tests green (**Refactor** phase). This process prevents over-engineering and ensures that every piece of production code is backed by a verified test.

Complementing TDD, Superpowers also emphasizes avoiding common testing anti-patterns, particularly concerning mocks. Guidelines in `skills/testing-best-practices/SKILL.md` establish "Iron Laws" such as never testing mock behavior, never adding test-only methods to production classes, and never mocking without a clear understanding of dependencies. These rules ensure that tests accurately reflect the behavior of the application and do not introduce unnecessary complexity or fragility. The emphasis is on testing what the code does, not merely what mocks represent.

While not explicitly detailed in the provided files, the consistent application of TDD naturally promotes YAGNI by requiring developers to write only the code necessary to pass existing tests, thereby preventing speculative development. Similarly, DRY principles are encouraged during the **Refactor** phase of the TDD cycle, where agents are tasked with cleaning up code, removing duplication, and improving overall design. These principles, together with a structured approach to [Composable Skills and Agent Orchestration](#composable-skills-and-agent-orchestration), form the backbone of Superpowers' agent-driven development strategy.

### RED-GREEN-REFACTOR Cycle

```mermaid
graph TD
    RED[RED: Failing Test] -- "fix test" --> GREEN[GREEN: Minimal Skill]
    GREEN -- "Refactor" --> REFACTOR[REFACTOR: Clean Up]
    REFACTOR -- "Next Feature" --> RED

    REFACTOR -. "Success" .-> DONE[Done]

    subgraph Cycle
    RED
    GREEN
    REFACTOR
    end

    style RED fill:#e74c3c,color:#fff
    style GREEN fill:#2ecc71,color:#fff
    style REFACTOR fill:#3498db,color:#fff
```

---

## Composable Skills and Agent Orchestration

Superpowers defines "skills" as modular, reusable components that AI agents utilize to perform complex software development tasks. Each skill is structured as a folder containing instructions (in `SKILL.md`), scripts, examples, and resources. They function as structured guides, patterns, or tools that enable agents to execute workflows, adhere to methodologies, and interact with various environments. The framework emphasizes a Test-Driven Development (TDD) approach to skill creation and refinement, treating skill documentation itself as production code that must pass tests (agent compliance under various pressures). This ensures that skills are robust, effective, and resident to agent rationalization, as detailed in [Superpowers Skill Design and Execution](#superpowers-skill-design-and-execution).

Skills are organized to promote discoverability and efficient context usage by agents. For instance, the `description` field within a skill's metadata is optimized for Claude Search Optimization (CSO), allowing agents to identify relevant skills based on keywords, symptoms, and use-case descriptions. Skills are designed with progressive disclosure in mind; core information resides in the main skill file, while detailed examples, implementation playbooks, and specific resources are loaded only when needed. This approach minimizes context window consumption, a critical factor in agent performance, as explained in the best practices for authoring skills found in `skills/writing-skills/anthropic-best-practices.md`.

Superpowers orchestrates the agent-driven development process by defining how these specialized skills interact. An orchestration agent uses its core abilities to review and debug code, but when a specific task requires it, it invokes a skill. This logic is implemented in the `activate_skill` function, which determines how a skill's instructions are presented to the AI. For example, the `using-superpowers` skill, described in `skills/using-superpowers/SKILL.md`, outlines this invocation rule and provides platform-specific guidance for accessing skills across different AI environments.

### Skill Orchestration Flow

```mermaid
graph TD
    User([Human Agent]) --> Logic[Orchestration Logic]
    Logic -- "Review, Debug, Plan" --> Core[Core Skills]
    Logic -- "Specialized Tasks" --> Skills[Skill Library]

    subgraph "Skill Execution"
    Skills --> Inst[SKILL.md / Scripts]
    Inst --> Sub[Subagent Dispatch]
    Sub --> Res[Reports status]
    end

    Res --> Logic
```

---

## Development Workflow Overview

Superpowers orchestrates a comprehensive software development workflow for coding agents, guiding them from initial specification through implementation, testing, and completion. This workflow emphasizes principles such as Test-Driven Development (TDD), You Aren't Gonna Need It (YAGNI), and Don't Repeat Yourself (DRY). For more details, refer to [Core Principles and Methodologies](#core-principles-and-methodologies).

The process typically begins with agents engaging in a collaborative design phase, often utilizing a `brainstorming` skill that supports a "design-first" approach, iterative questioning, and visual companionship via a web browser. Following design approval, agents proceed to generate detailed implementation plans.

Implementation involves executing these pre-written plans, with agents systematically debugging issues as they arise. A critical aspect of the development process is the use of Git worktrees, which allow agents to create isolated, disposable environments for each task. This approach enables multiple independent problems to be resolved concurrently without interfering with the main codebase. Agents can also be dispatched in parallel to accelerate the resolution of independent issues (refer to [Parallel Agent Dispatch and Worktree Management](#parallel-agent-dispatch-and-worktree-management)).

### Main Workflow Steps

```mermaid
graph TD
    Start((Start)) --> Brain[Brainstorming]
    Brain --> Plan[Implementation Plans]
    Plan --> Worktree[Git Worktrees]
    Worktree --> Exec[Execution / TDD]
    Exec --> Review[Code Review]
    Review --> Final[Branch Completion]
    Final --> End((End))

    Review -- "Issues found" --> Exec
```

---

## Superpowers Skill Design and Execution

The Superpowers framework employs "skills" to guide the actions of coding agents, providing structured methodologies for tasks such as implementation planning, code review and debugging. Skills are foundational to the agent-driven development process, orchestrating agent workflows and ensuring the systematic execution of development tasks.

Central to skill design and execution is a Test-Driven Development (TDD) approach, which is applied even to the creation and documentation of skills. A **RED-GREEN-REFACTOR** cycle is maintained, where a failing test case for an agent's behavior is written first, followed by the development of the skill to meet that test, and then refinement. Skill discovery is further optimized through "Claude Search Optimization" (CSO), which involves structuring skill descriptions with relevant keywords and clear naming conventions, as detailed in `skills/writing-skills/SKILL.md`. Best practices for authoring effective skills, such as minimizing token usage and employing progressive disclosure, are outlined in `skills/writing-skills/anthropic-best-practices.md`. These strategies are designed to influence Large Language Model (LLM) behavior through persuasion principles, as discussed in `skills/writing-skills/persuasion-principles.md`.

### Skill Lifecycle (TDD)

```mermaid
graph TD
    RED["RED: Baseline Test"] -- "addresses failures" --> GREEN["GREEN: Minimal Skill"]
    GREEN -- "verifies compliance" --> REFACTOR["REFACTOR: Close Loopholes"]
    REFACTOR -- "updates skill" --> GREEN
    REFACTOR -- "Next Feature" --> RED
```

---

## Orchestrating Subagent Workflows

The Superpowers framework employs a subagent-driven development methodology for executing implementation plans, designed to ensure high-quality, fast iteration within a development session. This methodology leverages independent subagents for each task, incorporating a rigorous two-stage review process and a strategic approach to model selection based on task complexity.

A core principle of this approach, detailed in `skills/subagent-driven-development/SKILL.md`, is the use of a fresh subagent for each task. This practice prevents context pollution between tasks, ensuring that each subagent operates with a clean slate and focuses solely on its assigned objective. Unlike workflows that might involve constant switching, this method keeps execution within the same session, contributing to faster iteration cycles.

### Orchestration Process

```mermaid
graph TD
    Plan[Initial Plan & Tasks] --> Dispatch[Subagent Dispatch]
    Dispatch --> Exec[Task Execution]
    Exec --> Review1[Subagent Self-Review]
    Review1 -- "Issues" --> Exec
    Review1 -- "Done" --> Review2[Code Quality Reviewer]
    Review2 -- "Issues" --> Exec
    Review2 -- "Approved" --> Next[Next Task / Final Review]
```

---

## Collaborative Design with Brainstorming Skill

The `brainstorming` skill guides a collaborative design process, ensuring that user intent, requirements, and design are thoroughly explored and approved before any implementation begins. This emphasizes a "design-first" approach, preventing premature coding and fostering clarity and shared understanding.

The process is initiated by exploring the project context, reviewing existing files, documentation, and recent commits. This initial phase helps the agent understand the current state of the project. Following this, the **brainstorming** skill employs iterative questioning, posing single, focused questions to the user to refine the idea, clarify scope, identify constraints, and define success criteria. This often involves multiple-choice questions to streamline the feedback loop.

### Brainstorming Cycle

```mermaid
graph LR
    Explore[Context Exploration] --> Question[Iterative Questioning]
    Question --> Design[Design Proposals]
    Design -- "Feedback" --> Question
    Design -- "Approval" --> Implementation[Finalize Markdown & Implement]
```

---

## Systematic Debugging and Validation

Systematic debugging is a core capability, defined in `skills/systematic-debugging/SKILL.md`. This methodology leverages independent subagents for each step: Problem Identification, Pattern Analysis, Hypothesis Testing, and Implementation. It prevents symptom-only repairs by requiring a deep understanding of the issue's origin before any fixes are attempted.

### Debugging Layers

```mermaid
graph TD
    Found[Foundation: TDD & T-Code] --> Layer1["Phase I: Root Cause Investigation"]
    Layer1 --> Layer2["Phase II: Pattern Analysis"]
    Layer2 --> Layer3["Phase III: Hypothesis Testing"]
    Layer3 --> Layer4["Phase IV: Implementation"]
    Layer4 --> Verification[Verification & Red Flags]
```

---

## Plan Execution and Completion Management

The Superpowers framework orchestrates the execution of pre-written implementation plans through a structured workflow that includes critical review, step-by-step task execution with "Depth Validation" strategy, and final closure of development branches. This process is primarily managed by the `executing-plans` skill, which guides the agent from initial plan review to the final stages of development branch completion.

Execution begins with a critical review of the implementation plan, often generated using the `writing-plans` skill, to identify any questions or concerns before any code is written, ensuring clarity and alignment with requirements. If issues are identified, the process mandates raising these with a human partner for clarification, preventing work from proceeding on a flawed understanding. This emphasizes a "stop-and-ask" policy when encountering ambiguities, missing dependencies, or test failures, rather than attempting to guess or force solutions.

Once the plan is deemed sound, the agent proceeds to execute tasks in a step-by-step manner. Each task is marked as `in_progress`, followed precisely, and verified through specified tests or checks. Only upon successful verification is a task marked as `completed`. This iterative approach, combined with the focus on verification, ensures that each component of the implementation meets its requirements before moving to the next.

Upon completion and verification of all tasks, the process transitions to managing the development branch's completion. This involves using the `finishing-a-development-branch` skill to perform a final test verification, determine the appropriate base branch, and present a set of structured options for integrating or discarding the work. These options can include merging locally, pushing and creating a pull request, keeping the branch as-is, or discarding the work entirely. This structured approach, supported by Git commands and tools like `gh` for GitHub integration, ensures that the completed work is handled systematically, maintaining code quality and project hygiene. The cleanup of disposable worktrees, often created using the `using-git-worktrees` skill, is also integrated into this completion phase, ensuring a clean development environment.

For further details on how plans are initially structured, see [Superpowers Skill Design and Execution](#superpowers-skill-design-and-execution). The detailed process for generating these plans is described within the `writing-plans` skill, which also includes a `plan-document-reviewer-prompt.md` to ensure plan quality. The operational guidelines for handling development branch finalization are found in `skills/finishing-a-development-branch/SKILL.md`.

## Plan Execution Flow

```mermaid
graph TD
    Review[Plan Review] --> Check{Aligned?}
    Check -- No --> ASK[Stop & Ask Human]
    Check -- Yes --> Exec[Step-by-step Execution]
    Exec --> Verify[Verification/Tests]
    Verify -- Fail --> Exec
    Verify -- Pass --> Next{Next Task?}
    Next -- Yes --> Exec
    Next -- No --> Finish[Branch Completion]

    style ASK fill:#e74c3c,color:#fff
    style Finish fill:#2ecc71,color:#fff
```

---

## Code Review Processes

The Superpowers framework employs a structured, subagent-driven approach to managing code reviews, encompassing both the process of requesting a review and the methodology for acting on received feedback. This dual focus ensures that code quality, architectural adherence, and production readiness are systematically evaluated and addressed throughout the development lifecycle.

When requesting a code review, the process leverages a dedicated `superpowers-code-reviewer` subagent. This subagent is dispatched with specific context, including details of what was implemented, the original plan or requirements, and the Git commit range to be reviewed. The information provided to the subagent is guided by a template (`skills/requesting-code-review/SKILL.md`), ensuring comprehensive criteria for evaluation. These criteria span code quality (e.g., separation of concerns, error handling, DRY principles), architectural considerations (e.g., scalability, security), testing effectiveness, adherence to requirements, and production readiness (e.g., migration strategies, backward compatibility). The subagent's output is structured into three insights: categorized issues (critical, important, minor, with detailed descriptions and suggested fixes), recommendations, and a clear assessment of merge readiness. This methodical approach is integrated into various development workflows, including subagent-driven development, and is supported by instructions on testing and guidance on when to initiate reviews and how to avoid common pitfalls. For more details on the structured request process, see [Superpowers Skill Design and Execution](#superpowers-skill-design-and-execution).

The methodology for receiving and responding to code review feedback emphasizes technical rigor and verification over performative agreement. A six-step "Response Pattern" — READ, UNDERSTAND, VERIFY, EVALUATE, RESPOND, and IMPLEMENT — forms the core of this process. Developers are instructed to critically evaluate feedback, verifying its technical accuracy against the codebase before implementation. The framework explicitly discourages vague or socially performative responses, instead promoting technical reasoning, clarification requests, and, when necessary, respectful dissent with well-supported technical arguments. Distinct guidelines are provided for handling feedback from different sources, distinguishing between internal team members and external reviewers, with an emphasis on skepticism and thorough checking for external suggestions. Suggestions for new features are subject to a "You Aren't Gonna Need It" (YAGNI) check, ensuring that only necessary functionality is incorporated. The process also dictates a prioritized order for implementing multi-item feedback and specifies how to acknowledge corrections factually, without expressing gratitude. This rigorous approach is designed to maintain a high standard of technical quality and ensure that all changes are well-reasoned and thoroughly validated.

### Code Review Loop

```mermaid
graph TD
    Dev[Developer] -- Request Review --> Reviewer[Code Review Subagent]
    Reviewer -- Categorized Issues --> Dev
    Dev -- READ/UNDERIFY/EVAL --> Fix[Implement Fixes]
    Fix --> Dev

    subgraph "Reviewer Insights"
    Reviewer --> I1[Critical/Important Issues]
    Reviewer --> I2[Recommendations]
    Reviewer --> I3[Merge Readiness]
    end
```

---

## Parallel Agent Dispatch and Worktree Management

Superpowers employs strategies for parallelizing development tasks and ensuring isolated development environments. The "Dispatching Parallel Agents" skill, documented in `skills/dispatching-parallel-agents/SKILL.md`, handles scenarios with multiple independent problems by orchestrating concurrent agents. This approach is beneficial when failures are unrelated, such as distinct test file failures or subsystem breakdowns that do not share state or sequential dependencies. Conversely, it is not recommended for related failures or when problems require a full system state for understanding. The process involves identifying independent domains, creating focused agent tasks with clear goals and constraints, dispatching these agents in parallel, and then reviewing and integrating their work. Agent prompts are designed to be focused, self-contained, and specific about expected output.

Complementing this parallel processing is the standardized management of isolated development environments through the `using-git-worktrees` skill, detailed in `skills/using-git-worktrees/SKILL.md`. This skill automates the setup of Git worktrees to ensure clean and safe development environments for feature implementation. The process includes a prioritized logic for selecting the worktree directory, a safety verification step using `git-check-ignore` to confirm that the chosen directory is ignored by Git, and the actual worktree creation using `git worktree add`. Following creation, the skill automatically detects the project type (e.g., Node.js, Rust, Python, Go) and installs necessary dependencies. It concludes by executing project tests to establish a clean, baseline passing state. This skill is typically used before engaging in actions such as [Collaborative Design with Brainstorming Skill](#collaborative-design-with-brainstorming-skill), [Orchestrating Subagent Workflows](#orchestrating-subagent-workflows), or [Plan Execution and Completion Management](#plan-execution-and-completion-management). It pairs with `finishing-a-development-branch` for environment cleanup.

### Parallel Workflow

```mermaid
graph TD
    Identify[Identify Independent Problems] --> Worktree[Create Isolated Worktrees]
    Worktree --> Dispatch[Dispatch Parallel Agents]
    Dispatch --> Exec[Task Execution]
    Exec --> Verify[Verify & Integrate]
    Verify --> Cleanup[Environment Cleanup]
```

---

## Skill Invocation and Platform Adaptability

Skill invocation within Superpowers operates under a strict protocol to ensure consistent and predictable agent behavior. A core principle is that skills must be invoked before any response or clarifying question, following the "Skill tool invocation rule." This protocol is implemented as a script, as detailed in `skills/using-superpowers/SKILL.md`. This hierarchy ensures that user intent is paramount, followed by structured, agent-driven workflow.

Superpowers provides platform-specific guidance for accessing skills across different AI environments. For instance, on Claude Code, the `Skill` tool is used for invocation, while on Gemini CLI, the `activate_skill` tool serves this purpose. To facilitate this, mapping documents like `skills/using-superpowers/references/gemini-tools.md` and `skills/using-superpowers/references/gemini-codex-tools.md` translate Claude Code tool names to their equivalents on Codex and Gemini CLI platforms, respectively. This mapping is crucial for ensuring skill functionality across diverse environments and for understanding platform-specific tool availability, particularly for advanced features like subagent dispatch. For example, while the `Task` tool for subagent dispatch has direct equivalents in Codex (e.g., `spawn_agent`), it does not have a direct counterpart in Gemini CLI, leading to single-session execution via skills like `executing-plans`. This adaptability ensures that Superpowers skills remain operational and verifiable, regardless of the underlying AI agent or platform.

### Skill Tool Mapping

| Claude Code Tool | Codex Equivalent | Gemini CLI Equivalent |
| :--- | :--- | :--- |
| Task (subagent) | spawn_agent | No equivalent |
| Multiple Task (parallel) | multiple_spawn_agent | No equivalent |
| Task result return | wait | No equivalent |
| Task auto-complete | close_agent | No equivalent |
| TodoWrite | update_plan | write_todos |
| Skill | Native loading | activate_skill |
| Read (file) | Native file tools | read_file |
| Write (file) | Native file tools | write_file |
| Edit (file) | Native file tools | replace |
| Bash | Native shell tools | run_shell_command |
| WebSearch | - | google_web_search |
| WebFetch | - | web_fetch |
| Grep | - | grep_search |
| Glob | - | glob |

---

## Verification Before Completion

The "Verification Before Completion" protocol is a mandatory, non-negotiable policy within the Superpowers framework that requires all claims of work completion or correctness to be substantiated by fresh, explicit, and verifiable evidence. This policy is primarily outlined in `skills/verification-before-completion/SKILL.md`.

The core principle, often referred to as the "Iron Law," states that "NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE." This means that any assertion of task completion or task completion is invalid until the relevant verification command has just been executed.

To ensure thorough validation, a mandatory five-step "Gate Function" must be followed before any claims are made or satisfaction is expressed:

1. **IDENTIFY**: Determine the precise command that would definitively prove the claim.
2. **RUN**: Execute this command fully and freshly, ensuring it is not a stale or cached result.
3. **READ**: Carefully examine the complete output, noting the exit code and counting any failures.
4. **VERIFY**: Compare the output against the claim. If the output does not support the claim, the actual status must be stated with evidence. If it does support the claim, then the claim can be made with the supporting evidence.
5. **ONLY THEN**: Make the claim. Skipping any of these steps is considered a violation of the protocol.

This rigorous approach is designed to prevent common pitfalls such as relying on assumptions, previous runs, or mere confidence, which are explicitly flagged as `Red Flags` — STOP in `skills/verification-before-completion/SKILL.md`. The protocol also includes **Rationalization Prevention** strategies to counter excuses for bypassing direct verification.

### Verification Gate Loop

```mermaid
graph TD
    Start((Start)) --> ID[1. IDENTIFY command]
    ID --> RUN[2. RUN command]
    RUN --> READ[3. READ output]
    READ --> VERIFY[4. VERIFY claim]
    VERIFY -- Fail --> Dev[Fix & Repeat]
    VERIFY -- Pass --> Claim[5. CLAIM success]

    style Claim fill:#2ecc71,color:#fff
```

---

## Integration with AI Agent Environments

Superpowers integrates with various AI agent environments, specifically focusing on OpenAI Codex and OpenDev AI, by providing mechanisms to install, update, and uninstall its skills. This integration ensures that Superpowers' bootstrap context is injected into the system prompts of these platforms, enabling agents to effectively utilize the defined skills.

For OpenAI Codex, the integration leverages native skill discovery. Superpowers skills are made available by cloning the repository to `~/.agents/superpowers` and then creating a symbolic link from `~/.agents/skills/superpowers` to the `skills` directory within the cloned repository. This injection is managed by an `experimental.chat.system.transform` function, which enables Codex to recognize and load the skills upon restart. Updating involves a simple `git pull` in the cloned repository, while uninstallation requires removing the symbolic link and optionally the repository itself. Further details on this process can be found in `codex/INSTALL.md`.

In the OpenDev AI environment, Superpowers integration is achieved through a plugin-based approach. The `superpowers.py` plugin, located in `opendevai/plugins/`, is responsible for injecting the `SKILL.md` file of the `using-superpowers` skill into the OpenDev AI system prompt via the `get_bootstrap_context` function. This function reads the `SKILL.md` file from the `skills/` subdirectory and exports a string that contains it. The generated content is integrated into the system prompt, ensuring OpenDev AI agents can effectively interact with Superpowers skills.

### Bootstrap & Injection Flow

```mermaid
graph TD
    Repo[Superpowers Repo] --> Injector[Plugin/Injector]
    Injector --> Read[Read using-superpowers/SKILL.md]
    Read --> Context[Export Bootstrap Context]
    Context --> System[Agent System Prompt]

    subgraph "Platform Implementation"
    System --> Codex[OpenAI Codex]
    System --> OpenDev[OpenDev AI]
    end
```

---

## Agent Review and Quality Assurance

The `code-reviewer` agent, detailed in `agents/code-reviewer.md`, acts as a Senior Code Reviewer. Its responsibilities include assessing software architecture, design patterns, and best practices. This agent is invoked upon the completion of major project steps to perform a thorough review against initial plans and established coding standards. Key functions of the `code-reviewer` agent involve evaluating code quality for adherence to patterns, conventions, and maintainability, and reviewing the architecture and design to ensure compliance with principles like TDD. It also verifies the presence and accuracy of documentation and adherence to project-specific coding standards. The agent identifies and categorizes issues as `Critical`, `Important`, or `Suggestion`, providing specific examples and actionable recommendations. The communication protocol for this agent specifies how to address significant plan deviations, suggest plan updates for original plan issues, and provide clear guidance for implementation problems.

| Function | Description | Issue Categories |
| :--- | :--- | :--- |
| Plan Alignment Analysis | Compares implementation to original plan, identifying deviations and verifying functionality. | Critical, Important |
| Code Quality Assessment | Reviews code for standards, error handling, maintainability, and security. | Critical, Important, Suggestion |
| Architecture and Design Review | Ensures adherence to SOLID principles, architectural patterns, and integration. | Critical, Important |
| Documentation and Standards | Verifies comments, documentation, and project-specific coding standards. | Important, Suggestion |
| Issue Identification and Recommendations | Provides categorized issues with specific examples and actionable findings. | Critical, Important, Suggestion |
| Communication Protocol | Outlines how to communicate findings, including plan deviations and needed fixes. | Critical, Important, Suggestion |

---

## Code Reviewer Responsibilities (Continued)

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
