# Classificação em Machine Learning

Base de estudos de classificação com Python e scikit-learn. O ponto de partida é o notebook [01_classificacao.ipynb](notebooks/01_classificacao.ipynb).

## Ambiente

O `environment.yml` usa o mesmo ambiente Conda do projeto de regressão. Se `machine_learn` já estiver instalado, abra [classificacao.code-workspace](classificacao.code-workspace) no VS Code e selecione o ambiente `machine_learn` como kernel do notebook. Para criar o ambiente, execute na raiz deste projeto:

```bash
conda env create -f environment.yml
conda activate machine_learn
```

## Organização

- `notebooks/`: estudos e experimentos.
- `src/classificacao/`: caminhos do projeto, montagem de pipelines e organização de resultados.
- `dados/`, `modelos/`, `relatorios/` e `referencias/`: arquivos dos próximos experimentos.

Para importar o pacote em um notebook, adicione `src/` ao caminho do Python:

```python
import sys
from pathlib import Path

raiz = Path.cwd()
if raiz.name == "notebooks":
    raiz = raiz.parent
sys.path.insert(0, str(raiz / "src"))

from classificacao.modelos import construir_pipeline_modelo
```
