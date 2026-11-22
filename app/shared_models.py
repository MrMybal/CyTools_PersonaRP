"""CyModelHub integration for this Tool’s model catalogue."""
from cytools_core.model_assets import ModelAssets, discovered, package

assets = ModelAssets()


def detect_local_models():
    from personarp import models
    from personarp.voice import catalog as voice
    return [record for source in (models, voice) for key, info in source.catalog().items()
            if (record := discovered(source.private_directory(key), source.hub_package(key, info)))]
