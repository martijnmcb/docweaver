# DocWeaver

**DocWeaver** converts document collections into an interconnected Markdown Knowledge Base.

It reads source documents from a folder, converts them to Markdown, preserves the original folder structure, enriches the output with metadata, links, backlinks and indexes, and never modifies the original source files.

DocWeaver is designed as a document build pipeline, not just a converter.

```mermaid
flowchart TD
    A[Source documents] --> B[Scanner]
    B --> C[Converters]
    C --> D[Processors]
    D --> E[Knowledge Index]
    E --> F[Link Engine]
    F --> G[Backlink Engine]
    G --> H[Markdown Knowledge Base]

    H --> I[Obsidian]
    H --> J[MkDocs]
    H --> K[Git]
    H --> L[RAG / AI]
```

## Why DocWeaver?

Many organizations and individuals have valuable knowledge locked in Word documents, PDFs and scattered folders. DocWeaver makes that knowledge usable again by turning it into plain Markdown with explicit relationships between documents.

The result can be used in:

- Obsidian
- VS Code
- GitHub
- MkDocs
- Docusaurus
- Codex
- ChatGPT or Claude workflows
- Local RAG systems

## Core principles

- Source files are never changed.
- Output is deterministic and reproducible.
- Markdown remains plain, portable and vendor-neutral.
- AI is optional, never required for core processing.
- The system is modular and plugin-friendly from day one.

## Quick start

```bash
pip install docweaver
docweaver init
docweaver build
```

Example configuration:

```yaml
source: ./source-documents
output: ./knowledge-base

formats:
  - docx
  - pdf
  - txt
  - md

incremental: true

processors:
  metadata: true
  links: true
  backlinks: true
  aliases: true

media:
  strategy: central
  folder: media
```

## Main commands

```bash
docweaver init
docweaver build
docweaver rebuild
docweaver watch
docweaver validate
docweaver stats
docweaver clean
```

## Repository documentation

- [VISION.md](VISION.md)
- [PRD.md](PRD.md)
- [ARCHITECTURE.md](ARCHITECTURE.md)
- [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md)
- [PLUGIN_API.md](PLUGIN_API.md)
- [CONFIG_REFERENCE.md](CONFIG_REFERENCE.md)
- [FILE_FORMAT.md](FILE_FORMAT.md)
- [ROADMAP.md](ROADMAP.md)
- [AGENTS.md](AGENTS.md)
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [CHANGELOG.md](CHANGELOG.md)

## MVP scope

The first version focuses on:

1. Scanning source folders.
2. Converting DOCX, PDF, TXT and Markdown.
3. Writing Markdown to a separate output folder.
4. Adding YAML frontmatter.
5. Building a knowledge index.
6. Generating internal links.
7. Generating backlinks.
8. Supporting incremental builds.
9. Providing a CLI and configuration file.

## License

MIT.
