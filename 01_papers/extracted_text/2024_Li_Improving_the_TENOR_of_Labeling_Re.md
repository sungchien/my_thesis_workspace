# **Improving the TENOR of Labeling: Re-evaluating Topic Models for Content Analysis** 

**Zongxia Li**<sup>**1**</sup> **Andrew Mao**<sup>**1**</sup> **Daniel Stephens**<sup>**3**</sup> **Pranav Goel**<sup>**1**</sup> **Emily Walpole**<sup>**2**</sup> **Alden Dima**<sup>**2**</sup> **Juan Fung**<sup>**2**</sup> **Jordan Boyd-Graber**<sup>**1**</sup> 

> 1University of Maryland, {zli12321, amao, pgoel}@cs.umd.edu, jbg@umiacs.umd.edu 

> 2NIST, {emily.walpole, alden.dima, juan.fung}@nist.gov 

3Morgan State University, dstephens@morgan.edu 

## **Abstract** 

Topic models are a popular tool for understanding text collections, but their evaluation has been a point of contention. Automated evaluation metrics such as coherence are often used, however, their validity has been questioned for neural topic models (NTMs) and can overlook a model’s benefits in real-world applications. To this end, we conduct the first evaluation of neural, supervised and classical topic models in an interactive task-based setting. We combine topic models with a classifier and test their ability to help humans conduct content analysis and document annotation. From simulated, real user and expert pilot studies, the Contextual Neural Topic Model does the best on cluster evaluation metrics and human evaluations; however, LDA is competitive with two other NTMs under our simulated experiment and user study results, contrary to what coherence scores suggest. We show that current automated metrics do not provide a complete picture of topic modeling capabilities, but the right choice of NTMs can be better than classical models on practical tasks. 

## **1 Introduction** 

Establishing a label set to organize a collection of documents is a fundamental task in many fields such as social science, and, linguistics, education. For example, in the social sciences, grounded theory emphasizes _structural coding_ as a framework for discovering similarities and differences in largescale experimental data and assigning meaning to it (Glaser and Strauss, 2017; Lindstedt, 2019; Krommyda et al., 2021). <mark>Such a process is diffcult</mark> i <mark>and time-consuming, partly because it requires a global understanding of the entire dataset, and local knowledge to accurately label individual documents.</mark> We emphasize that this strictly more general than document classification: classification presumes _a priori_ a label set; while we will use classifiers in our method, we first need a user’s help to determine the label set and the training data. 

Topic modeling (Boyd-Graber et al., 2017) has emerged as a popular tool to help with the _coding_ process to discover the label set (Section 2.4). These models treat documents as admixtures of latent topics, each represented by a distribution over words. The most popular topic model, Latent Dirichlet Allocation (LDA) (Blei et al., 2003) has over 40,000 citations with numerous extensions and variants (Churchill and Singh, 2022). 

Previously, Active Learning with Topic Overviews (Poursabzi-Sangdeh et al., 2016, ALTO) demonstrated that combining LDA with an active learning classifier could help people create label sets more efficiently. <mark>After topic models provide a global overview of the data, exposing the broad themes of the corpus, active learning selects documents that direct the annotator’s attention to topically distinct examples to label.</mark> Together, these two ingredients train a classifier to automatically label the documents more efficiently. 

However, a gap remains in the literature, given recent advancements in topic modeling. Neural topic models (NTM), which use continuous text embeddings to capture contextual and semantic relationships in high-dimensional data, have gained prominence, besting classical probabilistic topic models on automatic evaluation metrics such as coherence (Aletras and Stevenson, 2013). However, automated evaluation metrics have been called into question; Hoyle et al. (2021b) show they do not necessarily correlate with human ratings on topic model outputs and call for task-centered evaluations, such as helping users analyze content. 

We aim to fill this gap, and evaluate the effectiveness of neural, supervised, and classical topic models to help social scientists with content analysis and label set creation. We do this by taking the starting point of ALTO—classicial topic models applied to this problem—and probe “deeper” to create Topic-Enabled Neural Organization and Recommendations (TENOR), an interactive tool that 

840 

_Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics Volume 1: Long Papers_ , pages 840–859 March 17-22, 2024 _⃝_ c 2024 Association for Computational Linguistics 

supports various topic models with active learning to speed up the process of content analysis.<sup>1</sup> We conduct synthetic experiment on LDA, supervise LDA and three NTMs with followup user study and expert user study and show that the choice of Contextualized Topic Model (Bianchi et al., 2021) (CTM) helps users create higher quality label sets than using classical LDA, as measured by both cluster metrics (Section 4.3) and user ratings. However, LDA is still competitive or better when compared with two other popular NTMs. Thoughtfully using topic models as part of a larger system with human interactions gives a more comprehensive evaluation and understanding of their real-world usage (Section 4.5). 

## **2 Background** 

Manually sorting thousands of documents to establish a label set to create is mentally challenging and time-consuming. Baumer et al. (2017) compare grounded theory with topic modeling: although the two methods are from distinct fields, they produce similar insights on large-scale data. Topic models cluster documents and extract meaningful themes and can help users induce labels. 

For content analysis, machine learning and NLP focus on developing NTMs (Hoyle et al., 2021b), because they win nearly every automatic coherence metric. However, most of the computational social science community remains focused on older probabilistic models (Abdelrazek et al., 2023). Thus, we explore this open question: should we use classical or neural topic models for label induction and content analysis? 

One of the reasons that NTMs might be better is that ALTO showed the benefits of active learning (Settles, 2012): start with a dataset with an undefined label set; users add labels to the set by going through individual documents (guided by topic overviews); once the users establish at least two distinct labels for the label set, a classifier trained on the labeled documents can point users to documents that are either challenging for the current label set or that might require new labels. One of the criticisms of NTMs is that they are too granular and specific (Hoyle et al., 2021b), but this may be a boon for label induction: it can find candidates for a new label. 

In addition to ignoring neural models (which had not reached maturity when ALTO was proposed), 

> 1https://github.com/zli12321/TENOR.git 

another lacuna of (Poursabzi-Sangdeh et al., 2016) is that it ignores supervised topic models that can combine classification with topics. Supervised topic models (Mcauliffe and Blei, 2007) _change_ as labels are added and can adapt—for instance— when a user associates two labels with a topic. Thus we evaluate neural and classical topic models that tasks humans with creating a label set and annotating a document collection, with the assistance of topic models and a text classifier on the a dataset of US congressional bills (Adler and Wilkerson, 2008). 

We delve into specific topic models, active learning, and evaluation metrics for the rest of this section. 

### **2.1 Topic Models** 

Topic models identify latent themes within a corpus, providing a snapshot of its overall narrative. Given a set of documents and a specified topic count _K_ , these models divide documents into _K_ clusters. Each cluster represents a topic defined by key terms, denoting its core theme (examples in Appendix 3). Users can explore the corpus’s main themes and label individual documents with the topics and keywords. 

**Supervised Latent Dirichlet Allocation.** sLDA retains the generative process of LDA but also adds a step to generate labels for each document _given_ its empirical distribution over topic assignments in a document. For example, for movie comment reviews, LDA generates general topics people discuss movies that are unlikely to correlated with users’ star ratings. In contrast, sLDA can: an LDA topic about <u>romance</u> films would split into “good” and “bad” versions with sLDA. We use the classifier’s predictions as surrogate response variables, and update sLDA constantly as users label more documents. We expect sLDA’s topics to better reflect user inputs by interacting with the classifier trained with user input labels.<sup>2</sup> 

**Neural Topic Models** Current popular neural topic models include Contexualized topic models (Bianchi et al., 2021, CTM), BERTopic (Grootendorst, 2022), and Embedded topic model (Dieng et al., 2020, ETM). Theses neural models take ad- 

> 2Suppose a user creates 15 unique labels for 80 documents, we train the classifier on the 80 documents with the user input labels. Then we use the classifier to make predictions for all the documents and use the predictions as response variables for sLDA 

841 

vantage of pre-trained word embeddings with rich contextual information to enhance the quality of discovered topics. CTM builds on pre-trained language models like SBERT (Reimers and Gurevych, 2019) to generate sentence embeddings concatenated with Bag-of-Word (BoW) representations and runs a variational autoencoder (VAE) on the representation, while BERTopic uses UMAP (McInnes et al., 2020) and HDBSCAN (McInnes et al., 2017) create and refine topics from encoded word embeddings. ETM retains the same generative process as LDA but the topics are learned from word embeddings that contain rich semantic meanings instead of pure word distributions. 

### **2.2 Active Learning** 

Active learning (Settles, 2012) guides users’ attention to examples that would be the most beneficial to label for a classifier, using techniques such as uncertainty sampling. By directing users to annotate uncertain documents first, active learning is valuable in situations constrained by time or budget. 

### **2.3 Preference Functions** 

During the initial stages of training, a classifier must generalize to unseen data quickly. A rapid improvement facilitates high-quality data analysis and optimizes time and costs, especially for large datasets (Muthukrishna et al., 2019). Mathematically, “preference functions” are the tool that allows this early generalization in active learning generally and in TENOR specifically to get a good set of labels with representative documents as quickly as possible. 

<mark>A preference function uses uncertainty and diversity sampling to pick the most benef</mark> i <mark>cial document and guide users’ local attention to that document to label.</mark> According to the preference function, the classifier favors documents with the highest confusion scores that are most likely to be in the boundaries between multiple labels, which are documents that users are most likely to make new labels–uncertainty and diversity. For our baseline classifier, when it does not incorporate topic models, let _L_ be the label set probability distribution for document _d_ , the preference function for _d_ is : 

Here, H _d_ represents the cross-entropy (Shannon, 1948) of the classifier. <mark>The “most benef</mark> i <mark>cial” docu-</mark> 

<mark>ment is the one whose label distribution (as def</mark> i <mark>ned by a classif</mark> i <mark>er) is most confused: more mathematically, has the highest entropy.</mark> If the user can resolve that confusion by providing a new or existing label (or remove the document from the set), it will most benefit the next iteration of the classifier. 

We follow the insight of ALTO and interleave topic models and active learning to make the preference function topic-dependent. This is important for real-world scenarios where context-switching can impede human labeling throughput (Raeburn, 2022). <mark>First, the most confusing topic by the classif</mark> i <mark>er is selected, and then, within this topic, the document with the highest preference function score (the most confusing document) is chosen.</mark> 

Given _K_ topics from topic models, each document is characterized by a topic distribution vector _θ_<sup>_d_</sup> _≡{θ_ 1<sup>_d, θ_</sup> 2<sup>_d, . . . , θ_</sup> _K_<sup>_d}_.For a particular document,</sup> its predominant topic is: 

We also adopt hierarchical sampling for active learning (Dasgupta and Hsu, 2008) and incorporates vector representation of topic models and users’ label inputs to match their individual preferences (Zhang et al., 2019) 

With a clearly defined preference function, we choose a topic _k_<sup>_∗_</sup> first based on the following criterion: <mark>Given</mark> _K_ <mark>topics, let</mark> _Dk_ <mark>denote the set of all documents that are most prominently associated with topic</mark> _<mark>k</mark>_ <mark>. The classif</mark> i <mark>er selects a topic</mark> _<mark>k</mark>_<sup>_∗_</sup> <mark>such that its documents’ median preference score,</mark> H<sup>_t_</sup> _d_<sup>,</sup> <mark>is maximized.</mark> Formally, this is 

### **2.4 Evaluation Metrics** 

Our objective is for users to establish new label sets for a common dataset. This is a hard problem: indeed, Kleinberg (2002) proves that it is impossible to satisfy multiple reasonable clustering properties simultaneously. We thus, like ALTO we use tree of reasonable metrics—described below—to compare how far user-induced labels deviate from a gold label set (in this case, the consensus labels of political scientists on the congressional bills dataset). 

842 

In addition to these standard cluster evaluation metrics, we also measure the coherence for each topic of LDA, sLDA, NTMs (more detail in Appendix A). 

**Purity** Purity evaluates how _pure_ an induced cluster is: in other words, what proportion of documents in a cluster are not commingled with documents with a different gold label (Zhao, 2005). As we will see with many of these metrics, there is a clear failure mode: the purity metric can be easily manipulated by assigning a unique label to each document. We mitigate this risk by not disclosing these metrics to labelers and limiting the time users have to create labels. 

**Adjusted Normalized Mutual Information (ANMI)** Normalized Mutual Information (Strehl and Ghosh, 2003, NMI) assesses clustering quality by measuring the interdependence between true and predicted labels. One can gain insights of the true labels by understanding the predicted labels. The ANMI (Amelio and Pizzuti, 2016), an enhancement of NMI, corrects for the chance alignment of clusters. 

**Adjusted Rand Index (ARI)** The Rand Index (RI)(Rand, 1971, RI) measures for any pair of documents the probability that their gold labels and their assigned labels match. The Adjusted Rand Index (ARI) (Sundqvist et al., 2022, ARI) refines this measure by adjusting for chance, which can yield negative values if the new labeling actively contradicts the gold labeling. 

**Coherence** Normalized pointwise mutual information (NPMI) measures how semantically similar the top words of a topic are, which was proposed for classical topic models, but can also be used for NTMs (Aletras and Stevenson, 2013).<sup>3</sup> (Chang et al., 2009) uses large-scale of user study to show coherence creates a computational proxy that simulates human judgments for classical topic models. We use NPMI to evaluate the quality of topics generated by classical and neural topic models. 

The clustering metrics evaluate the alignment, quality, and information overlap between two clusters. A higher value in these metrics indicates greater similarity and alignment between the induced labels and the gold labels. However, using just one of them to measure user label quality has limitations. If users assign every document a dif- 

> 3 NPMI and ANMI are over different evaluation metrics over different probability spaces. 

ferent label, they will reach a perfect purity score, but that violates the task. ARI does not measure the quality of individual clusters. For example, two clusters might have high ARI, but both are very poor quality. ANMI is sensitive to the number of clusters, where a significant difference in the number of clusters between the standard cluster and classifier predictions can lead to a reasonable ANMI score, but the clusters have a high mismatch. By using all of them to complement each other, we are more confident in comparing the quality of classifier predictions. 

## **3 Study Setup** 

### **3.1 Groups** 

For the simulated user study, we use the following models in combination with active learning: 

1. (NONE); 

2. Latent Dirichlet Allocation–(LDA); 

3. Supervised LDA–(sLDA); 

4. Bertopic–(BERTopic); 

5. Embedded Topic Model–(ETM); 

6. Contextualized Topic Model–(CTM). 

Our baseline (1) NONE gives users access to a classifier with active learning, but no topic model organization to help them first establish a “big picture”. The rest of the groups provides the users topic overview and a classifier that has access to topic model probability vectors and active learning. More implementation details of our study groups are in Appendix B. 

### **3.2 Dataset** 

Our simulated experiment uses the 20newsgroups (Mitchell, 1999) and the Congressional bills dataset. Both datasets have hierarchical labels; the first level is a general category, such as _Health_ or _Education_ for the Bills; and recreation ( _rec_ ) or science ( _sci_ ) for 20newsgroups. Under each of the first layer labels, there are more specific labels; for example, under _Health_ , there are _Health Insurance_ , _Mental Health and Cognitive Capacities_ , _Children and Prenatal Care_ , etc. 

Since we want to test our system theoretically and in a user study setting, having datasets with hierarchical labels enables us to use more specific labels as user input labels and more general labels as standard labels in simulated experiments. In real-world settings, users are more likely to make 

843 

more specific labels that are more closely related to the contents of individual documents. 

### **3.3 Simulated Experiment** 

Before conducting a real-world user study, we run simulated experiments on both datasets. We choose _K_ = 35 topics for all five topic models.<sup>4</sup> Since users are more likely to create more detailed labels for each document, we use sub-labels as pseudouser labels, while using the more general labels as our gold standard. We use logistic regression as our classifier and unigram tf-idf as input features for the classifier.<sup>5</sup> We also concatenate topic probability distributions for all the documents with tf-idf features, which encodes topic information to the classifier for settings with topic models. We use incremental leaning (Rosenblatt, 1958) to fit and update the classifier after applying a synthetic label to each document.<sup>6</sup> The clustering quality is assessed by the classifier’s predictions with the more general labels using the three evaluation metrics. We run the experiment for 400 documents since we expect it to be the maximum for a participant to label within an hour. 

**Coherence and simulated experiment results do not have a direct relationship** CTM does the best on all cluster metrics on both datasets (Figure 1), while LDA and sLDA remain competitive with other NTMs. Topic models with higher NPMI in Table 1 do not necessarily have better simulated experiment results shown in Figure 1. ETM does the worst among all the groups—despite having high coherence—and CTM does the best, where LDA and sLDA are even better than BERTopic and ETM on the 20newsgroup dataset. 

While our synthetic data can serve as partial proxy, relying solely on automated evaluation metrics does not capture how much the users find the topic model helpful in helping them conduct content analysis. Thus, our next section investigates this question and surveys users’ ratings on how they find topic models useful. 

> 4We choose _K_ = 35 because it optimizes average coherence for all topic models (details and hyperparameter selections are in Appendix C). 

> 5Using sentence transformer features produces similar results but takes much longer to update. 

> 6With two exceptions...we reinitialize the classifier: if a new label class is introduced to the classifier; if SLDA is updated with surrogate response variables, we rebuild the features by concatenating tf-idf features with new topic information. 

|Dataset|LDA|sLDA|CTM|ETM|BERTopic|
|---|---|---|---|---|---|
|Bills|0.07|0.09|0.09|0.13|0.15|
|Newsgroup|0.06|0.05|-0.09|0.09|0.10|

Table 1: On average, NTMs have higher NPMI coherence than LDA, where BERTopic has the highest coherence, followed by ETM. However, the NTMs with higher coherence are not better than CTM and LDA under a taskbased experiment (Figure 1). 

## **4 User Study** 

We conduct a general user study and expert study to compare topic models in the rest of the paper. For the general user study, we compare settings (1) NONE, (2) LDA, (3) sLDA, and (6) CTM since CTM is the best-performing neural model in the simulated experiment. We use the Bills dataset to conduct a 60-user study with our interface, with 15 people in each group. Our Bills dataset’s topics are accessible to lay annotators and allows us to quantitatively understand users’ acclimation to the dataset as they explore the corpus. We then run a smaller, more qualitative followup expert study on an expert dataset, where the experts are familiar with the topics in the dataset with the best two models from our user study results. The goal of the expert study is to ensure that our user study results can generalize to experts with deeper knowledge of US federal policy. 

### **4.1 User Study Interface** 

For the groups using topic models, users are shown documents grouped by their top topic, with topic keywords. The document selected by the active learning preference function is highlighted and displayed both at the top of its topic and at the top of the interface. When users click a document, they are presented with its full text, label options, top five topics, and top ten keywords per topic. Words above a 0.05 threshold in the primary topic are highlighted. In NONE group, users see unsorted documents with the recommended one at the top. Clicking a document shows its contents, without topic keywords or highlights (detailed interface in Appendix F). 

### **4.2 Participant Recruitment** 

We sourced participants via Prolific, restricting our selection to individuals from the US with an approval rate exceeding 95% with at least ten previous participations on Prolific. Participants were randomly assigned to one of four groups, each ac- 

844 

<!-- Start of picture text -->
NONE LDA sLDA CTM ETM Bertopic<br>Bills 20newsgroup<br>0.8<br>0.7<br>0.6<br>0.5<br>0.4<br>0.3<br>0.3 0.20<br>0.2 0.15<br>0.10<br>0.1 0.05<br>0.0 0.00<br>0.4<br>0.4 0.3<br>0.2<br>0.2<br>0.1<br>0.0 0.0<br>0 100 200 300 400 0 100 200 300 400<br>Number Documents Labeled<br>Purity<br>ARI<br>ANMI<br><!-- End of picture text -->

Figure 1: Cluster scores of simulated labeling experiments, median of 15 runs. CTM with active learning has the highest score across all metrics and datasets. LDA and sLDA are better than or competitive with the other NTMs (ETM, BERTopic). Given these results on synthetic data, we use CTM for the human experiments. 

<!-- Start of picture text -->
NONE LDA sLDA CTM<br>0.6<br>0.4<br>0.2<br>0.2<br>0.1<br>0.4<br>0.3<br>0.2<br>0.1<br>20 40 60<br>Minutes Elapsed<br>Purity<br>ARI<br>ANMI<br><!-- End of picture text -->

Figure 2: User study label cluster metrics plotted against time. For each group, we take the median of each metric for every minute passed. The user study results are similar to the simulated experiment; CTM does the best on all three clustering metrics. 

commodating a maximum of fifteen participants.<sup>7</sup> Participants first reviewed the task instructions and completed a brief tutorial to familiarize themselves with the process. Participants complete a follow-up survey to receive a 20-dollar compensation after the one-hour session. 

> 7We use the same trained models from the simulated experiment. We update sLDA in the backend once the previous training is complete. 

### **4.3 Cluster Quality Evaluation Metrics** 

We record the purity, ARI, and ANMI for every minute passed during each session. For each group, we plot the median of each metric for every minute passed (Figure 2). 

**Topic model groups do better than NONE** Throughout the 60-minute study session, the classifier has a wide gap between groups with topic models and NONE. Topic model groups have faster early gains on all three metrics than NONE, confirming the results from Poursabzi-Sangdeh et al. (2016). 

**CTM does the best on cluster metrics, followed by LDA, sLDA, and NONE.** In real-world user applications, CTM is the best for classification. The classifier with neural topic features, trained on user input labels, can generalize unseen data better than classical generative topic probability features. Although CTM is the best, having the classifier have access to topic model features is better for the classifier to generalize and predict unseen data than not. We later manually evaluate the validity of the user labels by random sampling (Appendix E), where 98.38% of the selected examples are qualified under evaluations of two authors. 

**sLDA falters on compared to LDA and CTM** This is partly attributed to inaccuracies in the classifier’s predictions. For instance, when a user labels 30 documents midway through the session, the classifier, in turn, predicts labels for the entire dataset. 

845 

<!-- Start of picture text -->
NPMI  Confidence  Highligh Reliance<br>st 0 C\J 0 0 0 c:i c:i "! si: I I  ----,--------'--- 0  0 ' '  I I  ----,---- 0  '  a ----,----0  0 0 0  ' '  B  0  0 0  ' ' '  (0 C'J -C\J -11) st -I'- --- D---,----' ' '  QB ----'---'  ---,----' '  g------'------'  11) C'J -I'-0 st -C\J ---- D ----'-------,----' ' '  EJD ----,---- 0  ' ' '  ' '<br>LDA sLDA sLDA(user) CTM LDA NONE sLDA(user) CTM LDA NONE sLDA(user) CTM<br>Topic-Keywords Coherence  Topic-Keywords Reliance  Satisfaction<br>11)  D  (0 I'- -- ----,----' '  ----,----' ' '  I'- - 0  ----,----' '  ----,---- I  '<br>C'J -st -- g  ----'---' '  C'J -11) st -- □ B ------'------' '  11) st -- g  ----,----' '  8 D '<br>C\J - C\J - B C'J -<br>C\J - D' '  0  0<br>0 - 0 -<br>'  '  '<br>LDA NONE sLDA(user) CTM LDA NONE sLDA(user) CTM LDA NONE sLDA(user) CTM<br>I  I  I  I  I  I  I<br>B<br>I  I  I  I  I  I  I<br>(0  -<br>(0  -<br>(0  -<br><!-- End of picture text -->

Figure 3: The first Plot shows NPMI Coherence for all topics on the Bills dataset, where sLDA(user) is trained on user input labels, and sLDA is the initial model used for all sLDA users. The rest of the plots shows users’ rating on different questions on a scale 1 to 7, which the higher is better. Although sLDA is worse than LDA and CTM on clustering evaluations, most of the median of user ratings do not differ from CTM, and surpass LDA in some ratings. For ratings 2 to 4, NONE groups users all rate 0 because they do not have access to those features 

However, if the user only creates two label categories for the 30 documents, the lack of diversity of response variables can generate document topic probability as features that confuses the classifier. Nonetheless, sLDA can align certain topics with user intent labels, which means that sLDA might be capable of generating topic keywords that are semantically similar to user labels, thus improving users’ overall experience. Subsequent survey analyses will investigate whether sLDA supports this hypothesis in user survey ratings. 

**Examining coherence, quality of document clusters, and quality of topic keywords** We go through the topics with top two, middle two, and bottom two coherence scores for the models we use for user study (including sLDA trained on user labels), and show the NPMI, topic keywords, and a randomly selected passage from the topic in Tables 3 and 5.<sup>8</sup> Although the coherence scores vary for different topics, the top keywords are representative of the documents, but a low median coherence score does not necessarily show lower median user ratings (Figure 4). CTM has the highest top coherence scores but the median coherence score is lower than sLDA and LDA. However, CTM is still better on clustering evaluations and user ratings. 

> 8We load the saved sLDA model trained on user labels predicted by the classifier at the end of the session, we call it sLDA(user). 

### **4.4 User Ratings** 

Our survey comprises five questions aimed at gauging user judgment and evaluating topic models, using a scale ranging from 1 to 7.<sup>9</sup> 

**CTM and sLDA users rely more on topic models than LDA** Figure 4, the second to sixth plot show a summary of users’ ratings for question 1 to 5. The median of user ratings on CTM and sLDA are similar for most of the questions except for **Topic-Keyword Coherence** , which sLDA falls short. Based on the median user ratings, users generally rely more on topic keywords and highlights to create labels for documents if they are assigned to the CTM or sLDA group. Users also rate the topic keywords they use to label documents as more coherent for CTM and sLDA. Although the classifier in sLDA falls short on the three cluster metrics among the three topic models, users generally have better overall experience with sLDA than LDA users. 

**Automatic coherence likes LDA topics, users do not** Although the top topics for CTM, sLDA and sLDA(user) have higher coherence scores than LDA (Figure 4), LDA’s coherence scores are quite tight in 

> 9 **Confidence** asks how confident the users feel about their created labels. **Highlight Reliance** asks how much the users rely on the _highlight_ functionality to make labels. **TopicKeywords Coherence** asks whether users find the topic keywords coherent while they explore topics and peruse keywords to assist them in label creation. **Topic-keyword Dependence** investigates the frequency at which users consult the most related topic keywords while creating labels for documents. **Satisfaction** assesses the users’ overall satisfaction with the tool, exploring whether users find the tool likable and helpful. 

846 

<!-- Start of picture text -->
CTM LDA<br>0.5<br>0.4<br>0.3<br>0.08<br>0.04<br>0.00<br>0.20<br>0.15<br>0.10<br>0.05<br>0 10 20 30 40 50<br>Number Documents Labeled<br>Purity<br>ARI<br>ANMI<br><!-- End of picture text -->

Figure 4: We run a followup pilot study with six social science experts (three in each group) on their internal social science dataset (800 documents). They are familiar with the topics in the dataset. Up to the 50th document labeled, CTM still generalizes well for expert datasets and expert users. 

the boxplot and LDA has higher median coherence than the other two models. sLDA(user) has diverse coherence scores for its topics. However, when looking at the median user rating of all the five questions, LDA does not surpass CTM and sLDA: there is not a strong and direct relationship between coherence and human usability. This is a taskspecific confirmation of Hoyle et al. (2021a). 

**Different topic models, different purposes** We run ANOVA (Fisher, 1935) and posthoc TurkeyKramer for pairwise comparison between ratings of any two of the user groups. Users are less likely to rely on the topic keywords generated by LDA to label documents, compared to CTM and sLDA based on significance results (Table 2) because LDA generates overly general topic keywords that are less useful to label individual documents. For specific tasks, such as label set establishment and tasks involving understanding individual documents, CTM is a better choice. 

### **4.5 Expert Verification** 

The expert conditions were LDA and CTM, the two winning conditions in our general user study. Six experts all hold at least a graduate degree in community resilience related field that focuses on assisting communities and stakeholders on issues related to anticipated hazards conditions and disaster preparedness field.<sup>10</sup> We use the same user 

> 10https://www.nist.gov/community-resilience 

|**Metric**|**p-Value**|**Significant Pair**|
|---|---|---|
|Confidence|0.327|None|
|i<br>HighlightReliance|0.035|sLDAvs. LDA|
|topicCoherence|0.017|CTMvs. sLDA|
|topicReliance|0.034|CTMvs. LDA|
|satisfaction|0.002|NONEvs. Other 3|

Table 2: Significance test results across subjective ratings for three groups at a 0.05 significance level. There is no significant difference in user ratings between NTM and LDA except for _Topic-Keyword Reliance_ . For rows 2-4, we exclude NONE to do testing. The third column shows the group pairs that are statistically significant. For example, the significant pair for _satisfaction_ is between NONE and other three groups with topic models, and it indicates a difference of _user satisfaction_ rating between NONE and other three groups under a 95% confidence level, where the NONE users are less satisfied with their experience from the sixth plot in Figure 4. 

interface described in Section 4.1 with the given expert dataset on 800 documents. The documents are collected from local governments across the United States providing structured ways to set community-scale goals and developing plans for recovery of community functions after natural or human-caused hazards (U.S. Department of Commerce, 2020). Experts conduct analysis and assign labels to this dataset so they can understand different categories of hazards and develop plans for a community to prepare for anticipated hazards, adapt to changing conditions, and withstand and recover rapidly from disruptions. The dataset has been previously labeled by multiple experts using Cohen’s Kappa agreement (McHugh, 2012) over a six-month period. CTM surpasses LDA on two out of three clustering metrics and has similar ARI at the 50<sup>th</sup> document (Figure 4). 

**Experts rely less on keywords but still like them** Since all the experts are quite familiar with the topics in the dataset, one expert using LDA mentions that the topic keywords are not helpful but the highlighted texts are more helpful for individual document annotation. LDA produces topics that are too general, so experts already prefer the more specific keywords from CTM. 

## **5 Related Work** 

Applications of topic models are important, as exemplified by previous work by Fang et al (Fang et al., 2023), which addresses the human-centric applications of topic models. Bakharia et al. (2016) 

847 

shows that interactive topic models have gained traction among social science researchers and data analysts. Nevertheless, classical topic models dominate most applications in social science research (Boyd-Graber et al., 2017; Lin, 2009). Despite their theoretical advantages, this persistent preference for classical models underscores the need for comprehensive studies on the practical utility of NTMs. 

As one of the most popular topic models, LDA has been widely applied and tested in diverse fields from health (Paul and Dredze, 2011) to political opinion analysis (Chen et al., 2010), social media data analysis (Zhao et al., 2011), etc. Thus, LDA has already proved itself as a useful tool for real applications. 

For supervised models, most work focuses on sLDA’s power to predict response variables from text (Xu and Eguchi, 2022). Few works have study whether the induced topics align with user intents such as labeling. Using sLDA interactively for document recommendation and annotation is more intuitive and straightforward than using unsupervised classical LDA. 

Beyond connecting a single response variable to topic assignments, neural models offer even more flexibility and have over a hundred variants, but the evaluation of NTMs is mainly based on topic coherence, topic diversity, and classification applications (Zhao et al., 2021). The major framework of NTMs are mostly sequential NTMs, which leverages the architecture power of Recurrent Neural Network (RNN); NTMs with pre-trained language models, such as BERT, that already learns the semantic relationship and association of words from a large corpus of texts. NTMs have the advantage of producing higher automatic evaluation scores, and classification abilities, along with other more extensive applications that classical topic models cannot do, which includes texts generation (Tang et al., 2019; Wang et al., 2019), summarization (Zhao et al., 2020; Wang et al., 2020). 

However, with the new popularity of NTMs, to the best of our knowledge, there are still few works using NTMs for social science due to their complex architecture and more computing resource demands. Our work examines this gap to study the trade-off between using neural, supervised, or classical topic models. While some recent studies have compares NTM and LDA with human analysis of the topic outputs, they still predominantly rely on auto- 

matic evaluation metrics, with limited emphasis on analyzing the quality of models from a human perspective or task-based utility of topic models (Doan and Hoang, 2021). Papadia et al. (2023) concludes that LDA is better than NTM in metrics on coherence(Röder et al., 2015) and classification (Phan et al., 2008). However, this conclusion is for nonEnglish datasets. Our research intends to bridge this gap by conducting an English-language topic model quality evaluation, incorporating human interaction to help content analysis. 

Our approach differs from previous studies, which compares NTMs and classical models’ stability and alignment with stationary, pre-determined ground truth labels (Hoyle et al., 2021a). In the former, LDA was better; in the latter, LDA was better than many NTMs (Hoyle et al., 2021b). However, Hoyle et al. (2021a)’s approaches only evaluate topic models by analyzing human ratings on topic keywords with labels without any task applications. In contrast, for the tasks of content analysis and building a label set, the overly specific NTM keywords are actually helpful for people to come up with labels more easily than more general and dispersed keywords. While the overall topics may not look as “pretty” to a user, they are useful. 

## **6 Conclusion** 

We provide an interactive task-based evaluation of neural, supervised, and classical topic models, using the task of content analysis and label set creation. Using CTM with an active learning classifier helps both expert and non-expert annotators produce higher quality label sets more quickly, according to cluster metrics and human ratings, validating that the right choice of NTMs can be better than LDA for content analysis. However, LDA is still competitive with two other NTMs, contrary to what coherence scores would suggest. We show that current automated metrics do not provide a complete picture of topic modeling capabilities, but the right choice of NTMs can still be better than classical models on practical tasks. With the popularity of large language models (LLMs), future work can include exploring more effective ways to use TENOR combined with LLMs for content analysis, where experts have a set of pre-defined research question and hypothesis, and use TENOR to actively select documents to prompt an LLM to build up a label set for the dataset quickly to answer their research questions and verify their research hypothesis. 

848 

## **7 Limitations** 

We provide a human-in-the-loop framework to evaluate topic models, extending beyond automated evaluation metrics. Yet, our experiment only focuses on a very narrow and specific task to evaluate topic models. In addition, although our work shows that the right choice of NTM can bee more powerful than LDA for specific tasks, the debate about evaluation of topic models is still present. From a language perspective, our experiments are based on English dataset only. Our conclusions theoretically can be generalized to some other languages but need to be practically tested. It might come to a different conclusion for languages with completely different structures than English. Furthermore, with the rise of LLMs that can complete various tasks close to human level, the use of LLM to help with the process of label set generation, classification (Zhou et al., 2024), and content analysis is a more efficient and cost-effective approach that can simulates our human study compared with our human study in Section 4.5. A comparative analysis of the quality of labels created by actual human users and LLM would be valuable for the social science and NLP community to confirm the validity of using LLMs to simulate actual user studies to speed up their research process. We will conduct further comparative analysis between human created labels and LLM created labels in our future work. 

qualitative comments and feedback. Zongxia Li, Andrew Mao, Daniel Stephens, and Pranav Goel’s contributions are supported by the NIST Professional Research Experience Program. 

---
*（備註：系統已自動截斷後續 References 引用列表，以維護上下文純淨度）*