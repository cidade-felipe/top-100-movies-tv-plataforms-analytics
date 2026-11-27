import argparse
from pathlib import Path


# Edite esta lista para adaptar o modelo. Use caminhos relativos ao projeto.
# As pastas intermediárias, como docs/ e docs/source/, são criadas automaticamente.
PASTAS = (
    'data/raw',
    'data/processed',
    'notebooks',
    'scripts/data',
    'reports/assets',
    'reports/pdf',
    'reports/pbix',
    'Backup',
)

BACKUP_TEXT = '''# Backups locais, logs e arquivos do sistema
/Backup/
*.log
.DS_Store
Thumbs.db
'''

GITIGNORE = '''# Python, ambientes virtuais e caches
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[codz]
*$py.class

# C extensions
*.so

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
#   Usually these files are written by a python script from a template
#   before PyInstaller builds the exe, so as to inject date/other infos into it.
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py.cover
.hypothesis/
.pytest_cache/
cover/

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
.pybuilder/
target/

# Jupyter Notebook
.ipynb_checkpoints

# IPython
profile_default/
ipython_config.py

# pyenv
#   For a library or package, you might want to ignore these files since the code is
#   intended to run in multiple environments; otherwise, check them in:
# .python-version

# pipenv
#   According to pypa/pipenv#598, it is recommended to include Pipfile.lock in version control.
#   However, in case of collaboration, if having platform-specific dependencies or dependencies
#   having no cross-platform support, pipenv may install dependencies that don't work, or not
#   install all needed dependencies.
# Pipfile.lock

# UV
#   Similar to Pipfile.lock, it is generally recommended to include uv.lock in version control.
#   This is especially recommended for binary packages to ensure reproducibility, and is more
#   commonly ignored for libraries.
# uv.lock

# poetry
#   Similar to Pipfile.lock, it is generally recommended to include poetry.lock in version control.
#   This is especially recommended for binary packages to ensure reproducibility, and is more
#   commonly ignored for libraries.
#   https://python-poetry.org/docs/basic-usage/#commit-your-poetrylock-file-to-version-control
# poetry.lock
# poetry.toml

# pdm
#   Similar to Pipfile.lock, it is generally recommended to include pdm.lock in version control.
#   pdm recommends including project-wide configuration in pdm.toml, but excluding .pdm-python.
#   https://pdm-project.org/en/latest/usage/project/#working-with-version-control
# pdm.lock
# pdm.toml
.pdm-python
.pdm-build/

# pixi
#   Similar to Pipfile.lock, it is generally recommended to include pixi.lock in version control.
# pixi.lock
#   Pixi creates a virtual environment in the .pixi directory, just like venv module creates one
#   in the .venv directory. It is recommended not to include this directory in version control.
.pixi

# PEP 582; used by e.g. github.com/David-OConnor/pyflow and github.com/pdm-project/pdm
__pypackages__/

# Celery stuff
celerybeat-schedule
celerybeat.pid

# Redis
*.rdb
*.aof
*.pid

# RabbitMQ
mnesia/
rabbitmq/
rabbitmq-data/

# ActiveMQ
activemq-data/

# SageMath parsed files
*.sage.py

# Environments
.env
.envrc
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# Pyre type checker
.pyre/

# pytype static type analyzer
.pytype/

# Cython debug symbols
cython_debug/

# PyCharm
#   JetBrains specific template is maintained in a separate JetBrains.gitignore that can
#   be found at https://github.com/github/gitignore/blob/main/Global/JetBrains.gitignore
#   and can be added to the global gitignore or merged into this file.  For a more nuclear
#   option (not recommended) you can uncomment the following to ignore the entire idea folder.
# .idea/

# Abstra
#   Abstra is an AI-powered process automation framework.
#   Ignore directories containing user credentials, local state, and settings.
#   Learn more at https://abstra.io/docs
.abstra/

# Visual Studio Code
#   Visual Studio Code specific template is maintained in a separate VisualStudioCode.gitignore 
#   that can be found at https://github.com/github/gitignore/blob/main/Global/VisualStudioCode.gitignore
#   and can be added to the global gitignore or merged into this file. However, if you prefer, 
#   you could uncomment the following to ignore the entire vscode folder
# .vscode/
# Temporary file for partial code execution
tempCodeRunnerFile.py

# Ruff stuff:
.ruff_cache/

# PyPI configuration file
.pypirc

# Marimo
marimo/_static/
marimo/_lsp/
__marimo__/

# Streamlit
.streamlit/secrets.toml
'''

GITIGNORE_BACKUP = GITIGNORE + '\n' + BACKUP_TEXT

def arquivos_iniciais(nome: str, backup_ignored: bool) -> dict:
    '''Retorna modelos genéricos, sem dependências ou credenciais do estudo original.'''
    return {
        'README.md': f'''# {nome}

Descreva aqui o objetivo, o escopo, o período e as fontes do estudo.

## Organização

| Pasta | Uso |
| --- | --- |
| `docs/source/` | Briefing e documentos de origem em DOCX, Markdown e PDF. |
| `examples/` | Referências e exemplos separados por formato. |
| `data/raw/` | Dados brutos, preservados como recebidos. |
| `data/processed/` | Dados tratados, consolidados e derivados. |
| `notebooks/` | Análises exploratórias em notebooks. |
| `scripts/` | Scripts de automação; `scripts/data/` para tarefas de dados. |
| `src/` | Código Python reutilizável. |
| `tests/` | Testes do código do projeto. |
| `reports/` | Figuras, fontes LaTeX e relatórios em PDF. |
| `presentation/` | Apresentações e recursos visuais em `assets/`. |
| `exports/` | Figuras em PNG/ZIP e planilhas em XLSX para compartilhar. |
| `outputs/` | Resultados auxiliares e intermediários das execuções. |
| `Backup/` | Cópias locais antes de alterações, ignoradas pelo Git. |

## Começar

1. Coloque os documentos de origem em `docs/source/`.
2. Guarde os dados originais em `data/raw/` e as transformações em `data/processed/`.
3. Adicione as bibliotecas necessárias ao `requirements.txt`.
4. Registre fontes, datas, unidades e limitações das análises.
5. Antes de alterar arquivos importantes, faça uma cópia em `Backup/` com data e hora.
    Não inclua ambientes virtuais nem credenciais nas cópias.

Os arquivos `.gitkeep` apenas permitem registrar pastas vazias no Git.
O gerador prepara `Backup/`, mas não executa backups automaticamente.
''',
        ".gitignore": GITIGNORE_BACKUP if backup_ignored else GITIGNORE,
        'requirements.txt': '# Adicione aqui as dependências utilizadas neste projeto.\n',
        '.env.example': '# Liste aqui as variáveis necessárias, sem credenciais reais.\n',
    }


def criar_arquivo(caminho: Path, conteudo: str) -> bool:
    '''Cria um arquivo novo; retorna False se já houver um arquivo no destino.'''
    try:
        with caminho.open('x', encoding='utf-8', newline='\n') as arquivo:
            arquivo.write(conteudo)
    except FileExistsError:
        if not caminho.is_file():
            raise OSError(f'O caminho do arquivo já está ocupado: {caminho}')
        return False
    return True


def main(backup_ignored: bool) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        'destino', nargs='?', type=Path, default=Path.cwd(), # colocar na raiz
    )
    parser.add_argument(
        '--somente-pastas', action='store_true',
        help='Cria apenas diretórios, sem modelos de arquivos nem .gitkeep.',
    )
    args = parser.parse_args()
    criados = preservados = 0

    try:
        raiz = args.destino.expanduser().resolve()
        raiz.mkdir(parents=True, exist_ok=True)
        for pasta in PASTAS:
            (raiz / pasta).mkdir(parents=True, exist_ok=True)

        if not args.somente_pastas:
            arquivos = arquivos_iniciais(raiz.name, backup_ignored)
            # Backup é local e ignorado pelo Git, portanto não precisa de .gitkeep.
        for pasta in PASTAS:
            if pasta == "Backup" and backup_ignored:
                continue

            arquivos[f"{pasta}/.gitkeep"] = (
                "# Este arquivo permite versionar pastas vazias no Git.\n"
            )

            for relativo, conteudo in arquivos.items():
                if criar_arquivo(raiz / relativo, conteudo):
                    criados += 1
                else:
                    preservados += 1
    except OSError as erro:
        parser.exit(1, f'Erro ao preparar a estrutura: {erro}\n')

    print(f'Estrutura pronta em: {raiz}')
    if not args.somente_pastas:
        print(f'Arquivos criados: {criados}. Arquivos existentes preservados: {preservados}.')
    return 0


if __name__ == "__main__":
    yes = ["s", "sim", "y", "yes"]
    no = ["n", "não", "nao", "no"]

    resposta_backup = input(
        "Ignorar Backup/ no .gitignore? (s/n) "
    ).strip().lower()

    while resposta_backup not in yes + no:
        resposta_backup = input(
            'Resposta inválida. Digite "s" ou "n": '
        ).strip().lower()

    backup_ignored = resposta_backup in yes

    if backup_ignored:
        print("Backup/ será ignorado pelo Git.")
    else:
        print("Backup/ poderá ser versionado no Git.")

    raise SystemExit(main(backup_ignored))
        
    
    
