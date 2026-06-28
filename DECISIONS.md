# DECISIONS.md

# Architecture Decision Records (ADR)

This document records important architectural decisions and why they
were made.

------------------------------------------------------------------------

## ADR-001 --- Use Markdown as the canonical output

**Status:** Accepted

### Decision

Markdown is the primary output format.

### Rationale

-   Human readable
-   Git friendly
-   Vendor neutral
-   Supported by Obsidian, MkDocs, Docusaurus and AI tools

------------------------------------------------------------------------

## ADR-002 --- Never modify source documents

**Status:** Accepted

### Decision

Source documents are always read-only.

### Rationale

-   Safe for production document stores
-   Easy regeneration
-   No accidental data loss

------------------------------------------------------------------------

## ADR-003 --- Separate output directory

**Status:** Accepted

### Decision

Generated Markdown is written to a dedicated output folder.

### Rationale

-   Clear separation of source and generated artifacts
-   Easy cleanup and rebuild
-   Supports Git for generated knowledge base

------------------------------------------------------------------------

## ADR-004 --- Deterministic builds

**Status:** Accepted

### Decision

Identical input must always produce identical output.

### Rationale

-   Predictable
-   Testable
-   Stable Git diffs

------------------------------------------------------------------------

## ADR-005 --- Plugin architecture

**Status:** Accepted

### Decision

Converters, processors and exporters use a plugin model.

### Rationale

-   Extensible
-   Easy to maintain
-   New formats without changing the core

------------------------------------------------------------------------

## ADR-006 --- AI is optional

**Status:** Accepted

### Decision

Core functionality never depends on AI.

### Rationale

-   Offline capable
-   Reproducible
-   Lower operating cost

------------------------------------------------------------------------

## ADR-007 --- Incremental builds

**Status:** Accepted

### Decision

Use SHA256 hashes to avoid unnecessary reconversion.

### Rationale

-   Fast daily runs
-   Scales to large repositories

------------------------------------------------------------------------

## ADR-008 --- Knowledge graph as first-class output

**Status:** Proposed

### Decision

Maintain document relationships as structured graph data.

### Rationale

-   Enables backlinks
-   Enables semantic navigation
-   Foundation for future RAG integration

------------------------------------------------------------------------

## How to add a new ADR

Each new decision should include:

1.  Status
2.  Context
3.  Decision
4.  Rationale
5.  Consequences

Never silently change architectural direction without recording an ADR.
