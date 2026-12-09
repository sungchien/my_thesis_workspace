---
type: literature_card
card_version: 1.0
bibtex_key: qureshi2023chatgpt
title: "Are ChatGPT and large language models “the answer” to bringing us closer to systematic review automation?"
first_author: "Qureshi, Riaz"
year: 2023
journal: "Systematic Reviews"
doi: "https://doi.org/10.1186/s13643-023-02243-z"
source_md: "01_papers/extracted_text/2023_Qureshı_Are_ChatGPT_and_large_language_mode.md"
tags: [ChatGPT, Large_Language_Models, Systematic_Review_Automation, Uncanny_Valley, Hallucination, Expertise_Paradox]
created_date: 2026-12-10
---

# 文獻卡片：Qureshi, Riaz (2023) - Are ChatGPT and large language models “the answer” to bringing us closer to systematic review automation?

## 1. 文獻元數據與引用標識 (Metadata)
- **標準引用 (APA 7th)：** Qureshi, R., Shaughnessy, D., Gill, K. A. R., Robinson, K. A., Li, T., & Agai, E. (2023). Are ChatGPT and large language models “the answer” to bringing us closer to systematic review automation? *Systematic Reviews*, *12*, Article 72. https://doi.org/10.1186/s13643-023-02243-z [出處：Page 1, Title/Header/Author list；Page 3, Supplementary Information]
- **研究領域：** 人工智慧輔助研究工具評析 [出處：Page 1, Abstract & Keywords]
- **原始文件路徑：** `01_papers/extracted_text/2023_Qureshı_Are_ChatGPT_and_large_language_mode.md`

## 2. 核心研究問題與理論框架 (RQs & Theoretical Lens)
- **核心研究問題：**
  1. 以 ChatGPT（GPT-3.5 為基礎，並附帶少許 GPT-4.0 對照測試）為代表的大型語言模型，在執行系統性文獻回顧（SR）中「偏重語言詮釋（interpretation of language）」的任務（如規劃回顧問題、擬定納入排除標準、標題篩選、生成 PubMed 檢索策略、撰寫 Python/R 統合分析程式大綱及摘要彙整）時，其回應的適切性（appropriateness）與適用性（applicability）為何？ [出處：Page 1, Abstract; Page 2, lines 82–128, 153–162]
  2. 非領域專家（non-content experts）與研究社群在將 LLMs 整合進系統性文獻回顧流程時，面臨哪些輸出錯誤風險、限制與方法學把關前提？ [出處：Page 1, Abstract; Page 2–3, lines 129–150, 171–203]
- **支撐理論框架：**
  - 無特定單一理論框架（本文為探索性評論與實務測試報告 Commentary，未建構或檢定理論）。 [出處：Page 1, lines 4, 19–53]

## 3. 研究設計與實證方法論 (Methodology & Context)
- **研究方法：** 探索性評論論文與非正式任務測試（Commentary / Exploratory Prompt Testing & Webinar Transcript Thematic Summary）。PICO Portal 團隊於 2023 年 2 月 6 日舉辦公開網路研討會（Webinar），現場示範並測試 ChatGPT 對多項 SR 語言任務的回應，並由三位作者（RQ, DS, KG）閱讀研討會聊天室逐字稿以歸納與會者回饋主題；後續於 2023 年 3 月 15 日 GPT-4.0 釋出後進行少許相似提問的補充測試。 [出處：Page 1, Abstract; Page 2, lines 78–95, 153–162; Page 3, Authors' contributions, lines 239–241]
- **研究對象與樣本量：**
  - 不適用（無人類實驗受試者樣本，且原文「Availability of data and materials」明確聲明本研究未生成或分析實證資料集；測試摘要綜整時僅使用一組 3 篇摘要 `a set of three abstracts`，亦未揭露該場研討會與會總人數或聊天訊息則數）。 [出處：Page 2, lines 125–126; Page 3, lines 179–195, 246–247]
- **研究情境：** 不適用。 [出處：Page 1, Affiliations; Page 2, lines 78–85; Page 3, Competing interests]
- **測量工具：**
  - 無量表測量工具（僅以作者專家判斷評估 ChatGPT 輸出，並由三位作者共同閱讀研討會聊天室紀錄歸納主題）。 [出處：全文檢驗，Page 2–3, lines 82–128, 240–241]

## 4. 關鍵實證數據與核心發現 (Empirical Findings)
- **量化統計結論：**
  - 無量化統計檢定。 [出處：全文檢驗，原文未提供初級統計數值；Page 3, line 246]
  - 原文引述之背景數據錨點：傳統系統性文獻回顧常耗時超過 12 個月且人力成本逾 100,000 美元（\$100,000，涵蓋資訊專家檢索、篩選、資料擷取、分析與撰寫，引自 Michelson & Reuter, 2019; Borah et al., 2017; Bullers et al., 2018）。 [出處：Page 1, lines 47–49, 56–59]
- **質性發現與核心主題：**
  - 在建構結構化回顧問題、擬定納入排除標準（eligibility criteria）與依標題篩選相關性方面，ChatGPT 能適當理解與脈絡化提問，產出可作為人工修正起點的初稿；在從 3 篇摘要中識別與摘錄相關資訊亦展現潛力，但仍夾雜錯誤，尚不足以獨立擔綱任務。 [出處：Page 2, lines 99–105, 119–128]
  - 產出的 PubMed 檢索策略「無法使用（unusable）」，甚至憑空捏造控制詞彙（fabricating controlled vocabulary）；撰寫的 Python 與 R 統合分析程式碼大綱亦含有語法或邏輯錯誤，必須由具方法學專業的使用者除錯。 [出處：Page 2, lines 106–118]
  - ChatGPT 在研究與資訊科學中呈現「恐怖谷」現象——遠觀時文句流暢、看似專業權威，但近看即暴露其對 SR 方法學缺乏深層理解；當被索取參考文獻時，產出的來源無法查證，且其運作機制是語言機率預測而非真正檢索書目資料庫。 [出處：Page 2, lines 129–144]
  - 由於輸出常在高層次外觀上看似合理卻暗藏錯誤，任何試圖用於可驗證研究的使用者都必須具備學科與方法學專業以進行主動查核（active vetting），這反過來抵銷了「以智慧自動化協助非專家」的初衷。 [出處：Page 1, Abstract, lines 28–30; Page 2, lines 145–150]
  - 對 GPT-4.0 的少許相似測試僅在 3 篇摘要綜整上見輕微改善（mild improvement），其餘任務完成度未見明顯進步；此外，LLM 輸出具非決定性（not deterministic），相同提問每次回應皆不相同。 [出處：Page 2, lines 153–168]
  - 研討會與會者對 LLM 在教育與研究之應用高度關注非專家誤用風險；作者建議未來發展應聚焦於具邏輯與布林運算規則的檢索策略訓練、文本摘要起點生成與草稿潤飾（polishing drafts），並由如 ICASR 等公開社群共同建立方法學共識。 [出處：Page 2–3, lines 171–229]

## 5. 批判性審視與方法學盲點 (Critical Limitations)
- **作者承認之限制：**
  - 原文未設獨立 `Limitations` 章節。作者於正文中揭露之邊界包括：(1) 僅測試語言詮釋類任務，未測試資料擷取（data extraction）等數據導向任務 [出處：Page 2, lines 82–86]；(2) 對新釋出之 GPT-4.0 僅作「少許測試（minor testing）」，且可能存在作者群尚未構想到的其他有效 SR 提示案例 [出處：Page 2, lines 158–164]；(3) ChatGPT 未必能完全代表持續快速演進中的所有其他大型語言模型 [出處：Page 2, lines 151–153, 168–170]。
- **審查者獨立批判（對抗性審稿視角）：**
  1. 【利益衝突與評測程序黑箱（Conflict of Interest & Lack of Methodological Transparency）】： 在 6 位作者中有 5 位（RQ, KG, TL, KR, EA）與專營 AI 輔助系統性綜述的商業平台 PICO Portal 存在創辦或顧問利益關係，而本研究測試對象 ChatGPT 實為該平台在文獻工作流中的潛在通用競品；同時，正文僅以四段定性 bullet points 總結測試結果，未公開提示詞工程細節、評估準則、錯誤率量化統計與研討會與會者背景／規模，三位作者閱讀聊天逐字稿亦未報告質性編碼一致度，嚴重削弱評測客觀性與可重現性（參照 Booth et al., 2016; Appelbaum et al., 2018）。 [出處：Page 2, lines 82–128; Page 3, lines 239–241, 253–256]
  2. 【封閉對話框視角之生態過時風險（Blindness to Tool-Augmented / RAG Agent Architectures）】： 作者將「不能檢索真實書目資料庫」與「必然捏造控制詞彙及假引用」視為 LLM 難以用於 SR 的本質缺陷，但該判斷高度綁定於 2023 年初「無聯網、無 API 工具呼叫、無本機知識庫接地（Grounding）」的裸機網頁聊天框模式。一旦轉向結合檢索增強生成（RAG）、確定性資料庫 API（如 OpenAlex / PubMed）與結構化工作流的 AI Agent，檢索與事實查核由確定性工具承擔、LLM 僅專注語意轉譯與結構化綜整，原文「自動化必然不可靠」的結論即無法直接外推適用（參照 Shadish et al., 2002 外推邊界條件）。 [出處：Page 2, lines 106–118, 134–144]
  3. 【玩具級測試規模與未檢驗之查核認知負荷（Toy-Scale Evaluation & Unmeasured Verification Load）】： 文中評估文獻綜整能力時僅輸入「3 篇摘要」，遠不能代表實務系統綜述或碩士論文文獻探討動輒數十篇全文的跨篇合成難度；更重要的是，作者雖鋭利指出「非專家必須進行主動查核（active vetting）」，卻完全未測量或拆解「從零手寫」與「審核修正看似逼真的 AI 恐怖谷輸出」兩者在研究者認知負荷（Cognitive Load）與隱性誤導風險上的具體差異。 [出處：Page 1, lines 28–30; Page 2, lines 125–150]

## 6. 對本研究 PROJECT.md 的直接啟發 (Actionable Insights)
- **對 RQ1（教學設計與鷹架）的啟發：**
  - 本文對 SR 任務的優劣切分，可直接作為本研究設計碩士班漸進式 AI Agent 教學鷹架的「任務適配守門原則」：(1) 允許並引導研究生在研究問題結構化（RQ 聚焦）、納入排除標準擬定與標題初篩階段借助 LLM 進行發散與初步整理，以降低開題起步門檻；(2) 禁止學生將純對話式 LLM 直接用於生成資料庫檢索式或憑空產出文獻引用（防範捏造控制詞彙與假書目），並藉此論證課程導入確定性 MCP 檢索管線與本機向量檢索（RAG）的教學必要性。 [對照原文 Page 2, lines 99–118, 135–144]
- **對 RQ2（認知歷程與轉變）的啟發：**
  - 與本 RQ 無直接關聯（本文為針對系統性文獻回顧任務之專家評論，未涉及研究生研究動機、認知負荷或自我調節學習之實證測量工具與歷程檢定）。
- **對 RQ3（人機協同瓶頸與實務障礙）的啟發：**
  - 本文核心提出的兩大概念可直接納入本研究分析學生每週研究日記（`04_research_data/diaries/`）與協作文本的質性編碼敏銳概念（Sensitizing Concepts）：
  - 「恐怖谷驗證障礙（Uncanny Valley Verification Barrier）」： AI 產出在語言與結構表面上極度擬真（"passes as authentic"），導致碩士生誤信虛構的專業術語、檢索式或無效引文而無法自覺。 [對照原文 Page 1, lines 28–30; Page 2, lines 129–144]
  - 「專家前提悖論（Expertise Paradox）」： 碩士班新手正處於「非領域專家（non-content experts）」階段，若 AI 工具需要深厚方法學與學科背景才能有效辨錯除錯，學生在實務操作中究竟會因此產生過度依賴，抑或承受沉重的事後查核挫折，正是 RQ3 須深挖的核心人機協作瓶頸。 [對照原文 Page 2, lines 145–150]
- **本研究可推進的空間（Research Gap）：**
  - Qureshi et al. (2023) 在純對話式 ChatGPT 情境下得出了悲觀的「專家前提悖論」（自動化需要專家把關，反而失去了輔助新手的意義）。本研究（`PROJECT.md`）正可在此斷裂點上往前推進兩大步：(1) 工程與教學鷹架解方： 透過「本機原件 RAG + MCP 確定性檢索工具鏈 + 強制頁碼錨定與 HITL 人機審查閘門」的約束型 AI Agent 工作流，將隱性的專家查核規準結構化、外部化為課堂鷹架，讓非資深專家之碩士生也能安全操作；(2) 實證歷程填補： 以 15 位碩士生為期一學期的行動研究與每週日記，實證檢驗此類約束型 Agent 能否真正化解 Qureshi 所預言的「恐怖谷誤導與查核失效」困境。

## 7. 核心原文引述與出處錨點 (Key Direct Quotes)
1. *"In its current form, ChatGPT presents as an “uncanny valley"*
   — Commentary Body (Uncanny valley metaphor), p. 2, lines 129–134.
2. *"With the model’s current capabilities, we anticipate that anyone attempting to use ChatGPT for providing verifiable and content/context-specific research will find that the recipient must have expertise in the subject matter. Unfortunately, this pre-requisite defeats the purpose of having an “intelligent"*
   — Commentary Body (Expertise prerequisite paradox), p. 2, lines 145–150.
3. *"Furthermore, we advise that great caution should be taken by non-content experts in using these tools due to much of the output appearing, at a high level, to be valid, while much is erroneous and in need of active vetting."*
   — Abstract, p. 1, lines 28–30.
