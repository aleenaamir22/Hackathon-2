<!--
Sync Impact Report:
Version: 0.0.0 → 1.0.0
Rationale: Initial constitution creation for In-Memory Python Console Todo Application

Modified Principles: N/A (initial creation)
Added Sections:
  - Core Principles (6 principles: Clean Architecture, Test-First, Simplicity, Console Interface, Python Best Practices, Spec-Driven Development)
  - Development Constraints
  - Quality Standards
  - Governance

Removed Sections: N/A

Templates Status:
  ✅ .specify/templates/plan-template.md - Reviewed, no changes needed (Constitution Check section flexible)
  ✅ .specify/templates/spec-template.md - Reviewed, no changes needed (user stories align with clean architecture)
  ✅ .specify/templates/tasks-template.md - Reviewed, no changes needed (task structure supports TDD and phased approach)
  ✅ CLAUDE.md - Reviewed, references constitution correctly

Follow-up TODOs: None
-->

# In-Memory Python Console Todo Application Constitution

## Core Principles

### I. Clean Architecture

All code MUST follow clean architecture principles with clear separation of concerns. The application MUST be organized into distinct layers:
- **Models**: Data structures representing tasks (Task class with id, title, description, completion status)
- **Services**: Business logic for task operations (CRUD operations)
- **CLI**: User interface layer handling console interaction and command parsing
- **Repository Pattern**: In-memory storage abstraction to enable future persistence without business logic changes

**Rationale**: Clean architecture ensures maintainability, testability, and enables future enhancements without rewriting core logic. Separation of concerns makes it clear where each responsibility lives and prevents coupling between layers.

### II. Test-First Development (MANDATORY)

Test-Driven Development (TDD) is NON-NEGOTIABLE for this project:
- Tests MUST be written BEFORE implementation
- Tests MUST fail initially (Red phase)
- Implementation proceeds only after test failure is confirmed (Green phase)
- Refactoring occurs only after tests pass (Refactor phase)
- Red-Green-Refactor cycle strictly enforced

**Rationale**: TDD ensures code quality from the start, provides living documentation, and prevents regression. For demo purposes, it demonstrates disciplined agentic development workflow.

### III. Simplicity and YAGNI

Keep implementations minimal and focused on stated requirements:
- Build ONLY the 5 core features: Add, View, Update, Delete, Mark Complete/Incomplete
- No advanced features (priorities, deadlines, tags, search, filters) unless explicitly requested
- No premature abstractions or over-engineering
- Direct, straightforward implementations preferred over clever solutions
- Follow YAGNI (You Aren't Gonna Need It) principle rigorously

**Rationale**: This is a demonstration project for evaluators. Simplicity showcases clarity of thought and discipline. Over-engineering would obscure the core agentic workflow being evaluated.

### IV. Console Interface Standards

All user interaction MUST occur through console/command-line interface:
- Text-based menu system for operation selection
- Clear prompts for user input
- Readable output formatting with status indicators (✓ for complete, ○ for incomplete)
- Error messages written to stderr
- Success messages and data output to stdout
- No GUI, web, or graphical components

**Rationale**: Console interface is the simplest to implement and test, requires no additional dependencies, and keeps focus on core functionality rather than presentation layer complexity.

### V. Python Best Practices

Code MUST follow Python 3.13+ standards and best practices:
- Type hints for all function signatures and class attributes
- Docstrings for all public classes and methods (Google style)
- PEP 8 style guide compliance
- Dataclasses for data structures where appropriate
- Exception handling with custom exception types where needed
- No external dependencies beyond Python standard library (initially)

**Rationale**: Modern Python practices improve code quality, IDE support, and maintainability. Type hints catch errors early and serve as inline documentation.

### VI. Spec-Driven Development (SDD)

All development MUST follow the spec-driven workflow:
- Constitution → Specification → Plan → Tasks → Implementation
- No manual coding; all code generated through agent prompts
- All artifacts preserved in specs/ and history/ directories
- PHR (Prompt History Record) created for every significant prompt
- ADRs (Architecture Decision Records) for significant architectural decisions
- Full traceability from requirement to implementation

**Rationale**: This project demonstrates the Spec-Kit Plus agentic development workflow. Preserving all artifacts proves the methodology's effectiveness to evaluators.

## Development Constraints

### Language and Environment

- **Language**: Python 3.13 or higher (required)
- **Environment**: UV package manager, WSL 2 (Ubuntu 22.04) on Windows
- **Storage**: In-memory only using Python data structures (list, dict)
- **Persistence**: None - application state resets on restart
- **Dependencies**: Python standard library only (no external packages initially)

### Repository Structure

```
phase-1/
├── .specify/
│   ├── memory/
│   │   └── constitution.md          # This file
│   ├── templates/                   # SDD templates
│   └── scripts/                     # Helper scripts
├── history/
│   ├── prompts/                     # PHRs organized by stage
│   └── adr/                         # Architecture decisions
├── specs/
│   └── <feature-name>/
│       ├── spec.md                  # Feature specification
│       ├── plan.md                  # Implementation plan
│       └── tasks.md                 # Task breakdown
├── src/
│   ├── models/                      # Task data model
│   ├── services/                    # Business logic
│   ├── repository/                  # In-memory storage
│   ├── cli/                         # Console interface
│   └── main.py                      # Application entry point
├── tests/
│   ├── unit/                        # Unit tests
│   ├── integration/                 # Integration tests
│   └── contract/                    # Contract tests (if needed)
├── README.md                        # Setup and run instructions
└── CLAUDE.md                        # Claude Code instructions
```

### Deliverable Requirements

MUST produce GitHub repository containing:
- Constitution file (this document)
- Complete specs/ directory with all iterations
- Complete history/ directory with PHRs and ADRs
- Working src/ code following clean architecture
- README.md with setup and usage instructions
- CLAUDE.md with Claude Code workflow documentation

## Quality Standards

### Code Quality

- All functions and classes MUST have type hints
- All public APIs MUST have docstrings
- Maximum function length: 30 lines (extract if longer)
- Maximum class length: 200 lines (split if longer)
- No code duplication (DRY principle)
- No magic numbers (use named constants)

### Testing Standards

- All business logic MUST have unit tests
- All user stories MUST have integration tests
- Test coverage MUST exceed 80% for services and models
- Tests MUST be independent and repeatable
- Tests MUST follow Arrange-Act-Assert pattern

### Error Handling

- All user inputs MUST be validated
- Invalid operations MUST provide clear error messages
- Application MUST NOT crash on invalid input
- Errors MUST be logged to stderr
- Success states MUST be communicated to user

### Documentation

- README.md MUST include setup instructions for UV and WSL 2
- README.md MUST include usage examples for all 5 features
- CLAUDE.md MUST document the SDD workflow used
- Code comments MUST explain "why", not "what"
- Inline comments used sparingly, only for complex logic

## Governance

### Constitution Authority

This constitution supersedes all other development practices and preferences. Any deviation MUST be:
1. Explicitly documented with rationale
2. Approved through project workflow
3. Recorded in an ADR (Architecture Decision Record)

### Amendment Process

Constitution amendments require:
1. Clear rationale for the change
2. Impact analysis on existing code and artifacts
3. Migration plan if existing code affected
4. Version bump following semantic versioning:
   - MAJOR: Incompatible principle removals or redefinitions
   - MINOR: New principle additions or material expansions
   - PATCH: Clarifications, wording, typo fixes

### Complexity Justification

Any violation of constitution principles MUST be justified:
- Document the specific need
- Explain why simpler alternatives were rejected
- Include in Complexity Tracking section of plan.md
- Obtain explicit approval before proceeding

### Compliance Review

All PRs and code reviews MUST verify:
- Adherence to all 6 core principles
- Quality standards met
- Test-first workflow followed
- Documentation complete and accurate
- PHRs created for all significant work

### Runtime Guidance

For active development guidance, agents MUST reference CLAUDE.md which contains:
- Execution workflows for SDD commands
- PHR creation procedures
- ADR suggestion guidelines
- Human-as-tool strategy
- Minimum acceptance criteria

**Version**: 1.0.0 | **Ratified**: 2026-02-08 | **Last Amended**: 2026-02-08
