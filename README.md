# EKG Catalog

The [EKG Catalog](https://catalog.ekgf.org/) aims to share
reusable components for enterprise knowledge graphs, including use cases,
data products, datasets, ontologies, and taxonomies. The current use case
tree illustrates what the Catalog aims to share.

## Build the documentation

Install [GraphArch](https://github.com/EKGF/grapharch) and PlantUML,
then run `make docs-build`. The site and PDF are in `output/grapharch/catalog/`.

The GraphArch project configuration is in `.grapharch/project.ttl`. The
use-case tree diagrams are generated from the metadata in `docs/use-case/`.
