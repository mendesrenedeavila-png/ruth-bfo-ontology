# Architecture decision records (ADR)

> English version of `docs/03-decisoes-modelagem.md`. Both files are updated in
> the same commit.

Format: context → options considered → decision → consequences. A recorded
decision may be reversed; what matters is that the record exists.

---

## ADR-001 — Confessional premises are not encoded as OWL axioms

- **Status:** accepted
- **Context:** the author holds confessional commitments regarding the
  inspiration and inerrancy of the text, and has made an explicit
  methodological commitment to keep them away from the ontological artifact
  (premise 3 in `01-premises.md`).
- **Options:** (a) axiomatize historicity/inspiration; (b) declare them as a
  stated position and keep the core neutral.
- **Decision:** (b). Full rationale in `01-premises.md`.
- **Consequences:** a reusable core; assertions of historicity, if ever
  desired, will live in a separate and explicit module, never implicitly in the
  core.

## ADR-002 — Two layers: textual entities vs. referents

- **Status:** accepted
- **Context:** biblical datasets routinely collapse text and referent ("David"
  as word, as character, and as historical figure in a single node).
- **Decision:** a textual layer (IAO, generically dependent continuants) linked
  by *is about* to a referent layer (BFO continuants and occurrents).
- **Consequences:** supports multiple expressions (translations, a future
  Septuagint module) and quoted speech; cost: more classes and more
  individuals.

## ADR-003 — Versification as a reference scheme, not a property of the text

- **Status:** accepted
- **Context:** versification diverges across traditions (MT vs. LXX vs. modern
  translations).
- **Decision:** identifiers such as "Ruth 1:16 (MT)" belong to reference
  schemes that point to textual segments.
- **Consequences:** divergent numbering becomes data rather than conflict.

## ADR-005 — Language policy: neutral artifact, EN + PT annotations

- **Status:** accepted (amended by ADR-006)
- **Context:** the project should be useful to as many people as possible; the
  author works in Portuguese while the international ecosystem (NCOR/OBO)
  operates in English.
- **Options:** (a) human-readable IRIs in one language; (b) classes duplicated
  per language; (c) opaque numeric IRIs + multilingual annotations.
- **Decision:** (c), following OBO practice: IRIs in the pattern
  `RUTH_NNNNNNN`; `rdfs:label` and textual definition (IAO:0000115) mandatory
  in English (@en) and Portuguese (@pt) for every named class, relation, and
  individual. English is canonical where translations diverge, since it is the
  language of review for the wider community.
- **Consequences:** adding further languages costs only annotation
  translation; every class is born with two mandatory annotations (extra
  discipline); tools such as Protégé display the user's preferred language.

## ADR-006 — Documentation maintained in both languages from the start

- **Status:** accepted (amends ADR-005)
- **Context:** ADR-005 originally deferred full English documentation until
  after phase F6, to avoid keeping two moving targets in sync. The author chose
  instead to make the documentation fully bilingual immediately, to maximize
  reach.
- **Decision:** Portuguese originals in `docs/`, English versions in
  `docs/en/`, with a bilingual README. **Both versions must be updated in the
  same commit.**
- **Consequences:** wider reach and earlier reviewability by the international
  community; cost: every documentation change is done twice, with a standing
  risk of divergence if the same-commit rule is not observed. Should the two
  versions drift in practice, this ADR should be revisited rather than left
  silently violated.

## ADR-004 — (next hard decision: record it here)

Candidates already identified in the preliminary analysis:

- Famine (Ruth 1:1): a process, a disposition, or a quality of the region?
- Widowhood: role or quality? (BFO treats roles as optional and contextual,
  qualities as inherent — which captures the case better?)
- Marriage: the event (occurrent) and/or the resulting bond (relational
  quality? generically dependent continuant?)
- The status of the referent "God" and of narrated divine actions — to be
  decided using "modeling the unreal" techniques without compromising the
  neutrality of the core (note: neutrality is not denial; the task is to model
  what the text narrates, with aboutness made explicit).
