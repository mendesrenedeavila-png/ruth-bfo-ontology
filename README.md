# Ruth BFO Ontology / Ontologia de Rute baseada em BFO

[English](#english) · [Português](#português)

---

## English

An ontology of the Book of Ruth built on **Basic Formal Ontology (BFO 2020)**,
with a textual layer modeled via the **Information Artifact Ontology (IAO)**,
relations reused from the **Relation Ontology (RO)**, and population from the
**MACULA Hebrew** linguistic datasets (Clear Bible, CC BY 4.0).

A learning project in ontology engineering following NCOR/OBO Foundry
practices. It also serves as a case study in modeling the biblical domain with
foundational rigor.

### Two-layer architecture

1. **Textual layer** — information entities (IAO): canon → book → chapter →
   verse → pericope, anchored in the Hebrew text (Leningrad Codex, via MACULA).
   Versification systems are treated as reference schemes, which allows
   multiple canons and translations to coexist as distinct expressions of the
   same work.
2. **Referent layer** — persons, places, events, roles, and qualities as
   narrated, modeled as BFO continuants and occurrents. Linked to the textual
   layer by aboutness relations (IAO: *is about*).

The ontology does **not** axiomatize judgments about the historicity or
inspiration of the text; see [docs/en/01-premises.md](docs/en/01-premises.md)
for the author's stated position and the engineering rationale for keeping the
two apart.

### Repository structure

```
docs/                          Methodological documentation (Portuguese)
  01-premissas.md              Position, scope, and derived decisions
  02-perguntas-competencia.md  Competency questions
  03-decisoes-modelagem.md     Architecture decision records (ADR)
  04-fontes-dados.md           Sources, licenses, and provenance
  en/                          English versions of the documents above
src/ontology/                  OWL/TTL files (edited in Protégé)
src/scripts/                   MACULA -> RDF extraction (Python)
src/sparql/                    Competency questions as queries
data/raw/                      Downloaded MACULA data (not versioned)
data/processed/                Intermediate artifacts
```

### Roadmap (phases)

- [ ] **F1** Competency questions drafted and reviewed
- [ ] **F2** Informal domain analysis (terms classified against BFO)
- [ ] **F3** Aristotelian definitions, hierarchy, and relations (on paper)
- [ ] **F4** Formalization in Protégé; chapter 1 individuals by hand; reasoner clean
- [ ] **F5** Automated population of chapters 1–4 from MACULA
- [ ] **F6** SPARQL validation of competency questions + record of decisions

### Dependencies

- [Protégé](https://protege.stanford.edu/) 5.6+
- [BFO 2020](https://github.com/BFO-ontology/BFO-2020) (imported)
- Terms from [IAO](https://github.com/information-artifact-ontology/IAO) and
  relations from [RO](https://github.com/oborel/obo-relations) (reused by IRI)
- Python 3.10+ with `rdflib` (scripts)
- Data: [macula-hebrew](https://github.com/Clear-Bible/macula-hebrew)
  (files `WLC/lowfat/08-Rut-00{1..4}-lowfat.xml`)

### Language policy (summary of ADR-005)

- Neutral IRIs: `RUTH_NNNNNNN` (OBO pattern), never words from any one language.
- Every named entity requires `rdfs:label` and a textual definition
  (IAO:0000115) in `@en` **and** `@pt` before entering the ontology — no
  exceptions.
- English is canonical where translations diverge.
- Documentation is maintained in both languages: `docs/` holds the Portuguese
  originals, `docs/en/` the English versions. Both are updated in the same
  commit.

Contributions and criticism are welcome in either language.

### Licenses

- Ontology and documentation: CC BY 4.0
- Code: MIT
- MACULA data: CC BY 4.0 (attribution: "MACULA Hebrew Linguistic Datasets,
  Clear Bible, Inc.")

Full terms in [LICENSE.md](LICENSE.md). To cite this work, see
[CITATION.cff](CITATION.cff).

---

## Português

Ontologia do livro de Rute construída sobre a **Basic Formal Ontology (BFO
2020)**, com camada textual modelada via **Information Artifact Ontology
(IAO)**, relações reusadas da **Relation Ontology (RO)** e povoamento a partir
dos datasets linguísticos **MACULA Hebrew** (Clear Bible, CC BY 4.0).

Projeto de aprendizagem em engenharia de ontologias, seguindo as práticas do
ecossistema NCOR/OBO Foundry. Serve também como estudo de caso de modelagem de
domínio bíblico com rigor fundacional.

### Arquitetura em duas camadas

1. **Camada textual** — entidades de informação (IAO): cânon → livro →
   capítulo → versículo → perícope, ancoradas no texto hebraico (Códice de
   Leningrado, via MACULA). Sistemas de versificação tratados como esquemas de
   referência, permitindo múltiplos cânones e traduções como expressões
   distintas da mesma obra.
2. **Camada de referentes** — pessoas, lugares, eventos, papéis e qualidades
   narrados, como continuants e occurrents sob BFO. Ligada à camada textual
   por relações de aboutness (IAO: *is about*).

A ontologia **não** axiomatiza juízos sobre historicidade ou inspiração do
texto; ver [docs/01-premissas.md](docs/01-premissas.md) para o posicionamento
do autor e a justificativa de engenharia dessa separação.

### Estrutura do repositório

```
docs/                          Documentação metodológica (português)
  01-premissas.md              Posicionamento, escopo e decisões derivadas
  02-perguntas-competencia.md  Perguntas de competência
  03-decisoes-modelagem.md     Registro de decisões (ADR)
  04-fontes-dados.md           Fontes, licenças e proveniência
  en/                          Versões em inglês dos documentos acima
src/ontology/                  Arquivos OWL/TTL (edição no Protégé)
src/scripts/                   Extração MACULA -> RDF (Python)
src/sparql/                    Perguntas de competência como consultas
data/raw/                      Dados MACULA baixados (não versionados)
data/processed/                Artefatos intermediários
```

### Roteiro (fases)

- [ ] **F1** Perguntas de competência redigidas e revisadas
- [ ] **F2** Análise informal do domínio (planilha de termos classificados em BFO)
- [ ] **F3** Definições aristotélicas + hierarquia + relações (papel)
- [ ] **F4** Formalização no Protégé; indivíduos do cap. 1 à mão; reasoner limpo
- [ ] **F5** Povoamento automatizado dos caps. 1–4 via MACULA
- [ ] **F6** Validação SPARQL das perguntas de competência + memória de decisões

### Dependências

- [Protégé](https://protege.stanford.edu/) 5.6+
- [BFO 2020](https://github.com/BFO-ontology/BFO-2020) (importada)
- Termos de [IAO](https://github.com/information-artifact-ontology/IAO) e
  relações de [RO](https://github.com/oborel/obo-relations) (reusadas por IRI)
- Python 3.10+ com `rdflib` (scripts)
- Dados: [macula-hebrew](https://github.com/Clear-Bible/macula-hebrew)
  (arquivos `WLC/lowfat/08-Rut-00{1..4}-lowfat.xml`)

### Política de idiomas (resumo da ADR-005)

- IRIs neutros: `RUTH_NNNNNNN` (padrão OBO), nunca palavras de um idioma.
- Toda entidade nomeada exige `rdfs:label` e definição (IAO:0000115) em
  `@en` **e** `@pt` antes de entrar na ontologia — sem exceções.
- Inglês é canônico em divergências de tradução.
- Documentação mantida nos dois idiomas: `docs/` contém os originais em
  português e `docs/en/` as versões em inglês. Ambos são atualizados no mesmo
  commit.

Contribuições e críticas são bem-vindas em qualquer um dos dois idiomas.

### Licenças

- Ontologia e documentação: CC BY 4.0
- Código: MIT
- Dados MACULA: CC BY 4.0 (atribuição: "MACULA Hebrew Linguistic Datasets,
  Clear Bible, Inc.")

Texto completo em [LICENSE.md](LICENSE.md). Para citar este trabalho, ver
[CITATION.cff](CITATION.cff).
