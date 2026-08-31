# Fontes de dados e proveniência

> Versão em inglês: [`en/04-data-sources.md`](en/04-data-sources.md). Ambos os arquivos são atualizados no mesmo commit.

| Fonte | Uso | Licença | Observações |
|-------|-----|---------|-------------|
| MACULA Hebrew (Clear Bible) | Texto WLC, morfologia, papéis semânticos, referentes de participantes, sentidos SDBH | CC BY 4.0 | Arquivos `WLC/lowfat/08-Rut-001..004-lowfat.xml`; atribuição obrigatória |
| BFO 2020 | Ontologia fundacional (import) | CC BY 4.0 | IRI oficial; não modificar |
| IAO | Camada textual (termos reusados) | CC BY 4.0 | Reuso por IRI (MIREOT), não import completo |
| RO (Relation Ontology) | Relações (participates in, located in, has role, is about via IAO) | CC0 | Reuso por IRI |

## Regras de proveniência

- Todo indivíduo gerado por script recebe anotação de origem (arquivo MACULA e
  `ref` de onde foi extraído).
- Indivíduos criados manualmente (F4) são anotados como tal.
- `data/raw/` não é versionado (arquivos MACULA são baixados via script ou
  manualmente); apenas instruções de obtenção ficam no repositório.

## Download dos dados

```bash
BASE=https://raw.githubusercontent.com/Clear-Bible/macula-hebrew/main/WLC/lowfat
for i in 001 002 003 004; do
  curl -sL "$BASE/08-Rut-$i-lowfat.xml" -o data/raw/08-Rut-$i-lowfat.xml
done
```
