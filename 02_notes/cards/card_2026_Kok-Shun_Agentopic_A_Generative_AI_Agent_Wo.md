---
type: literature_card
card_version: 1.0
bibtex_key: kokshun2026agentopic
title: "Agentopic: A Generative AI Agent Workflow for Explainable Topic Modeling"
first_author: "Kok-Shun, Brice Valentin"
year: 2026
journal: "arXiv preprint arXiv:2605.00833"
doi: "https://doi.org/10.48550/arXiv.2605.00833"
source_md: "01_papers/extracted_text/2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md"
tags: [Agentic_Workflows, Explainable_AI, Topic_Modeling, Multi_Agent_Systems, Thematic_Coding, Large_Language_Models]
created_date: 2026-10-16
---

# 文獻卡片：Kok-Shun, Brice Valentin (2026) - Agentopic: A Generative AI Agent Workflow for Explainable Topic Modeling

## 1. 文獻元數據與引用標識 (Metadata)
- **標準引用 (APA 7th)：** Kok-Shun, B. V., Chan, J., Peko, G., & Sundaram, D. (2026). Agentopic: A generative AI agent workflow for explainable topic modeling. *arXiv preprint arXiv:2605.00833*. https://doi.org/10.48550/arXiv.2605.00833
- **研究領域：** 代理人工智慧工作流（Agentic AI Workflows） / 可解釋人工智慧（Explainable AI, XAI） / 自然語言處理與主題模型（Topic Modeling） / 資訊系統質性主題編碼自動化（Qualitative Thematic Coding Automation） [出處：Page 1, Abstract & Keywords; Page 2, Section 1, lines 23-25]
- **原始文件路徑：** `01_papers/extracted_text/2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md`

## 2. 核心研究問題與理論框架 (RQs & Theoretical Lens)
- **核心研究問題：**
  1. 如何設計一套結合生成式 AI（GenAI）與多代理人協作的工作流（Agentopic），在執行主題識別（Topic Identification）、驗證、階層化分群（Hierarchical Grouping）的同時，於各階段內嵌人類可讀的自然語言解釋（Natural Language Explanations），以解決傳統統計模型（LDA）與神經嵌入模型（BERTopic）缺乏推論透明度的黑盒子問題？ [出處：Page 1, Abstract, lines 7-8; Page 2, Section 1, lines 21-25]
  2. 在有種子標籤（Seeded Topic Identification）的監督分類基準測試中，Agentopic 多代理人架構與傳統 LDA、BERTopic 以及單體無代理人之 GPT-4.1 系列模型（nano、mini、full）相比，能否在不犧牲分類準確率（Precision, Recall, F1-score）的前提下提供決策可追溯性？ [出處：Page 1, Abstract; Page 7-8, Section 3.3, lines 114-135; Page 8-9, Section 4.1, Table 1]
  3. 在無預設種子標籤的生成式探索模式（Unseeded / Generative Topic Identification）下，Agentopic 如何自主發掘具備高語意一致性（Coherence）與廣度覆蓋率（Coverage）的多層級主題階層結構，並為原始資料集擴充可解釋性脈絡層？ [出處：Page 1, Abstract; Page 8, Section 3.4, lines 136-141; Page 9-11, Section 4.2-4.3]
- **支撐理論框架：**
  - 資訊系統質性研究之主題編碼程序框架（Qualitative Thematic Coding Process in Information Systems, Myers, 1997）：將質性研究中的「資料熟悉與初步編碼（Data Familiarization & Initial Coding）」、「主題分群（Thematic Grouping）」、「主題精煉（Theme Refinement）」與「階層主題詮釋（Thematic Interpretation）」操作化轉譯為五大專用代理人的協同認知流水線。 [出處：Page 2, Section 1, lines 23-24; Page 6-7, Section 3.2, lines 96-111; Reference [19]]
  - 圖神經主題模型之結構表徵理念（Graph Neural Topic Models, GNTMs, Zhu et al., 2023; Rajendran et al., 2024）與自然語言解釋型 XAI 典範（Natural Language Explanations in XAI, Mittelstadt et al., 2019; Camburu et al., 2018）：結合向量資料庫嵌入表徵與多層級樹狀關係，並以貼近人類認知的自然語言理由取代高門檻的機率分佈或數學解釋。 [出處：Page 4, Section 2.2, lines 55-58; Page 6, Section 3.2, lines 96-97; Page 13, Section 5.2, lines 231-234]

## 3. 研究設計與實證方法論 (Methodology & Context)
- **研究方法：** 代理人工智慧系統架構設計與計算基準實驗評估（Multi-Agent System Design & Computational Benchmark Evaluation，涵蓋有種子標籤之監督式分類量化評測與無種子標籤之生成式階層主題質性評估）。 [出處：Page 5-8, Section 3.1-3.4, lines 61-141]
- **研究對象與樣本量：**
  - 語料庫文件樣本量：採用公開之英國廣播公司新聞資料集（BBC News Dataset, Greene & Cunningham, 2006），共包含 N = 2,225 篇發表於 2004 至 2005 年間之新聞文章（涵蓋 Business、Entertainment、Politics、Sport、Tech 五大真實類別標籤），無人類受試者。 [出處：Page 5, Section 3.1, lines 65-68; Reference [13]]
- **研究情境：** 不適用（桌面計算實驗與演算法基準測試，無實體課堂或人類受試介入情境；實驗對比三大建模典範：LDA 搭配 TF-IDF 統計模型、BERTopic 搭配 all-MiniLM-L6-v2 與羅吉斯迴歸分類器、以及直接提示詞與 Agentopic 多代理人協作下之 GPT-4.1 nano/mini/full 三種規模模型）。 [出處：Page 7, Section 3.3, lines 115-129]
- **測量工具：**
  - 無心理或教育量表測量工具（量化分類評估採用各類別與整體平均之精確率 Precision、召回率 Recall 與 F1-score 指標；生成式主題探索採用內部語意一致性 Coherence、主題覆蓋廣度 Coverage 與自然語言解釋可讀性之人工定性檢視 Manual Inspection）。 [出處：Page 8, Section 3.3-3.4, lines 132-141; Page 10, Section 4.2, lines 181-184]

## 4. 關鍵實證數據與核心發現 (Empirical Findings)
- **量化統計結論：**
  - 無推論統計檢定（本篇為計算系統開發與基準資料集評測論文，原文未進行人類受試者實驗或假設檢定，未提供 F/t/p 值或標準差等推論統計數值）。 [出處：全文檢驗，原文未提供初級推論統計數值]
  - 整體分類效能比較（Overall F1-score）：在有種子主題識別（Seeded Topic Identification）任務中，Agentopic 搭載 gpt-4.1 達到整體 F1 = 0.95，與單體 gpt-4.1（F1 = 0.95）完全持平，優於傳統統計模型 LDA（F1 = 0.93），並緊追監督式嵌入分類模型 BERTopic（F1 = 0.98）；搭載 gpt-4.1-mini 時整體 F1 = 0.92（與單體 gpt-4.1-mini 持平）；搭載輕量級 gpt-4.1-nano 時整體 F1 = 0.87（略低於單體 gpt-4.1-nano 之 0.88）。證實多代理人結構化推理與解釋生成不會犧牲整體分類準確度。 [出處：Page 1, Abstract; Page 9, Section 4.1, Table 1, lines 154-170]
  - 五大類別細部表現（Per-Category F1-score）：Agentopic (gpt-4.1) 在五大領域表現分別為 Sport (0.99)、Entertainment (0.95)、Business (0.94，超越單體 gpt-4.1 之 0.93 與 LDA 之 0.91)、Tech (0.94) 與 Politics (0.93)；然而在輕量模型 gpt-4.1-nano 上，Agentopic 於主題邊界較模糊的 Business (0.82 vs. 單體 0.87) 與 Politics (0.83 vs. 單體 0.87) 出現輕微效能折損。 [出處：Page 9, Section 4.1, Table 1, lines 156-168; Page 12, Section 5.1, lines 217-218]
  - 無種子生成式階層規模（Generative Hierarchy Scale）：在無預設標籤模式下，Agentopic 自動由 2,225 篇新聞中生成了 2,045 個細粒度語意主題，並組織為跨越 6 個階層深度（Six Hierarchical Levels）、由 4 大頂層主題群（Entertainment and Media、Industry and Environment、Legal and Regulatory、Sports and Events）統攝之主題分類樹（其中 Entertainment 細分為 16 個子分支）。 [出處：Page 1, Abstract; Page 9-10, Section 4.2, lines 175-182]
- **質性發現與核心主題：**
  - 五大代理人協同與回饋修正閉環：系統由「主題識別代理人（Topic Identification Agent）」、「主題審查代理人（Topic Review Agent）」、「主題分群代理人（Topic Grouping Agent）」、「分群審查代理人（Group Review Agent）」與「階層建構代理人（Hierarchy Construction Agent）」組成，結合向量資料庫（Vector DB）儲存主題名稱與解釋嵌入，透過雙重「識別—審查」與「分群—審查—階層迭代」回饋迴圈實現模組化自我糾錯。 [出處：Page 6-7, Section 3.2, Figure 1, lines 85-113]
  - 內生性可解釋層（Explainability by Design）與資料集擴充：不同於事後解讀（Post-hoc Interpretation）的黑盒子聚類，Agentopic 在每個階段同步產出「單篇主題指派理由（Explanation）」與「主題群組描述（Generated Group Description）」，協助使用者追溯特定關鍵詞、財務數據或事件脈絡如何連結至上層主題，成功為 BBC 資料集增補可審計（Auditable）的自然語言解釋層。 [出處：Page 10-11, Section 4.3, lines 187-206; Page 13, Section 5.2, lines 231-234]
  - 跨類別語意重組與階層冗餘現象：在無種子生成模式下，原屬 BBC「Tech（科技）」類別的文章多數依其具體語意應用脈絡被重新分配至其餘四大頂層類別中；同時定性檢視亦發現部分階層出現結構冗餘（如 Figure 2 中 Sports and Athletics 節點下再次出現同名子群組 Sports and Athletics）。 [出處：Page 9-10, Section 4.2, Figure 2, lines 175-180; Page 14, Section 5.3, lines 243-244]

## 5. 批判性審視與方法學盲點 (Critical Limitations)
- **作者承認之限制：**
  - 缺乏量化一致性驗證與人機迴路校正（Lack of Quantitative Coherence Validation & Human-in-the-Loop）：系統目前預設生成式代理人的推理總是符合脈絡，缺乏客觀的量化主題一致性評分（Coherence Scoring）與人類介入修正迴路；錯誤的分類決策可能被「聽起來合理流暢的自然語言解釋（Plausible-sounding Explanations）」所掩蓋。 [出處：Page 13-14, Section 5.3, lines 237-242]
  - 主題階層結構不一致與父子節點冗餘（Structural Inconsistencies & Redundancy）：階層建構過程會產生同名父子節點重複（如 Sports and Athletics 之下包含 Sports and Athletics 子群組）以及原 Tech 類別被打散導致的結構清晰度下降，尚待引入自動化樹狀修剪（Tree Pruning）與冗餘合併機制。 [出處：Page 14, Section 5.3, lines 243-244]
  - 單一英語新聞領域與靜態語料限制（Untested Multilingual & Domain Generalizability）：實驗僅於英文 BBC 新聞資料集上驗證，尚未測試多語言環境，亦未在社群媒體短文本、科學期刊論文或法律文件等高複雜度專業語料上進行實證評估。 [出處：Page 14, Section 5.3, lines 245-248]
- **審查者獨立批判（對抗性審稿視角）：**
  1. 【構念效度威脅——缺乏標準化主題一致性指標與盲審信度之主觀評估偏誤】：作者雖引用 Röder et al. (2015) 強調主題一致性（Coherence）與覆蓋率（Coverage）之重要性，但在 Section 3.4 與 4.2 評估無種子生成之 2,045 個主題時，完全未計算任何領域標準量化一致性指標（如 $C_v$、NPMI 或 $U_{mass}$），亦未建立多位獨立編碼者之評分者間信度（Inter-rater Reliability / Cohen's $\kappa$），僅憑作者團隊主觀的「人工檢視（Manual Inspection）」與兩則正面案例即宣稱具備高度語意一致性，存在嚴重的確認偏誤（Confirmation Bias）。 [批判視角參照：Shadish, Cook, & Campbell, 2002; Appelbaum et al., 2018; 對照原文 Page 8, Section 3.4, lines 138-141 與 Page 10, Section 4.2, lines 183-184]
  2. 【內部效度與比較公平性瑕疵——資料前處理不對稱與「2,225 篇文檔產出 2,045 個主題」之過度碎裂化（Over-fragmentation）】：首先，作者在 Section 3.1 大篇幅詳述六步文本前處理管線，卻在 Section 3.3 坦承該前處理僅用於 LDA，而 BERTopic、GPT-4.1 與 Agentopic 皆輸入未處理原始文本（Raw Text），且 BERTopic 額外訓練了監督式羅吉斯迴歸分類器，導致基準比較條件缺乏嚴格對齊；其次，在僅有 2,225 篇新聞的語料庫中生成高達 2,045 個主題（平均每 1.09 篇文章就對應 1 個主題），本質上已退化為「逐篇文檔摘要標籤（Document-level Labeling）」而非真正的「跨文檔潛在主題抽象（Latent Topic Abstraction）」，作者卻將此過度碎裂化包裝為「高細粒度覆蓋」，混淆了主題模型的壓縮抽象本質。 [批判視角參照：Sutton & Staw, 1995; 對照原文 Page 5, Section 3.1, lines 69-81; Page 7, Section 3.3, lines 118-125; Page 9, Section 4.2, line 175]
  3. 【生態效度與工程擴展瓶頸——多代理人迭代之 Token 成本、延遲與「合理化幻覺（Rationalization Hallucination）」風險】：Agentopic 將單次主題推論拆解為五大代理人與多輪修正回饋迴圈（Figure 1），但全文完全隱匿了運行 2,225 篇文章所需的 API 調用總次數、Token 消耗量、收斂迭代輪數與計算延遲時間；更重要的是，當 Agentopic (gpt-4.1-nano) 在 Business 與 Politics 類別準確率比單體模型下降 4–5 個百分點時（Table 1），多代理人回饋非但未能糾錯，反而產生了誤導性的自然語言辯護，證實缺乏外部事實錨定的「純模型內部自審」極易在複雜專業領域引發「合理化錯誤（Plausible Misclassification）」的信任危機。 [批判視角參照：Wallace & Wray, 2021; 對照原文 Page 6, Figure 1; Page 9, Table 1; Page 12, Section 5.1, lines 217-218; Page 13-14, Section 5.3, lines 237-240]

## 6. 對本研究 PROJECT.md 的直接啟發 (Actionable Insights)
- **對 RQ1（教學設計與鷹架）的啟發：**
  - 借鑑「質性主題編碼五階段代理化（Myers, 1997 -> Agentopic）」設計跨篇文獻主題聚類與綜整鷹架：Kok-Shun 等人將資訊系統質性研究的「初步編碼（Identification）-> 編碼審查（Review）-> 主題分群（Grouping）-> 分群精煉（Group Review）-> 階層建構（Hierarchy Construction）」轉化為結構化工作流，並強制每個節點產出「自然語言分群理由（Group Description）」。這可直接轉化為本研究課程教導碩士生從「單篇原子閱讀卡片（Initial Coding）」走向「跨篇文獻探討主題樹（Literature Hierarchy）」的漸進式引導架構，要求學生與 Agent 在將多篇文獻歸入同一小節時，必須顯式寫出「分群命題與納編理由」，避免將 Chapter 2 寫成無邏輯的流水帳。 [對接 PROJECT.md RQ1; 參照 Kok-Shun et al. Page 2, lines 23-24; Page 6-7, Section 3.2, Figure 1]
- **對 RQ2（認知歷程與轉變）的啟發：**
  - 與本 RQ 無直接關聯
- **對 RQ3（人機協同瓶頸與實務障礙）的啟發：**
  - 警惕「看似合理的解釋掩蓋錯誤分類（Plausible-sounding Explanations Masking Misclassifications）」之自動化順從陷阱：作者在 Section 5.3 深刻指出，生成式代理人產出的自然語言解釋極具說服力，反而容易掩蓋底層的主題誤判（尤其在輕量模型面對語意重疊的複雜類別時，準確率甚至低於單次推論）。這直接命中本研究 RQ3 探討的學生「批判反思不足與過度依賴」瓶頸——當 AI Agent 為學生自動歸納文獻主題並給出流暢解釋時，研究生極易因「解釋流暢性錯覺」而全盤照收；因此在教學實踐中必須強制設計「人工覆核與階層修剪（Human-in-the-Loop Correction & Pruning）」檢核點，要求學生親自審視並修正 Agent 產出的冗餘或錯置主題。 [對接 PROJECT.md RQ3; 參照 Kok-Shun et al. Page 12, Section 5.1, lines 217-218; Page 13-14, Section 5.3, lines 237-244]
- **本研究可推進的空間（Research Gap）：**
  - 填補「全自動封閉代理管線」欠缺之「Human-in-the-Loop 教育實證與科學文獻領域驗證」空白：Kok-Shun 等人在結論與未來工作中明確承認，Agentopic 目前僅在 2004–2005 年的一般英文新聞語料（BBC Dataset）上進行全自動運行，嚴重缺乏「人類在迴路中的互動修正機制（User-in-the-loop Refinement & Feedback Loops）」以及在「科學期刊文獻（Scientific Journals）」領域的實證檢驗（Section 5.3, p. 14）。我們的碩士論文研究（PROJECT.md）一方面在研究方法上可借鑑其「向量嵌入 + 質性主題階層編碼」架構來分析 15 位學生的每週研究反思日記（04_research_data/diaries/）；另一方面更將「科學文獻主題分群與解釋」置於真實碩士班課堂的 Human-in-the-Loop 審核情境中，直接推進並實證檢驗了人機協同主題建構在高等教育學術寫作場域的真實效益與邊界！ [對接 PROJECT.md 全文研究定位與資料分析方法; 參照 Kok-Shun et al. Page 13-14, Section 5.3, lines 237-247]

## 7. 核心原文引述與出處錨點 (Key Direct Quotes)
1. *"We draw from Information Systems’ qualitative research process of thematic coding [19] to inform the design of a multi-agent workflow that systematically identifies, validates, and groups topics while providing human-readable explanations for each stage of the process."*
   — Section 1. Introduction, p. 2.
2. *"Rather than treating topic discovery as a one-shot statistical or embedding-based task, Agentopic operationalizes it as a sequence of agent-driven analytical steps. Each agent in the pipeline not only performs a specialized function, but also generates natural language explanations justifying its actions."*
   — Section 5.2. Explainability and Topic Modeling, p. 13.
3. *"Agentopic currently assumes that the generative agent’s reasoning is always contextually accurate, yet there is no mechanism for quantitative coherence validation or human-in-the-loop correction. Misclassifications may be masked by plausible-sounding explanations."*
   — Section 5.3. Limitations and Future Work, p. 13–14.
