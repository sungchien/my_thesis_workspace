## Page 1

RAPTM: RETRIEVAL-AUGMENTED PROMPTING FOR SHORT-TEXT TOPIC MODELING
Rui Wang1, Ziang Li1, Shiyu Sun1, Guozi Sun1, Haiping Huang1,∗, Jialin Yu2, Yuxiang Zhou3, Philip Torr2
1School of Computer Science, Nanjing University of Posts and Telecommunications
2Department of Engineering Science, University of Oxford
3School of Electronic Engineering and Computer Science, Queen Mary University of London
ABSTRACT
Advances in short-text topic modeling often utilize large
language models, either to expand the data or to summarize
topics, to mitigate data sparsity.
However, expansion can
hallucinate irrelevant content, while summarization often in-
troduces out-of-vocabulary (OOV) terms that do not appear
in the corpus. In this paper, we propose a novel Retrieval-
Augmented Prompting Topic Model (RAPTM), which ad-
dresses these limitations through retrieval-augmented prompt-
ing and a contextualized topic-word mining procedure based
on dynamic word representations from a language model.
Extensive experiments on two news headline datasets demon-
strate that our approach outperforms state-of-the-art models
in both topic coherence and diversity metrics. Moreover, its
superior performance in clustering shows that RAPTM can
produce informative and well-separated topic representations.
Index Terms— Short Text Modeling, Retrieval Aug-
mented Generation, Large Language Models, Prompting
1. INTRODUCTION
Short-text data such as news headlines, tweets, and user
reviews are widely available and valuable for discovering
emerging topics, trends, and opinions. However, short texts
are inherently sparse and lack sufficient context, making
topic modeling on such data particularly challenging [1].
Traditional topic models such as Latent Dirichlet Allocation
(LDA) [2] and more recent neural variants like the Embed-
ding Clustering Regularized Topic Model (ECRTM) [3],
often fail to capture meaningful topics in this setting due to
limited word co-occurrence information.
To address this limitation, a range of approaches have
been proposed. Yan et al. relax the topic mixture assumption
of LDA by modeling the generation of word-co-occurrence
patterns directly and propose the probabilistic Biterm Topic
Model (BTM) [4]. In contrast, Nguyen et al. integrate global
clustering context information into the modeling process and
propose the Global Clustering Contexts Topic Model (Glo-
COM) [5]. Researchers have also explored leveraging contex-
tualized neural representations, for example the Disentangled
Contextualized-neural Topic Model (DisCTM) [6].
More
recently, with the advent of large language models (LLMs),
* Corresponding author.
BBC Headlines, etc.
RAPTM
Reference Corpus
Data Sparsity
❌
LLM-TM[2024],
LLM-TE[2024], 
LLM-ITL[2025],etc.
Short-Text
Corpus
BTM[2014],
PVTM[2024],
Data Expansion
Topic Summarization
 Limitation 2: Direct Topic
Extraction and Out-Of-
Vocabulary Topic Representation
 Limitation 1: Introduce Noise and
Distort Data Distribution
Fig. 1. Key limitations of different strategies for combating
data sparsity in advanced short-text topic models.
two complementary strategies have emerged.
The first is
expansion-based approaches, where LLMs are employed to
extend short texts into longer sequences; for example, Akash
et al.
introduce the Prefix-tuned Variational Topic Model
(PVTM) [7], based on an autoencoding framework [8]. The
second is direct topic extraction approaches, which rely on
prompt engineering to guide LLMs in generating topic words
or summaries from the raw corpus; representative exam-
ples include the LLM-driven Topic Extraction (LLM-TE) [9]
model and the LLM-based Topic Model (LLM-TM) [10].
However, these approaches still face the following lim-
itations: 1). Expansion-based approaches fail to ensure se-
mantic consistency between the original short texts and their
extended versions, often introducing noisy information and
distorting the original corpus distribution. 2). Direct topic
extraction approaches typically operate on sparse original in-
puts and frequently generate out-of-vocabulary (OOV) words,
which reduces the coherence and interpretability of the result-
ing topics.
Thus, to address the above limitations, we propose
the novel Retrieval-Augmented Prompting Topic Model
(RAPTM) for short text topic modeling. Specifically, RAPTM
first produces semantically relevant demonstrations by re-
trieving documents from an external reference corpus to en-
rich the local context and generates the corresponding topical
summaries for each document using the retrieval-augmented
summarization prompt.
This step mitigates the noise and
semantic drift commonly introduced by expansion-based ap-
proaches.
It then analyzes the topical summaries—which
contain only the relevant topical information, with extrane-
ous words from the original text filtered out—and iteratively
infers a set of topic names using a batch-wise topic-name
generation prompt. Subsequently, it aligns each document
with the inferred topic name that shares the highest seman-
tic relevance using a topic alignment prompt and constructs

## Page 2

Prompt
Generation
Topic Name
Embedding Model & Vectorization
Vectors & Indexing
Retrieval
Promp
Topic
Summaries
...
    Topic
Names
Topic
Names
Topic
Names
...
...
Sport
Politics
War
...
Pretrained Transformer Language Model
Corpus
Reference
...
Text Embedding
Embedding of the 1st Topic Sport
Embedding of the 2nd Topic Politics
Embedding of the K-th Topic War
Embeddings of
Averaging & Normalization
Retrieval-Augmented Topical
Summarization
Iterative Topic Name
Generation
Contextualized Topic Words
Mining
Summarization
Topic-Word
Distribution
Politics
War
Sport
player
win
versus
...
...
vote
election
regime
conflict
battle
army
Batch
Batch 1
Batch 2
Sport
Politics
War
Topic 1
...
...
Topic 2
Topic
Topic 1
...
...
Topic 2
Topic
Topic 1
...
...
Topic 2
Topic
...
Corpus
Document-Level
Topic Alignment
Demonstration
Set
Topic
Topic
Alignment
Prompt
Semantic Correlation
Computation in
Representation Space
Matrix
Semantic Correlation
Metrixes
...
Fig. 2. The framework of the Retrieval-Augmented Prompting Topic Model (RAPTM).
the topic-specific corpus. Finally, RAPTM employs a trans-
former [11] to produce contextualized word representations
for the corpus and designs a contextualized topic mining pro-
cedure, which mitigates the OOV issue commonly observed in
direct topic extraction approaches and improves topic quality.
The main contributions of this work are summarized as:
• We propose the novel Retrieval-Augmented Prompting
Topic Model (RAPTM), which is, to our best knowl-
edge, the first attempt at incorporating the retrieval-
augmented prompting for short text modeling.
• RAPTM enriches the local context of short texts
through retrieval-augmented prompting, which en-
hances the quality of topical summaries and improves
the accuracy of subsequent topic-name generation and
topic alignment. Moreover, it incorporates contextual-
ized word representations into the topic-word mining
process, thereby improving topic interpretability.
• Experimental results on two headline datasets confirm
the effectiveness of RAPTM for short-text modeling,
as measured by topic coherence and diversity metrics.
Moreover, its superior performance in text clustering
shows that RAPTM produces more informative docu-
ment–topic distributions than state-of-the-art baselines.
2. METHODOLOGY
As depicted in Figure 2, our proposed RAPTM consists
of four main components: 1).
Retrieval-Augmented Top-
ical Summarization: For each document x in the corpus
D, this module first retrieves a set of semantically relevant
demonstrations Dx = {d1
x, d2
x, ..., dNd
x } 1 from the external
reference corpus DR to enrich its local context. It then ap-
plies a retrieval-augmented prompt Pr to generate a concise
topical summary sx that conveys the key semantic informa-
tion of the document, thereby constructing the summary set
S={sx1, sx2, ..., sxN }, N denotes the number of documents
in corpus D. 2). Iterative Topic Name Generation: Given
the topical summaries, this module employs a topic name
generation prompt Pg to iteratively infer and refine topic
names set T = {t1, t2, ..., tK}. 3). Document-Level Topic
Alignment: This module uses a topic alignment prompt Pa
1Nd is the number of demonstrations for each document and is set to 5.
to align each document x ∈D with the topic name t∗
x ∈T
that exhibits the greatest similarity, partitioning the corpus D
into topic-specific subsets Dk (k∈{1, 2, ..., K}). 4). Contex-
tualized Topic Word Mining: For the k-th topic, it generates
the topic-word distribution⃗ϕk based on contextualized word
representations of documents in Dk, produced by the trans-
former language model T . We will introduce the details of
these components below, repsectively.
2.1. Retrieval-Augmented Topical Summarization
To enrich the local context and distill key semantic informa-
tion from documents, RAPTM retrieves semantically similar
demonstrations from an external reference corpus DR and
generates a topical summary for each document using the
retrieval-augmented prompt Pr.
Concretely, given a corpus D and the reference corpus
DR, we first perform vectorization and indexing for docu-
ments in DR with the faiss library 2. Then, for each docu-
ment x in the corpus D, we retrieve and select top Nd docu-
ments that share highest semantic similarity with x from DR
to form the demonstration set Dx ={d1
x, d2
x, ..., dNd
x }. Subse-
quently, we utilize the retrieval-augmented topic summariza-
tion prompt Pr to analyze its textual content and produce the
corresponding topical summary sx using:
sx = Pr(x, Dx)
(1)
where the detailed design of Pr is shown in the Figure 3
(a), which follows the OpenAI released API 3. Obviously, we
could construct the corpus-level summary set S, which will
be further used to generate topic names.
2.2. Iterative Topic Name Generation
To alleviate the impact of non-topic words in the original text
and enable more accurate topic inference, we generate topic
names by analyzing topical summaries, from which noisy
information has already been filtered out. Moreover, topic
names are produced in a batch-wise manner to address the
input-length limitations of LLMs.
Specifically, given a batch of topical summaries S′ ⊂S,
to infer or refine a set of K topic names T ={t1, t2, ..., tK} 4,
2https://pypi.org/project/faiss/
3https://cookbook.openai.com/
4T is an empty set for the first batch.

## Page 3

Given a main news headline and five semantically related headlines
as auxiliary context, summarize the keyphrase or topical information
that best captures the main headline. 
(1) The output should focus on the  main headline, using the related 
      headlines only to enhance understanding if needed. 
(2) Output only the keyphrase or summary.
The headline is:{HeadLine}.  
The five semantically related news headlines are: {Reference Docs}
Topic Summarization Prompt :
You are an expert in text clustering and topic refinement. Given a list
contains {Target_K} topic names:{Topic Names}and a batch of sum-
maries:{Summaries}. Please refine an update the topic name list by
incorporating the summaries. 
Requirements:
(1) Topic names should be semantically distinct.
(2) You may rename, merge, or create topic names as needed.
(3) Please ONLY output the Topic Name list.
Topic Name Generation Prompt :
Given a news headline:{Healine} and a list of topic names:
{Topic Names}, assignonly one most semantically relevant topic
 name to the headline. Requirements:
(1) Assign exactly one topic that is most semantically relevant topic
      name to the headline.
(2) Output only the assigned topic name.
Topic Alignment Prompt :
(a)
(b)
(c)
Topic Summarization Prompt 
Topic Name Generation Prompt 
Topic Alignment Prompt 
Fig. 3. The detailed prompting of topic summarization (a), topic name generation (b), and topic assignment (c).
we employ the topic name generation prompt Pg with:
T = Pg(S′, K, T)
(2)
where K denotes the topic number, the topic name set T could
be updated and refined iteratively, tk represents name of the
k-th topic, details of Pg is shown in Figure 3 (b).
2.3. Document-Level Topic Alignment
Given the LLM-generated topic names T, this module aligns
each document with the most semantically relevant topic
name and constructs the topic-specific corpus Dk for subse-
quent topic-word extraction.
In detail, for each document x in the corpus D, we emply
a topic alignment prompt Pa to align it with the topic that
shares the highest similarity using:
t∗
x = Pa(x, T)
(3)
where t∗
x denotes the LLM-responded topic name, details of
Pa is shown in Figure 3 (c). Thus, we could partition the
corpus D according to topic assignments and form the topic-
specific corpus Dk (k ∈{1, 2, ..., K}).
2.4. Contextualized Topic Words Mining
Using the topic-specific corpus Dk (k∈{1, 2, ..., K}), we in-
ject the contextualized knowledge from the transformer into
the topic mining procedure to improve topic interpretability.
Concretely, for each topic tk, we first generate its topic
embedding⃗ek
t with the formulation:⃗
ek
t = 1
Nk
XNk
n=1 T (xk
n)
(4)
where xk
n denotes the n-th document in Dk, T (xk
n) is the con-
textualized representation of xk
n, which is computed by aver-
aging the contextualized word representations of all the words
in the document. Nk denotes the number of documents in Dk.
Then, for the v-th (v ∈{1, 2, ..., V }) word wv in the
vocabulary, we first generate contextualized word repre-
sentations of all its appearances in Dk using a transformer
T [11] and collect them in the word representation matrix
Ev ∈RH×Nwv . Here, H is the dimension of transformer rep-
resentation, Nwv denotes the number of times that word wv
appears in Dk. Thus, the semantic correlation cv,k between
word wv and the k-th topic tk could be calculated with:
cv,k =
1
Nwv
XNwv
n=1 cn
v,k =
1
Nwv
XNwv
n=1 cos(⃗en
v,⃗ek
t )
(5)
where⃗en
v denotes the contextualized word representation of
word wv for its n-th appearence, cn
v,k is the local semantic
correlation between the k-th topic and the n-th appearance of
wv. Similarly, we could compute the semantic correlations⃗ck
between the k-th topic and words in the vocabulary. Thus, the
topic-word distribution⃗ϕk of the k-th topic is computed with:⃗
ϕk = softmax(⃗ck)
(6)
where softmax(·) is the softmax normalization,⃗ϕk is the k-th
volumn of the topic-word distribution matrix Φ ∈RV ×K.
3. EXPERIMENTS
3.1. Experimental Setups
Datasets:
We use two headline datasets, which are the
TagMyNews 5 and HuffPostNews 6, to evaluate the RAPTM’s
performance. For the reference corpus, we utilize the Google-
News 7, which contains nearly 600k newspaper headlines.
The details of the preprocessed datasets are listed in Table 1:
Table 1. The statistics of the processed datasets.
Dataset
# Train
# Test
Vocabs
Avg. Length
# Labels
TagMyNews
11,003
3,000
7,804
4.66
7
HuffPostNews
14,589
3,000
10,144
5.61
42
Baselines: We choose the following state-of-the-art topic
modeling approaches as baselines:
LDA [2], BTM [4],
ECRTM [12], CWTM [13], GloCOM [5], DisCTM [6],
HiCOT [14], LLM-ITL [15], LLM-TE [9] and LLM-TM [10].
Evaluation Metrics: We follow [16] and choose four widely
used topic coherence metrics (CP , CA, NPMI and UCI),
calculated using the released Palmetto 8 library. Besides, we
follow [17] and utilize the Unique Term Rate (UTR) metric
to assess topic diversity. Additionally, for clustering perfor-
mance evaluation, we follow [18, 19] and employ Purity and
Normalized Mutual Information (NMI), using TopMost 9.
Implementation Details: We utilze the GPT-3.5-Turbo10
for topical summarization prompt Pr, topic name genera-
tion prompt Pg and the topic alignment prompt Pa. For the
embedding model employed in the summarization stage, we
utilize the BGE-M3 11. In the topic mining phase, we utilize
the MPNet [20] 12 to generate contextualized representations.
5https://github.com/cskarthik93/TagMyNews-Classification
6https://www.kaggle.com/datasets/rmisra/news-category-dataset
7https://www.kaggle.com/datasets/crxxom/daily-google-news
8https://github.com/dice-group/Palmetto
9https://github.com/BobXWu/TopMost
10https://openai.com/index/
11https://huggingface.co/BAAI/bge-m3
12https://huggingface.co/sentence-transformers/all-mpnet-base-v2

## Page 4

10
20
30
40
0.05
0.10
0.15
0.20
0.25
0.30
0.35
C_P on TagMyNews
10
20
30
40
0.14
0.15
0.16
0.17
0.18
0.19
0.20
0.21
0.22
C_A on TagMyNews
10
20
30
40
0.02
0.00
0.02
0.04
0.06
NPMI on TagMyNews
10
20
30
40
1.50
1.25
1.00
0.75
0.50
0.25
0.00
0.25
UCI on TagMyNews
10
20
30
40
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
C_P on HuffPostNews
10
20
30
40
0.12
0.14
0.16
0.18
0.20
0.22
C_A on HuffPostNews
10
20
30
40
0.02
0.00
0.02
0.04
0.06
0.08
NPMI on HuffPostNews
10
20
30
40
1.5
1.0
0.5
0.0
0.5
UCI on HuffPostNews
LDA
BTM
ECRTM
CWTM
GloCOM
DisCTM
HiCOT
LLM-ITL
LLM-TE
LLM-TM
RAPTM
Fig. 4. The comparison of topic coherence vs. topic numbers on both datasets.
TagMyNews
Models
LDA BTM ECRTM CWTM GloCOM DisCTM HiCOT LLM-ITL LLM-TE LLM-TM RAPTM
CP
0.096 0.140
0.182
0.199
0.258
0.268
0.159
0.235
0.184
0.196
0.341
CA
0.149 0.166
0.172
0.172
0.187
0.186
0.189
0.167
0.195
0.163
0.211
NPMI -0.012 0.005
0.010
0.005
0.019
0.042
0.001
0.033
0.015
0.026
0.064
UCI
-0.763 -0.426 -0.549
-0.688
-0.489
0.083
-1.026
0.023
-0.674
-0.347
0.321
UTR
0.586 0.599
0.710
0.701
0.814
0.852
0.715
0.564
0.813
0.774
0.870
HuffPostNews
Models
LDA BTM ECRTM CWTM GloCOM DisCTM HiCOT LLM-ITL LLM-TE LLM-TM RAPTM
CP
0.217 0.142
0.210
0.258
0.261
0.306
0.216
0.182
0.242
0.184
0.355
CA
0.192 0.194
0.175
0.177
0.194
0.193
0.187
0.144
0.193
0.152
0.209
NPMI 0.038 0.011
0.019
0.034
0.029
0.063
0.027
0.028
0.042
0.029
0.071
UCI
0.160 -0.147 -0.308
-0.086
-0.455
0.461
-0.066
0.133
-0.049
-0.383
0.493
UTR
0.764 0.480
0.676
0.788
0.843
0.879
0.628
0.574
0.723
0.829
0.921
Table 2. Average coherence and diversity values on datasets.
3.2. Experimental Results
Topic Quality Evaluation: We conduct extensive exper-
iments on TagMyNews and HuffPostNews datasets with
different topic number settings [10, 20, 30, 40].
Average
topic coherences (CP , CA, NPMI and UCI) and diver-
sity (UTR) values are listed in Table 2.
Additionally, to
expore if the variations of topic number settings will impact
the modeling performance, we present a coherence vs. topic
number comparison in Figure 4. From the statistics, we could
observe that our proposed RAPTM outperforms the state-of-
the-art baseline considering coherence and diversity metrics
across different topic number settings on both datasets. This
may be attributed to the following factors: 1).
Retrieval-
augmented topical summarization enriches the local context
of short-length documents and helps to produce informative
topic summaries. 2). Inferring topic names from informative
topical summaries effectively captures the semantic concepts
within the corpus, thereby enhancing the topic mining pro-
cess.
3).
Incorporating contextualized knowledge from a
transformer helps to improve topic interpretability.
Mean-
while, topics are mined from the topic-specific corpus Dk,
which addresses the OOV word limitation.
Text Clustering: To examine RAPTM’s performance on
downstream tasks, we conduct text clustering experiments on
the TagMyNews and HuffPostNews datasets. The numbers
of topics are set to 7 and 42, respectively, corresponding to
the number of categories. Comprision results on Purity [21]
and NMI [22] metrics are listed in Figure 5. It reveals that
RAPTM produces more informative document-topic dis-
tributions than baselines and accurately captures semantic
structure within the corpus.
Ablation Studies: As retrieval-augmented summarization
prompt Pr, topic name generation prompt Pg and trans-
former T are crucial for modeling performance, we conduct
LDA
BTM
ECRTM
CWTM
GloCOM
DisCTM
HiCOT
LLM-ITL
LLM-TE
LLM-TM
RAPTM
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Scores
Clustering comparison on TagMyNews & HuffPostNews
TagMyNews - Purity
TagMyNews - NMI
HuffPostNews - Purity
HuffPostNews - NMI
Fig. 5. Text clustering performance comparison.
ablation studies on these components on TagMyNews with
topic number set to 10, and results are presented in Table 3.
Here, ‘RAPTM-Pr’ denotes the exclusion of the retrieval-
agumentation mechanism, ‘RAPTM-Pg’ indicates that we
use the K-Means clustering to substitute Pg for topic name
generation. ‘RAPTM-MiniLM’ means that it uses MiniLM
embedding 13 in the topic mining phase.
Also, we only
present DisCTM’s value for clarity due to its superior per-
formance among baselines. We observe that RAPTM and its
variants sustainably outperforms the competitive DisCTM in
terms of coherence and diversity metrics.
Models
CP
CA NP MI UCI UT R
DisCTM
0.203 0.171
0.023
-0.162 0.980
RAPTM-Pr
0.321 0.206
0.056
0.148 0.970
RAPTM-Pg
0.342 0.213
0.068
0.224 1.000
RAPTM-MiniLM 0.343 0.222
0.070
0.265 1.000
RAPTM
0.357 0.218
0.071
0.291 1.000
Table 3. Results of ablation studies on TagMyNews.
4. CONCLUSION
In this paper, we propose the Retrieval-Augmented Prompt-
ing Topic Model (RAPTM), a novel approach that integrates
retrieval-augmented prompting to address a key challenge in
short-text modeling: data sparsity. To further enhance topic
interpretability, it incorporates contextualized knowledge
from transformers into the topic-mining process. Extensive
experimental results on two datasets validate the effectiveness
of RAPTM in discovering high-quality topics from headlines,
as measured by topic coherence and diversity metrics. More-
over, its superior performance in text clustering demonstrates
that RAPTM is able to produce more informative and well-
separated document–topic representations.
13https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

## Page 5

5. ACKNOLEDGEMENTS
This work is supported by the National Natural Science
Foundation of China (Grant No.
62102192), the fellow-
ship of China Postdoctoral Science Foundation (Grant No.
2022M710071), the Fundamental Research Funds for the
Central Universities of China (Grant Nos. PA2025IISL0107
and aiia-24-01) and the Innovation and Entrepreneurship Pro-
gram of Jiangsu Province (Grant No. JSSCBS20210530). JY
acknowledges support from Microsoft Ltd.
6. REFERENCES
[1] Jipeng Qiang, Zhenyu Qian, Yun Li, Yunhao Yuan, and
Xindong Wu,
“Short text topic modeling techniques,
applications, and performance: A survey,” IEEE Trans.
Knowl. Data Eng., vol. 34, no. 3, pp. 1427–1445, 2022.
[2] David M. Blei, Andrew Y. Ng, and Michael I. Jordan,
“Latent dirichlet allocation,” J. Mach. Learn. Res., vol.
3, pp. 993–1022, 2003.
[3] Xiaobao Wu, Xinshuai Dong, Thong Thanh Nguyen,
and Anh Tuan Luu, “Effective neural topic modeling
with embedding clustering regularization,” in ICML, 23-
29 July, Hawaii, USA, 2023, pp. 37335–37357.
[4] Xiaohui Yan, Jiafeng Guo, Yanyan Lan, and Xueqi
Cheng, “A biterm topic model for short texts,” in WWW,
Brazil, May 13-17, 2013, pp. 1445–1456.
[5] Quang Duc Nguyen, Tung Nguyen, Duc Anh Nguyen,
Linh Ngo Van, Sang Dinh, and Thien Huu Nguyen,
“Glocom: A short text neural topic model via global
clustering context,” in NAACL-HLT, Albuquerque, New
Mexico, USA, April 29 - May 4, 2025, pp. 1109–1124.
[6] Rui Wang, Xing Liu, Yanan Wang, Shuyu Chang,
Yuanzhi Yao, and Haiping Huang,
“Mining topics
towards chatgpt using a disentangled contextualized-
neural topic model,”
in WSDM, Hannover, Germany,
March 10-14, 2025, pp. 539–548.
[7] Pritom Saha Akash and Kevin Chen-Chuan Chang, “En-
hancing short-text topic modeling with llm-driven con-
text expansion and prefix-tuned vaes,”
in Findings
of EMNLP, Miami, USA, November 12-16, 2024, pp.
15635–15646.
[8] Diederik P. Kingma and Max Welling, “Auto-encoding
variational bayes,” in ICLR, Banff, AB, Canada, April
14-16, 2014.
[9] Yida Mu, Chun Dong, Kalina Bontcheva, and Xingyi
Song,
“Large language models offer an alternative
to the traditional approach of topic modelling,”
in
LREC/COLING 20-25 May, Torino, Italy, 2024, pp.
10160–10171.
[10] Tomoki Doi, Masaru Isonuma, and Hitomi Yanaka,
“Topic modeling for short texts with large language
models,”
in ACL, Bangkok, Thailand, August 11-16,
2024, pp. 21–33.
[11] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and
Kristina Toutanova, “BERT: pre-training of deep bidi-
rectional transformers for language understanding,” in
NAACL-HLT, Minneapolis, MN, USA, June 2-7, 2019,
pp. 4171–4186.
[12] Xiaobao Wu, Chunping Li, Yan Zhu, and Yishu Miao,
“Short text topic modeling with topic distribution quan-
tization and negative sampling decoder,” in EMNLP, On-
line, November 16-20, 2020, pp. 1772–1782.
[13] Zheng Fang, Yulan He, and Rob Procter,
“CWTM:
leveraging contextualized word embeddings from BERT
for neural topic modeling,” in LREC/COLING, 20-25
May, 2024, Torino, Italy, 2024, pp. 4273–4286.
[14] Hoang Tran Vuong, Tue Le, Tu Vu, Tung Nguyen,
Linh Ngo Van, Sang Dinh, and Thien Huu Nguyen,
“Hicot:
Improving neural topic models via optimal
transport and contrastive learning,” in Findings of ACL,
Austria, July 27-August 1, 2025, pp. 13894–13920.
[15] Xiaohao Yang, He Zhao, Weijie Xu, Yuanyuan Qi, Jue-
qing Lu, Dinh Phung, and Lan Du, “Neural topic mod-
eling with large language models in the loop,” in ACL,
Austria, July 27 - August 1, 2025, pp. 1377–1401.
[16] Michael R¨oder, Andreas Both, and Alexander Hinneb-
urg, “Exploring the space of topic coherence measures,”
in WSDM, Shanghai, China, February 2-6. 2015, pp.
399–408, ACM.
[17] Rui Wang, Deyu Zhou, Haiping Huang, and Yongquan
Zhou, “MIT: mutual information topic model for diverse
topic extraction,” IEEE Trans. Neural Networks Learn.
Syst., vol. 36, no. 2, pp. 2523–2537, 2025.
[18] Liang Du, Yukai Shi, Yan Chen, Peng Zhou, and Yuhua
Qian, “Fast and scalable incomplete multi-view cluster-
ing with duality optimal graph filtering,” in MM, Mel-
bourne, VIC, Australia, 28 October- 1 November, 2024,
pp. 8893–8902.
[19] Xiaobao
Wu,
Thong
Nguyen,
Delvin
Zhang,
William Yang Wang, and Anh Tuan Luu,
“Fastopic:
Pretrained transformer is a fast, adaptive, stable, and
transferable topic model,” in NeurIPS 2024, Vancouver,
BC, Canada, December 10 - 15, 2024.
[20] Kaitao Song, Xu Tan, Tao Qin, Jianfeng Lu, and Tie-
Yan Liu, “Mpnet: Masked and permuted pre-training
for language understanding,” in NeurIPS, December 6-
12, virtual, 2020.

## Page 6

[21] Bin Cao, Chen Yang, Kaibo He, Jing Fan, Honghao
Gao, and Pengjiang Qian, “Internal purity: A differen-
tial entropy-based internal validation index for crisp and
fuzzy clustering validation,” IEEE Trans. Fuzzy Syst.,
vol. 32, no. 10, pp. 5660–5673, 2024.
[22] Zhiyuan Dang, Cheng Deng, Xu Yang, Kun Wei, and
Heng Huang, “Nearest neighbor matching for deep clus-
tering,” in IEEE Conference on Computer Vision and
Pattern Recognition, CVPR 2021, virtual, June 19-25,
2021, 2021, pp. 13693–13702.
