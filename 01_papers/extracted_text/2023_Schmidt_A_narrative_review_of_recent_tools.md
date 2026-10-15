Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

Contents lists available at ScienceDirect 

Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 

journal homepage: http://www.elsevier.com/locate/zefq 

Schwerpunktreihe / Special Section: ‘‘Living systematic reviews and living guideline recommendations to manage dynamically evolving evidence in health care” 

A narrative review of recent tools and innovations toward automating living systematic reviews and evidence syntheses 

Ein narrativer Review zu aktuellen Tools und innovativen Ansätzen zur Automatisierung von lebendem systematischen Übersichtsarbeiten und Evidenzsynthesen 

Lena Schmidt<sup>a,b,⇑</sup> , Mark Sinyor<sup>c,d</sup> , Roger T. Webb<sup>e,f</sup> , Christopher Marshall<sup>g</sup> , Duleeka Knipe<sup>h</sup> , Emily C. Eyles<sup>h,i</sup> , Ann John<sup>j,k</sup> , David Gunnell<sup>h,l</sup> , Julian P.T. Higgins<sup>h,i,l</sup> 

> a National Institute for Health and Care Research Innovation Observatory, Population Health Sciences Institute, Newcastle University, Newcastle, UK 

> b Sciome LLC, Research Triangle Park, North Carolina, USA 

> c Department of Psychiatry, Sunnybrook Health Sciences Centre, Toronto, Canada 

> d Department of Psychiatry, University of Toronto, Toronto, Canada 

> e Division of Psychology and Mental Health, The University of Manchester, Manchester, UK 

> f National Institute for Health and Care Research Greater Manchester Patient Safety Translational Research Centre (NIHR GM PSTRC), Manchester, UK 

> g York Health Economics Consortium, University of York, York, UK 

> h Population Health Sciences, Bristol Medical School, University of Bristol, Bristol, UK 

> i The National Institute of Health and Care Research Applied Research Collaboration West (NIHR ARC West), University Hospitals Bristol NHS Foundation Trust, Bristol, UK 

> j Population Data Science, Swansea University, Swansea, UK 

> k Public Health Wales NHS Trust, Wales, UK 

> l The National Institute of Health and Care Research Biomedical Research Centre, University Hospitals Bristol NHS Foundation Trust and the University of Bristol, Bristol, UK 

# a r t i c l e i n f o a b s t r a c t 

|Article History:<br>Received: 14 December 2022<br>Received in revised form: 19 June 2023<br>Accepted: 25 June 2023<br>Available online: 16 August 2023|Living reviews are an increasingly popular research paradigm. The purpose of a ‘living’ approach is to<br>allow rapid collation, appraisal and synthesis of evolving evidence on an important research topic,<br>enabling timely influence on patient care and public health policy. However, living reviews are time-<br>and resource-intensive. The accumulation of new evidence and the possibility of developments within<br>the review’s research topic can introduce unique challenges into the living review workflow.|
|---|---|
||To investigate the potential of software tools to support living systematic or rapid reviews, we present|
|Keywords:<br>Living systematic review<br>Living evidence<br>Automation<br>Machine learning|<br>a narrative review informed by an examination of tools contained on the Systematic Review Toolbox<br>website. We identified 11 tools with relevant functionalities and discuss the important features of these<br>tools with respect to different steps of the living review workflow. Four tools (NestedKnowledge, SWIFT-<br>ActiveScreener, DistillerSR, EPPI-Reviewer) covered multiple, successive steps of the review process, and|
|Text mining|the remaining tools addressed specific components of the workflow, including scoping and protocol for-|
|Systematic review|mulation, reference retrieval, automated data extraction, write-up and dissemination of data.|
|Evidence mapping<br>Guideline development|We identify several ways in which living reviews can be made more efficient and practical. Most of<br>these focus on general workflow management, or automation through artificial intelligence and<br>machine-learning, in the screening process. More sophisticated uses of automation mostly target living<br>rapid reviews to increase the speed of production or evidence maps to broaden the scope of the map.<br>We use a case study to highlight some of the barriers and challenges to incorporating tools into the living<br>review workflow and processes. These include increased workload, the need for organisation, ensuring<br>timely dissemination and challenges related to the development of bespoke automation tools to facilitate<br>the review process. We describe how current end-user tools address these challenges, and which knowl-<br>edge gaps remain that could be addressed by future tool development.<br>Dedicated web presences for automatic dissemination of in-progress evidence updates, rather than<br>solely relying on peer-reviewed journal publications, help to make the effort of a living evidence synthe-<br>sis worthwhile. Despite offering basic living review functionalities, existing end-user tools could be|

> ⇑ Corresponding author: Lena Schmidt, MSc., NIHR Innovation Observatory, 3 Science Square, Newcastle Helix, Newcastle University, NE4 5TG, UK. E-Mail: lena.schmidt@io.nihr.ac.uk (L. Schmidt). 

> https://doi.org/10.1016/j.zefq.2023.06.007 

> 1865-9217/� 2023 Published by Elsevier GmbH. 

This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/). 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

66 

further developed to be interoperable with other tools to support multiple workflow steps seamlessly, to address broader automatic evidence retrieval from a larger variety of sources, and to improve dissemination of evidence between review updates. 

# a r t i k e l i n f o 

# z u s a m m e n f a s s u n g 

Artikel-Historie: Eingegangen: 14. Dezember 2022 Revision eingegangen: 19. Juni 2023 Akzeptiert: 25. Juni 2023 Online gestellt: 16. August 2023 

Schlüsselwörter: Living Review Lebende systematische Übersichtsarbeit Lebende Evidenz Automatisierung Machinelles Lernen Text Mining Systematische Übersichtsarbeit Evidence Mapping Leitlinienentwicklung 

Lebende systematische Übersichtsarbeiten oder „Living Reviews” werden zu einem immer beliebteren Forschungsparadigma. Der Zweck des lebenden Ansatzes ist die rasche Zusammenstellung, Bewertung und Synthese der sich entwickelnden Evidenz für besonders wichtige Forschungsthemen, wodurch eine rechtzeitige Einflussnahme auf die Patientenversorgung und die öffentliche Gesundheitspolitik ermöglicht wird. Es liegt jedoch in der Natur der Sache, dass sie zeit- und ressourcenintensiv sind. Die Generierung neuer Erkenntnisse und die Entwicklungen innerhalb des Forschungsthemas jedes Reviews können den Arbeitsablauf vor einzigartige Herausforderungen stellen. 

Um das Potenzial von Softwaretools zur Unterstützung von Living Reviews zu untersuchen, haben wir die auf der Website „Systematic Review Toolbox” enthaltenen Tools untersucht und 11 Tools mit relevanten Funktionen für systematische Übersichtsarbeiten und Rapid Reviews ausgewählt. Wir erörtern die wichtigen Merkmale dieser Tools im Hinblick auf die verschiedenen Schritte des Arbeitsablaufs bei der Erstellung eines Living Reviews. Vier Tools (NestedKnowledge, SWIFT-ActiveScreener, DistillerSR, EPPIReviewer) deckten mehrere aufeinanderfolgende Schritte des Reviewprozesses ab, während die übrigen Tools auf spezifische Komponenten des Arbeitsablaufs fokussieren, darunter Scoping und Protokollformulierung, Literatursuche, automatische Datenextraktion, Verfassen oder Veröffentlichung und Disseminierung der Daten. Es gibt verschiedene Möglichkeiten, die Effizienz und Praktikabilität von Living Reviews zu verbessern. Die meisten davon konzentrieren sich auf die Automatisierung durch künstliche Intelligenz und maschinelles Lernen, was vor allem für lebende Rapid Reviews von Vorteil ist. Lebende systematische Übersichtsarbeiten profitieren vor allem von allgemeinem Workflow-Management, um die Effizienz des Arbeitsprozesses zu steigern. Im Rahmen einer Fallstudie erörtern wir Hindernisse und Herausforderungen, die den Arbeitsablauf und die Prozesse eines Living Reviews beeinflussen, wie z. B. eine erhöhte Arbeitsbelastung oder Herausforderungen im Zusammenhang mit der Organisation und Veröffentlichung. Wir beschreiben, wie aktuelle Tools diese Probleme angehen und welche Wissenslücken noch bestehen, die durch die zukünftige Entwicklung von Tools geschlossen werden könnten. 

Dedizierte Webpräsenzen für das automatische Visualisieren und Teilen von Aktualisierungen der laufenden Evidenz tragen dazu bei, dass sich der Aufwand für eine lebende Evidenzsynthese lohnt, anstatt sich ausschließlich auf Veröffentlichungen in Fachzeitschriften zu stützen. Obwohl die bestehenden Tools grundlegende Funktionen für einen Living Review bieten, sollten sie weiterentwickelt werden, um mit anderen Tools interoperabel zu sein,um mehrere Arbeitsschritte nahtlos zu unterstützen, um eine breitere automatische Evidenzsuche aus einer größeren Vielfalt von Quellen zu ermöglichen und um die Verbreitung von Evidenz zwischen Aktualisierungen der Reviews zu verbessern. 

## Introduction 

A living systematic review (LSR) involves continuous or regular updating of the review by monitoring newly published research [1,2]. The major strength of living reviews is that they include the most recent evidence on a given topic. However to achieve this the review requires processes that can create challenges beyond the boundaries of traditional systematic reviews (SR), evidence maps or guideline development. The living research format is a rapidly evolving paradigm, due to its novelty and its potential for including automation in review workflows [3]. 

The benefits of taking a LSR approach depend on the topic and the specific public health, societal or other contextual circumstances. In general, LSRs are most useful when there is a need for timely, up-to-date evidence on a given topic [1]. This may be the case, for example, during public health emergencies following disasters such as earthquakes, economic instabilities and pandemics, or for important medical topics with a rapidly evolving evidence base. 

The COVID-19 pandemic provided particular motivation for living reviews because of the rapidly accumulating evidence on transmission, outcomes and efficacy of treatments or vaccines. Several living systematic reviews were set up, particularly in the spring of 2020, to monitor emerging evidence to inform decision making [4]. For urgent research topics such as emerging pandemics, there 

may also be a need for other rapid living review methodologies, such as living evidence maps or living rapid reviews [5], with more extensive use of automation and streamlined procedures. 

Living reviews are time-consuming and onerous to conduct, as they require constant updates and monitoring of published 

Figure 1. Selection of relevant tools for the discussion in this paper. 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

67 

research and/or publicly available data [2]. Furthermore, living reviews of evolving topics may be less reliable than traditional SRs. A review’s included evidence may be affected by changes in study quality over time [6,7]. Reviewers need to find, and justify, a balance between the importance of rapid dissemination of findings to support evidence-based responses and the time taken to critique each paper thoroughly, especially when including outputs such as pre-prints that have not been peer-reviewed. 

Automation of tasks within a review’s workflow can help to make them less time intensive and cumbersome. The general idea of integrating automation into SR workflows is no longer novel. As noted by Adams et al. [8], automation can be integrated into the (often unduly lengthy) SR process to facilitate regular maintenance and updating of evidence [8]. With increasing success, tool developers and health data scientists have integrated active-learning methods for title and abstract screening [9] and developed tools featuring machine-learning, deep-learning, or SR workflow management [10,11]. Scott et al. [11] conducted a survey of automation tool-use and found that systematic reviewers who use tools do perceive increased efficiency in the SR process. However, a lack of knowledge of available tools, their cost, as well as missing flexibility in review set-up and technical issue also often lead to the abandonment of tools [11]. Deep learning and machine learning have been used for assisting with the more complicated and time-intensive tasks of extracting and normalizing data that usually need to be hand curated [12]. Most of these methods were developed to expedite the SR process, and a small number of them are already integrated into commercial or into open-source software applications [13]. 

Here we present a narrative review of tools to facilitate living reviews that are published and available to researchers at the time of writing. We aim to provide an overview of current automation and software tools that help review authors to proceed with optimal efficiency when conducting any kind of living evidence synthesis. We examine several features that tools might offer for supporting living evidence projects, including manual, semiautomated, and fully automated approaches. The paper is part of a special series as a collaboration between Cochrane Germany and the journal Zeitschrift für Evidenz, Fortbildung und Qualität im Gesundheitswesen. It contributes to the section entitled ‘‘Living systematic reviews and living guideline recommendations to manage dynamically evolving evidence in health care” [14]. 

We describe tools according to different components of the living review workflow: protocol formulation and scoping, reference retrieval, screening, data extraction and quality/biasassessments, synthesis, visualisation and dissemination of data, and other resources or platforms. We include tools that address or (semi-)automate each part of the workflow, describing mature software tools that are ready to be used by researchers in academia and industry, whilst also introducing novel or positively disruptive advances and ideas that could enhance workflows as they are currently defined. We examine automation approaches in the light of practical challenges and barriers that arise when conducting living reviews in practice. We also discuss how living reviews can benefit from automation and highlight current research findings in areas where tools are lacking. 

To conclude, we discuss research gaps, challenges, and caveats associated with automation tools, and use a case study from our own work to highlight some of the practical challenges and barriers to implementing and using a reliable living review tool. The case study is a living review of the impact of COVID-19 on selfharm and suicidal behaviour, which involved daily monitoring of evidence for two years at the height of the pandemic [15]. We dis- 

cuss changes that took place between 2020 and 2022 to address missing tools and automation for living reviews, both in general and in the context of what we learned as part of the case study. 

## Methods 

We identified tools from the Systematic Review Toolbox website (Figure 1).<sup>1</sup> The Systematic Review Toolbox is a living repository of tools for the automation of literature reviews that is continually updated via literature searches and suggestions by its users. The Toolbox contains software tools, packages, and guidelines or quality assessment tools for SR [16]. We retrieved the complete content of the Toolbox on 25 April 2022. A single author (LS) reviewed all 347 records and selected representative tools for different steps in the living review workflow. For each tool, we considered whether it could facilitate one or more parts of the living review workflow by offering either automation (or semi-automation) or other valuable contributions to the workflow. To do this we examined tool titles and short descriptions within the toolbox, as well as publications, websites and blogs related to each tool. We sought specific mentions of living-review-related functionalities within these sources. On websites, we sought indications that the tool was currently available and functional (see Figure 1). 

We prioritised tools for inclusion in the review that had descriptions of automation for multiple steps of the review process and tools that implemented novel or unique automation approaches, even if living reviews were not directly mentioned in the publication or if the descriptions were sourced from a tool’s website or blog. Our selection criteria were intentionally broad, to enable inclusion of tools that do not explicitly describe living reviews in a peer-reviewed article but may nevertheless have recently added functionalities useful for living review workflows. 

We excluded tools with low functionality or without automation (such as Covidence) or tools that are living review compatible, but not supporting multiple parts of the workflow, such as Abstrackr, focussing only on screening references which is a function covered by many tools. We furthermore excluded tools that were no longer maintained. We furthermore excluded Toolbox entries that referred to guidelines or were duplicates. A list of excluded tools and reasons is provided in the Appendix A. We did not undertake evaluation of the tools, though we discuss practical aspects of living review tool creation and usage as part of our case study instead. In March 2023 we revisited the selected tools to identify any updates or new features that may have been released. 

## Results 

We identified 11 relevant tools with automation capabilities, and three other tools or platforms that support the workflow without automation. For seven parts of the review workflow, we collected information about software features and automation and below we discuss those tools with respect to each of the workflow components. We also identified one forthcoming tool, ‘RobotReviewer LIVE’, include it as part of the existing RobotReviewer application [17]. 

Most identified tools focussed on processes related to identifying clinical trial literature, such as for SRs of randomised controlled trials, or evidence mapping of primary literature reporting on chemical risk and regulatory health assessment. We did, however, also find support for living guidelines and policymaking. Table 1 shows an overview of tools and processes discussed in the following sections, as well as giving an overview of strengths and weaknesses. 

> 1 http://systematicreviewtools.com/ (last accessed 08.03.2023) 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

68 

Table 1 

Overview of automation tools with functions of interest for living reviews. *The ‘RobotReviewer LIVE’ living review web-application was identified via a pre-print in October 2022 and published as a case-study since [17], describing an upcoming tool combining the existing Trialstreamer and RobotReviewer platforms. It is not listed in this table due to not being fully released at the time of submission of this paper. We included it as part of the discussion of the RobotReviewer family of tools. 

|Tool|Functions|Strengths|Weakness|Link|
|---|---|---|---|---|
|PubMed PICO<br>Tool|Scope/plan,<br>retrieve|Web-based, free|PICO-focussed, no automatic summary or<br>visualisations|https://pubmedhh.nlm.nih.gov/pico/<br>index.php|
|Trialstreamer*|Scope/plan,<br>retrieve|Web-based, free and open-source,<br>published evaluation|PICO and RCT-focussed, non-collaborative,<br>no visualisations|https://trialstreamer.ieai.robotreviewer.<br>net/|
|SWIFT-Review|Scope/plan|Flexible search, tagging,<br>visualisation features, free,<br>published evaluation|Desktop application, non-collaborative,<br>inbuilt tagging extendable but focusing on<br>PECO|https://www.sciome.com/swift-review/|
|DistillerSR|Retrieve, screen,<br>extract, visualise|Web-based, collaborative, mature<br>tool|License needs to be purchased, limited<br>published evaluation of methods/<br>robustness|https://www.evidencepartners.com/<br>products/distillersr-systematic-review-<br>software|
|NestedKnowledge|Retrieve, screen,<br>extract, visualise,<br>write|Web-based, collaborative, free|Limited published evaluation of methods/<br>robustness|https://nested-knowledge.com/|
|SWIFT-<br>ActiveScreener|Retrieve, screen,<br>extract, visualise|Web-based, collaborative, mature<br>tool, published evaluation|License needs to be purchased|https://www.sciome.com/swift-<br>activescreener/|
|EPPI-Reviewer|Retrieve, screen,<br>extract, visualise|Web-based, collaborative, mature<br>tool, most methods published|License needs to be purchased|https://eppi.ioe.ac.uk/eppireviewer-<br>web/home|
|RobotReviewer*|Extract|Web-based, free and open-source,<br>published evaluation|Non-collaborative|https://www.robotreviewer.net/|
|PRISMA2020|Visualise|Web-based, free and open-source|Only one visualisation and limited<br>integration with other tools|https://estech.shinyapps.io/prisma_<br>flowdiagram/|
|MAGICapp|Guideline<br>development<br>process|Web-based, free, collaborative, API<br>documented for tool integration|Focussed on guideline development|https://app.magicapp.org/#/guidelines|
|EPPI-Mapper|Visualise|Web-based, integrated with EPPI-<br>Reviewer|License needs to be purchased|https://eppi.ioe.ac.uk/cms/Default.aspx?<br>tabid=3790|
|Cochrane<br>TaskExchange,|Organise crowd-<br>work|Web-based|Focussed on work related to Cochrane<br>reviews|https://taskexchange.cochrane.org/|
|CrowdCARE|Organise crowd-<br>work|Web-based|Limited to bias/quality assessments|https://crowdcare.unimelb.edu.au/<br>index.html?g=true&ts=<br>1666711451071&page=|

## Protocol formulation and scoping 

The planning of updating schedules and the tasks carried out as part of the continual screening/updating are defined before a living review project is started, often in the form of a protocol. We consider the scoping and protocol formulation step as the first part of the workflow, to represent planning stages and to introduce tools that can help to estimate the volume and publication trends for a given review topic. 

As noted in Cochrane’s guidance, a review project should exist in living mode only if the topic is sufficiently important and the evidence-base is likely to grow rapidly, such that the main findings and conclusions of the review may change over time [1]. In the case of COVID-19 it was immediately evident that the topic was important and the amount of evidence was growing rapidly, so that most living reviews would be justified because they could deliver much-needed timely advice to healthcare providers and policymakers. However, deciding whether a review merits ‘living’ status may be less straightforward for other topics. 

In this section we discuss automation to support scoping of a topic. The motivation for automation in this step of the workflow is to deliver broad, but potentially imperfect, overviews on research topics with minimal workload for human reviewers. A scoping exercise provides broad overview of a field of research, possibly including the estimated quality and/or quantity of studies, and can be useful to inform review planning and protocol development steps, such as deciding the update-frequency for the living project. These tools are applicable to the scoping phase of LSRs and any other kind of living review methodology. 

Tools: We identified two tools that can help reviewers to scope potential living review topics by PICO (participants, interventions, comparators and outcomes) and to anticipate the workload for a review of randomized controlled trials. The PubMed PICO Tool 

[18] and Trialstreamer [19] are both web-based search engines that index the PubMed dataset. 

Both tools use fully automated PICO labels and use classifications of study types to present first the evidence most likely to be relevant. The PubMed PICO Tool lets the user enter search terms for each PICO element and uses study-type filters to reduce the number of hits [18]. Trialstreamer is an open-source platform that offers PICO-based search for RCTs, using a fully data-mined and regularly updated version of PubMed data. These tools are not intended to replace reference retrieval, but they have been shown to be useful for estimating trends in the literature using minimal human input [19]. Nye et al. [20] demonstrated the feasibility of doing this in a case study, by using Trialstreamer to identify interventions for people with diabetes. Trialstreamer quantified the number of trials over time, and the authors demonstrated in a case study that it can help to make an imperfect but rapid automated assessment about the scope and quality of the available evidence [20]. 

While these two tools focus on PICOs to increase the efficiency of estimating evidence volumes for reviews of randomized controlled trials, systematic research extends beyond the field of clinical trials, into areas such as chemical risk and environmental health assessments. These topics would generally necessitate filtering or tagging by population, exposure/control, and outcomes (PECO) to gauge the volume of evidence for the given SR or evidence-mapping topic [21]. Established tools that facilitate project planning and protocol formulation in the field of evidencebased toxicology and evidence mapping commonly rely on text mining and tagging of references with respect to PECOs. SWIFTReview, for example, allows users to apply text mining and to categorize references into groups. Similar to Trialstreamer, the aim of this process is to break down large sets of literature into smaller groups of evidence that can be assessed more rapidly. This usually 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

69 

includes filtering for evidence streams within populations (e.g. whether study participants were humans or animals), chemical groups for exposure and control groups, or outcomes via the application of systematic tagging strategies within larger datasets [21,22]. 

Research gaps and challenges for initial scoping: The scoping process before starting a living review can be very rapid when using automation tools such as Trialstreamer, PubMed PICO Tool, or SWIFT-Review. These tools are useful for identifying the studies most likely to be relevant or higher-quality research with minimal user input. They cover a range of study types, from clinical trials to animal research and environmental toxicology studies. However, the caveat remains that these extremely rapid methods of scoping a research field or reducing the amounts of studies needed to screen beforehand may produce incomplete or biased representations of the evidence landscape. 

## Reference retrieval 

Usually, reference retrieval involves experts, such as information specialists, searching multiple bibliographic databases up to a specific cut-off in time [23]. A living review requires periodic literature searches and reference retrieval, thus increasing the workload for information specialists in the absence of automation [1]. 

For the most basic living review workflow, a software tool should support identification of new references to add to an ongoing project. New references need to be retrieved, merged, and deduplicated against the existing dataset, to ensure that no references or studies already in use are deleted or overwritten. When done manually this usually involves multiple steps, using external reference-management software such as EndNote, and the process expends significant resources if repeated on a daily, weekly, or monthly schedule for multiple data sources. Therefore, an opportunity for living review tools is to automate reference retrieval, deduplication, and feeding new references into an existing screening workflow [3]. 

Tools: At the time of writing, four web-based applications with automated reference retrieval functionalities suitable for LSRs and other living review methodologies have emerged. NestedKnowledge is a new application; whereas DistillerSR, EPPI-Reviewer and SWIFT-ActiveScreener are applications that have integrated automatic reference retrieval as new features, as described on their websites and blogs (see Table 1 for sources). 

DistillerSR,<sup>2</sup> NestedKnowledge,<sup>3</sup> and SWIFT-ActiveScreener [24]<sup>4</sup> are web-based collaborative applications to manage SR and evidence-mapping workflows. They all support PubMed as a database option for automatic searches, and can automatically pull references at regular intervals, based on a user-submitted systematic search strategy. In addition to PubMed, NestedKnowledge covers the Directory of Open Access Journals and ClinicalTrials.gov, DistillerSR covers EBSCO, and SWIFT-ActiveScreener covers automatic imports from any Ovid-indexed materials for which users have institutional access. None of these tools automate reference retrieval from pre-print servers. 

We found one other end-user tool that moved beyond the traditional search-based approach to retrieving literature. EPPIReviewer [25]<sup>5</sup> uses the OpenAlex citation graph [26] to update existing projects automatically with likely relevant references.<sup>6</sup> 

However, some limitations persist when using automated reference retrieval. Automation systems might not cover all important data sources, such that manual steps are necessary, particularly for de-duplication and management of records. As with all tools, trust in the reliability of the tools and evidence from published peer-reviewed literature of adequate performance are important considerations. Automatic reference deduplication algorithms have shown acceptable performance results [27], but inconsistent evaluation results remain across datasets and in the way their performance is assessed across the literature [27–29]. It is therefore important to consider screening tools without automation features that are compatible with living review workflows. They enable users to add references manually to ongoing projects, whilst still supporting multi-user collaborative web-environments. Some tools originally developed for traditional review workflows, such as Covidence<sup>7</sup> or Abstrackr [30],<sup>8</sup> do possess the functionality to update existing projects manually and are therefore still compatible with a living review workflow. 

Research gaps and challenges for reference retrieval: Automation tools are starting to integrate different data sources for automatic reference retrieval, to decrease recurring workloads for information specialists in living systematic or rapid reviews. However, tools currently tend to focus on specific data sources. Reviewers who wish to search multiple databases, clinical trial registries or pre-print servers may still need to make compromises in methodology or update part of their evidence manually, depending on the number of databases that are available within their chosen review tool. 

When using end-user tools described in the earlier sections of this paper, users need to evaluate whether tools fit their chosen living review methodology and data sources. They also need to familiarise themselves with the respective tool and verify it works as expected to build trust to the automated methods. None of the end-user tools mentioned above have published complete explanations and evaluations of their methods for automated reference retrieval and automatic deduplication and integration of data into ongoing living reviews. This remains one of the most important research evidence and information gaps. 

## Screening 

Living reviews can yield large volumes of references that need to be screened for eligibility, depending on the topic of the research question. The mode of screening can vary. Human screening of all retrieved references on title/abstract and full-text level is the norm for SRs [23], often done in duplicate to avoid errors and to increase consistency. Rapid research methodologies such as evidence maps or rapid reviews may employ single-screening or screening on title/abstract-level only, at the author’s discretion. Many conventional SR tools now implement automation methods that reorder relevant references to the top, thus helping reviewers to find relevant references faster. The next automation step is to consider stopping screening early on the basis that no further relevant references are likely to be missed. 

Tools: We previously mentioned DistillerSR, NestedKnowledge, Abstrackr, and EPPI-Reviewer. They are web-based collaborative end-user tools that include the functionality to screen references at title/abstract and full-text level and to apply tags, take notes, 

> 2 https://v2dis-prod.evidencepartners.com/Login/Login.php (last accessed 08.03.2023) 

> 3 https://nested-knowledge.com/ (last accessed 08.03.2023) 

> 4 https://www.sciome.com/swift-activescreener/ (last accessed 08.03.2023) 

> 5 https://eppi.ioe.ac.uk/CMS/Default.aspx?alias=eppi.ioe.ac.uk/cms/er4& (last accessed 08.03.2023) 

> 6 https://eppi.ioe.ac.uk/cms/Default.aspx?tabid=3754 (last accessed 09.03.2023) 

> 7 https://www.covidence.org/ (last accessed 08.03.2023) 

> 8 http://abstrackr.cebm.brown.edu/account/login (last accessed 08.03.2023) 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

70 

and to capture data using hierarchical forms or questionnaires. They implement the principle of active learning for re-ordering references. This means that the tool uses human screening decisions on a project-by-project basis to train a machine-learning classifier in the background, to move likely relevant references to the front of the screening pile while reviewers are actively working on the review. Crucially, active learning algorithms cannot replace one human reviewer or ‘take-over’ screening, rather their function is to manipulate the order of references with the aim to enable discovery of relevant references earlier on in the screening process. 

Beyond the traditional way of full duplicate screening of references, SWIFT-ActiveScreener has implemented active learning and an additional algorithm to estimate completeness of the screening in-process and to notify reviewers when they may stop manual screening early. Reviewers can decide to stop, for instance, when they are prompted that they reach a predicted 95 or 99% inclusion rate of likely relevant references. The actual number of references that can be omitted from screening will vary on a project-by-project basis, but on average 95% of all relevant references are found after screening 40% of the total [24]. 

Novel advances such as stopping screening early need to be well evaluated and reviewers should ensure that the data and characteristics of references used to evaluate such algorithms are representative of the data likely to appear within their reviews [24]. When applied correctly, active learning and early-stopping can add value especially for living evidence maps or living rapid reviews where it may be methodologically acceptable to avoid screening every single reference. In the context of a full LSR, such machine-learning and early-stopping algorithms can be useful to reduce weekly or monthly workload by screening only the likely relevant references regularly and introducing the opportunity to catch up screening the remainder at longer intervals. 

Research gaps and challenges for reference screening: There is no shortage of reference screening tools for literature reviews, in March 2023 the Systematic Review Toolbox alone listed 46 tools<sup>9</sup> for this task. However, there are research gaps in the transparent and fair comparison of the performance of these tools, and the most recent systematic reviews addressing them are old or include relatively few of the available tools due to limitations such as limited availability and access due to licensing fees [9,31]. To provide accurate estimates of potential time-savings, large enough datasets with data from finished systematic reviews are needed [32]. Currently, a dataset with data from 24 reviews is available and has been used for the validation of several screening tools [24,33,34]. A larger dataset, as described by Muller et al. [32], would contribute towards solving current problems, such as evaluation of applicability of a tool or algorithm to different fields of literature review research. It would also facilitate inter-tool comparisons, by making evaluation results directly comparable. 

## Data extraction and quality/bias-assessments 

Living reviews are long and work-intensive projects. For reviews in living mode, data extraction and quality assessment are either done continuously, or at pre-defined intervals. Reviews that have a steady flow of incoming included studies could therefore benefit from semi-automation of data extraction from the full text [1]. 

Tools: One included tool presented information specific to the semi-automation of this component of the workflow. RobotReviewer is an open-source web-based tool using traditional 

machine-learning and neural networks to extract data and to predict risk of bias (RoB) for randomised controlled trials [12,17]. 

One previously discussed web-based search engine, Trialstreamer, is built on RobotReviewer’s methods. While other tools included in this review do support the manual extraction and appraisal of evidence, RobotReviewer, and Trialstreamer have gone furthest with the integration of automation and in making their tool and code accessible by using a transparent, well-reported, and open-source approach for validation [12,13]. One further RoB (semi)automation tool was published by Millard et al. [35], it is available as web-application to support the bias-assessment process.<sup>10</sup> These are, to the best of our knowledge, the only end-user tools with automation for this task [10]. 

At the time of writing, a pilot case study about an upcoming, but not yet publicly released, software application called ‘RobotReviewer LIVE’ was published by Marshall et al. [17]. It is designed to combine RobotReviewer and Trialstreamer’s automation in a living review tool [17]. 

Research gaps and challenges for data extraction and quality/bias-assessments: In 2022, Jardim et al. conducted a user-centred, randomised study comparing human bias judgements with RobotReviewer and assessed acceptability of the system via group discussions and feedback. When replacing a human with RobotReviewer, they found that reviewers are as likely to be in consensus with the machine’s prediction as they are with assessments from other humans. They did however also find that reviewers still preferred human-human interactions and that there is no significant interest in integrating RobotReviewer’s automation into standard SR processes. To change the current perceptions on automated data extraction and RoB assessments they suggest that there need to be further quantifications of how much time can be saved using automation, and that more independent studies are needed to assess how RobotReviewer or other such (semi)automated systems perform in practice [36]. 

It was previously discussed by Thomas et al. [3] that automated data extraction and RoB may be used to replace one human reviewer, specifically in the context of living reviews. One practical application of this has materialised, via the of the usage of Trialstreamer in a case study of automatically mapping literature in real-time [20]. 

## Synthesis 

Synthesising frequently updated reviews or reviews with many included studies is challenging. If a tool does not support the complete workflow needed for a specific project, then it is helpful to exchange data in a structured format that is compatible with other tools for downstream analysis [37]. We did not find any accessible end-user tool with automation capacity for evidence synthesis, and discuss instead recent developments and ongoing research efforts related to the topic of synthesis and sharing data for synthesis between tools in the discussion section. 

## Dissemination and visualisation of data 

In a living review project, research results are up-to-date, and as such they are most valuable when full or partial results are disseminated publicly as soon as possible or if they are otherwise made available to policymakers. This equally applies to LSRs and more rapid living review methodologies. The traditional peer-review system can be used to publish review updates, but it also introduces delays. Living review projects have therefore used custom- 

> 9 http://systematicreviewtools.com/software.php (last accessed 08.03.2023) 

> 10 http://www.datamining.org.uk/sysreview.html (last accessed 19.06.2023) 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

71 

built solutions such as interactive dashboards or websites to share the status quo of their living evidence. This is shown for example by the COVID NMA project, sharing visualisations that summarise extracted data.<sup>11</sup> The usage of pre-print servers has emerged as a potential solution for authors of living reviews. It is becoming an acceptable option for an increasing number of journals and publishers, to bridge the time-gap between manuscript submission and publication and to alleviate pressure on journals and peerreviewers to process articles expeditiously. Journals and publishing groups such as the BMJ, Frontiers, or PLOS already encourage preprints with MedRxiv<sup>12</sup> while the Lancet Group maintains its own dedicated pre-print servers for affiliated journals.<sup>13</sup> Pre-print servers are therefore very useful platforms for authors of living reviews not only to discover the latest research related to their review, but also to disseminate their own research, once their living reviews have reached a publishable format. 

However, the core-challenges pertaining to the use of pre-print servers are faced not by the authors, but rather by the audience of the literature. Readers of articles from pre-print servers will need to be aware that a pre-print may not follow high standards in terms of clarity, quality of reporting or availability of data, due to a lack of quality-control from an established publisher [6,38]. 

Tools: We found two tools that specifically focus on the dissemination of living evidence. MAGICapp is a web-application for guidelines developers. The platform support living guidelines and disseminates results directly through the application. The MAGICapp platform includes an API to connect with SR software such as EPPI-reviewer that can be used to manage various components of the review workflow.<sup>14</sup> The second tool included for evidence dissemination is EPPI-Mapper, a living evidence-mapping tool affiliated with EPPI-Reviewer. EPPI-Mapper is a web-application for interactively querying and visualizing evidence maps, or sharing living review results in real-time. Projects are publicly accessible and data can be filtered by tags and date.<sup>15</sup> 

During the past two years project-specific dashboards integrated with review software to show review data, such as the EPPI-Mapper project for evidence maps or the MAGICApp, have emerged. The usage of such dedicated software to make results accessible brings reviews to life because continuous accessibility/ usage of data is a good justification for continuous evidence updates. Similarly important, the ability to show results and to produce research outputs on a rolling and automated basis acts as motivation for reviewers, without which it may be challenging to find the necessary motivation to keep the project ‘alive’. 

We also found tools to automate or streamline the process of creating single visualisations that can be shared to communicate progress made within living review projects. Study flow diagrams, for example, are useful for visualising progress and development of the evidence between review updates [39]. In general, a PRISMA diagram can be manually created. However, to save time, the PRISMA2020<sup>16</sup> web application allows users to manually fill in a form or to upload a CSV file to create the diagram, based on the latest PRISMA2020 statement [40]. Its open-source nature and availability as R package allows integration with other tools. 

NestedKnowledge, DistillerSR and SWIFT-ActiveScreener also support automated PRISMA diagrams with functionality to recreate the diagrams as living reviews get updated. NestedKnowl- 

edge furthermore allows manual manuscript drafting within the software, similar to the way how reviewers can do write-up within Cochrane’s ReviewManager software. Through logging of user decisions, DistillerSR makes reviews audit-compatible through automatic reports. SWIFT-ActiveScreener, similar to DistillerSR, monitors progress, contributions per screener, screener- and data extraction conflicts, and make these data available as reports. 

Research gaps and practical challenges for dissemination and visualisation of data: Disseminating research data and findings can be challenging for both practical and legal reasons. 

For legal reasons, publicly sharing raw data, such as included abstracts or RIS files with included references can violate publisher’s copyrights. Sharing before publication can also foster unauthorized or uncredited use of research data, which may deter researchers from sharing results in real-time. At the same time a living project might value speed over consistency of extracted data, with quality checks not being the top priority. In this case the reviewers would consider restricting the data that is publicly shared until full quality assessment can take place. Some of these problems can be addressed by software that provides read-only online dashboards or by sharing visualisations such as PRISMA diagrams that only give overviews of the number of included studies or the number of studies that were data-extracted or categorised for any given topic. 

## Other resources and platforms 

Thomas et al. [3] discuss ‘Citizen Science’ and the opportunity of outsourcing part of a living review’s workload to the crowd. To enable this, platforms are needed to connect author teams with students, other researchers, or with interested citizens. In their paper, Thomas et al. [3] describe opportunities for breaking down living review processes into smaller and clearly-defined ‘microtasks’ and enlisting help of many volunteers, with the aim of increasing overall speed and efficiency gains in the living-reviewprocess [3]. We included two crowd-sourcing platforms that can be helpful to alleviate the burden for LSRs or other living review projects, and thus help to make them feasible and to keep them ‘alive’. The Cochrane TaskExchange<sup>17</sup> and the CrowdCARE [41]<sup>18</sup> platforms were identified and included in this narrative review because they offer the possibility to coordinate and to expedite living review processes by outsourcing work during various parts of the workflow. Cochrane TaskExchange is a platform where any type of work relevant to SRs can be advertised for crowd-sourcing and where authors can manage the process of enlisting crowdmembers for their projects. CrowdCARE is more specific in its aims, as it focuses on crowd-sourcing one of the most time-intensive review microtasks: assessment of study quality [41]. While crowdsourcing does ease the workload, reviewers should still be careful to check for consistency and to ensure that data are high-quality. 

Although we did not include guidelines and tools for quality assessment in this discussion, we found two publications that are potentially useful for authors of living reviews to guide them through the decision-making process of when to publish full review updates [42,43]. The decision as to whether a fully updated version of a review will be published is made by the review authors, and should be pre-defined or discussed in the protocol 

> 11 https://covid-nma.com/ (last accessed 08.03.2023) 

> 12 https://www.medrxiv.org/submit-a-manuscript (last accessed 08.03.2023) 

> 13 https://www.ssrn.com/index.cfm/en/the-lancet/ (last accessed 08.03.2023) 

> 14 https://app.magicapp.org/#/guidelines (last accessed 08.03.2023) 

> 15 https://eppi.ioe.ac.uk/cms/Default.aspx?tabid=3790 (last accessed 08.03.2023) 

> 16 https://www.eshackathon.org/software/PRISMA2020.html (last accessed 08.03.2023) 

> 17 https://taskexchange.cochrane.org/ (last accessed 08.03.2023) 

> 18 https://crowdcare.unimelb.edu.au/index.html?g=true&ts=1646416266186&page= (last accessed 08.03.2023) 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

72 

Figure 2. Case study and real-world challenges when implementing a living review automation tool from scratch. 

[1]. We did not identify any software tools that automatically alert authors to publish full updates, but we did identify the guidance documents and checklists that discuss SR updates, with applicability to living evidence [42,43].<sup>19</sup> 

## Discussion 

This narrative review aimed to provide an overview of current automation and software tools that help review authors to proceed with optimal efficiency when conducting any kind of living evidence synthesis. We included 11 end-user tools that address seven common workflow steps when conducting and maintaining living reviews. For each workflow step, we examined features offered by the tools that could support living evidence projects, including manual, semi-automated, and fully automated approaches to support LSRs, living rapid reviews or evidence maps. To our knowledge this is the first review focussing on living review tools. 

## Practical challenges 

No tool covered the whole living review workflow while at the same time providing a complete, transparent, and published validation of their automation methods. This suggests that there exist challenges from the perspective of software developers in designing 

and publishing such end-user tools. To highlight potential issues for living-review tool development we introduce a case study of developing and using a living review web-application tailored to a specific LSR, described in Figure 2. We developed it for a living review of the impact of COVID-19 on self-harm and suicidal behaviour, with daily monitoring of evidence between May 2020 and August 2022. In 2020 there were no existing tools to (semi-)automate this workflow, which necessitated building a custom web-framework to manage the LSR. It covers the workflow steps of reference retrieval, screening, data extraction, and visualisation with varying degrees of automation. The tool is available as open-source code repository and requires local deployment and set up,<sup>20</sup> and thus does not qualify as an end-user tool in the context of this paper. 

## Research gaps for living review automation 

The two biggest gaps in automation features were found in grouping related references referring to the same study cohorts, and in general coverage of evidence synthesis. 

Identifying published versions of pre-prints or other publications of studies was a time-consuming, manual challenge during our case study. Published methods exist, for example, to identify published articles from records included in clinical trial registries [44,45]. Smalheiser and Holt [46] describe a web-application to 

> 19 Not included in Table 1, due to being guidance documents 

> 20 https://zenodo.org/record/3871366#.ZB3BUHb7Q2w (last accessed 08.03.2023) 

L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75 

73 

link clinical trial registrations to published papers,<sup>21</sup> but to our knowledge none of the tools discussed in the scope of this narrative review include this functionality, and we were unable to implement existing open-source solutions for this problem for our case study tool in a manner that is reliable and scales well in terms of computational power. To enhance automation in living reviews, such functionalities could be expanded to include pre-print linking and to ease integration with downstream SR tools. 

Integration between tools to facilitate synthesis of data is the second research gap. Every review topic is unique, and different kinds of review methodologies (systematic, rapid, mapping) can be living and thus require different work for synthesis. For example, including the Cochrane Risk of Bias 2 tool within a tool’s supported workflow would enable integrated discussion and assessments of RoB for randomised controlled trials but would not cover non-randomised study designs. In this case it is helpful if extracted data can be imported or exported in a straightforward manner between different tools for synthesis. Common nonproprietary and freely accessible export formats across tools are RIS for references and CSV for data. These are simplified ways of making data accessible for reference management or statistical analysis with more specialised software. 

To facilitate this, standards for interoperability and data exchange between tools are needed, not only for living reviews but also for automation of literature reviews in general. Current research efforts addressing this issue are focusing on the development of complex interoperability standards such as the FHIR Resources for Evidence-Based Medicine Knowledge Assets, also known as EBMonFHIR [47], or an ongoing effort called C-TrO, to describe clinical trial data in ontology-format and to develop web-based tools for sharing and analysis to support automation in this workflow component [48,49]. 

are sufficiently flexible to adapt to changing needs and are reported in a transparent manner. There are several ways to make living reviews more feasible, most (but not all) focusing on automation and efficiency of the review process. The use of dedicated staff or crowd resources, development of automated update and monitoring systems, and the use of simplification and standardized methods are just some approaches that may help to speed up processes. Pre-prints or dedicated web-presences for automatic dissemination of in-progress evidence updates, rather than solely relying on peer-reviewed journal publications, are important to make the effort of undertaking living evidence synthesis a worthwhile endeavour. Despite offering basic living review functionalities, the RobotReviewer tool family and the four existing end-user tools (NestedKnowledge, SWIFT-ActiveScreener, DistillerSR, EPPI-Reviewer) that cover most of the workflow should still be further developed. Areas with research potential are broader evidence retrieval from different data sources, integrating automation beyond active-learning for screening, grouping multiple papers based on the same cohort of patients (or follow-up publications) under a single study, pre-print matching, and ensuring interoperability using clearly defined data-exchange standards to facilitate the creation of data sharing and dissemination pipelines. 

## Conflict of interest 

LS: This project is funded by the National Institute for Health and Care Research (NIHR) [HSRIC-2016-10009/Innovation Observatory]. The views expressed are those of the author(s) and not necessarily those of the NIHR or the Department of Health and Social Care. LS is furthermore affiliated with Sciome, LLC. Sciome’s software products are among the tools discussed in this review. All other authors declare that there is no conflict of interest. 

## Limitations 

## CRediT author statement 

The selection of tools discussed in this narrative review is limited to tools supporting, automating, or finding novel approaches to living review workflow steps. It is therefore not a complete overview of the status quo of systematic review automation, and does not fully cover tools or features of some tools that are tailored to support traditional, ‘static’ reviews. In general, all of the included tools can be used for standard systematic or rapid reviews, because the ‘living’ component of an evidence synthesis focuses on revised updating strategies of evidence within a review and it does not change review methodologies overall. Not all tools includeed in this narrative review are associated with up-to-date peerreviewed publications, and there are therefore instances where no official, transparent validation of some features of a tool is available. We provide a discussion of automation features as they are described by tool developers and include supplementary ‘soft’ sources of information such as official websites and blogs belonging to each tool. This serves to increase the chance of discovering up-to-date living review features for each tool, even if the quality of such sources is generally considered to be lower than peerreviewed publications. We discuss caveats and challenges relating to using these tools, since automation methods are not always fully described and not all evaluations done by tool providers are published transparently. 

## Conclusion 

Living reviews can evolve in parallel with the evidence that is generated for a given topic, if all processes within the workflow 

Lena Schmidt: Conceptualization, Software, Methodology, Data curation, Formal analysis, Roles/Writing – original draft; Writing – review & editing. Mark Sinyor: Methodology, Writing – review & editing. Roger T. Webb: Methodology, Writing – review & editing. Christopher Marshall: Data curation, Writing – review & editing. Duleeka Knipe: Methodology, Writing – review & editing. Emily C. Eyles: Methodology, Writing – review & editing. Ann John: Methodology, Writing – review & editing. David Gunnell: Methodology, Writing – review & editing. Julian P.T. Higgins: Supervision, Methodology, Writing – review & editing. 

## Appendix A. Supplementary data 

Supplementary data to this article can be found online at https://doi.org/10.1016/j.zefq.2023.06.007. 

---
*（備註：系統已自動截斷後續 References 引用列表，以維護上下文純淨度）*