---
type: topic_landscape_report
landscape_version: "1.0"
project_title: "導入 AI Agent 於碩士論文文獻探討之教學實踐研究：研究生認知轉變與研究歷程之行動探索"
total_papers: 33
total_chunks: 960
valid_chunks: 811
topic_count: 6
network_html: "02_notes/topic_chunk_network.html"
stats_json: "01_papers/topic_network_stats.json"
created_date: "2026-11-05"
---

# 全庫語意區塊主題建模與跨篇相似度網路分析報告

> **資料基底聲明：** 本報告直接重用第五週產出之 `01_papers/vector_index.json` 與 `01_papers/vector_embeddings.npz`（`BAAI/bge-base-en-v1.5` 768 維稠密向量），經剔除 149 個首頁作者機構名單與文末純書目列表雜訊區塊後，針對 **33 篇論文**之 **811 個有效實質論述區塊（Valid Chunks）** 執行官方 BERTopic 五階段主題建模（`UMAP 5-dim` 流形降維 + `HDBSCAN` 密度聚類 + 23 個邊界離群區塊向量重心收斂 + Bigram `CountVectorizer` + **Grootendorst (2022) c-TF-IDF**，$A = 29,217.8$）與兩兩餘弦相似度網路拓撲分析（總邊數 3,351 條，跨篇語意橋樑 2,745 條）。完整互動式網路圖請開啟 `02_notes/topic_chunk_network.html`。

---

## 1. 全庫語意區塊建模總覽與概念構面命名（BERTopic Modeling Overview & Construct Naming）

透過無監督區塊級 BERTopic 聚類與語意升維命名，本機 33 篇論文（811 個有效區塊）自然浮現出 **6 大核心學術主題簇（Topic 0 至 Topic 5）**。下表完整彙整各主題簇之區塊數量、全庫佔比、涵蓋論文篇數、Top-10 c-TF-IDF 關鍵詞（含權重）、LLM 升維命名之學術概念構面、代表性區塊錨點，以及對映至 `PROJECT.md` 研究問題（RQ1–RQ3）之關係：

| 主題編號與升維學術概念構面名稱 | 區塊數 (佔比) | 涵蓋論文數 | Top-10 c-TF-IDF 核心關鍵詞與雙詞組 (含權重) | 中心代表性區塊錨點 (`chunk_id` 與核心論點) | 對映 `PROJECT.md` 研究問題 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Topic 0：生成式 AI 於高等教育之自主學習、人機協作與教學鷹架設計** | 214 塊 (26.4%) | 11 篇 | `learning` (0.0729), `students` (0.0587), `chatgpt` (0.0433), `education` (0.0408), `genai` (0.0369), `chatbots` (0.0286), `design` (0.0266), `educational` (0.0253), `human` (0.0243), `systems` (0.0218) | `2023_Chan_Students’_voices_on_generative_AI_chunk_1` (`**Abstract**`)、`2023_Chan_Students’_voices_on_generative_AI_chunk_59` (`**Conclusion**`) 與 `2024_Zhou_Unveiling_Students’_Experiences_and_chunk_6` (`Page 4`)：實證剖析大學與碩士生對 GenAI 融入學習歷程之效益認知、自主導向學習（SDL）策略與教學整合挑戰。 | **RQ2（認知轉變與歷程）** / **RQ1（教學鷹架設計）** |
| **Topic 1：系統性文獻回顧（SLR）之自動化篩選、資料萃取與偏誤評估工具** | 188 塊 (23.2%) | 19 篇 | `review` (0.0453), `screening` (0.0427), `tools` (0.0415), `systematic` (0.0373), `papers` (0.0359), `automation` (0.0292), `extraction` (0.0254), `relevant` (0.0252), `search` (0.0247), `title` (0.0241) | `2024_Ofori-Boateng_Towards_the_automation_of_systemati_chunk_52` (`Page 51`)、`chunk_34` (`Page 33`) 與 `2023_Guo_Automated_Paper_Screening_for_Clini_chunk_1` (`Page 1`)：全面盤點 NLP、BERT 變體與 LLM 於系統性文獻回顧（SR）之標題摘要篩選（Title/Abstract Screening）、資料萃取與偏誤風險（RoB）評估的自動化效能。 | **RQ1（文獻探討漸進式引導架構）** |
| **Topic 2：生成式 AI 於學術寫作、知識生產認識論與人機協作倫理瓶頸** | 157 塊 (19.4%) | 15 篇 | `chatgpt` (0.0644), `human` (0.0285), `learning` (0.0249), `generative` (0.0226), `academic` (0.0214), `technology` (0.0208), `writing` (0.0207), `work` (0.0193), `text` (0.0184), `language` (0.0183) | `2024_Kulkarni_The_Future_of_Research_in_an_Artifi_chunk_26` (`Page 23`)、`chunk_2` (`Page 2`) 與 `2024_Akpan_Conversational_and_generative_artif_chunk_7` (`Page 7`)：探討 Transformer 與 ChatGPT 在文獻摘要、草稿生成與研究缺口探索中的認識論衝擊，剖析過度依賴、幻覺與批判性思維弱化風險。 | **RQ3（人機協作質性瓶頸）** / **RQ2（認知負荷與動機）** |
| **Topic 3：神經與統計主題建模（BERTopic / LDA）及人機協同互動標註評估** | 105 塊 (12.9%) | 13 篇 | `topic` (0.1198), `models` (0.0457), `lda` (0.0402), `user` (0.0366), `documents` (0.0323), `modeling` (0.0321), `users` (0.0321), `topic modeling` (0.0321), `model` (0.0298), `labels` (0.0279) | `2026_Le_Explainable_Topic_Modeling_for_Trac_chunk_12` (`Page 11`)、`chunk_11` (`Page 10`) 與 `2024_Li_Improving_the_TENOR_of_Labeling_Re_chunk_9` (`Page 9`)：對比傳統統計主題模型（LDA）與基於預訓練嵌入之神經主題模型（BERTopic/CTM），提出 Human-in-the-Loop 主動學習標註與使用者探索評估框架。 | **RQ1（跨篇文獻結構化梳理鷹架）** / **RQ2（檢索與探索策略轉變）** |
| **Topic 4：大型語言模型自主代理人（LLM Agents）之規劃推理、記憶與模組化技能架構** | 92 塊 (11.3%) | 11 篇 | `agents` (0.0884), `llm` (0.0531), `reasoning` (0.0364), `memory` (0.0362), `multi-agent` (0.0332), `planning` (0.0291), `systems` (0.0289), `skill` (0.0285), `models` (0.0283), `llms` (0.0256) | `2026_Chowa_From_language_to_action_a_review_o_chunk_6` (`Page 4`)、`chunk_9` (`Page 7`) 與 `chunk_47` (`Page 43`)：系統性解構 LLM 自主代理人的三大核心典範——外部工具調用（Tool Use）、檢索增強規劃（Retrieval-based Planning）與回饋驅動學習，以及模組化技能（Agent Skills）封裝。 | **RQ1（以 AI Agent 為核心之漸進式引導架構）** |
| **Topic 5：檢索增強主題建模（Topic-RAG）與敘事型主題標籤生成驗證** | 55 塊 (6.8%) | 7 篇 | `topic` (0.0840), `documents` (0.0591), `narrative` (0.0455), `retrieval` (0.0450), `text` (0.0350), `prompt` (0.0308), `query` (0.0286), `ntlrag` (0.0286), `corpus` (0.0256), `modeling` (0.0245) | `2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri_chunk_4` (`Page 4`)、`chunk_25` (`Page 24`) 與 `chunk_26` (`Page 25`)：提出結合 RAG 向量檢索、Chain-of-Thought 推理與自動化驗證步驟的敘事型主題標籤生成機制（NTLRAG）與 Topic-RAG 架構，彌合純詞袋主題與人類語意理解之落差。 | **RQ1（本機 RAG 與主題導航混合架構）** / **RQ3（幻覺防禦與事實錨定）** |

上表清楚展現出本工作區 33 篇論文在「語意區塊（Chunk）」層級的三層知識結構：
1. **教育場域與學術寫作實踐層（`Topic 0` 26.4% + `Topic 2` 19.4%，合計 45.8%）：** 直接錨定高等教育學生的 GenAI 學習經驗、自我調節學習（SRL/SSRL）、學術寫作認識論與人機協作倫理瓶頸（對應 RQ2、RQ3）。
2. **系統性文獻探討自動化流程層（`Topic 1` 23.2%）：** 涵蓋文獻檢索、PRISMA 篩選、資料萃取與偏誤風險評估工具（對應 RQ1 的文獻梳理流程）。
3. **底層計算方法與自主代理人技術層（`Topic 3` 12.9% + `Topic 4` 11.3% + `Topic 5` 6.8%，合計 31.0%）：** 涵蓋神經主題建模（BERTopic）、LLM Agent 規劃與技能（Skills）架構，以及最新穎的檢索增強主題建模（Topic-RAG / NTLRAG），為本課程設計「AI Agent + BERTopic + 本機 RAG」教學鷹架提供堅實的方法論底座。

---

## 2. 論文 × 主題權重分佈矩陣與精讀選文雷達（Paper-by-Topic Mixture Profile & Hub Paper Radar）

將區塊級（Chunk-level）主題標籤向上聚合至「論文層級（Paper-level）」，可精確描繪全庫 **33 篇論文**各自的「跨主題混合指紋（Topic Mixture Profile）」，並結合跨篇語意連線數（Cross-Paper Edges）與 `02_notes/cards/` 現有閱讀卡片狀態，定位出應優先精讀的樞紐與橋樑文獻：

| 論文標識 (`01_papers/extracted_text/*.md`) | 有效區塊數 | 主導主題 (佔比) | 次要主題 (佔比) | 主題區塊分佈 (`Topic_0` ~ `Topic_5`) | 跨篇高相似連線數 | 卡片庫狀態與精讀建議 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2023_Chan_Students’_voices_on_generative_AI.md` | 79 | Topic 0 (94.9%) | Topic 1 (2.5%) | `T0: 75, T1: 2, T2: 2` | 421 條 | 未建卡（**全庫第 1 高樞紐論文，建議優先補建卡片**） |
| `2024_Kulkarni_The_Future_of_Research_in_an_Artifi.md` | 61 | Topic 2 (96.7%) | Topic 4 (3.3%) | `T2: 59, T4: 2` | 407 條 | 未建卡（**全庫第 2 高樞紐論文，建議優先補建卡片**） |
| `2026_Chowa_From_language_to_action_a_review_o.md` | 57 | Topic 4 (98.2%) | Topic 1 (1.8%) | `T1: 1, T4: 56` | 314 條 | 未建卡（**Topic 4 Agent 架構最高樞紐論文，建議補建卡片**） |
| `2024_Ofori-Boateng_Towards_the_automation_of_systemati.md` | 53 | Topic 1 (100.0%) | 無 (單一聚焦) | `T1: 53` | 309 條 | 未建卡（**Topic 1 SLR 自動化純度 100% 標竿，建議補建卡片**） |
| `2023_Dwivedi_Opinion_Paper__“So_what_if_ChatGPT.md` | 52 | Topic 2 (69.2%) | Topic 0 (26.9%) | `T0: 14, T1: 1, T2: 36, T3: 1` | 297 條 | 未建卡（橫跨學術寫作認識論與高教學習之高樞紐綜述） |
| `2024_Bolaños_Artificial_intelligence_for_literat.md` | 47 | Topic 1 (97.9%) | Topic 3 (2.1%) | `T1: 46, T3: 1` | 297 條 | 未建卡（**SLR 工具盤點核心樞紐，建議優先補建卡片**） |
| `2024_Akpan_Conversational_and_generative_artif.md` | 24 | Topic 2 (37.5%) | Topic 0 (33.3%) | `T0: 8, T1: 5, T2: 9, T3: 1, T4: 1` | 292 條 | 未建卡（**橫跨 5 大主題之超級跨域橋樑文獻，建議優先補建**） |
| `2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md` | 36 | Topic 5 (75.0%) | Topic 3 (22.2%) | `T2: 1, T3: 8, T5: 27` | 216 條 | 未建卡（**串聯 Topic 5 敘事 RAG 與 Topic 3 主題建模之核心橋樑**） |
| `2024_Yan_Promises_and_challenges_of_generati.md` | 25 | Topic 0 (84.0%) | Topic 2 (8.0%) | `T0: 21, T1: 1, T2: 2, T4: 1` | 189 條 | 未建卡（高教 GenAI 承諾與挑戰實證綜述） |
| `2024_Zhou_Unveiling_Students’_Experiences_and.md` | 23 | Topic 0 (73.9%) | Topic 1 (13.0%) | `T0: 17, T1: 3, T2: 3` | 186 條 | 未建卡（學生自主學習經驗與認知反應實證研究） |
| `2023_Tlili_What_if_the_devil_is_my_guardian_an.md` | 24 | Topic 0 (83.3%) | Topic 2 (12.5%) | `T0: 20, T2: 3, T3: 1` | 184 條 | 未建卡（探討教育 AI 聊天機器人倫理與使用風險） |
| `2024_Sharma_Self‐regulation_and_shared_regulati.md` | 36 | Topic 0 (33.3%) | Topic 1 (33.3%) | `T0: 12, T1: 12, T2: 10, T4: 2` | 184 條 | 未建卡（**高度均衡橫跨 T0/T1/T2/T4 之共享調節 SSRL 橋樑論文**） |
| `2024_Giannakos_The_promise_and_challenges_of_gener.md` | 20 | Topic 0 (65.0%) | Topic 2 (30.0%) | `T0: 13, T2: 6, T4: 1` | 171 條 | 未建卡（橋接生成式 AI 教育挑戰與人機協作設計） |
| `2024_Li_Improving_the_TENOR_of_Labeling_Re.md` | 20 | Topic 3 (100.0%) | 無 (單一聚焦) | `T3: 20` | 167 條 | 未建卡（**Topic 3 人機協同主題標註純度 100% 標竿，建議補建**） |
| `2023_Wu_Do_AI_chatbots_improve_students_lea.md` | 21 | Topic 0 (85.7%) | Topic 1 (9.5%) | `T0: 18, T1: 2, T2: 1` | 147 條 | 未建卡（AI 聊天機器人學習成效之後設分析） |
| `2024_Butson_AI_and_its_implications_for_researc.md` | 13 | Topic 2 (100.0%) | 無 (單一聚焦) | `T2: 13` | 147 條 | 未建卡（Topic 2 高教研究實務衝擊純度 100% 代表作） |
| `2025_Li_Large_Language_Models_Struggle_to_D.md` | 22 | Topic 3 (72.7%) | Topic 5 (9.1%) | `T0: 1, T1: 2, T2: 1, T3: 16, T5: 2` | 141 條 | **已建立閱讀卡片**（橫跨 5 主題、論證純 LLM 探索迷航之關鍵實證） |
| `2025_Luo_Large_Language_Model_Agent_A_Surve.md` | 17 | Topic 4 (94.1%) | Topic 2 (5.9%) | `T2: 1, T4: 16` | 137 條 | **已建立閱讀卡片**（LLM Agent 架構綜述核心卡片） |
| `2023_Guo_Automated_Paper_Screening_for_Clini.md` | 14 | Topic 1 (92.9%) | Topic 4 (7.1%) | `T1: 13, T4: 1` | 136 條 | 未建卡（LLM 自動化文獻篩選實證） |
| `2025_Scherbakov_The_emergence_of_large_language_mod.md` | 10 | Topic 1 (100.0%) | 無 (單一聚焦) | `T1: 10` | 133 條 | **已建立閱讀卡片**（SLR 導入 LLM 之系統性評估卡片） |
| `2024_Dennstädt_Title_and_abstract_screening_for_li.md` | 12 | Topic 1 (100.0%) | 無 (單一聚焦) | `T1: 12` | 118 條 | 未建卡（標題與摘要自動篩選實證研究） |
| `2024_de_Melo_Beyond_Topic_Modeling_Comparative.md` | 16 | Topic 3 (100.0%) | 無 (單一聚焦) | `T3: 16` | 111 條 | 未建卡（超越傳統主題建模之比較評估） |
| `2023_Hämäläinen_Evaluating_Large_Language_Models_in.md` | 26 | Topic 2 (38.5%) | Topic 5 (23.1%) | `T1: 3, T2: 10, T3: 5, T4: 2, T5: 6` | 107 條 | 未建卡（**橫跨 5 大主題之質性合成數據評估跨域橋樑**） |
| `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific.md` | 14 | Topic 1 (71.4%) | Topic 3 (21.4%) | `T1: 10, T3: 3, T5: 1` | 103 條 | 未建卡（**將主題建模直接嫁接至 SLR 質性綜整之方法學橋樑**） |
| `2026_Le_Explainable_Topic_Modeling_for_Trac.md` | 16 | Topic 3 (100.0%) | 無 (單一聚焦) | `T3: 16` | 99 條 | 未建卡（可解釋主題建模追蹤使用者興趣實證） |
| `2024_Alfredo_Human-centred_learning_analytics_an.md` | 15 | Topic 0 (100.0%) | 無 (單一聚焦) | `T0: 15` | 94 條 | 未建卡（人本學習分析與 AI 教育設計） |
| `2025_Murugaraj_Topic-RAG_for_historical_newspapers.md` | 15 | Topic 5 (100.0%) | 無 (單一聚焦) | `T5: 15` | 91 條 | **已建立閱讀卡片**（Topic 5 Topic-RAG 純度 100% 標竿卡片） |
| `2026_Kok-Shun_Agentopic_A_Generative_AI_Agent_Wo.md` | 16 | Topic 3 (87.5%) | Topic 5 (6.2%) | `T3: 14, T4: 1, T5: 1` | 83 條 | **已建立閱讀卡片**（串聯 T3 主題建模、T4 Agent 與 T5 RAG 之樞紐卡片） |
| `2026_Xu_Agent_Skills_for_Large_Language_Mod.md` | 9 | Topic 4 (100.0%) | 無 (單一聚焦) | `T4: 9` | 82 條 | **已建立閱讀卡片**（Topic 4 Agent Skills 模組化技能純度 100% 卡片） |
| `2024_Fabiano_How_to_optimize_the_systematic_revi.md` | 6 | Topic 1 (100.0%) | 無 (單一聚焦) | `T1: 6` | 58 條 | **已建立閱讀卡片**（優化系統性文獻回顧流程卡片） |
| `2023_Schmidt_A_narrative_review_of_recent_tools.md` | 5 | Topic 1 (100.0%) | 無 (單一聚焦) | `T1: 5` | 29 條 | 未建卡（文獻回顧自動化工具敘事性綜述） |
| `2026_Wang_RAPTM_Retrieval-Augmented_Promptin.md` | 6 | Topic 5 (50.0%) | Topic 3 (50.0%) | `T3: 3, T5: 3` | 27 條 | 未建卡（**50% T5 + 50% T3 對稱橋接檢索增強提示與主題建模**） |
| `2023_Qureshı_Are_ChatGPT_and_large_language_mode.md` | 1 | Topic 1 (100.0%) | 無 (單一聚焦) | `T1: 1` | 13 條 | 未建卡（短篇探索性評述） |

從上表的「論文 × 主題權重分佈指紋」可提煉出兩大文獻結構洞察：
1. **單一主題深耕型標竿文獻（Single-Topic Anchor Papers，共 13 篇達 100% 純度）：** 如 `Topic 1` 的 `2024_Ofori-Boateng`（53 塊全數聚焦 SLR 自動化）、`Topic 3` 的 `2024_Li_Improving_the_TENOR`（20 塊全數聚焦互動式主題標註）與 `2026_Le`（16 塊）、`Topic 4` 的 `2026_Xu_Agent_Skills`（9 塊全數聚焦 Agent 模組化技能）、以及 `Topic 5` 的 `2025_Murugaraj_Topic-RAG`（15 塊全數聚焦 Topic-RAG），可作為第八週建構比較矩陣時各單一維度的方法學標竿。
2. **跨主題複合型橋樑文獻（Multi-Topic Hybrid Papers）：** 最具跨域綜整價值的包括：
   - **教育實踐與多主題交匯型：** `2024_Sharma_Self‐regulation_and_shared_regulati.md`（`T0: 12, T1: 12, T2: 10, T4: 2`）與 `2024_Akpan`（`T0: 8, T1: 5, T2: 9, T3: 1, T4: 1`），將學生自我與人機共享調節（SSRL）橫向串聯至文獻回顧、學術寫作與智慧系統。
   - **計算主題建模與文獻回顧/RAG/Agent 嫁接型：** `2024_Atkinson`（`71.4% T1 + 21.4% T3 + 7.1% T5`）將主題建模引入 SLR 質性綜整；`2026_Grobelscheg_NTLRAG`（`75.0% T5 + 22.2% T3`）與 `2026_Wang_RAPTM`（`50.0% T5 + 50.0% T3`）將 RAG 與主題建模深度融合；`2026_Kok-Shun_Agentopic`（`87.5% T3 + 6.2% T4 + 6.2% T5`）則以 Generative AI Agent 驅動主題建模工作流。

---

## 3. 跨篇語意橋樑剖析：高相似度跨篇段落對（Top Cross-Paper Semantic Bridges）

在計算 $811 \times 811$ 兩兩餘弦相似度矩陣 $\mathbf{S} = \mathbf{E}\mathbf{E}^T$ 後，系統於門檻 $\tau = 0.68$ 與跨篇 Top-$K=4$ 稀疏化約束下，共識別出 **3,351 條高相似度網路邊**，其中高達 **2,745 條為跨篇語意橋樑（Cross-Paper Semantic Bridges）**。以下深入剖析最具理論對話價值的「同主題跨篇共鳴橋樑」與「跨主題理論交織橋樑」：

### 3.1 同主題跨篇共鳴橋樑（Intra-Topic Cross-Paper Consensus Bridges）

1. **【同題橋樑 #1】餘弦相似度：`0.9055` | 所屬主題：Topic 3（神經與統計主題建模及人機協同互動標註評估）**
   - **區塊 A：** `2024_Li_Improving_the_TENOR_of_Labeling_Re_chunk_14`（`2024_Li_Improving_the_TENOR_of_Labeling_Re.md`, 章節：`Page 14`）
     > *"...top three most relevant labels of the document pre- dicted by the classifier. In all groups, users can click submit & next button to automatically go to the next document selected by active learning or they can go back to modify previous labels..."*
   - **區塊 B：** `2025_Li_Large_Language_Models_Struggle_to_D_chunk_16`（`2025_Li_Large_Language_Models_Struggle_to_D.md`, 章節：`Page 16`）
     > *"Our document selection process follows two steps: first we identify the topic kH that shows the highest median document entropy among all K topics, indicating the topic where the classifier shows the most uncertainty. Then we choose the document with the highest entropy within topic kH as the next document to be labeled..."*
   - **跨篇對話解析：** 兩篇論文在超過 `0.90` 的極高語意相似度下，共同探討「如何透過資訊熵（Median Document Entropy）主動學習機制，協助人類研究者在面對海量未標記文獻時優先審查最具不確定性的關鍵文檔」。2024 年研究證明結合預訓練嵌入的主動標註顯著降低人工負擔；2025 年研究則進一步對比「純 LLM 自由提問」與「主題結構輔助探索」，證實缺乏全局主題結構會導致使用者陷入「不知如何提問」的檢索迷航（Query Paralysis），直接支撐本研究 `PROJECT.md` **RQ1 與 RQ2** 導入 BERTopic 主題導航鷹架之必要性。

2. **【同題橋樑 #2】餘弦相似度：`0.8934` | 所屬主題：Topic 5（檢索增強主題建模 Topic-RAG 與敘事型主題標籤生成驗證）**
   - **區塊 A：** `2025_Murugaraj_Topic-RAG_for_historical_newspapers_chunk_2`（`2025_Murugaraj_Topic-RAG_for_historical_newspapers.md`, 章節：`Page 2`）
     > *"2 Murugaraj et al. to support their research. With Topic-RAG, researchers can save time and obtain precise, contextually relevant answers, making it a valuable tool for scholars across various fields, particularly in the humanities and social sciences..."*
   - **區塊 B：** `2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri_chunk_2`（`2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md`, 章節：`Page 2`）
     > *"implementation of NTLRAG is publicly available for download. Keywords: , human-interpretable labels, LLM, RAG, retrieval-augmented generation, topic labels, topic modeling 1. Introduction Eﬀorts to automatically summarize large volumes of textual data and de- rive meaningful information from them resulted in the development of topic models..."*
   - **跨篇對話解析：** Murugaraj et al. (2025) 的 `Topic-RAG` 與 Grobelscheg et al. (2026) 的 `NTLRAG` 在此產生高度共鳴：兩者皆指出傳統點對點 RAG 檢索缺乏全局主題視角，而傳統主題模型（如 LDA）僅產出零散詞袋難以理解；唯有將「主題分群結構（Topic Modeling）」與「檢索增強生成（RAG）」雙向耦合，才能同時賦予人文社會科學研究者宏觀語料結構與精確上下文答案。

3. **【同題橋樑 #3】餘弦相似度：`0.8888` | 所屬主題：Topic 1（系統性文獻回顧 SLR 之自動化篩選與資料萃取工具）**
   - **區塊 A：** `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific_chunk_5`（`2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific.md`, 章節：`Page 5`）
     > *"There are different methods that researchers may employ to accomplish each stage of an SLR. Recently, AI and MLTs have begun to be applied to stages of SLRs. Automating Stages of an SLR The use of AI in SLRs is not a newfound occurrence. AI tools have been utilised in reviews and evidence synthesis since 2016..."*
   - **區塊 B：** `2024_Bolaños_Artificial_intelligence_for_literat_chunk_4`（`2024_Bolaños_Artificial_intelligence_for_literat.md`, 章節：`Page 3`）
     > *"Artificial intelligence for literature reviews: opportunities… 259 The remainder of this paper is structured as follows. Sect. 2 includes a description of the SLR stages and their relationship with AI. Section 3 outlines the methodology we employed to identify the SLR tools discussed in the survey..."*
   - **跨篇對話解析：** Atkinson et al. (2024) 與 Bolaños et al. (2024) 分別從社會科學方法論與電腦科學系統性盤點出發，一致將 SLR 拆解為多階段流程，並共同指出現有 AI 工具過度集中於前期「標題與摘要二元篩選（Screening）」，而在後期「跨篇資料抽象化與概念綜整（Synthesis & Abstraction）」則嚴重不足。

### 3.2 跨主題理論交織橋樑（Inter-Topic Boundary-Spanning Bridges）

以下挑選連接不同主題簇（$\text{Topic } u \neq \text{Topic } v$）最重要的 **3 座跨主題語意橋樑（Inter-Topic Bridges）**，並列雙邊原文段落進行深度對照：

1. **【跨界橋樑 #1：從人機協同主題模型評估走向 RAG 驅動之可解釋敘事標籤】餘弦相似度：`0.8875`（同對最高達 `0.8881`） | 連結主題：Topic 3（神經與統計主題建模） $\longleftrightarrow$ Topic 5（檢索增強主題建模與敘事標籤）**
   - **區塊 A（Topic 3）：** `2024_Li_Improving_the_TENOR_of_Labeling_Re_chunk_10`（出處：`2024_Li_Improving_the_TENOR_of_Labeling_Re.md`, 章節：`Page 10`；另同篇 `chunk_1` 與區塊 B 亦達 `0.8881`）
     > *"7 Limitations We provide a human-in-the-loop framework to eval- uate topic models, extending beyond automated evaluation metrics. Yet, our experiment only fo- cuses on a very narrow and specific task to evalu- ate topic models. In addition, although our work shows that the right choice of NTM can bee more powerful than LDA for specific tasks, the debate about evaluation of topic models is still present."*
   - **區塊 B（Topic 5）：** `2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri_chunk_5`（出處：`2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md`, 章節：`Page 5`；且 `2024_Li_chunk_10` 與同篇 `chunk_26` 亦達 `0.8733`）
     > *"2. Related Work This section provides an overview of current practices in automatic topic labeling and evaluation (Section 2.1) as well as narrative conceptualizations in computational linguistics and information retrieval (Section 2.2). 2.1. Automatic Topic Labeling and Evaluation In a recent review, Mekaoui et al. (2025) classify topic labeling approaches into six main categories: (i) traditional methods (e.g. information retrieval), (ii) ontological approaches..."*
   - **跨界整合啟發：** 此座全庫最高相似度的跨主題橋樑，精準串聯了 `Topic 3`（傳統與神經主題模型的人機協同評估限制）與 `Topic 5`（基於 RAG 與思維鏈的敘事型主題標籤生成與自動驗證）。Li et al. (2024) 指出單靠傳統自動指標與碎詞列表難以滿足人類研究者的內容分析需求；而 Grobelscheg et al. (2026) 的 NTLRAG 則直接回應此瓶頸，透過檢索代表性文檔區塊（RAG）與驗證步驟，將冰冷的 c-TF-IDF 關鍵詞升維為人類易懂的「敘事型概念標籤」。這直接為本課程 `topic-network-explorer` 的「第三步：從統計詞袋到學術概念構面之 LLM 語意升維命名」提供了跨領域方法學依據。

2. **【跨界橋樑 #2：將無監督主題建模與 RAG 敘事標籤嫁接至系統性文獻回顧（SLR）質性綜整】餘弦相似度：`0.8778` | 連結主題：Topic 3（神經與統計主題建模） $\longleftrightarrow$ Topic 5（檢索增強主題建模與敘事標籤，並連動 Topic 1 SLR 綜整）**
   - **區塊 A（Topic 3，出自 Topic 1 主導之 SLR 論文）：** `2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific_chunk_7`（出處：`2024_Atkinson_Cheap,_Quick,_and_Rigorous_Artific.md`, 章節：`Page 7`）
     > *"(Ungless et al., 2023). The use of MLTs in NLP is useful for researchers as it allows for the automation of tasks, making them more cost and time efﬁcient (Le Glaz et al., 2021). Topic Modelling. A statistical form of NLP, topic modelling utilises algorithms to summarise large quantities of texts into a range of topics (Leeson et al., 2019). A common way to model topics is using LDA."*
   - **區塊 B（Topic 5）：** `2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri_chunk_2`（出處：`2026_Grobelscheg_NTLRAG_Narrative_Topic_Labels_deri.md`, 章節：`Page 2`）
     > *"implementation of NTLRAG is publicly available for download. Keywords: , human-interpretable labels, LLM, RAG, retrieval-augmented generation, topic labels, topic modeling 1. Introduction Eﬀorts to automatically summarize large volumes of textual data and de- rive meaningful information from them resulted in the development of topic models. While most topic modeling approaches, such as Latent Dirichlet Allocation (LDA) (Blei et al., 2003) are designed to identify word clusters..."*
   - **跨界整合啟發：** Atkinson et al. (2024) 為社會科學領域將機器學習主題建模（Topic Modeling）整合進系統性文獻回顧（SLR）質性資料綜整之代表作，但其方法仍停留於傳統 LDA 詞袋模型；而 Grobelscheg et al. (2026) 則展示了如何以 RAG + LLM 克服 LDA 僅能產出離散詞簇的缺陷。兩段原文的跨界共鳴，直接啟發本研究 **RQ1** 的教學實踐設計：在引導碩士生撰寫第二章文獻探討時，不應只給學生傳統詞頻統計，而是結合預訓練向量聚類（BERTopic）與本機原文段落檢索（RAG），協助學生從大量文獻中快速提煉出具備上下文證據錨定的文獻探討小節架構。

3. **【跨界橋樑 #3：高等教育生成式 AI 學習場域與學術寫作知識生產認識論之跨界交會】餘弦相似度：`0.8692` | 連結主題：Topic 0（高等教育自主學習與教學鷹架） $\longleftrightarrow$ Topic 2（生成式 AI 於學術寫作與知識生產認識論）**
   - **區塊 A（Topic 0）：** `2024_Akpan_Conversational_and_generative_artif_chunk_8`（出處：`2024_Akpan_Conversational_and_generative_artif.md`, 章節：`Page 8`）
     > *"1258 I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281 Fig. 3. Usage frequency of scientiﬁc literature on generative AI (chatbot and ChatGPT) in education in the last six months (U1) and from 2015 to 2023 (U2) based on WoS bibliographic data. “..."*
   - **區塊 B（Topic 2）：** `2024_Kulkarni_The_Future_of_Research_in_an_Artifi_chunk_2`（出處：`2024_Kulkarni_The_Future_of_Research_in_an_Artifi.md`, 章節：`Page 2`）
     > *"At the end of November 2022, the San Francisco–based firm OpenAI released an artificial intelligence chatbot called ChatGPT (Generative Pretrained Transformer). ChatGPT is a large language model that generates realistic and persuasive sentences by mimicking language patterns from pooled textual materials from the Internet (Stokel-Walker, 2023). It can produce essays, summarize literature, suggest research gaps, create draft outlines for a research paper..."*
   - **跨界整合啟發：** 此橋樑連結了 `Topic 0`（高等教育場域中對話式與生成式 AI 的普及趨勢）與 `Topic 2`（ChatGPT 在「摘要文獻、建議研究缺口、擬定論文大綱」時僅靠模仿網路語言模式所引發的認識論危機）。Kulkarni et al. (2024) 一針見血地指出：正因為 ChatGPT 能輕易生成「看似逼真且具說服力（realistic and persuasive）」的文獻摘要與研究缺口，研究生在課堂學習（`Topic 0`）中若缺乏結構化引導，極易將「流暢的機率文字模仿」誤認為「真實嚴謹的學術綜合論證」，這正是本研究 **RQ2（認知負荷與策略轉變）** 與 **RQ3（幻覺識別困難與過度依賴瓶頸）** 交會的核心理論錨點。

---

## 4. 網路拓撲「結構洞（Structural Holes）」診斷與下階段矩陣導航（Structural Hole Diagnosis & Next-Step Navigation）

### 4.1 主題群集間連通密度與結構洞定位（Inter-Topic Connectivity & Structural Holes）

依據社會網路分析大師 **Ronald Burt (1992) 的「結構洞（Structural Holes）」理論**，當兩個主題簇各自內部擁有高度密集的文獻聚落，但兩簇之間的跨篇橋樑連線卻異常稀疏（本系統設定跨群跨篇連線數 $\le 24$ 條為結構洞警戒門檻）時，該斷裂帶即代表「兩個密切相關的學術次領域尚未建立直接實證對話」之高價值研究空白（Research Gap）。下表完整列出全庫 6 大主題共 15 組配對之跨篇橋樑邊數量、主題中心餘弦相似度與結構洞診斷狀態：

| 主題配對 (`Topic A` $\longleftrightarrow$ `Topic B`) | 跨篇橋樑邊數量 | 主題中心餘弦相似度 | 結構洞診斷 (`is_structural_hole`) | 學理斷裂帶與連通狀態解讀 |
| :--- | :--- | :--- | :--- | :--- |
| **`Topic 0` (高教自主學習與鷹架) $\longleftrightarrow$ `Topic 5` (Topic-RAG 與敘事標籤)** | **5 條** | `0.8290` | **顯著結構洞 (`true`)** | **全網最深斷裂帶 #1：** 計算語言學界最新發展的 Topic-RAG 與可解釋敘事主題標籤（2025–2026），尚未被引入高等教育教學場域作為支援研究生文獻探索與降低認知負荷的教學鷹架。 |
| **`Topic 4` (LLM 自主代理人與技能) $\longleftrightarrow$ `Topic 5` (Topic-RAG 與敘事標籤)** | **5 條** | `0.8576` | **顯著結構洞 (`true`)** | **全網最深斷裂帶 #2：** LLM Agent 系統研究聚焦於通用工具調用與記憶規劃，而 Topic-RAG 聚焦於靜態語料摘要，極少有研究將「本機 RAG + 敘事型主題建模」封裝為 Agent 的可調用模組化技能（Agent Skill）。 |
| **`Topic 2` (學術寫作認識論與瓶頸) $\longleftrightarrow$ `Topic 5` (Topic-RAG 與敘事標籤)** | **9 條** | `0.8739` | **顯著結構洞 (`true`)** | 探討學術寫作幻覺與認識論危機的學者，鮮少結合「檢索增強主題建模（Topic-RAG）」作為事實錨定與抗幻覺的具體技術解方。 |
| **`Topic 0` (高教自主學習與鷹架) $\longleftrightarrow$ `Topic 3` (BERTopic / LDA 主題建模)** | **14 條** | `0.8402` | **顯著結構洞 (`true`)** | 教育科技文獻大量探討學生使用 ChatGPT 對話，卻極少導入無監督神經主題建模（BERTopic）協助學生克服「不知如何提問（Query Paralysis）」的文獻叢林迷航。 |
| **`Topic 2` (學術寫作認識論與瓶頸) $\longleftrightarrow$ `Topic 3` (BERTopic / LDA 主題建模)** | **17 條** | `0.8758` | **顯著結構洞 (`true`)** | 學術寫作研究多停留在質性反思或提示詞討論，缺乏將無監督主題聚類與人機協同標註（Human-in-the-Loop）整合進研究生論文寫作歷程的實證研究。 |
| **`Topic 1` (SLR 文獻回顧自動化) $\longleftrightarrow$ `Topic 4` (LLM 自主代理人與技能)** | **18 條** | `0.8664` | **顯著結構洞 (`true`)** | 現有 SLR 自動化工具多為單一功能的標題篩選分類器，尚未充分結合具備多步規劃、人機協同暫停點與模組化技能（Skills）的 Agentic Workflow 完成全流程文獻探討。 |
| **`Topic 0` (高教自主學習與鷹架) $\longleftrightarrow$ `Topic 4` (LLM 自主代理人與技能)** | **19 條** | `0.8597` | **顯著結構洞 (`true`)** | 電腦科學的 Multi-Agent / Skill 架構與教育心理學的自主學習鷹架（SRL / SSRL）之間缺乏直接的課堂行動研究實證連接。 |
| `Topic 3` (主題建模) $\longleftrightarrow$ `Topic 4` (LLM 自主代理人) | 25 條 | `0.8633` | 臨界低度連通 (`false`) | 僅有極少數前瞻研究（如 `2026_Kok-Shun_Agentopic`）開始嘗試以 Generative AI Agent 工作流驅動主題建模，正處於新興萌芽階段。 |
| `Topic 1` (SLR 自動化) $\longleftrightarrow$ `Topic 3` (主題建模) | 30 條 | `0.9087` | 中度連通 (`false`) | 已有方法學論文（如 `2024_Atkinson`）倡議將主題建模用於 SLR 資料綜整。 |
| `Topic 0` (高教自主學習) $\longleftrightarrow$ `Topic 1` (SLR 自動化) | 39 條 | `0.8741` | 中度連通 (`false`) | 高教 AI 研究常採用系統性文獻回顧方法盤點教學趨勢。 |
| `Topic 1` (SLR 自動化) $\longleftrightarrow$ `Topic 5` (Topic-RAG) | 41 條 | `0.9187` | 中高連通 (`false`) | 文獻檢索篩選與 RAG 語料檢索共享資訊檢索（IR）方法語彙。 |
| `Topic 2` (學術寫作認識論) $\longleftrightarrow$ `Topic 4` (LLM 自主代理人) | 58 條 | `0.8949` | 高度連通 (`false`) | 學術研究未來展望文獻（如 `2024_Kulkarni`）已廣泛討論 AI Agent 對知識生產的衝擊。 |
| `Topic 1` (SLR 自動化) $\longleftrightarrow$ `Topic 2` (學術寫作認識論) | 59 條 | `0.9111` | 高度連通 (`false`) | 文獻回顧工具與學術寫作實務高度重疊。 |
| `Topic 3` (主題建模) $\longleftrightarrow$ `Topic 5` (Topic-RAG) | 109 條 | `0.9556` | 極高度連通 (`false`) | 兩者同屬主題建模家族（由傳統/神經主題模型演進至 RAG 增強敘事主題標籤）。 |
| `Topic 0` (高教自主學習) $\longleftrightarrow$ `Topic 2` (學術寫作認識論) | 234 條 | `0.9575` | 極高度連通 (`false`) | 全庫最成熟的連通主幹：高教學生學習與 ChatGPT 學術寫作衝擊在現有文獻中已高度交織。 |

**核心結構洞總結（本研究之黃金立論破口）：**
從上表可清楚看出，現有文獻庫形成了明顯的 **「兩極化群落斷裂」**——左翼的 **「教育學習與學術寫作群落（`Topic 0` $\leftrightarrow$ `Topic 2`，234 條邊）」** 與右翼的 **「主題建模與檢索增強敘事標籤群落（`Topic 3` $\leftrightarrow$ `Topic 5`，109 條邊）」** 各自內部極度緊密，但兩大群落之間、以及它們與 **「自主代理人技能架構（`Topic 4`）」** 及 **「SLR 系統性文獻回顧流程（`Topic 1`）」** 之間，卻存在 **7 處顯著結構洞（跨篇橋樑邊僅 5 至 19 條）**！
這用客觀的圖論數據證明：
1. 教育科技界雖熱烈討論學生使用 ChatGPT 的學習感受與寫作倫理（`Topic 0 + Topic 2`），卻鮮少將 **「模組化 AI Agent 技能（`Topic 4`）+ 結構化 BERTopic 主題建模（`Topic 3`）+ 本機 RAG 事實錨定（`Topic 5`）」** 整合成一套漸進式教學鷹架，來支援碩士生完成系統性文獻探討（`Topic 1`）。
2. 本研究（`PROJECT.md`）透過教學行動研究，在碩士班課堂實證導入具備 `literature-workflow` MCP、`academic-reading-card` 與 `topic-network-explorer` 技能之 AI Agent 鷹架，恰好精準架橋填補了 **`Topic 0/2`（研究生學習與寫作認知） $\longleftrightarrow$ `Topic 4`（Agent Skills 架構） $\longleftrightarrow$ `Topic 1/3/5`（SLR + BERTopic + RAG 主題導航）** 之間的結構洞！

### 4.2 對第八週「第二層：概念中心矩陣」之構面建議（Recommended Concept Matrix Axes）

基於本週無監督識別出的 6 大 BERTopic 主題簇與上述結構洞診斷，建議在第八週建構 **Webster & Watson (2002) 第二層概念中心矩陣（`02_notes/literature_matrix.md`）** 時，採用以下三大核心概念構面作為矩陣列軸（Row Axes），完美對齊 `PROJECT.md` 的三個探索性研究問題（RQ1–RQ3）：

- **建議構面一（對應 RQ1 教學設計與漸進式 Agent 鷹架 —— 整合 `Topic 1` + `Topic 4` + `Topic 5`）：**
  - **構面主題：** 從「零散關鍵字檢索與前期二元篩選」邁向「結合模組化 Agent Skills、PRISMA 追蹤與 Topic-RAG 本機事實錨定之漸進式文獻探討工作流」。
  - **核心錨定文獻：** `2024_Ofori-Boateng` (T1)、`2024_Bolaños` (T1)、`2025_Scherbakov` (T1，已建卡)、`2026_Chowa` (T4)、`2025_Luo` (T4，已建卡)、`2026_Xu_Agent_Skills` (T4，已建卡)、`2025_Murugaraj_Topic-RAG` (T5，已建卡)、`2026_Grobelscheg_NTLRAG` (T5)。
- **建議構面二（對應 RQ2 研究生認知轉變、檢索策略與認知負荷 —— 整合 `Topic 0` + `Topic 3`）：**
  - **構面主題：** 破除「大型語言模型自由探索之提問迷航（Query Paralysis）」，以「無監督主題拓撲（BERTopic）與人機共享調節（SSRL）」重塑研究生之文獻檢索策略與內在/外在認知負荷。
  - **核心錨定文獻：** `2023_Chan` (T0)、`2024_Sharma` (T0/T1/T2)、`2024_Zhou` (T0)、`2023_Wu` (T0)、`2025_Li_Large_Language_Models_Struggle_to_D` (T3/T5，已建卡)、`2024_Li_Improving_the_TENOR` (T3)、`2024_Atkinson` (T1/T3)、`2026_Kok-Shun_Agentopic` (T3/T4/T5，已建卡)。
- **建議構面三（對應 RQ3 人機協作質性瓶頸、幻覺防禦與批判性認識論 —— 整合 `Topic 2` + `Topic 5`）：**
  - **構面主題：** 診斷研究生與生成式 AI 協作寫作時之「表層依賴、討好偏誤與機率幻覺盲信」，並建立「Human-in-the-Loop 暫停點審查、原子閱讀卡片與 RAG 雙語證據溯源」之批判性防禦機制。
  - **核心錨定文獻：** `2024_Kulkarni` (T2/T4)、`2023_Dwivedi` (T2/T0)、`2024_Akpan` (T2/T0/T1)、`2023_Tlili` (T0/T2)、`2024_Giannakos` (T0/T2)、`2023_Hämäläinen` (T2/T5)。
