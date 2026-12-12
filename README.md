# comfyui-easy-use-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-Easy-Use](https://github.com/yolain/ComfyUI-Easy-Use) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`86` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `2` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `13` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: ComfyUI-Easy-Use-Frontend/src/composable/model.js, web_version/v1/js/common/model.js, web_version/v2/assets/extensions-ClLljgcb.js; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: color_matcher.
