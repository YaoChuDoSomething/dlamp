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
*Generated from screencapture-codewiki-google-github-com-obra-superpowers-2026-03-12-17_51_07.png*
