# EKG Use Case Catalog

The [EKG Use Case Catalog](https://catalog.ekgf.org/) documents enterprise
knowledge graph use cases and the related datasets and ontologies.

## Build the documentation

Install [GraphArch](https://github.com/EKGF/grapharch) and PlantUML, then run
`make docs-build`. The generated website and its companion PDF are in
`output/grapharch/catalog/`.

The GraphArch project configuration is in `.grapharch/project.ttl`. The
use-case tree diagrams are generated from the metadata in `docs/use-case/`.
