# MASTER_PLAN.md

# DocWeaver Master Plan

> This document is the operational roadmap for DocWeaver. Every
> development session starts here.

## Current Status

-   **Version:** 0.1.0-dev
-   **Current Phase:** Phase 0 -- Repository Foundation
-   **Status:** 🟡 In Progress

## Mandatory Reading Order

1.  README.md
2.  VISION.md
3.  PRD.md
4.  ARCHITECTURE.md
5.  TECHNICAL_SPEC.md
6.  CONFIG_REFERENCE.md
7.  FILE_FORMAT.md
8.  PLUGIN_API.md
9.  AGENTS.md
10. MASTER_PLAN.md

## Core Rules

Always: - Keep source documents read-only. - Preserve deterministic
output. - Add tests for every feature. - Update documentation with every
behavior change. - Keep modules small and focused. - Prefer composition
over inheritance. - Use `pathlib` and type hints.

Never: - Modify source documents. - Introduce breaking changes without
updating documentation. - Merge untested code.

# Phases

## Phase 0 -- Foundation (ACTIVE)

-   [ ] Package structure
-   [ ] CLI
-   [ ] Configuration loader
-   [ ] Logging
-   [ ] Scanner
-   [ ] Ignore patterns
-   [ ] Manifest
-   [ ] Cache
-   [ ] Unit tests

Definition of Done: - Package installs - CLI starts - Scanner works -
Tests pass

## Phase 1 -- Converters

-   [ ] TXT
-   [ ] Markdown
-   [ ] DOCX
-   [ ] PDF
-   [ ] Media extraction

## Phase 2 -- Knowledge Builder

-   [ ] Metadata
-   [ ] Stable IDs
-   [ ] Title detection
-   [ ] Aliases
-   [ ] Knowledge index

## Phase 3 -- Link Engine

-   [ ] Relative links
-   [ ] Alias resolution
-   [ ] Duplicate prevention

## Phase 4 -- Backlinks

-   [ ] Managed backlink sections
-   [ ] Link validation

## Phase 5 -- Exporters

-   [ ] Markdown
-   [ ] Obsidian
-   [ ] MkDocs
-   [ ] JSON

## Phase 6 -- Quality

-   [ ] Validation
-   [ ] Watch mode
-   [ ] Statistics
-   [ ] Performance improvements

## Phase 7 -- AI

-   [ ] AI tags
-   [ ] AI aliases
-   [ ] Summaries
-   [ ] Embeddings
-   [ ] Local vector store

# Session Workflow

1.  Read documentation.
2.  Determine active phase.
3.  Pick ONE task.
4.  Implement.
5.  Run tests.
6.  Update documentation.
7.  Update this file.
8.  Commit.

## Commit Style

    feat(scanner): implement recursive scanner
    fix(linker): avoid self references
    docs(config): update examples
    test(backlinks): add regression tests

## Long-term Goal

Create a deterministic document build platform that transforms document
collections into interconnected Markdown knowledge bases for Git,
Obsidian, MkDocs and AI systems.
