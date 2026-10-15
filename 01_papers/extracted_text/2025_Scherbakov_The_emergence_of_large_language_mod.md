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

### **Acknowledgments** 

Screening and extraction process took place in Covidence with the help of LLM add-on based on the OpenAI GPT-4o model as described in the Methods section. An LLM tool by Google NotebookLM (version from August 2024) was used to cross-check the extraction results for the fields where the precision of extraction was low during the benchmark. ChatGPT (4o model) was used to clean the extraction data (case formatting, removal of duplicates, and standardization of names). Scite.ai (version from August 2024) was used to draft parts of the introduction and discussion sections, whereas ChatGPT was used to draft the abstract and results section of this review by generating R code snippets to produce Figures 3-5. 

### **Author contributions** 

Dmitry Scherbakov (Conceptualization, Data curation, Formal analysis, Methodology, Software, Validation, Visualization, Writing—original draft, Writing—review & editing), Nina C. Hubig (Conceptualization, Funding acquisition, Investigation, Methodology, Project administration, Supervision, Writing—review & editing), Vinita Jansari (Conceptualization, Formal analysis, Investigation, Methodology, Validation), Alexander Bakumenko (Conceptualization, Formal analysis, Investigation, Validation, Writing—review & editing), and Leslie Andrew Lenert (Conceptualization, Methodology, Project administration, Resources, Supervision, Writing—review & editing) 

### **Supplementary material** 

Supplementary material is available at _Journal of the American Medical Informatics Association_ online. 

### **Funding** 

This publication was supported, in part, by the National Center for Advancing Translational Sciences of the National Institutes of Health under Grant Number UL1 TR001450. D.S. was 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1081** 

supported by grant T15 LM013977, Biomedical Informatics and Data Science for Health Equity Research (SC BIDS4Health). This publication was supported in part by a Smartstate Chair endowment. The content is solely the responsibility of the authors and does not necessarily represent the official views of the National Institutes of Health. 

### **Conflicts of interest** 

The authors have no competing interests to declare. 

### **Data availability** 

The data underlying this article are available in the article, supplementary materials, and in OSF registration record (https://doi.org/10.17605/OSF.IO/EJKSY). 

### **References** 

- 00 1. Toh TS, Lee JH. Statistical note: using scoping and systematic reviews. _Pediatr Crit Care Med_ . 2021;22:572-575. 

- 00 2. Abushouk AI, Yunusa I, Elmehrath AO, et al. Quality assessment of published systematic reviews in high impact cardiology journals: revisiting the evidence pyramid. _Front Cardiovasc Med_ 2021;8:671569. 

- 00 3. Acar IH, Avcılar G, Yazıcı G, Bostancı S. The roles of adolescents’ emotional problems and social media addiction on their self-esteem. _Curr Psychol_ . 2020;41:6838-6847. https://doi. org/10.1007/s12144-020-01174-5 

- 00 4. Borah R, Brown AW, Capers PL, et al. Analysis of the time and workers needed to conduct systematic reviews of medical interventions using data from the PROSPERO registry. _BMJ Open_ . 2017;7:e012545. 

- 00 5. Munn Z, Peters MDJ, Stern C, et al. Systematic review or scoping review? Guidance for authors when choosing between a systematic or scoping review approach. _BMC Med Res Methodol_ . 2018;18:143-147. 

- 00 6. Kellermeyer L, Harnke B, Knight S. Covidence and Rayyan. _JMLA_ . 2018;106:580. 

- 00 7. Chan JL, Murphy KA, Sarna JR. Myoclonus and cerebellar ataxia associated with COVID-19: a case report and systematic review. _J Neurol_ . 2021;268:3517-3548. 

- 00 8. Machine learning—the game changer for trustworthy evidence. Accessed August, 14, 2024. https://www.covidence.org/blog/ machine-learning-the-game-changer-for-trustworthy-evidence/ 

- 00 9. Gartlehner G, Affengruber L, Titscher V, et al. Single-reviewer abstract screening missed 13 percent of relevant studies: a crowdbased, randomized controlled trial. _J Clin Epidemiol_ . 2020;121:20-28. 

- 0 10. Marshall IJ, Wallace BC. Toward systematic review automation: a practical guide to using machine learning tools in research synthesis. _Syst Rev_ . 2019;8:163-110. 

- 0 11. Rasheed Z, Waseem M, Syst€a K, Abrahamsson P. 2024. Large language model evaluation via multi ai agents: preliminary results. arXiv, preprint arXiv: 2404.01023, preprint: not peer reviewed. 

- 0 12. Wang S, Scells H, Zhuang S, Potthast M, Koopman B, Zuccon G, eds. Zero-shot generative large language models for systematic review screening automation. In: _European Conference on Information Retrieval_ . Springer; 2024:403-420. 

- 0 13. Zaki M, Namireddy SR, Pittie T, et al. Natural language processing-guided meta-analysis and structure factor database extraction from glass literature. _J Non-Crystalline Solids: X_ . 2022;15:100103. 

- 0 14. National Institute for Health and Care Excellence. Use of AI in evidence generation: NICE position statement. Accessed April 24, 2025. https://www.nice.org.uk/about/what-we-do/our- 

research-work/use-of-ai-in-evidence-generation–nice-positionstatement?utm_medium=social&utm_source=linkedin&utm_ campaign=aiposition 

- 0 15. Liu Z. ChatGPT—a new milestone in the field of education. _ACE_ . 2024;35:129-133. 

- 0 16. Mu Y, He D. The potential applications and challenges of ChatGPT in the medical field. _Int J Gen Med_ . 2024;17:817-826. 

- 0 17. Tlili A, Shehata B, Adarkwah MA, et al. What if the devil is my guardian angel: ChatGPT as a case study of using Chatbots in education. _Smart Learn Environ_ . 2023;10:15. 

- 0 18. Wang Y, Wang L, Rastegar-Mojarad M, et al. Clinical information extraction applications: a literature review. _J Biomed Inform_ . 2018;77:34-49. 

- 0 19. Jonnalagadda SR, Goyal P, Huffman MD. Automating data extraction in systematic reviews: a systematic review. _Syst Rev_ 2015;4:78-16. 

- 0 20. Tsou AY, Treadwell JR, Erinoff E, et al. Machine learning for screening prioritization in systematic reviews: comparative performance of Abstrackr and EPPI-Reviewer. _Syst Rev_ 2020;9:73-14. 

- 0 21. O’Mara-Eves A, Thomas J, McNaught J, et al. Using text mining for study identification in systematic reviews: a systematic review of current approaches. _Syst Rev_ . 2015;4:1-22. 

- 0 22. Thomas J, Noel-Storr A, Marshall I, Living Systematic Review Network, et al. Living systematic reviews: 2. Combining human and machine effort. _J Clin Epidemiol_ . 2017;91:31-37. 

- 0 23. Marshall IJ, Kuiper J, Wallace BC. RobotReviewer: evaluation of a system for automatically assessing bias in clinical trials. _J Am Med Inform Assoc_ . 2016;23:193-201. 

- 0 24. Goddard K, Roudsari A, Wyatt JC. Automation bias: a systematic review of frequency, effect mediators, and mitigators. _J Am Med Inform Assoc_ . 2012;19:121-127. 

- 0 25. Scherbakov D. Large language models in scoping and systematic reviews automation: an automated systematic review [protocol registration]. Accessed April 24, 2025. https://doi.org/10.17605/ OSF.IO/EJKSY 

- 0 26. Page MJ, McKenzie JE, Bossuyt PM, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. _BMJ_ . 2021;372:n71. 

- 0 27. _Dimensions (database)_ . 2025. Accessed April 24, 2025. https:// app.dimensions.ai/ 

- 0 28. Microsoft. _Azure OpenAI Service_ [cited 2025 Mar 20]. Accessed April 24, 2025. https://azure.microsoft.com/en-us/products/aiservices/openai-service 

- 0 29. Google. _NotebookLM_ [cited 2025 Mar 20]. Accessed April 24, 2025. https://notebooklm.google.com 

- 0 30. OpenAI. _Hello GPT-4o_ . 2025 [cited 2025 Mar 20]. Accessed April 24, 2025. https://openai.com/index/hello-gpt-4o/ 

- 0 31. scite. _AI for Research_ . [cited 2025 Mar 20]. Accessed April 24, 2025. https://scite.ai/ 

- 0 32. Haddaway NR, Westgate MJ. Predicting the time needed for environmental systematic reviews and systematic maps. _Conserv Biol_ . 2019;33:434-443. 

- 0 33. Agarwal S, Laradji IH, Charlin L, Pal C. 2024. LitLLM: a toolkit for scientific literature review. arXiv, preprint arXiv, not peer reviewed. 

- 0 34. Anghelescu A, Ciobanu I, Munteanu C, et al. ChatGPT: “To be or not to be” . . . in academic research. The human mind's analytical rigor and capacity to discriminate between AI bots' truths and hallucinations. _Balneo PRM Res J_ 2023;14:614. 

- 0 35. Bersenev D, Yachie-Kinoshita A, Palaniappan SK. Replicating a high-impact scientific publication using systems of large language models. bioRxiv 2024.04.08.588614, 2024. 

- 0 36. Dossantos J, An J, Javan R. Eyes on AI: ChatGPT's transformative potential impact on ophthalmology. _Cureus_ . 2023;15:e40765. 

- 0 37. Jenko N, Ariyaratne S, Jeys L, et al. An evaluation of AI generated literature reviews in musculoskeletal radiology. _Surgeon_ 2024;22:194-197. 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

- 0 38. Khlaif ZN, Mousa A, Hattab MK, et al. The potential and concerns of using AI in scientific research: ChatGPT performance evaluation. _JMIR Med Educ_ . 2023;9:e47049. 

- 0 39. Li X, Ouyang J. 2024. Explaining relationships among research papers. arXiv, preprint arXiv, not peer reviewed. 

- 0 40. Livberber T. Toward non-human-centered design: designing an academic article with ChatGPT. _EPI_ . 2023;32 

- 0 41. Lozano A, Fleming SL, Chiang C-C, et al. Clinfo.ai: an opensource retrieval-augmented large language model system for answering medical questions using scientific literature. _Pac Symp Biocomput_ . 2024;29:8-23. 

- 0 42. Najafali D, Camacho JM, Reiche E, et al. Truth or lies? The pitfalls and limitations of ChatGPT in systematic review creation. _Aesthet Surg J_ . 2023;43:NP654-NP655. 

- 0 43. Semrl N, Feigl S, Taumberger N, et al. AI language models in human reproduction research: exploring ChatGPT's potential to assist academic writing. _Hum Reprod_ . 2023;38:2281-2288. 

- 0 44. Teperikidis E, Boulmpou A, Papadopoulos C. Prompting ChatGPT to perform an umbrella review. _Acta Cardiol_ . 2024;79:403-404. 

- 0 45. Wang J, Huang C, Yan S, Xie W, He D. When young scholars cooperate with LLMs in academic tasks: the influence of individual differences and task complexities. _Int J Hum–Comput Interact_ 2024:41:4624-4639. 

- 0 46. Wu CL, Cho B, Gabriel R, et al. Addition of dexamethasone to prolong peripheral nerve blocks: a ChatGPT-created narrative review. _Reg Anesth Pain Med_ . 2023;49:777-781 

- 0 47. Yun HS, Marshall IJ, Trikalinos TA, Wallace BC. 2023. Appraising the potential uses and harms of LLMs for medical systematic reviews. arXiv, preprint arXiv, not peer reviewed. 

- 0 48. Zhao S, Chen S, Zhou J, et al. Potential to transform words to watts with large language models in battery research. _Cell Rep Phys Sci_ . 2024;5:101844. 

- 0 49. Huang J, Tan M. The role of ChatGPT in scientific communication: writing better scientific review articles. _Am J Cancer Res_ . 2023;13:1148-1154. 

- 0 50. Lamov�sek N. Analysis of research on artificial intelligence in public administration. _CEPAR_ . 2023;21:77-96. 

- 0 51. Liu H, Peng Y, Weng C. How good is ChatGPT for medication evidence synthesis? _Stud Health Technol Inform_ . 2023;302:1062-1066. 

- 0 52. Pedroso-Roussado C. Investigating the limitations of fashion research methods in applying a sustainable design practice: a systematic review. Preprints.org 202310.0250.v2, 2023. 

- 0 53. Schopow N, Osterhoff G, Baur D. Applications of the natural language processing tool ChatGPT in clinical practice: comparative study and augmented systematic review. _JMIR Med Inform_ . 2023;11:e48933. 

- 0 54. Teperikidis E, Boulmpou A, Potoupni V, et al. Does the longterm administration of proton pump inhibitors increase the risk of adverse cardiovascular outcomes? A ChatGPT powered umbrella review. _Acta Cardiol_ . 2023;78:980-988. 

- 0 55. Ahmed U. Reimagining open data ecosystems: a practical approach using AI, CI, and Knowledge Graphs. In: _BIR Workshops_ . 2023:235-249. 

- 0 56. Marshalova A, Bruches E, Batura T. 2023. Automatic aspect extraction from scientific texts. arXiv, preprint arXiv, not peer reviewed. 

- 0 57. Mutinda FW, Liew K, Yada S, et al. Automatic data extraction to support meta-analysis statistical analysis: a case study on breast cancer. _BMC Med Inform Decis Mak_ . 2022;22:158. 

- 0 58. Panayi A, Ward K, Benhadji-Schaff A, et al. Evaluation of a prototype machine learning tool to semi-automate data extraction for systematic literature reviews. _Syst Rev_ . 2023;12:187. 

- 0 59. Scells H, Schlatt F, Potthast M. Smooth operators for effective systematic review queries. 2023. Accessed April 24, 2025. https:// doi.org/10.1145/3539618.3591768 

- 0 60. Shinde K, Roy T, Ghosal. An T. Extractive-abstractive approach for multi-document summarization of scientific articles for 

   - literature review. 2022. Accessed April 24, 2025. https://www. scopus.com/inward/record.uri?eid=2-s2.0-85174492822&partnerID=40&md5=657f586349a915d084d9edd9031ecc23 

- 0 61. Wang Q, Liao J, Lapata M, et al. PICO entity extraction for preclinical animal literature. _Syst Rev_ . 2022;11:209. 

- 0 62. Whitton J, Hunter A. Automated tabulation of clinical trial results: a joint entity and relation extraction approach with transformer-based language representations. _Artif Intell Med_ 2023;144:102661. 

- 0 63. Yazi FS, Vong WT, Raman V, Then PHH, Lunia MJ. Towards automated detection of contradictory research claims in medical literature using deep learning approach. 2021. Accessed April 24, 2025. https://doi.org/10.1109/CAMP51653.2021.9498061 

- 0 64. Oami T, Okada Y, Nakada T-A Accuracy and reliability of data extraction for systematic reviews using large language models: a protocol for a prospective study. medRxiv 2024.05.22.24307740, 2024. 

- 0 65. Prasad D, Pimpude M, Alankar A. 2024. Towards development of automated knowledge maps and databases for materials engineering using large language models. arXiv, preprint arXiv, not peer reviewed. 

- 0 66. Ye A, Maiti A, Schmidt M, et al. A hybrid semi-automated workflow for systematic and literature review processes with large language model analysis. _Future Internet_ . 2024;16:167. 

- 0 67. Gartlehner G, Kahwati L, Hilscher R, et al. Data extraction for evidence synthesis using a large language model: a proof-ofconcept study. _Res Synth Methods_ . 2024;15:576-589. 

- 0 68. Aronson SJ, Machini K, Shin J, et al. 2023. Preparing to integrate generative pretrained transformer series 4 models into genetic variant assessment workflows: assessing performance, drift, and nondeterminism characteristics relative to classifying functional evidence in literature. arXiv, preprint arXiv, not peer reviewed. 

- 0 69. Flaherty HB, Yurch J. Beyond plagiarism: ChatGPT as the Vanguard of technological revolution in research and citation. _Res Social Work Pract_ . 2024;34:483-486. 

- 0 70. Gue CCY, Rahim NDA, Rojas-Carabali W, et al. Evaluating the OpenAI's GPT-3.5 Turbo's performance in extracting information from scientific articles on diabetic retinopathy. _Syst Rev_ 2024;13:135. 

- 0 71. Kartchner D, Al-Hussaini I, Kronick O, Ramalingam S, Mitchell C. Zero-shot information extraction for clinical meta-analysis using large language models. 2023. Accessed April 24, 2025. https://par.nsf.gov/servlets/purl/10502330 

- 0 72. Khraisha Q, Put S, Kappenberg J, et al. Can large language models replace humans in systematic reviews? Evaluating GPT-4's efficacy in screening and extracting data from peer-reviewed and grey literature in multiple languages. _Res Synth Methods_ 2024;15:616-626. 

- 0 73. Kılıc¸ DK, Vasegaard AE, Desoeuvres  A, Nielsen P. 2023. A semiautomated solution approach recommender for a given use case: a case study for AI/ML in oncology via Scopus and OpenAI. arXiv, preprint arXiv, not peer reviewed. 

- 0 74. Mahmoudi H, Chang D, Lee H, Ghaffarzadegan N, Jalali MS. A critical assessment of large language models for systematic reviews: utilizing ChatGPT for complex data extraction. _SSRN J_ 2024. 

- 0 75. Mahuli SA, Rai A, Mahuli AV, et al. Application ChatGPT in conducting systematic reviews and meta-analyses. _Br Dent J_ 2023;235:90-92. 

- 0 76. Miao H, Yu X, Wu H. Mining topic structure of AI algorithmic literature. 2023. Accessed April 24, 2025. https://doi.org/10. 1109/IEIR59294.2023.10391253 

- 0 77. Reason T, Benbow E, Langham J, et al. Artificial intelligence to automate network meta-analyses: four case studies to evaluate the potential application of large language models. _Pharmacoecon Open_ . 2024;8:205-220. 

- 0 78. Schmidt L, Hair K, Graziozi S, et al. 2024. Exploring the use of a large language model for data extraction in systematic reviews: a rapid feasibility study. arXiv, preprint arXiv, not peer reviewed. 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1083** 

- 0 79. Serajeh NT, Mohammadi I, Fuccella V, De Rosa M. 2024. LLMs in HCI data work: bridging the gap between information retrieval and responsible research practices. arXiv, preprint arXiv, not peer reviewed. 

- 0 80. Shah-Mohammadi F, Finkelstein J. Large language model-based architecture for automatic outcome data extraction to support meta-analysis. 2024. Accessed April 24, 2025. https://doi.org/10. 1109/CCWC60891.2024.10427829 

- 0 81. Susnjak T. 2023. PRISMA-DFLLM: an extension of PRISMA for systematic literature reviews using domain-specific finetuned large language models. arXiv, preprint arXiv: 2306.14905, not peer reviewed. 

- 0 82. Susnjak T, Hwang P, Reyes NH, et al. 2024. Automating research synthesis with domain-specific large language model fine-tuning. arXiv, preprint arXiv: 2404.08680, not peer reviewed. 

- 0 83. Tang Y, Xiao Z, Li X, et al. Large language model in medical information extraction from titles and abstracts with prompt engineering strategies: a comparative study of GPT-3.5 and GPT4. medRxiv 2024.03.20.24304572, 2024. 

- 0 84. Tao K, Osman ZA, Tzou PL, et al. GPT-4 performance on querying scientific publications: reproducibility, accuracy, and impact of an instruction sheet. _BMC Med Res Methodol_ . 2024;24:139. 

- 0 85. Tovar DA. 2023. AI literature review suite. arXiv, preprint arXiv, not peer reviewed. 

- 0 86. Uittenhove K, Martinelli P, Roquet A. 2024. Large language models in psychology: application in the context of a systematic literature review. PsyArXiv, preprint PsyArXiv, not peer reviewed. 

- 0 87. Urrutia F, Buc C, Barriere V. 2023. Deep natural language feature learning for interpretable prediction. arXiv, preprint arXiv, not peer reviewed. 

- 0 88. Wang X, Luo G. 2024. MetaMate: large language model to the rescue of automated data extraction for educational systematic reviews and meta-analyses. EdArXiv, preprint EdArXiv, not peer reviewed. 

- 0 89. Yun HS, Pogrebitskiy D, Marshall IJ, Wallace BC. 2024. Automatically extracting numerical results from randomized controlled trials with large language models. arXiv, preprint arXiv, not peer reviewed. 

- 0 90. Zamani S, Sinha R. Generative AI—the end of systematic reviews in PhD projects? _ACM Inroads_ . 2024;15:48-50. 

- 0 91. Ghosh M, Mukherjee S, Ganguly A, et al. AlpaPICO: extraction of PICO frames from clinical trial documents using LLMs. _Methods_ . 2024;226:78-88. 

- 0 92. Tsai H-C, Huang Y-F, Kuo C-W. Comparative analysis of automatic literature review using Mistral large language model and human reviewers. _Research Square_ , 2024. Accessed April 24, 2025. https://doi.org/10.21203/rs.3.rs-4022248/v1 

- 0 93. Hossain MM. Using ChatGPT and other forms of generative AI in systematic reviews: challenges and opportunities. _J Med Imaging Radiat Sci_ . 2024;55:11-12. 

- 0 94. Jain S, Kumar A, Roy T, Shinde K, Vignesh G, Tondulkar R. SciSpace literature review: harnessing AI for effortless scientific discovery. 2024. 

- 0 95. Sami AM, Rasheed Z, Kemell K-K, et al. 2024. System for systematic literature review using multiple AI agents: concept and an empirical evaluation. arXiv, preprint arXiv, not peer reviewed. 

- 0 96. Grokhowsky N. Reducing knowledge synthesis workload time using a text-mining algorithm for research location and subtopic extraction from geographically dependent research publications. _Research Square_ , 2023. Accessed April 24, 2025. https://doi.org/ 10.21203/rs.3.rs-3129370/v1 

- 0 97. Sun Z, Zhang R, Doi SA, et al. How good are large language models for automated data extraction from randomized trials? medRxiv 2024.02. 20.24303083, 2024. 

- 0 98. White M. Sample size in quantitative instrument-based studies published in Scopus up to 2022: an artificial intelligence aided systematic review. _Acta Psychol (Amst)_ . 2023;241:104095. 

- 0 99. Janes A, Li X, Lenarduzzi V. Open tracing tools: overview and critical comparison. _J Syst Softw_ . 2023;204:111793. 

100. Noe-Steinmuller N, Scherbakov D, Zhuravlyova A, et al. Defin-€ ing suffering in pain: a systematic review on pain-related suffering using natural language processing. _Pain_ . 2024;165:1434-1449. 

101. Pattyn F. Preliminary structured literature review results using ChatGPT: towards a pragmatic framework for product managers at software startups. In: _2023 IEEE 31st International Requirements Engineering Conference Workshops (REW)_ . IEEE; 2023:367-370. 

102. Beheshti M, Amoozad Mahdiraji H, Rocha-Lona L. Transitioning drivers from linear to circular economic models: evidence of entrepreneurship in emerging nations. _Manage Decis._ 2024;62:2714-2736. 

103. Ambalavanan AK, Devarakonda M. 2020. Cascade neural ensemble for identifying scientifically sound articles. arXiv, preprint arXiv, not peer reviewed. 

104. Martenot V, Masdeu V, Cupe J, et al. LiSA: an assisted literature search pipeline for detecting serious adverse drug events with deep learning. _BMC Med Inform Decis Mak_ . 2022;22:338. 

105. Guo F, Luo Y, Yang L, Zhang Y. SciMine: an efficient systematic prioritization model based on richer semantic information. In: _Proceedings of the 46th International ACM SIGIR Conference on Research and Development in Information Retrieval._ 2023:205-215. 

106. Atkinson CF. ChatGPT and computational-based research: benefits, drawbacks, and machine learning applications. _Discov Artif Intell_ . 2023;3:article 42. 

107. Demir GB, Suk€ ut Y, Duran GS, et al. Enhancing systematic € reviews in orthodontics: a comparative examination of GPT-3.5 and GPT-4 for generating PICO-based queries with tailored prompts and configurations. _Eur J Orthod_ . 2024;46:cjae011. 

108. Giunti G, Doherty CP. Cocreating an automated mHealth apps systematic review process with generative AI: design science research approach. _JMIR Med Educ_ . 2024;10:e48949. 

109. Qureshi R, Shaughnessy D, Gill KAR, et al. Are ChatGPT and large language models “the answer” to bringing us closer to systematic review automation? _Syst Rev_ . 2023;12:72. 

110. Whang Y. ChatGPT for editors: enhancing efficiency and effectiveness. _Sci Editing_ . 2024;11:84-90. 

111. Abd-Alrazaq A, Nashwan AJ, Shah Z, et al. Machine learningbased approach for identifying research gaps: COVID-19 as a case study. _JMIR Form Res_ . 2024;8:e49411. 

112. Khadhraoui M, Bellaaj H, Ammar MB, et al. Survey of BERTbase models for scientific text classification: COVID-19 case study. _Appl Sci_ . 2022;12:2891. 

113. Liang F, Hou F, Farshidi  S, Jansen S. Sentiment analysis for software quality assessment. In: _CEUR Workshop Proceedings_ , Vol. 3567. CEUR WS; 2023:17-24. 

114. Likhareva D, Sankaran H, Thiyagarajan S. 2024. Empowering interdisciplinary research with BERT-based models: an approach through SciBERT-CNN with topic modeling. arXiv, preprint arXiv, not peer reviewed. 

115. Alshami A, Elsayed M, Ali E, et al. Harnessing the power of ChatGPT for automating systematic review process: methodology, case study, limitations, and future directions. _Systems_ . 2023;11:351. 

116. Guler N, Kirshner S, Vidgen R. Artificial intelligence research in business and management: a literature review leveraging machine learning and large language models. _SSRN J_ . 2023; 

117. Lam MS, Teoh J, Landay JA, Heer J, Bernstein MS. Concept induction: analyzing unstructured text with high-level concepts using LLooM. In: _Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems_ . 2024:1-28. 

118. Platt M, Platt D. Effectiveness of generative artificial intelligence for scientific content analysis. 2023. Accessed April 24, 2025. https://doi.org/10.1109/AICT59525.2023.10313167 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**1084** 

119. Raja H, Munawar A, Mylonas N, et al. Automated category and trend analysis of scientific articles on ophthalmology using large language models: development and usability study. _JMIR Form Res_ . 2024;8:e52462. 

120. Twinomurinzi H, Gumbo S. ChatGPT in scholarly discourse: sentiments and an inflection point. 2023. Accessed April 24, 2025. https://doi.org/10.1007/978-3-031-39652-6_17 

121. Wang Q, Liao J, Lapata M, et al. Risk of bias assessment in preclinical literature using natural language processing. _Res Synth Methods_ . 2022;13:368-380. 

122. Lai H, Ge L, Sun M, et al. Assessing the risk of bias in randomized clinical trials with large language models. _JAMA Netw Open_ . 2024;7:e2412687. 

123. Woelfle T, Hirt J, Janiaud P, Kappos L, Ioannidis JPA, Hemkens LG. Benchmarking human-AI collaboration for common evidence appraisal tools. medRxiv 2024.04.21.24306137, 2024. 

124. Barsby J, Hume S, Lemmey HA, Cutteridge J, Lee R, Bera KD. Pilot study on large language models for risk-of-bias assessments in systematic reviews: A(I) new type of bias? _BMJ Evid Based Med_ . 2025;30:71-74. 

125. Chern IC, Chern S, Chen S, et al. 2023. FacTool: factuality detection in generative AI—a tool augmented framework for multitask and multi-domain scenarios. arXiv, preprint arXiv, not peer reviewed. 

126. Hasan B, Saadi S, Rajjoub NS, et al. Integrating large language models in systematic reviews: a framework and case study using ROBINS-I for risk of bias assessment. _BMJ Evid Based Med_ . 2024;29:394-398. 

127. Pitre T, Jassal T, Talukdar JR, Shahab M, Ling M, Zeraatkar D. ChatGPT for assessing risk of bias of randomized trials using the RoB 2.0 tool: a methods study. medRxiv 2023.11.19.23298727, 2024. 

128. Roberts RH, Ali SR, Hutchings HA, et al. Comparative study of ChatGPT and human evaluators on the assessment of medical literature according to recognised reporting standards. _BMJ Health Care Inform_ . 2023;30:e100830. 

129. Srivastava M. A day in the life of ChatGPT as an academic reviewer: investigating the potential of large language model for scientific literature review. OSF Preprints, 2023. 

130. Trevino-Juarez AS. Assessing risk of bias using ChatGPT-4 and Cochrane ROB2 Tool. _Med Sci Educ_ . 2024;34:691-694. 

131. Alchokr R, Borkar M,  M, Thotadarya S, Saake G, Leich T. Supporting systematic literature reviews using deep-learning-based language models. 2022. Accessed April 24, 2025. https://doi.org/ 10.1145/3528588.3528658 

132. Lu ZH, Wang JX, Li X. Revealing opinions for COVID-19 questions using a context retriever, opinion aggregator, and questionanswering model: model development study. _J Med Internet Res_ . 2021;23:e22860. 

133. Tang F-SK-B, Bukowski M, Schmitz-Rode T, et al. Guidance for clinical evaluation under the medical device regulation through automated scoping searches. _Appl Sci_ . 2023;13:7639. 

134. Aiumtrakul N, Thongprayoon C, Suppadungsuk S, et al. Navigating the landscape of personalized medicine: the relevance of ChatGPT, BingChat, and Bard AI in Nephrology literature searches. _J Pers Med_ . 2023;13:1457. 

135. Chelli M, Descamps J, Lavou�e V, et al. Hallucination rates and reference accuracy of ChatGPT and Bard for systematic reviews: comparative analysis. _J Med Internet Res_ . 2024;26:e53164. 

136. Antu SA, Chen H, Richards CK. Using LLM (large language model) to improve efficiency in literature review for undergraduate research. In: LLM@ AIED, Tokyo, Japan. CEUR-WS.org; 2023:8-16. 

137. Choueka D, Tabakin AL, Shalom DF. ChatGPT in urogynecology research: novel or not? _Urogynecology (Phila)_ . 2022:10-97. 

138. D�ıaz O, Garmendia X, Contell JP, Pereira J. Inquiry frameworks for research question scoping in DSR: a realization for ChatGPT. 2023. Accessed April 24, 2025. https://doi.org/10.1007/978-3031-32808-4_19 

139. Goldfarb N, Tal N, Cohen I-C, et al. Barriers and suggested solutions to nursing participation in research: a systematic review with NLP Tools (Preprint). JMIR Preprints, 2024. 

140. Gupta R, Herzog I, Weisberger J, et al. Utilization of ChatGPT for plastic surgery research: friend or foe? _J Plast Reconstr Aesthet Surg_ . 2023;80:145-147. 

141. Gupta R, Park JB, Bisht C, et al. Expanding cosmetic plastic surgery research with ChatGPT. _Aesthet Surg J_ . 2023;43:930-937. 

142. Gwon YN, Kim JH, Chung HS, et al. The use of generative AI for scientific literature searches for systematic reviews: ChatGPT and Microsoft Bing AI performance evaluation. _JMIR Med Inform_ . 2024;12:e51187. 

143. Herbst P, Baars H. Accelerating literature screening for systematic literature reviews with large language models—development, application, and first evaluation of a solution. 2023. Accessed April 24, 2025. https://ceur-ws.org/Vol-3630/LWDA2023paper4.pdf 

144. Jafari SMA. 2024. Streamlining the selection phase of systematic literature reviews (SLRs) using AI-enabled GPT-4 assistant API. arXiv, preprint arXiv, not peer reviewed. 

145. Kim J, Lee J-S, Kim H, Lee T. 2024. Systematic review on healthcare systems engineering utilizing ChatGPT. arXiv, preprint arXiv, not peer reviewed. 

146. Li Y, Zhao J, Li M, et al. RefAI: a GPT-powered retrieval-augmented generative tool for biomedical literature recommendation and summarization. _J Am Med Inform Assoc_ . 2024;31:2030-2039. 

147. Liu Y, Chen S, Cheng H, et al. 2023. CoQuest: exploring research question co-creation with an LLM-based agent. arXiv, preprint arXiv, not peer reviewed. 

148. Maniaci A, Saibene AM, Calvo-Henriquez C, et al. Is generative pre-trained transformer artificial intelligence (Chat-GPT) a reliable tool for guidelines synthesis? A preliminary evaluation for biologic CRSwNP therapy. _Eur Arch Otorhinolaryngol_ . 2024;281:2167-2173. 

149. Roy K, Khandelwal V, Vera V, Surana H, Heckman H, Sheth A. GEAR-Up: generative AI and external knowledge-based retrieval upgrading scholarly article searches for systematic reviews. 2024. Accessed April 24, 2025. https://doi.org/10.1609/aaai.v38i21. 30577 

150. Ruksakulpiwat S, Phianhasin L, Benjasirisan C, et al. Assessing the efficacy of ChatGPT versus human researchers in identifying relevant studies on mHealth interventions for improving medication adherence in patients with ischemic stroke when conducting systematic reviews: comparative analysis. _JMIR Mhealth Uhealth_ . 2024;12:e51526. 

151. Sanii RY, Kasto JK, Wines WB, et al. Utility of artificial intelligence in orthopedic surgery literature review: a comparative pilot study. _Orthopedics_ . 2024;47:e125-e130. 

152. Singh S, Watson S. ChatGPT as a tool for conducting literature review for dry eye disease. _Clin Exp Ophthalmol_ . 2023;51:731-732. 

153. Spillias S, et al. Human-AI collaboration to identify literature for evidence synthesis. _Research Square_ , 2023. Accessed April 24, 2025. https://doi.org/10.21203/rs.3.rs-3099291/v1 

154. Suppadungsuk S, Thongprayoon C, Krisanapan P, et al. Examining the validity of ChatGPT in identifying relevant nephrology literature: findings and implications. _J Clin Med_ . 2023;12:5550. 

155. Wang S, Scells H, Koopman B, Zuccon G. 2023. Can ChatGPT write a good Boolean query for systematic review literature search? arXiv, preprint arXiv, not peer reviewed. 

156. Yan C, Grabowska ME, Dickson AL, et al. Leveraging generative AI to prioritize drug repurposing candidates for Alzheimer's disease with real-world clinical validation. _NPJ Digit Med_ . 2024;7:46. 

157. Zhu K, Feng X, Feng X, Wu Y, Qin B. 2023. Hierarchical catalogue generation for literature review: a benchmark. arXiv, preprint arXiv, not peer reviewed. 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 **1085** 

158. Zimmermann R, Staab M, Nasseri M, Brandtner P. Leveraging large language models for literature review tasks—a case study using ChatGPT. 2024. Accessed April 24, 2025. https://doi.org/ 10.1007/978-3-031-48858-0_25 

159. Anghelescu A, Firan FC, Onose G, et al. PRISMA systematic literature review, including with Meta-Analysis vs Chatbot/GPT (AI) regarding current scientific data on the main effects of the calf blood deproteinized hemoderivative medicine (Actovegin) in ischemic stroke. _Biomedicines_ . 2023;11:1623 

160. Cambaz D, Zhang X. Use of AI-driven code generation models in teaching and learning programming: a systematic literature review. 2024. Accessed April 24, 2025. https://doi.org/10.1145/ 3626252.3630958 

161. Haltaufderheide J, Ranisch R. The ethics of ChatGPT in medicine and healthcare: a systematic review on Large Language Models (LLMs). _NPJ Digit Med_ . 2024;7:183. 

162. Ruksakulpiwat S, Kumar A, Ajibade A. Using ChatGPT in medical research: current status and future directions. _J Multidiscip Healthc_ . 2023;16:1513-1520. 

163. Sallam M. ChatGPT utility in healthcare education, research, and practice: systematic review on the promising perspectives and valid concerns. _Healthcare (Basel)_ . 2023;11:887. 

164. Srivastava A. 2023. A rapid scoping review and conceptual analysis of the educational metaverse in the Global South: sociotechnical perspectives. arXiv, preprint arXiv, not peer reviewed. 

165. Zhao P, Zhang X, Cao J, Cheng MM, Yang J, Li X. 2024. A literature review of literature reviews in pattern analysis and machine intelligence. arXiv, preprint arXiv, not peer reviewed. 

166. Lan M, Cheng M, Hoang L, et al. Automatic categorization of self-acknowledged limitations in randomized controlled trial publications. _J Biomed Inform_ . 2024;152:104628. 

167. Teslyuk A. The concept of system for automated scientific literature reviews generation. 2020. Accessed April 24, 2025. https:// doi.org/10.1007/978-3-030-50420-5_32 

168. Aydın O, Karaarslan E. OpenAI ChatGPT generated literature<sup>€</sup> review: digital twin in healthcare. In: Aydın O, ed.<sup>€</sup> _Emerging Computer Technologies_ . Vol. 2. Elsevier; 2022:22-31. 

169. Blasingame MN, Koonce TY, Williams AM, et al. Evaluating a large language model's ability to answer clinicians' requests for evidence summaries. medRxiv 2024.05.01.24306691, 2024. 

170. Chaker SC, Hung Y-C, Saad M, et al. Easing the burden on caregivers – applications of artificial intelligence for physicians and caregivers of children with cleft lip and palate. _Cleft Palate Craniofac J_ . 2024. doi: 10.1177/10556656231223596. 

171. Lam Hoai XL, Simonart T. Comparing meta-analyses with ChatGPT in the evaluation of the effectiveness and tolerance of systemic therapies in moderate-to-severe plaque psoriasis. _J Clin Med_ . 2023;12:5410. 

172. Tang L, Sun Z, Idnay B, et al. Evaluating large language models on medical evidence summarization. _NPJ Digit Med_ . 2023;6:158. 

173. Yan C, Grabowska ME, Dickson AL, et al. Leveraging generative AI to prioritize drug repurposing candidates: validating identified candidates for Alzheimer's disease in real-world clinical datasets. medRxiv 2023.07.07.23292388, 2023. 

174. Yu B. Evaluating pre-trained language models on multidocument summarization for literature reviews. In: _Proceedings of the Third Workshop on Scholarly Document Processing_ . 2022:188-192. 

175. Li Y, Chen L, Liu A, Yu K, Wen L. 2024. ChatCite: LLM agent with human workflow guidance for comparative literature summary. arXiv, preprint arXiv, not peer reviewed. 

176. Rajjoub R, Arroyave JS, Zaidat B, et al. ChatGPT and its role in the decision-making for the diagnosis and treatment of lumbar spinal stenosis: a comparative analysis and narrative review. _Global Spine J_ . 2024;14:998-1017. 

177. Temsah O, Khan SA, Chaiah Y, et al. Overview of early ChatGPT's presence in medical literature: insights from a hybrid 

   - literature review by ChatGPT and human experts. _Cureus_ . 2023;15:e37281. 

178. Ambalavanan AK, Devarakonda MV. Using the contextual language model BERT for multi-criteria classification of scientific articles. _J Biomed Inform_ . 2020;112:103578. 

179. Aum S, Choe S. srBERT: automatic article classification model for systematic review using BERT. _Syst Rev_ . 2021;10:285. 

180. Edwards KM, Song B, Porciello J, et al. ADVISE: accelerating the creation of evidence syntheses for global development using natural language processing-supported human-AI collaboration. _J Mech Desig_ . 2024;146:1-15. 

181. Hasny M, Vasile AP, Gianni M, et al. BERT for complex systematic review screening to support the future of medical research. 2023. Accessed April 24, 2025. https://doi.org/10.1007/978-3031-34344-5_21 

182. Kats T, van der Putten P, Scholtes J. 2023. Relevance feedback strategies for recall-oriented neural information retrieval. arXiv, preprint arXiv, not peer reviewed. 

183. Mao X, Koopman B, Zuccon G. 2024. A reproducibility study of goldilocks: just-right tuning of BERT for TAR. arXiv, preprint arXiv, not peer reviewed. 

184. Ng SH-X, Teow KL, Ang GY, et al. Semi-automating abstract screening with a natural language model pretrained on biomedical literature. _Syst Rev_ . 2023;12:172. 

185. Qin X, Liu J, Wang Y, et al. Natural language processing was effective in assisting rapid title and abstract screening when updating systematic reviews. _J Clin Epidemiol_ . 2021;133:121-129. 

186. Wang S, Scells H, Koopman B, et al. 2022. Neural rankers for effective screening prioritisation in medical systematic review literature search. arXiv, preprint arXiv, not peer reviewed. 

187. Castillo-Segura P, Alario-Hoyos C, Kloos CD, Fernandez Panadero C. Leveraging the potential of generative AI to accelerate systematic literature reviews: an example in the area of educational technology. 2023. Accessed April 24, 2025. https://doi. org/10.1109/WEEF-GEDC59520.2023.10344098 

188. Akinseloyin O, Jiang X, Palade V. A novel question-answering framework for automated abstract screening using large language models. medRxiv 2023.12.17.23300102, 2024. 

189. Ali F. 2024. Can machine learning help accelerate article screening for systematic reviews? Yes, when article separability in embedding space is high. EdArXiv, preprint EdArXiv, not peer reviewed. 

190. Cai X, Geng Y, Du Y, et al. Utilizing ChatGPT to select literature for meta-analysis shows workload reduction while maintaining a similar recall level as manual curation. medRxiv 2023.09.06.23295072, 2023. 

191. Guo E, Gupta M, Deng J, et al. Automated paper screening for clinical reviews using large language models: data analysis study. _J Med Internet Res_ . 2024;26:e48996. 

192. Huotala A, Kuutila M, Ralph P, M€antyl€a M. 2024. The promise and challenges of using LLMs to accelerate the screening process of systematic reviews. arXiv, preprint arXiv, not peer reviewed. 

193. Issaiy M, Ghanaati H, Kolahi S, et al. Methodological insights into ChatGPT's screening performance in systematic reviews. _BMC Med Res Methodol_ . 2024;24:78. 

194. Kataoka Y, So R, Banno M, et al. Development of meta-prompts for large language models to screen titles and abstracts for diagnostic test accuracy reviews. medRxiv 2023.10.31.23297818, 2023. 

195. Li M, Sun J, Tan X. Evaluating the effectiveness of large language models in abstract screening: a comparative analysis. _Syst Rev_ . 2024;13:219. 

196. Robinson A, Thorne W, Wu BP, et al. 2023. Bio-SIEVE: exploring instruction tuning large language models for systematic review automation. arXiv, preprint arXiv, not peer reviewed. Accessed April 24, 2025. https://doi.org/10.48550/arxiv.2308. 06610 

_Journal of the American Medical Informatics Association_ , 2025, Vol. 32, No. 6 

**1086** 

197. Syriani E, David I, Kumar G. 2023. Assessing the ability of ChatGPT to screen articles for systematic reviews. arXiv, preprint arXiv, not peer reviewed. Accessed April 24, 2025. https:// doi.org/10.48550/arxiv.2307.06464 

198. Tran V-T, Gartlehner G, Yaacoub S, et al. Sensitivity and specificity of using GPT-3.5 Turbo models for title and abstract screening in systematic reviews and meta-analyses. _Ann Intern Med_ . 2024;177:791-799. 

199. Wang S, Scells H, Koopman B, Potthast M, Zuccon G. Generating natural language queries for more effective systematic review screening prioritisation. In: _Proceedings of the Annual International ACM SIGIR Conference on Research and Development in Information Retrieval in the Asia Pacific Region_ . 2023:73-83. 

200. Wang S, Scells H, Zhuang S, Potthast  M, Koopman B, Zuccon G. Zero-shot generative large language models for systematic review screening automation. In: _European Conference on Information Retrieval_ . Springer; 2024:403-420. 

201. Wilkins D. 2023. Automated title and abstract screening for scoping reviews using the GPT-4 large language model. arXiv, preprint arXiv, not peer reviewed. 

202. Yang J, Walker KC, Bekar-Cesaretli AA, et al. Automating biomedical literature review for rapid drug discovery: leveraging GPT-4 to expedite pandemic response. _Int J Med Inform_ . 2024;189:105500. 

203. Buchlak QD, Esmaili N, Bennett C, et al. Natural language processing applications in the clinical neurosciences: a machine 

learning augmented systematic review. _Acta Neurochir Suppl_ . 2022;134:277-289. 

204. Buchlak QD, Clair J, Esmaili N, et al. Clinical outcomes associated with robotic and computer-navigated total knee arthroplasty: a machine learning-augmented systematic review. _Eur J Orthop Surg Traumatol_ . 2022;32:915-931. 

205. Cao C, Sang J, Arora R, et al. Development of prompt templates for large language model–driven screening in systematic reviews. _Ann Intern Med_ . 2025;178:389-401. 

206. Agapiou A, Lysandrou V. Interacting with the artificial intelligence (AI) language model ChatGPT: a synopsis of Earth observation and remote sensing in archaeology. _Heritage_ . 2023;6:4072-4085. 

207. Waffenschmidt S, Knelangen M, Sieben W, et al. Single screening versus conventional double screening for study selection in systematic reviews: a methodological systematic review. _BMC Med Res Methodol_ . 2019;19:132. 

208. Orenstrakh MS, Karnalim O,  Suarez  CA, Liut M. Detecting LLMgenerated text in computing education: comparative study for ChatGPT cases. In: _2024 IEEE 48th Annual Computers, Software, and Applications Conference (COMPSAC)_ . IEEE; 2024:121-126. 

209. Liang W, Zhang Y, Wu Z, et al. 2024. Mapping the increasing use of LLMS in scientific papers. arXiv, preprint arXiv: 2404.01268, not peer reviewed. 

210. Hosseini M, Resnik DB, Holmes KL. The ethics of disclosing the use of artificial intelligence tools in writing scholarly manuscripts. _Res Ethics_ . 2023;19:449-465. 

© The Author(s) 2025. Published by Oxford University Press on behalf of the American Medical Informatics Association. 

> This is an Open Access article distributed under the terms of the Creative Commons Attribution-NonCommercial License (https://creativecommons.org/licenses/by-nc/ 4.0/), which permits non-commercial re-use, distribution, and reproduction in any medium, provided the original work is properly cited. For commercial re-use, please contact reprints@oup.com for reprints and translation rights for reprints. All other permissions can be obtained through our RightsLink service via the Permissions link on the article page on our site—for further information please contact journals.permissions@oup.com. Journal of the American Medical Informatics Association, 2025, 32, 1071–1086 https://doi.org/10.1093/jamia/ocaf063 Review 

