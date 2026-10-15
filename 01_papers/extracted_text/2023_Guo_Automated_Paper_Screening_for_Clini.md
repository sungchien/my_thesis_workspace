# Automated Paper Screening for Clinical Reviews Using Large Language Models 

Eddie Guo<sup>1</sup><sup>_,∗_</sup> , Mehul Gupta<sup>1</sup> , Jiawen Deng<sup>2</sup> , Ye-Jean Park<sup>2</sup> , Mike Paget<sup>1</sup> , Christopher Naugler<sup>1</sup> 

> 1Cumming School of Medicine, University of Calgary, Calgary, Canada 

> 2Temerty Faculty of Medicine, University of Toronto, Toronto, Canada 

> _∗_ Corresponding author: eddie.guo@ucalgary.ca, 1-587-988-0292, 3330 Hospital Dr NW, Calgary, AB, Canada T2N 4N1 

### May 2, 2023 

##### **Abstract** 

**Objective** To assess the performance of the OpenAI GPT API in accurately and efficiently identifying relevant titles and abstracts from real-world clinical review datasets and compare its performance against ground truth labelling by two independent human reviewers. 

**Methods** We introduce a novel workflow using the OpenAI GPT API for screening titles and abstracts in clinical reviews. A Python script was created to make calls to the GPT API with the screening criteria in natural language and a corpus of title and abstract datasets that have been filtered by a minimum of two human reviewers. We compared the performance of our model against humanreviewed papers across six review papers, screening over 24,000 titles and abstracts. 

**Results** Our results show an accuracy of 0.91, a sensitivity of excluded papers of 0.91, and a sensitivity of included papers of 0.76. On a randomly selected subset of papers, the GPT API demonstrated the ability to provide reasoning for its decisions and corrected its initial decision upon being asked to explain its reasoning for a subset of incorrect classifications. 

**Conclusion** The GPT API has the potential to streamline the clinical review process, save valuable time and effort for researchers, and contribute to the overall quality of clinical reviews. By prioritizing the workflow and acting as an aid rather than a replacement for researchers and reviewers, the GPT API can enhance efficiency and lead to more accurate and reliable conclusions in medical research. 

**Keywords:** Abstract screening, natural language processing, systematic review, GPT 

1 

## **1 BACKGROUND AND SIGNIFICANCE** 

Knowledge synthesis, the process of integrating and summarizing relevant studies in the literature to gain an improved understanding of a topic, is a key component in identifying knowledge gaps and informing future research endeavors for a topic of interest [1, 2]. Systematic and scoping reviews are some of the most commonly used and rigorous forms of knowledge synthesis across multiple disciplines [1, 2]. Given that the results from systematic and scoping reviews can inform guidelines, protocols, and decision-making processes, particularly for stakeholders in the realms of healthcare, the quality of the evidence presented by such reviews can have significant impacts [3]. 

The quality of systematic and scoping reviews is highly dependent on the comprehensiveness of the database searches and the subsequent article screening processes. Overlooking relevant articles during these critical steps can lead to bias [4], while including discrepant studies can yield misleading conclusions and increase discordant heterogeneity [5]. Thus, guidelines surrounding the conduct of clinical reviews, such as the Cochrane Handbook [6], recommend that article screening should be completed in duplicate by at least two independent reviewers. 

However, duplicate screening effectively doubles the financial and human resources needed to complete systematic reviews compared to single screening. This is especially problematic for small research groups, review projects with broad inclusion criteria (such as network meta-analyses), or time-constrained review projects (such as reviews relating to COVID-19 during the early stages of the pandemic) [7]. Additionally, there is often substantial inter-rater variability in screening decisions, leading to additional time spent on discussions to resolve disagreements [8]. Due to the time constraints and wasted resources that are often features of duplicate screening, research studies may also include a more tailored, sensitive search strategy that can lead to missing several articles during the retrieval process [9]. Furthermore, although the nuances of each study differ, many systematic reviews may contain thousands of retrieved articles, only to exclude the majority (i.e. up to _∼_ 90%) from the title and abstract screening [9, 10]. 

Recent developments in artificial intelligence and machine learning (ML) have made it possible to semi-automate or fully automate repetitive steps within the systematic review workflow [11, 12, 13]. Prominent examples of such applications include RobotReviewer and TrialStreamer [14, 15], which are ML models developed to extract information from scientific articles or abstracts to judge study quality and infer treatment effects. More specifically, RobotReviewer (2016) was shown to have similar capabilities to assess the risk of bias assessment as a human reviewer, only differing by around 7% in accuracy [16]. Similarly, TrialStreamer was a system developed to extract key elements of information from full texts, such as inferring which interventions in a clinical paper worked best, along with comparisons in study outcomes between all relevant extracted full-texts of a topic 

2 

Figure 1: Overview of the Python script to automate screening with the GPT API. 

#### indexed on MEDLINE [17]. 

While there have been previous attempts at automating the title and abstract screening process, they often involved labor- or computationally-intensive labeling, pre-training, or vectorizations [18]. For instance, Rayyan and Abstracker are two free Web tools that provide a semi-automated approach to article filtering by using natural language processing algorithms to learn when and where a reviewer includes or excludes an article, and subsequently mimicking a similar approach [19, 20]. Rayyan also demonstrated high specificity wherein 98% of all relevant articles were included after the tool had screened 75% of all articles to be analyzed in a study [21]. While automation using these tools was found to save time, there was still quite minimal to substantive risk that there would be missing studies if the tool was fully independent/automated [19, 20]. Furthermore, current programs may use previously standard methods, including n-grams, in comparison to more updated techniques, such as the generative pre-trained transformer (GPT) model that is trained with data from a general domain and does not require additional training to learn embeddings that can represent the semantics and contexts of words in relation to other words [22, 23]. 

In this paper, we introduce a novel workflow to screen titles and abstracts for clinical reviews by providing plain language prompts to the publicly available OpenAI GPT API. We aimed to assess GPT models’ ability to accurately and efficiently identify relevant titles and abstracts from real-world clinical review datasets, as well as their ability to explain their decisions and reflect on incorrect classifications. We compare the performance of our model against ground truth labeling by two independent human reviewers across six review papers in the screening of over 24,000 titles and abstracts. 

## **2 METHODS** 

In our study, we obtained a corpus of title and abstract datasets that have already been filtered by a minimum of two human reviewers to train our model. Subsequently, we 

3 

created a Python script that provides the screening criteria for each paper to the OpenAI GPT API. We then passed each paper to the API using a consistent instruction prompt to determine whether a paper should be included or excluded based on the contents of its title and abstract. The overall accuracy, sensitivity of both included and excluded papers, and inter-rater reliability via Cohen’s kappa were computed against the humanreviewed papers. All data and code are available in Mendeley Datasets at the following doi: 10.17632/np79tmhkh5.1. 

### **2.1 Data Collection** 

To validate our proposed inclusion/exclusion methodology, we obtained a total of six title/abstract screening datasets from different systematic and scoping review projects. These projects cover a diverse range of medical science topics and vary in size, methodology, and complexity of screening criteria (Table 1 and Supplementary Table 1). We obtained the inclusion/exclusion decision from expert reviewers for each title/abstract entry, as well as the criteria provided to the expert reviewers during the screening process. A summary of the review characteristics is presented in Table 2. 

### **2.2 App Creation** 

Given a dataset, `df_info` , containing information about inclusion and exclusion criteria of the datasets containing titles and abstracts to be reviewed, the app calls the OpenAI GPT API to classify each paper to be screened as either included or excluded. The app was coded in Python. The prompt given to the GPT API was as follows: 

**Instructions:** You are a researcher rigorously screening titles and abstracts of scientific papers for inclusion or exclusion in a review paper. Use the criteria below to inform your decision. If any exclusion criteria are met or not all inclusion criteria are met, exclude the article. If all inclusion criteria are met, include the article. Only type ”included” or ”excluded” to indicate your decision. Do not type anything else. 

**Abstract:** _{_ abstract _}_ 

**Inclusion criteria:** _{_ inclusion ~~c~~ riteria _}_ 

**Exclusion criteria:** _{_ exclusion ~~c~~ riteria _}_ 

**Decision:** 

Where “ **Decision:** ” is whether GPT API includes or excludes the article. Thus, the algorithm is as follows: 

```
data_df<-load(df_info)
```

```
foreachdatasetindata_df:
```

```
foreachrowindataset:
```

4 

Table 1: Included studies and their characteristics. The first five datasets are systematic reviews with meta-analyses. The last study is a scoping review. 

|Study Title [doi]|Dataset<br>Name|n (n in-<br>cluded)|Study Type|Study Topic|
|---|---|---|---|---|
|Efficacy<br>and<br>safety<br>of<br>iver-<br>mectin<br>for<br>the<br>treatment<br>of<br>COVID-19:<br>a<br>systematic<br>review<br>and<br>meta-analysis<br>[10.1093/qjmed/hcab247]|IVM|279 (35)|Systematic<br>review<br>and<br>meta-analysis<br>of randomized and<br>non-randomized<br>trials|COVID-19<br>Treatment,<br>Antimalarials|
|Efficacy<br>and<br>safety<br>of<br>se-<br>lective<br>serotonin<br>reuptake<br>inhibitors<br>in<br>COVID-19<br>management:<br>a<br>systematic<br>review<br>and<br>meta-analysis<br>[10.1016/j.cmi.2023.01.010]|SSRI|3,989<br>(29)|Systematic<br>review<br>and<br>meta-analysis<br>of randomized and<br>non-randomized<br>trials|COVID-19<br>Treatment,<br>Antidepressants|
|Efficacy<br>of<br>lopinavir–ritonavir<br>combination<br>therapy<br>for<br>the<br>treatment<br>of<br>hospitalized<br>COVID-19 patients:<br>a meta-<br>analysis [10.2217/fvl-2021-0066]|LPVR|1,456<br>(91)|Systematic<br>review<br>and<br>meta-analysis<br>of randomized and<br>non-randomized<br>trials|COVID-19<br>Treatment,<br>Antiretrovirals|
|The<br>use<br>of<br>acupuncture<br>in<br>patients<br>with<br>Raynaud’s<br>syndrome:<br>A<br>systematic<br>re-<br>view<br>and<br>meta-analysis<br>of<br>randomized<br>controlled<br>trials<br>[10.1177/09645284221076504]|RAYNAUDS|942 (6)|Systematic<br>review<br>and<br>meta-analysis<br>of randomized con-<br>trolled trials|Raynaud’s<br>Syndrome,<br>Acupuncture|
|Comparative<br>efficacy<br>of<br>ad-<br>juvant<br>non-opioid<br>analgesia<br>in<br>adult<br>cardiac<br>surgical<br>pa-<br>tients: A network meta-analysis<br>[10.1053/j.jvca.2023.03.018]|NOA|14,771<br>(354)|Systematic<br>review<br>and network meta-<br>analysis of random-<br>ized controlled tri-<br>als|Post-Operative<br>Pain, Analgesics|
|Assessing the research landscape<br>and utility of LLMs in the clin-<br>ical setting: protocol for a scop-<br>ing review<sup>_∗_</sup>|LLM|2,870<br>(23)|Scoping review|Machine Learn-<br>ing<br>in<br>Clinical<br>Medicine|
|**Total**|-|24,307<br>(538)|-|-|

> _∗_ Registered with OSF, not yet published: https://osf.io/498k6. 

```
prompt<-instructions+title+abstract+inclusioncriteria\
```

```
+exclusioncriteria
```

```
decision<-GPT(prompt)
```

```
row[‘decision’]<-decision
```

```
save(dataset)
```

5 

Table 2: Data formatting for the Python script automating screening with the GPT API. All non-English characters were removed prior to analysis. 

|Data|Columns|
|---|---|
|`df_info`|`Dataset Name` (str): name of dataset<br>`Inclusion Criteria` (str): screening inclusion criteria<br>`Excusion Criteria` (str): screening exclusion criteria|
|`dataset`<sup>_∗_</sup>|`title` (str): paper title<br>`abstract` (str): paper abstract|

> _∗_ The name of `dataset` must match `Dataset Name` in `df` ~~`i`~~ `nfo` . 

### **2.3 Assessment and Data Analysis** 

After the app was run on all datasets included in our analysis, the following metrics were computed: absolute agreement, sensitivity for decision tags, and a classification report returned by scikit-learn. 

A subset of the results was selected for GPT to explain its reasoning. The following prompt was appended to the beginning of the original prompt given to the API: “Explain your reasoning for the decision given with the information below.” The human and GPT decisions were appended to the end of the prompt. A subset of incorrect results was selected for GPT to reflect on its incorrect answers. The following prompt was appended to the beginning of the original prompt given to the API: “Explain your reasoning for why the decision given was incorrect with the information below.” The human and GPT decisions were appended to the end of the prompt. The results are tabulated in Table 4. 

## **3 Results** 

The overall accuracy of GPT was 0.91, the sensitivity of included papers was 0.76, and the sensitivity of excluded papers was 0.91 (Table [results], Fig. [confusion matrix]). On the NOA dataset (n=14,771 with 354 included abstracts), the model ran for 643m 50.8s with an approximate cost of 25 USD. The dataset characteristics are detailed in Table 1, the model performance is in Table 3 and visualized in Fig. 2, and the reasoning from GPT is tabulated in Table 4. 

6 

Table 3: Performance of GPT in screening titles and abstracts against a human reviewer ground truth. Kappa (Human) is the agreement between two independent human reviewers. Kappa (Screen) is the agreement between GPT and the final papers included/excluded in each dataset. 

|Dataset|Accuracy|Sensitivity<br>(Included)|Sensitivity<br>(Excluded)|Kappa<br>(Human)|Kappa<br>(Screen)|
|---|---|---|---|---|---|
|IVM|0.748|0.686|0.756|0.72|0.26|
|SSRI|0.846|0.966|0.949|0.58|0.21|
|LPVR|0.949|0.593|0.862|0.51|0.25|
|RAYNAUDS|0.965|0.833|0.966|0.91|0.22|
|NOA|0.895|0.782|0.898|0.35|0.23|
|LLM|0.943|1.000|0.942|0.69|0.21|
|Total (Weighted Average)|0.907|0.764|0.910|-|-|

7 

Figure 2: Confusion matrices for the included and excluded papers for all datasets (A-F) and the overall performance (G). 

8 

|Decision and Reasoning<br>**Human:** Included<br>**GPT:** Included<br>**Reasoning:** The study meets all of the inclusion criteria. It is a randomized<br>controlled trial that compares ivermectin against standard of care treatment<br>in adult COVID-19 patients. The study reports outcomes related to time to<br>viral clearance and adverse events. Additionally, the study is published in a<br>peer-reviewed journal. Therefore, the article should be included in the review<br>paper.|**Human:** Excluded<br>**GPT:** Excluded<br>**Reasoning:** The article does not meet any of the inclusion criteria or ex-<br>clusion criteria listed. It is not a randomized controlled trial or comparative<br>cohort study, it does not compare ivermectin against standard of care or control<br>group/placebo, it does not include adult COVID-19 inpatients and/or outpa-<br>tients, and it does not report any of the specified outcomes. Additionally, there<br>is no indication that the article is non-peer-reviewed. Therefore, the article is<br>excluded.|**Human:** Included<br>**GPT:** Excluded<br>**Reasoning:** The article meets all of the inclusion criteria and none of the<br>exclusion criteria, therefore it should be included in the review paper.<br>**Reflection:** The given decision of excluding the article is incorrect. The ar-<br>ticle meets all the inclusion criteria as it is a non-randomized comparative<br>cohort study that compares ivermectin against standard of care or control<br>group/placebo, includes adult COVID-19 inpatients, and reports mortality in-<br>cidence. The article does not use ivermectin for prophylaxis of COVID-19 and<br>is a peer-reviewed article. Therefore, the correct decision should be ”Included”.<br>**Human:** Excluded<br>**GPT:** Included<br>**Reasoning:**<br>The study is not a randomized controlled trial or a non-<br>randomized comparative cohort study, which is an inclusion criteria. Therefore,<br>the article does not meet all inclusion criteria and must be excluded.<br>**Reflection:** As per the given inclusion and exclusion criteria, the decision<br>given is incorrect. The abstract does not mention the use of ivermectin in any<br>of the studies. Therefore, the article cannot be included based on the inclusion<br>criteria.|
|---|---|---|
|Prompt<br>**Title:** Use of ivermectin in the treatment of Covid-19: A pilot trial<br>**Abstract:** Objectives: In this randomized open-label trial pilot study<br>we assessed the antiviral effects and safety of various doses of ivermectin<br>in patients with mild clinical symptoms of COVID-19. Method(s): Pa-<br>tients were randomly assigned to receive standard of care (SOC) treat-<br>ment at hospital admission...|**Title:** What does the COVID-19 pandemic mean for the next decade of<br>onchocerciasis control and elimination?<br>**Abstract:** Background: Mass drug administration (MDA) of ivermectin<br>for onchocerciasis has been disrupted by the coronavirus disease 2019<br>(COVID-19) pandemic. Mathematical modelling can help predict how<br>missed/delayed MDA will affect short-term epidemiological trends and<br>elimination prospects by 2030...|**Title:** Use of Ivermectin Is Associated With Lower Mortality in Hos-<br>pitalized Patients With Coronavirus Disease 2019: The Ivermectin in<br>COVID Nineteen Study<br>**Abstract:** Background: Ivermectin was shown to inhibit severe acute<br>respiratory syndrome coronavirus 2 replication in vitro, which has led<br>to off-label use, but clinical efficacy has not been described previously.<br>Research Question: Does ivermectin benefit hospitalized coronavirus dis-<br>ease 2019 (COVID-19) patients?...<br>**Title:** What to expect from different drugs used in the treatment of<br>COVID-19: A study on applications and in vivo and in vitro results<br>**Abstract:** The end of 2019 was marked by the emergence of a new<br>type of coronavirus (SARS-CoV-2), which has killed more than 240,000<br>people...|

9 

## **4 DISCUSSION** 

In this study, we assessed the performance of the OpenAI GPT API in the context of clinical review paper inclusion/exclusion criteria selection. The data showed that the overall accuracy of the app was 0.91, indicating a high level of agreement between the app’s decisions and the reference standard. The sensitivity of included papers was 0.76, suggesting that the app had moderate performance in correctly identifying relevant papers (Table 3, Fig. 2). The sensitivity of excluded papers was 0.91, demonstrating that the app was effective in excluding irrelevant papers. These results highlight the potential of the GPT API to support the clinical review process. 

### **4.1 Implications of GPT API’s Performance in the Review Process** 

The GPT API’s performance has several implications for the efficiency and consistency of clinical review paper inclusion/exclusion criteria selection. By prioritizing the workflow and acting as an aid rather than a replacement for researchers and reviewers, the GPT API has the potential to streamline the review process. This enhanced efficiency could save valuable time and effort for researchers and clinicians, allowing them to focus on more complex tasks and in-depth analysis. Further, the API does not require pretraining on the user’s end and can provide reasoning for its decision to either include or exclude papers, an aspect traditional natural language processing algorithms lack in automated or semi-automated paper screening (Table 4). Interestingly, upon being asked to explain its reasoning for a subset of incorrect classifications, the GPT API corrected its initial decision. Ultimately, this increased efficiency paired with reasoning capabilities could contribute to the overall quality of clinical reviews, leading to more accurate and reliable conclusions in medical research. 

The use of the GPT API in the review process could also promote consistency in the selection of relevant papers. By automating certain aspects of the process and acting as an aid to researchers and clinicians, the API can streamline the review process and help reduce the potential for human error and bias, leading to more objective and reliable results [24]. This increased consistency could, in turn, improve the overall quality of the evidence synthesized in clinical reviews, providing a more robust foundation for medical decision-making and the development of clinical guidelines. 

The GPT API’s potential as a decision tool becomes particularly valuable when resources are limited. In such situations, the API can be employed as a first-pass decision aid, streamlining the review process and allowing human screeners to focus on a smaller, more relevant subset of papers. By automating the initial screening process, the API can help reduce the workload for researchers and clinicians, enabling them to allocate their 

10 

time and effort more efficiently. 

Using the GPT API as a first-pass decision aid can also help mitigate the risk of human error and bias in the initial screening phase, promoting a more objective and consistent selection of papers. While the API’s sensitivity for including relevant papers may not be perfect, its high specificity for excluding irrelevant papers can still provide valuable support in narrowing down the pool of potentially relevant studies [9]. This can be particularly beneficial in situations where a large number of papers need to be screened, and human resources are scarce [25]. 

### **4.2 Limitations and Challenges in Implementing GPT API in the Review Process** 

While the GPT API shows promise in streamlining the review process, it is important to acknowledge its limitations and challenges. One notable limitation is the disparity between the high specificity of 0.91 for excluding papers and the lower sensitivity of 0.76 for including papers. This discrepancy suggests that while the API is effective in excluding irrelevant papers, it may not be as proficient in identifying relevant papers for inclusion. This could lead to the omission of important studies in the review process, potentially affecting the comprehensiveness and quality of the final review. 

Therefore, the GPT API should not be considered a replacement for human expertise. Instead, it should be viewed as a complementary tool that can enhance the efficiency and consistency of the review process. Human screeners should still be involved in the final decision-making process, particularly in cases where the API’s sensitivity for including relevant papers may be insufficient [7]. By combining the strengths of the GPT API with human expertise, researchers can optimize the review process and ensure the accuracy and comprehensiveness of the final review. 

### **4.3 Future Research and Development** 

Several avenues for future research and development include refining the GPT API’s performance in the clinical review paper context, incorporating meta-data such as study type and year, and exploring few-shot learning approaches. Additionally, training a generator-discriminator model via fine-tuning could improve the API’s performance [26]. Expanding the application of the GPT API to other areas of medical research or literature review could also be explored. This would involve large language models (LLMs) for tasks such as identifying and extracting study design information, patient characteristics, and adverse events. As the maximum token length increases with future iterations of the GPT model, screening entire papers may become feasible [27]. Furthermore, exploring the use of LLMs to generate clinical review papers could be a promising research direction. 

11 

## **5 CONCLUSION** 

The GPT API shows potential as a valuable tool for improving the efficiency and consistency of clinical review paper inclusion/exclusion criteria selection. While there are limitations and challenges to its implementation, its performance in this study suggests that it could have a broader impact on clinical review paper writing and medical research. Future research and development should focus on refining the API’s performance, expanding its applications, and exploring its potential in other aspects of clinical research. 

## **ACKNOWLEDGEMENTS** 

We would like to acknowledge the following expert reviewers for providing the screening decisions in the review datasets used in this study and for agreeing to make the datasets publicly available: Abhinav Pillai, Mike Paget, Christopher Naugler, Kiyan Heybati, Fangwen Zhou, Myron Moskalyk, Saif Ali, Chi Yi Wong, Wenteng Hou, Umaima Abbas, Qi Kang Zuo, Emma Huang, Daniel Rayner, Cristian Garcia, Harikrishnaa Ba Ramaraju, Oswin Chang, Zachary Silver, Thanansayan Dhivagaran, Elena Zheng, Shayan Heybati. 

## **CONFLICT OF INTEREST** 

The authors declare that there is no conflict of interest. 

## **FUNDING** 

This study was not funded. 

## **CREDIT AUTHOR STATEMENT** 

**Eddie Guo:** Conceptualization, methodology, software, formal analysis, investigation, writing - original draft, writing - review & editing, visualization, supervision, project administration; **Mehul Gupta:** Conceptualization, methodology, investigation, writing - original draft, writing - review & editing, supervision, project administration; **Jiawen Deng:** Methodology, software, formal analysis, investigation, data curation, writing - original draft, visualization; **Ye-Jean Park:** Methodology, formal analysis, investigation, data curation, writing - original draft, visualization; **Mike Paget:** Writing - reviewing & editing; **Christopher Naugler:** Writing - review & editing 

12 

## **References** 

- [1] Sargeant JM, O’Connor AM. Scoping Reviews, Systematic Reviews, and MetaAnalysis: Applications in Veterinary Medicine. _Front Vet Sci_ 2020;7:11. 

- [2] Garritty C, Stevens A, Hamel C, et al. Knowledge Synthesis in Evidence-Based Medicine. _Semin Nucl Med_ 2019;49(2):136–144. 

- [3] Luchini C, Veronese N, Nottegar A, et al. Assessing the quality of studies in metaresearch: Review/guidelines on the most important quality assessment tools. _Pharm Stat_ 2021;20(1):185–195. 

- [4] Gartlehner G, Affengruber L, Titscher V, et al. Single-reviewer abstract screening missed 13 percent of relevant studies: a crowd-based, randomized controlled trial. _J Clin Epidemiol_ 2020;121:20–28. 

- [5] Fletcher J. What is heterogeneity and is it important? _BMJ_ 2007;334(7584):94–96. 

- [6] Higgins JPT, Thomas J, Chandler J, et al., editors. Cochrane Handbook for Systematic Reviews of Interventions (v6.2). The Cochrane Collaboration, 2021. 

- [7] Chai KEK, Lines RLJ, Gucciardi DF, et al. Research Screener: a machine learning tool to semi-automate abstract screening for systematic reviews. _Syst Rev_ 2021; 10(1):93. 

- [8] Tuijn S, Janssens F, Robben P, et al. Reducing interrater variability and improving health care: a meta-analytical review. _J Eval Clin Pract_ 2012;18(4):887–895. 

- [9] Rathbone J, Carter M, Hoffmann T, et al. Better duplicate detection for systematic reviewers: evaluation of Systematic Review Assistant-Deduplication Module. _Syst Rev_ 2015;4(1):6. 

- [10] Polanin JR, Pigott TD, Espelage DL, et al. Best practice guidelines for abstract screening large-evidence systematic reviews and meta-analyses. _Res Synth Methods_ 2019;10(3):330–342. 

- [11] Marshall IJ, Wallace BC. Toward systematic review automation: a practical guide to using machine learning tools in research synthesis. _Syst Rev_ 2019;8(1):163. 

- [12] Marshall IJ, Trikalinos TA, Soboczenski F, et al. In a pilot study, automated realtime systematic review updates were feasible, accurate, and work-saving. _J Clin Epidemiol_ 2023;153:26–33. 

- [13] Blaizot A, Veettil SK, Saidoung P, et al. Using artificial intelligence methods for systematic review in health sciences: A systematic review. _Res Synth Methods_ 2022; 13(3):353–362. 

13 

- [14] Marshall IJ, Kuiper J, Banner E, et al. Automating Biomedical Evidence Synthesis: RobotReviewer. _Proc Conf Assoc Comput Linguist Meet_ 2017;2017:7–12. 

- [15] Marshall IJ, Nye B, Kuiper J, et al. Trialstreamer: A living, automatically updated database of clinical trial reports. _J Am Med Inform Assoc_ 2020;27(12):1903–1912. 

- [16] Marshall IJ, Kuiper J, Wallace BC. RobotReviewer: evaluation of a system for automatically assessing bias in clinical trials. _J Am Med Inform Assoc_ 2016;23(1):193– 201. 

- [17] Nye B, Nenkova A, Marshall I, et al. Trialstreamer: Mapping and Browsing Medical Evidence in Real-Time. In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics: System Demonstrations. Association for Computational Linguistics, Online, 63–69. 

- [18] Moreno-Garcia CF, Jayne C, Elyan E, et al. A novel application of machine learning and zero-shot classification methods for automated abstract screening in systematic reviews. _Decision Analytics Journal_ 2023;6(100162):100162. 

- [19] Wallace BC, Trikalinos TA, Lau J, et al. Semi-automated screening of biomedical citations for systematic reviews. _BMC Bioinformatics_ 2010;11:55. 

- [20] Ouzzani M, Hammady H, Fedorowicz Z, et al. Rayyan-a web and mobile app for systematic reviews. _Syst Rev_ 2016;5(1):210. 

- [21] Olofsson H, Brolund A, Hellberg C, et al. Can abstract screening workload be reduced using text mining? User experiences of the tool Rayyan. _Res Synth Methods_ 2017;8(3):275–280. 

- [22] Shree P. GPT models explained. Open AI’s GPT-1,GPT-2,GPT-3. `https://medium.com/walmartglobaltech/the-journey-of-open-ai-gptmodels-32d95b7b7fb2` , 2020. Accessed: 2023-4-19. 

- [23] O’Mara-Eves A, Thomas J, McNaught J, et al. Using text mining for study identification in systematic reviews: a systematic review of current approaches. _Syst Rev_ 2015;4(1):5. 

- [24] Zhang Y, Liang S, Feng Y, et al. Automation of literature screening using machine learning in medical evidence synthesis: a diagnostic test accuracy systematic review protocol. _Syst Rev_ 2022;11(1):11. 

- [25] van de Schoot R, de Bruin J, Schram R, et al. An open source machine learning framework for efficient and transparent systematic reviews. _Nature Machine Intelligence_ 2021;3(2):125–133. 

14 

- [26] Fine-tuning a classifier to improve truthfulness. `https://help.openai.com/en/ articles/5528730-fine-tuning-a-classifier-to-improve-truthfulness` . Accessed: 2023-4-20. 

- [27] What is the difference between the GPT-4 models? `https://help.openai.com/en/ articles/7127966-what-is-the-difference-between-the-gpt-4-models` . Accessed: 2023-4-19. 

15 

