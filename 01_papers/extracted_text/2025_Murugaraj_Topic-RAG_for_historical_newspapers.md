## Page 1

Computational Humanities
Research
www.cambridge.org/chr
Research Article
Cite this article: Murugaraj Keerthana, Salima
Lamsiyah, Marten During and Martin Theobald.
2025. “Topic-RAG for historical newspapers:
Enhancing information retrieval in humanities
research through topic-based
retrieval-augmented generation”
Computational Humanities Research, 1:e15,
Received: 2 January 2025
Revised: 10 October 2025
Accepted: 4 November 2025
Keywords:
information retrieval; large language models;
retrieval-augmented generation; semantic
chunking; topic modeling
Corresponding author:
Keerthana Murugaraj;
Email: keerthana.murugaraj@uni.lu
This article was awarded Open Materials
badge for transparent practices. See the Data
availability statement for details.
University Press. This is an Open Access article,
distributed under the terms of the Creative
Commons Attribution licence (https://
creativecommons.org/licenses/by/4.0), which
permits unrestricted re-use, distribution and
reproduction, provided the original article is
properly cited.
Topic-RAG for historical newspapers: Enhancing
information retrieval in humanities research
through topic-based retrieval-augmented
generation
Keerthana Murugaraj1
, Salima Lamsiyah1, Marten During2 and Martin Theobald1
1Department of Computer Science (DCS), Faculty of Science, Technology and Medicine (FSTM), University of
Luxembourg-Belval Campus, Luxembourg and 2Centre for Contemporary and Digital History (C2DH), University of
Luxembourg-Belval Campus, Luxembourg
Abstract
The exploration and retrieval of information from large, unstructured document collections
remain challenging. Unsupervised techniques, such as clustering and topic modeling, pro-
vide only a coarse overview of thematic structure, while traditional keyword searches often
require extensive manual effort. Recent advances in large language models and retrieval-
augmented generation (RAG) introduce new opportunities by enabling focused retrieval of
relevant documents or chunks tailored to a user’s query. This allows for dynamic, chat-
like interactions that streamline exploration and improve access to pertinent information.
This article introduces Topic-RAG, a chat engine that integrates topic modeling with RAG
to support interactive and exploratory document retrieval. Topic-RAG uses BERTopic to
identify the most relevant topics for a given query and restricts retrieval to documents or
chunks within those topics. This targeted strategy enhances retrieval relevance by narrow-
ing the search space to thematically aligned content. We utilize the pipeline on 4,711 arti-
cles related to nuclear energy from the Impresso historical Swiss newspaper corpus. Our
experimental results demonstrate that Topic-RAG outperforms a baseline RAG architecture
that does not incorporate topic modeling, as measured by widely recognized metrics, such
as BERTScore (including Precision, Recall and F1), ROUGE and UniEval. Topic-RAG also
achieves improvements in computational efficiency for both single and batch query processing.
In addition, we performed a qualitative analysis in collaboration with domain experts, who
assessed the system’s effectiveness in supporting historically grounded research. Although
our evaluation is focused on historical newspaper articles, the proposed approach more
generally integrates topic information to enhance retrieval performance within a transparent
and user-configurable pipeline effectively. It supports the targeted retrieval of contextually
rich and semantically relevant content while also allowing users to adjust key parameters
such as the number of documents retrieved. This flexibility provides greater control and
adaptability to meet diverse research needs in historical inquiry, literary analysis and cultural
studies. Due to copyright restrictions, the raw data cannot be publicly shared. Data access
instructions are provided in the repository, and the replication code is available on GitHub:
https://github.com/KeerthanaMurugaraj/Topic-RAG-for-Historical-Newspapers.
Plain language summary
In the digital age, researchers often face the challenge of searching through vast collections
of documents to find relevant information, a process that can be time-consuming. This is
particularly difficult when dealing with large volumes of unstructured texts, such as historical
newspapers and books. Traditional keyword searches often fall short of quickly providing the
most pertinent results. However, recent advancements in natural language processing have
created new opportunities for more efficient information retrieval.
This research aims to address these challenges by introducing Topic-RAG, a novel system
designed to help historians and researchers quickly locate relevant information, surpassing the
limitations of traditional search methods. Topic-RAG employs topic modeling to analyze large
document collections and group them by underlying themes. When a user submits a query,
Topic-RAG retrieves relevant documents and generates detailed answers based on the most
pertinent content.
The key innovation of Topic-RAG lies in its use of advanced methods for understanding
the themes within documents. It focuses only on the most relevant sections to provide quicker
and more accurate responses. This system is particularly beneficial for those working with
complex and extensive historical or literary collections, helping them find the right information

## Page 2

2
Murugaraj et al.
to support their research. With Topic-RAG, researchers can save
time and obtain precise, contextually relevant answers, making it a
valuable tool for scholars across various fields, particularly in the
humanities.
Introduction
The increasing availability of digitized and born-digital histori-
cal documents presents both significant challenges and oppor-
tunities for researchers. While these extensive collections offer
immense potential to move beyond the limitations of traditional
close-reading-based research practices, their sheer volume neces-
sitates advanced tools for efficient retrieval and comprehension
(Sá and Maia 2021). Traditional document retrieval systems often
struggle to extract contextually relevant information from such col-
lections, especially in specialized fields like historical research. To
overcome these limitations, researchers are increasingly exploring
hybrid models that integrate state-of-the-art natural language pro-
cessing (NLP) techniques. Among these are retrieval-augmented
generation (RAG) frameworks (Lewis et al. 2020), which combine
document retrieval and text generation into a unified workflow.
RAG (Lewis et al. 2020) combines retrieval methods with large
language models (LLMs) to enhance their generation capabilities
by incorporating relevant information from a specific corpus as
context. This allows RAG to produce more contextually accurate
answers and serves as a cost-effective alternative to fine-tuning
LLMs on new corpora. However, existing RAG models primarily
rely on vector similarity matching, which limits their ability to cap-
ture latent semantic relationships between queries and documents.
To address this limitation, we propose Topic-RAG, a framework
that integrates topic modeling into the RAG pipeline to rerank
retrieved results semantically. By leveraging latent topics in both
queries and documents, Topic-RAG enhances the precision and
semantic relevance of the retrieval process.
Several topic modeling methods exist, including traditional
models, such as latent semantic analysis (LSA) (Deerwester et al.
1990), latent Dirichlet allocation (LDA) (Blei, Ng, and Jordan 2003)
and non-negative matrix factorization (NMF) (Lee and Sebas-
tian Seung 1999). These methods have demonstrated effectiveness
in various NLP tasks, such as text categorization, summariza-
tion and sentiment analysis (Blei 2012; Wu et al. 2017), making
them valuable techniques for processing textual data. However,
they are sometimes inadequate at capturing nuanced relationships
within texts, particularly when dealing with complex, unstruc-
tured datasets like historical archives or large-scale literary collec-
tions. This limitation becomes particularly apparent when thematic
coherence and topic organization are essential for understanding
the content (AlSumait, Barbará, and Domeniconi 2008). Tradi-
tional techniques like LDA, while widely adopted, focus on word
co-occurrence patterns and assume a fixed number of topics, which
can lead to challenges in modeling the rich semantic structures
found in modern corpora (Chang et al. 2009). Moreover, these
methods cannot fully utilize the semantic depth offered by modern
sentence embeddings (Reimers and Gurevych 2019), which excel
at encoding contextual relationships across documents. The need
for systems that go beyond surface-level similarity is clear. Effective
document retrieval should leverage deeper thematic understand-
ing, enabling the selection of contextually relevant and semanti-
cally rich documents. Addressing these gaps could lead to signifi-
cant advancements in information retrieval, particularly for large,
complex datasets.
To bridge this gap, we propose a novel RAG framework that
integrates BERTopic (Grootendorst 2022), a state-of-the-art topic
modeling technique that generates topic representations based on
contextual embeddings. BERTopic has been shown to outperform
traditional methods like LDA and LSA in capturing nuanced
thematic structures. Our approach enhances the retrieval of
contextually relevant documents by leveraging advanced sentence
embeddings for a more refined and precise retrieval process. By
integrating modern embedding techniques with topic modeling,
our method dynamically identifies topics and retrieves documents
that are closely aligned with the user’s query.
Our contributions are summarized as follows.
• We introduce the Topic-RAG framework, which combines the
strengths of RAG with advanced topic modeling techniques,
specifically BERTopic. This framework integrates contextual
topic modeling using Jina AI’s BERT-based embedding model
(https://huggingface.co/jinaai/jina-embeddings-v2-base-en) to
generate document embeddings and employs a class-based
ranking technique (C-TF-IDF) (Grootendorst 2022) to produce
class-specific topic embeddings. This approach enables more
precise document retrieval by leveraging both semantic content
and thematic relevance.
• We propose Topic-RAG+, designed to handle long documents
more effectively. Our implementation incorporates a chunking
strategy within the indexing system, which first groups docu-
ments based on their topics and then stores them after perform-
ing semantic chunking.
• We present an interactive, user-driven retrieval system that
allows flexible adjustment of the number of documents retrieved
for a given query based on Cosine similarity, providing an alter-
native to the traditional top-k strategy. For response generation,
we leverage a quantized version of the Llama 3.1 8B Instruct
(https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
model, which balances performance and computational effi-
ciency while delivering contextually rich outputs.
• We introduce a tailored prompt for a systematic evaluation of
our approaches, asking the underlying Llama 3.1 8B model to
generate diverse questions and answers based on a set of input
documents. We design the prompt to instruct the model to
create questions of varying types (fact-based, inference-based,
analytical, causal and opinion-based), covering key aspects, such
as main events, actions taken, consequences, technical details
and impact. We manually curate the generated questions, and
the final results produced by Topic-RAG are evaluated using a
variety of metrics, including BERTScore, ROUGE and UniEval.
• We conducted a qualitative evaluation of our Topic-RAG+
method using nine challenging questions that require in-
depth analysis from a historical perspective, showcasing its
potential and identifying key areas for future improvement.
In this evaluation, we leveraged the method’s capability to
retrieve a broader range of relevant documents and generate
comprehensive responses to complex queries.
The proposed framework offers significant value for Humanities
researchers, particularly historians working with large collections
of unstructured text. By integrating topic modeling, document
retrieval and advanced text generation, Topic-RAGenables users
to retrieve documents that are both content-relevant and the-
matically aligned with their research. It allows natural language
queries, overcoming the limitations of keyword-based searches,
while the flexibility of user-driven retrieval ensures access to
the most pertinent documents. Additionally, the framework

## Page 3

Computational Humanities Research
3
supports local processing, addressing data privacy and legal
restrictions by keeping sensitive collections securely stored on local
hardware.
This work is part of a collaboration between the Digital History
and Computer Science departments at the University of Lux-
embourg, aimed at fostering interdisciplinary research between
historians and computer scientists. Our experiments utilize a
subset of 4,711 digitized Swiss newspaper articles from 1971 to
1986, which contain keywords linked to themes surrounding
“nuclear power” and “nuclear safety.” These were selected from
the broader Impresso corpus (https://impresso-project.ch) of
historical newspapers (Düring, Bunout, and Guido 2024; Ehrmann
et al. 2020). Importantly, the selection was applied to the original
French and German texts, rather than to any machine-translated
versions.
The rest of the article is organized as follows. The “Background
and related work” section reviews the background and related
work. The “Topic-RAG methodology” section describes the pro-
posed system. The “Experimental results” section presents experi-
mental results, including dataset details, ground-truth Q&A prepa-
ration and quantitative and qualitative evaluations of Topic-RAG
against baseline RAG. The “Strengths of the proposed system” sec-
tion highlights the system’s advantages, the “Conclusion” section
concludes the article and the “Future work” section discusses future
research directions.
Background and related work
In this section, we provide a brief introduction to LLMs and RAG,
followed by a discussion of keyword search limitations and NLP
applications in historical research.
Large language models
LLMs are a subclass of deep neural networks based on the Trans-
former architecture (Vaswani et al. 2017), which were trained on
large-scale corpora of raw text, often consisting of hundreds of
billions to trillions of tokens. These models process input texts
as sequences of subword tokens, which are embedded as vectors
and passed through multiple layers of multi-head self-attention to
capture contextual dependencies across the entire sequence. LLMs
are typically developed as foundation models, general-purpose pre-
trained models that can be adapted to a wide range of downstream
tasks. These models are autoregressive, meaning they are trained
to predict the next token in a sequence, including their own previ-
ously generated tokens.
Recent years have witnessed an unprecedented expansion in the
scale and capability of LLMs. Notable models include GPT-3 and
GPT-4 (Achiam et al. 2023; Brown et al. 2020), PaLM (Chowdhery
et al. 2023), Llama (Touvron et al. 2023), Mistral (Jiang et al.
2023), Claude (Anthropic 2024) and DeepSeek (DeepSeek-AI et al.
2025). These models have demonstrated strong zero-shot and few-
shot performance across a wide range of NLP tasks, often sur-
passing task-specific systems. Instruction-tuned variants, such as
InstructGPT (Ouyang et al. 2022), Llama 3 Instruct and others,
extend the capabilities of foundation models by fine-tuning them
on curated datasets of prompts and responses. These models are
optimized to follow human instructions more effectively across
tasks like summarization, reasoning and dialogs. A key component
of this fine-tuning process is known as reinforcement learning from
human feedback (RLHF), in which human preferences are used
to rank model outputs. A reward model is then trained on this
data, guiding the base LLM to produce more aligned and helpful
responses through reinforcement learning. This shift has propelled
LLMs from general language modeling toward interactive systems
capable of following complex instructions, reasoning and multi-
turn dialogs.
Recent research has leveraged LLMs for solving complex
domain-specific problems: for example, “BioMedLM” (Bolton
et al. 2024) for biomedical question answering, “MathPrompter”
(Imani, Du, and Shrivastava 2023) for improving mathematical
reasoning, novel methods for historical text summarization,
“HistBERTSum-Ext” (Lamsiyah, Murugaraj, and Schommer
2023) and “HistBERTSum-Abs” (Murugaraj, Lamsiyah, and
Schommer 2025) were proposed for extractive and abstractive
approaches, respectively, and “CodeT5+” (Wang et al. 2023)
for advanced code generation and understanding. In education,
models like “EduChat” (Dan et al. 2023) enable personalized and
compassionate intelligent education, serving teachers, students
and parents, while in legal and policy analysis, LLMs have been
applied to extract and reason over complex legislative documents
(Yao et al. 2024). HiST-LLM (Hauser et al. 2024) is a benchmark
for evaluating LLMs on structured historical knowledge. It uses the
Seshat Global History Databank (https://seshat-db.com/), which
spans thousands of historical data points across various periods
and world regions. The Qur’an QA 2023 Shared Task (Malhas,
Mansour, and Elsayed 2023) evaluated systems, including LLMs,
for their ability to extract semantically accurate answers from
religious and historical texts in Arabic, using the Holy Qur’an as a
benchmark corpus.
Moreover, open-source ecosystems like Hugging Face’s Trans-
formers (https://huggingface.co/transformers/) API and inference-
acceleration libraries such as Unsloth (https://unsloth.ai/), Groq
(https://groq.com/) and Replicate (https://replicate.com/) have
democratized access to powerful LLMs, fostering experimentation
in low-resource and domain-specific applications. The evolution
of LLMs continues to reshape fields like education, healthcare
and digital humanities through models specialized in question
answering, summarization and RAG.
Retrieval-augmented generation
Building and fine-tuning LLMs “from scratch” is practically
infeasible for most research groups around the world due to
the enormous amounts of training data and computational
resources they require. RAG (Lewis et al. 2020) therefore presents
a fascinating fusion of classic retrieval techniques with LLM-
based text generation. In essence, it enables custom text data to
be integrated into an LLM by converting an input query (typically
a question formulated in natural language) into an appropriate
vector representation known as an “embedding” (Devlin et al.
2019; Mikolov et al. 2013). This query vector is then compared
to a pre-indexed set of document vectors from a domain-specific
corpus or application. The most similar document vectors are
then subsequently fed into the LLM’s context to generate answers
that are tailored to both the background knowledge of the LLM
and the retrieved documents. Notable contributions in this area
include Yahoo’s NGT (https://github.com/yahoojapan/NGT) and
Facebook’s
FAISS
(https://github.com/facebookresearch/faiss)
(Douze et al. 2025) index structures, which facilitate an efficient
form of approximate nearest-neighbor (ANN) search among the
query and document vectors. A general RAG workflow is depicted
in Figure 1.

## Page 4

4
Murugaraj et al.
Figure 1. Baseline RAG workflow.
Keyword search challenges and NLP in historical research
Traditional keyword searches in humanities contexts often require
scholars to engage in multiple rounds of query refinement, signifi-
cantly increasing the time and cognitive effort spent on finding the
relevant information. Oberbichler and Pfanzelter (2021) explicitly
discuss the problems posed by keyword-based corpus building in
humanities research. They note that simple keyword queries often
fail to capture nuanced or ambiguous terms, especially in historical
texts, leading to both excessive noise and unintentional omissions.
This serves as their motivation for introducing text-mining meth-
ods to construct a more representative, topic-specific newspaper
corpus. Kroll, Mainzer, and Balke (2022) demonstrate that when
researchers attempt to retrieve narrative-level information, such
as tracking a historical event across different sources, they must
decompose their inquiry into a series of discrete keyword searches
and then manually reassemble the results, a process that both
fragments contexts and introduces a semantic gap. Hoeber et al.
(2024) observed that humanities researchers typically reformulate
their keyword queries multiple times to filter out false positives and
recover relevant variants, underscoring how keyword-based search
interfaces fail to support complex exploratory tasks.
Given these challenges, the extensive digitization of histori-
cal records has transformed how historians analyze large textual
datasets by enabling the use of NLP techniques. NLP facilitates the
automated processing and analysis of vast document collections,
enabling researchers to address tasks that would be impractical to
perform manually. Foundational techniques in NLP, particularly
relevant to the analysis of historical texts, include word count anal-
ysis or dictionary-based named-entity recognition (NER). These
methods provide essential tools for quantifying language use, iden-
tifying key actors or concepts and uncovering thematic trends
across large document corpora. For example, word-count analysis
has proven instrumental in tracking the rise and fall of specific
terms across historical periods.
This approach has significantly contributed to numerous
historical studies, including the groundbreaking quantitative
analysis of Culturomics (Michel et al. 2011), which utilizes
millions of digitized books to uncover patterns in cultural
and linguistic trends. As a result, the Google N-Gram Viewer
(https://books.google.com/ngrams/) was developed by Google
in collaboration with various authors (Michel et al. 2011). This
multilingual online tool enables users to explore linguistic and
cultural trends by analyzing changes in the frequency of words
and phrases over time. The tool utilizes n-grams extracted from
a vast corpus of digitized books spanning the period from 1500
to 2022.
Greenfield (Greenfield 2013) utilized Google’s N-Gram Viewer
to explore theories on how cultural and physiological attributes
have changed over two centuries between 1800 and 2000. The
author found a significant increase in the usage of words asso-
ciated with individualism (e.g., “choose” and “unique”) and self-
focus (e.g., “self” and “get”), indicating a cultural shift toward
individualistic values and personal autonomy. Conversely, words
tied to community, social responsibility and traditional values (e.g.,
“obliged” and “give”) declined, reflecting a move away from collec-
tivist norms. The authors attribute these changes to societal trans-
formations, including industrialization, urbanization and advance-
ments in technology and education, which emphasize indepen-
dence and self-expression.
Another study (Lansdall-Welfare et al. 2017) analyzed a large
corpus of historical British newspapers using NLP techniques,
including n-gram frequency analysis, NER, named-entity disam-
biguation (NED), and temporal trend analysis to uncover broad
trends in history and culture. These trends included patterns in
gender bias, geographical focus, technology and politics, as well as
precise identification of dates for key events. The authors presented
that simple content analysis enables the detection of specific events,
such as wars, epidemics, coronations and conclaves, with high
accuracy. Advanced NLP techniques are neural-network-based
methods that go beyond foundational approaches like counting
word frequencies or rule-based extractions. Neural-based NER
and neural topic modeling were employed to further enhance these
works by moving beyond word counting to identify mentions of
specific names, places and other entities, thereby providing deeper
insights into the corpus. Several studies (Indukaev 2021; Marjanen
et al. 2021) have focused on applying classical topic-modeling
techniques, particularly LDA (Blei, Ng, and Jordan 2003) and NMF
(Lee and Sebastian Seung 1999), to analyze discourse dynamics
and conduct thematic analysis. More recently, the authors (Hills
and Miani 2023) have investigated unsupervised techniques for
thematic analysis and topic modeling. They highlight three main
approaches in Historical NLP: counting words or documents, ana-
lyzing the semantic meaning of words (e.g., sentiment analysis)
and organizing data through methods like topic modeling, with
a particular emphasis on LDA (van Zundert et al. 2022). Thus,
to summarize, recent studies in the historical domain continue
to strongly rely on LDA and NMF (Bodrunova 2021; Chappelle,
Auelua-Toomey, and Roberts 2024; Grant et al. 2021; Gryaznova
and Kirina 2021; Karamouzi, Pontiki, and Krasonikolakis 2024; Lin
and Peng 2022; Maltseva et al. 2021; Marjanen et al. 2021; Oiva
2021; Uban, Caragea, and Dinu 2021).
Despite their popularity, classical models often fail to capture
nuanced semantics in historical texts, and neural topic modeling
methods have gained popularity for capturing complex text rela-
tionships using deep learning. Neural topic modeling methods
– such as Top2Vec (Angelov 2020) and BERTopic (Grootendorst
2022), which uses contextual embeddings and clustering to yield
more coherent topics. However, only a handful of studies have
explored neural approaches in historical topic modeling (Arseniev-
Koehler et al. 2022; Cvejoski, Sánchez, and Ojeda 2023; Ginn and
Hulden 2024; van Zundert et al. 2022). Moreover, BERTopic has
been shown to outperform classical models in various domains
(Egger and Yu 2022; Murugaraj, Lamsiyah, and Schommer 2025;
Orr, Van Kessel, and Parry 2024; Rajwal et al. 2024) yet their
adoption in historical research remains scarce. We believe that this
gap presents an opportunity for further exploration, motivating
us to employ BERTopic, a cutting-edge topic-modeling method,
and integrating it into an RAG framework to further enhance the

## Page 5

Computational Humanities Research
5
Figure 2. Overview of the proposed Topic-RAG framework.
accuracy and contextual relevance of its response generation. To
the best of our knowledge, this is the first work that systematically
investigates a combination of topic modeling and RAG to enhance
historical newspaper analysis.
Topic-RAG methodology
We propose Topic-RAG, a novel RAG framework that integrates
topic modeling to improve the retrieval of contextually relevant
documents in response to user queries. The inclusion of topic mod-
eling enables a deeper understanding of the underlying themes
within a query, ensuring more precise and relevant document
retrieval. As illustrated in Figure 2, the proposed framework com-
prises five main steps: 1) data preparation, 2) topic modeling, 3)
vector indexing, 4) retrieval of topics and documents, and 5)
response generation. These steps are detailed below.
Data preparation
The data preparation step integrates data pre-processing and docu-
ment embedding, ensuring that the documents are cleaned, trans-
formed and represented in vector form for subsequent analysis.
The input documents – in our use case, a collection of historical
newspaper articles – are pre-processed and vectorized to apply a
topic modeling algorithm, which generates topic representations.
The first step involves Data Pre-Processing, including minimal nor-
malization to remove unwanted patterns from the documents. To
achieve this, we utilized Python’s Regex library to remove noisy
patterns and irrelevant elements commonly found in unstructured
text.
Special characters (e.g., #, $ and @) were removed, excessive
whitespace was normalized, irrelevant alphanumeric codes were
discarded and all text was lower-cased for consistency. By lim-
iting this pre-processing to essential steps, we retain core infor-
mation while ensuring the documents remain well-structured for
embedding and retrieval tasks. We deliberately avoided aggressive
pre-processing techniques, such as stopword removal or lemma-
tization, to preserve semantically relevant content and maintain
the original textual structure. These pre-processing steps were
specifically tailored to the characteristics of our historical news-
paper dataset; other datasets may require different or additional
cleaning procedures depending on their structure, quality and
content. Our method is designed to be broadly applicable across
various textual data types, not limited to historical sources. The
core requirements for data preparation in our system are as fol-
lows. First, the input texts should be grammatically coherent and
easily interpretable by modern language models to ensure language
clarity. Second, the document collection must offer comprehen-
sive topical coverage of the subject areas relevant to the expected
queries. Finally, each document must have a unique identifier
(UID), with optional metadata, such as title, date or category, to
support traceability. These minimal requirements enable robust
retrieval and generation without the need for domain-specific
pre-processing.

## Page 6

6
Murugaraj et al.
We next employ Jina AI’s BERT-based embedding model to
create Document Embeddings for the entire collection. This model
leverages the capabilities of the “Bidirectional Encoder Repre-
sentations from Transformers” (BERT) framework (Devlin et al.
2019) to create dense, high-dimensional vector representations
that capture the semantic content and contextual nuances of each
document. These embeddings frequently serve as a foundation
for further downstream tasks, such as clustering, indexing and
efficient retrieval, by enabling a machine-readable, context-aware
representation of the document corpus.
Topic modeling
Using document embeddings generated with the Jina AI model,
we leverage BERTopic (Grootendorst 2022) to extract latent
topics within the collection. This state-of-the-art topic modeling
technique has been shown to outperform traditional models
like LDA (Blei, Ng, and Jordan 2003) and NMF (Lee and
Sebastian Seung 1999) across several benchmarks (Cheddak
et al. 2024; Egger and Yu 2022; Mendonça and Figueira 2024).
BERTopic introduces an innovative approach to topic extrac-
tion by employing a so-called “class-based term frequency-
inverse document frequency” (C-TF-IDF) scoring technique
(https://www.maartengrootendorst.com/blog/ctfidf/)
Moreover,
it also utilizes advanced sentence-based embedding models to
represent documents as high-dimensional dense vectors, followed
by dimensionality reduction using UMAP (McInnes et al. 2018).
Clusters are then identified using HDBSCAN (McInnes, Healy, and
Astels 2017), which dynamically determines the optimal number
of topics, enabling precise and adaptive topic modeling.
BERTopic’s combination of contextual embeddings, dimen-
sionality reduction and its advanced topic representation method,
C-TF-IDF, makes it highly effective in handling complex datasets
compared to traditional approaches. C-TF-IDF builds on the
traditional (TF-IDF) weighting scheme by incorporating cluster
information, enabling more precise topic representations. It is
implemented using the TfidfTransformer (https://scikit-learn.org/
stable/modules/generated/sklearn.feature_extraction.text.TfidfTr
ansformer.html) library from Scikit-learn. Specifically, the C-TF-
IDF method (Grootendorst 2022) aggregates all documents from
a specific class c into a single virtual document. The score for a
term t in class c is then calculated as the product of the normalized
class-based term frequency tft,c and the inverse term frequency
across all classes tft, as follows:
C-TF-IDFt,c = tft,c ⋅log(
A
1+cft
),
(1)
where:
tft,c =
Frequency of term t in class c
Total number of terms in class c;
A = Average number of words per class;
cft = Frequency of term t across all classes.
This process results in a list of topic representations, with each
document being assigned to the closest topic based on its embed-
ding. These topic representations consist of the top-k keywords that
best capture the theme of each topic. We then save the BERTopic
model using the built-in methods provided in the same library.
The saved model includes the document embeddings, topics and
all other associated parameters, making it easy for future use.
Vector indexing
We next create a vector index to store document vectors using
the FAISS library (Douze et al. 2024), which is designed for effi-
cient vector indexing and similarity search. Instead of the flat
embedding storage structure commonly used in baseline RAG sys-
tems, we propose a more organized indexing framework called the
“Topic-Document Index.” This framework leverages topic informa-
tion from BERTopic to group document embeddings by their cor-
responding topics before storing them in a FAISS index. By utiliz-
ing BERTopic’s topic-document mapping, this structured approach
reduces redundancies and improves retrieval efficiency through
topic-aware searches. Clustering documents under their respective
topics facilitates rapid and precise retrieval of the most relevant
embeddings for a given query, significantly enhancing the effec-
tiveness of the retrieval process.
The document index functions similarly to a dictionary, where
topic IDs serve as keys, while their associated document embed-
dings are grouped as values. This structure provides flexibility to
refine searches based on the context of the user’s query, thereby
improving the precision and relevance of the results. By organizing
documents according to their topics, the Topic-Document Index
ensures that the retrieval process considers both the content of the
documents and their thematic relationships. This approach deliv-
ers more contextually relevant responses to user queries, thereby
enhancing the quality of the generated answers.
Retrieval of topics and documents
The Topic-RAG workflow is initiated when a user submits a query,
as depicted in Figure 2 under the “Retrieval of Topics & Documents”
We use the same embedding model employed for encoding the
input documents and utilize the saved BERTopic model, as out-
lined in the “Data preparation” and “Topic modeling” sections, to
generate query embeddings and topic representations for the user
query.
While BERTopic typically assigns a single topic to a query,
we enhance query interpretation by leveraging the soft-clustering
probabilities computed during HDBSCAN clustering, as provided
by BERTopic. These probabilities indicate the degree of association
between the query and each topic, enabling the identification of
multiple relevant topics while filtering out weaker associations.
This approach prioritizes topics that significantly contribute to the
query’s semantic meaning, ensuring that irrelevant or marginally
related topics are excluded. To refine our topic selection, we first
identify the dominant topic that is assigned to the query by using
BERTopic. We then use the highest topic probability as a refer-
ence point to set a threshold, usually 50 percent of the dominant
topic’s probability, to include additional relevant topics. In other
words, we treat the top-assigned topic as an anchor, and include
other topics whose probabilities are at least 50 percent of the
dominant topic’s score. This strategy helps us to capture adjacent
or semantically similar topics that may also be relevant to the
query, without allowing irrelevant or noisy topics to enter the
context. The 50 percent threshold represents a conservative yet
inclusive setting that provided a stable balance between capturing
secondary relevance and avoiding topic drift. Based on practical
observations during development, we found that higher thresholds
often excluded meaningful secondary topics, while lower thresh-
olds risked introducing unrelated content. Once the relevant topics
are selected, we use their indices to retrieve the corresponding
documents from the Topic-Document index.

## Page 7

Computational Humanities Research
7
Figure 3. Example of a user’s input prompt, allowing the user to adjust the number of documents retrieved for the given query.
Unlike traditional methods that retrieve a fixed number of
documents (e.g., the top-k), our framework provides flexibility by
allowing users to specify the number of documents they wish to
retrieve for a given query. This is achieved by further ranking the
sets of documents within the filtered topics based on the Cosine
similarities of the documents’ embedding vectors with the embed-
ding vector of the query, as shown by the user prompt in Figure 3.
This user-driven approach enables tailored document retrieval,
allowing adjustments based on the specific needs and preferences
of the query, rather than relying on a fixed top-k retrieval strategy.
This flexibility is particularly advantageous when sending retrieved
documents to the LLM-based generator model, ensuring a better
understanding of and response to the query.
Additionally, we ensure traceability in the Topic-RAG frame-
work by maintaining a link between the retrieved documents and
their original sources. All relevant metadata, including user input,
document IDs and topic IDs, are preserved throughout the RAG
process. This traceability allows users to cross-check sources and
verify information, a feature that is often absent in default RAG
systems.
Response generation
In the final step, the retrieved documents, along with the original
query and metadata, are sent to the LLM to generate a concise and
coherent response, depicted in Figure 2 as the “Response Genera-
tion.” For this purpose, we utilize the instruction-finetuned version
of Llama 3.1 8B, which is known for its strong benchmark perfor-
mance across various NLP tasks. This model excels in metrics, such
as Accuracy, Exact Match and F1 score, making it a robust choice
for generating contextually rich and informative responses.
The selection of the 8B variant is a strategic decision, offering
an optimal balance between performance and computational
efficiency. Its smaller size enables deployment in diverse computing
environments without requiring high-end hardware, ensuring
accessibility. Additionally, its streamlined architecture facilitates
rapid inference, providing a seamless user experience while main-
taining high-quality outputs. While this balance makes it a versatile
and efficient option, it is worth noting that larger models typically
exhibit higher accuracy and provide more nuanced responses in
complex scenarios, as evidenced by their superior benchmark
scores (https://huggingface.co/meta-llama/Llama-3.1-8B).
Experimental results
In this section, we describe our experimental setup, the dataset
used and the data preparation steps, including the creation of
both human-generated and synthetic ground-truth data. We also
outline the evaluation metrics employed to assess and compare
our approach with the baseline RAG method. Finally, we present
the results, emphasizing the performance of our proposed method
compared to the baseline.
Experimental setup
All experiments in this study were conducted on a personal laptop,
specifically a MacBook Pro Max M3 with 36 GB of RAM, highlight-
ing that further high-performance computing (HPC) resources
are not necessary for performing our neural-network tasks. For
topic modeling, we utilized BERTopic version 0.16.3 to extract and
organize topics from document collections. The proposed method
was implemented in Python, leveraging its extensive library ecosys-
tem for NLP. For vector indexing, we employed FAISS (using the
CPU version), a highly efficient library for vector similarity search
that enabled the fast retrieval of relevant documents. Document
embeddings were generated using the Hugging Face Jina AI base
model. For the generation task within the Topic-RAG system, we
used a quantized version of the Llama 3.1 8B Instruct model, which
is optimized for generating contextually relevant responses based
on the retrieved documents. This setup seamlessly integrated topic
modeling, efficient document retrieval and high-quality response
generation, forming the backbone of the proposed approach.
Dataset
The dataset used in this research comprises 4,711 digitized Swiss
newspaper articles and adverts published between 1971 and 1986
on topics surrounding “nuclear power” and “nuclear safety.” The

## Page 8

8
Murugaraj et al.
Figure 4. Top-10 topic distribution.
dataset is a subset of a keyword-based collection of ca. 160,000
articles written in French and German, which were extracted from
the Impresso (https://impresso-project.ch/app/) corpus of histori-
cal media collections (Düring, Bunout, and Guido 2024; Ehrmann
et al. 2020). We relied on French and German keywords to detect as
many relevant articles with references to nuclear power as possible.
An extensive OR-query was compiled of manually selected key-
words and keyword suggestions generated via French and German
corpus-based word embeddings (as described in Düring, Bunout,
and Guido (2024)). This approach yielded a list of 42 keywords,
which included synonyms and spelling variations such as those
caused by poor OCR (e.g., “nucliör” and “atornique”). We acknowl-
edge that for a keyword-based approach, flaws in OCR and article
layout recognition can lead to both false positive and false negative
results.
Each of the articles and adverts in the dataset is assigned
a UID, facilitating efficient tracking and retrieval. These UIDs
serve as key references throughout the research, allowing for
easy cross-referencing between different analyses and findings.
The articles were originally published in French and Ger-
man and translated into English using the Google Translate
(https://pypi.org/project/googletrans/3.1.0a0/) library in Python.
This library provides unrestricted access to the Google Translate
API, enabling seamless bulk language translation and detection. To
ensure the quality of the translations, we employed an LLM (gpt-
3.5-turbo
[https://platform.openai.com/docs/models/gpt-3.5-
turbo]) to automatically assess semantic alignment between the
original texts and their translated counterparts. The model was
prompted to generate structured evaluation reports covering
dimensions, such as factual consistency, fluency, terminology
and tone. To validate these automated assessments, we manually
reviewed approximately 100 randomly selected translation reports
across source languages. These manual checks confirmed that the
translations were generally correct, fluent and semantically faithful
to the source texts. We did not observe any critical translation
errors or omissions that would justify exclusion.
Moreover, the articles contained various formatting issues, such
as unwanted patterns, characters, tags and other inconsistencies
that could hinder analysis. We therefore initiated the data pre-
processing phase discussed in the “Data preparation” section,
which involved identifying and removing these extraneous
elements. This included eliminating irrelevant patterns, cleaning
up unnecessary characters and removing unwanted tags, ensuring
that the dataset was refined and suitable for further analysis and
processing.
Utilizing BERTopic’s self-optimizing framework, the model
automatically inferred that 20 topics most effectively captured
the latent semantic structure of the corpus. Rather than being
manually predefined, this number emerged from the algorithm’s
internal optimization process, which balances topic coherence
and cluster compactness to yield a thematically rich, data-driven
representation of the content. Among the identified topics, the top-
10 ranked by document frequency are presented in Figure 4, while
the corresponding top-10 topic terms are shown in Figure 5.
The articles cover a wide range of topics related to nuclear
power, including discussions on the construction of nuclear power
plants, energy policies and the authorization of new plants. They
also address the aftermath of major nuclear accidents, such as the
Three Mile Island incident and the Chernobyl disaster, highlighting
the global impact and concerns about nuclear safety. Additional
topics include radiation protection, public health concerns related
to radioactive exposure, and debates on energy initiatives aimed at
securing a reliable power supply. Furthermore, there were articles
about the challenges of managing radioactive waste, including
storage and disposal issues, along with international research and
agreements concerning the reprocessing of nuclear fuel and waste
management. These topics reflect the complexity and diversity of
perspectives on nuclear power as represented in the media.
Synthetic Q&A generation
Due to the lack of annotations in our original dataset and to sys-
tematically evaluate our Topic-RAG system, we generated synthetic
Q&A pairs automatically by using an LLM. This approach allowed
us to conduct a controlled and scalable evaluation, while acknowl-
edging that it does not replicate the complexity of questions typi-
cally crafted by domain experts or historians. As an initial step, our
focus was on generating single-document-answerable questions to
validate the core functionality of our pipeline before extending
it to more complex cross-document scenarios. To this end, we

## Page 9

Computational Humanities Research
9
Figure 5. Top-10 topics and corresponding terms.
instructed the LLM to generate five diverse Q&A pairs for the first
100 documents, resulting in over 500 Q&A pairs in total. These
questions were designed to cover a wide range of types, including
fact-based, inference-based, analytical, causal and opinion-based
questions, addressing various aspects of the documents, such as
key events, consequences, actions taken, involved parties, technical
details and their impact on the population or environment.
To support the evaluation, we manually selected a representa-
tive subset of 50 Q&A pairs as ground truth for a detailed analysis.
The 50 Q&A pairs were selected to reflect a representative range
of question types and clarity levels rather than simply choosing
the most easily answerable cases. While care was taken to ensure
diversity, we acknowledge the potential for unintentional selection
bias, which we plan to mitigate in future iterations. To ensure
transparency and traceability, we extracted the exact lines from the
original article that the LLM used as the basis for each answer,
labeling these as supporting lines. These were verified manually
to minimize hallucinations and to ensure alignment between the
generated Q&A pairs and the source text.
We employed prompting techniques to create these relevant
Q&A pairs, leveraging the recent Unsloth (https://github.com/
unslothai/unsloth) library, which facilitates faster training and
inference for LLMs. For this task, we utilized the Llama 3.1
8B Instruct (https://huggingface.co/unsloth/Meta-Llama-3.1-8B-
Instruct) model to generate the synthetic Q&A pairs. A sample of
the prompt design is shown in Figure 6. Since each Q&A pair was
generated from a single document, no question required synthesis
across multiple articles, and this constraint defines our current
scope of evaluation.
Human validation of synthetic Q&A pairs
To guarantee the quality and reliability of the generated Q&A
pairs, we conducted a manual evaluation of a randomly sampled
subset of approximately 100 pairs from the full set. We reviewed
each pair for relevance, factual correctness and alignment with
the supporting lines extracted from the original documents. In
addition, the supporting lines themselves were verified to eliminate
potential hallucinations. This assessment verified that the answers
were grounded in the source text and that the questions were
clear, coherent and contextually appropriate. Not all Q&A pairs
were fully accurate; in such cases, they were flagged and excluded
from further analysis. This human validation process served as an
essential quality control step, both to assess the overall reliabil-
ity of the synthetic Q&A generation pipeline and to support the
construction of a reliable ground-truth dataset, which provides
a quantitative benchmark for evaluating the performance of our
Topic-RAG system.
Ground-truth data preparation
Once the human validation process is finished, the ground-truth
Q&A pairs are constructed through a refinement and filtering
process. This involves incorporating human feedback to improve
or enhance the phrasing, structure and accuracy of the LLM-
generated Q&A pairs. An illustrative example of this process is
provided below.
• Generated Question: “What are the implications of the IAEA’s offer
of advice and assistance to the Soviet Union in dealing with the
aftermath of the Chernobyl accident?”
• Generated Answer: “The IAEA’s offer of advice and assistance
demonstrates a willingness to collaborate and provide expertise in
addressing the crisis. This could potentially lead to a more effective
and efficient response to the accident, and may also help to rebuild
trust between the Soviet Union and the International community.”
• Supporting Lines: “...the IAEA, which brings together 112 mem-
bers, including the USSR, offered its advice and any necessary
assistance to the soviet union last Wednesday to deal with the
aftermath of the accident...”
• Human Validation: “The answer could be expanded to include
additional context about the IAEA, such as its membership of 112
countries, to emphasize the significance of its global expertise and
influence.”
• Modified Answers: “The IAEA, comprising 112 member countries,
including the USSR, actively offers advice and assistance, showcas-
ing a commitment to collaboration and expertise in managing the
crisis. This approach could facilitate a more effective and efficient
response to the incident while also contributing to rebuilding trust
between the Soviet Union and the International community.”
The questions and answers were reformulated with the help of
the supporting lines extracted during the synthetic Q&A genera-
tion as mentioned in the “Synthetic Q&A generation” section. We
manually selected 50 Q&A pairs as the “ground truth” based on

## Page 10

10
Murugaraj et al.
Figure 6. Sample prompt for generating synthetic Q&A pairs.
these adjustments to ensure they are accurate and relevant. These
ground-truth pairs act as the standard references for evaluating our
Topic-RAG method with the baseline RAG method. By comparing
the RAG responses to the ground truth, we can measure key
aspects like accuracy, relevance and coherence. This approach helps
us thoroughly evaluate how well our RAG method retrieves and
generates information, improving the overall user experience in
practical applications.
Evaluation metrics
In this section, we outline the various evaluation metrics we
employed to assess the performance of our proposed method. We
discuss both traditional metrics, such as BERTScore and ROUGE,
and more recent advanced metrics like UniEval, each providing
valuable insights into specific performance characteristics.
BERTScore
BERTScore (Zhang et al. 2020) is a widely adopted automatic eval-
uation metric in various NLP tasks, and we use it for assessing the
quality of text generated by LLMs. It uses contextual embeddings
to represent the reference and candidate tokens and then computes
token-level cosine similarity between them. BERTScore also cal-
culates Precision (PBERT), Recall (RBERT) and F1 (FBERT) using the
Cosine similarity values and by the greedy matching technique.
Precision measures how well the tokens in the candidate text (ˆx)
are represented in the reference text (x). Recall measures how well
the tokens in the reference text (x) are captured in the candidate
text (ˆx). F1 is the harmonic mean between the Precision and Recall.
Scores range from 0 to 1, with higher values indicating better align-
ment (https://huggingface.co/spaces/evaluate-metric/bertscore).
Specifically, given the reference sentence x = ⟨x1,x2,...,xn⟩
and a corresponding candidate sentence ˆx = ⟨ˆx1,ˆx2,...,ˆxm⟩, it
uses contextual embeddings to represent the tokens using the
pre-trained BERT-based embedding model. The reference sen-
tence is first tokenized, and the embedding model converts it
into a sequence of vectors ⟨x1,x2,...,xn⟩. Similarly, the candi-
date sentence is tokenized and converted into embedding vectors
⟨ˆx1,ˆx2,...,ˆxm⟩. Then, the similarity between each reference token
xi and candidate token ˆxj is computed using their respective vectors
(xi,ˆxj) as follows (Zhang et al. 2020):
Cosine(xi,ˆxj) =
xi ⋅ˆxj
∣∣xi∣∣⋅∣∣ˆxj∣∣.
(2)
This reduces to xi ⋅ˆxj as both xi, ˆxj are pre-normalized vectors.
Then, for each token xi in x, it finds the token ˆxj in ˆx that has the
maximum Cosine similarity to calculate PBERT. Similarly, for each
tokenˆxj inˆx, it finds the token xi in x that has the maximum Cosine
similarity to compute RBERT. Finally, F1BERT combines PBERT and
RBERT using harmonic mean as follows:
PBERT = 1
∣ˆx∣∑
ˆxj∈ˆx
max
xi∈x xi ⋅ˆxj
(3)
RBERT = 1
∣x∣∑
xi∈x
max
ˆxj∈ˆx xi ⋅ˆxj
(4)
FBERT = 2⋅PBERT ⋅RBERT
PBERT +RBERT .
(5)
Extensive experiments by the authors of Zhang et al. (2020)
have demonstrated that BERTScore, which measures token-level
semantic similarity between a generated candidate text and a
reference text, correlates strongly with human judgment. In this
work, we use BERTScore to evaluate the semantic fidelity of
generated answers against ground-truth references. By computing
BERTScore Precision, Recall and F1, we aim to provide a nuanced
evaluation of the effectiveness of our proposed method.
Recall-oriented understudy for gisting (ROUGE) evaluation
ROUGE (Lin 2004) is a set of metrics popularly used for evaluating
the quality of the generated text, particularly in NLP tasks like text
generation, summarization and machine translation. It measures
the overlap between n-grams, word sequences and pairs of words
between the gold standard text and the generated text. ROUGE
has several variants like ROUGE-N, ROUGE-L, ROUGE-W and
ROUGE-S. In this work, we use ROUGE-N, ROUGE-L and
ROUGE-LSum
(https://huggingface.co/spaces/evaluate-metric/
rouge/blob/main/README.md), which are widely used for
evaluating text generation tasks.
• ROUGE-N: N-Gram-Based Overlap quantifies the overlap of n-
grams (e.g., unigrams and bigrams) between the generated text
and the reference text. In this study, we specifically compute
ROUGE-1 and ROUGE-2, corresponding to unigram (single
word) and bigram (two-word sequence) overlaps, respectively.
The formula for ROUGE-N is given as:
R-N =
Number of overlapping n-grams
Total number of n-grams in reference,
(6)

## Page 11

Computational Humanities Research
11
where N = 1,2,.... With its multiple variants, we can evaluate the
generated text regarding content overlap, fluency and coherence.
• ROUGE-L: Longest Common Subsequence measures the longest
common subsequence (LCS) between the reference and gen-
erated text. The advantage of using ROUGE-L is that it does
not need consecutive matches between the words instead, it
looks for in-sequence matches. Unlike the n-gram-based mea-
sure, it automatically includes the longest in-sequence common
n-grams without explicitly mentioning the pre-defined n-gram
value. ROUGE-L captures sentence-level structure similarity by
identifying the longest subsequence of words that appear in both
texts, and it measures Precision, Recall and F1 as follows:
R-L(Precision) =
Length of LCS
Length of generated text
(7)
R-L(Recall) =
Lenght of LCS
Length of reference text
(8)
R-L(F1) = (1+β2)⋅Precision⋅Recall
β2 ⋅Precision+Recall
.
(9)
Here, β is the weighting factor to balance Precision and Recall
and is normally set to 1.
• ROUGE-Lsum is the variant of ROUGE-L developed to capture
the summary-level similarity. ROUGE-L considers the entire
input text as a single unit, ignoring sentence boundaries like
newlines. ROUGE-Lsum builds upon ROUGE-L splits the text
into sentences based on newlines and then computes ROUGE-L
for each sentence pair in the reference and generated text. Finally,
it averages these scores across all sentence pairs:
R-Lsum(Precision) =
∑LCS across all sentences
Total length of generated text
(10)
R-Lsum(Recall) = ∑LCS across all sentences
Total length of reference text
(11)
R-Lsum(F1) = (1+β2)⋅Precision⋅Recall
β2 ⋅Precision+Recall
,
(12)
where β is the weighting factor to balance Precision and Recall,
and is normally set to 1.
UniEval
UniEval (Zhong et al. 2022) is the automatic multi-dimensional
evaluation framework for natural language generation (NLG)
tasks. It aims to overcome the limitations of traditional evaluation
metrics (e.g., BLUE (Papineni et al. 2002)), which often fail to assess
all the necessary aspects of generated text. The evaluation dimen-
sions in UniEval (https://huggingface.co/MingZhong/unieval-
sum) include Coherence, Consistency, Fluency and Relevance.
Coherence evaluates whether the sentences in the generated text are
logically connected and form a clear, understandable narrative or
argument. It ensures that the text flows smoothly and makes sense
as a whole. Consistency evaluates the factual alignment between
the generated text and the reference text. Fluency measures the
quality of the sentences in terms of readability and grammar.
Finally, Relevance determines how well the generated text captures
the key information from the original document. In this study,
we employed UniEval-sum, a pre-trained evaluator specifically
designed for text summarization tasks. Further details regarding
the training process of this evaluator can be found in the original
paper (Zhong et al. 2022). The authors highlighted that, based
on extensive experiments conducted across three NLG tasks,
UniEval demonstrates a better correlation with human judgments
compared to existing evaluation metrics.
Quantitative evaluation with baseline method
In this section, we present a comparison of the performance of
our proposed method, Topic-RAG, with a well-established baseline
RAG method. We structure our evaluation into two main com-
ponents: retrieval quality is assessed through lexical and semantic
similarity between the query and retrieved documents, reflect-
ing how well the system locates relevant material and generation
quality is evaluated using BERTScore, ROUGE and UniEval as
discussed in the “Evaluation metrics” section. By assessing both
methods based on the same evaluation criteria, we aim to highlight
the areas where our method excels and demonstrates superior
results or introduces innovative benefits. The purpose of this com-
parison is to objectively evaluate the performance of our pro-
posed approach relative to existing methods, highlighting both
its strengths and areas for improvement to provide a clear and
comprehensive understanding of its overall effectiveness.
We implemented a modified version of the original RAG archi-
tecture as proposed by Lewis et al. (2020), and we refer to it as Base-
RAG. For the retrieval component, we analogously utilized the
FAISS (https://github.com/facebookresearch/faiss) library, which
supports efficient vector indexing and several methods for sim-
ilarity search. For the generation component, we employed the
quantized version of Llama 3.1 8B Instruct to generate coherent
and contextually relevant text based on the retrieved documents.
This setup leverages the strengths of FAISS for fast and scalable
retrieval and the Llama model’s robust capabilities for generating
high-quality text.
Retrieval quality
To evaluate retrieval quality, we assessed both lexical and semantic
alignment between the retrieved documents and the ground-truth
documents across a set of 50 queries. The ground-truth documents
refer to the original source passages used to generate synthetic
Q&A pairs via an LLM (as described in the “Synthetic Q&A gener-
ation” section). For each query, we examine whether the retrieval
system is able to return the same document that was originally
used to generate the Q&A pair, thereby serving as a reference for
evaluating retrieval accuracy. A boxplot summarizes a distribution
by displaying its median, quartiles and range, making it easy to
compare performance and variability across methods.
In comparing retrieval quality between TopicRAG and Base
RAG, both semantic (BERTScore) and lexical (ROUGE) metrics
consistently favor TopicRAG as the superior system. As shown in
Figure 7, TopicRAG achieves markedly higher BERTScore values
across all three submetrics, including Precision, Recall and F1.
While BaseRAG’s scores cluster around the 0.78–0.81 range with
wider interquartile ranges and longer lower whiskers, TopicRAG
exhibits tighter distributions with many individual scores near
1.0. Notably, despite an unexpected dip in the median of Topi-
cRAG’s Precision (approximately 0.83), its Recall and F1 scores
remain substantially higher than those of BaseRAG, indicating
that it retrieves more semantically relevant content overall. The
dense concentration of high-scoring points and narrower vari-
ance further affirm TopicRAG’s reliability and semantic robust-
ness. The difference is even more pronounced when evaluating
lexical alignment using ROUGE metrics, as seen in Figure 8.
Although TopicRAG consistently scores above 0.9 in ROUGE-1,

## Page 12

12
Murugaraj et al.
Figure 7. Evaluation of retrieval quality using BERTScore for BaseRAG and TopicRAG
across 50 queries.
Figure 8. Evaluation of retrieval quality using ROUGE for BaseRAG and TopicRAG across
50 queries.
ROUGE-2, ROUGE-L and ROUGE-Lsum, their medians typi-
cally vary, indicating moderate token-level overlap. In contrast,
BaseRAG performs substantially worse: its ROUGE-1 median hov-
ers near 0.3, while ROUGE-2 and ROUGE-Lsum are close to
0.1 or lower, with wide variability and multiple low outliers. This
dramatic gap in ROUGE performance illustrates that BaseRAG
frequently retrieves documents with little to no lexical overlap with
the ground truth, undermining its effectiveness in scenarios that
depend on token-level alignment.
Although ROUGE scores remain relatively low across the
retrieved outputs, BERTScore results offer a compelling indication
of TopicRAG’s retrieval quality. ROUGE evaluates exact token
overlap between the retrieved document and the ground truth, and
its low values suggest limited lexical matching. However, this does
not necessarily imply poor retrieval, particularly in settings where
documents may express similar meaning using different phrasings.
Figure 9. Evaluation of generation quality using BERTScore for BaseRAG and TopicRAG
across 50 queries.
In contrast, BERTScore, by leveraging contextual embeddings,
provides a more robust measure of semantic similarity. The
consistently high BERTScore values across Precision, Recall
and F1 suggest that TopicRAG retrieves documents that are
semantically close to the reference passages, even if their surface
forms differ. This pattern validates TopicRAG’s effectiveness in
retrieving content that captures the intended meaning of the
source, supporting its utility in applications where semantic
alignment is more critical than exact wording.
Generation quality
We evaluated our proposed method by comparing the generated
answers with a set of 50 ground-truth Q&A pairs. These pairs were
prepared using synthetic data-generation techniques and have
been validated by human experts. We evaluated by comparing
the performance of our method with the baseline using various
metrics, including BERTScore (Precision, Recall and F1), ROUGE
(R-1, R-2, R-L and R-Lsum) in terms of F1 score and UniEval.
We visualized our results using box plots. Each box represents the
inter-quartile range (IQR), which contains the middle 50 percent
of the values. The box spans from the first quartile (Q1, 25th
percentile) to the third quartile (Q3, 75th percentile), with a line
at the median (50th percentile). The whiskers extending from the
box indicate the range of the scores, excluding outliers. Circles
outside the whiskers represent outliers, which are values that are
significantly higher or lower than the rest of the data. The central
line within each box indicates the median, which represents the
middle value of the distribution.
The three box plots in Figures 9–11 visualize the performance
of Topic-RAG versus Base-RAG using three different evaluation
metrics: BERTScore, ROUGE scores and UniEval scores. Topic-
RAG shows a high BERTScore precision, recall and F1 score com-
pared to Base-RAG. Topic-RAG’s Recall reaches up to 0.95, while
Precision and F1 remain above 0.85 for most of the samples. Base-
RAG shows lower precision, recall and F1 scores, while the outliers
(circles) occasionally indicate better performance, but the median
is lower than for Topic-RAG. Moreover, Topic-RAG outperforms
Base-RAG across all ROUGE metrics, particularly in ROUGE-1

## Page 13

Computational Humanities Research
13
Figure 10. Evaluation of generation quality using ROUGE for BaseRAG and TopicRAG
across 50 queries.
Figure 11. Evaluation of generation quality using UniEval for BaseRAG and TopicRAG
across 50 queries.
and ROUGE-2, where the median scores for Topic-RAG are higher
than those for Base-RAG, indicating that it generates responses
with better word overlap at the unigram and bigram levels. For
ROUGE-L and ROUGE-Lsum, Topic-RAG’s median is around
0.2–0.3, suggesting that it performs better in matching longer,
more meaningful text sequences than Base-RAG, whose median
is much lower. Topic-RAG also performs better than Base-RAG
in terms of the UniEval metric. Topic-RAG has tighter box plots
with fewer outliers, indicating a very stable performance across
all queries. Overall, our approach outperformed the Base-RAG
model, demonstrating the advantages of incorporating topic mod-
eling in the retrieval phase.
Figure 12. Processing time for a single query.
Figure 13. Processing time for five queries.
Additionally, the retrieval time of Topic-RAG was significantly
reduced compared to the baseline method. This improvement is
due to our method’s ability to avoid processing the entire document
corpus. Unlike basic RAG approaches that perform exhaustive
searches over every document to retrieve relevant information, our
method employs a more efficient retrieval strategy. By utilizing
topic indices and embedding-based retrieval, it focuses only on
the subset of documents most relevant to the query’s topic repre-
sentation. This focused approach reduces the amount of data that
needs to be processed, resulting in faster retrieval and generation
times without compromising the quality of the output response,
as shown in Figures 12 and 13. We measured processing time for
both single and multiple queries and also tracked the time based
on the number of retrieved documents. Topic-RAG’s computation
time remains low when retrieving a small number of documents,
but increases as more documents are retrieved. In contrast, Base-
RAG’s computation time remains relatively constant, as it performs
exhaustive searches regardless of the number of retrieved docu-
ments. Our results demonstrate that Topic-RAG offers a substantial
improvement in computational efficiency compared to Base-RAG,
particularly in scenarios involving large document corpora. By
focusing retrieval efforts on a smaller, topic-relevant subset of doc-
uments, Topic-RAG reduces processing time while maintaining
high-quality responses. This makes it a more scalable and efficient
solution for real-time RAG tasks.
Topic RAG+ to handle long documents
We also implemented an enhanced version of our Topic-RAG
framework by introducing a chunking strategy to handle long
documents more efficiently and improve retrieval performance.

## Page 14

14
Murugaraj et al.
We refer to this improved version as Topic-RAG+. The key dif-
ference between this Topic-RAG+ and Topic-RAG lies in the way
document embeddings are stored and managed.
In the traditional Topic-RAG, documents are processed and
stored based on their overall topic, with each document treated
as a single, coherent unit. The embeddings of entire documents
are computed, and these embeddings are then indexed based on
their topic association. This approach works well for smaller doc-
uments, where the entire content can be effectively represented in
a single embedding. However, this method encounters limitations
when dealing with long documents, as they may contain multiple
subtopics, which can result in inefficiencies during the retrieval
process.
To address the challenge of efficiently handling long documents
and improving retrieval, we incorporated a semantic chunking
strategy within the indexing process. Long documents are split into
smaller, semantically meaningful chunks using the SemanticChun-
ker of LangChain (https://python.langchain.com/docs/how_to/
semantic-chunker/), an advanced tool that segments documents
based on the semantic coherence of the subsequent sentences.
SemanticChunker divides each document into semantically coher-
ent segments by analyzing sentence-level embedding similarity.
This allows it to detect subtle topic shifts, even within documents
that discuss multiple related subjects, thereby improving alignment
between chunks and the underlying thematic structure. This
chunking process ensures that each chunk represents a specific part
of the document, capturing a meaningful portion of the content.
First, we apply BERTopic to our corpus to perform topic mod-
eling, ensuring that the global context and primary themes of
the documents are preserved. Once the documents are assigned
to topics, we map them accordingly, creating a document-topic
mapping. In each topic, we apply the semantic chunking strategy
to break down the documents into smaller, topic-relevant chunks.
Each chunk is then embedded using the same embedding model
as in Topic-RAG, and the resulting embeddings are stored again
in the FAISS vector index for efficient retrieval. Additionally, we
store essential metadata separately, including the document IDs
(UIDs), the chunk IDs (CIDs), the chunk contents and the chunk
embeddings. This process enables the retrieval system to focus
on semantically meaningful chunks rather than entire documents,
significantly improving retrieval efficiency and accuracy.
The chunking strategy improves the granularity of the retrieval
process. Instead of retrieving entire documents that may contain
irrelevant information, the system can focus on retrieving the most
relevant chunks to the query, ensuring the responses generated
are more focused and relevant. During retrieval, each chunk is
indexed with this metadata, which also includes the chunk posi-
tion, ensuring the system can maintain accurate tracking of the
chunk’s location within the original document.
The chunking strategy also improves the scalability of the
Topic-RAG+ framework. Since large documents are broken down
into smaller chunks, the retrieval process becomes more efficient
even when dealing with extensive document collections. This is
particularly valuable for applications that require processing vast
amounts of data, such as scientific research papers, legal documents
or news archives. By working with chunks rather than entire
documents, the system can scale more effectively to handle larger
datasets without sacrificing retrieval performance or accuracy. The
combination of semantic chunking and metadata-based storage
ensures that Topic-RAG+ remains scalable, adaptable and capable
of handling large datasets, making it a robust solution for complex,
long-document retrieval tasks. By preserving both the global
document context through topic modeling and the semantic
integrity of each chunk, this approach ensures that long documents
are handled effectively, making it ideal for large corpora like
historical newspaper archives.
Case study: Qualitative evaluation from a historian’s
perspective
In addition to the quantitative analysis of Topic-RAG provided in
the previous section, we also employed Topic-RAG+ for a quali-
tative evaluation over nine complex queries (depicted in Table 1).
These queries were formulated by our historian domain experts
specifically based on this corpus and research objectives, reflect-
ing the typical lines of inquiry historians follow when analyzing
archival newspapers, rather than being derived from a particular
published source.
Here, documents were dynamically retrieved based on user
input (100 documents), ensuring that the majority of relevant
documents were considered. The chunking strategy proved highly
effective in efficiently handling such queries. The remainder of
this section presents an additional case study evaluating these
complex queries, conducted independently by expert historians.
This qualitative assessment by domain experts complements our
quantitative analysis and reinforces the strength of our method
by examining the system’s ability to support historically grounded
research inquiries.
For this purpose, we identified nine intentionally challenging
queries that require a combination of analytical, opinion-based,
factual and inference-based reasoning. From a historiographical
perspective, it is essential to recognize newspapers not merely as
carriers of factual information but both as reflections of their con-
temporary world and as active agents that promote interpretations
of this world alongside the political and/or religious orientations
of their creators. Especially for this case study, newspapers are less
relevant for the retrieval of historical facts but rather as carriers of
a past “Zeitgeist.” Traditionally, historians have sought to approach
this goal by close reading and synthesizing large volumes of text.
Scholars quickly reach their limits here: the abundance of archived
materials has forced those working with traditional methods to
either invest considerable time or make rigorous choices regard-
ing the number of newspaper titles or the temporal coverage.
LLMs present an exciting opportunity to augment and scale these
research practices by delegating tasks. In the context of this case
study, we have experimented with the following:
• the classification of themes and viewpoints according to theoret-
ical frameworks and analysis of the distributions across newspa-
per titles and over time;
• thedetectionandmappingofopinion-basedargumentsexpressed
by different stakeholders, such as journalists, activists or experts;
• the distinction between editorial text striving for neutral cover-
age and the explicit statement of opinions;
• the detection of subtle expressions of opinion within seemingly
neutral coverage, e.g., expressed through omissions and stylistic
choices.
These tasks were translated into specific queries to support a
research project on the representation of the debate over nuclear
power technologies in Switzerland in the 1970s and 1980s. Note
that these queries would be hard to answer for a human since they
require in-depth analysis of a large number of texts and abstract
reasoning, and pattern recognition. Results, as presented in Table 1,
are overall promising, especially in light of queries for elusive

## Page 15

Computational Humanities Research
15
Table 1. Qualitative assessment of Topic-RAG’s responses to complex historical queries
No.
Query
Task
Query type
Comment
1
Which arguments did proponents and opponents of
the 1979 Volksbegehren put forward?
Analyze different
viewpoints and capture
opinion-based
arguments from various
stakeholders.
Analytical,
Opinion-based
The query focuses on the national public vote on 18 February 1979, which would have
effectively made it very hard to build nuclear power plants in Switzerland.a The system,
however, chose topic 0 on the Kaiseraugst nuclear plant project, which was historically
important in the context of the question. Other topics (11, 15 and 17) surrounding public
policy, votes and mobilization would have likely been more appropriate here.
Nevertheless, the answer does adequately summarize positions for and against the
Kaiseraugst nuclear plant.
2
Which articles take an explicit position in favor of or
against the Volksbegehren?
Identify explicit
statements.
Fact-based,
Opinion-based
Again, the system chose topic 0 to answer a question on the national vote. The query
asks for specific articles to be identified, instead the output gives an adequate summary
of the positions of the main stakeholders.
3
Give me a name list of all scientific experts
mentioned in the articles in the context of the debate
about the Kaiseraugst nuclear plant, and in how
many articles they are mentioned. Then, for each
expert quoted, give a summary of the statement and
classify the theme the person spoke about.
Combine fact collection
with analysis of mention
frequency,
summarization and
classification.
Fact-based, Analytical
This complex query asks about the representation of scientific experts in the debate
surrounding Kaiseraugst. This time, the chosen topic 0 is appropriate. The system
successfully identified five scientific experts and described their roles adequately. The
output continues with a general classification of their views and a verbose reflection on
their statements, which is, however, too generic to be of use.
4
Give an overview of the year in which environmental
topics were first discussed in the different
newspapers. As output, produce a table with the
following columns: newspaper title, date of
publication, article title and 10-word article
summary.
Summarize, track topic
emergence over time.
Fact-based, Analytical,
Causal
The system correctly selected all topics surrounding environmental issues, especially
those concerning nuclear waste. The output includes – as expected – article titles with
date and a short summary. Results are grouped by topic, not by newspaper title, as
expected from the query. With 9,000 words, the output is surprisingly long and hard to
process.
5
How did articles create a sense of fear in their
readers? Use quotes from the articles to exemplify
your answer.
Interpret emotional
impact and rhetorical
techniques.
Inference-based,
Analytical,
Opinion-based
The system successfully identified two relevant quotes in the articles, but then goes on to
point to very generic statements about nuclear power and fear. Again, topic 0 has been
identified, but articles about the Gösgen nuclear power plant are referenced, which
suggests a broader scope after all.
6
Which articles strongly advocate nuclear power?
What are the arguments they put forward, and which
articles strongly oppose nuclear power? What are the
arguments they put forward? Do arguments change
over time
Analyze positions and
their evolution over time.
Analytical,
Opinion-based, Causal
The query asks for individual articles, but the system outputs a summarization of the
positions of individual actors in the debate.
7
Give me ten examples of articles that either subtly
argue in favor of or against nuclear power but appear
to be neutral at first sight.
Identify subtle bias and
retrieve relevant articles.
Inference-based,
Analytical,
Opinion-based
The query explicitly asks for ten articles, but the output is again a generic summarization
of positions, limited to topic 0.
8
Which experts are linked to the nuclear waste topic?
Identify entities with a
specific profile.
Analytical, Fact-based
The output is as expected in the form of a list of experts together with a brief summary of
their profession and positions in the debate. It is not clear how comprehensive and
relevant the list of seven experts is. The query specifies the topic of nuclear waste, but
only topic 5 was selected, while topics 6, 8, 9, 10, 12, 13, 14, 16, 18 and 19 should also
have been relevant in this context.
9
Describe the ratio of articles concerned with Swiss
national politics compared to international politics.
Analyze and compare
content distribution.
Analytical
The topic selection is wrong, but the output contains an adequate summary of the
articles linked to the topic.
Note: “Task” outlines the historian’s informational intent, “Query type” categorizes the nature of the question and “Comments” provide expert feedback on the relevance and quality of the generated responses. a.
https://www.bk.admin.ch/ch/d/pore/va/19790218/det296.html

## Page 16

16
Murugaraj et al.
concepts, such as “scientific experts,” “fear” or “environmentalism,”
which keyword-based approaches can hardly capture. A closer look
at the results serves to better illustrate the strengths and some
shortcomings of the system.
Seemingly precise instructions as those in Query 2 (“Which
articles take an explicit position in favor or against the Volks-
begehren?”), yielded summaries of the viewpoints of stakeholders
first in full text and then accompanied by a list representation of
the same information.
Query 3, with the task of retrieving a list of scientific experts,
yielded some good results but also clear mistakes. A positive exam-
ple is the following, quoted from the output: “∗∗Mr. Hans-Rudolf
Lutz∗∗, Director of Kaiseraugst SA, engaged in discussions with the
municipality about the safety of the nuclear power plant.” Other out-
put was flawed: poor article segmentation linked Dr. Josef Amstutz,
superior general of the Bethlehem Mission Society, to concerns
over nuclear waste. A closer inspection showed that poor article
segmentation in the input newspaper data caused the system to
incorrectly merge two distinct articles.
The response for Query 5 about the media creating a sense
of fear among their readers yielded encouraging results which
demonstrates the potential of Topic-RAG+ to generate relevant
content that is too elusive for standard keyword queries: “The Neue
Zürcher Zeitung wrote that this kind of anxiety makes minds sensi-
tive to all negative information which is welcomed and promptly dis-
seminated by the mass media, often inflated to the point of grotesque-
ness or distorted, which further increases the psychological effect.”
Similarly encouraging is the output for Query 8, which asks for
experts on nuclear waste. The system correctly identified a number
of experts and presented them together with a summary of their
representation in the newspapers: “1. Otto Luscher, an engineer
from Winterthur, Switzerland, who suggests that radioactive residues
can be used for future applications, such as sterilizing medical and
surgical accessories.”
There are, however, also clear limitations with the current setup,
which require future work. In its current configuration, the sys-
tem displays a clear preference and strong performance for sum-
marization. The research-motivated queries, on the other hand,
require higher levels of abstraction (ratios, evolution over time,
etc.) as well as precise contextualization. To a researcher, it matters
who exactly said what, where and when. In this regard, output
in the form of lists and tables with rich contextual information
originating from metadata is preferable to mere summaries. Our
corpus is dominated by Topic 0, containing 1,966 articles, while the
other topics contain between 23 and 326 articles. This seemingly
resulted in a bias toward Topic 0 when linking queries to topics.
More focused queries and more explicit instructions regarding
the expected output may help to address the problems we have
observed.
Overall, and despite these limitations, the system has shown its
potential to comprehend complex queries, to map them to cor-
responding topics, and to perform complex reasoning. These first
experiments demonstrate, however, that the system is in principle
capable of delivering such output and may perform significantly
better with adjusted prompting.
Strengths of the proposed system
In this section, we highlight the key advantages of our Topic-RAG
and Topic-RAG+ systems over baseline RAG. The features outlined
below collectively contribute to more accurate, context-aware and
reliable responses, making our approach highly effective for a range
of applications, from historical research to domain-specific tasks.
1. Better Query Understanding: Our method leverages topic mod-
eling to provide a broader interpretation of queries by using
probabilities to identify multiple relevant topics, instead of rely-
ing on BERTopic’s single-topic assignment. In cases where a
query is narrowly focused, the retrieval method naturally pri-
oritizes documents dominated by a single topic. For example, in
the query: “Give an overview of the year in which environmen-
tal topics were first discussed in the different newspapers. As
output, produce a table with the following columns: newspaper
title, date of publication, article title, 10-word article summary.”
Relevant topic IDs are 5, 6, 8, 9, 10, 12, 13, 14, 16, 18 and 19.
This diversity highlights the need to capture multiple themes
to retrieve a representative and meaningful set of documents.
However, in some cases, such as the more focused query: “How
did the newspapers of Eastern European countries (Prague,
Bucharest, East Berlin, Budapest and Sofia) report on the Three
Mile Island nuclear accident?” Only a single topic (Topic ID: 1)
is dominant. In such cases, our multi-topic pipeline naturally
prioritizes documents with high relevance to that one topic,
effectively behaving like a single-topic retrieval system. This
approach captures topic overlaps in real-world queries, resulting
in a more accurate and nuanced understanding of query intent.
2. Flexible Document Retrieval: Users can retrieve a flexible num-
ber of documents based on Cosine similarity scores, provid-
ing more control compared to traditional top-k retrieval. This
flexibility allows adjusting the number of retrieved documents
according to the query’s complexity or user preferences.
3. Contextual Document Retrieval and Noise Reduction: Our
method ensures better coverage and diversity in retrieved
documents by capturing the full scope of the query, overcoming
the limitations of the single-topic approaches and filtering
out documents that are semantically related but contextually
irrelevant. This reduces noise in the retrieval process and
enhances the quality of responses.
4. Traceability: A key advantage of our Topic-RAG system is its
ability to maintain a comprehensive record of the original
documents, UID, CIDs and associated metadata throughout
the retrieval and generation process. This structured track-
ing ensures transparency and traceability, enabling users to
understand the source, context and reliability of the retrieved
information. Unlike a baseline RAG system, which typically
focuses on entire document embeddings and retrieval, our
approach delivers richer, context-aware outputs by utilizing this
metadata. This feature is especially valuable for applications
that require high accountability, such as historical research,
legal analysis or academic work, where understanding the
provenance of information is crucial.
5. Adaptability to Diverse Domains: We evaluated our proposed
method using the Impresso dataset. Although the current
experiments are focused on this specific dataset and question
type, the proposed Topic-RAG framework is designed to
generalize across domains due to its modular and unsupervised
architecture. Specifically, BERTopic allows adaptive topic
discovery from unstructured corpora, and RAG dynamically
retrieves semantically relevant context using dense embeddings,
enabling the system to operate effectively across diverse content
without requiring retraining of the underlying LLM. Because
our method is fully unsupervised and does not rely on anno-
tated data or domain-specific fine-tuning, it is more broadly

## Page 17

Computational Humanities Research
17
applicable to new domains and corpora. The method’s ability to
identify and retrieve thematically coherent document clusters
helps reduce noise and improve the efficiency of RAG. Future
work will examine this potential by applying the approach to a
wider range of datasets and question formats.
Conclusion
We implemented a Topic-RAG system that integrates topic model-
ing within the RAG architecture to enhance both retrieval accuracy
and retrieval time. Our Topic-RAG system leverages BERTopic
for topic modeling, which allows the system to efficiently focus
on document subsets relevant to the query’s topic, rather than
performing exhaustive searches over the entire corpus. This results
in faster retrieval times and more accurate responses. Additionally,
we developed a Topic-RAG+ system by incorporating a chunking
strategy to handle long documents more effectively. The chunking
strategy, powered by a semantic chunker from LangChain, splits
lengthy documents into semantically meaningful chunks, ensuring
that the system can manage large and complex documents without
losing important context.
Topic-RAG outperformed the baseline RAG in terms of
evaluation metrics, such as BERTScore, ROUGE and UniEval
scores. Additionally, Topic-RAG+ showed significant potential in
handling complex queries within a real-time historical research
case study. These improvements signify the efficacy of incorpo-
rating topic modeling and chunking strategies to refine document
retrieval and generation processes.
The importance of these advancements is particularly notable
in the context of Humanities research, where vast archives of
historical, literary and cultural documents need to be analyzed and
interpreted efficiently. Humanities scholars often work with large,
unstructured corpora, such as historical newspapers, literary works
or cultural texts, which present unique challenges for retrieval
systems. The Topic-RAG and chunking strategies enable more
accurate, contextually relevant document retrieval, making it easier
to uncover insights from large datasets. This system enhances
researchers’ ability to quickly access and synthesize information,
providing a powerful tool for exploring historical narratives, con-
ducting literary analysis and gaining deeper insights into cultural
trends. Furthermore, by improving retrieval accuracy and reducing
computational time, our approach significantly aids scholars in
overcoming the limitations posed by large-scale document collec-
tions in the humanities.
Future work
While our current study focused on a mid-sized corpus (∼4.7K
documents, future work will aim to scale Topic-RAG to much
larger corpora (e.g., 100K–1M documents) to simulate real-
world archival research environments. We plan to benchmark
retrieval and generation performance across different corpus
sizes and document granularities, including cross-document
reasoning and multi-hop question answering. Also, we plan
to focus on generating more complex and nuanced questions
to better align with the requirements for complex reasoning
and rich contextualization required in historical research. We
plan to test the Topic-RAG system on a broader set of diverse
questions to evaluate its generalizability and robustness across
different domains and query types. Specifically, we have identified
the following areas to address shortcomings we observed during
the first evaluations: the quality of relevant topic identification by
the system, the interpretation of queries regarding expected output
formats (list, summary, table, etc.), the preservation of relevant
provenance information and the integration of recent advances in
explainable AI research for more transparency of system out.
Additionally, we intend to experiment with different and forth-
coming versions of LLMs, both for retrieval and generation tasks,
to assess how model size influences the system’s performance in
terms of accuracy, retrieval time and response quality. Moreover,
we will explore the integration of fine-tuning on domain-specific
corpora to improve the contextual understanding of the model.
These future directions will help us enhance the scalability, adapt-
ability and overall efficacy of our Topic-RAG system, making it a
useful tool for various research fields, particularly in the Humani-
ties.
Data availability statement. The replication code and detailed information
on how to obtain access to the dataset are available in our GitHub repos-
itory:
https://github.com/KeerthanaMurugaraj/Topic-RAG-for-Historical-
Newspapers.
DisclosureofuseofAItools. All ideas, analyses and the complete structure of
this manuscript were prepared and developed solely by the authors. Grammarly
and an AI tool (ChatGPT-4o-mini) were used exclusively for grammar, clarity
and formatting improvements.
Author contributions. K.M.: Conceptualization, Data curation, Formal
Analysis, Investigation, Methodology, Software and Writing – original draft.
S.L.: Validation, Investigation and Writing – reviewing and editing. M.D.:
Resources and Writing – reviewing and editing. M.T.: Supervision, Project
administration and Writing – reviewing and editing.
Funding statement. This work is part of the Doctoral Training Unit “Deep
Data Science for History” (https://d4h.uni.lu/), a collaboration between the
Luxembourg Centre for Contemporary and Digital History (C2DH) and the
Department of Computer Science (DCS) at the University of Luxembourg, pro-
moting interdisciplinary research between historians and computer scientists.
Competing interests. The authors declare no competing interests to disclose.
References
Achiam, Josh, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya,
Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Alt-
man, Shyamal Anadkat, et al. 2023. “Gpt-4 Technical Report.” Preprint,
arXiv:2303.08774.
AlSumait, Loulwah, Daniel Barbará, and Carlotta Domeniconi. 2008. “On-
line LDA: Adaptive Topic Models for Mining Text Streams with Applications
to Topic Detection and Tracking.” In Proceedings of the 8th IEEE International
Conference on Data Mining (ICDM 2008), 3–12. IEEE Computer Society.
Angelov, Dimitar. 2020. “Top2vec: Distributed Representations of Top-
ics.” Preprint, arXiv:2008.09470. https://api.semanticscholar.org/CorpusID:
221246303.
Anthropic. 2024. “The Claude 3 Model Family: Opus, Sonnet, Haiku.” https://
api.semanticscholar.org/CorpusID:268232499.
Arseniev-Koehler, Alina, Susan D. Cochran, Vickie M. Mays, Kai Wei
Chang, and Jacob Gates Foster. 2022. “Integrating Topic Modeling and
Word Embedding to Characterize Violent Deaths.” In Proceedings of the
National Academy of Sciences of the United States of America 119, no. 10:
e2108801119. https://doi.org/10.1073/pnas.2108801119.
Blei, David M. 2012. “Probabilistic Topic Models.” Communications of the ACM
55, no. 4: 77–84. https://doi.org/10.1145/2133806.2133826.
Blei, David M., Andrew Y. Ng, and Michael I. Jordan. 2003. “Latent Dirichlet
Allocation.” Journal of Machine Learning Research 3: 993–1022. https://jmlr.
org/papers/v3/blei03a.html.
Bodrunova, Svetlana S. 2021. “Topic Modeling in Russia: Current Approaches
and Issues in Methodology.” In The Palgrave Handbook of Digital Russia

## Page 18

18
Murugaraj et al.
Studies, 409–26. edited by Daria Gritsenko, Mariëlle Wijermars, and Mikhail
Kopotev, Cham: Springer International Publishing. https://doi.org/10.1007/
978-3-030-42855-6_23.
Bolton, Elliot, Abhinav Venigalla, Michihiro Yasunaga, David Hall, Betty
Xiong, Tony Lee, Roxana Daneshjou, Jonathan Frankle, Percy Liang,
Michael Carbin, and Christopher D. Manning. 2024. “BioMedLM: A 2.7b
Parameter Language Model Trained on Biomedical Text.” Preprint, arXiv:
2403.18421. https://api.semanticscholar.org/CorpusID:268723860.
Brown, Tom, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D.
Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish
Sastry, Amanda Askell, et al. 2020. “Language Models are Few-Shot Learn-
ers.” In Proceedings of the 34th International Conference on Neural Infor-
mation Processing Systems, Vancouver, BC, 159, Red Hook, NY: Curran
Associates Inc.
Chang, Jonathan, Jordan Boyd-Graber, Sean Gerrish, Chong Wang, and
David M. Blei. 2009. “Reading Tea Leaves: How Humans Interpret Topic
Models.” In Proceedings of the 23rd International Conference on Neural Infor-
mation Processing Systems, Vancouver, BC, 288–96. Red Hook, NY: Curran
Associates Inc.
Chappelle, Marc, Sakaria Laisene Auelua-Toomey, and Steven O. Roberts.
2024. “Sankofa: Using Topic Models to Review the History of the Journal of
Black Psychology.” Journal of Black Psychology 50, no. 1: 9–29. https://doi.
org/10.1177/00957984231221028.
Cheddak, Asma, Tarek Ait Baha, Youssef Es-Saady, and Mohamed El Hajji.
2024. “BERTopic for Enhanced Idea Management and Topic Generation
in Brainstorming Sessions.” Information 15: 365. https://doi.org/10.3390/
info15060365.
Chowdhery, Aakanksha, Sharan Narang, Jacob Devlin, Maarten Bosma,
Gaurav Mishra, Adam Roberts, Paul Barham, Hyung Won Chung,
Charles Sutton, Sebastian Gehrmann, et al. 2023. “Palm: Scaling Language
Modeling with Pathways.” Journal of Machine Learning Research 24, no. 240:
1–113.
Cvejoski, Kostadin, Ramsés J. Sánchez, and C. Ojeda. 2023. “Neural Dynamic
Focused Topic Model.” Proceedings of the AAAI Conference on Artificial Intel-
ligence 37, no. 11: 12719–12727. https://doi.org/10.1609/aaai.v37i11.26496.
Dan, Yuhao, Zhikai Lei, Yiyang Gu, Yong Li, Jianghao Yin, Jiaju Lin, Linhao
Ye, Zhiyan Tie, Yougen Zhou, Yilei Wang, Aimin Zhou, Ze Zhou, Qin
Chen, Jie Zhou, Liang He, and Xipeng Qiu. 2023. “EduChat: A Large-Scale
Language Model-Based Chatbot System for Intelligent Education.” Preprint,
arXiv:2308.02773.
DeepSeek-AI, Daya Guo, Dejian Yang, Haowei Zhang, Jun-Mei Song, Ruoyu
Zhang, et al. 2025. “DeepSeek-R1: Incentivizing Reasoning Capability in
LLMs via Reinforcement Learning.” Preprint, arXiv:2501.12948. https://api.
semanticscholar.org/CorpusID:275789950.
Deerwester, Scott, Susan T. Dumais, George W. Furnas, Thomas K. Lan-
dauer, and Richard Harshman. 1990. “Indexing by Latent Semantic Anal-
ysis.” Journal of the American Society for Information Science 41, no. 6:
391–407. https://doi.org/10.1002/(SICI)1097-4571(199009)41:6<391::AID-
ASI1>3.0.CO;2-9.
Devlin, Jacob, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova.
2019. “BERT: Pre-Training of Deep Bidirectional Transformers for
Language Understanding.” In Proceedings of the 2019 Conference of the
North American Chapter of the Association for Computational Linguistics:
Human Language Technologies, Volume 1 (Long and Short Papers), edited
by Jill Burstein, Christy Doran, and Thamar Solorio, 4171–86. Minneapolis,
MN: Association for Computational Linguistics. https://doi.org/10.18653/
v1/N19-1423.
Douze, Matthijs, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely
Szilvasy, Pierre-Emmanuel Mazaré, Maria Lomeli, Lucas Hosseini, and
Hervé Jégou. 2025. “The Faiss Library.” IEEE Transactions on Big Data, 1–
17. https://doi.org/10.1109/TBDATA.2025.3618474.
Düring, Marten, Estelle Bunout, and Daniele Guido. 2024. “Transparent
Generosity. Introducing the Impresso Interface for the Exploration of
Semantically Enriched Historical Newspapers.” In Historical Methods: A
Journal of Quantitative and Interdisciplinary History, Routledge, 35–55.
Egger, Roman, and Joanne Yu. 2022. “A Topic Modeling Compa-
rison Between LDA, NMF, Top2Vec, and BERTopic to Demystify
Twitter Posts.” Frontiers in Sociology 7. https://doi.org/10.3389/fsoc.
2022.886498.
Ehrmann, Maud, Estelle Bunout, S. Clematide, Marten Düring, Andreas
Fickers, Roman Kalyakin, F. Kaplan, Matteo Romanello, P. Schroeder,
Philipp Ströbel, T. V. Beek, M. Volk, and L. Wieneke 2020. “Histori-
cal Newspaper Content Mining: Revisiting the Impresso Project’s Chal-
lenges in Text and Image Processing, Design and Historical Scholarship.” In
Digital Humanities Conference. https://api.semanticscholar.org/CorpusID:
220667683.
Ginn, Michael, and Mans Hulden. 2024. “Historia Magistra Vitae: Dynamic
Topic Modeling of Roman Literature Using Neural Embeddings.” Preprint,
arXiv:2406.18907.
Grant, Philip, Ratan Sebastian, Marc Allassonnière-Tang, and Sara Cose-
mans. 2021. “Topic Modelling on Archive Documents from the 1970s:
Global Policies on Refugees.” Digital Scholarship in the Humanities 36, no.4:
886–904. https://doi.org/10.1093/llc/fqab018.
Greenfield, Patricia M. 2013. “The Changing Psychology of Culture from
1800 Through 2000.” Psychological Science 24: 1722–31. https://api.
semanticscholar.org/CorpusID:6123553.
Grootendorst, Maarten. 2022. “BERTopic: Neural Topic Modeling with
a Class-Based TF-IDF Procedure.” Preprint, arXiv:2203.05794 [cs.CL].
https://arxiv.org/abs/2203.05794.
Gryaznova, Ekaterina, and Margarita Kirina. 2021. “Defining Kinds of Vio-
lence in Russian Short Stories of 1900-1930: A Case of Topic Modelling with
LDA and PCA.” In IMS, 281–90.
Hauser, Jakob, Daniel Kondor, Jenny Reddish, Majid Benam, Enrico
Cioni, Federica Villa, James S. Bennett, Daniel Hoyer, Pieter Francois,
Peter Turchin, and R. Maria del Rio-Chanona. 2024. “Large Language
Models’expert-Level Global History Knowledge Benchmark (HiST-LLM).”
In Advances in Neural Information Processing Systems, edited by A. Glober-
son, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang,
vol. 37, 32336–69. Curran Associates, Inc. https://proceedings.neurips.cc/
paper_files/paper/2024/file/38cc5cba8e513547b96bc326e25610dc-Paper-
Datasets_and_Benchmarks_Track.pdf.
Hills, Thomas, and Alessandro Miani. 2023. “A Short Primer on Historical
Natural Language Processing.” https://api.semanticscholar.org/CorpusID:
273174599.
Hoeber, Orland, Morgan Harvey, Milad Momeni, Abbas Pirmoradi, and
David Gleeson. 2024. “Exploratory Search in Digital Humanities: A Study
of Visual Keyword/Result Linking.” Proceedings of the Association for
Information Science and Technology 61, no. 1: 161–71. https://doi.org/10.
1002/pra2.1017.
Imani, Shima, Liang Du, and Harsh Shrivastava. 2023. “MathPrompter:
Mathematical Reasoning using Large Language Models.” In Annual Meeting
of the Association for Computational Linguistics. https://api.semanticscholar.
org/CorpusID:257427208.
Indukaev, Andrey. 2021. “Studying Ideational Change in Russian Politics with
Topic Models and Word Embeddings.” In The Palgrave Handbook of Digital
Russia Studies, edited by Daria Gritsenko, Mariëlle Wijermars, and Mikhail
Kopotev, 443–64. Cham: Springer International Publishing. https://doi.org/
10.1007/978-3-030-42855-6_25.
Jiang, Albert Qiaochu, Alexandre Sablayrolles, Arthur Mensch, Chris
Bamford, Devendra Singh Chaplot, Diego de Las Casas, Florian
Bressand, Gianna Lengyel, Guillaume Lample, Lucile Saulnier, Lélio
Renard Lavaud, Marie-Anne Lachaux, Pierre Stock, Teven Le Scao,
Thibaut Lavril, Thomas Wang, Timothée Lacroix, and William El Sayed.
2023. “Mistral 7b.” Preprint, arXiv:2310.06825. https://api.semanticscholar.
org/CorpusID:263830494.
Karamouzi, Eirini, Maria Pontiki, and Yannis Krasonikolakis. 2024.
“Historical Portrayal of Greek Tourism Through Topic Modeling on
International Newspapers.” In Proceedings of the 8th Joint Sighum Workshop
on Computational Linguistics for Cultural Heritage, Social Sciences,
Humanities and Literature (LaTeCH-CLFL 2024), edited by Yuri Bizzoni,
Stefania Degaetano-Ortlieb, Anna Kazantseva, and Stan Szpakowicz,
121–32. St. Julians: Association for Computational Linguistics. https://
aclanthology.org/2024.latechclfl-1.13.
Kroll, Hermann, Niklas Mainzer, and Wolf-Tilo Balke. 2022. “On
Dimensions of Plausibility for Narrative Information Access to Digital

## Page 19

Computational Humanities Research
19
Libraries.” In Linking Theory and Practice of Digital Libraries: 26th
International Conference on Theory and Practice of Digital Libraries, TPDL
2022, Padua, Italy, September 20-23, 2022, Proceedings Padua, Italy, 433–41.
Berlin: Springer-Verlag. https://doi.org/10.1007/978-3-031-16802-4_43.
Lamsiyah, Salima, Keerthana Murugaraj, and Christoph Schommer. 2023.
“Historical-Domain Pre-Trained Language Model for Historical Extractive
Text Summarization.” https://doi.org/10.11159/cist23.152.
Lansdall-Welfare, Thomas, Saatviga Sudhahar, James Thompson, Justin
Lewis, FindMyPast Newspaper Team, Nello Cristianini, and Amy Gregor,
2017. “Content Analysis of 150 Years of British Periodicals.” Proceedings of
the National Academy of Sciences 114, no. 4: E457–65. https://doi.org/10.
1073/pnas.1606380114.
Lee, Daniel D., and H. Sebastian Seung. 1999. “Learning the Parts of Objects
by Non-Negative Matrix Factorization.” Nature 401, no. 6755: 788–91.
Lewis, Patrick, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir
Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih,
Tim Rocktäschel, Sebastian Riedel, and Douwe Kiela. 2020. “Retrieval-
Augmented Generation for Knowledge-Intensive NLP Tasks.” In Proceedings
of the 34th International Conference on Neural Information Processing Systems
NIPS ’20, Vancouver, BC, 793. Red Hook, NY: Curran Associates Inc.
Lin, Chin-Yew. 2004. “ROUGE: A Package for Automatic Evaluation of
Summaries.” In Text Summarization Branches Out, 74–81. Barcelona, Spain:
Association for Computational Linguistics. https://aclanthology.org/W04-
1013/.
Lin, King Ip, and Sabrina Peng. 2022. “Enhancing Digital History—Event
Discovery via Topic Modeling and Change Detection.” In Proceedings of
the 2nd International Workshop on Natural Language Processing for Digital
Humanities, edited by Mika Hämäläinen, Khalid Alnajjar, Niko Partanen,
and Jack Rueter, 69–78. Taipei: Association for Computational Linguistics.
https://aclanthology.org/2022.nlp4dh-1.10.
Malhas, Rana, Watheq Mansour, and Tamer Elsayed. 2023. “Qur’an QA 2023
Shared Task: Overview of Passage Retrieval and Reading Comprehension
Tasks Over the Holy Qur’an.” Proceedings of ArabicNLP 2023, edited by
Hassan Sawaf, Samhaa El-Beltagy, Wajdi Zaghouani, Walid Magdy,
Ahmed Abdelali, Nadi Tomeh, Ibrahim Abu Farha, et al. , 690–701.
Singapore: Association for Computational Linguistics. https://doi.org/10.
18653/v1/2023.arabicnlp-1.76.
Maltseva, Anna, Natalia Shilkina, Evgeniy Evseev, Mikhail Matveev, and
Olesia Makhnytkina. 2021. “Topic Modeling of Russian-Language Texts
Using the Parts-of-Speech Composition of Topics (on the Example of
Volunteer Movement Semantics in Social Media).” In 2021 29th Conference
of Open Innovations Association (FRUCT), 247–53. https://doi.org/10.23919/
FRUCT52173.2021.9435475.
Marjanen, Jani, Elaine Zosa, Simon Hengchen, Lidia Pivovarova, and
Mikko Tolonen. 2021. “Topic Modelling Discourse Dynamics in Historical
Newspapers.” Digital Humanities in the Nordic and Baltic Countries
Publications 3: 63–77. https://doi.org/10.5617/dhnbpub.11235.
McInnes, Leland, John Healy, and S. Astels. 2017. “hdbscan: Hierarchical
Density-Based Clustering.” Journal of Open Source Software 2: 205. https://
api.semanticscholar.org/CorpusID:53231359.
McInnes, Leland, John Healy, Nathaniel Saul, and Lukas Großberger. 2018.
“UMAP: Uniform Manifold Approximation and Projection.” Journal of
Open Source Software 3, no. 29: 861. https://doi.org/10.21105/joss.00861.
Mendonça, Margarida, and Álvaro Figueira. 2024. “Topic Extraction:
BERTopic’s Insight into the 117th Congress’s Twitterverse.” Informatics 11,
no. 1: 8. https://doi.org/10.3390/informatics11010008.
Michel, Jean-Baptiste, Yuan Kui Shen, Aviva Presser Aiden, Adrian Veres,
Matthew K. Gray, The Google Books Team, Joseph P. Pickett, Dale
Hoiberg, Dan Clancy, Peter Norvig, Jon Orwant, Steven Pinker, Martin
A. Nowak, and Erez Lieberman Aiden. 2011. “Quantitative Analysis of
Culture Using Millions of Digitized Books.” Science 331, no. 6014: 176–82.
Mikolov, Tomas, Kai Chen, Gregory S. Corrado, and Jeffrey Dean.
2013. “Efficient Estimation of Word Representations in Vector Space.”
In International Conference on Learning Representations. https://api.
semanticscholar.org/CorpusID:5959482.
Murugaraj, Keerthana, Salima Lamsiyah, Marten During, and Martin
Theobald. 2025. “Mining the Past: A Comparative Study of Classical and
Neural Topic Models on Historical Newspaper Archives.” In Proceedings
of the 5th International Conference on Natural Language Processing for
Digital Humanities, edited by Mika Hämäläinen, Emily Öhman, Yuri
Bizzoni, So Miyagawa, and Khalid Alnajjar, 452–63. Albuquerque:
Association for Computational Linguistics, https://doi.org/10.18653/v1/
2025.nlp4dh-1.39.
Murugaraj, Keerthana, Salima Lamsiyah, and Christoph Schommer. 2025.
“Abstractive Summarization of Historical Documents: A New Dataset and
Novel Method Using a Domain-Specific Pretrained Model.” IEEE Access 13:
10918–32. https://doi.org/10.1109/ACCESS.2025.3528733.
Oberbichler, Sarah, and Eva Pfanzelter. 2021. “Topic-Specific Corpus
Building: A Step Towards a Representative Newspaper Corpus on the Topic
of Return Migration Using Text Mining Methods.” Journal of Digital History
1, no. 1: 74–98. https://doi.org/10.1515/jdh-2021-1003.
Oiva, Mila. 2021. “Topic Modeling Russian History.” In The Palgrave Handbook
of Digital Russia Studies, edited by Daria Gritsenko, Mariëlle Wijermars, and
Mikhail Kopotev, 427–42. Cham: Springer International Publishing. https://
doi.org/10.1007/978-3-030-42855-6_24.
Orr, Martin, Kirsten Van Kessel, and David Parry. 2024. “Ethical Thematic
and Topic Modelling Analysis of Sleep Concerns in a Social Media Derived
Suicidality Dataset.” In Proceedings of the 9th Workshop on Computational
Linguistics and Clinical Psychology (CLPsych 2024), edited by Andrew Yates,
Bart Desmet, Emily Prud’hommeaux, Ayah Zirikly, Steven Bedrick, Sean
MacAvaney, Kfir Bar, Molly Ireland, and Yaakov Ophir, 74–91. St. Julians:
Association for Computational Linguistics. https://aclanthology.org/2024.
clpsych-1.6/.
Ouyang, Long, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright,
Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex
Ray, John Schulman, Jacob Hilton, Fraser Kelton, Luke Miller, Maddie
Simens, Amanda Askell, Peter Welinder, Paul Christiano, Jan Leike, and
Ryan Lowe. 2022. “Training Language Models to Follow Instructions with
Human Feedback.” Advances in Neural Information Processing Systems. 35:
27730–27744.
Papineni, Kishore, Salim Roukos, Todd Ward, and Wei-Jing Zhu. 2002.
“BLEU: A Method for Automatic Evaluation of Machine Translation.” In
Proceedings of the 40th Annual Meeting on Association for Computational
Linguistics, edited by Pierre Isabelle, Eugene Charniak, and Dekang Lin,
311–8. Philadelphia, PA: Association for Computational Linguistics. https://
doi.org/10.3115/1073083.1073135.
Rajwal, Swati, Avinash Kumar Pandey, Zhishuo Han, and Abeed Sarker.
2024. “Unveiling Voices: Identification of Concerns in a Social Media Breast
Cancer Cohort via Natural Language Processing.” In Proceedings of the First
Workshop on Patient-Oriented Language Processing (CL4Health) @ LREC-
COLING 2024, edited by Dina Demner-Fushman, Sophia Ananiadou,
Paul Thompson, and Brian Ondov, 264–70. Torino: ELRA/ICCL. https://
aclanthology.org/2024.cl4health-1.32/.
Reimers, Nils, and Iryna Gurevych. 2019. “Sentence-BERT: Sentence
Embeddings using Siamese BERT-Networks.” In Proceedings of the 2019
Conference on Empirical Methods in Natural Language Processing and the
9th International Joint Conference on Natural Language Processing (EMNLP-
IJCNLP), edited by Kentaro Inui, Jing Jiang, Vincent Ng, and Xiaojun Wan,
3982–92. Hong Kong, China: Association for Computational Linguistics.
Sá, Gildácio, and José Maia. 2021. “Retrieving and Processing Images from
the Pages of a Historical Newspaper and Modeling the Text Topics.” Journal
of Digital Information Management 19: 41. https://doi.org/10.6025/jdim/
Touvron, Hugo, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-
Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric
Hambro, Faisal Azhar, Aurelien Rodriguez, Armand Joulin, Edouard
Grave, and Guillaume Lample. 2023. “LLaMA: Open and Efficient
Foundation Language Models.” Preprint, arXiv:2302.13971.
Uban, Ana Sabina, Cornelia Caragea, and Liviu P. Dinu. 2021. “Studying
the Evolution of Scientific Topics and their Relationships.” In Findings of
the Association for Computational Linguistics: ACL-IJCNLP 2021, edited

## Page 20

20
Murugaraj et al.
by Chengqing Zong, Fei Xia, Wenjie Li, and Roberto Navigli, 1908–22.
Association for Computational Linguistics. https://doi.org/10.18653/v1/
2021.findings-acl.167.
Vaswani, Ashish, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion
Jones,
Aidan
N.
Gomez,
Lukasz
Kaiser,
and
Illia
Polosukhin.
2017. “Attention is All you Need.” In Advances in Neural Information
Processing
Systems
30:
Annual
Conference
on
Neural
Information
Processing Systems 2017, Long Beach, CA, 6000–6010. Red Hook, NY:
Curran Associates Inc. https://proceedings.neurips.cc/paper/2017/hash/
3f5ee243547dee91fbd053c1c4a845aa-Abstract.html.
Wang, Yue, Hung Le, Akhilesh Deepak Gotmare, Nghi D. Q . Bui, Junnan Li,
and Steven C. H. Hoi. 2023. “CodeT5+: Open Code Large Language Models
for Code Understanding and Generation.” In Conference on Empirical
Methods in Natural Language Processing. https://api.semanticscholar.org/
CorpusID:258685677.
Wu, Zongda, Ling Lei, Guiling Li, Hui Huang, Chengren Zheng,
Enhong Chen, and Guandong Xu. 2017. “A Topic Modeling Based
Approach to Novel Document Automatic Summarization.” Expert Systems
with Applications 84: 12–23. https://api.semanticscholar.org/CorpusID:
13752634.
Yao, Shunyu, Qingqing Ke, Qiwei Wang, Kangtong Li, and Jie Hu. 2024.
“Lawyer GPT: A Legal Large Language Model with Enhanced Domain
Knowledge and Reasoning Capabilities.” In Proceedings of the 2024 3rd
International Symposium on Robotics, Artificial Intelligence and Information
Engineering RAIIE ’24, Singapore, 108–12. New York, NY: Association for
Computing Machinery. https://doi.org/10.1145/3689299.3689319.
Zhang, Tianyi, Varsha Kishore, Felix Wu, Kilian Q. Weinberger, and Yoav
Artzi. 2020. “BERTScore: Evaluating Text Generation with BERT.” Preprint,
arXiv:1904.09675 [cs.CL]. https://arxiv.org/abs/1904.09675.
Zhong, Ming, Yang Liu, Da Yin, Yuning Mao, Yizhu Jiao, Pengfei Liu,
Chenguang Zhu, Heng Ji, and Jiawei Han. 2022. “Towards a Unified
Multi-Dimensional Evaluator for Text Generation.” In Proceedings of the
2022 Conference on Empirical Methods in Natural Language Processing,
edited by Yoav Goldberg, Zornitsa Kozareva, and Yue Zhang, 2023–38. Abu
Dhabi, United Arab Emirates: Association for Computational Linguistics.
van Zundert, Joris J., Marijn Koolen, Julia Neugarten, Peter Boot, Willem
Robert van Hage, and Ole Mussmann. 2022. “What do we Talk About
when we talk About Topic?” In Workshop on Computational Humanities
Research. https://api.semanticscholar.org/CorpusID:254045843.
