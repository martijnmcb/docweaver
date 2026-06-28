# Configuration Reference

DocWeaver is configured with `docweaver.yaml`.

## Minimal configuration

```yaml
source: ./source-documents
output: ./knowledge-base
```

## Full example

```yaml
source: ./source-documents
output: ./knowledge-base

formats:
  - docx
  - pdf
  - txt
  - md

incremental: true
strict: false

ignore:
  - "~$*"
  - "*.tmp"
  - ".git"
  - "__pycache__"

media:
  strategy: central
  folder: media

processors:
  cleaner: true
  metadata: true
  aliases: true
  links: true
  backlinks: true

links:
  enabled: true
  style: markdown
  max_links_per_target_per_document: 1
  case_sensitive: false

backlinks:
  enabled: true
  heading: "Verwijzingen vanuit andere documenten"
  managed_section: true

index:
  folder: _index
  documents: documents.json
  backlinks: backlinks.json
  graph: graph.json

cache:
  folder: .docweaver-cache
  enabled: true

logging:
  folder: logs
  level: INFO
```

## Fields

### source

Path to the source folder.

Required.

### output

Path to the output folder.

Required.

For MVP, source and output must be different paths.

### formats

List of enabled source formats.

Supported values:

- docx
- pdf
- txt
- md

### incremental

When true, unchanged files are not reconverted.

Default: true.

### strict

When true, fail the build on the first document error.

Default: false.

### ignore

Glob patterns to ignore.

### media.strategy

How media files are stored.

Supported values:

- central
- alongside

### media.folder

Folder for extracted media when strategy is central.

Default: media.

### processors

Enable or disable processors.

### links.style

Supported values:

- markdown
- wiki

MVP should support `markdown`.

Wiki-style links may be added later for Obsidian.

### backlinks.heading

Heading used for the backlinks section.

### index.folder

Folder for generated index files.

Default: `_index`.

### cache.folder

Folder for build cache.

Default: `.docweaver-cache`.

### logging.level

Supported values:

- DEBUG
- INFO
- WARNING
- ERROR
