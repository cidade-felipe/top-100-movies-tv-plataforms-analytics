# Proposta de relatório Power BI — Top 100 Streaming

## 1. Conceito do relatório

### Nome sugerido

**Streaming Pulse: alcance, relevância e perfil dos rankings**

### Objetivo

Transformar o snapshot dos rankings W2TCH em uma leitura comparativa das seis
plataformas, respondendo a quatro perguntas:

1. Quais plataformas concentram os conteúdos mais bem posicionados no ranking
   global Pulse?
2. Quais títulos aparecem em mais de uma plataforma e quais são exclusivos?
3. Como gênero, país, idioma, ano e tipo de mídia diferenciam os rankings?
4. Qual é a relação entre relevância no Pulse, avaliação, votos e popularidade
   no TMDB?

### Público principal

- equipes de inteligência de mercado e conteúdo;
- profissionais de streaming, mídia e entretenimento;
- analistas interessados no posicionamento relativo das plataformas.

### Limite analítico essencial

A base `df_powerbi.csv` contém um único snapshot com 1.200 linhas: 100 filmes e
100 séries para cada uma das seis plataformas. A data de observação do ranking
foi removida no processamento. Portanto, o relatório deve analisar o estado do
ranking, e não apresentar crescimento, queda ou evolução histórica.

Também não se deve comparar plataformas pela quantidade bruta de linhas: cada
plataforma possui exatamente 200 registros por construção. A comparação deve
usar posição e pontuação Pulse, perfil do conteúdo, alcance entre plataformas e
metadados TMDB.

## 2. Base e grão

### Fonte principal

`data/processed/df_powerbi.csv`

### Grão da tabela

Uma linha representa a presença de uma obra em uma plataforma para um tipo de
mídia e uma posição no ranking.

Uma mesma obra pode gerar várias linhas quando aparece em mais de uma
plataforma. Por isso:

- `COUNTROWS` mede presenças no ranking;
- `DISTINCTCOUNT` da chave da obra mede títulos distintos;
- nenhuma das duas métricas deve ser chamada apenas de “total de conteúdos” sem
  explicitar a definição.

### Perfil observado em 09/12/2026

| Item | Valor |
| --- | ---: |
| Linhas | 1.200 |
| Plataformas | 6 |
| Filmes | 600 |
| Séries | 600 |
| Títulos originais distintos | 1.063 |
| Período de lançamento | 1939–2026 |
| Posição na plataforma | 1–100 |
| Posição global Pulse | 1–92.591 |
| Notas TMDB ausentes | 6 |
| Sinopses ausentes | 30 |

## 3. Preparação recomendada no Power Query

Renomear a consulta importada para `FatoRanking`.

### Tipos de dados

| Colunas | Tipo recomendado |
| --- | --- |
| `plataforma`, `tipo_midia`, títulos, gêneros, países, sinopse, idioma | Texto |
| `rank_plataforma`, `rank_pulse`, `ano`, `votos_tmdb` | Número inteiro |
| `duracao_filme_min`, `temporadas`, `episodios` | Número inteiro anulável |
| `pontuacao_pulse`, `nota_tmdb`, `popularidade_tmdb` | Número decimal |
| `data_estreia` | Data |

Para as colunas decimais e para `data_estreia`, usar **Alterar tipo usando
localidade → Português (Brasil)**. O CSV armazena decimais com vírgula e datas
como `dd/mm/aaaa`; uma conversão com localidade incorreta distorce os valores.

### Colunas calculadas

Criar uma chave mais segura que o título isolado, pois remakes ou obras com o
mesmo nome podem existir:

```DAX
ChaveConteudo =
COMBINEVALUES(
    "|",
    FatoRanking[titulo],
    FatoRanking[ano],
    FatoRanking[tipo_midia]
)
```

Criar uma dimensão de década para segmentação:

```DAX
Decada =
FORMAT(INT(FatoRanking[ano] / 10) * 10, "0") & "s"
```

Criar uma faixa de posição global que ajude a interpretar o `rank_pulse`:

```DAX
FaixaRankPulse =
SWITCH(
    TRUE(),
    FatoRanking[rank_pulse] <= 10, "Top 10",
    FatoRanking[rank_pulse] <= 50, "11–50",
    FatoRanking[rank_pulse] <= 100, "51–100",
    FatoRanking[rank_pulse] <= 500, "101–500",
    FatoRanking[rank_pulse] <= 1000, "501–1.000",
    "Acima de 1.000"
)
```

Usar uma coluna numérica auxiliar para ordenar `FaixaRankPulse` na sequência
correta.

## 4. Modelo de dados

Para a primeira versão, uma tabela única `FatoRanking` é suficiente e reduz o
risco de relacionamentos ambíguos.

Se o relatório crescer, criar:

- `DimData`, relacionada a `FatoRanking[data_estreia]`;
- `DimPlataforma`, com uma linha por plataforma e atributos visuais;
- dimensões de gênero e país somente depois de normalizar as listas completas.

`genero_principal` e `pais_principal` são adequados para uma primeira leitura,
mas não representam todos os gêneros e países associados à obra. Não criar uma
relação muitos-para-muitos diretamente a partir das strings de `generos` ou
`paises`.

## 5. Medidas DAX

As fórmulas abaixo pressupõem a tabela com o nome `FatoRanking` e as colunas
numéricas já tipadas corretamente. Em instalações que usam `;` como separador
DAX, substituir as vírgulas que separam argumentos por ponto e vírgula.

### 5.1 Volume e alcance

```DAX
Presencas no Ranking =
COUNTROWS(FatoRanking)
```

```DAX
Titulos Distintos =
DISTINCTCOUNT(FatoRanking[ChaveConteudo])
```

```DAX
Plataformas no Contexto =
DISTINCTCOUNT(FatoRanking[plataforma])
```

Conta, entre os títulos visíveis no contexto atual, quantos aparecem em duas ou
mais plataformas na base. O `REMOVEFILTERS` garante que a contagem de
plataformas da obra não seja artificialmente reduzida pelo segmentador de
plataforma.

```DAX
Titulos Multiplataforma =
VAR TitulosVisiveis =
    VALUES(FatoRanking[ChaveConteudo])
RETURN
    COUNTROWS(
        FILTER(
            TitulosVisiveis,
            CALCULATE(
                DISTINCTCOUNT(FatoRanking[plataforma]),
                REMOVEFILTERS(FatoRanking[plataforma])
            ) >= 2
        )
    )
```

```DAX
Titulos Exclusivos =
VAR TitulosVisiveis =
    VALUES(FatoRanking[ChaveConteudo])
RETURN
    COUNTROWS(
        FILTER(
            TitulosVisiveis,
            CALCULATE(
                DISTINCTCOUNT(FatoRanking[plataforma]),
                REMOVEFILTERS(FatoRanking[plataforma])
            ) = 1
        )
    )
```

```DAX
Percentual Multiplataforma =
DIVIDE([Titulos Multiplataforma], [Titulos Distintos])
```

```DAX
Media de Plataformas por Titulo =
AVERAGEX(
    VALUES(FatoRanking[ChaveConteudo]),
    CALCULATE(DISTINCTCOUNT(FatoRanking[plataforma]))
)
```

### 5.2 Desempenho Pulse

```DAX
Pontuacao Pulse Media =
AVERAGE(FatoRanking[pontuacao_pulse])
```

```DAX
Pontuacao Pulse Mediana =
MEDIAN(FatoRanking[pontuacao_pulse])
```

```DAX
Melhor Posicao Pulse =
MIN(FatoRanking[rank_pulse])
```

```DAX
Posicao Pulse Mediana =
MEDIAN(FatoRanking[rank_pulse])
```

```DAX
Presencas no Top 100 Pulse =
CALCULATE(
    [Presencas no Ranking],
    KEEPFILTERS(FatoRanking[rank_pulse] <= 100)
)
```

```DAX
Percentual no Top 100 Pulse =
DIVIDE([Presencas no Top 100 Pulse], [Presencas no Ranking])
```

```DAX
Titulo de Maior Destaque =
VAR LinhaDestaque =
    TOPN(
        1,
        FatoRanking,
        FatoRanking[rank_pulse], ASC,
        FatoRanking[pontuacao_pulse], DESC,
        FatoRanking[plataforma], ASC
    )
RETURN
    CONCATENATEX(
        LinhaDestaque,
        COALESCE(FatoRanking[titulo_pt_br], FatoRanking[titulo]),
        ", "
    )
```

Evitar usar a média de `rank_plataforma` como KPI comparativo: todas as
combinações de plataforma e tipo contêm as posições de 1 a 100.

### 5.3 Qualidade, engajamento e popularidade TMDB

```DAX
Nota TMDB Media =
AVERAGEX(
    VALUES(FatoRanking[ChaveConteudo]),
    CALCULATE(MAX(FatoRanking[nota_tmdb]))
)
```

```DAX
Nota TMDB Ponderada por Votos =
VAR TitulosValidos =
    FILTER(
        VALUES(FatoRanking[ChaveConteudo]),
        NOT ISBLANK(CALCULATE(MAX(FatoRanking[nota_tmdb])))
            && CALCULATE(MAX(FatoRanking[votos_tmdb])) > 0
    )
RETURN
    DIVIDE(
        SUMX(
            TitulosValidos,
            CALCULATE(MAX(FatoRanking[nota_tmdb]))
                * CALCULATE(MAX(FatoRanking[votos_tmdb]))
        ),
        SUMX(
            TitulosValidos,
            CALCULATE(MAX(FatoRanking[votos_tmdb]))
        )
    )
```

```DAX
Votos TMDB dos Titulos =
SUMX(
    VALUES(FatoRanking[ChaveConteudo]),
    CALCULATE(MAX(FatoRanking[votos_tmdb]))
)
```

```DAX
Popularidade TMDB Media =
AVERAGEX(
    VALUES(FatoRanking[ChaveConteudo]),
    CALCULATE(MAX(FatoRanking[popularidade_tmdb]))
)
```

```DAX
Cobertura Nota TMDB =
VAR TitulosComNota =
    COUNTROWS(
        FILTER(
            VALUES(FatoRanking[ChaveConteudo]),
            NOT ISBLANK(CALCULATE(MAX(FatoRanking[nota_tmdb])))
        )
    )
RETURN
    DIVIDE(TitulosComNota, [Titulos Distintos])
```

```DAX
Cobertura de Sinopse =
VAR TitulosComSinopse =
    COUNTROWS(
        FILTER(
            VALUES(FatoRanking[ChaveConteudo]),
            NOT ISBLANK(CALCULATE(MAX(FatoRanking[sinopse])))
        )
    )
RETURN
    DIVIDE(TitulosComSinopse, [Titulos Distintos])
```

### 5.4 Perfil dos conteúdos

```DAX
Ano Medio de Lancamento =
AVERAGE(FatoRanking[ano])
```

O percentual abaixo usa o maior ano disponível na seleção como referência, em
vez do relógio do computador. Isso deixa a medida coerente com snapshots
históricos.

```DAX
Percentual Lancamentos Ultimos 5 Anos =
VAR AnoReferencia =
    MAXX(ALLSELECTED(FatoRanking), FatoRanking[ano])
VAR TitulosRecentes =
    CALCULATE(
        [Titulos Distintos],
        KEEPFILTERS(FatoRanking[ano] >= AnoReferencia - 4)
    )
RETURN
    DIVIDE(TitulosRecentes, [Titulos Distintos])
```

```DAX
Duracao Media Filmes =
CALCULATE(
    AVERAGE(FatoRanking[duracao_filme_min]),
    FatoRanking[tipo_midia] = "filme"
)
```

```DAX
Temporadas Media Series =
CALCULATE(
    AVERAGE(FatoRanking[temporadas]),
    FatoRanking[tipo_midia] = "série"
)
```

```DAX
Episodios Media Series =
CALCULATE(
    AVERAGE(FatoRanking[episodios]),
    FatoRanking[tipo_midia] = "série"
)
```

### 5.5 Ranking dinâmico para tabelas

```DAX
Rank por Pontuacao Pulse =
RANKX(
    ALLSELECTED(FatoRanking[ChaveConteudo]),
    [Pontuacao Pulse Media],
    ,
    DESC,
    DENSE
)
```

## 6. Páginas propostas

### Página 1 — Panorama executivo

**Pergunta:** qual é o retrato geral do ranking e onde cada plataforma se
destaca?

Fundo visual: `reports/assets/molde_pagina_1_streaming.png`.

#### KPIs

- Títulos distintos;
- pontuação Pulse média;
- percentual no Top 100 Pulse;
- nota TMDB ponderada por votos;
- títulos multiplataforma;
- cobertura de nota TMDB.

#### Visuais

Os visuais abaixo correspondem à versão atual da página. Os títulos técnicos
automáticos do Power BI devem ser substituídos pelos títulos e subtítulos
indicados.

1. **Matriz ranqueada — “Ranking de desempenho das plataformas”**

   - Linhas: `plataforma`.
   - Valores: `Posicao Pulse Mediana`, `Percentual no Top 100 Pulse` e
     `Pontuacao Pulse Media`.
   - Ordenação: posição Pulse mediana crescente, pois valores menores indicam
     melhor colocação.
   - Formatação condicional: posição em escala verde–amarelo–vermelho, com o
     verde no menor valor; percentual no Top 100 e pontuação média com barras de
     dados ou escala de cor, mantendo os números visíveis.
   - Subtítulo: “Posição mediana, presença no Top 100 e pontuação Pulse”.

   Essa matriz substitui o gráfico de bolhas que usava posição Pulse mediana no
   eixo X. A presença de uma plataforma muito distante das demais comprimia a
   escala e dificultava comparar plataformas com resultados próximos.

2. **Dispersão — “Qualidade TMDB × desempenho Pulse”**

   - Eixo X: `Nota TMDB Ponderada por Votos`.
   - Eixo Y: `Pontuacao Pulse Media`.
   - Tamanho: `Percentual no Top 100 Pulse`.
   - Legenda: `plataforma`.
   - Pequenos múltiplos: `tipo_midia`, formando os painéis “Filmes” e “Séries”.
   - Tooltip: posição Pulse mediana, títulos distintos e títulos
     multiplataforma.
   - Subtítulo: “Tamanho da bolha representa a presença no Top 100”.

3. **Colunas 100% empilhadas — “Composição por faixa do ranking Pulse”**

   - Eixo X: `FaixaRankPulse`, ordenada pela coluna numérica auxiliar.
   - Eixo Y/valores: `Presencas no Ranking`.
   - Legenda: `tipo_midia` (`filme` e `série`).
   - Rótulos: percentual de cada tipo dentro da faixa.
   - Subtítulo: “Participação de filmes e séries”.

4. **Barras 100% empilhadas — “Exclusividade por plataforma”**

   - Eixo Y: `plataforma`.
   - Valores: `Titulos Exclusivos` e `Titulos Multiplataforma`.
   - Rótulos: percentuais dentro de cada plataforma.
   - Subtítulo: “Participação de títulos exclusivos e multiplataforma”.

O título geral da página é **“Panorama competitivo do streaming”**.

#### Segmentadores

Plataforma, tipo de mídia, gênero principal e década.

### Página 2 — Competição e alcance

**Pergunta:** quais obras atravessam plataformas e quais ajudam a diferenciá-las?

Fundo visual: `reports/assets/molde_pagina_2_competicao_alcance_v3.png`. O molde
reserva quatro cartões no topo e, abaixo, uma grade 2×2 com os quatro painéis de
visuais na mesma altura. A coluna esquerda é mais larga para acomodar a matriz
de presença e a tabela Top 20.

#### Visuais

O título geral da página é **“Competição e alcance entre plataformas”**.

Os quatro cartões do topo podem usar os títulos **“Títulos
multiplataforma”**, **“Títulos exclusivos”**, **“Média de plataformas por
título”** e **“Plataformas no contexto”**.

1. **Barras por plataforma — “Onde estão os títulos exclusivos?”**

   - Subtítulo: “Participação de obras exclusivas e multiplataforma”.
   - Valores: `Titulos Exclusivos` e `Titulos Multiplataforma`.
   - Categoria: `plataforma`.

2. **Matriz de presença — “Presença dos títulos entre plataformas”**

   - Subtítulo: “Posição Pulse de cada obra por plataforma; menor é melhor”.
   - Linhas: título em português, com o original como alternativa.
   - Colunas: `plataforma`.
   - Valores: posição global Pulse, com escala de cor ou ícones.

3. **Distribuição por faixas — “Alcance das obras no ranking Pulse”**

   - Subtítulo: “Presenças por faixa de posição global”.
   - Categoria: `FaixaRankPulse`.
   - Valores: `Presencas no Ranking`.

4. **Tabela — “Top 20 títulos de maior alcance”**

   - Subtítulo: “Obras presentes em mais plataformas e seu desempenho”.
   - Colunas: título, quantidade de plataformas, tipo, pontuação Pulse, posição
     Pulse, nota e votos TMDB.

#### Interação

Selecionar uma plataforma deve restringir a lista de títulos, mas a medida de
alcance deve continuar contando em quantas plataformas cada obra existe na base
completa. Essa é a razão do `REMOVEFILTERS` nas medidas de alcance.

### Página 3 — Perfil do conteúdo

**Pergunta:** que características editoriais predominam em cada ranking?

Fundo visual: `reports/assets/molde_pagina_3_perfil_editorial_v3.png`. A grade
usa dois painéis superiores e dois inferiores com a mesma altura, todos com
espaço suficiente para títulos, subtítulos, legendas e rótulos.

#### Visuais

O título geral da página é **“Perfil editorial dos rankings”**.

1. **Pequenos múltiplos — “Gêneros que definem cada plataforma”**

   - Subtítulo: “Títulos distintos por gênero principal”.
   - Usar barras por gênero e um painel para cada plataforma.
   - Posição: painel superior direito.

2. **Heatmap — “Concentração de títulos por década”**

   - Subtítulo: “Distribuição das obras de cada plataforma por período de
     lançamento”.
   - Linhas: plataforma; colunas: década; valor: títulos distintos.
   - Posição: painel superior esquerdo.

3. **Mapa — “Origem dos conteúdos em destaque”**

   - Subtítulo: “Títulos distintos por país principal”.
   - Localização: `pais_principal`.
   - Tamanho das bolhas: `Titulos Distintos`.
   - Usar o filtro de plataforma para comparar a origem dos catálogos sem
     sobrepor seis séries geográficas no mesmo mapa.
   - Posição: painel inferior esquerdo, mais largo para preservar a geografia.

4. **Treemap — “Idiomas predominantes no ranking”**

   - Subtítulo: “Participação dos títulos por idioma original”.
   - Grupo: `idioma_original`.
   - Valores: `Titulos Distintos`.
   - Mostrar os idiomas principais e agrupar participações residuais como
     “Outros”, se necessário.
   - Posição: painel inferior direito.

As distribuições de duração dos filmes e temporadas das séries ficam fora desta
página. Embora sejam válidas, ampliariam o escopo e exigiriam painéis pequenos;
podem ser retomadas em uma página específica de formato e duração.

#### Observação

Os gêneros não estão completamente padronizados: por exemplo, existem valores
como `Ação`, `Action & Adventure`, `Ficção científica` e `Sci-Fi & Fantasy`.
Uma camada de normalização melhorará essa página antes da publicação final.

### Página 4 — Qualidade e popularidade

**Pergunta:** relevância no Pulse acompanha avaliação e engajamento no TMDB?

Fundo visual: `reports/assets/molde_pagina_4_qualidade_desempenho.png`. A grade
possui quatro painéis de mesma altura: duas dispersões iguais na linha superior,
distribuição de notas embaixo à esquerda e tabela ampla embaixo à direita.

#### Visuais

O título geral da página é **“Qualidade, popularidade e desempenho”**.

1. **Dispersão — “Qualidade TMDB × relevância Pulse”**

   - Subtítulo: “Cada ponto representa uma obra; o tamanho indica votos TMDB”.
   - Eixo X: nota TMDB; eixo Y: pontuação Pulse; cor: plataforma.
   - Posição: painel superior esquerdo.

2. **Dispersão — “Popularidade TMDB × posição Pulse”**

   - Subtítulo: “Relação entre interesse no TMDB e posição no ranking”.
   - Eixo X: popularidade TMDB; eixo Y: posição Pulse.
   - Inverter visualmente o eixo de posição para que melhores colocações
     apareçam acima.
   - Posição: painel superior direito.

3. **Box plot — “Distribuição das notas TMDB”**

   - Subtítulo: “Mediana, dispersão e extremos por plataforma e tipo”.
   - Se visuais customizados não forem permitidos, usar histogramas ou pequenos
     múltiplos.
   - Posição: painel inferior esquerdo.

4. **Tabela — “Destaques e divergências”**

   - Subtítulo: “Obras cuja qualidade e relevância apontam em direções
     diferentes”.
   - Exibir obras com boa nota e baixa relevância Pulse ou alta relevância e
     nota abaixo da mediana.
   - Posição: painel inferior direito, mais largo para comportar as colunas.

#### Cuidado

Não interpretar correlação visual como causalidade. Nota, votos, popularidade e
Pulse têm escalas e processos de formação diferentes.

### Página 5 — Catálogo detalhado

**Pergunta:** quais são os dados completos de uma obra selecionada?

Fundo visual: `reports/assets/molde_pagina_5_catalogo_detalhado.png`. A página
reserva uma faixa para o cabeçalho dinâmico, quatro cartões iguais, uma área
ampla de sinopse, dois blocos de atributos e uma tabela horizontal na base.

O título geral da página é **“Detalhes do título”**. Como a página funciona por
drill-through, o título principal pode ser dinâmico e exibir o nome da obra
selecionada.

#### Títulos dos visuais

1. **Cabeçalho dinâmico — nome da obra**

   - Subtítulo: “Título original, ano e tipo de mídia”.
   - Posição: primeira faixa branca abaixo do cabeçalho da página.

2. **Cartões — “Posição Pulse”, “Pontuação Pulse”, “Nota TMDB” e
   “Popularidade TMDB”**

   - Manter os rótulos curtos; a plataforma selecionada deve aparecer no
     contexto da página ou no tooltip.
   - Posição: quatro cartões iguais na segunda faixa.

3. **Bloco de texto — “Sinopse”**

   - Mostrar o texto completo ou uma versão com rolagem.
   - Posição: painel central esquerdo, o maior da página.

4. **Tabela — “Presença por plataforma”**

   - Subtítulo: “Posição e pontuação da obra em cada serviço”.
   - Posição: painel horizontal na base.

5. **Bloco de atributos — “Perfil da obra”**

   - Gênero, país, idioma e data de estreia.
   - Posição: painel central direito superior.

6. **Bloco de atributos — “Formato e duração”**

   - Duração em minutos para filmes; temporadas e episódios para séries.
   - Posição: painel central direito inferior.

Criar uma página de drill-through por `ChaveConteudo` com:

- título em português e original;
- sinopse;
- plataforma(s), tipo, gênero, país e idioma;
- posições e pontuação Pulse;
- nota, votos e popularidade TMDB;
- duração para filmes ou temporadas/episódios para séries;
- data de estreia.

Adicionar botão de retorno e uma tabela compacta quando a obra aparecer em mais
de uma plataforma. O botão pode ser sobreposto ao ícone de navegação no canto
inferior direito do fundo.

## 7. Navegação, filtros e tooltips

- Manter plataforma e tipo como segmentadores persistentes sincronizados entre
  as páginas 1 a 4.
- Deixar filtros mais específicos — gênero, país, idioma e década — em um painel
  recolhível por bookmark.
- Criar tooltip de obra com título, sinopse curta, plataforma, rank Pulse, nota
  e votos.
- Usar drill-through somente na página de detalhe; cliques comuns devem cruzar
  filtros entre os visuais da página.
- Incluir um botão “Limpar filtros” em todas as páginas analíticas.

## 8. Direção visual

- Canvas 16:9, grade de 12 colunas e margens consistentes.
- Fundo neutro escuro ou claro; reservar cores fortes para as seis plataformas.
- Manter a mesma cor de plataforma em todas as páginas.
- Usar verde/azul para bom desempenho e âmbar apenas para alertas de cobertura;
  evitar vermelho para posições baixas quando não houver julgamento de qualidade.
- Mostrar no máximo seis KPIs na primeira dobra.
- Formatar percentuais com uma casa decimal, notas com duas e números de votos
  com separador de milhar.
- Em posições de ranking, deixar explícito que valores menores são melhores.

## 9. Critérios de validação

Antes de publicar:

1. confirmar 1.200 linhas após a carga, sem filtros;
2. confirmar 200 linhas por plataforma e 100 por combinação plataforma × tipo;
3. conferir manualmente a conversão decimal de exemplos como `19,87` e `7,974`;
4. validar que `rank_plataforma` varia de 1 a 100;
5. validar que filtros de plataforma não quebram as medidas multiplataforma;
6. conferir títulos homônimos e a chave composta;
7. revisar a padronização dos gêneros;
8. comparar cartões e tabelas com uma amostra do CSV;
9. revisar visualmente cada página em 100% e em modo de apresentação;
10. registrar no relatório a data do snapshot: 26/11/2026.

## 10. Evolução futura

Para habilitar tendências reais, preservar `date` no pipeline e acumular
snapshots em vez de substituir os arquivos. Com uma tabela histórica será
possível criar medidas de variação de posição, entradas e saídas do Top 100,
persistência no ranking e velocidade de ascensão. Essas análises não são
suportadas pela base processada atual.
