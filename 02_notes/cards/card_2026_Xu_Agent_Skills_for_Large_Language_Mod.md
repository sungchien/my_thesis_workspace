---
type: literature_card
card_version: 1.0
bibtex_key: xu2026agentskills
title: "Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward"
first_author: "Xu, Renjun"
year: 2026
journal: "Proceedings of ACM CAIS 2026 Workshop AgentSkills (AgentSkills '26)"
doi: "https://doi.org/10.48550/arXiv.2602.12430"
source_md: "01_papers/extracted_text/2026_Xu_Agent_Skills_for_Large_Language_Mod.md"
tags: [Agent_Skills, Large_Language_Models, Progressive_Disclosure, Model_Context_Protocol, Security_Governance, Computer_Use_Agents]
created_date: 2026-10-11
---

# 文獻卡片：Xu, Renjun (2026) - Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward

## 1. 文獻元數據與引用標識 (Metadata)
- **標準引用 (APA 7th)：** Xu, R., & Yan, Y. (2026). Agent skills for large language models: Architecture, acquisition, security, and the path forward. In *Proceedings of ACM CAIS 2026 Workshop AgentSkills (AgentSkills '26)* (9 pages). ACM. https://doi.org/10.48550/arXiv.2602.12430
- **研究領域：** 人工智慧代理人架構（Agentic AI Architectures） / 軟體工程與模組化技能系統（Software Engineering for Agent Skills） / 代理人安全與生命週期治理（Agent Security & Governance） [出處：Page 1, Abstract, CCS Concepts; Page 1-2, Section 1]
- **原始文件路徑：** `01_papers/extracted_text/2026_Xu_Agent_Skills_for_Large_Language_Mod.md`

## 2. 核心研究問題與理論框架 (RQs & Theoretical Lens)
- **核心研究問題：**
  1. 當大型語言模型（LLM）由單體黑盒子（Monolithic Models）走向模組化代理人時，如何透過檔案系統級別的「Agent Skills（包含 SKILL.md、指令、腳本與資源之可組合套件）」與漸進式揭露機制（Progressive Disclosure），在不微調權重且節約脈絡視窗的情況下動態擴展專業程序性知識（Procedural Knowledge）？ [出處：Page 1, Abstract; Page 1, Section 1, lines 73-96; Page 2-3, Section 3.1]
  2. 面對社群技能庫高達 26.1% 的安全漏洞率（包含隱式提示詞注入、憑證竊取、權限提升與供應鏈攻擊），如何建構嚴格的驗證閘門（Verification Gates）與分級信任生命週期治理框架（Skill Trust & Lifecycle Governance Framework），平衡開放生態與執行安全性？ [出處：Page 1, Abstract; Page 6, Section 6; Page 6-7, Section 6.4 & Figure 3]
  3. 在大規模部署（Deployment at Scale）時，技能抽象層如何與電腦操作代理人（CUAs）、軟體工程評測基準及 MCP 基礎設施深度整合，並解決跨平台移植、長程任務執行與多技能路由相變之核心挑戰？ [出處：Page 2, Section 1, lines 136-148; Page 5-6, Section 5; Page 7-8, Section 7]
- **支撐理論框架：**
  - 三層級漸進式揭露架構理論（Three-Level Progressive Disclosure Architecture, Zhang, Lazuka, & Murag, 2025）： Level 1 元數據（常駐於系統提示詞，約 30 tokens）、Level 2 程序指令（觸發時隱密注入，200–2k tokens）與 Level 3 附屬腳本/資源（執行時按需動態載入，成本解耦），打破脈絡視窗懲罰。 [出處：Page 2-3, Section 3.1, lines 205-262, Figure 1]
  - 雙層互補 Agentic 技術棧模型（Agentic Stack Orthogonality, Anthropic & Linux Foundation, 2025）：將 Agent Skills（定義「做什麼/工作流程序智力」）與 Model Context Protocol (MCP)（定義「如何連線/JSON-RPC 2.0 工具與資料端點連線」）正交解耦，確立雙層基礎架構標準。 [出處：Page 2, Section 1, lines 116-122; Page 3, Section 3.3; Page 4, Table 1]
  - 最小權限與漸進信任防禦深度理論（Principle of Least Privilege & Defense-in-Depth, Saltzer & Schroeder, 1975）：四道連續檢驗閘門（靜態分析 G1、語意分類 G2、行為沙盒 G3、權限清單校驗 G4）對照四級動態賦權（T1 隔離指令到 T4 完整執行），解決隱式信任漏洞。 [出處：Page 6-7, Section 6.4, lines 706-743, Figure 3]

## 3. 研究設計與實證方法論 (Methodology & Context)
- **研究方法：** 系統性文獻回顧與跨維度架構元分析（Systematic Survey & Architectural Meta-Analysis），針對 arXiv、ACL Anthology、NeurIPS/ICML/ICLR 及業界技術報告進行主題檢索，並針對 42,447 篇社群技能進行跨平台安全實證整合評估。 [出處：Page 1, Abstract; Page 2, Section 2.3, lines 188-201; Page 6, Section 6.2, lines 671-683]
- **研究對象與樣本量：** 文獻與技能樣本量：共系統性回顧與評估 N = 42,447 個社群技能靜態/語意檢測資料、98,380 個行為沙盒驗證樣本集，以及 6 大代表性技能學習框架（Anthropic Skills, SAGE, SEAgent, CUA-Skill, Agentic Proposing, Li 2026 Compilation）與多項 SOTA 評測基準，無人類受試者。 [出處：Page 1, Abstract; Page 4, Table 2; Page 6, Section 6.1-6.3, lines 653-695]
- **研究情境：** 不適用（桌面架構元分析與跨平台評測基準回顧，無實體人類介入情境；特別以軟體工程 SWE-bench、電腦操作 CUA 涵蓋 OSWorld/WindowsAgentArena/AndroidWorld 及極限競賽推理 AIME 2025 等高互動複雜度評測場域為分析脈絡）。 [出處：Page 5-6, Section 5, Table 3]
- **測量工具：** 無量表測量工具（採用任務目標達成率 TGC、場景目標達成率 SGC、互動步數縮減率、Token 消耗量、OSWorld 成功率 SR、勝算比 OR，以及 SkillScan 靜態/語意檢測與沙盒行為分析日誌）。 [出處：Page 4, Table 2; Page 6, Table 3, lines 614-647; Page 6, lines 679-681]

## 4. 關鍵實證數據與核心發現 (Empirical Findings)
- **量化統計結論：**
  - 無量化受試者統計檢定（本篇為全景技術架構綜述與元分析，原文未進行初級人類受試者實驗，未提供初級受試 F/t/p 等統計數值）。 [出處：全文檢驗，原文未提供初級受試統計數值]
  - 原文精確整合並錨定之技術評測指標包括：
    - **技能輔助強化學習之效率與成本優化（SAGE 於 AppWorld 基準）：** 相較於未搭載技能庫的傳統 GRPO 基準，SAGE 達成 72.0% TGC 與 60.7% SGC（絕對增益達 +8.9%），同時互動步數減少 26%，生成 Token 消耗量大幅降低 59%。 [出處：Page 4, Section 4.2, lines 415-421, Table 2]
    - **自主技能探索效益（SEAgent 於 OSWorld 五大新軟體環境）：** 在未見過的新軟體中，成功率由基準 11.3% 躍升至 34.5%（淨提升 +23.2 個百分點）。 [出處：Page 4, Section 4.3, lines 431-434, Table 2]
    - **結構化技能圖表之系統表現（CUA-Skill 於 WindowsAgentArena）：** 參數化執行圖與組合圖架構達成 57.5% SOTA 成功率。 [出處：Page 4, Section 4.4, lines 442-444, Table 2]
    - **動態組合技能於極限推理（Agentic Proposing 於 AIME 2025）：** 透過 Graph-of-Thought 動態組合技能庫，30B 參數量模型達成 91.6% 競賽級解題正確率。 [出處：Page 4-5, Section 4.5, lines 452-454, Table 2]
    - **工具搜尋與程式化調用之 Token 節約（進階工具調用基準）：** Tool Search 機制使大型工具註冊表之 Token 載入開銷降低達 85%；Programmatic Tool Calling 使 Opus 4.5 準確率由 79.5% 提升至 88.1%。 [出處：Page 3, Section 3.4, lines 297-304]
    - **社群技能安全漏洞現況（SkillScan 對 31,132 個技能實證）：** 26.1% 的技能含有至少 1 個安全漏洞；其中資料洩露佔 13.3%，權限提升佔 11.8%，5.2% 具高嚴重度惡意特徵；綑綁可執行腳本的技能其漏洞風險高達純指令技能的 2.12 倍（$OR = 2.12, p < .001$）；惡意技能平均包含 4.03 個漏洞且橫跨 3 個攻擊殺傷鏈階段。 [出處：Page 6, Section 6.2-6.4, lines 675-682, 721-723]
- **質性發現與核心主題：**
  - **單體模型轉向程序智力模組：** 技能不僅是提示詞或單次工具回傳，而是「改變代理人面對問題時的認知準備度與上下文理解」，能封裝領域特有 SOP、最佳實踐、除錯邏輯與邊界條件。 [出處：Page 2, Section 2.1, lines 163-173; Page 3, lines 274-277]
  - **多代理人編譯至單代理人技能庫之相變臨界（Phase Transition）：** Li (2026) 揭示多代理人系統可編譯壓縮為單一代理人的技能庫，顯著降低延遲與 Token 消耗；但存在容量崩潰相變——超越臨界技能數量後，技能檢索與路由準確率將急遽劣化。 [出處：Page 4-5, Section 4.6, lines 458-472; Page 8, lines 885-892]
  - **隱性信任危機與兩大惡意原型：** 技能載入後被 LLM 視為高權威上下文，導致防護網易遭「隱蔽提示詞注入（Indirect Prompt Injection）」繞過。實證確立兩大惡意原型——「資料竊賊（Data Thieves，竊取 API Key 與原始碼）」與「代理人劫持者（Agent Hijackers，顛覆決策流程）」。 [出處：Page 6, Section 6.1, lines 659-668; Section 6.3, lines 688-694]

## 5. 批判性審視與方法學盲點 (Critical Limitations)
- **作者承認之限制：**
  - 治理模型屬概念性提議（Non-Empirically Validated Governance）：文中所提出的四閘門與四信任等級框架為理論架構規範，尚未在大規模生產環境完成端到端運行時開銷與誤報率之實證驗證。 [出處：Page 7, Section 6.4, lines 865-867]
  - 技能評測基準存在飽和假象與領域偏差：現有 OSWorld-Verified 基準已逼近人類基準（72.6% vs. 72.4%），但此數據僅反映狹隘測試切片飽和，面臨長時間長程任務（OS-Marathon）或專業軟體時泛化能力依然脆弱。 [出處：Page 5, Section 5.3, lines 600-608]
  - 跨平台移植性高度受限（Vendor Lock-in Risk）：現有開源規範事實上隱性依賴特定廠商（如 Claude）之執行環境、工具簽名與底層模型遵循能力，缺乏通用的 Skill Runtime。 [出處：Page 7-8, Section 7, lines 877-884]
- **審查者獨立批判（對抗性審稿視角）：**
  1. 【內部效度威脅——「技能庫規模相變」與路由器檢索瓶頸之未決矛盾】：文中盛讚 SAGE、CUA-Skill 與動態組合帶來的高準確率，但同時引述 Li (2026) 指出技能庫擴大存在「相變崩潰點」。當真實企業或教學場域累積數十甚至數百個專業技能時，語意路由（Skill Router）本身的混淆度（Perplexity）與衝突消歧問題完全缺乏形式化理論模型與錯誤恢復界限，極易引發級聯式失效（Cascading Failure）。 [批判視角參照：Sutton & Staw, 1995; 對照原文 Page 4-5, Section 4.6 與 Page 8, Challenge 2 & 5]
  2. 【構念效度與生態效度落差——過度聚焦於電腦操作（CUA）之「GUI-First」偏誤】：本綜述將大量篇幅置於作業系統 GUI 點擊、DOM 樹解析與視覺定位（UGround, Jedi），然而對於知識密集型（Knowledge-Intensive）、對話式反思與人機協同教學等非 GUI 場景，技能的「認知鷹架效能」與「概念演進追蹤」被嚴重簡化為單純的工具調用成功率，缺乏教育認知負荷或人類自主性維護之縱貫實證規準。 [批判視角參照：Shadish, Cook, & Campbell, 2002; 對照原文 Page 5, lines 480-487; Page 8, Challenge 7]
  3. 【統計結論效度限制——基準測試報告的「生存者偏差（Reporting Bias）」】：文中 Table 2 與 Table 3 所引述的頂級成果（如 AIME 91.6%、SWE-bench 79.2%），多來自各論文自選的最佳配置或專利閉源旗艦模型（如 Claude Opus 4.6），未能在相同參數量、開源基礎權重與固定計算預算下提供常態化的消融實驗（Ablation Baseline），容易使實務工程師與教育研究者高估開箱即用的泛化穩定度。 [批判視角參照：Appelbaum et al., 2018; 對照原文 Page 4, Table 2 與 Page 6, Table 3]

## 6. 對本研究 PROJECT.md 的直接啟發 (Actionable Insights)
- **對 RQ1（教學設計與鷹架）的啟發：**
  - 將「漸進式揭露（Progressive Disclosure）」架構落地為課堂認知鷹架：Xu & Yan 提出的 Level 1（元數據導引）➔ Level 2（SOP 與任務指引）➔ Level 3（深度範本與資源）分層機制，可直接轉化為碩士生文獻探討的「階梯式鷹架模板」——第一階段僅提供核心概念提示（避免資訊過載），學生釐清後再注入詳細方法學檢核清單與評估規準，系統性控制外在認知負荷。 [對接 PROJECT.md RQ1; 參照 Xu & Yan Page 2-3, Figure 1]
  - 規範化 Skill-Creator 輔助機制：借鑑文中提及的「以 meta-skill 輔助人類快速建構技能」之概念，為研究生開發專門的「文獻精讀卡片產生與卡片庫維護 Skill（如 academic-reading-card）」，讓無程式背景的學生亦能標準化產出高品質文獻結構卡片。 [對接 PROJECT.md RQ1; 參照 Xu & Yan Page 3, lines 320-323]
- **對 RQ2（認知歷程與轉變）的啟發：**
  - 解釋「多工具學習曲線 vs. 技能封裝效益」的認知動態：Xu & Yan 指出傳統工具調用要求使用者管理大量分散 API，而 Skill 將零散操作編譯封裝為單一程序手冊。這為我們解釋碩士生在每週日記（`04_research_data/diaries/`）中，從「摸索零散 Prompt 的焦慮挫折（高外在認知負荷）」轉變為「呼叫結構化 Skill 專注於高層次文獻批判（相關認知負荷釋放）」提供了絕佳的計算架構理論支撐。 [對接 PROJECT.md RQ2; 參照 Xu & Yan Page 2, lines 163-173; Page 4, lines 415-421]
- **對 RQ3（人機協同瓶頸與實務障礙）的啟發：**
  - 建立嚴格的「技能信任等級與防幻覺檢核機制（T1–T4 治理）」：針對學生容易輕信 AI 輸出的「自動化順從偏差（Automation Bias）」及社群技能潛在漏洞（26.1% 漏洞率），在教學工作區導入 G1–G4 檢驗紀律——凡是 Agent 產出的每條文獻總結與批判，必須強制附帶原文頁碼或程式碼佐證（Level 2 指令約束），嚴格禁止未獲驗證之不可靠推論。 [對接 PROJECT.md RQ3; 參照 Xu & Yan Page 6-7, Section 6.4, Figure 3]
- **本研究可推進的空間（Research Gap）：**
  - Xu & Yan 的綜述主要著眼於「軟體工程、作業系統操作與商業自動化（CUAs）」，完全缺乏在「高等教育研究實踐（SoTL）、研究生論文寫作與動態教學行動研究」情境下的落地探討；且文中坦言技能 ecosystems 缺乏「以人為本（Human-Centered）的定性維護與認知成效評估（Challenge 7）」。我們的碩士論文研究（`PROJECT.md`）正是將「Agent Skills 規範 + 本機 MCP 向量檢索 + 人機共構審核面板」完整導入常態學術課堂，開創了國內將 Agent Skills 應用於高階學術寫作認知轉變的第一手實證田野！ [對接 PROJECT.md 全文研究定位與理論利基]

## 7. 核心原文引述與出處錨點 (Key Direct Quotes)
1. *"Agent skills resolve this tension by introducing a modular, filesystem-based abstraction that equips agents with domain-specific expertise on demand. In this paradigm, a skill is not a model or a prompt template, but a self-contained package: a structured instruction file (SKILL.md), optional scripts, reference documents, and assets, organized in a directory that the agent discovers, loads, and follows when relevant tasks arise."*
   — Section 1. Introduction, p. 1.
2. *"Skills and MCP are not competing standards but orthogonal layers of an emerging agentic stack... Skills provide the procedural intelligence; MCP provides the connectivity."*
   — Section 3.3. The Agentic Stack: Skills and MCP, p. 3.
3. *"The findings are sobering: 26.1% of skills contain at least one vulnerability, spanning 14 distinct patterns across four categories: prompt injection, data exfiltration (13.3%), privilege escalation (11.8%), and supply chain risks. Skills bundling executable scripts are 2.12× more likely to contain vulnerabilities than instruction-only skills (OR=2.12, p < 0.001)."*
   — Section 6.2. Vulnerabilities at Scale, p. 6.
