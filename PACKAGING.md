# comfyui-easy-use-offline 1.4.8

基于 1.4.7 版本的离线包，源包 SHA-256 为 `492089d109d4ca3f60287be0b2e4fc00d5ad3bfec0a152901cff85190e13025b`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

移除构建时使用的前端 .env 和根目录 install.sh。保留已构建界面。

## 上一版打包记录

# Packaging & Hardening Summary — `comfyui-easy-use-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-easy-use-offline` |
| Version | `1.4.4` |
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

## 本轮复核（2026-12-12）

- 修复启动阶段可选翻译依赖检查，延迟加载 Lark。模型缺失时报出本地缓存和配置。
- ZIP 候选版本为 `1.4.4`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。

## Registry 1.4.6

保留两个旧工作流节点 ID，修正它们继承的 V3 节点定义名称，执行方法不变。

使用 Linux amd64 断网 CPU 容器验证节点注册和清单。RTX 5090 模型工作流留待设备验证。

## Security Hardening (1.4.9, 2026-12-26)

- Replaced `eval()` in `py/libs/math.py` (`easy simpleMath`, `easy simpleMathDual`) with strict AST evaluator `py/libs/_safe_eval.py`.
- Disabled `GET /easyuse/reboot` (`os.execv` removed, returns HTTP 403) and `POST /easyuse/model/download` (returns HTTP 403).
- Fixed arbitrary file read path traversal in `GET /easyuse/prompt/styles` and `GET /easyuse/prompt/styles/image`, plus path/extension validation in `POST /easyuse/save/{name}`.
- Gated `/easyuse/metadata/notes/{name}`, `/easyuse/save/{name}`, and `/easyuse/stability/*` behind `EASYUSE_ADMIN_TOKEN` Bearer auth (HTTP 403 by default).
- Replaced unbounded `download_url_to_file` in `py/libs/utils.py` with bounded streaming download (10s/30s/600s, 4 GiB cap) and added strict timeouts to `bizyair.py`, `fluxai.py`, and `stability.py`.
