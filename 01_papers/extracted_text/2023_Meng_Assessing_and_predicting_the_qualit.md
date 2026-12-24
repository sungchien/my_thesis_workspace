## Page 1

Assessing and predicting the
quality of peer reviews: a text
mining approach
Jie Meng
Innovation Academy for Microsatellites, Chinese Academy of Sciences,
Shanghai, China and University of Chinese Academy of Sciences, Beijing, China
Abstract
Purpose – This paper aims to quantify the quality of peer reviews, evaluate them from different
perspectives and develop a model to predict the review quality. In addition, this paper investigates effective
features to distinguish the reviews’ quality.
Design/methodology/approach – First, a ﬁne-grained data set including peer review data, citations and
review conformity scores was constructed. Second, metrics were proposed to evaluate the quality of peer
reviews from three aspects. Third, ﬁve categories of features were proposed in terms of reviews, submissions
and responses using natural language processing (NLP) techniques. Finally, different machine learning
models were applied to predict the review quality, and feature analysis was performed to understand effective
features.
Findings – The analysis results revealed that reviewers become more conservative and the review quality
becomes worse over time in terms of these indicators. Among the three models, random forest model achieves
the best performance on all three tasks. Sentiment polarity, review length, response length and readability are
important factors that distinguish peer reviews’ quality, which can help meta-reviewers value more worthy
reviews when making ﬁnal decisions.
Originality/value – This study provides a new perspective for assessing review quality. Another
originality of the research lies in the proposal of a novelty task that predict review quality. To address this
task, a novel model was proposed which incorporated various of feature sets, thereby deepening the
understanding of peer reviews.
Keywords Peer review, Review quality, Text mining, Machine learning, Review assessment
Paper type Research paper
Introduction
Peer review lies at the foundation of scholarly communication and determines the
composition of scientiﬁc digital libraries. However, the effectiveness of peer review is being
continuously questioned. Due to biased and inconsistent peer reviews, researchers often
argue with the peer review system’s quality (Van Rooyen et al., 1999) and reproducibility
(Tran et al., 2020). In the well-known neural information processing systems experiment
(Cortes and Lawrence, 2021), it was found that 43% of papers accepted to the conference
would be accepted again if the conference review process was repeated. The bias of the
reviewers (Yuan et al., 2022) leading to inconsistencies between their review reports further
aggravates the problem. Apart from that, peer review has been challenged as the demand
for publications in a variety of competitive journals has signiﬁcantly increased, whereas the
number of individuals who are qualiﬁed to conduct thorough reviews is greatly decreased.
The authors would like to thank Professor Wen Lou for her advice on scientiﬁc writing, without
whose help this work could not have been accomplished.
EL
41,2/3
186
Received 15 June 2022
Revised 29 November 2022
6 January 2023
Accepted 14 January 2023
The Electronic Library
Vol. 41 No. 2/3, 2023
pp. 186-203
© EmeraldPublishingLimited
0264-0473
DOI 10.1108/EL-06-2022-0139
The current issue and full text archive of this journal is available on Emerald Insight at:
https://www.emerald.com/insight/0264-0473.htm

## Page 2

For example, at the International Conference on Learning Representations (ICLR), the
number of submissions has grown by an order of magnitude within the past ﬁve years
alone. Due to the need for more qualiﬁed professional reviewers, there is an inﬂux of
researchers from disparate ﬁelds and different expertise levels in the ﬁeld, thus the
submitted reviews do not always meet the conformity standards of the conferences or
journals. The consequences are frequently disappointing, occasionally resulting in the
publication of substandard research and good research papers being ignored.
Moreover, owing to the development of digital technologies and the exponential growth
of scientiﬁc output, open peer review (OPR) has emerged as an innovation in open science as
it plays a signiﬁcant role in scientiﬁc communication by increasing transparency (Rath and
Wang, 2017). OPR also contributes signiﬁcantly to the formation of scientiﬁc digital
libraries. Any systemic ﬂaws in peer review can have a systemic impact on the resulting
digital scientiﬁc library and any analysis of that library (Shah, 2021). In addition, they affect
research funds awarded made via peer review, as well as the careers of individual scholars.
Consequently, the quality of peer reviews is an essential issue in developing digital library
collections.
Most publications for review evaluation are restricted to education science (Wang et al.,
2018). A few studies for scientiﬁc reviews have been conﬁned to a handful of papers. This is
because there are few publicly available data sets of peer reviews. Fortunately, the
increasing popularity of OPR allows for greater access to the full text of peer reviews,
including decisions, scores and responses. With this data, we attempted to address the
above challenges primarily. Concretely, we examine the following three research questions:
RQ1. How can we evaluate the quality of peer reviews?
The majority of studies on peer review have focused on the relationship between the
submission and reviewer’s decisions (Ghosal et al., 2019). Comparatively little research has
focused on peer review quality. Existing studies on peer review quality are not
comprehensive and quantitative (Henly and Dougherty, 2009; Shashok, 2008; Xiong et al.,
2010). Therefore, we ﬁrst quantify what constitutes a good review. Going over the standard
guidelines for peer reviewing in journal, conferences and publishers, we learned that there
are certain criteria that the community wishes to see in a good peer review (Ross et al., 2006).
We evaluated review quality from multiple perspectives, in which we claim a good review
should not only make a good recommendation but also should meet the conformity
standards of publishers. Three metrics were proposed to evaluate reviews in terms of
recommendation accuracy (Racc), predictive accuracy of impact (Pai) and review conformity
(Rcon), respectively:
RQ2. How can we build a model to predict peer review quality?
RQ3. What are the effective features to distinguish the quality of the reviews?
An essential task in the review process is that the meta-reviewer must compile the opinions
of several reviewers and papers to decide whether accept a paper. However, the submitted
review papers do not always meet the publisher criteria. Reviews that claim to be
inconsistent with the scores also mislead meta-reviewers. Such a situation poses a big
burden on the meta-reviewers because they not only have to handle submissions but also
have to carefully validate the reviews.
To tackle the problem, we developed a feature-rich prediction model to predict the
quality of the review, which not only assists the meta-reviewer in making decisions but also
helps to identify the effective features of low-quality reviews. Peer review predication tasks
Peer reviews
187

## Page 3

have been investigated in the literature in recent years (Kang et al., 2018; Ghosal et al., 2019).
Most of them are limited to predicting recommended scores (Wang and Wan, 2018). And
these methods still suffer from some limitations on modeling scientiﬁc reviews’ features due
to the challenges posed by the complexity of the review process, for example, the interactions in
the review process. The review process is not isolated and usually involves interaction between
authors, reviewers and meta-reviewers. In this study, we take advantage of the full text
(abstract, scores and responses) of peer reviews to build ﬁve categories of features, including
interactive features and linguistic features. Based on the features, we compared prediction
results learning by different machine learning (ML) techniques and further analyzed the
effective features of distinguishing the quality of the reviews.
Related work
Analysis of peer review
As an important paper evaluation mechanism, peer review has been widely adopted in
various journals and conferences (Ross et al., 2006; Fisher et al., 1994). Most works on peer
review prior 2017 were limited to a handful of papers due to the lack of a public domain peer
review data set. Based on private review data sets, researchers have explored the usefulness
of peer reviews in several aspects. Xiong and Litman (2011) examined whether standard
product review analysis techniques also apply to our new context of peer reviews. Tomkins
et al. (2017) demonstrated that a single blind reviewing system gives papers written by well-
known scientists and scientists from reputable institutions an unfair advantage. Gender bias
in peer review data has been studied in Helmer et al. (2017).
More recently, Kang et al. (2018) have collected and analyzed openly available peer
review data PeerRead for the ﬁrst time. They also provided several baselines deﬁning major
tasks. Based on this data set, Wang and Wan (2018) have used peer review text to predict
the overall decision status for sentiment analysis and recommendation score prediction by
using a multiple instance learning framework (Angelidis and Lapata, 2018) with attention
mechanism. Gao et al. (2019) focused on the role of the rebuttal phase and proposed a novel
task to predict after-rebuttal scores from initial reviews and author responses. They showed
peer pressure plays a greater role for the nonconforming reviewer in the rebuttal phase.
Apart from those, some efforts have been put into analyzing the peer review process,
such as review assignment tasks, consistency problems and bias problems in the peer
review process. Nguyen et al. studied features used to compute reviewer expertise and
multiple aggregate factors to ﬁnd the ﬁttest combination of reviewers for each paper
(Nguyen et al., 2018). Anjum et al. and Jecmen et al. proposed various automated reviewer-
paper matching solutions to alleviate the burden using advanced NLP technique (Anjum
et al., 2019; Jecmen et al., 2020). Some tests were designed to investigate existence of biases in
the peer reviewing of the web search and data mining conference (Tomkins et al., 2017). The
consistency problems were also examined by Langford and Guzdial (2015).
Review assessment
Relatively little effort can be found on developing automatic tools for review quality
assessment and prediction. Methods for review assessment have been mainly developed for
e-commerce and education science. Based on data set from online rating platforms, deep
learning techniques are widely used for e-commerce reviews assessment. Zhang et al. (2020)
studied the problem of predicting the helpfulness of answers to users’ questions on speciﬁc
product features based on a dual attention mechanism. Olatunji et al. (2020) proposed a
convolutional neural network with a context-aware encoding mechanism and pretrained
language models to predict the product reviews’ helpfulness. Peer reviewing of student
EL
41,2/3
188

## Page 4

writing has been widely studied in education science. Wang et al. (2018) investigated the
phenomenon of students splitting their time between doing their own homework and
grading others from the perspective of game theory. Ramachandran and Gehringer (2011)
used latent semantic analysis to classify comments based on their quality and tone, which
helps predict meta-review scores for student reviews.
The assessment and prediction of academic reviews is more challenging than other types
of reviews due to the lack of available data sets for model training and the highly specialized
topic. Although no studies have deﬁned the concept of quality, some studies have provided
their own tool for rating the peer review quality criteria according to a scale determined
by the editorial board (Thompson et al., 2016; Priatna et al., 2017). However, the
classiﬁcation task is done manually by the editor (Sizo et al., 2019).
Some studies are also based on quantitative methods. Tran et al. (2020) quantiﬁed
reproducibility in the review process by Monte-Carlo simulations. Arous et al. (2021)
proposed a Bayesian framework that integrates a machine learning model with peer grading
to assess the conformity of scholarly reviews collaboratively. To evaluate the generated
review, Yuan et al. (2022) proposed various diagnostic criteria on review quality, including
review aspect coverage and informativeness. Text mining techniques have been used in
some studies assessing scientiﬁc reviews. In Ausloos et al. (2016), the study uses a quantiﬁer
based on Zipf’s law to quantify deviation between diversity and redundancy of different
texts. Bornmann et al. (2012) used linguistic inquiry and word count to count words in
meaningful categories. Falkenberg and Soranno (2018), the study analyzed what are the
characteristics of review text that distinguish high-quality reviews from lower quality
reviews for editors, but only a small sample of reviews was analyzed.
In summary, there are two potential gaps in the existing literature that we attempted to
address in this study. First, the vast majority of studies on peer review have focused on
evaluating papers based on peer review data from multiple aspects. Based on peer review
data, such as decisions (Kang et al., 2018), aspect scores (Li et al., 2019) and citation
prediction (Chakraborty et al., 2020). Comparatively little research has focused on peer
reviews quality. Second, previous studies have primarily focused on analyzing sentiment
features in peer review data. However, none of these studies have attempted to evaluate the
quality of peer review using additional features, such as linguistic features. Little is known
about the association between these features and quality metrics.
Data set
In this section, we introduce how we construct a review data set with more ﬁne-grained
metadata [1]. Peer review data is not publicly available for the majority of mainstream
journals and conferences. Fortunately, several conferences and workshops have undergone
OPR. OpenReview [2] was a primary source of data, which provides open access to reviews
and evaluation scores for all submissions of ICLR. Here, we present the collected data set of
submissions and reviews from OpenReview. Besides, multiple sources to enable an analysis
of many factors are also scraped, including the citation data from Semantic Scholar and
conformity scores from Peergrade.
Reviews. We have crawled 5,575 submissions and 17,028 ofﬁcial reviews from ICLR
2017–2020 venues on the OpenReview. We use the review data since 2017 because the data
before 2017 is very noisy and incomplete. For each submission, we include the following
metadata information that we can obtain from the review web page: abstract text, review
text, meta-review text, response text and decisions.
Peer reviews
189

## Page 5

Citations. Citation counts were obtained from Semantic Scholar [3] for all the papers from
2017 to 2019. When encountering any ambiguity paper titles, we screened for duplicate
publications using a Levenshtein edit distance metric.
Conformity scores. To evaluate the Rcon (see next section), we need to grade these reviews.
Arous et al. (2021) have conducted a large-scale crowdsourcing study for review grading, in
which they asked participants to provide ratings for each of the eight conformity criteria for
each of the reviews. However, they only selected a subset of the most informative reviews from
the ICLR 2018 (30% reviews) and 2019 (5% reviews) data sets for grading. We further selected
some reviews for grading, mainly from 2017 and 2019, based on the eight criteria.
Multi-perspective evaluation
Metrics
Recommendation accuracy. One of the main purposes of the review is to whether the article
is qualiﬁed for the journal. A good review should take a clear stance, selecting high-quality
submissions for publication (Yuan et al., 2022). Racc is deﬁned to measure whether the
stance of the review R is consistent with the actual accept/reject decision of the reviewed
paper. Racc is calculated as:
Racc R
ð Þ ¼ Dec D
ð Þ  Rec R
ð Þ þ 1
where Rec(R) [ {1, 0, 1} indicates the recommendation degree of a review, with {1, 0, 1}
representing negative, neutral and positive. Dec(D) [ {1, 1} represents the ﬁnal decision of
a submission by the meta-review: “accept” or “reject.” To facilitate machine learning and
analysis, we map the range of Racc to {0,1,2} by adding one. A higher score indicates that
the review more decisively and accurately makes an acceptance recommendation.
Predictive accuracy of impact. The review process is thought to favor noncontroversial
papers with incremental theoretical results over papers with big new ideas. However, a review
process can still be bad if it rejects high-impact and transformative papers. A good review
should give a good estimate of the importance and potential impact of the article. Here, we
measure impact using citation rate, calculated by dividing citation count by the number of days
since the paper was ﬁrst published online. We deﬁne Pai to represent the extent to which the
review predicts the impact and importance of a submission:
Pai ¼ 2  jCita S
ð Þ  Rec R
ð Þj
where the citation rate of submission, Cita(S), is discretized into {–1,0,1} by the following
method: The citation rate follows a power-law distribution, CITA  xa, so we have log
CITA  a log x. The straight line a log x is then equidistantly divided into three intervals,
each corresponding to {–1,0,1}. To be consistent with the range of Racc, we subtract the
distance between Cit(S) and the recommended score Rec(R) by 2. Hence, Pai [ {0, 1, 2}. The
higher the Pai, the more accurate the prediction of impact.
Review conformity. The submitted reviews should meet the conformity standards of the
conferences such as the presence of sufﬁcient justiﬁcation for the claims. The criteria for
Rcon can be found in review guidelines published by journals, conferences, publishers and
the literature [4]. Here, those criteria are grouped into the following three categories:
(1)
Comprehensiveness: It includes two parts. First, consistency: there should be no
contradiction between the contexts, as well as the recommended score and the
EL
41,2/3
190

## Page 6

arguments [5]. Second, clarity: A review should be well-organized, containing a
summary of the paper, supporting arguments and the decision.
(2)
Justiﬁcations: A review should provide speciﬁc reasons for its assessment, by
including hints about how the authors could improve problematic aspects and
some references3.
(3)
Objectivity: It includes two parts. First, fairness: a review should not be biased toward
irrelevant factors such as assigning a low score because of missing references from the
reviewer’s work only. Second, offensiveness: a review should cover the technical work
rather than giving personal statements and/or offensive terms [6].
It is difﬁcult to quantify Rcon, so we take a human þ machine learning approach to grade
Rcon. Arous et al. (2021) subdivided the above three categories into eight criteria. Based on
these criteria, they have graded part of the reviews by conducting a crowdsourcing study. Even
if we have also extended the labeled reviews, they still account for only a small percentage.
Therefore, we further grade the remaining reviews’ conformity levels by machine learning
method. Details can be found in the next section.
Metrics evaluations
We evaluate the effectiveness of the review process using the deﬁned metrics and study how
these key metrics evolved and their connections.
Distribution
The distribution of three metrics is shown in Figure 1. We use low, medium and high to
denote the Racc/Pai scores 0, 1 and 2, respectively. We ﬁnd that the percentage of low-
quality reviews is low for all three metrics (7% for Racc; 10% for Pai). Rcon follows a normal
distribution with mean 2.72 and variance 1.23.
Variation of the metrics over time
The percentage of each score for Pai and Racc is illustrated in Figure 2. Table 1 presents the
average values for each indicator. We make several observations. First, with the number of
submissions increased, the mean of Racc and Rcon went down signiﬁcantly each year. They
fell by 19% and 15%, respectively, from 2017 to 2019. It can be seen from Figure 2 that the
percentage of high-Racc also declined year by year. The results indicate that Racc and Rcon
became worse over time. Second, the average of Pai changed slightly, but the proportion of
high-Pai is on the decline. Third, for both Pai and Racc, the proportion of medium grew
signiﬁcantly, indicating that reviewers are becoming more conservative in their
recommendations.
Correlation analysis
The strength of the nonlinear relationship between the indicators is measured by
Spearman’s rank correlation coefﬁcient. We also calculate the correlation coefﬁcient between
the metrics and conﬁdence scores (conf), as well as the review rating (rating). The result is
shown in Figure 3.
Among the three pairs of indicators, Pai has the highest correlation with Racc (0.28, p < 0.001),
which we believe because they are both associated with Rec. The Spearman correlation (0.16, p <
0.001) reﬂects a moderate relationship between Rcon and Racc. It is worth noting that there is
always a weak positive correlation between conf and all three indicators, which we will continue
to investigate in the next section.
Peer reviews
191

## Page 7

Review quality prediction
In the previous section, we ﬁnd that the general quality of reviews declined as the
submission increased. As a result, a question arises as to how to detect low-quality reviews
and the effective features to detect them. This section proposes and studies the review
Figure 1.
Distributions of the
three metrics
Figure 2.
Proportions of
different scores from
2017 to 2019
EL
41,2/3
192

## Page 8

quality prediction task for three reasons. First, investigating impact features on
distinguishing review quality. Second, only a small proportion of the review text was
graded, so we hope to learn the Rcon values of the remaining reviews through machine
learning methods for further analysis. Third, assisting the meta-reviewer to screen reviews
and make a decision.
Task description
Let I be the set of reviews, our goal is to infer the three scores {Racc, Pai, Rcon} for all
reviews i [ I using:
f xi; revi; resi; ap
i


!
Racc; Pai; Rcon
f
g
where revi, resi and ap
i represent review feature vectors, the corresponding response feature
vectors and the abstract text belonging to paper p and review i. We assume that both
abstract and review text share the same vocabulary V. Besides these features, we also
Table 1.
Average values for
three metrics
Year
No. of submissions
RACC
PAI
RCON
2017
1,486
0.966
1.36
2.981
2018
2,748
0.843
1.37
2.752
2019
4,329
0.741
1.30
2.715
Figure 3.
Correlation matrix
Peer reviews
193

## Page 9

assume other types of information (e.g. conﬁdence scores) are also available for our task. We
use a vectorized representation xi to encode all nonreview features. The task can be regarded
as three subtasks of predicting Racc, Pai and Hrt, which are denoted as tr, tp and tc,
respectively. The three subtasks can be modeled as a multi-classiﬁcation problem or a
regression problem.
Feature engineering
Before feature engineering, we need to do text preparation. Text preparation commonly
consists of selection, cleansing and preprocessing of text (Liddy, 2000): ﬁrst, word segmentation
is performed. After removing all punctuation and some special characters, stop words are
ﬁltered based on a stop words list. To reduce the vocabulary size, we lemmatize each word.
Second, we create a vocabulary based on the cleaned corpus for further analysis. Third, we
propose four categories: central-level features (including score features, linguistic features and
sentiment features) and peripheral-level features (response features).
Score features: We use all peer review scores (rev_score) and conﬁdence scores (conf _score)
for a given submission to build an array of score-based features.
Linguistic features: Previous studies had widely adopted linguistic analysis of the report
narrative to evaluate the grammatical, lexical and semantic features of reviews (Sizo et al.,
2019; Falkenberg and Soranno, 2018). In this study, we introduce ﬁve linguistic features to
measure the characteristics of the content of the review:
For length of review (rev_len), we use the logarithm of the number of tokens in reviews
as a feature. In addition, we also extracted some common linguistic features: average
sentence length (avg_sent), number of unique words (num_unique) and number of sentences
(sent_len).
To calculate readability (read), the new Dale–Chall (NDC) readability formula (Chall and
Dale, 1995) is used. Unlike other formulas that use word length to assess word difﬁculty, the
NDC is based on the number of words per sentence and the proportion of difﬁcult words that
are not part of a list of “common words.” The smaller the readability score, the easier it is to
be understood.
Sentiment features: Sentiment analysis centers on identifying the viewpoint underlying the
documents. It has been applied to the analysis of online reviews, the discovery of public
sentiment and the prediction of elections (Lee et al., 2018; Ngo-Ye and Sinha, 2014). We propose
to implement the sentiment features in our tasks with sentiment analysis techniques, including
sentiment polarity (pol) and subjectivity (sub). The sentiment polarity is the overall orientation
of a certain text as positive or negative (Lau et al., 2014).
A
widely
applied
sentiment
analysis
techniques
is
adopted
in
this
study,
NaiveBayesAnalyzer. This sentiment analyzer is implemented by a Python module NLTK
and trained on a reviews corpus for sentiment analysis using the Naïve Bayes classiﬁer
method (Tseng et al., 2018). The polarity score is ranging from –1 to 1, where –1 represents
the most negative sentiment, whereas 1 represents the most positive sentiment. The
subjectivity is a ﬂoat within the range [0.0, 1.0] where 0.0 is very objective and 1.0 is very
subjective.
Response features: Few efforts have been put into investigating the response features of
scientiﬁc reviews. In this study, we extract the features of the response to predict the quality
of reviews for the ﬁrst time. We believe that the author’s response to the review indirectly
reﬂects the quality of the review in terms of sentiment polarity, response length, etc. We can
do feature engineering on the response from the following aspects.
Response polarity (res_pol) and response subjectivity (res_sub). The response sentiment
polarity and subjectivity may vary for different levels of reviews. Therefore, we propose to
EL
41,2/3
194

## Page 10

use response sentiment as a feature. Response polarity and subjectivity is calculated in the
same way as pol and sub.
Length of response (res_len). We use the logarithm of the number of tokens in response
as a feature. Besides, other linguistic features of responses are also considered as a part of
response features: average sentence length of response (p_avg_sent) and number of unique
words of response (p_num_unique).
Interactive features: One of the complexities of scientiﬁc reviews is that they are
interactive. The review process is not isolated and usually involves interaction between
authors, reviewers and meta-reviewers. First, three or four reviewers are required to write
reviews and give recommendation scores for a submission. Then, the rebuttal phase allows
authors to provide responses to address the criticisms and questions raised in the reviews
and to defend their work. To address the challenge, we consider feature engineering from
the perspective of the interaction between review and submission and the interaction
between review and response.
Review–abstract similarity (sim_ab). The ﬁrst step of a review is summarizing the paper’s
contribution. A lack of similarity between an abstract and its review may indicate that the
response is “off-topic.” Therefore, the similarity with abstract can be used to measure the review
quality. We use the adjusted cosine similarity formula because the cosine similarity only focused
on the similarity of directions and ignored the similarity of values. Cosine similarity measures the
similarity between two vectors by comparing the cosine of the angle between the two vectors and
determining whether the two vectors point in roughly the same direction. The smaller the angle
between the two vectors, the higher the cosine similarity between the two documents.
To calculate cosine value, we need to embed each document as a vector. First, a
dictionary is extracted from the corpus. Then, we compute the term frequency and inverse
document frequency using term frequency-inverse document frequency method. In this
way, we represent the document including abstracts and reviews as sparse vectors, ai and
ri. Then, the similarity between reviews and abstracts can be calculated as:
sim_ab ¼ < ai; ri >
jaijjrij
Review–response similarity (sim_res). We calculate review–response similarity in the same
way as we calculate sim_ab.
Number of references (num_ref). We also calculate the number of keywords referring to a
paper’s content (e.g. equation, section, ﬁgure). To be speciﬁc, we ﬁnd the occurrences of the
following keywords in the review text: “section,” “page,” “ﬁgure,” “paragraph,” “p.,” “ﬁg.”
and “equation” (Table 2).
Review quality prediction
Prediction model
In this paper, we choose three machine learning algorithms, which are common models used
in text mining tasks, including support vector machine/regression (SVM/SVR) as a kernel
machine method, random forest classiﬁer/regressor (RFC/RFR) as an ensemble of trees, K-
nearest neighbors classiﬁer/regressor algorithm (KNNC/KNNR) as nonparametric method
and multilayer perceptron (MLP) as a gradient boosting algorithm. These models have low
computational requirements and empirically demonstrated good classiﬁcation accuracy.
To further validate the performance of each category of features, we also design some
simpliﬁed variants as baselines. Speciﬁcally, we use leave-one-out strategy to design four
Peer reviews
195

## Page 11

baselines: RM-Senti removes sentiment features; RM-Ling removes the linguistic features;
RM-Resp removes response features; and RM-Inter removes interactive features.
Evaluation metrics
To evaluate the performance of different methods on our tasks, we adopt two evaluation
metrics for classiﬁcation tasks (tr, tp), including accuracy (ACC) and F1 score (weighted) (F1);
accuracy measures the proportion of correctly predicted samples to the total number of
samples, and F1 score combines precision and recall as an overall assessment of the
performance. The class for weighted F1 scores is averaged by using the number of instances
in a class as weights.
We choose mean absolute error (MAE) and mean squared error (MSE) to evaluate the
performance of regression task. MAE and MSE measure the difference between the real
value and the predicted value for a regression task. The smaller the value of MSE and MAE,
the better the model.
Implementation details
All numerical features are transformed into a normal distribution with the mean value of 0
and the variance of 1 by StandardScaler function in scikit-learn. For the hyperparameters of
SGD optimizer in MLP, we set the learning rate as 0.01. We use SVM with the radial basis
function (RBF) as the kernel function. And the penalty coefﬁcient is set to 1.0 and RBF
kernel is chosen for classiﬁcation and regression. The leaf size of KNN is set to 30. For
random forest algorithm, the number of estimators is set to 100. 10-fold cross-validation is
used for evaluation.
Result
Prediction results
Prediction results obtained with each subtask are presented in Table 3. Among the three
models, the random forest model achieves the best performance on all three tasks. This
Table 2.
Summary of the
proposed feature set
Category
Abbreviation
Feature
Description
Score features
rev_score
Review scores
Integer: [1,10]
conf_score
Conﬁdence scores
Integer: [1,5]
Linguistic features
rev_len
Review length
Integer
read
Readability
Numerical: [0,10]
sim_ab
Similarity with abstract
Numerical: [–1,1]
avg_sent
Average sentence length
Numerical
num_unique
Number of unique words
Integer
sent_len
Number of sentences
Integer
Sentiment features
pol
Sentiment polarity
Numerical: [–1,1]
sub
Subjectivity
Numerical: [0,1]
Response features
res_pol
Response polarity
Numerical: [–1,1]
res_sub
Response subjectivity
Numerical: [–0,1]
res_len
Response length
Integer
p_avg_sent
Average sentence length of response
Numerical: [–1,1]
p_num_unique
Number of unique words of response
Integer
Interactive features
sim_ab
Similarity with abstract
Numerical: [–1,1]
sim_res
Similarity with response
Numerical: [–1,1]
num_ref
Number of references
Integer
EL
41,2/3
196

## Page 12

might be because it is robust to oversampling biases in highly imbalanced data sets. RF
based on all features had an F1 score more than 0.6 and MSE score less than 0.12. This
indicated that they made a more accurate prediction. Compared with the SVM model and
MLP model, RF model has lower time and space consumption. Therefore, RF model is also
suitable considering that in actual use where the amount of data will be much larger than
the data in the experiment. We use RF predictions for further analysis.
Furthermore, we compare the performance of complete model with the model variant
that served as the baseline. The machine learning method we used is random forest model.
The results are shown in Figure 4. As we can see, all components are useful to improve the
ﬁnal performance. This indicated that the features from different modalities contributed
complementary information. Particularly, linguistic features and response features play a
crucial role in predicting Racc and Pai. After the removal of these two modules, the accuracy
of the optimal model decreased by 0.2% and 0.25%, respectively. This result indicates that
authors’ feedback is an important indicator of review quality. We also observed that the
optimal model outperforms RM-Senti and RM-Ling by 1.5% and 2.5% MAE score. The
result shows the complementary predictive power of sentiment features and linguistic
features. We will further investigate the contribution of each feature in next part.
Feature analysis
To interpret our results, we study the importance score of the features in our random forest
model shown in Figure 5(a)–(c). To demonstrate the distinction between reviews with
different quality levels, we also present the distribution of the different features for both
high- and low-quality reviews in Figure 6. We observe the following trends.
As can be seen from Figure 5, for task tr, tp, sentiment polarity is considerably more
informative compared to other features except for rev_score. As shown in Figure 6(a) and (b),
through the sentiment analyses, on average, the emotions expressed by the high-Pai reviews
(0.096) are more neutral than the low-Pai reviews (0.122), which is also true for Racc (0.10 vs
0.12). Moreover, readability is also effective features for Racc and Pai. Compared with high-
Racc and high-Pai reviews, low-Racc and low-Pai reviews are less easy to understand (e.g. Pai:
10.51 vs 10.85). Interestingly, some feedback features also play a signiﬁcant role in predicting
Table 3.
Prediction results
Model
tr
tp
tc
Acc
F1
Acc
F1
MAE
MSE
SVC/SVR
0.909
0.865
0.616
0.578
0.267
0.119
RFC/RFR
0.921
0.886
0.638
0.610
0.259
0.110
MLP
0.918
0.878
0.622
0.583
0.268
0.118
KNNC/KNNR
0.783
0.766
0.546
0.527
0.274
0.121
Figure 4.
Results of our model
and the baselines
Peer reviews
197

## Page 13

quality res_len for Racc, p_avg_sent for Pai [Figure 6 (c) and (d)]. We found that high-Racc
reviews have relatively shorter responses (321.31 vs 344.82), and high-Pai reviews also have
shorter average sentence length (21.6 vs 22.1). One possible explanation is that when Racc
deviates, there is a greater divergence between reviewers and authors, leading authors to write
longer responses. Besides, as shown in Figure 6(g) and (h), we observe that reviews with high
conﬁdence tend to be high-Racc and high-Pai. In the case of Racc, 73.4% of high-Racc reviews
had a conﬁdence score of 4 or higher, whereas the percentage is 64.4% in low-Racc.
In terms of the Rcon, rev_len, num_unique, pol and sim_ab are more informative
features. The cumulative distribution in Figure 6(e) shows that the high-Rcon reviews, with
491 words on average, tend to be longer than the low-Rcon that averaged 458 words. The
reason why num_unique is a powerful predictor is that it has a strong positive correlation
with rev_len (0.96). Moreover, High-Rcon reviews are also more neutral than the low-Rcon
review (0.111 vs 0.118). In addition, low-Rcon reviews have lower conﬁdence scores (3.89 vs
3.76) and lower sim_ab scores (0.064 vs 0.045) [Figure 6(f)] than the high-Rcon reviews. It
implies that the low-conformity reviews tend to be less conﬁdent and more inconsistent with
the abstract of the paper.
In sum, sentiment polarity, readability, review length and response length are four
important factors that distinguish the quality of a review. Low-quality reviews have shorter
lengths, longer responses, lower readability and less neutral sentiment, all of which will help
meta-reviewers value more worthy reviews when making ﬁnal decisions.
Conclusion
To summarize, this study contributes to the literature in several ways. First, we generalized
and proposed comprehensive metrics to assess the quality of peer review, thereby extending
Figure 5.
Importance scores of
the proposed features
EL
41,2/3
198

## Page 14

the prior study. Based on these deﬁned metrics, we can evaluate the effectiveness of the
review process from multiple aspects in a quantitative manner. We constructed a new data
set by incorporating peer review text data, citation data and conformity scores. A
submitter’s concerns about the peer review process were demonstrated on the data set: all
three indicators declined as the submission increased, and reviewers are becoming more
conservative in their recommendations.
To address RQ2 and RQ3, we proposed three subtasks for predicting the metrics. For
this purpose, this study proposed a feature-rich prediction model. Methodologically, it
contributes interpretable and meaningful results by using a white-box model compared to
the neural model for feature extraction of reviews. In addition, to our knowledge, our study
is the ﬁrst to take advantage of the full text (abstract, scores and responses) of peer reviews
to build multidimensional features, including interactive features and semantic features.
Figure 6.
Distributions of the
low- and high-quality
reviews for the
proposed features
Peer reviews
199

## Page 15

Previous studies on feature extracting of peer reviews have been focused on sentiment
features while lacking the exploration of other features (Wang and wan, 2018; Chakraborty
et al., 2020). Five types of features are proposed in this paper. It veriﬁed the power of each
kind of feature in distinguishing peer reviews’ quality. Compared to the existing literature,
this study identiﬁed that interactive features were feasible and well-performed in these
subtasks.
From the theoretical perspective, we explored the proposed features that correlated with the
peer review’s quality and revealed the effective features to distinguish reviews. For Racc and
Pai, the sentiment polarity is the most informative feature for predicting quality. Reviewers
with more neutral sentiment scored higher on these two metrics. It has been demonstrated that
review sentiment is a strong indicator for predicting proposals’ funding decisions (Luo et al.,
2021). Our ﬁnding extends this conclusion to review quality. More speciﬁcally, the neutrality of
sentiment is a reliable predictor of recommendation rating credibility (including Racc and Pai).
Moreover, authors’ feedback is an important indicator of review quality. The response length
and average sentence length may reﬂect the disagreement between reviewers and authors. On
the other hand, review length is a powerful feature for predicting Rcon. Reviews with longer
text length scored higher in terms of conformity. One possible interpretation is that longer
reviews are more comprehensive. Moreover, sim_ab is also an informative feature. Among the
criteria for conformity, a good review requires a good summary. The result shows that sim_ab
can reﬂect this aspect to some extent.
In addition to the above theoretical and methodological insights and implications, we
also consider this study as an early exploratory work with some practical implications. Peer
review quality has been an important research topic in the metascience community but
understudied due to lack of available data. With the rise of the OPR movement and the
increasing workload of reviewers, automated peer review has become an important issue for
the scientiﬁc community (Yuan et al., 2022). Although we do not yet have developed a
completely automatic review system, our study contributes preliminary insights and
methods to this promising challenge. In practice, well-qualiﬁed and meticulous human
reviewers can never be replaced but can potentially be supported by automated tools. We
believe some degree of review automation, like simple feature-rich model in this paper may
Figure 6.
EL
41,2/3
200

## Page 16

assist meta-reviewers in their assessments. The informative features also provide guidance
to meta-reviewers and junior reviewers. As OPR contributes to digital library collections,
readers can gain a more comprehensive understanding of the literature by incorporating
peer reviews with review assessments. Our work can also provide insights for researchers to
improve their papers.
The paper is, however, impaired by the following limitations. First, Rcon scores still rely on
subjective judgments and are not sufﬁciently granular. Second, the argumentative structure and
other important textual features such as evaluation aspects are not taken into consideration in the
proposed model. Some possible directions for further work are provided. A more reﬁned granularity
of peer review text evaluation methods will be considered using techniques from argument mining
and aspect mining. Recently, the technique of natural language processing has yielded some
interesting results. How to integrate the embedding model and feature engineering to develop an
automatic peer review assessment tool is a possible research direction.
Notes
1. The data set is available on: https://zenodo.org/record/7378791
2. https://openreview.net/
3. www.semanticscholar.org/
4. One example from ICLR can be found at: https://iclr.cc/Conferences/2021/ReviewerGuide
5. https://2020.emnlp.org/blog/2020-05-17-write-good-reviews
6. www.nature.com/articles/d41586-018-06991-0#
References
Angelidis, S. and Lapata, M. (2018), “Multiple instance learning networks for ﬁne-grained sentiment
analysis”, Transactions of the Association for Computational Linguistics, Vol. 6, pp. 17-31.
Anjum, O., Gong, H., Bhat, S., Hwu, W.M. and Xiong, J. (2019), “PaRe: a paper-reviewer matching
approach using a common topic space”, Proceedings of the 2019 Conference on Empirical
Methods in Natural Language Processing and the 9th International Joint Conference on Natural
Language Processing (EMNLP-IJCNLP), pp. 518-528.
Arous, I., Yang, J., Khayati, M. and Cudre-Mauroux, P. (2021), “Peer grading the peer reviews: a dual-
role approach for lightening the scholarly paper review process”, Proceedings of the Web
Conference 2021, pp. 1916-1927.
Ausloos, M., Nedic, O., Fronczak, A. and Fronczak, P. (2016), “Quantifying the quality of peer reviewers
through Zipf’s law”, Scientometrics, Vol. 106 No. 1, pp. 347-368.
Bornmann, L., Wolf, M. and Daniel, H.D. (2012), “Closed versus open reviewing of journal manuscripts:
how far do comments differ in language use?”, Scientometrics, Vol. 91 No. 3, pp. 843-856.
Chakraborty, S., Goyal, P. and Mukherjee, A. (2020), “Aspect-based sentiment analysis of scientiﬁc
reviews”, Proceedings of the ACM/IEEE Joint Conference on Digital Libraries in 2020, pp. 207-216.
Chall, J.S. and Dale, E. (1995), Readability Revisited: The New Dale-Chall Readability Formula, Brookline
Books, Brookline, MA.
Cortes, C. and Lawrence, N.D. (2021), “Inconsistency in conference peer review: revisiting the 2014
NeurIPS experiment”, arXiv preprint arXiv:2109.09774.
Falkenberg, L.J. and Soranno, P.A. (2018), “Reviewing reviews: an evaluation of peer reviews of journal
article submissions”, Limnology and Oceanography Bulletin, Vol. 27 No. 1, pp. 1-5.
Peer reviews
201

## Page 17

Fisher, M., Friedman, S.B. and Strauss, B. (1994), “The effects of blinding on acceptance of research
papers by peer review”, JAMA: The Journal of the American Medical Association, Vol. 272 No. 2,
pp. 143-146.
Gao, Y., Eger, S., Kuznetsov, I., Gurevych, I. and Miyao, Y. (2019), “Does my rebuttal matter? Insights
from a major NLP”, Conference Proceedings of the 2019 Conference of the North American
Chapter of the Association for Computational Linguistics: Human Language Technologies,
Volume 1 (Long and Short Papers), pp. 1274-1290.
Ghosal, T., Verma, R., Ekbal, A. and Bhattacharyya, P. (2019), “DeepSentiPeer: harnessing sentiment in
review texts to recommend peer review decisions”, Proceedings of the 57th Annual Meeting of
the Association for Computational Linguistics, pp. 1120-1130.
Helmer, M., Schottdorf, M., Neef, A. and Battaglia, D. (2017), “Gender bias in scholarly peer review”,
eLife, Vol. 6, p. e21718.
Henly, S.J. and Dougherty, M.C. (2009), “Quality of manuscript reviews in nursing research”, Nursing
Outlook, Vol. 57 No. 1, pp. 18-26.
Jecmen, S., Zhang, H., Liu, R., Shah, N., Conitzer, V. and Fang, F. (2020), “Mitigating manipulation in
peer review via randomized reviewer assignments”, Advances in Neural Information Processing
Systems, Vol. 33, pp. 12533-12545.
Kang, D., Ammar, W., Dalvi, B., van Zuylen, M., Kohlmeier, S., Hovy, E. and Schwartz, R. (2018), “A
dataset of peer reviews (PeerRead): collection, insights and NLP applications”, Proceedings of the
2018 Conference of the North AMerican Chapter of the Association for Computational
Linguistics: Human Language Technologies, (Long Papers), Vol. 1, pp. 1647-1661.
Langford, J. and Guzdial, M. (2015), “The arbitrariness of reviews, and advice for school
administrators”, Communications of the ACM, Vol. 58 No. 4, pp. 12-13.
Lau, T.P., Wang, S., Man, Y., Yuen, C.F. and King, I. (2014), “Language technologies for enhancement of
teaching and learning in writing”, Proceedings of the 23rd International Conference on World
Wide Web, pp. 1097-1102.
Lee, P.J., Hu, Y.H. and Lu, K.T. (2018), “Assessing the helpfulness of online hotel reviews: a
classiﬁcation-based approach”, Telematics and Informatics, Vol. 35 No. 2, pp. 436-445.
Li, S., Zhao, W.X., Yin, E.J. and Wen, J.R. (2019), “A neural citation count prediction model based on peer
review text”, Proceedings of the 2019 Conference on Empirical Methods in Natural Language
Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-
IJCNLP), pp. 4914-4924.
Liddy, E.D. (2000), “Text mining”, Bulletin of the American Society for Information Science and
Technology, Vol. 27 No. 1, pp. 13-13.
Luo, J., Feliciani, T., Reinhart, M., Hartstein, J., Das, V., Alabi, O. and Shankar, K. (2021), “Analyzing
sentiments in peer review reports: evidence from two science funding agencies”, Quantitative
Science Studies, Vol. 2 No. 4, pp. 1271-1295.
Ngo-Ye, T.L. and Sinha, A.P. (2014), “The inﬂuence of reviewer engagement characteristics on online
review helpfulness: a text regression model”, Decision Support Systems, Vol. 61, pp. 47-58.
Nguyen, J., Sanchez-Hernandez, G., Agell, N., Rovira, X. and Angulo, C. (2018), “A decision support tool
using order weighted averaging for conference review assignment”, Pattern Recognition Letters,
Vol. 105, pp. 114-120.
Olatunji, I.E., Li, X. and Lam, W. (2020), “Context-aware helpfulness prediction for online product
reviews”, Asia Information Retrieval Symposium, Springer, Cham, pp. 56-65.
Priatna, W.S., Manalu, S.R. and Sundjaja, A.M. (2017), “Development of review rating and reporting in
open journal system”, Procedia Computer Science, Vol. 116, pp. 645-651.
Ramachandran, L. and Gehringer, E.F. (2011), “Automated assessment of review quality using latent
semantic analysis”, 2011 IEEE 11th International Conference on Advanced Learning
Technologies, pp. 136-138.
EL
41,2/3
202

## Page 18

Rath, M. and Wang, P. (2017), “Open peer review in the era of open science: a pilot study of researchers’
perceptions”, 2017 ACM/IEEE Joint Conference on Digital Libraries (JCDL), pp. 1-2.
Ross, J.S., Gross, C.P., Desai, M.M., Hong, Y., Grant, A.O., Daniels, S.R. . . . and Krumholz, H.M. (2006),
“Effect of blinded peer review on abstract acceptance”, JAMA, Vol. 295 No. 14, pp. 1675-1680.
Shah, N.B. (2021), “JCDL 2021 tutorial on systemic challenges and computational solutions on bias and
unfairness in peer review”, 2021 ACM/IEEE Joint Conference on Digital Libraries (JCDL), pp. 356-357.
Shashok, K. (2008), “Content and communication: how can peer review provide helpful feedback about
the writing?”, BMC Medical Research Methodology, Vol. 8 No. 1, pp. 1-9.
Sizo, A., Lino, A., Reis, L.P. and Rocha, Á. (2019), “An overview of assessing the quality of peer review reports
of scientiﬁc articles”, International Journal of Information Management, Vol. 46, pp. 286-293.
Thompson, S.R., Agel, J. and Losina, E. (2016), “The JBJS peer-review scoring scale: a valid, reliable instrument
for measuring the quality of peer review reports”, Learned Publishing, Vol. 29 No. 1, pp. 23-25.
Tomkins, A., Zhang, M. and Heavlin, W.D. (2017), “Reviewer bias in single-versus double-blind peer
review”, Proceedings of the National Academy of Sciences, Vol. 114 No. 48, pp. 12708-12713.
Tran, D., Valtchanov, A., Ganapathy, K., Feng, R., Slud, E., Goldblum, M. and Goldstein, T. (2020), “An
open review of OpenReview: a critical analysis of the machine learning conference review
process”, arXiv preprint arXiv:2010.05137.
Tseng, C.W., Chou, J.J. and Tsai, Y.C. (2018), “Text mining analysis of teaching evaluation
questionnaires for the selection of outstanding teaching faculty members”, IEEE Access, Vol. 6,
pp. 72870-72879.
Van Rooyen, S., Black, N. and Godlee, F. (1999), “Development of the review quality instrument (RQI)
for assessing peer reviews of manuscripts”, Journal of Clinical Epidemiology, Vol. 52 No. 7,
pp. 625-629.
Wang, W., An, B. and Jiang, Y. (2018), “Optimal spot-checking for improving evaluation accuracy of peer
grading systems”, Proceedings of the AAAI Conference on Artiﬁcial Intelligence, Vol. 32 No. 1.
Wang, K. and Wan, X. (2018), “Sentiment analysis of peer review texts for scholarly papers”, The 41st
International ACM SIGIR Conference on Research and Development in Information Retrieval,
pp. 175-184.
Xiong, W. and Litman, D. (2011), “Automatically predicting peer-review helpfulness”, Proceedings of
the 49th Annual Meeting of the Association for Computational Linguistics: Human Language
Technologies, pp. 502-507.
Xiong, W., Litman, D. and Schunn, C. (2010), “Assessing reviewers’ performance based on mining
problem localization in peer-review data”, Educational Data Mining 2010-3rd International
Conference on Educational Data Mining, pp. 211-220.
Yuan, W., Liu, P. and Neubig, G. (2022), “Can we automate scientiﬁc reviewing?”, Journal of Artiﬁcial
Intelligence Research, Vol. 75, pp. 171-212.
Zhang, W., Lam, W., Deng, Y. and Ma, J. (2020), “Guided helpful answer identiﬁcation in E-commerce”,
Proceedings of The Web Conference 2020, pp. 2620-2626.
Corresponding author
Jie Meng can be contacted at: moonjaymengjie@gmail.com
For instructions on how to order reprints of this article, please visit our website:
www.emeraldgrouppublishing.com/licensing/reprints.htm
Or contact us for further details: permissions@emeraldinsight.com
Peer reviews
203
