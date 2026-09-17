# 核心研究問題（RQs）概念心智圖與多維度關鍵字庫

本文件奠基於 `PROJECT.md`，旨在將三大核心探索性研究問題（Exploratory RQs）概念化、視覺化，並建立支援文獻檢索與教學設計的多維度關鍵字庫，對齊 11 月中旬計畫書口試與 SoTL 期刊發表之雙重目標。

---

## 1. 三大核心 RQs 的系統架構關聯

本研究採用教育行動研究（Action Research）與教學實踐研究（SoTL）取向，三大 RQs 形成「**教學介入（RQ1） $\to$ 歷程轉變（RQ2） $\to$ 摩擦回饋與調適（RQ3）**」之動態演進循環：

```mermaid
graph TD
    classDef rq1 fill:#e8f4fd,stroke:#2b6cb0,stroke-width:2px,color:#1a365d;
    classDef rq2 fill:#e6fffa,stroke:#234e52,stroke-width:2px,color:#064e3b;
    classDef rq3 fill:#fff5f5,stroke:#9b2c2c,stroke-width:2px,color:#7f1d1d;
    classDef env fill:#f7fafc,stroke:#4a5568,stroke-width:1px,stroke-dasharray: 5 5,color:#1a202c;

    subgraph FIELD["課程場域：碩士論文文獻探討（15人小班 / 11月中口試）"]
        RQ1["<b>RQ1：教學設計與漸進式鷹架</b><br/>(AI Agent 角色定義、Prompt 鷹架、階梯任務)"]:::rq1
        
        RQ1 -->|引導學生實作| RQ2["<b>RQ2：內在認知歷程轉變</b><br/>(動機轉變、檢索策略演進、認知負荷重分配)"]:::rq2
        
        RQ2 -->|人機協作產出障礙| RQ3["<b>RQ3：人機協作瓶頸與質性障礙</b><br/>(幻覺識別、批判反思不足、過度依賴/代理權流失)"]:::rq3
        
        RQ3 -.->|質性日記與課堂觀察回饋| RQ1
    end
```

---

## 2. 概念心智圖（Mermaid Mindmaps）

### 2.1 整體概念心智圖總覽

```mermaid
flowchart LR
    classDef rootNode fill:#dbeafe,stroke:#1d4ed8,stroke-width:2.5px,color:#1e3a8a;
    classDef rq1Node fill:#f3e8ff,stroke:#7e22ce,stroke-width:2px,color:#4c1d95;
    classDef rq2Node fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#064e3b;
    classDef rq3Node fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#7f1d1d;
    classDef subNode fill:#f1f5f9,stroke:#94a3b8,stroke-width:1.5px,color:#0f172a;
    classDef leafNode fill:#ffffff,stroke:#cbd5e1,stroke-width:1px,color:#334155;

    ROOT(("<b>AI Agent 融入<br/>碩士文獻探討</b>")):::rootNode

    %% RQ1 模組
    ROOT --> RQ1["<b>RQ1：教學設計與鷹架</b>"]:::rq1Node
    RQ1 --> RQ1_1["階段性鷹架設計"]:::subNode
    RQ1_1 --> RQ1_1_1["題目收斂與關鍵詞探索"]:::leafNode
    RQ1_1 --> RQ1_1_2["語意檢索與矩陣綜述"]:::leafNode
    RQ1_1 --> RQ1_1_3["學術論證與結構化寫作"]:::leafNode
    RQ1 --> RQ1_2["Agent 角色與引導模式"]:::subNode
    RQ1_2 --> RQ1_2_1["蘇格拉底式提問者"]:::leafNode
    RQ1_2 --> RQ1_2_2["批判性審查者"]:::leafNode
    RQ1_2 --> RQ1_2_3["結構化文獻助手"]:::leafNode
    RQ1 --> RQ1_3["硬鷹架與軟鷹架整合"]:::subNode
    RQ1_3 --> RQ1_3_1["系統 Prompt 提示詞範本"]:::leafNode
    RQ1_3 --> RQ1_3_2["每週教師同儕反思對話"]:::leafNode

    %% RQ2 模組
    ROOT --> RQ2["<b>RQ2：認知轉變與歷程</b>"]:::rq2Node
    RQ2 --> RQ2_1["認知負荷重分配"]:::subNode
    RQ2_1 --> RQ2_1_1["外在負荷降低：篩選繁瑣資料"]:::leafNode
    RQ2_1 --> RQ2_1_2["內在負荷維持：理解深層概念"]:::leafNode
    RQ2_1 --> RQ2_1_3["增生負荷提升：概念建構與綜合"]:::leafNode
    RQ2 --> RQ2_2["資訊尋求行為演進"]:::subNode
    RQ2_2 --> RQ2_2_1["由關鍵字檢索轉向對話式探索"]:::leafNode
    RQ2_2 --> RQ2_2_2["Kuhlthau 搜尋歷程焦慮轉化"]:::leafNode
    RQ2 --> RQ2_3["研究動機與自我效能"]:::subNode
    RQ2_3 --> RQ2_3_1["勝任感提升：產出框架成就感"]:::leafNode
    RQ2_3 --> RQ2_3_2["研究焦慮降低與學術自信建立"]:::leafNode

    %% RQ3 模組
    ROOT --> RQ3["<b>RQ3：人機協作瓶頸</b>"]:::rq3Node
    RQ3 --> RQ3_1["知識與技術障礙"]:::subNode
    RQ3_1 --> RQ3_1_1["幻覺識別困難與假文獻查證"]:::leafNode
    RQ3_1 --> RQ3_1_2["Prompt 語意表達不精確"]:::leafNode
    RQ3 --> RQ3_2["認知與批判障礙"]:::subNode
    RQ3_2 --> RQ3_2_1["認知卸載過度：缺乏獨立思辨"]:::leafNode
    RQ3_2 --> RQ3_2_2["被動接受 AI 摘要而不讀原文"]:::leafNode
    RQ3 --> RQ3_3["學術規範與主體性"]:::subNode
    RQ3_3 --> RQ3_3_1["學術誠信邊界與引用迷思"]:::leafNode
    RQ3_3 --> RQ3_3_2["研究者自我論點主體性迷失"]:::leafNode
```

---

### 2.2 RQ1 展開：教學設計與 AI Agent 漸進式鷹架

緊扣 11 月中計畫書口試（Ch1-Ch3）的產出時程，將 12 週教學規劃為四大鷹架階段：

```mermaid
graph LR
    subgraph S1["第一階段：定位與拓撲（第 1-3 週）"]
        T1["任務：研究問題定義與主題收斂"]
        A1["Agent 角色：主題發散與對齊教練"]
        O1["產出：概念邊界圖與初步關鍵字群"]
    end

    subgraph S2["第二階段：深掘與綜述（第 4-6 週）"]
        T2["任務：核心文獻群篩選與對比矩陣"]
        A2["Agent 角色：文獻綜述助手與矩陣整理者"]
        O2["產出：Synthesis Matrix（文獻綜合矩陣）"]
    end

    subgraph S3["第三階段：辯證與串聯（第 7-9 週）"]
        T3["任務：批判性評析、研究缺口（Gap）辨識"]
        A3["Agent 角色：批判性審查者（Devil's Advocate）"]
        O3["產出：Ch2 文獻探討骨架與論證脈絡"]
    end

    subgraph S4["第四階段：成稿與自評（第 10-12 週）"]
        T4["任務：整合 Ch1 緒論與 Ch3 方法論"]
        A4["Agent 角色：口試模擬委員與文字潤飾者"]
        O4["產出：計畫書口試版初稿（Pass Defense）"]
    end

    S1 --> S2 --> S3 --> S4
```

---

### 2.3 RQ2 展開：學生認知歷程與轉變維度

整合 **認知負荷理論（CLT）**、**資訊尋求歷程（ISP）** 及 **自我決定理論（SDT）**：

```mermaid
graph TD
    subgraph CLT["認知負荷理論維度 (Sweller)"]
        CL1["外在負荷 (Extraneous Load)<br/>📉 顯著降低：Agent 消除繁瑣的手動摘要與文獻格式處理"]
        CL2["內在負荷 (Intrinsic Load)<br/>⚖️ 維持或調節：學生理解高階概念的難度依研究題目而異"]
        CL3["增生負荷 (Germane Load)<br/>📈 有效提升：心力釋放至文獻比較、跨學門綜述與理論建構"]
    end

    subgraph ISP["資訊尋求與心理歷程 (Kuhlthau)"]
        P1["啟動/選擇期：困惑、缺乏方向感、文獻焦慮（Anxiety）"]
        P2["探索協作期：與 Agent 密集對話、思維碰撞但面臨資訊過載"]
        P3["成形/收集期：方向明確、自信心回升、掌控感增強（Clarity & Relief）"]
    end

    subgraph SDT["動機與自我效能 (Deci & Ryan / Bandura)"]
        M1["自主感（Autonomy）：從被動接受文獻轉為主動指派任務"]
        M2["勝任感（Competence）：快速建立全景視野，提升學術寫作自信"]
    end

    CL1 & CL3 --> P2 & P3
    P3 --> M1 & M2
```

---

### 2.4 RQ3 展開：人機協作瓶頸與質性障礙

```mermaid
graph TD
    classDef barrier fill:#fff5f5,stroke:#e53e3e,stroke-width:1.5px,color:#7f1d1d;

    B1["<b>1. 認識論與驗證障礙 (Epistemic & Verification)</b><br/>• 幻覺引用（Hallucinated Citations）：查證虛構篇名/作者的高昂時間成本<br/>• 內容表面化：Agent 產出看似邏輯流暢但實質缺乏理論深度的陳腔濫調"]:::barrier

    B2["<b>2. 批判思維與過度認知卸載 (Cognitive Offloading & Critique)</b><br/>• 自動化偏誤（Automation Bias）：學生直接採用 AI 觀點，不讀原始論文<br/>• 忽視研究限制：對文獻之方法論邊界缺乏批判性省思"]:::barrier

    B3["<b>3. 溝通與提示詞精準度障礙 (Prompting & Articulation)</b><br/>• 領域知識落差：因自身概念未成形，無法給出精準 context 與引導詞<br/>• 單輪對話陷阱：缺乏多輪遞歸追問、情境校正與反思性提示能力"]:::barrier

    B4["<b>4. 學術主體性與倫理迷思 (Agency & Integrity)</b><br/>• 主體性模糊：分不清文字中何處為個人論點、何處為 AI 生成觀點<br/>• 引用倫理困惑：如何合法、透明揭露 AI 在研究歷程中的參與度"]:::barrier
```

---

## 3. 多維度中英文關鍵字矩陣（Multidimensional Keyword Matrix）

| 維度 | 中文關鍵字 | 英文核心關鍵字 (Core Keywords) | 英文延伸 / 同義詞 (Synonyms & Variations) |
| :--- | :--- | :--- | :--- |
| **A. 場域與對象<br/>(Context & Population)** | 高等教育、碩士研究生、學位論文、教學實踐研究 | Higher Education, Graduate Students, Master's Thesis, Scholarship of Teaching and Learning (SoTL) | Postgraduate education, Master's candidates, Dissertation writing, Educational action research, Graduate training |
| **B. 技術介入<br/>(Technology Intervention)** | 人工智慧代理、生成式 AI、大型語言模型、人機協作 | AI Agents, Generative AI (GenAI), Large Language Models (LLMs), Human-AI Collaboration | AI-assisted academic writing, Conversational AI, Human-AI teaming, AI co-pilot, Intelligent pedagogical agents |
| **C. 教學設計<br/>(Pedagogy & Scaffolding)** | 漸進式鷹架、教學鷹架、提示詞工程、任務導向學習 | Instructional Scaffolding, Progressive Scaffolding, Prompt Engineering, Task-based Learning | Scaffolded inquiry, Cognitive scaffolding, Adaptive guidance, Scaffolded reflection, Stepwise pedagogy |
| **D. 認知與心理<br/>(Cognitive & Affective)** | 認知負荷理論、研究自我效能、資訊尋求歷程、認知卸載 | Cognitive Load Theory (CLT), Research Self-Efficacy, Information Search Process (ISP), Cognitive Offloading | Epistemic agency, Metacognitive monitoring, Academic motivation, Literature anxiety, Perceived competence |
| **E. 任務與障礙<br/>(Task & Bottlenecks)** | 文獻探討、批判性綜合、AI 幻覺、自動化偏誤、學術主體性 | Literature Review, Critical Literature Synthesis, AI Hallucination, Automation Bias, Scholarly Agency | Critical thinking, Academic integrity, Verification literacy, Algorithmic literacy, Superficial synthesis |

---

## 4. 學術資料庫檢索語法範例（Search Strings）

適用於 Web of Science (WoS)、Scopus、ERIC 及 Google Scholar（設定文獻範圍為 2022–2025 年實證研究）：

### 4.1 針對 RQ1（教學設計與 AI 鷹架）
```text
("Higher Education" OR "Graduate Students" OR "Postgraduate") AND 
("Generative AI" OR "AI Agent" OR "Large Language Models" OR "ChatGPT") AND 
("Scaffolding" OR "Instructional Design" OR "Pedagogical Framework") AND 
("Literature Review" OR "Academic Writing" OR "Thesis")
```

### 4.2 針對 RQ2（認知轉變、負荷與動機）
```text
("Generative AI" OR "AI-assisted" OR "AI Agents") AND 
("Cognitive Load" OR "Self-Efficacy" OR "Motivation" OR "Information Seeking" OR "Metacognition") AND 
("Graduate Students" OR "Postgraduate" OR "Thesis Writing" OR "Research Process")
```

### 4.3 針對 RQ3（協作障礙、幻覺與批判性反思）
```text
("Generative AI" OR "Human-AI Collaboration" OR "AI in Education") AND 
("Hallucination" OR "Cognitive Offloading" OR "Critical Thinking" OR "Automation Bias" OR "Academic Integrity") AND 
("Literature Review" OR "Scholarly Writing" OR "Research Synthesis")
```

---

## 5. 實務應用與研究數據串接建議

1. **落實於每週反思日記 (`04_research_data/diaries/`)：**
   - 將 **RQ2（認知狀態、負荷轉變）** 與 **RQ3（質性障礙、查核幻覺經歷）** 化為學生反思日記的固定提示題：
     - *「本週你在使用 Agent 時，哪一項任務感到認知負擔大幅減輕？又有哪一項讓你感到額外的思維挑戰？」*
     - *「本週 Agent 曾提供過哪些疑似虛構或陳腔濫調的內容？你是透過何種方式檢核與修正的？」*
2. **對齊 11 月口試進度節奏：**
   - 四階段鷹架與時程緊密掛鉤（1-3 週主題收斂 $\to$ 4-6 週文獻矩陣 $\to$ 7-9 週批判缺口與論證 $\to$ 10-12 週初稿口試模擬），確保學生能如期完成 Chapter 1 至 Chapter 3 並通過計畫書口試。
