# Packaging & Hardening Summary — `comfyui-easy-use-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-easy-use-offline` |
| Version | `1.4.2` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/yolain/ComfyUI-Easy-Use` (`unknown`) |
| Python Files Modified | `12` / `102` |
| OOM Preflight Call Sites Guarded | `86` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `13` |
| Runtime `pip` Calls Neutralized | `2` |
| `torch.cuda.empty_cache()` Guarded | `1` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `ComfyUI-Easy-Use-Frontend/src/composable/model.js, web_version/v1/js/common/model.js, web_version/v2/assets/extensions-ClLljgcb.js` |
| Built-in Offline Fallbacks | `color_matcher` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
