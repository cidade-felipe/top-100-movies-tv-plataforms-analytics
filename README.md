# 🎬 Top 100 Movies & TV Platforms Analytics

Projeto de análise de dados sobre filmes e séries presentes nos rankings de plataformas de streaming, com integração de informações externas, enriquecimento de dados e preparação de datasets para visualização no Power BI.

O projeto reúne dados de seis plataformas, realiza o tratamento e a padronização das informações e utiliza APIs externas para complementar os registros com características das obras, como gêneros, países de produção, sinopses, avaliações, popularidade e informações sobre filmes e séries.

## Objetivos

- Consolidar informações de diferentes plataformas de streaming em uma única base de dados.
- Analisar os rankings e indicadores disponibilizados pelo W2TCH.
- Padronizar os dados para facilitar comparações entre plataformas.
- Enriquecer os registros utilizando informações do OMDb e The Movie Database (TMDB).
- Disponibilizar datasets estruturados para análises e visualizações no Power BI.

## Plataformas analisadas

O projeto contempla seis plataformas de streaming:

| Plataforma  | Identificação nos dados |
|-------------|-------------------------|
| Apple TV    | Apple TV                |
| Disney+     | Disney+                 |
| HBO Max     | HBO Max                 |
| Hulu        | Hulu                    |
| Netflix     | Netflix                 |
| Prime Video | Prime Video             |

Os dados originais são provenientes de conjuntos disponibilizados no Kaggle, associados ao projeto W2TCH Pulse.

## Funcionalidades

### 1. Coleta e consolidação dos dados

O notebook `preprocessed.ipynb` utiliza a biblioteca `kagglehub` para acessar os datasets das seis plataformas.

Os arquivos são organizados no diretório `data/raw/`, preservando os dados originais utilizados na análise.

Em seguida, os conjuntos são carregados individualmente com Pandas e consolidados em um único DataFrame.

### 2. Pré-processamento

Os dados passam por etapas de padronização, incluindo:

- Tradução dos tipos de mídia (`movie` e `tv`) para `filme` e `série`.
- Conversão e padronização dos campos de ano.
- Tradução e renomeação de colunas.
- Remoção de campos não utilizados na etapa de análise.
- Consolidação dos registros provenientes das diferentes plataformas.

### 3. Enriquecimento com APIs externas

O projeto utiliza duas fontes externas para complementar os dados.

**OMDb API**

A API do OMDb é utilizada para consultas exploratórias de informações associadas aos identificadores IMDb.

Entre os campos consultados estão:

- Título.
- Gêneros.
- Duração.
- Países.
- Idiomas.
- Diretores.
- Elenco.
- Sinopse.
- Nota e quantidade de votos no IMDb.

**The Movie Database (TMDB)**

A API do TMDB é utilizada no processo de enriquecimento da base consolidada.

As informações obtidas incluem:

- Título em português do Brasil.
- Gêneros.
- Países de produção.
- Sinopse.
- Idioma original.
- Nota média.
- Quantidade de votos.
- Popularidade.
- Duração dos filmes.
- Quantidade de temporadas.
- Quantidade de episódios.
- Data de lançamento ou primeira exibição.

As consultas são realizadas utilizando os identificadores TMDB e o tipo de mídia correspondente.

O projeto também implementa cache em memória para evitar consultas repetidas durante a execução do notebook.

### 4. Preparação dos dados para Power BI

O notebook `to_powerbi.ipynb` realiza a preparação da base enriquecida para utilização no Power BI.

As transformações incluem:

- Padronização de nomes de colunas.
- Formatação de datas.
- Ajustes de tipos numéricos.
- Conversão de separadores decimais para o padrão brasileiro.
- Tratamento de valores ausentes.
- Conversão de listas de gêneros e países para texto.
- Remoção de identificadores e colunas auxiliares não necessárias à visualização.

Ao final, são gerados arquivos CSV e Excel para utilização na ferramenta de Business Intelligence.

## Tecnologias utilizadas

| Tecnologia       | Aplicação                                |
|------------------|------------------------------------------|
| Python           | Linguagem principal                      |
| Pandas           | Manipulação e transformação de dados     |
| Jupyter Notebook | Desenvolvimento e execução das análises  |
| KaggleHub        | Acesso aos datasets do Kaggle            |
| OMDb API         | Consulta de informações cinematográficas |
| TMDB API         | Enriquecimento dos dados                 |
| Requests         | Requisições HTTP                         |
| Python-dotenv    | Gerenciamento de variáveis de ambiente   |
| Babel            | Formatação e localização de informações  |
| OpenPyXL         | Exportação de planilhas Excel            |
| Power BI         | Visualização e análise dos dados         |

## Estrutura do projeto

```text
top-100-movies-tv-plataforms-analytics/
│
├── data/
│   ├── raw/
│   │   ├── w2tch-apple-tv-pulse.csv
│   │   ├── w2tch-disney-plus-pulse.csv
│   │   ├── w2tch-hbo-max-pulse.csv
│   │   ├── w2tch-hulu-pulse.csv
│   │   ├── w2tch-netflix-pulse.csv
│   │   └── w2tch-prime-video-pulse.csv
│   │
│   └── processed/
│       ├── df_enriquecido.csv
│       ├── df_powerbi.csv
│       ├── df_powerbi.xlsx
│       ├── plataformas_processado.csv
│       └── titulos_pt_parciais.csv
│
├── notebooks/
│   ├── preprocessed.ipynb
│   └── to_powerbi.ipynb
│
├── reports/
│   ├── assets/
│   ├── pdf/
│   └── pbix/
│
├── scripts/
│   ├── data/
│   └── criar_estrutura.py
│
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

### Organização dos diretórios

| Diretório         | Descrição                                                         |
|-------------------|-------------------------------------------------------------------|
| `data/raw/`       | Datasets originais das plataformas de streaming.                  |
| `data/processed/` | Bases consolidadas, tratadas e enriquecidas.                      |
| `notebooks/`      | Notebooks responsáveis pelo processamento e preparação dos dados. |
| `scripts/`        | Scripts auxiliares e ferramentas de organização.                  |
| `reports/assets/` | Diretório reservado para recursos utilizados nos relatórios.      |
| `reports/pdf/`    | Diretório reservado para relatórios em PDF.                       |
| `reports/pbix/`   | Diretório reservado para arquivos do Power BI.                    |

## Requisitos

- Python 3.10 ou superior.
- Git.
- Jupyter Notebook ou JupyterLab.
- Acesso à internet para consultas às APIs externas e download dos datasets.
- Chaves de acesso às APIs OMDb e TMDB para executar as respectivas etapas de enriquecimento.

As versões das principais bibliotecas utilizadas estão especificadas em `requirements.txt`.

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/cidade-felipe/top-100-movies-tv-plataforms-analytics.git
```

Acessar o diretório:

```bash
cd top-100-movies-tv-plataforms-analytics
```

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

Ativar o ambiente no Windows:

```bash
.venv\Scripts\activate
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Crie uma cópia do arquivo `.env.example` com o nome `.env`.

Configure as credenciais necessárias:

```env
OMDB_API_KEY=sua_chave_omdb
TMDB_TOKEN=seu_token_de_leitura_tmdb
```

As credenciais devem ser obtidas diretamente nos serviços correspondentes:

- OMDb API: https://www.omdbapi.com/apikey.aspx
- TMDB: https://www.themoviedb.org/settings/api

O arquivo `.env` contém informações privadas e não deve ser compartilhado ou versionado.

## Execução

O processamento está organizado em dois notebooks, que devem ser executados na sequência apresentada.

### 1. Pré-processamento e enriquecimento

Arquivo: `notebooks/preprocessed.ipynb`

Este notebook executa as seguintes etapas:

1. Importação das bibliotecas.
2. Download dos datasets das seis plataformas utilizando KaggleHub.
3. Organização dos arquivos originais em `data/raw/`.
4. Leitura e consolidação dos datasets.
5. Padronização e tratamento das colunas.
6. Consultas exploratórias à API do OMDb.
7. Enriquecimento dos registros com informações do TMDB.
8. Tratamento de registros não encontrados e informações ausentes.
9. Exportação da base enriquecida.

O principal resultado dessa etapa é:

```text
data/processed/df_enriquecido.csv
```

### 2. Preparação para Power BI

Arquivo: `notebooks/to_powerbi.ipynb`

Após a conclusão da primeira etapa, execute este notebook.

Ele utiliza a base enriquecida para realizar as transformações finais e gerar os arquivos destinados ao Power BI.

Arquivos gerados:

```text
data/processed/
├── df_powerbi.csv
└── df_powerbi.xlsx
```

## Fontes de dados e APIs

| Fonte                                         | Utilização                                                        |
|-----------------------------------------------|-------------------------------------------------------------------|
| [Kaggle](https://www.kaggle.com/)             | Disponibilização dos datasets W2TCH Pulse.                        |
| [OMDb API](https://www.omdbapi.com/)          | Informações complementares de filmes e séries associadas ao IMDb. |
| [TMDB API](https://developer.themoviedb.org/) | Enriquecimento dos registros com informações cinematográficas.    |
| [W2TCH](https://w2tch.com/)                   | Origem associada aos rankings e indicadores das plataformas.      |

## Observações e limitações

- A disponibilidade e a qualidade das informações dependem das fontes externas consultadas.
- Nem todos os títulos possuem identificadores válidos ou correspondências nas APIs.
- Informações ausentes nas fontes externas podem permanecer vazias após o enriquecimento.
- As consultas às APIs estão sujeitas aos respectivos limites de utilização e disponibilidade dos serviços.
- Os dados representam os registros disponíveis nos datasets utilizados, não necessariamente o catálogo completo de cada plataforma.
- Os resultados podem variar conforme as atualizações das fontes originais.

## Licença

Este projeto está disponibilizado sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para obter os termos completos.

---

Desenvolvido por [Felipe Cidade Soares](https://github.com/cidade-felipe).