# Plugin API

## Overview

DocWeaver is designed to support plugins for converters, processors and exporters.

A plugin can add:

- support for a new file format
- a new enrichment processor
- an export target
- validation rules
- reporting features

## Plugin types

### Converter

Converts a source document into Markdown.

### Processor

Transforms or enriches a Markdown document.

### Exporter

Writes output based on processed documents and index data.

## Converter interface

```python
from abc import ABC, abstractmethod

class Converter(ABC):
    supported_extensions: set[str]

    @abstractmethod
    def convert(self, source, context):
        """Return a MarkdownDocument."""
```

Converter requirements:

- Must not modify source file.
- Must return Markdown content.
- Must log recoverable warnings.
- Must raise a clear exception for unrecoverable errors.

## Processor interface

```python
from abc import ABC, abstractmethod

class Processor(ABC):
    name: str

    @abstractmethod
    def process(self, document, context):
        """Return a processed MarkdownDocument."""
```

Processor requirements:

- Must be deterministic.
- Must avoid modifying unmanaged user content unless explicitly intended.
- Must respect configuration.
- Must be idempotent where possible.

## Exporter interface

```python
from abc import ABC, abstractmethod

class Exporter(ABC):
    name: str

    @abstractmethod
    def export(self, documents, context):
        """Write output files."""
```

## Lifecycle

```mermaid
sequenceDiagram
    participant CLI
    participant Pipeline
    participant Scanner
    participant Converter
    participant Processor
    participant Exporter

    CLI->>Pipeline: build()
    Pipeline->>Scanner: scan()
    Scanner-->>Pipeline: SourceDocument[]
    Pipeline->>Converter: convert()
    Converter-->>Pipeline: MarkdownDocument[]
    Pipeline->>Processor: process()
    Processor-->>Pipeline: MarkdownDocument[]
    Pipeline->>Exporter: export()
```

## Registration

Built-in plugins are registered by default.

External plugins may be registered later through Python entry points:

```toml
[project.entry-points."docweaver.converters"]
html = "docweaver_html:HtmlConverter"
```

## Example processor

```python
class UppercaseTitleProcessor(Processor):
    name = "uppercase_title"

    def process(self, document, context):
        document.title = document.title.upper()
        return document
```

## Compatibility

Plugin APIs should be versioned.

Each plugin may declare:

```python
api_version = "1.0"
```
