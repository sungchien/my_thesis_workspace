## Page 1

LimTopic: LLM-based Topic Modeling and Text Summarization
for Analyzing Scientific Articles limitations
Ibrahim Al Azher
Northern Illinois University
Dekalb, Dekalb, IL, USA
iazher1@niu.edu
Venkata Devesh Reddy
Northern Illinois University
Dekalb, IL, USA
dseethi@niu.edu
Hamed Alhoori
Northern Illinois University
Dekalb, IL, USA
alhoori@niu.edu
Akhil Pandey Akella
Northwestern University
Evanston, IL, USA
akhilpandey.akella@kellogg.northwestern.edu
Abstract
The “limitations” sections of scientific articles play a crucial role in
highlighting the boundaries and shortcomings of research, thereby
guiding future studies and improving research methods. Analyzing
these limitations benefits researchers, reviewers, funding agencies,
and the broader academic community. We introduce LimTopic, a
strategy where Topic generation in Limitation sections in scien-
tific articles with Large Language Models (LLMs). Here, each topic
contains the title and ‘Topic Summary.’ This study focuses on effec-
tively extracting and understanding these limitations through topic
modeling and text summarization, utilizing the capabilities of LLMs.
We extracted limitations from research articles and applied an LLM-
based topic modeling integrated with the BERtopic approach to
generate a title for each topic and ‘Topic Sentences.’ To enhance
comprehension and accessibility, we employed LLM-based text sum-
marization to create concise and generalizable summaries for each
topic’s Topic Sentences and produce a ‘Topic Summary.’ Our ex-
perimentation involved prompt engineering, fine-tuning LLM and
BERTopic, and integrating BERTopic with LLM to generate topics, ti-
tles, and a topic summary. We also experimented with various LLMs
with BERTopic for topic modeling and various LLMs for text summa-
rization tasks. Our results showed that the combination of BERTopic
and GPT 4 performed the best in terms of silhouette and coherence
scores in topic modeling, and the GPT4 summary outperformed
other LLM tasks as a text summarizer. Our code and dataset are avail-
able at https://github.com/IbrahimAlAzhar/LimTopic/tree/master.
CCS Concepts
• Computing methodologies →Natural language processing;
Cluster analysis; • Information systems →Data extraction
and integration; • Applied computing →Digital libraries and
archives; • Human-centered computing →Collaborative and
social computing systems and tools.
classroom use is granted without fee provided that copies are not made or distributed
for profit or commercial advantage and that copies bear this notice and the full citation
on the first page. Copyrights for components of this work owned by others than the
author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or
republish, to post on servers or to redistribute to lists, requires prior specific permission
and/or a fee. Request permissions from permissions@acm.org.
JCDL ’24, December 16–20, 2024, Hong Kong, China
ACM ISBN 979-8-4007-1093-3/24/12
Keywords
Research Limitations, Limitations sections, Large Language Models,
Information Extraction, Science of Science
ACM Reference Format:
Ibrahim Al Azher, Venkata Devesh Reddy, Hamed Alhoori, and Akhil Pandey
Akella. 2024. LimTopic: LLM-based Topic Modeling and Text Summarization
for Analyzing Scientific Articles limitations. In The 2024 ACM/IEEE Joint
Conference on Digital Libraries (JCDL ’24), December 16–20, 2024, Hong Kong,
China. ACM, New York, NY, USA, 12 pages. https://doi.org/10.1145/3677389.
3702605
1
Introduction
Examining the limitations sections of research articles offers nu-
merous benefits to researchers, institutions, and policymakers [24].
This analysis helps researchers learn from past shortcomings, iden-
tify new research avenues, and set realistic project expectations,
ultimately fostering a more productive research environment across
diverse fields [21]. Early-career researchers, in particular, can ac-
celerate their learning by studying these sections [35]. They can
develop novel approaches that advance their fields by uncover-
ing potential pitfalls and promising research gaps. Experienced
researchers can also gain deeper insights into their own research
limitations, which may lead to methodological innovations and
the development of new approaches that overcome existing short-
comings [1]. Recognizing these limitations can also catalyze cross-
institutional and interdisciplinary collaborations to tackle complex
issues [3, 7, 15, 20].
Furthermore, Editors and reviewers can expedite the review
process by understanding the drawbacks of a particular field. For
institutions and funding agencies [44] such as NSF, NIH, and DoE,
understanding research limitations could support the strategic al-
location of resources toward areas needing further exploration
[11, 38, 51]. Additionally, policymakers can play a crucial role in ad-
dressing identified limitations by implementing supportive policies
and providing targeted funding [2, 37, 39, 41]. Overall, a thorough
analysis of limitations sections promotes transparency [19, 25],
facilitates collaboration, and ultimately enhances the quality and
impact of future research initiatives [16]. Researchers can utilize
this structured categorization to better understand current limi-
tations in their field and direct future studies accordingly. This
enhances the accessibility and usefulness of the information for
researchers and practitioners [8].

## Page 2

JCDL ’24, December 16–20, 2024, Hong Kong, China
I.A Azher et al.
In this research, we propose a pipeline to process limitations sec-
tions from research papers and produce a list of topics with clear,
accessible descriptions. Our approach uses an LLM-based topic
modeling technique to generate insightful topics and concise sum-
maries that capture the essence of limitations discussed in research
articles. We experimented with models like Latent Dirichlet Alloca-
tion (LDA) and BERTopic [17], as well as various LLMs, including
GPT-4, GPT-3.5 [9], Mistral, and Llama 2, utilizing different prompt-
ing methods. Each generated topic is titled with a meaningful label
(Table 2). We applied BERTopic with LLMs to generate topics with
titles, and BERTopic generated Topic Sentence for each topic by
analyzing the topics (clusters) and selecting the most central docu-
ments for each topic. The Topic Sentences for each topic comprised
multiple lengthy, complex sentences that were difficult to interpret
because it collected various sentences from the dataset where some
sentences were too specific for particular limitations. To address
this issue, we implemented a text summarization approach using
LLMs to create concise summaries for each topic, enhancing their
comprehensibility. We experimented with various LLMs for text
summarization, including GPT-4 [9], Llama 3, Claude 3.5 Sonnet,
and GPT-3.5.
The key contributions of this work are as follows:
(1) We developed a structured approach to categorize research
limitations through topic modeling and to identify key themes
within the limitations.
(2) We integrated LLMs with BERTopic for topic modeling and
generating titles for each topic. We also applied LLMs to
create easy-to-understand, concise, and generalizable sum-
maries for each topic by distilling the key details of each
topic.
(3) We conducted experiments and comparative analysis using
various LLMs to determine the optimal performance for topic
modeling and text summarization and evaluated the results.
2
Related Work
Scholarly articles have long been recognized as a rich source for
diverse types of information [48]. Over the years, numerous stud-
ies have developed sophisticated tools and methods for extracting
elements such as abstracts [49], headers, keyphrases, methodolo-
gies, figures, tables, acknowledgments [28], future work [6], and
references from PDF documents. Initial approaches often combine
rule-based methods with machine learning techniques to enhance
the accuracy and scope of extraction. For instance, Houngbo and
Mercer [22] focused on extracting methodological sections using a
rule-based approach supplemented by machine learning. Further
developments saw the integration of specific tools to facilitate the
extraction process. Recent advancements have utilized more sophis-
ticated algorithms and deep learning such as used an unsupervised
graph-based algorithm for keyphrase extraction [40]. The use of
Convolutional Neural Networks (CNNs) marked a significant evo-
lution, as demonstrated by Ling and Chen [32], who applied CNNs
to extract both textual and non-textual content, showcasing the
potential of deep learning in managing complex document struc-
tures. Complementarily, Oelen et al. [36] focused on comparing
and aligning similar research contributions, assisting researchers
in navigating prevalent research themes.
Topic modeling techniques, such as Latent Dirichlet Allocation
(LDA), have been widely used across various fields [43]. While LDA
treats documents as a bag of words, it has notable limitations, in-
cluding the need to specify a fixed number of topics in advance and
its sensitivity to hyperparameters. To enhance the coherence of
topic representations, a bidirectional transformer model, BERT [13],
can be used, which captures the context of a word by considering
surrounding words. However, even with these improvements, inter-
preting topics can be challenging when relying solely on keywords
or topic words. To address this, we incorporate large language mod-
els (LLMs) such as GPT with BERTopic [17] to generate meaningful
titles for each topic, making them more comprehensible than word
representations alone.
The application of Large Language Models (LLMs) to text sum-
marization has significantly transformed the process, often yielding
results that surpass human-generated summaries in terms of effi-
ciency and cost-effectiveness [10, 42]. For example, the Long T5
model has proven effective for summarizing multiple documents
in literature reviews [50]. Similarly, BERT has been tailored to
summarize scientific texts [18], and newer models [45] are capable
of producing both abstractive and extractive summaries within a
unified framework. LLMs have also been used to facilitate topic
generation by extracting and aggregating topics from sentences
within documents. This process involves condensing the extracted
topics to provide a concise overview [46]. Further extending this ap-
plication, BERTopic has been integrated with LLMs for specific uses:
Koloski et al. [30] applied BERTopic with Llama 2 for literature min-
ing, and Kato et al. [27] utilized it alongside GPT for quantitative
political analysis. These efforts have been enhanced by fine-tuning
LLMs to optimize topic modeling capabilities [26]. Despite these
advancements, the field of extracting and generating limitations
from scientific articles remains relatively underexplored. While
there have been initiatives like those by Azher [4] and Faizullah
et al. [14] to generate limitations from scientific texts, and efforts
to apply multimodal LLMs for this purpose [5], the specific ap-
plication of BERTopic combined with LLMs to model topics and
summarize limitation sections in scientific papers has not been
widely pursued. This gap highlights a critical area for future re-
search, presenting opportunities to enhance the depth and accuracy
of scientific literature analysis.
Figure 1 illustrates the differences between our approach, Lim-
Topic, and traditional methods. Here, R denotes a research paper,
and n is the dataset’s total number of research papers. Traditional
summarization methods typically follow one of two approaches:
Traditional Approach 1: This approach combines all research
papers into a single dataset and applies a summarization algorithm
to create topics and summaries. While it preserves global context,
it often loses local context and relevant information specific to
individual papers.
Traditional Approach 2: This approach generates individual sum-
maries for each paper and then aggregates them. Although it main-
tains local context, it struggles to capture the global context, often
resulting in redundant information and lacking cohesive insights
across documents. To address these limitations, our method, Lim-
Topic, synthesizes both global and local contexts. We use BERTopic
with LLMs to create cohesive topics and generate Topic Sentences

## Page 3

LimTopic: LLM-based Topic Modeling and Text Summarization for Analyzing Scientific Articles limitations
JCDL ’24, December 16–20, 2024, Hong Kong, China
Rn
R1
Topics
Titles
Topics
Topics
Topic
Summary
Summary
Summary
R1
Rn
R1
Rn
Traditional
approach 1
Traditional
approach 2
LimTopic
Topic
Sentences
Feature
Traditional
Approach 1
Traditional
Approach 2
LimTopic
Global Context
•
•
Local Context
•
•
Contextual Details
•
Readable Title
•
Figure 1: Comparing features of LimTopic with traditional
approaches for text summarization.
BERTopic
LLM
Topic words
Topic
Sentences
LLM text
summarizer
Title of
each topic
Topic
Summary
Dataset
Rep. Model
Count
Vectorizer
UMAP
Seed Words
Sentence
Transformer
Zero Shot Min
Similarity
HDBSCAN
(Components of BERTopic)
Rep. Model
Figure 2: Details about BERTopic + LLM for generating title,
topic, and Topic Summary.
from the entire dataset, ensuring global context and relational co-
herence across papers. Next, we apply LLM-based text summa-
rization to refine each topic’s Topic Sentences, producing concise
summaries that capture local context and maintain relevant details.
This process not only preserves contextual depth but also generates
meaningful, clear topic titles that offer cohesive insights across all
research papers.
3
Dataset Collection and Pre-processing
Data collection: We took ACL research papers from the year 2023,
which comprise 2,896 papers consisting of 231 short papers, 1261
long papers, 976 findings papers, and 428 papers from the remaining
24 categories. We extracted all of the ‘limitation’ sections using a
hybrid approach. We used the Science Parse1 tool to extract text
in a JSON format, where section titles (e.g., abstract, introduction,
limitations) serve as keys and text of each section as the value. At
first, we applied this tool to automatically detect limitations sections
from scientific papers. We collected 1,406 papers with limitations
1https://github.com/allenai/science-parse
sections. However, Science Parse did not detect many limitations
sections because they were sub-sections within other sections.
The Science Parse tool can detect a section as a separate section
if any number (e.g., 1, 2, 3) appears as a prefix in a section heading;
otherwise, it will treat it as a sub-section within the other section.
So, we applied a rule-based approach to detect the rest of the 1,490
limitations sections. We searched for the word ‘limitation’ or ‘lim-
itations’ in the ethics, conclusion, future work, broader impact,
discussion, and other sections, except the abstract, introduction, re-
lated work, methodology, and acknowledgments sections since we
found that these sections mostly didn’t discuss their limitations, and
sometimes, they discussed other papers’ limitations. We initiated
the extraction process when we encountered the word ‘limitation’
or ‘limitations’ and continued until we reached the beginning of
the subsequent section or sub-section.
Categories
Explicit limitations
Implicit limitations
Short Papers
81
84
Long Papers
368
544
Findings ACL
573
510
Semantic Eval.
281
38
Industry Track
46
31
Table 1: Number of papers with Explicit and Implicit limita-
tions sections.
Title
Rank
Challenges and Approaches in Multilingual Language
Processing
2
Limitations in Dialogue System Quality Assessment
and Improvement
3
Reasoning limitations in Large Language Models
5
Advances and Challenges in Summarization Tasks
6
Multi-hop QA Model limitations and Challenges
7
Bias and limitations in AI-driven Hate Speech
Detection
15
Gender Bias in Language Models
21
Table 2: Some of the Titles of each topic after applying topic
modeling (BERTopic + GPT4). A higher rank means more
prominent.
Table 1 shows the number of papers extracted explicitly using
the SciParse tool and the number of papers for which we need a
rule-based approach in our dataset. Here, explicit limitation means
limitations sections are a separate section, and implicit limitations
means limitations sections aren’t separate; they are stored as a
sub-section or contained inside the other sections.
Data Pre-processing: We removed all punctuation, newline, non-
English words, equations, and the string "et al.." We also removed
the sentences that contained any links. We removed any limitations
section with a word count of less than 15, as we found that the
Science Parse tool had extracted unnecessary words. Many papers
contain irrelevant sentences after the ‘Limitation’ section, such as,
"Did you discuss any potential risks of your work?" the science
parse tool extracted. So, we checked and removed these types of
sentences. Also, we found that when we extracted ‘Limitation’ sec-
tions, it extracted some other section’s text. So we checked whether

## Page 4

JCDL ’24, December 16–20, 2024, Hong Kong, China
I.A Azher et al.
Topic 
Text
Summarization
Limitations
L1
L2
 Ln
Research
Papers
R2
R1
Rn
Topics, Title and Topic Sentences
(Topic-1) | Title (T1): Bias and limitation
in AI-driven Hate Speech Detection.
Topic Sentences (R1):One limitation of
this approach is the following: we are
assuming that the human annotated
labels represent a reasonable ground
truth.However, it’s likely that the
annotations have their own bias issues.
..
..
(Topic-j) | Title (Tj)
Topic Sentences (Rj) : .....
Topics, Title, and Topic
Summary
(Topic-1) | Title (T1): Bias
and limitation...
Topic Summary
(TS1):One major
limitation is the
assumption that human
annotations represent a
reasonable ground truth,
which may have their own
biases 
(Topic-j) |  Title (Tj)
Topic Summary (TSj).....
Modeling
Limitations
Extract
Text 
Summarization
Figure 3: LimTopic for generating meaningful topic titles with summaries from a large collection of text-form limitations
sections.
any ‘limitations’ section contained "future work," "ethics," "grants,"
"appendix," or "section." If we find such a section, we proceed to
remove that section from the ‘limitation’ section.
4
Method
Our proposed model, LimTopic utilizes BERTopic combined with
an LLM to analyze the limitations sections of research papers. As
shown in Figure 2, BERTopic generates topic words and Topic
Sentences for each topic. To enhance clarity, we applied an LLM to
generate meaningful titles for each topic and used the LLM again
to summarize the Topic Sentences into concise ‘Topic Summaries.
We illustrate our workflow in Figure 3. Initially, we gathered ACL
papers and extracted the limitations sections 𝐿= 𝐿1, 𝐿2, ....𝐿𝑛where
𝑛is the number of limitations from its corresponding research
paper 𝑅= 𝑅1, 𝑅2, ....𝑅𝑛. Then, we used topic modeling on all 𝑛
limitations sections and generated 𝑗topics, denoted by 𝑇1 to 𝑇𝑗.
Each topic 𝑇𝑜𝑝𝑖𝑐𝑖has a collection of topic words or keywords we
can denote as 𝑇𝑜𝑝𝑖𝑐𝑖= 𝑇𝑘1,𝑇𝑘2, .....𝑇𝑘𝑘. Topic modeling uncovers
a distribution of words for each identified topic. However, these
topics can be hard to understand due to a lack of semantic meaning,
leading to poor interpretation of the actual topic. Therefore, we
used BERTopic along with LLM and generated meaningful title 𝑇𝑖
and Topic Sentence 𝑅𝑖for each topic𝑇𝑜𝑝𝑖𝑐𝑖(Equation 1). Here 1 <=
𝑖<= 𝑗. Each Topic Sentence 𝑅𝑖is very long and hard to interpret, so
we use text summarization and generated Topic Summary 𝑇𝑆𝑖for
each topic𝑇𝑜𝑝𝑖𝑐𝑖(Equation 2). Hyperameter tuning of our proposed
model’s LimTopic described in section 5.3 (Figure 4d2).
𝑇1,2,..𝑗= 𝐵𝐸𝑅𝑇𝑜𝑝𝑖𝑐(𝐿1,2,..𝑛)
(1)
𝑆𝑇𝑗= 𝐿𝐿𝑀𝑠𝑢𝑚𝑚𝑎𝑟𝑖𝑧𝑒(𝑅𝑗)
(2)
5
Experiments
We experimented with four schemes after applying various pre-
processing methods to the dataset.
1. Topic Generation via LLM Prompting: LLM prompt engineer-
ing to generate topics and titles with a Topic summary (Figure 4a).
2. Topic Generation with LLM Fine-tuning: Utilized fine-tuned
Llama 2 to generate topics and titles with a Topic summary (Figure
4b).
3.Topic Modeling (BERTopic + LLM) with LLM Summariza-
tion: Proposed Model (LimTopic)
a. Integrating BERTopic with LLM as a topic modeling to generate
topic, title, and Topic sentences. (Figure 4c), (Figure 3, blue box)
b. LLM as a text summary on top of topic modeling (BERTopic +
LLM) to generate a concise Topic summary (Figure 4d), (Figure 3,
green box).
5.1
Topic Generation via LLM Prompting
Our initial approach used LLM prompt engineering to generate
potential topics, titles, and summaries from the dataset containing
limitations sections. We leveraged the LangChain library2 with
OpenAI’s API to facilitate prompt engineering. We loaded the en-
tire dataset and used GPT-3.5 with a prompt: “How many topics
can you generate by emphasizing limitations and generating topic
titles?” GPT-3.5 initially identified around 1000 topics focused on
limitations in the dataset. To ensure consistency, we applied the
self-consistency approach [47], using the same prompt again, which
confirmed the generation of 1000 topics. However, upon reviewing
these topics, we found them to be repetitive and overly generic,
with several topic titles appearing multiple times. We then applied
the same approach using GPT-4, which, in contrast, generated only
5 distinct topics, offering more focused and relevant results. Next,
we set 35 as the optimal number of topics, aligning with the 35
topics generated by BERTopic. We prompted GPT-3.5 with: “Can
you generate 30-35 topics? Could you create a title and a Topic
Summary for each topic within 250 words, with a particular focus
on its limitations?” GPT-3.5 generated 30 topics; however, many
titles were repetitive, and the summaries were too generic, lacking
detailed insights for each topic. Similarly, GPT-4 produced only five
topics, failing to capture the nuances of each limitation. To improve
performance, we implemented a sequential approach. First, we used
a prompt to generate a list of 35 concise topic names (one or two
2https://python.langchain.com/v0.2/docs/introduction/

## Page 5

LimTopic: LLM-based Topic Modeling and Text Summarization for Analyzing Scientific Articles limitations
JCDL ’24, December 16–20, 2024, Hong Kong, China
Dataset (Limitation sections)
 LLM prompt
Fine tuned
LLM
BERTopic
BERTopic + LLM
GPT 3.5
GPT 4
Llama 2
Mistral
Title for
each
topic
Topic words
Topic
Sentences
LLM text
summarizer
Topic
Summary
LLM prompt to
generate "Topic
Summary"
a
b
c
d
d1
d2
d3
d4
d21
c1
Figure 4: Experiment with various approaches to generate topic titles and Topic Summary. The X mark indicates poor results.
words each), which we referred to as seed words (Table 7). Using
this seed words list, we prompted the model to generate detailed
topics, titles, and Topic Summaries based on these seed words, as
shown in (Figure 5). However, the generated ‘Topic Summary’ is
small and lacks sufficient details.
prompt = '''
I have this topic list [seed word].
Can you generate 30-35 topics to try each sentence that belongs
to one of these classes? If not, make a new topic. Generate each
topic title and Topic Summaryof each topic within 150 words
'''
Figure 5: Prompt for topic generation using seed word
5.2
Topic Generation with LLM Fine-tuning
In addition to prompting, our second approach investigated fine-
tuning the pre-trained Llama 2 7b model using a 20% random sample
of our dataset and making it a ‘train dataset.’ We made our input as
a ‘Question-Answer’ pair where ‘questions’ is the topic title from
BERTopic + LLM and ‘answers’ is the text from limitations sections
to train the Llama model. We employed a fine-tuned approach with
low-rank adaptation (LoRA) [23]. LoRA introduces two smaller
matrices where the original weight matrix remains frozen during
fine-tuning, and these two smaller matrices will add in the original
weights. The model will learn new patterns without changing the
pre-existing model structure. LoRA helps preserve knowledge by
modifying a small fraction of the model’s parameters. Then we
used QLoRA [12] for 4-bit quantization instead of 16 or 32 bits, and
it reduced the precision of the numerical values in parameters for
speeding up computation. We set these parameters, ‘batch size’ = 4,
‘lora attention dimension’ = 64, ‘lora alpha’ = 16, and ‘lora dropout’
= 0.1, ‘maximum token length’ = 512, and used the Adam optimizer
with a learning rate 2e-4. After 100 iterations, the loss dropped
and converged. We fine-tuned the model using the ‘train dataset’
and created a new model and tokenizer. Next, we added test data
to the new model and used prompts to generate topics, titles, and
Topic Summary for each topic. We approached the prompt using
two distinct methods: In our first approach, we used the prompt,
“Based on the above information, extract topics with a short label
and Topic Summary." Here, we didn’t specify the number of topics.
In the second approach, we specified the number of topics to 30-
35 and asked prompts to generate titles and Topic Summary for
each topic. We chose this number because BERTopic generated this
number of topics. However, the fine-tuned Llama model’s output
was not satisfactory. In both cases, it generated five topics, and the
Topic Summary snippets were generic and lacked sufficient detail.
5.3
(LimTopic) Topic Modeling (BERTopic +
LLM) with LLM Summarization
To alleviate the problem in earlier approaches, such as LLM Prompt
(Figure 4a) and Fine Tuning approach ( Figure 4b) we implemented
BERTopic with LLM ( Figure 4d), and it shows better performance
consisting of better topics, titles, and Topic Summaries. It generates
better human-understandable topic titles than ( Figure 4c) also,
which generated topic words or keywords only.
5.3.1
Experimenting with BERTopic. We initially experimented
with Linear Discriminant Analysis (LDA) for topic modeling, aim-
ing to capture specific limitations for each topic. However, LDA
only produces topic words, making it difficult to grasp the actual
meaning of each topic. Additionally, the topic summaries gener-
ated by LDA often covered unrelated or inconsistent limitations,
as LDA grouped diverse sentences that did not always address the
same topic coherently. To address these issues, we implemented
BERTopic, which, unlike LDA, gathers related sentences for each
topic as Topic Sentences, providing a more cohesive context. While

## Page 6

JCDL ’24, December 16–20, 2024, Hong Kong, China
I.A Azher et al.
system prompt = '''
You are a helpful, respectful and honest assistant for labeling
topics.
'''
example prompt = '''
I have a topic that contains the following documents:
- Traditional diets in most cultures were primarily plant-based
with a little meat on top, but with the rise of industrial-style meat
production and factory farming, meat has become a staple food.
- Meat, but especially beef, is the worst food in terms of emis-
sions.
- Eating meat doesn’t make you a bad person, not eating meat
doesn’t make you a good one.
The topic is described by the following keyword: ‘meat, beef, eat,
eating, emissions, steak, food, health, processed, chicken’.
Based on the information about the topic above, please create a
short label or title for this topic. Make sure you only return the
label and nothing more.
'''
main prompt = '''
I have a topic that contains the following documents:
[DOCUMENTS]
The topic is described by the following keyword: [KEYWORD].
Based on the information about the topic above, please create a
short label of this topic. Make sure you to only return the label
and nothing more.
'''
prompt = system prompt + example prompt + main prompt
'''
Output
Title = Challenges on Dense Retrieval Models in Information
Retrieval
Topic Sentences: However, it is unclear how it may be
adapted for the single-representation dense retrieval prf
model.In addition, in this...
Figure 6: Prompt for topic modeling (BERTopic + GPT).
BERTopic generates topic words, determining a clear title for each
topic remains challenging. To improve interpretability, we inte-
grated an LLM with BERTopic to generate descriptive titles (Figure
3, blue area). Furthermore, we applied LLM-based text summariza-
tion to refine Topic Sentences into focused summaries that clearly
convey each topic’s specific limitations (Figure 3, green area). We
began experimenting with BERTopic using a pre-processed dataset
(Figure 2). BERTopic has various elements where the tokenizer con-
verts text into smaller tokens, UMAP [34] reduces the dimension of
text embedding for clustering, Count Vectorizer creates a matrix of
token counts which calculates class-based TF-IDF score, and Sen-
tence Transformers create dense embedding vectors with capturing
semantic meanings of the sentence. Figure 2 dotted line denotes
those elements are optional in BERTopic. We experimented with
those optional elements and found that integrating ‘seed words’
(Table 7) improves performance. We explored combinations of these
approaches, such as:
a) with/without seed word, b) with/without UMAP and c) with/without
HDBSCAN. Here, the seed word contains the prominent word for
each topic in the dataset. We use these seed words for guided topic
modeling. To generate seed words, we used a GPT-4 prompt to
produce 30-35 topic names, each consisting of one or two words
(Table 7). We then used this list of words to guide topic mod-
eling in BERTopic. We use UMAP for dimensionality reduction,
which involves capturing lower dimensions from local and global
high-dimensional space. We also experimented with HDBSCAN in
BERTopic. However, when employing UMAP, it copies the example
of the prompt and produces it in the topic summary for some topics.
After reducing the dimensionality of input embeddings, we use
HDBSCAN [33], a clustering process, to extract topics. However,
HDBSCAN decreased the performance. One reason is that BERTopic
generated high-dimensional data, whereas HDBSCAN used Eu-
clidean distance, which doesn’t capture the semantic distance be-
tween words. We experimented with the combination of UMAP,
HDBSCAN, and seed word and measured the performance of the
silhouette and coherence scores as a quantitative study. Only in-
cluding seed words with BERTopic improved performance, whereas
UMAP and HDBSCAN led to decreased coherence and silhouette
scores. BERTopic generated topic words or keywords for each topic.
However, LLM can generate more coherent and descriptive titles
for each topic, making more straightforward interpretability, and
deeper contextual understanding can capture the breadth and nu-
ances of a topic. So, we integrate LLM with BERTopic to create
titles for each topic.
5.3.2
Prompt Engineering on LLM for topic modeling. After
applying BERTopic, we used a large language model (LLM) to gener-
ate topic titles. BERTopic allows customization through various pa-
rameters, such as text embedding, dimensionality reduction (using
UMAP), clustering (using HDBSCAN), and representation. In this
case, we used the LLM as the representation model, illustrated by
the label ‘Rep. Model’ in Figure 2. By using LLM-generated outputs
for topic modeling, we improved the quality of topic titles, moving
beyond simple keywords to meaningful, refined titles. Additionally,
the LLM refined the textual output provided by BERTopic. For this
process, we designed two types of prompts for the LLM. In the first
approach, we used prompts to generate concise topic titles (shown
in Figure 6). In the second approach, we used prompts that created
both topic titles and a brief Topic Summary for each topic (Figure 7).
While these summaries gave an overview of each topic, they were
intentionally kept general and did not generate detailed content.
On the other hand, BERTopic also generated more comprehensive
’Topic Sentences’ by aggregating content from relevant sections
throughout the text (Figure 3, blue area). These Topic Sentences
were lengthy and detailed, covering nuanced aspects of each topic.
To condense this information, we applied a text summarization
technique with the LLM (section 5.3.3) to create clearer, focused
Topic Summaries for each topic (Figure 3, green area). We also ex-
perimented with few-shot and zero-shot prompting techniques [29].
Testing with one to five examples for few-shot learning, we found
that providing one example worked best; using more examples
sometimes led to overfitting, where the LLM would incorporate
content from the example responses directly into the summaries,
reducing the quality of the output.
5.3.3
Experimenting on LLM for text summarization. In the
previous approach, we didn’t get a good ‘Topic Summary’ for each
topic using the prompt in BERTopic + LLM (section 5.3.2, Figure:
7, and BERTopic only (section 5.3.1). BERTopic generated topic
sentences for each topic, which collects various texts related to

## Page 7

LimTopic: LLM-based Topic Modeling and Text Summarization for Analyzing Scientific Articles limitations
JCDL ’24, December 16–20, 2024, Hong Kong, China
prompt = '''
I have a topic that contains the following documents:
[DOCUMENTS].
The topic is described by the following keyword: [KEY-
WORD].
Based on the information above, extract a short topic label
and ‘Topic Summary’ in the following format: topic: <topic
label> Topic Summary: <texts>"
'''
Output
Title = Challenges and limitations in Clinical Data
Usage and NLP Model Evaluation in Healthcare
Topic Summary: In this text elucidates significant
constraints encountered in the use of clinical data
for NLP model evaluation, particularly in healthcare
settings. The study’s...
Figure 7: Prompt for topic generations with Topic Summary.
the topic across the dataset. Each topic’s Topic Sentences are long,
averaging 800 words, making them lengthy and potentially en-
compassing multiple limitation types. So, we started with Topic
Sentences for each topic. To address this, we applied LLM-based
summarization for each topic’s Topic Sentences by employing the
prompt in Figure 8 and generated a Topic summary for each topic.
prompt = '''
"Can you summarize the following texts within 130-140
words, putting more emphasis on the limitations of the
‘title’?" '''
Figure 8: Prompt for text summarization.
This process yielded concise summaries offering a generalized
overview of each topic’s specific limitations (See Tables 2, 11). We
also experimented with various LLMs for summarization, including
GPT 4, GPT 3.5, Llama 7B, Llama 13B, and Mistral, and used GPT 4
and Claude 3 as a Judge.
Category
Optimal parameters
number of neighbors (UMAP)
13
number of components (UMAP)
7
min topic size
10
zero shot min similarity
0.75
Table 3: Optimal parameters for BERTopic.
6
Results and Analysis
We used coherence and silhouette scores to measure the quality of
topic modeling. The silhouette score, ranging from -1 to 1, evaluates
how well each cluster is formed by comparing intra-cluster similar-
ity with inter-cluster dissimilarity. The coherence score assesses
semantic similarity among frequently occurring words within a
topic, indicating how well the words and phrases align within a
topic’s context. For measuring the quality of text summarization,
we used ROUGE-1, ROUGE-2, ROUGE-L, BLEU, and BERTScore as
a quantitative method 10, and some other metrics such as Gram-
matically, Readability, so on as a LLM as a judge method (Table
9).
6.1
Topic Modeling:
BERTopic generates topic words for which we can easily measure
the coherence score. However, measuring the coherence score us-
ing a title instead of topic words is impossible. To alleviate this
problem, we applied keyBERT to each topic’s Topic Sentences and
extracted keywords using BERT-embedding and cosine similarity,
which were the most similar to the documents. Next, we calcu-
late the average coherence score for each topic (Table 4). Table 4
shows several topic-modeling models we used; some are traditional
topic models like LDA and BERTopic. We start the experiment with
LDA, a probabilistic model with a 0.375 coherence score, whereas
BERTopic gives a big jump to a 0.601 coherence score, and if we use
UMAP, the coherence score drops. UMAP is one approach used for
dimensionality reduction to speed up the training process, but its
drawback is that it requires assistance handling large amounts of
data. Then, we added LLM with BERTopic to generate titles for each
topic. We applied two prompts: one generates a ‘Topic and title,’
and the other generates a ‘Topic, title with the Topic Summary.’
We found that the latter approach showed better coherence and
silhouette scores when we applied BERTopic with GPT 4. We also
experimented with a few shots and a zero-shot approach, and a
few shots achieved a 0.021 more coherence score and 0.059 more
silhouette score. Also, BERTopic + GPT 4 (few shots) achieves 0.016,
0.19, 0.123, 0.098 more performance than BERTopic, BERTopic +
GPT 3.5 (few shots), Llama 7b (few shots), Llama 13b (few shots) in
terms of coherence score respectively.
Our proposed BERTopic + GPT-4 model produced 35 topics with
descriptive titles with the rank. Here, a higher rank means more
prominent this type of ‘Limitation’ in the dataset. (See Table 2).
In GPT 4, we experimented with one, two, three, four, and five
examples in a few shots and found that one shot is better, whereas
in other cases, the generated text mimics the example from the
prompt. The performance of LLM in producing subject titles from
the input text is highly contingent on the size of the context win-
dow. We used GPT 3.5 Turbo, which has a context window size of
16,385 tokens, whereas GPT 4 Turbo has a larger context window
of 128,000 tokens. Also, BERTopic + GPT4 has the capability to
achieve a stronger understanding with more parameters trained on
vast datasets, capturing the abstract themes of keywords provided
by BERTopic, which ends up with GPT 4 outperforms other models
(Table 4).
In other cases, the output was not sound when we integrated
BERTopic with GPT 3.5, Llama 7b, Llama 13b, or Zephyr (Mistral
7b). Here, Llama 7b, Llama 13 b, and Mistal generated topic word
(keyword) for each topic. We used a prompt to create titles here, but
the topic titles must be more concise. GPT 3.5 produced very little
Topic Summary; Llama 7b and 13b produced some Topic Summary
on certain topics; and Zephyr (Mistral 7b) also produced some
irrelevant topic titles and Topic Summarys. One possible reason
for the poor performance of Zephyr (Mistral 7b) is that it’s got
512 tokens as a context length when we integrate with BERTopic,

## Page 8

JCDL ’24, December 16–20, 2024, Hong Kong, China
I.A Azher et al.
Model Name
Topic and Title
Topic, Title with Topic Summary
Silhouette Score
Coherence Score
Silhouette Score
Coherence Score
LDA
-
-
-
0.375
BERTopic
-
-
0.577
0.601
BERTopic + UMAP
-
-
0.586
0.581
BERTopic + GPT 3.5 (zero-shot)
0.551
0.468
0.544
0.520
BERTopic + GPT 3.5 (few-shot)
0.407
-
0.546
0.427
BERTopic + GPT 4 (zero-shot)
0.561
0.487
0.529
0.596
BERTopic + GPT 4 (few-shot)
0.530
0.509
0.588
0.617
BERTopic + Llama 7b (zero-shot)
-
-
0.576
0.497
BERTopic + Llama 7b (few-shot)
-
-
0.558
0.494
BERTopic + Llama 13b (zero-shot)
-
-
0.578
0.517
BERTopic + Llama 13b (few-shot)
-
-
0.558
0.519
BERTopic + Mistral 7b (zero-shot)
-
-
0.524
0.551
Table 4: Performance comparison of different models for Topic Modeling.
Sentence Transformer
Min Topic Size
Clusters
Silhouette Score
Coherence Score
Bge-base-en-v1.5
10
23
0.542
0.632
allenai-specter
10
30
0.493
0.608
paraphrase-MiniLM-L6-v2
10
28
0.502
0.544
all-mpnet-base-v2
10
39
0.590
0.591
all-MiniLM-L12-v2
10
33
0.601
0.581
all-MiniLM-L12-v2 (without umap)
10
32
0.578
0.601
all-MiniLM-L6-v2
10
31
0.528
0.715
paraphrase-multilingual-MiniLM-L12-v2
10
28
0.460
0.521
paraphrase-MiniLM-L6-v2
10
28
0.502
0.544
bert-base-nli-mean-tokens
10
2
0.454
0.503
all-distilroberta-v1
10
34
0.591
0.594
msmarco-distilbert-dot-v5
10
30
0.460
0.548
multi-qa-MiniLM-L6-cos-v1
10
25
0.498
0.627
Table 5: Performance of various sentence transformers for topic modeling in BERTopic.
You are a very helpful, respectful assistant. Please take time to fully read and understand the
context. Please select which "Prompt" is better in terms of Grammaticality, Cohesiveness, Understandability,
Likability, Cohesiveness, Coherence, Likability, Relevance, Fluency, and describing a very good way of a particular
limitations. Note: Please take the time to read and understand the story fragment fully. Rate each prompt out
of 5 ratings, where 5 is best and 1 is worst.
Table 6: Prompt for GPT 4 to evaluate summary.
Language
Dataset
Corpus Size
Computational
Machine Translation
Tokenization
Costs
Interpretability
Morphology
Semantic
Memory
Skewed Distributions
Biased Distributions
Small Size
Generalizability
Bias
Hyperparameter
Hardware
Real world
Robustness
Noisy
Time
Annotations
Evaluation
Diversity
Segmentation
Metrics
-
-
-
Table 7: Seed words: these words generated by LLM from the dataset are used as a chain approach for topic generation.
Model
GPT 4
Turbo
GPT 4
GPT 3.5
Turbo
GPT 3.5
Silhouette
Score
0.588
0.518
0.546
0.540
Table 8: Topic modeling performance comparison in GPT
variants with BERTopic.
where the input length is much higher (Table 4, Fig: 9). Llama 7b,
13b produces some irrelevant topics and titles because of the smaller
parameter size and context window compared to GPT.
We also experimented with GPT 4 and GPT 3.5 variants with
BERTopic for topic modeling. Both models have famous variants,
such as GPT 4/3.5 and GPT 4/3.5 turbo. We found that the GPT
turbo version performs better than the GPT version for topic mod-
eling in Table 8. Here ‘gpt-4-turbo-preview’ performs best (Tables
4, 8). We found that ‘all-MiniLM-L6-v2’ achieves the best coherence
score, and ‘all-MiniLM-L12-v2’ achieves the best silhouette score
(Table 5). One reason is that those embeddings are fine-tuned for
general purposes, capable of preserving key semantic information
for embedding, and trained on diverse datasets. Another important

## Page 9

LimTopic: LLM-based Topic Modeling and Text Summarization for Analyzing Scientific Articles limitations
JCDL ’24, December 16–20, 2024, Hong Kong, China
Figure 9: Dataset size vs Performance
parameter is ‘minimum topic size,’ which specifies a topic’s mini-
mum size. We experimented with minimum topic sizes of 7, 10, and
12 and found that 10 is optimal. The minimum topic size of less than
10 will generate many overlapping topics, and more than 10 will
generate fewer topics by combining two or more topics. In addition,
we experimented with another parameter, ‘zero-shot min similarity,’
experimenting with 0.7, 0.75, 0.8, and 0.85 and found 0.75 provides
the best coherence score. Additionally, we used ‘CountVectorizer’
and removed the stopwords in the pre-processing stage. Further-
more, adding more data enhances the quality of topic word in the
BERTopic + LLM (GPT 4, GPT 3.5, Llama 2), ensuring that each
topic’s word aligns well with their respective cluster. We also ex-
perimented using BERTopic with UMAP. After varying the number
of neighbors from 1 to 30, we found that 13 is the optimal number
of neighbors, and 7 is the optimal number of components (Table
3). We integrated optimized various parameters, such as Sentence
Transformer, Count Vectorizer, UMAP, Seed words, Tokenzier, GPT
4 Prompt 3 (Figure 6), Document Length, Embedding Model, and
Minimum Topic Size with GPT 4 with BERTopic. We also analyzed
each category of ACL 2023 papers to identify prominent limitations
within each category. These limitations are in Table 12.
6.2
Text summarization:
After applying topic modeling with BERTopic + LLM, BERTopic
generated Topic Sentences. We applied LLM as a text summarizer to
summarize each topic’s Topic Sentences concisely as we depict it as
a Topic Summary (see Table 11). We applied GPT 4, Claude 3.5 Son-
net, Llama 3, and GPT 3.5 to summarize each topic Topic Summary.
At first, we used ROUGE [31] score to measure the performance
of each LLM as a summarizer. We used Topic Sentences generated
by BERTopic from the dataset, containing texts of each topic. We
took these Topic Sentences as a reference text and considered the
summary from GPT 4, Claude 3.5 Sonnet, Llama 3, and GPT 3.5
as candidates. We check the ROUGE-1, ROUGE-2, and ROUGE-L
scores, which show the overlaps of unigrams, bigrams, and the
longest common subsequence between the candidate summary and
the reference text. BLEU measures the number of matching words
and phrases between LLM-generated text and reference text with
an overlap of different n-gram lengths.
3https://maartengr.github.io/BERTopic
In some cases, the GPT 4 and Claude 3.5 Sonnet summary rat-
ings are similar, providing detailed, cohesive, and fluent discussion.
However, GPT 4 maintains a high level of detail without sacrificing
technical depth. We found that the summary from GPT 3.5 achieves
the highest ROUGE-1 score, ROUGE-2, ROUGE-L score, and BLEU
score. So, a higher value means more overlapping words between
actual and LLM-generated limitations. A greater degree of overlap
means copying the word from the actual limitations as a summa-
rizer, which is not good. The problem with these metrics is that they
rely on exact matches between the LLM summary and reference
text. So, we applied another metric named BERTScore, which relies
on semantic similarity between generated and reference text tokens.
BERTScore has precision, recall, and F1 scores, where recall mea-
sures how much the content in the candidate sentence captures the
essence of the reference using cosine similarity. So, we considered
‘recall’ in BERTScore as we used Topic Sentences as a ‘reference
text,’ which consists of the actual limitations of each topic. Table 10
shows GPT 4 outperforms BERTScore (recall) compared to Claude
3.5 Sonnet, Llama 3, and GPT 3.5.
To improve the quality of summaries, we opted to use human-
generated summaries as ‘reference text’ or ground truth rather than
relying solely on text directly from the paper. To further enhance
this evaluation, we implemented an alternative method called LLM
judgment, where GPT-4 and Claude 3.5 Sonnet served as evaluators
[52]. First, we generated summaries using GPT-4, LLaMA 3, Claude
3.5 Sonnet, and GPT-3.5, and then asked GPT-4 to rate each sum-
mary on a scale from 1 to 5. The rating criteria included grammar,
readability, cohesiveness, understandability, likability, coherence,
relevance, fluency, and overall description quality (Table 9, 11). We
repeated this process using Claude 3.5 Sonnet as the evaluator, ask-
ing it to rate summaries from all the LLMs using the same metrics
(Table 6). From the set of 35 summaries, we randomly selected 15
and calculated the average scores from both GPT-4 and Claude 3.5
Sonnet. Table (11) provides a comparison of summaries generated
by various LLMs along with their average ratings. Overall, GPT-4,
as a summarizer, consistently received higher ratings than the other
LLMs, indicating its superior performance (Table 9).
Metrics
GPT 4
Llama
3
Claude 3.5
GPT
3.5
Grammatically
4.75
4.15
4.57
3.6
Readability
4.11
3.6
4
2.95
Cohesiveness
4.75
3.55
4.3
2.8
Understandability
4.11
3.65
4.05
2.8
Likability
4.22
3.4
4
2.85
Coherence
4.75
3.55
4.3
2.75
Relevance
4.81
3.95
4.55
3.15
Fluency
4.36
3.65
4.2
2.8
Description
Quality
4.8
3.55
4.45
2.7
Table 9: Performance of summarization in various LLM
judged by GPT 4 and Claude 3.5 Sonnet.
Fig 9 depicts that increasing the dataset size also increases the
silhouette score. Here, we started experimenting with one category
dataset, which contains ’long papers’, then we gradually added
other category datasets such as ‘short papers,’ ‘findings ACL papers,

## Page 10

JCDL ’24, December 16–20, 2024, Hong Kong, China
I.A Azher et al.
Model
ROUGE-
1
ROUGE-
2
ROUGE-
L
BLEU
BERTScore
GPT 4
34.13
9.34
16.95
5.18
83.61
Claude
3.5
Son-
net
36.18
10.5
15.06
4.55
83.31
Llama 3
45.34
16.96
16.38
3.86
82.47
GPT 3.5
62.26
28.98
25.74
6.42
82.46
Table 10: Performance of various LLM as a text summarizer.
Input is Topic Sentences from BERTopic.
‘industry track papers,’ and lastly, we included all 28 categories,
and we found silhouette score is increasing in GPT 3.5, GPT 4, and
Llama 2. A better silhouette score means the topic quality (cluster)
is good. With the comparison of four LLMs, GPT 3.5 achieves a
0.52 score, gradually increasing to 0.54 after adding each category
dataset. Llama 2 is slightly inconsistent, where its performance
drops at one point and increases later. The exception occurred
by Mistral because the token limit is 512 tokens, and our dataset
exceeds the limits. GPT 4, from 0.49 to 0.58, performs very well
and is stable compared to GPT 3.5, Llama 2, and Mistral, where
the performance increases after adding each dataset category. GPT
4 makes outstanding topics if we provide a sufficient number of
datasets.
Title: Challenges and limitations in Clinical Data
Usage and NLP Model Evaluation in Healthcare
Results
GPT 4 summary: In this text elucidates signifi-
cant constraints encountered in the use of clini-
cal data for NLP model evaluation, particularly in
healthcare settings. The study’s reliance on a sin-
gle clinical cohort limits its generalizability, raising
concerns about the representativeness of the data
due to possible biases in gender, age, race distribu-
tions. While promising for cancer immunotherapy
prognostic prediction, the study’s findings may not
necessarily apply to other clinical trials without
further validation...
Gramm:
5,
Read-
ability:
4, Cohe-
siveness:
5, Under-
stand-
ability: 4,
...
Table 11: Summary from GPT 4 and judge by GPT 4 and
Claude 3.5 Sonnet.
Limitation
Category
Enhancing medical summarization and
model reliability.
Medical NLP
Limitations and challenges in evaluating
conversations with LLMs.
NLP conv AI
Speech-to-text translation challenges.
IWSLT
Dialogue system development and
evaluation.
Finding ACL
Table 12: Limitation in some categories of ACL 2023 papers.
7
Conclusion
In this paper, LimTopic used BERTopic and GPT 4 for topic mod-
eling to analyze sections with limitations from scientific articles,
creating titles and topics with Topic Sentences. Later, we applied
text summarization to each topic’s Topic Sentences to generate a
concise Topic summary for each topic. We tried three approaches
(Figure 4); firstly, we used our dataset and applied the LLM prompt
to generate titles and Topic Summarys. Secondly, we applied LLM
fine-tuning to create titles and Topic Summarys; we tried to prompt
in BERTopic + LLM to generate Topic Summary. Here, BERTopic +
GPT 4 generates a perfect title, and all the above methods generate
concise and generic Topic Summaries. We applied text summariza-
tion of each topic’s Topic Sentences to create a Topic summary.
Here, BERTopic created Topic Sentences that consist of various sen-
tences pertinent to each topic from all over the dataset. So we took
the Topic Sentences, applied various LLM for summarization tasks,
and created a better Topic summary for each topic. We also mea-
sured the performance of each summary from LLM using Chatgpt
4 and Claude 3.5 Sonnet. Our approach not only depicts the limita-
tions but also suggests a structure to address the current limitations.
It promotes a thorough and critical approach to future research
and a nuanced interpretation of existing works. Furthermore, be-
yond LLMs’ typical language processing ability, we evaluate several
LLMs to do complex analytical tasks such as topic modeling.
Limitations and Future Work
In this work, we focused only on LLM-based topic modeling to
generate topics and used a text summarization approach with LLMs
to facilitate understanding of each topic’s details. Due to API costs,
large-scale analysis with GPT could have been more feasible. Ad-
ditionally, GPU limitations restricted experimentation to Llama
7b and Llama 13b models. Moreover, our analysis was limited to
the ACL 2023 dataset, which might affect the generalizability of
findings and some potential biases, such as ACL 2023 papers re-
flecting the current methodologies and trends (e.g., LLMs), which
overrepresents cutting-edge research that might not be relevant to
earlier research. This dataset also focuses on particular areas that
researchers are interested in but might not represent the overall
scenario. Our model shows a methodological bias toward promi-
nent topics and titles, which leads to the underrepresentation of
alternative methodologies. We rely on the LLMs to generate topic
modeling and text summarization, which might create bias from
the dataset on which LLMs are trained. Also, the GPT model trained
on a specific date and didn’t include information after their last
training data update. LLM might have certain biases, such as lan-
guage bias and demographic bias. Future work will also incorporate
Retrieval Augmented Generation (RAG) with LLM, fine-tuning with
Llama 3, ensuring different viewpoints, with more diverse dataset,
and utilizing an iterative approach with a human feedback loop to
alleviate these problems. We will extend to diverse datasets from
various venues over a broader timeframe with different LLM fine-
tuning approaches. We will take the human-generated summary as
a ground truth to evaluate text summarization. We will extend our
work using qualitative analysis for the performance of LLMs for
text summarization.
References
[1] Herman Aguinis, Ravi S Ramani, and Nawaf Alabduljader. 2018. What you see is
what you get? Enhancing methodological transparency in management research.
Academy of Management Annals 12, 1 (2018), 83–110.
[2] Daniel M Altmann, Daniel C Douek, and Rosemary J Boyton. 2020. What policy
makers need to know about COVID-19 protective immunity. The Lancet 395,
10236 (2020), 1527–1529.

## Page 11

LimTopic: LLM-based Topic Modeling and Text Summarization for Analyzing Scientific Articles limitations
JCDL ’24, December 16–20, 2024, Hong Kong, China
[3] Ibrahim Al Azhar, Sohel Ahmed, Md. Saiful Islam, and Aisha Khatun. 2021.
Identifying Author in Bengali Literature by Bi-LSTM with Attention Mechanism.
In 2021 24th International Conference on Computer and Information Technology
(ICCIT). 1–6. https://doi.org/10.1109/ICCIT54785.2021.9689840
[4] Ibrahim Al Azher. 2024. Generating Suggestive Limitations from Research Articles
Using LLM and Graph-Based Approach. 2024 ACM/IEE Joint Conference on Digital
Libraries (2024).
[5] Ibrahim Al Azher and Hamed Alhoori. 2024. Mitigating Visual Limitations of
Research Papers. IEEE International Conference on Big Data (2024).
[6] Ibrahim Al Azher, Miftahul Jannat Mokarram, Hamed Alhoori, and Tamzid Azad.
2024. FutureGen: LLM-RAG Approach to Generate the Future Work of Scientific
Article. (2024).
[7] Debojyoti Biswas and Jelena Tešić. 2024. Domain adaptation with contrastive
learning for object detection in satellite imagery. IEEE Transactions on Geoscience
and Remote Sensing (2024).
[8] Andrew Booth, Martyn-St James, Mark Clowes, Anthea Sutton, et al. 2021. Sys-
tematic approaches to a successful literature review. SAGE Publications Ltd
(2021).
[9] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan,
Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda
Askell, et al. 2020. Language models are few-shot learners. Advances in neural
information processing systems 33 (2020), 1877–1901.
[10] Yapei Chang, Kyle Lo, Tanya Goyal, and Mohit Iyyer. 2023. BooookScore: A
systematic exploration of book-length summarization in the era of LLMs. arXiv
preprint arXiv:2310.00785 (2023).
[11] Carrie Conaway, Venessa Keesler, and Nathaniel Schwartz. 2015. What research
do state education agencies really need? The promise and limitations of state
longitudinal data systems. Educational Evaluation and Policy Analysis 37, 1_suppl
(2015), 16S–28S.
[12] Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, and Luke Zettlemoyer. 2024.
Qlora: Efficient finetuning of quantized llms. Advances in Neural Information
Processing Systems 36 (2024).
[13] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2018. Bert:
Pre-training of deep bidirectional transformers for language understanding. arXiv
preprint arXiv:1810.04805 (2018).
[14] Abdur Rahman Bin Md Faizullah, Ashok Urlana, and Rahul Mishra. 2024. LimGen:
Probing the LLMs for Generating Suggestive Limitations of Research Papers.
arXiv preprint arXiv:2403.15529 (2024).
[15] Cole Freeman, Hamed Alhoori, and Murtuza Shahzad. 2020. Measuring the
diversity of Facebook reactions to research. Proceedings of the ACM on Human-
Computer Interaction 4, GROUP (2020), 1–17.
[16] Gene V Glass. 1976. Primary, secondary, and meta-analysis of research. Educa-
tional researcher 5, 10 (1976), 3–8.
[17] Maarten Grootendorst. 2022. BERTopic: Neural topic modeling with a class-based
TF-IDF procedure. arXiv preprint arXiv:2203.05794 (2022).
[18] Yash Gupta, Pawan Sasanka Ammanamanchi, Shikha Bordia, Arjun Manoha-
ran, Deepak Mittal, Ramakanth Pasunuru, Manish Shrivastava, Maneesh Singh,
Mohit Bansal, and Preethi Jyothi. 2021. The Effect of Pretraining on Extractive
Summarization for Scientific Documents. In Proceedings of the Second Workshop
on Scholarly Document Processing, Iz Beltagy, Arman Cohan, Guy Feigenblat,
Dayne Freitag, Tirthankar Ghosal, Keith Hall, Drahomira Herrmannova, Petr
Knoth, Kyle Lo, Philipp Mayr, Robert M. Patton, Michal Shmueli-Scheuer, Anita
de Waard, Kuansan Wang, and Lucy Lu Wang (Eds.). Association for Computa-
tional Linguistics, Online, 73–82. https://doi.org/10.18653/v1/2021.sdp-1.9
[19] Benjamin Haibe-Kains, George Alexandru Adam, Ahmed Hosny, Farnoosh Kho-
dakarami, Massive Analysis Quality Control (MAQC) Society Board of Direc-
tors Shraddha Thakkar 35 Kusko Rebecca 36 Sansone Susanna-Assunta 37 Tong
Weida 35 Wolfinger Russ D. 38 Mason Christopher E. 39 Jones Wendell 40 Dopazo
Joaquin 41 Furlanello Cesare 42, Levi Waldron, Bo Wang, Chris McIntosh, Anna
Goldenberg, Anshul Kundaje, et al. 2020. Transparency and reproducibility in
artificial intelligence. Nature 586, 7829 (2020), E14–E16.
[20] Noriko Hara, Paul Solomon, Seung-Lye Kim, and Diane H Sonnenwald. 2003. An
emerging view of scientific collaboration: Scientists’ perspectives on collabora-
tion and factors that impact collaboration. Journal of the American Society for
Information science and Technology 54, 10 (2003), 952–965.
[21] Monique Hennink and Rob Stephenson. 2005. Using research to inform health
policy: barriers and strategies in developing countries. Journal of health commu-
nication 10, 2 (2005), 163–180.
[22] Hospice Houngbo and Robert E Mercer. 2012. Method mention extraction from
scientific research papers. In Proceedings of COLING 2012. 1211–1222.
[23] Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean
Wang, Lu Wang, and Weizhu Chen. 2021. Lora: Low-rank adaptation of large
language models. arXiv preprint arXiv:2106.09685 (2021).
[24] Adnan A Hyder, Adrijana Corluka, Peter J Winch, Azza El-Shinnawy, Harith
Ghassany, Hossein Malekafzali, Meng-Kin Lim, Joseph Mfutso-Bengo, Elsa Se-
gura, and Abdul Ghaffar. 2011. National policy-makers speak out: are researchers
giving them what they need? Health policy and planning 26, 1 (2011), 73–82.
[25] John PA Ioannidis. 2005. Why most published research findings are false. PLoS
medicine 2, 8 (2005), e124.
[26] Roope Kajoluoto. 2024. Internet-scale Topic Modeling using Large Language
Models. (2024).
[27] Ken Kato, Annabelle Purnomo, Christopher Cochrane, and Raeid Saqur. 2024. L
(u) PIN: LLM-based Political Ideology Nowcasting. arXiv preprint arXiv:2405.07320
(2024).
[28] Madian Khabsa, Pucktada Treeratpituk, and C Lee Giles. 2012. Ackseer: a reposi-
tory and search engine for automatically extracted acknowledgments from digital
libraries. In Proceedings of the 12th ACM/IEEE-CS joint conference on Digital Li-
braries. 185–194.
[29] Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke
Iwasawa. 2022. Large language models are zero-shot reasoners. Advances in
neural information processing systems 35 (2022), 22199–22213.
[30] Boshko Koloski, Nada Lavrač, Bojan Cestnik, Senja Pollak, Blaž Škrlj, and Andrej
Kastrin. 2024. AHAM: Adapt, Help, Ask, Model Harvesting LLMs for Literature
Mining. In International Symposium on Intelligent Data Analysis. Springer, 254–
265.
[31] Chin-Yew Lin. 2004. Rouge: A package for automatic evaluation of summaries.
In Text summarization branches out. 74–81.
[32] Meng Ling and Jian Chen. 2020. DeepPaperComposer: A Simple Solution for
Training Data Preparation for Parsing Research Papers. In Proceedings of the
First Workshop on Scholarly Document Processing, Muthu Kumar Chandrasekaran,
Anita de Waard, Guy Feigenblat, Dayne Freitag, Tirthankar Ghosal, Eduard
Hovy, Petr Knoth, David Konopnicki, Philipp Mayr, Robert M. Patton, and Michal
Shmueli-Scheuer (Eds.). Association for Computational Linguistics, Online, 91–96.
[33] Leland McInnes, John Healy, Steve Astels, et al. 2017. hdbscan: Hierarchical
density based clustering. J. Open Source Softw. 2, 11 (2017), 205.
[34] Leland McInnes, John Healy, and James Melville. 2018. Umap: Uniform man-
ifold approximation and projection for dimension reduction. arXiv preprint
arXiv:1802.03426 (2018).
[35] David Nicholas, Anthony Watkinson, Eti Herman, Carol Tenopir, Rachel Volen-
tine, Suzie Allard, and Kenneth Levine. 2015. Do younger researchers assess
trustworthiness differently when deciding what to read and cite and where to
publish? International Journal of Knowledge Content Development & Technology
5, 2 (2015), 45–63.
[36] Allard Oelen, Mohamad Yaser Jaradeh, Markus Stocker, and Sören Auer. 2020.
Generate FAIR literature surveys with scholarly knowledge graphs. In Proceedings
of the ACM/IEEE Joint Conference on Digital Libraries in 2020. 97–106.
[37] Kathryn Oliver, Theo Lorenc, Jane Tinkler, and Chris Bonell. 2019. Understanding
the unintended consequences of public health policies: the views of policymakers
and evaluators. BMC public health 19 (2019), 1–9.
[38] Justin C Ortagus, Robert Kelchen, Kelly Rosinger, and Nicholas Voorhees. 2020.
Performance-based funding in American higher education: A systematic synthe-
sis of the intended and unintended consequences. Educational Evaluation and
Policy Analysis 42, 4 (2020), 520–550.
[39] Laurence J O’Toole. 1986. Policy recommendations for multi-actor implementa-
tion: An assessment of the field. Journal of public policy 6, 2 (1986), 181–210.
[40] Krutarth Patel and Cornelia Caragea. 2021. Exploiting position and contextual
word embeddings for keyphrase extraction from scientific papers. In Proceedings
of the 16th Conference of the European Chapter of the Association for Computational
Linguistics: Main Volume. 1585–1591.
[41] Roger A Pielke Jr. 2007. The honest broker: making sense of science in policy and
politics. Cambridge University Press.
[42] Xiao Pu, Mingqi Gao, and Xiaojun Wan. 2023. Summarization is (almost) dead.
arXiv preprint arXiv:2309.09558 (2023).
[43] Yangqiu Song, Shimei Pan, Shixia Liu, Michelle X Zhou, and Weihong Qian. 2009.
Topic and keyword re-ranking for LDA-based topic modeling. In Proceedings of
the 18th ACM conference on Information and knowledge management. 1757–1760.
[44] Mike Thelwall, Subreena Simrick, Ian Viney, and Peter Van den Besselaar. 2023.
What is research funding, how does it influence research, and how is it recorded?
Key dimensions of variation. Scientometrics 128, 11 (2023), 6085–6106.
[45] Daniel Varab and Yumo Xu. 2023. Abstractive Summarizers are Excellent Extrac-
tive Summarizers. In Proceedings of the 61st Annual Meeting of the Association for
Computational Linguistics (Volume 2: Short Papers). 330–339.
[46] Han Wang, Nirmalendu Prakash, Nguyen Khoi Hoang, Ming Shan Hee, Usman
Naseem, and Roy Ka-Wei Lee. 2023. Prompting Large Language Models for Topic
Modeling. In 2023 IEEE International Conference on Big Data (BigData). 1236–1241.
[47] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang,
Aakanksha Chowdhery, and Denny Zhou. 2022. Self-consistency improves chain
of thought reasoning in language models. arXiv preprint arXiv:2203.11171 (2022).
[48] Kyle Williams, Jian Wu, Sagnik Ray Choudhury, Madian Khabsa, and C Lee Giles.
2014. Scholarly big data information extraction and integration in the citeseer
𝜒digital library. In 2014 IEEE 30th international conference on data engineering
workshops. IEEE, 68–73.

## Page 12

JCDL ’24, December 16–20, 2024, Hong Kong, China
I.A Azher et al.
[49] Jian Wu, Jason Killian, Huaiyu Yang, Kyle Williams, Sagnik Ray Choudhury,
Suppawong Tuarob, Cornelia Caragea, and C Lee Giles. 2015. Pdfmef: A multi-
entity knowledge extraction framework for scholarly documents and semantic
search. In Proceedings of the 8th International Conference on Knowledge Capture.
1–8.
[50] Benjamin Yu. 2022. Evaluating Pre-Trained Language Models on Multi-Document
Summarization for Literature Reviews. In Proceedings of the Third Workshop on
Scholarly Document Processing, Arman Cohan, Guy Feigenblat, Dayne Freitag,
Tirthankar Ghosal, Drahomira Herrmannova, Petr Knoth, Kyle Lo, Philipp Mayr,
Michal Shmueli-Scheuer, Anita de Waard, and Lucy Lu Wang (Eds.). Association
for Computational Linguistics, Gyeongju, Republic of Korea, 188–192. https:
//aclanthology.org/2022.sdp-1.22
[51] Chin-Hsien Yu, Xiuqin Wu, Dayong Zhang, Shi Chen, and Jinsong Zhao. 2021.
Demand for green finance: Resolving financing constraints on green innovation
in China. Energy policy 153 (2021), 112255.
[52] Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu,
Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, et al. 2024. Judging
llm-as-a-judge with mt-bench and chatbot arena. Advances in Neural Information
Processing Systems 36 (2024).
