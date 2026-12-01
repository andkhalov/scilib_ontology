# SciLib Ontology

A modular OWL 2 DL ontology for multi-level representation of scientific knowledge.

**Version:** 1.0.1
**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
**Namespace:** `https://scilib.ai/ontology/`
**DL fragment:** ALCHIQ(D)

## Overview

The SciLib ontology separates the description of any scientific object into three levels:

| Level | Module | What it captures |
|-------|--------|-----------------|
| **Interpretation** | What an object *means* | Entities, domains, statements (axiom, theorem, lemma), semantic properties, contextual truth |
| **Representation** | How an object is *expressed* | Modalities (text, formal code, image, audio), specifications, execution context, build recipes |
| **Resource** | Where an object is *stored* | Data types, versions, checksums, storage backends, embeddings |

This separation ensures that meaning, form, and data are never conflated. A single mathematical object (e.g., the Cauchy--Schwarz inequality) exists as one entity at the interpretation level with multiple coequal representations (English text, Lean 4 code, LaTeX formula, rendered image) and multiple resources (embeddings in Qdrant, RDF triples in GraphDB, source code in PostgreSQL).

## Module Architecture

```
SciLib 1.0.1
  |
  Full  (entry point, no classes)
  |
  Bridge  (cross-module axioms, no classes)
  |--- imports ---> Core
  |--- imports ---> Interpretation
  |                   |--- Math (670 domain subclasses)
  |                   |--- Phys (229 directory classes + Physics individual)
  |--- imports ---> Representation
  |--- imports ---> Resource
```

**Loading order:** Full -> Bridge -> all other modules (via owl:imports).

**Design rule:** If an axiom connects concepts from different modules, it resides in Bridge, not in either module. This ensures independent evolution of modules.

## Modules

### Core (`core/scilib_core_100.ttl`)
- **44 lines**
- Defines the three top-level abstract classes: `core:Interpretation`, `core:Representation`, `core:Resource`
- Contains shared metadata conventions

### Interpretation (`interpretation/scilib_interpretation_100.ttl`)
- **793 lines** | 18 classes | 23 object properties | 7 datatype properties
- Key classes: `Entity`, `Statement` (with subclasses `Axiom`, `Theorem`, `Lemma`, `Hypothesis`, `Conjecture`), `Proof`, `ProofStep`, `ProofMethod`, `Domain`, `ComplexEntity`, `TruthAssessment`, `InterpretationContext`, `TruthValue`
- Key object properties:
  - `studiedIn` / `hasEntityStudiedIn` — links entities to domains
  - `hasProof` — links statements to proofs
  - `isSpecializationOf` (transitive, irreflexive, asymmetric)
  - `isGeneralizationOf` (inverse of above)
  - `isIsomorphicTo` (symmetric, transitive, irreflexive)
  - `usesInType` — dependency in type signature
  - `usesInValue` — dependency in proof body
  - `interpretedRelation` — root property for interpretive links
- AI annotation properties: `aiAuthor`, `aiReasoning`, `aiAnalysisDate`, `confidence`
- Contextual truth: `TruthAssessment` reifies the ternary relation (entity, context, truth value)
- Axiom restriction: `Axiom rdfs:subClassOf (hasProof allValuesFrom owl:Nothing)` — axioms cannot have proofs

### Math Domain (`interpretation/math/scilib_math_100.ttl`)
- **12,941 lines** | 661 classes
- Domain taxonomy for mathematics, extracted from Mathlib directory structure
- Top class: `math:Math` (subclass of `interp:Domain`)
- 670 subclasses (e.g., `math:Algebra`, `math:GroupTheory`, `math:Analysis`, `math:NumberTheory`)
- Each subclass annotated by GPT-5.2 with provenance: `aiAuthor`, `aiReasoning`, `confidence`
- Semantic properties between domain instances: `isSpecializationOf`, `isGeneralizationOf`

### Physics Domain (`v_1_0_1/interpretation/phys/scilib_phys_101.ttl`)
- **229 classes** and one individual, `phys:Physics`, typed as `interp:Domain`
- Domain taxonomy for physics, taken from the Physlib directory tree at commit `89365c87` and named with the academic section, in English and Russian
- `phys:Physics` is the domain individual. It is not a class and it is not a node of the Physlib declaration graph
- `rdfs:subClassOf` follows the directory parent. Top-level sections subclass `interp:Domain`. `suggestedParentConceptEn` / `suggestedParentConceptRu` record the academic parent when it differs (fluid dynamics under continuum mechanics, lattice QFT under quantum field theory, units under metrology)
- `Mathematics` and `Meta` are classes outside the physics sections and are disjoint from each other
- `phys:bfoReading` says what the field studies in BFO (process, quality, region, material entity, generically dependent continuant). It is an annotation, not a subclass axiom: a domain is not itself a BFO process or object
- The Physlib dependency graph is not in this module. Declarations and `usesInType` / `usesInValue` edges stay a separate graph

### Representation (`representation/scilib_representation_100.ttl`)
- **517 lines** | 32 classes | 5 object properties | 36 datatype properties
- Key classes: `Representation`, `Modality` (with subclasses `TextModality`, `VisualModality`, `AudioModality`), `NaturalLanguage`, `FormalLanguage`, `ExecutionContext`, `BuildRecipe`, `Specification`, `ImportSpecification`, `ValidationResult`
- Models reproducibility: `toolVersion`, `platform`, `containerImage`, `compilerVersion`
- All representations of a single entity are coequal (no canonical form)

### Resource (`resource/scilib_resource_100.ttl`)
- **583 lines** | 9 classes | 8 object properties | 39 datatype properties
- Key classes: `Data`, `StorageBackend`, `DataLocation`, `Model`, `ModalityEmbedding`, `DerivedEmbedding`
- Embeddings are derived computable resources, not modalities
- `StorageBackend` (PostgreSQL, S3, Qdrant, GraphDB) is separated from `DataLocation` (bucket, collection, named graph)
- Versioning: `dataVersion`, `checksum`, `createdAt`

### Bridge (`bridge/scilib_bridge_100.ttl`)
- **223 lines** | 1 class | 11 object properties | 5 datatype properties
- Cross-module connections:
  - `hasRepresentation` (Entity -> Representation)
  - `hasFile` (Entity -> File)
  - `hasAverageEmbedding` (Entity -> DerivedEmbedding)
  - `hasKeyword` (Entity -> keyword)
- Imports all other modules

### Full (`full/scilib_full_100.ttl`)
- **54 lines**
- Entry point. Imports Bridge (which imports everything else)
- Contains global metadata and release information only

## Usage

### Loading in Protege
Release 1.0.0: open `v_1_0_0/full/scilib_full_100.ttl`.

Release 1.0.1: open `v_1_0_1/full/scilib_full_101.ttl`. The catalog next to each file maps version IRIs onto local modules, including `interpretation/phys`. Protege follows `owl:imports` from Full to Bridge and from Bridge to Physics.

### Loading in GraphDB
Release 1.0.0: import `v_1_0_0/merged_051226/scilib_merged_050126.ttl`.

Release 1.0.1: import `v_1_0_1/merged/scilib_merged_101.ttl` (single pre-merged file). This is the TBox only. Do not replace the 1.0.0 named graph until the 1.0.1 graph has been checked; the 1.0.0 file remains the rollback. The Physlib declaration graph is a separate named graph and is not part of this merge.

### Querying

Example SPARQL — find all theorems in GroupTheory and their dependencies:
```sparql
PREFIX interp: <https://scilib.ai/ontology/interpretation#>
PREFIX math: <https://scilib.ai/ontology/interpretation/math#>

SELECT ?entity ?dep ?edgeType WHERE {
  ?entity interp:studiedIn ?domain .
  ?domain a math:GroupTheory .
  ?entity ?edgeType ?dep .
  FILTER(?edgeType IN (interp:usesInType, interp:usesInValue))
}
LIMIT 100
```

## Statistics (v1.0.0)

| Metric | Value |
|--------|-------|
| Total TTL lines | 15,155 |
| Named classes | 721 (18 + 661 + 32 + 9 + 1) |
| Object properties | 47 (23 + 5 + 8 + 11) |
| Datatype properties | 87 (7 + 36 + 39 + 5) |
| Annotation properties | 13 (8 + 5) |
| Math domain subclasses | 670 |
| DL expressivity | ALCHIQ(D) |

Release 1.0.1 adds 229 physics section classes and the domain individual `phys:Physics`. HermiT classifies the flattened 1.0.1 ontology as consistent, with no unsatisfiable class. The counts above are the 1.0.0 baseline.

## Materialized Knowledge Graph

When populated with data from Mathlib (Lean 4), the ontology yields a knowledge graph containing:
- ~213,000 entity nodes (statements from Mathlib)
- Typed dependency edges (`usesInType`, `usesInValue`)
- 670 domain assignments with AI provenance
- Multimodal representations (English, Russian, Lean 4, LaTeX, formula images)
- Centroid embeddings in Qdrant

## Citation

If you use this ontology, please cite:

```
A. P. Khalov, O. M. Ataeva, N. P. Tuchkova,
"Multi-Level Knowledge Graph for Formal Mathematics,"
Lobachevskii Journal of Mathematics, 2026 (submitted).
```

## Authors

- A. P. Khalov (MIPT) — khalov.a@phystech.edu
- O. M. Ataeva (FRC CSC RAS) — oataeva@frccsc.ru
- N. P. Tuchkova (FRC CSC RAS) — ntuchkova@frccsc.ru
