---
type: literature_card
card_version: 1.0
bibtex_key: murugaraj2025topicrag
title: "Topic-RAG for historical newspapers: Enhancing information retrieval in humanities research through topic-based retrieval-augmented generation"
first_author: "Murugaraj, Keerthana"
year: 2025
journal: "Computational Humanities Research"
doi: "https://doi.org/10.1017/chr.2025.10018"
source_md: "01_papers/extracted_text/2025_Murugaraj_Topic-RAG_for_historical_newspapers.md"
tags: [Topic_Modeling, Retrieval_Augmented_Generation, BERTopic, Semantic_Chunking, Digital_Humanities, Large_Language_Models]
created_date: 2026-10-30
---

# 文獻卡片：Murugaraj (2025) - 結合主題模型與檢索增強生成（Topic-RAG）之歷史報紙人文資訊檢索架構

## 1. 文獻元數據與引用標識 (Metadata)
- **標準引用 (APA 7th)：** Murugaraj, K., Lamsiyah, S., During, M., & Theobald, M. (2025). Topic-RAG for historical newspapers: Enhancing information retrieval in humanities research through topic-based retrieval-augmented generation. *Computational Humanities Research*, *1*, e15. https://doi.org/10.1017/chr.2025.10018
- **研究領域：** 計算人文學（Computational Humanities） / 資訊檢索與檢索增強生成（Information Retrieval & RAG） / 神經主題模型（Neural Topic Modeling） / 自然語言處理（NLP） [出處：Page 1, Title, Keywords & Abstract, lines 3-20, 44-71]
- **原始文件路徑：** `01_papers/extracted_text/2025_Murugaraj_Topic-RAG_for_historical_newspapers.md`

## 2. 核心研究問題與理論框架 (RQs & Theoretical Lens)
- **核心研究問題：**
  1. 如何將基於上下文句子嵌入與 C-TF-IDF 之神經主題模型（BERTopic）整合進檢索增強生成（RAG）管線中（建構 `Topic-RAG` 與結構化 `Topic-Document Index`），並運用 HDBSCAN 軟聚類機率（以最高主題機率之 50% 為動態門檻納入相關子主題）縮小搜尋空間，以克服傳統關鍵字檢索的高認知耗損與基準 RAG（Base-RAG）僅依賴扁平向量相似度、難以捕捉潛在主題結構的限制？ [出處：Page 1, Abstract, lines 51-55; Page 2, Introduction, lines 118-125, 165-174; Page 6, Vector indexing & Retrieval of topics and documents, lines 575-632]
  2. 引入語意分塊策略（LangChain `SemanticChunker`）之進階架構 `Topic-RAG+` 如何處理包含多重子主題之長篇文檔，並在維持全局文檔主題脈絡與原始出處可追溯性（UID / CID 元數據錨點）的前提下提升檢索細粒度與系統擴展性？ [出處：Page 2, Introduction, lines 175-179; Page 7, Retrieval of topics and documents, lines 652-658; Page 13-14, Topic RAG+ to handle long documents, lines 1220-1294]
  3. 相較於未結合主題模型之基準架構（Base-RAG），`Topic-RAG` 與 `Topic-RAG+` 在數位化歷史報紙語料庫上的檢索對齊品質、回答生成品質、單筆與批次查詢運算時間，以及支援歷史學者進行高複雜度史學詮釋查詢（利害關係人立場辨析、跨時間概念演變、隱微修辭偏見偵測）之實質效能與侷限為何？ [出處：Page 1, Abstract, lines 56-62; Page 2, Introduction, lines 188-204; Page 11-16, Quantitative evaluation & Case study]
- **支撐理論框架：**
  - 無特定單一理論框架（本文為數位人文資訊檢索技術工具開發與系統基準評測研究；方法論上立基於 Lewis et al., 2020 之檢索增強生成 RAG 架構與 Grootendorst, 2022 之 BERTopic / C-TF-IDF 神經主題建模機制，並於質性評估節點結合史學史料批判視角——將歷史報紙視為反映時代精神「Zeitgeist」與創作者政治/宗教傾向之主動詮釋媒介，而非單純客觀事實載體）。 [出處：全文檢驗，原文未採用特定心理學或教育學理論框架；參照 Page 2, lines 110-125, 153-174; Page 6, lines 524-566; Page 14, Case study, lines 1317-1325]

## 3. 研究設計與實證方法論 (Methodology & Context)
- **研究方法：** 技術系統架構開發結合混合評估設計（計算基準量化評測 + 歷史領域專家質性個案研究）。 [出處：Page 1, Abstract, lines 55-62; Page 7, Experimental results, lines 680-686; Page 14, Case study, lines 1295-1314]
- **研究對象與樣本量：**
  - 歷史報紙語料樣本量：選自瑞士歷史媒體資料庫 Impresso corpus（母群約 160,000 篇法語與德語關鍵字子集，以 42 個包含 OCR 拼寫錯誤變體如 `nucliör`、`atornique` 之核能相關詞彙作 OR 檢索）之 N = 4,711 篇（1971–1986 年）聚焦「核能與核安（nuclear power & nuclear safety）」之數位化報紙文章與廣告；實驗前以 Python `googletrans (3.1.0a0)` 批次機器英譯，並由 `gpt-3.5-turbo` 自動評估語意對齊後人工抽檢約 100 份翻譯報告。 [出處：Page 1, Abstract, lines 55-56; Page 3, lines 225-233; Page 7-8, Dataset, lines 706-751]
  - 量化與質性查詢樣本量：(1) 量化評測集：以量化版 `Llama 3.1 8B Instruct`（搭配 Unsloth）針對語料庫前 100 篇文檔每篇生成 5 組問答（共逾 500 組單篇文檔可答合成 Q&A），隨機抽檢約 100 組核對原文支撐句（Supporting lines）以剔除幻覺後，人工篩選並修訂 N = 50 組合成 Q&A 作為標準答案（Ground Truth）；(2) 質性個案集：由合作之歷史領域專家獨立設計 N = 9 道高難度史學分析查詢（每次動態檢索 100 篇文檔），無一般人類受試者實驗樣本（原文未揭露參與質性評鑑之歷史學者具體人數）。 [出處：Page 8-10, Synthetic Q&A generation & Ground-truth data preparation, lines 785-892; Page 14, Case study, lines 1298-1316]
- **研究情境：** 本機端單機離線硬體運算環境（Apple MacBook Pro Max M3 筆記型電腦，36 GB RAM，無須高效能運算叢集 HPC），軟體管線整合 Python、BERTopic v0.16.3、`jina-embeddings-v2-base-en` 嵌入模型、FAISS（CPU 版）、LangChain `SemanticChunker` 與量化版 `Llama 3.1 8B Instruct`；無教學課堂或田野實體介入時長。 [出處：Page 2, lines 168-187; Page 3, lines 219-221; Page 7, Experimental setup, lines 688-704; Page 14, lines 1244-1248]
- **測量工具：** 無量表測量工具（未使用心理或教育施測量表；量化檢索與生成品質採用三組自動化自然語言生成指標：(1) BERTScore 之 Token 級上下文嵌入餘弦相似度 $P_{\text{BERT}}$、$R_{\text{BERT}}$、$F_{\text{BERT}}$；(2) ROUGE 詞彙重疊指標 ROUGE-1、ROUGE-2、ROUGE-L、ROUGE-Lsum 之 F1 分數；(3) UniEval-sum 多維度評估框架之 Coherence、Consistency、Fluency、Relevance 分數，以及單筆與 5 筆批次查詢之處理時間；質性評估採用歷史專家針對 9 道查詢之任務類型與專家質性評語表）。 [出處：Page 10-11, Evaluation metrics, lines 894-1051; Page 13, Figures 12-13, lines 1193-1219; Page 15, Table 1]

## 4. 關鍵實證數據與核心發現 (Empirical Findings)
- **量化統計結論：**
  - 語料庫潛在主題分佈高度偏態：BERTopic 自優化聚類從 4,711 篇核能報導中自動推導出 20 個主題，其中最大主題 Topic 0（聚焦 Kaiseraugst 核電廠建廠爭議）單獨囊括 1,966 篇文檔（佔全庫 41.7%），其餘 19 個主題僅各含 23 至 326 篇文檔。 [出處：Page 8, Dataset, lines 761-769; Page 15, Table 1, Query 1; Page 16, Case study, lines 1526-1528]
  - 檢索品質比較（N = 50 組查詢，對照原始出處文檔）：在語意對齊指標 BERTScore（Figure 7）上，`Topic-RAG` 於 Precision、Recall 與 F1 均高於 `Base-RAG` 且四分位距更緊密、多數個別樣本逼近 1.0（儘管 `Topic-RAG` 的 Precision 中位數降至約 0.83，其 Recall 與 F1 仍顯著高於聚集在 0.78–0.81 區間且低端離散寬廣的 `Base-RAG`）；在詞彙重疊指標 ROUGE（Figure 8）上，`Topic-RAG` 各子指標最高可逾 0.9（中位數呈中等重疊波動），反觀 `Base-RAG` 之 ROUGE-1 中位數僅約 0.3，ROUGE-2 與 ROUGE-Lsum 更趨近 0.1 或更低，顯示基準扁平檢索經常撈取與原始出處幾乎無詞彙重疊之文檔。 [出處：Page 11-12, Retrieval quality, lines 1091-1126, Figures 7-8]
  - 生成品質與查詢耗時比較（N = 50 組查詢，對照人工核驗標準答案）：在生成回答評估中，`Topic-RAG` 的 BERTScore Recall 最高達 0.95，多數樣本之 Precision 與 F1 維持於 0.85 以上（Figure 9）；在 ROUGE-1、ROUGE-2 中位數高於 `Base-RAG`，且 ROUGE-L 與 ROUGE-Lsum 中位數約落於 0.2–0.3，高於 `Base-RAG`（Figure 10）；在 UniEval 多維度評分上亦展現更緊密之箱型圖分佈與更少低分離群值（Figure 11）。在單筆與 5 筆查詢耗時測試中（Figures 12–13），`Topic-RAG` 因僅檢索主題子集，於少量檢索文檔下處理時間大幅低於必須全庫窮舉搜尋而耗時恆定高檔的 `Base-RAG`（惟原文僅以箱型圖與折線圖呈現分佈趨勢，全文未提供精確平均數/標準差數值表及 $t$、$F$、$p$ 等推論統計檢定值與效果量）。 [出處：Page 12-13, Generation quality, lines 1162-1219, Figures 9-13；全文檢驗，原文未提供初級推論統計檢定數值]
- **質性發現與核心主題：**
  - 抽象史學概念與隱微修辭捕捉潛力：在 `Topic-RAG+` 針對 9 道複雜史學查詢（每次動態檢索 100 篇文檔，Table 1）的個案評估中，系統能有效檢索傳統關鍵字難以捕捉的抽象主題（如「科學專家論述」、「媒體恐懼修辭」、「環境主義萌芽」），例如於 Query 5 精準引述《新蘇黎世報》（*Neue Zürcher Zeitung*）剖析大眾媒體誇大負面訊息加劇大眾心理焦慮之段落，並於 Query 3 與 Query 8 辨識出 Hans-Rudolf Lutz、Otto Luscher 等核電與核廢料爭議人物及其立場。 [出處：Page 14-16, Case study, Table 1, lines 1305-1308, 1484-1517]
  - 強烈「籠統摘要偏好（Summarization Preference）」與結構化指令遵循落差：歷史學者指出系統傾向將所有查詢退化為泛泛的立場總結——當指令明確要求列出「特定個別文章清單」（Queries 2, 6, 7）、依「報紙標題分組製表」（Query 4）或分析「國內外政治報導比例」（Query 9）時，系統卻屢次以利益關係人觀點摘要取代逐篇引證，甚至在 Query 4 錯誤依主題而非報紙分組並產出長達 9,000 字難以處理的失控文本。 [出處：Page 15, Table 1, Queries 2, 4, 6, 7, 9; Page 16, lines 1488-1492, 1518-1526]
  - 最大主題磁吸偏誤（Topic 0 Bias）與版面切分雜訊引發之實體錯置：受 Topic 0（1,966 篇）主導影響，系統在 9 道史學查詢中有 6 道（Queries 1, 2, 5, 7, 8, 9）出現主題路由偏誤或過度窄化（如全國公投問題被鎖定至單一核電廠 Topic 0，或核廢料問題僅選 Topic 5 而遺漏 Topics 6, 8–10, 12–14, 16, 18–19 等 10 個相關主題）；此外，原始報紙版面切分瑕疵（Poor article segmentation）將兩篇獨立文章錯誤拼接，導致系統在 Query 3 將白冷外方傳教會總會長 Dr. Josef Amstutz 錯誤歸類為核廢料議題專家。 [出處：Page 15, Table 1, Queries 1, 2, 3, 5, 7, 8, 9; Page 16, lines 1498-1502, 1526-1530]

## 5. 批判性審視與方法學盲點 (Critical Limitations)
- **作者承認之限制：**
  - 原文未設獨立命名之 Limitations 章節，惟於 Dataset、Synthetic Q&A generation、Case study 與 Future work 章節自陳四項限制：(1) 量化基準集之 50 組合成 Q&A 全數侷限於「單篇文檔可答（Single-document-answerable）」題型，無法反映史學家跨文檔綜合推理需求，且人工挑題可能帶有非刻意選擇偏誤（Selection bias）；(2) 歷史報紙 OCR 辨識錯誤與版面切分瑕疵會引發檢索偽陽性/偽陰性與跨篇人物張冠李戴，且受版權限制無法公開原始語料；(3) 語料庫受 Topic 0 嚴重偏態主導引發主題選擇偏誤，且量化版 Llama 3.1 8B 偏向摘要而難以勝任比例統計、歷時比較與嚴格出處脈絡化；(4) 目前僅於約 4.7K 篇中型語料驗證，尚未擴展至 10 萬至 100 萬篇之真實檔案館規模與多跳問答（Multi-hop QA）。 [出處：Page 1, Abstract, lines 69-70; Page 8-9, lines 726-729, 788-793, 807-813, 825-828; Page 16, lines 1498-1532; Page 17, Future work, lines 1652-1676]
- **審查者獨立批判（對抗性審稿視角）：**
  1. 【內部效度與評估循環性致命威脅——「同源模型自產自評」、「前 100 篇截斷抽樣」與「量化/質性版本偷換」】：第一，作者使用同一個 `Llama 3.1 8B Instruct` 模型生成合成問答作為 Ground Truth（Page 9, lines 822–824），再用同一個 `Llama 3.1 8B Instruct` 作為 RAG 生成器產出回答並計算 ROUGE 與 BERTScore（Page 7, lines 699–701; Page 11, lines 1073–1075），形成嚴重的「生成—評測同源循環偏誤（Generator-Evaluator Stylistic Circularity）」；第二，合成題庫僅由 4,711 篇中的「前 100 篇文檔（first 100 documents）」抽樣生成（Page 8–9, lines 800–801），未對 20 個主題做分層隨機抽樣，極可能過度代表高頻之 Topic 0 而掩蓋長尾小主題的檢索失敗；第三，作者在量化基準僅評測未分塊之 `Topic-RAG`，到了質性史學個案卻改測加入語意分塊之 `Topic-RAG+`（Page 2, lines 198–200; Page 14, lines 1297–1299），全文完全欠缺 `Topic-RAG+` 對比 `Topic-RAG` 的量化消融實驗（Ablation Study），無法證實語意分塊的獨立量化貢獻。 [批判視角參照：Shadish, Cook, & Campbell, 2002; 對照原文 Page 7-9, 11, 14]
  2. 【統計結論效度與多語史學構念矛盾——零推論統計檢定，且「免費機器英譯管線」消解原始法/德語時代修辭】：在統計結論效度上，作者僅憑 50 題箱型圖視覺落差（Figures 7–11）即宣稱顯著優於基準，全文未報告任何平均數、中位數或四分位距精確數值表，亦未執行成對樣本檢定（如 Wilcoxon signed-rank test 或 paired $t$-test、$p$ 值與效果量），且於比較查詢耗時（Figures 12–13）時完全忽略 `Topic-RAG` 前置全庫嵌入、UMAP 降維與 HDBSCAN 聚類之龐大離線建庫成本；在構念效度上，作者雖於第 3 頁強調選文施作於「原始法文與德文文本而非機譯本」，卻於第 8 頁將全部史料經由非官方 Python `googletrans (3.1.0a0)` 批次翻成英文後才做單語英文嵌入與主題建模，僅以 `gpt-3.5-turbo` 與百篇抽檢背書——1970 年代法/德語報刊在核能論戰中的雙關、反諷與微妙意識形態措辭（正是作者欲捕捉的「Zeitgeist」與 Query 7「表面中立之隱微偏見」）在免費機譯過程中極易遭平滑化抹除，構成方法學上的自我矛盾。 [批判視角參照：Appelbaum et al., 2018; Wallace & Wray, 2021; 對照原文 Page 3, lines 231-233; Page 8, lines 734-751; Page 11-13, Figures 7-13; Page 14-15, Case study]
  3. 【生態效度與架構脆弱性——「硬性主題閘門過濾（Hard Topic Gating）」導致不可逆的檢索召回斷崖】：`Topic-RAG` 強制僅檢索軟聚類機率達最高主題機率 50% 以上之主題桶（Page 6, lines 615–632），缺乏全庫稠密或詞彙檢索（如 BM25）之混合備援機制；一旦前端主題分類器誤判或受巨型主題（Topic 0 佔 41.7%）磁吸，所有位於其他主題桶內的正確文檔即遭百分之百封殺。這直接解釋了為何在專家擬定的 9 道真實史學問題中，竟有高達 6 題（66.7%）發生主題漏選或錯選（Table 1）——證明在主題規模極度不均的真實學術文獻庫中，硬性前置主題過濾極易製造系統性的「檢索視野盲區」。 [批判視角參照：Booth et al., 2016; 對照原文 Page 6, lines 615-632; Page 15, Table 1; Page 16, lines 1526-1530]

## 6. 對本研究 PROJECT.md 的直接啟發 (Actionable Insights)
- **對 RQ1（教學設計與鷹架）的啟發：**
  - 強化「語意分塊 + 結構化元數據溯源（UID / CID Provenance）」與「避免硬性前置主題裁切」之雙重檢索鷹架：`Topic-RAG+` 針對長篇文檔（原文明確點出涵蓋「scientific research papers」，Page 14, line 1283）在切分語意區塊時強制綁定文檔與區塊位置識別碼以供交叉查證（Page 7, lines 652–658; Page 14, lines 1264–1277），並開放使用者依問題複雜度彈性調整檢索數量而非僵化套用固定 Top-k（Page 7, lines 639–651）。這一方面印證本研究本機 `paper_retriever_mcp.py` 強制保留 `[年份_作者.md, 章節]` 出處標籤的架構合理性，可於課堂引導碩士生依「單點概念查證（低 `top_k`）」與「跨篇主題綜整（高 `top_k`）」動態調控檢索廣度；另一方面，該文因硬性主題過濾導致 6/9 題主題窄化的教訓警示我們：在碩士班文獻探討鷹架中，應維持「先全庫語意向量檢索、後由人機協同建立閱讀卡片與主題樹」的漸進流程，切勿在檢索前端做黑盒子自動主題過濾而窄化學生的跨領域視野。 [對接 PROJECT.md RQ1; 參照 Murugaraj et al. Page 6-7, 14-16]
- **對 RQ2（認知歷程與轉變）的啟發：**
  - 與本 RQ 無直接關聯（本文為數位人文歷史報紙 RAG 檢索系統開發與計算/專家個案評測研究，未納入學生或學習者受試樣本，亦未對研究動機、自我調節學習或認知負荷進行任何量表施測與歷程分析，此處依防硬填紀律誠實標註無直接關聯）。
- **對 RQ3（人機協同瓶頸與實務障礙）的啟發：**
  - 精準揭示「LLM 籠統摘要傾向（Summarization Bias）」與「底層文本切分雜訊引發張冠李戴幻覺」兩大協作障礙：歷史專家在 Table 1 與第 16 頁一針見血指出，LLM 面對具體學術指令時極度傾向輸出「看似流暢卻缺乏誰在何時何地說了什麼（who exactly said what, where and when）」的泛泛立場摘要（Queries 2, 3, 6, 7）或高達 9,000 字的失控長文（Query 4），且當前端文本清洗/切分不良將兩篇文章誤併時，會直接產出「將傳教會神父誤植為核廢料專家」的隱蔽實體錯置幻覺（Query 3, Page 16）。這直接對應本研究 RQ3 中碩士生與 AI 協作寫作 Chapter 2 時最常踩入的陷阱——把 AI 產出的空泛公關式總結當成學術綜述，或因 PDF 雙欄排版雜訊而引用錯誤歸屬的論點；因此課堂教學必須強制要求學生以「七維閱讀卡片」逐項鎖定作者、樣本與頁碼錨點，並落實 PDF 轉 Markdown 清洗與人工原文覆核。 [對接 PROJECT.md RQ3; 參照 Murugaraj et al. Page 15-16, Table 1, lines 1488-1526]
- **本研究可推進的空間（Research Gap）：**
  - 跨越「單篇文檔問答與技術展示」邁向「跨文檔學術綜合推理與高等教育 Human-in-the-Loop 行動研究實證」：Murugaraj 等人在第 9 頁與第 17 頁坦承其量化評估完全受限於「單篇文檔可答（single-document-answerable）」問題，尚未解決真實學術探究最核心的「跨文檔多跳推理（Cross-document reasoning）」與「嚴格格式與出處控制」，且全文缺乏真實使用者在長期研究寫作歷程中的行為與認知實證。我們的碩士論文（`PROJECT.md`）正是在科學期刊文獻探討場域中，透過「本機雙檔解耦 RAG 索引 + 七維原子閱讀卡片結構化約束 + PRISMA 人機協同把關點」，引導 15 位碩士生從單篇文獻精讀推進至跨篇文獻探討矩陣寫作，並透過每週研究反思日記（`04_research_data/diaries/`）與文本分析，實證填補人機協同知識綜整在高等教育碩士論文寫作場域的教學實踐空白！ [對接 PROJECT.md 全文雙重目標與研究設計; 參照 Murugaraj et al. Page 9, lines 825-828; Page 16-17, lines 1518-1526, 1652-1670]

## 7. 核心原文引述與出處錨點 (Key Direct Quotes)
1. *"However, existing RAG models primarily rely on vector similarity matching, which limits their ability to capture latent semantic relationships between queries and documents. To address this limitation, we propose Topic-RAG, a framework that integrates topic modeling into the RAG pipeline to rerank retrieved results semantically."*
   — Section: Introduction, p. 2.
2. *"Since large documents are broken down into smaller chunks, the retrieval process becomes more efficient even when dealing with extensive document collections. This is particularly valuable for applications that require processing vast amounts of data, such as scientific research papers, legal documents or news archives."*
   — Section: Topic RAG+ to handle long documents, p. 14.
3. *"In its current configuration, the system displays a clear preference and strong performance for summarization. The research-motivated queries, on the other hand, require higher levels of abstraction (ratios, evolution over time, etc.) as well as precise contextualization. To a researcher, it matters who exactly said what, where and when."*
   — Section: Case study: Qualitative evaluation from a historian’s perspective, p. 16.
