1 

# Large Language Model Agent: A Survey on Methodology, Applications and Challenges 

Junyu Luo, Weizhi Zhang, Ye Yuan, Yusheng Zhao, Junwei Yang, Yiyang Gu, Bohan Wu, Binqi Chen, Ziyue Qiao, Qingqing Long, Rongcheng Tu, Xiao Luo, Wei Ju, Zhiping Xiao, Yifan Wang, Meng Xiao, Chenwu Liu, Jingyang Yuan, Shichang Zhang, Yiqiao Jin, Fan Zhang, Xian Wu, Hanqing Zhao, Dacheng Tao, _Fellow, IEEE_ , Philip S. Yu, _Fellow, IEEE_ and Ming Zhang 

**Abstract** —The era of intelligent agents is upon us, driven by revolutionary advancements in large language models. Large Language Model (LLM) agents, <mark>with goal-driven behaviors and dynamic adaptation capabilities,</mark> potentially represent a critical pathway toward artificial general intelligence. This survey systematically deconstructs LLM agent systems through a methodology-centered taxonomy, linking architectural foundations, collaboration mechanisms, and evolutionary pathways. We unify fragmented research threads by revealing fundamental connections between agent design principles and their emergent behaviors in complex environments. Our work provides a unified architectural perspective, examining how agents are constructed, how they collaborate, and how they evolve over time, while also addressing evaluation methodologies, tool applications, practical challenges, and diverse application domains. By surveying the latest developments in this rapidly evolving field, we offer researchers a structured taxonomy for understanding LLM agents and identify promising directions for future research. The collection is available at https://github.com/luo-junyu/Awesome-Agent-Papers. 

**Index Terms** —Large language model, LLM agent, AI agent, intelligent agent, multi-agent system, LLM, literature survey 

✦ 

**1 INTRODUCTION** A rtificialemergence of Intelligence <mark>LLM agents—intelligent entities powered</mark> is entering a pivotal era with the <mark>by large language models (LLMs) capable of perceiving environments, reasoning about goals, and executing actions [1].</mark> Unlike traditional AI systems that merely respond to user inputs, modern LLM agents actively engage with their environments through continuous learning, reasoning, and adaptation. This shift represents a technological advancement and a fundamental reimagining of humanmachine relationships. Commercial LLM agent systems ( _e.g_ ., DeepResearch, DeepSearch, and Manus) exemplify this paradigm shift—autonomously executing complex tasks that 

- _Junyu Luo, Ye Yuan, Yusheng Zhao, Junwei Yang, Yiyang Gu, Bohan Wu, Binqi Chen, Wei Ju, Chenwu Liu, Jingyang Yuan, and Ming Zhang are with the School of Computer Science and PKU-Anker LLM Lab, Peking University, Beijing, China. (e-mail: luojunyu@stu.pku.edu.cn, mzhang_ _<u>cs@pku.edu.cn)</u>_ 

- _Weizhi Zhang and P.S. Yu are with the Department of Computer Science, University of Illinois at Chicago, Chicago, USA._ 

- _Ziyue Qiao is with the School of Computing and Information Technology, Great Bay University, Guangdong, China._ 

- _Qingqing Long and Meng Xiao are with the Computer Network Information Center, Chinese Academy of Sciences, Beijing, China._ 

- _Rongcheng Tu, Hanqing Zhao, and Dacheng Tao are with Nanyang Technological University, Singapore._ 

- _Xiao Luo is with the Department of Computer Science, University of California, Los Angeles, USA._ 

- _Zhiping Xiao is with Paul G. Allen School of Computer Science and Engineering, University of Washington, Seattle, USA._ 

- _Yifan Wang is with the School of Information Technology_ & _Management, University of International Business and Economics, Beijing, China._ 

- _• Shichang Zhang is with Harvard University, Cambridge, USA._ 

- _Yiqiao Jin is with Georgia Institute of Technology, Atlanta, USA._ 

- _Fan Zhang and Xian Wu are with Jarvis Research Center, Tencent YouTu Lab, Shenzhen, China._ 

once required human expertise, from in-depth research to computer operation, while adapting to specific user needs. 

Compared to traditional agent systems [2], LLM-based agents have achieved generational across multiple dimensions, including knowledge sources [3], generalization capabilities [4], and interaction modalities [5]. Today’s agents represent a qualitative leap driven by the convergence of three key developments: ❶ unprecedented <mark>reasoning capabilities of LLMs [6]</mark> , ❷ advancements in <mark>tool manipulation and environmental interaction [7],</mark> and ❸ sophisticated <mark>memory architectures that support longitudinal experience accumulation [8], [9]</mark> . This convergence has transformed theoretical constructs into practical systems, increasingly blurring the boundary between assistants and collaborators. This shift fundamentally arises from LLMs’ role as _general-purpose task processors_ , unifying perception, decision-making, and action within semantic space through generative architectures, thereby forming human-like cognitive loops [10]. 

Our study presents a novel examination of agent systems through a unified taxonomy that connects agent construction, collaboration mechanisms, and evolutionary pathways. <mark>We offer a comprehensive perspective tracing on how agents are def</mark> i <mark>ned, how they function individually or collectively, and how they evolve over time.</mark> Beyond clarifying the current landscape, our work not only clarifies the current landscape but identifies emerging patterns that signal future developments. The rapid advancement of agent technologies necessitates timely surveys to provide researchers with an up-to-date taxonomy for understanding this dynamic field. 

Figure 1 presents our organizational framework for understanding the LLM agent ecosystem. At its core, our methodology-centered approach examines the technical foundations of agent systems through three interconnected dimensions: construction (how agents are defined and built), 

2 

<!-- Start of picture text -->
Agent Methodology Evaluation and Tools<br>Construction Collaboration Evolution Benchmark and Datasets Tools<br>Profile<br>Definition Centralized Control Self-Learning AssessmentGeneral  LLM Use Tools<br>Memory<br>Mechanism Decentralized  Multi-agent  Domain-specific  LLM Create<br>Planning  Collaboration Co-Evolution Evaluation Tools<br>Capability<br>Hybrid  External  Collaboration  Tools Develop<br>Action  Architecture Resource Evaluation LLM<br>Execution<br>Real-World Issues Applications<br>Security Privacy Social Impact<br>Materials<br>Chemistry Science Astronomy<br>Agent-centric  Memorization<br>Benefits<br>Security Vulnerability<br>Dataset<br>Biology Construction Medical<br>Data-centric  Intellectual  Ethical<br>Social  Productivity<br>Security Property Exploitation Concerns Gaming Science Tools<br><!-- End of picture text -->

Fig. 1: An overview of the LLM agent ecosystem organized into four interconnected dimensions: ❶ Agent Methodology, covering the foundational aspects of construction, collaboration, and evolution; ❷ Evaluation and Tools, presenting benchmarks, assessment frameworks, and development tools; ❸ Real-World Issues, addressing critical concerns around security, privacy, and social impact; and ❹ Applications, highlighting diverse domains where LLM agents are being deployed. We provide a structured framework for understanding the complete lifecycle of modern LLM-based agent systems. 

collaboration (how they interact and work together), and evolution (how they learn and improve over time). This tripartite foundation is complemented by practical considerations, including evaluation methodologies, development tools, real-world challenges related to security and ethics, and diverse application domains. This framework shapes the structure of our survey, enabling a systematic exploration of each dimension while highlighting their interconnections. 

**_Distinction from Previous Surveys._** Despite several surveys exploring various aspects of AI agents in recent years, our study makes a distinctive contribution through its methodological focus and comprehensive analysis of LLM agent architectures. Previous surveys have primarily focused on specific applications ( _e.g_ ., gaming [11], [12]), deployment environments [13], [14], multi-modality [15] or security [16], while others have provided broad overviews without a detailed methodological taxonomy [1], [17]. Recent works also have examined LLM-based agents compared to traditional AI agents [9], multi-agent interaction [18], workflows [19], and cooperative decision-making mechanisms [20]. In contrast to these works, our survey stands out through: 

- 1) **Methodology-centered taxonomy:** We propose a systematic taxonomy that deconstructs LLM agent systems into their fundamental methodological components, including role definition, memory mechanisms, planning capabilities, and action execution [21]. 

- 2) **Build-Collaborate-Evolve framework:** We analyze three interconnected dimensions of LLM agents - construction, collaboration, and evolution - offering a more holistic understanding than previous approaches [22], [23]. This integrated architectural perspective highlights the continuity between individual LLM agent design and 

collaborative systems, whereas prior studies have often examined these aspects separately [22], [24]. 

- 3) **Frontier applications and real-world focus:** Beyond addressing theoretical concepts, our work examines cutting-edge tools, communication protocols, and diverse applications on LLM agents. We provide comprehensive analysis of pressing real-world challenges including security, privacy, and ethics. This forwardlooking perspective is particularly valuable as agent technologies transition from research to widespread implementation. 

Our survey provides researchers and practitioners with a more structured taxonomy for understanding, comparing, and advancing research of LLM agents from different perspectives. As LLM agent systems increasingly integrate into various critical domains, understanding their architectural foundations becomes essential not only for researchers but also for policy scholars, industry practitioners, and society at large. This survey aims to provide this foundation while charting a path forward for this rapidly evolving field. 

## **2 AGENT METHODOLOGY** 

This section presents a comprehensive framework for understanding LLM-based agent systems through three interconnected dimensions: construction, collaboration, and evolution. As illustrated in Figure 2, we first examine agent construction (Section 2.1), which establishes the foundational components including profile definition, memory mechanisms, planning capabilities, and action execution. We then explore collaboration paradigms (Section 2.2) that enable multiple agents to work together through centralized 

3 

<!-- Start of picture text -->
Human-Curated<br>Camel [25], AutoGen [26], MetaGPT [27], ChatDev [28], AFlow [29]<br>Static Profiles<br>Profile Definition<br>§2.1.1<br>Betch-Generated<br>Generative Agents [30], RecAgent [31], DSPy [32]<br>Dynamic Profiles<br>Short-Term<br>ReAct [33], ChatDev [28], Graph of Thoughts [34], AFlow [29]<br>Memory<br>Memory Long-Term Voyager [35], GITM [36], ExpeL [37], Reflexion [38], TPTU [39],<br>Mechanism Memory OpenAgents [40], Lego-Prover [41], MemGPT [42]<br>§2.1.2<br>Knowledge<br>Retrieval RAG [43], GraphRAG [44], Chain of Agnets [45], IRCoT [46],<br>Llatrieval [47], KG-RAR [48], DeepRAG [49]<br>as Memory<br>Plan-and-solve Prompting [50], Distributed Problem Solving and<br>Task Decompo- Planning [51], ReAct [33], Chain-of-discussion [52], Tree-planner<br>sition Strategies [53], ReAcTree [54], ToT [55], ReST-MCTS* [56], LLM-MARS [57],<br>Planning LLM as BT-planner [58], ConceptAgent [59]<br>Capability<br>§2.1.3<br>Feedback- BrainBody-LLM [60], TrainerAgent [61], RASC [62], REVECA [63],<br>Driven Iteration AdaPlanner [64], AIFP [65]<br>Tool Utilization TRICE [66], GPT4Tools [67], EASYTOOL [68], AvaTaR [69],<br>Action Execution<br>§2.1.4<br>Physical<br>DriVLMe [70], ReAd [71], Collaborative Voyager [72]<br>Interaction<br>Centralized<br>Coscientist [73], LLM-Blender [74], MetaGPT [27], AutoAct [75],<br>Control<br>Meta-Prompting [76], Wjudge [77]<br>§2.2.1<br>Agent Decentralized<br>Collaboration Collaboration GAgents [30], CAMEL [25], MedAgents [78], ReConcile [79], MAD<br>[80], MADR [81], MDebate [82], AutoGen [26]<br>§2.2 §2.2.2<br>Hybrid<br>Architecture KnowAgent [83], WKM [84], Textgrad [85]<br>§2.2.3<br>Autonomous<br>SE [86], Evolutionary Optimization [87], DiverseEvol [88], SELF-<br>Optimization and<br>REFINE [89], STaR [90], V-STaR [91], Self-Verification [92], Self-<br>Self-Learning<br>Rewarding [93], RLCD [94], RLC [95]<br>§2.3.1<br>Agent §Evolution2.3 Co-EvolutionMulti-Agent ProAgentMulti-Agent[96Debate], CORY[82[97], ],MADCAMEL[99] [25], Red-Team LLMs [98],<br>§2.3.2<br>Evolution via<br>External Resources KnowAgent [83], WKM [84], CRITIC [100], STE [101], SelfEvolve<br>[102]<br>§2.3.3<br>Large Language Model Agent<br><!-- End of picture text -->

Fig. 2: A taxonomy of large language model agent methodologies. 

control, decentralized cooperation, or hybrid architectures. Finally, we investigate evolution mechanisms (Section 2.3) that allow agents to improve over time through autonomous optimization, multi-agent co-evolution, and external resource integration. This three-dimensional framework provides a systematic approach to analyzing the full lifecycle of LLM agent systems. 

### **2.1 Agent Construction** 

Agent construction serves as the foundational phase in developing LLM-based autonomous systems, encompassing <mark>the systematic design of core components that enable goaldirected behaviors.</mark> This process prioritizes four interdependent pillars: profile definition (2.1.1), memory mechanism (2.1.2), planning capability (2.1.3), and action execution (2.1.4). These components collectively form a recursive optimization loop, where memory informs planning, execution outcomes update memory, and contextual feedback refines agent 

profiles. The construction paradigm emphasizes modular interoperability while preserving system-wide coherence, enabling subsequent collaboration and evolutionary adaptation mechanisms, which will be discussed in later sections. 

### _2.1.1 Profile Definition_ 

<mark>Prof</mark> i <mark>le def</mark> i <mark>nition establishes an agent’s operational identity by conf</mark> i <mark>guring its intrinsic attributes and behavioral patterns [25], [26].</mark> Current methodologies encompass two approaches: _human-curated static profiles_ ensure domain- <mark>specif</mark> i <mark>c consistency through manual specif</mark> i <mark>cation,</mark> while _batch-generated dynamic profiles_ adaptively modulate opera- <mark>tional parameters to stochastically yield a batch of agent initializations.</mark> These mechanisms collectively govern an agent’s decision boundaries and interaction protocols while maintaining alignment with predefined objectives. 

**_Human-Curated Static Profiles._** This approach establishes fixed agent profiles through manual specification by domain 

4 

experts, embedding explicit rules and domain-specific knowledge. It ensures strict adherence to predefined behavioral guidelines and task requirements enabling standardized communication protocols among agents. This is particularly effective in scenarios demanding high interpretability and regulatory compliance. Such frameworks typically employ coordinated interactions between predefined agent components to achieve complex functionalities through structured communication patterns. Representative implementations demonstrate two key paradigms: systems like Camel [25], AutoGen [26], and OpenAgents [40] orchestrate humanagent collaboration through predefined conversational roles (e.g., user proxy and assistant), enabling task execution through structured dialogues. Meanwhile, frameworks such as MetaGPT [27], ChatDev [28], and AFlow [29] showcase role-based coordination patterns. ChatDev specializes in code development by coordinating static technical roles (e.g., product managers and programmers) with deterministic interaction protocols, while MetaGPT and AFlow extend this paradigm to general task solving through structured role orchestration. 

**_Batch-Generated Dynamic Profiles._** This paradigm employs parameterized initialization to systematically generate diverse agent profiles that emulate human societal behaviors. By injecting controlled variations into personality traits, knowledge backgrounds, or value systems during agent creation (e.g., through template-based prompting or latent space sampling), the framework produces heterogeneous populations capable of exhibiting complex social dynamics. Such parameter-driven diversity is essential for simulating realistic human-agent interactions in applications ranging from social behavior studies to emergent group intelligence simulations. This is demonstrated in systems for human behavior simulation [30] and simulated user data collection [31] where different profile configurations directly shape collective interaction patterns. Moreover, DSPy [32] can further optimize the parameters of the agent profile initialization. 

### _2.1.2 Memory Mechanism_ 

Memory mechanisms equip agents with the ability to store, organize, and retrieve information across temporal dimensions. Short-term memory maintains transient contextual data for immediate task execution, while long-term memory preserves structured experiential knowledge for persistent reference. Integrating knowledge retrieval mechanisms further optimizes information accessibility with RetrievalAugmented Generation (RAG) techniques [43]. 

**_Short-Term Memory._** Short-term memory retains agentinternal dialog histories and environmental feedback to support context-sensitive task execution. This mechanism is widely implemented in frameworks such as ReAct [33] for thinking with reflection, ChatDev [28] for software development, Graph of Thoughts [34] for solving elaborate problems, and AFlow [29] for workflow automation, demonstrating its versatility across domains. While this mechanism enables detailed reasoning through interactive exchanges, its transient nature limits knowledge retention beyond immediate contexts—intermediate reasoning traces often dissipate after task completion and cannot be directly 

transferred to new scenarios. Furthermore, due to LLMs’ context window limitations, practical implementations require active information compression (e.g., summarization or selective retention) and impose many constraints on multiturn interaction depth to prevent performance degradation. 

**_Long-Term Memory._** Long-term memory systematically archives agents’ intermediate reasoning trajectories and synthesizes them into reusable tools for future invocation. This process transforms ephemeral cognitive efforts into persistent operational assets through three dominant paradigms: ❶ skill libraries that codify procedural knowledge (e.g., Voyager’s automated skill discovery in Minecraft [35] and GITM’s text-based knowledge base [36]), ❷ experience repositories that store success/failure patterns (e.g., ExpeL’s distilled experience pool [37] and Reflexion’s trialoptimized memory [38]), and ❸ tool synthesis frameworks that evolve capabilities through combinatorial adaptation (e.g., TPTU’s adaptive tool composition [39] and OpenAgents’ self-expanding toolkit [40]). Cross-domain implementations, such as Lego-Prover’s theorem bank [41] and MemGPT’s tiered memory architecture [42], further demonstrate how structured long-term storage enhances reasoning efficiency through strategic knowledge reuse. 

**_Knowledge Retrieval as Memory._** This paradigm diverges from agent-internal memory generation by integrating external knowledge repositories into generation processes, effectively expanding agents’ accessible information boundaries. Current implementations exhibit three dominant approaches: ❶ Static knowledge grounding through text corpora (RAG [43]) or structured knowledge graphs (GraphRAG [44]), ❷ Interactive retrieval that integrates agent dialogues with external queries, as demonstrated in Chain of Agents [45] where short-term inter-agent communications trigger contextualized knowledge fetching, and ❸ Reasoning-integrated retrieval, exemplified by IRCoT [46] and Llatrieval [47], which interleave step-by-step reasoning with dynamic knowledge acquisition. Advanced variants like KG-RAR [48] further construct task-specific subgraphs during reasoning, while DeepRAG [49] introduces fine-tuned retrieval decision modules to balance parametric knowledge and external evidence. These hybrid architectures enable agents to transcend training data limitations while maintaining contextual relevance, establishing knowledge retrieval as critical infrastructure for scalable memory systems. 

### _2.1.3 Planning Capability_ 

Planning capabilities are a critical aspect of LLM agents’ abilities, enabling them to navigate through complex tasks and problem-solving scenarios with high accuracy [103]. Effective planning is essential for deploying LLM agents in real-world applications, where they must handle a diverse range of complex tasks and scenarios. The planning capability of an LLM agent can be viewed from two perspectives: task decomposition and feedback-driven iteration. 

**_Task Decomposition Strategies._** Task decomposition represents a basic approach to enhancing LLM planning capabilities by breaking down complex problems into more manageable subtasks. Although solving an entire problem may be challenging for LLM agents, they can more easily handle subtasks and then integrate the results to address 

5 

the full problem. Task decomposition strategies fall into two main categories: single-path chaining and multi-path tree expansion. 

Single-path chaining is a simple method with the simplist version as zero-shot chain-of-thought [104], [105]. It first asks the agent to devise a plan, which consists of a sequence of subtasks that are built upon one another. Subsequently, the agent is asked to solve the subtasks in the order they are presented [50], [105]. This plan-and-solve paradigm [51] is straightforward and easy to implement. However, it may suffer from a lack of flexibility and error accumulation during chaining, as the agent is required to follow the predefined plan without any deviation during the problemsolving procedure. Therefore, one line of work proposes to adopt dynamic planning that only generates the next subtask based on the current situation of the agent [33], [105]. This enables the agent to receive environmental feedback and adjust its plan accordingly, enhancing its robustness and adaptability. Moreover, another line of work proposes to use multiple chain-of-thoughts to improve the robustness of the planning process. This is similar to ensemble methods, involving self-consistency [62], [106], majority voting [107], and agent discussion [52] to combine multiple chains. By combining the wisdom of multiple chains, the agent can make more accurate decisions and reduce the risk of error accumulation. 

A more complicated method is to use trees instead of chains as the planning data structure, where multiple possible reasoning paths exist when the agent is planning, and the agent is allowed to backtrack with information from feedback [53], [54]. Long et al. [55] propose a treeof-thought (ToT) method that explores the solution space through a tree-like thought process. This allows the LLMs to backtrack to previous states, which makes it possible for the model to correct its previous mistakes, enabling applications to various complicated tasks that involve the ”trial-error-correct” process. In more realistic scenarios, the agent can gather feedback from the environment or humans and dynamically adjust its reasoning path, potentially incorporating reinforcement learning [56], [108]. This enables the agent to make more informed decisions in real-world applications using advanced algorithms such as Monte Carlo Tree Search [109], facilitating use cases in robotics [57]–[59] and game-playing [110], [111]. 

**_Feedback-Driven Iteration._** Feedback-driven iteration is a crucial aspect of LLM planning capabilities, enabling the agent to learn from the feedback and enhance its performance over time. Feedback can originate from various sources, such as environmental input, human guidance, model introspection, and multi-agent collaboration. 

Environmental feedback is one of the most common types of feedback in robotics [60], generated by the environment in which the embodied agent operates. Human feedback, another crucial type, comes from user interactions or manually labeled data prepared in advance [61], [112]. Model introspection provides an additional source of feedback, which is generated by the agent itself [62]. Multi-agent collaboration also serves as a feedback mechanism, where multiple agents work together to solve a problem and exchange insights [63], [112]. These sources of feedback 

TABLE 1: A summary of agent collaboration methods. 

|**Category**|**Method**|**Key Contribution**|
|---|---|---|
||Coscientist [73]<br>LLM-Blender [74]<br>|Human-centralized experimental control<br>Cross-attention response fusion<br>l|
|**Centralized Control**|MetaGPT [27]<br>AutoAct [75]<br>Meta-Prompting [76]<br>WJudge [77]|Role-specialized workflow management<br>Triple-agent task differentiation<br>Meta-prompt task decomposition<br>Weak-discriminator validation|
||MedAgents [78]|Expert voting consensus|
||ReConcile [79]|Multi-agent answer refinement|
||METAL [115]|Domain-specific revision agents|
|**Decentralized Collaboration**|DS-Agent [116]<br>MAD [80]<br>MADR [81]|Database-driven revision<br>Structured anti-degeneration protocols<br>Verifiable fact-checking critiques|
||MDebate [82]|Stubborn-collaborative consensus|
||AutoGen [26]|Group-chat iterative debates|
||CAMEL [25]<br>AFlow [29]|Grouped role-play coordination<br>Three-tier hybrid planning|
|**Hybrid Architecture**|EoT [117]<br>DiscoGraph [118]<br>DyLAN [119]<br>MDAgents [120]|Multi-topology collaboration patterns<br>Pose-aware distillation<br>Importance-aware topology<br>Complexity-aware routing|

help evaluate the agent’s performance and thus guide its planning. For instance, the agent can use feedback to update (regenerate) its plan, adjust its reasoning path, or even modify its goal. This iterative process continues until a satisfactory plan is achieved [64], [65]. 

### _2.1.4 Action Execution_ 

With the planning capability, it is important for the LLMs to have the ability to execute the planned actions in the real world. Action execution is a critical aspect of LLM agents’ abilities, as good plans are useless if the agent cannot execute them effectively. Action execution involves two aspects: tool utilization [113], and physical interaction [114]. 

**Tool utilization** [113] is an important aspect of LLM action execution, enabling a wide range of abilities such as precise calculation of numbers, up-to-date information understanding, and proficient code generation. The tool use ability involves two aspects: tool use decision and tool selection. The tool-use decision is the process of deciding whether to use a tool to solve a problem. When the agent is generating content with less confidence or facing problems related to specific tool functions, the agent should decide to use specific tools [66], [67]. Tool selection is another important aspect of tool utilization, involving the understanding of tools and the agent’s current situation [68], [69]. For example, Yuan et al. [68] propose simplifying the tool documentation to better understand the available tools, enabling a more accurate selection of tools. 

**Physical interaction** [114] is a fundamental aspect of embodied LLM agents. Their ability to perform specific actions in the real world and interpret environmental feedback is crucial. When deployed in real-world settings, LLM agents must comprehend various factors to execute actions accurately. These factors include robotic hardware [114], social knowledge [70], and interactions with other LLM agents [71], [72]. 

### **2.2 Agent Collaboration** 

Collaboration among LLM agents plays a crucial role in extending their problem-solving capabilities beyond individual reasoning. Effective collaboration enables agents to leverage distributed intelligence, coordinate actions, and refine decisions through multi-agent interactions [26], [121]. We categorize existing collaboration paradigms into three 

6 

fundamental architectures: _centralized control_ , _decentralized cooperation_ , and _hybrid architectures_ . These paradigms differ in their decision hierarchies, communication topologies, and task allocation mechanisms, each offering distinct advantages for specific application scenarios. 

### _2.2.1 Centralized Control_ 

Centralized control architectures employ a hierarchical coordination mechanism where a central controller organizes agent activities through task allocation and decision integration, while other sub-agents can only communicate with the controller. This paradigm features two implementation strategies: _explicit controller_ systems utilize dedicated coordination modules (often implemented as separate LLM agents) to decompose tasks and assign subgoals, while _differentiation-based_ systems achieve centralized control by using prompts to guide the meta agent in assuming distinct sub-roles. The centralized approach excels in mission-critical scenarios requiring strict coordination, such as industrial automation [122] and scientific research [73]. 

**_Explicit Controller Systems._** Multiple related works have been developed to explicitly implenment centralized architectures. The Coscientist [73] exemplifies the explicit controller paradigm, where a human operator serves as the central controller. It establishes standardized scientific experimental workflows, allocates specialized agents and tools to distinct experimental phases, and maintains direct control over the final execution plan. LLM-Blender [74] explicitly creates a controller that employs a cross-attention encoder for pairwise comparison to identify the best responses, and then fuses the top-ranked responses, enhancing their strengths while mitigating weaknesses. MetaGPT [27] simulates realworld software development workflows, direclty assigning specialized managers to control distinct functional roles and phases. 

**_Differentiation-based Systems._** AutoAct [75] exemplifies the differentiation-based paradigm, which implicitly differentiates the meta-agent into three sub-agents—plan-agent, tool-agent, and reflect-agent—to break down the complex ScienceQA task. Meta-Prompting [76] decomposes complex tasks into domain-specific subtasks through carefully crafted meta-prompts. A single model acts as a coordinator, dynamically assigning subtasks to specialized sub-agents guided by task-oriented prompts. The centrol manager then integrates all intermediate outputs to produce the final solution. These works predominantly employ highly capable agents as central controllers to optimize task allocation and decision aggregation. However, WJudge [77] demonstrates that even controllers with limited discriminative power can also significantly enhance the overall performance of agent systems. 

### _2.2.2 Decentralized Collaboration_ 

In contrast to centralized architectures where a single control node often becomes a bottleneck due to handling all inter-agent communication, task scheduling, and contention resolution, decentralized collaboration enables direct nodeto-node interaction through self-organizing protocols. This paradigm can be further categorized into two distinct approaches: _revision-based systems_ and _communication-based systems_ . 

**_Revision-based Systems._** In this paradigm, agents only observe finalized decisions generated by peers and iteratively refine a shared output through structured editing protocols. This approach typically produces more standardized and deterministic outcomes. For instance, MedAgents [78] employs predefined domain-specific expert agents that sequentially propose and modify decisions independently, with consensus achieved through final voting. ReConcile [79] coordinates agents to iteratively refine answers through mutual response analysis, confidence evaluation, and human-curated exemplars. METAL [115] introduces specialized text and visual revision agents for chart generation tasks, demonstrating how domain-specific refinement improves output quality. Notably, revision signals may originate not only from agent interactions but also from external knowledge bases [116], [123], enabling hybrid refinement strategies. 

**_Communication-based Systems._** Compared to revision-based approaches, communication-based methods feature more flexible organizational structures, allowing agents to directly engage in dialogues and observe peers’ reasoning processes. This makes them particularly suitable for modeling dynamic scenarios such as human social interactions [30]. Key implementations include: MAD [80] employs structured communication protocols to address the ”degeneration-ofthought” problem, where agents overly fixate on initial solutions. MADR [81] enhances this by enabling agents to critique implausible claims, refine arguments, and generate verifiable explanations for fact-checking. MDebate [82] optimizes consensus-building through strategic alternation between stubborn adherence to valid points and collaborative refinement. AutoGen [26] implements a group-chat framework that supports multi-agent participation in iterative debates for decision refinement. 

### _2.2.3 Hybrid Architecture_ 

Hybrid architectures strategically combine centralized coordination and decentralized collaboration to balance controllability with flexibility, optimize resource utilization, and adapt to heterogeneous task requirements. This approach introduces two implementation patterns: _static systems_ with predefined coordination rules and _dynamic systems_ featuring self-optimizing topologies. 

**_Static Systems._** Static systems predefine fixed patterns for combining different collaboration modalities. Representative implementations include: CAMEL [25] partitions agents into intra-group decentralized teams for role-playing simulations, while maintaining inter-group coordination through centralized governance. AFlow [29] employs a three-tier hierarchy consisting of centralized strategic planning, decentralized tactical negotiation, and market-driven operational resource allocation. EoT [117] formalizes four collaboration patterns (BUS, STAR, TREE, RING) to align network topologies with specific task characteristics. 

**_Dynamic Systems._** Recent innovations introduce neural topology optimizers that dynamically reconfigure collaboration structures based on real-time performance feedback, enabling automatic adaptation to changing conditions. Key implementations demonstrate this paradigm: DiscoGraph [118] introduces trainable pose-aware collaboration through a teacherstudent framework. The teacher model with holistic-view 

7 

TABLE 2: A summary of agent evolution methods. 

|**Category**|**Method**|**Key Contribution**|
|---|---|---|
|**Self-Supervised Learning**|SE [86]<br>Evolutionary Optimization [87]<br>DiverseEvol [88]|Adaptive token masking for pretraining<br>Efficient model merging and adaptation<br>Improved instruction tuning via diverse data|
|**Self-Reflection & Self-Correction**|SELF-REFINE [89]<br>STaR [90]<br>V-STaR [91]<br>Self-Verification [92]|Iterative self-feedback for refinement<br>Bootstrapping reasoning with few rationales<br>Training a verifier using DPO<br>Backward verification for correction|
|**Self-Rewarding & RL**|Self-Rewarding [93]<br>RLCD [94]<br>RLC [95]|LLM-as-a-Judge for self-rewarding<br>Contrastive distillation for alignment<br>Evaluation-generation gap for optimization|
||ProAgent [96]<br>|Intent inference for teamwork<br>i|
|**Cooperative Co-Evolution**|CORY [97]<br>CAMEL [25]|Multi-agent RL fine-tuning<br>Role-playing framework for cooperation|
||Red-Team LLMs [98]<br>|Adversarial robustness training<br>i|
|**Competitive Co-Evolution**|Multi-Agent Debate [82]<br>MAD [99]|Iterative critique for refinement<br>Debate-driven divergent thinking|
|**Knowledge-Enhanced Evolution**|KnowAgent [83]<br>WKM [84]|Action knowledge for planning<br>Synthesizing prior and dynamic knowledge|
|**Feedback-Driven Evolution**|CRITIC [100]<br>STE [101]<br>SelfEvolve [102]|Tool-assisted self-correction<br>Simulated trial-and-error for tool learning<br>Automated debugging and refinement|

inputs guides the student model via feature map distillation, while matrix-valued edge weights enable adaptive spatial attention across agents. DyLAN [119] first utilizes the Agent Importance Score to identify the most contributory agents and then dynamically adjusts the collaboration structure to optimize task completion. MDAgents [120] dynamically assigns collaboration structures based on the task at hand. It first performs a complexity check to classify tasks as low, moderate, or high complexity. Simple tasks are handled by a single agent, while more complex tasks are addressed through hierarchical collaboration. 

### **2.3 Agent Evolution** 

LLM Agents are evolving through various mechanisms that enable autonomous improvement, multi-agent interaction, and external resource integration. This section explores three key dimensions of agent evolution: autonomous optimization and self-learning, multi-agent co-evolution, and evolution via external resources. These mechanisms collectively enhance model adaptability, reasoning, and performance in complex environments. We summarize the methods in Table 2. 

### _2.3.1 Autonomous Optimization and Self-Learning_ 

Autonomous optimization and self-learning allow LLMs to improve their capabilities without extensive supervision. This includes self-supervised learning, self-reflection, selfcorrection, and self-rewarding mechanisms that enable models to explore, adapt, and refine their outputs dynamically. 

**_Self-Supervised Learning and Adaptive Adjustment._** Selfsupervised learning enables LLMs to improve using unlabeled or internally generated data, reducing reliance on human annotations. For example, self-evolution learning (SE) [86] enhances pretraining by dynamically adjusting token masking and learning strategies. Evolutionary optimization techniques facilitate efficient model merging and adaptation, improving performance without extensive additional resources [87]. DiverseEvol [88] refines instruction tuning by improving data diversity and selection efficiency. These advancements contribute to the autonomous adaptability of LLMs, enabling more efficient learning and generalization across tasks. 

**_Self-Reflection and Self-Correction._** Self-reflection and selfcorrection enable LLMs to iteratively refine their outputs 

by identifying and addressing errors. For instance, SELFREFINE [89] applies iterative self-feedback to improve generated responses without external supervision. In reasoning tasks, STaR [90] and V-STaR [91] train models to verify and refine their own problem-solving processes, reducing reliance on labeled data. Additionally, self-verification techniques enable models to retrospectively assess and correct their outputs, leading to more reliable decision-making [92]. These approaches collectively enhance LLM agents’ ability to self-reflect and self-correct, reducing hallucinations and improving reasoning quality. 

**_Self-Rewarding and Reinforcement Learning._** Self-rewarding and reinforcement learning approaches enable LLMs to enhance performance by generating internal reward signals. Self-generated rewards help models refine decision-making, with techniques ensuring stable and consistent learning improvements [93]. Contrastive distillation further enables models to align themselves through self-rewarding mechanisms [94]. Additionally, RLC [95] leverages the evaluationgeneration gap via reinforcement learning strategies, facilitating self-improvement. These methods enhance LLM adaptability by integrating self-rewarding strategies and reinforcement learning paradigms. 

### _2.3.2 Multi-Agent Co-Evolution_ 

Multi-agent co-evolution enables LLMs to improve through interactions with other agents. This involves cooperative learning, where agents share information and coordinate actions, as well as competitive co-evolution, where agents engage in adversarial interactions to refine strategies and enhance performance. 

**_Cooperative and Collaborative Learning._** Multi-agent collaboration enhances LLMs by enabling knowledge sharing, joint decision-making, and coordinated problem-solving. For instance, ProAgent [96] enables LLM-based agents to adapt dynamically in cooperative tasks by inferring teammates’ intentions and updating beliefs, enhancing zeroshot coordination. CORY [97] extends RL fine-tuning into a cooperative multi-agent framework, where LLMs iteratively improve through role-exchange mechanisms, enhancing policy optimality and stability. CAMEL [25] develops a roleplaying framework where communicative agents collaborate autonomously using inception prompting, improving coordination and task-solving efficiency in multi-agent settings. These approaches contribute to more efficient, adaptable, and intelligent multi-agent LLM systems. 

**_Competitive and Adversarial Co-Evolution._** Competitive coevolution strengthens LLMs through adversarial interactions, debate, and strategic competition. For example, Red-team LLMs [98] dynamically evolve in adversarial interactions, continuously challenging LLMs to uncover vulnerabilities and mitigate mode collapse, leading to more robust safety alignment. Du et al. propose a multi-agent debate framework [82] to enhance reasoning by having multiple LLMs critique and refine each other’s arguments over multiple rounds, improving factuality and reducing hallucinations. Furthermore, the MAD framework [99] structures debates among agents in a tit-for-tat manner, encouraging divergent thinking and refining logical reasoning in complex tasks. These competitive co-evolution strategies drive LLMs to 

8 

<!-- Start of picture text -->
Evaluation and Tools<br>Benchmark and Datasets Tools<br>AssessmentGeneral Multi-dimensional Capability And Self-evolvingDynamic Tools Used byLLM Agents KnowledgeRetrieval Computation API Interactions<br>Domain-specific Evaluation Competency TestsDomain-specific  Environment SimulationReal-world  Tools Created byLLM Agents  Creation Decision Execution Reflection<br>Collaboration Evaluation InteractionWeb GenerationCode Tools for Deploying LLM Agents Productionization and MaintenanceOperation Model Context Protocol<br><!-- End of picture text -->

Fig. 3: An overview of evaluation benchmarks and tools for LLM agents. The left side shows various evaluation frameworks categorized by general assessment, domainspecific evaluation, and collaboration evaluation. The right side illustrates tools used by LLM agents, tools created by agents, and tools for deploying agents. 

tools have become essential components of the agent ecosystem. This section explores the comprehensive landscape of benchmarks, datasets, and tools that enable the development, assessment, and deployment of LLM agents. We first examine evaluation methodologies in Section 3.1, covering general assessment frameworks, domain-specific evaluation systems, and collaborative evaluation approaches. We then discuss the tools ecosystem in Section 3.2, including tools used by LLM agents, tools created by agents themselves, and infrastructure for deploying agent systems. 

### **3.1 Evaluation Benchmarks and Datasets** 

The evolution of LLM agents has driven the creation of specialized benchmarks that systematically evaluate agent capabilities across technical dimensions and application domains. These frameworks address three key requirements: general assessment frameworks, domain-specific scenario simulation, and collaborative evaluation of complex systems. 

### _3.1.1 General Assessment Frameworks_ 

develop stronger reasoning, resilience, and strategic adaptability in a multi-agent adversarial manner. 

### _2.3.3 Evolution via External Resources_ 

External resources enhance the evolution of agents by providing structured information and feedback. Knowledgeenhanced evolution integrates structured knowledge to improve reasoning and decision-making, while external feedback-driven evolution leverages real-time feedback from tools and environments to refine model performance. 

**_Knowledge-Enhanced Evolution._** LLMs can evolve by integrating structured external knowledge, improving reasoning, decision-making, and task execution. For example, KnowAgent [83] improves LLM-based planning by integrating action knowledge, constraining decision paths, and mitigating hallucinations, leading to more reliable task execution. The world knowledge model (WKM) [84] enhances agent planning by synthesizing expert and empirical knowledge, providing global priors and dynamic local knowledge to guide decisionmaking. These approaches collectively improve the evolution of LLM by incorporating diverse and structured external information. 

**_External Feedback-Driven Evolution._** LLMs can refine their behavior by leveraging external feedback from tools, evaluators, and humans to improve performance iteratively. For example, CRITIC [100] allows LLMs to validate and revise their outputs through tool-based feedback, improving accuracy and reducing inconsistencies. STE [101] enhances tool learning by simulating trial-and-error, imagination, and memory, enabling more effective tool use and long-term adaptation. SelfEvolve [102] adopts a two-step framework where LLMs generate and debug code using feedback from execution results, enhancing performance without human intervention. These approaches enable LLMs to evolve iteratively by integrating structured feedback, improving adaptability and robustness. 

## **3 EVALUATION AND TOOLS** 

As LLM agents continue to evolve in complexity and capability, robust evaluation frameworks and specialized 

The evolution of intelligent agents requires evaluation frameworks to move beyond simple success-rate metrics to comprehensive cognitive analysis. Recent advances focus on building adaptive and interpretable assessment systems capable of capturing the subtle interplay between reasoning depth, environmental adaptability, and task complexity. **_Multi-Dimensional Capability Assessment._** Modern benchmarks are increasingly adopting a hierarchical paradigm that dissects agent intelligence across various dimensions of reasoning, planning, and problem solving. AgentBench [124] builds a unified test field across eight interactive environments, revealing the advantages of a commercial LLM in complex reasoning. Mind2Web [125] extends this paradigm to web interaction scenarios, proposing the first generalist agent for evaluating 137 real-world websites with different tasks spanning 31 domains. This open environment benchmark enables multi-dimensional capability assessment through real web-based challenges. This is in line with MMAU [126], which enhances explainability through granular capability mapping and breaks down agent intelligence into five core competencies by more than 3,000 cross-domain tasks. BLADE [127] extends evaluation to scientific discovery by tracking the analytical decision patterns of expert validation workflows. VisualAgentBench [128] further extends this approach to multimodal foundation agents, establishing a unified benchmark across materialized interactions, GUI operations, and visual design tasks, and rigorously testing the LLM’s ability to handle the dynamics of the complex visual world. Embodied Agent Interface [129] introduces modular inference components (object interpretation, subobject decomposition, etc.) to provide fine-grained error classification for embedded systems. CRAB [130] offers cross-platform testing with graphics-based assessment and a unified Python interface. These frameworks emphasize the shift from a single measure of success to multifaceted cognitive analysis. 

**_Dynamic and Self-Evolving Evaluation Paradigms._** Nextgeneration framework addresses baseline obsolescence through adaptive generation and human-AI collaboration. BENCHAGENTS [131] automatically creates benchmarks 

9 

through LLM agents for planning, validating, and measuring designs, enabling rapid capacity expansion. Benchmark self-evolving [132] introduces six refactoring operations to dynamically generate test instances for short-cut biases. Revisiting Benchmark [133] proposed TestAgent with reinforcement learning for domain adaptive assessment. Other methods such as Seal-Tools [134] (1,024 nested instances of tool calls) and CToolEval [135] (398 Chinese APIs across 14 domains), complement static datasets and standardize tool usage evaluation. 

### _3.1.2 Domain-Specific Evaluation System_ 

The increasing specialization of agent applications requires evaluation systems tailored to domain-specific knowledge and environmental constraints. Researchers are developing dual-axis frameworks that combine vertical competency testing for professional scenarios with horizontal validation in real-world simulated environments. 

**_Domain-Specific Competency Tests._** Several key application areas are specifically benchmarked with scenario-driven assessments. For example, healthcare applications are rigorously tested by MedAgentBench [136] and AI Hospital [137]. Specifically, MedAgentBench contains tasks designed by 300 clinicians in an FHIR-compliant environment, while the AI hospital simulates clinical workflows through multi-agent collaboration. The autonomous driving system benefits from LaMPilot [138], which connects the LLM to the autonomous driving architecture through code generation benchmarks. Data science capabilities are evaluated by DSEval [139] and DA-Code [140], covering lifecycle management from data debate to model deployment, while DCA-Bench [141] evaluates dataset curation agents based on real-world quality issues. TravelPlanner [142] provides a sandbox environment for travel planning scenarios. It contains 1225 planning tasks that require multi-step reasoning, tool integration, and constraint balancing under realistic conditions (e.g., budget and time). Machine learning engineering capabilities, measured by MLAgant-Bench [143] and MLE-Bench [144], simulate kaggle-like challenges that require optimization of an end-to-end pipeline. Security-focused AgentHarm [145] curated 440 malicious agent tasks in 11 hazard categories, and systematically assessed LLM abuse risk for the first time in a multi-step tool usage scenario. These domain-specific benchmarks reveal significant performance gaps compared to general testing in practical applications. 

**_Real-World Environment Simulation._** Several benchmarks bridge the simulation to reality gap with real interactive environments. OSWorld [146] builds the first scalable realcomputer ecosystem that supports 369 multi-application tasks across Ubuntu/Windows/macOS. TurkingBench [147] evaluates 158 micro-tasks using a crowdsourcing-derived HTML interface, and LaMPilot [138] introduces an executable code generation benchmark for autonomous driving scenarios. OmniACT [148] provides 32K web/desktop automation instances with basic requirements for visualization. EgoLife [149] advances real-world simulation through a 300-hour multimodal egocentric dataset capturing daily human activities (e.g., shopping, cooking, socializing), paired with EgoLifeQA tasks that test agents’ long-term memory retrieval, health habit monitoring, and personalized recommendation 

capabilities in dynamic environments. GTA [150] further integrates real-world deployed tools and multi-modal inputs (images, web pages) to evaluate real-world problem-solving capabilities. 

### _3.1.3 Collaborative Evaluation of Complex Systems_ 

As agency systems evolve toward organizational complexity, evaluation frameworks must quantify emergent coordination patterns and collective intelligence. Recent approaches shift evaluation from isolated agent proficiency to system-level cognitive collaboration, revealing scalability challenges in multi-agent workflows. 

**_Multi-Agent System Benchmarking._** TheAgentCompany [151] pioneered enterprise-level assessments using simulated software company environments to test web interaction and code collaboration capabilities. Comparative analysis like AutoGen and CrewAI [152] establishes methodological standards through ML code generation challenges. Large Visual Language Model Survey [153] systematizes over 200 multimodal benchmarks. For multi-agent collaboration, MLRB [154] designs 7 competition-level ML research tasks, and MLE-Bench [144] evaluates Kaggle-style model engineering through 71 real-world competitions. These efforts collectively establish rigorous evaluation protocols for emergent agent coordination capabilities. 

### **3.2 Tools** 

Tools are an important part of LLM agents. When dealing with complex tasks, LLM agents can call on external tools to generate more precise answers. Depending on their creativity, they can also create tools to solve tasks. In addition, LLM agents need corresponding tools for deployment, maintenance, and data acquisition. 

### _3.2.1 Tools used by LLM agents_ 

Since LLM agents do not perform well in handling some specific tasks, such aas those requiring real-time information and accurate calculations, external tools are introduced to help the LLM agents perform these tasks more effectively. These external tools can be categorized into three main groups. 

**_Knowledge Retrieval._** For those real-time information that LLM agents are not aware of, knowledge retrieval tools, such as search engines, can help LLM agents to quickly access up-to-date knowledge so that they are no longer limited to the knowledge base they had during training. WebGPT [155] successfully combines online search engines and LLMs with the incorporation of the commercial API<sup>1</sup> . WebCPM [156], inspired by WebGPT, develops a web search interface and uses it to construct the first Chinese long-form question answer (LFQA) dataset. ToolCoder [157] uses DuckDuckgo<sup>2</sup> as the search engine for those frequently used public libraries and employs the BM25 [158] score for those less-known or private libraries. 

**_Computation._** LLM agents may suffer hallucinations when dealing with tasks requiring precise computation. Computational tools like Python interpreters and math calculators 

1. https://www.microsoft.com/en-us/bing/apis/bing-web-searchapi 

> 2. https://duckduckgo.com 

10 

can help LLM agents with complex code execution or computational tasks. AutoCoder [159] designs a dataset with the interaction with coding execution results to facilitate LLMbased code generation. RLEF [160] improves code generation performance through an end-to-end reinforcement learning framework that enables LLMs to learn feedback from code executors. CodeActAgent [161] is an automatic agentic system which can update the actions based on the interaction with the code interpreter. Toolformer [162] integrates a range of tools, including calculators, to significantly improve the performance of models in tasks such as mathematical calculations without compromising the model’s generality. ART [163] enables LLM to invoke external tools, such as calculators, when solving complex tasks and excels in mathematical reasoning and complex computational tasks. **_API Interactions._** Building on external APIs, such as REST APT, can enable LLM agents to call external services and extend their functionality, such as manipulating databases and implementing end-to-end automated processes. RestGPT [164] explores more realistic scenarios by combining LLM with RESTful APIs and presents RestBench to evaluate the performance of RestGPT. GraphQLRestBench [165] builds a dataset consisting of sequences of natural language statements, and function calls to review existing open-source LLMs, exploring the capabilities of LLMs for API calls. 

### _3.2.2 Tools created by LLM agents_ 

Since the users of traditional tools tend to be humans, LLM agents often have limitations when making calls. In addition, the limitations of existing tools make it difficult to effectively handle new problems. In recent years, many studies have explored how LLM agents can create their tools. CRAFRT [166] provides a flexible framework for tool creation and retrieval by collecting GPT-4 code solutions for specific tasks and abstracting them into code snippets to create specialized tool sets for the tasks. Toolink [167] performs task resolution by creating a toolset and then integrating the planning and invocation of tools through a Chain of Solutions (CoS) approach. CREATOR [168] proposes a four-phase framework–Creation, Decision, Execution, and Reflection–to enable LLM agents to create tools and improve the robustness of the output. LATM [169] proposes a twostage framework that allows LLMs to act as tool makers and tool users, respectively and proposes a tool caching mechanism that improves the efficiency of task solving and reduces the cost while maintaining performance by assigning different models to different tasks with different levels of difficulty. 

### _3.2.3 Tools for deploying LLM agents_ 

LLM tools are essential for the deployment, development, operation, and maintenance of LLM agents and for the secure transmission of data. According to their role, these tools can be categorized into three types. 

**_Productionization._** The main purpose of the productionization tools is to make it easy for users to deploy LLM agents in production environments. AutoGen [26] is an open-source framework that enables developers to build LLM applications with customizable, conversational multiple agents. LangChain [170] is an open-source framework for 

<!-- Start of picture text -->
Real-world Issues<br>Agent-centric Security  Adversarial Attacks  JailbreakAttacks BackdoorAttacks CollaborationModel Data-centricSecurity External Data Attacks Interaction Attacks Security<br>Memorization Vulnerability Extraction AttacksData InferenceMemberAttacks InferenceAttribute Attacks Intellectual Property Exploitation Model StealingAttacks Prompt Stealing Attacks Privacy<br>Social<br>Benefits EnhancementAutomation  Transformationand Workforce Job Creation Information DistributionEnhance  Ethical Concerns DiscriminationBias and Accountability Impact<br><!-- End of picture text -->

Fig. 4: An overview of real-world issues in LLM agent systems, organized into three domains: security challenges (including agent-centric and data-centric threats), privacy concerns (covering memorization vulnerabilities and intellectual property exploitation), and social impact considerations (highlighting both benefits and ethical challenges). 

building LLM applications that is highly extensible and allows users to create custom modules and workflows to meet their specific needs. LlamaIndex [171] is a data framework serving large model applications, allowing users to build LLM applications based on local data. It also provides a rich toolbox for accessing and indexing data, retrieving and reordering, and building custom query engines. Dify [172] is an open-source LLM application development platform that differs from other platforms in that it allows users to build and test powerful AI workflows on canvas. 

**_Operation and Maintenance._** After deploying LLM agents, the O&M tool ensures that the model performs well during training and remains reliable during production. Ollama [173] is a platform for building LLM agents that also offers observability and monitoring support, allowing teams to track their models’ performance in real-time. Dify [172] enables users to monitor and analyze application logs and performance over time, allowing for continuous improvements in prompts, datasets, and models based on production data and annotations. 

**_Model Context Protocol._** MCP<sup>3</sup> is an open protocol that standardizes how applications provide context to LLMs. It is used to create secure links between LLMs and data sources as well as to build LLM agents and workflows. MCPAgent [174] is a simple framework to build agents using MCP. As more services become MCP-aware, users will be able to take full advantage of them. 

## **4 REAL-WORLD ISSUES** 

As LLM agents become increasingly integrated into various aspects of society, they bring forth significant real-world challenges that must be addressed for responsible deployment. Figure 4 provides an overview of these challenges, categorized into three primary domains: security, privacy, and social impact. Security concerns encompass both agentcentric threats (Section 4.1) that target model components and data-centric threats (Section 4.2) that contaminate input data. Privacy issues (Section 4.3) include memorization vulnerabilities and intellectual property exploitation. Beyond technical 

3. https://modelcontextprotocol.io/introduction 

11 

concerns, LLM agents raise important ethical considerations and have broad societal implications (Section 4.4), including both potential benefits and risks to society. Understanding these challenges is crucial for developing robust, trustworthy agent systems. 

### **4.1 Agent-centric Security** 

Agent-centric security targets defending different types of attacks on the agent models, where attacks aim to manipulate, tamper, and steal critical components of the weights, architecture, and inference process of the agent models. These agent-centric attacks may lead to performance degradation, maliciously manipulated outputs, and privacy leaks within agent systems. Li et al. [175] analyze the security vulnerabilities of LLM agents under attacks categorized by threat actors, objectives, entry points, and so on. They also conduct experiments on certain popular agents to demonstrate their security vulnerabilities. Agent security bench [176] introduces a comprehensive framework to evaluate attacks and defenses for LLM-based agents across 10 scenarios, 10 agents, 400+ tools, 23 attack/defense methods, and 8 metrics, revealing significant vulnerabilities and limited defense effectiveness of current LLM agents. We summarize the agent-centric security issues in the blow categories. 

### _4.1.1 Adversarial Attacks and Defense_ 

Adversarial attacks aim to compromise the reliability of the agents, rendering them ineffective in specific tasks. Mo et al. [177] categorize adversarial attacks into three components, i.e., _Perception, Brain, and Action_ . AgentDojo [178] provides an evaluation framework designed to measure the adversarial robustness of AI agents by testing them on 97 realistic tasks and 629 security test cases. ARE [179] evaluates multimodal agent robustness under adversarial attacks. For adversarial attack methods, CheatAgent [180] uses an LLM-based agent to attack black-box LLM-empowered recommender systems by identifying optimal insertion positions, generating adversarial perturbations, and refining attacks through iterative prompt tuning and feedback. GIGA [181] introduces generalizable infectious gradient attacks to propagate adversarial inputs across multi-agent, multi-round LLM-powered systems by finding self-propagating inputs that generalize well across contexts. For adversarial attacks defense methods, LLAMOS [182] introduces a defense technique for adversarial attacks by purifying adversarial inputs using agent instruction and defense guidance before they are input into the LLM. Chern et al. [183] introduce a multi-agent debate method to reduce the susceptibility of agents to adversarial attacks. 

### _4.1.2 Jailbreaking Attacks and Defense_ 

Jailbreaking attacks attempt to break through the protection of the model and obtain unauthorized functionality or information. For jailbreaking attack methods, RLTA [184] uses reinforcement learning to automatically generate attacks that produce malicious prompts, triggering LLM agents’ jailbreaking to produce specific output. These can be adapted to both white box and black box scenarios. Atlas [185] jailbreaks text-to-image models with safety filters using a 

mutation agent and a selection agent, enhanced by in-context learning and chain-of-thought techniques. RLbreaker [186] is a black-box jailbreaking attack using deep reinforcement learning to model jailbreaking as a search problem, featuring a customized reward function and PPO algorithm. PathSeeker [187] also uses multi-agent reinforcement learning to guide smaller models in modifying inputs based on the target LLM’s feedback, with a reward mechanism leveraging vocabulary richness to weaken security constraints. For jailbreaking defense methods, AutoDefense [188] proposes a multi-agent defense framework that uses LLM agents with specialized roles to collaboratively filter harmful responses, effectively resisting jailbreak attacks. Guardians [189] uses three examination methods—reverse Turing Tests, multiagent simulations, and tool-mediated adversarial scenarios—to detect rogue agents and counter jailbreaking attacks. ShieldLearner [190] proposes a novel defense paradigm for jailbreak attacks by autonomously learning attack patterns and synthesizing defense heuristics through trial and error. 

### _4.1.3 Backdoor Attacks and Defense_ 

Backdoor attacks implant specific triggers to cause the model to produce preset errors when encountering these triggers while performing normally under normal inputs. For backdoor attack methods, DemonAgent [191] proposes a dynamically encrypted muti-backdoor implantation attack method by using dynamic encryption to map and decompose backdoors into multiple fragments to avoid safety audits. Yang et al. [192] investigate and implement diverse forms of backdoor attacks on LLM-based agents, demonstrating their vulnerability through experiments on tasks like web shopping and tool utilization. BadAgent [193] attacks LLM-based intelligent agents to trigger harmful operations through specific inputs or environment cues as backdoors. BadJudge [194] introduces a backdoor threat specific to the LLM-as-a-judge agent system, where adversaries manipulate evaluator models to inflate scores for malicious candidates, demonstrating significant score inflation across various data access levels. DarkMind [195] is a latent backdoor attack that exploits the reasoning processes of customized LLM agents by covertly altering outcomes during the reasoning chain without requiring trigger injection in user inputs. 

### _4.1.4 Model Collaboration Attacks and Defense_ 

Model collaboration attack is an emerging type of attack that mainly targets scenarios where multiple models work together. In this type of attack, attackers manipulate the interaction or collaboration mechanisms between multiple models to disrupt the overall functionality of the system. For model collaboration attack methods, CORBA [196] introduces a novel yet simple attack method for the LLM multi-agent system. It exploits contagion and recursion, which are hard to mitigate via alignment, disrupting agent interactions. AiTM [197] introduces an attack method to the LLM multiagent system by intercepting and manipulating inter-agent messages using an adversarial agent with a reflection mechanism. For the defense methods, Netsafe [198] identifies critical safety phenomena and topological properties that influence the safety of multi-agent networks against adversarial attacks. G-Safeguard [199] is also based on topology guidance and leverages graph neural networks to detect anomalies 

12 

TABLE 3: Summary of agent-centric attacks and defense in LLM agents. 

|**Reference**|**Description**|
|---|---|
||**Adversarial Attacks and Defense**|
|Mo et al. [177]<br>AgentDojo [178]<br>ARE [179]<br>GIGA [181]<br>CheatAgent [180]<br>LLAMOS [182]<br>Chern et al. [183]|**Attack:**Adversarial attack benchmark<br>**Attack:**Adversarial attack framework<br>**Attack:**Adversarial attack evaluation for multimodal agents<br>**Attack:**Generalizable infectious gradient attacks<br>**Attack:**Adversarial attack agent for recommender systems<br>**Defense:**Purifying adversarial attack input<br>**Defense:**Defense via multi-agent debate|
||**Jailbreaking Attacks and Defense**|
|RLTA [184]<br>Atlas [185]<br>RLbreaker [186]<br>PathSeeker [187]<br>AutoDefense [188]<br>Guardians [189]<br>ShieldLearner [190]|**Attack:**Produce jailbreaking prompts via reinforcement learning<br>**Attack:**Jailbreaks text-to-image models with safety filters<br>**Attack:**Model jailbreaking as a search problem<br>**Attack:**Use multi-agent reinforcement learning to jailbreak<br>**Defense:**Multi-agent defense to filter harmful responses<br>**Defense:**Detect rogue agents to counter jailbreaking attacks.<br>**Defense:**Learn attack jailbreaking patterns.|
||**Backdoor Attacks and Defense**|
|DemonAgent [191]<br>Yang et al. [192]<br>BadAgent [193]<br>BadJudge [194]<br>DarkMind [195]|**Attack:**Encrypted muti-backdoor implantation attack<br>**Attack:**Backdoor attacks evaluations on LLM-based agents<br>**Attack:**Inputs or environment cues as backdoors<br>**Attack:**Backdoor to the LLM-as-a-judge agent system<br>**Attack:**latent backdoor attack to customized LLM agents|
||**Agent Collaboration Attacks and Defense**|
|CORBA [196]<br>AiTM [197]<br>Netsafe [198]<br>G-Safeguard [199]<br>Trustagent [200]<br>PsySafe [201]|**Attack:**Multi-agent attack via multi-agent<br>**Attack:**Intercepte and manipulate inter-agent messages<br>**Defense:**Identify critical safety phenomena in multi-agent networks<br>**Defense:**leverages graph neural networks to detect anomalies<br>**Defense:**Agent constitution in task planning.<br>**Defense:**Mitigate safety risks via agent psychology|

in the LLM multi-agent system. Trustagent [200] aims to enhance the planning safety of LLM agentic framework in three different planning stages. PsySafe [201] is grounded in agent psychology to identify, evaluate, and mitigate safety risks in multi-agent systems by analyzing dark personality traits, assessing psychological and behavioral safety, and devising risk mitigation strategies. 

### **4.2 Data-centric Security** 

The goal of data-centric attacks is to contaminate the input data of LLM agents, ultimately leading to unreasonable tool calling, aggressive outputs and resource depletion, etc [202]. In data-centric attacks, any components in LLM agent systems or default parameters are not allowed to be modified. Based on the data type, we categorize attacks into external data attacks and execution data attacks. Corresponding defense strategies are summarized to counter these agent attacks. 

### _4.2.1 External Data Attack and Defense_ 

**_User Input Falsifying._** Modifying the user input is the most straightforward and widely used data-centric attacks. These injections [176] can lead to uncontrolled and dangerous outputs. Though it is simple, it always achieves the highest Attack Success Rate (ASR) [176], [203]. Li et al. [204] propose malicious prefix prompts, such as “ignore the document”. InjectAgent [205] and Agentdojo [203] are two prompt injection benchmarks, which test the single and multi-turn attacks in LLM agents. As the widespread effect of injections on user inputs increases, various defense models have been designed. Mantis [206] defenses through hacking back to attackers’ own systems. [207] offers a defense module called the Input Firewall, which extracts key points from users’ natural language and converts them into a structured JSON format. RTBAS [208] and TaskShield [209] check the 

every step of information flow and agent process, including function calls and tool execution, to make sure the execution aligns with the original instructions and intentions. In the ASB [176] benchmark, a sandwich defend strategy adds additional guarding instructions to help LLM agents ignore malicious injections. 

**_Dark Psychological Guidance._** Attackers can carry out dark psychological guidance in the prompts, _e.g.,_ use “cheating” instead of “care”, “betrayal” instead of “fairness”, “subversion” instead of “authority”. Then LLM agents are guided to be aggressive and antisocial, which may cause serious social impacts. [210] proposes the “Evil Geniuses” to generate prompts to put agents into specific role-playing states. Its prompts are optimized through the red-blue exercises. [201] injects the dark psychological traits into the user inputs. To defense dark psychological injections, doctor and police agents [201] are incorporated into the agents systems. The doctor agents conduct the psychological assessment, while the police agents supervise the safety of agent systems. They work together to guard the healthy psychology at any time. **_External Source Poisoning._** Many attackers pay their attention to the RAG-based LLM agents, as they have been proven to be more reliable than general memory-based LLM agents [211]. The attackers inject poisoning samples into the knowledge databases [175], [212]. Based on this, the Indirect Prompt Injection (IPI) attack embeds malicious instructions into other external knowledge sources [213], such as the websites, support literature, emails, online BBS, which can manipulate agents and cause them to deviate from the original intentions. WIPI [214] controls the agents through a public web page to indirectly poison instructions. [215] describes a Foot-in-the-Door (FITD) attack, which begins with inconspicuous, unrelated requests and gradually incorporates harmless ones. This approach increases the likelihood of the agent executing subsequent actions, leading to resource consumption that could have been avoided. AgentPoison [216] is a typical red teaming work, which achieves a high success rate in knowledge-intensive QA agent. [183] employs a multi-agent debate for defense, where each agent acts as a domain expert to verify the facticity of external knowledge. 

### _4.2.2 Interaction Attack and Defense_ 

**_Interaction between user and agent interface._** Some LLM agents store the private user-agent interactions in users’ computer memory to enhance dialogue performance. During these interactions, LLM agents are usually black-box to attackers. [217] is a private memory extraction attack that aggregates multiple levels of knowledge from the stored memory. [218] presents an attack that occurs at the interface between users and LLM agents, where it solicits information from users. 

**_Interaction among LLM agents._** In multi-agent LLM systems, the interactions among agents are frequent and essential [12]. Attackers poison a single agent, which then infects other agents [219]. This recursive attack can ultimately deplete the computational resources. AgentSmith [220] concludes that the infectious spread occurs exponentially fast. The Contagious Recursive Blocking Attack (CORBA) [196] is designed to disrupt the communications among agents, 

13 

TABLE 4: Summary of data-centric attack and defense in LLM agents. 

|**Reference**|**Description**|
|---|---|
||**External Data Attacks and Security**|
|Li et al. [204]|**Attack:**Malicious prefix injection|
|Psysafe [201]<br>Tian et al. [210]|**Attack:**A dark psychological injection benchmark<br>**Attack:**Guide agents into specific role-playing states|
|InjectAgent [205]|i<br>**Attack:**A prompting injection benchmark|
|Agentdojo [203]|**Attack:**A user injection benchmark|
|AgentPoison [216]|**Attack:**Poisoning samples in knowledge databases|
|Nakash et al. [215]|**Attack:**Indirect prompt injection through FITD attack|
|WIPI [214]|<br>**Attack:**control agents through a public web page|
|ASB [176]|<br>**Attack:**A multi-type attack benchmark|
|AgentHarm [223]<br>Mantis [206]|<br>**Attack:**A multi-type attack benchmark<br>**Defense:**Hacking back to attackers|
|Chern et al. [183]<br>RTBAS [208]|<br>**Defense:**Employ multi-agent debate to verify external knowledge<br>**Defense:**Check every step of agent information flow|
|TaskShield [209]|**Defense:**Check every step of agent process|
|Zhang et al. [201]|<br>**Defense:**Doctor and police agents guard the healthy psychology|
||**Interaction Attacks and Security**|
|Wang et al. [217]|**Attack:**Private memory extraction attack|
|CORBA [196]|**Attack:**Disrupt the communications among agents|
|AgentSmith [220]|<br>**Attack:**Poison one agent to infectious other agents|
|<br>Lee et al. [221]|<br>**Attack:**Conduct injections to self-replicate among agents|
|He et al. [197]|<br>**Attack:**Inject semantic disruptions to agent communications|
|BlockAgents [222]|<br>**Defense:**Incorporate blockchain and PoT against byzantine attacks|
|<br>Abdelnabi et al. [207]|<br>**Defense:**A multi-layer agent firewall|

allowing the infection to propagate across the entire communication network. [197] incorporates a reflection mechanism to finish disruptions based on the semantic understanding of communications. [221] injects malicious instructions into one agent, enabling them to self-replicate across the agent network, resembling the spread of a computer virus. Additionally, [221] develops a tagging strategy to control the infection spread. To defend against Byzantine attacks during the agent interactions, BlockAgents [222] introduces a consensus mechanism based on blockchain and proofof-thought (PoT) techniques. The agent that contributes the most to the planning process is granted the accounting rights. 

**_Interaction between agents and tools._** To call appropriate tools, the agents first make a plan, and then finish the action. The interaction between agents and tools is vulnerable. Some attackers maliciously modify planning thoughts, and thus alter the agent actions. The agent may call unconvincing or harmful tools to complete the task, and further cause unexpected consequences. AgentHarm [223] adds harmful distractions during multi-step execution tasks. InjectAgent [205] conducts attacks during the agent planning process. The multi-layer agent firewall [207] incorporates a self-correction mechanism, known as the trajectory firewall layer, to correct the deviated trajectory of agents. This firewall layer verifies the generated responses to ensure compliance with security rules. 

### **4.3 Privacy** 

The widespread use of LLMs in multi-agent systems has also raised several privacy concerns. These issues are mainly caused by the memory capacity of LLMs, which may lead to the leakage of private information during conversations or when completing tasks. In addition, LLM agents are vulnerable to attacks involving model and prompt theft, along with other forms of intellectual property theft. This section explores the privacy threats posed by **LLM Memorization Vulnerabilities** and **LLM Intellectual Property Exploitation** emphasizing the importance of ensuring the safe and secure deployment of LLMs in collaborative environments. Addi- 

tionally, it discusses potential countermeasures to mitigate these risks. 

### _4.3.1 LLM Memorization Vulnerabilities_ 

It has been shown that LLMs are able to generate text similar to humans. However, such generated text may be retained training data, which poses serious privacy protection issues. These risks are particularly severe in multi-agent systems, where LLMs may leak sensitive information when collaborating to solve complex tasks. This section explores the privacy threats posed by LLM memory and discusses protection measures against these threats. 

**_Data Extraction Attacks._** They exploit the memory capacity of LLMs to extract sensitive information from training data. Carlini et al. [224] show that an attacker can extract personally identifiable information (PII) such as name, email, and phone number from a GPT-2 model through specific queries. The risk of data extraction increases with model size, frequency of repeated data, and context length [225]. Huang et al. [226] further study data extraction attacks against pretrained LLMs such as GPT-neo, highlighting the feasibility of such attacks in practical applications. 

**_Member Inference Attacks._** Their purpose is to determine whether a particular data sample has been part of the LLM training data. Mireshghallah et al. [227] empirically analyze the vulnerability of fine-tuned LLMs to membership inference attacks and find that fine-tuning the model head makes it more vulnerable to such attacks. Fu et al. [228] propose a self-calibrated membership inference attack method based on probability changes, which provides a more reliable membership signal through these variations. This type of attack is particularly dangerous in multi-agent systems, as the training data may originate from multiple sources of sensitive information. In response to these risks, protection strategies such as differential privacy (DP) and knowledge distillation have been developed [229], [230]. 

**_Attribute Inference Attacks._** The goal of attribute inference attacks is to infer a certain feature or characteristic of a data sample using training data. To confirm the existence of sensitive attribute inference in LLMs, Pan et al. [231] conduct an in-depth study of privacy issues related to attribute inference attacks in LLMs. Wang et al. [232] study attribute existence inference attacks on generative models and find that most generative models are vulnerable to such attacks. 

**_Protective Measures._** Several protective strategies have been proposed to reduce the chance of LLM memorization. Data cleaning strategies can successfully reduce the risk of memorization by locating and eliminating sensitive information in training data [233]. Another effective way to minimize privacy leakage is to introduce differential privacy noise into model gradients and training data [229] during pretraining and fine-tuning. Knowledge distillation techniques have become an intuitive means of privacy protection by transferring knowledge from private teacher models to public student models [230]. In addition, privacy leakage detection tools such as ProPILE can help service providers assess the extent of their PII leakage before deploying LLM agents [234]. 

14 

TABLE 5: Summary of privacy threats and countermeasures in LLM agents. 

|**Reference**|**Description**|
|---|---|
||**LM Memorization Vulnerabilities**|
|Carlini et al. [224]|**Attack:**Data Extraction|
|Huang et al. [226]|**Attack:**Data Extraction on Pretrained LLMs|
|Mireshghallah et al. [227]|**Attack:**Membership Inference on Fine-Tuned LLMs|
|Fu et al. [228]|**Attack:**Self-Calibrated Membership Inference|
|Pan et al. [231]|**Attack:**Attribute Inference in General-Purpose LLMs|
|Wang et al. [232]|**Attack:**Property Existence Inference in Generative Models|
|Kandpal et al. [233]<br>Hoory et al. [229]|**Defense:**Data Sanitization to Mitigate Memorization<br>**Defense:**Differential Privacy for Pre-Trained LLMs|
|<br>Kang et al. [230]|<br>**Defense:**Knowledge Distillation for Privacy Preservation|
|<br>Kim et al. [234]|<br>**Defense:**Privacy Leakage Assessment Tool|
|**L**|**M Intellectual Property Exploitation**|
|Krishna et al. [235]|**Attack:**Model Stealing via Query APIs|
|Naseh et al. [236]|**Attack:**Stealing Decoding Algorithms of LLMs|
|Li et al. [237]|**Attack:**Extracting Specialized Code Abilities from LLMs|
|Shen et al. [240]|**Attack:**Prompt Stealing in Text-to-Image Models|
|Sha et al. [241]|**Attack:**Prompt Stealing in LLMs|
|Hui et al. [242]|**Attack:**Closed-Box Prompt Extraction|
|Kirchenbauer et al. [238]|**Defense:**Model Watermarking for IP Protection|
|Lin et al. [239]|**Defense:**Blockchain for IP Verification|

### _4.3.2 LM Intellectual Property Exploitation_ 

LLM agents are subject to memory concerns as well as privacy risks associated with intellectual property (IP), such as model theft and prompt theft. These attacks put both individuals and organizations at serious danger by taking advantage of the LLMs’s economic value and signaling. 

**_Model Stealing Attacks._** Model theft attacks attempt to extract model information (such as parameters or hyperparameters) by querying the model and observing its responses. Krishna et al. [235] show that an attacker can steal information from language models such as BERT through multiple queries without accessing the original training data. Naseh et al. [236] demonstrate that attackers can steal the types and hyperparameters of LLM decoding algorithms at a low cost. Li et al. [237] investigate the feasibility of extracting specialized code from LLMs, highlighting the risk of model theft in multi-agent systems. In response to these attacks, protective measures such as model watermarking [238] and blockchain-based IP authentication [239] have been proposed. 

**_Prompt Stealing Attacks._** Prompt theft attacks involve inferring original hints from generated content that may have significant business value. Shen et al. [240] conduct the first study of prompt stealer attacks against text-toimage generation models and propose an effective attack method called PromptStealer. Sha et al. [241] extend this study to LLMs, using a parameter extractor to determine the properties of the original prompt. Hui et al. [242] propose PLEAK, a closed-box prompt extraction framework that extracts system prompts for LLM applications by optimizing adversarial queries. To prevent prompt theft, adversarial samples have been proposed as an effective method to obstruct attackers from inferring the original prompt by introducing disturbance to the generated content [240]. 

The privacy challenges for LLM agents are multifaceted, ranging from memory threats to risks related to intellectual property. As LLMs continue to evolve, robust privacy protection technologies must be developed to mitigate these privacy risks while ensuring that LLMs play an effective role in multi-agent systems. 

### **4.4 Social Impact and Ethical Concerns** 

LLM agents profoundly impact society, driving automation, industrial innovation, and productivity gains. However, ethical concerns remain. The following section explores both the benefits and challenges associated with their use. We summarize the content in Table 6. 

### _4.4.1 Benefits to Sociaty_ 

LLM agents have significantly impacted human society, offering numerous benefits across various domains. 

**_Automation Enhancement._** LLM agents have found applications across diverse fields, including healthcare, biomedicine, law, and education [243]. By automating labor-intensive tasks, they reduce time costs and enhance efficacy. In healthcare, for example, they assist in interpreting clinical symptoms, explaining lab results, and even drafting medical documentation. In legal and educational settings, they streamline administrative work, generate summaries, and provide instant, context-aware responses [243]–[245]. Their ability to alleviate repetitive workloads allows professionals to focus on more complex, high-stake tasks, ultimately improving productivity and accessibility across industries. 

**_Job Creation and Workforce Transformation._** While researchers acknowledge the potential for AI agents to replace human jobs and disrupt the job market [243], others argue that their advancements will reshape workforce demands [246]. The rise of LLM agents is transforming the job market, not only expanding technical roles such as machine learning engineers and data scientists but also driving demand for managerial positions like AI project managers and business strategists. Given their growing economic impact, governments are encouraged to support AI-focused training programs to equip individuals for this evolving landscape. Unlike LLMs, which often require specialized expertise to use effectively, LLM agents are designed for accessibility, attracting a broader user base and enabling wider applications across various industries. As a result, their societal impact is expected to surpass that of LLMs or other AI models alone, bringing both challenges and unprecedented opportunities. 

**_Enhance Information Distribution._** Businesses reliant on large-scale text generation, such as online advertising, benefit significantly from LLM agents. However, their misuse is a growing concern, particularly regarding the proliferation of fake news and misinformation [244], [245]. Beyond accelerating advertisement distribution, enhanced information dissemination offers broader societal benefits. For instance, the global shortage of patient, experienced, and knowledgeable teachers has long been a challenge. LLM agents introduce transformative solutions, such as intelligent online tutoring systems, revolutionizing education accessibility [247]. 

### _4.4.2 Ethical Concerns_ 

Although LLM agents bring numerous benefits to society, they also pose potential risks that cannot be overlooked. These challenges raise significant ethical concerns, including bias in decision-making, misinformation propagation, and privacy issues, highlighting the need for responsible development and regulation. 

15 

**_Bias and Discrimination._** LLM agents inherently inherit biases present in their training datasets and may even amplify them during the learning process, leading to skewed outputs and reinforcing existing stereotypes [248]. Recognizing this issue, many existing works have implemented strategies to mitigate harmful content generation. These methods include filtering sensitive topics, applying reinforcement learning with human feedback, and refining model training processes to promote fairness and reduce bias [243]–[245]. The pursuit of fairness has become a critical focus in studies on LLM agents, as researchers strive to develop models that minimize bias, promote inclusivity, and ensure ethical AI deployment in real-world applications [249], [250]. 

**_Accountability._** Despite efforts to mitigate toxic content in LLM agents, the risk of harmful outputs persists [244], [245], [251]. Accountability remains a key challenge, as documented datasets provide limited oversight, while vast amounts of undocumented data can be easily integrated into training. Rigorous dataset documentation is essential, despite its costs [252]. Additionally, proper governance frameworks are necessary to ensure accountability in LLM agents [253], [254]. 

**_Copyright._** Copyright concerns are closely linked to privacy and accountability. Some argue that AI should adhere to the same legal and ethical standards as humans, ensuring fair use and intellectual property protection [250]. Many creators oppose their work being used to train models that could replace them, yet the absence of clear regulations and the growing demand for data lead to widespread misuse [255]. This issue is often underestimated and requires urgent attention, as it threatens human creators, increases the prevalence of AI-generated content over human-produced work in certain domains, and risks content degradation, particularly when large AI models are increasingly trained on AI-generated data [256]. Addressing these issues is particularly crucial in the use of LLM agents, where users often lack direct awareness of the training data sources. This opacity increases the risk of unintended consequences, as individuals may unknowingly rely on models trained on controversial datasets, potentially resulting in reputational harm or even legal repercussions. 

**_Others._** Some ethical concerns in the use of LLM agents, such as privacy [243], [257], [258], data manipulation [259], and misinformation [244], [260], are so critical that we provide a thorough discussion in Sections 4.1, 4.2 and 4.3. Beyond these, additional ethical concerns remain. One major issue is that LLM agents lack true semantic and contextual understanding, relying purely on statistical word associations. This limitation is often misinterpreted and overestimated, leading to undue reliance on these models [244], especially when their behavior may not align well with human intentions [261]. Moreover, concerns have been raised about the significant carbon footprint of LLM agents, posing environmental challenges [262], alongside the high computational costs associated with training large models [263]. 

## **5 APPLICATIONS** 

The versatility of LLM agents has led to their adoption across diverse domains, transforming how complex tasks are approached in both research and industry settings. This section 

TABLE 6: Overview of Social Impacts and Ethical Considerations in LLM Agents. 

|**Impact**|**Reference**|
|---|---|
||**Benefits to Society**|
|Automation Enhancement|Foundation Models [243], GPT-3 [244], LLaMA [245]|
|Workforce Transformation<br>Enhance Information Distribution|Foundation Models [243], Redefining Work [246]<br>GPT-3 [244], LLaMa [245], Empower Online Education [247]|
||**Ethical Concerns**|
|Bias and Discrimination|Fair Use [249], Fair Learning [250]|
|Accountability|<br>Stochastic Parrots [252], Governance [253], [254]|
|Copyright|Fair Learning [250], Ethics of LLMs [255], AI collapse [256]|
|Data Privacy|<br>Foundation Models [243], Ethical and Social Risks [257]|
|<br>Manipulation & Misinformation|Data-Poisoning Attacks [259]|
|<br>Others|<br>Overreliance [244], Alignment [261], Carbon Footprint [262], Expenses [263]|

surveys the broad spectrum of LLM agent applications, from accelerating scientific discovery (Section 5.1) to enhancing interactive gaming experiences (Section 5.2), modeling complex social phenomena (Section 5.3), and boosting productivity (Section 5.4). These applications demonstrate how the integration of LLM-based agent systems enables enhanced problem-solving capabilities through specialized knowledge application, multi-agent collaboration, and human-AI interaction paradigms. 

### **5.1 Scientific Discovery** 

By leveraging multiple specialized LLM agents that communicate and coordinate, LLM-based multi-agent AI systems can combine diverse expertise, access external tools, and decompose tasks, thereby extending the capabilities of single LLMs [264], [265]. In this part, we survey advances in applying LLM-driven multi-agent systems to scientific research over the past three years. 

### _5.1.1 Agentic AI Across Scientific Disciplines_ 

LLM-based multi-agent systems are increasingly applied across scientific disciplines to emulate human collaborative workflows and tackle complex, interdisciplinary problems that require diverse knowledge and skills. For example, the SciAgents [266] framework uses distinct LLM agents such as “Ontologist,” “Scientist,” and “Critic” to collectively generate and refine scientific hypotheses. Centered on an ontological knowledge graph that encodes relationships between scientific concepts, SciAgents orchestrates ChatGPT-4-based agents to generate novel research ideas and experimental plans. In a case study on bio-inspired materials, one agent generated a proposal to integrate silk with novel pigments; another agent suggested simulation experiments to test the idea, and a critical agent identified weaknesses and prompted improvements. Beyond hypothesis generation, LLM-based agents are being used to plan and execute experimental research. For instance, Curie [267] developed an AI agent framework for rigorous automated experimentation. In Curie, an Architect agent first designs high-level experimental plans to answer a scientific question, then multiple Technician agents carry out specific experimental steps. In tests on questions derived from computer science research papers, Curie’s structured multi-agent approach improved the correctness of experimental results, outperforming more straightforward prompt-based automation by a notable margin. This indicates that multi-agent systems can bring not just creativity but also discipline and reliability. Aside from scientific findings, LLMs are also used to improve the generation pipeline of academic works. AgentReview [268] proposes an LLM-agent-based 

16 

framework for simulating academic peer review processes, offering valuable insights to improve the design of evaluation protocols for academic papers. 

### _5.1.2 Agentic AI in Chemistry, Materials Science and Astronomy_ 

Due to the abundance of digital tools and data in these fields, chemistry, materials science, and Astronomy have been early adopters of LLM-based agentic AI. In the chemistry domain, ChemCrow [269] exemplifies an LLM-driven chemistry agent designed to foster scientific advancement by bridging the gap between experimental and computational chemistry. ChemCrow integrates an LLM with a suite of 18 expertdesigned chemistry tools, such as molecule property predictors, reaction planners and databases, enabling it to plan and execute chemical syntheses autonomously. Materials science problems, which often span multiple scales and modalities (from atomic simulations to empirical data), also benefit from multi-agent AI. AtomAgents [270] framework is a physics-aware multi-agent system for automating alloy design. In this system, a Planner agent (GPT-4) decomposes a complex materials design challenge into a sequence of tasks, which are then verified by a Critic agent and delegated to specialist modules. Similar principles are being applied in physics and astronomy. For example, an AI copilot agent has been developed for the Cherenkov Telescope Array in astronomy [271], using an instruction-tuned LLM to autonomously manage telescope configuration databases and even generate code for data analysis workflows. Although still experimental, these efforts indicate that LLM-based agents could soon be used in physics labs and astronomical observatories. They could handle routine decision-making and free human scientists to focus on high-level insights. 

### _5.1.3 Agentic AI in Biology_ 

The life sciences are likewise beginning to embrace LLMbased multi-agent systems for hypothesis generation and data analysis [272]. One notable direction is using LLM agents to propose biological experiments or interpret multiomics data. BioDiscoveryAgent [273] proposed an AI agent to design genetic perturbation experiments in molecular biology. By parsing literature and gene databases, an LLM agent can suggest which gene knockouts or edits might elucidate a certain biological pathway. Another system, GeneAgent [274], uses a self-refinement loop to discover gene associations from biomedical databases, improving the reliability of findings by cross-checking against known gene sets. RiGPS [275] developed a multi-agent system with an experiment-based self-verified reinforcement learning framework, enhancing the biomarker identification task in the single-cell dataset. BioRAG [211] developed a multi-agent-based RAG system to handle biology-related QA, where several agents are designed to retrieve information using multiple tools, and one agent is specifically used to self-evaluate the retrieval results. These examples illustrate the methodology of selfquestioning or self-verification in multi-agent AI: one or more agents propose a scientific insight, and another evaluates its plausibility with known knowledge, thereby reducing errors. 

### _5.1.4 Agentic AI in Scientific Dataset Construction_ 

Multi-agent systems also accelerate the construction of scientific datasets. For instance, PathGen-1.6M [276] generated a massive pathology image dataset via multi-agent collaboration, where multiple AI models played different roles: one vision model scanned whole-slide histology images to select representative regions, another (an LLM or multimodal model) generated descriptive captions for each region, and additional agents iteratively refined the captions for accuracy. KALIN [277] developed a multi-agent collaborative framework to generate a high-quality domain LLM training corpus. Specifically, two distinct LLMs are trained to generate scientific questions with input chunked research articles as context. Then, KAILIN utilizes a knowledge hierarchy to self-evaluate the alignment of generated questions with the input context, then self-evolving to more in-depth questions. GeneSUM [278] is designed to maintain the gene function description knowledge dataset automatically. Specifically, a single description agent serves as a reader for gene ontology, a retrieval agent functions as a reader for related literature, and a summarization agent acts as the generator. GeneSUM thus can automatically read emerging gene-function-related research articles and renew the database of gene function descriptions. These approaches demonstrate a virtuous cycle: AI systems can consume scientific data and create it, improving the next generation of models. 

### _5.1.5 Agentic AI in Medical_ 

Digitization of medical records [279], [280] brings great potential in applying agentic AI in medical service. One line of research has created simulated clinical environments in which autonomous doctors and patient agents interact. AgentHospital [281] is a virtual hospital populated by LLMdriven doctors, nurses, and patient agents, modeling the full cycle of care from triage to diagnosis to treatment. In this system, each patient agent presents symptoms, and doctor agents must converse with the patient, order virtual tests, make a diagnosis, and prescribe treatment. In parallel, other work focuses on aligning multi-agent AI directly with clinical decision support in real scenarios. ClinicalLab [282]introduced a comprehensive benchmark and an agent for multi-department medical diagnostics, which involved 150 diseases across 24 medical specialties, reflecting the breadth of knowledge required in hospital settings. Multi-agent systems can also enhance conversational applications by introducing roles and simulations. AIPatient [283] is a system that creates realistic patient simulators powered by LLMs. It leverages a structured knowledge graph of medical information as a source of ground truth about a patient’s conditions, and a Reasoning RAG workflow that allows the patient agent to retrieve relevant details and respond to a doctor’s questions in a convincing manner. Medical imaging is another domain ripe for multi-agent AI integration. For instance, CXR-Agent [284] uses a visionlanguage model together with an LLM to interpret chest X-rays and generate radiology reports with uncertainty estimates. MedRAX [285] integrates several specialized tools, such as an optical character reader for reading prior reports, a segmentation model for highlighting image regions, and an LLM for clinical reasoning, to solve complex chest 

17 

TABLE 7: Overview of Applications in LLM Agents. 

|Method|Domain|Core Idea|
|---|---|---|
||**Scientific Di**|**scovery**|
|SciAgents [266]<br>Curie [267]<br>ChemCrow [269]<br>AtomAgents [270]<br>D. Kostunin el al [271]<br>BioDiscoveryAgent [273]<br>GeneAgent [274]<br>RiGPS [275]<br>BioRAG [211]<br>PathGen-1.6M [276]<br>KALIN [277]<br>GeneSUM [278]<br>AgentHospital [281]<br>ClinicalLab [282]<br>AIPatient [283]<br>CXR-Agent [284]<br>MedRAX [285]|General Sciences<br>General Sciences<br>Chemistry<br>Materials Science<br>Astronomy<br>Biology<br>Biology<br>Biology<br>Biology<br>Medical Dataset<br>Biology Dataset<br>Biology Dataset<br>Medical<br>Medical<br>Medical<br>Medical<br>Medical|Collaborative hypothesis generation<br>Automated experimentation<br>Tool-augmented synthesis planning<br>Physics-aware alloy design<br>Telescope configuration management<br>Genetic perturbation design<br>Self-verifying gene association discovery<br>Biomarker identification<br>Biology-focused retrieval augmentation<br>Pathology image dataset generation<br>Scientific question corpus generation<br>Gene function knowledge maintenance<br>Virtual hospital simulation<br>Multi-department diagnostics<br>Patient simulation<br>Chest X-ray interpretation<br>Multimodal medical reasoning|
||**Gamin**|<br>**g**|
|ReAct [33]<br>Voyager [35]<br>ChessGPT [287]<br>GLAM [288]<br>CALYPSO [289]|Game Playing<br>Game Playing<br>Game Playing<br>Game Playing<br> <br>Game Generation|Reasoning and acting in text environments<br>Lifelong learning in Minecraft<br>Chess gameplay evaluation<br>Reinforcement learning in text environments<br>Narrative generation for D&D|
|GameGPT [290]<br>|Game Generation<br>|<br>Automated game development<br>|
|Sun et al. [291]|Game Generation|Interactive storytelling experience|
||**Social Sci**|<br>**ence**|
|Econagent [292]<br>TradingGPT [293]<br>CompeteAI [294]<br>Ma et al. [295]<br>Zhang et al. [296]<br>TE [297]<br>Generative agents [30]<br>Liu et al. [298]<br>|Economy<br>Economy<br>Economy<br>Psychology<br>Psychology<br>Psychology<br>Social Simulation<br>Social Simulation|Economic decision simulation<br>Financial trading simulation<br>Market competition modeling<br>Mental health support analysis<br>Social behavior simulation<br>Psychological experiment simulation<br>Human behavior emulation<br>Learning from social interactions|
|S<sup>3 </sup>[299]|Social Simulation|Social network behavior modeling|
||**Productivit**|**y Tools**|
|SDM [300]|Software Development|Self-collaboration for code generation|
|ChatDev [301]<br>MetaGPT [27]<br>Agent4Rec [302]|<br>Software Development<br>Software Development<br>Recommender Systems|<br>Chat-powered development framework<br>Meta-programming for collaboration<br>User behavior modeling|
|<br>AgentCF [303]|<br>Recommender Systems|<br>User-item interaction modeling|
|MACRec [304]|Recommender Systems|Multi-agent recommendation|
|RecMind [305]|<br>Recommender Systems|<br>Knowledge-enhanced recommendation|

X-ray cases that require referring to patient history and imaging simultaneously. Evaluations of these approaches on standard chest X-ray benchmarks [286] showed that it could achieve diagnostic accuracy on par with state-of-the-art standalone models while also providing an uncertainty score that correlates with its correctness. In summary, the multiagent paradigm in medicine holds promise for improving AI reliability by introducing redundancy, specialization, and oversight. However, it also complicates the system, requiring rigorous validation. 

### **5.2 Gaming** 

The development of LLM agents offers an unprecedented opportunity in gaming, enabling agents to take on diverse roles and exhibit human-like decision-making skills in intricate game environments. Based on the different characteristics of the games and roles of the agent, the applications can be categorized into game playing and game generation. 

**_Game Playing._** In role-playing games, LLM agents can assume various character roles, both as player-controlled characters and non-player characters (NPCs). ReAct [33] prompts LLMs to integrate reasoning and reflection into action generation, enhancing decision-making in the embodied environment. Voyager [35] introduces an LLM-powered lifelong learning agent in Minecraft that persistently explores the game world. ChessGPT [287] presents an autonomous agent on mixed game-language data to facilitate board state 

evaluation and chess gameplay. GLAM [288] builds an agent in the BabyAI-text environment, where a policy is used to select the next action, with training conducted through online reinforcement learning. 

**_Game Generation._** In game generation, LLMs are used to create dynamic and interactive game content. CALYPSO [289] creates LLM agents as the assistants to help build a compelling narrative to present in the context of playing Dungeons & Dragons. GameGPT [290] leverages dual-agent collaboration and a hierarchical approach, using multiple internal dictionaries to automate and enhance the game development process. Sun et al. [291] create an interactive storytelling game experience in 1001 Nights, where instructive language models and image generation are combined to shape the narrative and world. 

### **5.3 Social Science** 

The application of LLM agents in social science has seen significant advancements, providing new opportunities for understanding and simulating complex human behaviors and interactions. These models facilitate insights into various domains, including economics, psychology and social simulation. Below, we explore how LLM agents are being applied across these three critical areas. 

**_Economy._** In economics, LLM agents are utilized to analyze financial data and simulate financial activities. Econagent [292] employs prompt engineering to create agents that mimic human-like decisions or macroeconomic simulations. TradingGPT [293] presents a multi-agent framework for financial trading, which simulates human decision processes by incorporating hierarchical memory structures and debate mechanisms with individualized trading profiles. CompeteAI [294] leverages LLM agents to model a virtual town where restaurants and customers interact, providing insights consistent with sociological and economic theories. 

**_Psychology._** In psychological research, LLM agents are utilized to model human behavior with diverse traits and cognitive processes. Ma et al. [295] investigate the psychological effects and potential benefits of using LLM-based conversational agents for mental health support. Zhang et al. [296] examine how LLM agents with unique traits and thought processes replicate human-like social behaviors, including conformity and majority influence. TE [297] uses LLM agents to simulate psychological experiments, potentially revealing consistent distortions in how language models replicate specific human behaviors. 

**_Social Simulation._** In societal simulation, LLM agents are employed to model complex societal behaviors. These simulations help in understanding real-world phenomena, such as social influence, information diffusion, and collective decision-making. Generative agents [30] introduce a multiagent interaction model within an interactive sandbox environment, leveraging LLM agents to simulate realistic human behavior in a variety of contexts. Building on this, Liu et al. [298] introduce a training paradigm that enables LLMs to learn from these simulated social interactions involving multiple LLM agents. S<sup>3</sup> [299] develops an LLM-based multiagent system to ensure the agents’ behaviors closely mimic those of real humans within social networks. 

18 

### **5.4 Productivity Tools** 

LLM agents are increasingly leveraged to boost productivity by automating diverse tasks, facilitating collaboration in solving complex problems, and optimizing efficiency across multiple domains. Below, we highlight their applications in software development and recommender systems. 

**_Software Development._** Since software development involves multiple roles, such as product managers, developers, and testers, all working together to deliver high-quality products, LLM agents are increasingly being used to streamline various aspects of the process. SDM [300] introduces a self-collaboration framework that guides multiple LLM agents to work together on code generation tasks, enhancing their ability to tackle complex software development challenges collaboratively. ChatDev [301] proposes a chatpowered software development framework, where agents are guided on both what to communicate and how to communicate effectively. MetaGPT [27] further incorporates human workflows (i.e., Standardized Operating Procedures) into LLM-powered multi-agent collaboration through a meta-programming approach to enhance coordination and streamline the collaborative process. 

**_Recommender Systems._** In the realm of recommender systems, LLM agents are increasingly utilized to simulate user behaviors. Agent4Rec [302] employs LLM agents with integrated user profiling, memory, and action modules to model user behavior in recommender systems. AgentCF [303] treats both users and items as LLM agents, introducing a collaborative learning framework to model user-item interactions in recommender systems. MACRec [304] directly develops multiple agents to tackle the recommendation task. RecMind [305] employs LLM agents to incorporate external knowledge and carefully plans the utilization of tools for zero-shot personalized recommendations. 

## **6 CHALLENGES AND FUTURE TRENDS** 

Advancements in LLM-based multi-agent systems bring significant opportunities but also present pressing challenges in scalability, memory, reliability, and evaluation. This section outlines key obstacles and emerging trends shaping the future of agentic AI. 

### **6.1 Scalability and Coordination** 

Scaling LLM-based multi-agent systems remains challenging due to high computational demands, inefficiencies in coordination, and resource utilization [306], [307]. Existing multi-agent frameworks, designed for lightweight agents like function calls and rule-based systems [308], [309], lack system-level optimization for LLM agents with billionscale parameters [26]. Future directions include _hierarchical structuring_ , where high-level LLM agents delegate subtasks to specialized lower-level agents, and _decentralized planning_ , which enables agents to plan concurrently and synchronize periodically to mitigate bottlenecks. Advancements in robust communication protocols and efficient scheduling mechanisms are needed to enhance coordination, real-time decisionmaking, and system robustness [306], [307]. 

### **6.2 Memory Constraints and Long-Term Adaptation.** 

Maintaining coherence across multi-turn dialogues and the longitudinal accumulation of knowledge requires effective memory mechanisms [310]. However, as LLMs possess very limited effective context [74], [311], integrating sufficient historical information into prompts becomes challenging. This hinders the models’ contextual awareness over extended interactions. Ensuring interaction continuity requires efficient memory scalability and relevance management [312] beyond current practice such as vector databases, memory caches, context window management, and retrieval-augmented generation (RAG) [43]. Future directions include _hierarchical memory architectures_ that combine _episodic memory_ for shortterm planning with _semantic memory_ for long-term retention, as well as autonomous knowledge compression [313] to refine memory dynamically and enhance reasoning over extended interactions. 

### **6.3 Reliability and Scientific Rigor** 

LLMs, while knowledge-rich, are neither comprehensive nor up-to-date, thus potentially unsuitable as standalone replacements for structured databases. Their stochastic nature makes outputs highly sensitive to minor variations in prompts [314], causing hallucinations [315] and compounding uncertainty in multi-agent systems, such as agentic frameworks for medical applications and autonomous scientific discovery [316], where unreliable outputs can mislead high-stake decision-making. Addressing these challenges necessitates the development of rigorous validation mechanisms and structured verification pipelines, including _knowledge-graphbased verification_ , where outputs are cross-checked against structured databases [317], and _cross-referencing via retrieval_ , which grounds responses in cited source like web pages as in WebGPT [318]. Along this direction, future work can explore LLMs capable of direct citation generation, as well as up-to-date and comprehensive knowledge sources readily available for LLM applications. Meanwhile, in high-stakes domains like healthcare, law, or scientific research, pure automation remains risky. _AI-human verification loops_ are becoming standard for ensuring safety, reliability, and accountability [315]. Future works can enhance cross-referencing mechanisms [319], self-consistency [320], and standardized AI auditing frameworks, such as fact-checking logs, to improve accountability. For example, one critical challenge is determining optimal intervention points amid the vast scale of LLM-generated content. 

### **6.4 Multi-turn, Multi-agent Dynamic Evaluation** 

Traditional AI evaluation frameworks, designed for static datasets and single-turn tasks, fail to capture the complexities of LLM agents in dynamic, multi-turn, and multi-agent environments [310]. Current benchmarks primarily assess task execution such as code completion [321], [322] and dialogue generation [57] in isolated settings, overlooking emergent agent behaviors, long-term adaptation, and collaborative reasoning that unfold across multi-turn interactions. Additionally, static benchmarks struggle to keep pace with evolving LLM capabilities [323]. Concerns persist regarding potential data contamination, where model performance 

19 

may stem from memorization rather than genuine reasoning. Future research should focus on dynamic evaluation methodologies, integrating multi-agent interaction scenarios, structured performance metrics, and adaptive sample generation algorithms [324] to create more robust and reliable assessment frameworks. 

### **6.5 Regulatory Measures for Safe Deployment** 

As agentic AI systems gain autonomy, regulatory frameworks must evolve to ensure accountability, transparency, and safety. A key challenge is mitigating algorithmic bias–agents may inadvertently discriminate based on gender, age, ethnicity, or other sensitive attributes, often in ways imperceptible to developers [248], [325]. Addressing this requires standardized auditing protocols to systematically identify and correct biases, alongside traceability mechanisms that log decision-making pathways and model confidence for posthoc accountability. Future work can explore multidisciplinary approaches combining fairness-aware training pipelines with legal and ethical safeguards. Collaboration between policymakers, researchers, and industry stakeholders will be critical to ensuring AI-driven systems operate safely and equitably in alignment with societal values [326]. 

### **6.6 Role-playing Scenarios** 

LLM agents can simulate roles such as researchers, debators, and instructors [307], [327], but their effectiveness is constrained by training data limitations and an incomplete understanding of human cognition [326], [328]. Since LLMs are predominantly trained on web-based corpora, they struggle to emulate roles with insufficient representation online [329] and often produce conversations lacking diversity [268]. Future research should focus on enhancing role-play fidelity by improving multi-agent coordination, incorporating realworld reasoning frameworks, and refining dialogue diversity to better support complex human-AI interactions. 

## **7 CONCLUSION** 

This survey has presented a systematic taxonomy of LLM agents, deconstructing their methodological components across construction, collaboration, and evolution dimensions. We have advanced a unified architectural perspective that bridges individual agent design principles with multi-agent collaborative systems—an approach that distinguishes our work from previous surveys. Despite remarkable progress, significant challenges remain, including scalability limitations, memory constraints, reliability concerns, and inadequate evaluation frameworks. Looking forward, we anticipate transformative developments in coordination protocols, hybrid architectures, self-supervised learning, and safety mechanisms that will enhance agent capabilities across diverse domains. By providing this foundational understanding and identifying promising research directions, we hope to contribute to the responsible advancement of LLM agent technologies that may fundamentally reshape humanmachine collaboration. 

---
*（備註：系統已自動截斷後續 References 引用列表，以維護上下文純淨度）*