# Memória do projeto

## Visão geral

Este repositório consolida e enriquece rankings de filmes e séries de seis
plataformas de streaming para análise no Power BI. A base parte de snapshots do
W2TCH Pulse obtidos no Kaggle, combina metadados externos e gera arquivos
tabulares preparados para consumo analítico.

Plataformas cobertas: Apple TV, Disney+, HBO Max, Hulu, Netflix e Prime Video.

Estado verificado em 11/12/2026:

- os seis arquivos brutos registram a data de 26/11/2026 e possuem 200 linhas
  cada;
- a base consolidada e as saídas do Power BI possuem 1.200 registros;
- os dois notebooks estão versionados com execuções salvas e sem erros salvos;
- a saída do Power BI inclui países em português e inglês, além do país
  principal em ambos os idiomas;
- há um relatório Power BI em `reports/pbix/top_100_movies_tv_report.pbix`;
- não há suíte de testes automatizados nem pipeline de CI no repositório.

## Fluxo de dados

1. `notebooks/preprocessed.ipynb` baixa os seis datasets com `kagglehub` e move
   os CSVs encontrados para `data/raw/` quando ainda não existem no destino.
2. O notebook concatena os dados, traduz campos selecionados e padroniza tipos.
3. A OMDb é consultada de forma exploratória para até dez IMDb IDs válidos; o
   enriquecimento principal da base consolidada é feito pela API do TMDB.
4. As respostas do TMDB são mantidas em cache apenas na memória do kernel. IDs
   repetidos entre plataformas resultam em uma única consulta por obra e tipo.
5. Os países retornados em português são convertidos para uma lista em inglês
   com `pycountry`, catálogos `gettext` e `googletrans`, gerando `paises_en`.
6. Existe um complemento manual pontual para a obra `Lanterns`, localizada pelo
   `tmdb_id` 342122 e preenchida apenas nos campos vazios. Essa exceção e sua
   fonte devem ser auditadas se os dados forem atualizados.
7. O resultado enriquecido é salvo em
   `data/processed/df_enriquecido.csv`.
8. `notebooks/to_powerbi.ipynb` ajusta datas, números, listas e colunas, cria
   `pais_principal`, `pais_principal_en` e `genero_principal`, e exporta
   `df_powerbi.csv` e `df_powerbi.xlsx`.
9. O arquivo PBIX consome os dados preparados; sua edição e validação são feitas
   no Power BI Desktop.

## Estrutura e arquivos principais

| Caminho | Papel |
| --- | --- |
| `data/raw/` | Snapshots originais W2TCH das seis plataformas. |
| `data/processed/df_enriquecido.csv` | Base consolidada após enriquecimento. |
| `data/processed/df_powerbi.csv` | Saída textual preparada para o Power BI. |
| `data/processed/df_powerbi.xlsx` | Saída Excel preparada para o Power BI. |
| `data/processed/plataformas_processado.csv` | Derivado intermediário de processamento anterior. |
| `data/processed/titulos_pt_parciais.csv` | Lista parcial de títulos em português. |
| `notebooks/preprocessed.ipynb` | Coleta, consolidação e enriquecimento. |
| `notebooks/to_powerbi.ipynb` | Transformação e exportação para BI. |
| `reports/pbix/top_100_movies_tv_report.pbix` | Relatório Power BI. |
| `reports/assets/molde_pagina_1_streaming.png` | Fundo 16:9 da página de panorama executivo. |
| `reports/assets/molde_pagina_2_competicao_alcance_v3.png` | Fundo 16:9 da página de competição e alcance, com quatro painéis de mesma altura. |
| `reports/assets/molde_pagina_3_perfil_editorial_v3.png` | Fundo 16:9 da página de perfil editorial, com quatro painéis de mesma altura. |
| `reports/assets/molde_pagina_4_qualidade_desempenho.png` | Fundo 16:9 da página de qualidade, popularidade e desempenho. |
| `reports/assets/molde_pagina_5_catalogo_detalhado.png` | Fundo 16:9 da página de drill-through com os detalhes de uma obra. |
| `docs/md/ideia_relatorio_power_bi.md` | Especificação de páginas, KPIs, modelo e medidas DAX para o relatório. |
| `scripts/criar_estrutura.py` | Gerador interativo de estrutura para novos projetos; não integra o pipeline de dados. |
| `requirements.txt` | Dependências Python fixadas ou limitadas por versão. |
| `.env.example` | Nomes das variáveis de ambiente, sem valores reais. |

`reports/assets/` contém os fundos visuais do Power BI. `reports/pdf/` e
`scripts/data/` permanecem reservados para uso futuro e atualmente não contêm
arquivos versionados.

## Tecnologias e integrações

- Python e Pandas para processamento;
- Jupyter/IPykernel para execução dos notebooks;
- KaggleHub para obtenção dos datasets W2TCH Pulse;
- Requests, OMDb e TMDB para consultas externas;
- Babel para traduzir nomes de idiomas e países;
- PyCountry, catálogos Gettext e Googletrans para gerar nomes de países em
  inglês;
- OpenPyXL para exportação XLSX;
- Power BI Desktop para o relatório final.

As dependências declaradas também incluem Plotly, Kaleido, Docling e Markdown,
mas não foi identificado uso delas no pipeline versionado atual.

## Ambiente e configuração

Use o ambiente virtual `venv` na raiz do projeto. No Windows/PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

O ambiente já existia na inspeção de 09/12/2026. O README ainda exemplifica
`.venv`; padronizar essa divergência em uma alteração futura evitará dois
ambientes locais para o mesmo projeto.

Crie `.env` a partir de `.env.example` e configure, sem versionar os valores:

```env
OMDB_API_KEY=
TMDB_TOKEN=
```

O `.gitignore` já exclui `.env`, `venv/` e `.venv/`.

## Execução

Os notebooks usam caminhos relativos como `../data/...`; portanto, devem ser
abertos e executados tendo `notebooks/` como diretório de trabalho e usando o
kernel do `venv`.

Ordem obrigatória:

1. executar integralmente `notebooks/preprocessed.ipynb`;
2. conferir a geração de `data/processed/df_enriquecido.csv`;
3. executar integralmente `notebooks/to_powerbi.ipynb`;
4. conferir `df_powerbi.csv` e `df_powerbi.xlsx`;
5. atualizar e revisar visualmente o PBIX no Power BI Desktop.

A primeira etapa exige internet, acesso ao Kaggle e credenciais válidas para as
APIs. Reexecutar o download merece cuidado: a função `transfer_files` usa
`Path.replace`, ou seja, move os arquivos do diretório retornado pelo KaggleHub
em vez de copiá-los.

## Convenções e decisões observadas

- Dados brutos ficam em `data/raw/`; derivados ficam em `data/processed/`.
- Filmes e séries são representados em português como `filme` e `série`.
- Países, idiomas e títulos enriquecidos priorizam a localização `pt-BR` do
  TMDB/Babel.
- `paises_en` e `pais_principal_en` preservam nomes em inglês para geocodificação
  e visuais de mapa, sem substituir os campos em português.
- O merge do enriquecimento usa a chave composta `tmdb_id` + `tipo_midia` e
  valida a cardinalidade `many_to_one`.
- O CSV para Power BI usa vírgula decimal armazenada como texto em campos
  selecionados e data no formato `dd/mm/aaaa`.
- Commits recentes seguem Conventional Commits em português, com escopos como
  `dados`, `powerbi`, `config` e `estrutura`.
- Credenciais reais nunca devem entrar em notebooks, documentação, backups ou
  commits.

## Limitações e riscos conhecidos

- Os dados são um snapshot, não o catálogo completo ou um ranking em tempo
  real; atualizações das fontes podem alterar os resultados.
- A cobertura depende da presença e validade dos IDs IMDb/TMDB e da resposta
  das APIs externas.
- O cache das APIs não persiste entre reinicializações do kernel.
- A tradução de países usa um serviço externo e execução assíncrona no Jupyter;
  indisponibilidade, bloqueio ou mudança do serviço pode impedir a regeneração.
- O complemento manual de `Lanterns` mistura dados externos ao fluxo automático
  e precisa manter fonte e critérios verificáveis.
- Não há validações automatizadas de esquema, contagem, duplicidade, nulidade ou
  regressão dos dados.
- A inspeção estrutural dos notebooks não substitui a reexecução completa das
  APIs nem a validação visual e funcional do PBIX.

## Histórico

### 09/12/2026

- Criado este `codex.md` a partir do estado real do repositório, dos notebooks,
  dados versionados, dependências e histórico Git.
- Documentados o pipeline, os comandos de ambiente, as integrações, os
  artefatos, as decisões observadas e os riscos conhecidos.
- Adicionada em `docs/md/ideia_relatorio_power_bi.md` uma proposta de relatório
  com narrativa analítica, páginas, preparação dos dados e medidas DAX.
- Atualizada a especificação da Página 1 conforme os visuais implementados e
  adicionados os fundos temáticos das Páginas 1 e 2 em `reports/assets/`.
- Padronizados no plano do relatório os títulos gerais, títulos dos visuais e
  subtítulos interpretativos das cinco páginas.

### 10/12/2026

- Reduzida a Página 3 para quatro visuais legíveis: décadas, gêneros, mapa de
  países e idiomas; o fundo `molde_pagina_3_perfil_editorial_v3.png` usa quatro
  painéis de mesma altura.
- Ajustado o fundo da Página 2 para uma grade 2×2 com os quatro painéis de
  visuais na mesma altura.

### 11/12/2026

- Adicionado o fundo da Página 4, com duas dispersões, distribuição de notas e
  tabela de divergências em quatro painéis de mesma altura.
- Atualizados os notebooks e artefatos processados para gerar nomes de países em
  inglês, incluindo `paises_en` e `pais_principal_en`, e corrigido o complemento
  manual de `Lanterns` para usar o `tmdb_id`.
- Corrigido o nome da dependência `googletrans` e substituído `eval` por
  `ast.literal_eval` na conversão segura das listas exportadas.
- Adicionado o fundo da Página 5, organizado para título dinâmico, quatro KPIs,
  sinopse, atributos e presença da obra por plataforma.
