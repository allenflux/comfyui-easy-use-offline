__version__ = "1.4.1"

import yaml
import json
import os
import folder_paths
import importlib

cwd_path = os.path.dirname(os.path.realpath(__file__))
comfy_path = folder_paths.base_path

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

try:
    import comfy.supported_models as _supported_models
    _HAS_DIFFUSION_XY_SUPPORT = (
        hasattr(_supported_models, "Anima")
        and hasattr(_supported_models, "Krea2")
    )
except Exception:
    _HAS_DIFFUSION_XY_SUPPORT = False

if not _HAS_DIFFUSION_XY_SUPPORT:
    print("[ComfyUI-Easy-Use] Anima/Krea2 XY nodes need comfy.supported_models.Anima and Krea2")

importlib.import_module('.py.routes', __name__)
importlib.import_module('.py.server', __name__)
nodes_list = ["util", "seed", "prompt", "loaders", "adapter", "inpaint", "preSampling", "samplers", "fix", "pipe", "xyplot", "image", "logic", "api", "deprecated"]
for module_name in nodes_list:
    imported_module = importlib.import_module(".py.nodes.{}".format(module_name), __name__)
    NODE_CLASS_MAPPINGS = {**NODE_CLASS_MAPPINGS, **imported_module.NODE_CLASS_MAPPINGS}
    NODE_DISPLAY_NAME_MAPPINGS = {**NODE_DISPLAY_NAME_MAPPINGS, **imported_module.NODE_DISPLAY_NAME_MAPPINGS}

#Wildcards
from .py.libs.wildcards import read_wildcard_dict
wildcards_path = os.path.join(os.path.dirname(__file__), "wildcards")
# Examples and sample directory are in the archive. Never write to the pack at startup.
if os.path.isdir(wildcards_path):
    read_wildcard_dict(wildcards_path)

styles_path = os.path.join(cwd_path, "styles")
samples_path = os.path.join(styles_path, "samples")
web_default_version = 'v2'
config_path = os.path.join(cwd_path, "config.yaml")
directory = f"web_version/{web_default_version}"
if os.path.isfile(config_path):
    with open(config_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or {}
    if isinstance(data,dict) and data.get("WEB_VERSION") in ("v1", "v2"):
        candidate = f"web_version/{data['WEB_VERSION']}"
        if os.path.isdir(os.path.join(cwd_path,candidate)):
            directory = candidate
WEB_DIRECTORY = directory

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS', "WEB_DIRECTORY"]

print(f'\033[34m[ComfyUI-Easy-Use] server: \033[0mv{__version__} \033[92mLoaded\033[0m')
print(f'\033[34m[ComfyUI-Easy-Use] web root: \033[0m{os.path.join(cwd_path, directory)} \033[92mLoaded\033[0m')
