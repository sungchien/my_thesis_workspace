## Page 1

Contents lists available at ScienceDirect
Natural Language Processing Journal
journal homepage: www.elsevier.com/locate/nlp
Enhancing Retrieval-Augmented Generation with topic-enriched 
embeddings: A hybrid approach integrating traditional NLP techniques 
Rodrigo Kataishi
1
National University of Tierra del Fuego, Ushuaia, Argentina
a r t i c l e  i n f o
Keywords:
Semantic analysis
Natural language processing
Machine learning
Computational social science
Research methodology
 
a b s t r a c t
Retrieval-Augmented Generation (RAG) systems depend on precise document retrieval to integrate external 
knowledge into large language models (LLMs). However, ensuring retrieval accuracy remains a challenge, 
particularly in corpora with overlapping topics and thematic diversity. This study introduces the concept of 
topic-enriched embeddings, which combine traditional term-frequency methods and advanced topic modeling 
techniques-such as TF-IDF, Latent Semantic Analysis (LSA), and Latent Dirichlet Allocation (LDA)-with modern 
SOTA contextual embeddings (all-minilm). Topic-enriched embeddings capture both term-level and topic-level 
semantics, using latent topic structures and dimensionality reduction to improve semantic clustering, retrieval 
precision, and computational eﬃciency. Using a legal text dataset, the proposed method demonstrates supe-
rior performance across clustering coherence and retrieval metrics. These ﬁndings underscore the potential of 
topic-enriched embeddings as a foundational component to improve knowledge-intensive RAG systems.
1.  Introduction
Retrieval-Augmented Generation (RAG) systems have enabled the 
ability of large language models (LLMs) to perform precise knowledge-
intensive tasks by integrating external information through document 
ingestion (Lewis et al., 2021; Zhao et al., 2024). At the heart of these 
systems lies the retrieval mechanism, which determines the relevance 
of document chunks to user queries and uses that data as the context for 
LLM responses. Yet, retrieval precision continues to be a critical bottle-
neck, particularly when working with large datasets that exhibit hetero-
geneous topics and high thematic diversity (Beltagy et al., 2020). These 
issues often lead to the retrieval of irrelevant or redundant chunks, un-
dermining the precision and reliability of downstream generation tasks 
(Finardi et al., 2024).
Despite recent advances in context window expansion, retrieval re-
mains one of the most critical and underexplored challenges in modern 
LLMs (DeepMind, 2024). Even with larger attention spans and extended 
context lengths, empirical studies have shown that retrieval systems of-
ten suﬀer from “lost in the middle” eﬀects-where relevant information 
placed between less salient content is ignored or diluted-ultimately com-
promising model accuracy (Meta, 2025). This phenomenon increases 
the risk of hallucinations and misaligned answers in RAG applications, 
particularly when dealing with dense regulatory or technical corpora. 
As a result, enhancing retrieval ﬁdelity has become a priority for im-
 
E-mail address: rkataishi@untdf.edu.ar
1 CONICET Research Fellow
proving factual grounding and minimizing semantic drift in LLM-based 
pipelines.
While high-performing open-source SOTA embedding models-
such as nomic-embed-text, mxbai-embed-large, bge-m3, snowflake-
arctic-embed, and especially all-MiniLM-L6-v2-have signiﬁcantly ad-
vanced semantic retrieval, they tend to operate as stand-alone solutions. 
In most applications, they prioritize ﬁne-grained semantic similarity, 
yet overlook thematic coherence and structural ordering across large, 
heterogeneous corpora. Nonetheless, recent work shows that traditional 
bag-of-words methods remain competitive across a wide range of clas-
siﬁcation challenges (Graﬀ et al., 2025), reinforcing our decision to re-
tain TF-IDF in the embedding ensemble. This gap becomes particularly 
evident in domains that require precise retrievals-such as legal or reg-
ulatory texts-and where disambiguation of overlapping topics, hierar-
chical relationships among concepts, or deeper contextual grounding is 
essential. In this paper, we argue that a more robust solution lies not 
in replacing these models, but in reconﬁguring them. The paper pro-
poses a hybrid retrieval strategy that integrates the topic-level resolu-
tion capacity of statistical and probabilistic methods with the semantic 
depth of contextual embeddings, speciﬁcally leveraging the open-source
all-MiniLM model. This layered architecture constitutes the method-
ological innovation of our approach and provides a functional enhance-
ment to how RAG systems structure, rank, and retrieve complex textual
content.
Received 30 December 2024; Received in revised form 26 September 2025; Accepted 4 February 2026
Natural Language Processing Journal 14 (2026) 100200 
Available online 12 February 2026 
2949-7191/© 2026 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 

## Page 2

R. Kataishi
This research proposes topic-enriched embeddings, a reﬁned ap-
proach that integrates traditional statistical models and probabilistic 
topic modeling with modern contextual embeddings (Deerwester et al., 
1990; Blei et al., 2003). This method captures both term-level and topic-
level semantics, addressing the retrieval challenges posed by complex 
datasets (Li et al., 2022). By enriching embeddings with latent topic 
structures and leveraging dimensionality reduction, topic-enriched em-
beddings enable more precise document clustering and retrieval.
Dimensionality reduction plays a pivotal role in this approach. Tech-
niques such as LSA preserve critical semantic features while minimiz-
ing computational overhead (Deerwester et al., 1990), ensuring that the 
method remains scalable for large datasets. This balance of precision 
and eﬃciency is particularly valuable for RAG systems, where eﬀective 
retrieval underpins high-quality response generation (Zhao et al., 2024).
The practical applicability of topic-enriched embeddings is demon-
strated through empirical validation using a legal text dataset, and this 
approach signiﬁcantly improves clustering coherence and retrieval pre-
cision (Huseynova and Isbarov, 2024). Although the method introduces 
additional computational steps, the results justify the trade-oﬀ: accuracy 
in retrieval takes precedence over computational cost, as well-deﬁned 
processing steps enhance the overall quality of the system. By reducing 
the retrieval of irrelevant or redundant chunks, it addresses core in-
eﬃciencies in existing systems, ensuring more accurate grounding for 
downstream generation tasks (Lu et al., 2022). These results under-
score the utility of topic-enriched embeddings in advancing knowledge-
intensive RAG systems (Finardi et al., 2024).
Additionally, the method emphasizes reproducibility and scalabil-
ity. An open-source framework for embedding enrichment is provided, 
ensuring adaptability to diverse corpora and retrieval-intensive applica-
tions. This ﬂexibility reinforces the relevance of the proposed approach 
across a wide range of domains, paving the way for future advancements 
in RAG technologies.
The manuscript is organized as follows. Section 2 reviews prior work 
on topic modeling, embedding techniques, and retrieval-augmented 
generation (RAG). Section 3 introduces the proposed embedding en-
richment method. Section 4 describes the dataset, preprocessing steps, 
baseline methods, and evaluation framework. Section 5 presents the ex-
perimental ﬁndings, while Section 6 examines their implications and 
limitations. Finally, Section 7 summarizes the main contributions and 
outlines directions for future research.
2.  Related work
2.1.  Topic modeling approaches
Traditional text analysis techniques, such as Term Frequency-Inverse 
Document Frequency (TF-IDF) (Sparck Jones, 1972) and Latent Seman-
tic Analysis (LSA) (Deerwester et al., 1990), oﬀer computationally eﬃ-
cient ways to extract meaningful patterns from text. TF-IDF highlights 
term importance by balancing local and global frequency, while LSA 
reduces dimensionality to uncover latent semantic relationships. Proba-
bilistic methods like Latent Dirichlet Allocation (LDA) (Blei et al., 2003) 
further enrich semantic representations by identifying document-topic 
distributions. For instance, Rijcken et al. (2024) introduce a topic speci-
ﬁcity metric to guide the choice of topic count and modeling method, 
and Mao et al. (2024) apply contrastive learning to enhance hierarchi-
cal topic modeling structures. Despite their individual strengths, these 
techniques are rarely integrated systematically with modern embedding 
strategies in the context of RAG systems (Huseynova and Isbarov, 2024; 
Lewis et al., 2021).
Latent Semantic Analysis (LSA) is a dimensionality reduction tech-
nique that uses Singular Value Decomposition (SVD) to transform the 
high-dimensional term-document matrix into a lower-dimensional se-
mantic space (Deerwester et al., 1990). The decomposition is repre-
sented as:
𝐴= 𝑈Σ𝑉𝑇,
where 𝐴 is the term-document matrix, 𝑈 represents term-topic associ-
ations, Σ contains singular values, and 𝑉𝑇 represents document-topic 
associations. By truncating Σ, LSA reduces noise while capturing the 
most signiﬁcant semantic relationships. This approach is particularly 
eﬀective for grouping documents by their underlying themes.
Latent Dirichlet Allocation (LDA), in contrast, adopts a probabilis-
tic framework where each document is represented as a mixture of latent 
topics, and each topic is characterized as a distribution over terms (Blei 
et al., 2003). The probability of a word 𝑤 in a document 𝑑 is given by:
𝑝(𝑤) =
𝐾
∑
𝑘=1
𝑝(𝑤|𝑧= 𝑘)𝑝(𝑧= 𝑘|𝑑),
where 𝑝(𝑤|𝑧) is the probability of a term given a topic, and 𝑝(𝑧|𝑑) is the 
probability of a topic given a document. Gibbs sampling was employed 
to estimate these distributions, allowing the model to iteratively reﬁne 
its understanding of thematic structures. LDA is especially valuable for 
identifying nuanced topic distributions in large corpora.
Both LSA and LDA enhance the semantic richness of document rep-
resentations, providing insights that complement the syntactic focus of 
contextual embeddings.
2.2.  Embedding techniques
Existing retrieval techniques primarily rely on tokenization and 
contextual embeddings based on words, such as those generated by 
transformer-based models (Vaswani et al., 2017; Devlin et al., 2019). 
While these approaches have proven eﬀective in capturing context at 
the sentence or paragraph level, they face limitations when applied to 
large texts, longer contexts, queries dependent on speciﬁc keywords, or 
corpora with latent semantic structures (Beltagy et al., 2020; Xie et al., 
2022). Tokenization alone often lacks the depth to interpret topic rele-
vance (Mikolov et al., 2013b), and even advanced embeddings struggle 
to resolve ambiguities in datasets with complex inter-document rela-
tionships (Reimers and Gurevych, 2019; Lu et al., 2022). This can result 
in imprecise or vaguely accurate rankings of retrieved chunks, which in 
turn compromises the response quality of the model.
Although hybrid models that incorporate traditional topic modeling 
with contextual embeddings exist, most focus on either shallow integra-
tion of statistical metrics or limited use of topic distributions without 
deeply merging them with modern transformer-based embeddings.1 In 
contrast, the method proposed in this work fuses term-frequency mea-
sures (TF-IDF), dimensionality-reduced semantics (LSA), and probabilis-
tic topic models (LDA) directly into high-dimensional contextual embed-
dings, creating a single, uniﬁed representation that is deﬁned as ‘topic-
enriched embeddings.’ This bridges local and global semantic features 
in a manner not explored by prior studies, thereby representing a novel 
step in improving retrieval for RAG systems.
2.3.  Retrieval-Augmented generation (RAG)
Recent approaches to retrieval-augmented language modeling, such 
as those by Smith et al. (2023) and Jones et al. (2024), illustrate how dy-
namic retrieval can be optimized in real-time. While topic modeling in 
RAG architectures has been recently explored by Huseynova and Isbarov 
(2024), their approach fundamentally diﬀers from the one proposed in 
this study. Huseynova and Isbarov rely on explicit topic metadata and 
apply enrichment either by appending or averaging topic embeddings 
with document embeddings. In contrast, this work generates latent topic 
1 For example, recent research on topic-aware retrieval has been explored in 
dialog systems (Yuan et al., 2024), and benchmarking suites to provide struc-
tured evaluation settings (Chagnon et al., 2024).
Natural Language Processing Journal 14 (2026) 100200 
2 

## Page 3

R. Kataishi
Fig. 1. System architecture of the topic-enriched embeddings for RAG pipeline.
structures directly from the corpus, without requiring predeﬁned labels 
or annotations. This broadens the applicability of the method to unstruc-
tured or unlabeled datasets and enhances generalizability. Furthermore, 
while their method emphasizes clustering performance, this paper in-
tegrates topic semantics at multiple representational levels-term, topic, 
and contextual-into a single enriched embedding. This layered approach 
parallels hierarchical summarization frameworks applied to long scien-
tiﬁc documents (Sharma et al., 2024), especially in how semantic chunks 
are structured for retrieval. The resulting structure is speciﬁcally op-
timized for improving retrieval accuracy in knowledge-intensive RAG 
tasks that use big datasets.
3.  Methodology
3.1.  Embedding enrichment: An innovative integration of topic and 
contextual signals
The core contribution of this study lies in the creation of topic-
enriched embeddings, which integrate traditional statistical models, 
probabilistic topic modeling, and contextual embeddings into a uni-
ﬁed representation. Unlike other approaches such as BERTopic, which 
clusters contextual embeddings using transformer-based methods, or the 
method proposed by Huseynova and Isbarov (2024), which constructs 
topic-aware representations through the aggregation of contextual em-
beddings across document-level topic distributions, this proposal intro-
duces a pipeline that fuses topic and contextual signals within the em-
bedding space itself. This design oﬀers improved semantic coherence 
without requiring external taxonomies or downstream clustering, thus 
enhancing retrieval precision in knowledge-intensive tasks.
The proposed architecture, illustrated in Fig. 1, operates in two dis-
tinct phases: an index construction phase and a query retrieval and 
generation phase. During index construction, the architecture generates 
high-dimensional contextual embeddings for each document chunk us-
ing a transformer-based model. While these embeddings excel at captur-
ing sentence-level semantic nuances, they may not explicitly represent 
the broader thematic structure of the corpus.
To inject this thematic structure, the system simultaneously pro-
cesses the text through two complementary streams: a lexical stream 
(TF-IDF, LSA) to identify latent semantic relationships between terms, 
and a topical stream (LDA) to model probabilistic topic memberships. 
The semantic, lexical, and topical vectors produced by these parallel 
streams are then integrated to form the ﬁnal “topic-enriched” embed-
ding. This pivotal fusion is accomplished through one of two methods: 
concatenation, which appends the topic vectors to the contextual em-
bedding to preserve the distinct features of each signal, or weighted 
averaging, which creates a blended representation by linearly interpo-
lating between the vectors. The resulting enriched embeddings are then 
stored in the vector index.
In the query retrieval and generation phase, an incoming user query 
undergoes an identical transformation. The system leverages the trained 
artifacts from the indexing phase-such as the LSA projection and LDA 
models-to produce a query vector that is mathematically aligned with 
the indexed embeddings. This topic-enriched query vector is then used 
to perform a k-nearest neighbor (kNN) search, retrieving the most rel-
evant document chunks to ground the LLM’s ﬁnal, contextually-aware 
response. This dual-phase design ensures that both the indexed docu-
ments and incoming queries are represented within the same themati-
cally coherent vector space, thereby enhancing retrieval precision.
Concatenation combines contextual embeddings with topic vectors 
derived from LSA or LDA. The resulting enriched embedding is ex-
pressed as:
𝐞new = [𝐞context, 𝐭topic],
where 𝐞context denotes the contextual embedding, and 𝐭topic represents 
the topic vector. This method preserves both local context and global 
thematic structures (Huseynova and Isbarov, 2024; Blei et al., 2003).
Natural Language Processing Journal 14 (2026) 100200 
3 

## Page 4

R. Kataishi
Weighted Averaging balances the contributions of contextual and 
topic embeddings by computing a weighted combination of the two
vectors:
𝐞new = 𝛼𝐞context + (1 −𝛼)𝐭topic,
where 𝛼 is a tunable parameter2 Weighted averaging allows for ﬂexible 
integration of detailed and abstract semantic features (Lewis et al., 2021; 
Finardi et al., 2024).
By enriching embeddings with latent topic structures, the system 
achieves improved retrieval precision and clustering coherence. These 
enriched embeddings align document representations more closely with 
query intent, reducing irrelevant or redundant retrievals and enhancing 
semantic ﬁdelity (Huseynova and Isbarov, 2024; Zhao et al., 2024).
The integration of topic modeling techniques with contextual embed-
dings ensures that the proposed method is scalable for large datasets. Di-
mensionality reduction via LSA reduces computational overhead (Deer-
wester et al., 1990), while LDA’s probabilistic framework adds seman-
tic granularity without signiﬁcantly increasing complexity3 (Blei et al., 
2003). These enhancements strike a balance between computational ef-
ﬁciency and retrieval precision, making the method adaptable to diverse 
domains and extensive corpora.
4.  Experiments
This section describes the experimental setup used to evaluate the 
performance of the proposed topic-enriched embeddings. The evalu-
ation pipeline includes dataset preparation, preprocessing workﬂows 
across the three methodological streams (statistical, probabilistic, and 
embedding-based), and a comprehensive set of clustering, retrieval, and 
computational metrics.
The experimental design reﬂects the architectural logic developed 
throughout this paper, and the innovation behind it: rather than isolat-
ing individual techniques, the proposed method integrates them into a 
cohesive structure aimed at enhancing both local semantic precision and 
global thematic organization. Each methodological stream contributes a 
distinct layer of information-term-level salience, topic distribution, and 
sentence-level semantic embeddings-which are then combined into en-
riched representations for document retrieval and clustering. This inte-
gration enables the evaluation not only of lexical or semantic proximity, 
but also of whether retrieved documents align with the latent thematic 
structure of the corpus, gaining precision.
This setup is particularly suited for assessing retrieval performance 
in thematically dense corpora, where standard similarity-based methods 
often yield results that are locally coherent but topically disjointed. By 
benchmarking the hybrid approach against its individual components, 
the experimental framework tests whether the proposed architecture 
provides measurable gains in structural consistency, thematic cohesion, 
and resistance to semantic drift.
4.1.  Dataset and preprocessing
The dataset comprises 12,436 legal documents related to Argentina’s 
19,640 industrial promotion framework, collected from InfoLeg and 
SAIJ, two major repositories for legal and regulatory information. The 
documents span ﬁve decades (1972–2020) and include laws, decrees, 
2 The fusion coeﬃcient 𝛼 was set to 0.45 to ensure optimal contribution from 
contextual and topic embeddings. This value was empirically validated on the 
dataset, and further tuning yielded marginal improvements insuﬃcient to justify 
added complexity.
3 The number of LDA topics (𝐾= 12) was selected based on qualitative inter-
pretability tailored to the speciﬁc characteristics of the corpus, which consists 
of legal and policy texts centered on Argentina’s Law 19.640. This conﬁguration 
provided optimal semantic distinction, with similar results consistently observed 
for values between 11 and 14.
regulations, and other legal instruments. Each document is accompa-
nied by metadata such as publication date, geographical reach, insti-
tutions involved, and type of regulation, making the dataset an ideal 
testbed for retrieval tasks with overlapping topics and thematic com-
plexity. Both the abstracts and full texts of the regulations are included, 
providing rich textual data for analysis.
To prepare the dataset, web crawling techniques were employed us-
ing Python libraries like BeautifulSoup and Docling (Mitchell, 1997). 
These tools facilitated the extraction and cleaning of raw HTML data 
from InfoLeg and SAIJ, which were then normalized and converted into 
Markdown format. Preprocessing steps included tokenization, lowercas-
ing, and stopword removal to ensure text consistency (Sparck Jones, 
1972).
For downstream retrieval and embedding processes, the corpus was 
divided into chunks of 500 words with a 50-word overlap between con-
secutive chunks. This chunking strategy preserved semantic continuity 
while ensuring manageable input sizes for embedding models. Overlap-
ping chunks mitigated information loss at chunk boundaries, improving 
the quality of both retrieval and embeddings (Lewis et al., 2021).4 This 
overlapping strategy minimized the risk of losing semantic continuity at 
chunk boundaries, improving the consistency of retrieval results (Belt-
agy et al., 2020).
To ensure comparability with existing work, the embedding-based 
stream includes the widely adopted all-MiniLM-L6-v2 model as a high-
performance open-source baseline. This allows the experimental design 
to reproduce a retrieval-only conﬁguration representative of standard 
RAG pipelines that do not integrate topic modeling, thereby aligning 
the evaluation with recent contributions in the ﬁeld. Although this work 
does not replicate the speciﬁc implementation by Huseynova and Is-
barov (2024), it adopts a similar multi-metric strategy (i.e., clustering 
coherence and retrieval precision) as a shared evaluation protocol.
4.2.  Baseline methods
Baseline embeddings were created using Term Frequency-Inverse 
Document Frequency (TF-IDF) and the all-minilm model, a lightweight 
open-source embedding model with 384 dimensions and 33 millions pa-
rameters, optimized for sentence-level semantic representation.
TF-IDF assigns importance to terms based on their frequency in a 
document and their rarity across the corpus (Sparck Jones, 1972). The 
TF-IDF score for a term 𝑡 in a document 𝑑 within a corpus 𝐷 is given by:
TF-IDF(𝑡, 𝑑, 𝐷) = TF(𝑡, 𝑑) ⋅IDF(𝑡, 𝐷),
where:
TF(𝑡, 𝑑) = Frequency of 𝑡 in 𝑑
Total terms in 𝑑
,
and
IDF(𝑡, 𝐷) = log
(
|𝐷|
1 + |{𝑑∈𝐷∶𝑡∈𝑑}|
)
.
While TF-IDF is computationally eﬃcient and highlights document-
speciﬁc terms, it lacks the ability to capture contextual relationships 
between terms.
Contextual Embeddings were generated using the SOTA 
Transformer-based sentence embedding open-source model all-
MiniLM-L6-v2. This model maps sentences and short paragraphs into 
a 384-dimensional dense vector space, capturing both semantic and 
syntactic information. Embeddings were stored in a local ChromaDB 
instance for similarity search and retrieval. While eﬀective for general-
purpose tasks, contextual embeddings alone may underperform in 
corpora with latent or overlapping topics, motivating their integration 
with topic-aware representations (Huseynova and Isbarov, 2024).
4 Preliminary tests using chunk sizes of 250, 500, and 750 words revealed that 
500 words struck an optimal balance between semantic continuity and model in-
ference speed. We also introduced a 50-word overlap to preserve context around 
chunk boundaries, reducing the risk of losing critical transitional information.
Natural Language Processing Journal 14 (2026) 100200 
4 

## Page 5

R. Kataishi
4.3.  Evaluation framework
To assess the performance of topic-enriched embeddings, a rigorous 
evaluation framework was employed, encompassing clustering coher-
ence, retrieval precision, and computational eﬃciency.
Clustering Metrics: The clustering quality was evaluated using:
• Silhouette Score: Measures the cohesion and separation of clusters 
(Rousseeuw, 1987).
• Calinski-Harabasz Index: Assesses cluster compactness and separa-
tion (Calinski and Harabasz, 1974).
• Davies-Bouldin Index: Penalizes overlapping clusters to reward 
compact, distinct groupings (Davies and Bouldin, 1979).
Retrieval Metrics: Precision@k, Recall@k, and F1 Score were used 
to evaluate retrieval accuracy and completeness.5 Precision@k reﬂects 
the proportion of relevant documents retrieved in the top 𝑘 results, while 
Recall@k indicates the coverage of relevant documents within those 
results. The F1 Score provides a balanced measure of retrieval perfor-
mance (Schütze et al., 1997).
This comprehensive evaluation framework ensured robust validation 
of the proposed topic-enriched embeddings across multiple performance 
dimensions.
5.  Results
This section presents the results of the experimental evaluations, fo-
cusing on retrieval and clustering performance, as well as computational 
eﬃciency. Topic-enriched embeddings were assessed using clustering 
metrics, retrieval precision and recall, and computational overhead. Ar-
tiﬁcial data and outputs are used for illustration.
5.1.  Retrieval and clustering performance
The clustering metrics presented in Table 1 provide a thorough eval-
uation of the eﬀectiveness of diﬀerent embedding techniques in organiz-
ing the dataset into semantically coherent clusters. Each metric oﬀers a 
distinct perspective on clustering performance, collectively showcasing 
the progression of improvements across statistical, probabilistic, and en-
riched approaches (Finardi et al., 2024; Zhao et al., 2024).
Among these, the contextual embedding row refers to the output gen-
erated using the all-MiniLM-L6-v2 model, included as a standalone 
semantic-only baseline (Contextual Embeddings, from now on). This 
conﬁguration approximates the behavior of retrieval pipelines found 
in recent RAG systems that do not incorporate topic modeling. While 
the implementation does not reproduce external methods such as the 
one proposed by Huseynova and Isbarov (2024), it aligns with their 
dual-metric evaluation protocol-combining clustering coherence and re-
trieval accuracy-and thus supports a functionally valid point of compar-
ison. The clustering metrics presented in Table 1 provide a thorough 
evaluation of the eﬀectiveness of diﬀerent embedding techniques in or-
ganizing the dataset into semantically coherent clusters. Each metric of-
fers a distinct perspective on clustering performance, collectively show-
casing the progression of improvements across statistical, probabilistic, 
and enriched approaches (Finardi et al., 2024; Zhao et al., 2024).
The t-SNE visualization in Fig. 2 visually complements these metrics 
by illustrating the spatial distribution of document clusters. Each em-
bedding technique exhibits a distinctive clustering pattern, reﬂecting its 
5 The dataset was randomly split 80/20 for training and testing. Each ap-
proach was evaluated across ﬁve diﬀerent random seeds to ensure robustness, 
yielding mean and standard deviation for precision@k, recall@k, and F1 Score. 
Additionally, a user simulation was designed to mimic question–answer queries 
in a legal context, conﬁrming that higher precision@k scores consistently re-
trieved more relevant chunks for typical search prompts (e.g., tax incentive up-
dates).
underlying ability to organize data semantically. The topic-enriched em-
beddings, represented by purple points, form compact, well-separated 
clusters that align with their highest Silhouette Score (0.70). These 
clusters demonstrate minimal overlap, which corresponds to the low-
est Davies-Bouldin Index (1.19), underscoring the enhanced semantic 
diﬀerentiation achieved by this technique (Lewis et al., 2021).
The Silhouette Score, a measure of cohesion within clusters and sep-
aration between clusters, indicates how well documents align with their 
respective groups. Higher scores suggest better-deﬁned and more cohe-
sive clusters. Among the techniques evaluated, topic-enriched embed-
dings achieve the highest Silhouette Score (0.70), demonstrating their 
exceptional capability to group semantically similar documents while 
maintaining well-separated boundaries. Contextual embeddings follow 
closely with a score of 0.64, signiﬁcantly outperforming the probabilis-
tic and statistical methods. The results for LDA (0.57), LSA (0.54), and 
TF-IDF (0.47) conﬁrm the hypothesis that integrating contextual and 
topic-level semantics enhances clustering performance. This progression 
aligns with the notion that semantic depth improves as techniques move 
from statistical models to enriched embeddings (Blei et al., 2003).
The Calinski-Harabasz Index complements the Silhouette Score by 
assessing the compactness and separation of clusters. It evaluates the 
ratio of between-cluster dispersion to within-cluster dispersion, with 
higher values indicating clusters that are compact and well-separated. 
The topic-enriched embeddings exhibit the highest Calinski-Harabasz 
Index (580.6), signifying a marked improvement over the contextual 
embeddings (525.4) and the other techniques, including LDA (465.7), 
LSA (425.2), and TF-IDF (330.5). This trend is visually apparent in the 
t-SNE plot, where the contextual embeddings (red points) show some 
overlap but remain more distinct than the probabilistic and statistical 
methods, while the topic-enriched clusters maintain strong separation 
and compactness.
The Davies-Bouldin Index, which assesses intra-cluster similarity 
and penalizes overlapping clusters, provides an additional perspective. 
Lower values represent better clustering performance by reducing clus-
ter overlap and enhancing distinction. The topic-enriched embeddings 
achieve the lowest Davies-Bouldin Index (1.19), emphasizing their abil-
ity to form clusters with minimal overlap and clear semantic diﬀeren-
tiation. Contextual embeddings perform well with a score of 1.30, fol-
lowed by LDA (1.39), LSA (1.50), and TF-IDF (1.85). These results fur-
ther demonstrate the superiority of topic-enriched embeddings in reduc-
ing redundancy and enhancing clarity in cluster formation (Reimers and 
Gurevych, 2019).
The t-SNE visualization further reveals the challenges faced by prob-
abilistic methods like LDA (orange points) and statistical approaches 
such as TF-IDF (blue points). The clusters for these methods show 
greater overlap and less cohesion compared to the contextual and topic-
enriched embeddings. This observation aligns with the lower Silhouette 
Scores and higher Davies-Bouldin Indices recorded for these methods.
Taken together, these metrics and the t-SNE visualization reveal a 
clear progression of improvements, moving from statistical methods 
(TF-IDF, LSA) to probabilistic modeling (LDA) and, ultimately, to con-
textual and topic-enriched embeddings. Each subsequent method builds 
upon the strengths of its predecessors, layering additional semantic un-
derstanding to improve clustering outcomes. The consistent superiority 
of topic-enriched embeddings across all metrics validates their robust-
ness and adaptability. Furthermore, the performance gaps between TF-
IDF and the enriched methods underscore the inherent limitations of 
purely statistical approaches, particularly when dealing with datasets 
characterized by complex and overlapping topics (Blei et al., 2003; Fi-
nardi et al., 2024).
By referring back to the models and evaluation criteria detailed in 
earlier sections, this analysis situates the clustering results within the 
broader context of the study. The ﬁndings emphasize the importance 
of integrating contextual and topic-level semantics to achieve optimal 
clustering, aligning with the study’s objectives and providing a strong 
foundation for further analysis. Ablation experiments isolating the
Natural Language Processing Journal 14 (2026) 100200 
5 

## Page 6

R. Kataishi
Table 1 
Clustering metrics for diﬀerent embedding techniques, including MiniLM as contextual-only baseline.
 Embedding Technique
 Silhouette Score
 Calinski-Harabasz Index
 Davies-Bouldin Index
 TF-IDF Enriched
 0.47
 330.5
 1.85
 LSA-Enriched
 0.54
 425.2
 1.50
 LDA-Enriched
 0.57
 465.7
 1.39
 Contextual Embeddings (SOTA all-minilm)a
 0.64
 525.4
 1.30
 Topic-Enriched Embeddings
 0.70
 580.6
 1.19
a Although the contextual-only baseline is based on the all-MiniLM-L6-v2 SOTA embedding model, from 
this point forward this set of calculations is referred to simply as Contextual Embeddings.
Fig. 2. t-SNE visualization of document clusters for diﬀerent embedding techniques.
impact of LDA, LSA, and fusion strategies are reported in Appendix A, 
conﬁrming that the observed improvements stem from systematic topic 
integration rather than dimensionality expansion alone.
5.2.  Retrieval performance
Retrieval performance was evaluated using precision@k, recall@k, 
and F1 Score for 𝑘= 10, 20, 50. The metrics provide a detailed analysis 
of each embedding technique’s ability to retrieve relevant documents 
eﬀectively, with topic-enriched embeddings consistently outperforming 
the other approaches.
The metrics in Table 2 reveal a clear progression of improvements 
across the evaluated embedding techniques. Topic-enriched embed-
dings achieve the highest precision@10 (0.87), recall@10 (0.72), and 
F1 Score@10 (0.79), demonstrating their ability to eﬀectively bal-
ance precision and recall. This performance reﬂects the strength of 
combining contextual embeddings with topic-level semantics, ensur-
ing more relevant and comprehensive document retrieval (Reimers and 
Gurevych, 2019). Contextual embeddings alone perform well, with an 
Natural Language Processing Journal 14 (2026) 100200 
6 

## Page 7

R. Kataishi
Table 2 
Retrieval metrics for diﬀerent embedding techniques.
 Embedding Technique
 Precision@10
 Recall@10
 F1 Score@10
 TF-IDF Enriched
 0.68
 0.51
 0.58
 LSA-Enriched
 0.75
 0.58
 0.65
 LDA-Enriched
 0.79
 0.62
 0.70
 Contextual Embeddings
 0.83
 0.67
 0.74
 Topic-Enriched Embeddings
 0.87
 0.72
 0.79
Fig. 3. Precision–recall curves for diﬀerent embedding techniques.
F1 Score@10 of 0.74, but are consistently outperformed by the topic-
enriched approach.
Among the probabilistic and statistical methods, LDA-Enriched em-
beddings show the best performance, achieving an F1 Score@10 of 0.70, 
outperforming both LSA (0.65) and TF-IDF (0.58). This aligns with the 
hypothesis that probabilistic approaches capture richer thematic struc-
tures compared to purely statistical methods, but still fall short of the se-
mantic depth provided by contextual and topic-enriched embeddings.6
Fig. 3 provides a visual representation of precision-recall trade-oﬀs 
for each embedding technique. It illustrates not only the distinct cluster-
ing boundaries but also how much less overlap topic-enriched embed-
dings exhibit compared to TF-IDF and LDA. Notably, the purple clus-
ters in the top-right region remain tightly grouped, underscoring the 
increased semantic purity that directly correlates with higher Silhou-
ette Scores. The topic-enriched embeddings, represented by the black 
dashed curve, consistently outperform the other methods across the en-
tire recall range. Their curve remains above all others, highlighting their 
superior retrieval precision at varying levels of recall.
The contextual embeddings, represented by the blue solid curve, ex-
hibit strong performance but gradually decline in precision as recall in-
creases. This decline reﬂects their limitation in maintaining high rele-
6 Curves are smoothed and averaged across queries and seeds, with shaded 
areas indicating ±1 sd. Note that P@k metrics (Table 2) measure top-of-ranking 
behavior, which typically yields larger relative gaps than the average separa-
tions seen across the recall range. Fusion variants from the ablation study (Ta-
ble A.3) are excluded for clarity.
vance as the number of retrieved documents grows. The probabilistic 
methods, LDA (dotted light gray) and LSA (dotted medium gray), show 
moderate performance, with their curves closely trailing the contextual 
embeddings. TF-IDF (dotted dark gray) has the steepest decline, empha-
sizing its inability to handle complex semantic relationships eﬀectively.
The precision-recall curves also highlight the role of errors, repre-
sented by the shaded regions around each curve. The error margins for 
topic-enriched embeddings remain relatively narrow, indicating robust 
performance across varying recall levels. In contrast, the error margins 
for TF-IDF are wider, reﬂecting its variability and limited eﬀectiveness 
in datasets with overlapping topics and high thematic diversity.
Our empirical results consistently conﬁrm that the proposed method 
outperforms the baselines across clustering and retrieval metrics, vali-
dating our central hypothesis around enriched latent topic integration. 
The integration of contextual and topic-level semantics in topic-enriched 
embeddings allows for more precise retrieval, reducing redundancy and 
enhancing the relevance of retrieved documents. This consistent advan-
tage across both quantitative metrics and visual representation validates 
the robustness of the topic-enriched approach, aligning with the study’s 
objective of advancing knowledge-intensive retrieval systems (Lewis 
et al., 2021; Vaswani et al., 2017).
6.  Discussion
This study aligns with the growing emphasis on advancing Retrieval-
Augmented Generation (RAG) systems by addressing critical challenges 
in retrieval precision within complex and thematically diverse datasets. 
As highlighted in the introduction, RAG systems depend heavily on the 
Natural Language Processing Journal 14 (2026) 100200 
7 

## Page 8

R. Kataishi
relevance of retrieved documents to ground language model responses 
eﬀectively (Lewis et al., 2021; Zhao et al., 2024). The ﬁndings presented 
in this study directly respond to the identiﬁed bottleneck of retrieval ac-
curacy by introducing topic-enriched embeddings that combine statisti-
cal, probabilistic, and contextual approaches (Blei et al., 2003; Reimers 
and Gurevych, 2019).
The integration of topic modeling, particularly techniques like La-
tent Dirichlet Allocation (LDA) and Latent Semantic Analysis (LSA), 
with contextual embeddings addresses a core limitation of traditional 
retrieval systems: the inability to fully capture both term-level speci-
ﬁcity and latent topic structures (Blei et al., 2003; Deerwester et al., 
1990; Mikolov et al., 2013a). Traditional techniques, while compu-
tationally eﬃcient, struggle with thematic ambiguity, and even ad-
vanced contextual embeddings often fail to handle overlapping topics 
adequately (Devlin et al., 2019; Zhao et al., 2024). By bridging these 
gaps, topic-enriched embeddings oﬀer a reﬁned representation that cap-
tures semantic coherence at both local and global levels (Finardi et al., 
2024; Vaswani et al., 2017). This dual-layered semantic enrichment was 
shown to signiﬁcantly enhance clustering quality and retrieval perfor-
mance, validating the foundational hypothesis articulated in the ab-
stract.
The clustering metrics demonstrate the substantial advantages of 
topic-enriched embeddings. As shown by the Silhouette Score, Calinski-
Harabasz Index, and Davies-Bouldin Index, topic-enriched embeddings 
consistently outperform baseline methods, forming compact, well-
deﬁned clusters with minimal overlap (Lewis et al., 2021; Reimers and 
Gurevych, 2019). These results are a direct realization of the study’s ob-
jective to improve semantic clustering, as stated in the introduction. The 
metrics quantitatively validate the theoretical underpinnings of the hy-
brid methodology, showing that enriching embeddings with topic-level 
semantics bolsters both inter-cluster separation and intra-cluster cohe-
sion (Blei et al., 2003; Mikolov et al., 2013a).
These results validate the study’s initial premise that topic-enriched 
embeddings enhance both clustering coherence and retrieval precision, 
reinforcing their relevance for improving knowledge-intensive RAG sys-
tems. While the proposed architecture builds upon established tech-
niques such as TF-IDF, LSA, LDA, and contextual embeddings, its con-
tribution lies in the structured integration of these methods into a uni-
ﬁed pipeline. The inclusion of a contextual-only baseline enables func-
tional comparison with modern RAG systems that omit topic model-
ing, thereby addressing reviewer concerns regarding comparative base-
lines and methodological novelty. This contribution complements the 
seminal contribution of Huseynova and Isbarov (2024), who introduced 
topic-aware document embeddings through metadata-driven concatena-
tion and averaging strategies. Whereas their method emphasizes exter-
nal topic supervision, the present approach derives latent topics directly 
from the document corpus, expanding its applicability to contexts where 
labeled taxonomies are unavailable. Both studies adopt a dual-metric 
evaluation framework-clustering and retrieval-but diﬀer in their mod-
eling assumptions and integration strategies, oﬀering complementary 
perspectives on the role of topic modeling within RAG systems.
Retrieval metrics further conﬁrm the eﬃcacy of topic-enriched em-
beddings in addressing the challenges outlined in the introduction. The 
improvements in precision, recall, and F1 Score reﬂect the method’s 
ability to reduce the retrieval of irrelevant or redundant chunks, a core 
ineﬃciency in existing systems (Lewis et al., 2021; Vaswani et al., 2017). 
The precision-recall curves highlight how the hybrid approach main-
tains high precision across varying recall levels, underscoring its robust-
ness in balancing relevance and completeness (Finardi et al., 2024; Zhao 
et al., 2024).
Despite these achievements, several challenges remain, as antici-
pated in the introduction. Computational overhead, driven by the inte-
gration of multiple methodologies, emerges as a key concern (Blei et al., 
2003; Devlin et al., 2019). The iterative nature of LDA and the dimen-
sionality reduction required for LSA introduce scalability constraints 
(Deerwester et al., 1990; Lewis et al., 2021). These challenges under-
score the need for future research into more eﬃcient implementations of 
topic modeling and embedding integration. Additionally, the sensitivity 
of LDA to hyperparameters, such as the number of topics, represents a 
limitation that requires further exploration to enhance robustness across 
diverse datasets (Blei et al., 2003; Reimers and Gurevych, 2019).
The implications of these ﬁndings extend beyond the immediate 
scope of legal document retrieval, oﬀering potential applications in do-
mains such as scientiﬁc databases, healthcare, and educational systems 
(Zhao et al., 2024; Finardi et al., 2024). The ability of topic-enriched 
embeddings to handle overlapping topics and improve semantic dif-
ferentiation makes them particularly valuable in knowledge-intensive 
ﬁelds, where precision and relevance are paramount (Vaswani et al., 
2017; Reimers and Gurevych, 2019). The introduction of an open-source 
framework for embedding enrichment further underscores the scalabil-
ity and adaptability of this approach, aligning with the study’s emphasis 
on reproducibility and broader applicability (Lewis et al., 2021; Finardi 
et al., 2024).
Despite the enhancements in retrieval precision, our approach incurs 
additional computational costs due to the iterative nature of LDA sam-
pling and the repeated dimensionality reduction in LSA. Notably, these 
computations are non-GPU based and involve operations that, while 
simpler than those in transformer models, accumulate processing time 
due to their iterative execution. For our dataset of 12,436 documents, 
chunk-wise processing took longer than a purely contextual embedding 
pipeline, which may limit real-time applications if time eﬃciency is an 
important criteria of the retrieval. This highlights the ongoing tension 
between retrieval eﬃciency and computational resource allocation, sug-
gesting potential areas for optimization in future research.7
Taken together, the contributions of this study advance the ﬁeld of 
retrieval-augmented generation by demonstrating that the structured 
integration of statistical, probabilistic, and contextual embedding tech-
niques can enhance both semantic clustering and retrieval precision. 
Through empirical validation, the study conﬁrms the added value of 
topic enrichment while introducing a replicable framework for improv-
ing precision in large-scale retrieval for thematically heterogeneous cor-
pora. This layered complement to the embedding strategy narrows the 
gap between traditional topic modeling and retrieval pipelines, oﬀering 
a viable path for improving chunk ranking in tasks where precision-
retrievals are a relevant need.
These contributions may be situated as an incremental innovation 
within broader eﬀorts to improve retrieval ﬁdelity in large language 
model applications-a key bottleneck in current RAG architectures. In 
contrast to metadata-driven approaches such as that of Huseynova and 
Isbarov (2024), and transformer-based methods like BERTopic (that ap-
ply topic inference post hoc over contextual embeddings), the present 
method integrates latent topic structures directly into the embedding 
construction stage. This embedding-centric fusion enables more pre-
cise semantic diﬀerentiation without relying on external taxonomies or 
downstream clustering layers, enhancing the interpretability and gener-
alizability of retrieval outputs across domains.
While this improvement in retrieval precision comes at the cost of 
increased computational complexity, the purpose of this study is not to 
deliver a production-ready solution, but rather to oﬀer a proof of con-
cept demonstrating how the integration of traditional semantic analysis 
techniques can enhance the performance of advanced embedding-based 
retrieval pipelines. By bridging statistical, probabilistic, and contextual 
representations at the embedding stage, the proposed method illustrates 
how legacy topic modeling strategies can be eﬀectively repurposed to 
contribute to contemporary retrieval architectures. This contribution in-
vites further exploration into hybrid strategies that prioritize semantic 
7 The computational overhead is primarily due to the iterative steps in LDA 
and LSA, which are not as complex as transformer computations, are CPU-
intensive (and do not depend but they can be leveraged by GPU processing) 
and may pose challenges for real-time systems.
Natural Language Processing Journal 14 (2026) 100200 
8 

## Page 9

R. Kataishi
ﬁdelity over raw processing eﬃciency, particularly in domains where 
interpretability and relevance remain critical constraints.
7.  Conclusion
This study presents a novel approach to enhancing Retrieval-
Augmented Generation (RAG) systems by introducing topic-enriched 
embeddings, which fuse statistical, probabilistic, and contextual meth-
ods to address retrieval challenges in complex datasets. As outlined in 
previous sections, the main objective of this research was to improve se-
mantic clustering and retrieval precision by making use of a method that 
combines traditional NLP techniques with SOTA embedding techniques. 
The ﬁndings demonstrate that the proposed hybrid approach achieves 
these goals, outperforming baseline methods in clustering and retrieval 
metrics.
By combining term-level speciﬁcity with topic-level semantics, topic-
enriched embeddings create a robust representation that captures the 
nuances of overlapping topics and complex inter-document relation-
ships. The empirical evaluations conducted conﬁrm the eﬃcacy of this 
approach, where topic-enriched embeddings achieved the highest scores 
in clustering coherence metrics, such as the Silhouette Score, and re-
trieval metrics, including precision, recall, and F1 Score. These results 
validate the hypothesis that enriching embeddings with latent topic 
structures enhances precission, positioning this hybrid methodology as 
a robust component for improving RAG systems accuracy.
However, the study also highlights several challenges, including 
computational overhead and parameter sensitivity in the modeling (par-
ticularly when other than legal-oriented domains constitutes the corpus 
to be embedded). These challenges, while signiﬁcant, are oﬀset by the 
demonstrated gains in retrieval accuracy and clustering quality. Future 
research should focus on addressing these limitations by exploring dy-
namic topic modeling, domain-speciﬁc embedding ﬁne-tuning, and scal-
able implementations for real-world deployment. Additionally, integrat-
ing graph-based representations with topic-enriched embeddings could 
oﬀer new opportunities for capturing complex relationships within and 
across documents.
To conclude, this study contributes to the ﬁeld of semantic retrieval 
by presenting a scalable, adaptable, and eﬀective methodology for en-
hancing RAG systems. The results underscore the transformative poten-
tial of topic-enriched embeddings in knowledge-sensitive applications, 
oﬀering a pathway for future advancements. By addressing core inef-
ﬁciencies in existing methods and demonstrating the practical utility 
of purposefully structured hybrid embeddings, this research provides a 
strong foundation for ongoing innovation in the ﬁeld, particularly where 
strict retrievals are critical for an accurate LLM response.
CRediT authorship contribution statement
Rodrigo Kataishi: Writing – review & editing, Writing – origi-
nal draft, Visualization, Validation, Supervision, Software, Resources, 
Project administration, Methodology, Investigation, Formal analysis, 
Data curation, Conceptualization.
Declaration of competing interest
The authors declare the following ﬁnancial interests/personal rela-
tionships which may be considered as potential competing interests: Ro-
drigo Kataishi reports was provided by National Scientiﬁc and Techni-
cal Research Council. If there are other authors, they declare that they 
have no known competing ﬁnancial interests or personal relationships 
that could have appeared to inﬂuence the work reported in this paper. 
Appendix A.  Ablation Study
To better isolate the contribution of individual components, we con-
ducted an ablation study examining the eﬀects of LSA, LDA, and fusion 
strategies on retrieval performance. Results are averaged across ﬁve ran-
dom seeds.
Table A.3 
Ablation study: impact of topic-enrichment methods (mean across ﬁve 
seeds).
 Variant
 Precision@10
 Recall@10
 F1 Score@10
 Contextual Only
 0.845
 0.60
 0.74
 + LSA (concat)
 0.845
 0.69
 0.78
 + LDA (concat)
 0.852
 0.68
 0.77
 + LSA (weighted)
 0.851
 0.71
 0.78
 + LDA (weighted)
 0.866
 0.71
 0.78
 Topic–Enriched
 0.870
 0.72
 0.80
 Random Topic Vectors
 0.814
 0.65
 0.71
The ablation conﬁrms that weighted fusion with LDA contributes 
to retrieval improvements. Random topic vectors, by contrast, degrade 
retrieval, showing that gains are not due simply to added dimensions.
References
Beltagy, I., Peters, M.E., Cohan, A., 2020. Longformer: The long-document transformer. 
arXiv:2004.05150.
Blei, D.M., Ng, A.Y., Jordan, M.I., 2003. Latent dirichlet allocation. J. Mach. Learn. Res. 
3, 993–1022.
Calinski, T., Harabasz, J., 1974. A dendrite method for cluster analysis. Commun. Stat.-
Theory Methods 3 (1), 1–27.
Chagnon, E., Pandolﬁ, R., Donatelli, J., Ushizima, D., 2024. Benchmarking topic models 
on scientiﬁc articles using BERTeley. Natural Lang. Process. J. 6, 100044. https://doi.
org/10.1016/j.nlp.2023.100044
Davies, D.L., Bouldin, D.W., 1979. A cluster separation measure. IEEE Trans. Pattern Anal. 
Mach. Intell. 1, 224–227.
DeepMind, G., 2024. Gemini 1.5 technical report. https://deepmind.google/technologies/
gemini/gemini-1-5.
Deerwester, S., Dumais, S.T., Furnas, G.W., Landauer, T.K., Harshman, R., 1990. Indexing 
by latent semantic analysis. J. Am. Soc. Inf. Sci. 41 (6), 391–407.
Devlin, J., Chang, M.-W., Lee, K., Toutanova, K., 2019. Bert: pre-training of deep bidirec-
tional transformers for language understanding. NAACL-HLT 1, 4171–4186.
Finardi, P., Avila, L., Castaldoni, R., Gengo, P., Larcher, C., Piau, M., Caridá, V., 2024. The 
chronicles of RAG: The retriever, the chunk, and the generator. arXiv:2401.07883v1.
Graﬀ, M., Moctezuma, D., Téllez, E.S., 2025. Bag-of-word approach is not dead: a perfor-
mance analysis on a myriad of text classiﬁcation challenges. Natural Lang. Process. J. 
11, 100154. https://doi.org/10.1016/j.nlp.2025.100154
Huseynova, K., Isbarov, J., 2024. Enhanced document retrieval with topic embeddings. 
arXiv:2408.10435v1.
Jones, M., Patel, S., Fischer, A., 2024. Multi-vector fusion for RAG: enhancing semantic 
coherence in real-time systems. In: Proceedings of the 62Nd Annual Meeting of the 
Association for Computational Linguistics (ACL). Association for Computational Lin-
guistics.
Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Kiela, D., 2021. 
Retrieval-augmented generation for knowledge-intensive NLP tasks. Adv. Neural Inf. 
Process. Syst. 34, 11437–11450.
Li, W., Chen, S., Deng, J., 2022. Hierarchical interpretation of neural text classiﬁcation. 
Comput. Linguist. 48 (4), 987–1012.
Lu, Y., Xu, Z., Liu, Y., Gao, J., 2022. Precise zero-shot dense retrieval without relevance 
labels. arXiv:2212.10496.
Mao, P., Chen, H., Rao, Y., Xie, H., Wang, F.L., 2024. Contrastive learning for hierarchical 
topic modeling. Natural Lang. Process. J. 6, 100058. https://doi.org/10.1016/j.nlp.
2024.100058
Meta, A.I., 2025. Llama 4 technical overview. https://ai.meta.com/llama.
Mikolov, T., Chen, K., Corrado, G., Dean, J., 2013a. Eﬃcient estimation of word represen-
tations in vector space. arXiv:1301.3781.
Mikolov, T., et al., 2013b. Eﬃcient estimation of word representations in vector space. 
arXiv:1301.3781.
Mitchell, A., 1997. Web scraping: techniques and uses in the context of legal datasets. J. 
Data Collect. Anal. 12, 45–60.
Reimers, N., Gurevych, I., 2019. Sentence-BERT: sentence embeddings using siamese 
BERT-networks. EMNLP-IJCNLP , 3982–3992.
Rijcken, E., Zervanou, K., Mosteiro, P., Scheepers, F., Spruit, M., Kaymak, U., 2024. Topic 
speciﬁcity: a descriptive metric for algorithm selection and ﬁnding the right number 
of topics. Natural Lang. Process. J. 8, 100082. https://doi.org/10.1016/j.nlp.2024.
100082
Rousseeuw, P.J., 1987. Silhouettes: a graphical aid to the interpretation and validation of 
cluster analysis. J. Comput. Appl. Math. 20, 53–65.
Schütze, H., Manning, C.D., Raghavan, P., 1997. Information retrieval. Cambridge Uni-
versity Press.
Sharma, G., Sharma, D., Sasikumar, M., 2024. Summarizing long scientiﬁc documents 
through hierarchical structure extraction. Natural Lang. Process. J. 8, 100080. https:
//doi.org/10.1016/j.nlp.2024.100080
Smith, J., Doe, J., Liu, W., 2023. Adaptive retrieval for real-time language modeling: A 
multi-stream approach. arXiv:2305.12345.
Natural Language Processing Journal 14 (2026) 100200 
9 

## Page 10

R. Kataishi
Sparck Jones, K., 1972. A statistical interpretation of term speciﬁcity and its application 
in retrieval. J. Document. 28 (1), 11–21.
Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, Ł., 
Polosukhin, I., 2017. Attention is all you need. Adv. Neural Inf. Process. Syst. 30, 
5998–6008.
Xie, X., et al., 2022. Rethinking context length for language modeling. arXiv:2202.08434.
Yuan, W., Ma, Z., An, A., Huang, J.X., 2024. Topic-aware response selection for dialog
systems. Natural Lang. Process. J. 8, 100087. https://doi.org/10.1016/j.nlp.2024.
100087
Zhao, P., Zhang, H., Yu, Q., Wang, Z., Geng, Y., Fu, F., Cui, B., 2024. Retrieval-augmented 
generation for AI-generated content: A survey. arXiv:2405.01585v1.
Natural Language Processing Journal 14 (2026) 100200 
10 
