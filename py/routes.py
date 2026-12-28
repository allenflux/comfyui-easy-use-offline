import os
import hashlib
import sys
import json
import shutil
import folder_paths
from aiohttp import web
from server import PromptServer
from .config import RESOURCES_DIR, FOOOCUS_STYLES_DIR, FOOOCUS_STYLES_SAMPLES
from .libs.model import easyModelManager
from .libs.utils import getMetadata, cleanGPUUsedForce, get_local_filepath
from .libs.cache import remove_cache
from .libs.translate import has_chinese, zh_to_en

@PromptServer.instance.routes.get('/easyuse/version')
def get_version(request):
    try:
        from .. import __version__
        return web.json_response({"version": __version__})
    except Exception as e:
        print(e)
        return web.Response(status=500)

@PromptServer.instance.routes.post("/easyuse/cleangpu")
def cleanGPU(request):
    try:
        cleanGPUUsedForce()
        return web.Response(status=200)
    except Exception as e:
        return web.Response(status=500)
        pass

@PromptServer.instance.routes.post("/easyuse/removecache")
async def removecache(request):
    post = await request.post()
    key = post.get("key")
    try:
        remove_cache(key)
        return web.Response(status=200)
    except Exception as e:
        return web.Response(status=500)
        pass

@PromptServer.instance.routes.post("/easyuse/translate")
async def translate(request):
    post = await request.post()
    text = post.get("text")
    if has_chinese(text):
        return web.json_response({"text": zh_to_en([text])[0]})
    else:
        return web.json_response({"text": text})

def _require_easyuse_admin(request):
    import hmac
    token = os.environ.get("EASYUSE_ADMIN_TOKEN", "")
    if not token:
        return web.json_response({"error": "Endpoint disabled in offline hardened mode."}, status=403)
    scheme, _, supplied = request.headers.get("Authorization", "").partition(" ")
    if scheme.lower() != "bearer" or not hmac.compare_digest(supplied.encode(), token.encode()):
        return web.json_response({"error": "Unauthorized."}, status=401)
    return None

@PromptServer.instance.routes.get("/easyuse/reboot")
async def reboot(request):
    return web.json_response({"error": "Remote reboot is disabled for security."}, status=403)

# parse csv
@PromptServer.instance.routes.post("/easyuse/upload/csv")
async def parse_csv(request):
    post = await request.post()
    csv = post.get("csv")
    if csv and csv.file:
        file = csv.file
        text = ''
        for line in file.readlines():
            line = str(line.strip())
            line = line.replace("'", "").replace("b",'')
            text += line + '; \n'
        return web.json_response(text)

#get style list
@PromptServer.instance.routes.get("/easyuse/prompt/styles")
async def getStylesList(request):
    if "name" in request.rel_url.query:
        from pathlib import Path
        style_name = request.rel_url.query["name"]
        if not style_name or "/" in style_name or "\\" in style_name or ".." in style_name:
            return web.Response(status=400)
        fooocus_custom_dir = os.path.join(FOOOCUS_STYLES_DIR, 'fooocus_styles.json')
        base_dir = Path(RESOURCES_DIR if (style_name == 'fooocus_styles' and not os.path.exists(fooocus_custom_dir)) else FOOOCUS_STYLES_DIR).resolve()
        file_p = (base_dir / (style_name + '.json')).resolve()
        cn_file_p = (base_dir / (style_name + '_cn.json')).resolve()
        if not file_p.is_relative_to(base_dir) or not cn_file_p.is_relative_to(base_dir):
            return web.Response(status=400)
        file = str(file_p)
        cn_file = str(cn_file_p)
        cn_data = None
        if os.path.isfile(cn_file):
            f = open(cn_file, 'r', encoding='utf-8')
            cn_data = json.load(f)
            f.close()
        if os.path.isfile(file):
            f = open(file, 'r', encoding='utf-8')
            data = json.load(f)
            f.close()
            if data:
                ndata = []
                for d in data:
                    nd = {}
                    name = d['name'].replace('-', ' ')
                    words = name.split(' ')
                    key = ' '.join(
                        word.upper() if word.lower() in ['mre', 'sai', '3d'] else word.capitalize() for word in
                        words)
                    if "name_cn" in d:
                        nd['name_cn'] = d['name_cn']
                    elif cn_data:
                        nd['name_cn'] = cn_data[key] if key in cn_data else key
                    nd["name"] = d['name']
                    if "thumbnail" in d:
                        thumbnail = d['thumbnail']
                        if isinstance(d['thumbnail'], str):
                            nd['thumbnail'] = thumbnail if "http" in thumbnail else f'/easyuse/prompt/styles/image?path={thumbnail}'
                        elif isinstance(d['thumbnail'], list):
                            nd['thumbnail'] = [thumb if "http" in thumb else f'/easyuse/prompt/styles/image?path={thumb}' for thumb in thumbnail]
                    else:
                        nd['thumbnail'] = f'/easyuse/prompt/styles/image?name={name}&styles_name={style_name}'
                    if "thumbnail_variant" in d:
                        nd['thumbnailVariant'] = d['thumbnail_variant']
                    if "media_type" in d:
                        nd['mediaType'] = d['media_type']
                    if "media_subtype" in d:
                        nd['mediaSubtype'] = d['media_subtype']
                    if "prompt" in d:
                        nd['prompt'] = d['prompt']
                    if "negative_prompt" in d:
                        nd['negative_prompt'] = d['negative_prompt']
                    ndata.append(nd)
                return web.json_response(ndata)
    return web.Response(status=400)

# get style preview image
@PromptServer.instance.routes.get("/easyuse/prompt/styles/image")
async def getStylesImage(request):
    from pathlib import Path
    allowed_exts = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
    base_dir = Path(FOOOCUS_STYLES_DIR).resolve()
    styles_name = request.rel_url.query.get("styles_name")
    def _safe_style_img(candidate: Path):
        try:
            resolved = candidate.resolve()
        except (OSError, RuntimeError):
            return None
        if not resolved.is_relative_to(base_dir):
            return None
        if resolved.suffix.lower() not in allowed_exts or not resolved.is_file():
            return None
        return resolved
    if "path" in request.rel_url.query:
        rel = request.rel_url.query["path"].lstrip("/\\")
        for cand in (base_dir / "samples" / rel, base_dir / rel):
            safe_file = _safe_style_img(cand)
            if safe_file is not None:
                return web.FileResponse(safe_file, headers={"X-Content-Type-Options": "nosniff"})
        return web.Response(status=404)
    elif "name" in request.rel_url.query:
        name = os.path.basename(request.rel_url.query["name"])
        safe_file = _safe_style_img(base_dir / "samples" / (name + ".jpg"))
        if safe_file is not None:
            return web.FileResponse(safe_file, headers={"X-Content-Type-Options": "nosniff"})
        if styles_name == "fooocus_styles":
            return web.Response(text=FOOOCUS_STYLES_SAMPLES + name + ".jpg")
    return web.Response(status=400)

# get models lists
@PromptServer.instance.routes.get("/easyuse/models/list")
async def getModelsList(request):
    if "type" in request.rel_url.query:
        type = request.rel_url.query["type"]
        if type not in ['checkpoints', 'loras']:
            return web.Response(status=400)
        manager = easyModelManager()
        return web.json_response(manager.get_model_lists(type))
    else:
        return web.Response(status=400)

@PromptServer.instance.routes.post("/easyuse/metadata/notes/{name}")
async def save_notes(request):
    auth_err = _require_easyuse_admin(request)
    if auth_err is not None:
        return auth_err
    name = request.match_info["name"]
    pos = name.index("/")
    type = name[0:pos]
    name = name[pos+1:]

    file_path = None
    if type == "embeddings" or type == "loras":
        name = name.lower()
        files = folder_paths.get_filename_list(type)
        for f in files:
            lower_f = f.lower()
            if lower_f == name:
                file_path = folder_paths.get_full_path(type, f)
            else:
                n = os.path.splitext(f)[0].lower()
                if n == name:
                    file_path = folder_paths.get_full_path(type, f)

            if file_path is not None:
                break
    else:
        file_path = folder_paths.get_full_path(
            type, name)
    if not file_path:
        return web.Response(status=404)

    file_no_ext = os.path.splitext(file_path)[0]
    info_file = file_no_ext + ".txt"
    with open(info_file, "w") as f:
        f.write(await request.text())

    return web.Response(status=200)

@PromptServer.instance.routes.get("/easyuse/metadata/{name}")
async def load_metadata(request):
    name = request.match_info["name"]
    pos = name.index("/")
    type = name[0:pos]
    name = name[pos+1:]

    file_path = None
    if type == "embeddings":
        name = name.lower()
        files = folder_paths.get_filename_list(type)
        for f in files:
            lower_f = f.lower()
            if lower_f == name:
                file_path = folder_paths.get_full_path(type, f)
            else:
                n = os.path.splitext(f)[0].lower()
                if n == name:
                    file_path = folder_paths.get_full_path(type, f)

            if file_path is not None:
                break
    else:
        file_path = folder_paths.get_full_path(type, name)
    if not file_path:
        return web.Response(status=404)

    try:
        header = getMetadata(file_path)
        header_json = json.loads(header)
        meta = header_json["__metadata__"] if "__metadata__" in header_json else None
    except:
        meta = None

    if meta is None:
        meta = {}

    file_no_ext = os.path.splitext(file_path)[0]

    info_file = file_no_ext + ".txt"
    if os.path.isfile(info_file):
        with open(info_file, "r") as f:
            meta["easyuse.notes"] = f.read()

    hash_file = file_no_ext + ".sha256"
    if os.path.isfile(hash_file):
        with open(hash_file, "rt") as f:
            meta["easyuse.sha256"] = f.read()
    else:
        with open(file_path, "rb") as f:
            meta["easyuse.sha256"] = hashlib.sha256(f.read()).hexdigest()
        with open(hash_file, "wt") as f:
            f.write(meta["easyuse.sha256"])

    return web.json_response(meta)

@PromptServer.instance.routes.post("/easyuse/save/{name}")
async def save_preview(request):
    auth_err = _require_easyuse_admin(request)
    if auth_err is not None:
        return auth_err
    name = request.match_info["name"]
    pos = name.index("/")
    type = name[0:pos]
    name = name[pos+1:]

    body = await request.json()

    dir = folder_paths.get_directory_by_type(body.get("type", "output"))
    subfolder = body.get("subfolder", "")
    full_output_folder = os.path.join(dir, os.path.normpath(subfolder))

    if os.path.commonpath((dir, os.path.abspath(full_output_folder))) != dir:
        return web.Response(status=400)

    fname = os.path.basename(body.get("filename", ""))
    ext = os.path.splitext(fname)[1].lower()
    if not fname or ext not in {".png", ".jpg", ".jpeg", ".webp", ".gif"}:
        return web.Response(status=400)
    filepath = os.path.abspath(os.path.join(full_output_folder, fname))
    if os.path.commonpath((os.path.abspath(dir), filepath)) != os.path.abspath(dir) or not os.path.isfile(filepath):
        return web.Response(status=400)
    image_path = folder_paths.get_full_path(type, name)
    if not image_path:
        return web.Response(status=404)
    image_path = os.path.splitext(image_path)[0] + ext

    shutil.copyfile(filepath, image_path)

    return web.json_response({
        "image":  type + "/" + os.path.basename(image_path)
    })

@PromptServer.instance.routes.post("/easyuse/model/download")
async def download_model(request):
    return web.json_response({"error": "Online model download is disabled in offline hardened mode."}, status=403)
