"""
scripts/paper_retriever_mcp.py

學術論文稠密向量檢索專用 MCP 伺服器（Model Context Protocol Server）
基於 sentence-transformers 與 BAAI/bge-base-en-v1.5 嵌入模型
採用【文字 / 向量雙檔解耦架構（Decoupled Text & Vector Storage）】：
1. 01_papers/vector_index.json: 儲存論文段落文字、章節標籤與已建索引紀錄（輕量、純文字、可讀性高）
2. 01_papers/vector_embeddings.npz: 儲存 (N, 768) 之 float32 二進位密集向量矩陣（體積小、極速載入）
3. 01_papers/papers_pipeline_status.json & .md: 全專案文獻全流程狀態追蹤總表（審核/入庫 -> PDF下載 -> PDF轉MD -> RAG索引 -> 閱讀卡片）

支援高效能【基於狀態紀錄之增量更新（Status-Based Incremental Indexing）】機制：
- 依據索引紀錄判定每篇論文是否已建立 RAG 索引（rag_indexed），不受跨電腦複製或 Git 同步造成之檔案時間戳（mtime）變動影響
- 僅對尚未建立 RAG 索引之新 Markdown 論文調用嵌入模型計算向量
- 已建立索引之文獻直接沿用既有向量（Cache Hit，0 耗時）
- 自動同步更新 candidate_papers_XX_tracking.md、external_papers_catalog.md 與 papers_pipeline_status.md
"""

import os
import sys
import json
import re
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple, Callable

# 設定 Windows 終端輸出編碼
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# 針對 Windows Anaconda / Miniconda 環境，自動補齊 Library\bin 等 DLL 搜尋目錄以防 PIL/SSL ImportError
if sys.platform == "win32":
    py_dir = Path(sys.executable).parent
    for extra_dir in [py_dir, py_dir / "Library" / "bin", py_dir / "Scripts", py_dir / "DLLs"]:
        if extra_dir.exists():
            extra_dir_str = str(extra_dir)
            if extra_dir_str not in os.environ.get("PATH", ""):
                os.environ["PATH"] = extra_dir_str + os.pathsep + os.environ.get("PATH", "")
            if hasattr(os, "add_dll_directory"):
                try:
                    os.add_dll_directory(extra_dir_str)
                except Exception:
                    pass


# 定義工作區目錄與雙檔常數
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = PROJECT_ROOT / "01_papers"
RAW_PDF_DIR = PAPERS_DIR / "raw_pdf"
EXTRACTED_DIR = PAPERS_DIR / "extracted_text"
CARDS_DIR = PROJECT_ROOT / "02_notes" / "cards"
INDEX_FILE = PAPERS_DIR / "vector_index.json"                  # 輕量結構化文字與元數據
VECTORS_FILE = PAPERS_DIR / "vector_embeddings.npz"            # 二進位稠密向量矩陣
PIPELINE_JSON_FILE = PAPERS_DIR / "papers_pipeline_status.json"  # 全流程狀態追蹤 JSON
PIPELINE_MD_FILE = PAPERS_DIR / "papers_pipeline_status.md"      # 全流程狀態追蹤 Markdown 總表

# 模型設定：採用 BAAI/bge-base-en-v1.5 稠密嵌入模型（768 維度，僅約 438 MB，記憶體友善且推論極速）
MODEL_NAME = "BAAI/bge-base-en-v1.5"

# 全域模型與雙檔記憶體快取（MCP 行程常駐，檢索時零磁碟 I/O 開銷）
_MODEL = None
_CACHED_PAYLOAD: Optional[Dict[str, Any]] = None
_CACHED_VECTORS = None  # numpy.ndarray (N, 768)
_INDEX_MTIME: float = 0.0
_VECTORS_MTIME: float = 0.0


def get_embedding_model():
    """延遲加載並快取 SentenceTransformer 模型實例"""
    global _MODEL
    if _MODEL is None:
        try:
            from sentence_transformers import SentenceTransformer
        except Exception as e:
            raise ImportError(
                f"加載 sentence-transformers 失敗（{e}）！\n"
                "請在終端機中執行安裝指令：pip install sentence-transformers numpy"
            )
        sys.stderr.write(f"[RAG] 正在載入嵌入模型 {MODEL_NAME}...\n")
        sys.stderr.flush()
        _MODEL = SentenceTransformer(MODEL_NAME)
    return _MODEL


def tokenize(text: str) -> List[str]:
    """簡易斷詞：提取英文單字與連續漢字，用於段落最小長度過濾"""
    return re.findall(r'[a-zA-Z]{2,}|[\u4e00-\u9fa5]', text.lower())


def chunk_markdown_file(file_path: Path) -> List[Dict[str, Any]]:
    """將 Markdown 檔案依據標題與雙換行切分為結構化段落區塊（Chunks）"""
    chunks = []
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    lines = content.split("\n")
    current_section = "Introduction / Overview"
    buffer = []
    chunk_counter = 1

    for line in lines:
        stripped = line.strip()
        # 遇到 Markdown 標題時，更新當前章節名稱並封裝前置區塊
        if stripped.startswith("#"):
            if buffer:
                chunk_text = " ".join(buffer).strip()
                if len(tokenize(chunk_text)) >= 15:  # 過濾過短的瑣碎行
                    chunks.append({
                        "chunk_id": f"{file_path.stem}_chunk_{chunk_counter}",
                        "file": file_path.name,
                        "section": current_section,
                        "text": chunk_text
                    })
                    chunk_counter += 1
                buffer = []
            current_section = stripped.lstrip("#").strip()
            continue

        if stripped == "":
            if buffer:
                chunk_text = " ".join(buffer).strip()
                if len(tokenize(chunk_text)) >= 20:
                    chunks.append({
                        "chunk_id": f"{file_path.stem}_chunk_{chunk_counter}",
                        "file": file_path.name,
                        "section": current_section,
                        "text": chunk_text
                    })
                    chunk_counter += 1
                buffer = []
        else:
            buffer.append(stripped)

    if buffer:
        chunk_text = " ".join(buffer).strip()
        if len(tokenize(chunk_text)) >= 15:
            chunks.append({
                "chunk_id": f"{file_path.stem}_chunk_{chunk_counter}",
                "file": file_path.name,
                "section": current_section,
                "text": chunk_text
            })

    return chunks


def load_index_and_vectors() -> Tuple[Optional[Dict[str, Any]], Any]:
    """讀取並快取雙檔：vector_index.json 與 vector_embeddings.npz"""
    global _CACHED_PAYLOAD, _CACHED_VECTORS, _INDEX_MTIME, _VECTORS_MTIME
    if not INDEX_FILE.exists() or not VECTORS_FILE.exists():
        return None, None

    try:
        import numpy as np
    except ImportError:
        raise ImportError("未檢測到 numpy 套件！請在終端機中執行：pip install numpy")

    try:
        idx_mtime = INDEX_FILE.stat().st_mtime
        vec_mtime = VECTORS_FILE.stat().st_mtime
        if (
            _CACHED_PAYLOAD is None
            or _CACHED_VECTORS is None
            or idx_mtime != _INDEX_MTIME
            or vec_mtime != _VECTORS_MTIME
        ):
            with open(INDEX_FILE, "r", encoding="utf-8") as f:
                _CACHED_PAYLOAD = json.load(f)
            with np.load(VECTORS_FILE) as data:
                _CACHED_VECTORS = data["embeddings"]
            _INDEX_MTIME = idx_mtime
            _VECTORS_MTIME = vec_mtime
        return _CACHED_PAYLOAD, _CACHED_VECTORS
    except Exception:
        return None, None


# =====================================================================
# 全專案文獻全流程狀態追蹤系統（審核/入庫 -> PDF下載 -> PDF轉MD -> RAG索引 -> 閱讀卡片）
# =====================================================================

def _scan_cards_map() -> Dict[str, str]:
    """掃描 02_notes/cards/ 目錄，回傳 {md_stem: card_filename} 映射表"""
    stem_to_card: Dict[str, str] = {}
    if not CARDS_DIR.exists():
        return stem_to_card

    all_mds = list(EXTRACTED_DIR.glob("*.md")) if EXTRACTED_DIR.exists() else []
    for c_file in sorted(CARDS_DIR.glob("card_*.md")):
        try:
            content = c_file.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        # 1. 優先從 YAML frontmatter 的 source_md 提取
        m_src = re.search(r'source_md:\s*["\']?([^"\'\n\r]+)["\']?', content)
        if m_src and m_src.group(1).strip():
            src_stem = Path(m_src.group(1).strip()).stem
            if src_stem:
                stem_to_card[src_stem] = c_file.name
                stem_to_card[src_stem.rstrip("_")] = c_file.name
                continue

        # 2. 次選從內文「原始文件路徑」提取
        m_path = re.search(r'原始文件路徑[：:]\*\*\s*`?([^`\n\r]+)`?', content)
        if m_path and m_path.group(1).strip():
            src_stem = Path(m_path.group(1).strip()).stem
            if src_stem:
                stem_to_card[src_stem] = c_file.name
                stem_to_card[src_stem.rstrip("_")] = c_file.name
                continue

        # 3. 備援：比對年份與第一作者
        c_lower = c_file.stem.lower()
        for md_p in all_mds:
            parts = md_p.stem.lower().split("_")
            if len(parts) >= 2 and parts[0] in c_lower and parts[1] in c_lower:
                stem_to_card[md_p.stem] = c_file.name
                break

    return stem_to_card


def _scan_rag_chunks_map() -> Dict[str, int]:
    """讀取 vector_index.json 中已建立索引之 {md_stem: chunk_count}"""
    rag_map: Dict[str, int] = {}
    if not INDEX_FILE.exists():
        return rag_map
    try:
        with open(INDEX_FILE, "r", encoding="utf-8") as f:
            payload = json.load(f)
        file_states = payload.get("metadata", {}).get("file_states", {})
        chunks = payload.get("chunks", [])
        if file_states:
            for fname, st in file_states.items():
                stem = Path(fname).stem
                cnt = st.get("chunk_count", 0)
                if cnt > 0:
                    rag_map[stem] = cnt
                    rag_map[stem.rstrip("_")] = cnt
        else:
            for c in chunks:
                fname = c.get("file", "")
                if fname:
                    stem = Path(fname).stem
                    rag_map[stem] = rag_map.get(stem, 0) + 1
    except Exception:
        pass
    return rag_map


def _resolve_actual_stem(raw_filename: str, all_pdf_stems: Dict[str, str], all_md_stems: Dict[str, str]) -> str:
    """將追蹤表中的預期檔名（可能帶有尾端底線差異）解析為實際存在的檔案 stem"""
    if not raw_filename:
        return ""
    stem = Path(raw_filename).stem
    if stem in all_pdf_stems:
        return all_pdf_stems[stem]
    if stem in all_md_stems:
        return all_md_stems[stem]
    clean_stem = stem.rstrip("_")
    if clean_stem in all_pdf_stems:
        return all_pdf_stems[clean_stem]
    if clean_stem in all_md_stems:
        return all_md_stems[clean_stem]
    # 前綴模糊匹配（前 25 字元）
    prefix = clean_stem[:25].lower()
    if len(prefix) >= 10:
        for k, actual in all_pdf_stems.items():
            if k.lower().startswith(prefix):
                return actual
        for k, actual in all_md_stems.items():
            if k.lower().startswith(prefix):
                return actual
    return stem


def sync_pipeline_tracking() -> Dict[str, Any]:
    """
    全專案文獻處理全流程狀態同步器：
    自動盤點每篇論文在 5 大階段的完成狀態：
    1. 審核/入庫 (Reviewed / Ingested)
    2. PDF 下載 (PDF Downloaded in 01_papers/raw_pdf/)
    3. PDF 轉 MD (Markdown Extracted in 01_papers/extracted_text/)
    4. RAG 索引 (Vector Indexed in 01_papers/vector_index.json)
    5. 閱讀卡片 (Reading Card Created in 02_notes/cards/)

    並同步寫入：
    - 01_papers/candidate_papers_XX_tracking.json & .md
    - 01_papers/external_papers_metadata.json & external_papers_catalog.md
    - 01_papers/papers_pipeline_status.json & papers_pipeline_status.md
    """
    PAPERS_DIR.mkdir(parents=True, exist_ok=True)

    raw_pdfs = sorted(list(RAW_PDF_DIR.glob("*.pdf"))) if RAW_PDF_DIR.exists() else []
    extracted_mds = sorted(list(EXTRACTED_DIR.glob("*.md"))) if EXTRACTED_DIR.exists() else []

    all_pdf_stems: Dict[str, str] = {}
    for p in raw_pdfs:
        all_pdf_stems[p.stem] = p.stem
        all_pdf_stems[p.stem.rstrip("_")] = p.stem

    all_md_stems: Dict[str, str] = {}
    for m in extracted_mds:
        all_md_stems[m.stem] = m.stem
        all_md_stems[m.stem.rstrip("_")] = m.stem

    rag_map = _scan_rag_chunks_map()
    card_map = _scan_cards_map()

    def get_stage_flags(raw_fn: str) -> Dict[str, Any]:
        actual_stem = _resolve_actual_stem(raw_fn, all_pdf_stems, all_md_stems)
        pdf_ok = bool(actual_stem and (RAW_PDF_DIR / f"{actual_stem}.pdf").exists())
        md_ok = bool(actual_stem and (EXTRACTED_DIR / f"{actual_stem}.md").exists())
        rag_chunks = rag_map.get(actual_stem, rag_map.get(actual_stem.rstrip("_"), 0)) if actual_stem else 0
        rag_ok = rag_chunks > 0
        card_fn = card_map.get(actual_stem, card_map.get(actual_stem.rstrip("_"), "")) if actual_stem else ""
        card_ok = bool(card_fn)
        return {
            "stem": actual_stem,
            "pdf_downloaded": pdf_ok,
            "pdf_filename": f"{actual_stem}.pdf" if pdf_ok else (raw_fn or ""),
            "md_converted": md_ok,
            "md_filename": f"{actual_stem}.md" if md_ok else "",
            "rag_indexed": rag_ok,
            "rag_chunks": rag_chunks,
            "card_created": card_ok,
            "card_filename": card_fn
        }

    pipeline_records: Dict[str, Dict[str, Any]] = {}
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ---------------------------------------------------------
    # 1. 同步所有 candidate_papers_XX_tracking.json & .md
    # ---------------------------------------------------------
    tracking_jsons = sorted(list(PAPERS_DIR.glob("candidate_papers_*_tracking.json")))
    for tj_path in tracking_jsons:
        try:
            tdata = json.loads(tj_path.read_text(encoding="utf-8"))
        except Exception:
            continue

        seq_id = tdata.get("sequence_id", "01")
        oa_list = tdata.get("oa_downloaded_papers", [])
        prov_list = tdata.get("subscription_provided_papers", [])
        pend_list = tdata.get("subscription_pending_papers", [])

        md_cnt = 0
        rag_cnt = 0
        card_cnt = 0

        for item in oa_list:
            fn = item.get("pdf_filename") or item.get("suggested_filename") or ""
            flags = get_stage_flags(fn)
            item.update({
                "pdf_downloaded": flags["pdf_downloaded"],
                "md_converted": flags["md_converted"],
                "md_filename": flags["md_filename"],
                "rag_indexed": flags["rag_indexed"],
                "rag_chunks": flags["rag_chunks"],
                "card_created": flags["card_created"],
                "card_filename": flags["card_filename"]
            })
            if flags["md_converted"]:
                md_cnt += 1
            if flags["rag_indexed"]:
                rag_cnt += 1
            if flags["card_created"]:
                card_cnt += 1

            key = flags["stem"] or fn
            if key:
                pipeline_records[key] = {
                    "stem": flags["stem"] or Path(fn).stem,
                    "title": item.get("title", ""),
                    "first_author": item.get("first_author", ""),
                    "year": str(item.get("year", "")),
                    "source": item.get("source", ""),
                    "doi": item.get("doi", ""),
                    "origin": f"批次 {seq_id} (OA下載)",
                    "review_status": "✅ [+] 採納",
                    **flags
                }

        for item in prov_list:
            fn = item.get("pdf_filename") or item.get("suggested_filename") or ""
            flags = get_stage_flags(fn)
            item.update({
                "pdf_downloaded": flags["pdf_downloaded"],
                "md_converted": flags["md_converted"],
                "md_filename": flags["md_filename"],
                "rag_indexed": flags["rag_indexed"],
                "rag_chunks": flags["rag_chunks"],
                "card_created": flags["card_created"],
                "card_filename": flags["card_filename"]
            })
            if flags["md_converted"]:
                md_cnt += 1
            if flags["rag_indexed"]:
                rag_cnt += 1
            if flags["card_created"]:
                card_cnt += 1

            key = flags["stem"] or fn
            if key:
                pipeline_records[key] = {
                    "stem": flags["stem"] or Path(fn).stem,
                    "title": item.get("title", ""),
                    "first_author": item.get("first_author", ""),
                    "year": str(item.get("year", "")),
                    "source": item.get("source", ""),
                    "doi": item.get("doi", ""),
                    "origin": f"批次 {seq_id} (訂閱補全)",
                    "review_status": "✅ [+] 採納",
                    **flags
                }

        for item in pend_list:
            fn = item.get("suggested_filename") or item.get("pdf_filename") or ""
            flags = get_stage_flags(fn)
            item.update({
                "pdf_downloaded": flags["pdf_downloaded"],
                "md_converted": flags["md_converted"],
                "md_filename": flags["md_filename"],
                "rag_indexed": flags["rag_indexed"],
                "rag_chunks": flags["rag_chunks"],
                "card_created": flags["card_created"],
                "card_filename": flags["card_filename"]
            })
            key = flags["stem"] or fn
            if key and key not in pipeline_records:
                pipeline_records[key] = {
                    "stem": flags["stem"] or Path(fn).stem,
                    "title": item.get("title", ""),
                    "first_author": item.get("first_author", ""),
                    "year": str(item.get("year", "")),
                    "source": item.get("source", ""),
                    "doi": item.get("doi", ""),
                    "origin": f"批次 {seq_id} (待調閱)",
                    "review_status": "✅ [+] 採納",
                    **flags
                }

        tdata.setdefault("summary", {})
        tdata["summary"]["md_converted"] = md_cnt
        tdata["summary"]["rag_indexed"] = rag_cnt
        tdata["summary"]["card_created"] = card_cnt

        try:
            with open(tj_path, "w", encoding="utf-8") as jf:
                json.dump(tdata, jf, ensure_ascii=False, indent=2)
        except Exception:
            pass

        # 同步更新對應之 candidate_papers_XX_tracking.md
        md_track_path = PAPERS_DIR / f"candidate_papers_{seq_id}_tracking.md"
        _render_candidate_tracking_md(tdata, md_track_path)

    # ---------------------------------------------------------
    # 2. 同步 external_papers_metadata.json & external_papers_catalog.md
    # ---------------------------------------------------------
    ext_json_path = PAPERS_DIR / "external_papers_metadata.json"
    ext_md_path = PAPERS_DIR / "external_papers_catalog.md"
    if ext_json_path.exists():
        try:
            ext_data = json.loads(ext_json_path.read_text(encoding="utf-8"))
            for p in ext_data.get("papers", []):
                fn = p.get("filename", "")
                flags = get_stage_flags(fn)
                p.update({
                    "pdf_downloaded": flags["pdf_downloaded"],
                    "md_converted": flags["md_converted"],
                    "md_filename": flags["md_filename"],
                    "rag_indexed": flags["rag_indexed"],
                    "rag_chunks": flags["rag_chunks"],
                    "card_created": flags["card_created"],
                    "card_filename": flags["card_filename"]
                })
                key = flags["stem"] or fn
                if key:
                    pipeline_records[key] = {
                        "stem": flags["stem"] or Path(fn).stem,
                        "title": p.get("title", ""),
                        "first_author": p.get("first_author", ""),
                        "year": str(p.get("year", "")),
                        "source": p.get("source", "外部自尋文獻"),
                        "doi": p.get("doi", ""),
                        "origin": f"外部自尋 ({p.get('id', 'EXT')})",
                        "review_status": f"✅ {p.get('source_tag', '外部自尋')}",
                        **flags
                    }
            with open(ext_json_path, "w", encoding="utf-8") as ef:
                json.dump(ext_data, ef, ensure_ascii=False, indent=2)
            _render_external_catalog_md_with_status(ext_data, ext_md_path)
        except Exception:
            pass

    # ---------------------------------------------------------
    # 3. 補齊已在 raw_pdf/ 或 extracted_text/ 但未列於上述清單之文獻
    # ---------------------------------------------------------
    all_stems = sorted(set(list(all_pdf_stems.values()) + list(all_md_stems.values())))
    for stem in all_stems:
        if stem not in pipeline_records:
            flags = get_stage_flags(f"{stem}.pdf")
            parts = stem.split("_")
            yr = parts[0] if len(parts) >= 1 and parts[0].isdigit() else ""
            auth = parts[1] if len(parts) >= 2 else ""
            title_guess = " ".join(parts[2:]) if len(parts) >= 3 else stem
            pipeline_records[stem] = {
                "stem": stem,
                "title": title_guess,
                "first_author": auth,
                "year": yr,
                "source": "本機文獻庫",
                "doi": "",
                "origin": "本機在庫",
                "review_status": "✅ 已入庫",
                **flags
            }

    # ---------------------------------------------------------
    # 4. 輸出全專案文獻處理全流程總表 (papers_pipeline_status.json & .md)
    # ---------------------------------------------------------
    records_list = sorted(
        pipeline_records.values(),
        key=lambda x: (not x.get("pdf_downloaded", False), x.get("stem", ""))
    )

    total_papers = len(records_list)
    cnt_pdf = sum(1 for r in records_list if r.get("pdf_downloaded"))
    cnt_md = sum(1 for r in records_list if r.get("md_converted"))
    cnt_rag = sum(1 for r in records_list if r.get("rag_indexed"))
    cnt_card = sum(1 for r in records_list if r.get("card_created"))

    master_payload = {
        "last_updated": now_str,
        "summary": {
            "total_tracked_papers": total_papers,
            "pdf_downloaded": cnt_pdf,
            "md_converted": cnt_md,
            "rag_indexed": cnt_rag,
            "card_created": cnt_card
        },
        "papers": records_list
    }

    with open(PIPELINE_JSON_FILE, "w", encoding="utf-8") as pf:
        json.dump(master_payload, pf, ensure_ascii=False, indent=2)

    _render_master_pipeline_md(master_payload, PIPELINE_MD_FILE)
    return master_payload


def _render_candidate_tracking_md(tracking_data: Dict[str, Any], md_path: Path):
    """生成包含 PDF轉MD、RAG索引、閱讀卡片狀態的 candidate_papers_XX_tracking.md"""
    seq_id = tracking_data.get("sequence_id", "01")
    oa_list = tracking_data.get("oa_downloaded_papers", [])
    prov_list = tracking_data.get("subscription_provided_papers", [])
    pend_list = tracking_data.get("subscription_pending_papers", [])

    total_included = len(oa_list) + len(prov_list) + len(pend_list)
    tot_acquired = len(oa_list) + len(prov_list)
    rate = (tot_acquired / total_included * 100) if total_included > 0 else 0

    all_acq = oa_list + prov_list
    md_cnt = sum(1 for x in all_acq if x.get("md_converted"))
    rag_cnt = sum(1 for x in all_acq if x.get("rag_indexed"))
    card_cnt = sum(1 for x in all_acq if x.get("card_created"))

    lines = [
        f"# 文獻獲取與全流程追蹤紀錄報告：candidate_papers_{seq_id}\n",
        f"> **檢索主題**：`{tracking_data.get('query', 'N/A')}` | **最後更新時間**：`{tracking_data.get('last_updated', '')}`",
        ">",
        f"> **【全流程進度總結】**：採納文獻共 **{total_included}** 篇，已入庫 PDF **{tot_acquired}** 篇（取得率：**{rate:.1f}%**）",
        f"> - 🟢 合法 Open Access 自動下載：**{len(oa_list)}** 篇",
        f"> - 🔵 封閉訂閱期刊（研究者已自圖書館補全）：**{len(prov_list)}** 篇",
        f"> - 🟡 封閉訂閱期刊（尚未提供 / 待向圖書館調閱）：**{len(pend_list)}** 篇",
        f"> - 📄 已完成 PDF 轉 Markdown：**{md_cnt} / {tot_acquired}** 篇",
        f"> - 🧠 已建立 RAG 向量索引：**{rag_cnt} / {tot_acquired}** 篇",
        f"> - 🗂️ 已建立標準閱讀卡片：**{card_cnt} / {tot_acquired}** 篇\n",
        "---\n",
        "## 一、已經自動下載之合法 Open Access (OA) PDF\n"
    ]

    if oa_list:
        lines.append("| 編號 | 論文篇名 | 作者/年份 | 檔案大小 | PDF 入庫 | PDF 轉 MD | RAG 索引 | 閱讀卡片 |")
        lines.append("| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
        for item in oa_list:
            t = item.get("title", "")
            ay = f"{item.get('first_author', '')} ({item.get('year', '')})"
            sz = f"{item.get('file_size_kb', 0):.1f} KB"
            fn = item.get("pdf_filename", "")
            pdf_st = f"✅ `{fn}`" if item.get("pdf_downloaded", True) else "❌ 缺失"
            md_st = "✅ 已轉譯" if item.get("md_converted") else "❌ 未轉譯"
            rag_st = f"✅ 已索引 ({item.get('rag_chunks', 0)}塊)" if item.get("rag_indexed") else "❌ 未索引"
            card_st = f"✅ `{item.get('card_filename')}`" if item.get("card_created") else "⏳ 未建卡"
            lines.append(f"| {item.get('index', '')} | {t} | {ay} | {sz} | {pdf_st} | {md_st} | {rag_st} | {card_st} |")
        lines.append("")
    else:
        lines.append("*目前無自動下載之 Open Access 文獻。*\n")

    lines.append("---\n")
    lines.append("## 二、已經提供之訂閱文獻 PDF（研究者自圖書館取得）\n")
    if prov_list:
        lines.append("| 編號 | 論文篇名 | 作者/年份 | 提供入庫時間 | PDF 入庫 | PDF 轉 MD | RAG 索引 | 閱讀卡片 |")
        lines.append("| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
        for item in prov_list:
            t = item.get("title", "")
            ay = f"{item.get('first_author', '')} ({item.get('year', '')})"
            pt = item.get("provided_time", "")
            fn = item.get("pdf_filename", "")
            pdf_st = f"✅ `{fn}`" if item.get("pdf_downloaded", True) else "❌ 缺失"
            md_st = "✅ 已轉譯" if item.get("md_converted") else "❌ 未轉譯"
            rag_st = f"✅ 已索引 ({item.get('rag_chunks', 0)}塊)" if item.get("rag_indexed") else "❌ 未索引"
            card_st = f"✅ `{item.get('card_filename')}`" if item.get("card_created") else "⏳ 未建卡"
            lines.append(f"| {item.get('index', '')} | {t} | {ay} | {pt} | {pdf_st} | {md_st} | {rag_st} | {card_st} |")
        lines.append("")
    else:
        lines.append("*目前尚未有研究者自圖書館補全之訂閱文獻。*\n")

    lines.append("---\n")
    lines.append("## 三、尚未提供之訂閱文獻 PDF（待向校園圖書館調閱）\n")
    if pend_list:
        lines.append(f"> 💡 **【研究者調閱指引】**：請透過大學圖書館電子資料庫整合查詢、校園 VPN 或 Google Scholar 尋找開放典藏版本，依據下方連結下載全文，並以**建議檔名**儲存至 `01_papers/raw_pdf/`。完成後執行 `python scripts/fetch_openalex.py track {seq_id}`，系統將自動感知並更新本追蹤表！\n")
        lines.append("| 編號 | 論文篇名 | 作者/年份 | 發表期刊 (Source) | 調閱與檢索連結 | 建議存放檔名 |")
        lines.append("| :---: | :--- | :---: | :--- | :--- | :--- |")
        import urllib.parse
        for item in pend_list:
            t = item.get("title", "")
            ay = f"{item.get('first_author', '')} ({item.get('year', '')})"
            src = item.get("source", "")
            doi = item.get("doi", "")
            doi_link = f"[DOI 官網]({doi})" if doi.startswith("http") else doi
            scholar_url = f"https://scholar.google.com/scholar?q={urllib.parse.quote(t)}"
            scholar_link = f"[Google Scholar 檢索]({scholar_url})"
            link_cell = f"{doi_link} ｜ {scholar_link}" if doi.startswith("http") else scholar_link
            sug = item.get("suggested_filename", "")
            lines.append(f"| {item.get('index', '')} | {t} | {ay} | `{src}` | {link_cell} | `{sug}` |")
        lines.append("")
    else:
        lines.append("🎉 *所有採納之訂閱文獻皆已全數入庫，無待調閱項目！*\n")

    lines.append("---\n")
    lines.append("### 🛠️ 追蹤與管理指令速查")
    lines.append(f"- 重新偵測 `raw_pdf/` 並更新追蹤：`python scripts/fetch_openalex.py track {seq_id}`")
    lines.append(f"- 瀏覽所有候選批次進度：`python scripts/fetch_openalex.py list`")
    lines.append(f"- 再次進行互動審查：`python scripts/fetch_openalex.py review {seq_id}`\n")

    try:
        with open(md_path, "w", encoding="utf-8") as mf:
            mf.write("\n".join(lines))
    except Exception:
        pass


def _render_external_catalog_md_with_status(data: Dict[str, Any], md_path: Path):
    """渲染包含 PDF轉MD、RAG索引、閱讀卡片欄位的 external_papers_catalog.md"""
    papers = data.get("papers", [])
    lines = [
        "# 外部自尋文獻治理總目錄 (External Papers Catalog)\n",
        f"> **最後更新時間**：`{data.get('last_updated', 'N/A')}` | **自尋入庫總篇數**：`{len(papers)} 篇`",
        "> **目錄定位**：記錄未經 API 檢索、由指導教授交辦、研究者自尋或從博碩士論文網/預印本下載並經由元數據治理規範化入庫之文獻。\n",
        "---\n",
        "## 一、已入庫外部文獻與全流程處理狀態清單\n"
    ]

    if papers:
        lines.append("| 編號 | 規範化檔名 | 年份 | 第一作者 | 來源標籤 | PDF 入庫 | PDF 轉 MD | RAG 索引 | 閱讀卡片 |")
        lines.append("| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
        for idx, p in enumerate(papers, 1):
            fn = p.get("filename", "")
            yr = p.get("year", "")
            fa = p.get("first_author", "")
            tag = p.get("source_tag", "外部自尋")
            pdf_st = "✅ 已入庫" if p.get("pdf_downloaded", True) else "❌ 缺失"
            md_st = "✅ 已轉譯" if p.get("md_converted") else "❌ 未轉譯"
            rag_st = f"✅ 已索引 ({p.get('rag_chunks', 0)}塊)" if p.get("rag_indexed") else "❌ 未索引"
            card_st = f"✅ `{p.get('card_filename')}`" if p.get("card_created") else "⏳ 未建卡"
            lines.append(f"| EXT-{idx:02d} | `{fn}` | {yr} | {fa} | `{tag}` | {pdf_st} | {md_st} | {rag_st} | {card_st} |")
        lines.append("")
    else:
        lines.append("*目前尚未有任何外部自尋文獻入庫。請將檔案放入 `01_papers/inbox/` 後執行 `ingest` 指令。*\n")

    lines.append("---\n")
    lines.append("## 二、標準引用條目（APA 7th Format）\n")
    if papers:
        for idx, p in enumerate(papers, 1):
            fa = p.get("first_author", "Author")
            yr = p.get("year", "2024")
            title = p.get("title", "Untitled")
            src = p.get("source", "Journal")
            doi = p.get("doi", "")
            doi_suffix = f" {doi}" if doi.startswith("http") else ""
            lines.append(f"{idx}. {fa} ({yr}). {title}. *{src}*.{doi_suffix}")
        lines.append("")
    else:
        lines.append("*暫無引用項目。*\n")

    lines.append("---\n")
    lines.append("### 🛠️ 外部文獻管理指令速查")
    lines.append("- 掃描收件箱：`python scripts/import_external_papers.py scan`")
    lines.append("- 預覽元數據解析：`python scripts/import_external_papers.py resolve`")
    lines.append("- 正式入庫治理：`python scripts/import_external_papers.py ingest`\n")

    try:
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    except Exception:
        pass


def _render_master_pipeline_md(payload: Dict[str, Any], md_path: Path):
    """生成全專案文獻處理全流程追蹤總表 01_papers/papers_pipeline_status.md"""
    s = payload.get("summary", {})
    papers = payload.get("papers", [])
    tot = s.get("total_tracked_papers", len(papers))
    c_pdf = s.get("pdf_downloaded", 0)
    c_md = s.get("md_converted", 0)
    c_rag = s.get("rag_indexed", 0)
    c_card = s.get("card_created", 0)

    lines = [
        "# 📊 全專案文獻處理全流程狀態追蹤總表 (Papers Pipeline Status)\n",
        f"> **最後同步時間**：`{payload.get('last_updated', '')}`",
        ">",
        f"> **【全流程五階段統計總覽】（共追蹤 {tot} 篇文獻）**：",
        f"> 1. 🔍 **已審核採納 / 外部入庫**：**{tot}** 篇",
        f"> 2. 📥 **已下載 / 入庫 PDF (`raw_pdf/`)**：**{c_pdf} / {tot}** 篇",
        f"> 3. 📄 **已轉譯 Markdown (`extracted_text/`)**：**{c_md} / {c_pdf}** 篇",
        f"> 4. 🧠 **已建立 RAG 向量索引 (`vector_index.json`)**：**{c_rag} / {c_md}** 篇",
        f"> 5. 🗂️ **已建立標準閱讀卡片 (`02_notes/cards/`)**：**{c_card} / {c_md}** 篇\n",
        "---\n",
        "## 文獻全流程狀態明細表\n",
        "| 序號 | 來源管道 | 第一作者 (年份) | 論文標準識別檔名 (Stem) | ① 審核/入庫 | ② PDF下載 | ③ PDF轉MD | ④ RAG索引 | ⑤ 閱讀卡片 |",
        "| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |"
    ]

    for idx, r in enumerate(papers, 1):
        origin = r.get("origin", "本機在庫")
        ay = f"{r.get('first_author', '')} ({r.get('year', '')})" if r.get("first_author") else r.get("year", "-")
        stem = r.get("stem", "")
        rev_st = r.get("review_status", "✅ 已採納")
        pdf_st = "✅ 已入庫" if r.get("pdf_downloaded") else "🟡 待調閱"
        md_st = "✅ 已轉譯" if r.get("md_converted") else "❌ 未轉譯"
        rag_st = f"✅ 已建立 ({r.get('rag_chunks', 0)}塊)" if r.get("rag_indexed") else "❌ 未建立"
        card_st = f"✅ `{r.get('card_filename')}`" if r.get("card_created") else "⏳ 未建卡"
        lines.append(f"| {idx} | {origin} | {ay} | `{stem}` | {rev_st} | {pdf_st} | {md_st} | {rag_st} | {card_st} |")

    lines.append("\n---\n")
    lines.append("### 💡 增量處理機制說明")
    lines.append("- **PDF 轉 Markdown**：系統依據上表「③ PDF轉MD」狀態，僅對尚未轉譯之 PDF 進行轉譯。")
    lines.append("- **RAG 向量索引**：系統依據上表「④ RAG索引」狀態，僅對標記為 `❌ 未建立` 之 Markdown 文獻計算 BGE 向量，已標記 `✅ 已建立` 者直接跳過（不受跨電腦複製或檔案修改時間變動影響）。")
    lines.append("- **閱讀卡片**：於 `02_notes/cards/` 新增或於 Streamlit 介面儲存卡片時，自動更新「⑤ 閱讀卡片」欄位。\n")

    try:
        with open(md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    except Exception:
        pass


# =====================================================================
# RAG 向量索引建置與檢索核心邏輯
# =====================================================================

def build_index_data(
    force: bool = False,
    progress_callback: Optional[Callable[[float, str], None]] = None
) -> Dict[str, Any]:
    """
    建立或增量更新本地文獻之【雙檔解耦向量索引】，並同步更新全流程狀態追蹤總表。

    支援：
    1. 基於「是否已建立 RAG 索引紀錄」之增量更新（不受跨電腦複製或 Git 檔案時間戳變動影響）。
    2. 支援 progress_callback(ratio, message)，讓 Streamlit 瀏覽器介面即時顯示進度條與目前處理篇名。
    """
    global _CACHED_PAYLOAD, _CACHED_VECTORS, _INDEX_MTIME, _VECTORS_MTIME

    def report_progress(ratio: float, msg: str):
        if progress_callback is not None:
            try:
                progress_callback(min(max(float(ratio), 0.0), 1.0), msg)
            except Exception:
                pass

    report_progress(0.02, "正在檢查本地 Markdown 文獻與既有 RAG 索引紀錄...")

    try:
        import numpy as np
    except ImportError:
        return {
            "status": "error",
            "message": "未檢測到 numpy 套件！請在終端機中執行：pip install numpy"
        }

    if not EXTRACTED_DIR.exists():
        return {
            "status": "error",
            "message": f"未找到目錄 {EXTRACTED_DIR}，請先執行 PDF 轉譯腳本產出 Markdown 論文。"
        }

    md_files = sorted(list(EXTRACTED_DIR.glob("*.md")))
    if not md_files:
        return {
            "status": "error",
            "message": f"在 {EXTRACTED_DIR} 找不到任何 Markdown 檔案，請先執行文字轉譯腳本。"
        }

    # 1. 讀取既有雙檔索引（以文獻是否已存在於索引庫作為「已建立 RAG 索引」之明確狀態依據）
    existing_chunks_by_file: Dict[str, List[Dict[str, Any]]] = {}
    existing_vectors_by_file: Dict[str, List[Any]] = {}

    if not force:
        existing_payload, existing_vectors = load_index_and_vectors()
        if (
            existing_payload
            and existing_vectors is not None
            and isinstance(existing_payload, dict)
        ):
            cached_model = existing_payload.get("metadata", {}).get("embedding_model")
            existing_chunks = existing_payload.get("chunks", [])
            if (
                cached_model == MODEL_NAME
                and len(existing_chunks) == len(existing_vectors)
            ):
                for c, vec in zip(existing_chunks, existing_vectors):
                    fname = c.get("file")
                    if fname:
                        existing_chunks_by_file.setdefault(fname, []).append(c)
                        existing_vectors_by_file.setdefault(fname, []).append(vec)

    # 2. 根據「是否已有 RAG 索引紀錄」決定跳過或新編碼（不依賴 mtime，徹底杜絕換電腦重算）
    final_chunks: List[Dict[str, Any]] = []
    final_vectors_list: List[Any] = []
    new_file_states: Dict[str, Dict[str, Any]] = {}
    chunks_to_encode: List[Dict[str, Any]] = []
    newly_processed_files: List[str] = []
    cached_files_count = 0
    cached_chunks_count = 0

    for md_file in md_files:
        fname = md_file.name
        fstat = md_file.stat()
        mtime = fstat.st_mtime
        size = fstat.st_size

        # 只要非強制重建，且該篇文獻已存在於 RAG 索引紀錄中並擁有對應向量，即判定為「已建立 RAG 索引」
        is_already_indexed = (
            not force
            and fname in existing_chunks_by_file
            and fname in existing_vectors_by_file
            and len(existing_chunks_by_file[fname]) == len(existing_vectors_by_file[fname])
            and len(existing_chunks_by_file[fname]) > 0
        )

        if is_already_indexed:
            reused_chunks = existing_chunks_by_file[fname]
            reused_vecs = existing_vectors_by_file[fname]
            final_chunks.extend(reused_chunks)
            final_vectors_list.extend(reused_vecs)
            new_file_states[fname] = {
                "rag_indexed": True,
                "mtime": mtime,
                "size": size,
                "chunk_count": len(reused_chunks)
            }
            cached_files_count += 1
            cached_chunks_count += len(reused_chunks)
        else:
            fresh_chunks = chunk_markdown_file(md_file)
            if fresh_chunks:
                chunks_to_encode.extend(fresh_chunks)
                newly_processed_files.append(fname)
                new_file_states[fname] = {
                    "rag_indexed": True,
                    "mtime": mtime,
                    "size": size,
                    "chunk_count": len(fresh_chunks)
                }

    report_progress(
        0.08,
        f"盤點完成：已建立索引 {cached_files_count} 篇，待建立索引 {len(newly_processed_files)} 篇（共 {len(chunks_to_encode)} 個段落）..."
    )

    # 3. 若所有文獻皆已建立 RAG 索引，直接同步狀態表並快速完成
    if not chunks_to_encode:
        is_pruned = len(existing_chunks_by_file) > len(new_file_states)
        if is_pruned:
            final_mat = np.array(final_vectors_list, dtype=np.float32)
            index_payload = {
                "metadata": {
                    "total_papers": len(md_files),
                    "total_chunks": len(final_chunks),
                    "embedding_model": MODEL_NAME,
                    "embedding_dim": int(final_mat.shape[1]) if len(final_mat) > 0 else 768,
                    "embedding_file": VECTORS_FILE.name,
                    "storage_format": "decoupled_json_and_npz",
                    "last_updated": datetime.now().isoformat(),
                    "file_states": new_file_states
                },
                "chunks": final_chunks
            }
            INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
            with open(INDEX_FILE, "w", encoding="utf-8") as f:
                json.dump(index_payload, f, ensure_ascii=False, indent=2)
            np.savez_compressed(VECTORS_FILE, embeddings=final_mat)

            _CACHED_PAYLOAD = index_payload
            _CACHED_VECTORS = final_mat
            _INDEX_MTIME = INDEX_FILE.stat().st_mtime
            _VECTORS_MTIME = VECTORS_FILE.stat().st_mtime

        sync_pipeline_tracking()
        report_progress(1.0, "✓ 所有文獻皆已建立 RAG 索引，全流程追蹤狀態已同步更新！")
        return {
            "status": "success",
            "mode": "cache_hit",
            "message": f"雙檔索引已是最新狀態：全數 {len(md_files)} 篇論文均已建立 RAG 索引（共 {cached_chunks_count} 個區塊），並已同步更新全流程狀態表！",
            "total_papers": len(md_files),
            "total_chunks": len(final_chunks),
            "cached_papers": cached_files_count,
            "encoded_papers": 0,
            "encoded_chunks": 0,
            "index_file": str(INDEX_FILE),
            "vectors_file": str(VECTORS_FILE)
        }

    # 4. 載入 BAAI/bge-base-en-v1.5 模型並分批計算向量（即時回報瀏覽器與終端機進度）
    report_progress(0.12, f"正在載入嵌入模型 {MODEL_NAME}（首次執行需下載模型，請稍候）...")
    try:
        model = get_embedding_model()
    except ImportError as e:
        return {"status": "error", "message": str(e)}
    except Exception as e:
        return {"status": "error", "message": f"加載嵌入模型 {MODEL_NAME} 失敗：{e}"}

    total_to_encode = len(chunks_to_encode)
    batch_size = 16
    new_embeddings_list = []

    try:
        sys.stderr.write(
            f"[RAG] 已建立索引直接跳過：{cached_files_count} 篇 | 本次需編碼：{len(newly_processed_files)} 篇（共 {total_to_encode} 個段落）\n"
        )
        sys.stderr.flush()

        for start_idx in range(0, total_to_encode, batch_size):
            end_idx = min(start_idx + batch_size, total_to_encode)
            batch_chunks = chunks_to_encode[start_idx:end_idx]
            batch_texts = [c["text"] for c in batch_chunks]
            curr_file = batch_chunks[0].get("file", "")

            progress_ratio = 0.15 + 0.78 * (end_idx / total_to_encode)
            status_msg = (
                f"正在建立 RAG 向量索引：已完成 {end_idx} / {total_to_encode} 個段落 "
                f"（目前處理：`{curr_file}`，共 {len(newly_processed_files)} 篇待建索引）"
            )
            report_progress(progress_ratio, status_msg)

            sys.stderr.write(f"[RAG 進度] {end_idx}/{total_to_encode} 段落 ({round(end_idx / total_to_encode * 100)}%) - {curr_file}\n")
            sys.stderr.flush()

            batch_vecs = model.encode(
                batch_texts,
                batch_size=batch_size,
                show_progress_bar=False,
                normalize_embeddings=True
            )
            new_embeddings_list.extend(batch_vecs)
    except Exception as e:
        return {
            "status": "error",
            "message": f"向量編碼過程發生錯誤：{e}"
        }

    # 5. 合併既有向量與新編碼區塊並寫入雙檔
    report_progress(0.95, "正在儲存雙檔向量索引並同步更新文獻全流程狀態表...")
    final_chunks.extend(chunks_to_encode)
    final_vectors_list.extend(new_embeddings_list)
    final_mat = np.array(final_vectors_list, dtype=np.float32)
    dim = int(final_mat.shape[1]) if len(final_mat) > 0 else 768

    INDEX_FILE.parent.mkdir(parents=True, exist_ok=True)
    index_payload = {
        "metadata": {
            "total_papers": len(md_files),
            "total_chunks": len(final_chunks),
            "embedding_model": MODEL_NAME,
            "embedding_dim": dim,
            "embedding_file": VECTORS_FILE.name,
            "storage_format": "decoupled_json_and_npz",
            "last_updated": datetime.now().isoformat(),
            "file_states": new_file_states
        },
        "chunks": final_chunks
    }
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(index_payload, f, ensure_ascii=False, indent=2)

    np.savez_compressed(VECTORS_FILE, embeddings=final_mat)

    _CACHED_PAYLOAD = index_payload
    _CACHED_VECTORS = final_mat
    _INDEX_MTIME = INDEX_FILE.stat().st_mtime
    _VECTORS_MTIME = VECTORS_FILE.stat().st_mtime

    # 6. 自動同步更新全專案文獻處理全流程狀態表
    sync_pipeline_tracking()
    report_progress(1.0, "✓ RAG 向量索引建置與全流程追蹤紀錄同步完成！")

    mode_label = "全量強制重建" if force else "增量更新"
    return {
        "status": "success",
        "mode": "force_rebuild" if force else "incremental",
        "message": (
            f"成功完成【{mode_label}】雙檔向量索引並更新全流程追蹤狀態！\n"
            f"• 已建索引直接沿用：{cached_files_count} 篇（{cached_chunks_count} 區塊）\n"
            f"• 本次新建 RAG 索引：{len(newly_processed_files)} 篇（{len(chunks_to_encode)} 區塊）\n"
            f"• 文獻總計：{len(md_files)} 篇、共 {len(final_chunks)} 個語意區塊（{dim} 維）\n"
            f"• 狀態總表已同步更新：{PIPELINE_MD_FILE.name}"
        ),
        "index_file": str(INDEX_FILE),
        "vectors_file": str(VECTORS_FILE),
        "pipeline_status_file": str(PIPELINE_MD_FILE),
        "total_papers": len(md_files),
        "total_chunks": len(final_chunks),
        "cached_papers": cached_files_count,
        "encoded_papers": len(newly_processed_files),
        "encoded_chunks": len(chunks_to_encode),
        "embedding_model": MODEL_NAME,
        "embedding_dim": dim
    }


def search_index_data(query: str, top_k: int = 3) -> List[Dict[str, Any]]:
    """在雙檔索引庫中依據查詢詞計算向量餘弦相似度，回傳 Top-K 精華段落"""
    try:
        import numpy as np
    except ImportError:
        return [{"error": "未檢測到 numpy 套件！請在終端機中執行：pip install numpy"}]

    if not INDEX_FILE.exists() or not VECTORS_FILE.exists():
        return [{"error": "尚未建立雙檔向量索引，請先呼叫 build_paper_index 工具建置索引。"}]

    payload, vectors_mat = load_index_and_vectors()
    if not payload or vectors_mat is None:
        return [{"error": "無法讀取向量索引檔案，請重新建置索引。"}]

    chunks = payload.get("chunks", [])
    if not chunks or len(chunks) != len(vectors_mat):
        return [{"error": "索引文字段落數與向量矩陣維度不匹配，請呼叫 build_paper_index(force=True) 重建索引。"}]

    cleaned_query = query.strip()
    if not cleaned_query:
        return [{"error": "查詢語句為空，請提供具體的學術問題或關鍵詞彙。"}]

    try:
        model = get_embedding_model()
    except ImportError as e:
        return [{"error": str(e)}]
    except Exception as e:
        return [{"error": f"加載嵌入模型失敗：{e}"}]

    try:
        query_vec = model.encode(cleaned_query, normalize_embeddings=True)
    except Exception as e:
        return [{"error": f"查詢向量化失敗：{e}"}]

    try:
        q_vec = np.array(query_vec, dtype=np.float32)
        sims = np.dot(vectors_mat, q_vec)
    except Exception as e:
        return [{"error": f"矩陣內積計算錯誤：{e}"}]

    if len(sims) == 0:
        return [{"message": "未能計算任何段落之相似度評分。"}]

    actual_top_k = min(top_k, len(sims))
    if len(sims) <= actual_top_k:
        top_indices = np.argsort(sims)[::-1]
    else:
        partition_indices = np.argpartition(sims, -actual_top_k)[-actual_top_k:]
        top_indices = partition_indices[np.argsort(sims[partition_indices])[::-1]]

    formatted_results = []
    for rank, idx in enumerate(top_indices, 1):
        score = float(sims[idx])
        chunk = chunks[idx]
        formatted_results.append({
            "rank": rank,
            "relevance_score": round(score, 4),
            "source_paper": chunk.get("file", ""),
            "section": chunk.get("section", ""),
            "content": chunk.get("text", ""),
            "chunk_id": chunk.get("chunk_id", "")
        })

    return formatted_results if formatted_results else [{"message": "在現有論文庫中未檢索到高度相關段落，請嘗試更換查詢詞。"}]


# =====================================================================
# MCP 標準協議處理器（標準 stdio JSON-RPC 介面）
# =====================================================================

def handle_mcp_request(request: Dict[str, Any]) -> Dict[str, Any]:
    """處理來自 Antigravity Agent 的 JSON-RPC 協議請求"""
    method = request.get("method")
    req_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {
                    "name": "academic-paper-retriever",
                    "version": "2.3.0"
                }
            }
        }

    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": [
                    {
                        "name": "search_paper_chunks",
                        "description": "使用 BAAI/bge-base-en-v1.5 稠密向量比對（768 維度），在已建立雙檔索引的論文庫中進行學術事實檢索，回傳最相關的原文精華段落、章節標籤與出處文獻。",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "query": {
                                    "type": "string",
                                    "description": "欲查詢的學術問題或關鍵詞彙（例如：'How does AI scaffolding reduce cognitive load in thesis writing?'）"
                                },
                                "top_k": {
                                    "type": "integer",
                                    "description": "回傳的最相關段落筆數（預設為 3）",
                                    "default": 3
                                }
                            },
                            "required": ["query"]
                        }
                    }
                ]
            }
        }

    if method == "tools/call":
        params = request.get("params", {})
        tool_name = params.get("name")
        arguments = params.get("arguments", {})

        if tool_name == "search_paper_chunks":
            query = arguments.get("query", "")
            top_k = arguments.get("top_k", 3)
            exec_res = search_index_data(query, top_k)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(exec_res, ensure_ascii=False, indent=2)}]
                }
            }
        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"未知的工具名稱：{tool_name}"}
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "result": {}
    }


def main():
    """主循環：監聽 stdin 並將回應寫入 stdout（stdio 模式）"""
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "build":
            force_rebuild = "--force" in sys.argv or "-f" in sys.argv
            print(json.dumps(build_index_data(force=force_rebuild), ensure_ascii=False, indent=2))
        elif cmd == "sync":
            res = sync_pipeline_tracking()
            print(json.dumps(res.get("summary", {}), ensure_ascii=False, indent=2))
            print(f"已同步更新全流程狀態表：{PIPELINE_MD_FILE}")
        elif cmd == "search":
            q = sys.argv[2] if len(sys.argv) > 2 else "cognitive load"
            print(json.dumps(search_index_data(q), ensure_ascii=False, indent=2))
        else:
            print(f"未知指令：{cmd}。用法：python scripts/paper_retriever_mcp.py [build [--force] | sync | search <查詢詞>]")
        return

    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            req = json.loads(line)
            resp = handle_mcp_request(req)
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
        except Exception as e:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {str(e)}"}
            }
            sys.stdout.write(json.dumps(err_resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
