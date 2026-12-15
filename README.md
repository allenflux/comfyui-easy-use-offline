# Easy Use

简体中文 · [English](README.en.md)

## 简介

组织模型加载、提示词、采样与批量参数对比。

**主要功能**

- 比较采样步数、CFG、模型和 LoRA 等参数
- 可交换横纵轴并设置网格间距
- 可在输出对照图时保留单张结果

<a name="catalog"></a>

[查看全部 210 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>对比采样步数与引导强度</summary>

固定提示词和种子，将采样步数放在横轴，引导强度放在纵轴。通过网格中的同行或同列对比，可以观察单个参数对画面的影响。

相关节点　[XY Plot](docs-cn/ports-14.md#node-137)

![对比采样步数与引导强度](docs-cn/art/workflow.svg)

![XY Plot 接线图](docs-cn/art/node-137.svg)

</details>

<details>
<summary>整数求和</summary>

选择 `add` 运算，将整数 `17` 和 `24` 相加。

示例节点　[easy mathInt](docs-cn/ports-12.md#node-117)

![整数求和](docs-cn/art/node-117.svg)

</details>

## ComfyUI 工作流

[整数求和 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/021-easy-integer-add.json)

预览文本应包含 `41`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-easy-use-offline@1.4.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `XY Plot`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-easy-use-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-Easy-Use](https://github.com/yolain/ComfyUI-Easy-Use) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`86` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `2` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `13` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: ComfyUI-Easy-Use-Frontend/src/composable/model.js, web_version/v1/js/common/model.js, web_version/v2/assets/extensions-ClLljgcb.js; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: color_matcher.


</details>
