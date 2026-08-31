# Premissas e posicionamento

> Versão em inglês: [`en/01-premises.md`](en/01-premises.md). Ambos os arquivos são atualizados no mesmo commit.

## Posicionamento confessional do autor

1. O autor crê que a Bíblia é a Palavra de Deus e que, por ser a Palavra de um
   Deus eterno e perfeito, é perfeita e inerrante.
2. O autor crê que os 66 livros da Bíblia cristã protestante são inspirados por
   Deus e que, mesmo escritos por homens falhos, seu conteúdo é perfeito e
   passível de investigação histórica.
3. **Compromisso metodológico:** mesmo crendo assim, a ontologia deve ser
   verificável e, tanto quanto possível, as premissas confessionais do autor
   se manterão afastadas da ontologia.

O posicionamento (1–2) motiva o projeto e orienta decisões de escopo; o
compromisso metodológico (3) governa a construção do artefato. Ambos são
declarados abertamente por honestidade intelectual.

## Por que as premissas não entram como axiomas OWL

Decisão de engenharia, registrada também em `03-decisoes-modelagem.md` (ADR-001):

- **Formalizabilidade.** Inerrância e inspiração são juízos sobre o texto, não
  estruturas do domínio representável em lógica de descrição. Axiomas que um
  reasoner não pode usar nem violar não agregam ao modelo.
- **Separação aboutness/asserção.** A ontologia distingue entidades textuais
  (versículos, expressões) de referentes narrados (pessoas, eventos, lugares) e
  os liga por relações de aboutness. Essa distinção é neutra: funciona para o
  leitor confessional e para o pesquisador secular, e preserva a capacidade de
  modelar conteúdo que o próprio texto apresenta como não-factual (parábolas,
  sonhos, discurso citado).
- **Reuso.** Seguindo a prática OBO Foundry, o núcleo permanece neutro para
  maximizar reuso e crítica pela comunidade. Analogia: ontologias biomédicas
  pressupõem, mas não axiomatizam, seus compromissos metodológicos de fundo.
- **Comprovação histórica é trabalho empírico.** A ontologia pode estruturar
  evidências (ligando referentes a dados externos), mas não constitui prova.

## Decisões de escopo derivadas das premissas

- **Cânon de referência:** os 66 livros do cânon protestante definem o sistema
  de referência padrão do projeto.
- **Arquitetura aberta:** classes e esquemas de referência são desenhados sem
  assumir cânon único nem versificação única, permitindo extensão futura
  (Septuaginta, deuterocanônicos, traduções) como expressões adicionais.
- **Texto-base:** hebraico do Códice de Leningrado (via MACULA) para Rute.
