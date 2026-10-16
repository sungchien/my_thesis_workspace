_Journal of the American Medical Informatics Association_ , 2025, **32(6)** , 1071–1086 https://doi.org/10.1093/jamia/ocaf063 Advance access publication 7 May 2025 **Review** 

## Review 

# **The emergence of large language models as tools in literature reviews: a large language model-assisted systematic review** 

**Dmitry Scherbakov , PhD**<sup>**1**</sup> **, Nina Hubig, PhD**<sup>**1,2**</sup> **, Vinita Jansari, PhD**<sup>**3**</sup> **, Alexander Bakumenko, MSc**<sup>**3**</sup> **, Leslie A. Lenert , MD, MS**<sup>�</sup><sup>**,1**</sup> 

1Biomedical Informatics Center, Department of Public Health Sciences, Medical University of South Carolina (MUSC), Charleston, SC 29403, United States,<sup>2</sup> Interdisciplinary Transformation University, OG 2 A-4040 Linz, Austria,<sup>3</sup> School of Computing, Clemson University, Charleston, SC 29634, United States 

�Corresponding author: Leslie A. Lenert, MD, MS, Biomedical Informatics Center, Department of Public Health Sciences, Medical University of South Carolina (MUSC), 22 WestEdge Street, Suite 200, Room WG213, Charleston, SC 29403, United States (lenert@musc.edu) D. Scherbakov and N. Hubig contributed equally to this work. 

#### **Abstract** 

**Objectives:** This study aims to summarize the usage of large language models (LLMs) in the process of creating a scientific review by looking at the methodological papers that describe the use of LLMs in review automation and the review papers that mention they were made with the support of LLMs. 

**Materials and Methods:** The search was conducted in June 2024 in PubMed, Scopus, Dimensions, and Google Scholar by human reviewers. Screening and extraction process took place in Covidence with the help of LLM add-on based on the OpenAI GPT-4o model. ChatGPT and Scite.ai were used in cleaning the data, generating the code for figures, and drafting the manuscript. 

**Results:** Of the 3788 articles retrieved, 172 studies were deemed eligible for the final review. ChatGPT and GPT-based LLM emerged as the most dominant architecture for review automation (n ¼ 126, 73.2%). A significant number of review automation projects were found, but only a limited number of papers (n ¼ 26, 15.1%) were actual reviews that acknowledged LLM usage. Most citations focused on the automation of a particular stage of review, such as Searching for publications (n ¼ 60, 34.9%) and Data extraction (n ¼ 54, 31.4%). When comparing the pooled performance of GPT-based and BERT-based models, the former was better in data extraction with a mean precision of 83.0% (SD ¼ 10.4) and a recall of 86.0% (SD ¼ 9.8). 

**Discussion and Conclusion:** Our LLM-assisted systematic review revealed a significant number of research projects related to review automation using LLMs. Despite limitations, such as lower accuracy of extraction for numeric data, we anticipate that LLMs will soon change the way scientific reviews are conducted. 

**Key words:** large language models; review automation; systematic review; scoping review; Covidence. 

### **Introduction** 

The abundance of scientific information available can be overwhelming, posing a challenge for researchers to navigate relevant data. Consequently, the number of scoping and systematic reviews helping scientists synthesize the evidence has increased significantly over the years. Toh and Lee noted an exponential rise in the number of scoping reviews, with 2665 published in 2020 alone, compared with fewer than 10 reviews published annually before 2009.<sup>1</sup> The same trend is observed in systematic reviews and meta-analyses. For example, in cardiology, over 2400 meta-analyses were published in 2019, quadrupling the number reported in 2012.<sup>2</sup> 

The completion of a review requires substantial resources<sup>3</sup> ; furthermore, there is often unpredictable uncertainty in the amount of resources required.<sup>4</sup> The time to complete a single systematic review varies, but authors typically give estimates 

in months and even years.<sup>5</sup> Screening automation platforms, such as Covidence,<sup>6</sup> facilitate systematic and scoping reviews by streamlining established guidelines and checklists, such as the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) and Population, Intervention, Comparison, and Outcome (PICO) to ensure transparency and rigor in the review process.<sup>7</sup> The use of such platforms may reduce the time needed to complete reviews by providing tools that automate key tasks, such as removing duplicate references and generating flow charts of the screening process, visual extraction designers, and workflows for several independent reviewers. 

Although, for example, Covidence includes features to reduce the time to complete screening, such as key term highlighting and embedded natural language processing (NLP) algorithm,<sup>8</sup> it primarily organizes the significant manual work 

**Received:** February 12, 2025; **Revised:** April 2, 2025; **Editorial Decision:** April 6, 2025; **Accepted:** April 11, 2025 © The Author(s) 2025. Published by Oxford University Press on behalf of the American Medical Informatics Association. 

> This is an Open Access article distributed under the terms of the Creative Commons Attribution-NonCommercial License (https://creativecommons.org/licenses/ by-nc/4.0/), which permits non-commercial re-use, distribution, and reproduction in any medium, provided the original work is properly cited. For commercial re-use, please contact reprints@oup.com for reprints and translation rights for reprints. All other permissions can be obtained through our RightsLink service via the Permissions link on the article page on our site—for further information please contact journals.permissions@oup.com. 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**1072** 

that is still needed from human reviewers, such as screening and extraction. Each of these steps typically involves 2 independent analysts, with a third optional human expert supervising the process and resolving the disagreements. 

Even with 2 reviewers resolving disagreements through discussion, as many as 3% of relevant citations are missed, and if only a single reviewer is used (for example, in rapid reviews), as many as 13% of relevant publications can be missed.<sup>9</sup> The relatively weak performance of humans in screening relevant articles has led some investigators to develop natural language processing tools<sup>10–13</sup> to automate screening. A recent statement by the National Institute for Health and Care Excellence (NICE) highlights the potential and accompanying risks of artificial intelligence (AI) in the systematic review process automation.<sup>14</sup> Large language models (LLMs) have recently emerged as some of the most powerful NLP tools across different ranges of tasks,<sup>15–17</sup> which are reviewed in this publication. 

While LLMs signify a notable advancement, earlier methodologies rooted in machine learning (ML) and natural language processing (NLP) laid the groundwork for assisted reviewing and annotation.<sup>18</sup> Prior methods to automate systematic reviews primarily focused on text classification and data extraction, aiming to decrease manual review burden and improve review efficiency.<sup>10,19</sup> 

In title and abstract screening, ML techniques such as Support Vector Machines (SVM), Naive Bayes, and Logistic Regression trained on human-labeled data were prevalent, with tools such as Abstrackr and EPPI-Reviewer demonstrating workload reductions of approximately 40-50% while maintaining high recall (eg, 95% or higher).<sup>20</sup> Some studies indicated potential workload reductions up to 88-98% when using text mining as a second screener.<sup>21</sup> These tools typically prioritized citations by relevance probability, enabling reviewers to efficiently manage screening tasks by assessing highly relevant citations first. Active learning, a key approach, involved the machine learning from reviewer decisions on a subset of citations, strategically selecting the most informative citations for subsequent review, thus enhancing classifier accuracy with less human effort. Crowdsourcing, notably via platforms such as Cochrane Crowd, also contributed to eligibility assessment automation.<sup>22</sup> 

For data extraction, earlier approaches relied extensively on rule-based systems, such as MedEx, which extracted specific clinical data from texts with reasonable accuracy.<sup>10,18</sup> Machine learning methods were explored but faced constraints, including limited availability of annotated datasets for training and validation.<sup>19,23</sup> For instance, RobotReviewer achieved automated risk of bias assessment with accuracy close to human performance, effectively identifying supporting textual evidence for bias judgments.<sup>23</sup> 

Pre-LLM literature search strategies employed predominantly optimized Boolean queries, with emerging text mining approaches reducing manual screening workloads by approximately 30-70%, though sometimes at the cost of a 5% recall loss.<sup>21</sup> However, early text mining methods required considerable setup time, specialized technical expertise, and extensive collaboration or training for research teams.<sup>21</sup> Machine learning-based review automation systems faced significant dependence on high-quality labeled datasets, necessitating substantial manual annotation efforts, complicated further by limited public availability of clinical data due to privacy regulations like HIPAA.<sup>10,18,22,23</sup> Additionally, these systems 

exhibited poor transferability, with models specifically tailored to individual systematic reviews, leading to repeated resource-intensive training processes for each new project.<sup>10,21,22</sup> Rule-based systems, despite interpretability benefits, also lacked generalizability due to reliance on handcrafted, domain-specific rules developed collaboratively by experts and physicians.<sup>18</sup> Furthermore, systematic bias, particularly automation bias—where reliance on automated systems could lead to overlooked errors—posed an ongoing challenge to their adoption.<sup>24</sup> Thus, while pre-LLM text mining approaches showed potential for automating systematic review processes, their adoption was hindered by extensive initial investments, labeled data dependencies, limited model portability, systematic biases, and requisite domain-specific expertise.<sup>10,18,21,24</sup> These challenges underscored the advantages offered by advancements such as LLMs. 

In summary, previous efforts leveraging NLP and ML in systematic review processes achieved significant efficiencies in screening and extraction stages, though adoption was constrained by concerns about bias, limited annotated datasets, and accuracy in highly specific tasks. LLMs have since qualitatively expanded these capabilities, building upon foundational work done by earlier NLP and ML systems. 

In this systematic review, we evaluated the use of LLMs to assist with several components of the review process. The review aims to (1) summarize the current state-of-the-art research projects using LLMs to automate the review process, (2) look at the range of review types and review stages that are being automated, and (3) assess the performance of LLMs used for automation. This review aims to cover both, the review papers created with various degrees of LLM support, and methodological papers describing review automation with LLMs. As detailed below, we used LLM to assist with several key aspects of our review. 

### **Methods** 

The study's research plan was formulated by the author team and the review was registered in the Open Science Framework (OSF) database.<sup>25</sup> The results are reported using the checklist provided by the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA 2020, checklist is provided in Supplementary File S2).<sup>26</sup> 

We decided that to be included in the review, citations had to be either reviews created with LLMs (and LLM usage was disclosed by authors) or methodological papers centered around the usage of LLMs in the automation of different phases of a systematic review. Only English-language journal publications, including conference abstracts and review publications that used LLMs in their creation, were considered. 

Publications were excluded if they: 

- Did not use some kind of LLM (eg, ChatGPT, Mistral, 

- GPT-3.5, and BERT); 

- Did not describe the automation of any stage of the review process; 

- The paper was a review article itself that did not use LLM 

- to conduct the review; 

- The full text of the article could not be retrieved or was not published in English. 

The initial search was conducted by a human reviewer (D. S.) in June 2024 using title and abstract fields in PubMed, 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1073** 

**Table 1.** Search strategy. 

((“large language models” OR “large language model” OR “LLM” OR “LLMs” OR “ChatGPT” OR “GPT-3” OR “GPT-4” OR “LLaMA” OR “Mistral” OR “Mixtral” OR “BARD” OR “BERT” OR “Claude” OR “PaLM” OR “Gemini” OR “Copilot”) AND (“systematic review<sup>�</sup> ” OR “scoping review<sup>�</sup> ” OR “literature review<sup>�</sup> ” OR “narrative review<sup>�</sup> ” OR “umbrella review<sup>�</sup> ” OR “rapid review<sup>�</sup> ” OR “integrative review<sup>�</sup> ” OR “evidence synthesis” OR “meta-analysis”)) 

Scopus, and Dimensions<sup>27</sup> databases and with default filters in Google Scholar. All publications were searched from the time of inception. Table 1 presents the search strategy for the databases. 

All citations were then uploaded to Covidence. Covidence was used as a review protocol to track the progress of the study. The screening and extraction process took place in Covidence with the help of the LLM plugin for Covidence that our team developed. This plugin is used during the screening and extraction phases. The process of using the LLM plugin for screening and extraction is shown in Figure 1. 

The developed add-on works by interacting with the Covidence platform programmatically via an intermediary software solution that was created in Python and R. The solution passes content between Covidence and the LLM OpenAI GPT-4o model provided by Microsoft Azure cloud service.<sup>28</sup> Once the LLM generates the response, a script automates actions in Covidence, such as clicking the Include/Exclude buttons or leaving notes. 

The review process involved 3 stages that were automated by the Covidence add-on: abstract screening, full-text screening, and extraction. In each stage, 2 human reviewers were calibrated by screening a sample to refine the inclusion criteria and extraction categories. They then created and tested prompts for the LLM. LLM inference was programmed to run inference 3 times to determine the final decision (eg, “include” or “exclude”) based on the majority vote. Three prompts per phase are detailed in Table S1. 

For the screening phases, a human-LLM consensus was reached through the process of using 2 human reviewers who first agreed and reached a human consensus on the subset of 100 abstracts (30 full-texts for the full-text screening phase), and then by comparing the results of their consensus against LLM votes, establishing a new human-LLM consensus (for instance, LLM can reveal false positives or false negatives in human consensus). LLM extraction precision was measured by a single human reviewer, and for categories with low precision ( _<_ 80%), a manual reviewer was assigned to validate and correct LLM outputs. Benchmarks are provided in Tables S2-S4. 

The data charting form for extraction was designed by human experts (D.S., V.J., A.B., L.L., and N.H.) and adopted into the LLM prompt to collect the following primary information: 

- Author, year, title; 

- Country and/or US state of the study; 

- What types of reviews were automated; 

- Stage of review automated in the research project; 

- LLM type used; 

- Performance metrics reported by authors during each stage of the review. In particular, accuracy, precision, recall, specificity, and F1 were extracted; if other metrics were used instead, they were grouped under the “Other metrics” category; if no metrics were reported, a “Not mentioned/qualitative” value was assigned. 

- Number of samples (full-texts or abstracts) that authors used to compute their performance metrics; 

- Brief information on how performance metrics were calculated; 

- Brief information on reported timesaving; 

- What was the general opinion of the study team on the usage of LLMs in review automation (positive, negative, or mixed) with a citation to support this viewpoint; 

- Sources of the funding of the research project (public, private, mixed, or unknown); 

- Is the paper an actual review that used LLMs or a methods paper? 

Due to the diverse nature of publications and study designs, bias and quality assessment were not performed. 

An LLM tool by Google NotebookLM (version from August 2024),<sup>29</sup> along with a manual review (D.S., V.J., and A.B.), was used to cross-check the extraction results for the fields where the precision of extraction was low ( _<_ 0.8) during the benchmark. ChatGPT (4o model)<sup>30</sup> was used to clean the extraction data: the case was formatted, duplicates that were not identified automatically were removed, and similar entries were renamed to a common name. The data were manually fed into the chat window by a human reviewer (D. S.). Scite.ai (version from August 2024)<sup>31</sup> was used to draft parts of the introduction and discussion sections, whereas ChatGPT was used to draft the abstract and results section of this review by generating R code snippets to produce Figures 3-5. Frequency count was the main method to synthesize the results, and column plots were used to present the frequencies. A map figure was used to synthesize location data. To compare performance metrics, boxplots were used to display the median, interquartile range (IQR), whiskers (within 1.5 × IQR), and outliers (outside 1.5 × IQR) of the most frequently mentioned model types. However, mean and standard deviation were used when comparing and reporting performance metrics. Only studies reporting the metrics we specified in the extraction form were used in the comparison. Studies with other numeric metrics or qualitative metrics were not compared. 

ChatGPT was used to draft the text of the results section, which was then corrected by our team where needed. As a result, approximately 40% of the Introduction, 90% of the Results, and 30% of the Discussion section were generated by different types of LLMs. Human experts edited and verified the final LLM-generated draft of the manuscript. 

Additionally, we report the time savings and the computational costs in Supplementary File S1. We used our time measurements and reference data from experienced reviewers to calculate the time savings.<sup>32</sup> 

### **Results** 

Figure 2 outlines the PRISMA article selection process for this study. Initially, 3788 studies were identified across several databases: PubMed (n ¼ 2174), Scopus (n ¼ 1207), 

**1074** _Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**Figure 1.** LLM workflow added into Covidence for screening and extraction. 

Dimensions (n ¼ 356), and Google Scholar (n ¼ 48), along with 3 additional studies from citation searching. Following the removal of 447 duplicates (1 manually and 446 by Covidence), 3341 studies remained for the screening phase. 

During the title and abstract screening process, 3041 studies were excluded, leaving 300 studies for retrieval and fulltext eligibility assessment. Out of these 300 studies, 128 were excluded for various reasons, with the most common being “The paper does not describe the automation of any stage of the review process” (n ¼ 88). A total of 172 studies were included in the final review. 

Figure 3 shows the geographic distribution of studies across 43 countries. Most citations are from the United States (n ¼ 60, 34.9%), followed by Australia (n ¼ 14, 8.14%), the United Kingdom and China (n ¼ 13, 7.6%), and Germany (n ¼ 11, 6.4%). Other notable contributors include Canada (n ¼ 7, 4.1%) and India (n ¼ 6, 3.5%). Austria, Ireland, Italy, the Netherlands, and South Korea each contributed 4 studies (2.3%), while countries like New Zealand, France, Japan, and others provided 3 (1.7%). The rest contributed 1-2 studies. 

In the United States, 47 studies had state-level data. Tennessee, New York, and Massachusetts led with 5 citations each (10.6%), followed by California (n ¼ 4, 8.5%). North Carolina and Ohio contributed 3 studies (6.4%), while several other states provided 2 (4.3%) or 1 (2.1%) citations. 

Figure 4A and Table 2 show the types of reviews discussed in automation papers. The most frequently mentioned type is “Systematic Review” (n ¼ 118, 68.6%), followed by “Literature/Narrative Review” (n ¼ 37, 21.5%) and “Meta- 

Analysis” (n ¼ 19, 11.0%). The remaining categories include “Scoping Review” (n ¼ 8, 4.7%), “Other/Non-specific” (n ¼ 14, 8.1%), and “Rapid Review” (n ¼ 6, 3.5%). “Umbrella Review” has a smaller representation with 2 mentions (1.2%). 

Figure 4B and Table 2 illustrate the stages of review discussed in automation papers. The most frequently mentioned stage is “Searching for publications” (n ¼ 60, 34.9%), followed by “Data extraction” (n ¼ 54, 31.4%) and “Evidence synthesis/summarization” (n ¼ 32, 18.6%). Other categories with notable mentions include “Title and abstract screening” (n ¼ 43, 25.0%), “Drafting a publication” (n ¼ 22, 12.8%), “Full-text screening” (n ¼ 14, 8.1%), “Quality and bias assessment” (n ¼ 12, 7.0%), “Publication classification” (n ¼ 10, 5.8%), “Other stages” (n ¼ 6, 3.5%), and “Code and plots generation” (n ¼ 4, 2.3%). 

The most frequently mentioned AI model is GPT/ ChatGPT, with 126 occurrences (73.3%), showing its widespread use (Figure 5). BERT-based models are also notable with 32 mentions (18.6%). LLaMA/Alpaca models have 8 mentions (4.7%), followed by Google Bard/Gemini with 5 (2.9%) and Claude models with 7 (4.1%). Other models like BART (n ¼ 3, 1.7%) and Mistral (n ¼ 4, 2.3%) are less frequent. Several models, including Bing and XLNet, have 2 mentions each (1.2%), while many others are mentioned just once (0.6%). 

Of the 172 citations, 79 (45.9%) reported common metrics like Accuracy, Precision/Recall, and F1, while 36 (20.9%) used less common metrics, such as G-score and Jaccard similarity. The remaining 57 publications (33.1%) relied on 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1075** 

**Figure 2.** Flow diagram of the systematic review process. 

qualitative assessments. Figure 6 shows the performance metrics for GPT- and BERT-based models. Based on the comparison of mean values across reviewed papers, GPT models had lower accuracy in title/abstract screening (M ¼ 77.34, SD ¼ 13.06) compared to BERT models (M ¼ 80.87, SD ¼ 11.81). However, GPT models performed better in data extraction, with precision (M ¼ 83.07, SD ¼ 10.43) and recall (M ¼ 85.99, SD ¼ 9.82), while BERT models had lower precision (M ¼ 61.06, SD ¼ 31.26) and similar recall (M ¼ 80.03, SD ¼ 10.09). In title/abstract screening, BERT models had higher precision (M ¼ 65.6, SD ¼ 17.65) but lower recall (M ¼ 72.93, SD ¼ 23.95) than GPT models (precision M ¼ 63.2, SD ¼ 24.34; recall M ¼ 80.42, SD ¼ 23.31). 

The majority of the reviewed publications were papers describing how LLM could be used to automate a certain 

phase of the review (n ¼ 146, 84.9%). Only 26 (15.1%) papers were actual reviews conducted with some help from LLM tools. Most authors were positive about the usage of LLMs in reviews (n ¼ 120, 69.8%), with 43 citations (25.0%) containing mixed or cautious views on LLM usage. Only 9 (5.2%) study teams had negative experiences with LLM usage. More than half of the studies had public funding reported (n ¼ 97, 56.4%). 

Table S5 in presents the complete extraction table with all extracted categories across 172 citations. 

### **Discussion** 

Our LLM-assisted systematic review revealed a significant number of research projects related to review automation 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**Figure 3.** (A) Publications by country of origin. (B) Publications by state in the United States. 

**Figure 4.** (A) Types of automated review. (B) Which stages of review are automated in the paper. 

with LLM. Despite finding a significant number of projects using LLMs to automate some stages of the review process, only a few papers focused on the full cycle of review automation.<sup>53,54</sup> There might be perceived publication barriers; for 

example, journals have recently started to ask about LLMgenerated content, although we do not have information on whether this leads to changes in the reviewing process. A growing number of LLM-generated papers will probably 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1077** 

**Table 2.** Summary table of reviewed citations. 

|**Citations**|**Review stage**|**M/R**|**LLM**|**Review**|
|---|---|---|---|---|
|Agarwal, 2024<sup>33</sup>; Anghelescu, 2023<sup>34</sup>; Ber-<br>senev, 2024<sup>35</sup>; Dossantos, 2023<sup>36</sup>; Jenko,<br>2024<sup>37</sup>; Khlaif, 2023<sup>38</sup>; Li, 2024<sup>39</sup>; Liv-<br> <sup>40</sup> <sup>41</sup>|Drafting|M|GPT|Sys., N, Umbrella,<br>Other, M|
|berber, 2023; Lozano, 2024; Najafali,<br>2023<sup>42</sup>; Semrl, 2023<sup>43</sup>; Teperikidis,<br>2024<sup>44</sup>; Wang, 2024<sup>45</sup>; Wu, 2023<sup>46</sup>; Yun,<br>2023<sup>47</sup>; Zhao, 2024<sup>48</sup>|||||
|<br>Yun, 2023<sup>47</sup><br> <sup>49</sup> � <sup>50</sup>|Drafting<br>|M<br>|Other<br>|Sys.<br>|
|Huang, 2023; Lamovsek, 2023; Liu,<br>2023<sup>51</sup>; Pedroso-Roussado, 2023<sup>52</sup>; Scho-<br>2023<sup>53</sup>Tikidi 2023<sup>54</sup>|Drafting|R|GPT|Sys., Umbrella, Other, N|
|pow,; epers,<br>Ahmed, 2023<sup>55</sup>; Marshalova, 2023<sup>56</sup>;<br>|Extraction|M|BERT|Other, Scop., Sys., M, N|
|Mutinda, 2022<sup>57</sup>; Panayi, 2023<sup>58</sup>; Scells,<br>2023<sup>59</sup>; Shinde, 2022<sup>60</sup>; Wang, 2022<sup>61</sup>;<br>Whitton 2023<sup>62</sup>; Yazi 2021<sup>63</sup>|||||
|,,<br>Oami, 2024<sup>64</sup>; Prasad, 2024<sup>65</sup>; Ye, 2024<sup>66</sup><br>|Extraction|M|Bard/Gemini|Sys., N|
|Gartlehner, 2024<sup>67</sup>; Oami, 2024<sup>64</sup><br>|Extraction|M|Claude|Sys.|
|Ahmed, 2023<sup>55</sup>; Aronson, 2023<sup>68</sup>; Flaherty,<br><sup>69</sup> <sup>70</sup> <sup>71</sup>|Extraction|M|GPT|Sys., M, Other,<br>|
|2024; Gue, 2024; Kartchner, 2023;<br>Khraisha, 2024<sup>72</sup>; Kılıc¸, 2023<sup>73</sup>; Lozano,<br>2024<sup>41</sup>; Mahmoudi, 2024<sup>74</sup>; Mahuli,<br>2023<sup>75</sup>; Miao, 2023<sup>76</sup>; Oami, 2024<sup>64</sup>;<br>Prasad, 2024<sup>65</sup>; Reason, 2024<sup>77</sup>; Schmidt,<br>2024<sup>78</sup>; Serajeh, 2024<sup>79</sup>; Shah-Moham-<br>madi, 2024<sup>80</sup>; Susnjak, 2023<sup>81</sup>; Susnjak,<br>2024<sup>82</sup>; Tang, 2024<sup>83</sup>; Tao, 2024<sup>84</sup>;<br> <sup>44</sup> <sup>85</sup>||||N, Umbrella|
|Teperikidis, 2024; Tovar, 2023; Uit-<br>tenhove 2024<sup>86</sup>Urrutia 2023<sup>87</sup>Wan|||||
|,; ,; g,<br>2024<sup>88</sup>; Yun, 2024<sup>89</sup>; Zamani, 2024<sup>90</sup>;<br>Zhao 2024<sup>48</sup>|||||
|,<br>Ghosh, 2024<sup>91</sup>; Serajeh, 2024<sup>79</sup>; Tovar,<br>2023<sup>85</sup>; Yun, 2024<sup>89</sup>|Extraction|M|Llama|M, Other, N, Sys.|
|<br>Susnjak, 2024<sup>82</sup>; Tsai, 2024<sup>92</sup>; Yun, 2024<sup>89</sup><br> <sup>93</sup> <sup>94</sup> <sup>95</sup>|Extraction<br>|M<br>|Mistral<br>i|Sys., M<br>|
|Hossain, 2024; Jain, 2024; Sami, 2024<br>Grokhowsky 2023<sup>96</sup>; Yun 2024<sup>89</sup>|Extraction<br>Extraction|M<br>M|Non-specific<br>Other|Sys., N<br>M R|
|,,<br>Sun, 2024<sup>97</sup>; White, 2023<sup>98</sup><br>|Extraction|R|Claude|,<br>Sys.|
|Janes, 2022<sup>99</sup>; Liu, 2023<sup>51</sup>; Noe-Steinm€uller,<br>|Extraction|R|GPT|Sys., Umbrella, Other|
|2024<sup>100</sup>; Pattyn, 2023<sup>101</sup>; Schopow,<br>2023<sup>53</sup>; Teperikidis, 2023<sup>54</sup>|||||
|<br>Beheshti, 2023<sup>102</sup>; Sun, 2024<sup>97</sup><br>Abl<sup>103</sup> <sup>104</sup>|Extraction<br>ll|R<br>|Other<br>T|Sys.<br>|
|maavanan, 2020; Martenot, 2022<br>Ye, 2024<sup>66</sup>|Fu-text<br>Full-text|M<br>M|BER<br>Bard/Gemini|M, Sys., N<br>N, Sys.|
|<br>Aronson, 2023<sup>68</sup>; Khraisha, 2024<sup>72</sup>; Lozano,<br>2024<sup>41</sup>; Susnjak, 2023<sup>81</sup>|Full-text|M|GPT|<br>Sys., Other|
|<br>Tsai, 2024<sup>92</sup>|Full-text|M|Mistral|Sys.|
|<br>Hossain, 2024<sup>93</sup>; Sami, 2024<sup>95</sup><br>Guo, 2023<sup>105</sup>|Full-text<br>Full-text|M<br>M|Non-specific<br>Other|Sys.<br>Sys.|
|<br>Liu 2023<sup>51</sup>Schoow 2023<sup>53</sup>Teerikidis|Full-text|R|GPT|Ss Umbrella Other|
|,; p,; p,<br>2023<sup>54</sup>||||y., ,|
|Scells, 2023<sup>59</sup>|Other|M|BERT|Sys.|
|<br>Atkinson, 2023<sup>106</sup>; Demir, 2024<sup>107</sup>; Giunti,<br>|Other|M|GPT|Other, M, Sys., N|
|2024<sup>108</sup>; Kılıc¸, 2023<sup>73</sup>; Najafali, 2023<sup>42</sup>;<br>Qreshi 2023<sup>109</sup>Whan 2024<sup>110</sup>Zhao|||||
|u,; g,; ,<br>2024<sup>48</sup>|||||
|Abd-Alrazaq, 2024<sup>111</sup>|Other|R|BERT|Other|
|<br>Khadhraoui, 2022<sup>112</sup>; Liang, 2023<sup>113</sup>;<br>Likhareva 2024<sup>114</sup>|Publication classification|M|BERT|Sys.|
|,<br>Alshami, 2023<sup>115</sup>; Guler, 2023<sup>116</sup>; Lam,<br><sup>117</sup>|Publication classification|M|GPT|N, Sys.|
|2024<br>Grokhowsky, 2023<sup>96</sup>; Platt, 2023<sup>118</sup>; Raja,<br><sup>119</sup>|Publication classification|M|Other|R, Sys.|
|2024<br>Twinomurinzi, 2023<sup>120</sup>|Publication classification|R|GPT|Scop.|
|<br>Wan 2022<sup>121</sup>|i<br>Qualit/bias assessment|M|BERT|Ss|
|g,<br>Lai, 2024<sup>122</sup>; Woelfle, 2024<sup>123</sup>|y<br>Quality/bias assessment|M|Claude|y.<br>M, Sys.|
|Barsby 2024<sup>124</sup>; Chern 2023<sup>125</sup>; Hasan|Quality/bias assessment|M|GPT|M Sys N Umbrella|
|,,,<br><sup>126</sup> <sup>122</sup>hl<sup>75</sup>||||, ., ,|
|2024; Lai, 2024; Maui, 2023;<br>Pitre, 2023<sup>127</sup>; Roberts, 2023<sup>128</sup>; Srivas-<br>2023<sup>129</sup>Tikidi 2024<sup>44</sup>|||||
|tava,; epers,;<br>Trevi~no-Juarez,2024<sup>130</sup>;Woelfle,2024<sup>123</sup>|||||

(continued) 

**1078** _Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**Table 2.** (continued) 

|**Citations**|**Review stage**|**M/R**|**LLM**|**Review**|
|---|---|---|---|---|
|Woelfle 2024<sup>123</sup>|Qualit/bias assessment|M|Mistral|M Ss|
|l,<br>Alchokr, 2022<sup>131</sup>; Lu, 2021<sup>132</sup>; Tang,<br>2023<sup>133</sup>|y<br>Searching|M|BERT|, y.<br>N, Scop., Sys.|
|Aiumtrakul, 2023<sup>134</sup>; Chelli, 2024<sup>135</sup><br>|Searching|M|Bard/Gemini|Sys.|
|Agarwal, 2024<sup>33</sup>; Aiumtrakul, 2023<sup>134</sup>;<br>Anghelescu, 2023<sup>34</sup>; Antu, 2023<sup>136</sup>;<br>Chelli, 2024<sup>135</sup>; Choueka, 2024<sup>137</sup>;<br>Demir, 2024<sup>107</sup>; D�ıaz, 2023<sup>138</sup>; Dossan-<br>tos, 2023<sup>36</sup>; Flaherty, 2024<sup>69</sup>; Goldfarb,<br>2024<sup>139</sup>; Gupta, 2023<sup>140</sup>; Gupta, 2023<sup>141</sup>;<br>Gwon, 2024<sup>142</sup>; Herbst, 2023<sup>143</sup>; Jafari,<br>2024<sup>144</sup>; Kim, 2024<sup>145</sup>; Kılıc¸, 2023<sup>73</sup>; Li,<br>2024<sup>146</sup>; Liu, 2023<sup>147</sup>; Lozano, 2024<sup>41</sup>;<br>Maniaci, 2024<sup>148</sup>; Najafali, 2023<sup>42</sup>; Qure-<br>shi, 2023<sup>109</sup>; Roy, 2024<sup>149</sup>; Ruksakulpi-<br>wat, 2024<sup>150</sup>; Sanii, 2024<sup>151</sup>; Semrl,<br>2023<sup>43</sup>; Singh, 2023<sup>152</sup>; Spillias, 2023<sup>153</sup>;<br>Suppadungsuk, 2023<sup>154</sup>; Susnjak, 2023<sup>81</sup>;<br>Teperikidis, 2024<sup>44</sup>; Tovar, 2023<sup>87</sup>;<br>Wang, 2023<sup>155</sup>; Yan, 2024<sup>156</sup>; Zamani,<br>2024<sup>90</sup>; Zhao, 2024<sup>48</sup>; Zhu, 2023<sup>157</sup>;<br>Zimmermann 2024<sup>158</sup>|Searching|M|GPT|Sys., N, Other, Scop.,<br>R, M, Umbrella|
|,<br>Tovar, 2023<sup>85</sup>|Searching|M|Llama|N|
|Tsai 2024<sup>92</sup>|Searching|M|Mistral|Sys.|
|,<br>Hossain, 2024<sup>93</sup>; Jain, 2024<sup>94</sup>; Sami, 2024<sup>95</sup><br>|Searching|M|Non-specific|Sys., N|
|Aiumtrakul, 2023<sup>134</sup>; Guo, 2023<sup>105</sup>; Gwon,|Searching|M|Other|Sys., N|
|<br>2024<sup>142</sup>Sanii 2024<sup>151</sup>Zhu 2023<sup>157</sup>|||||
|; ,; ,<br>Anghelescu, 2023<sup>159</sup>; Cambaz, 2024<sup>160</sup>;<br>Haltaufderheide, 2024<sup>161</sup>; Liu, 2023<sup>51</sup>;<br>Pattyn, 2023<sup>101</sup>; Ruksakulpiwat, 2023<sup>162</sup>;<br>|Searching|R|GPT|R, Sys., Other, Scop.,<br>Umbrella, M, N|
|Sallam, 2023<sup>163</sup>; Schopow, 2023<sup>53</sup>; Srivas-<br> <sup>164</sup> <sup>54</sup>|||||
|tava, 2023; Teperikidis, 2023; Zhao,<br>2024<sup>165</sup>|||||
|Beheshti, 2023<sup>102</sup>; Cambaz, 2024<sup>160</sup><br>|Searching|R|Other|Sys.|
|Lan, 2024<sup>166</sup>; Lu, 2021<sup>132</sup>; Shinde, 2022<sup>60</sup>;<br>Tesluk 2020<sup>167</sup>|Synthesis|M|BERT|Sys., N|
|y,<br>Anghelescu, 2023<sup>34</sup>; Antu, 2023<sup>136</sup>; Atkin-<br>|Synthesis|M|GPT|Sys., M, Other,|
|son, 2023<sup>106</sup>; Aydın, 2022<sup>168</sup>; Blasingame,<br>2024<sup>169</sup>; Chaker, 2024<sup>170</sup>; Dossantos,<br>2023<sup>36</sup>; Jenko, 2024<sup>37</sup>; Kim, 2024<sup>145</sup>;||||N, Umbrella|
|<br>LamHoai, 2023<sup>171</sup>; Li, 2024<sup>146</sup>; Lozano,<br>2024<sup>41</sup>; Qureshi, 2023<sup>109</sup>; Susnjak,|||||
|2023<sup>81</sup>; Susnjak, 2024<sup>82</sup>; Tang, 2023<sup>172</sup>;<br> <sup>44</sup> <sup>45</sup>|||||
|Teperikidis, 2024; Wang, 2024; Yan,<br>|||||
|2023<sup>173</sup>; Zhao 2024<sup>48</sup>|||||
|,<br>Susnjak, 2024<sup>82</sup><br>|Synthesis|M|Mistral|Sys.|
|Yu, 2022<sup>174</sup>|Synthesis|M|Other|Sys.|
|<br>Lamov�sek, 2023<sup>50</sup>; Li, 2024<sup>175</sup>; Liu, 2023<sup>51</sup>;<br>Noe-Steinm€uller, 2024<sup>100</sup>; Pedroso-Rous-<br>sado, 2023<sup>52</sup>; Rajjoub, 2024<sup>176</sup>; Temsah,<br>2023<sup>177</sup>|Synthesis|R|GPT|N, Sys., Other|
|Ambalavanan, 2020<sup>178</sup>; Aum, 2021<sup>179</sup>;<br>Edwards, 2024<sup>180</sup>; Hasny, 2023<sup>181</sup>; Kats,<br>2023<sup>182</sup>, Mao, 2024<sup>183</sup>; Martenot,|Title/abstract|M|BERT|Sys., Other, N|
|<br>2022<sup>104</sup>; Ng, 2023<sup>184</sup>; Qin, 2021<sup>185</sup>;<br> <sup>186</sup>|||||
|Wang, 2022<br>Ye 2024<sup>66</sup>|Title/abstract|M|Bard/Gemini|N Sys.|
|,<br>Castillo-Segura, 2023<sup>187</sup><br>|Title/abstract|M|Claude|,<br>Sys.|
|Akinseloyin, 2023<sup>188</sup>; Ali, 2024<sup>189</sup>; Cai,|Title/abstract|M|GPT|Sys., Scop., R, M,|
|<br>2023<sup>190</sup>; Castillo-Segura, 2023<sup>187</sup>; Guo,<br>2024<sup>191</sup>; Huotala, 2024<sup>192</sup>; Issaiy,<br>2024<sup>193</sup>; Kataoka, 2023<sup>194</sup>; Khraisha,<br>2024<sup>72</sup>; Kılıc¸, 2023<sup>73</sup>; Li, 2024<sup>195</sup>; Loz-<br>ano, 2024<sup>41</sup>; Robinson, 2023<sup>196</sup>; Susnjak;<br>2023<sup>81</sup>; Syriani, 2023<sup>197</sup>; Teperikidis,<br>||||<br>Other, Umbrella|
|2024<sup>44</sup>; Tran, 2024<sup>198</sup>; Urrutia, 2023<sup>87</sup>;<br> <sup>199</sup> <sup>200</sup>|||||
|Wang, 2023; Wang, 2024; Wilkins,<br>2023<sup>201</sup>;Yang,2024<sup>202</sup>;Zamani,2024<sup>90</sup>|||||

(continued) 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1079** 

**Table 2.** (continued) 

|**Citations**|**Review stage**|**M/R**|**LLM**|**Review**|
|---|---|---|---|---|
|Li, 2024<sup>195</sup>; Robinson, 2023<sup>196</sup>; Wang,<br>2023<sup>199</sup>; Wang, 2024<sup>200</sup><br>|Title/abstract|M|Llama|M, Sys.|
|Tsai, 2024<sup>92</sup>|Title/abstract|M|Mistral|Sys.|
|Hossain, 2024<sup>93</sup>; Sami, 2024<sup>95</sup><br>|Title/abstract|M|Non-specific|Sys.|
|Castillo-Segura, 2023<sup>187</sup>; Li, 2024<sup>195</sup>; Rob-<br>inson, 2023<sup>196</sup>|Title/abstract|M|Other|M, Sys.|
|<br>Buchlak, 2022<sup>203</sup>; Buchlak, 2022<sup>204</sup>|Title/abstract|R|BERT|Sys.|
|White, 2023<sup>98</sup>|Title/abstract|R|Claude|Sys.|
|Liu, 2023<sup>51</sup>; Schopow, 2023<sup>53</sup>; Teperikidis,<br>2023<sup>54</sup>|Title/abstract|R|GPT|Sys., Umbrella, Other|
|Buchlak, 2022<sup>203</sup>; Buchlak, 2022<sup>204</sup>|Title/abstract|R|Other|Sys.|

R, Review paper; M, Methods paper; Title/abstract , Title or abstract screening; Full-text, Full-text screening; Extraction, Data extraction; Searching, Publication searching; Synthesis, Evidence Synthesis; Sys., Systematic review; Scop., Scoping review; M, Meta-analysis; N, Narrative/literature review; GPT, GPT/ChatGPT—based models; BERT, BERT-based models; Llama, Llama/Alpaca-based models. 

**Figure 5.** LLM types proposed for automation (models mentioned in 2 or more studies shown). 

eventually change how the review is conducted (reviewers might be assisted by LLMs, or the review paper format could eventually be replaced by online real-time information retrieval). 

The strength of the present review includes the large-scale (over 3000 abstracts screened and 172 full-text publications eligible for extraction) automation of different stages of review, including drafting the manuscript sections and plot generation. Only a few citations focused on the automation of the full cycle of review, while most focused only on specific areas like extraction or screening, including our previous systematic review where GPT-3.5 was used with LDA-based topic modeling for validation of findings made by human reviewers.<sup>100</sup> In contrast, the LLM-based method that we applied in this work demonstrated its direct applicability by facilitating the automation of the abstract and full-text screening, data extraction, as well as knowledge synthesis stages, with the discussed constraints. Furthermore, our method is domain-agnostic; thus, it can be integrated into large-scale review projects across different domains. The implications of such automation include reducing human workload and improving the overall efficiency of systematic reviews. Furthermore, such tools in their more mature form will require less expertise from human reviewers, which could contribute to the democratization of the systematic and 

scoping review process, with the potential to add features 

related to meta-analysis into the process. 

GPT-based LLMs were the most dominant type of LLMs and the ones that seemed to yield remarkable results in the data extraction, arguably the most complex and timeconsuming stage of any review. The relatively low result in searching for publications can be attributed to high hallucination rates, when these models are prompted to generate scientific citations on the research topic, this was especially noticeable in earlier versions of GPT-based models. 

At this moment, there are few restrictions on the type of information users can load into ChatGPT, and published papers are unlikely to contain any sensitive information, making ChatGPT, with its high-performing model, developed desktop application and API, an obvious choice. Usage of these expensive models shows overall a significant reduction in cost to complete a review.<sup>205</sup> At the same time, smaller models, such as BERT, Llama, or Mistral, can be run and fine-tuned locally at much lower costs; we expect to see more automation projects with this LLM in the future.<sup>206</sup> 

### **Limitations** 

We used calibrated LLMs as reviewers in this project. Some extraction categories, such as performance metrics, had 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**1080** 

**Figure 6.** Performance metrics reported for the 3 most common automated stages for (A) GPT-based models and (B) BERT-based models. Boxplots 

display median value, while comparison is provided using means. 

relatively lower accuracy. Therefore, the results of this extraction category should be taken with caution. Nevertheless, in this review, LLMs achieved remarkable results in accuracy, making it possible to delegate time-consuming phases of review to LLMs. Studies generally recommend a single-reviewer approach in some cases, such as rapid reviews.<sup>207</sup> However, we believe that the LLM approach could substitute human reviewers, and human effort should be redirected to supervision of the review process. Future research should focus on improving LLM performance metrics, particularly precision and recall in lower-accuracy extraction categories. Additionally, integrating and evaluating different LLMs, possibly in combination with other AI models, should be explored to enhance performance. The short- and long-term impacts of these integrations on review quality, along with ethical considerations, must also be assessed to maintain research credibility and trust. 

It is important to mention that we relied on the disclosure of LLM usage by the authors of reviewed publications, and this study did not use any type of automatic LLM usage detection; thus, we could have missed publications, especially potential reviews, that could have been created with LLM support. 

### **Conclusion** 

The use of LLMs in review automation is rapidly growing, with expected radical changes in scientific evidence synthesis. LLMs are likely to significantly reduce the time needed for reviews while producing similar or higher-quality data in greater quantities than manual reviews do. Research shows it is becoming increasingly difficult to distinguish between LLM-generated and human-written texts,<sup>208</sup> and the presence of LLM-generated text in scientific publications is growing exponentially.<sup>209</sup> To promote transparency and proper acknowledgment, researchers are encouraged to openly disclose their use of LLMs in academic papers, providing information on the prompts employed and the sections of text affected.<sup>210</sup> 

Despite early successes, few systematic reviews using LLMs were identified in our review. Although still in its early stages, AI-assisted reviews are already yielding impressive results, with growing interest as researchers develop semi-automated pipelines. However, generating trustworthy and useful AIdriven reviews still presents both technological and ethical challenges, particularly for quantitative meta-analyses 

comparing treatment effects. However, the conduct of more simple systematic reviews, such as scoping reviews, appears to be well within the capabilities of current or near-future AI methods. 

---
*（備註：系統已自動截斷後續 References 引用列表，以維護上下文純淨度）*