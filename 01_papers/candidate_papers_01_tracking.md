# 文獻獲取與全流程追蹤紀錄報告：candidate_papers_01

> **檢索主題**：`AI agent academic writing` | **最後更新時間**：`2026-10-08 14:36:28`
>
> **【全流程進度總結】**：採納文獻共 **3** 篇，已入庫 PDF **1** 篇（取得率：**33.3%**）
> - 🟢 合法 Open Access 自動下載：**1** 篇
> - 🔵 封閉訂閱期刊（研究者已自圖書館補全）：**0** 篇
> - 🟡 封閉訂閱期刊（尚未提供 / 待向圖書館調閱）：**2** 篇
> - 📄 已完成 PDF 轉 Markdown：**1 / 1** 篇
> - 🧠 已建立 RAG 向量索引：**1 / 1** 篇
> - 🗂️ 已建立標準閱讀卡片：**1 / 1** 篇

---

## 一、已經自動下載之合法 Open Access (OA) PDF

| 編號 | 論文篇名 | 作者/年份 | 檔案大小 | PDF 入庫 | PDF 轉 MD | RAG 索引 | 閱讀卡片 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 3 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI for research, practice and policy | Dwivedi (2023) | 7634.0 KB | ✅ `2023_Dwivedi_Opinion_Paper__“So_what_if_ChatGPT.pdf` | ✅ 已轉譯 | ✅ 已索引 (63塊) | ✅ `card_2023_Dwivedi_ChatGPT_Multidisciplinary_Opinion.md` |

---

## 二、已經提供之訂閱文獻 PDF（研究者自圖書館取得）

*目前尚未有研究者自圖書館補全之訂閱文獻。*

---

## 三、尚未提供之訂閱文獻 PDF（待向校園圖書館調閱）

> 💡 **【研究者調閱指引】**：請透過大學圖書館電子資料庫整合查詢、校園 VPN 或 Google Scholar 尋找開放典藏版本，依據下方連結下載全文，並以**建議檔名**儲存至 `01_papers/raw_pdf/`。完成後執行 `python scripts/fetch_openalex.py track 01`，系統將自動感知並更新本追蹤表！

| 編號 | 論文篇名 | 作者/年份 | 發表期刊 (Source) | 調閱與檢索連結 | 建議存放檔名 |
| :---: | :--- | :---: | :--- | :--- | :--- |
| 7 | Students’ voices on generative AI: perceptions, benefits, and challenges in higher education | Chan (2023) | `International Journal of Educational Technology in Higher Education` | [DOI 官網](https://doi.org/10.1186/s41239-023-00411-8) ｜ [Google Scholar 檢索](https://scholar.google.com/scholar?q=Students%E2%80%99%20voices%20on%20generative%20AI%3A%20perceptions%2C%20benefits%2C%20and%20challenges%20in%20higher%20education) | `2023_Chan_Students’_voices_on_generative_AI_.pdf` |
| 10 | What if the devil is my guardian angel: ChatGPT as a case study of using chatbots in education | Tlili (2023) | `Smart Learning Environments` | [DOI 官網](https://doi.org/10.1186/s40561-023-00237-x) ｜ [Google Scholar 檢索](https://scholar.google.com/scholar?q=What%20if%20the%20devil%20is%20my%20guardian%20angel%3A%20ChatGPT%20as%20a%20case%20study%20of%20using%20chatbots%20in%20education) | `2023_Tlili_What_if_the_devil_is_my_guardian_an.pdf` |

---

### 🛠️ 追蹤與管理指令速查
- 重新偵測 `raw_pdf/` 並更新追蹤：`python scripts/fetch_openalex.py track 01`
- 瀏覽所有候選批次進度：`python scripts/fetch_openalex.py list`
- 再次進行互動審查：`python scripts/fetch_openalex.py review 01`
