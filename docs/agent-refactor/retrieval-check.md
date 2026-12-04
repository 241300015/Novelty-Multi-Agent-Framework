# 检索、材料与 PDF 环境实测

2026-12-04，WSL Ubuntu，基线 `625100e9`，Python 3.11 的 `Novelty` 环境。网络样例只检验本次可用性。命中顺序、版本和服务状态可能变化。临时日志及材料在本地忽略目录 `outputs/refactor/search/`。

| 检查 | 实测与边界 |
|---|---|
| arXiv 默认 web | 题名查询返回 3 条有摘要记录，ID 依次为 2609.13531、2606.02332、2604.21816。前三条没有目标题名 |
| arXiv API | 同一查询返回 3 条有摘要记录，首位为目标 1706.03762。保留默认通道，比较召回时需固定通道 |
| 实际材料和 Reader | 单独指定 1706.03762，PDF 请求 HTTP 200，原件 2,215,244 字节，SHA-256 为 `bdfaa68d8984f0dc02beaca527b76f207d99b666d31d1da728ee0728182df697`。解析 44,670 字符，首段 1,024 字符含标题和一条来源定位 |
| Springer Nature | 加载本工作树的本地环境后已启用。Meta 检索一次，HTTP 403，记为请求失败，原因未确定。尚未验证全文。涉及该来源的实验须保留失败记录 |
| 其他入口 | 实际配置未启用 ScienceDirect、IEEE Xplore、通用 Web 搜索和 Browser，均未发请求。null_catalog 仅供测试 |
| 本地参考库与 Reader | 下列 7 个测试文件共 65 项通过，包含合成参考检索、命名空间隔离、分页、原件哈希和解析回退 |
| PDF | PyMuPDF 与 pymupdf-layout 均为 1.28.2。PyMuPDF 文本层回读和独立 MinerU 3.4.5 worker 离线解析均在单页合成 PDF 上读到标题。扫描件、付费 OCR 和整篇论文工作流未在此项验证 |

## 复测

在工作树根目录用 Bash 执行。非交互 WSL 若找不到 `conda`，可按最后一段显式传入已展开的解释器绝对路径。正式配置对应 `project.processing.mineru_python`。直接走默认环境名时须确保 `conda` 在 PATH。

```bash
export PATH="$HOME/miniconda3/envs/Novelty/bin:$PATH" PYTHONPATH=backend/src:. PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$PWD/outputs/refactor/tmp"
mkdir -p "$TMPDIR" outputs/refactor/search
python -m pytest -o addopts='' -q -p no:cacheprovider tests/test_{reader_namespace_chain,reader_tool_call_harness_integration,reference_reader,reference_bootstrap,database_search_harness_integration,mineru_parser,processing_text_layer}.py
```

以下调用实际外部服务。arXiv 两个通道各查一次，Springer 单独执行且只输出异常类别和状态，避免把含密钥的 URL 写入日志。成功返回空列表才记为零命中。

```bash
python - <<'PY'
import time
from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.tools.database_search.providers.arxiv import build_arxiv_search_tool
opts = load_application_config(environ={}).model_dump()["researcher"]["tools"]["database_search"]["providers"]["arxiv"]
failed = False
for transport in ("web", "api"):
    if transport == "api":
        time.sleep(9)
    tool = build_arxiv_search_tool(dict(opts, search_transport=transport, web_max_retries=0, max_retries=0))
    try:
        hits = tool.search('ti:"Attention Is All You Need"', limit=3)
        print(transport, len(hits), [(h.document_id, h.title, len(h.abstract or "")) for h in hits])
    except Exception as exc:
        failed = True
        print(transport, type(exc).__name__, getattr(exc, "status_code", None))
raise SystemExit(int(failed))
PY

```

Springer 需要在本地授权环境启用。失败时命令返回非零。

```bash
python - <<'PY'
import logging
from backend.env.model_client import _load_dev_env
from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.tools.database_search.providers.springer import build_springer_source

logging.disable(logging.CRITICAL)
_load_dev_env()
cfg = load_application_config().model_dump()["researcher"]["tools"]["database_search"]["providers"]["springer"]
assert cfg["enabled"] and cfg["base_url"] == "https://api.springernature.com"
try:
    tool = build_springer_source(dict(cfg, max_retries=0)).search_tool
    hits = tool.search('title:"graph neural networks"', limit=1)
    print(len(hits), [(h.doi, len(h.abstract or "")) for h in hits])
except Exception as e:
    print(type(e).__name__, getattr(e, "status_code", None), getattr(e, "transport_error_type", None))
    raise SystemExit(1)
PY
```

仅重用测试中的请求构造函数。PDF 获取和读取走真实实现，默认取当时可用的版本。

```bash
PYTHONPATH=backend/src:.:tests python - <<'PY'
from pathlib import Path
from test_arxiv_materials import request, open_request, read_request
from novelty_agent_framework.material_store import MaterialStore
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.material_reader import LocalMaterialReader

store = MaterialStore(ReferenceStore(Path("outputs/refactor/search/online")))
req = request(target=dict(work_id="wrk_test", source_record_id="src_test", external_id="1706.03762", requested_version=None), format_preferences=["pdf"], max_bytes=8_000_000)
res = ArxivMaterialProvider(store).acquire_sync(req)
print(res.status, [a.http_status for a in res.attempts])
assert res.status == "acquired"
raw = res.materials[0]
print(raw.byte_size, raw.ref.sha256)
reader = LocalMaterialReader(store)
doc = reader.open_sync(open_request(raw, max_output_chars=300_000)).document
page = reader.read_sync(read_request(doc, max_chars=1024)).read
print(doc.char_count, len(page.text), len(page.origins), "Attention Is All You Need" in page.text)
assert page.origins and "Attention Is All You Need" in page.text
PY
```

在已有 MinerU 权重缓存的环境验证解析。要求输出 `mineru 1 True`，失败时检查 worker 的 manifest。

```bash
export HF_HUB_OFFLINE=1 HF_HOME="$HOME/.cache/huggingface" MPLCONFIGDIR="$TMPDIR" XDG_CACHE_HOME="$TMPDIR"
export YOLO_CONFIG_DIR="$TMPDIR" CUDA_CACHE_PATH="$TMPDIR" TORCH_HOME="$TMPDIR" OMP_NUM_THREADS=2
python - <<'PY'
import pymupdf
from tempfile import mkdtemp
path = "outputs/refactor/search/synthetic.pdf"
with pymupdf.open() as doc:
    page = doc.new_page()
    page.insert_textbox((55, 66, 520, 710), "Reader integration sample\n\nSimple text confirms local PDF parsing.\n\n" +
                        "Reader integration uses a fixed document. A returned line is evidence of successful text extraction only.\n" * 4)
    doc.save(path)
with pymupdf.open(path) as doc:
    assert "Reader integration sample" in doc[0].get_text()
from pathlib import Path
from novelty_agent_framework.processing.mineru_parser import MineruParser, MineruSettings
root = Path("outputs/refactor/search").resolve()
settings = MineruSettings(python_path=str(Path.home()/"miniconda3/envs/mineru/bin/python"),
                          work_root=mkdtemp(dir=root, prefix="mineru-"), timeout_seconds=160)
r = MineruParser(settings).parse(root/"synthetic.pdf")
print(r.source, len(r.pages), "Reader integration sample" in r.pages[0].text)
assert r.source == "mineru" and len(r.pages) == 1 and "Reader integration sample" in r.pages[0].text
PY
```
