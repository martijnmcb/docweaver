# PROJECT_PRINCIPLES.md

# DocWeaver Project Principles

> This document describes the fundamental principles that guide every
> architectural, functional and implementation decision in DocWeaver.
>
> These principles are intentionally stable. New features may be added,
> but these principles should rarely change.

------------------------------------------------------------------------

# 1. The User Owns Their Data

DocWeaver never locks users into a proprietary format.

-   Source documents remain untouched.
-   Output is plain Markdown.
-   Metadata is human readable.
-   Indexes use open formats (JSON/YAML).

------------------------------------------------------------------------

# 2. Source Documents Are Sacred

The source directory is read-only.

DocWeaver behaves like a compiler:

    Source Documents
            │
            ▼
       Build Pipeline
            ▼
     Markdown Knowledge Base

Every build must be reproducible from the original documents.

------------------------------------------------------------------------

# 3. Determinism Above Magic

The same input and configuration must always produce the same output.

AI may enrich content, but the core pipeline must never depend on AI.

------------------------------------------------------------------------

# 4. Markdown Is the Canonical Format

Markdown is the primary representation of knowledge because it is:

-   portable
-   readable
-   versionable
-   future-proof

Every feature should strengthen Markdown rather than replace it.

------------------------------------------------------------------------

# 5. Simplicity Beats Cleverness

Prefer:

-   explicit code
-   small modules
-   predictable behavior

Avoid unnecessary abstraction and hidden side effects.

------------------------------------------------------------------------

# 6. Composition Over Inheritance

Features should be assembled from small, reusable components.

Examples:

-   converters
-   processors
-   exporters
-   validators

------------------------------------------------------------------------

# 7. Plugin First

Every major extension point should support plugins.

Core functionality should remain small while new capabilities can be
added independently.

------------------------------------------------------------------------

# 8. Incremental by Default

Large repositories should not require a full rebuild every day.

Use hashes and caches to process only what has changed.

------------------------------------------------------------------------

# 9. Human Before Machine

Generated output should always be understandable without DocWeaver.

A user must be able to read and edit the generated Markdown in any
editor.

------------------------------------------------------------------------

# 10. AI Enhances, Never Replaces

AI is an optional layer.

Examples of suitable AI tasks:

-   summaries
-   aliases
-   tags
-   duplicate detection

The core conversion pipeline must remain fully functional without
internet access.

------------------------------------------------------------------------

# 11. Documentation Is Part of the Product

Architecture, APIs and design decisions are first-class deliverables.

Code and documentation evolve together.

------------------------------------------------------------------------

# 12. Testability Matters

Every module should be independently testable.

Regression tests are preferred over manual verification.

------------------------------------------------------------------------

# 13. Transparent Processing

The user should always know:

-   what changed
-   why it changed
-   how it changed

Hidden transformations should be avoided.

------------------------------------------------------------------------

# 14. Performance Through Design

Optimize architecture before optimizing code.

Prefer efficient algorithms, caching and streaming over premature
micro-optimizations.

------------------------------------------------------------------------

# 15. Build a Platform, Not a Script

DocWeaver is intended to become a document build platform.

The architecture should enable future capabilities such as:

-   knowledge graphs
-   MkDocs export
-   Obsidian integration
-   RAG pipelines
-   search indexes
-   REST APIs
-   live document monitoring

without redesigning the core.

------------------------------------------------------------------------

# Decision Filter

Before implementing any feature, ask:

1.  Does it preserve the source documents?
2.  Does it keep Markdown portable?
3.  Is it deterministic?
4.  Can it be tested?
5.  Does it fit the plugin architecture?
6.  Does it improve long-term maintainability?
7.  Can it be disabled through configuration?
8.  Would another developer understand it six months from now?

If the answer to several questions is "no", reconsider the design.

------------------------------------------------------------------------

# Motto

> Build once.
>
> Rebuild anytime.
>
> Own your knowledge.
