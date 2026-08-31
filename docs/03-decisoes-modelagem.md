# Registro de decisões de modelagem (ADR)

> Versão em inglês: [`en/03-modeling-decisions.md`](en/03-modeling-decisions.md). Ambos os arquivos são atualizados no mesmo commit.

Formato: contexto → opções consideradas → decisão → consequências.
Uma decisão registrada pode ser revertida; o registro é o que importa.

---

## ADR-001 — Premissas confessionais não entram como axiomas OWL

- **Status:** aceita
- **Contexto:** o autor possui compromissos confessionais sobre inspiração e
  inerrância do texto, e assumiu o compromisso metodológico explícito de
  mantê-los afastados do artefato ontológico (premissa 3 em
  `01-premissas.md`).
- **Opções:** (a) axiomatizar historicidade/inspiração; (b) declarar como
  posicionamento e manter núcleo neutro.
- **Decisão:** (b). Ver justificativa completa em `01-premissas.md`.
- **Consequências:** núcleo reusável; asserções de historicidade, se desejadas,
  entrarão em módulo separado e explícito, nunca implícitas no núcleo.

## ADR-002 — Duas camadas: entidades textuais vs. referentes

- **Status:** aceita
- **Contexto:** dados bíblicos colapsam rotineiramente texto e referente
  ("Davi" como palavra, personagem e figura histórica num nó só).
- **Decisão:** camada textual (IAO, generically dependent continuants) ligada
  por *is about* à camada de referentes (continuants/occurrents BFO).
- **Consequências:** suporta múltiplas expressões (traduções, LXX futura) e
  discurso citado; custo: mais classes e mais indivíduos.

## ADR-003 — Versificação como esquema de referência, não propriedade do texto

- **Status:** aceita
- **Contexto:** versificações divergem entre tradições (MT vs. LXX vs.
  traduções modernas).
- **Decisão:** identificadores como "Rt 1:16 (MT)" pertencem a esquemas de
  referência que apontam para segmentos textuais.
- **Consequências:** numerações divergentes viram dado, não conflito.

## ADR-004 — (próxima decisão difícil: registrar aqui)

Candidatas já identificadas na análise preliminar:
- "Fome" (Rt 1:1): processo, disposição ou qualidade da região?
- "Viuvez": role ou quality? (BFO trata roles como opcionais/contextuais;
  qualities como inerentes — qual captura melhor o caso?)
- Casamento: o evento (occurrent) e/ou o vínculo resultante (relational
  quality / generically dependent?)
- Estatuto do referente "Deus" e de ações divinas narradas — decisão a tomar
  com as técnicas de "modeling the unreal" sem comprometer a neutralidade do
  núcleo (nota: neutralidade ≠ negação; trata-se de modelar o que o texto
  narra, com aboutness explícita).

## ADR-005 — Política de idiomas: artefato neutro, anotações EN + PT

- **Status:** aceita (emendada pela ADR-006)
- **Contexto:** o projeto deve ser útil ao maior número de pessoas; o autor
  trabalha em português e o ecossistema internacional (NCOR/OBO) opera em
  inglês.
- **Opções:** (a) IRIs legíveis em um idioma; (b) classes duplicadas por
  idioma; (c) IRIs numéricos opacos + anotações multilíngues.
- **Decisão:** (c), seguindo a prática OBO: IRIs no padrão
  `RUTH_NNNNNNN`; `rdfs:label` e definição textual (IAO:0000115)
  obrigatórios em inglês (@en) e português (@pt) para toda classe, relação e
  indivíduo nomeado. Inglês é o idioma canônico em caso de divergência de
  tradução, por ser o idioma de revisão da comunidade ampla.
- **Consequências:** adicionar novos idiomas custa apenas tradução de
  anotações; toda classe nasce com duas anotações mínimas (disciplina extra);
  ferramentas como Protégé exibem o idioma preferido do usuário.
- **Documentação:** ver ADR-006 (esta previsão foi emendada).

## ADR-006 — Documentação mantida nos dois idiomas desde o início

- **Status:** aceita (emenda a ADR-005)
- **Contexto:** a ADR-005 originalmente adiava a documentação integral em
  inglês para depois da F6, para evitar manter dois alvos móveis sincronizados.
  O autor optou por tornar a documentação bilíngue desde já, para maximizar
  alcance.
- **Decisão:** originais em português em `docs/`, versões em inglês em
  `docs/en/`, com README bilíngue. **As duas versões devem ser atualizadas no
  mesmo commit.**
- **Consequências:** maior alcance e revisibilidade antecipada pela comunidade
  internacional; custo: toda alteração de documentação é feita duas vezes, com
  risco permanente de divergência se a regra do mesmo commit não for observada.
  Se as versões divergirem na prática, esta ADR deve ser revista em vez de
  silenciosamente violada.
