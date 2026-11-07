# GraphArch review pilot

This pilot reads the existing `docs/` Markdown and `.pages.yaml` navigation. It does not invoke MkDocs or change the existing deployment.

With a GraphArch build containing documentation navigation support:

```sh
grapharch publication build-site --source . --definitions grapharch-pilot.ttl --project urn:catalog --target urn:catalog:site --output-root .grapharch-preview
python3 -m http.server 8850 --directory .grapharch-preview
```

Open `http://localhost:8850/catalog/` to compare the generated site with <https://catalog.ekgf.org/>. The retained `documentation.nq` contains the source contributions and publication plan.

This is not yet a replacement deployment. The generated use-case tree diagrams are deliberately excluded pending native model-driven regeneration. Rooted snippets and Material admonitions are retained in the publication graph; abbreviation expansion and native use-case diagrams still need parity verification. The existing `CNAME` is excluded so the preview does not claim the production domain.
