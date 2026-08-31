# Ruth BFO Ontology (Ontologia de Rute baseada em BFO)

**EN** — An ontology of the Book of Ruth built on **Basic Formal Ontology
(BFO 2020)**, with a textual layer modeled via the **Information Artifact
Ontology (IAO)**, relations reused from the **Relation Ontology (RO)**, and
population from the **MACULA Hebrew** linguistic datasets (Clear Bible,
CC BY 4.0). A learning project in ontology engineering following NCOR/OBO
Foundry practices, and a case study in modeling the biblical domain with
foundational rigor. All classes, relations, and named individuals carry
labels and definitions in both English (@en) and Portuguese (@pt); IRIs are
language-neutral (`RUTH_NNNNNNN`). Methodological documents are currently in
Portuguese with English versions planned (see ADR-005 in
`docs/03-decisoes-modelagem.md`). Contributions and criticism are welcome in
either language.

---

**PT** — Ontologia do livro de Rute construída sobre a **Basic Formal Ontology (BFO 2020)**,
com camada textual modelada via **Information Artifact Ontology (IAO)**, relações
reusadas da **Relation Ontology (RO)** e povoamento a partir dos datasets
linguísticos **MACULA Hebrew** (Clear Bible, CC BY 4.0).

Projeto de aprendizagem em engenharia de ontologias, seguindo as práticas do
ecossistema NCOR/OBO Foundry. Serve também como estudo de caso de modelagem de
domínio bíblico com rigor fundacional.

## Arquitetura em duas camadas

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

## Estrutura do repositório

```
docs/                     Documentação metodológica
  01-premissas.md         Posicionamento, escopo e decisões derivadas
  02-perguntas-competencia.md
  03-decisoes-modelagem.md  Registro de decisões (ADR)
  04-fontes-dados.md      Fontes, licenças e proveniência
src/ontology/             Arquivos OWL/TTL (edição no Protégé)
src/scripts/              Extração MACULA -> RDF (Python)
src/sparql/               Perguntas de competência como consultas
data/raw/                 Dados MACULA baixados (não versionados)
data/processed/           Artefatos intermediários
```

## Roteiro (fases)

- [ ] **F1** Perguntas de competência redigidas e revisadas
- [ ] **F2** Análise informal do domínio (planilha de termos classificados em BFO)
- [ ] **F3** Definições aristotélicas + hierarquia + relações (papel)
- [ ] **F4** Formalização no Protégé; indivíduos do cap. 1 à mão; reasoner limpo
- [ ] **F5** Povoamento automatizado dos caps. 1–4 via MACULA
- [ ] **F6** Validação SPARQL das perguntas de competência + memória de decisões

## Dependências

- [Protégé](https://protege.stanford.edu/) 5.6+
- [BFO 2020](https://github.com/BFO-ontology/BFO-2020) (importada)
- Termos de [IAO](https://github.com/information-artifact-ontology/IAO) e
  relações de [RO](https://github.com/oborel/obo-relations) (reusadas por IRI)
- Python 3.10+ com `rdflib` (scripts)
- Dados: [macula-hebrew](https://github.com/Clear-Bible/macula-hebrew)
  (arquivos `WLC/lowfat/08-Rut-00{1..4}-lowfat.xml`)

## Política de idiomas (resumo da ADR-005)

- IRIs neutros: `RUTH_NNNNNNN` (padrão OBO), nunca palavras de um idioma.
- Toda entidade nomeada exige `rdfs:label` e definição (IAO:0000115) em
  `@en` **e** `@pt` antes de entrar na ontologia — sem exceções.
- Inglês é canônico em divergências de tradução.

## Licenças

- Ontologia e documentação: CC BY 4.0
- Código: MIT
- Dados MACULA: CC BY 4.0 (atribuição: "MACULA Hebrew Linguistic Datasets,
  Clear Bible, Inc.", conforme LICENSE do repositório de origem)

Texto completo e regras de atribuição em [LICENSE.md](LICENSE.md).
Para citar este trabalho, ver [CITATION.cff](CITATION.cff).
