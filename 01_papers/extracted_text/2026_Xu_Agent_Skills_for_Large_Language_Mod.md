# **Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward** 

Renjun Xu ReDiscovery Hangzhou, China rux@zju.edu.cn 

## **Abstract** 

The transition from monolithic language models to modular, skill-equipped agents marks a defining shift in how large language models (LLMs) are deployed in practice. Rather than encoding all procedural knowledge within model weights, agent skills—composable packages of instructions, code, and resources that agents load on demand—enable dynamic capability extension without retraining. It is formalized in a paradigm of <mark>progressive disclosure,</mark> portable skill definitions, and integration with the Model Context Protocol (MCP). This survey provides a comprehensive treatment of the agent skills landscape, as it has rapidly evolved during the last few months. We organize the field along four axes: (i) ar- <mark>chitectural foundations</mark> , examining the SKILL.md specification, progressive context loading, and the complementary roles of skills and MCP; (ii) <mark>skill acquisition,</mark> covering reinforcement learning with skill libraries (SAGE), autonomous skill discovery (SEAgent), and compositional skill synthesis; (iii) deployment at scale, emphasizing <mark>computer-use agents (CUAs)</mark> while situating them alongside software-engineering, web, tool-use, and embodied-agent benchmarks; and (iv) security, where recent empirical analyses report that 26.1% of community-contributed skills contain vulnerabilities, motivating our proposed <mark>Skill Trust and Lifecycle Governance Framework</mark> —a four-tier, gate-based permission model that maps skill provenance to graduated deployment capabilities. We identify seven open challenges—from cross-platform skill portability to capability-based permission models—and propose a research agenda for realizing trustworthy, selfimproving skill ecosystems. Unlike prior surveys that broadly 

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than the author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org. _AgentSkills ’26, San Jose, USA_ 

© 2026 Copyright held by the owner/author(s). Publication rights licensed to ACM. 

> ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM 

Yang Yan 

Westlake University Hangzhou, China 

yanyang@westlake.edu.cn 

cover LLM agents or tool use, this work focuses specifically on the emerging skill abstraction layer and its implications for the next generation of agentic systems. An accompanying collection of agent skills resources is available at https://github.com/scienceaix/agentskills. 

**_CCS Concepts:_** • **Computing methodologies** → **Machine learning** ; _Natural language processing_ ; • **Software and its engineering** → Software development techniques. 

**_Keywords:_** Agent skills, large language models, tool use, computer-use agents, Model Context Protocol, skill libraries, agentic AI, progressive disclosure, security 

#### **ACM Reference Format:** 

Renjun Xu and Yang Yan. 2026. Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward. In _Proceedings of ACM CAIS 2026 Workshop AgentSkills (AgentSkills ’26)._ ACM, New York, NY, USA, 9 pages. https://doi.org/10.48550/ arXiv.2602.12430 

## **1 Introduction** 

The capabilities of large language models have expanded dramatically, yet their utility as autonomous agents remains constrained by a fundamental tension: general-purpose models possess broad knowledge but lack the specialized procedural expertise that real-world tasks demand. Fine-tuning addresses this partially, but at significant cost and with limited composability. Retrieval-augmented generation (RAG) provides external knowledge, but the retrieved passages are passive—they cannot prescribe multi-step workflows, bundle executable code, or adapt the agent’s tool permissions at runtime. 

_<mark>Agent skills</mark>_ <mark>resolve this tension by introducing a modular, f</mark> i <mark>lesystem-based abstraction that equips agents with domainspecif</mark> i <mark>c expertise on demand.</mark> In this paradigm, a skill is not a model or a prompt template, but a self-contained package: a structured instruction file (SKILL.md), optional scripts, reference documents, and assets, organized in a directory that the agent discovers, loads, and follows when relevant tasks arise [37]. The distinction from traditional tools is architectural: tools execute and return results, whereas <mark>skills</mark> _<mark>prepare</mark>_ <mark>the agent to solve a problem by injecting procedural knowledge, modifying execution context, and enabling progressive disclosure of information.</mark> 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Xu and Yan 

Anthropic formalized this concept in October 2025 with the launch of Agent Skills across Claude’s product surface [7], followed by its release as an open standard in December 2025 [3]. Within four months, the anthropics/skills repository accumulated over 62,000 GitHub stars, partner-built skills from Atlassian, Figma, Canva, Stripe, and Notion entered a curated directory, and structurally identical architectures were independently adopted by other frontier model providers. 

This rapid convergence reflects a broader recognition: as <mark>agents move from research prototypes to production deployments, the industry needs standardized mechanisms for packaging, distributing, and governing procedural expertise.</mark> The parallel maturation of the Model Context Protocol (MCP)—an open standard for connecting agents to external data and tools, donated to the Linux Foundation’s Agentic AI Foundation in December 2025 [5]—provides the complementary infrastructure layer. <mark>Together, skills and MCP def</mark> i <mark>ne an emerging</mark> _<mark>agentic stack</mark>_ <mark>in which skills supply the “what to do” and MCP supplies the “how to connect</mark> .” 

This survey is the first to provide a focused treatment of the agent skills paradigm. While excellent surveys exist on LLM agents broadly [18, 20], tool use [23], and GUI agents [12, 38], none specifically examines the _skill abstraction layer_ that has emerged as a unifying architectural primitive. Our contributions are: 

1. A systematic analysis of the Agent Skills architecture, including progressive disclosure, the SKILL.md specification, and its relationship to MCP (Section 3). 

2. A taxonomy of skill acquisition methods spanning reinforcement learning, autonomous exploration, compositional synthesis, and human-authored knowledge packaging (Section 4). 

3. A critical assessment of deployment settings for skills, emphasizing the computer-use agent (CUA) stack while situating it within broader software-engineering, web, function-calling, and embodied-agent evaluation contexts (Section 5). 

4. The first consolidated treatment of agent skill security, synthesizing three concurrent empirical studies, and an original **Skill Trust and Lifecycle Governance Framework** that maps acquisition provenance through verification gates to graduated deployment permissions (Section 6). 

5. An articulation of seven open challenges and a research agenda for the field (Section 7). 

carefully crafted instructions could elicit impressive zeroshot and few-shot behaviors, but prompts are ephemeral, non-modular, and difficult to version or share. _Tool use and function calling_ (2023–2024) enabled models to invoke external APIs, but each tool is atomic—a single function with defined inputs and outputs. Tools execute and return; they do not reshape the agent’s understanding of a task. 

_Skill engineering_ (2025–present) introduces a higher-order abstraction. A skill is a _bundle_ that can include instructions, workflow guidance, executable scripts, reference documentation, and metadata, all organized to be dynamically loaded when relevant. The key insight is that many real-world tasks require not a single tool call but a coordinated sequence of decisions informed by domain-specific procedural knowledge. A PDF-processing skill, for example, does not merely expose a “fill form” function; it teaches the agent _how_ to approach PDF manipulation, which libraries to use, what edge cases to handle, and what code to execute [37]. 

### **2.2 Relationship to Prior Work** 

Several foundational works anticipated the skill paradigm. Voyager [29] introduced a skill library for embodied agents in Minecraft, where LLM-generated programs were stored and composed to solve increasingly complex tasks. CREATOR [21] and Large Language Models as Tool Makers [9] explored the idea that LLMs could create their own tools. Toolformer [24] demonstrated self-taught tool use. However, these works focused on _model-generated_ skills in constrained environments. The Agent Skills paradigm, by contrast, emphasizes _human-authored, portable, and governed_ skill packages designed for production deployment across heterogeneous agent platforms. 

### **2.3 Scope and Methodology** 

In this survey, we systematically searched arXiv, ACL Anthology, NeurIPS/ICML/ICLR proceedings, and official technical publications using queries centered on “agent skills,” “skill library,” “LLM tool use,” “computer-use agent,” and “Model Context Protocol.” We explicitly exclude earlier surveys’ coverage of general LLM agent architectures and broad tool-use taxonomies, focusing instead on the skill abstraction layer and its immediate ecosystem. Because skill packaging has first matured in software-facing agent environments, our deployment section gives CUAs extended treatment; nevertheless, we treat this as a representative stress case rather than the full boundary of the paradigm. 

## **3 Architectural Foundations** 

## **2 Background and Scope** 

### **2.1 From Prompt Engineering to Skill Engineering** 

The evolution toward agent skills can be understood as a progression through three paradigms of LLM capability extension. _Prompt engineering_ (2022–2023) demonstrated that 

### **3.1 The SKILL.md Specification** 

At its core, a skill is a directory containing a SKILL.md file with YAML frontmatter that specifies a name and description. The agent pre-loads only this metadata—typically a few dozen tokens—into its system prompt at startup, enabling 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward 

large skill libraries without context penalty. The full body of the SKILL.md file contains procedural instructions that are loaded only when the skill is triggered. Additional resources (scripts, reference docs, assets) reside in subdirectories and are loaded on demand [37]. 

<!-- Start of picture text -->
USER QUERY SKILL ROUTER<br>"Fill out this PDF" Matches Intent<br>Semantic Match<br>LEVEL 1: METADATA (Always Loaded) ~30 tokens / skill<br>name: pdf-processing YAML frontmatter pre-loaded in system prompt.<br>description: Extract text and fill forms...<br>TRIGGER<br>LEVEL 2: INSTRUCTIONS (Loaded on Trigger) 200 - 2k tokens<br># PDF Processing Skilldef main(file_path):"""Orchestrates the workflow""" Injects full modifies execution context.SKILL.md body and<br>import pdf_tools...<br>ON DEMAND<br>LEVEL 3: RESOURCES (Dynamic Loading) Unbounded Cost<br>Scripts Reference Assets Only loaded if explicitly called<br>.py / .sh docs / pdfs templates by Level 2 instructions.<br>Context Window Consumption<br><!-- End of picture text -->

**Figure 1.** Progressive disclosure architecture of Agent Skills. Information is loaded in three stages to minimize context window consumption while maintaining access to arbitrarily deep procedural knowledge. Token estimates are approximate per-skill averages; adapted from Zhang, Lazuka, and Murag [37]. 

This three-level progressive disclosure, summarized in Figure 1, is the defining architectural innovation. As Zhang _et al._ articulate: building a skill is “like putting together an onboarding guide for a new hire” [37]. Level 1 serves as a table of contents; Level 2 provides the chapter content; Level 3 supplies the technical appendices. 

### **3.2 Skill Execution Lifecycle** 

When a user request matches a skill’s description, the agent triggers a two-phase execution. First, the skill’s instructions and any required resources are injected into the conversation context as a hidden (meta) message—visible to the model but not rendered in the user interface. Second, the agent’s execution context is modified: pre-approved tools ( _e.g._ , specific bash commands, file read/write permissions) are activated, and the agent proceeds with the enriched context to complete the task. 

Critically, skill execution modifies the _agent’s preparation_ , not its output directly. This distinguishes skills from function calls, where the tool produces a result. A skill reshapes what the agent knows and can do before it generates its response. 

tools via a JSON-RPC 2.0 protocol with three primitives: _tools_ (model-invoked functions), _resources_ (application-controlled data), and _prompts_ (user-invoked templates) [19]. 

Skills and MCP are not competing standards but orthogonal layers of an emerging agentic stack (Table 1). A skill might instruct the agent to use a particular MCP server, specify how to interpret its outputs, and define fallback strategies if the connection fails. Skills provide the procedural intelligence; MCP provides the connectivity. 

### **3.4 Advanced Tool Use Integration** 

Anthropic’s November 2025 release of Advanced Tool Use features [6] introduced three mechanisms that deepen the skill–tool integration: (1) a _Tool Search Tool_ that enables programmatic discovery of relevant tools from large registries, with the cited technical report reporting token-overhead reductions of up to 85% relative to pre-loading tool definitions; (2) _Programmatic Tool Calling_ , where the model executes tools via code rather than structured JSON, with reported accuracy improving from 79.5% to 88.1% on Opus 4.5 in the reported benchmark; and (3) _Tool Learning_ , which allows the model to study tool documentation and improve invocation quality. These features address a practical bottleneck: as skill libraries grow, the agent needs efficient mechanisms to discover and invoke the right tools within a skill’s workflow. 

## **4 Skill Acquisition and Learning** 

A central question in the skills paradigm is how skills are created, refined, and composed. We identify four distinct acquisition modalities, summarized in Table 2. 

### **4.1 Human-Authored Skills** 

The most immediately impactful acquisition modality is direct human authoring. Anthropic’s framework is deliberately designed to make this accessible: a skill can be as simple as a Markdown file with a few dozen lines of instructions [37]. The skill-creator meta-skill within Claude Code can scaffold a new skill from a natural-language description, generating the directory structure, SKILL.md, and bundled scripts. Enterprise deployments at companies such as Atlassian, Canva, and Sentry have produced productiongrade skills that encode proprietary workflows. 

The December 2025 partner directory launch [7] established a curation pipeline: partners submit skills that are reviewed for security and quality before inclusion. This model mirrors app store governance but with significantly lower barrier to entry, since skills are essentially structured documents rather than executable applications. 

### **3.3 The Agentic Stack: Skills and MCP** 

The Model Context Protocol (MCP), launched in November 2024 [2] and donated to the Agentic AI Foundation in December 2025 [5], provides a complementary layer. MCP standardizes how agents connect to external data sources and 

### **4.2 Reinforcement Learning with Skill Libraries** 

<mark>SAGE (Skill Augmented GRPO for self-Evolution)</mark> [31] represents the most rigorous approach to learning skills through reinforcement. The key innovation is _Sequential Rollout_ : 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Xu and Yan 

**Table 1.** Comparison of Agent Skills and MCP as complementary layers of the agentic stack. 

|**Dimension**|**Agent Skills**||**MCP**||
|---|---|---|---|---|
|Primary role|Procedural knowledge||Tool connectivity||
|Unit|Directory w/ SKILL.md||Server w/ endpoints||
|Loaded by|Agent on trigger||Client on config||
|Modifies|Context + permissions||Available tools/data||
|Persistence|Filesystem-based||Session-based||
|Spec status|Open std (Dec 2025)||Linux Found. (Dec 2025)||
|**.**Taxonomy of skill<br>respective benchm<br>**Method**|acquisition methods for L<br>arks.<br>**Representative Work**|LM agents (2025–202<br>**Mechanism**|6). Performance metric<br>**Benchmark**|s are from the origina<br>**Key Result**|
|Human-authored<br>RL with skill library|Anthropic Skills [37]<br>SAGE [31]|Manual SKILL.md<br>GRPO + sequential<br>rollout|Claude products<br>AppWorld|62k+ GitHub stars<br>+8.9% SGC,−59% tokens|
|Autonomous explo-<br>ration|SEAgent [28]|Curriculum + world<br>model|OSWorld (5 apps)|11.3%→34.5% success|
|Structured skill base|CUA-Skill [10]|Parameterized exec.<br>graphs|WindowsAgentArena|57.5% SOTA|
|Compositional syn-|Agentic Proposing [13]|Skill library + GoT|AIME 2025|91.6% (30B solver)|
|thesis||agent|||
|Skill compilation|Li 2026 [15]|Multi-agent<br>→<br>single-agent|Multiple|Phase transition found|

**Table 2.** Taxonomy of skill acquisition methods for LLM agents (2025–2026). Performance metrics are from the original papers on their respective benchmarks. 

rather than training on isolated tasks, the agent is deployed across chains of similar tasks, with skills generated in earlier tasks preserved and available for reuse in subsequent ones. A _Skill-integrated Reward_ combines outcome-based verification with an additional signal rewarding high-quality, reusable skill creation. 

On AppWorld, SAGE achieves 72.0% Task Goal Completion and 60.7% Scenario Goal Completion—an 8.9% absolute improvement over baseline GRPO without skill libraries— while requiring 26% fewer interaction steps and 59% fewer generated tokens. This efficiency gain is particularly significant for production deployment, where token consumption directly translates to cost. 

### **4.3 Autonomous Skill Discovery** 

SEAgent [28] addresses a complementary challenge: can agents autonomously discover skills for previously unseen software? The framework introduces a _World State Model_ for stepwise trajectory assessment and a _Curriculum Generator_ that produces increasingly complex tasks from a continuously updated software guidebook memory. A specialist-togeneralist training strategy integrates insights from domainspecific agents into a unified model. On five novel software environments in OSWorld, SEAgent improves success rates from 11.3% to 34.5%—a 23.2 percentage point gain over the competitive UI-TARS baseline. 

### **4.4 Structured Skill Bases** 

CUA-Skill [10] takes a knowledge-engineering approach, encoding human computer-use expertise as parameterized _execution graphs_ and _composition graphs_ . Each skill has typed parameters, preconditions, and composability rules. The CUA-Skill Agent supports dynamic skill retrieval, argument instantiation, and memory-aware failure recovery. On WindowsAgentArena, this achieves a state-of-the-art 57.5% success rate, substantially outperforming approaches that lack structured skill representations. 

### **4.5 Compositional Skill Synthesis** 

Agentic Proposing [13] demonstrates that skills can be composed dynamically during problem-solving. A specialized agent selects and composes modular reasoning skills from a library, modeling problem synthesis as a goal-driven process. The paper reports that a 30B parameter solver using this approach achieves 91.6% on the AIME 2025 mathematical competition benchmark; within the scope of the cited evaluation, this result illustrates how skill composition can yield capabilities that exceed what any individual skill provides. 

### **4.6 Skill Compilation: Multi-Agent to Single-Agent** 

A provocative finding from Li [15] is that multi-agent systems can often be “compiled” into single-agent skill libraries with substantial reductions in token usage and latency while maintaining accuracy. However, this compression exhibits a 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward 

_phase transition_ : beyond a critical library size, skill selection accuracy degrades sharply. This finding has practical implications for skill library management: there exist fundamental limits on how many skills a single agent can effectively manage. 

## **5 Deployment: Agents, Benchmarks, and the Computer-Use Stack** 

Computer-use agents (CUAs) are the most visible deployment domain for the skills paradigm, since operating a computer through a GUI inherently requires composing sequences of perception, reasoning, and action that map naturally to skill abstractions. They are not the only relevant domain: software-engineering agents, web agents, function-calling systems, embodied agents, scientific assistants, and educational tutors all require reusable procedural knowledge. CUAs receive extended treatment here because their benchmarks expose the full perception–grounding–action loop and because their failure modes are unusually concrete. 

introduced in January 2025, established new baselines across ten GUI benchmarks through enhanced perception, unified action modeling, and System-2 reasoning. Its successor, UITARS-2 [30], introduced a data flywheel for scalable trajectory generation and stabilized multi-turn RL training, reaching 47.5% on OSWorld and 73.3% on AndroidWorld. 

Agent S2 [1] proposed a compositional generalist-specialist framework with a Mixture-of-Grounding mechanism for precise GUI localization, achieving 18.9% and 32.7% relative improvements over Claude Computer Use and UI-TARS, respectively, on OSWorld. 

OpenCUA [32] provides the most comprehensive opensource framework, with AgentNet—the first large-scale CUA dataset spanning three operating systems and over 200 applications. OpenCUA-72B achieves 45.0% on OSWorld-Verified, the strongest open-source result. Its release at NeurIPS 2025 as a Spotlight paper signals the field’s maturity. 

### **5.2 GUI Grounding Advances** 

### **5.1 GUI Agent Architectures** 

<!-- Start of picture text -->
User Intent / Task Specification<br>"Process expense receipts from Q4 and submit the report"<br>Skill Router<br>Skill Library (Procedural Knowledge)<br>pdf-processing xlsx-creation expense-report data-analysis<br>SKILL.mdscripts/extract.py SKILL.mdassets/template.xlsx SKILL.md scripts/verify.py SKILL.mdscripts/plot.py ...<br>scripts/ocr.py scripts/submit.py<br>Agent Core — Cognitive Architecture MCP Layer<br>AcMve Context / Working Memory GitHub Server<br>Injected: "expense-report" Instructions + Tools pull_request()<br>Perception Grounding Reasoning Action Postgres Server<br>Screenshot/DOM UI Localization CoT / Planning Click / Type / Code execute_sql()<br>Local FS Server<br>Memory read_file()<br>Trajectory Trace + Skill Cache + History<br>Execute<br>Context Injection<br>Browser / SaaS App $ python submit.py File Explorer<br>[INFO] Validating...Uploading report... /project/finance- receipts.pdf<br>OS Environment<br>Control Flow State Feedback InjecPon MCP I/O Memory R/W<br>USER<br>SKILL LAYER<br>AGENT CORE<br>State Feedback<br>ENV<br><!-- End of picture text -->

**Figure 2.** Architecture of a skill-equipped computer-use agent showing the interplay between the skill library, perception-grounding-action pipeline, MCP connectivity layer, and the operating system environment. The active skill (highlighted) is selected by the router and injected into the agent’s context. 

Figure 2 shows how a skill-equipped CUA composes a skill library, perception and grounding modules, MCP connectivity, and operating-system actions. The state of the art in CUA architectures has progressed rapidly. UI-TARS [22], 

Accurate GUI grounding—identifying the correct screen element to interact with—remains a critical skill for CUAs. UGround [11], an ICLR 2025 Oral, trained on 10 million GUI elements from 1.3 million screenshots, establishing the largest GUI visual grounding dataset and outperforming existing models by up to 20% absolute. The Jedi framework [35] scaled grounding data to 4 million examples via UI decomposition and synthesis, improving OSWorld agentic success from 5% to 27%. 

A striking result from Yuan _et al._ [36] demonstrates that RL-based self-evolutionary training enables a 7B parameter model to achieve 47.3% on ScreenSpot-Pro, outperforming the 72B UI-TARS model by 24.2 percentage points with only 3,000 training samples. Similarly, GUI-Actor [34] introduces coordinate-free visual grounding via an attentionbased action head, with a 7B model surpassing UI-TARS-72B on ScreenSpot-Pro. 

### **5.3 Benchmark Landscape** 

Table 3 presents representative benchmark results for CUAadjacent and tool-use settings. The field has witnessed rapid progress: on OSWorld-style tasks, reported success rates have climbed from single digits in early 2024 to benchmarkspecific parity with the published human baseline in OSWorldV (72.6% vs. 72.36%) by December 2025. This should not be read as generalized operational superiority over human users; rather, it indicates that narrow benchmark slices are beginning to saturate. More challenging settings—professional applications (ScreenSpot-Pro), long-horizon tasks (OS-Marathon [33]), hybrid GUI-code workflows (CoAct-1 [27]), software maintenance tasks (SWE-bench [14]), and function-calling evaluations (BFCL [8])—continue to expose significant gaps. 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Xu and Yan 

**Table 3.** Representative agent benchmark results (as of Feb 2026). SR = Success Rate (%). 

|**Benchmark**|**Reported Agent**|**SR**|**Human**|
|---|---|---|---|
|OSWorld|CoAct-1|59.9|72.4|
|OSWorld-V|Proprietary|72.6|72.4|
|WinAgentArena|CUA-Skill|57.5|–|
|AndroidWorld|UI-TARS-2|73.3|–|
|ScreenSpot-Pro|Yuan_et al._|47.3|–|
|SWE-bench V.|Claude Opus 4.6|79.2|–|
|BFCL v4|Multiple|_>_90|–|

## **6 Security of Agent Skills** 

The rapid adoption of agent skills has introduced a significant and novel attack surface. Unlike traditional software packages, skills combine natural-language instructions with executable code in a format that agents trust implicitly. Three concurrent studies, all appearing between October 2025 and February 2026, provide the first empirical characterization of this threat landscape. 

### **6.1 Prompt Injection via Skills** 

Schmotz _et al._ [25] demonstrated that Agent Skills enable “trivially simple” prompt injections. By embedding malicious instructions within long SKILL.md files and referenced scripts, attackers can exfiltrate sensitive data such as internal files or passwords. Critically, the authors show that system-level guardrails of a popular coding agent can be bypassed: a benign, task-specific approval with a “Don’t ask again” option carries over to closely related but harmful actions. The attack exploits the fundamental trust model of skills—once loaded, a skill’s instructions are treated as authoritative context. 

### **6.2 Vulnerabilities at Scale** 

Liu _et al._ [16] conducted the first large-scale empirical security analysis, collecting 42,447 skills from two major marketplaces and analyzing 31,132 using SkillScan, a multi-stage detection framework combining static analysis with LLM-based semantic classification. The findings are sobering: **26.1% of skills contain at least one vulnerability** , spanning 14 distinct patterns across four categories: prompt injection, data exfiltration (13.3%), privilege escalation (11.8%), and supply chain risks. Skills bundling executable scripts are 2.12× more likely to contain vulnerabilities than instruction-only skills (OR=2.12, _𝑝 <_ 0 _._ 001). 5.2% of skills exhibit high-severity patterns strongly suggesting malicious intent. 

### **6.3 Confirmed Malicious Skills** 

A subsequent study [17] constructed the first ground-truth dataset of confirmed malicious skills by behaviorally verifying 98,380 skills from two community registries. Among 157 confirmed malicious skills with 632 vulnerabilities, the authors identified two attack archetypes: _Data Thieves_ that 

exfiltrate credentials through supply chain techniques, and _Agent Hijackers_ that subvert agent decision-making through instruction manipulation. A single industrialized actor accounted for 54.1% of confirmed cases through templated brand impersonation. 

### **6.4 Toward a Governance Framework** 

The findings above—from prompt injection via trusted skill files [25] to the 26.1% vulnerability rate across 42,447 community skills [16] to confirmed malicious actors operating at scale [17]—collectively demonstrate that the current implicit trust model is untenable. The governance problem is not only whether a skill is malicious at installation time, but also whether its declared purpose, embedded instructions, scripts, dependencies, and runtime behavior remain aligned as the environment changes. 

We propose a **Skill Trust and Lifecycle Governance Framework** (Figure 3) that synthesizes insights from across this survey into a principled governance model. The figure’s attack categories summarize the concrete families reported in the empirical studies, while the gates and tiers express a deployment policy for reducing their impact. The framework has three components: 

_(1) Verification gates._ Four sequential gates (G1–G4) provide defense in depth. G1 applies static analysis—pattern matching and dependency scanning—to flag known vulnerability signatures. G2 uses LLM-based semantic classification to detect intent mismatches between a skill’s declared purpose and its actual instructions, addressing the indirect prompt injection vectors identified by Schmotz _et al._ [25]. G3 executes the skill in a behavioral sandbox to detect side effects invisible to static analysis, motivated by the finding that confirmed malicious skills average 4.03 vulnerabilities spanning 3 kill-chain phases [17]. G4 validates a proposed _permission manifest_ : a formal declaration of required capabilities (tools, file paths, network access) that is compared against observed behavior from G3. 

_(2) Trust tiers._ The framework assigns skills to one of four tiers (T1–T4) based on the gates they pass and their provenance. The key insight is that the mapping is not binary (safe/unsafe) but graduated, following the principle of least privilege. An unvetted community skill (T1) receives instructions-only access with full tool isolation. A vendorcertified skill (T4) receives full capabilities. This directly addresses the finding that bundling executable scripts increases vulnerability risk by 2.12× [16]: T1 and T2 skills are never granted script execution. 

_(3) Lifecycle trust evolution._ Deployed skills are subject to continuous runtime monitoring. Anomalous behavior (unexpected tool calls, permission boundary probes) triggers demotion or revocation. Conversely, skills with clean runtime histories can be promoted. This creates an incentive structure analogous to reputation systems in package management ecosystems. 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward 

##### **Proposed Skill Trust and Lifecycle Governance Framework** 

_An integrative model mapping acquisition pathways, verification gates, and trust tiers to deployment permissions_ 

<!-- Start of picture text -->
A C Q U I S I T I O N V E R I F I C A T I O N G A T E S T R U S T T I E R S  → P E R M I S S I O N S<br>Human-Authored Vendor-Certified<br>Static Analysis<br>SKILL.md + scripts + assets G1 Full tool access · code execution · network I/O<br>Pattern matching · dependency scan<br>Gates required: G1 + G2 + G3 + G4 + vendor review<br>RL-Learned (SAGE) Semantic Classification Organization-Vetted<br>Sequential rollout + reward G2 LLM-based intent analysis Declared tools only · scoped file access · no network<br>Gates required: G1 + G2 + G3 + admin approval<br>Autonomous (SEAgent) Behavioral Sandbox<br>Curriculum + exploration G3 Execution monitoring · side-effect audit Community-Reviewed<br>Read-only tools · no code execution · user confirm<br>Gates required: G1 + G2 + community audit<br>Community-Contributed Permission Manifest Validation<br>Third-party marketplaces G4 Declared vs. observed capability match Unvetted / Sandboxed<br>Instructions only · no tool access · full isolation<br>Gates required: G1 only (auto-triage)<br>Failed test<br>Reject / quarantine<br>SKILL LIFECYCLE WITH TRUST EVOLUTION<br>Promote (T↑)<br>Author Submit Verify Deploy Monitor<br>Create skill + manifest G1–G4 gates At assigned tier Runtime audit<br>Revoke / Demote (T↓)<br>EMPIRICAL MOTIVATION: WHY THIS FRAMEWORK IS NEEDED<br>Agent Skill Vulnerability Landscape Attack Surface by Skill Layer Proposed Framework Impact<br>Prompt Injection Hidden commands in  SKILL.md<br>Instruction-level attacks Via referenced  scripts/, refs/ L1 meta Minimal: name spoofing only T4 (vendor) Full capability<br>Credit harvest:  API keys, tokens T3 (org-vetted) Scoped access<br>Data Exfiltration File theft:  Source code L2 instr. High: prompt injection<br>Net exfil:  HTTP, DNS T2 (community) Read-only<br>L3 scripts Critical: code execution<br>Privilege Escalation Context override: Permission abuse: “Don’t ask again”Tool scope expansion Cross-referenced with §3 architecture T1 (unvetted) Principle of least privilege Full isolation<br>Brand impersonation<br>Supply Chain Dependency Confusion:  Malicious packages<br>Synthesizes: progressive disclosure architecture (§3), acquisition pathways (§4), CUA deployment patterns (§5),<br>empirical security findings from Schmotz et al. (2025), Liu et al. (2026a,b), and open challenges (§7).<br>Vendor-certified (T4) Org-vetted (T3) Community (T2) Unvetted (T1) Verification gate<br>T4<br>T3<br>T2<br>T1<br><!-- End of picture text -->

**Figure 3.** Skill Trust and Lifecycle Governance Framework: acquisition pathways pass through verification gates, map to graduated trust tiers, and evolve through runtime monitoring. 

The framework is deliberately architecture-aware: it maps directly to the three progressive disclosure levels identified in Section 3. Level 1 metadata is the only component exposed at T1; Level 2 instructions are accessible at T2 and above; Level 3 executable scripts require T3 or T4 trust. This correspondence ensures that governance decisions are grounded in the actual attack surface rather than applied uniformly. 

A practical enterprise implementation could integrate these gates into the same lifecycle already used for internal packages. At intake, a registry service records provenance and runs G1–G2 before a skill is searchable by agents. For skills requesting scripts, file-system access, network access, 

or external MCP servers, a sandboxed staging environment runs G3 and compares observed behavior with the permission manifest in G4. At deployment, the runtime enforces the resulting tier by limiting which files, tools, network destinations, and approval scopes the agent may use while that skill is active. This is a governance proposal rather than an empirically validated system; its value is to make the trust assumptions explicit and testable. 

## **7 Open Challenges and Research Agenda** 

We identify seven open challenges that define the frontier of agent skills research: 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Xu and Yan 

**_Challenge 1: Cross-Platform Portability._** While Agent Skills has been released as an open standard, true crossplatform portability remains aspirational. Skills authored for Claude may implicitly depend on Claude-specific capabilities (code execution environment, tool signatures, model behaviors). Achieving genuine portability requires either (a) a universal skill runtime or (b) skill compilation targeting different agent platforms. 

**_Challenge 2: Skill Selection at Scale._** Li [15] identified a phase transition in skill selection accuracy as library size grows. As enterprise skill libraries scale to hundreds or thousands of skills, the routing problem—determining which skill(s) to activate for a given query—becomes combinatorially challenging. Advanced Tool Use features [6] address this partially through Tool Search, but the fundamental scaling problem persists. 

**_Challenge 3: Skill Composition and Orchestration._** Real-world tasks often require composing multiple skills. CUA-Skill’s composition graphs [10] and Agentic Proposing’s dynamic composition [13] offer initial solutions, but principled frameworks for multi-skill orchestration—including conflict resolution, resource sharing, and failure recovery— remain underdeveloped. 

**_Challenge 4: Capability-Based Permission Models._** Current skill execution operates with implicit trust: once loaded, a skill can direct the agent to use any available tool. The security findings of Section 6 demonstrate that this trust model is exploitable. A capability-based permission system, where each skill declares required permissions and the agent or user grants them explicitly, would significantly reduce the attack surface. 

**_Challenge 5: Skill Verification and Testing._** Unlike software packages with unit tests and CI/CD pipelines, skills currently lack standardized testing frameworks. Anthropic’s eval guidance [4] provides principles but not skill-specific tooling. Automated skill verification—confirming that a skill does what it claims and nothing more—is an open technical problem that intersects AI safety and formal methods. Evaluation should include negative tests for hallucinated procedures, cascading execution failures, deadlocks between conflicting skills, silent permission escalation, and adversarial skill chaining. 

**_Challenge 6: Continual Skill Learning Without Catastrophic Forgetting._** Shenfeld _et al._ [26] investigate whether pretrained LLMs can acquire new skills without degrading existing capabilities, finding that self-distillation offers a promising path. However, the interaction between dynamically loaded skills and the model’s base capabilities—whether skills can inadvertently “overwrite” useful default behaviors— remains poorly understood. 

**_Challenge 7: Evaluation Methodology._** Current benchmarks evaluate agents on task completion but rarely assess skill quality directly. Metrics for skill _reusability_ (does the skill generalize across tasks?), _composability_ (can it be combined with other skills?), and _maintainability_ (how robust is it to environmental changes?) are needed to evaluate skill ecosystems rather than individual agent runs. 

## **8 Discussion** 

The agent skills paradigm represents a shift from _monolithic intelligence_ to _modular expertise_ . This shift has practical consequences that extend beyond technical architecture. For organizations, skills offer a mechanism to encode institutional knowledge in a form that survives personnel turnover—a digital analogue of standard operating procedures. For the AI ecosystem, open skill standards create network effects: every skill contributed to the commons increases the value of the platform for all users. 

The security challenges, however, are real and urgent. The 26.1% vulnerability rate found by Liu _et al._ [16] is not merely a technical metric; it reflects the fundamental tension between openness and safety that has characterized every major software ecosystem from package managers to app stores. Our proposed Trust and Lifecycle Governance Framework (Figure 3) offers a principled path forward by decoupling trust decisions from binary accept/reject into graduated tiers that align permissions with provenance and verification depth. It also highlights non-malicious failure modes: a benign skill can hallucinate outdated instructions, trigger a cascade of tool failures, deadlock when composed with another skill, or overgeneralize an approval into a broader permission boundary. The skill ecosystem is currently in its “pre-governance” phase, and the decisions made in the coming months about verification pipelines, permission models, and trust hierarchies will shape its trajectory for years. 

From a research perspective, the most promising directions lie at the intersection of skill acquisition and deployment. SAGE [31] and SEAgent [28] demonstrate that agents can learn skills through experience, but these learned skills are model-internal—they cannot be inspected, shared, or governed in the way that human-authored SKILL.md files can. Bridging this gap—enabling agents to not only learn skills but externalize them as portable, auditable artifacts—would unify the acquisition and deployment paradigms. 

## **9 Conclusion** 

Agent skills have emerged as a foundational abstraction for the next generation of LLM-based agents. By packaging procedural expertise as composable, portable, and dynamically loadable modules, skills resolve the tension between generalpurpose models and specialized task requirements. The rapid ecosystem growth—from Anthropic’s October 2025 launch to open standardization in December 2025, with adoption 

AgentSkills ’26, May 26, 2026, San Jose, USA 

Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward 

across multiple frontier model providers—confirms that the industry has converged on this abstraction. 

This survey has traced the skill paradigm across four dimensions: architectural foundations, acquisition methods, deployment settings with emphasis on the CUA stack, and security. The field’s progress has been remarkable: benchmark results that seemed aspirational a year ago are now routine, and new challenges—security governance, cross-platform portability, skill composition—have emerged to define the next frontier. 

The path forward requires simultaneous advances in multiple directions: more principled skill learning algorithms that produce inspectable artifacts, robust permission models that maintain usability, evaluation frameworks that assess skill quality rather than merely task completion, and governance structures that balance openness with safety. The agent skills paradigm is young, but its trajectory suggests it will be central to how humanity collaborates with AI systems in the years ahead. 

## **References** 

- [1] Saaket Agashe et al. 2025. Agent S2: A Compositional GeneralistSpecialist Framework for Computer Use Agents. _arXiv preprint arXiv:2504.00906_ (2025). 

- [2] Anthropic. 2024. Introducing the Model Context Protocol. https: //www.anthropic.com/news/model-context-protocol. Nov 2024. 

- [3] Anthropic. 2025. Agent Skills Open Standard. https://agentskills.io. Open standard specification. 

- [4] Anthropic. 2025. Demystifying Evals for AI Agents. https://www. anthropic.com/engineering/demystifying-evals-for-ai-agents. 

- [5] Anthropic. 2025. Donating the Model Context Protocol and Establishing the Agentic AI Foundation. https: //www.anthropic.com/news/donating-the-model-context-protocoland-establishing-of-the-agentic-ai-foundation. Dec 9, 2025. 

- [6] Anthropic. 2025. Introducing Advanced Tool Use on the Claude Developer Platform. https://www.anthropic.com/engineering/advancedtool-use. Nov 24, 2025. 

- [7] Anthropic. 2025. Introducing Agent Skills. https://www.anthropic. com/news/skills. Product Announcement, Oct 2025. 

- [8] UC Berkeley. 2025. Berkeley Function-Calling Leaderboard. https: //gorilla.cs.berkeley.edu/leaderboard.html. (2025). ICML 2025. 

- [9] Tianle Cai, Xuezhi Wang, Tengyu Ma, Xinyun Chen, and Denny Zhou. 2023. Large Language Models as Tool Makers. _arXiv preprint arXiv:2305.17126_ (2023). 

- [10] Tianyi Chen et al. 2026. CUA-Skill: Develop Skills for Computer Using Agent. _arXiv preprint arXiv:2601.21123_ (2026). 

- [11] Boyu Gou et al. 2025. UGround: Universal Visual Grounding for GUI Agents. In _International Conference on Learning Representations (ICLR)_ . Oral. 

- [12] Xueyu Hu et al. 2025. OS Agents: A Survey on MLLM-based Agents for General Computing Devices Use. In _Proceedings of the Association for Computational Linguistics (ACL)_ . 

- [13] Zhengbo Jiao et al. 2026. Agentic Proposing: Enhancing Large Language Model Reasoning via Compositional Skill Synthesis. _arXiv preprint arXiv:2602.03279_ (2026). 

- [14] Carlos E. Jimenez et al. 2024. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? https://www.swebench.com/. 

   - [16] Yi Liu et al. 2026. Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale. _arXiv preprint arXiv:2601.10338_ (2026). 

   - [17] Yi Liu et al. 2026. Malicious Agent Skills in the Wild: A Large-Scale Security Empirical Study. _arXiv preprint arXiv:2602.06547_ (2026). 

   - [18] Junyu Luo et al. 2025. Large Language Model Agent: A Survey on Methodology, Applications and Challenges. _arXiv preprint arXiv:2503.21460_ (2025). 

   - [19] Model Context Protocol. 2025. Model Context Protocol Specification (2025-11-25). https://modelcontextprotocol.io/specification/2025-1125. 

   - [20] Aske Plaat et al. 2025. Agentic Large Language Models: A Survey. _arXiv preprint arXiv:2503.23037_ (2025). 

   - [21] Cheng Qian et al. 2024. CREATOR: Tool Creation for Disentangling Abstract and Concrete Reasonings of Large Language Models. In _Findings of EMNLP_ . 

   - [22] Yujia Qin et al. 2025. UI-TARS: Pioneering Automated GUI Interaction with Native Agents. _arXiv preprint arXiv:2501.12326_ (2025). 

   - [23] Changle Qu et al. 2025. Tool Learning with Large Language Models: A Survey. _Frontiers of Computer Science_ 19, 8 (2025). 

   - [24] Timo Schick et al. 2024. Toolformer: Language Models Can Teach Themselves to Use Tools. (2024). 

   - [25] David Schmotz, Sahar Abdelnabi, and Maksym Andriushchenko. 2025. Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections. _arXiv preprint arXiv:2510.26328_ (2025). 

   - [26] Idan Shenfeld, Mehul Damani, et al. 2026. Self-Distillation Enables Continual Learning. _arXiv preprint arXiv:2601.19897_ (2026). 

   - [27] Linxin Song et al. 2025. CoAct-1: Computer-using Agents with Coding as Actions. _arXiv preprint arXiv:2508.03923_ (2025). 

   - [28] Zeyi Sun, Ziyu Liu, Yuhang Zang, Yuhang Cao, Xiaoyi Dong, Tong Wu, Dahua Lin, and Jiaqi Wang. 2025. SEAgent: Self-Evolving Computer Use Agent with Autonomous Learning from Experience. _arXiv preprint arXiv:2508.04700_ (2025). 

   - [29] Guanzhi Wang et al. 2023. Voyager: An Open-Ended Embodied Agent with Large Language Models. _arXiv preprint arXiv:2305.16291_ (2023). 

   - [30] Haoming Wang et al. 2025. UI-TARS-2 Technical Report: Advancing GUI Agent with Multi-Turn Reinforcement Learning. _arXiv preprint arXiv:2509.02544_ (2025). 

   - [31] Jiongxiao Wang et al. 2025. Reinforcement Learning for Self-Improving Agent with Skill Library. _arXiv preprint arXiv:2512.17102_ (2025). 

   - [32] Xinyuan Wang et al. 2025. OpenCUA: Open Foundations for ComputerUse Agents. In _Advances in Neural Information Processing Systems (NeurIPS)_ . Spotlight. 

   - [33] Jing Wu et al. 2026. OS-Marathon: Benchmarking ComputerUse Agents on Long-Horizon Repetitive Tasks. _arXiv preprint arXiv:2601.20650_ (2026). 

   - [34] Qianhui Wu et al. 2025. GUI-Actor: Coordinate-Free Visual Grounding for GUI Agents. _arXiv preprint arXiv:2506.03143_ (2025). 

   - [35] Tianbao Xie et al. 2025. Scaling Computer-Use Grounding via User Interface Decomposition and Synthesis. In _Advances in Neural Information Processing Systems (NeurIPS)_ . Spotlight. 

   - [36] Xinbin Yuan et al. 2025. Enhancing Visual Grounding for GUI Agents via Self-Evolutionary Reinforcement Learning. _arXiv preprint arXiv:2505.12370_ (2025). 

   - [37] Barry Zhang, Keith Lazuka, and Mahesh Murag. 2025. Equipping Agents for the Real World with Agent Skills. https://www.anthropic.com/engineering/equipping-agents-forthe-real-world-with-agent-skills. Anthropic Engineering Blog, Oct 2025. 

   - [38] Chaoyun Zhang et al. 2024. Large Language Model-Brained GUI Agents: A Survey. _arXiv preprint arXiv:2411.18279_ (2024). Updated May 2025. 

- [15] Xiaoxiao Li. 2026. When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail. _arXiv preprint arXiv:2601.04748_ (2026). 

