# Classificação em Machine Learning

Estudos de classificação em Python e scikit-learn. Comece pelos modelos lineares e depois acompanhe a análise exploratória do projeto.

## Módulos

| Módulo | Conteúdo | Primeiro notebook |
| --- | --- | --- |
| [01 · Fundamentos](01_fundamentos/) | Classificação, Perceptron, sigmoide, regressão logística e SGD | [Introdução à classificação](01_fundamentos/01_classificacao.ipynb) |
| [02 · Projeto de classificação](02_projeto_classificacao/) | Análise exploratória da base de câncer de mama | [Análise exploratória](02_projeto_classificacao/notebooks/01_eda.ipynb) |

## Ambiente

O `environment.yml` usa o mesmo ambiente Conda do projeto de regressão. Se `machine_learn` já estiver instalado, abra [classificacao.code-workspace](classificacao.code-workspace) no VS Code e selecione o ambiente `machine_learn` como kernel do notebook. Para criar o ambiente, execute na raiz deste projeto:

```bash
conda env create -f environment.yml
conda activate machine_learn
```
