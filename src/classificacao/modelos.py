from sklearn.pipeline import Pipeline


def construir_pipeline_modelo(classificador, preprocessor=None):
    """Monta um pipeline com pré-processamento opcional."""
    return Pipeline(
        [
            ("preprocessor", preprocessor),
            ("clf", classificador),
        ]
    )
