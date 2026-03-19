# Plan Execution and Completion Management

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
*Generated from screencapture-codewiki-google-github-com-obra-superpowers-2026-03-12-17_51_07-2.png*
