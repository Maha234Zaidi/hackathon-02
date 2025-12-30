# Implementation Plan: Todo CLI Application

**Branch**: `001-todo-cli` | **Date**: 2025-12-31 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-cli/spec.md`

## Summary

Build a console-based todo application using Python 3.13+ standard library only. The application manages tasks in-memory with CRUD operations (add, view, update, delete, toggle completion). The architecture separates domain logic, application flow, and console presentation for future extensibility. Terminal-safe ANSI colors and symbols provide visual distinction for completed/incomplete tasks.

## Technical Context

**Language/Version**: Python 3.13+ (standard library only)
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory Python dictionary (no external databases)
**Testing**: Python unittest (standard library)
**Target Platform**: Cross-platform terminal (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: All operations complete within 2 seconds
**Constraints**: Console-only interface, no external packages, ANSI color codes
**Scale/Scope**: Single user, unlimited tasks (memory-bound)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| III. Development Rules | No manual source code writing | Pass |
| IV. Architectural Principles | Separation of concerns | Pass |
| IV. Architectural Principles | Clear domain modeling | Pass |
| IV. Architectural Principles | Readability over cleverness | Pass |
| IV. Architectural Principles | In-memory storage (Phase I) | Pass |
| VI. Quality Bar | Deterministic behavior | Pass |
| VI. Quality Bar | Easy to extend future phases | Pass |
| Technical Constraints | Python 3.13+ | Pass |
| Technical Constraints | Standard library only | Pass |
| Technical Constraints | Console-based only | Pass |

**Result**: All gates pass. Proceed to implementation.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── commands.md
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models/
│   └── task.py          # Task entity and validation
├── services/
│   └── task_store.py    # In-memory task management
├── ui/
│   ├── colors.py        # ANSI color constants
│   ├── display.py       # List rendering and formatting
│   └── menu.py          # Menu interaction flow
└── cli.py               # Application entry point

tests/
├── unit/
│   ├── test_task.py
│   └── test_task_store.py
└── integration/
    └── test_cli_flow.py
```

**Structure Decision**: Single project with clear separation into models, services, and ui modules. Tests organized as unit and integration per convention.

## Agent Model

### 1. Domain Logic Agent

**Owns**: Todo entity and in-memory task state
**Responsibilities**:
- Task entity definition and validation
- In-memory task store operations (CRUD)
- Business rules for state transitions
- ID generation (UUID4)

**Files**: `src/models/task.py`, `src/services/task_store.py`

### 2. Console UI Agent

**Owns**: Menu layout, colors, symbols, visual clarity
**Responsibilities**:
- ANSI color code management
- Structured list rendering
- Menu display and formatting
- User-friendly messages

**Files**: `src/ui/colors.py`, `src/ui/display.py`, `src/ui/menu.py`

### 3. Application Flow Agent

**Owns**: User input handling and command routing
**Responsibilities**:
- Main CLI loop
- Input parsing and validation
- Command routing to domain logic
- Error handling coordination

**Files**: `src/cli.py`

### 4. Validation Sub-Agent

**Ensures**: Input correctness and error handling
**Responsibilities**:
- Task title/description validation
- Task ID existence verification
- User input sanitization
- Error message generation

**Integrated into**: `src/models/task.py`, `src/cli.py`

### 5. Review / QA Agent

**Verifies**: Alignment between spec, plan, and generated code
**Responsibilities**:
- Code review against requirements
- Test coverage verification
- Architecture consistency check

**Executed**: After implementation completion

## Skill Definitions

| Skill | Description | Used By |
|-------|-------------|---------|
| UUID Generation | Generate unique task identifiers | Domain Logic Agent |
| Input Validation | Validate title/description input | Validation Sub-Agent |
| ANSI Color Formatting | Apply terminal-safe colors | Console UI Agent |
| List Rendering | Display tasks in structured format | Console UI Agent |
| Menu Display | Render interactive menu options | Console UI Agent |
| State Toggling | Switch task completion status | Domain Logic Agent |
| Error Messaging | Generate user-friendly errors | All agents |
| ID Lookup | Find tasks by UUID | Domain Logic Agent, Validation |

## Implementation Phases

### Phase 1: Project Structure Initialization

**Purpose**: Create directory structure and empty files
**Responsible Agent**: Application Flow Agent
**Tasks**:
- Create `src/` directory with `__init__.py`
- Create `src/models/`, `src/services/`, `src/ui/` subdirectories
- Create `tests/unit/`, `tests/integration/` directories
- Create empty Python module files

### Phase 2: Core Domain Model Creation

**Purpose**: Define Task entity with validation rules
**Responsible Agent**: Domain Logic Agent
**Tasks**:
- Create `Task` dataclass with id, title, description, completed fields
- Implement `title` property validation (non-empty, max length)
- Implement `description` property validation (optional, max length)
- Add `__str__` and `__repr__` methods

### Phase 3: In-Memory Task Store

**Purpose**: Implement CRUD operations for task management
**Responsible Agent**: Domain Logic Agent
**Tasks**:
- Create `TaskStore` class with internal dictionary
- Implement `add_task(title, description) -> UUID`
- Implement `get_task(task_id) -> Task or None`
- Implement `list_tasks() -> List[Task]`
- Implement `update_task(task_id, title, description) -> bool`
- Implement `delete_task(task_id) -> bool`
- Implement `toggle_task(task_id) -> bool`

### Phase 4: Console UI Design

**Purpose**: Create terminal-safe visual components
**Responsible Agent**: Console UI Agent
**Tasks**:
- Create `colors.py` with ANSI color constants (GREEN, RED, YELLOW, BLUE, RESET)
- Create `display.py` with `render_task_list()` function
- Implement color-coded status indicators ([X] complete, [ ] incomplete)
- Add clear spacing and alignment for readability

### Phase 5: Menu-Based Interaction

**Purpose**: Implement user interaction flow
**Responsible Agent**: Console UI Agent
**Tasks**:
- Create `Menu` class with options 1-6
- Implement main menu display with colors
- Handle numeric input for navigation
- Display appropriate feedback for each action

### Phase 6: Application Integration

**Purpose**: Connect UI to domain logic
**Responsible Agent**: Application Flow Agent
**Tasks**:
- Create `main()` function in `cli.py`
- Implement command loop with menu display
- Route user input to appropriate TaskStore methods
- Handle validation errors with user-friendly messages

### Phase 7: Validation and Error Handling

**Purpose**: Ensure robust input handling
**Responsible Agent**: Validation Sub-Agent
**Tasks**:
- Validate task ID format before lookup
- Validate title is non-empty and <= 100 characters
- Validate description <= 500 characters
- Display clear error messages for invalid operations
- Handle keyboard interrupt gracefully

### Phase 8: Final Review and Testing

**Purpose**: Verify spec alignment and code quality
**Responsible Agent**: Review / QA Agent
**Tasks**:
- Verify all FRs are implemented (FR-001 through FR-011)
- Verify all UIs are implemented (UI-001 through UI-007)
- Run unit tests for models and services
- Run integration tests for CLI flow
- Ensure separation of concerns is maintained

## Complexity Tracking

> No complexity violations. The design follows all constitution principles with minimal scope suitable for Phase I.

## Research Notes

No Phase 0 research required - all technical choices are defined by the specification and constitution (Python 3.13, standard library only, in-memory storage).
