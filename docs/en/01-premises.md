# Premises and stated position

> English version of `docs/01-premissas.md`. Both files are updated in the same
> commit; in case of divergence, the Portuguese original was written first, but
> English is canonical for ontology labels and definitions (see ADR-005).

## The author's confessional position

1. The author believes that the Bible is the Word of God and that, being the
   Word of an eternal and perfect God, it is perfect and inerrant.
2. The author believes that the 66 books of the Protestant Christian Bible are
   inspired by God and that, although written by fallible men, their content is
   perfect and open to historical investigation.
3. **Methodological commitment:** even holding these beliefs, the ontology must
   be verifiable, and the author's confessional premises are to be kept as far
   as possible outside the ontology itself.

Items 1–2 motivate the project and inform decisions of scope; item 3 governs
how the artifact is built. Both are declared openly, as a matter of
intellectual honesty.

## Why the premises are not encoded as OWL axioms

An engineering decision, also recorded in `03-modeling-decisions.md` (ADR-001):

- **Formalizability.** Inerrancy and inspiration are judgments *about* the
  text, not structures *of* the domain that can be represented in description
  logic. An axiom that a reasoner can neither use nor violate adds nothing to
  the model.
- **Aboutness is not assertion.** The ontology distinguishes textual entities
  (verses, expressions) from narrated referents (persons, events, places) and
  links them by aboutness relations. This distinction is neutral: it works for
  the confessional reader and for the secular scholar alike, and it preserves
  the ability to model content the text itself presents as non-factual
  (parables, dreams, quoted speech).
- **Reuse.** Following OBO Foundry practice, the core stays neutral so that it
  can be reused and criticized by the wider community. By analogy, biomedical
  ontologies presuppose but do not axiomatize their background methodological
  commitments.
- **Historical corroboration is empirical work.** The ontology can *structure*
  evidence — for instance, by linking referents to external archaeological or
  geographical data — but it does not constitute proof.

**Practical test derived from premise 3:** for every modeling decision, ask
whether a researcher who does not share premises 1–2 could still use and verify
the artifact without accepting anything on faith. Where the answer is no, the
decision is not forbidden, but it must be recorded as an explicit ADR, never
made silently.

## Scope decisions derived from the premises

- **Reference canon:** the 66 books of the Protestant canon define the
  project's default reference system.
- **Open architecture:** classes and reference schemes are designed without
  assuming a single canon or a single versification, allowing future extension
  (Septuagint, deuterocanonical books, translations) as additional expressions.
- **Base text:** the Hebrew text of the Leningrad Codex (via MACULA) for Ruth.
