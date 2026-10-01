## Page 1

Schwerpunktreihe / Special Section: ‘‘Living systematic reviews and living guideline recommendations to manage
dynamically evolving evidence in health care”
A narrative review of recent tools and innovations toward automating
living systematic reviews and evidence syntheses
Ein narrativer Review zu aktuellen Tools und innovativen Ansätzen zur Automatisierung
von lebendem systematischen Übersichtsarbeiten und Evidenzsynthesen
Lena Schmidt a,b,⇑, Mark Sinyor c,d, Roger T. Webb e,f, Christopher Marshall g, Duleeka Knipe h,
Emily C. Eyles h,i, Ann John j,k, David Gunnell h,l, Julian P.T. Higgins h,i,l
a National Institute for Health and Care Research Innovation Observatory, Population Health Sciences Institute, Newcastle University, Newcastle, UK
b Sciome LLC, Research Triangle Park, North Carolina, USA
c Department of Psychiatry, Sunnybrook Health Sciences Centre, Toronto, Canada
d Department of Psychiatry, University of Toronto, Toronto, Canada
e Division of Psychology and Mental Health, The University of Manchester, Manchester, UK
f National Institute for Health and Care Research Greater Manchester Patient Safety Translational Research Centre (NIHR GM PSTRC), Manchester, UK
g York Health Economics Consortium, University of York, York, UK
h Population Health Sciences, Bristol Medical School, University of Bristol, Bristol, UK
i The National Institute of Health and Care Research Applied Research Collaboration West (NIHR ARC West), University Hospitals Bristol NHS Foundation Trust, Bristol, UK
j Population Data Science, Swansea University, Swansea, UK
k Public Health Wales NHS Trust, Wales, UK
l The National Institute of Health and Care Research Biomedical Research Centre, University Hospitals Bristol NHS Foundation Trust and the University of Bristol, Bristol, UK
a r t i c l e
i n f o
Article History:
Received: 14 December 2022
Received in revised form: 19 June 2023
Accepted: 25 June 2023
Available online: 16 August 2023
Keywords:
Living systematic review
Living evidence
Automation
Machine learning
Text mining
Systematic review
Evidence mapping
Guideline development
a b s t r a c t
Living reviews are an increasingly popular research paradigm. The purpose of a ‘living’ approach is to
allow rapid collation, appraisal and synthesis of evolving evidence on an important research topic,
enabling timely inﬂuence on patient care and public health policy. However, living reviews are time-
and resource-intensive. The accumulation of new evidence and the possibility of developments within
the review’s research topic can introduce unique challenges into the living review workﬂow.
To investigate the potential of software tools to support living systematic or rapid reviews, we present
a narrative review informed by an examination of tools contained on the Systematic Review Toolbox
website. We identiﬁed 11 tools with relevant functionalities and discuss the important features of these
tools with respect to different steps of the living review workﬂow. Four tools (NestedKnowledge, SWIFT-
ActiveScreener, DistillerSR, EPPI-Reviewer) covered multiple, successive steps of the review process, and
the remaining tools addressed speciﬁc components of the workﬂow, including scoping and protocol for-
mulation, reference retrieval, automated data extraction, write-up and dissemination of data.
We identify several ways in which living reviews can be made more efﬁcient and practical. Most of
these focus on general workﬂow management, or automation through artiﬁcial intelligence and
machine-learning, in the screening process. More sophisticated uses of automation mostly target living
rapid reviews to increase the speed of production or evidence maps to broaden the scope of the map.
We use a case study to highlight some of the barriers and challenges to incorporating tools into the living
review workﬂow and processes. These include increased workload, the need for organisation, ensuring
timely dissemination and challenges related to the development of bespoke automation tools to facilitate
the review process. We describe how current end-user tools address these challenges, and which knowl-
edge gaps remain that could be addressed by future tool development.
Dedicated web presences for automatic dissemination of in-progress evidence updates, rather than
solely relying on peer-reviewed journal publications, help to make the effort of a living evidence synthe-
sis worthwhile. Despite offering basic living review functionalities, existing end-user tools could be
1865-9217/ 2023 Published by Elsevier GmbH.
This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).
⇑Corresponding author: Lena Schmidt, MSc., NIHR Innovation Observatory, 3 Science Square, Newcastle Helix, Newcastle University, NE4 5TG, UK.
E-Mail: lena.schmidt@io.nihr.ac.uk (L. Schmidt).
Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75
Contents lists available at ScienceDirect
Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ)
journal homepage: http://www.elsevier.com/locate/zefq

## Page 2

further developed to be interoperable with other tools to support multiple workﬂow steps seamlessly, to
address broader automatic evidence retrieval from a larger variety of sources, and to improve dissemina-
tion of evidence between review updates.
a r t i k e l
i n f o
Artikel-Historie:
Eingegangen: 14. Dezember 2022
Revision eingegangen: 19. Juni 2023
Akzeptiert: 25. Juni 2023
Online gestellt: 16. August 2023
Schlüsselwörter:
Living Review
Lebende systematische Übersichtsarbeit
Lebende Evidenz
Automatisierung
Machinelles Lernen
Text Mining
Systematische Übersichtsarbeit
Evidence Mapping
Leitlinienentwicklung
z u s a m m e n f a s s u n g
Lebende systematische Übersichtsarbeiten oder „Living Reviews” werden zu einem immer beliebteren
Forschungsparadigma. Der Zweck des lebenden Ansatzes ist die rasche Zusammenstellung, Bewertung
und Synthese der sich entwickelnden Evidenz für besonders wichtige Forschungsthemen, wodurch
eine rechtzeitige Einﬂussnahme auf die Patientenversorgung und die öffentliche Gesundheitspolitik er-
möglicht wird. Es liegt jedoch in der Natur der Sache, dass sie zeit- und ressourcenintensiv sind. Die
Generierung neuer Erkenntnisse und die Entwicklungen innerhalb des Forschungsthemas jedes
Reviews können den Arbeitsablauf vor einzigartige Herausforderungen stellen.
Um das Potenzial von Softwaretools zur Unterstützung von Living Reviews zu untersuchen, haben wir
die auf der Website „Systematic Review Toolbox” enthaltenen Tools untersucht und 11 Tools mit relevan-
ten Funktionen für systematische Übersichtsarbeiten und Rapid Reviews ausgewählt. Wir erörtern die
wichtigen Merkmale dieser Tools im Hinblick auf die verschiedenen Schritte des Arbeitsablaufs bei der
Erstellung eines Living Reviews. Vier Tools (NestedKnowledge, SWIFT-ActiveScreener, DistillerSR, EPPI-
Reviewer) deckten mehrere aufeinanderfolgende Schritte des Reviewprozesses ab, während die übrigen
Tools
auf
speziﬁsche
Komponenten
des
Arbeitsablaufs
fokussieren,
darunter
Scoping
und
Protokollformulierung, Literatursuche, automatische Datenextraktion, Verfassen oder Veröffentlichung
und Disseminierung der Daten.
Es gibt verschiedene Möglichkeiten, die Efﬁzienz und Praktikabilität von Living Reviews zu verbessern.
Die meisten davon konzentrieren sich auf die Automatisierung durch künstliche Intelligenz und maschi-
nelles Lernen, was vor allem für lebende Rapid Reviews von Vorteil ist. Lebende systematische Über-
sichtsarbeiten proﬁtieren vor allem von allgemeinem Workﬂow-Management, um die Efﬁzienz des
Arbeitsprozesses
zu
steigern.
Im
Rahmen
einer
Fallstudie
erörtern
wir
Hindernisse
und
Herausforderungen, die den Arbeitsablauf und die Prozesse eines Living Reviews beeinﬂussen, wie z. B.
eine erhöhte Arbeitsbelastung oder Herausforderungen im Zusammenhang mit der Organisation und
Veröffentlichung.
Wir
beschreiben,
wie
aktuelle
Tools
diese
Probleme
angehen
und
welche
Wissenslücken noch bestehen, die durch die zukünftige Entwicklung von Tools geschlossen werden
könnten.
Dedizierte Webpräsenzen für das automatische Visualisieren und Teilen von Aktualisierungen der lau-
fenden Evidenz tragen dazu bei, dass sich der Aufwand für eine lebende Evidenzsynthese lohnt, anstatt
sich ausschließlich auf Veröffentlichungen in Fachzeitschriften zu stützen. Obwohl die bestehenden Tools
grundlegende Funktionen für einen Living Review bieten, sollten sie weiterentwickelt werden, um mit
anderen Tools interoperabel zu sein,um mehrere Arbeitsschritte nahtlos zu unterstützen, um eine brei-
tere automatische Evidenzsuche aus einer größeren Vielfalt von Quellen zu ermöglichen und um die
Verbreitung von Evidenz zwischen Aktualisierungen der Reviews zu verbessern.
Introduction
A living systematic review (LSR) involves continuous or regular
updating of the review by monitoring newly published research
[1,2]. The major strength of living reviews is that they include
the most recent evidence on a given topic. However to achieve this
the review requires processes that can create challenges beyond
the boundaries of traditional systematic reviews (SR), evidence
maps or guideline development. The living research format is a
rapidly evolving paradigm, due to its novelty and its potential for
including automation in review workﬂows [3].
The beneﬁts of taking a LSR approach depend on the topic and
the speciﬁc public health, societal or other contextual circum-
stances. In general, LSRs are most useful when there is a need for
timely, up-to-date evidence on a given topic [1]. This may be the
case, for example, during public health emergencies following dis-
asters such as earthquakes, economic instabilities and pandemics,
or for important medical topics with a rapidly evolving evidence
base.
The COVID-19 pandemic provided particular motivation for liv-
ing reviews because of the rapidly accumulating evidence on trans-
mission, outcomes and efﬁcacy of treatments or vaccines. Several
living systematic reviews were set up, particularly in the spring
of 2020, to monitor emerging evidence to inform decision making
[4]. For urgent research topics such as emerging pandemics, there
may also be a need for other rapid living review methodologies,
such as living evidence maps or living rapid reviews [5], with more
extensive use of automation and streamlined procedures.
Living reviews are time-consuming and onerous to conduct, as
they require constant updates and monitoring of published
Figure 1. Selection of relevant tools for the discussion in this paper.
66
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75

## Page 3

research and/or publicly available data [2]. Furthermore, living
reviews of evolving topics may be less reliable than traditional
SRs. A review’s included evidence may be affected by changes in
study quality over time [6,7]. Reviewers need to ﬁnd, and justify,
a balance between the importance of rapid dissemination of ﬁnd-
ings to support evidence-based responses and the time taken to
critique each paper thoroughly, especially when including outputs
such as pre-prints that have not been peer-reviewed.
Automation of tasks within a review’s workﬂow can help to
make them less time intensive and cumbersome. The general idea
of integrating automation into SR workﬂows is no longer novel. As
noted by Adams et al. [8], automation can be integrated into the
(often unduly lengthy) SR process to facilitate regular maintenance
and updating of evidence [8]. With increasing success, tool devel-
opers and health data scientists have integrated active-learning
methods for title and abstract screening [9] and developed tools
featuring machine-learning, deep-learning, or SR workﬂow man-
agement [10,11]. Scott et al. [11] conducted a survey of automation
tool-use and found that systematic reviewers who use tools do
perceive increased efﬁciency in the SR process. However, a lack
of knowledge of available tools, their cost, as well as missing ﬂex-
ibility in review set-up and technical issue also often lead to the
abandonment of tools [11]. Deep learning and machine learning
have been used for assisting with the more complicated and
time-intensive tasks of extracting and normalizing data that usu-
ally need to be hand curated [12]. Most of these methods were
developed to expedite the SR process, and a small number of them
are already integrated into commercial or into open-source soft-
ware applications [13].
Here we present a narrative review of tools to facilitate living
reviews that are published and available to researchers at the time
of writing. We aim to provide an overview of current automation
and software tools that help review authors to proceed with opti-
mal efﬁciency when conducting any kind of living evidence syn-
thesis. We examine several features that tools might offer for
supporting living evidence projects, including manual, semi-
automated, and fully automated approaches. The paper is part of
a special series as a collaboration between Cochrane Germany
and the journal Zeitschrift für Evidenz, Fortbildung und Qualität
im Gesundheitswesen. It contributes to the section entitled ‘‘Living
systematic reviews and living guideline recommendations to man-
age dynamically evolving evidence in health care” [14].
We describe tools according to different components of the
living review workﬂow: protocol formulation and scoping, refer-
ence
retrieval,
screening,
data
extraction
and
quality/bias-
assessments, synthesis, visualisation and dissemination of data,
and other resources or platforms. We include tools that address
or (semi-)automate each part of the workﬂow, describing mature
software tools that are ready to be used by researchers in academia
and industry, whilst also introducing novel or positively disruptive
advances and ideas that could enhance workﬂows as they are cur-
rently deﬁned. We examine automation approaches in the light of
practical challenges and barriers that arise when conducting living
reviews in practice. We also discuss how living reviews can beneﬁt
from automation and highlight current research ﬁndings in areas
where tools are lacking.
To conclude, we discuss research gaps, challenges, and caveats
associated with automation tools, and use a case study from our
own work to highlight some of the practical challenges and barri-
ers to implementing and using a reliable living review tool. The
case study is a living review of the impact of COVID-19 on self-
harm and suicidal behaviour, which involved daily monitoring of
evidence for two years at the height of the pandemic [15]. We dis-
cuss changes that took place between 2020 and 2022 to address
missing tools and automation for living reviews, both in general
and in the context of what we learned as part of the case study.
Methods
We identiﬁed tools from the Systematic Review Toolbox web-
site (Figure 1).1 The Systematic Review Toolbox is a living repository
of tools for the automation of literature reviews that is continually
updated via literature searches and suggestions by its users. The
Toolbox contains software tools, packages, and guidelines or quality
assessment tools for SR [16]. We retrieved the complete content of
the Toolbox on 25 April 2022. A single author (LS) reviewed all
347 records and selected representative tools for different steps in
the living review workﬂow. For each tool, we considered whether
it could facilitate one or more parts of the living review workﬂow
by offering either automation (or semi-automation) or other valu-
able contributions to the workﬂow. To do this we examined tool
titles and short descriptions within the toolbox, as well as publica-
tions, websites and blogs related to each tool. We sought speciﬁc
mentions
of
living-review-related
functionalities
within
these
sources. On websites, we sought indications that the tool was cur-
rently available and functional (see Figure 1).
We prioritised tools for inclusion in the review that had
descriptions of automation for multiple steps of the review process
and
tools
that
implemented
novel
or
unique
automation
approaches, even if living reviews were not directly mentioned in
the publication or if the descriptions were sourced from a tool’s
website or blog. Our selection criteria were intentionally broad,
to enable inclusion of tools that do not explicitly describe living
reviews in a peer-reviewed article but may nevertheless have
recently added functionalities useful for living review workﬂows.
We excluded tools with low functionality or without automa-
tion (such as Covidence) or tools that are living review compatible,
but not supporting multiple parts of the workﬂow, such as
Abstrackr, focussing only on screening references which is a func-
tion covered by many tools. We furthermore excluded tools that
were no longer maintained. We furthermore excluded Toolbox
entries that referred to guidelines or were duplicates. A list of
excluded tools and reasons is provided in the Appendix A. We
did not undertake evaluation of the tools, though we discuss prac-
tical aspects of living review tool creation and usage as part of our
case study instead. In March 2023 we revisited the selected tools to
identify any updates or new features that may have been released.
Results
We identiﬁed 11 relevant tools with automation capabilities,
and three other tools or platforms that support the workﬂow with-
out automation. For seven parts of the review workﬂow, we col-
lected information about software features and automation and
below we discuss those tools with respect to each of the workﬂow
components. We also identiﬁed one forthcoming tool, ‘RobotRe-
viewer LIVE’, include it as part of the existing RobotReviewer appli-
cation [17].
Most identiﬁed tools focussed on processes related to identify-
ing clinical trial literature, such as for SRs of randomised controlled
trials, or evidence mapping of primary literature reporting on
chemical risk and regulatory health assessment. We did, however,
also ﬁnd support for living guidelines and policymaking. Table 1
shows an overview of tools and processes discussed in the follow-
ing sections, as well as giving an overview of strengths and
weaknesses.
1 http://systematicreviewtools.com/ (last accessed 08.03.2023)
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75
67

## Page 4

Protocol formulation and scoping
The planning of updating schedules and the tasks carried out as
part of the continual screening/updating are deﬁned before a living
review project is started, often in the form of a protocol. We con-
sider the scoping and protocol formulation step as the ﬁrst part
of the workﬂow, to represent planning stages and to introduce
tools that can help to estimate the volume and publication trends
for a given review topic.
As noted in Cochrane’s guidance, a review project should exist
in living mode only if the topic is sufﬁciently important and the
evidence-base is likely to grow rapidly, such that the main ﬁndings
and conclusions of the review may change over time [1]. In the
case of COVID-19 it was immediately evident that the topic was
important and the amount of evidence was growing rapidly, so
that most living reviews would be justiﬁed because they could
deliver much-needed timely advice to healthcare providers and
policymakers. However, deciding whether a review merits ‘living’
status may be less straightforward for other topics.
In this section we discuss automation to support scoping of a
topic. The motivation for automation in this step of the workﬂow
is to deliver broad, but potentially imperfect, overviews on
research topics with minimal workload for human reviewers. A
scoping exercise provides broad overview of a ﬁeld of research,
possibly including the estimated quality and/or quantity of studies,
and can be useful to inform review planning and protocol develop-
ment steps, such as deciding the update-frequency for the living
project. These tools are applicable to the scoping phase of LSRs
and any other kind of living review methodology.
Tools: We identiﬁed two tools that can help reviewers to scope
potential living review topics by PICO (participants, interventions,
comparators and outcomes) and to anticipate the workload for a
review of randomized controlled trials. The PubMed PICO Tool
[18] and Trialstreamer [19] are both web-based search engines
that index the PubMed dataset.
Both tools use fully automated PICO labels and use classiﬁca-
tions of study types to present ﬁrst the evidence most likely to
be relevant. The PubMed PICO Tool lets the user enter search terms
for each PICO element and uses study-type ﬁlters to reduce the
number of hits [18]. Trialstreamer is an open-source platform that
offers PICO-based search for RCTs, using a fully data-mined and
regularly updated version of PubMed data. These tools are not
intended to replace reference retrieval, but they have been shown
to be useful for estimating trends in the literature using minimal
human input [19]. Nye et al. [20] demonstrated the feasibility of
doing this in a case study, by using Trialstreamer to identify inter-
ventions for people with diabetes. Trialstreamer quantiﬁed the
number of trials over time, and the authors demonstrated in a case
study that it can help to make an imperfect but rapid automated
assessment about the scope and quality of the available evidence
[20].
While these two tools focus on PICOs to increase the efﬁciency
of estimating evidence volumes for reviews of randomized con-
trolled trials, systematic research extends beyond the ﬁeld of clin-
ical trials, into areas such as chemical risk and environmental
health assessments. These topics would generally necessitate ﬁl-
tering or tagging by population, exposure/control, and outcomes
(PECO) to gauge the volume of evidence for the given SR or
evidence-mapping topic [21]. Established tools that facilitate pro-
ject planning and protocol formulation in the ﬁeld of evidence-
based toxicology and evidence mapping commonly rely on text
mining and tagging of references with respect to PECOs. SWIFT-
Review, for example, allows users to apply text mining and to cat-
egorize references into groups. Similar to Trialstreamer, the aim of
this process is to break down large sets of literature into smaller
groups of evidence that can be assessed more rapidly. This usually
Table 1
Overview of automation tools with functions of interest for living reviews. *The ‘RobotReviewer LIVE’ living review web-application was identiﬁed via a pre-print in October 2022
and published as a case-study since [17], describing an upcoming tool combining the existing Trialstreamer and RobotReviewer platforms. It is not listed in this table due to not
being fully released at the time of submission of this paper. We included it as part of the discussion of the RobotReviewer family of tools.
Tool
Functions
Strengths
Weakness
Link
PubMed PICO
Tool
Scope/plan,
retrieve
Web-based, free
PICO-focussed, no automatic summary or
visualisations
https://pubmedhh.nlm.nih.gov/pico/
index.php
Trialstreamer*
Scope/plan,
retrieve
Web-based, free and open-source,
published evaluation
PICO and RCT-focussed, non-collaborative,
no visualisations
https://trialstreamer.ieai.robotreviewer.
net/
SWIFT-Review
Scope/plan
Flexible search, tagging,
visualisation features, free,
published evaluation
Desktop application, non-collaborative,
inbuilt tagging extendable but focusing on
PECO
https://www.sciome.com/swift-review/
DistillerSR
Retrieve, screen,
extract, visualise
Web-based, collaborative, mature
tool
License needs to be purchased, limited
published evaluation of methods/
robustness
https://www.evidencepartners.com/
products/distillersr-systematic-review-
software
NestedKnowledge
Retrieve, screen,
extract, visualise,
write
Web-based, collaborative, free
Limited published evaluation of methods/
robustness
https://nested-knowledge.com/
SWIFT-
ActiveScreener
Retrieve, screen,
extract, visualise
Web-based, collaborative, mature
tool, published evaluation
License needs to be purchased
https://www.sciome.com/swift-
activescreener/
EPPI-Reviewer
Retrieve, screen,
extract, visualise
Web-based, collaborative, mature
tool, most methods published
License needs to be purchased
https://eppi.ioe.ac.uk/eppireviewer-
web/home
RobotReviewer*
Extract
Web-based, free and open-source,
published evaluation
Non-collaborative
https://www.robotreviewer.net/
PRISMA2020
Visualise
Web-based, free and open-source
Only one visualisation and limited
integration with other tools
https://estech.shinyapps.io/prisma_
ﬂowdiagram/
MAGICapp
Guideline
development
process
Web-based, free, collaborative, API
documented for tool integration
Focussed on guideline development
https://app.magicapp.org/#/guidelines
EPPI-Mapper
Visualise
Web-based, integrated with EPPI-
Reviewer
License needs to be purchased
https://eppi.ioe.ac.uk/cms/Default.aspx?
tabid=3790
Cochrane
TaskExchange,
Organise crowd-
work
Web-based
Focussed on work related to Cochrane
reviews
https://taskexchange.cochrane.org/
CrowdCARE
Organise crowd-
work
Web-based
Limited to bias/quality assessments
https://crowdcare.unimelb.edu.au/
index.html?g=true&ts=
1666711451071&page=
68
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75

## Page 5

includes ﬁltering for evidence streams within populations (e.g.
whether study participants were humans or animals), chemical
groups for exposure and control groups, or outcomes via the appli-
cation of systematic tagging strategies within larger datasets
[21,22].
Research gaps and challenges for initial scoping: The scoping
process before starting a living review can be very rapid when
using automation tools such as Trialstreamer, PubMed PICO Tool,
or SWIFT-Review. These tools are useful for identifying the studies
most likely to be relevant or higher-quality research with minimal
user input. They cover a range of study types, from clinical trials to
animal research and environmental toxicology studies. However,
the caveat remains that these extremely rapid methods of scoping
a research ﬁeld or reducing the amounts of studies needed to
screen beforehand may produce incomplete or biased representa-
tions of the evidence landscape.
Reference retrieval
Usually, reference retrieval involves experts, such as informa-
tion specialists, searching multiple bibliographic databases up to
a speciﬁc cut-off in time [23]. A living review requires periodic lit-
erature searches and reference retrieval, thus increasing the work-
load for information specialists in the absence of automation [1].
For the most basic living review workﬂow, a software tool
should support identiﬁcation of new references to add to an ongo-
ing project. New references need to be retrieved, merged, and de-
duplicated against the existing dataset, to ensure that no refer-
ences or studies already in use are deleted or overwritten. When
done manually this usually involves multiple steps, using external
reference-management software such as EndNote, and the process
expends signiﬁcant resources if repeated on a daily, weekly, or
monthly schedule for multiple data sources. Therefore, an opportu-
nity for living review tools is to automate reference retrieval, de-
duplication, and feeding new references into an existing screening
workﬂow [3].
Tools: At the time of writing, four web-based applications with
automated reference retrieval functionalities suitable for LSRs and
other living review methodologies have emerged. NestedKnowl-
edge is a new application; whereas DistillerSR, EPPI-Reviewer
and SWIFT-ActiveScreener are applications that have integrated
automatic reference retrieval as new features, as described on their
websites and blogs (see Table 1 for sources).
DistillerSR,2 NestedKnowledge,3 and SWIFT-ActiveScreener [24]4
are
web-based
collaborative
applications
to
manage
SR
and
evidence-mapping workﬂows. They all support PubMed as a data-
base option for automatic searches, and can automatically pull refer-
ences at regular intervals, based on a user-submitted systematic
search strategy. In addition to PubMed, NestedKnowledge covers
the Directory of Open Access Journals and ClinicalTrials.gov, Dis-
tillerSR covers EBSCO, and SWIFT-ActiveScreener covers automatic
imports from any Ovid-indexed materials for which users have insti-
tutional access. None of these tools automate reference retrieval
from pre-print servers.
We found one other end-user tool that moved beyond the tra-
ditional search-based approach to retrieving literature. EPPI-
Reviewer [25]5 uses the OpenAlex citation graph [26] to update
existing projects automatically with likely relevant references.6
However, some limitations persist when using automated refer-
ence retrieval. Automation systems might not cover all important
data sources, such that manual steps are necessary, particularly
for de-duplication and management of records. As with all tools,
trust in the reliability of the tools and evidence from published
peer-reviewed literature of adequate performance are important
considerations.
Automatic
reference
deduplication
algorithms
have shown acceptable performance results [27], but inconsistent
evaluation results remain across datasets and in the way their per-
formance is assessed across the literature [27–29]. It is therefore
important to consider screening tools without automation features
that are compatible with living review workﬂows. They enable
users to add references manually to ongoing projects, whilst still
supporting
multi-user
collaborative
web-environments.
Some
tools originally developed for traditional review workﬂows, such
as Covidence7 or Abstrackr [30],8 do possess the functionality to
update existing projects manually and are therefore still compatible
with a living review workﬂow.
Research
gaps
and
challenges
for
reference
retrieval:
Automation tools are starting to integrate different data sources
for automatic reference retrieval, to decrease recurring workloads
for information specialists in living systematic or rapid reviews.
However, tools currently tend to focus on speciﬁc data sources.
Reviewers who wish to search multiple databases, clinical trial reg-
istries or pre-print servers may still need to make compromises in
methodology or update part of their evidence manually, depending
on the number of databases that are available within their chosen
review tool.
When using end-user tools described in the earlier sections of
this paper, users need to evaluate whether tools ﬁt their chosen liv-
ing review methodology and data sources. They also need to famil-
iarise themselves with the respective tool and verify it works as
expected to build trust to the automated methods. None of the
end-user tools mentioned above have published complete explana-
tions and evaluations of their methods for automated reference
retrieval and automatic deduplication and integration of data into
ongoing living reviews. This remains one of the most important
research evidence and information gaps.
Screening
Living reviews can yield large volumes of references that need
to be screened for eligibility, depending on the topic of the research
question. The mode of screening can vary. Human screening of all
retrieved references on title/abstract and full-text level is the norm
for SRs [23], often done in duplicate to avoid errors and to increase
consistency. Rapid research methodologies such as evidence maps
or rapid reviews may employ single-screening or screening on
title/abstract-level only, at the author’s discretion. Many conven-
tional SR tools now implement automation methods that re-
order relevant references to the top, thus helping reviewers to ﬁnd
relevant references faster. The next automation step is to consider
stopping screening early on the basis that no further relevant ref-
erences are likely to be missed.
Tools: We previously mentioned DistillerSR, NestedKnowledge,
Abstrackr, and EPPI-Reviewer. They are web-based collaborative
end-user tools that include the functionality to screen references
at title/abstract and full-text level and to apply tags, take notes,
2 https://v2dis-prod.evidencepartners.com/Login/Login.php (last accessed 08.03.2023)
3 https://nested-knowledge.com/ (last accessed 08.03.2023)
4 https://www.sciome.com/swift-activescreener/ (last accessed 08.03.2023)
5 https://eppi.ioe.ac.uk/CMS/Default.aspx?alias=eppi.ioe.ac.uk/cms/er4& (last accessed 08.03.2023)
6 https://eppi.ioe.ac.uk/cms/Default.aspx?tabid=3754 (last accessed 09.03.2023)
7 https://www.covidence.org/ (last accessed 08.03.2023)
8 http://abstrackr.cebm.brown.edu/account/login (last accessed 08.03.2023)
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75
69

## Page 6

and to capture data using hierarchical forms or questionnaires.
They implement the principle of active learning for re-ordering ref-
erences. This means that the tool uses human screening decisions
on a project-by-project basis to train a machine-learning classiﬁer
in the background, to move likely relevant references to the front
of the screening pile while reviewers are actively working on the
review. Crucially, active learning algorithms cannot replace one
human reviewer or ‘take-over’ screening, rather their function is
to manipulate the order of references with the aim to enable dis-
covery of relevant references earlier on in the screening process.
Beyond the traditional way of full duplicate screening of refer-
ences, SWIFT-ActiveScreener has implemented active learning
and an additional algorithm to estimate completeness of the
screening in-process and to notify reviewers when they may stop
manual screening early. Reviewers can decide to stop, for instance,
when they are prompted that they reach a predicted 95 or 99%
inclusion rate of likely relevant references. The actual number of
references that can be omitted from screening will vary on a
project-by-project basis, but on average 95% of all relevant refer-
ences are found after screening 40% of the total [24].
Novel advances such as stopping screening early need to be well
evaluated and reviewers should ensure that the data and charac-
teristics of references used to evaluate such algorithms are repre-
sentative of the data likely to appear within their reviews [24].
When applied correctly, active learning and early-stopping can
add value especially for living evidence maps or living rapid
reviews where it may be methodologically acceptable to avoid
screening every single reference. In the context of a full LSR, such
machine-learning and early-stopping algorithms can be useful to
reduce weekly or monthly workload by screening only the likely
relevant references regularly and introducing the opportunity to
catch up screening the remainder at longer intervals.
Research gaps and challenges for reference screening: There
is no shortage of reference screening tools for literature reviews, in
March 2023 the Systematic Review Toolbox alone listed 46 tools9
for this task. However, there are research gaps in the transparent
and fair comparison of the performance of these tools, and the most
recent systematic reviews addressing them are old or include rela-
tively few of the available tools due to limitations such as limited
availability and access due to licensing fees [9,31]. To provide accu-
rate estimates of potential time-savings, large enough datasets with
data from ﬁnished systematic reviews are needed [32]. Currently, a
dataset with data from 24 reviews is available and has been used
for the validation of several screening tools [24,33,34]. A larger data-
set, as described by Muller et al. [32], would contribute towards
solving current problems, such as evaluation of applicability of a tool
or algorithm to different ﬁelds of literature review research. It would
also facilitate inter-tool comparisons, by making evaluation results
directly comparable.
Data extraction and quality/bias-assessments
Living reviews are long and work-intensive projects. For
reviews in living mode, data extraction and quality assessment
are either done continuously, or at pre-deﬁned intervals. Reviews
that have a steady ﬂow of incoming included studies could there-
fore beneﬁt from semi-automation of data extraction from the full
text [1].
Tools: One included tool presented information speciﬁc to the
semi-automation of this component of the workﬂow. RobotRe-
viewer
is
an
open-source
web-based
tool
using
traditional
machine-learning and neural networks to extract data and to pre-
dict risk of bias (RoB) for randomised controlled trials [12,17].
One previously discussed web-based search engine, Trial-
streamer, is built on RobotReviewer’s methods. While other tools
included in this review do support the manual extraction and
appraisal of evidence, RobotReviewer, and Trialstreamer have gone
furthest with the integration of automation and in making their
tool and code accessible by using a transparent, well-reported,
and open-source approach for validation [12,13]. One further RoB
(semi)automation tool was published by Millard et al. [35], it is
available as web-application to support the bias-assessment pro-
cess.10 These are, to the best of our knowledge, the only end-user
tools with automation for this task [10].
At the time of writing, a pilot case study about an upcoming, but
not yet publicly released, software application called ‘RobotRe-
viewer LIVE’ was published by Marshall et al. [17]. It is designed
to combine RobotReviewer and Trialstreamer’s automation in a liv-
ing review tool [17].
Research gaps and challenges for data extraction and
quality/bias-assessments: In 2022, Jardim et al. conducted a
user-centred, randomised study comparing human bias judge-
ments with RobotReviewer and assessed acceptability of the sys-
tem via group discussions and feedback. When replacing a
human with RobotReviewer, they found that reviewers are as
likely to be in consensus with the machine’s prediction as they
are with assessments from other humans. They did however also
ﬁnd that reviewers still preferred human-human interactions and
that there is no signiﬁcant interest in integrating RobotReviewer’s
automation into standard SR processes. To change the current per-
ceptions on automated data extraction and RoB assessments they
suggest that there need to be further quantiﬁcations of how much
time can be saved using automation, and that more independent
studies are needed to assess how RobotReviewer or other such
(semi)automated systems perform in practice [36].
It was previously discussed by Thomas et al. [3] that automated
data extraction and RoB may be used to replace one human
reviewer, speciﬁcally in the context of living reviews. One practical
application of this has materialised, via the of the usage of Trial-
streamer in a case study of automatically mapping literature in
real-time [20].
Synthesis
Synthesising frequently updated reviews or reviews with many
included studies is challenging. If a tool does not support the com-
plete workﬂow needed for a speciﬁc project, then it is helpful to
exchange data in a structured format that is compatible with other
tools for downstream analysis [37]. We did not ﬁnd any accessible
end-user tool with automation capacity for evidence synthesis, and
discuss instead recent developments and ongoing research efforts
related to the topic of synthesis and sharing data for synthesis
between tools in the discussion section.
Dissemination and visualisation of data
In a living review project, research results are up-to-date, and as
such they are most valuable when full or partial results are dissem-
inated publicly as soon as possible or if they are otherwise made
available to policymakers. This equally applies to LSRs and more
rapid living review methodologies. The traditional peer-review
system can be used to publish review updates, but it also intro-
duces delays. Living review projects have therefore used custom-
9 http://systematicreviewtools.com/software.php (last accessed 08.03.2023)
10 http://www.datamining.org.uk/sysreview.html (last accessed 19.06.2023)
70
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75

## Page 7

built solutions such as interactive dashboards or websites to share
the status quo of their living evidence. This is shown for example
by the COVID NMA project, sharing visualisations that summarise
extracted data.11 The usage of pre-print servers has emerged as a
potential solution for authors of living reviews. It is becoming an
acceptable option for an increasing number of journals and publish-
ers, to bridge the time-gap between manuscript submission and
publication
and
to
alleviate
pressure
on
journals
and
peer-
reviewers to process articles expeditiously. Journals and publishing
groups such as the BMJ, Frontiers, or PLOS already encourage pre-
prints with MedRxiv12 while the Lancet Group maintains its own
dedicated pre-print servers for afﬁliated journals.13 Pre-print servers
are therefore very useful platforms for authors of living reviews not
only to discover the latest research related to their review, but also
to disseminate their own research, once their living reviews have
reached a publishable format.
However, the core-challenges pertaining to the use of pre-print
servers are faced not by the authors, but rather by the audience of
the literature. Readers of articles from pre-print servers will need
to be aware that a pre-print may not follow high standards in
terms of clarity, quality of reporting or availability of data, due to
a lack of quality-control from an established publisher [6,38].
Tools: We found two tools that speciﬁcally focus on the dissem-
ination of living evidence. MAGICapp is a web-application for
guidelines developers. The platform support living guidelines and
disseminates results directly through the application. The MAGI-
Capp platform includes an API to connect with SR software such
as EPPI-reviewer that can be used to manage various components
of the review workﬂow.14 The second tool included for evidence dis-
semination is EPPI-Mapper, a living evidence-mapping tool afﬁliated
with EPPI-Reviewer. EPPI-Mapper is a web-application for interac-
tively querying and visualizing evidence maps, or sharing living
review results in real-time. Projects are publicly accessible and data
can be ﬁltered by tags and date.15
During the past two years project-speciﬁc dashboards inte-
grated with review software to show review data, such as the
EPPI-Mapper project for evidence maps or the MAGICApp, have
emerged. The usage of such dedicated software to make results
accessible brings reviews to life because continuous accessibility/
usage of data is a good justiﬁcation for continuous evidence
updates. Similarly important, the ability to show results and to
produce research outputs on a rolling and automated basis acts
as motivation for reviewers, without which it may be challenging
to ﬁnd the necessary motivation to keep the project ‘alive’.
We also found tools to automate or streamline the process of
creating single visualisations that can be shared to communicate
progress made within living review projects. Study ﬂow diagrams,
for example, are useful for visualising progress and development of
the evidence between review updates [39]. In general, a PRISMA
diagram can be manually created. However, to save time, the
PRISMA202016 web application allows users to manually ﬁll in a
form or to upload a CSV ﬁle to create the diagram, based on the latest
PRISMA2020 statement [40]. Its open-source nature and availability
as R package allows integration with other tools.
NestedKnowledge, DistillerSR and SWIFT-ActiveScreener also
support automated PRISMA diagrams with functionality to re-
create the diagrams as living reviews get updated. NestedKnowl-
edge furthermore allows manual manuscript drafting within the
software, similar to the way how reviewers can do write-up within
Cochrane’s ReviewManager software. Through logging of user deci-
sions, DistillerSR makes reviews audit-compatible through auto-
matic
reports.
SWIFT-ActiveScreener,
similar
to
DistillerSR,
monitors progress, contributions per screener, screener- and data
extraction conﬂicts, and make these data available as reports.
Research gaps and practical challenges for dissemination
and visualisation of data: Disseminating research data and ﬁnd-
ings can be challenging for both practical and legal reasons.
For legal reasons, publicly sharing raw data, such as included
abstracts or RIS ﬁles with included references can violate pub-
lisher’s copyrights. Sharing before publication can also foster unau-
thorized or uncredited use of research data, which may deter
researchers from sharing results in real-time. At the same time a
living project might value speed over consistency of extracted data,
with quality checks not being the top priority. In this case the
reviewers would consider restricting the data that is publicly
shared until full quality assessment can take place. Some of these
problems can be addressed by software that provides read-only
online dashboards or by sharing visualisations such as PRISMA dia-
grams that only give overviews of the number of included studies
or the number of studies that were data-extracted or categorised
for any given topic.
Other resources and platforms
Thomas et al. [3] discuss ‘Citizen Science’ and the opportunity of
outsourcing part of a living review’s workload to the crowd. To
enable this, platforms are needed to connect author teams with
students, other researchers, or with interested citizens. In their
paper, Thomas et al. [3] describe opportunities for breaking down
living review processes into smaller and clearly-deﬁned ‘micro-
tasks’ and enlisting help of many volunteers, with the aim of
increasing overall speed and efﬁciency gains in the living-review-
process [3]. We included two crowd-sourcing platforms that can
be helpful to alleviate the burden for LSRs or other living review
projects, and thus help to make them feasible and to keep them
‘alive’. The Cochrane TaskExchange17 and the CrowdCARE [41]18
platforms were identiﬁed and included in this narrative review
because they offer the possibility to coordinate and to expedite living
review processes by outsourcing work during various parts of the
workﬂow. Cochrane TaskExchange is a platform where any type of
work relevant to SRs can be advertised for crowd-sourcing and
where
authors
can
manage
the
process
of
enlisting
crowd-
members for their projects. CrowdCARE is more speciﬁc in its aims,
as it focuses on crowd-sourcing one of the most time-intensive
review microtasks: assessment of study quality [41]. While crowd-
sourcing does ease the workload, reviewers should still be careful
to check for consistency and to ensure that data are high-quality.
Although we did not include guidelines and tools for quality
assessment in this discussion, we found two publications that are
potentially useful for authors of living reviews to guide them
through the decision-making process of when to publish full
review updates [42,43]. The decision as to whether a fully updated
version of a review will be published is made by the review
authors, and should be pre-deﬁned or discussed in the protocol
11 https://covid-nma.com/ (last accessed 08.03.2023)
12 https://www.medrxiv.org/submit-a-manuscript (last accessed 08.03.2023)
13 https://www.ssrn.com/index.cfm/en/the-lancet/ (last accessed 08.03.2023)
14 https://app.magicapp.org/#/guidelines (last accessed 08.03.2023)
15 https://eppi.ioe.ac.uk/cms/Default.aspx?tabid=3790 (last accessed 08.03.2023)
16 https://www.eshackathon.org/software/PRISMA2020.html (last accessed 08.03.2023)
17 https://taskexchange.cochrane.org/ (last accessed 08.03.2023)
18 https://crowdcare.unimelb.edu.au/index.html?g=true&ts=1646416266186&page= (last accessed 08.03.2023)
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75
71

## Page 8

[1]. We did not identify any software tools that automatically alert
authors to publish full updates, but we did identify the guidance
documents and checklists that discuss SR updates, with applicabil-
ity to living evidence [42,43].19
Discussion
This narrative review aimed to provide an overview of current
automation and software tools that help review authors to proceed
with optimal efﬁciency when conducting any kind of living evi-
dence synthesis. We included 11 end-user tools that address seven
common workﬂow steps when conducting and maintaining living
reviews. For each workﬂow step, we examined features offered by
the tools that could support living evidence projects, including
manual, semi-automated, and fully automated approaches to sup-
port LSRs, living rapid reviews or evidence maps. To our knowledge
this is the ﬁrst review focussing on living review tools.
Practical challenges
No tool covered the whole living review workﬂow while at the
same time providing a complete, transparent, and published valida-
tion of their automation methods. This suggests that there exist
challenges from the perspective of software developers in designing
and publishing such end-user tools. To highlight potential issues for
living-review tool development we introduce a case study of devel-
oping and using a living review web-application tailored to a speci-
ﬁc LSR, described in Figure 2. We developed it for a living review of
the impact of COVID-19 on self-harm and suicidal behaviour, with
daily monitoring of evidence between May 2020 and August
2022. In 2020 there were no existing tools to (semi-)automate this
workﬂow, which necessitated building a custom web-framework to
manage the LSR. It covers the workﬂow steps of reference retrieval,
screening, data extraction, and visualisation with varying degrees
of automation. The tool is available as open-source code repository
and requires local deployment and set up,20 and thus does not qual-
ify as an end-user tool in the context of this paper.
Research gaps for living review automation
The two biggest gaps in automation features were found in
grouping related references referring to the same study cohorts,
and in general coverage of evidence synthesis.
Identifying published versions of pre-prints or other publica-
tions of studies was a time-consuming, manual challenge during
our case study. Published methods exist, for example, to identify
published articles from records included in clinical trial registries
[44,45]. Smalheiser and Holt [46] describe a web-application to
Figure 2. Case study and real-world challenges when implementing a living review automation tool from scratch.
19 Not included in Table 1, due to being guidance documents
20 https://zenodo.org/record/3871366#.ZB3BUHb7Q2w (last accessed 08.03.2023)
72
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75

## Page 9

link clinical trial registrations to published papers,21 but to our
knowledge none of the tools discussed in the scope of this narrative
review include this functionality, and we were unable to implement
existing open-source solutions for this problem for our case study
tool in a manner that is reliable and scales well in terms of compu-
tational power. To enhance automation in living reviews, such func-
tionalities could be expanded to include pre-print linking and to ease
integration with downstream SR tools.
Integration between tools to facilitate synthesis of data is the
second research gap. Every review topic is unique, and different
kinds of review methodologies (systematic, rapid, mapping) can
be living and thus require different work for synthesis. For exam-
ple, including the Cochrane Risk of Bias 2 tool within a tool’s sup-
ported
workﬂow
would
enable
integrated
discussion
and
assessments of RoB for randomised controlled trials but would
not cover non-randomised study designs. In this case it is helpful
if extracted data can be imported or exported in a straightforward
manner between different tools for synthesis. Common non-
proprietary and freely accessible export formats across tools are
RIS for references and CSV for data. These are simpliﬁed ways of
making data accessible for reference management or statistical
analysis with more specialised software.
To facilitate this, standards for interoperability and data
exchange between tools are needed, not only for living reviews
but also for automation of literature reviews in general. Current
research efforts addressing this issue are focusing on the develop-
ment of complex interoperability standards such as the FHIR
Resources for Evidence-Based Medicine Knowledge Assets, also
known as EBMonFHIR [47], or an ongoing effort called C-TrO, to
describe clinical trial data in ontology-format and to develop
web-based tools for sharing and analysis to support automation
in this workﬂow component [48,49].
Limitations
The selection of tools discussed in this narrative review is lim-
ited to tools supporting, automating, or ﬁnding novel approaches
to living review workﬂow steps. It is therefore not a complete over-
view of the status quo of systematic review automation, and does
not fully cover tools or features of some tools that are tailored to
support traditional, ‘static’ reviews. In general, all of the included
tools can be used for standard systematic or rapid reviews, because
the ‘living’ component of an evidence synthesis focuses on revised
updating strategies of evidence within a review and it does not
change review methodologies overall. Not all tools includeed in
this
narrative
review
are
associated
with
up-to-date
peer-
reviewed publications, and there are therefore instances where
no ofﬁcial, transparent validation of some features of a tool is avail-
able. We provide a discussion of automation features as they are
described by tool developers and include supplementary ‘soft’
sources of information such as ofﬁcial websites and blogs belong-
ing to each tool. This serves to increase the chance of discovering
up-to-date living review features for each tool, even if the quality
of such sources is generally considered to be lower than peer-
reviewed publications. We discuss caveats and challenges relating
to using these tools, since automation methods are not always fully
described and not all evaluations done by tool providers are pub-
lished transparently.
Conclusion
Living reviews can evolve in parallel with the evidence that is
generated for a given topic, if all processes within the workﬂow
are sufﬁciently ﬂexible to adapt to changing needs and are
reported in a transparent manner. There are several ways to make
living reviews more feasible, most (but not all) focusing on
automation and efﬁciency of the review process. The use of dedi-
cated staff or crowd resources, development of automated update
and monitoring systems, and the use of simpliﬁcation and stan-
dardized methods are just some approaches that may help to speed
up processes. Pre-prints or dedicated web-presences for automatic
dissemination of in-progress evidence updates, rather than solely
relying on peer-reviewed journal publications, are important to
make the effort of undertaking living evidence synthesis a
worthwhile endeavour. Despite offering basic living review func-
tionalities, the RobotReviewer tool family and the four existing
end-user tools (NestedKnowledge, SWIFT-ActiveScreener, Dis-
tillerSR, EPPI-Reviewer) that cover most of the workﬂow should
still be further developed. Areas with research potential are
broader evidence retrieval from different data sources, integrating
automation beyond active-learning for screening, grouping multi-
ple papers based on the same cohort of patients (or follow-up pub-
lications) under a single study, pre-print matching, and ensuring
interoperability using clearly deﬁned data-exchange standards to
facilitate the creation of data sharing and dissemination pipelines.
Conﬂict of interest
LS: This project is funded by the National Institute for Health
and Care Research (NIHR) [HSRIC-2016-10009/Innovation Obser-
vatory]. The views expressed are those of the author(s) and not
necessarily those of the NIHR or the Department of Health and
Social Care. LS is furthermore afﬁliated with Sciome, LLC. Sciome’s
software products are among the tools discussed in this review. All
other authors declare that there is no conﬂict of interest.
CRediT author statement
Lena Schmidt: Conceptualization, Software, Methodology, Data
curation, Formal analysis, Roles/Writing – original draft; Writing
– review & editing. Mark Sinyor: Methodology, Writing – review
& editing. Roger T. Webb: Methodology, Writing – review & edit-
ing. Christopher Marshall: Data curation, Writing – review & edit-
ing. Duleeka Knipe: Methodology, Writing – review & editing.
Emily C. Eyles: Methodology, Writing – review & editing. Ann John:
Methodology, Writing – review & editing. David Gunnell: Method-
ology, Writing – review & editing. Julian P.T. Higgins: Supervision,
Methodology, Writing – review & editing.
Appendix A. Supplementary data
Supplementary data to this article can be found online at
References
[1] Brooker J, Synnot A, McDonald S, Elliott J, Turner T. Guidance for the
production and publication of Cochrane living systematic reviews: Cochrane
Reviews
in
living
mode;
2019.
https://community.cochrane.org/sites/
default/ﬁles/uploads/inline-ﬁles/Transform/201912_LSR_Revised_Guidance.
pdf
[2] Elliott J, Synnot A, Turner T, Simmonds M, Akl E, McDonald S, Salanti G,
Meerpohl J, MacLehose H, Hilton J, Tovey D, Shelmit I, Thomas J. Living
systematic review: 1. Introduction-the why, what, when, and how. J Clin
Epidemiol 2017;91:23–30. https://doi.org/10.1016/j.jclinepi.2017.08.010.
[3] Thomas J, Noel-Storr A, Marshall I, Wallace B, McDonald S, Mavergames C,
Glasziou P, Shemilt I, Synnot A, Turner T, Elliott J. Living systematic reviews: 2.
Combining human and machine effort. J Clin Epidemiol 2017;91:31–7. https://
doi.org/10.1016/j.jclinepi.2017.08.011.
21 http://arrowsmith.psych.uic.edu/cgi-bin/arrowsmith_uic/TrialPubLinking/trial_pub_link_start.cgi (last accessed 08.03.2023)
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75
73

## Page 10

[4] Zheng Q, Xu J, Gao Y, Liu M, Cheng L, Xiong L, Cheng J, Yuan M, Ouyang G,
Huang H, Wu J, Zhang J, Tian J. Past, present and future of living systematic
review: a bibliometrics analysis. BMJ Glob Health 2022;7(10):e009378.
[5] Breuer C, Meerpohl JJ, Siemens W. From standard systematic reviews to living
systematic reviews. Z Evid Fortbild Qual Gesundhwes 2023. https://doi.org/
10.1016/j.zefq.2022.11.007.
[6] Carneiro FD, Queiroz GS, Moulin C, Carvalho AM, Haas B, Rayêe D, Henshall E,
De-Souza A, Amorim E, Boos Z, Guercio D, Costa R, Hajdu L, van Egmond L,
Modrák M, Tan Pedro B, Abdill J, Burgess J, Guerra FS, Amaral B. Comparing
quality of reporting between preprints and peer-reviewed articles in the
biomedical literature. Res Integrity Peer Rev 2020;5(1):16. https://doi.org/
10.1186/s41073-020-00101-3.
[7] Oikonomidi T, Boutron I, Pierre O, Cabanac G, Ravaud P, the C.-N.C.. Changes in
evidence for studies assessing interventions for COVID-19 reported in
preprints: meta-research study. BMC Med 2020;18(1):402. https://doi.org/
10.1186/s12916-020-01880-8.
[8] Adams C, Polzmacher S, Wolff A. Systematic reviews: work that needs to be
done and not to be done. J Evid Based Med 2013;6(4):232–5. https://doi.org/
10.1111/jebm.12072.
[9] O’Mara-Eves A, Thomas J, McNaught J, Miwa M, Ananiadou S. Using text mining
for study identiﬁcation in systematic reviews: a systematic review of current
approaches. Syst Rev 2015;4(1). https://doi.org/10.1186/2046-4053-4-5.
[10] Cierco Jimenez R, Lee T, Rosillo N, Cordova R, Cree IA, Gonzalez A, Indave Ruiz
BI. Machine learning computational tools to assist the performance of
systematic reviews: a mapping review. BMC Med Res Method 2022;22
(1):322. https://doi.org/10.1186/s12874-022-01805-4.
[11] Scott AM, Forbes C, Clark J, Carter M, Glasziou P, Munn Z. Systematic review
automation tools improve efﬁciency but lack of knowledge impedes their
adoption: a survey. J Clin Epidemiol 2021;138:80–94. https://doi.org/10.1016/
j.jclinepi.2021.06.030.
[12] Marshall I, Kuiper J, Wallace BC. RobotReviewer: evaluation of a system for
automatically assessing bias in clinical trials. J Am Med Inform Assoc 2016;23
(1):193–201. https://doi.org/10.1093/jamia/ocv044.
[13] Schmidt L, Olorisade BK, McGuinness LA, Thomas J, Higgins JPT. Data
extraction
methods
for
systematic
review
(semi)automation:
a
living
systematic review. F1000Research 2021;10:401.
[14] Siemens W, Breuer C, Meerpohl JJ. Editorial. Z Evid Fortbild Qual Gesundhwes
2022. https://doi.org/10.1016/j.zefq.2022.11.008.
[15] John A, Eyles E, Webb R, Okolie C, Schmidt L, Arensman E, Hawton K, O’Connor
R, Kapur N, Moran P, O’Neill S, McGuiness L, Olorisade B, Dekel D, Macleod-Hall
C, Cheng H-Y, Higgins J, Gunnell D. The impact of the COVID-19 pandemic on
self-harm
and
suicidal
behaviour:
update
of
living
systematic
review.
F1000Research 2021;9:1097. https://doi.org/10.12688/f1000research. 25522.2.
[16] Marshall C, Sutton A, O’Keefe H, Johnson E. The Systematic Review Toolbox;
2022. http://www.systematicreviewtools.com/
[17] Marshall IJ, Trikalinos TA, Soboczenski F, Yun HS, Kell G, Marshall R, Wallace
BC. In a pilot study, automated real-time systematic review updates were
feasible, accurate, and work-saving. J Clin Epidemiol 2023;153:26–33. https://
doi.org/10.1016/j.jclinepi.2022.08.013.
[18] Brown D. A review of the PubMed PICO tool: using evidence-based practice in
health education. Health Promot Pract 2019;21(4):496–8. https://doi.org/
10.1177/1524839919893361.
[19] Marshall IJ, Nye B, Kuiper J, Noel-Storr A, Marshall R, Maclean R, Soboczenski F,
Nenkova A, Thomas J, Wallace BC. Trialstreamer: a living, automatically
updated database of clinical trial reports. Journal of the American Medical
Informatics
Association
:
JAMIA
2020;27(12):1903–12.
10.1093/jamia/ocaa163.
[20] Nye BE, Nenkova A, Marshall IJ, Wallace BC. Trialstreamer: mapping and
browsing medical evidence in real-time. Proc Conf 2020;2020:63–9. https://
doi.org/10.18653/v1/2020.acl-demos.9.
[21] Pelch KE, Kwiatkowski CF. Invited perspective: the promise of ﬁt-for-purpose
systematic evidence maps for supporting regulatory health assessment.
Environ
Health
Perspect
2022;130(5):
051303.
EHP10743.
[22] Howard BE, Phillips J, Miller K, Tandon A, Mav D, Shah MR, Holmgren S, Pelch
KE, Walker V, Rooney AA, Macleod M, Shah RR, Thayer K. SWIFT-Review: a
text-mining workbench for systematic review. Syst Rev 2016;5(1):87. https://
doi.org/10.1186/s13643-016-0263-z.
[23] Lefebvre C, Glanville J, Briscoe S, Littlewood A, Marshall C, Metzendorf CMM.
Chapter 4: Searching for and selecting studies. In: Higgins JP, Thomas J,
Chandler J, Cumpston M, Li T, Page MJ, Welch VA, editors. Cochrane Handbook
for Systematic Reviews of Interventions Version 6.2 (updated February 2021);
2021. training.cochrane.org/handbook
[24] Howard BE, Phillips J, Tandon A, Maharana A, Elmore R, Mav D, Sedykh A,
Thayer K, Merrick AB, Walker V, Rooney A, Shah RR. SWIFT-active screener:
accelerated document screening through active learning and integrated recall
estimation.
Environ
Int
2020;138:
105623.
envint.2020.105623.
[25] Thomas
J,
Brunton
J,
Graziosi
S.
EPPI-Reviewer
4.0.
In
EPPI-Centre
Software. London: Social Science Research Unit, Institute of Education,
University
of
London;
2010,
https://eppi.ioe.ac.uk/cms/Default.aspx?
tabid=1913#::text=Citing%20EPPI%2DReviewer%204.0%3A,of%20Education%
2C%20University%20of%20London.
[26] Priem J, Piwowar H, Orr R. OpenAlex: A fully-open index of scholarly works,
authors, venues, institutions, and concepts. arXiv preprint arXiv:2205.01833;
2022.
[27] Rathbone J, Carter M, Hoffmann T, Glasziou P. Better duplicate detection for
systematic
reviewers:
evaluation
of
Systematic
Review
Assistant-
Deduplication Module. Syst Rev 2015;4(1):6. https://doi.org/10.1186/2046-
4053-4-6.
[28] Lohr AM, Van Gorden N, McClelland DJ, Dubinsky E, Gerald LB, Wilkinson-Lee
A, Carvajal SC. Updating search strategies for literature reviews with OUR2D2:
an open-source computer application. J Med Libr Assoc 2021;109(2):317–22.
[29] McKeown S, Mir ZM. Considerations for conducting systematic reviews:
evaluating
the
performance
of
different
methods
for
de-duplicating
references.
Syst
Rev
2021;10(1):38.
01583-y.
[30] Wallace BC. Deploying an Interactive Machine Learning System in an
Evidence-Based Practice Center. Abstrackr; 2012.
[31] Harrison H, Grifﬁn SJ, Kuhn I, Usher-Smith JA. Software tools to support title
and abstract screening for systematic reviews in healthcare: an evaluation.
BMC Med Res Method 2020;20(1):7. https://doi.org/10.1186/s12874-020-
0897-3.
[32] Muller AE, Hopkins K, Kanoulas E, Marshall I, McFarlane E, O’Mara-Eves A,
Stevenson M, Thomas J. When can we stop screening studies? A cross-
institutional simulation study. Information Retrieval Meeting (IRM 2022); 2022.
https://www.egms.de/static/en/meetings/irm2022/22irm23.shtml
[33] Cohen
AM,
Ambert
K,
McDonagh
M.
Cross-topic
learning
for
work
prioritization in systematic review creation and update. J Am Med Inform
Assoc 2009;16(5):690–704. https://doi.org/10.1197/jamia.M3162.
[34] Khabsa M, Elmagarmid A, Ilyas I, Hammady H, Ouzzani M. Learning to identify
relevant studies for systematic reviews using random forest and external
information.
Mach
Learn
2016;102(3):465–82.
s10994-015-5535-7.
[35] Millard LA, Flach PA, Higgins JP. Machine learning to assist risk-of-bias
assessments in systematic reviews. Int J Epidemiol 2015;45(1):266–77.
[36] Jardim PSJ, Rose CJ, Ames HM, Echavez JFM, Van de Velde S, Muller AE.
Automating risk of bias assessment in systematic reviews: a real-time mixed
methods comparison of human researchers to a machine learning system.
BMC Med Res Method 2022;22(1):167. https://doi.org/10.1186/s12874-022-
01649-y.
[37] O’Connor AM, Tsafnat G, Gilbert SB, Thayer KA, Shemilt I, Thomas J, Glasziou P,
Wolfe MS. Still moving toward automation of the systematic review process: a
summary of discussions at the third meeting of the International Collaboration
for Automation of Systematic Reviews (ICASR). Syst Rev 2019;8(1):57. https://
doi.org/10.1186/s13643-019-0975-y.
[38] McGuinness LA, Sheppard AL. A descriptive analysis of the data availability
statements accompanying medRxiv preprints and a comparison with their
published counterparts. PLoS One 2021;16(5): e0250887. https://doi.org/
10.1371/journal.pone.0250887.
[39] Kahale LA, Elkhoury R, El Mikati I, Pardo-Hernandez H, Khamis AM,
Schünemann HJ, Haddaway NR, Akl EA. Tailored PRISMA 2020 ﬂow diagrams
for living systematic reviews: a methodological survey and a proposal.
F1000Research
2020;10:192.
51723.3.
[40] Page MJ, McKenzie JE, Bossuyt PM, Boutron I, Hoffmann TC, Mulrow CD,
Shamseer L, Tetzlaff JM, Akl EA, Brennan SE, Chou R, Glanville J, Grimshaw JM,
Hróbjartsson A, Lalu MM, Li T, Loder EW, Mayo-Wilson E, McDonald S, Moher
D. The PRISMA 2020 statement: An updated guideline for reporting systematic
reviews. PLoS Med 2021;18(3): e1003583. https://doi.org/10.1371/journal.
pmed.1003583.
[41] Pianta MJ, Makrai E, Verspoor KM, Cohn TA, Downie LE. Crowdsourcing critical
appraisal of research evidence (CrowdCARE) was found to be a valid approach
to assessing clinical research quality. J Clin Epidemiol 2018;104:8–14. https://
doi.org/10.1016/j.jclinepi.2018.07.015.
[42] Garner P, Hopewell S, Chandler J, MacLehose H, Akl Elie A, Beyene J, Chang S,
Churchill R, Dearness K, Guyatt G, Lefebvre C, Liles B, Marshall R, Martínez
García L, Mavergames C, Nasser M, Qaseem A, Sampson M, Soares-Weiser K,
Schünemann Holger J. When and how to update systematic reviews:
consensus and checklist. BMJ 2016;354: i3507. https://doi.org/10.1136/bmj.
i3507.
[43] Takwoingi Y, Hopewell S, Tovey D, Sutton Alex J. A multicomponent decision
tool for prioritising the updating of systematic reviews. BMJ: Brit Med J
2013;347: f7191. https://doi.org/10.1136/bmj.f7191.
[44] Bashir R, Bourgeois FT, Dunn AG. A systematic review of the processes used to
link clinical trial registrations to their published results. Syst Rev 2017;6
(1):123. https://doi.org/10.1186/s13643-017-0518-3.
[45] Goodwin TR, Skinner MA, Harabagiu SM. Automatically Linking Registered
Clinical Trials to their Published Results with Deep Highway Networks. AMIA
Jt Summits Transl Sci Proc 2018;2017:54–63.
[46] Smalheiser NR, Holt AW. A web-based tool for automatically linking clinical
trials to their publications. J Am Med Inform Assoc 2022;29(5):822–30.
74
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75

## Page 11

[47] Alper B, Mayer M, Shahin K, Richardson J, Schilling L, Tristan M, Salas N. 20
Achieving evidence interoperability in the computer age: setting evidence on
FHIR. BMJ Evidence-Based Medicine 2019;24(Suppl 1):A15. https://doi.org/
10.1136/bmjebm-2019-EBMLive.28.
[48] Sanchez-Graillet O, Cimiano P, Witte C, Ell B. C-TrO: An Ontology for
Summarization and Aggregation of the Level of Evidence in Clinical Trials;
2019.
[49] Sanchez-Graillet O, Kramer-Sunderbrink A, Cimiano P. CTrO-Editor: A Web-
Based Tool to Capture Clinical Trial Data for Aggregation and Pooling. Proceedings
of the 11th on Knowledge Capture Conference; 2021. https://doi.org/10.1145/
3460210.3493576
L. Schmidt et al. / Z. Evid. Fortbild. Qual. Gesundh. wesen (ZEFQ) 181 (2023) 65–75
75
