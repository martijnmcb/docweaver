# Architecture

## Overview

DocWeaver is a document build pipeline.

```mermaid
flowchart TD
    A[Source Folder] --> B[Scanner]
    B --> C[Document Manifest]
    C --> D[Converters]
    D --> E[Intermediate Documents]
    E --> F[Processors]
    F --> G[Knowledge Index]
    G --> H[Link Engine]
    H --> I[Backlink Engine]
    I --> J[Exporters]
    J --> K[Output Folder]
```

## Major components

### Core

Responsible for pipeline orchestration, configuration, logging, cache and shared models.

### Scanner

Finds source documents and creates a manifest.

### Converters

Convert source formats into intermediate Markdown documents.

### Processors

Enrich Markdown documents.

Examples:

- Metadata
- Cleaning
- Aliases
- Links
- Backlinks
- Tags

### Exporters

Write output files and indexes.

### Cache

Stores hashes and build state for incremental runs.

## Proposed project structure

```text
docweaver/
    src/
        docweaver/
            __init__.py
            cli.py

            core/
                config.py
                context.py
                models.py
                pipeline.py
                cache.py
                logging.py
                paths.py

            scanner/
                scanner.py
                ignore.py

            converters/
                base.py
                docx.py
                pdf.py
                txt.py
                markdown.py

            processors/
                base.py
                metadata.py
                cleaner.py
                aliases.py
                links.py
                backlinks.py

            exporters/
                markdown.py
                indexes.py
                mkdocs.py
                obsidian.py

            plugins/
                registry.py

    tests/
    docs/
    examples/
```

## Data flow

1. Load configuration.
2. Scan source folder.
3. Compare source hashes with cache.
4. Convert changed documents.
5. Load existing output documents when needed.
6. Build knowledge index.
7. Apply processors.
8. Generate links.
9. Generate backlinks.
10. Write output.
11. Update cache.

## Managed sections

DocWeaver may insert managed sections into Markdown files.

Example:

```markdown
<!-- docweaver:backlinks:start -->
## Verwijzingen vanuit andere documenten

- [Planning](../Planning.md)

<!-- docweaver:backlinks:end -->
```

Managed sections may be overwritten by DocWeaver.

## Safety

DocWeaver must never write to the source directory unless source and output are explicitly the same and the user confirms this in configuration. For MVP, source and output must be different.
