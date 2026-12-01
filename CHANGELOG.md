# Changelog

# SciLib Ontology v1.0.1

Adds the physics domain module without changing the namespace `https://scilib.ai/ontology/`.

## What changed

- New module `v_1_0_1/interpretation/phys/scilib_phys_101.ttl`: 229 Physlib directory classes. `phys:Physics` is an individual of `interp:Domain`, not a class and not a node of the declaration graph.
- Labels and comments are in English and Russian and use academic section names. Directory nesting stays in `rdfs:subClassOf`. Top-level sections subclass `interp:Domain`.
- Supporting mathematics (`phys:Mathematics`) and library tooling (`phys:Meta`) are classes outside the physics sections and are disjoint from each other.
- `phys:bfoReading` records a BFO reading of what each field studies. It does not import BFO and does not assert that a domain is a process, quality or material entity.
- Bridge 1.0.1 imports the physics module. Full 1.0.1 imports that bridge. `v_1_0_1/merged/scilib_merged_101.ttl` is the flattened file.
- The Physlib dependency graph is not loaded into the TBox.
- HermiT 1.0.1 classification of the flattened ontology: consistent, no unsatisfiable classes. The same check on flattened 1.0.0 is also consistent.
- Release 1.0.0 files under `v_1_0_0/` are unchanged.

## Rollback

Load `v_1_0_0/merged_051226/scilib_merged_050126.ttl` again. Namespace and module IRIs of 1.0.0 are untouched.

# SciLib Ontology v1.0.0

First public release of the SciLib ontology

## What it is

A modular **OWL 2 DL** ontology for representing scientific knowledge, with an explicit separation along three orthogonal axes:

- **Interpretation** — semantics, domain, dependencies, proof structure.
- **Representation** — modality, syntactic form, formal-language specifications.
- **Resource** — storage backend, data location, derived computational resources.
The architecture is domain-invariant. The **mathematics domain module** (660 subclasses extracted from Mathlib's directory taxonomy, bilingual EN/RU annotations) is the first complete instantiation.
## Contents

- `interpretation.ttl` — `Entity`, `Domain`, `Statement`, `Proof`, `ComplexEntity`; properties `usesInType`, `usesInValue`, `studiedIn`, `isSpecializationOf`, `isGeneralizationOf`, `isIsomorphicTo`; AI-annotation provenance pattern.
- `representation.ttl` — modalities (`TextModality`, `VisualModality`, `AudioModality`), formal-language specifications.
- `resource.ttl` — `Data`, `StorageBackend`, `DataLocation`, derived-resource pattern.
- `bridge.ttl` — heterogeneous cross-module triples and DL constraints.
- `domain_mathematics.ttl` — 660-subclass mathematics module.
- Truth-in-context reified pattern (`TruthAssessment`).
## License

Released under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. See [`LICENSE`](LICENSE).
## Citation

```bibtex
@misc{scilib_ontology_2026,
 author = {Khalov, Andrey P. and Ataeva, Olga M. and Tuchkova, Natalia P.},
 title = {{SciLib Ontology}},
 year = {2026},
 publisher = {Zenodo},
 version = {v1.0.0},
 doi = {(DOI minted automatically by Zenodo on release)},
 url = {https://github.com/andkhalov/scilib_ontology}
}
```

*(DOI populated automatically once Zenodo deposit is generated.)*

## Companion resources

- Materialized knowledge graph and live web interface: https://scilibai.ru/products/mathlib/
- Graph RAG API for Lean 4 premise retrieval: https://scilibai.ru/products/grag/
- Experiment code: https://github.com/andkhalov/SciLib-GRC21

## Authors

- **Andrey P. Khalov** —
 Moscow Institute of Physics and Technology (MIPT), Dolgoprudny, Russia;
 Federal Research Center "Computer Science and Control" of the Russian Academy of Sciences, Moscow, Russia ·
 ORCID: [0009-0005-4584-8245](https://orcid.org/0009-0005-4584-8245) ·
 `khalov.a@phystech.edu`
- **Olga M. Ataeva** —
 Federal Research Center "Computer Science and Control" of the Russian Academy of Sciences, Moscow, Russia ·
 ORCID: [0000-0003-0367-5575](https://orcid.org/0000-0003-0367-5575) ·
 `oataeva@frccsc.ru`
- **Natalia P. Tuchkova** —
 Federal Research Center "Computer Science and Control" of the Russian Academy of Sciences, Moscow, Russia ·
 ORCID: [0000-0001-5357-9640](https://orcid.org/0000-0001-5357-9640) ·
 `ntuchkova@frccsc.ru`
