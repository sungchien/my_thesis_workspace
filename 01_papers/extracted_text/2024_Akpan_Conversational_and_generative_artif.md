## Page 1

Intl. Trans. in Op. Res. 32 (2025) 1251–1281
DOI: 10.1111/itor.13522
INTERNATIONAL
TRANSACTIONS
IN OPERATIONAL
RESEARCH
Conversational and generative artiﬁcial intelligence and
human–chatbot interaction in education and research
Ikpe Justice Akpana,∗
, Yawo M. Kobarab
, Josiah Owolabic
,
Asuama A. Akpand and Onyebuchi Felix Oﬀodilea
aDepartment of Information Systems and Business Analytics, Kent State University, Kent, Ohio, USA
bOdette School of Business, University of Windsor, Windsor, Ontario, Canada
cFaculty of Education, National Open University of Nigeria, Abuja, Nigeria
dResearch and Development, Ibom International Center for Research and Scholarship, Windsor, Ontario, Canada
E-mail: iakpan@kent.edu [I. Akpan]; yawo.kobara@uwindsor.ca [Kobara]; joowolabi@noun.edu.ng [Owolabi];
ibomicrsca@gmail.com [A. Akpan]
Received 29 March 2024; received in revised form 8 June 2024; accepted 17 July 2024
Abstract
Artiﬁcial intelligence (AI) as a disruptive technology is not new. However, its recent evolution, engineered
by technological transformation, big data analytics, and quantum computing, produces conversational and
generative AI (CGAI/GenAI) and human-like chatbots that disrupt conventional operations and methods
in diﬀerent ﬁelds. This study investigates the scientiﬁc landscape of CGAI and human–chatbot interac-
tion/collaboration and evaluates use cases, beneﬁts, challenges, and policy implications for multidisciplinary
education and allied industry operations. The publications trend showed that just 4% (n = 75) occurred
during 2006–2018, while 2019–2023 experienced astronomical growth (n = 1763 or 96%). The prominent use
cases of CGAI (e.g., ChatGPT) for teaching, learning, and research activities occurred in computer science
(multidisciplinary and AI; 32%), medical/healthcare (17%), engineering (7%), and business ﬁelds (6%).
The intellectual structure shows strong collaboration among eminent multidisciplinary sources in business,
information systems, and other areas. The thematic structure highlights prominent CGAI use cases, includ-
ing improved user experience in human–computer interaction, computer programs/code generation, and
systems creation. Widespread CGAI usefulness for teachers, researchers, and learners includes syllabi/course
content generation, testing aids, and academic writing. The concerns about abuse and misuse (plagiarism,
academic integrity, privacy violations) and issues about misinformation, danger of self-diagnoses, and patient
privacy in medical/healthcare applications are prominent. Formulating strategies and policies to address
potential CGAI challenges in teaching/learning and practice are priorities. Developing discipline-based
automatic detection of GenAI contents to check abuse is proposed. In operational/operations research areas,
proper CGAI/GenAI integration with modeling and decision support systems requires further studies.
Keywords: generative artiﬁcial intelligence; quantum computing; disruptive technology; conversational chatbot; Chat-
GPT; human–robot interaction; big data analytics; technological transformation
∗Corresponding author.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
This is an open access article under the terms of the Creative Commons Attribution-NonCommercial-NoDerivs License, which
permits use and distribution in any medium, provided the original work is properly cited, the use is non-commercial and no
modiﬁcations or adaptations are made.

## Page 2

1252
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1. Introduction
Artiﬁcial intelligence (AI) as disruptive technology is not new. However, what started in the
mid-1900s through the early pioneers like Alan Turing (Breuel, 1990; Delipetrev et al., 2020)
has evolved signiﬁcantly over the years. The recent advances, engineered by technological trans-
formation and statistical and quantum computing through conversational and generative AI
(CGAI/GenAI) and human-like chatbots, such as the chat generative pre-trained transformer
(ChatGPT), tend to disrupt the conventional approach in operations activities in diverse ﬁelds,
including teaching, learning, and research (Heng et al., 2023; Li et al., 2023). Zhu et al. (2023)
analyze the enormous computational advances and information theory that contribute to today’s
progress in AI development as a problem-solving tool and its application in education, business,
and social lives through chatbots creation. Operational/operations research (OR) and decision
sciences ﬁelds also have a long history of AI application to enhance informed decision-making
(Pomerol, 1997; Al-Surmi et al., 2022). The pervasiveness of digital solutions and the advent of the
Fourth and Fifth Industrial Revolutions brought integrated technologies, including the Internet
of Things, virtual reality, and human–robot collaboration (Wan et al., 2017; Sheth et al., 2019;
Wienrich and Latoschik, 2021; Akpan and Oﬀodile, 2024). This advancement in AI and natural
language processing (NLP) has enabled the development of AI agents, such as ChatGPT, which
signiﬁcantly enhances chatbot–human interaction capability, generating content across various
domains, such as text, images, and enabling social actions (Heng et al., 2023).
Chatbots are computer programs that use AI models designed with the capability to generate
diﬀerent activities, including conversation with human users when prompted. These CGAI models
are based on a larger framework, including machine learning and NLP (Kusal et al., 2022). NLP
models can recognize speech, understand languages, and generate language and speech using com-
puting algorithms. The algorithms enable systems to learn from data and improve performance
over time as more data becomes available without being explicitly reprogrammed (Kang et al.,
2020). This study explores the scientiﬁc literature landscape on conversational chatbots, generative
AI (GAI), and chatbot–human interaction in education and research: a multidisciplinary perspec-
tive and challenges of CGAI in higher education using science mapping approach. Speciﬁcally, the
study seeks to address the following ﬁve research objectives:
i. Evaluate the scientiﬁc literature publications (SLP) trend on CGAI application in educational
services operations, including teaching and learning, and research/creative activities (ﬁrst re-
search objective [RO1]).
ii. Analyze the thematic structure of CGAI to highlight the use cases, beneﬁts, and challenges and
robot–human interaction in education and research (second research objective [RO2]).
iii. Determine the intellectual structure of research on CGAI in education (third research objective
[RO3]).
iv. Formulate policy recommendations about the future of CGAI in education (RO4).
The rest of the paper is organized as follows: Section 2 presents the theoretical framework; Sec-
tion 3 discusses the materials and method, including the science mapping analysis framework, data
collection processes and procedures, and analysis techniques. Section 4 presents and analyzes the
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 3

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1253
results. The ﬁnal part, Section 5, discusses the research outcomes and presents policy recommen-
dations and suggests areas for future research.
2. Theoretical background: conversational chatbots and generative AI models
AI model development, which started with the works of early pioneers like Alan Turing between
1950 and 1980, centered on rule-based and expert systems (Belgum et al., 1988; Breuel, 1990;
Copeland and Proudfoot, 2000; Delipetrev et al., 2020). Those AI systems relied on predeﬁned
rules and knowledge bases to make decisions. In the 1980s, the ﬁrst ideas on connectionism
emphasized using neural networks to model cognitive processes (Bozinovski, 2020). In the 2000s,
interest in generative models grew, which saw the use of probabilistic models, including hidden
Markov models and latent Dirichlet allocation models to generate data (Zeng and Zhang, 2007).
The concept of generative models expanded beyond traditional statistical methods, paving the way
for more sophisticated approaches as occurred over the years. Currently, variational autoencoders
(VAEs) and generative adversarial networks (GANs) proposed by Goodfellow et al. (2014) and
Goodfellow et al. (2020) emerged as groundbreaking generative models focused on probabilis-
tic generative modeling and revolutionized the ﬁeld, introducing generative models that create
high-quality and realistic data such as images. Vaswani et al. (2017) proposed transformer archi-
tectures that profoundly impact NLP and generative tasks. According to Kalyan et al. (2021), the
generative pre-trained transformer (GPT) models and bidirectional encoder representations from
transformers models possess exceptional capabilities in language understanding and generation.
Recent trends focus on training models on enormous datasets and ﬁne-tuning them for speciﬁc
purposes like ChatGPT. This technique has produced cutting-edge solutions in several generating
tasks. However, the growing capabilities of generative models present ethical challenges, such as
biases, abuse, and the responsible deployment of AI-generated material (Chimbga, 2023).
CGAI models are designed to create new data instances resembling the training datasets, such
as the GANs, the VAEs, and transformer-based language models like GPT (Goodfellow et al.,
2020; Harshvardhan et al., 2020; Liu et al., 2021). A transformer architecture is an instance of
neural network architecture designed to capture dependencies and relationships in sequential data
eﬃciently (Le et al., 2021; Chitty-Venkata, 2022). It plays a vital role in the success of generative
models, especially in NLP applications. Most generative models are built using an adversarial
training technique (Han et al., 2019; Lewis et al., 2020). In this case, two neural networks (one
a generator and the other a discriminator) compete to enhance the quality of the created data.
Several sequences of models are built to provide a conversational environment. Natural language
understanding enables such a system to interpret user input and derive meaning from it (Meera
et al., 2022). These models can perform sentiment analysis, entity extraction, and intent identi-
ﬁcation. The conversational process guarantees coherent and contextually relevant interactions
throughout the conversation by regulating the ﬂow of the discussion, upholding context, and
choosing acceptable responses (Meera et al., 2022).
Generative and conversational AI development involves drawing on various foundational
theories from various ﬁelds, such as leveraging probability and statistical principles to model and
generate new data points that resemble the training dataset (Kersting et al., 2011). Dialog sys-
tems and human–computer interaction (HCI) principles guide the design and implementation of
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 4

1254
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 1
Literature survey and data collection process: Search and retrieval, ﬁltering, screening, and selection criteria of scientiﬁc
literature on generative artiﬁcial intelligence (AI) in education
Activities/focus
Criteria
Data source(s)
Web of Science (WoS) Bibliographic Database
((“chatbot” OR “chatgpt”) AND (“educat*” OR “teach*” OR “research” OR
“e-learn*”)) AND PUBYEAR = ALL YEARS, which produced articles from
2006. The search generated 2143 published documents. 30 November 2023
Documents ﬁltering, screening, and selection
Filtering
Removed 221 Documents [2143 −221 = 1922]; editorial material (126); letter (84);
meeting abstract (3); news item (3); correction (2); data paper (2); book review (1)
Screening
1922 −non-English (34) = 1888
Final documents selection
1888 −50 = 1838 publications that address chatbots and ChatGPT in higher
education between 2006 and 2023. Documents retrieved in text formats (.txt
and .csv ﬁles) for analysis
conversational AI systems to ensure eﬀective and user-friendly interactions. Theoretical frame-
works and progress from speech processing contribute to developing conversational AI systems
that can understand and generate spoken language. Similarly, the GANs are based on game theory,
where a ‘generator’ or a ‘discriminator’ engages in a dynamic competitive interplay process to
improve the generator’s ability to produce realistic data (Zhang et al., 2023). The understanding
and application of these foundational theories build the essential robust and eﬀective theoretical
foundation and frameworks needed to push the boundaries of what AI can achieve in generating
content and engaging in meaningful conversations.
Recent advances like ChatGPT are based on transformer architecture and represent a leap in
generative and conversational AI (Ahmed et al., 2023). Pre-trained on vast amounts of Internet text,
ChatGPT demonstrates the power of large-scale pre-training for generating contextually relevant
and coherent responses (Ray, 2023).
3. Materials and method
3.1. Data collection
The data in this study were obtained by surveying the Web of Science (WoS), a leading biblio-
graphic database that indexes high-quality sources and scientiﬁc literature in many disciplines. As
established in previous studies, WoS indexes top-quality sources and publications (Jacso, 2005).
The WoS platform oﬀers users the opportunity to query the research citation database using sets
of keywords built as “query string” or search criteria (Donthu et al., 2021; Akpan et al., 2023).
The search keywords focused on the use of GAI, Open AI (chatbots and ChatGPT), and human–
chatbots interaction in higher education. The rationale for choosing WoS is to ensure the quality
of the publications from where we extract the metadata for analysis.
The data collection occurred on 30 November 2023. The query returned 1922 publications, which
were reduced to 1838 after ﬁltering and ﬁnal screening based on the criteria listed in Table 1. The
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 5

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1255
WoS platform oﬀers the option to obtain the data in diﬀerent formats including comma-separated
values (.csv), text (.txt) and other ﬁle formats. This study extracted complete records from 1838 well-
screened published records as metadata in the text (.txt) format, which were exported onto EXCEL
for cleaning and screening. In the screening and selection process, all non-peer-reviewed documents
such as meeting abstracts, notes, letters, and editorials were removed. Irrelevant records that did not
address the subject of interest in AI application in higher education and research were discarded.
Table 1 presents the search terms and the query strings for data collection and the screening and
selection processes and procedures (Donthu et al. 2021)
3.2. Science mapping and analytics
Science mapping employs computational and analytical methods to evaluate research ﬁelds,
scientists, sources and thematic structure of publications, and visualization. It involves statistical
analyses of publications to track and evaluate trends and performances and map the relationships
among the published documents and their contents (Donthu et al., 2021; Van Leeuwen, 2004).
The technique also employs network analysis and visualization as part of the science mapping
analysis to enrich the output and results presentation (Cobo et al., 2011; Yu et al., 2017; Akpan
and Akpan, 2021). The performance measures include publication trends, citation impacts, and
collaboration index, while co-citation analysis and co-occurrence of keywords analysis identify the
research streams and themes (Donthu et al., 2021). These quantitative and descriptive bibliometric
techniques help to analyze literature’s conceptual, intellectual, and social structures (Van Leeuwen,
2004; Cobo et al., 2011; Kobara and Akpan, 2023). The quantitative or evaluative methods of sci-
entiﬁc productions help uncover the research trends, themes’ dynamics, performance, and citation
impact analyses.
3.3. Science mapping software
Recent advances in big data analytics and the availability of software solutions to analyze biblio-
graphic data enhance bibliometric analysis greatly (Cobo et al. 2011; Kobara and Akpan, 2023).
This study utilizes two bibliographic software packages: an R-based Bibliometrix (Aria and Cuccu-
rullo, 2017) and VOSviewer (Van Eck and Waltman, 2010). The Bibliometrix package is embedded
in the R-Studio environment (Aria and Cuccurullo, 2017). The VOSviewer appears relatively eas-
ier to produce bibliometric network analysis and visualization capabilities (Van Eck and Waltman,
2010). Further, the two bibliometric evaluation applications can handle “big data” and produce
quantitative results, network analysis, and visualization (Wang et al., 2020; Akpan and Oﬀodile,
2024).
4. Results and analysis
4.1. Sample description and results summary
The metadata analyzed in this study came from 1838 samples (N = 1838). As explained in the
previous section, the samples were documents published in 1025 sources and addressed topics on
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 6

1256
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 2
Summary of metadata from publications on chatbots and ChatGPT in higher education
Description
Results
Description
Results
Years of publications
2006–2023
Journal articles (1424); book chapters
(3); proceedings (411)
Sources
1025
Other documents info:
Documents information:
Document average age (years)*
1.19
Total publications
654
Annual publications growth rate %
8.01
Authors and collaboration:
Average citations per document
7.51
Authors
6799
Total references
59,440
Authors of single-authored document
167
Documents contents:
Single-authored documents
173
Keywords plus
1560
Co-authors per document
4.31
Author’s keywords
4659
International co-authorships percentage
26.17
conversational chatbots and CGAI applications for teaching, learning, and research. The data were
extracted in text format and exported onto the R-based Bibliometrix and VOSviewer software for
analysis and visualization. The results obtained helped address the research objectives explained in
Section 1. Table 2 presents the results summary.
4.2. Trends analyses
4.2.1. Trend analysis of annual SLP
The results of the publication trends and citation impact on conversational chatbots and GAI (e.g.,
OpenAI/ChatGPT) application in education and research help to address the RO1 as listed in
Section 1. Fig. 1 shows the annual SLP productivity trends and the earned citations covering the
period (2006–2023).
The 1838 documents consisted of 1424 (77.5%) journal articles, 411 (22.3%) conference proceed-
ings, with a negligible number (three or 0.2%) as book chapters. The annual SLP growth rate for the
during the period was 8.01% (Table 2) and a yearly average of 102. The highest number of publica-
tions in a single year (981 or 53.3%) occurred in 2023. The results further showed that just 4% (n =
75) of the SLP occurred during 2006–2018, while the past ﬁve years (2019–2023) popularly known
for increased digital transformation, Fourth Industrial Revolution, and human–robot interaction
and collaboration witnessed an exponential growth (n = 1763 or 96%). Also, the last ﬁve years
constitute the trending period of CGAI such as ChatGPT generally and increased use in education
and research activities.
4.2.2. Multidisciplinary perspective of CGAI in education and research
The literature highlights the multidisciplinary application of CGAI (chatbots/ChatGPT) im-
pacts and challenges in education and research. This Section examines diﬀerent ﬁelds or
disciplines that use CGAI the most for teaching, learning, and research. We adopt the WoS
subject/research categories, identifying over 50 multidisciplinary areas (Leydesdorﬀet al., 2013;
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 7

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1257
Fig. 1. Annual scientiﬁc literature publications (SLP) and citation impact trends on generative artiﬁcial intelligence (AI)
and open AI (chatbots and ChatGPT) in higher education (2006–2023).
Fig. 2. Multidisciplinary ﬁelds and application domains of chatbot/ChatGPT. OR, operational/operations research.
Martín-Martín et al., 2018; Akpan and Akpan, 2021). However, we merged the closely related
ﬁelds in this study and reduced the classiﬁcation to 21 diﬀerent areas. For example, we combined
some computer science areas (software, hardware, systems, and methods) to areas to form one
classiﬁcation. The results identify the subject areas and application domains addressing CGAI in
education (Fig. 2).
The most popular academic disciplines and research ﬁelds adopting ChatGPT and other
CGAI for teaching, learning, and research include “computer science multidisciplinary” (26%),
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 8

1258
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Fig. 3. Usage frequency of scientiﬁc literature on generative AI (chatbot and ChatGPT) in education in the last six
months (U1) and from 2015 to 2023 (U2) based on WoS bibliographic data.
“education and educational research” (12%), and “medical research” (9%). Others are “healthcare”
(8%) and “engineering multidisciplinary” (7%), while “business and economics” and “computer
science artiﬁcial intelligence” both make up 6%. About six academic disciplines recorded minimal
CGAI use, including “environmental studies,” “mathematics and operations research,” and “arts
and sports,” among others (Fig. 2). The listed ﬁeld with minimal application contributed just 1%
of the SLP. .
4.2.3. Analysis of SLP usage
The frequent usage of CGAI (chatbot and ChatGPT) in education publications indicates an active
research genre in the past six months (June to November 2023) or 180 days (U1) and the past
nine years, 2015–2023 (U2). The results show that the published documents in the past nine years
have been accessed 46,088 and 80,185 for U1 and U2, respectively. However, the results do not
show the purpose of use, although the potential users can include educators, students, researchers,
industry practitioners, and others.
The current year (2023) that records the most publications (over 53%) also witnessed the most
SLP usage (U1 = 37,182 times; U2 = 46,641 times, respectively) as shown in Fig. 3. The trend
analysis for U1 and U2 also shws a consistent increase in SLP use across all years, with recent
publications used more often, meaning that recently published articles received higher usage counts
than the older ones. For example, the 981 articles published in 2023 have been used 37,182 times
in the last six months and 46,641 times during the year (2023), from 4759 and 12,905 SLP usage
in 2022, representing an increase of over 681% (U1) and 261% (U2), respectively. Furthermore, the
usage trends for U1 and U2 mirror the increase in the literature publications in recent years (2015
to 2023), indicating an active research discipline. Both U1 and U2 followed a similar upward trend
(Fig. 3). However, the 2023 usage trends show a more steep upward slope.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 9

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1259
4.3. Thematic structure, use cases, beneﬁts, and limitations of CGAI in education and research
4.3.1. Mapping the scientiﬁc landscape of CGAI application
A science mapping of the scientiﬁc literature landscape on CGAI application in educational ser-
vices operations and research, including teaching, learning, and creative activities reveals the the-
matic structure, use cases, and SWOT (strengths, weaknesses, opportunities, and threats) analysis
of human-chatbot interaction (Farrokhnia et al., 2023). The results also highlight the beneﬁts and
challenges, which help to address the RO2.
The text analytics using the R-Bibliometrix identiﬁes 4661 unstemmed author keywords with a
total word frequency (f) of 10,057 (the number of times each keyword re-occurs in the dataset). The
sample is stratiﬁed into two categories to enhance an exhaustive analysis as follows:
• Prominent themes, deﬁned by prominent keywords with frequency (f) of 10 or more, (f ≥10).
• Emerging themes, having low frequent keywords of less than 10, (f < 10).
4.3.2. Prominent research themes
The eminent research themes on CGAI are determined by the frequency of occurrences of the
terms during the period covered in this study. We deﬁne the terms with 10 or more frequencies
(f ≥10) as prominent. The results using the Bibliometrix application in the R-studio environment
show 70 unique but unstemmed keywords (as a pointer to the research themes in this study) with
a total frequency of 3564, constituting 34.4% of the total. After keyword stemming, the theme
frequency, however, reduced to 22. Word stemming combines terms with the same meaning even
though spelled diﬀerently (e.g., “AI,” “artiﬁcial intelligence,” “artiﬁcial intelligence-AI”). The
concepts of word stemming as a text analytics method are available elsewhere (Xu and Croft, 1998;
Bullinaria and Levy, 2012; Akpan et al., 2023). The text analytic software application considers
terms with diﬀerent spellings as unique despite being similar in meaning. Figure 4 presents the
prominent themes after stemming.
The ﬁrst part includes the AI concepts and CGAI agents, such as “Chatbot” (850 or 8.5%),
“artiﬁcial intelligence” (630 or 6.3%), “ChatGPT” (454 or 4.5%), “conversational agent” (180 or
1.8%), and “virtual assistant” (34 or 0.34%) of total word frequency. The main areas of CGAI
application include “education (multidisciplinary” (162 or 1.62%), “healthcare” (112 or 1.1%), “m-
health/digital health” (“85” 0.85%) and “human–computer interaction” (69 or 0.69%). The num-
ber in the parenthesis represents the frequency as explained earlier.
4.3.3. Emerging themes
In this study, the research themes that occurred one to nine times (f < 10) is classiﬁed as emerg-
ing themes. The results of the text analytics identiﬁed 4591 unstemmed emerging themes with
co-occurrence frequency of 6493 times (i.e., f = 6493). This constitutes about 64.6% of the total
word frequencies in the metadata based on the keywords as the unit of analysis. These data are
utilized to create a network map and visualize the thematic structure of the scientiﬁc literature
landscape on the application of CGAI in education and scholarly activities using VOSviewer appli-
cation (van Eck and Waltman, 2010). The process also includes keywords stemming (explained in
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 10

1260
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Fig. 4. Yearly trends of eminent research themes on conversational and generative AI (CGAI) application in education
and creative activities.
Section 4.3.2). Nugatory terms or words that do not convey contextual meanings, such as author
aﬃliations are also removed (van Eck and Waltman, 2010; Akpan and Oﬀodile, 2024).
The co-occurrence of the author keywords and the interconnectedness are represented by means
of nodes (circles), edges (lines), and node labels to produce the network map and visualization of
the thematic structure of CGAI literature landscape on a network map. The nodes’ sizes and labels
depend on the number of occurrences of speciﬁc keywords, which are pointers to the research topics
or subjects. The bigger the node, the more frequently the word occurred (Cobo et al., 2011; Kobara
and Akpan, 2023). The results show color-coded themes categorized into clusters identiﬁable by
color-coded nodes, implying that nodes with the same colors belong to the same cluster, ordered by
year of publication (Fig. 5).
We classify the clusters into two categories based on years of publication: the newest clusters
(2020–2023) and the older years (2006–2019), indicated by purple color-coded themes (Fig. 5). The
yearly trends classiﬁcation corresponds to the analysis of the prominent themes in the previous Sec-
tion 4.3.2. Some of the keywords captured in each cluster in the emerging themes category depicted
as words/phrases include the following: 1. bright-yellow cluster–2023 (“disruptive technology,”
“ChatGPT improved case report,” “artiﬁcial intelligence in med,” “health education,” “gen ai in
education,” “academia,” “ﬁnancial education,” “students,” “testing,” “writing,” “curriculum,”
“educational chatbot,” “ethical consideration,” “scientiﬁc research,” “authorship,” “plagiarism,”
“research ethics,” “ai-mediated communication,” “automatic speech recognition,” “web-based
learning,” among others); 2. light-green cluster–2022 (“digital transformation,” “technology adop-
tion,” “acceptability,” “educational innovation,” “AI in education,” “conversational chatbot,”
“medical chatbot,” “telemedicine,” “health literacy,” “engineering education,” “software develop-
ment,” “chatbot services,” “mobile chatbot,” “voice assistant,” and more); 3. green cluster–2021
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 11

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1261
Fig. 5. Visualization of the thematic structure of CGAI application in education and research activities.
(“human-chatbot interaction,” “human-machine teaming,” “student engagement,” “customer
experience,” “information security,” conversational artiﬁcial intelligence,“ ”intelligent chatbot,“
”usability testing,“ and more); 4. purple cluster–2020 (”knowledge base,“ ”AI smart health,“ ”di-
alog system,“ ”question answering,“ ”attention mechanism,“ conversational systems,” “intelligent
chatbot,” and more); 5. dark-purple cluster–2006–2019 (human-machine interaction, “intelligent
assistant,” “disaster management,” “decision support,” “intelligent personal assistant,” “natural
language understanding,” “conversational interfaces,” “peer assessment”).
The themes and keywords point to the thematic structure of CGAI application in teaching,
learning, life application, and research/scholarly activities. The following sections examine fur-
ther analysis of the prominent and emerging themes, highlighting the CGAI use cases, beneﬁts, and
limitations in education and research.
4.3.4. Multidisciplinary perspective of CGAI use cases in education and research
Mapping the research landscape on CGAI in this study identiﬁes the CGAI contexts, use cases,
strengths, and limitations and identiﬁes the gaps in educational policies needed to address the on-
going disruptions in educational services and research activities (Ahmad et al., 2023; Farina and
Lavazza, 2023; Amankwah-Amoah et al., 2024). The results show that chatbots (e.g., ChatGPT and
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 12

1262
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
other bots) have signiﬁcantly disrupted education in many disciplines (Dwivedi et al., 2023; Mondal
et al., 2023). Table 3 summarizes the ongoing CGAI applications and highlights the beneﬁts and
impacts in multidisciplinary ﬁelds.
Figure 2 (Section 4.2.2) identiﬁed more than 20 application domains of CGAI based on WoS
classiﬁcation. The CGAI use cases in educational multidisciplinary services, including computer
science (computer programming and HCI), medical/healthcare, biomedical engineering, and busi-
ness. The section also discusses the strengths and limitations of CGAI in the mentioned domains.
The analyses help to address the RO2.
The use of CGAI in teaching and academic instruction cuts across several disciplines. The use
cases include generating course material for teachers and suggesting what knowledge, skills, and
other contents (Dwivedi et al., 2023). For example, Yilmaz and Yilmaz (2023) oﬀered sample
use cases of using ChatGPT to generate a course syllabus for an undergraduate statistics course
and other valuable suggestions. ChatGPT also guides instructors in generating exercises, quizzes,
and scenarios for student assessment (Geerling et al., 2023; AlAfnan et al., 2023). Using chatbots
and advanced conversational AI models like ChatGPT in academic instruction and student learn-
ing has several implementations, widespread adoption, and opinions depending on the user.
Similarly, students also utilize chatbots and ChatGPT for learning and academic writing, such
as personalized learning support and answering questions related to course materials, assignments,
or general queries. Other beneﬁts include oﬀering immediate answers and feedback on assignments
and improving work (Opara et al., 2023; Wang and Chen, 2023; Rawas, 2024). Most educational
chatbots, such as ChatGPT, facilitate virtual Q&A (question and answer) sessions, allowing stu-
dents to ask questions about anything at any time and receive instant responses (Gabrielli et al.,
2021; Mane et al., 2023).
Educational services chatbots are also eﬀective in language learning or as translators, facilitating
engagement in conversations, helping students practice and improve language skills, and oﬀering
vocabulary suggestions, grammar corrections, and language-speciﬁc guidance. In international or
multilingual academic settings, ChatGPT helps translate language and facilitates communication
among students and instructors (Jiao et al., 2023; Stap et al., 2023; Yilmaz and Yilmaz, 2023).
In addition, ChatGPT can help students generate written content, oﬀering prewritten essays and
research papers and substituting the overall writing process (Devi et al., 2023; Morrison et al., 2023;
Norris et al., 2023). Ahmed et al. (2023) reported that ChatGPT has also been used as a virtual tutor
to explain complex concepts, helping students grasp diﬃcult subjects and topics (Lo, 2023; Sok and
Heng, 2023). Some students have used ChatGPT to assist in preparing for interviews by simulating
interview scenarios and questions, oﬀering practice for articulating thoughts and responding to
questions (Iskender, 2023; Mellor, 2023).
In addition to teaching and learning, CGAI in education is also used for academic writing and
scientiﬁc research, which have demonstrated high capability and versatility in generating human-
like text and assisting researchers. According to Lund et al. (2023), ChatGPT generates assessments,
provides virtual personal learning, and facilitates research. Further, ChatGPT can create scientiﬁc
papers from title to introduction, backgrounds, articles, and creative writing, aiding researchers in
exploring language generation capabilities. Lund et al. (2023) argue that GPT can write 100-word
essays at the caliber of a professional researcher in less than a minute. It is more eﬃcient when the
topic is divided into smaller parts than when GPT is used to write each subsection of the post.
Some researchers used it to generate synthetic data for various purposes. Researchers can leverage
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 13

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1263
Table 3
Multidisciplinary conversational and generative AI (CGAI) use cases, strengths, and limitations
AI agent
Use cases
Beneﬁts
Limitations
References
ChatGPT
AI agent–human
collaboration in learning
Digital writing and
composition; personalized
learning
Academic integrity
concerns
Perkins (2023); AlAfnan
et al. (2023); Kooli
(2023)
ChatGPT
Multidisciplinary: students’
use for tests/exams;
Scientiﬁc research
Aiding in exams, generates
responses, and can write
essays for college students
Cheating, issues relating
to attribution, and
plagiarism
Farina and Lavazza
(2023); Ahmad et al.
(2023); Heng et al.
(2023); Alkaissi and
McFarlane (2023)
ChatGPT
Learning about eﬀects of
multiple drugs interaction
Predicting multiple medication
interaction
Lack of human
interaction
Juhi et al. (2023); Ahmad
et al. (2023)
ChatGPT
Teachers use to evaluate
curricula, syllabi, and
formal assessments
Generating course material,
suggests content; knowledge
and skills to learn
Condrey (2023); Martinez
et al. (2021); Chiu et al.
(2023)
ChatGPT
Education: Evaluated
academic integrity policy
against CGAI
The evolving education
landscape given the AI
technology revolution needs
policy reviews
Most policies lack
explicitness of
technology mention
Perkins and Roe (2023)
ChatGPT
Computer programming and
code generation
The AI chatbot can generate
code and help to complete
programming tasks
Piccolo et al. (2023);
Merow et al. (2023)
Online educational
chatbot
Implements dialogue system
with ability to pace and
guide materials to inspire
learners
Oﬀers context recognition,
emotion management;
improves learners’ emotional
conﬁdence and overall
learning experience
To strengthen attention
mechanisms; emotional
connections with
learners
Zhang et al. (2022);
Fadhil and Villaﬁorita
(2017)
Interactive learning
chatbot
Chatbot for interactive
learning during COVID-19
(coronavirus disease 2019)
Provided digital healthy-coping
intervention and support to
distressed university students
Gabrielli et al. (2021);
Balderas et al. (2023)
AI medical chatbot for
learning; ChatGPT
(GPT4)
Family medicine residency
progress test; medical
education
Potent medical education tool;
able to create exam
questions; a resource for
medical knowledge
Huang et al. (2023); Oh
et al. (2023); Heng et al.
(2023)
-DetectGPT;
-GPTZero;
-AICheatCheck
Detects scientiﬁc writing by
human, chatbot, or a
combination of both
Able to detect the authorship
of scientiﬁc text; ensure the
integrity of scientiﬁc writing
Abdalla et al. (2023);
Adeshola and Adepoju
(2023); Ghani (2023)
Continued
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 14

1264
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 3
(Continued)
AI agent
Use cases
Beneﬁts
Limitations
References
Web-enabled language
learning chatbot
E-learning: English as foreign
language
Posses good virtual learning
capability
Students’ loss of interest
in English language
learning
Fryer et al. (2017); Huang
et al. (2022)
Chatbot and humanoid
robot
Supporting science education
(chemistry)
Enhances students’
concentration
Matsuura and Ishimura
(2017)
Conversational chatbot
Online learning;
Enhances students’ interaction
with online courses
Song et al. (2017);
Rasheed et al. (2019)
Conversational chatbot
and human–chatbot
interaction
A digital personal assistant;
oﬀers technical
support/customer service
Engage in conversations with
human users; high perceived
humanness and engagement
Continuous improvement
of the humanness
Schuetzler et al. (2020);
Pizzi et al. (2021); Pillai
and Sivathanu (2020)
Conversational chatbot
Education: learning and
administrative purposes
Dialogue system supporting
student learning and for
administering exams
Limited mobile learning
capability
Rasheed et al. (2019)
Mobile learning
chatbot
Educational chatbot for
persons with disabilities
Can be utilized in
multi-purpose devices; oﬀers
voice or text interaction
Mateos-Sanchez et al.
(2022)
Virtual
assistant–chatbot for
learning
Science education (physics)
Increased the conceptual
understanding of Newton’s
laws
Should improve
interaction features.
Aguilar-Mejía and Tejeda
(2020)
Question answering
chatbot
Oﬀers answers to users’
questions on biomedical
topics
Biomedical research: oﬀers
answers to users’ questions
on biomedical concepts
Domain-speciﬁc chatbot,
which can be limiting
Xygi et al. (2023)
ChatPal, chatbot for
Mental-health (MH)
analytics
ChatPal promotes positive
mental well-being among
rural dwellers
The MH chatbot usage logs
and patterns, oﬀers insight
into users’ mental well being
Booth et al. (2023); Potts
et al. (2023)
Human–chatbot
interaction
Multilingual conversational
chatbot
Conversational chatbot
suitable for multicultural
community with many
languages and accents
Adeniyi et al. (2022);
Chen et al. (2023)
Human–computer
interaction
Health chatbot acceptability
among general
practitioners
Chatbots are least acceptable
as a consultation source for
severe health issues
Privacy issues, such as
personal information
Miles et al. (2021)
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 15

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1265
ChatGPT to research information, while others use it to develop and enhance question-answering
systems. According to Hosseini et al. (2023) and Stokel-Walker and Van Noorden (2023), ChatGPT
can be used to check and ﬁx typographical and grammatical errors in research works.
Some researchers use ChatGPT as a collaborator in research, depending on the content gener-
ated in the paper. Many researchers report using ChatGPT as a text summarization or core content
abstracting tool from articles (Hosseini et al., 2023). The prompt given to ChatGPT can be modiﬁed
to generate concise and informative summaries of longer texts and abstract information. Haman
and Skolník (2023) and Zamﬁroiu et al. (2023) tried using ChatGPT to conduct a literature review,
showing that the GPT bot has real potential in academic writing and publishing. However, educa-
tional institutions must develop policies to address the threats against academic integrity concerns
and plagiarism (Ahmad et al., 2023; Alkaissi and McFarlane, 2023; Farina and Lavazza, 2023).
4.3.5. Conversational chatbot and generative AI applications in operational (operations) research
The OR discipline and allied industry operations are some of the prominent areas adopting AI
to improve production and operations processes and performance eﬃciency (Fethi and Pasiouras,
2010). Generally, OR oﬀers diverse methods and techniques to optimize operational activities in
diﬀerent industries and economic sectors through developing mathematical, computational, and
analytical models of complex systems that provide insights and solutions to enable stakeholders to
make informed decisions and improve eﬃciency and productivity (Arnaout and Maatouk, 2010;
Fethi and Pasiouras, 2010). As OR employs computational algorithms and data analytics method-
ologies to solve complex business and operations problems in diverse economic sectors (Doumpos
et al., 2023; Kanbach et al., 2024), integrating GenAI into decision support systems can ensure
better outcomes. Table 4 itemizes the use cases of CGAI in OR to improve business operations and
process innovations.
However, since OR and allied ﬁelds are not immune to the identiﬁed challenges associated with
CGAI/GenAI adoption, there is a need to seek ways to implement systems to check for any forms
of abuse or inadequate implementation toward realizing the full potential and beneﬁts identiﬁed in
Table 4.
4.4. Limitations and concerns of CGAI
The previous section discussed several beneﬁts of CGAI (ChatGPT and other AI chatbots) in
academia but also raised several concerns. There is increased attention to ethical considerations,
bias mitigation, and academic integrity concerns. Issues relating to misuse, privacy, and authentic-
ity remain notable challenges and concerns. The CGAI outputs often reﬂect biases in the training
data regarding content generation. Rozado (2023) and Motoki et al. (2024) reported using several
instruments to test ChatGPT biases in answering political questions. The consistent response is that
ChatGPT prefers left-leaning viewpoints, although more evidence is needed, and further clariﬁca-
tion is needed to buttress this point. Chen et al. (2023) discovered that ChatGPT has an apparent
mathematical or probabilistic basis; it demonstrates a wide range of human biases, particularly
in complex, ambiguous, and implicit problems. Both probability weighting and conjunction bias
are present, and the choice of reference, the salience of expected regret, and the framing aﬀect its
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 16

1266
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 4
Potential uses or beneﬁts and shortcomings of CGAI in operational/operations research (OR)
Use cases
Description of potential AI integration in OR
Limitations/further research areas
Model creation
OR methods and techniques generally involve the creation of
mathematical or computer models of complex systems for
decision-making. The OR analyst can feed a description onto
CGAI (ChatGPT) to create the model (Kanbach et al., 2024)
Reliability issues: Does the model created by
CGAI accurately represent the intended
system?
Decision support systems
Another OR objective is to aid decision-making. Decision
support system is any computer program that helps to achieve
this. Using data analytics capability, CGAI can analyze
scenarios based on synthetic data as proxy to real-world data
and produce solutions to aid informed decision-making
(Akpan and Brooks, 2014; Benaim et al., 2020; Bietsch et al.,
2023; Jacobsen, 2023)
CGAI can be trained to generate large
synthetic data. However, such data do not
always mimic real-world scenarios
Optimization
Operations or process optimization is at the left of OR objective
(performance eﬃciency, costs minimization, or proﬁt
maximization). ChatGPT can produce algorithms (e.g.,
generative adversarial networks—GANs) that can produce
optimal solutions for complex operational systems
(Amorim-Lopes et al., 2021; Gui et al., 2021)
Further studies can be conducted to
examine the challenges of GANs (e.g.,
Saxena et al., 2021)
Simulation
CGAI can create models that simulate complex systems to
produce optimized solutions for diﬀerent scenarios to improve
operations, performance eﬃciency, and process innovations
(Doumpos et al., 2023; Akpan et al., 2024)
How valid and credible are simulation
models created by CGAI?
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 17

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1267
preference. This leads to biased responses that may unintentionally perpetuate or reinforce existing
stereotypes and discrimination. Sometimes, ChatGPT may generate responses that are factually
incorrect, unprecise, or inaccurate (Kocon et al., 2023). In academic settings, where accuracy is
crucial, reliance on some erroneous information can be misleading and contribute to spreading
misinformation.
From an ethical perspective, there is potential misuse of ChatGPT for academic dishonesty, such
as generating content for assignments or exams, raising ethical concerns (Bin-Nashwan et al., 2023;
Perkins et al., 2023; Sullivan et al., 2023). Reviewing the potential of compromising academic in-
tegrity, educational institutions must establish guidelines to prevent inappropriate use. This also
raises the question of the quality of CGAI training students receive without thorough learning by
generating information from AI platforms with no creativity and no intellectual progress from the
students (Padillah, 2024). CGAI-directed learning can impact students’ quality of life, potentially
aﬀecting the future of society. Adeshola and Adepoju (2023) suggested that educational establish-
ments can lessen the disruptive eﬀects of this technology and uphold academic integrity by creating
tests with minimal AI-generated content and through explicit regulations and guidelines.
Another concern raised when using ChatGPT is the inadequate handling of sensitive topics.
ChatGPT may not appropriately handle sensitive or controversial topics, potentially leading to
inappropriate or oﬀensive responses (Kalla and Kuraku, 2023; Sebastian et al., 2023). The trend
over the years is people’s overreliance on technology (Baxter and Kabi, 2017; Hayes et al., 2022;
Nyholm et al., 2023). Depending heavily on ChatGPT’s capacity to generate text can result in an
overreliance on technology at the expense of human interaction, creativity, and novelty. Students
may miss out on the interpersonal aspects of learning, such as mentorship, collaborative discus-
sions, and direct interaction with instructors (Tlili et al., 2023). The missing social and emotional
aspects of education can impact student engagement and motivation, hence learning quality. The
use of ChatGPT involves sharing user inputs and raising concerns about data privacy and user
security. Wu et al. (2024) argue that people can unintentionally become victims of CGAI misuse.
Thus, everyone must learn how to protect themselves from these chatbots. Gupta et al. (2023) and
Kamalov et al. (2023) recommend stringent measures to protect sensitive student information and
enforce compliance with data protection regulations.
4.5. Intellectual structure of CGAI scientiﬁc literature
The RO3 evaluates the intellectual structure of the scientiﬁc literature landscape of CGAI as ad-
dressed in this section.
4.5.1. Citation impact trend analysis
The results summary (Table 2) shows an average of 7.51 citations per document and 14,057 over
the 18 years covered in this study. Further analysis showed that about 59.5% of the articles earned
at least one or more citations, indicating a solid impact, reviewing that 96% of the publications
occurred in the past ﬁve years. Also, about 41% of the publications earned between one and nine
citations; 18.1% received between 10 and 50 (10 ≤TC ≥50), while less than 1% earned 100 or
more citations. This result is signiﬁcant given that over 53.3% of the publications occurred in 2023
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 18

1268
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 5
The spread of earned citation impact of scientiﬁc literature publications (SLP) on CGAI application in education and
research
Year
≥200
≥100
≥50
≥10
≥1
Sub-total
NC
SLP
TC
% cited
2006
0
0
0
1
0
1
0
1
16
100%
2007
0
0
0
0
1
1
0
2
119
50%
2008
0
0
1
0
2
3
2
5
70
60%
2009
0
0
1
0
0
1
0
1
51
100%
2010
0
0
0
0
0
0
0
1
0
0%
2011
0
0
1
1
0
2
0
2
113
100%
2012
0
0
0
0
2
2
2
2
8
100%
2013
0
0
0
1
0
1
0
1
12
100%
2014
0
0
0
1
1
2
1
3
42
67%
2015
0
0
0
2
0
2
0
2
35
100%
2016
0
0
0
3
2
5
2
7
62
71%
2017
0
3
1
4
6
14
0
13
427
108%
2018
1
0
0
13
16
30
5
35
555
86%
2019
1
5
12
33
56
107
20
127
2583
84%
2020
0
3
9
47
47
106
21
127
2240
83%
2021
0
0
14
57
101
172
59
231
2499
74%
2022
0
0
2
45
159
206
91
297
1556
69%
2023
0
4
5
78
352
439
542
981
3669
45%
Totals
2
15
46
286
745
1094
745
1838
14057
%
0.11
0.81
2.5
15.6
41
59.5
40.5
Note: NC, TC, and NP denote no citation (publications that did not earn any citations as of 30 November 2023), total citations,
and number of publications per year, respectively.
The authors wish to thank the editors and reviewers whose feedback helped to improve the quality
of this article. and over 96% in the past ﬁve years. Further, over 40% of the SLP did not earn any
citations, which can also be attributed to the fewer citable years (CY). Thus, 96% of the publications
has four or less citable years (CY < 5). Table 5 presents the complete citation structure of the
publications (N = 1838).
The reported citation counts are based on the WoS bibliographic data. The citation count on
Google Scholar (scholar.google.com) is often higher because the former limits the count to publi-
cations in sources that meet its quality criteria and indexed in its literature database (Jacso, 2005;
Akpan and Oﬀodile, 2024). For example, Smutny and Schreiberova (2020), which investigated chat-
bots for learning, earned 152 citations as of 30 Novmber 2023, based on WoS data but over 499
citations on Google Scholar.
4.5.2. Most cited documents
Table 4 presents 20 most cited articles, themes, and research focus, and the earned citations (total,
average, and normalized citation values) based on the WoS bibliographic data and the publishing
sources. The three most cited themes include “challenges and opportunities with social chatbots,”
“chatbots and conversational agents in mental health,” and “ChatGPT utility in healthcare educa-
tion, research, and practice.” Others include “social cues for conversational agents,” “chatbot for
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 19

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1269
learning,” and “simulating children’s role in COVID-19 transmission.” Table 6 presents the com-
plete list of titles and themes and the citation. However, as expected, most highly cited topics were
published in 2020 with at least three citable years. Also, documents with less than one citable year
(CY < 1) have more uncited topics (Table 5).
4.5.3. Eminent sources
The sampled documents in this study were published in 1025 sources, giving an average of 1.6%
publications per journal/proceedings. Table 5 shows the 20 most eminent sources regarding the
citation impact and number of published documents. The 20 sources published 314 (17.1%) of the
documents, earning 3980 (28.3%) citations out of 14,057. The high impact and eminent journals
publishing CGAI applications in education cut across many disciplines in computer science,
healthcare, technology, engineering, and business. However, this is not surprising reviewing the
multidisciplinary perspective of this study. The top three based on citation impact and scientiﬁc
literature productivity include “Journal of Medical Internet Research,” “Computers in Human
Behavior,” and “CUREUS Journal of Medical Science.” Others are “ Sustainability,” “Applied
Sciences,” and “Education and Information Technologies.” Table 7 presents the complete list of
eminent journals and conference proceedings.
4.5.4. Sources co-citation analysis
As part of analyzing the intellectual structure of CGAI application in education and research, we
evaluate the sources’ co-citation, which helps to address the RO2 in this study. The co-citation
analysis explains the frequency with which pairs of sources (e.g., journals) are cited together.
Tracking the co-cited pairs helps to identify the sources that address the same themes in the
co-cited network (Donthu et al., 2021; Akpan and Oﬀodile, 2024). It implies that the co-cited
journals share some common research themes. As more and more co-citations occur, they form
research clusters with higher link strength, making the co-cited source relevant and inﬂuential in a
research network (Cobo et al., 2011; Akpan and Oﬀodile, 2024).
The results summary (Table 2) identiﬁed 1025 sources (article: 1424; book chapter: 3; proceed-
ings: 411). The co-citation analysis using the VOSviewer application highlighted the multidisci-
plinary nature of the sources, which were classiﬁed into four color-coded clusters (red, yellow,
blue, and green) displayed on a network map (Fig. 6). The result shows the interconnectedness
among 259 sources that earned at least 40 citations from 2006 to 2023. The leading sources on the
co-citation network across the four clusters are:
(a) Red cluster: “Nature,” “Communications of the ACM,” “Computer Education,” and “Lecture
Notes in Computer Science”; (b) yellow cluster: “Journal of Medical Internet Research,” “JMIR
MHealth and UHealth,” “Plos One,” and “JAMA”; (c) blue cluster: “Computers in Human Be-
havior,” “International Journal of Human-Computer Studies,” and “Journal of Personal Social Psy-
chology”; (d) green cluster: “Journal of Business Research,” “International Journal of Information
Management,” and “Journal of Retail Consumer Services.” Figure 6 shows the complete list.
These results further reinforce the diverse application domains of CGAI in educational services,
research, and other creative activities. Also, the topics and themes highlighted in this study ap-
pear in prominent/top-quality sources in the various disciplines indicating the importance of AI
applications in educational services and research that tends to disrupt the old orders in academics.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 20

1270
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 6
Twenty most cited articles and themes on generative and open AI (chatbot and ChatGPT) in education and research
S/no
Reference
Focus
Journal
TC
AVC/year
NTC
1
Shum et al. (2018)
Challenges and opportunities
with social chatbots
Frontiers of Information
Technology & Electronic
Engineering
241
40.17
15.2
2
Vaidyam et al. (2019)
Chatbots and conversational
agents in mental health
The Canadian Journal of
Psychiatry
234
46.8
11.51
3
Sallam (2023)
ChatGPT utility in healthcare
education, research, and
practice
Healthcare
178
178
51
4
Feine et al. (2019)
Social cues for conversational
agents
International Journal of
Human-Computer Studies
159
31.8
7.82
5
Smutny and
Schreiberova (2020)
Chatbot for learning
Computers & Education
152
38
8.62
6
Lee et al. (2023)
Beneﬁts, limitations, and risks of
chatbot in medicine
New England Journal of Medicine
152
152
43.55
7
Fryer et al. (2017)
Comparing chatbot and human
in language learning course
Computers in Human Behavior
113
16.14
3.44
8
Kerlyl et al. (2006)
Bringing chatbots into education
International Conference on
Innovative Techniques and
Applications of Artiﬁcial
Intelligence
110
6.47
1.85
9
Alkaissi and McFarlane
(2023)
Artiﬁcial hallucinations in
ChatGPT and scientiﬁc writing
CUREUS
103
103
29.51
10
Hoermann et al. (2017)
Synchronous text-based dialogue
systems in mental health
interventions
Journal of Medical Internet
Research
102
14.57
3.11
Continued
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 21

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1271
Table 6
(Continued)
S/no
Reference
Focus
Journal
TC
AVC/year
NTC
11
Rapp et al. (2021)
The human side of
human–chatbot interaction
International Journal of
Human-Computer Studies
93
31
8.59
12
Fryer et al. (2019)
Chatbot learning partners:
connecting learning
experiences
Computers in human Behavior
92
18.4
4.52
13
Schuetzler et al. (2020)
Chatbot conversational skill on
engagement and perceived
humanness
Journal of Management
Information Systems
77
19.25
4.37
14
Skjuve et al. (2021)
My chatbot companion-a study
of human–chatbot
relationships
International Journal of
Human-Computer Studies
76
25.33
7.02
15
Cotton et al. (2023)
Chatting and cheating: Academic
integrity in the era of
ChatGPT
Innovations in Education and
Teaching International
70
70
20.06
16
Shumanov and Johnson
(2021)
Making conversations with
chatbots more personalized
Computers in Human Behavior
64
21.33
5.91
17
Tlili et al. (2023)
ChatGPT as a case study of using
chatbots in education
Smart Learning Environments
61
61
17.48
18
Pérez et al. (2020)
Rediscovering the use of chatbots
in education
Computer Applications in
Engineering Education
60
15
3.4
19
Huh (2023)
Comparing ChatGPT’s
knowledge and capability to
med students?
Journal of Educational Evaluation
for Health Professions
60
60
17.19
20
Huang et al. (2022)
Chatbots for language learning:
What is the usefulness?
Journal of Computer Assisted
Learning
60
30
11.46
Note: TC (total citation); AVC (average citation); NTC (normalized total citation); NP (number of publications); AVTC (average total citations per document).
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 22

1272
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Table 7
The top 20 sources with most publications on chatbot and ChatGPT and citation impacts
Element
TC
NP
AVTC
Pub. Yr.
Journal of Medical Internet Research
989
44
22.5
2017
Computers In Human Behavior
459
16
28.7
2017
CUREUS Journal of Medical Science
278
47
5.9
2020
Sustainability
146
18
8.1
2020
Applied Sciences-Basel
165
30
5.5
2019
Education and Information Technologies
124
21
5.9
2021
Journal of Business Research
255
10
25.5
2021
Computers & Education
234
8
29.3
2020
Information Systems Frontiers
90
7
12.9
2021
Interactive Learning Environments
103
15
6.9
2022
Journal of Service Management
171
6
28.5
2020
Psychology & Marketing
179
9
19.9
2021
Aesthetic Surgery Journal
52
5
10.4
2023
British Journal of Educational Technology
90
6
15
2016
Digital Health
234
9
26
2019
Educational Technology & Society
88
7
12.6
2011
Frontiers In Psychology
111
13
8.5
2019
Frontiers In Public Health
34
5
6.8
2021
IEEE Access
112
15
7.5
2019
JMIR Formative Research
66
23
2.9
2020
Abbreviations: AVTC, average total citation per document; NP, number of publications; Pub. Yr., publications per year; TC,
total citations.
Fig. 6. Sources co-citation analysis of research on CGAI.
5. Conclusion and policy implications
The results in this study oﬀer valid evidence that CGAI is undoubtedly aﬀecting teaching, learning,
and research and the future of these service operations activities. However, for successful utilization
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 23

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1273
of the CGAI technologies disrupting educational activities, policy guidelines on ethical issues,
data privacy and security, intellectual property rights, bias, mitigation, fairness, transparency, and
accountability are essential.
Regarding the ethical use considerations, the problems of abuse or misuse of the technology are
valid concerns in using ChatGPT for teaching and research (Avenali et al., 2023; Kooli, 2023).
Therefore, appropriate guidelines must be developed and followed to establish trust among stake-
holders. Also, CGAI (ChatGPT and chatbot) can generate content written by a human, making it
vulnerable to abuse or plagiarism (Adhikari et al., 2024; Alkaissi and McFarlane, 2023; Heng et al.,
2023). Learners’ data must be protected, and policymakers must clearly outline informed consent
sought before use. Policymakers should provide guidelines and appropriate training to avoid
misuse.
Regarding data privacy and security, it is essential that organizations develop strong privacy poli-
cies, data encryption, and informed consent processes to protect users’ data and maintain trust
(Huallpa, 2023). CGAI relies on massive volumes of data to generate responses, including the
data used by learners interacting with ChatGPT, Policies must therefore include strict measures
to protect student and participant data privacy by providing guidelines for approaches to data
collection, storage, and sharing to protect sensitive data in both teaching and research applica-
tions. The policy can outline informed consent procedures and handling of data associated with
ChatGPT.
“Intellectual property rights” is another area of concern for CGAI use. With the emergence of the
ChatGPT platform, it has become necessary that copyright regulations undergo some modiﬁcations
to tackle the intricacies of authorship and ownership of such AI-generated creative content (Lucchi,
2023). There are issues associated with the use of copyrighted information to train and develop AI
systems. The concerns have to do with how such data may be collected and utilized lawfully, as
well as the derivative works and fair use. Given the foregoing, the policy needs to provide detailed
guidelines to tackle the copyright problems associated with ChatGPT.
The problem of bias and unfairness associated with CGAI in education and research must be
addressed. The quality and inclusiveness of the data that ChatGPT received in training determines
its eﬀectiveness. When trained on biased data, it will exhibit biases that can result in consequences
for individuals or speciﬁc groups (Pathak, 2023). To address concerns about biases in AI systems,
policies must enforce comprehensive evaluation and mitigation strategies as well as measures
to ensure fairness and equity. ChatGPT’s performance, particularly in diverse teaching and re-
search settings, must be mandated in the policy document to minimize biases and uphold ethical
standards.
Finally, CGAI users must show transparency and accountability. For example, ChatGPT-
assisted research must be transparent and accountable, especially when it has to do with research
outcomes and implications. This is needed to maintain trust in the academic community and
among the general-public (Raman, 2023). The policy must therefore enforce transparency in the
use of ChatGPT, explanations on CGAI integration, and details about model architecture, training
data, and parameters for educators, students, and other researchers to understand and validate
the processes involved. For successful integration of ChatGPT for teaching and research, policies
must specify guidelines to bridge the gap between teachers, researchers, and the public to foster
understanding and trust.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 24

1274
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
6. Recommendations and future work
The current literature focuses on the need to formulate relevant fair-use policies to contend
against the abuse and misuse of GenAI in education and operations activities in diﬀerent sectors.
However, while the policy recommendations (as explained in Section 5) are plausible, legislation
can only eﬀectively solve some problems associated with the everyday use of CGAI, implying
that educational institutions and organizations can only partially legislate out of the situation.
In this section, we propose new frontiers to tackle the multiple limitations and challenges of
GenAI/CGAI.
First and foremost, there is an urgent need to implement and deploy AI-based systems to
automatically detect content generated by CGAI/GenAI, which can check potential abuses,
such as plagiarism and academic dishonesty. Preferably, such systems need to be discipline-based
rather than having a one-size-ﬁts-all approach to ensure eﬀectiveness. For example, a system
automatically detecting GenAI natural language text can be less eﬀective in detecting AI-generated
computer program codes and mathematical or simulation models used in computer science and
operations research for complex systems analysis. The above system can eﬀectively complement
GenAI’s fair-use policies. Developing such systems can be challenging and hence can be considered
an essential further research topic.
Second, in addition to formulating policies to check GenAI abuse and ensure ethical com-
pliance and integrity, educators must carefully consider designing eﬀective learning outcomes
and recognizing the new reality. Coursework can be designed so learners can utilize GenAI
to complete tasks by borrowing a leaf from the experiment involving a graphing calculator in
learning mathematics rather than legislating against its use (Doerr and Zangor, 2000). Cur-
riculum designers and educators can deﬁne the roles of GenAI in supporting teaching and
instruction in a way that enhances new knowledge and skills development. Such an approach
can help rather than hinder innovative education, especially as GenAI use in education and
industry appears to have come to stay (Kanbach et al., 2024). Further studies can investigate
these possibilities toward breaking new grounds in AI compliance educational and learning
design.
Finally, learning and instruction toward knowledge and skills acquisition through educational
programs can consider more real-world problems, tasks, or complex scenarios that require critical
thinking and creative solutions, encouraging using AI tools as part of the problem-solving toolkit.
Evaluation for this endeavor will now focus on course exercises that require analysis, interpretation,
and decision-making problems based on data rather than focusing on theoretical knowledge. As
discussed in Section 4.5, in the case of OR education, research, and practice, CGAI/GenAI can
be implemented to handle some complex situations and enhance idea generation and insights for
the learners. Gaining such insights can be instrumental in solving complex problems (Feduzi and
Runde, 2014). However, the purpose of integrating GenAI/CGAI in such a learning environment
must ensure that GenAI is enhancing rather than replacing the intended skills acquisition, whether
it is natural language writing, computer program coding, creating simulation or mathematical
model formulation skills (as an application to education and allied industry practice, including
OR).
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 25

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1275
Acknowledgement
The authors wish to thank the editors and reviewers whose feedback helped improve the quality
of this article. We also thank Kent State University for funding the open access fee for this article,
which provides free access for potential readers.
REFERENCES
Abdalla, M.H.I., Malberg, S., Dementieva, D., Mosca, E., Groh, G., 2023. A benchmark dataset to distinguish human-
written and machine-generated scientiﬁc papers. Information 14, 10, 522.
Adeshola, I., Adepoju, A.P., 2023. The opportunities and challenges of ChatGPT in education. Interactive Learning
Environments. https://doi.org/10.1080/10494820.2023.2253858
Adeniyi, A.E., Olagunju, M., Awotunde, J.B., Abiodun, M.K., Awokola, J., Lawrence, M.O., 2022. Augmented Intelli-
gence multilingual conversational service for smart enterprise management software. International Conference on
Computational Science and its Applications, July 4–7, Malaga, Spain, pp. 476–488.
Adhikari, K., Naik, N., Hameed, B.Z., Raghunath, S.K., Somani, B.K., 2024. Exploring the ethical, legal, and social
implications of ChatGPT in urology. Current Urology Reports 25, 1, 1–8.
Aguilar-Mejía, J.R., Tejeda, S., 2020. Using virtual assistant for learning selected topics of Physics. 2020 IEEE Integrated
STEM Education Conference (ISEC), August 1, Princeton, NJ, pp. 1–4.
Ahmad, N., Murugesan, S., Kshetri, N., 2023. Generative artiﬁcial intelligence and the education sector. Computer 56, 6,
72–76.
Ahmed, F., Shubeck, K., Hu, X., 2023. ChatGPT in the generalized intelligent framework for tutoring. In Sinatra,
A.M. (ed.) Proceedings of the 11th Annual Generalized Intelligent Framework for Tutoring (GIFT) Users Symposium
(GIFTSym11). US Army Combat Capabilities Development Command–Soldier Center, Orlando, FL, pp. 109–113.
Akpan, I.J., Akpan, A.A., 2021. Multiple criteria analysis of the popularity and growth of research and practice of visual
analytics, and a forecast of the future trajectory. International Transactions in Operational Research 28, 5, 2275–2298.
Akpan, I.J., Oﬀodile, O.F., 2024. The role of virtual reality simulation in manufacturing in Industry 4.0. Systems 12, 1,
26.
Akpan, I.J., Brooks, R.J., 2014. Experimental evaluation of user performance on two-dimensional and three-dimensional
perspective displays in discrete-event simulation. Decision Support Systems 64, 14–30.
Akpan, I.J., McEnroe-Petitte, D.M., Aguolu, O.G., Kobara, Y., Ezeume, I.C., 2023. Using visualization technique to
communicate the conceptual structure of SARS-CoV-2 to multidisciplinary audience and lessons from the pandemic
for future preparedness. International Journal of Healthcare Management 1–13. https://doi.org/10.1080/20479700.
2023.2235786
Akpan, I.J., Shanker, M., Oﬀodile, O.F., 2024. Discrete-event simulation is still alive and strong: evidence from biblio-
metric performance evaluation of research during COVID-19 global health pandemic. International Transactions in
Operational Research 31, 4, 2069–2092.
AlAfnan, M.A., Dishari, S., Jovic, M., Lomidze, K., 2023. ChatGPT as an educational tool: opportunities, challenges,
and recommendations for communication, business writing, and composition courses. Journal of Artiﬁcial Intelli-
gence and Technology 3, 2, 60–68.
Alkaissi, H., McFarlane, S.I., 2023. Artiﬁcial hallucinations in ChatGPT: implications in scientiﬁc writing. Cureus 15, 2,
e35179.
Al-Surmi, A., Bashiri, M., Koliousis, I., 2022. AI based decision making: combining strategies to improve operational
performance. International Journal of Production Research 60, 14, 4464–4486.
Amankwah-Amoah, J., Abdalla, S., Mogaji, E., Elbanna, A., Dwivedi, Y.K., 2024. The impending disruption of creative
industries by generative AI: opportunities, challenges, and research agenda. International Journal of Information
Management 79, 102759.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 26

1276
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Amorim-Lopes, M., Guimarães, L., Alves, J., Almada-Lobo, B., 2021. Improving picking performance at a large re-
tailer warehouse by combining probabilistic simulation, optimization, and discrete-event simulation. International
Transactions in Operational Research 28, 2, 687–715.
Aria, M., Cuccurullo, C., 2017. bibliometrix: An R-tool for comprehensive science mapping analysis. Journal of infor-
metrics 11, 4, 959–975. https://doi.org/10.1016/j.joi.2017.08.007
Arnaout, J.P.M., Maatouk, M., 2010. Optimization of quality and operational costs through improved scheduling of
harvest operations. International Transactions in Operational Research 17, 5, 595–605.
Avenali, A., Daraio, C., Di Leo, S., Matteucci, G., Nepomuceno, T., 2023. Systematic reviews as a metaknowledge tool:
caveats and a review of available options. International Transactions in Operational Research 30, 6, 2761–2806.
Balderas, A., García-Mena, R.F., Huerta, M., Mora, N., Dodero, J.M., 2023. Chatbot for communicating with university
students in emergency situation. Heliyon 9, 9, e19517.
Baxter, N., Kabi, F., 2017. Understanding human over-reliance on technology. Long-Term Care 5, 5, 2.
Belgum, E., Roads, C., Chadabe, J., Tobenfeld, T.E., Spiegel, L., 1988. A Turing test for musical intelligence? Computer
Music Journal 12, 4, 7–9.
Benaim, A.R., Almog, R., Gorelik, Y., Hochberg, I., Nassar, L., Mashiach, T., Khamaisi, M., Lurie, Y., Azzam, Z.S.,
Khoury, J., Kurnik, D., Beyar, R., 2020. Analyzing medical research results based on synthetic data and their relation
to real data results: systematic comparison from ﬁve observational studies. JMIR Medical Informatics 8, 2, e16492.
Bietsch, D., Stahlbock, R., Voß, S., 2023. Synthetic data as a proxy for real-world electronic health records in the patient
length of stay prediction. Sustainability 15, 18, 13690.
Booth, F., Potts, C., Bond, R., Mulvenna, M., Kostenius, C., Dhanapala, I., Vakaloudis, A., Cahill, B., Kuosmanen, L.,
Ennis, E., 2023. A mental health and well-being chatbot: user event log analysis. JMIR mHealth and uHealth 11,
e43052.
Bozinovski, S., 2020. Reminder of the ﬁrst paper on transfer learning in neural networks, 1976. Informatica 44, 3, 291–
302. https://doi.org/10.31449/inf.v44i3.2828
Bin-Nashwan, S.A., Sadallah, M., Bouteraa, M., 2023. Use of ChatGPT in academia: academic integrity hangs in the
balance. Technology in Society 75, 102370.
Breuel, T.M., 1990. AI and the Turing model of computation. Behavioral and Brain Sciences 13, 4, 657–657.
Bullinaria, J.A., Levy, J.P., 2012. Extracting semantic representations from word co-occurrence statistics: stop-lists, stem-
ming, and SVD. Behavior Research Methods 44, 890–907.
Chen, Y., Andiappan, M., Jenkin, T., Ovchinnikov, A., 2023. A manager and an AI walk into a bar: does ChatGPT make
biased decisions like we do? 1–89. http://doi.org/10.2139/ssrn.4380365
Cobo, M.J., López-Herrera, A.G., Herrera-Viedma, E., Herrera, F., 2011. Science mapping software tools: review, anal-
ysis, and cooperative study among tools. Journal of the American Society for Information Science and Technology 62,
7, 1382–1402.
Copeland, B.J., Proudfoot, D., 2000. What Turing did after he invented the universal Turing machine. Journal of Logic,
Language and Information 9, 491–509.
Cotton, D.R., Cotton, P.A., Shipway, J.R., 2023. Chatting and cheating: Ensuring academic integrity in the era of Chat-
GPT. Innovations in Education and Teaching International 1–12.
Chimbga, B., 2023. Exploring the ethical and societal concerns of generative AI in internet of things (IoT) environments.
In Pillay, A., Jembere, E.J., Gerber, A. (eds) Artiﬁcial Intelligence Research. SACAIR 2023. Communications in
Computer and Information Science, Vol. 1976. Springer, Cham. https://doi.org/10.1007/978-3-031-49002-6_4
Chitty-Venkata, K.T., Emani, M., Vishwanath, V., Somani, A.K., 2022. Neural architecture search for transformers: A
survey. IEEE Access 10, 108374–108412. https://doi.org/10.1109/ACCESS.2022.3212767
Chiu, T.K., Moorhouse, B.L., Chai, C.S., Ismailov, M., 2023. Teacher support and student motivation to learn with
Artiﬁcial Intelligence (AI) based chatbot. Interactive Learning Environments. https://doi.org/10.1080/10494820.
2023.2172044
Condrey, B.J., 2023. The Christian educator as prophet, priest, and king: nurturing moral formation in a ChatGPT
era. International Journal of Christianity & Education 28, 2, 198–218. https://doi.org/10.1177/2056997123119
6809
Delipetrev, B., Tsinaraki, C., Kostic, U., 2020. Historical Evolution of Artiﬁcial Intelligence, EUR 30221 EN, Publications
Oﬃce of the European Union, Luxembourg. ISBN 978-92-76-18940-4, https://doi.org/10.2760/801580, JRC120469.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 27

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1277
Doerr, H.M., Zangor, R., 2000. Creating meaning for and with the graphing calculator. Educational Studies in Mathe-
matics 41, 143–163.
Donthu, N., Kumar, S., Mukherjee, D., Pandey, N., Lim, W.M., 2021. How to conduct a bibliometric analysis: an
overview and guidelines. Journal of Business Research 133, 285–296.
Doumpos, M., Zopounidis, C., Gounopoulos, D., Platanakis, E., Zhang, W., 2023. Operational research and artiﬁcial
intelligence methods in banking. European Journal of Operational Research 306, 1, 1–16.
Dwivedi, Y.K., Kshetri, N., Hughes, L., Slade, E.L., Jeyaraj, A., Kar, A.K., … Wright, R., 2023. “So what if ChatGPT
wrote it?” Multidisciplinary perspectives on opportunities, challenges, and implications of generative conversational
AI for research, practice, and policy. International Journal of Information Management 71, 1–63. https://doi.org/
10.1016/j.ijinfomgt.2023.102642
Devi, K.V., Manjula, V., Pattewar, T., 2023. ChatGPT: comprehensive study on generative AI tool. Academic Guru Pub-
lishing House, Bhopal, India.
Fadhil, A., Villaﬁorita, A., 2017. An adaptive learning with gamiﬁcation & conversational UIs: the rise of CiboPoliBot.
In Bielikova M. (ed.) Adjunct publication of the 25th conference on user modeling, adaptation, and personalization.
ACM, New York, pp. 408–412.
Farina, M., Lavazza, A., 2023. ChatGPT in society: emerging issues. Frontiers in Artiﬁcial Intelligence 6, 1130913.
Farrokhnia, M., Banihashem, S.K., Noroozi, O., Wals, A., 2023. A SWOT analysis of ChatGPT: implications for educa-
tional practice and research. Innovations in Education and Teaching International 61, 3, 460–474.
Feduzi, A., Runde, J., 2014. Uncovering unknown unknowns: towards a Baconian approach to management decision-
making. Organizational Behavior and Human Decision Processes 124, 2, 268–283.
Fethi, M.D., Pasiouras, F., 2010. Assessing bank eﬃciency and performance with operational research and artiﬁcial
intelligence techniques: a survey. European Journal of Operational Research 204, 2, 189–198.
Fryer, L.K., Ainley, M., Thompson, A., Gibson, A., Sherlock, Z., 2017. Stimulating and sustaining interest in
a language course: an experimental comparison of Chatbot and Human task partners. Computers in Human
Behavior 75, 461–468.
Fryer, L.K., Nakao, K., Thompson, A., 2019. Chatbot learning partners: Connecting learning experiences, interest and
competence. Computers in human Behavior 93, 279–289.
Gabrielli, S., Rizzi, S., Bassi, G., Carbone, S., Maimone, R., Marchesoni, M., Forti, S., 2021. Engagement and eﬀective-
ness of a healthy-coping intervention via chatbot for university students during the COVID-19 pandemic: mixed
methods proof-of-concept study. JMIR mHealth and uHealth 9, 5, e27965.
Ghani, A., 2023. GPT zero is designed to recognize texts written by AI. Medium. Available at: https://
medium.datadriveninvestor.com/gpt-zero-is-designed-to-recognize-texts-written-by-ai-ab7ﬀ4d11fd6Ghiatau. Ac-
cessed: March 31, 2024.
Gupta, M., Akiri, C., Aryal, K., Parker E., Praharaj, L., 2023. From ChatGPT to ThreatGPT: impact of generative AI
in cybersecurity and privacy. IEEE Access 11, 80218–80245.
Geerling, W., Mateer, G.D., Wooten, J., Damodaran, N., 2023. ChatGPT has aced the test of understanding in college
economics: now what? The American Economist 68, 2, 05694345231169654.
Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B., Warde-Farley, D., Ozair, S., Courville, A., Bengio, Y., 2014. Gener-
ative adversarial nets. Advances in Neural Information Processing Systems, 27, December 8–13, Montreal, Quebec,
Canada.
Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B., Warde-Farley, D., Ozair, S., Courville, A., Bengio, Y., 2020. Gen-
erative adversarial networks. Communications of the ACM 63, 11, 139–144.
Gui, J., Sun, Z., Wen, Y., Tao, D., Ye, J., 2021. A review on generative adversarial networks: algorithms, theory, and
applications. IEEE Transactions on Knowledge and Data Engineering 35, 4, 3313–3332.
Han, J., Zhang, Z., Cummins, N., Schuller, B., 2019. Adversarial training in aﬀective computing and sentiment analysis:
Recent advances and perspectives. IEEE Computational Intelligence Magazine 14, 2, 68–81.
Haman, M., Skolník, M., 2023. Using ChatGPT to conduct a literature review. Accountability in Research.
Harshvardhan, G.M., Gourisaria, M.K., Pandey, M., Rautaray, S.S., 2020. A comprehensive survey and analysis of
generative models in machine learning. Computer Science Review 38, 100285.
Hayes, D., Symonds, J.E., Harwell, T.A., 2022. Preventing pollution: a scoping review of immersive learning environments
and gamiﬁed systems for children and young people. Journal of Research on Technology in Education 55, 6, 1–19.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 28

1278
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Heng, J.J., Teo, D.B., Tan, L.F., 2023. The impact of Chat Generative Pre-trained Transformer (ChatGPT) on medical
education. Postgraduate Medical Journal 99, 1176, 1125–1127.
Hoermann, S., McCabe, K.L., Milne, D.N., Calvo, R.A., 2017. Application of synchronous text-based dialogue systems
in mental health interventions: Systematic review. Journal of medical Internet research 19, 8, e267.
Huang, W., Hew, K.F., Fryer, L.K., 2022. Chatbots for language learning—are they really useful? A systematic review of
chatbot-supported language learning. Journal of Computer Assisted Learning 38, 1, 237–257.
Huang, R.S., Lu, K.J.Q., Meaney, C., Kemppainen, J., Punnett, A., Leung, F.H., 2023. Assessment of resident and AI
chatbot performance on the University of Toronto family medicine residency progress test: comparative study. JMIR
Medical Education 9, e50514.
Huallpa, J.J., 2023. Exploring the ethical considerations of using ChatGPT in university education. Periodicals of Engi-
neering and Natural Sciences 11, 4, 105–115.
Hosseini, M., Rasmussen, L.M., Resnik, D.B., 2023. Using AI to write scholarly publications. Accountability in Research.
Iskender, A., 2023. Holy or unholy? Interview with open AI’s ChatGPT. European Journal of Tourism Research 34, 3414–
3414.
Jacobsen, B.N., 2023. Machine learning and the politics of synthetic data. Big Data & Society 10, 1, 20539517221145372.
Jiao, W., Wang, W., Huang, J.T., Wang, X., Tu, Z., 2023. Is ChatGPT a good translator? A preliminary study. arXiv
preprint arXiv:2301.08745. Available at: https://wxjiao.github.io/downloads/tech_chatgpt_arxiv.pdf. Accessed:
April 5, 2024.
Juhi, A., Pipil, N., Santra, S., Mondal, S., Behera, J.K., Mondal, H., et al., 2023. The capability of ChatGPT in predicting
and explaining common drug-drug interactions. Cureus 15, 3, e36272.
Kalla, D., Kuraku, S., Samaah, F., 2023. Advantages, disadvantages and risks associated with ChatGPT and AI on
cybersecurity. Journal of Emerging Technologies and Innovative Research 10, 10, Available at SSRN: https://ssrn.
com/abstract=4619204
Kalyan, K.S., Rajasekharan, A., Sangeetha, S., 2021. Ammus: A survey of transformer-based pretrained models in natural
language processing. arXiv. 1–42. https://doi.org/10.48550/arXiv, 2108.
Kanbach, D.K., Heiduk, L., Blueher, G., Schreiter, M., Lahmann, A., 2024. The GenAI is out of the bottle: generative
artiﬁcial intelligence from a business model innovation perspective. Review of Managerial Science 18, 1189–1220.
Kang, Y., Cai, Z., Tan, C.W., Huang, Q., Liu, H., 2020. Natural language processing (NLP) in management research: A
literature review. Journal of Management Analytics 7, 2, 139–172.
Kamalov, F., Kamalov, F., Gurrib, I., 2023. New era of artiﬁcial intelligence in education: towards a sustainable multi-
faceted revolution. Sustainability 15, 16, 12451.
Kerlyl, A., Hall, P., Bull, S., 2006. Bringing chatbots into education: Towards natural language negotiation of open learner
models. In International conference on innovative techniques and applications of artiﬁcial intelligence, December 2006,
Springer London, London, pp. 179–192.
Kersting, K., Natarajan, S., Poole, D., 2011, August. Statistical relational AI: Logic, probability and computation. In
Proceedings of the 11th International Conference on Logic Programming and Nonmonotonic Reasoning (LPNMR’11),
pp. 1–9.
Kobara, Y.M., Akpan, I.J., 2023. Bibliometric performance and future relevance of virtual manufacturing technology in
the fourth industrial revolution. Systems 11, 10, 524.
Kocon, J., Cichecki, I., Kaszyca, O., Kochanek, M., Szydło, D., Baran, J., … Kazienko, P., 2023. ChatGPT: jack of all
trades, master of none. Information Fusion 99, 101861.
Kooli, C., 2023. Chatbots in education and research: a critical examination of ethical implications and solutions. Sustain-
ability 15, 7, 5614.
Kusal, S., Patil, S., Choudrie, J., Kotecha, K., Mishra, S., Abraham, A., 2022. AI-based conversational agents: a scoping
review from technologies to future directions. IEEE Access 10, 92337–92356.
Le, N.Q.K., Ho, Q.T., Nguyen, T.T.D., Ou, Y.Y., 2021. A transformer architecture based on BERT and 2D convolutional
neural network to identify DNA enhancers from sequence information, Brieﬁngs in Bioinformatics 22, 5, bbab005,
Lee, P., Bubeck, S., Petro, J., 2023. Beneﬁts, limits, and risks of GPT-4 as an AI chatbot for medicine. New England
Journal of Medicine 388, 13, 1233–1239.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 29

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1279
Lewis, B., Cai, K., Bullard, C., 2020. Adversarial training on SAR images. In Automatic Target Recognition, Vol. 11394.
SPIE, pp. 83–90.
Li, J., Chu, Y., Xu, J., 2023. Impression transference from AI to human: the impact of AI’s fairness on interpersonal
perception in AI-Mediated communication. International Journal of Human-Computer Studies 179, 103119.
Liu, M., Bao, X., Liu, J., Zhao, P., Shen, Y., 2021. Generating emotional response by conditional variational auto-encoder
in open-domain dialogue system. Neurocomputing 460, 106–116.
Lo, C.K., 2023. What is the impact of ChatGPT on education? A rapid review of the literature. Education Sciences 13, 4,
410.
Lucchi, N., 2023. ChatGPT: a case study on copyright challenges for generative artiﬁcial intelligence systems. European
Journal of Risk Regulation. https://doi.org/10.1017/err.2023.59.
Lund, B.D., Wang, T., Mannuru, N.R., Nie, B., Shimray, S., Wang, Z., 2023. ChatGPT and a new academic reality:
artiﬁcial Intelligence-written research papers and the ethics of the large language models in scholarly publishing.
Journal of the Association for Information Science and Technology 74, 5, 570–581.
Martín-Martín, A., Orduna-Malea, E., Thelwall, M., López-Cózar, E.D., 2018. Google Scholar, Web of Science, and
Scopus: A systematic comparison of citations in 252 subject categories. Journal of Informetrics 12, 4, 1160–1177.
Martinez, M.A.Q., Ramírez, A.F.A., Arias, S.T.C., Vazquez, M.Y.L., 2021. Teaching Brooks law based on fuzzy cognitive
maps and chatbots. In Ahram, T.Z., Karwowski, W., Kalra, J. (eds) Advances in Artiﬁcial Intelligence, Software and
Systems Engineering: Proceedings of the AHFE 2021 Virtual Conferences on Human Factors in Software and Systems
Engineering, Artiﬁcial Intelligence and Social Computing, and Energy, July 25–29, 2021. Springer, Cham, pp. 251–258.
Mane, H.Y., Doig, A.C., Gutierrez, F.X.M., Jasczynski, M., Yue, X., Srikanth, N.P., … Nguyen, Q.C., 2023. Practical
guidance for the development of Rosie, a health education question-and-answer chatbot for new mothers. Journal of
Public Health Management and Practice 29, 5, 663–670.
Mateos-Sanchez, M., Melo, A.C., Blanco, L.S., García, A.M.F., 2022. Chatbot, as educational and inclusive tool for
people with intellectual disabilities. Sustainability 14, 3, 1520.
Matsuura, S., Ishimura, R., 2017. Chatbot and dialogue demonstration with a humanoid robot in the lecture class.
In Antona, M., Stephanidis, C. (eds) Universal Access in Human–Computer Interaction. Human and Technological
Environments: 11th International Conference, UAHCI 2017, Held as Part of HCI International 2017, Vancouver, BC,
Canada, July 9–14, 2017, Proceedings, Part III 11. Springer, Cham, pp. 233–246.
Meera, S., Geerthik, S., 2022. Natural language processing. Artiﬁcial Intelligent Techniques for Wireless Communication
and Networking, pp.139–153. https://doi.org/10.1002/9781119821809.ch10
Mellor, M.A., 2023. Interview with ChatGPT. THE IRENAUT 1, 1, 152–164.
Merow, C., Serra-Diaz, J.M., Enquist, B.J., Wilson, A.M., 2023. AI chatbots can boost scientiﬁc coding. Nature Ecology
& Evolution 7, 7, 960–962.
Mondal, S., Das, S., Vrana, V.G., 2023. How to bell the cat? A theoretical review of generative artiﬁcial intelligence
towards digital disruption in all walks of life. Technologies 11, 2, 44.
Morrison, F.M.M., Rezaei, N., Arero, A.G., Graklanov, V., Iritsyan, S., Ivanovska, M., … Zavolodko, G., 2023. Main-
taining scientiﬁc integrity and high research standards against the backdrop of rising artiﬁcial intelligence use across
ﬁelds. Journal of Medical Artiﬁcial Intelligence 6, 1–14. https://doi.org/10.21037/jmai-23-63
Motoki, F., Pinho Neto, V., Rodrigues, V., 2024. More human than human: measuring ChatGPT political bias. Public
Choice 198, 3–23. https://doi.org/10.1007/s11127-023-01097-2
Miles, O., West, R., Nadarzynski, T., 2021. Health chatbots acceptability moderated by perceived stigma and severity: a
cross-sectional survey. Digital Health 7, 20552076211063012.
Nyholm, S., 2023. Artiﬁcial intelligence and human enhancement: can AI technologies make us more (artiﬁcially) intel-
ligent? Cambridge Quarterly of Healthcare Ethics 1–13.
Norris, M.E., Karasewich, T.A., Kenkel, H.K., 2023. Academic integrity and accommodations: the intersections of ethics
and ﬂexibility. In Eaton, S.A. (ed.) Handbook of Academic Integrity. Springer, Cham, pp. 249–268.
Oh, N., Choi, G.S., Lee, W.Y., 2023. ChatGPT goes to the operating room: evaluating GPT-4 performance and its poten-
tial in surgical education and training in the era of large language models. Annals of Surgical Treatment and Research
104, 5, 269.
Opara, E., Mfon-Ette Theresa, A., Aduke, T.C., 2023. ChatGPT for teaching, learning and research: prospects and
challenges. Global Academic Journal of Arts Humanity and Social Sciences 5, 2, 33–40.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 30

1280
I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
Padillah, R., 2024. Ghostwriting: a reﬂection of academic dishonesty in the artiﬁcial intelligence era. Journal of Public
Health 46, 1, e193–e194. https://doi.org/10.1093/pubmed/fdad169
Pathak, A., 2023. Exploring ChatGPT: An extensive examination of its background, applications, key challenges, bias,
ethics, limitations, and future prospects. pp. 1–36. http://doi.org/10.2139/ssrn.4499278.
Pomerol, J.C., 1997. Artiﬁcial intelligence and human decision making. European Journal of Operational Research 99, 1,
3–25.
Piccolo, S.R., Denny, P., Luxton-Reilly, A., Payne, S.H., Ridge, P.G., 2023. Evaluating a large language model’s ability
to solve programming exercises from an introductory bioinformatics course. PLOS Computational Biology 19, 9,
e1011511.
Pillai, R., Sivathanu, B., 2020. Adoption of AI-based chatbots for hospitality and tourism. International Journal of Con-
temporary Hospitality Management 32, 10, 3199–3226.
Pérez, J.Q., Daradoumis, T., Puig, J.M.M., 2020. Rediscovering the use of chatbots in education: A systematic literature
review. Computer Applications in Engineering Education 28, 6, 1549–1565.
Perkins, M., Roe, J., 2023. Decoding academic integrity policies: a corpus linguistics investigation of AI and other tech-
nological threats. Higher Education Policy.
Perkins, M., 2023. Academic integrity considerations of AI large language models in the post-pandemic era: ChatGPT
and beyond. Journal of University Teaching & Learning Practice 20, 2, 7.
Pizzi, G., Scarpi, D., Pantano, E., 2021. Artiﬁcial intelligence and the new forms of interaction: who has the control when
interacting with a chatbot? Journal of Business Research 129, 878–890.
Potts, C., Lindström, F., Bond, R., Mulvenna, M., Booth, F., Ennis, E., …, O’Neill, S., 2023. A multilingual digital
mental health and well-being Chatbot (ChatPal): pre-post multicenter intervention study. Journal of Medical Internet
Research 25, e43051.
Raman, R., 2023. Transparency in research: an analysis of ChatGPT usage acknowledgment by authors across disciplines
and geographies. Accountability in Research.
Rapp, A., Curti, L., Boldi, A., 2021. The human side of human-chatbot interaction: A systematic literature re-
view of ten years of research on text-based chatbots. International Journal of Human-Computer Studies 151,
102630.
Rasheed, H.A., Zenkert, J., Weber, C., Fathi, M., 2019. Conversational chatbot system for student support in adminis-
trative exam information. ICERI2019 Proceedings, November 11–13, Seville, Spain, pp. 8294–8301.
Rawas, S., 2024. ChatGPT: empowering lifelong learning in the digital age of higher education. Education and Information
Technologies 29, 6895–6908.
Ray, P.P., 2023. ChatGPT: A comprehensive review on background, applications, key challenges, bias, ethics, limitations
and future scope. Internet of Things and Cyber-Physical Systems 3, 121–154. https://doi.org/10.1016/j.iotcps.2023.
04.003
Rozado, D., 2023. The political biases of ChatGPT. Social Sciences 12, 3, 148.
Saxena, D., Cao, J., 2021. Generative adversarial networks (GANs) challenges, solutions, and future directions. ACM
Computing Surveys 54, 3, 1–42.
Schuetzler, R.M., Grimes, G.M., Scott Giboney, J., 2020. The impact of chatbot conversational skill on engagement and
perceived humanness. Journal of Management Information Systems 37, 3, 875–900.
Sebastian, G., 2023. Privacy and data protection in ChatGPT and other AI Chatbots: strategies for securing
user information. International Journal of Security and Privacy in Pervasive Computing (IJSPPC) 15, 1, 1–14.
Smutny, P., Schreiberova, P., 2020. Chatbots for learning: A review of educational chatbots for the Facebook Messenger.
Computers & Education 151, 103862.
Sheth, A., Yip, H.Y., Shekarpour, S., 2019. Extending patient-chatbot experience with internet-of-things and background
knowledge: case studies with healthcare applications. IEEE Intelligent Systems 34, 4, 24–30.
Shum, H.Y., He, X.D., Li, D., 2018. From Eliza to XiaoIce: challenges and opportunities with social chatbots. Frontiers
of Information Technology & Electronic Engineering 19, 10–26.
Shumanov, M., Johnson, L., 2021. Making conversations with chatbots more personalized. Computers in Human Behav-
ior 117, 106627.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

## Page 31

I. J. Akpan et al. / Intl. Trans. in Op. Res. 32 (2025) 1251–1281
1281
Song, D., Oh, E.Y., Rice, M., 2017. Interacting with a conversational agent system for educational purposes in online
courses. 2017 10th International Conference on Human System Interactions (HSI), July 17–19, Ulsan, South Korea,
pp. 78–82.
Sok, S., Heng, K., 2023. ChatGPT for education and research: A review of beneﬁts and risks. Cambodian Journal of
Educational Research 3, 1, 110–121.
Stap, D., Araabi, A., 2023. ChatGPT is not a good indigenous translator. In Proceedings of the Workshop on Natural
Language Processing for Indigenous Languages of the Americas (AmericasNLP), pp. 163–167. 10.18653/v1/2023.
americasnlp-1.17
Stokel-Walker, C., Van Noorden, R., 2023. What ChatGPT and generative AI mean for science. Nature 614, 7947, 214–
216.
Sullivan, M., Kelly, A., McLaughlan, P., 2023. ChatGPT in higher education: considerations for academic integrity and
student learning. Journal of Applied Learning & Teaching 6, 1, 1–10.
Van Eck, N., Waltman, L., 2010. Software survey: VOSviewer, a computer program for bibliometric mapping. sciento-
metrics 84, 2, 523–538. https://doi.org/10.1007/s11192-009-0146-3
Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, Ł., Polosukhin, I., 2017. Attention
is all you need. Advances in neural information processing systems 30.
Wan, J., Tang, S., Hua, Q., Li, D., Liu, C., Lloret, J., 2017. Context-aware cloud robotics for material handling in cognitive
industrial Internet of Things. IEEE Internet of Things Journal 5, 4, 2272–2281.
Wang, M., Chen, Y., 2023. Research on the future vision of the intelligent integration of ChatGPT and online education.
Advances in Educational Technology and Psychology 7, 2, 128–134.
Wienrich, C., Latoschik, M.E., 2021. Extended artiﬁcial intelligence: new prospects of human-AI interaction research.
Frontiers in Virtual Reality 2, 686783.
Wu, X., Duan, R., Ni, J., 2024. Unveiling security, privacy, and ethical concerns of ChatGPT. Journal of Information and
Intelligence 2, 2, 102–115. https://doi.org/10.1016/j.jiixd.2023.10.007
Xu, J., Croft, W.B., 1998. Corpus-based stemming using cooccurrence of word variants. ACM Transactions on Informa-
tion Systems (TOIS) 16, 1, 61–81.
Xygi, E., Andriopoulos, A.D., Koutsomitropoulos, D.A., 2023. Question answering chatbots for biomedical research
using transformers. 2023 International Conference on Artiﬁcial Intelligence in Information and Communication
(ICAIIC), February 20–23, Bali, Indonesia, pp. 025–029.
Yilmaz, R., Yilmaz, F.G.K., 2023. Augmented intelligence in programming learning: examining student views on the use
of ChatGPT for programming learning. Computers in Human Behavior: Artiﬁcial Humans 1, 2, 100005.
Yu, D., Xu, Z., Pedrycz, W., Wang, W., 2017. Information Sciences 1968–2016: a retrospective analysis with text mining
and bibliometric. Information Sciences 418, 619–634.
Zamﬁroiu, A., Vasile, D., Savu, D., 2023. ChatGPT–A systematic review of published research papers. Informatica Eco-
nomica 27, 1, 5–16. DOI: 10.24818/issn14531305/27.1.2023.01
Zeng, J., Zhang, S., 2007. Variable space hidden Markov model for topic detection and analysis. Knowledge-Based Systems
20, 7, 607–613.
Zhang, C., Li, G., Hashimoto, H., Zhang, Z., 2022. Digital transformation (DX) for skill learners: the design methodol-
ogy and implementation of educational chatbot using knowledge connection and emotional expression. 2022 IEEE
Global Engineering Education Conference (EDUCON), March 28–31, Tunis, Tunisia, pp. 998–1003.
Zhang, B., Zhu, J., Su, H., 2023. Toward the third generation artiﬁcial intelligence. Science China Information Sciences
66, 2, 121101.
Zhu, S., Yu, T., Xu, T., Chen, H., Dustdar, S., Gigan, S., Pan, Y., 2023. Intelligent computing: the latest advances,
challenges, and future. Intelligent Computing 2, 0006.
© 2024 The Author(s).
International Transactions in Operational Research published by John Wiley & Sons Ltd on behalf of International Federation
of Operational Research Societies.
 14753995, 2025, 3, Downloaded from https://onlinelibrary.wiley.com/doi/10.1111/itor.13522 by Readcube-Labtiva, Wiley Online Library on [24/09/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License
