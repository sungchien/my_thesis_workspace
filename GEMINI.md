# Workspace Guidelines & Agent Rules

本專案為碩士論文文獻探討與教學實踐研究工作區。所有在此工作區協同作業的 AI Agent 均須嚴格遵守以下治理規範：

## 1. Python 執行與暫存快取防護規範（Cache Governance）

* **強制禁止寫入 Bytecode 快取**：
  * 在終端機執行任何 Python 腳本或測試時，**一律使用 `-B` 參數**（例如：`python -B scripts/extract_pdf_to_md.py`），或在執行環境中配置 `PYTHONDONTWRITEBYTECODE=1`。
* **自動清理原則**：
  * 若因任何外部工具、測試或模組調用而衍生產生了 `__pycache__` 目錄或 `*.pyc`、`*.pyo` 檔案，Agent 必須在任務結束前**主動檢查並清理刪除**，保持工作區與 `scripts/` 目錄純淨。

## 2. 專案執行與學術協作守則（參照 PROJECT.md 核心規範）

* **工具調用強制規範**：
  * 離線批次重型計算：依規定執行 `scripts/extract_pdf_to_md.py`、`scripts/paper_retriever_mcp.py`。
  * 動態文獻檢索與治理：優先使用登錄之 `literature-workflow` MCP 工具鏈。嚴禁自行編寫臨時腳本替代既有管線。
* **PRISMA 規範化追蹤**：
  * 文獻探討操作嚴格維護兩位數流水號機制（`candidate_papers_XX.md`）與專屬追蹤檔（`candidate_papers_XX_tracking.md` / `.json`）。
* **Human-in-the-Loop 人機協同把關**：
  * 調用 `search_candidate_papers` 檢索候選文獻後，必須主動暫停並條列摘要與採納建議，絕不可擅自逕行下載全文；待研究者審核核定後方可執行 `review_candidate_papers` 與後續下載。
* **雙語中介與事實錨定**：
  * 檢索時自動將中文提問提煉轉譯為精確的學術英文關鍵詞（Academic English Keywords）傳入檢索工具。
  * 統整時以嚴謹的學術繁體中文錨定原文段落進行論述，保留文獻標籤（如 `[年份_作者.md, 章節]`）。
  * 嚴格禁止推論未提及之數據，無相關資訊時坦誠說明，杜絕學術幻覺。
