---
type: literature_card
card_version: 1.0
bibtex_key: scherbakov2025emergence
title: "The emergence of large language models as tools in literature reviews: a large language model-assisted systematic review"
first_author: "Scherbakov, Dmitry"
year: 2025
journal: "Journal of the American Medical Informatics Association"
doi: "https://doi.org/10.1093/jamia/ocaf063"
source_md: "01_papers/extracted_text/2025_Scherbakov_The_emergence_of_large_language_mod.md"
tags: [Large_Language_Models, Review_Automation, Systematic_Review, Scoping_Review, Covidence, Evidence_Synthesis]
created_date: 2026-10-29
---

# 文獻卡片：Scherbakov, Dmitry (2025) - The emergence of large language models as tools in literature reviews: a large language model-assisted systematic review

## 1. 文獻元數據與引用標識 (Metadata)
- **標準引用 (APA 7th)：** Scherbakov, D., Hubig, N., Jansari, V., Bakumenko, A., & Lenert, L. A. (2025). The emergence of large language models as tools in literature reviews: A large language model-assisted systematic review. *Journal of the American Medical Informatics Association*, *32*(6), 1071–1086. https://doi.org/10.1093/jamia/ocaf063
- **研究領域：** 生物醫學資訊學與公共衛生科學（Biomedical Informatics & Public Health Sciences） / 系統性文獻回顧與證據綜合自動化（Systematic Review & Evidence Synthesis Automation） / 大型語言模型自然語言處理應用（NLP & Large Language Models in Literature Reviews） [出處：Page 1071, Title, Affiliations & Abstract, lines 1-23]
- **原始文件路徑：** `01_papers/extracted_text/2025_Scherbakov_The_emergence_of_large_language_mod.md`

## 2. 核心研究問題與理論框架 (RQs & Theoretical Lens)
- **核心研究問題：**
  1. 當前利用大型語言模型（LLMs）自動化科學文獻回顧流程（Review Automation）的最新研究現況為何？在「探討文獻回顧自動化方法之方法學論文（Methodological papers）」與「實際揭露由 LLM 輔助產出之文獻回顧論文（Review papers created with LLM support）」之間呈現何種分佈落差？ [出處：Page 1071, Abstract, lines 15, 19; Page 1072, Introduction, line 59]
  2. 現有 LLM 文獻回顧自動化研究涵蓋了哪些文獻回顧類型（如系統性文獻回顧、敘事性回顧、元分析、範疇界定回顧等）以及哪些具體回顧階段（如文獻檢索、標題與摘要篩選、全文篩選、資料萃取、證據綜合、品質與偏誤評估、論文草擬與圖表程式碼生成）？ [出處：Page 1072, Introduction, line 59; Page 1074, Results, lines 149-154, Figure 4]
  3. 各類大型語言模型架構（特別是 GPT-based 與 BERT-based 模型）在不同文獻回顧自動化階段（文獻檢索、標題摘要篩選、資料萃取）展現之量化效能指標（Accuracy、Precision、Recall、Specificity、F1 等）與研究團隊態度為何？結合「人機共識校準（Human-LLM Consensus）」與「三次推論多數決投票（3-Run Majority Voting）」之 Covidence GPT-4o 外掛管線能否有效支援大規模系統性回顧？ [出處：Page 1071, Abstract, lines 17-19; Page 1072-1073, Introduction & Methods, lines 59, 91-97; Page 1074-1075, Results, lines 155-167]
- **支撐理論框架：**
  - 無特定單一理論框架（本文為結合 LLM 輔助執行之系統性文獻回顧與方法學綜述，原文未採用特定心理學或教育學理論模型；整體研究設計遵循 PRISMA 2020 系統性文獻回顧報告規範與 PICO 架構，並立基於前代機器學習／主動學習文獻篩選演進脈絡，以及「小樣本雙人共識對照 LLM 多數決投票之人機校準［Human-LLM Consensus & Majority Voting］」與「低精確率欄位人工覆核［Precision < 80% Manual Verification］」之方法論治理原則）。 [出處：Page 1071-1073, Introduction & Methods, lines 31, 47-57, 63, 95-97；全文檢驗]

## 3. 研究設計與實證方法論 (Methodology & Context)
- **研究方法：** LLM 輔助之系統性文獻回顧（LLM-assisted Systematic Review，預先註冊於 Open Science Framework [OSF]，遵循 PRISMA 2020 指引），結合自建之 Covidence OpenAI GPT-4o 自動化外掛管線（自動化執行標題摘要篩選、全文篩選與資料萃取三階段）與跨模型效能指標之記述性統計及盒鬚圖（Boxplot）比較分析。 [出處：Page 1071, Abstract, lines 15-17; Page 1072-1073, Methods, lines 63, 91-97, 127]
- **研究對象與樣本量：**
  - 文獻樣本量：於 2024 年 6 月檢索共識別 $N = 3,788$ 篇文獻（PubMed $n = 2,174$、Scopus $n = 1,207$、Dimensions $n = 356$、Google Scholar $n = 48$，外加引用文獻追蹤 $n = 3$）；移除 $447$ 篇重複文獻（人工移除 $1$ 篇、Covidence 自動移除 $446$ 篇）後，對 $3,341$ 篇進行標題與摘要篩選（排除 $3,041$ 篇），對剩餘 $300$ 篇進行全文檢索與資格評估（排除 $128$ 篇，主因為「未描述任何回顧階段之自動化」佔 $n = 88$），最終納入 $N = 172$ 篇符合資格之研究（含 $146$ 篇方法學論文與 $26$ 篇實際揭露使用 LLM 之文獻回顧論文），無人類受試者。 [出處：Page 1071, Abstract, line 19; Page 1073-1074, Results, lines 135-143, 165-167, Figure 2]
- **研究情境：** 不適用（桌面系統性文獻回顧，無實體人類受試介入情境；初始資料庫檢索由人類審查員於 2024 年 6 月執行，篩選與資料萃取則透過 Python 與 R 建構之中介軟體串接 Covidence 平台與 Microsoft Azure 雲端 OpenAI GPT-4o 模型自動執行，並搭配 Google NotebookLM［2024 年 8 月版］、ChatGPT-4o 與 Scite.ai［2024 年 8 月版］輔助低精確率欄位查核、資料清理、R 繪圖程式碼生成與論文初稿撰寫）。 [出處：Page 1071, Abstract, line 17; Page 1072-1073, Methods, lines 81, 91-95, 127-129]
- **測量工具：**
  - 無量表測量工具（採用 PRISMA 2020 檢核表、專家團隊設計並轉化為 LLM 提示詞之 12 項結構化資料萃取表單［Data Charting Form］、人機共識校準基準［由 2 名人類審查員先對 100 篇摘要與 30 篇全文達成共識，再與 LLM 3 次推論多數決投票結果比對建立人機共識］，以及各納入文獻所報告之分類與萃取效能指標：Accuracy、Precision、Recall、Specificity、F1-score 及 G-score、Jaccard similarity 等）。 [出處：Page 1072-1073, Methods, lines 63, 95-124; Page 1074, Results, line 157]

## 4. 關鍵實證數據與核心發現 (Empirical Findings)
- **量化統計結論：**
  - 無推論統計檢定（本篇為結合 LLM 輔助之系統性文獻回顧，採用頻次計數、百分比、平均數 $M$、標準差 $SD$ 與盒鬚圖中位數／四分位距［IQR］進行跨研究記述性彙整，原文未執行 $F$、$t$、$p$ 等推論統計假設檢定或雙重獨立標註 Kappa 信度檢驗）。 [出處：Page 1073, Methods, lines 125-127；全文檢驗]
  - 原文精確萃取並錨定之記述性統計與跨模型效能指標包括：
  - **納入文獻性質、研究態度與資金來源分佈（$N = 172$）：** 高達 $84.9\%$（$n = 146$）為探討如何以 LLM 自動化特定回顧階段之「方法學論文（Methods papers）」，僅 $15.1\%$（$n = 26$）為「實際揭露使用 LLM 輔助完成之文獻回顧論文（Actual reviews）」；研究團隊對 LLM 自動化持正面態度者佔 $69.8\%$（$n = 120$）、持混合或審慎態度者佔 $25.0\%$（$n = 43$）、持負面經驗者僅佔 $5.2\%$（$n = 9$）；超過半數研究（$n = 97, 56.4\%$）報告獲得公共經費資助。 [出處：Page 1071, Abstract, line 19; Page 1075, Results, lines 165-168]
  - **研究地理分佈（橫跨 43 國，Figure 3）：** 美國發表量居首（$n = 60, 34.9\%$；在具州別資料之 $47$ 篇中，田納西州、紐約州與麻薩諸塞州各佔 $n = 5, 10.6\%$，加州 $n = 4, 8.5\%$，北卡羅來納州與俄亥俄州各 $n = 3, 6.4\%$），其次依序為澳洲（$n = 14, 8.14\%$）、英國與中國（各 $n = 13, 7.6\%$）、德國（$n = 11, 6.4\%$）、加拿大（$n = 7, 4.1\%$）與印度（$n = 6, 3.5\%$）。 [出處：Page 1074, Results, lines 145-148, Figure 3]
  - **自動化涵蓋之文獻回顧類型與階段分佈（Figure 4 & Table 2）：** 回顧類型以「系統性文獻回顧（Systematic Review）」最多（$n = 118, 68.6\%$），其次為「文獻／敘事性回顧（Literature/Narrative Review）」（$n = 37, 21.5\%$）、「元分析（Meta-Analysis）」（$n = 19, 11.0\%$）、「其他／未特定」（$n = 14, 8.1\%$）、「範疇界定回顧（Scoping Review）」（$n = 8, 4.7\%$）、「快速回顧（Rapid Review）」（$n = 6, 3.5\%$）與「傘狀回顧（Umbrella Review）」（$n = 2, 1.2\%$）；回顧階段則以「文獻檢索（Searching for publications）」（$n = 60, 34.9\%$）與「資料萃取（Data extraction）」（$n = 54, 31.4\%$）最受關注，其次為「標題與摘要篩選（Title and abstract screening）」（$n = 43, 25.0\%$）、「證據綜合／摘要（Evidence synthesis/summarization）」（$n = 32, 18.6\%$）、「論文草擬（Drafting a publication）」（$n = 22, 12.8\%$）、「全文篩選（Full-text screening）」（$n = 14, 8.1\%$）、「品質與偏誤評估（Quality and bias assessment）」（$n = 12, 7.0\%$）、「文獻分類（Publication classification）」（$n = 10, 5.8\%$）、「其他階段」（$n = 6, 3.5\%$）與「程式碼及圖表生成（Code and plots generation）」（$n = 4, 2.3\%$）。 [出處：Page 1071, Abstract, line 19; Page 1074, Results, lines 149-154, Figure 4, Table 2]
  - **LLM 模型架構採用率與效能指標報告比例（Figure 5）：** GPT/ChatGPT 系列模型具絕對主導地位（$n = 126, 73.3\%$［摘要作 $73.2\%$］），其次為 BERT-based 模型（$n = 32, 18.6\%$）、LLaMA/Alpaca（$n = 8, 4.7\%$）、Claude（$n = 7, 4.1\%$）、Google Bard/Gemini（$n = 5, 2.9\%$）、Mistral（$n = 4, 2.3\%$）、BART（$n = 3, 1.7\%$），以及 Bing 與 XLNet（各 $n = 2, 1.2\%$）；在 $172$ 篇文獻中，$79$ 篇（$45.9\%$）報告常見量化指標（Accuracy、Precision/Recall、F1），$36$ 篇（$20.9\%$）採用 G-score 或 Jaccard similarity 等其他指標，$57$ 篇（$33.1\%$）僅依賴質性評估。 [出處：Page 1071, Abstract, line 19; Page 1074-1075, Results, lines 155-158, Figure 5]
  - **GPT-based 與 BERT-based 模型跨階段彙整效能比較（Figure 6）：** 在「資料萃取（Data extraction）」階段，GPT 模型表現顯著優於 BERT 模型，GPT 平均精確率（Precision）達 $M = 83.07\%, SD = 10.43$（摘要作 $83.0\%, SD = 10.4$）、平均召回率（Recall）達 $M = 85.99\%, SD = 9.82$（摘要作 $86.0\%, SD = 9.8$），而 BERT 模型之平均精確率偏低且變異極大（$M = 61.06\%, SD = 31.26$）、平均召回率為 $M = 80.03\%, SD = 10.09$；在「標題與摘要篩選（Title/abstract screening）」階段，BERT 模型之平均準確率（Accuracy $M = 80.87\%, SD = 11.81$）與平均精確率（Precision $M = 65.6\%, SD = 17.65$）高於 GPT 模型（Accuracy $M = 77.34\%, SD = 13.06$；Precision $M = 63.2\%, SD = 24.34$），惟 GPT 模型之平均召回率（Recall $M = 80.42\%, SD = 23.31$）優於 BERT 模型（Recall $M = 72.93\%, SD = 23.95$）。 [出處：Page 1071, Abstract, line 19; Page 1075, Results, line 163, Figure 6]
  - **本研究自身工作流之人工查核閾值與 AI 代筆比例：** 當特定萃取欄位之基準測試精確率低於 $80\%$（Precision $< 0.8$）時，強制指派人類審查員搭配 Google NotebookLM 驗證修正；最終論文本身約 $40\%$ 的緒論（Introduction）、$90\%$ 的結果（Results）與 $30\%$ 的討論（Discussion）由不同 LLM 生成初稿再經人類專家編輯查核。 [出處：Page 1073, Methods, lines 97, 127-129]
- **質性發現與核心主題：**
  - **「單點階段自動化測試」與「全週期端到端回顧實踐」之落差：** 現有研究高達 $84.9\%$ 僅聚焦於測試單一階段（如篩選或資料萃取）的自動化可行性，極少數涵蓋完整回顧生命週期，且僅 $15.1\%$ 為實際揭露使用 LLM 的綜述論文，反映出學界對期刊審查AI 生成內容規範之疑慮與潛在發表壁壘。 [出處：Page 1075-1079, Results & Discussion, lines 165-167, 181-184, 295]
  - **GPT 模型於「資料萃取」之突破與「文獻檢索」之引用幻覺弱點：** 相較於需大量人工標註訓練集、跨專案遷移性差且設定門檻高的傳統機器學習與規則系統（如 MedEx、Abstrackr），GPT-based 模型在最耗時複雜的「資料萃取」階段展現優異精確率與召回率；然而在「文獻檢索」階段表現相對低落，主因在於直接提示生成式模型產出科學引用時極易引發「引用幻覺（High hallucination rates）」。 [出處：Page 1072, Introduction, lines 49-56; Page 1079, Discussion, lines 301-302]
  - **人類審查角色由「初級雙盲勞力」轉向「人機共識校準與高階監督（Supervision）」：** 傳統雙人獨立篩選仍會遺漏約 $3\%$ 相關文獻（單人快速回顧更遺漏達 $13\%$）；本研究展示透過小樣本（100 篇摘要、30 篇全文）建立「人機共識校準」與「三次推論多數決投票」可有效揪出人類共識中的偽陽性／偽陰性，主張未來應將耗時階段委派予經校準之 LLM，並將人類專家心智資源重新導向至流程監督、低信度數值查核與透明揭露。 [出處：Page 1072, Introduction, lines 43-45; Page 1073, Methods, lines 95-97; Page 1080, Limitations & Conclusion, lines 317-323]

## 5. 批判性審視與方法學盲點 (Critical Limitations)
- **作者承認之限制：**
  - 未執行納入文獻之品質與偏誤風險評估（No Quality or Risk of Bias Assessment）：因納入之 $172$ 篇文獻包含方法學論文、會議摘要與實際綜述，研究設計高度異質，故未進行文獻品質與偏誤評估。 [出處：Page 1073, Methods, line 125]
  - 數值與效能指標欄位之 LLM 萃取精確率偏低（Lower Accuracy for Numeric Data Extraction）：本研究使用校準後之 LLM 作為審查員，但在萃取「效能指標（Performance metrics）」等數值類別時準確率較低（$< 80\%$），雖經單一人工審查員與 NotebookLM 複核修正，相關結果仍須審慎看待，且在涉及治療效果比較的量化元分析上仍具技術與倫理挑戰。 [出處：Page 1071, Abstract, line 21; Page 1073, Methods, lines 97, 127; Page 1079-1080, Limitations & Conclusion, lines 307-317, 325-327]
  - 仰賴作者主動揭露而缺乏自動化 AI 偵測之遺漏偏誤（Reliance on Author Self-Disclosure）：篩選「由 LLM 輔助完成之文獻回顧」時完全依賴原作者公開聲明，未採用任何自動偵測 LLM 生成文本之工具，因此極可能漏失大量實際使用 LLM 卻未揭露之文獻回顧。 [出處：Page 1072, Methods, line 65; Page 1080, Limitations, lines 319-320]
- **審查者獨立批判（對抗性審稿視角）：**
  1. 【構念效度威脅——「文獻檢索階段」之雙重操作定義混淆與 BERT／生成式 LLM 之分類學錯置（Construct Conflation in "Searching" & Taxonomic Blurring）】：作者在 Figure 4B 與 Figure 6 將「文獻檢索（Searching for publications，$n = 60, 34.9\%$）」列為第一大自動化階段，並在討論中將其效能偏低歸咎於「要求模型生成科學引用時的高幻覺率（High hallucination rates）」（Page 1079, line 301）。然而在系統性回顧方法學中，「以 LLM 輔助建構資料庫布林檢索式（Boolean Query Formulation）」與「直接要求無連網之生成式模型憑參數量記憶吐出參考文獻（Direct Citation Generation）」屬於截然不同的兩個構念，後者本質上是對語言模型的錯誤濫用；作者未加區隔便將兩者的 Precision/Recall 混合平均，嚴重扭曲了檢索自動化的真實效度。此外，作者在檢索策略（Table 1）中將 2020–2022 年基於監督式微調的 Encoder 模型（BERT）與自迴歸生成式大型語言模型（GPT-4、Claude）混為一談，導致歷史發展脈絡與零樣本提示（Zero-shot Prompting）能力邊界模糊。 [批判視角參照：Shadish, Cook, & Campbell, 2002; Wallace & Wray, 2021; 對照原文 Page 1073, Table 1, line 87; Page 1074-1075, Results, lines 153-163, Figure 4B & Figure 6; Page 1077-1079, Table 2 & Discussion, lines 195-288, 301-302]
  2. 【統計結論與內部效度威脅——跨異質樣本之「未加權簡單算術平均（Unweighted Naive Pooling）」與自身單人查核之循環驗證偏誤（Statistical Conclusion Validity & Single-Reviewer Verification Bias）】：首先，在 $172$ 篇納入文獻中僅 $79$ 篇（$45.9\%$）報告常見量化指標，作者在比較 GPT 與 BERT 效能（Figure 6）時，完全未考量各原始研究之樣本數規模差異（從數十篇小型測試至數千篇語料）、領域難度及模型世代（GPT-3.5 vs. GPT-4），即直接計算未加權算術平均數（$M$）與標準差（$SD$），亦未報告隨機效應元分析或異質性指標 $I^2$；觀諸 BERT 資料萃取精確率高達 $SD = 31.26\%$、GPT 標題摘要篩選精確率高達 $SD = 24.34\%$，顯示底層研究存在極端異質性，簡單算術平均嚴重違反元分析統計結論效度。其次，作者自身在完成 100 篇摘要與 30 篇全文校準後，其餘逾 3,000 篇摘要與 270 篇全文皆交由 GPT-4o 篩選，且資料萃取精確率僅由「單一人類審查員（A single human reviewer）」評估並以武斷的 $80\%$ 作為人工介入門檻（Page 1073, line 97）；這與作者在前言（Page 1072, line 45）自述「單人審查會遺漏高達 $13\%$ 相關文獻」產生方法學自相矛盾，形成「以未經雙盲驗證之 LLM 管線來評估 LLM 管線效度」的內部效度循環風險。 [批判視角參照：Appelbaum et al., 2018; Shadish, Cook, & Campbell, 2002; 對照原文 Page 1072-1073, Introduction & Methods, lines 45, 95-97, 127; Page 1074-1075, Results, lines 157-163, Figure 6]
  3. 【生態效度與學術主體性危機——多雲端商業付費牆耦合（Commercial SaaS Coupling）與「90% 結果段落由 AI 代筆」之認知外包風險（Reproducibility & Cognitive Offloading）】：作者所展示的工作流高度依賴封閉商業平台 Covidence、微軟 Azure 雲端 OpenAI GPT-4o API、Google NotebookLM、Scite.ai，甚至包含由人類審查員「手動將萃取資料複製貼上至 ChatGPT 網頁視窗進行清理」（Page 1073, line 127），不僅存在嚴重的商業付費牆與跨平台斷裂，更難以在無機構授權之常態教學環境中重現。尤有甚者，作者坦承全文高達 $40\%$ 的緒論、$90\%$ 的結果與 $30\%$ 的討論由 LLM 直接生成初稿（Page 1073, line 129），這直接導致其結果與討論高度停留在表面頻次報表（地理分佈、模型計數），缺乏對提示詞工程架構、RAG 事實錨定機制或錯誤型態的深度方法學剖析；若在碩士班文獻探討教學中放任學生採取此種高比例 AI 代筆模式，將引發嚴重的認知卸載（Cognitive Offloading）與批判思考萎縮。 [批判視角參照：Booth et al., 2016; Wallace & Wray, 2021; 對照原文 Page 1073, Methods, lines 91-94, 127-129; Page 1074-1075, Results, lines 145-168; Page 1079, Discussion, lines 303-304]

## 6. 對本研究 PROJECT.md 的直接啟發 (Actionable Insights)
- **對 RQ1（教學設計與鷹架）的啟發：**
  - 確立「分階段差異化賦權（檢索階段鎖定真實資料庫 API vs. 萃取階段結構化欄位引導）」之教學鷹架：Scherbakov 等人實證揭示，LLM 在「資料萃取（Data extraction）」階段具備高精確率（GPT $M = 83.07\%$）與高召回率（$M = 85.99\%$），但在「文獻檢索」階段若直接要求模型吐出引用則因高幻覺率而表現低落。這為本研究 RQ1 的漸進式教學架構提供了堅實的方法學實證背書：在課堂中，我們嚴格禁止碩士生直接向 ChatGPT 索取文獻清單，而是強制透過本機 `literature-workflow` MCP 工具鏈（`search_candidate_papers` 串接真實學術資料庫）結合 PRISMA 人工審查暫停點完成檢索與篩選；待取得真實全文 Markdown 後，再發揮 LLM 於「資料萃取」的強項，透過「七維度原子閱讀卡片（`academic-reading-card`）」引導學生與 Agent 協同進行高精確度的結構化知識萃取。 [對接 PROJECT.md RQ1; 參照 Scherbakov et al. Page 1071, Abstract, line 19; Page 1073, Methods, lines 95-99; Page 1075, Results, line 163; Page 1079, Discussion, lines 301-302]
  - 將「小樣本校準（Calibration）與低信度數值人工複核（Precision < 80% Verification）」轉化為課堂品質把關機制：借鑑作者「先以小樣本建立人機共識，並針對精確率較低的統計數值欄位強制指派人工與跨工具交叉查核」的設計，具體落實於本研究閱讀卡片審核面板（Card Curator）的「三層級認知責任光譜」——要求學生必須在 Tier 2 親自勾選核對所有統計數據與效度批判，將研究生角色由「被動接收者」提升為「系統性回顧之高階監督者（Supervisor）」。 [對接 PROJECT.md RQ1; 參照 Scherbakov et al. Page 1073, Methods, lines 95-97, 127; Page 1080, Limitations, lines 317-318]
- **對 RQ2（認知歷程與轉變）的啟發：**
  - 與本 RQ 無直接關聯（本文為探討大型語言模型於系統性文獻回顧各階段自動化效能與模型分佈之生物醫學資訊學系統性回顧，未涉及人類受試者、研究生學習動機、認知負荷量表或反思日誌之認知轉變歷程測量）。 [對接 PROJECT.md RQ2；依防強套紀律誠實標註]
- **對 RQ3（人機協同瓶頸與實務障礙）的啟發：**
  - 實證錨定「檢索引用幻覺」與「數值資料萃取失真（Numeric Extraction Inaccuracy）」兩大核心人機協作瓶頸：作者明確指出 LLM 在生成科學文獻引用時存在高幻覺率，且在萃取複雜「數值與統計效能指標」時精確率顯著偏低（$< 80\%$）。這直接印證本研究 RQ3 所欲剖析的學生常見質性障礙（幻覺識別困難與數據盲從），證明在碩士班文獻探討教學中，必須強制執行「逐項原文頁碼與行號錨定（Per-Item Citation & Page Anchoring）」及「無初級統計數值時誠實標註無統計檢定」之防幻覺紀律。 [對接 PROJECT.md RQ3; 參照 Scherbakov et al. Page 1071, Abstract, line 21; Page 1073, Methods, line 97; Page 1079-1080, Discussion & Limitations, lines 301-302, 307-308]
  - 以「90% 結果由 AI 代筆之淺層化現象」作為防範研究生「過度依賴與批判反思不足」的反面教材：作者揭露其文稿高達 $90\%$ 的結果與 $30\%$ 的討論由 LLM 生成初稿，並呼籲學界應公開揭露提示詞與生成段落；然而過度仰賴 AI 代筆亦使其綜合論述流於表面數據報表。這直接啟發本研究 RQ3 的教學介入設計：在文獻卡片第 5 維度強制要求提出至少 2 點超越作者自述限制的「對抗性審稿人批判」，並在「第 6 維度（對本研究的直接啟發）」嚴格要求研究生親筆主導思辨，阻斷將學術論證主體性全盤讓渡予 AI 的過度依賴瓶頸。 [對接 PROJECT.md RQ3; 參照 Scherbakov et al. Page 1073, Methods, line 129; Page 1080, Conclusion, line 323]
- **本研究可推進的空間（Research Gap）：**
  - 由「84.9% 零碎階段測試與多雲端商用拼裝工具鏈」推進至「本機開源 RAG + MCP 全週期整合管線於碩士班課堂之教學實踐行動研究」：Scherbakov 等人指出現有文獻高達 $84.9\%$ 僅停留在單一階段的方法學測試、極少涵蓋全週期流程，且其自身管線高度綁定昂貴的商業 SaaS（Covidence + Azure GPT-4o + 手動複製貼上至 ChatGPT 清理），同時在討論中預言未來將湧現更多低成本本機模型（Local Models）自動化方案（Page 1079, line 303）。我們的碩士論文研究（`PROJECT.md`）不僅透過本機雙欄 PDF 清洗（`extract_pdf_to_md.py`）、本機 `BAAI/bge-base-en-v1.5` 768 維向量檢索（`paper_retriever_mcp.py`）、`literature-workflow` MCP 工具鏈與 PRISMA 規範化追蹤，建構出零商業付費牆、高可重現且無縫串接的全週期本機文獻探討架構，更將研究視野從純粹的「機器精確率／召回率基準測試」推進至「15 位碩士生在真實學位論文開題壓力下，如何透過漸進式 Agent 鷹架克服人機協作瓶頸並實現認知轉變」的教育行動研究，填補了 AI 輔助文獻回顧在高等教育教學實踐（SoTL）領域的實證空白！ [對接 PROJECT.md 全文研究定位與方法論創新; 參照 Scherbakov et al. Page 1075-1080, Results, Discussion & Limitations, lines 165-167, 181, 295-304, 317]

## 7. 核心原文引述與出處錨點 (Key Direct Quotes)
1. *"Of the 3788 articles retrieved, 172 studies were deemed eligible for the final review. ChatGPT and GPT-based LLM emerged as the most dominant architecture for review automation (n = 126, 73.2%). A significant number of review automation projects were found, but only a limited number of papers (n = 26, 15.1%) were actual reviews that acknowledged LLM usage."*
   — Abstract (Results), p. 1071.
2. *"GPT-based LLMs were the most dominant type of LLMs and the ones that seemed to yield remarkable results in the data extraction, arguably the most complex and time-consuming stage of any review. The relatively low result in searching for publications can be attributed to high hallucination rates, when these models are prompted to generate scientific citations on the research topic, this was especially noticeable in earlier versions of GPT-based models."*
   — Section: Discussion, p. 1079.
3. *"We used calibrated LLMs as reviewers in this project. Some extraction categories, such as performance metrics, had relatively lower accuracy. Therefore, the results of this extraction category should be taken with caution. Nevertheless, in this review, LLMs achieved remarkable results in accuracy, making it possible to delegate time-consuming phases of review to LLMs... However, we believe that the LLM approach could substitute human reviewers, and human effort should be redirected to supervision of the review process."*
   — Section: Limitations, pp. 1079–1080.
