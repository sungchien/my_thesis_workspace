---
type: literature_card
card_version: 1.0
bibtex_key: li2025haystack
title: "Large Language Models Struggle to Describe the Haystack without Human Help: A Social Science-Inspired Evaluation of Topic Models"
first_author: "Li, Zongxia"
year: 2025
journal: "Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)"
doi: "https://doi.org/10.18653/v1/2025.acl-long.375"
source_md: "01_papers/extracted_text/2025_Li_Large_Language_Models_Struggle_to_D.md"
tags: [Topic_Modeling, Large_Language_Models, Human_in_the_Loop, Active_Learning, Corpus_Exploration, Content_Analysis]
created_date: 2026-10-29
---

# 文獻卡片：Li, Zongxia (2025) - Large Language Models Struggle to Describe the Haystack without Human Help: A Social Science-Inspired Evaluation of Topic Models

## 1. 文獻元數據與引用標識 (Metadata)
- **標準引用 (APA 7th)：** Li, Z., Calvo-Bartolomé, L., Hoyle, A., Xu, P., Stephens, D., Dima, A., Fung, J. F., & Boyd-Graber, J. (2025). Large language models struggle to describe the haystack without human help: A social science-inspired evaluation of topic models. In *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*. Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.acl-long.375
- **研究領域：** 計算社會科學（Computational Social Science） / 主題模型（Topic Modeling） [出處：Page 1, Abstract, lines 5-8; Page 1-2, Section 1, lines 9-20; Page 2, Section 2, lines 27-35]
- **原始文件路徑：** `01_papers/extracted_text/2025_Li_Large_Language_Models_Struggle_to_D.md`

## 2. 核心研究問題與理論框架 (RQs & Theoretical Lens)
- **核心研究問題：**
  1. 在社會科學家探索大型文本語料庫的真實應用情境中，非監督式大型語言模型主題工具（TopicGPT、LLooM）、人類監督互動式 LLM 主題模型（BASS）與傳統機率主題模型（LDA）相比，究竟能幫助人類使用者從語料庫中學到多少實質知識並回答需跨文件綜合推理的研究問題？ [出處：Page 1, Abstract, lines 7-8; Page 1, Section 1, lines 17-18; Page 2, Section 2, lines 29-35]
  2. 非監督式 LLM 主題模型是否已具備取代傳統主題模型（如 LDA）以理解大型語料庫的能力？抑或在特定領域資料集（Domain-specific datasets）上仍受困於主題過度空泛（Over-genericity）、分類指派幻覺（Hallucination）與上下文視窗擴展性（Scalability）等結構性限制？ [出處：Page 1, Abstract, lines 7-8; Page 2, Section 2, line 35; Page 5-6, Section 5.3, lines 178-186; Page 7, Section 6.1, line 225]
  3. 透過結合 LLM 主題建議、人類監督修正（Human Supervision）與主動學習分類器（Active Learning Classifier）的互動式架構 BASS（Bot-Assisted Semantic Search），能否在降低人工逐篇標註負擔與 API 提示成本的同時，克服非監督式 LLM 的幻覺與過度空泛問題，產出更貼合使用者意圖的高品質主題與跨文本問答表現？ [出處：Page 1, Section 1, lines 19-20; Page 3-4, Section 4.1, lines 77, 101-104; Page 4-6, Section 5.1-5.3, lines 144, 186]
- **支撐理論框架：**
  - 社會科學內容分析與紮根理論語料探索框架（Content Analysis & Grounded Theory for Corpus Exploration, Krippendorff, 2004; Chun Tie et al., 2019）：界定大型語料探索並非單點事實檢索（Question Answering / Finding a needle in a haystack），而是如同紮根理論般系統性識別主題、連結跨篇文件資訊並運用複雜人類推理以描繪語料全貌（Describing the shape and contours of the haystack）的迭代歷程。 [出處：Page 1, Section 1, line 11; Page 2, Section 2, lines 29-30]
  - 混合主動權人機互動與演算法修正接受度理論（Mixed-Initiative Interaction & Overcoming Algorithm Aversion via Modifiability, Horvitz, 1999; Dietvorst et al., 2016）：指出當使用者被賦予控制權以修正不完美演算法的錯誤時，更願意採用系統並結合人類與 AI 的互補優勢提升精確度與生產力，據此設計允許使用者審核、修改或拒絕 LLM 候選標籤的互動迴路。 [出處：Page 3, Section 4.1, line 101]
  - 主動學習與機率潛在語意表徵融合框架（Active Learning with Latent Dirichlet Allocation Representations, Settles, 2012; Blei et al., 2003; Poursabzi-Sangdeh et al., 2016）：將預訓練 LDA 模型之文件主題分佈向量 $\Theta = \{\theta^d\}_{d=1}^D$ 附加至 TF-IDF 特徵編碼，以少量人類標註文件訓練主動學習分類器並自動推論未見文件之主題標籤，兼顧語意品質與大規模擴展性。 [出處：Page 3-4, Section 4.1, lines 87-91, 103]

## 3. 研究設計與實證方法論 (Methodology & Context)
- **研究方法：** 前後測組間受試者實驗設計（Two-stage Pretest–Posttest Between-Subjects User Study）結合自動化聚類與語意嵌入基準評測（Automatic Clustering & Embedding Similarity Metrics）、雙盲成對偏好評估（Bradley-Terry Pairwise Response Preference Evaluation）及質性使用者回饋分析。 [出處：Page 1-2, Section 1, lines 21-23; Page 2, Section 3, line 39; Page 2-3, Section 3.3, lines 57-67; Page 3, Section 4.1, lines 75-83; Page 6, Section 6, lines 188-196]
- **研究對象與樣本量：**
  - 人類受試者樣本：透過 Prolific 平台招募共 $N = 120$ 名位於美國或英國之受試者（過往核准率 $\ge 99\%$ 且至少完成 30 次提交），依 2 個資料集與 4 種工具條件（LDA、TopicGPT、LLooM、BASS）進行隨機分派，每組每資料集各 $n = 15$ 人（$4 \times 2 \times 15 = 120$）；其中 Bills 資料集受試者具社會科學背景，Sci-Fi 資料集受試者具英國文學背景；另招募具英語或社會科學背景之獨立標註者（每資料集 3 名）進行回答品質成對盲審。 [出處：Page 1, Section 1, line 21; Page 4, Section 5, line 118, footnote 7; Page 5, Section 5.3, line 176; Page 8, Section 9, lines 243-245]
  - 評測語料庫樣本：（1）Bills 資料集（Adler & Wilkerson, 2008）：美國第 110 至 114 屆國會法案摘要標準基準集（原含 32,661 篇，本研究收集納入 $N = 11,327$ 篇，具 21 個頂層主題與 112 個次級主題）；（2）Sci-Fi 合成資料集：受 Lam et al. (2024) 啟發，使用 LLaMA-3 70B 依據 16 個預設真實主題與需跨文件推理之問答對，合成生成 $N = 2,000$ 篇虛構科幻故事摘要，以控制並排除 LLM 預訓練參數量記憶之干擾。 [出處：Page 2, Section 3.1, lines 43-49]
- **研究情境：** 單次線上受控語料探索與跨文件綜合問答實驗（建議作答時長 45 至 60 分鐘，每位受試者僅限參與一次；基本時薪 $6.5 美元，若回答經微調 RoBERTa 檢測確認非 AI 生成且確實完成任務則提升至 $17 美元/小時）。前測階段受試者僅憑自身先備知識作答；後測階段則在獲派之主題模型介面（各組統一配備字串匹配與 TF-IDF 搜尋列）輔助下探索語料庫並回答相同問題。 [出處：Page 3-4, Section 4.1, lines 79-83, Figure 1; Page 4, Section 5, line 118; Page 8, Section 9, lines 243-245]
- **測量工具：**
  - Label-centric Clustering Metrics：Purity (Zhao, 2005）、Adjusted Rand Index (ARI, Sundqvist et al., 2022）與Normalized Mutual Information (NMI, Strehl & Ghosh, 2003）。 [出處：Page 4-5, Section 5.1, lines 130-132, Table 1]
  - 前後測回答自動化語意指標（基於 `ALL-MPNET-BASE-V2` 句子嵌入之餘弦相似度）：（1）回答一致性（Answer Consistency）：計算同組 $K$ 位受試者對同一問題回答兩兩嵌入之餘弦相似度平均值 $\frac{2}{K(K-1)}\sum \cos(a_i, a_j)$；（2）回答品質（Answer Quality）：計算受試者回答與標準參考答案（Gold Answer）嵌入之餘弦相似度，並以單因子變異數分析（One-way ANOVA）與單樣本 $t$ 檢定（檢驗後測減前測差值是否顯著大於 0）進行評估。 [出處：Page 2-3, Section 3.3, lines 59-65; Page 5, Section 5.2, lines 157-165, Figure 2]
  - 人類專家成對偏好評估（Pairwise Response Preference & Bradley-Terry Model）：由兩位社會科學專家制定評分規準（Rubric，評估跨文件綜合程度並懲罰幻覺與語料外引用），交由 3 位盲審標註者針對不同組別回答進行成對比較（Bills 之 Krippendorff's $\alpha = 0.73$，Sci-Fi 之 $\alpha = 0.76$），再以 Bradley-Terry (1952) 模型計算各工具之偏好勝率強度（Preference Strengths）。 [出處：Page 3, Section 3.3, line 67, footnote 2; Page 5, Section 5.3, lines 175-176, Figure 3]

## 4. 關鍵實證數據與核心發現 (Empirical Findings)
- **量化統計結論：**
  - 主題聚類自動評估指標比較（Table 1）：在 Bills 資料集上，BASS 取得最高之 ARI = 0.45 與 NMI = 0.54（Purity = 0.54，使用者平均僅需標註約 50 篇文件，平均生成主題數 $\bar{u} = 46$），傳統 LDA（預設 65 個主題）表現穩健（Purity = 0.70、ARI = 0.27、NMI = 0.47），TopicGPT（GPT-4，73 個主題）Purity = 0.52、ARI = 0.23、NMI = 0.42，LLooM（44 個主題）因多次摘要轉換造成資訊流失而最低（Purity = 0.23、ARI = 0.16、NMI = 0.14），本地模型 TopicMistral（Mistral-7B，317 個主題，Purity = 0.75、ARI = 0.09、NMI = 0.13）與 TopicLLaMA（LLaMA-2-70B，118 個主題，Purity = 0.53、ARI = 0.21、NMI = 0.39）聚類表現皆劣於 GPT-4 與 LDA；在 Sci-Fi 資料集上，BASS 再次取得最高之 ARI = 0.18（與 LDA 並列）與 NMI = 0.69（Purity = 0.28，平均主題數 $\bar{u} = 53$），LDA（65 個主題）Purity = 0.63、ARI = 0.18、NMI = 0.56，而 TopicGPT 嚴重失靈僅生成 4 個主題（1 個主類別與 3 個子類別，Purity = 0.35、ARI = 0.14、NMI = 0.18），LLooM 碎裂生成 269 個主題（Purity = 0.26、ARI = 0.11、NMI = 0.19），TopicMistral（33 個主題，Purity = 0.44、ARI = 0.08、NMI = 0.06）與 TopicLLaMA（21 個主題，Purity = 0.26、ARI = 0.11、NMI = 0.17）同樣低落。 [出處：Page 4-5, Section 5.1, lines 132-149, Table 1; Page 5-6, Section 5.3, lines 184-185]
  - 前後測回答品質（Answer Quality Post - Pre）統計檢定（Figure 2）：單樣本 $t$ 檢定顯示所有工具組別在後測皆顯著優於前測——在 Bills 上，BASS（均值差 $0.132, p = .000$）、LLooM（$0.175, p = .000$）、TopicGPT（$0.147, p = .000$）、LDA（$0.120, p = .001$）皆顯著提升，組間單因子 ANOVA 無顯著差異（$p = .671$）；在 Sci-Fi 上，BASS（$0.313, p = .000$）、LLooM（$0.163, p = .000$）、TopicGPT（$0.169, p = .006$）、LDA（$0.109, p = .020$）皆顯著提升，且組間單因子 ANOVA 達顯著差異（$p = .027 < .05$，BASS 增益 $0.313$ 最高）。 [出處：Page 5, Section 5.2, lines 156-163, Figure 2]
  - 前後測回答一致性（Answer Consistency Post - Pre）統計檢定（Figure 2）：在 Bills 上，BASS（均值差 $0.049, p = .001$）與 TopicGPT（$0.063, p = .000$）顯著提升，而 LLooM（$0.028, p = .089$）與 LDA（$0.022, p = .186$）未達顯著，組間 ANOVA 無顯著差異（$p = .257$）；在 Sci-Fi 上，BASS（$0.134, p = .000$）、LLooM（$0.089, p = .000$）、TopicGPT（$0.097, p = .000$）與 LDA（$0.150, p = .000$）皆顯著提升，組間 ANOVA 無顯著差異（$p = .138$）。 [出處：Page 5, Section 5.2, lines 156-160, Figure 2]
  - 人類專家成對偏好評估與 Bradley-Terry 勝率強度（Figure 3）：在結構清晰且具預訓練記憶重疊的 Bills 資料集（Krippendorff's $\alpha = 0.73$）上，LLM 組別全面優於傳統 LDA，勝率強度依序為 BASS（$0.496$）> TopicGPT（$0.360$）> LLooM（$0.159$）> LDA（$0.105$）；但在需跨文本抽象推理的 Sci-Fi 資料集（Krippendorff's $\alpha = 0.76$）上排名劇烈洗牌，人類監督之 BASS 穩居第一（$0.385$），LLooM 居次（$0.258$），傳統 LDA 躍居第三（$0.197$），而 TopicGPT 因主題過度空泛暴跌至墊底（$0.039$）。 [出處：Page 5-6, Section 5.3, lines 167-185, Figure 3]
  - 參數量記憶檢驗、逐字照抄率與人工監督核准率：在不提供任何文件僅以簡單提示詞要求 GPT-4 生成主題時，其產出的 Bills 主題有超過 $95\%$ 落入真實標準主題中，但在 Sci-Fi 上則為 $0\%$ 對齊；前測中有 $38\%$（Bills）與 $31\%$（Sci-Fi）受試者回答「不知道」，後測中卻有 $13\%$（TopicGPT）、$7\%$（BASS）與 $5\%$（LLooM）的受試者直接逐字照抄（Recited verbatim）系統生成的主題描述；而在 BASS 互動標註中，使用者對 Bills 建議主題的核准率達 $93\%$，對 Sci-Fi 則降至 $62\%$。 [出處：Page 5, Section 5.3, line 180, footnote 10; Page 6, Section 6.1, lines 196, 214]
- **質性發現與核心主題：**
  - 非監督式 LLM 的「過度空泛（Over-genericity）」與「領域指派幻覺（Hallucination）」：非監督式 LLM 雖能生成比關鍵詞更流暢的描述句，但在特定領域語料（如 Sci-Fi）中極易退化為空泛大類（如 TopicGPT 僅產出 *Science and Technology*），甚至因提示詞模板敏感而在數學資料集中憑空捏造「農業（*agriculture*）」主題，或在 Bills 中將醫療補助（Medicaid）文件誤判歸入環境保護主題。 [出處：Page 1, Abstract, lines 7-8; Page 5-6, Section 5.3, lines 184-186; Page 6, Section 6.1, lines 204-209, Table 2]
  - 傳統主題模型（LDA）的低成本韌性與詮釋門檻：LDA 具備計算快速、低資源消耗、無資料隱私外洩風險及提供宏觀主題概覽等優勢，且賦予研究者依關鍵詞自由命名主題的彈性；然而純關鍵詞輸出對使用者不夠友善，易出現同義詞重複（如 *bank* 與 *banks*）或無意義通用詞（*thing*, *matter*），造成初期詮釋的學習曲線與困惑感。 [出處：Page 6, Section 6.1, lines 198-200, Table 2]
  - 人機協同監督（BASS）之「自建主題偏好（IKEA Effect）」與「停止準則模糊之認知負荷」：BASS 賦予使用者定義與修正主題的完整控制權，有效消除垃圾主題與降低 LLM 查詢成本，且使用者更偏好自己參與建構的主題（Norton et al., 2012）；但因缺乏明確的「停止標註準則（Undefined Stopping Criteria）」，使用者在審閱文件與 LLM 建議時易感不堪負荷（Overwhelming），在簡單語料上造成不必要的心智負擔。 [出處：Page 6-7, Section 6.1, lines 212-215, Table 2; Page 7, Section 7, line 235]

## 5. 批判性審視與方法學盲點 (Critical Limitations)
- **作者承認之限制：**
  - 人類受試者前後測與成對盲審評估難以規模化擴展（Challenging to Scale）：本研究結合 120 人前後測實驗與 Bradley-Terry 專家成對偏好盲審，雖較自動化指標更能反映社會科學真實應用效益，但受試者招募與人工評分成本高昂，難以大規模擴展至更多資料集。 [出處：Page 7-8, Section 8, line 239]
  - 現有方法無法同時兼顧「高可解釋性、低幻覺、高易用性與極小化人類投入」：非監督式 LLM 受制於上下文長度、高昂計算成本與領域幻覺，而表現最佳的人類監督模型 BASS 則因缺乏明確停止準則且需從零開始建立主題，在結構簡單的資料集上強加了過重的人工監督負擔。 [出處：Page 6-7, Section 6.1, lines 214, 225; Page 7, Section 7, lines 233-235; Page 7-8, Section 8, line 239]
  - 本地開源模型推理能力不足而未納入使用者實驗：Mistral-7B 與 LLaMA-2-70B 在主題生成與合併任務上表現顯著劣於閉源 GPT-4，難以有效描繪大型語料全貌，因此未納入真實人類受試者實驗中。 [出處：Page 5, Section 5.1, lines 148-149, footnote 8; Page 7, Section 7, line 235]
- **審查者獨立批判（對抗性審稿視角）：**
  1. 【內部效度威脅——「主動學習強制逐篇閱讀暴露」與「被動瀏覽預生成主題」之處理深度混淆（Confounding of Treatment with Forced Document Exposure）】：在實驗設計（Section 4.1 & 5.1）中，LDA、TopicGPT 與 LLooM 三組受試者在後測開始時直接獲得預先生成好的完整主題列表，受試者可僅瀏覽主題標籤甚至直接複製貼上（高達 13% 的 TopicGPT 受試者直接照抄主題描述）；反觀 BASS 組從零個主題開始，受試者被系統強制要求逐篇審閱由主動學習挑選出的約 50 篇代表性原始文件並逐一審核標籤（Table 1, $\bar{u}=46, 53$）。因此，BASS 組在後測問答品質與 Bradley-Terry 勝率上的全面領先（Figure 2 & 3），極可能源於「被強制深度閱讀 50 篇原始文獻的接觸時間與認知加工深度效應（Forced Reading Exposure）」，而非單純源於 BASS 主題分類器本身的演算法優越性；實驗缺乏一個「同樣強制閱讀 50 篇代表性文件但僅使用傳統搜尋或預生成主題」的等量閱讀控制組。 [批判視角參照：Shadish, Cook, & Campbell, 2002; 對照原文 Page 3-4, Section 4.1, lines 77-83; Page 4-5, Section 5.1, line 144, Table 1; Page 6, Section 6.1, lines 196, 214]
  2. 【構念效度威脅——自動化語意相似度指標受「逐字照抄（Verbatim Copying）」污染而喪失知識測量效度】：作者在 Section 3.3 與 5.2 將「組內回答嵌入餘弦相似度（Answer Consistency）」與「對標準答案嵌入餘弦相似度（Answer Quality）」作為衡量「使用者從語料庫中學到多少知識（Knowledge Gain）」的核心量化指標，並據此宣稱各工具在多數自動指標上無顯著差異（Figure 2）。然而作者在 Section 6.1 卻自曝：高達 13% 的 TopicGPT 受試者、7% 的 BASS 受試者與 5% 的 LLooM 受試者在後測中直接「逐字照抄（Recited verbatim）LLM 生成的主題描述」，且坦言這種複製貼上行為直接推高了回答一致性分數！這證明單純基於 `ALL-MPNET-BASE-V2` 的表面語意相似度無法區分「深度跨文獻知識內化」與「機械式抄襲系統標籤（Surface Parroting）」，導致自動評估指標與人類專家盲審偏好（Figure 3 中 Sci-Fi 上 TopicGPT 暴跌至 0.039）產生嚴重的構念效度背離。 [批判視角參照：Shadish, Cook, & Campbell, 2002; Wallace & Wray, 2021; 對照原文 Page 2-3, Section 3.3, lines 59-65; Page 5, Section 5.2, Figure 2; Page 5, Section 5.3, Figure 3; Page 6, Section 6.1, line 196]
  3. 【統計結論效度與生態效度限制——小樣本組間檢定力不足（$n=15$）、統計報告缺漏及「合成科幻短文」外推真實學術寫作之邊界】：首先，每個實驗細格（Cell）僅配置 $n = 15$ 名 Prolific 群眾外包受試者（Section 5, line 118），在四組單因子變異數分析（One-way ANOVA）下統計檢定力（Statistical Power）偏低，極易犯下第二型錯誤（Type II Error），且文中 Figure 2 僅報告 $p$ 值與均值差，完全未依 APA JARS 規範報告 $F$ 值、$t$ 值、自由度、標準差與效果量（如 $\eta^2$ 或 Cohen's $d$）；其次，為規避預訓練記憶而使用 LLaMA-3 70B 合成的 2,000 篇科幻故事摘要（Sci-Fi），其文本短小、語意連結高度人工受控且僅需極低領域專業（Section 3.1 & 6.1），這與真實碩士生文獻探討中動輒數萬字、方法論異質且充滿專業術語的長篇實證期刊論文存在巨大生態鴻溝，45–60 分鐘的一次性眾包測試無法直接外推至長週期的真實學術研究歷程。 [批判視角參照：Appelbaum et al., 2018; Shadish, Cook, & Campbell, 2002; 對照原文 Page 2, Section 3.1, lines 47-49; Page 4, Section 5, line 118; Page 5, Section 5.2, Figure 2; Page 6, Section 6.1, line 196]

## 6. 對本研究 PROJECT.md 的直接啟發 (Actionable Insights)
- **對 RQ1（教學設計與鷹架）的啟發：**
  - 確立「文獻探討是描繪乾草堆輪廓（Describing the Haystack）而非單點問答」之混合主動權（Mixed-Initiative）教學鷹架：Li 等人實證證明，全自動非監督式 LLM（如 TopicGPT）在面對特定專業領域語料時，極易產出「過度空泛（Overly Generic）」的大類別，無法幫助使用者建立深層跨文件連結；唯有結合「底層聚類/檢索 + LLM 候選建議 + 人類監督修正（BASS）」的互動架構，才能產出最契合研究問題的主題結構（Bradley-Terry 勝率最高，Bills 0.496、Sci-Fi 0.385）。這直接指引本研究 RQ1 的課程鷹架設計：絕不能讓碩士生將數十篇論文直接丟給 LLM 要求「自動生成第二章文獻探討」，而應透過「單篇原子閱讀卡片精讀審核（對應 BASS 人工審核核心文件節點）$\rightarrow$ 研究者親自核定、修改或重定義主題標籤 $\rightarrow$ 跨篇主題矩陣綜整」之漸進式引導流程，確保主題結構的領域精準度與學術原創性。 [對接 PROJECT.md RQ1; 參照 Li et al. Page 2, Section 2, lines 29-35; Page 3-4, Section 4.1, lines 101-103; Page 5, Section 5.3, Figure 3; Page 7-8, Section 8, line 239]
- **對 RQ2（認知歷程與轉變）的啟發：**
  - 剖析「停止準則模糊（Undefined Stopping Criteria）引發之認知超載」與「自建主題擁有感（IKEA Effect）」的雙向認知轉變：本文在 Section 6.1 與 Section 7 發現，雖然人類監督模型（BASS）帶來的知識增益最高，且使用者普遍偏好自己親手參與定義與修訂的主題（呼應 Norton et al., 2012 的宜家效應），但因缺乏明確的「何時停止標註」準則，使用者在面對大量文件與 LLM 建議時容易感到「不堪負荷（Overwhelming）」與高昂的心智努力（Mental Effort，Table 2）。這為本研究 RQ2 分析碩士生每週研究反思日記（`04_research_data/diaries/`）提供了核心分析構面：我們能據此觀察學生如何從初期「盲目檢索或全盤交給 AI 的空泛焦慮」，轉變為「透過結構化卡片介入審核的高相關認知負荷（Germane Load）與高自我效能感」，並在教學上為學生設定明確的階段性收斂準則（如每個子題完成 5–8 張核心文獻卡片即進入小節撰寫），避免學生陷入無止境的文獻審閱疲勞。 [對接 PROJECT.md RQ2; 參照 Li et al. Page 6-7, Section 6.1, lines 212-215, Table 2; Page 7, Section 7, line 235]
- **對 RQ3（人機協同瓶頸與實務障礙）的啟發：**
  - 實證錨定「直接照抄 LLM 主題描述（13% Verbatim Copying）」與「預訓練參數量記憶假象（95% Parametric Memory Overlap）」兩大協作瓶頸：作者揭露後測中有 13% 的 TopicGPT 使用者與 7% 的 BASS 使用者直接逐字複製貼上 LLM 產出的流暢主題描述充當自己的回答，展現出「理解有限與缺乏原創性（Limited comprehension and originality）」；同時，非監督式 LLM 在熟悉領域的高表現實則高度仰賴預訓練參數量記憶（無文本時仍能猜中 95% 主題），一旦進入特定專業領域便出現嚴重空泛化與指派幻覺（如將醫療法案歸入環保、在數學語料捏造農業主題）。這直接印證本研究 RQ3 所關注的「批判反思不足、過度依賴與幻覺識別困難」質性障礙，證明課堂中必須強制設置如本 Skill 之「對抗性審稿批判（第 5 維度）」、「親筆主導啟發撰寫區（第 6 維度）」與「逐項原文頁碼錨定」，從機制上阻斷學生對 AI 輸出的表面鸚鵡學舌（Surface Parroting）。 [對接 PROJECT.md RQ3; 參照 Li et al. Page 5-6, Section 5.3, lines 180-186, footnote 10; Page 6, Section 6.1, lines 196, 204-209]
- **本研究可推進的空間（Research Gap）：**
  - 將「45–60 分鐘一次性眾包短文測試」推進至「結合本機 RAG 向量檢索與七維批判卡片之碩士班學位論文縱貫行動研究」：Li 等人在 Section 7 與 Section 8 坦言其研究受限於單次 45–60 分鐘的 Prolific 眾包實驗與短篇摘要語料（法案摘要與合成科幻短文），並明確呼籲未來研究應發展「結合傳統檢索聚類、LLM 主題生成與針對問題點進行人類修正之混合式方法（Hybrid Approach）」，同時「將模型輸出嚴格錨定於原始文件（Grounding model outputs to the source documents）並強化跨文件推理」。我們的碩士論文研究（`PROJECT.md`）正是在真實的高等教育碩士班課堂中，針對 15 位研究生進行跨週期的教學實踐行動研究，透過「本機 BGE 768 維向量檢索（`paper_retriever_mcp.py`）+ PRISMA 人機把關工作流 + 七維原子閱讀卡片（`academic-reading-card`）」具體落實了作者呼籲的混合式高錨定架構，填補了人機協同語料探索在真實長篇學術寫作與研究生認知轉變上的實證空白！ [對接 PROJECT.md 全文研究定位與方法論創新; 參照 Li et al. Page 7, Section 7, line 235; Page 7-8, Section 8, line 239]

## 7. 核心原文引述與出處錨點 (Key Direct Quotes)
1. *"While information retrieval and question answering can help users find a relevant passage or two in a dataset to answer a specific fact-based question... data exploration is not about finding a needle in a haystack—it is about describing the shape and contours of that haystack. Instead, these processes follow a systematic approach, like grounded theory (Chun Tie et al., 2019), which involves identifying themes, connecting information across multiple documents, and applying complex human reasoning to uncover meaningful insights and reliable findings."*
   — Section 2. Leveraging LLMs for Data Exploration, p. 2.
2. *"While unsupervised LLMs generate more human-readable topics, their topics are overly generic for domain-specific datasets and do not help users learn much about the documents. Adding human supervision to LLM generation improves data exploration by mitigating hallucination and over-genericity but requires greater human effort."*
   — Abstract, p. 1.
3. *"In post-test, some participants (TopicGPT: 13%, LLooM: 5%, BASS: 7%) recited topic descriptions verbatim, showing limited comprehension and originality. A notable trend is that excessive copying and pasting of LLM-generated labels leads to higher overall consistency than LDA."*
   — Section 6.1. User Response Selection, p. 6.
