## Page 1

Received 17 February 2026, accepted 26 February 2026, date of publication 5 March 2026, date of current version 10 March 2026.
Digital Object Identifier 10.1109/ACCESS.2026.3670898
Explainable Topic Modeling for Tracking User
Interests Related to Social Events
HUU HOAN LE
, RYOSUKE HARAKAWA
, (Member, IEEE),
AND MASAHIRO IWAHASHI
, (Senior Member, IEEE)
Department of Electrical, Electronics and Information Engineering, Nagaoka University of Technology, Nagaoka 940-2188, Japan
Corresponding author: Ryosuke Harakawa (harakawa@vos.nagaokaut.ac.jp)
This research was partially supported by JSPS KAKENHI Grant Number JP23K28193, JSPS Program for Forming
Japan’s Peak Research Universities (J-PEAKS) Grant Number JPJS00420240017 and SPRIX Inc.
ABSTRACT We propose an explainable topic modeling method that tracks user interests to elucidate their
association with social events while ensuring high reliability and low computational cost. Conventional
methods capture changes in topic distribution over time but cannot distinguish whether these changes are
related to social events or unrelated temporal variations. Additionally, recent advances in large language
models (LLMs) have enhanced topic explanation, but they remain computationally intensive and prone to
hallucination. Thus, our method introduces graphical lasso-guided iterative principal component analysis
(GLIPCA) and retrieval augmentation generation (RAG) into a topic modeling framework. We regard
keyword frequencies from Google Trends as a time series. First, GLIPCA separates event-related trends
from unrelated temporal variations by clustering time series with similar waveforms and removing indirect
correlations from unrelated major trends. Second, RAG reduces the hallucination effect and computational
cost by restricting topic label generation to the most relevant documents. Additionally, we use LLMs to
analyze the relationship between time series and words, which were rarely addressed in previous studies.
We conducted experiments using a Vietnamese newspaper and Google Trends data to study the Tet holiday
and APEC in Vietnam in 2017. The results show that our proposed method effectively extracted topics
before, during, and after event. These findings are consistent with the Vietnamese socio-cultural context
(e.g., focus on shopping before Tet and the return to work after Tet). This demonstrates that our method
explored data-driven insights that allowed for systematic and quantitative descriptions of changes in user
interests rather than only qualitative observations.
INDEX TERMS Topic modeling, trend clustering, large language model, prompting.
I. INTRODUCTION
Information from the Internet (e.g., users’ posts and searches)
acts as social sensing that enables the observation of changes
in human-social interactions [1], [2], [3], [4], [5]. Tracking
user interests driven by social events reflects objective
observations of users’ responses to social events. This
provides an overview of human behavior that supports
decision-making about future countermeasures.
In many studies, topic modeling methods [6], [7], [8]
identify latent topics that represent user interests. These
methods use statistical or natural language processing (NLP)
techniques in the extraction of topics from textual data.
The associate editor coordinating the review of this manuscript and
approving it for publication was Senthil Kumar
.
Recent advances in large language models (LLMs) [9],
[10], [11], [12] have enabled the definition of topics
that are more explanatory compared with those defined
using traditional methods that typically represent topics
as discrete keywords. Moreover, the dynamic topic model
(DTM) [13], [14], [15] was introduced to focus on tracking
topic evolution by presenting changes in the distribution of
topics across slices of time [16] or the topics’ occurrence over
time [15].
Unlike previous researchers, our goal is to clarify how
changes in user interests related to social events are
reflected in newspapers. Figure 1 shows an overview of the
contribution of this study, with textual data and time series
data as the input, and an explanation of the relationship
between topics and social events as the output.
36548
 2026 The Authors. This work is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 License.
For more information, see https://creativecommons.org/licenses/by-nc-nd/4.0/
VOLUME 14, 2026

## Page 2

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
FIGURE 1. Overview of the contribution of this study: our method enables the combination of text data from newspapers and time series data from
Google Trends. By introducing graphical lasso-guided iterative principal component analysis (GLIPCA) and retrieval augmentation generation (RAG),
we can extract topics according to trends related to social events. Additionally, the LLM also provides a brief explanation of the relationship between the
trend and topics. Thus, we can automatically derive new insights about the interaction between users and events.
We analyze text data from a Vietnamese newspaper
corpus [17] and time series data from Google Trends [18].
In particular, information from newspapers reflects promi-
nent social issues, and the views and orientations of the
issuing agency (publisher), while Google Trends provides
information on search frequency, which reflects the level of
interest of users in topics. A combination of these sources
allows us to explore the relationship between user interests
and the actual developments of social events through a
newspaper.
However, existing methods cannot distinguish whether
user interests are related to social events or unrelated temporal
variations. This is because they cannot establish the trend
corresponding to social events. The detection of these trends
is important in the determination of which events are related
to topics and also allows for an overview of how topics change
daily. By contrast, LLM methods enhance topic explanation,
but require a high computational cost, in addition to the risk of
hallucination [10]. Hallucination is a phenomenon in which
an LLM generates incorrect information in the source data,
but presents it as correct.
To overcome these difficulties, we introduce graph-
ical lasso-guided iterative principal component analysis
(GLIPCA) [19] and retrieval augmentation generation
(RAG) [20] into the topic modeling task. Topic modeling
plays a role in extracting user interests. Meanwhile, it is
necessary to introduce the time series of topics to detect social
events that influence user interests. In particular, GLIPCA
is effective at detecting social events by removing irrelevant
trends. By contrast, traditional methods, such as k-shape [21],
k-means [22], [23], cannot remove irrelevant trends. Addi-
tionally, we adopt the RAG framework instead of relying
solely on the LLM. The use of RAG maintains the power
of the LLM and the high reliability of generation because it
enables users to retrieve the original corpus. By incorporating
topic extraction through keyword-based retrieval, RAG also
reduces computational intensity compared with using the
LLM alone for topic generation. Consequently, our proposed
method allows the extraction of topics related to social
events while maintaining topic explainability and reducing
computational costs and hallucination risks.
To demonstrate the effectiveness of the method, we exper-
imented with Vietnamese documents from the Binhvq News
Corpus [17] with the query ‘‘Tet’’ for Tet holiday,1 query
‘‘APEC’’ for APEC event2 and people’s interests over time
from Google Trends [18].
To summarize, the main contributions are as follows:
• By incorporating time series features into users’ interest
analysis, we applied GLIPCA to remove indirect
correlations of unrelated events. Thus, its combination
with topic modeling improves the effectiveness of the
extraction of topics related to social events.
• In this study, we leveraged RAG to enhance the level
of explainability with the high reliability of topic labels.
Additionally, unlike existing methods, our method
involves inputting time series analysis into the LLM
to interpret the dynamic features of time series. Thus,
the LLM allows for the effective representation of
a coherent discourse about the relationship between
events (trends) and user interests (extracted topics).
The structure of this article is as follows: In Section II,
we survey related work, including previous topic modeling
methods. In Section III, we explain the experimental dataset.
1Tet, also known as Lunar New Year, is the most important holiday in
Vietnam. The main holiday occurs from January 1 to January 10 of the lunar
calendar. Popular activities during Tet include visiting relatives, shopping,
preparing food, and decorating.
2APEC stands for Asia-Pacific Economic Cooperation, an economic
forum among Pacific Rim countries aimed at promoting economic and
political relations. The APEC Economic Leaders’ Meeting is held annually,
and the 2017 meeting took place in Vietnam.
VOLUME 14, 2026
36549

## Page 3

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
In Section IV, we introduce the proposed method for topic
modeling in detail. In Section V, we present the experimental
results on the Vietnamese newspaper and compare them with
those of other methods. We discuss the experimental results.
Finally, we conclude the paper and mention future work in
Section VI.
II. RELATED WORK
Topic modeling for social event analysis supports the
exploration of meaningful insights from society and human
behavior. The origins of topic modeling methods were
statistical-based methods, such as latent Dirichlet allocation
(LDA) [24]. For instance, Faizah and Lin [25] used LDA
and agglomerative clustering to track the response of people
from different countries to COVID-19 vaccination during
different stages of time. However, LDA-based methods can
generate ambiguous topics because the model does not truly
understand the semantic meaning of keywords.
To overcome this problem, methods that use embedding-
based topic modeling (e.g., Top2Vec [26], BERTopic [15],
and FASTopic [27]) were developed to extract latent
topics based on the semantic features of the corpus.
Specifically, they represent documents/words as embeddings
(e.g., Word2Vec (W2V) [28] and bidirectional encoder
representations from transformers (BERT) [29]) and cluster
them into topics based on semantic similarity. Generally,
the aforementioned methods are only static topic modeling
approaches because they neglect the temporal aspect of
topics. This led to the emergence of the DTM approach [8],
[13], [14]. In several studies [30], [31], [32], researchers
have leveraged the ability of the DTM to track the evolution
of COVID-19-related topics from X (formerly known as
Twitter) and scientific reports. In another study [33], the
DTM was used to track changing hate narratives on the
Internet. However, these methods only reflect the general
trend of topics and cannot separate their fluctuations under
the influence of social events (see the example in Fig. 2 (a)).
In [34] and [35], an event is defined as a ‘‘burst’’ in the
event duration corresponding to the formation, maintenance,
and decay phases of the event. This means that when a
social event occurs, it can be observed as sharp peaks in
the time series. In [36], an event detection method using the
inverse document frequency (IDF) was proposed to track the
changes of important keywords over time. In the study [37],
graph clustering was used to detect events through keywords.
Groups of keywords that share the same event are linked
together by an edge based on their frequency of occurrence.
Fedoryszak et al. [38] obtained real-time events by clustering
entities extracted from documents. This clustering approach
is based on the frequency of the co-occurrence of entities.
However, most existing methods focus on the detection
of events based on sudden increases in the frequency of
occurrence of keywords, topics, or entities. Therefore, they
cannot distinguish between trends caused by seasonal events
and emerging trends caused by social events. Importantly,
we focus on emerging trends related to social events
FIGURE 2. Illustration of extracted topic trends between GLIPCA and the
previous method [15] from simulated data. Suppose the n documents are
all about the topic of shopping. We generate simulated data for the
number of searches of each article between November 15 and December
31 by randomly sampling from the normal distribution, in which some
signals have sharp peaks on Christmas Day (December 25) and others
have sharp peaks on Black Friday (November 28). Panels (a) and
(b) illustrate the formation of topic trends of the previous method and
GLIPCA. The vertical axis represents the frequency of user searches
(normalized to a scale of 0 to 1) and the horizontal axis represents the
events (Black Friday and Christmas) corresponding to the timeline. Panel
(a) shows that the trend of this topic peaks on ‘‘Black Friday’’ and
‘‘Christmas,’’ but it is not possible to separate ‘‘Black Friday’’-related
shopping from ‘‘Christmas’’-related shopping. Panel (b) shows the
respective start and end times of the ‘‘Black Friday’’-related and
‘‘Christmas’’-related shopping trends.
because they help to provide more innovative and fresh
information than other seasonal events. Harakawa et al. [19]
proposed GLIPCA, which enables the extraction of emerging
events characterized by sharp peaks by removing indirect
correlations between time series. Figure 2 illustrates the
difference between the trend extracted by GLIPCA and the
existing method [15].
Extending beyond simply representing topics as groups
of important keywords, recent methods have leveraged the
LLM to enhance the explainability of topics by assigning a
general name to the topic (i.e., topic labeling) that explains
the meaning of the topic narratively. References [9], [10],
[11], and [12]. However, the limitations are the ability of such
methods to process large numbers of tokens, in addition to the
effects of hallucination [10].
36550
VOLUME 14, 2026

## Page 4

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
FIGURE 3. Overview of the architecture of the proposed method, including panel (a). Architecture of the proposed method describes the topic
modeling procedure: (1) Documents are input into the preprocessing module. (2) Keywords from preprocessed documents are extracted by the
TF-IDF with a threshold. (3) Users interest in each keyword is considered as a time series and clustered by GLIPCA. (4) Keywords from each trend
are semantically clustered by BERT and affinity propagation. (5) From the topics, topic-relevant documents are retrieved. Topic labels are
generated based on a combination of retrieved documents and sets of keywords. (6) Finally, to capture the relationship between trends and
topics, LLM-generated descriptions of trends and topic labels are input into the LLM to analyze the trend topics. Panel (b) describes a topic
labeling module (step (5)). A set of keywords from each topic is converted into a topic embedding, from which nrelevant documents are retrieved.
Both the nrelevant documents and set of keywords are fed into the LLM to label the topic.
To achieve the goal of developing a model that extracts
explainable topics for tracking user interests related to social
events, we leverage GLIPCA’s trend-detection capabilities.
Additionally, we focus on reducing the effects of hallucina-
tion and the computational cost of LLMs to reliably provide
a new perspective on human behavior.
III. DATA ACQUISITION
Binhvq News Corpus [17] is a large source of newspaper
datasets, with approximately twenty million documents
from various Vietnamese newspapers. In our experiments,
we collected 14,625 Vietnamese documents from the Binhvq
News Corpus with the query ‘‘Tet’’ (Tet holiday in Viet-
namese) from January 14, 2017 to February 10, 2017 and
4,636 Vietnamese documents with the query ‘‘APEC’’ from
November 1, 2017 to November 30, 2017. We aimed to
identify user interests from these documents. Meanwhile,
we used Google Trends [18] as time series data to capture
users’ interest over time.
IV. METHODOLOGY
In this section, we introduce the proposed method’s archi-
tecture. Our method is divided into four main phases:
preprocessing and keyword extraction, time series processing
(TSP), semantic processing, and the RAG system. The
architecture of the proposed method is shown in Fig. 3.
Besides that, the space and time complexity of the model is
also shown in the Table 1.
A. PREPROCESSING AND KEYWORD EXTRACTION
We preprocessed the documents, including removing the
HTML format, changing the text to lowercase, removing
punctuation, morphological analysis, and removing stop-
words. We used Vietnamese stopwords from Kaggle.3
For morphological analysis, we used the library pyvi.4
Research [48] has demonstrated that retaining only nouns
can improve topic coherence (TC) and reduce the processing
time. Therefore, we only retained nouns in the documents.
To extract the keywords, we used the TF-IDF [49] to
evaluate the importance score of a word based on the
frequency of word w in a document and the entire dataset.
3https://www.kaggle.com/datasets/heeraldedhia/stop-words-in-28-
languages?select=vietnamese.txt
4https://github.com/trungtv/pyvi
VOLUME 14, 2026
36551

## Page 5

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
TABLE 1. The time (Comtime) and space (Comspace) complexity of each proposed method’s module. For each module, we assume that the model
complexity is determined by the dominant components (components with the highest complexity).
The TF-IDF is calculated as follows:
TF-IDF(w, d) = TF(w, d) × IDF(w),
(1)
where TF(w, d) is the frequency of keyword w in document
d and IDF(w) is the frequency of keyword w among all
documents.
The keywords obtained consisted of words that satisfied
the given threshold:
TF-IDF(w) ≥ThresholdTF−IDF
(2)
where TF-IDF(w) is the TF-IDF score of word w among
documents and ThresholdTF−IDF is the threshold used to cut
off the keywords.
B. TIME SERIES PROCESSING
In this study, time series are defined as normalized fre-
quencies collected from Google Trends, which correspond
to the set of keywords identified through the TF-IDF.
The mathematical form of time series is ftrend(w)
=
[f0(w), f1(w), f2(w), . . . , fM(w)] and ftrend ∼N(ftrend; µ, 6),
where M is the number of days in the time series. To extract
trends related to social events, it is essential to remove
noise as indirect correlations from unrelated major trends.
Therefore, we used GLIPCA as a TSP method for trend
clustering to extract trends and data refinements, thereby
removing indirect correlation.
To formulate direct and indirect correlation, GLIPCA uses
graphical lasso [50] to estimate the precision matrix under
sparse constraints. The function of graphical lasso is in (3):
ˆ6
−1 = arg max
6−1

ln det 6−1 −tr(S6−1) −ρ∥6−1∥1

,
(3)
where S is the sample covariance matrix. For trend clustering,
GLIPCA determines u = [u1, u2, . . . , uM]T , which satisfies
LTLu = λu,
(4)
where L is a partial correlation matrix calculated via the
precision matrix. Each value of vector u corresponds to
the hyperlink-induced topic search centrality [51] of each
keyword. Keywords that have a value in u are larger
than the defined threshold that belongs to the same trend.
We eliminate these keywords from the partial correlation
matrix by setting them to 0. We repeat the calculation of
the function (4) until no keywords satisfy the threshold.
After this process, the trends corresponding to the extracted
events include groups of keywords that tend to be similar.
To formulate the topics, we apply semantic processing in the
next step.
C. SEMANTIC PROCESSING
Each trend from GLIPCA includes keywords with a similar
waveform. Next, we model topics for each trend using an
NLP technique to cluster keywords that share the same
semantics into topics. Semantic features are represented
as fsemantic(w). To obtain this, we use BERT to create
embeddings by inputting the keywords into the BERT model:
fsemantic(w) = BERT(w).
(5)
36552
VOLUME 14, 2026

## Page 6

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
In this study, we use the pretrained model ‘‘VoVanPhuc/sup-
SimCSE-VietNamese-phobert-base’’5 with an output vector
size of 768.
To prevent the curse of dimensionality, we reduce the
dimensionality of the embedding vectors using UMAP [52].
Finally, we cluster the embeddings into topics via affinity
propagation (AP) [53]. AP clusters keywords into topics
using the similarity matrix. The preference score is set in
advance to determine whether a keyword is an exemplar
(center). In this study, we set the preference score as the
median of the similarity matrix. Thus, AP defines the number
of clusters automatically; therefore, it is appropriate for a
topic extraction task for which it is difficult to determine the
number of topics in advance.
Consequently, the output clusters represent the topics of
documents with a similar trend.
D. RAG SYSTEM
After semantic processing, we obtain topics related to events
represented as a set of keywords. Because of difficulties in
topic explanation, it is necessary to apply LLMs to label
the meaning of these sets of keywords. However, it has
a risk of hallucination. To address this, we integrate the
RAG system into labeling the meaning of topics because
researchers have demonstrated the efficiency of the reduction
of hallucination effects [54]. Additionally, to optimize the
required tokens, we restrict topic labels generated by a
specific number of documents instead of using all documents
in the corpus. By leveraging the LLM, our method also
enables a meaningful explanation of time series. Hence,
the method enables the automatic interpretation of the
relationship between events and Internet user interests.
This system includes two main modules: the retrieval
module and generator module. For the retrieval module,
RAG retrieves the top nrelevant relevant documents for topics.
To generate the query, we convert all keywords of the
topic into BERT embeddings and average them to generate
the topic’s embeddings. Next, we retrieve the top nrelevant
documents based on the similarity score between the topic’s
embeddings and the document’s embeddings.
Considering topic Ti = [wi0, wi1, . . . , wik] obtained in the
previous subsection, it includes k words wi. The embedding
of the j-th word from topic Ti is as follows:
embedding(wij) = BERT(wij).
(6)
The topic embedding of topic Ti is calculated as follows:
Topic_embedding(Ti) = 1
k
k
X
j=0
embedding(wij).
(7)
We can compute the similarity between topic Ti and
document d using the cosine similarity:
sim(Ti, d) = cosine_similarity(Ti, d).
(8)
5https://huggingface.co/VoVanPhuc/sup-SimCSE-VietNamese-phobert-
base
We select the top nrelevant documents that have the highest
similarity score for the topic embedding.
To highlight important information in documents, we use
an LLM to summarize the content of documents into a
sentence:
’’You are an expert in the field of data mining.
This is a Vietnamese article: {document}.
Requirements:
1. Summarize the following article in 100 keywords
2. Do not explain more
3. Only export in the correct format: [Summary]
Reply immediately, in the correct format above.’’
Then we provide the sets of topic keywords together
with summaries of relevant documents to the LLM for topic
labeling:
’’You are a topic classification system.
Topic keyword set:{a set of keywords of a topic}
Reference information from related documents:
{Summary of topic-relevant documents}
Requirements:
1. Assign a single general label to all keywords,
based on both keywords and reference information.
2. Do not explain more.
3. Do not add extra words.
4. Do not add line breaks or extra characters.
5. Only output in the correct format: [Label]
If not determined, reply: [Invalid].
Reply immediately, only one line, in the correct
format above.’’
Similarly, we feed the values of the trends into the model
to generate descriptions of their changes:
’’You are an expert in time series analysis.
This is the trend of topics extracted from articles in
Vietnam: {values of the trends}.
Please analyze the fluctuations of this trend, specif-
ically when this topic increases and decreases,
and on what day it peaks. The above trend series
corresponds to the period from {period of surveyed
time}. Just answer the above request without any
other comments.’’
Finally, to capture the relationship between topic trends
according to social events, we submit all generated descrip-
tions to the model for analysis:
’’You are an expert in event analysis in Vietnam.
During the period from {period of surveyed time},
there were prominent topics in Vietnam with the
following trends:
{labels of topics} — trend: {description of trends}
Please do the following:
1. Corresponding to the trends, what are the
prominent topics? (For example, phase A is
prominent for the topic xxx)
2. Analyze the shift in public interest in accordance
with trends: from which stage to which stage, the
public’s attention shifted from which topic to which
VOLUME 14, 2026
36553

## Page 7

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
topic. (In stage A, users were interested in the topic
xxx. Meanwhile, in stage B, users shifted to the
topic xxx)
3. Please detail the differences and similarities
in terms of topics between stages. (For example,
which topics were mentioned in the stages and
which topics only appeared in a certain stage)
4. Is there any relationship between these fluc-
tuations of trends and the social, economic, and
cultural context of Vietnam at that time?’’
Thus, the model outputs an explanation paragraph about the
relationships between trends, which represent events, and
topics, which represent user interests. From this, we easily
understand the new insights into online user interests and
social events.
V. EXPERIMENTAL RESULTS AND DISCUSSION
A. GROUND TRUTH DEFINITION
To demonstrate that our method enables the identification
of topics related to social events, we assigned keywords to
social events based on the sharp peaks of the time series of
the corresponding keywords. This approach was motivated
by findings in previous studies that the occurrence of each
social event is often signaled by a peak in the development of
that event [34].
1) TET HOLIDAY EVENT
Thus, we defined time series with sharp peaks as target trends
corresponding to the main event of the Tet holiday. The first
day of the Tet holiday in 2017 was January 28 and it was the
most important day. The survey time was from 14 days before
(January 14, 2017) to 14 days after (February 10, 2017) the
first day of the holiday. Therefore, we labeled time series
signals as three categories corresponding to Pre-Tet holiday,
Tet holiday, and Post-Tet holiday:
• The time series that has a peak from January 14 to
January 28 is defined as the Pre-Tet holiday.
• The time series that has a peak from January 28 to
February 06 is defined as the Tet holiday.
• The time series that has a peak from February 06 to
February 10 is defined as the Post-Tet holiday.
2) APEC EVENT
Similarly, the ground truth for the APEC 2017 event is
defined into three categories based on sharp peaks. Specif-
ically, the period under consideration is from November
1 to November 30. APEC Week took place from November
6 to November 11. Therefore, the period before and after
this phase will be considered Pre-APEC and Post-APEC.
Specifically as follows:
• The time series that has a peak from November 1 to
November 6 is defined as the Pre-APEC.
• The time series that has a peak from November 6 to
November 11 is defined as the APEC.
TABLE 2. Description of the comparative methods. The purpose is to
evaluate the quality of topics (output of (4) in Fig. 3) from two
perspectives: temporal and semantic features. The proposed methods are
shown in bold.
TABLE 3. Description of the comparative topic labeling methods (output
of (5) in Fig. 3). The purpose is to validate the effect of hallucination and
use of tokens. The proposed methods are shown in bold.
• The time series that has a peak from November 11 to
November 30 is defined as the Post-APEC.
B. COMPARATIVE METHODS
To demonstrate that only using semantic features cannot
extract topics related to social events, we verified our method
using BERTopic, which is a popular topic modeling method.
Additionally, we also compared using a combination of
semantic clustering and existing time series clustering (k-
mean and k-shape) with our proposed method. Next, to vali-
date the semantic quality of topics, we also benchmarked the
results against another word embedding method (Word2Vec)
and other topic models: BERTopic and Gemini LLM. The
details of the comparative methods are described in Table 2.
Finally, to evaluate the reliability of topics, we compared
RAG with the LLM models. We also experimented with
various LLM models (gpt-46 and gemma-3-4b-it7). The
details of the comparative methods are shown in Table 3.
6https://platform.openai.com/docs/models/gpt-4
7https://huggingface.co/google/gemma-3-4b-it
36554
VOLUME 14, 2026

## Page 8

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
TABLE 4. Prompt for topic extraction by Gemini. Seed topics are
understood as manually established topics that act as constraints, which
forces the model to map each article to one of the identified topics. This
limits the phenomenon of LLMs generating many variations of the same
topic, which makes it difficult to group and aggregate topics. For example,
topics such as ‘‘shopping’’ and ‘‘buying’’ represent the same consumer
concept, but the model can separate them into two separate groups if not
pre-oriented.
C. EXPERIMENTAL EVALUATION
To demonstrate the performance of the proposed method,
we evaluated the results by topic for two aspects: semantic
and temporal. Moreover, we conducted experiments to
demonstrate the application of RAG in providing highly reli-
able topic explainability while optimizing the computational
cost and reducing hallucination.
1) RESULTS FOR USER INTERESTS RELATED TO EVENTS
For the Tet holiday event, the result is illustrated in Fig. 4.
Our proposed method extracted three trends with peaks
corresponding to the red, blue, and green curves. The red
curve hit the highest peaks around January 25 and 26,
which is equivalent to the pre-Tet holiday, and included
29 topics. Next, the blue curve reached the highest peaks
around January 30 and February 2, which represents the Tet
holiday, with 23 topics. Finally, the green curve, with 7 topics,
peaked around February 8, which is equivalent to the post-Tet
holiday.
Meanwhile, the APEC event also yielded three trends:
green, blue, and red curves, corresponding to the period
before, during, and after the event. The extracted topics
and trends are shown in Fig. 5. Before APEC, the model
extracted 13 topics. During APEC, the trend peaked between
November 10th and 12th, including 15 topics. After the event
concluded, 22 topics were extracted.
From the extracted events and topics, we used RAG to
interpret the relationship between the extracted events and
topics. The detailed labels of topics are also shown in Table 5.
2) TOPIC QUALITY EVALUATION
In this study, we examine topics from both temporal and
semantic perspectives. Specifically, we consider the effect of
social events on interest in topics (temporal perspective); we
assume that each topic corresponds to a certain social event.
To assess this, we measure the degree to which each extracted
topic is aligned with social events by Purity:
Purity =
Pn
i=1 maxj
Topici ∩Eventj

N
,
(9)
where N is the number of keywords extracted by the topic
modeling model, Topici is the set of keywords that belong to
topic i and Eventj is the set of keywords that belong to event
j (ground truth). Ideally, if all keywords in a topic belong to a
single specific social event, Purity reaches its maximum value
of 1.
First, we chose suitable parameters for the proposed
method. Particularly, we set the range of ρ = {0.010,
0.012,..., 0.040} for GLIPCA. Additionally, we used the
moving average filter to smooth the time series. We set
the range of the length (MA) of {2, 3, . . . , 7}. The avarage
number of keywords for each topic is predetermined to
be more than 10 to ensure sufficient information reflecting
the topic’s content is provided. We also tested the TF-IDF
threshold on {0.2, . . . , 0.5}. We selected the parameter set
with the highest result for each TF-IDF threshold. Figure 6
shows the highest Purity corresponding to the TF-IDF
threshold for each event. The optimal values for the Tet
holiday event are MA = 2, ρ = 0.038, and TF-IDF threshold
= 0.4. Meanwhile, for the APEC event, MA = 5, ρ = 0.028,
and TF-IDF threshold = 0.2.
For a fair evaluation, we set the number of clusters =
3, MA = 2, and TF-IDF threshold = 0.4 (in case of Tet
holiday) and the number of clusters = 3, MA = 5, and TF-IDF
threshold = 0.2 (in case of APEC event) for the other time
series clustering methods.
We compared our method with conventional topic mod-
eling (e,g. BERTopic) and multimodal approaches that
integrate NLP and TSP. Table 6 shows the comparison
results between methods. We conclude that our proposed
method outperformed the compared methods by 0.5444 (Tet
holiday) and 0.4843 (APEC) of Purity. Meanwhile, using
only semantic features like BERTopic provided the lower
topic extraction efficiency in the social event context than
our method. The results also demonstrated that GLIPCA
provided better results than the traditional k-shape and k-
means.
We also compared our method with existing methods that
only use semantic features through the evaluation of the
semantic perspective using topic quality (TQ). We used two
parameters to characterize topics: TC [57], [58] and topic
diversity (TD) [59].
TC [57], [58] measures the degree of relatedness between
keywords in a topic (in-group evaluation):
TC = 1
K
K
X
k=1
CBERT (T),
(10)
where K is the total number of topics and CBERT (T) is the
coherence of each topic calculated by the BERT embedding
model. For a fair evaluation, we used another pretrained
BERT model ‘‘dangvantuan/vietnamese-embedding’’.8
TD [59] measures the degree of dissimilarity between
topics (out-group evaluation); that is, it measures the number
8https://huggingface.co/dangvantuan/vietnamese-embedding
VOLUME 14, 2026
36555

## Page 9

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
FIGURE 4. Results of the proposed method with the TF-IDF threshold = 0.4, ρ = 0.038, MA = 2, and nrelevant = 5. Panel (a) shows the result of
(3), (4) and (5) in Fig. 3, including trends and labeled topics. Topic labels are in bold, whereas keywords of topics remain in a regular font. Our
method extracted three trends corresponding to pre-Tet (red curve), Tet (blue curve), and post-Tet (green curve). Each trend included topics
identified by a topic label (the bold phrase) and a set of keywords. The details of the topic labels of each trend are shown in Table 5. Panel
(b) shows the relationship between users’ interest (topics) and social events (trends) (output of (6) in Fig. 3) was generated by gpt-4. The
introduction of time series and semantic features into the RAG system enabled the interpretation of similarities and differences between stages
of Tet events through textual discourse. This would allow ordinary users to easily understand the developments of social events in cyberspace.
FIGURE 5. Results of the proposed method with the TF-IDF threshold = 0.2, ρ = 0.028, MA = 5, and nrelevant = 5. Panel (a) shows the result of
(3), (4) and (5) in Fig. 3, including trends and labeled topics. Topic labels are in bold, whereas keywords of topics remain in a regular font. Our
method extracted three trends corresponding to pre-APEC (green curve), APEC (blue curve), and post-APEC (red curve). In this case, since MA =
5, the peak of the APEC event is shifted to the right compared to the actual APEC week period from November 6th to 11th. Each trend included
topics identified by a topic label (the bold phrase) and a set of keywords. The details of the topic labels of each trend are shown in Table 5.
Panel (b) shows the relationship between users’ interest (topics) and social events (trends) (output of (6) in Fig. 3) was generated by gpt-4. The
introduction of time series and semantic features into the RAG system enabled the interpretation of similarities and differences between stages
of APEC through textual discourse. This would allow ordinary users to easily understand the developments of social events in cyberspace.
of unique keywords between topics:
TD = nU
N ,
(11)
where nU denotes the total number of unique keywords across
all topics and N is the number of keywords extracted by the
topic modeling method.
To comprehensively evaluate the quality of the topics,
we define the TQ as the harmonic mean of TC and
TD:
TQ = 2 · TC · TD
TC + TD .
(12)
36556
VOLUME 14, 2026

## Page 10

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
TABLE 5. List of all the topic labels corresponding to each trend from Fig. 4 and Fig. 5. Generally, there are many similarities in topics between the pre-Tet
period (red curve) and during Tet (blue curve) related to culture and cuisine. The post-Tet period (green curve) has a clearer difference compared with the
previous periods because of the shift in attention to normal life activities. For the APEC event, topics such as APEC and business occurred throughout the
periods. In the pre-APEC period (green curve), a weather-related topic emerged due to the impact of Typhoon Damrey.
FIGURE 6. Parameter set-up: (a) Tet holiday event, (b) APEC event. For
each parameter (including MA, ρ) that achieves the highest Purity value
corresponds to each TF-IDF. To ensure a sufficient number of keywords to
reflect the topic’s meaning, we limited the average number of keywords
per topic to larger than 10. In the case of the APEC event, where TF-IDF
threshold is 0.5, the average number of keywords per topic was less than
10; therefore, we did not consider this TF-IDF threshold.
For Tet holiday event, the results in Fig. 7 show that our
method ensures the coherence and diversity of the extracted
topics, with the highest TQ reaching 0.5482 when the average
number of keywords for each topic is 20. Regarding APEC
event, the results are shown in Fig. 8. Similar to the Tet
TABLE 6. Purity of topics under social events. The results clarify the
contribution of GLIPCA in the extraction of event-related topics. The
higher the purity, the better the model at assigning topics to actual events.
holiday event, our proposed method still reaches the highest
TQ of 0.5353 when the average number of keywords for each
topic is 4.
3) EVALUATION OF EXPLAINABILITY AND COMPUTATIONAL
COST IN TOPIC MODELING
Explainability is defined as the extent to which the extracted
topics are understandable to users and can be verified with
high reliability. To demonstrate the effectiveness of RAG in
improving the high reliability of labeling topics we present
examples of topic labels determined by the LLM (Table 7)
and RAG (Table 8 and Table 9).
These examples demonstrate that RAG topic labels provide
more detailed information than LLM topic labels, and
simultaneously, RAG also provides evidence (documents
related to the topic) that allows users to self-verify the
accuracy of the topic, which the LLM cannot do alone.
VOLUME 14, 2026
36557

## Page 11

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
FIGURE 7. Comparison of TQ evaluation between GLIPCA+BERT+AP, GLIPCA+W2V+AP, Gemini LLM, and BERTopic with Tet holiday event. This
experiment measures the quality of extracted topics (output of the semantic processing module) that reflect user interests. The TD of GLIPCA+BERT+AP
and GLIPCA+W2V+AP always has a value of 1 because of the method of clustering words into a specific topic; thus, no overlap occurs at the word level.
FIGURE 8. Comparison of TQ evaluation between GLIPCA+BERT+AP, GLIPCA+W2V+AP, Gemini LLM, and BERTopic with APEC event. This experiment
measures the quality of extracted topics (output of the semantic processing module) that reflect user interests. The TD of GLIPCA+BERT+AP and
GLIPCA+W2V+AP always has a value of 1 because of the method of clustering words into a specific topic; thus, no overlap occurs at the word level.
TABLE 7. Example of topic labels determined by the LLM with topic
keywords as the input. Topic keywords: A set of keywords represents a
topic.
Next, we also explored that feeding time series into the
LLM enabled our method to explain the relationship between
user trends and topics of interest in a grounded and detailed
manner that could not be achieved using the LLM alone to
analyze topics. Figure 9 shows the experimental results of the
analysis of user interest shifts using the LLM with (a) topic
information only and (b) time series and topic information as
the input.
Next, to demonstrate that using RAG reduced the halluci-
nation effect (i.e., high reliability), we used a metric called
‘‘semantic entropy’’ (SE) [60]:
SE(x) ≈−
|C|
X
i=1
P(Ci | x) log P(Ci | x),
(13)
where input x is the topic label. For each x, a model separately
generated nLLM topic labels. Next, these nLLM topic labels
were clustered into C clusters based on bidirectional
entailment clustering [60], in which each cluster included
topic labels that shared a meaning.
Additionally, we counted the number of tokens (#Tokens)
used to generate topic labels to measure the computational
cost. The results of the RAG evaluation are presented in
Table 10. The results showed that performing topic extraction
as keywords and then labeling topics using the LLM or RAG
used significantly fewer tokens than using the LLM to process
each article to create topics. Additionally, the results showed
that using RAG reduced the hallucination effect compared
with using the LLM (81.79% (Tet holiday) & 61.88% (APEC
event) reduction for the gemma-3-4b-it model and 47.73%
36558
VOLUME 14, 2026

## Page 12

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
TABLE 8. Example of topic labels determined by RAG (Tet holiday). Topic keywords: A set of keywords represents a topic. Topic label: The common name
of the topic’s keywords. Summaries of Relevant Documents: summaries of documents retrieved by the retriever module of RAG. For each topic,
we illustrate summaries of two documents as illustrative examples of documents related to the topic. Because topic labels are generated by retrieved
topic-related documents, users can verify the appropriate label of topics.
(Tet holiday) & 26.99% (APEC event) reduction for the gpt-
4 model).
D. DISCUSSION
Research on the shift in user interest in events in
Vietnam remains limited. Most available information has
been observed manually through the press. However,
such information primarily reflects journalists’ perspec-
tives and the articles are published sporadically over
time, which makes it difficult for researchers to cap-
ture a comprehensive view of the dynamics of user
interest.
This study leverages data from Google Trends to explore
user interest in news-published topics, rather than relying on
other search engine sources or social media. Search engines
and social media are both potentially related to reliability
and bias [61]. However, Google Trends obtains data from
Google Search Engine, the world’s largest search engine [62],
[63], therefore, the number of searches (sample size) is large
enough to ensure reliability and less bias. In the study [61],
it was demonstrated that the Google search engine showed the
lowest level of popularity bias and the second lowest level of
homogeneity bias compared to the compared search engines.
Compared to social media, search engines like the Google
search engine are less affected by homogeneity bias and
popularity bias [61]. In the study [64], the temporal variation
in search bias of the Google search engine is less volatile
than X. Therefore, Google Trends is considered suitable
for this study. By combining data from Google Trends and
Vietnamese newspapers, our method provides data-driven
insights into the genuine interests of users, as reflected
through the media. In parallel, the extracted patterns illustrate
an overall picture of how user interest dynamically changes
in response to events.
Particularly, we explored the relationship between user
interests and the Tet holiday in Vietnam. Table 5 shows
the topics extracted from each trend. The results show that
thematic activities, such as shopping and commerce, customs
and food, and gardening [65], [66], [67] increased because
of the need to prepare for Tet. To ensure security and order,
users also paid attention to national defense [68], traffic
topics [69], and the military. During the main Tet period (from
January 27 to February 5), spiritual and cultural activities [70]
still dominated. Additionally, people often tend to move to
other regions to travel during Tet; hence, topics related to
accommodation and travel [71] also appeared. The post-Tet
(after February 6) period is the return of normal activities,
such as work and study [72], [73].
Similarly to the APEC 2017 event, our method can
also extract three phases: before, during, and after the
event. For the pre-event phase, our method also detects
weather-related topics. In fact, on November 4, Vietnam was
affected by Typhoon Dramey [74]. During the event, other
topics revolving around economics [75], businesses [76] also
VOLUME 14, 2026
36559

## Page 13

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
TABLE 9. Example of topic labels determined by RAG (APEC event). Topic keywords: A set of keywords represents a topic. Topic label: The common name
of the topic’s keywords. Summaries of Relevant Documents: summaries of documents retrieved by the retriever module of RAG. For each topic,
we illustrate summaries of two documents as illustrative examples of documents related to the topic. Because topic labels are generated by retrieved
topic-related documents, users can verify the appropriate label of topics.
FIGURE 9. Comparison between the topic-trend explanation generated by gpt-4 with two cases: (a) LLM input using only extracted topic information
and (b) LLM input including both time series information and extracted topic information. Generally, in case (a), the model was not provided with
information about topic trends. LLM analyzed itself based on pre-trained data without additional information. Specifically, in case (b), the model
clearly indicated the specific time period corresponding to each period, in addition to clearly indicating topic similarities and differences between
periods.
emerged. Besides that, APEC event also led to an increase
in users’ interest in many topics, such as security [77],
tourism [78]. After the event, topics related to APEC
2017 continued to be discussed because this was the period
when Vietnam summarized the achievements made related to
the event [79], [80]. Therefore, cooperation and achievements
related to energy and electricity, business, culture, etc., were
also mentioned.
36560
VOLUME 14, 2026

## Page 14

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
TABLE 10. Comparison of SE with nLLM = 5 and necessary tokens for labeling topics between the LLM and RAG. This experiment evaluated the output
Figure 3 (b) to clarify the improvements of RAG compared with those of the LLM.
In this study, we conducted experiments with the Tet
holiday event in Vietnam and APEC event as examples.
This demonstrates that our method is not limited to common
events such as holidays (e.g., Tet and Christmas). It can
also analyze other events (e.g., natural disasters).Our method
enables policymakers to understand disaster-related topics
while removing irrelevant topics related to the event.
By analyzing topics and trends, our method demonstrates
how people react to social events. Enhanced by the LLM,
it enables a two-way interaction between users and data: users
can ask, summarize, or analyze the content related to topics
of great interest, trends, and the relationship between them,
thereby enabling the discovery of new insights into public
interest shifts during social events.
Technically, we demonstrated that the combination of TSP
and NLP allows the extraction of topics of interest under the
influence of social events, thereby reflecting the shift of user
interests over time.
The experimental results also show that although conven-
tional topic modeling methods (e.g., BERTopic) can generate
topics with semantic similarity, they do not consider topics
under the influence of social events (trends). Therefore, they
do not consider time-varying noise components (e.g., indirect
correlation between topics) to extract social topics; that is,
they cannot assign topics that correspond to a specific social
event.
The experiment demonstrated the role of removing indirect
correlations between topics in the extraction of social topics,
thereby emphasizing that topic extraction is not simply a
combination of semantic clustering and trend clustering (e.g.,
k-shape and k-means). Theoretically, neither k-means nor k-
shapes can eliminate noise and apply clustering directly to
all time series (including indirect correlation). Meanwhile,
GLIPCA can eliminate noises that are indirect correlations
between time series graphical lasso algorithm [50]. Another
advantage of our method is GLIPCA method presents
an eigenvalue problem, therefore, the results obtained are
unique. Unlike k-means and k-shape, which yield different
results between runs depending on the initial setup. This
advantage of GLIPCA makes the method more reproducible.
Additionally, the results emphasize the role of RAG
in reducing hallucination effects by restricting the LLM
generation to retrieved information. Compared with the LLM,
RAG enables users to self-check the appropriateness of topic
labels by providing topic-relevant documents as evidence.
Taking advantage of the LLM, RAG can automatically
analyze the relationship between topic labels and trends
to generate meaningful patterns in the dynamics of user
interests.
VI. CONCLUSION AND FUTURE WORK
In this study, we proposed an explainable topic modeling
method to track user interests during social events from
Google Trends and newspapers by introducing GLIPCA and
RAG into topic modeling.
The experimental results for the investigation of the Tet
holiday and APEC event demonstrated that the proposed
method enabled the extraction and interpretation of themes
under the influence of social events better than using only
NLP or a combination of NLP and conventional TSP
methods. Our method provides an efficient method to conduct
a deeper exploration of social science research that supports
policymakers and researchers in making decisions.
This study focuses on the analysis of time series and text
data. In the future work, we consider expanding the analysis
to include multimedia including image analysis by using [81],
[82] due to feature abstraction and semantic preservation
mechanisms in image retrieval system.
Although our method is effective in tracking changes in
user interests related to social events, a limitation exists.
First, for the retriever, time and space complexity are O(d)
and O(1) respectively, which are larger than other methods
such as Product Quantization Search (PQS) [83]. Therefore,
we aim to extend our experiments by incorporating PQS to
reduce both time and space complexity. Second, we only
assessed hallucination and topic quality by automatic metrics
due to objectivity and reproducibility. To achieve a more
accurate evaluation, human evaluation would be effective.
In the future, we aim to develop criteria for humans to
evaluate the accuracy of the proposed method.
ACKNOWLEDGMENT
The authors would like to thank Edanz (https://jp.edanz.
com/ac) for editing a draft of this manuscript.
VOLUME 14, 2026
36561

## Page 15

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
REFERENCES
[1] R. Harakawa and M. Iwahashi, ‘‘Ranking of importance measures of tweet
communities: Application to keyword extraction from COVID-19 tweets in
Japan,’’ IEEE Trans. Computat. Social Syst., vol. 8, no. 4, pp. 1030–1041,
Aug. 2021.
[2] A. I. Bento, T. Nguyen, C. Wing, F. Lozano-Rojas, Y.-Y. Ahn, and
K. Simon, ‘‘Evidence from internet search data shows information-seeking
responses to news of local COVID-19 cases,’’ Proc. Nat. Acad. Sci. USA,
vol. 117, no. 21, pp. 11220–11222, May 2020.
[3] Y. Wang, W. Shi, Y. Sun, and C.-H. Yeh, ‘‘A novel framework to forecast
COVID-19 incidence based on Google Trends search data,’’ IEEE Trans.
Computat. Social Syst., vol. 11, no. 1, pp. 1352–1361, Feb. 2024.
[4] N. Okano, M. Higashi, T. Wakabayashi, Y. Kawahata, and A. Ishii,
‘‘Analysis of seasonal events on social media and internet search
using sociophysics model,’’ AIP Conf. Proc., vol. 2133, Jan. 2019,
Art. no. 450064.
[5] K. Minor, E. Moro, and N. Obradovich, ‘‘Adverse weather amplifies social
media activity,’’ 2023, arXiv:2302.08456.
[6] Y. Guo, J. Liu, L. Wang, W. Qin, S. Hao, and R. Hong, ‘‘A prompt-
based topic-modeling method for depression detection on low-resource
data,’’ IEEE Trans. Computat. Social Syst., vol. 11, no. 1, pp. 1430–1439,
Jan. 2024.
[7] X. Liu, Z. Chen, F.-Y. Wang, D. Yang, R. Qin, M. Pang, Q. Ni, and H. Gao,
‘‘Nuclear pollution or safe discharge: Topic evolution and cognitive
analysis on fukushima’s treated radioactive water,’’ IEEE Trans. Computat.
Social Syst., vol. 11, no. 6, pp. 7338–7347, Jun. 2024.
[8] H. Rahimi, H. Naacke, C. Constantin, and B. Amann, ANTM: Aligned
Neural Topic Models for Exploring Evolving Topics. Berlin, Germany:
Springer, 2024, pp. 76–97.
[9] I. A. Azher, V. D. R. Seethi, A. P. Akella, and H. Alhoori, ‘‘LimTopic:
LLM-based topic modeling and text summarization for analyzing scientific
articles limitations,’’ in Proc. 24th ACM/IEEE Joint Conf. Digit. Libraries,
New York, NY, USA, Dec. 2024, pp. 1–12.
[10] C. M. Pham, A. Hoyle, S. Sun, P. Resnik, and M. Iyyer, ‘‘TopicGPT: A
prompt-based topic modeling framework,’’ 2023, arXiv:2311.01449.
[11] Y. Mu, C. Dong, K. Bontcheva, and X. Song, ‘‘Large language models
offer an alternative to the traditional approach of topic modelling,’’ in
Proc. Joint Int. Conf. Comput. Linguistics, Lang. Resour. Eval. (LREC-
COLING), May 2024, pp. 10160–10171.
[12] A. Reuter, B. Khadka, A. Thielmann, C. Weisser, S. Fischer, and
B. Safken, ‘‘GPTopic: Dynamic and interactive topic representations,’’
2024, arXiv:2403.03628.
[13] D. M. Blei and J. D. Lafferty, ‘‘Dynamic topic models,’’ in Proc. 23rd Int.
Conf. Mach. Learn., 2006, pp. 113–120.
[14] A. B. Dieng, F. J. R. Ruiz, and D. M. Blei, ‘‘The dynamic embedded topic
model,’’ 2019, arXiv:1907.05545.
[15] M. Grootendorst, ‘‘BERTopic: Neural topic modeling with a class-based
TF-IDF procedure,’’ 2022, arXiv:2203.05794.
[16] H. Sha, M. A. Hasan, G. Mohler, and P. J. E. Brantingham, ‘‘Dynamic topic
modeling of the COVID-19 Twitter narrative among U.S. Governors and
cabinet executives,’’ 2020, arXiv:2004.11692.
[17] V. Q. Binh. GitHub–Binhvq/News-Corpus: Corpus Vietnamese. [Online].
Available: https://github.com/binhvq/news-corpus
[18] Google Trends. Accessed: Aug. 1, 2025. [Online]. Available: https://trends.
google.com/trends/
[19] R. Harakawa, T. Ito, and M. Iwahashi, ‘‘Trend clustering from COVID-
19 tweets using graphical lasso-guided iterative principal component
analysis,’’ Sci. Rep., vol. 12, no. 1, p. 5709, Apr. 2022.
[20] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler,
M. Lewis, W.-t. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, ‘‘Retrieval-
augmented generation for knowledge-intensive NLP tasks,’’ in Proc. 34th
Int. Conf. Neural Inf. Process. Syst., vol. 33, 2020, pp. 9459–9474.
[21] J. Paparrizos and L. Gravano, ‘‘K-shape: Efficient and accurate clustering
of time series,’’ in Proc. ACM SIGMOD Int. Conf. Manage. Data, 2015,
pp. 1855–1870.
[22] S. Lloyd, ‘‘Least squares quantization in PCM,’’ IEEE Trans. Inf. Theory,
vol. IT-28, no. 2, pp. 129–137, Mar. 1982.
[23] J. B. MacQueen, ‘‘Some methods for classification and analysis of
multivariate observations,’’ in Proc. 5th Berkeley Symp. Math. Statist.
Probab., vol. 1, California, 1967, pp. 281–297.
[24] D. M. Blei, A. Y. Ng, and M. I. Jordan, ‘‘Latent Dirichlet allocation,’’ J.
Mach. Learn. Res., vol. 3, pp. 993–1022, Aug. 2003.
[25] Faizah and B.-S. Lin, ‘‘Visualizing change and correlation of topics with
LDA and agglomerative clustering on COVID-19 vaccine tweets,’’ IEEE
Access, vol. 11, pp. 51647–51656, 2023.
[26] D. Angelov, ‘‘Top2 Vec: Distributed representations of topics,’’ 2020,
arXiv:2008.09470.
[27] X. Wu, T. Nguyen, D. Ce Zhang, W. Yang Wang, and A. Tuan
Luu, ‘‘FASTopic: Pretrained transformer is a fast, adaptive, stable, and
transferable topic model,’’ 2024, arXiv:2405.17978.
[28] T. Mikolov, K. Chen, G. Corrado, and J. Dean, ‘‘Efficient estimation of
word representations in vector space,’’ 2013, arXiv:1301.3781.
[29] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, ‘‘BERT: Pre-training
of deep bidirectional transformers for language understanding,’’ in Proc.
Conf. North Amer. Chapter Assoc. Comput. Linguistics, Hum. Language
Technol., vol. 1, Jun. 2019, pp. 4171–4186.
[30] M. Zamani, H. A. Schwartz, J. Eichstaedt, S. C. Guntuku, A. Virinchipu-
ram Ganesan, S. Clouston, and S. Giorgi, ‘‘Understanding weekly COVID-
19 concerns through dynamic content-specific LDA topic modeling,’’
in Proc. 4th Workshop Natural Lang. Process. Comput. Social Sci.,
Nov. 2020, pp. 193–198.
[31] A. Bogdanowicz and C. Guan, ‘‘Dynamic topic modeling of Twitter data
during the COVID-19 pandemic,’’ PLoS ONE, vol. 17, no. 5, May 2022,
Art. no. e0268669.
[32] I. Guillén-Pacho, C. Badenes-Olmedo, and O. Corcho, ‘‘Dynamic topic
modelling for exploring the scientific literature on coronavirus: An
unsupervised labelling technique,’’ Int. J. Data Sci. Anal., vol. 20, no. 3,
pp. 2551–2581, Sep. 2025.
[33] R. Sear, N. J. Restrepo, Y. Lupu, and N. F. Johnson, ‘‘Dynamic topic
modeling reveals variations in online hate narratives,’’ in Intelligent
Computing. Cham, Switzerland: Springer, 2022, pp. 564–578.
[34] J. Kleinberg, ‘‘Bursty and hierarchical structure in streams,’’ in Proc.
8th ACM SIGKDD Int. Conf. Knowl. Discovery Data Mining, 2002,
pp. 91–101.
[35] T. Singh and M. Kumari, ‘‘Burst: Real-time events burst detection in social
text stream,’’ J. Supercomput., vol. 77, no. 10, pp. 11228–11256, Oct. 2021.
[36] A. Weiler, M. Grossniklaus, and M. Scholl, ‘‘Event identification and
tracking in social media streaming data,’’ in Proc. Workshops of the
EDBT/ICDT Joint Conf., Multimodal Social Data Manage. (MSDM),
Athens, Greece, Mar. 2014. [Online]. Available: https://kops.uni-konstanz.
de/entities/publication/94a9f44a-a8e4-4fe0-9c54-9585bc076a33
[37] K. Bok, I. Kim, J. Lim, and J. Yoo, ‘‘Efficient graph-based event detection
scheme on social media,’’ Inf. Sci., vol. 646, Oct. 2023, Art. no. 119415.
[38] M. Fedoryszak, B. Frederick, V. Rajaram, and C. Zhong, ‘‘Real-time event
detection on social data streams,’’ in Proc. 25th ACM SIGKDD Int. Conf.
Knowl. Discovery Data Mining, Jul. 2019, pp. 2774–2782.
[39] R. Mazumder and T. Hastie, ‘‘Exact covariance thresholding into
connected components for large-scale graphical lasso,’’ J. Mach. Learn.
Res., vol. 13, no. 27, pp. 781–794, 2012.
[40] S. Fattahi, R. Y. Zhang, and S. Sojoudi, ‘‘Linear-time algorithm for
learning large-scale sparse graphical models,’’ IEEE Access, vol. 7,
pp. 12658–12672, 2019.
[41] T. Vayer, E. Lasalle, R. Gribonval, and P. Goncalves, ‘‘Compressive
recovery of sparse precision matrices,’’ 2023, arXiv:2311.04673.
[42] P. Arbenz, O. Chinellato, M. H. Gutknecht, and M. Sala, Software
for Numerical Linear Algebra. Zürich: ETH, Eidgenössische Tech-
nische Hochschule Zürich, Institut für Wissenschaftliches Rechnen,
2007, pp. 17–39. [Online]. Available: https://www.research-collection.
ethz.ch/entities/publication/0ba60f99-40c9-4b77-a5db-d20d30df385d
[43] J. Liu, X. Duan, R. Zhang, Y. Sun, L. Guan, and B. Lin, ‘‘Relation
classification via BERT with piecewise convolution and focal loss,’’ PLoS
ONE, vol. 16, no. 9, Sep. 2021, Art. no. e0257092.
[44] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez,
L. Kaiser, and I. Polosukhin, ‘‘Attention is all you need,’’ 2017,
arXiv:1706.03762.
[45] Y. Fujiwara, G. Irie, and T. Kitahara, ‘‘Fast algorithm for affinity
propagation,’’ in Proc. IJCAI, Jan. 2011, pp. 2238–2243.
[46] P. Das, K. Kovuri, and S. Saha, ‘‘Scalability and efficiency of clustering
algorithms for large-scale IoT data: A comparative analysis,’’ J. Theor.
Appl. Inf. Technol., vol. 103, pp. 4227–4244, May 2025.
[47] J. Achiam et al., ‘‘GPT-4 technical report,’’ 2023, arXiv:2303.08774.
[48] F. Martin and M. Johnson, ‘‘More efficient topic modelling through a noun
only approach,’’ in Proc. Australas. Language Technol. Assoc. Workshop,
Dec. 2015, pp. 111–115.
[49] G. Salton and C. Buckley, ‘‘Term-weighting approaches in automatic text
retrieval,’’ Inf. Process. Manage., vol. 24, no. 5, pp. 513–523, Jan. 1988.
[50] J. H. Friedman, T. Hastie, and R. Tibshirani, ‘‘Sparse inverse covari-
ance estimation with the graphical lasso,’’ Biostatistics, vol. 9, no. 3,
pp. 432–441, 2007.
[51] J. Kleinberg, ‘‘Authoritative sources in a hyperlinked environment,’’ J.
ACM, vol. 46, no. 5, pp. 604–632, Sep. 1999.
36562
VOLUME 14, 2026

## Page 16

H. H. Le et al.: Explainable Topic Modeling for Tracking User Interests Related to Social Events
[52] L. McInnes, J. Healy, and J. Melville, ‘‘UMAP: Uniform manifold approx-
imation and projection for dimension reduction,’’ 2018, arXiv:1802.03426.
[53] B. J. Frey and D. Dueck, ‘‘Clustering by passing messages between data
points,’’ Sci., vol. 315, no. 5814, pp. 972–976, 2007.
[54] O. Ayala and P. Bechard, ‘‘Reducing hallucination in structured outputs
via retrieval-augmented generation,’’ in Proc. Conf. North Amer. Chapter
Assoc. Comput. Linguistics, Hum. Lang. Technol., Jun. 2024, pp. 228–238.
[55] L. McInnes, J. Healy, and S. Astels, ‘‘Hdbscan: Hierarchical density based
clustering,’’ J. Open Source Softw., vol. 2, no. 11, p. 205, 2017.
[56] Gemma Team et al., ‘‘Gemma: Open models based on gemini research and
technology,’’ 2024, arXiv:2403.08295.
[57] D. Angelov and D. Inkpen, ‘‘Topic Modeling: Contextual token embed-
dings are all you need,’’ in Proc. Findings Assoc. Comput. Linguistics,
2024, pp. 1–18.
[58] W. He, B. Hou, A. Zheng, Y. Feng, A. Klein, K. O’Connor, S. Yang,
T. Shang, G. Demiris, G. Gonzalez-Hernandez, and L. Shen, ‘‘Advanced
topic modeling with large language models: Analyzing social media con-
tent from dementia caregivers,’’ Innov. Aging, vol. 9, no. 1, pp. S38–S47,
Dec. 2025.
[59] A. B. Dieng, F. J. R. Ruiz, and D. M. Blei, ‘‘Topic modeling in embed-
ding spaces,’’ Trans. Assocr Comput. Linguistics, vol. 8, pp. 439–453,
Jun. 2020.
[60] S. Farquhar, J. Kossen, L. Kuhn, and Y. Gal, ‘‘Detecting hallucinations in
large language models using semantic entropy,’’ Nature, vol. 630, no. 8017,
pp. 625–630, Jun. 2024.
[61] D. Nikolov, M. Lalmas, A. Flammini, and F. Menczer, ‘‘Quantifying biases
in online information exposure,’’ J. Assoc. Inf. Sci. Technol., vol. 70, no. 3,
pp. 218–229, Nov. 2018.
[62] Search Engine Market Share Worldwide | Statcounter Global Stats, Stat-
Counter Global Stats, Dublin, Ireland. Accessed: Feb. 13, 2026. [Online].
Available: https://gs.statcounter.com/search-engine-market-share
[63] D. Hu, J. Gleason, M. A. B. Aziz, A. Koeninger, N. Guggenberger,
R. E. Robertson, and C. Wilson, ‘‘Market or markets? investigating Google
search’s market shares under vertical segmentation,’’ in Proc. Int. AAAI
Conf. Web Social Media, May 2024, pp. 637–650.
[64] J. Kulshrestha, M. Eslami, J. Messias, M. B. Zafar, S. Ghosh,
K. P. Gummadi, and K. Karahalios, ‘‘Search bias quantification: Investi-
gating political bias in social media and Web search,’’ Inf. Retr., vol. 22,
nos. 1–2, pp. 188–227, Apr. 2018.
[65] F. Carrasco. (2017). Tet: A Spectacular Spending Spree. Accessed: 18-.
[Online]. Available: https://market.worldpanelbynumerator.com/vn/news/
Tet-A-spectacular-spending-spree
[66] (2017).
Vietnamese
Tet
2017:
Exploring
Tet
Shopping
Season.
[Online].
Available:
https://market.worldpanelbynumerator.com/vn/
news/Vietnamese-Tet-2017-Exploring-Tet-shopping-season
[67] (2017). The Bustling Tet Market for Ong Cong Ong Tao. [Online].
Available:
https://vov.vn/kinh-te/soi-dong-thi-truong-tet-ong-cong-ong-
tao-587634.vov
[68] (2017). Guarding the Sea and Islands on Tet Holiday–the Honor of the
Marine Soldier (in Vietnamese). [Online]. Available: https://tuoitre.vn/
canh-giu-bien-dao-ngay-tet-vinh-du-cua-nguoi-linh-bien-1257634.htm
[69] (2017). Traffic Accidents During the 2017 Lunar New Year Increased
in
All
Three
Criteria.
[Online].
Available:
https://dantri.com.vn/
thoi-su/tai-nan-giao-thong-dip-tet-dinh-dau-2017-tang-ca-3-tieu-chi-
2017020216423866.htm
[70] (2025). Many People Go to the Temple to Pray for Peace on the First Day of
Tet. [Online]. Available: https://plo.vn/nhieu-nguoi-di-chua-cau-binh-an-
ngay-mung-1-tet-post832154.html
[71] (2017). Vietnam Tourism Industry Reaps Bumper Harvest of Visitors
During Tet Dinh Dau 2017. Accessed: 18-. [Online]. Available:
https://www.vietnamplus.vn/nganh-du-lich-viet-nam-boi-thu-khach-dip-
tet-dinh-dau-2017-post428307.vnp
[72] T. Phong. (2017). Attracting Workers Back After Tet. [Online]. Available:
https://tienphong.vn/hut-cong-nhan-tro-lai-sau-tet-post933126.tpo
[73] (2017). Efforts to Encourage Students to Return to School After Tet
Holiday. [Online]. Available: https://giaoducthoidai.vn/no-luc-van-dong-
hoc-sinh-tro-lai-truong-hoc-sau-ky-nghi-tet-post233315.html
[74] T. Nien. (Nov. 2017). Tropical Depression Intensifies Into Typhoon Damrey
(in Vietnamese). [Online]. Available: https://thanhnien.vn/ap-thap-nhiet-
doi-manh-len-thanh-bao-damrey-185707451.htm
[75] (Nov. 2017). APEC 2017: An Opportunity To Attract New Investment
Flows. [Online]. Available: https://tuoitre.vn/apec-2017-co-hoi-don-dong-
dau-tu-moi-20171111103559514.htm
[76] (Jun. 2021). What Benefits Can Vietnamese Businesses Gain From
APEC’s Support Program?. [Online]. Available: https://baochinhphu.vn/
doanh-nghiep-viet-tan-dung-duoc-gi-tu-chuong-trinh-ho-tro-cua-apec-10
2228323.htm
[77] (Nov. 2017). How is Security Ensured at APEC Meetings?. [Online].
Available:
https://vnexpress.net/an-ninh-tai-cac-ky-apec-duoc-dam-bao-
nhu-the-nao-3663643.html
[78] (Nov. 2017). The Photo Exhibition at APEC 2017 Contributed to
Promoting Vietnamese Tourism. [Online]. Available: https://vtv.vn/trong-
nuoc/trien-lam-anh-tai-apec-2017-gop-phan-quang-ba-du-lich-viet-nam-
2017110616255131.htm
[79] (Nov. 2017). Businesspeople and the Lessons Learned After APEC
2017. [Online]. Available: https://tuoitre.vn/doanh-nhan-va-nhung-dieu-
dong-lai-sau-apec-2017-20171113152825671.htm
[80] (2017). The Success of APEC Year 2017 Has Created New Momentum
for the Country. [Online]. Available: https://mofa.gov.vn/tin-chi-tiet/chi-
tiet/-thanh-cong-cua-nam-apec-2017-tao-dong-luc-moi-cho-dat-nuoc–13
9.html
[81] A. Yilmaz, U. Erkan, A. Toktas, Q. Lai, and S. Gao, ‘‘AHIR: Deep learning-
based autoencoder hashing image retrieval,’’ Neurocomputing, vol. 671,
Mar. 2026, Art. no. 132639.
[82] U. Erkan, A. Yilmaz, A. Toktas, Q. Lai, and S. Gao, ‘‘Object detection-
based deep autoencoder hashing image retrieval,’’ Signal Process., Image
Commun., vol. 138, Oct. 2025, Art. no. 117384.
[83] H. Jégou, M. Douze, and C. Schmid, ‘‘Product quantization for nearest
neighbor search,’’ IEEE Trans. Pattern Anal. Mach. Intell., vol. 33, no. 1,
pp. 117–128, Jan. 2011.
HUU HOAN LE received the B.Eng. degree in
electronics and telecommunication from Ho Chi
Minh City University of Technology, Vietnam,
in 2023, and the B.A. degree in psychology from
Ho Chi Minh City University of Social Sciences
and Humanities, Vietnam, in 2024. He is currently
pursuing the M.S. degree in electrical, electron-
ics, and information engineering with Nagaoka
University of Technology, Japan. His research
interests include computational social sciences and
the application of LLMs. He is a Student Member of the IEICE.
RYOSUKE
HARAKAWA
(Member,
IEEE)
received the B.S., M.S., and Ph.D. degrees in
electronics and information engineering from
Hokkaido University, Japan, in 2013, 2015, and
2016, respectively. Since 2019, he has been with
Nagaoka University of Technology, Nagaoka,
Japan,
where
he
is
currently
an
Associate
Professor with the Department of Electrical,
Electronics, and Information Engineering. His
research interests include multimedia information
retrieval and web mining. He is a member of the ACM, IEICE, and Institute
of Image Information and Television Engineers (ITE).
MASAHIRO IWAHASHI (Senior Member, IEEE)
received the B.Eng., M.Eng., and D.Eng. degrees
in electrical engineering from Tokyo Metropolitan
University, Tokyo, Japan, in 1988, 1990, and
1996, respectively. In 1990, he joined Nippon
Steel Company Ltd. Since 1993, he has been
with Nagaoka University of Technology, Nagaoka,
Japan, where he is currently a Professor with the
Department of Electrical, Electronics and Infor-
mation Engineering. His research interests include
digital signal processing, multi-rate systems, and image compression. He is
currently a Senior Member of the IEICE. He is also a member of the
Asia–Pacific Signal and Information Processing Association (APSIPA) and
the Institute of Image Information and Television Engineers (ITE).
VOLUME 14, 2026
36563
