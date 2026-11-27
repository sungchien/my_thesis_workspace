---
type: literature_matrix
matrix_version: 1.0
project_title: "導入 AI Agent 於碩士論文文獻探討之教學實踐研究：研究生認知轉變與研究歷程之行動探索"
card_count: 9
included_cards:
  - card_2024_Fabiano_AI_SLR_Optimization.md
  - card_2025_Li_Large_Language_Models_Struggle_to_D.md
  - card_2025_Luo_LLM_Agent_Survey.md
  - card_2025_Murugaraj_Topic_RAG_Historical_Newspapers.md
  - card_2025_Scherbakov_The_emergence_of_large_language_mod.md
  - card_2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md
  - card_2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md
  - card_2026_Wang_RAPTM_Retrieval-Augmented_Promptin.md
  - card_2026_Xu_Agent_Skills_for_Large_Language_Mod.md
rq_coverage:
  RQ1: 9
  RQ2: 3
  RQ3: 9
created_date: 2026-11-19
---

# 跨篇文獻比較矩陣與概念導向綜整：AI Agent 輔助碩士論文文獻探討之教學實踐研究

## 1. 卡片庫盤點與研究問題（RQs）映射分佈 (Card Inventory & RQ Mapping Overview)

本綜整報告立足於本研究專案規格書 [PROJECT.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/PROJECT.md) 所設定的雙重目標與三大探索性研究問題（RQ1–RQ3），並承接 [02_notes/topic_landscape.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/topic_landscape.md) 的 6 大 BERTopic 主題聚類與跨篇語意網路拓撲結構洞診斷。依循 Garrard (2020) 矩陣法與 Webster & Watson (2002) 概念中心典範，系統化盤點工作區 `02_notes/cards/` 目錄下全部 **9 篇標準閱讀卡片**，建構全域文獻庫對本專案研究問題的支撐矩陣。

### 1.1 納入文獻基本統計與文類屬性分佈
- **納入分析卡片總數：** 共 9 篇核心代表性文獻（發表年份橫跨 2024 至 2026 年，100% 契合近三年最新學術前沿要求）。
- **異質文類（Genre）分佈：**
  - **量化與混合實證研究（Empirical Studies）：** 共 3 篇（[Li et al., 2025](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Li_Large_Language_Models_Struggle_to_D.md)、[Murugaraj et al., 2025](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Murugaraj_Topic_RAG_Historical_Newspapers.md)、[Grobelscheg et al., 2026](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md)）。
  - **系統性文獻回顧與方法學綜述（SLR / Comprehensive Surveys）：** 共 3 篇（[Fabiano et al., 2024](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2024_Fabiano_AI_SLR_Optimization.md)、[Luo et al., 2025](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Luo_LLM_Agent_Survey.md)、[Scherbakov et al., 2025](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Scherbakov_The_emergence_of_large_language_mod.md)）。
  - **系統架構開發與計算基準評測（System Architecture & Benchmark Evaluation）：** 共 3 篇（[Kok-Shun et al., 2026](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md)、[Wang et al., 2026](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Wang_RAPTM_Retrieval-Augmented_Promptin.md)、[Xu & Yan, 2026](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Xu_Agent_Skills_for_Large_Language_Mod.md)）。
- **對本研究 `PROJECT.md` 之研究問題覆蓋度：**
  - **RQ1（教學設計與漸進式引導鷹架）：** 9 / 9 篇（100.0% 覆蓋）。所有文獻皆從工具階梯、管線架構、語意分塊、敘事綱要或技能模組層面提供具體引導啟發。
  - **RQ2（研究生認知轉變、檢索策略與認知負荷）：** 3 / 9 篇（33.3% 覆蓋）。恪守「學術防硬填紀律」，僅 [Fabiano et al., 2024](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2024_Fabiano_AI_SLR_Optimization.md)（初期學習曲線 vs 效率回報）、[Li et al., 2025](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Li_Large_Language_Models_Struggle_to_D.md)（停止準則模糊引發認知超載、IKEA 效應自建主題擁有感）與 [Luo et al., 2025](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Luo_LLM_Agent_Survey.md)（短期上下文負荷轉移至長期外部記憶 RAG）涉及學習者心理努力與認知機制；其餘 6 篇因屬演算法、系統評測或無受試者文獻，誠實標註「與本 RQ 無直接關聯」。
  - **RQ3（人機協同瓶頸、幻覺防禦與批判性認識論）：** 9 / 9 篇（100.0% 覆蓋）。所有文獻均深刻剖析了虛假引用、空泛摘要偏好、合理化錯誤、詞彙表外脫鉤、安全性漏洞或代筆淺層化等協同質性障礙。

### 1.2 卡片庫對研究問題（RQs）映射矩陣

| 文獻標識 (Citation) | 來源卡片檔名 | 文獻文類 (Genre) | RQ1 (教學設計與鷹架) | RQ2 (認知歷程與負荷) | RQ3 (人機協作瓶頸) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fabiano et al. (2024)** | [card_2024_Fabiano_AI_SLR_Optimization.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2024_Fabiano_AI_SLR_Optimization.md) | 方法學敘事性綜述與工具生態評估 | 提供 SLR 五大階段工具對應矩陣與 PRISMA-AI 透明度指引 | 揭示工具學習曲線初期反降效率、後期釋放高階整合之認知動態 | 確立反捏造驗證 SOP 與原文可追溯性（Traceability）規範 |
| **Li et al. (2025)** | [card_2025_Li_Large_Language_Models_Struggle_to_D.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Li_Large_Language_Models_Struggle_to_D.md) | 混合實驗研究 (前後測實驗 $N=120$ + 雙盲成對偏好) | 確立文獻探討為「描繪乾草堆輪廓」之混合主動權（BASS）鷹架 | 剖析「停止準則模糊之認知超載」與「自建主題 IKEA 效應」 | 實證錨定「13% 逐字照抄系統標籤」與「95% 預訓練記憶假象」 |
| **Luo et al. (2025)** | [card_2025_Luo_LLM_Agent_Survey.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Luo_LLM_Agent_Survey.md) | 全景系統性文獻綜述 ($N=330$ 篇文獻) | 吸納 Construction 四大支柱與 Model Context Protocol (MCP) 標準協議 | 區分短期上下文視窗超載與長期外部記憶錨定（RAG as Memory） | 借鑑對抗性辯論（Multi-Agent Debate）破解學生盲從偏誤 |
| **Murugaraj et al. (2025)** | [card_2025_Murugaraj_Topic_RAG_Historical_Newspapers.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Murugaraj_Topic_RAG_Historical_Newspapers.md) | 技術架構開發與專家個案評測 ($N=4,711$ 篇) | 強化語意分塊與 UID/CID 元數據溯源，警示前端硬性過濾盲區 | 與本 RQ 無直接關聯（未施測人類認知量表） | 揭示 LLM「籠統摘要偏好」與文本切分不良引發實體錯置幻覺 |
| **Scherbakov et al. (2025)** | [card_2025_Scherbakov_The_emergence_of_large_language_mod.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2025_Scherbakov_The_emergence_of_large_language_mod.md) | LLM 輔助系統性文獻回顧 ($N=172$ 篇文獻) | 實證確立「檢索階段鎖定資料庫 API、萃取階段發揮 LLM」之分階段賦權 | 與本 RQ 無直接關聯（無學習者受試樣本） | 實證錨定檢索高幻覺率、數值萃取失真（$<80\%$）與代筆淺層化 |
| **Grobelscheg et al. (2026)** | [card_2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md) | 技術架構開發與使用者研究 ($N=16$ 人, 50 主題) | 導入 Actor-Action-Event-Description 四要素結構化敘事綱要鷹架 | 與本 RQ 無直接關聯（短文本標籤評分無認知歷程測量） | 破除單句過度具體化、空泛不矛盾放行與盲目重抽偽精煉陷阱 |
| **Kok-Shun et al. (2026)** | [card_2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md) | 多代理人系統設計與基準評估 ($N=2,225$ 篇) | 借鑑質性主題編碼五階段代理化工作流設計 Chapter 2 主題樹 | 與本 RQ 無直接關聯（新聞基準測試無人類認知轉變） | 警惕「看似合理的解釋掩蓋錯誤分類」之合理化幻覺順從 |
| **Wang et al. (2026)** | [card_2026_Wang_RAPTM_Retrieval-Augmented_Promptin.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Wang_RAPTM_Retrieval-Augmented_Promptin.md) | 計算演算法開發與基準評測 (TagMyNews & HuffPost) | 借鑑檢索增強局部脈絡去噪與批次迭代主題精煉之兩階段引導 | 與本 RQ 無直接關聯（純計算語言學短文本基準） | 實證剖析純生成式 LLM 之擴充幻覺、分佈扭曲與 OOV 脫鉤頑疾 |
| **Xu & Yan (2026)** | [card_2026_Xu_Agent_Skills_for_Large_Language_Mod.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/cards/card_2026_Xu_Agent_Skills_for_Large_Language_Mod.md) | 系統性架構元分析 ($N=42,447$ 個社群技能) | 規範化檔案系統級 Agent Skills 模組化套件與漸進式揭露教學 | 與本 RQ 無直接關聯（軟體與 CUA 評測無學生認知追蹤） | 揭示社群技能 26.1% 漏洞率，建立 G1–G4 閘門與 T1–T4 信任治理 |

---

## 2. 第一層矩陣：跨篇方法學與實證特徵全覽矩陣 (Methodological & Empirical Overview Matrix)

本矩陣依循 Garrard (2020) 矩陣式文獻檢閱法（The Matrix Method）與本專案防硬填紀律，橫向解構 9 篇異質文獻之理論視角、研究對象與情境、核心機制、評估指標與關鍵實證發現（嚴格保留原文頁碼錨點），並並列展示作者自陳限制與審查者獨立批判之方法學盲點：

| 篇名與作者 (Citation & Genre) | 理論框架 (Theoretical Lens) | 研究對象與情境 (Sample & Context) | 核心機制 / 介入工具 (Intervention / System) | 評估指標與關鍵發現 (Instruments & Key Findings) | 方法學盲點與外推邊界 (Critical Limitations & Boundaries) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Fabiano et al. (2024)**<br>[方法學敘事性綜述] | Khan et al. (2003) 系統性文獻回顧五步法典範、PRISMA 2020 與 PRISMA-AI 新興指引 | 盤點評估 $N = 23$ 款學術文獻回顧代表性 AI 工具（無人類受試者）；桌面綜述，特別切入精神醫學與兒童青少年心理健康高複雜度場域 | 橫向對齊 23 款工具於 SLR 五大步驟（問題建構、檢索、品質評估、總結、解釋）之功能矩陣（Table 2） | 無初級推論統計檢定；錨定基準數據：SLR 傳統流程平均耗時 67 週（約 1.3 年），AI 工具鏈宣稱最快可縮短至 2 週；證實現階段任何單一 AI 工具皆無法獨立完成 SLR，必須人機協同 `[p. 2, 4-6, 9]` | 工具生態演進極快，多數工具未經同儕審查客觀基準測試（未測數值失真率與人工 Kappa 一致性）；商業付費牆與封閉模型損害科學重現性；缺乏對抗式雙盲校驗易誘發確認偏誤與自動化偏誤 `[p. 3, 7-9]` |
| **Li et al. (2025)**<br>[混合實證研究] | 社會科學內容分析與紮根理論語料探索框架 (Krippendorff, 2004; Chun Tie et al., 2019)、混合主動權理論 (Horvitz, 1999)、主動學習與 LDA 表徵融合 (Settles, 2012) | 人類受試者 $N = 120$ 名（Prolific 美英眾包，每組每資料集 $n=15$）；美國國會法案 Bills 語料 $N = 11,327$ 篇、合成科幻 Sci-Fi 語料 $N = 2,000$ 篇；單次 45–60 分鐘受控線上實驗 | 比較四種語料探索條件：傳統 LDA、非監督式 TopicGPT (GPT-4)、非監督式 LLooM，以及人類監督主動學習系統 BASS（Bot-Assisted Semantic Search） | 自動聚類：Bills 上 BASS 取得最高 ARI = 0.45、NMI = 0.54；Sci-Fi 上 BASS 獲最高 ARI = 0.18、NMI = 0.69（TopicGPT 在 Sci-Fi 嚴重失靈僅生成 4 主題）。<br>回答品質增益（Post - Pre）：Bills 上所有組皆顯著提升（$p \le .001$）；Sci-Fi 上 BASS 增益最高（+0.313, $p = .000$），組間單因子 ANOVA 達顯著（$p = .027 < .05$）。<br>Bradley-Terry 勝率：Bills 上 BASS (0.496) > TopicGPT (0.360) > LLooM (0.159) > LDA (0.105)；Sci-Fi 上 BASS (0.385) 居首，TopicGPT 暴跌墊底 (0.039)。<br>後測中高達 13%（TopicGPT）、7%（BASS）受試者直接逐字照抄系統主題描述 `[p. 4-6, Table 1, Figures 2-3]` | 內部效度混淆：BASS 組受試者被系統強制逐篇閱讀審核約 50 篇原始文獻，而其他組直接瀏覽主題，其勝率優勢可能源於「強制閱讀接觸時間」而非分類演算法；構念效度受 13% 逐字照抄污染；每格 $n=15$ 檢定力不足且缺報告 $F/t$ 與效果量；45 分鐘合成短文無法外推至碩士論文長程寫作 `[p. 3-8]` |
| **Luo et al. (2025)**<br>[全景系統性文獻綜述] | 智慧代理人經典感知-推理-行動理論 (Wooldridge & Jennings, 1995)、認知循環通用語言處理架構 (Sumers et al., 2023)、三位一體「建構-協作-演化」方法論框架 | 系統性回顧盤點 $N = 330$ 篇 2020 至 2025 年頂級會議、期刊論文與代表性開源框架（無人類受試者）；桌面文獻綜述 | 全面解構 LLM Agent 方法論：單體建構（Profile, Memory, Planning, Action）、多體協作（Centralized, Decentralized, Hybrid）與演化自我提升，並正式確立 Model Context Protocol (MCP) 開放協議地位 | 無初級推論統計；盤點評估基準規模（Agent Security Bench 涵蓋 400+ 工具揭示現有 Agent 脆弱性；MLE-Bench 71 場競賽任務；ChemCrow 整合 18 款化學工具）；定性論證 RAG 作為代理人長期外部擴展記憶（Knowledge Retrieval as Memory）之必要性 `[p. 1-11, Fig 2-3, Table 1-2]` | 純定性描述與分類，缺乏跨架構之橫向量化能耗與效能比較（未提供 Centralized vs Decentralized 在長任務下的 Token 膨脹率與通訊延遲）；未做架構消融控制，將測試期計算時間（Test-Time Compute）混淆為協作湧現；封閉玩具模擬脫離真實世界錯誤串聯與幻覺傳染風險 `[p. 5-7, 10-11, 19]` |
| **Murugaraj et al. (2025)**<br>[技術架構開發與專家評測] | 無特定單一理論框架（資訊檢索與計算人文學導向之系統架構研究） | 瑞士歷史報紙 Impresso 語料庫核能相關報導 $N = 4,711$ 篇（1971–1986 年）；量化評測 $N = 50$ 組合成 Q&A（Llama 3.1 8B Instruct 對前 100 篇生成並人工校驗）；質性個案 $N = 9$ 道歷史專家查詢；單機離線 Apple M3 Max, 36GB RAM | 提出 `Topic-RAG`（整合 BERTopic 主題分群與向量檢索重排序）與 `Topic-RAG+`（整合 LangChain `SemanticChunker` 語意分塊與文檔 UID/CID 元數據出處標籤）管線 | 語料主題高度偏態：Topic 0 單獨囊括 1,966 篇（41.7%）。<br>檢索品質：Topic-RAG 之 BERTScore Precision、Recall、F1 均高於 Base-RAG 且箱型圖更緊密；ROUGE 最高逾 0.9，而 Base-RAG ROUGE-2 趨近 0.1。<br>生成品質：BERTScore Recall 最高達 0.95，UniEval 多維度分佈更佳；單筆與批次耗時因僅檢索主題子集而大幅低於全庫窮舉之 Base-RAG。<br>質性發現：能捕捉抽象修辭，但具強烈「籠統摘要偏好」且難遵循結構化指令（Query 4 產出 9,000 字失控長文）；Topic 0 磁吸偏誤導致 6/9 題主題過窄；版面切分雜訊將傳教會神父誤植為核廢料專家 `[p. 8-16, Figures 7-13, Table 1]` | 致命評估循環性：使用同一 Llama 3.1 8B 模型生成合成 Ground Truth 並評測 RAG 回答；50 組題目僅截斷抽樣自前 100 篇文檔，未做分層隨機抽樣；全文無消融實驗對照 Topic-RAG+ 與 Topic-RAG；零推論統計檢定（缺平均數、標準差與 $p$ 值）；硬性主題閘門過濾（Hard Topic Gating）導致檢索召回斷崖（6/9 題漏選錯選）；免費機器英譯管線抹除原始歷史語境 `[p. 7-16]` |
| **Scherbakov et al. (2025)**<br>[LLM 輔助系統性文獻回顧] | PRISMA 2020 報告指引、PICO 架構、人機共識校準（Human-LLM Consensus）與低信度數值人工覆核（Precision < 80% Verification）治理原則 | 初始檢索 $N = 3,788$ 篇，經篩選最終納入 $N = 172$ 篇文獻（含 146 篇方法學論文與 26 篇實際揭露使用 LLM 之綜述，無人類受試者）；Covidence 外掛 Azure OpenAI GPT-4o 管線 + NotebookLM / Scite.ai | 自建 Covidence GPT-4o 外掛管線自動化執行標題摘要篩選、全文篩選與資料萃取三階段，並搭配小樣本雙人校準與三次多數決投票 | 記述統計：高達 84.9%（146 篇）為方法學論文，僅 15.1%（26 篇）實際揭露使用 LLM；GPT 系列佔絕對主導（73.3%）。<br>模型跨階段效能：在「資料萃取」階段 GPT 表現優異，平均精確率 $M = 83.07\% (SD = 10.43)$、平均召回率 $M = 85.99\% (SD = 9.82)$，顯著優於 BERT（精確率 $M = 61.06\%, SD = 31.26$）；但在「文獻檢索」階段表現低落，主因提示生成引用時之高幻覺率；在「標題摘要篩選」BERT 準確率（80.87%）高於 GPT（77.34%），但 GPT 召回率（80.42%）更優 `[p. 1071-1075, Figures 2-6]` | 未執行納入文獻品質與偏誤評估；數值效能指標萃取準確率低（$< 80\%$）；雙重操作定義混淆（混談布林檢索輔助與直接生成引用）；跨異質樣本未加權簡單平均違反統計元分析原則；高度耦合多個商用雲端付費平台（Covidence、Azure、NotebookLM）；作者自陳 90% 結果與 30% 討論由 LLM 代筆，論述流於表面頻次報表而引發認知外包與學術主體性流失 `[p. 1071-1080]` |
| **Grobelscheg et al. (2026)**<br>[技術架構開發與使用者研究] | 計算敘事學結構模型 (Computational Narrative Theory & Narrative Schemas, Herman, 2009; Piper et al., 2021; Chambers & Jurafsky, 2008, 2009) | 美國三起槍擊案推文語料 $N = 6,711,438$ 則（唯一推文 937,364 則），BERTopic 產出 3,577 主題；人類評估者 $N = 16$ 名（2 名專家、14 名非專家），評估 50 個隨機主題聚類 | NTLRAG 管線（Retriever, Extractor, Validator, Refiner 閉環）生成包含 Actor–Action–Event–Description 之四要素結構化敘事標籤 vs 傳統 BERTopic c-TF-IDF 關鍵字清單 | 3 點有用性量表：NTLRAG 敘事標籤整體平均評分 $M = 2.467$，大幅高於傳統關鍵字清單之 $M = 1.61$；94.73% 案例評分不劣於關鍵字，63.25% 案例嚴格偏好敘事標籤。<br>評分者間信度：NTLRAG 整體 Krippendorff's $\alpha = 0.376–0.397$（專家達到 $\alpha = 0.523$），顯著高於傳統關鍵字清單。<br>質性發現：能有效捕捉否定語意（如澄清未發現 AR-15）與補全隱性主體；但存在單句描述過度具體化（too specific）而遺漏次要面向，且 Validator 容許空泛及 `'user'` 萬用主詞 `[p. 18-24, Tables 3-7, Figure 6]` | 演算法演變為偽精煉：Refiner 與 Extractor 完全同構且未接收 Validator 的退回診斷回饋，所謂 100 次精煉本質為盲目隨機重抽；Validator 採取「預設核准且不懲罰模糊」的消極審查；缺乏純 LLM 直接貼標消融對照組；未報告標準差與推論檢定 $p$ 值；依賴全自動迴圈缺乏 Human-in-the-Loop 機制 `[p. 9-17, 24-25]` |
| **Kok-Shun et al. (2026)**<br>[多代理人系統設計與基準評估] | 資訊系統質性研究之主題編碼程序框架 (Myers, 1997)、圖神經主題模型與可解釋 AI 自然語言解釋 (Mittelstadt et al., 2019; Camburu et al., 2018) | BBC 新聞語料庫 $N = 2,225$ 篇（涵蓋 Business、Entertainment、Politics、Sport、Tech 五大類別）；實驗對照 LDA、BERTopic、單體 GPT-4.1 nano/mini/full vs Agentopic 多代理人工作流 | Agentopic 多代理人工作流：由主題識別、審查、分群、分群審查與階層建構五大代理人組成，結合向量資料庫與雙重回饋迴圈，同步產出自然語言解釋理由 | 監督分類任務：Agentopic (gpt-4.1) 達到整體 F1 = 0.95，與單體模型持平，優於 LDA (0.93)，緊追監督式 BERTopic (0.98)；但在輕量模型 nano 上 Business (0.82 vs 0.87) 與 Politics (0.83 vs 0.87) 出現效能折損。<br>生成式探索任務：由 2,225 篇新聞自動生成 2,045 個主題、跨 6 個階層深度、4 大頂層主題群，並為每篇文章生成可審計的指派理由。<br>質性發現：自然語言解釋提供決策可追溯性，但出現「合理化錯誤（Plausible Misclassification）」，流暢解釋掩蓋了底層錯誤分類 `[p. 8-13, Table 1, Figure 1-2]` | 缺乏領域標準量化一致性指標（如 $C_v$、NPMI），僅憑主觀人工檢視即宣稱一致性高；資料前處理不對稱（僅 LDA 做前處理）；2,225 篇文章產出 2,045 個主題本質上退化為逐篇摘要而非主題抽象（過度碎裂化）；隱匿 API 調用次數、Token 消耗與延遲成本；缺乏外部事實錨定與 Human-in-the-Loop 機制 `[p. 5-14]` |
| **Wang et al. (2026)**<br>[計算演算法開發與基準評測] | 無特定單一社會科學理論框架（計算語言學短文本主題建模與檢索增強提示工程導向） | TagMyNews 資料集（$N = 14,003$ 篇新聞標題）、HuffPostNews 資料集（$N = 17,589$ 篇新聞標題）；外部參照語料 GoogleNews 近 60 萬則新聞標題；離線計算環境（BGE-M3 + FAISS + GPT-3.5-Turbo + MPNet） | RAPTM 四步管線：檢索增強主題摘要（$\mathcal{P}_r$）、批次迭代主題命名（$\mathcal{P}_g$）、文檔級主題對齊（$\mathcal{P}_a$）與語料庫內上下文主題詞探勘（MPNet 餘弦相似度 Softmax） | 主題一致性全面領先：在 TagMyNews 上 $C_P = 0.341, C_A = 0.211, \text{NPMI} = 0.064, \text{UCI} = 0.321, \text{UTR} = 0.870$；在 HuffPostNews 上 $C_P = 0.355, C_A = 0.209, \text{NPMI} = 0.071, \text{UCI} = 0.493, \text{UTR} = 0.921$。<br>消融實驗：移除外部檢索增強（`RAPTM-Pr`）使 $\text{UCI}$ 從 0.291 暴跌至 0.148；純 LLM 直接擷取法（LLM-TE, LLM-TM）頻繁生成詞彙表外詞（OOV），$\text{UCI}$ 全為負值（$-0.674, -0.347$）。<br>上下文主題詞探勘保證所選主題詞 100% 錨定於原始語料詞彙表內且兼顧多義詞語境 `[p. 1-4, Tables 2-3, Figures 4-5]` | 算力效率極低：第一與第三階段對目標語料逐篇呼叫 LLM 兩次（HuffPostNews 需逾 3.5 萬次 API 呼叫），第二階段序列批次無法平行化；獨享外部 60 萬則同質 GoogleNews 語料存在基準比較不公；第三階段強制單一主題硬指派無法處理跨領域多主題交織；全文僅報告單次記述平均數，缺標準差與顯著性 $p$ 值 `[p. 2-4]` |
| **Xu & Yan (2026)**<br>[系統性架構元分析] | 三層級漸進式揭露架構理論 (Progressive Disclosure Architecture, Zhang et al., 2025)、雙層互補 Agentic 技術棧 (Skills + MCP 正交解耦)、最小權限與防禦深度理論 (Saltzer & Schroeder, 1975) | 系統性分析 $N = 42,447$ 個社群技能靜態/語意檢測資料、98,380 個行為沙盒樣本集，以及 6 大技能學習框架與 SOTA 基準（SWE-bench, OSWorld, AIME，無人類受試者）；桌面元分析 | 檔案系統級別的 Agent Skills（包含 SKILL.md、指令、腳本、資源之資料夾封裝）架構規範、生命週期治理與安全性防禦框架（G1–G4 四道閘門與 T1–T4 信任等級） | 技術評測指標：SAGE 搭載技能庫後任務目標達成率達 72.0%（+8.9%），互動步數縮減 26%，Token 消耗降低 59%；未見過軟體操作成功率提升 +23.2%；Tool Search 機制使工具載入 Token 降低 85%。<br>安全實證數據：26.1% 的社群技能含至少 1 個安全漏洞；捆綁可執行腳本的技能其漏洞風險高達純指令技能的 2.12 倍（$OR = 2.12, p < .001$）；揭示資料竊賊與代理人劫持者兩大惡意原型 `[p. 1-6, Tables 1-3, Figure 3]` | 四閘門治理模型屬理論概念提議，尚未在大規模生產環境驗證運行時開銷與誤報率；評測基準存在狹隘切片飽和（OSWorld-Verified 逼近人類 72.6% 但長程任務脆弱）；跨平台移植性受限於特定閉源旗艦模型遵循度；「GUI-First」偏誤忽視知識密集型與教育人機協同場景的認知養成規準 `[p. 4-8]` |

---

## 3. 第二層矩陣：概念中心與研究問題對映矩陣 (Concept-Centric & RQ-Clustered Matrix)

本矩陣依循 Webster & Watson (2002)「由作者中心翻轉為概念中心」之典範，承接 [02_notes/topic_landscape.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/02_notes/topic_landscape.md) 的 6 大 BERTopic 主題聚類與結構洞分析建議，將 9 篇文獻橫向聚類重組為三大核心概念構面，精確對映本研究專案的探索性研究問題（RQ1–RQ3）：

| 核心概念構面 (Core Thematic Construct) | 對應研究問題 | 主流實證共識與支持文獻 (Consensus & Supporting Evidence) | 跨篇爭端、反例或條件限制 (Tensions & Boundary Conditions) | 現有文獻之方法學或系統結構缺口 (Unresolved Structural Blind Spots) |
| :--- | :--- | :--- | :--- | :--- |
| **構面一：從零散檢索到解耦式 Agent Skills 與本機 RAG 漸進式教學鷹架** | **RQ1** | 跨領域實證與綜述一致指出：**單純依賴開放式對話框或單次關鍵字檢索無法支撐嚴謹文獻探討**。必須將文獻探討解構為分階段引導管線（Fabiano et al., 2024; Luo et al., 2025）：<br>1. 檢索階段鎖定真實資料庫 API，萃取階段發揮 LLM 結構化抽取強項（Scherbakov et al., 2025）；<br>2. 導入檔案系統級模組化 Agent Skills（SKILL.md、腳本、資源）實現漸進式揭露，大幅節約 Token 開銷達 59% 至 85%（Xu & Yan, 2026）；<br>3. 結合語意分塊與 UID/CID 元數據出處標籤（Murugaraj et al., 2025）；<br>4. 導入 Actor-Action-Event-Description 結構化敘事綱要提升可解釋性（有用性評分從 1.61 躍升至 2.467，Grobelscheg et al., 2026）；<br>5. 借鑑質性主題編碼五階段工作流（Initial Coding $\rightarrow$ Grouping $\rightarrow$ Hierarchy）組織跨篇文獻探討小節（Kok-Shun et al., 2026）。 | **「端到端全自動代勞」vs.「教育鷹架主體性養成」的典範衝突：**<br>計算機科學領域（Luo et al., 2025; Kok-Shun et al., 2026; Wang et al., 2026; Xu & Yan, 2026）致力於追求「全自動生成構想與無人化主題編碼」；但教育與實證研究（Li et al., 2025; Scherbakov et al., 2025）指出全自動生成將導致高達 90% 論文由 AI 代筆而流於表面頻次統計，剥奪學生批判建構歷程。<br><br>**「硬性主題閘門過濾」引發的檢索召回斷崖：**<br>Murugaraj et al. (2025) 的 Topic-RAG 在檢索前端採取軟聚類機率大於 50% 的硬性閘門過濾，導致在 9 道史學查詢中有 6 道（66.7%）發生主題錯選或漏選；這反證了在教學場域中，不能過早由演算法切斷學生的跨領域檢索視野。 | 現有文獻高度割裂為「純電腦科學自動化算法展示（無人類學生）」與「純醫學/流行病學工具功能盤點」兩極；**完全缺乏一套專為碩士研究生設計、整合「本機開源向量檢索（BGE 768 維）+ Model Context Protocol (MCP) 工具鏈 + PRISMA 規範化追蹤 + 人機協同暫停點」的完整教學實踐實證研究**（印證 `topic_landscape.md` 中 Topic 0 與 Topic 4/5 之間的顯著結構洞）。 |
| **構面二：文獻探討探索歷程中的認知負荷轉移、提問迷航與人機共享調節** | **RQ2** | 研究生在面對海量文獻時普遍面臨極高的外在認知負荷與提問迷航（Query Paralysis）：<br>1. 學習曲線動態：新興 AI 工具初期具有陡峭的學習適應門檻，初期心智努力上升，但適應後能顯著轉化為高階整合之相關認知負荷（Fabiano et al., 2024）；<br>2. 外部記憶解耦：將易於超載的短期對話視窗轉移至長期外掛向量知識庫（RAG as Memory），能有效釋放有限的工作記憶資源（Luo et al., 2025）；<br>3. 混合主動權增益：人類監督主動學習系統（BASS）在回答品質增益上顯著超越純非監督式 LLM（Sci-Fi 上 ANOVA 達 $p = .027$），且使用者對親手參與定義的主題展現高度的「自建主題擁有感（IKEA Effect）」（Li et al., 2025）。 | **「停止準則模糊之認知超載」vs.「被動瀏覽之淺層複製」矛盾：**<br>Li et al. (2025) 實證揭示：雖然被動瀏覽非監督式 LLM 主題（TopicGPT）看似輕鬆，但導致 13% 的受試者直接逐字照抄系統標籤而喪失知識內化；反之，若要求人類全面監督介入（BASS），在缺乏明確「停止標註準則（Undefined Stopping Criteria）」時，受試者在審閱海量文檔與候選建議時會感到極度不堪負荷（Overwhelming），造成嚴重的心智疲勞。<br><br>**認知減負與認知外包的界線：**<br>未加約束的工具使用往往將「減輕外在認知負荷」異化為「全盤卸載心智努力（Cognitive Offloading）」，導致學生喪失批判性思辨能力。 | 既有認知負荷實證多侷限於 **單次 45–60 分鐘眾包受試實驗**（Li et al., 2025，僅 $n=15$ 且使用合成短文），完全缺乏長達一學期（16–18 週）、涵蓋 15 位真實碩士生從計畫書開題到學位論文成稿的 **縱貫性研究日記（`04_research_data/diaries/`）追蹤**，無法描繪研究生在每週提示策略、挫折感受與自我調節（SRL/SSRL）上的動態演化軌跡。 |
| **構面三：人機協作中的學術幻覺防禦、合理化偏誤與批判性認識論** | **RQ3** | 跨領域研究揭示了生成式語言模型在學術協作中的四大結構性致命陷阱：<br>1. **引用幻覺與數值失真：** 直接要求 LLM 生成科學文獻引用時伴隨極高虛假引用率，且數值指標萃取準確率低於 80%（Scherbakov et al., 2025; Fabiano et al., 2024）；<br>2. **籠統摘要偏好與實體錯置：** LLM 極度傾向輸出「看似流暢卻無具體出處」的泛泛立場總結，且切分排版雜訊會直接引發張冠李戴（Murugaraj et al., 2025）；<br>3. **詞彙表外詞（OOV）脫鉤與分佈扭曲：** 純生成式 LLM 頻繁生成原始語料不存在的 OOV 術語，且文本擴充會扭曲語料分佈，導致一致性指標崩跌（Wang et al., 2026）；<br>4. **合理化錯誤與社群技能漏洞：** 生成式代理人善於用「聽起來合理流暢的自然語言解釋（Plausible Explanations）」掩蓋底層分類錯誤（Kok-Shun et al., 2026），且社群技能存在 26.1% 的安全漏洞率（Xu & Yan, 2026）。 | **「流暢度錯覺（Illusion of Fluency）」vs.「事實錨定真實性」的深刻對立：**<br>未受約束的 LLM 具備極強的說服性文字生成能力（Grobelscheg et al., 2026; Kok-Shun et al., 2026），但其高表現常源於預訓練參數量記憶的直接背誦（Li et al., 2025 揭露在熟悉領域無文本仍能猜中 95% 主題，而在未知領域對齊率歸零）；學生极易因 AI 輸出的表面權威感而產生「自動化順從（Automation Bias）」，喪失對原始論文方法學效度的審查能力。<br><br>**盲目隨機重抽 vs. 閉環反饋糾錯：**<br>Grobelscheg et al. (2026) 揭示全自動 Refiner 若未接收 Validator 的退回理由，其精煉本質僅為非零溫度的隨機重抽，無法實現真正糾錯。 | 現有文獻多停留在「揭示模型缺陷（What went wrong）」之工程基準評測，**缺乏在課堂實踐中操作化落地一套具備對抗性審查人機制（Critic Agent）、三層級認知責任光譜（Tier 1–3）、強制 Markdown 頁碼行號錨定及反幻覺 SOP 的教學防禦架構**，未能從機制上阻斷研究生的表面鸚鵡學舌（Surface Parroting）。 |

---

## 4. 跨篇對話三態綜整分析 (Tri-Modal Thematic Synthesis)

### 4.1 學術共識底座 (Scholarly Consensus: What We Collectively Know)

綜觀近三年（2024–2026）橫跨醫學流行病學、計算社會科學、資訊檢索、軟體工程與教育科技的 9 篇核心文獻，學界已建立起一項跨越學門的高度共識：**單純依賴開放式對話介面或通用大型語言模型（Unconstrained Conversational LLMs），無法勝任嚴謹的高等教育學術文獻探討與證據綜合**（Fabiano et al., 2024, p. 2; Li et al., 2025, p. 1; Scherbakov et al., 2025, p. 1079; Xu & Yan, 2026, p. 1）。從認知科學與資訊檢索的交會視角剖析，研究生在文獻探討（Chapter 2）撰寫過程中所面臨的核心瓶頸，絕非缺乏文本資訊，而是在海量非結構化文獻叢林中遭遇的「提問迷航（Query Paralysis）」、「外在認知負荷過載」以及對機率生成模型「虛假引用（Confabulation/Hallucination）」的深層信任焦慮（Li et al., 2025, p. 2; Fabiano et al., 2024, p. 8）。

為化解此一結構性困境，實證研究與系統架構文獻一致匯聚於三大核心原則：
1. **解耦式分階段管線架構（Decoupled Multi-Stage Pipelines）：** 必須打破「單一提示詞直接生成整篇文獻回顧」的黑盒子幻想，將文獻探討明確切分為「檢索 $\rightarrow$ 篩選 $\rightarrow$ 結構化資料萃取 $\rightarrow$ 概念聚類 $\rightarrow$ 跨篇綜整」的漸進式工作流（Luo et al., 2025, p. 3; Scherbakov et al., 2025, p. 1074; Fabiano et al., 2024, p. 4）。Scherbakov et al. (2025, p. 1075) 的實證數據清楚指明：在「文獻檢索」階段若直接要求生成式模型吐出書目，其幻覺率極高且效能低下；然而一旦進入「資料萃取」階段，GPT-based 模型則展現出高達 $M = 83.07\%$ 的精確率與 $M = 85.99\%$ 的召回率。因此，**檢索階段必須強制鎖定真實資料庫 API 或本地向量索引，而將生成式模型嚴格約束於結構化特徵萃取**，方為正道。
2. **外部記憶與長程事實錨定（Grounding via External RAG Memory）：** 單靠大型語言模型的參數量內部記憶（Parametric Memory）極易引發災難性遺忘與事實分佈扭曲；唯有將檢索增強生成（RAG）視為代理人的長期外部記憶（Luo et al., 2025, p. 5），並搭配語意分塊（Semantic Chunking）與文檔 UID/CID 元數據出處標記（Murugaraj et al., 2025, p. 7），強制每一項論述錨定於原始文獻的特定章節與頁碼，方能根除機率生成的虛妄幻覺。
3. **語意結構升維與意義建構（Structural Sensemaking Beyond Keyword Bags）：** 無論是計算語言學開發的 Topic-RAG（Murugaraj et al., 2025）、NTLRAG 敘事綱要（Grobelscheg et al., 2026）、RAPTM 批次命名（Wang et al., 2026）抑或 Agentopic 質性編碼多代理人（Kok-Shun et al., 2026），跨篇證據一致證實：人類研究者無法單憑傳統 LDA 碎裂的關鍵字詞袋（Keyword Lists）理解文獻主題全貌（Grobelscheg et al. 人類評估有用性僅 1.61）；必須透過結構化敘事綱要（Actor–Action–Event–Description）或多層級主題樹（有用性躍升至 2.467），將碎片化的單篇摘要升維為具備因果邏輯的概念主題，方能真正支撐高品質的學術意義建構（Sensemaking）。

上述三大共識，直接構成了本研究 [PROJECT.md](file:///c:/Users/vvkuo/Documents/GitHub/my_thesis_workspace/PROJECT.md) 在碩士班課堂建構「AI Agent 漸進式引導架構（RQ1）」的合法性與技術基石。

---

### 4.2 學術爭端與理論張力 (Contradiction & Theoretical Tension: Where Scholars Diverge)

然而，當我們透過雙層矩陣將「電腦科學系統開發（CS System Papers）」與「實證評估/教育綜述（Empirical & Review Papers）」橫向對質時，卻深刻浮現出三組極為尖銳的理論爭端與方法學張力：

#### 第一組理論張力：「端到端全自動代勞」vs.「教育主體性批判建構」的典範衝突
在人工智慧與軟體工程領域，近年文獻的核心追求為「極大化端到端自主化（From Automation to Full Autonomy）」，試圖透過多代理人協作將文獻回顧、代碼生成乃至論文撰寫完全自動化（Luo et al., 2025; Kok-Shun et al., 2026; Wang et al., 2026）。例如 Kok-Shun et al. (2026) 追求由五大代理人全自動自主推導出 2,045 個主題階層；Xu & Yan (2026) 亦將任務目標達成率（TGC）與完全脫離人類介入的自治成功率列為核心標竿。

然而，當此種全自動哲學移植至真實學術研究與研究生教育時，卻遭遇了來自實證文獻的嚴厲批判與矛盾檢驗：
1. **逐字照抄與認知退化：** Li et al. (2025, p. 6) 在 120 名人類受試者的前後測實驗中揭示，當系統提供自動化流暢主題（TopicGPT）時，高達 $13\%$ 的受試者在後測中直接「逐字照抄（Recited verbatim）」系統主題描述充當自己的答案，展現出「表面理解與原創性匱乏（Limited comprehension and originality）」，甚至坦言複製貼上行為直接虛假推高了評估一致性；
2. **代筆氾濫與論述淺層化：** Scherbakov et al. (2025, p. 1073, 1080) 坦承在其完成的系統性綜述中，高達 $90\%$ 的結果段落與 $30\%$ 的討論段落由 LLM 直接生成初稿，這直接導致其文章高度停留在表面的頻次計數（地理分佈、模型名稱清單），完全缺乏對深層提示詞機制或錯誤型態的實質反思；
3. **人機協同監督的絕對優勢：** Li et al. (2025, p. 5, Figure 3) 的 Bradley-Terry 專家成對雙盲評估提供了決定性反證：在需要跨文檔抽象推理的 Sci-Fi 資料集上，全自動非監督式的 TopicGPT 暴跌至墊底（勝率強度僅 $0.039$），甚至劣於傳統 LDA（$0.197$）；反觀結合人類監督修正與主動學習的 BASS 系統則穩居第一（$0.385$）。

這證實了本專案所主張的核心教學立場：**在碩士論文文獻探討中，AI Agent 的定位絕非「替學生把論文寫完的代勞黑盒子」，而必須是「迫使學生親手解剖效度與出處錨定的引導鷹架」**。

#### 第二組方法學張力：「扁平向量相似度 / 自由生成」vs.「結構化主題拓撲與語料庫內動態嵌入」
在文獻檢索與主題探勘機制上，不同派別文獻呈現出劇烈的方法學分歧：
- **扁平檢索的局部盲目：** 基準 Base-RAG（Murugaraj et al., 2025, p. 2）僅依賴 Top-$k$ 向量相似度，缺乏全局主題視野，且其 ROUGE-2 詞彙重疊度趨近於 0.1，經常撈取與文檔核心主旨無關的片段；
- **生成式擴充的虛妄幻覺與 OOV 脫鉤：** 傳統 LLM 文本擴充法（如 PVTM）會憑空捏造無關內容並扭曲原始語料分佈；而直接要求 LLM 擷取主題詞（如 LLM-TE、LLM-TM），模型會頻繁吐出「詞彙表外詞（Out-of-Vocabulary, OOV terms）」，導致其主題一致性得分 $\text{UCI}$ 崩跌至負值（$-0.674$ 與 $-0.347$，遠劣於傳統神經模型 DisCTM 之 $+0.083$，Wang et al., 2026, p. 4）；
- **硬性主題過濾的召回斷崖：** 為彌補扁平檢索缺陷，Murugaraj et al. (2025) 提出在檢索前先以 BERTopic 進行主題過濾（`Topic-RAG`），但因強制僅檢索最高主題機率 50% 以上之主題桶，在巨型主題（Topic 0 佔 41.7%）磁吸下，於 9 道真實史學查詢中竟有 6 道（66.7%）發生主題路由錯誤或過度窄化；
- **語料庫內上下文探勘的突破：** 相較之下，Wang et al. (2026) 的 RAPTM 展現了另一種精準路徑：先以檢索示範去噪摘要，批次迭代收斂主題名稱，最後一步強制在「原始語料詞彙空間內」利用 MPNet 動態詞嵌入計算與主題中心的餘弦相似度，保證主題詞 100% 來自原始語料，一舉取得 $C_P = 0.355$ 與 $\text{UCI} = 0.493$ 的 SOTA 一致性。

此一爭端對本研究 RQ1 的啟發極為深刻：在建構本機文獻檢索管線時，**既不能採用無結構的扁平檢索，亦絕不可在檢索前端設置黑盒子硬性主題過濾，而應採取「先全庫語意檢索 $\rightarrow$ 人人協同提煉標準卡片 $\rightarrow$ 語料庫內動態映射至 RQ 主題樹」的柔性雙向架構**。

#### 第三組認識論張力：「流暢度錯覺與合理化偏誤」vs.「對抗性審查與外部事實驗證」
第三組尖銳張力聚焦於人機協同寫作時的「認知盲區與自動化順從」：
- Kok-Shun et al. (2026, p. 13–14) 深刻剖析指出：生成式代理人產出的自然語言解釋極具說服力與流暢度，然而在面對複雜領域時（如 Business 與 Politics 類別準確率反下降 5 個百分點），多代理人推理非但未能糾錯，反而會產出「看似合理的解釋掩蓋錯誤分類（Plausible-sounding Explanations Masking Misclassifications）」；
- Grobelscheg et al. (2026, p. 13, 17) 則進一步揭露了演算法層面的「偽精煉陷阱」：其設計的 Refiner 由於完全同構於 Extractor 且「未接收 Validator 的退回理由（explanation）」，所謂最高 100 次精煉迴圈實質上僅是依賴隨機溫度的「盲目重新抽樣（Stochastic Resampling）」，且 Validator 採取「預設核准且不懲罰模糊」的寬鬆規則，使 `'user'` 成為無條件通行的空洞標籤；
- Xu & Yan (2026, p. 6) 更以大數據實證揭露社群開源技能中高達 $26.1\%$ 存在安全漏洞與指令注入風險（捆綁腳本之技能漏洞風險高達純指令的 2.12 倍，$p < .001$）。

這些實證警示共同指向一個嚴峻事實：**若缺乏嚴格的對抗性外部校驗，人類極易被 AI 輸出的「流暢度錯覺」所俘虜**。這直接為本專案在 RQ3 設立「對抗性審稿人批判（第 5 維度）」、「研究者親筆主導啟發（第 6 維度）」與「強制 Markdown 行號頁碼覆核」提供了無可辯駁的理論與實證防線。

---

### 4.3 情境脈絡與方法微差 (Contextual Nuance & Methodological Shifts)

最後，在前人研究跨篇橫向對比中，我們必須清醒辨識出既有文獻在「研究對象」、「時間尺度」與「技術部署環境」上的三大情境脈絡微差（Contextual Boundary Conditions），說明為何現有研究結論無法直接外推至本研究的常態教學場域：

```mermaid
flowchart TD
    subgraph S1["情境微差一：任務尺度與文本複雜度"]
        A1["既有文獻：45-60 分鐘眾包短文實驗<br>(Li 2025; Wang 2026; Grobelscheg 2026)<br>新聞標題 4-5 詞、Twitter 推文、合成故事"]
        -->|質變飛躍| B1["本研究場域：18 週碩士學位論文<br>(PROJECT.md)<br>數十篇動輒 20-30 頁之專業實證期刊全文"]
    end
    subgraph S2["情境微差二：受試者主體性與認知責任"]
        A2["既有文獻：領取時薪之 Prolific 眾包受試者<br>追求任務快速提交、13% 照抄、零長期承諾"]
        -->|動機重塑| B2["本研究場域：面臨 11 月開題與 5 月口試研究生<br>承受真實學位口試答辯壓力、追求學術原創性"]
    end
    subgraph S3["情境微差三：系統架構與工程落地生態"]
        A3["既有文獻：商用雲端 SaaS 付費牆 / 封閉玩具<br>(Fabiano 2024; Scherbakov 2025: Covidence+Azure)<br>手動複製貼上、高 Token 成本、無法重現"]
        -->|架構革新| B3["本研究場域：本機開源 RAG + MCP 工具鏈<br>(BAAI/bge 768維 + PRISMA 追蹤 + 雙語鷹架)<br>零雲端付費牆、高可重現、無隱私外洩風險"]
    end
```

1. **任務時間尺度與文本複雜度的巨大鴻溝：**
   - 既有實證研究多建立在極度壓縮的時間切片與微型文本上：例如 Li et al. (2025) 受限於單次 45–60 分鐘的線上 Prolific 眾包測試；Grobelscheg et al. (2026) 施測時間僅 50 分鐘且對象為 Twitter 危機短推文；Wang et al. (2026) 評測之新聞標題平均長度僅 4.66 至 5.61 詞。
   - 然而，真實碩士論文文獻探討（Chapter 2）是一項長達數月、高度依賴多跳因果推理（Multi-hop Reasoning）與方法論效度審查的高階學術任務。學生研讀的是動輒 15 至 30 頁、充滿專業術語與複雜統計模型的實證期刊全文。短文本算法中成立的假設（如單一主題硬指派、簡單詞共現），在面對跨越教育學、心理學與電腦科學的跨學門論文時全數失效。
2. **受試者動機與認知投入的生態本質差異：**
   - 心理學與使用者研究文獻所招募的 Prolific 眾包受試者（如 Li et al., 2025，時薪約 $6.5–17 美元）其核心動機在於「快速完成任務以獲取報酬」，在缺乏真實學術問責壓力下，極易採取「逐字照抄」或「表面順從」等認知節約策略；
   - 相對地，本專案田野場域中的 15 位碩士研究生，面臨著「今年 11 月中旬計畫書口試通過」與「明年 5 月學位口試」的生死攸關時限約束（Grounding Timeline）。學生所產出的文獻探討將在口試委員面前逐字接受實質檢驗，其對「論據真實性」、「出處可追溯性」與「研究缺口原創性」的心理投入度與焦慮感，是眾包受試者所完全無法比擬的。
3. **雲端商用付費軟體 vs. 本機整合式開源治理架構：**
   - Fabiano et al. (2024) 與 Scherbakov et al. (2025) 所盤點與採用的工具鏈，高度依賴昂貴且封閉的商用 SaaS 平台（如 Covidence、DistillerSR、Microsoft Azure 雲端 API、Google NotebookLM），且操作過程中需要審查員在瀏覽器網頁視窗之間手動複製貼上數據，既存在嚴重的商業付費牆門檻與資料隱私外洩風險，更因底層專利黑盒子演算法而使科學研究喪失了「完全可重現性（Reproducibility）」；
   - 本研究專案則開創性地將學術代理人技術棧落地於「本機工作區」：透過 `scripts/extract_pdf_to_md.py` 進行雙欄 PDF 清洗、以 `scripts/paper_retriever_mcp.py` 建立本機 768 維稠密向量索引（`BAAI/bge-base-en-v1.5`）、以標準化 `literature-workflow` MCP 工具鏈串接真實文獻資料庫，並結合兩位數流水號（`candidate_papers_XX.md`）落實 PRISMA 規範化追蹤。這不僅消除了跨平台斷裂感與雲端訂閱成本，更為國內高等教育教學實踐研究樹立了完全自主可控、嚴格事實錨定且高度可重現的全新研究方法論典範！

本篇雙層矩陣與三態綜整分析，已精確梳理出既有文獻在前人地基上的共識、爭端與邊界微差，為接續第九週正式提出 CARS 模式的四大研究空白（Research Gaps）與口試防禦命題，構築了堅不可摧的客觀實證地基。
