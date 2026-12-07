GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/grapharch

.PHONY: all docs-build
all: docs-build

docs-build:
	$(GRAPHARCH) publication build-site --strict \
		--source . --definitions .grapharch/project.ttl \
		--project urn:catalog --target urn:catalog:site \
		--output-root "$(OUTPUT_ROOT)"
