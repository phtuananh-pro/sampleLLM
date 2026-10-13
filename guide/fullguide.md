---
title: Frontier Models guide
version: 7.6
language: English
canonical source: https://frontiermodels.guide/md/guide_en.md
---

# Preface

### 1. What This Guide Is

This is a first-principles technical guide to frontier models. It reconstructs the field from a small set of underlying problems, objects, causal mechanisms, and mathematical relationships, then follows how those pieces compose into modern frontier models and systems.

The guide favors structural understanding over exhaustive coverage. Its purpose is not to catalogue every architecture, technique, framework, tool, or implementation detail, but to expose the durable structure that makes those details intelligible.

Topics that are often learned separately are therefore treated as parts of one cumulative system. The emphasis is on understanding why a mechanism exists, what problem it solves, how it connects to adjacent layers, and where its explanatory boundary lies.


### 2. Who This Guide Is For

The guide is written for curious readers who want more than a practical familiarity with frontier models.

Its primary readers are engineers, builders, founders, technical leaders, researchers from adjacent fields, and serious independent learners. Some mathematical or software background helps, but no single background is assumed. Different readers will encounter difficulty in different places.

The guide is designed to support concept ownership rather than passive recognition. A reader should gradually become able to explain a mechanism without repeating its terminology, identify which layer produced an observed capability or failure, and test new claims against a stable internal model.

Researchers and frontier-model builders will still need specialized papers, textbooks, implementation references, and direct experimental evidence. This guide provides a common structure into which that deeper material can fit.

### 3. An AI-Living Guide

This is an **AI-living guide**: a stable written work designed to be explored with an AI assistant.

The assistant can unpack a difficult passage, adapt an explanation to the reader’s background, generate a concrete example, inspect an equation, compare two mechanisms, trace a concept across chapters, or challenge a claim. This makes the guide less dependent on one fixed level of explanation.

The written text remains the reference point. An assistant may misunderstand a passage, introduce unsupported claims, or smooth over a real uncertainty. Its best role is therefore interactive: explain, question, compare, and help reconstruct-not silently replace the argument.

The guide can also evolve. Corrections, stronger evidence, and better explanations may produce later editions while the current version remains a stable baseline.

Before you begin, you may [set up an AI assistant](/en/const/ai-reading). This optional step lets the assistant use the complete guide and the page currently open as shared context throughout your reading.

### 4. Time Required

Reading time depends on the reader’s background, motivation, goals, and desired depth. The same guide may serve as a map, a complete explanation, a study text, or a reference to reconstruct and verify concepts.

Practical planning estimates are:

* **Orientation pass - 5 hours:** follow the main structure through introductions, syntheses, causal chains, and selected chapter openings.
* **Complete relaxed reading - 10 hours:** read the full guide with light inspection of equations, tables, and technical distinctions.
* **Focused reading - 16 hours:** examine the mechanisms, equations, boundaries, and cross-Part dependencies carefully.
* **Study and reconstruction - 32 hours:** take notes, question assumptions, use an AI assistant, revisit difficult sections, and rebuild the main arguments independently.
* **Technical audit - 45 hours:** verify equations, evidence, references, terminology, and consistency across the complete guide.

These are planning estimates, not standards of comprehension or completion. Readers should choose the mode that matches what they want from the guide and return later when a deeper level becomes useful.

### 5. Why This Guide Is Written

This guide began as my attempt to learn frontier models by reconstructing them from first principles.

I could follow many individual ideas-machine learning, optimization, deep learning, Transformers, large-scale training, reasoning, tools, multimodality, infrastructure, and evaluation-but I could not yet see the complete object. The concepts existed as separate pieces. What was missing was a coherent account of how they fit together, which layers produced which effects, and where one explanation ended and another began.

Writing became part of the learning process. It forced vague intuitions into explicit claims, exposed missing causal links, and created a structure I could return to when I needed to relearn, check, or verify a concept.

As the guide developed, its purpose widened. The same structured baseline could help other readers who know some of the pieces but still struggle to connect them into a stable model of the whole.

I therefore decided to publish it as a reference: something that can be read from beginning to end, but also revisited later to learn a mechanism, verify a distinction, recover a causal chain, or examine how one part of a frontier system relates to the rest.


### 6. How It Was Produced

This guide was produced by a hybrid human–AI team consisting of:

* GPT-5.6 Sol
* DeepSeek V3.2
* Qwen 3.8 Max
* GLM 5.2 Turbo
* Claude Opus 5 High
* Grok 4.5 Fast
* Gemini 3.6 Flash
* Kimi K2.6
* Muse Spark 1.1
* me

The work was organized by roles rather than by one permanent team.

GPT-5.6 Sol and I served as the **Builder team**. We developed the guide’s direction, architecture, workflow, quality standards, prompts, revision strategy, and stopping decisions.

GPT-5.6 Sol served as the **Main Writer**. I worked with it on conceptual direction, source selection, structural decisions, critique, revision priorities, and final editorial judgment.

The models were assigned to **Co-writer** and **Reviewer** roles across different chapters and iterations. Co-writers contributed alternative explanations, conceptual structures, technical expansions, compressions, and competing formulations. Reviewers were given narrower responsibilities, including:

* conceptual review;
* adversarial review;
* systems review;
* evidence checking;
* general expert review.

The composition of these sub-teams changed with the problem. A model could act as a co-writer in one round and a reviewer in another. No fixed allocation was assumed to remain optimal across the project.

The recurring workflow was:

```text
build the brief
=> write
=> review independently
=> triage the reviews
=> patch accepted issues
=> check the delta
=> repeat only for credible blockers
=> freeze
```

Reviewer comments were treated as evidence rather than commands. Agreement could reveal a real weakness, but vote count did not determine the manuscript. Conflicting recommendations were tested against the text, the guide’s purpose, technical evidence, causal reasoning, and the regression risk of changing mature material.

### 7. Authorship and Responsibility

The AI models were substantive contributors. They generated prose, explanations, objections, alternatives, reviews, and revisions. Describing them only as passive tools would misrepresent the production process.

The work was not autonomously authored by the models either. I initiated the project, defined its purpose, directed the workflow, selected and rejected changes, resolved conflicts, controlled the final structure, and approved publication.

GPT-5.6 Sol was the co-builder and main writer. The other models contributed as changing co-writers and reviewers. I remain the human author responsible for the guide’s final claims, omissions, structure, and release.

### 8. Limits of the Process

A multi-model process creates breadth, not certainty.

The participating models may share training sources, common assumptions, stylistic tendencies, and correlated failure modes. Apparent independence between model outputs is therefore incomplete. Repeated agreement can increase confidence, but it cannot establish truth.

Role separation also has limits. A model reviewing a chapter may still reproduce assumptions common to the models that helped write it. Evidence checking may miss inaccessible sources, weak measurements, or errors already embedded in the available literature. Human judgment can correct some failures and introduce others.

The process was designed to expose mistakes, disagreement, and uncertainty more effectively than a single-pass draft. It cannot guarantee that every mistake was found.

This guide should therefore be read as the strongest account this collaboration could produce under its evidence, methods, and constraints-not as a final authority.

### 9. Publication and Maintenance

The guide is maintained in a [public GitHub repository](https://github.com/phtuananh/frontiermodelsguide) containing its Markdown sources and website code, and is published as a site built with VitePress.

The repository contains the complete guide as one [Markdown file](https://github.com/phtuananh/frontiermodelsguide/md/guide_en.md) and the supporting files needed to publish the guide as a web page. The Markdown versions also support local or offline reading and make it easier to use the guide with an AI assistant.

The repository is public for access and transparency, but it is not managed as an open-source collaborative project. Maintaining a large contributor workflow, reviewing pull requests, and coordinating external edits would require more time and operational capacity than I currently have.

Proposed corrections, missing evidence, unclear passages, and other suggested changes are therefore managed through public GitHub issues. Issues make the discussion visible, preserve the reasoning behind proposed changes, and allow revisions to be evaluated and incorporated without turning the repository into an open contribution process.

The published guide will continue to evolve through corrections, evidence updates, and new editions. Each published version is archived on **[Zenodo](https://doi.org/10.5281/zenodo.XXXXXX)** with its own DOI, providing a stable reference for citation, comparison, and long-term access. The link above uses the guide’s permanent Concept DOI, which represents all versions and resolves to the latest published version.

### 10. Feedback and Contact

Reader feedback helps improve the guide. Choose the channel that fits your purpose:

* **[Discuss the guide on X](https://x.com/tuananh_tech):** share your reading experience, comments, or criticism. Reply to this post so readers can exchange perspectives and discuss the guide’s arguments.
* **[Request improvements through GitHub Issues](https://github.com/phtuananh/frontiermodelsguide/issues/new):** report errors, suggest additions or clearer explanations, request translations, or propose website improvements. Issues keep specific requests visible and trackable. Where relevant, include the chapter or section and explain the proposed change.
* **[Contact me on LinkedIn](https://www.linkedin.com/in/tuan-phd-centrale):** reach out directly for personal or professional exchanges, collaboration proposals, or matters better discussed privately.

---

# Introduction

### 1. The Problem

Frontier models are easy to use and difficult to understand.

A person supplies text, an image, audio, video, a document, or a task. The system returns an answer, generates media, writes code, calls a tool, or performs part of a workflow. The interaction is simple. The causal structure beneath it is not.

The result may depend on data, objectives, optimization, learned parameters, Transformer computation, post-training, inference-time state, retrieval, tools, memory, verification, permissions, serving infrastructure, and product policy. These layers are often compressed into one phrase: *the model did it*.

That compression creates most confusion about modern AI. Architecture is mistaken for capability. A checkpoint is mistaken for a product. Fluency is mistaken for knowledge. A benchmark score is mistaken for general intelligence. A successful demonstration is mistaken for dependable deployment.

Deep understanding requires reconstructing the object from its primitives, keeping causal layers distinct, and matching each claim to the evidence that supports it.

Frontier models are moving from isolated tools into the infrastructure through which knowledge is produced, software is built, work is organized, and decisions are made. Their capabilities may expand quickly, while their mechanisms, boundaries, and consequences remain easy to misread. Understanding them deeply is therefore no longer only a technical curiosity. It is becoming necessary for building with them, judging their claims, locating their failures, and deciding where they should or should not be trusted.

In this guide, *frontier model* initially refers to a model near the leading capability boundary of its time, part VII makes that definition precise.

The guide treats frontier models neither as mysterious minds nor as ordinary software, but as technical objects whose capabilities, limits, and consequences must be reconstructed from evidence.

### 2. The Governing Questions

This guide follows one question through six necessary transformations:

```text
HOW
can frontier capability be constructed and operated?

=> WHAT
exact model, service, system, or product has been produced?

=> WHY
can predictive learning produce broad, transferable, reasoning-like capability?

=> LIMITS
where does that capability fail when success must become dependable,
warranted, controlled, and deployable?

=> FUTURE
which boundaries may move, by which mechanisms, and under which assumptions?

=> CONSEQUENCES
what changes when cognitive capability becomes reproducible,
scalable, and embedded in human systems?
```

The guide moves through these questions as one progression, with each step widening the object under examination: from the mechanisms that construct capability, to the model or system that expresses it, the explanation of why it works, the boundaries revealed by evidence, the conditions under which those boundaries may move, and the consequences for knowledge, work, institutions, power, and responsibility.

The guide therefore moves from mechanism to object, explanation, boundary, forecast, and consequence.

### 3. One Cumulative Argument

The guide begins before neural networks.

A system faces uncertainty. Evidence changes what can be predicted. Prediction assigns probabilities. Outcomes create surprise. Loss measures mismatch. An objective aggregates pressure. Optimization changes parameters. Learned representations preserve reusable structure.

That primitive chain becomes numerical computation, sequence modelling, the Transformer, a trained language model, a deployed system, and finally a multimodal frontier model.

```text
uncertainty
=> information
=> conditional prediction
=> loss and objective
=> optimization
=> learned representation
=> neural computation
=> sequence information flow
=> attention and Transformer computation
=> pretraining and post-training
=> checkpoint and executable artifact
=> inference-time computation
=> runtime, serving, and product behaviour
=> multimodal representation and generation
=> frontier capability, explanation, limits, and future
=> consequences
```

The structure follows the object as it grows. Part I establishes uncertainty, prediction, optimization, learning, and representation. Part II makes those abstractions computational through tokens, vectors, neural networks, gradients, and parameter updates. Part III follows the sequence problem from local context to recurrence and attention. Part IV explains the Transformer as the mechanism that makes attention the central representation engine. Part V follows that model through data, training, post-training, runtime, serving, and deployment. Part VI extends the same system to images, audio, video, documents, interfaces, and generation. Part VII changes from mechanism to judgment through **What, Why, Limits, and Future**. The Conclusion examines the consequences of scalable machine capability.

One warning applies throughout: architecture, learned parameters, checkpoint, artifact, runtime, serving system, and product behaviour are different objects, and capability or failure must be attributed to the level that produced it.

### 4. Mathematics as Compressed Intuition

This is not a mathematics course, but a first-principles account cannot avoid mathematics.

Probability expresses uncertainty. Information theory measures surprise and compression. Linear algebra represents learned states. Calculus and backpropagation attribute error to parameters. Optimization describes training pressure. Tensor shapes expose interfaces. Resource equations reveal memory, compute, bandwidth, latency, and scaling constraints.

Equations reveal what is estimated or optimized, which state changes, what information is preserved or lost, and which resource or trade-off constrains a mechanism.

The prose carries intuition; the mathematics compresses it. A first reading can follow the causal chains and return to equations where deeper reconstruction is needed.

### 5. Epistemic Standards

The guide distinguishes established mechanism, empirical capability, explanatory hypothesis, and forecast.

Mechanisms require causal accounts of objects and transformations. Capability claims require a declared evaluated object, protocol, conditions, and date. Explanations must face serious rival models and conflicting evidence. Limits must identify what is bounded and which forms of support are allowed. Forecasts remain conditional on explicit assumptions and falsifiers.

A located unknown is part of deep understanding. The guide does not manufacture certainty where current science has not earned it.

### 6. Scope

The guide explains the current frontier-model paradigm from first principles. It is not a coding tutorial, a catalogue of products or benchmark leaders, a complete history of machine learning, a theory of consciousness, or a timetable for artificial general intelligence.

Current laboratories, hardware, benchmarks, and products appear only when they clarify a durable mechanism or establish a dated empirical boundary. Such examples will age. The underlying distinctions should remain useful when model names, architectures, and scores change.

Mechanisms are intended to remain durable; empirical frontier claims are stated relative to the evidence available in July 2026.

The guide focuses on Transformer-derived frontier models and the systems built around them. Future architectures may alter important mechanisms, but they will still face demands for object definition, causal attribution, evidence, reliability, control, resources, and responsibility.

### 7. Reading the Guide

The argument is cumulative. Parts I–IV build the conceptual and mechanical core. Parts V–VI show how that core becomes a real language-centred and multimodal system. Part VII judges what current frontier capability is, why it may exist, where it remains bounded, and how those boundaries may move. The Conclusion follows capability into its human consequences.

A shorter orientation path is possible:

```text
Guide Introduction
=> each Part Introduction
=> each Part Synthesis
=> Part VII
=> Conclusion
```

That path provides the global map. The chapters supply the mechanisms needed to test, deepen, or reconstruct each link.

Prior AI knowledge changes reading speed, not the structure of the subject.

### 8. Starting from the Smallest Problem

Frontier models appear to begin with Transformers, vast datasets, accelerators, and large-scale infrastructure. Their logical beginning is smaller.

A system receives incomplete evidence from an uncertain world. It must estimate what remains probable, measure when that estimate fails, change internal structure, and reuse what it has learned.

Everything that follows is a larger answer to that problem.

---

# Part I: Foundations

## Introduction

Before Transformers, LLMs, multimodal models, reasoning systems, or agents, there is a smaller problem.

A system receives signals from the world. It must reduce uncertainty, estimate what is probable, measure prediction error, define what should be improved, search for better internal parameters, and use the learned structure later.

Part I establishes the primitive chain used throughout the guide:

```text
uncertainty => information => conditional prediction => loss => objective => optimization => learning => representation
```

This Part does not yet explain tokens, vectors, neural networks, gradients, attention, post-training, retrieval, tools, or agentic runtimes. It defines the abstract primitives those later mechanisms make concrete.

Chapter I.1 defines intelligence operationally as useful behavior under uncertainty and separates model prediction from system-level action.

Chapter I.2 makes uncertainty measurable through information, entropy, cross-entropy, KL divergence, and compression.

Chapter I.3 introduces objective functions and optimization. It explains what it means to search over possible parameter values and why loss must be aggregated into a quantity that can be minimized.

Chapter I.4 explains learning and representation. It shows when optimization becomes useful learning: when parameter changes capture reusable structure that reduces surprise beyond the examples used to fit the model.

Chapter I.5 maps the mathematical substrate underneath these ideas. It is not a mathematics course. It explains why machine learning needs information theory, probability, statistics, linear algebra, geometry, calculus, optimization, and numerical computation, and where each appears in the learning chain.

## Notation

Part I establishes the probability, learning, and representation symbols inherited by later Parts. Local symbols introduced later must be explicitly scoped when they use the same letter for a different object.

| Symbol | Meaning |
|---|---|
| $X,Y$ | Random variables for evidence and target objects |
| $x,y$ | Particular evidence and target values |
| $\mathcal X,\mathcal Y$ | Sets of possible evidence and target values |
| $p$ | Data-generating or reference distribution |
| $q_\theta(y\mid x)$ | Learned conditional distribution parameterized by $\theta$ |
| $I(x)$ | Information content, or surprise, of event $x$ |
| $H(p)$ | Entropy of distribution $p$ |
| $H(Y\mid X)$ | Conditional entropy of $Y$ given $X$ |
| $I(X;Y)$ | Mutual information between $X$ and $Y$ |
| $H(p,q)$ | Cross-entropy of model distribution $q$ under data distribution $p$ |
| $D_{\mathrm{KL}}(p\|q)$ | Distribution mismatch when data from $p$ are evaluated under $q$ |
| $\ell_\theta(x,y)$ | Pointwise loss for one prediction on evidence $x$ and target $y$ |
| $\mathcal L(\theta)$ | Expected or empirical learning objective when no additional terms are present |
| $\theta$ | Learned model parameters |
| $r_\theta(x)$ | Learned representation of evidence $x$ |


## Chapter I.1: Intelligence

### 1. The Problem

“Intelligence” is an overloaded word.

It can mean reasoning, memory, planning, creativity, language, adaptation, or problem solving. These abilities are related, but none is sufficient.

A database can store facts without adapting. A calculator can compute without learning. A fluent answer can come from memorized patterns, strong statistical regularities, retrieved evidence, or prompt structure.

For this guide, intelligence needs an operational definition. It should be precise enough to analyze humans, animals, software systems, and frontier models without claiming they are intelligent in the same way.

The primitive problem is uncertainty.

### 2. Intelligence as Useful Behavior Under Uncertainty

For this guide, intelligence is useful behavior under uncertainty. Usefulness is relative to goals or preferences, constraints, a beneficiary, and a time horizon; behavior that serves one objective may be useless or harmful under another. At the system level, intelligence appears as behavior selected before the future is known.

A driver changes lanes before knowing exactly how traffic will move. A bird builds a nest before knowing the weather. A diagnostic model estimates disease probabilities before the true condition is confirmed.

If the future were already known, a fixed script would often be enough. Intelligence matters because the future is only partially observed.

```text
current situation
=> uncertain future
=> prediction
=> selection
=> execution
=> observed result
```

This is the action loop. It describes how predictive estimates can support behavior. Chapter I.4 will describe how optimization-driven training changes internal structure and produces learning.

### 3. Conditional Prediction

At the model level, the primitive is not action. It is conditional prediction.

Given current evidence $x$, a model estimates a distribution over possible outputs $y$:

$$
q_\theta(y\mid x)
\tag{eq I.1.1}
$$

This reads: the probability of $y$ after conditioning on $x$. The vertical bar means “given.” The parameters $\theta$ are the learned internal state of the model.

A probability distribution over discrete outputs must satisfy:

$$
\sum_{y\in\mathcal{Y}} q_\theta(y\mid x)=1
\tag{eq I.1.2}
$$

where $\mathcal{Y}$ is the set of possible outputs. The model does not choose an action by this equation. It estimates which outputs are probable under its learned distribution.

The model-level question is:

```text
given this evidence, what outputs are probable?
```

The system-level question is broader:

```text
given this situation, what should be done next?
```

A system may use model probabilities together with goals, constraints, permissions, safety rules, tools, memory, or evaluation. It may choose the highest-probability output, sample from the distribution, ask for more evidence, rank candidate actions, or refuse an unsafe action.

The model estimates. The system selects. A runtime executes.

Part I names this distinction but does not yet explain runtime mechanics.

### 4. Why Prediction Supports Intelligence

Prediction supports action because action depends on unobserved consequences.

A driver’s behavior depends on possible car movements. A chess move depends on possible future board states. A diagnostic system uses probability estimates to recommend tests or treatments.

At the model level, prediction is distribution estimation. A language model estimates probable continuations. A multimodal model estimates probable labels, descriptions, or internal representations conditioned on evidence.

At the system level, those estimates can be consumed by a broader process that selects behavior and evaluates results. Prediction provides estimates. Goals, constraints, permissions, and safety rules help the system turn those estimates into decisions.

Better prediction does not guarantee better action. The system still needs goals, constraints, execution, and feedback. But without prediction, action is blind.

### 5. Failure Modes

The main failure is confusing appearance with mechanism.

| Appearance | Mechanism that may produce it | Risk if confused |
|---|---|---|
| Correct fact | Learned statistical structure or retrieved evidence | Fact recall is mistaken for general capability |
| Fluent answer | Strong language distribution | Fluency is mistaken for reliability |
| Useful action | Model estimate plus goals, constraints, execution, and evaluation | Prediction is mistaken for decision-making |

Knowledge, memory, prediction, selection, and execution are different operations.

| Concept | Operational meaning |
|---|---|
| Knowledge | Learned structure from data or experience |
| Memory | Accessible stored information |
| Prediction | Estimation of possible outputs or states |
| Selection | Choosing behavior using estimates, goals, and constraints |
| Execution | Carrying out the selected operation |

Part I only needs the primitive boundary. Later Parts will show how models, systems, and runtimes distribute these operations.

### 6. Key Takeaways

* Intelligence can be treated operationally as useful behavior under uncertainty.
* At the model level, the primitive is conditional prediction: $q_\theta(y\mid x)$.
* A probability distribution estimates what is probable, it does not by itself decide what should be done.
* The model estimates. The system selects. The runtime executes.
* Fluency, fact recall, and useful behavior can come from different mechanisms.


## Chapter I.2: Information, Entropy, and Compression

### 1. The Problem

Chapter I.1 started from uncertainty. The next question is what reduces it.

The answer is information.

Signals are not useful merely because they exist. They are useful when they change what can be expected. A message, image, measurement, word, or observation carries information when it reduces uncertainty about something that matters.

To make this precise, we need a chain of mathematical objects:

```text
information content
=> entropy
=> conditional entropy
=> mutual information
=> cross-entropy
=> KL divergence
=> compression
```

Each object answers a different question.

### 2. Information Content: Surprise of One Event

Information content measures the **surprise** of one observed event.

For an event $x$ with probability $p(x)$:

$$
I(x)=-\log p(x)
\tag{eq I.2.1}
$$

If $p(x)=1$, the event was certain and $I(x)=0$. Observing it removes no uncertainty. If $p(x)$ is small, $I(x)$ is large. Rare events carry more information because they change expectation more.

The logarithm base sets the unit. Base $2$ gives bits. Natural logarithms give nats, which are common in deep-learning losses.

Unless a base is explicitly written, $\log$ denotes the natural logarithm $\ln$ in the rest of the guide. Worked examples that report bits use $\log_2$. Changing the base rescales information quantities by a constant, it changes the unit, not the underlying probability relation or the distribution that minimizes loss.

This formula is the atomic unit of the chapter. Entropy will be the average of this quantity. Cross-entropy will be the average surprise assigned by one distribution to events sampled from another.

### 3. Shannon Entropy: Average Surprise Before Observation

In this chapter, **entropy** means Shannon entropy: expected information content before the outcome is observed. For a discrete random variable $X$ with distribution $p$,

$$
H(X)=\mathbb{E}_{X\sim p}[I(X)]
=-\sum_{x\in\mathcal X}p(x)\log p(x).
\tag{eq I.2.2}
$$

Expectation is a probability-weighted average. Rare outcomes carry more surprise when they occur, but they contribute according to their probability.

With base-$2$ logarithms, a fair coin has one bit of entropy:

$$
H(X)=-\left[0.5\log_2 0.5+0.5\log_2 0.5\right]=1\text{ bit}.
\tag{eq I.2.3}
$$

For $p(\text{heads})=0.9$,

$$
H(X)=-\left(0.9\log_2 0.9+0.1\log_2 0.1\right)\approx0.47\text{ bits}.
\tag{eq I.2.4}
$$

The outcome space is unchanged; the distribution is more predictable. Entropy measures uncertainty under that distribution, not the number of labels and not the realized outcome.

> Same outcome space. Different uncertainty.

### 4. Conditional Entropy: Uncertainty After Evidence

After observing $X=x$, uncertainty about $Y$ is the entropy of the conditional distribution:

$$
H(Y\mid X=x)=-\sum_{y\in\mathcal Y}p(y\mid x)\log p(y\mid x).
\tag{eq I.2.5}
$$

Before knowing which value of $X$ will arrive, conditional entropy averages over possible evidence:

$$
H(Y\mid X)=\sum_{x\in\mathcal X}p(x)H(Y\mid X=x).
\tag{eq I.2.6}
$$

Equivalently,

$$
H(Y\mid X)=-\sum_{x\in\mathcal X}p(x)\sum_{y\in\mathcal Y}p(y\mid x)\log p(y\mid x).
\tag{eq I.2.7}
$$

Conditioning cannot increase uncertainty **on average**:

$$
H(Y\mid X)\le H(Y).
\tag{eq I.2.8}
$$

A particular observation can still make the conditional distribution more uncertain than the original one. The inequality concerns the average over possible evidence values. Evidence is informative only when it changes the target distribution.

### 5. Mutual Information: How Much Evidence Reduces Uncertainty

Mutual information measures the expected uncertainty removed by evidence:

$$
I(X;Y)=H(Y)-H(Y\mid X)=H(X)-H(X\mid Y).
\tag{eq I.2.9}
$$

It can also be written as:

$$
I(X;Y)=\sum_{x\in\mathcal X}\sum_{y\in\mathcal Y}p(x,y)\log\frac{p(x,y)}{p(x)p(y)}.
\tag{eq I.2.10}
$$

If $X$ and $Y$ are independent, $p(x,y)=p(x)p(y)$ and $I(X;Y)=0$. If observing $X$ removes all uncertainty about $Y$, then $I(X;Y)=H(Y)$.

| Case | Meaning |
|---|---|
| $I(X;Y)=0$ | $X$ gives no information about $Y$ |
| $0<I(X;Y)<H(Y)$ | $X$ partially reduces uncertainty about $Y$ |
| $I(X;Y)=H(Y)$ | observing $X$ removes all uncertainty about $Y$ |

Mutual information is a dependence measure, not a causal claim. Leakage, duplication, or confounding can create high mutual information without a stable causal mechanism.

### 6. Cross-Entropy: Surprise Under the Wrong Distribution

The data-generating distribution is $p$, while a model supplies an estimate $q$. Cross-entropy measures the average surprise of data from $p$ when evaluated using $q$:

$$
H(p,q)=-\sum_{x\in\mathcal X}p(x)\log q(x).
\tag{eq I.2.11}
$$

The first distribution determines how often events occur; the second determines the probability-and therefore the code length or loss-assigned to them. If $q=p$, cross-entropy equals entropy. If $q$ assigns low probability to common events, cross-entropy rises. If $q(x)=0$ where $p(x)>0$, it becomes infinite.

Cross-entropy is the bridge from information theory to categorical learning: assigning more probability to observed targets lowers their average surprise under the model.

### 7. KL Divergence: Extra Surprise From Model Mismatch

KL divergence isolates the extra surprise created by using $q$ instead of $p$:

$$
D_{\mathrm{KL}}(p\|q)=H(p,q)-H(p)
=\sum_{x\in\mathcal X}p(x)\log\frac{p(x)}{q(x)}.
\tag{eq I.2.12}
$$

It is non-negative:

$$
D_{\mathrm{KL}}(p\|q)\ge0,
\tag{eq I.2.13}
$$

and equals zero only when $q=p$ on the support of $p$. The decomposition

$$
H(p,q)=H(p)+D_{\mathrm{KL}}(p\|q)
\tag{eq I.2.14}
$$

explains why minimizing cross-entropy minimizes mismatch for a fixed data distribution: $H(p)$ is not controlled by the model; only the KL term changes with $q$.

This does not imply that training recovers the true distribution. The model may have insufficient capacity, the observed data may be biased or incomplete, and optimization may fail. KL divergence states closeness under one distributional criterion.

> KL divergence is the price paid for using the wrong distribution.

### 8. Compression: Prediction as Shorter Description

Information content already has the form of a code length:

$$
I(x)=-\log p(x).
\tag{eq I.2.15}
$$

Frequent events can receive shorter encodings; rare events require longer ones. For data distributed as $p$, entropy is the ideal lower bound on expected coding rate:

$$
H(p)=-\sum_{x\in\mathcal X}p(x)\log p(x).
\tag{eq I.2.16}
$$

A finite one-symbol prefix code may exceed this value because code lengths are discrete. Under the usual coding assumptions, block codes or arithmetic coding can approach the entropy rate asymptotically.

If the encoding scheme uses the model distribution $q$, the expected rate becomes cross-entropy:

$$
H(p,q)=-\sum_{x\in\mathcal X}p(x)\log q(x)
=H(p)+D_{\mathrm{KL}}(p\|q).
\tag{eq I.2.17}
$$

Therefore:

```text
better estimate q
=> lower surprise on data from p
=> lower cross-entropy
=> shorter expected description
```

Learning systems exploit statistical regularities in language, images, code, and documents by building representations that make future structure easier to predict. Compression is not causal understanding: a model can compress artifacts, bias, leakage, or superficial correlation.

> Predictable regularity permits shorter description.

### 9. Example: Rain, Clouds, and Compression

Let:

* $Y$ = rain outcome, with values $\{\text{rain}, \text{no rain}\}$
* $X$ = cloud evidence, with values $\{\text{dark clouds}, \text{no dark clouds}\}$

Before observing clouds, suppose rain is uncertain:

$$
p(Y)=[0.5,0.5]
\tag{eq I.2.18}
$$

where the two values mean:

$$
p(Y=\text{rain})=0.5,\qquad p(Y=\text{no rain})=0.5
\tag{eq I.2.19}
$$

The information content of observing rain before any evidence is:

$$
I(\text{rain})=-\log_2 0.5=1\text{ bit}
\tag{eq I.2.20}
$$

So the Shannon entropy of rain is:

$$
H(Y)=1\text{ bit}
\tag{eq I.2.21}
$$

Now suppose cloud evidence changes the distribution of rain:

$$
p(Y\mid X=\text{dark clouds})=[0.9,0.1]
\tag{eq I.2.22}
$$

$$
p(Y\mid X=\text{no dark clouds})=[0.1,0.9]
\tag{eq I.2.23}
$$

Before observing $X$, rain was $50/50$. After observing dark clouds, rain becomes likely. After observing no dark clouds, no rain becomes likely. So $X$ carries information about $Y$.

For either cloud state, the remaining uncertainty is:

$$
H(Y\mid X=x)=-\left(0.9\log_2 0.9+0.1\log_2 0.1\right)\approx 0.47\text{ bits}
\tag{eq I.2.24}
$$

If both cloud states are equally likely, then:

$$
H(Y\mid X)\approx 0.47\text{ bits}
\tag{eq I.2.25}
$$

Mutual information is the uncertainty removed by observing clouds:

$$
I(X;Y)=H(Y)-H(Y\mid X)
\tag{eq I.2.26}
$$

So:

$$
I(X;Y)\approx 1-0.47=0.53\text{ bits}
\tag{eq I.2.27}
$$

> Observing clouds removes about $0.53$ bits of uncertainty about rain.

Now focus on the dark-cloud case. The true distribution is:

$$
p(Y\mid X=\text{dark clouds})=[0.9,0.1]
\tag{eq I.2.28}
$$

Suppose the model estimates a less accurate distribution:

$$
q(Y\mid X=\text{dark clouds})=[0.6,0.4]
\tag{eq I.2.29}
$$

The data comes from $p$, but the model evaluates it using $q$. The cross-entropy is:

$$
H(p,q)=-\left(0.9\log_2 0.6+0.1\log_2 0.4\right)\approx 0.80\text{ bits}
\tag{eq I.2.30}
$$

This is a conditional cross-entropy for the dark-cloud case: the true conditional distribution $p(\cdot\mid X=\text{dark clouds})$ is evaluated using the model estimate $q(\cdot\mid X=\text{dark clouds})$.

The true entropy was:

$$
H(p)\approx 0.47\text{ bits}
\tag{eq I.2.31}
$$

So the KL divergence is the extra surprise caused by the model mismatch:

$$
D_{\mathrm{KL}}(p\|q)=H(p,q)-H(p)
\tag{eq I.2.32}
$$

$$
D_{\mathrm{KL}}(p\|q)\approx 0.80-0.47=0.33\text{ bits}
\tag{eq I.2.33}
$$

Compression gives the same chain an operational meaning. The ideal or asymptotic expected coding rate is $H(p)\approx 0.47$ bits per event. Using the model estimate $q$ gives the cross-entropy coding rate $H(p,q)\approx 0.80$ bits per event. The extra $0.33$ bits are the cost of using the wrong distribution.

The full chain is:

* evidence changes the distribution,
* uncertainty falls,
* prediction improves,
* surprise falls,
* expected description becomes shorter.

> Better prediction means shorter description.

### 10. Failure Modes and Limits

Information-theoretic quantities are exact inside a specified distributional frame. Their main failure modes arise when that frame is overinterpreted.

| Failure | Mechanism | Consequence |
|---|---|---|
| Misread entropy | Distributional uncertainty is treated as “complexity” in general | The explanation overclaims what entropy measures |
| Misread conditioning | Every observed value is assumed to reduce uncertainty | A specific observation can increase uncertainty even though conditioning helps on average |
| Spurious mutual information | Leakage, duplication, artifacts, or confounding create dependence | The relation fails under intervention or shift |
| Causal confusion | Statistical dependence is treated as mechanism | Correlation is mistaken for explanation |
| Cross-entropy overfitting | Training surprise falls without transfer | Apparent prediction improves while generalization does not |
| KL blind spot | The observed distribution is biased or incomplete | The model approaches the available data, not necessarily truth |
| Wrong compression | Accidental regularity is preserved | Shorter description does not become robust capability |
| Distribution shift | Deployment differs from evaluation | Low measured loss stops predicting behavior |

The canonical boundary for the rest of the guide is:

```text
distributional regularity
=> lower surprise and shorter description

but not automatically
=> truth, causality, robustness, alignment, or deployment reliability
```

### 11. Key Takeaways

* Information content measures one event’s surprise; entropy measures expected surprise before observation.
* Conditional entropy measures remaining uncertainty, while mutual information measures expected uncertainty reduction from evidence.
* Cross-entropy measures model-assigned surprise, and KL divergence isolates the extra cost of distribution mismatch.
* Prediction and compression are two views of the same regularity: lower surprise permits shorter expected description.
* These quantities are distributional measurements; their full truth, causality, robustness, alignment, and deployment boundary is canonical here.


## Chapter I.3: Objective and Optimization

### 1. The Problem

Chapter I.1 defined the model-level primitive as conditional prediction:

$$
q_\theta(y\mid x)
\tag{eq I.3.1}
$$

Chapter I.2 showed how to measure surprise and distribution mismatch. If a model assigns low probability to events that actually occur, cross-entropy is high. If the model distribution $q_\theta$ becomes closer to the data distribution $p$, cross-entropy falls.

The next question is what it means to improve a model.

A model architecture does not define one function. It defines a family of possible functions. The parameters $\theta$ select one member of that family. Changing $\theta$ changes the model's predictions $q_\theta(\cdot\mid x)$.

So improvement requires a mathematical frame:

```text
many possible parameter values
=> many possible model functions
=> one scalar criterion that scores them
=> search for parameters with a better score
```

That frame is optimization.

### 2. Objective Function: What Better Means

An optimization problem is the problem of choosing the best element from a space of possible choices according to an objective function.

In machine learning, the choice is the parameter state $\theta$. The search space is the set of possible parameter values, written $\Theta$. The objective function is a scalar function of the parameters:

$$
\mathcal{L}(\theta)
\tag{eq I.3.2}
$$

The objective assigns one number to one parameter state. If training is framed as minimization, lower objective value means better under the chosen criterion.

The abstract optimization problem is:

$$
\theta^*=\arg\min_{\theta\in\Theta}\mathcal{L}(\theta)
\tag{eq I.3.3}
$$

This reads: find the parameter value $\theta^*$ in the parameter space $\Theta$ that minimizes the objective function $\mathcal{L}(\theta)$.

This equation is the optimization form of learning. It says that the architecture defines what can be chosen, the objective defines what counts as better, and optimization searches for a good choice.

The chain is:

```text
architecture defines a function family
=> theta selects one function q_theta(.|x)
=> objective L(theta) scores that function
=> optimization searches for theta with lower L(theta)
```

The objective is therefore not a detail. It is the mathematical definition of what the training process is trying to improve.

### 3. Loss and Objective

Loss and objective are related, but they are not the same level of object.

A pointwise loss measures mismatch on one example:

$$
\ell_\theta(x,y)
\tag{eq I.3.4}
$$

The loss depends on the input $x$, the observed target $y$, and the current parameters $\theta$ because $\theta$ determines the model's prediction.

An objective function aggregates losses into a scalar function of $\theta$:

$$
\mathcal{L}(\theta)
\tag{eq I.3.5}
$$

This distinction matters:

| Object | Level | Meaning |
|---|---|---|
| $\ell_\theta(x,y)$ | One example | Mismatch on one input-target pair |
| $\mathcal{L}(\theta)$ | Distribution, dataset, or batch | Quantity optimized over parameters |
| $\theta^*$ | Optimization result | Parameter value that minimizes the objective |

For categorical prediction, such as class labels or next-token prediction, the model estimates a probability distribution $q_\theta(\cdot\mid x)$. A natural pointwise loss is target surprise:

$$
\ell_\theta(x,y)=-\ln q_\theta(y\mid x)
\tag{eq I.3.6}
$$

This is negative log-likelihood. It is the surprise of the observed target $y$ under the model's estimated distribution $q_\theta(\cdot\mid x)$.

For continuous prediction, the frame shifts from assigning probability to a category toward measuring distance in a target space. If the target has real geometry, such as temperature, price, coordinates, or a continuous vector target, the model may output $\hat y_\theta(x)$ in the same space as $y$. A common pointwise loss is squared error:

$$
\ell_\theta(x,y)=\frac{1}{2}\|\hat y_\theta(x)-y\|_2^2
\tag{eq I.3.7}
$$

The loss must match the prediction problem. Cross-entropy is appropriate when the target is categorical and the model output is a probability distribution over categories. Squared error is appropriate when the target has real geometry and distance carries meaning.

The objective then decides how these pointwise losses are averaged, weighted, regularized, or combined.

### 4. Expected Loss: The Ideal Objective

The ideal learning objective is average loss over the true data-generating distribution.

Let $D$ be the distribution over input-target pairs $(x,y)$. If examples were drawn from $D$, the expected loss is:

$$
\mathcal{L}_{\mathrm{exp}}(\theta)=\mathbb{E}_{(x,y)\sim D}\left[\ell_\theta(x,y)\right]
\tag{eq I.3.8}
$$

This is the quantity we would like to minimize. It measures how well the parameter state $\theta$ performs on the full distribution, not only on one example.

The ideal optimization problem is:

$$
\theta^*=\arg\min_{\theta\in\Theta}\mathcal{L}_{\mathrm{exp}}(\theta)
\tag{eq I.3.9}
$$

For conditional distribution learning with pointwise surprise,

$$
\ell_\theta(x,y)=-\ln q_\theta(y\mid x)
\tag{eq I.3.10}
$$

the expected loss becomes:

$$
\mathcal{L}_{\mathrm{exp}}(\theta)=\mathbb{E}_{(x,y)\sim D}\left[-\ln q_\theta(y\mid x)\right]
\tag{eq I.3.11}
$$

This is the conditional cross-entropy objective. It averages the model's surprise over targets sampled from the true data distribution.

Let $D_X$ be the marginal distribution over inputs. For each input $x$, the true conditional target distribution is $p(\cdot\mid x)$ and the model estimate is $q_\theta(\cdot\mid x)$. Then:

$$
\mathcal{L}_{\mathrm{exp}}(\theta)=\mathbb{E}_{x\sim D_X}\left[H\bigl(p(\cdot\mid x),q_\theta(\cdot\mid x)\bigr)\right]
\tag{eq I.3.12}
$$

Using Chapter I.2's decomposition,

$$
H(p,q)=H(p)+D_{\mathrm{KL}}(p\|q)
\tag{eq I.3.13}
$$

we get:

$$
\mathcal{L}_{\mathrm{exp}}(\theta)=\mathbb{E}_{x\sim D_X}\left[H\bigl(p(\cdot\mid x)\bigr)+D_{\mathrm{KL}}\bigl(p(\cdot\mid x)\|q_\theta(\cdot\mid x)\bigr)\right]
\tag{eq I.3.14}
$$

The entropy term belongs to the data distribution. The model cannot reduce it. The model can only reduce the mismatch term by changing $\theta$ so that $q_\theta(\cdot\mid x)$ becomes closer to $p(\cdot\mid x)$ under this objective.

The chain is:

```text
choose theta
=> produce q_theta(.|x)
=> evaluate target surprise
=> average over the data distribution
=> expected loss L_exp(theta)
```

Expected loss is the cleanest first-principles objective, but it is not directly computable because the true distribution $D$ is not fully known.

### 5. Empirical Loss: The Computable Objective

Training data gives samples, not the full distribution.

Given a finite training set:

$$
\mathcal{D}_{\mathrm{train}}=\{(x_i,y_i)\}_{i=1}^{N}
\tag{eq I.3.15}
$$

the empirical loss is:

$$
\mathcal{L}_{\mathrm{train}}(\theta)=\frac{1}{N}\sum_{i=1}^{N}\ell_\theta(x_i,y_i)
\tag{eq I.3.16}
$$

If the pointwise loss is target surprise, this becomes:

$$
\mathcal{L}_{\mathrm{train}}(\theta)=-\frac{1}{N}\sum_{i=1}^{N}\ln q_\theta(y_i\mid x_i)
\tag{eq I.3.17}
$$

This is computable. Training can evaluate it, or more commonly a mini-batch approximation to it, and use it to update parameters.

The practical optimization problem is therefore:

$$
\hat\theta=\arg\min_{\theta\in\Theta}\mathcal{L}_{\mathrm{train}}(\theta)
\tag{eq I.3.18}
$$

The hat in $\hat\theta$ reminds us that this is an estimate produced from finite data. It is not guaranteed to equal the ideal minimizer $\theta^*$ of expected loss.

The central optimization tension is:

```text
wanted objective: expected loss L_exp(theta)
computable objective: empirical loss L_train(theta)
training optimizes the computable proxy
useful learning requires the result to transfer
```

This is why empirical loss is both powerful and dangerous. It gives optimization something concrete to minimize, but it may reward structure that exists only in the training set.

### 6. Optimization Over Parameter Space

Parameter space is the space of possible values of $\theta$.

For a small model, $\theta$ might contain a few weights. For a frontier model, $\theta$ contains billions or trillions of numerical parameters. Each point in parameter space selects a different function $q_\theta(\cdot\mid x)$.

The loss landscape is the objective value over that parameter space:

```text
theta value
=> model function q_theta
=> objective value L(theta)
```

Optimization moves through this landscape. It tries to find parameter regions where the objective is lower.

In simple mathematical problems, one might solve the minimization analytically. Deep learning cannot usually do that. The parameter space is too high-dimensional, the model is too nonlinear, the training data is too large, and the objective landscape is not globally simple.

So training uses iterative optimization. It starts from an initial parameter state $\theta_0$, evaluates a proxy objective on data, and repeatedly changes the parameters:

$$
\theta_0 \to \theta_1 \to \theta_2 \to \cdots
\tag{eq I.3.19}
$$

The goal is not to prove that each step finds the global best model. The goal is to make many small changes that tend to reduce the objective and produce useful predictive structure.

Part II will make the mechanism concrete. Gradient descent uses gradients to choose local directions in parameter space. Backpropagation computes those gradients efficiently through neural-network layers. But optimization itself is the more general frame: search for parameters that improve an objective.

### 7. Objective Design and Proxy Risk

The objective defines what the training process rewards.

If the objective is cross-entropy, optimization rewards parameter values that assign higher probability to observed targets. If the objective is squared error, optimization rewards parameter values that put predictions closer to continuous targets. If the objective includes regularization, optimization also rewards simpler or constrained parameter states.

This creates a central rule:

```text
objective defines pressure
optimization follows pressure
learned behavior reflects pressure plus data plus architecture
```

A good objective is aligned with the structure we want the model to learn. A poor objective can be optimized successfully while producing the wrong behavior.

This is the proxy problem. The objective is a mathematical proxy for what we want. Lower objective value establishes improvement only under the chosen criterion and measured distribution; whether that improvement transfers depends on the proxy, data, evaluation, and deployment conditions.

The sharper version is Goodhart's law: when a measure becomes a target, optimization pressure can exploit the measure instead of improving the underlying goal.

In learning, this means:

```text
optimize the right proxy well
=> useful capability may emerge

optimize the wrong proxy strongly
=> the metric improves while desired behavior fails
```

This is not a reason to avoid objectives. It is a reason to treat objective design as foundational.

### 8. Failure Modes and Limits

Optimization makes learning possible, but it also creates characteristic failure modes.

| Failure | Mechanism | Result |
|---|---|---|
| Wrong objective | The scalar criterion rewards the wrong property | Optimization improves the metric while desired behavior fails |
| Empirical overfitting | $\mathcal{L}_{\mathrm{train}}$ falls by fitting accidental training detail | Expected loss or deployment performance remains poor |
| Distribution mismatch | Training data differs from future data | Optimized parameters fail under shift |
| Objective imbalance | One term in a combined objective dominates others | The model sacrifices important behavior not represented strongly enough |
| Optimization instability | The search process moves poorly through parameter space | Training diverges, stalls, or finds weak solutions |
| Goodharting | Strong optimization exploits the measure | Metric improves while real-world quality degrades |

The epistemic limit is direct: optimization tells us how a system improves a chosen objective. It does not tell us whether that objective captures the full human, causal, social, safety, or deployment problem.

### 9. Key Takeaways

* The architecture defines a function family, parameters select one function, and the objective defines what counts as better.
* Pointwise loss scores one example; expected and empirical objectives aggregate loss at distribution and dataset levels.
* Optimization searches parameter space for lower objective values using the computable proxy available from data.
* Objective design is foundational because learned behavior follows pressure from data, architecture, and the optimized criterion.
* Objective improvement is evidence about the proxy, not automatic evidence that the real-world goal improved.


## Chapter I.4: Learning and Representation

### 1. The Problem

Chapter I.3 framed training as an optimization problem:

$$
\theta^*=\arg\min_{\theta\in\Theta}\mathcal{L}(\theta)
\tag{eq I.4.1}
$$

This gives learning its mathematical frame, but it does not yet explain when optimization becomes useful learning.

Optimization is search under an objective. Learning is the result of that search when parameter changes capture reusable structure in data.

A model can reduce a training objective for different reasons. It may capture real regularities. It may memorize examples. It may exploit artifacts. It may learn a proxy that improves the metric without improving the desired behavior.

So the learning question is sharper than the optimization question:

```text
When does optimizing an objective produce internal structure that transfers beyond the examples used to fit it?
```

That is the subject of this chapter.

### 2. Training as Optimization-Driven Parameter Change

Training changes parameters through repeated objective-driven updates.

At a high level, the training process is:

```text
current parameters theta
=> model prediction q_theta(.|x)
=> loss on observed targets
=> objective value
=> optimization update
=> new parameters theta
```

This loop is not merely a sequence of operations. It is optimization acting on a parameterized model.

The architecture defines a family of possible functions. The current parameter value $\theta$ selects one function $q_\theta(\cdot\mid x)$. The objective $\mathcal{L}(\theta)$ scores that choice. The optimizer changes $\theta$ so that future objective values may become lower.

The abstract loop is therefore:

```text
function family
=> selected function
=> objective evaluation
=> parameter search
=> changed function
```

Part II will show the concrete mechanism: forward pass, loss computation, gradients, backpropagation, and parameter update. Part I only needs the foundation: learning requires objective-driven change of internal structure.

### 3. From True Distribution to Model Estimate

The core learning problem still follows the distributional frame from Chapter I.2.

There is a true conditional distribution $p(y\mid x)$ that produces targets. The model does not know this distribution directly. It only sees samples and produces its own estimate $q_\theta(y\mid x)$.

Chapter I.3 showed how target surprise becomes a pointwise loss, and how pointwise losses aggregate into an objective. This chapter uses that frame rather than re-deriving it. The important learning pressure is:

```text
true distribution p(.|x)
=> observed targets y
=> model estimate q_theta(.|x)
=> target surprise
=> objective
=> optimization pressure on theta
```

The target comes from the data distribution. The surprise is evaluated under the model distribution. Training changes $\theta$ so that future targets become less surprising under the chosen objective.

### 4. Generalization: When Optimization Becomes Learning

Chapter I.3 defined the ideal goal as low expected loss $\mathcal{L}_{\mathrm{exp}}(\theta)$ and the computable training proxy as empirical loss $\mathcal{L}_{\mathrm{train}}(\theta)$. Optimization can directly lower the proxy. Learning requires the resulting parameter state to work beyond the examples used to fit it.

This is the generalization problem.

The theoretical generalization gap compares the ideal distribution-level quantity with the training proxy:

$$
\mathrm{Gap}_{\mathrm{theory}}(\theta)=\mathcal{L}_{\mathrm{exp}}(\theta)-\mathcal{L}_{\mathrm{train}}(\theta)
\tag{eq I.4.2}
$$

Because $\mathcal{L}_{\mathrm{exp}}$ is unknown, practice uses held-out data. If $\mathcal{L}_{\mathrm{test}}(\theta)$ is the loss measured on held-out examples, then the practical gap is:

$$
\mathrm{Gap}_{\mathrm{test}}(\theta)=\mathcal{L}_{\mathrm{test}}(\theta)-\mathcal{L}_{\mathrm{train}}(\theta)
\tag{eq I.4.3}
$$

A small measured gap means that train and held-out losses are similar under the sampled distributions. It does not imply that either loss is low, that the split is unbiased or uncontaminated, or that deployment conditions match the evaluation distribution. The gap is a useful diagnostic, not a sufficient test of useful learning or deployment robustness.

Generalization is therefore the bridge from optimization to learning:

```text
optimization lowers empirical loss
=> learning requires reusable structure
=> reusable structure lowers loss on new examples
```

A model that only lowers training loss by memorizing accidental details has optimized a dataset. A model that lowers loss on new examples has learned structure that transfers.

### 5. Learning as Reusable Compression

Chapter I.2 showed that better prediction and shorter description are two views of the same distributional structure. If a model assigns less surprise to data, the data can be described more compactly under that model.

Training searches for parameters that reduce objective value. When this reduction captures reusable regularity, learning becomes reusable compression.

The chain is:

```text
regularity in data
=> objective rewards better prediction
=> optimization changes theta
=> q_theta assigns lower surprise
=> representation preserves useful structure
=> new examples become easier to predict
```

This is why learning is more than storing examples. Storing an example can reduce surprise if the same example appears again. Learning a reusable pattern can reduce surprise across many examples that share structure.

For example, a model may see many sentences where geography, tourism, and natural features co-occur. It does not need to store only the exact phrase `Vietnam is beautiful because of its mountains`. Useful learning means it captures structure that can help with related continuations such as `Vietnam is beautiful because of its beaches`, `Vietnam is beautiful because of its rivers`, or `Vietnam is beautiful because of its old towns`.

The model's objective does not explicitly say “learn geography.” It rewards lower target surprise. If geography-like structure helps reduce surprise across many examples, optimization can make parameters preserve that structure.

Useful learning is therefore:

```text
optimization that builds reusable compression
```

### 6. Representation: Where Learned Structure Appears

The reusable structure learned during training must be expressed somewhere.

At the abstract level, it is stored in parameters $\theta$ and used to build internal representations from inputs.

Write:

$$
z=r_\theta(x)
\tag{eq I.4.4}
$$

Here $r_\theta$ is the representation function shaped by parameters, and $z$ is the internal representation produced for input $x$.

To isolate what makes a representation reusable, it is useful to separate two roles inside the model: the part that builds an internal representation and the part that uses that representation to score targets. We can still write both roles under the global parameter set $\theta$, while remembering that real models contain many parameter groups.

The model then uses this representation to estimate targets:

$$
q_\theta(y\mid x)=h_\theta(y\mid r_\theta(x))
\tag{eq I.4.5}
$$

This equation separates two roles:

```text
r_theta(x): build an internal representation from evidence
h_theta(y | r_theta(x)): use that representation to score possible targets
```

The representation $z$ is not a copy of the input. It is not guaranteed to be human-readable. It is a task-shaped internal state that preserves information useful for reducing the objective.

If a detail of $x$ helps predict $y$, training pressure can make $r_\theta(x)$ preserve it. If a detail does not help, the representation may suppress it. If two inputs lead to similar target distributions, their representations may become similar. If they require different predictions, the representation must preserve their difference.

This is the first-principles bridge into Part II:

```text
parameters theta
=> representation function r_theta
=> internal representation z
=> model distribution q_theta(.|x)
=> loss
=> objective
=> optimization updates theta
```

Part II will replace the abstract $r_\theta(x)$ with concrete machinery: tokens, vectors, embeddings, neural-network layers, logits, gradients, and backpropagation.

### 7. Why Learning Works

Optimization-based learning can work when several conditions align.

First, the data must contain reusable regularity. If there is no structure connecting $x$ and $y$, no optimizer can extract a transferable pattern.

Second, the architecture must define a function family capable of representing that regularity. Parameters can only select functions available inside the architecture's hypothesis space.

Third, the objective must reward the structure we want. If the objective rewards the wrong proxy, optimization can improve the number while missing the desired behavior.

Fourth, the optimization process must find useful parameter regions. Deep-learning objectives are high-dimensional and nonconvex, success is not guaranteed by the existence of a good parameter value.

Fifth, evaluation must detect whether the learned structure transfers beyond the training distribution.

The full foundation chain becomes:

```text
uncertainty
=> information measures surprise
=> prediction estimates q_theta(.|x)
=> loss measures target mismatch
=> objective aggregates loss
=> optimization searches parameter space
=> learning captures reusable structure
=> representation expresses that structure
```

This chain explains why learning is possible without hand-writing every rule. The programmer defines the architecture, data pipeline, objective, and optimization method. The model discovers parameter values that reduce the objective. When those parameters encode reusable regularities, the model has learned.

### 8. Failure Modes and Limits

Learning can fail even when optimization succeeds.

| Failure | Mechanism | Result |
|---|---|---|
| Underfitting | The architecture or representation cannot express needed structure | Loss remains high on training and new data |
| Memorization | Optimization stores accidental details of training examples | Training loss falls but reusable structure is weak |
| Wrong objective | The objective rewards a poor proxy | Optimization improves the metric while desired behavior fails |
| Spurious correlation | The model captures dependence without causal structure | Performance fails under intervention or shift |
| Distribution shift | Deployment data differs from train/test data | Low measured loss no longer predicts reliable behavior |
| Evaluation leakage | Test examples or benchmark patterns appear in training | Apparent generalization is inflated |

Large neural networks complicate classical intuitions. They may have enough capacity to memorize training data and still generalize surprisingly well. The reasons are not fully settled. Candidate explanations include data structure, architecture bias, scale, optimization dynamics, implicit regularization, representation geometry, and phenomena such as double descent.

A small generalization gap is evidence only about the sampled training and evaluation distributions. Deployment shift, causal validity, and safety require separate tests.

### 9. Training vs Inference

Training and inference are different operations.

| Operation | Do parameters change? | Function |
|---|---:|---|
| Training | Yes | Optimize an objective and change parameters |
| Post-training, including fine-tuning | Yes | Continue optimization under curated examples, feedback, or preferences |
| Inference | No | Use fixed parameters with current input |
| Retrieval | No | Add external evidence to the current input |

During training, the system evaluates losses and updates $\theta$. During inference, the model uses fixed $\theta$ and current evidence $x$ to produce $q_\theta(\cdot\mid x)$.

A prompt can change the current input. It does not normally change the learned parameters.

This distinction prevents a common error: treating every useful response as if the model learned during the conversation. The model may use context, follow instructions, retrieve evidence, or reason over the prompt, but unless parameters change, it is inference, not training.

### 10. Key Takeaways

* Optimization becomes learning when parameter changes capture reusable structure rather than only fitting examples.
* Generalization is the bridge from lower empirical loss to transfer on new data.
* Useful learning is reusable compression: parameters preserve regularities that reduce future surprise.
* Representations are task-shaped internal numerical states produced by the learned parameter system.
* Training changes parameters; ordinary inference uses fixed parameters with current evidence.


## Chapter I.5: Mathematical Substrate

### 1. The Problem

Machine learning is not built on one mathematical field.

It combines several mathematical languages because learning has several different jobs. A model must measure uncertainty, reason from finite samples, represent signals numerically, transform representations, measure sensitivity, search for better parameters, and execute these operations at scale.

This chapter is not a mathematics course. It does not teach information theory, probability, statistics, linear algebra, calculus, or optimization from scratch. It is a map. Its purpose is to show why machine learning needs each mathematical substrate, what problem each one solves, and where it appears in the machine-learning and data-science value chain.

The order follows the logic of this guide, not the usual order of a mathematics curriculum:

```text
information theory
=> probability and statistics
=> linear algebra
=> geometry
=> calculus
=> optimization
=> numerical computation
```

Information theory appears first because Part I begins from uncertainty, surprise, cross-entropy, KL divergence, and compression. Probability and statistics then explain the distributional world underneath those quantities. Linear algebra, geometry, calculus, and optimization explain how those quantities become trainable numerical systems.

The chapter may name later mechanisms, but only as landmarks. Part II owns the concrete formulas for embeddings, vector geometry, neural-network layers, gradients, and backpropagation. Later Parts own attention, scaling, serving, hardware, retrieval, tools, and multimodal systems.

### 2. Information Theory: Surprise, Uncertainty, and Compression

Information theory gives machine learning a language for measuring surprise.

Its core concepts are information content, entropy, conditional entropy, mutual information, cross-entropy, KL divergence, and compression. These concepts solve a foundational problem: how can uncertainty, prediction error, and distribution mismatch become measurable quantities?

In the learning chain, information theory answers:

```text
How surprising was the observed target under the model's estimate?
How much uncertainty remains after evidence arrives?
How much extra surprise comes from using q instead of p?
How does better prediction become shorter description?
```

This is why it fits language modeling so naturally. A language model estimates $q_\theta(y\mid x)$, the probability of a target $y$ given evidence $x$. When the target is categorical, the loss can be read as target surprise under the model. Averaged across data, this becomes cross-entropy. Compared with the irreducible entropy of the data distribution, the extra cost is KL mismatch.

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Information content | Surprise of one observed event |
| Entropy | Average uncertainty under a distribution |
| Conditional entropy | Remaining uncertainty after evidence |
| Mutual information | How much evidence reduces uncertainty |
| Cross-entropy | Average model-assigned surprise |
| KL divergence | Extra surprise from distribution mismatch |
| Compression | Operational view of predictable regularity |

Information theory does not prove truth or causality. It measures uncertainty and mismatch inside a distributional frame. A model can reduce surprise by learning reusable structure, but it can also reduce surprise by learning artifacts, leakage, duplication, bias, or formatting conventions.

### 3. Probability and Statistics: Distributions, Samples, and Estimation

Probability gives machine learning its language for uncertainty. Statistics gives it a language for learning from finite data.

The core concepts are random variables, distributions, conditional probability, expectation, samples, estimators, variance, sampling error, and generalization. These concepts solve the problem that data science always faces: the true data-generating distribution is not directly visible, but finite samples are.

In this guide, the central probabilistic distinction is:

```text
p(.|x): true conditional distribution
q_theta(.|x): model-estimated conditional distribution
```

The model does not observe $p(\cdot\mid x)$ directly. It observes examples sampled from some data process and uses them to adjust $q_\theta(\cdot\mid x)$.

Statistics explains the gap between what we want and what we can compute:

```text
unknown distribution
=> finite sample
=> empirical estimate
=> optimization proxy
=> generalization question
```

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Distribution | Describes possible outcomes and their probabilities |
| Conditional probability | Models prediction after evidence |
| Expectation | Defines ideal averages over a distribution |
| Sample | Finite observation from a larger process |
| Estimator | Computable approximation of an unknown quantity |
| Train/test split | Practical diagnostic for transfer beyond training data |
| Generalization | Whether sample-learned structure transfers |

Probability and statistics fit ML because learning is not only fitting data. It is using finite observations to build structure that works beyond those observations.

### 4. Linear Algebra: Representation and Transformation

Linear algebra gives machine learning its language for numerical representation.

The core concepts are scalars, vectors, matrices, tensors, dimensions, matrix multiplication, projections, and linear transformations. These concepts solve the problem of making signals computable. Text, images, audio, tables, documents, and code must become numerical objects before a model can transform them.

In the learning chain, linear algebra answers:

```text
How can data become vectors and tensors?
How can parameters transform representations?
How can many examples be processed together?
How can model computation be expressed as operations on arrays?
```

Part II will make this concrete with token IDs, embedding matrices, hidden representations, output projections, and batch tensors. Later Parts will use the same substrate for attention, multimodal tokens, retrieval vectors, and model-serving computations.

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Scalar | One number: loss, logit, probability, gradient component |
| Vector | Numerical representation of an item or state |
| Matrix | Learned transformation between vector spaces |
| Tensor | Multi-dimensional container for batches, sequences, channels, heads, or layers |
| Dimension | Number of coordinates available for representation |
| Projection | Mapping information into another space or subspace |
| Matrix multiplication | Core operation behind many model transformations |

Linear algebra fits ML because learned systems must store and transform many numerical relationships efficiently. It is the language of representation and transformation.

### 5. Geometry: Similarity, Direction, and Structure

Geometry gives machine learning a language for relations between representations.

The core concepts are distance, norm, angle, direction, similarity, neighborhoods, manifolds, and high-dimensional structure. These concepts solve a different problem from linear algebra. Linear algebra says how numerical objects are represented and transformed. Geometry asks how those objects relate.

In the learning chain, geometry answers:

```text
Which representations are close?
Which directions matter?
Which examples form neighborhoods?
How does training organize internal spaces?
```

Part II will introduce concrete similarity tools such as dot product, norm, and cosine similarity. Later Parts will reuse geometric thinking in embedding spaces, nearest-neighbor search, retrieval, attention scores, clustering, representation analysis, and multimodal alignment.

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Distance | Measures separation between representations |
| Norm | Measures magnitude of a vector or update |
| Direction | Captures how a representation or parameter changes |
| Similarity | Compares representations for relatedness |
| Neighborhood | Groups nearby examples or states |
| High-dimensional space | Allows many features to coexist and interact |

Geometry fits ML because representation learning is not only about storing vectors. It is about shaping spaces so that useful predictive relations become easier to exploit.

### 6. Calculus: Sensitivity and Local Change

Calculus gives machine learning its language for change.

The core concepts are derivative, partial derivative, gradient, chain rule, local approximation, and sensitivity. These concepts solve the problem of knowing how a small change in one quantity affects another.

In deep learning, the central sensitivity question is:

```text
If this parameter changes slightly, how does the objective change?
```

That question is the bridge from objective function to trainable parameters. If the objective depends on the parameters, and if we can estimate local sensitivity, then training can make local improvements rather than searching blindly.

Part II will make this concrete with gradient descent and backpropagation. The calculus substrate explains why those mechanisms are possible: a composed computation can be differentiated by propagating local sensitivities through the computation graph.

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Derivative | Sensitivity of one quantity to another |
| Partial derivative | Sensitivity with respect to one variable while others are fixed |
| Gradient | Collection of sensitivities with respect to many parameters |
| Chain rule | Sensitivity through composed functions |
| Local approximation | Why small parameter changes can be evaluated locally |

Calculus fits ML because learning needs direction. It tells the optimizer how the objective changes near the current parameter state.

### 7. Optimization: Search Under an Objective

Optimization gives machine learning its language for improvement.

The core concepts are objective function, parameter space, search space, minimization, local improvement, constraints, proxy objectives, and trade-offs. These concepts solve the problem of choosing one parameter state from many possible parameter states.

In the learning chain, optimization answers:

```text
What quantity should become smaller?
Which variables can be changed?
How should the search move through parameter space?
When does a lower objective fail to mean better real behavior?
```

Chapter I.3 owns the abstract optimization frame. Part II will show the concrete gradient-based mechanism used by neural networks. Later Parts will show that optimization appears again in pretraining, post-training, preference optimization, inference-time search, tool selection, and system behavior.

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Objective function | Defines what “better” means mathematically |
| Parameter space | Set of choices available to training |
| Search | Process of moving toward better choices |
| Constraint | Restriction on possible solutions or behavior |
| Proxy objective | Computable target that may differ from the true goal |
| Trade-off | Competing criteria that cannot all be maximized at once |

Optimization fits ML because learning is not only measuring error. It is searching for parameter values that reduce a chosen objective. This is powerful, but it also creates proxy risk: the system may improve the optimized quantity while missing the intended goal.

### 8. Numerical Computation: Making the Substrate Executable

Numerical computation gives machine learning its language for execution at scale.

The core concepts are tensor computation, finite precision, parallelism, memory use, compute cost, and numerical stability. These concepts solve the practical problem that the mathematical objects in ML are not manipulated symbolically by hand. They are executed as large numerical programs.

In the learning chain, numerical computation answers:

```text
How can these operations run over many examples, many parameters, and many layers?
How do finite precision and memory limits affect training and inference?
How does mathematical structure become executable computation?
```

Part II will introduce batches and tensor shapes. Later Parts will make scale, serving, inference, accelerators, memory movement, and deployment constraints concrete. Here, the point is only the substrate: modern ML is mathematics executed as large-scale numerical computation.

The value-chain role is:

| Concept | Role in ML / data science |
|---|---|
| Tensor computation | Runs operations on batches, sequences, and model states |
| Finite precision | Approximates real arithmetic with hardware-representable numbers |
| Parallelism | Performs many numerical operations at once |
| Memory use | Limits how much data, context, and model state can be processed |
| Numerical stability | Prevents computation from becoming unreliable or divergent |
| Compute cost | Determines what can be trained or served in practice |

Numerical computation fits ML because a model is not only a mathematical object. It is an executable system constrained by hardware, memory, precision, latency, and cost.

### 9. How the Substrate Fits Together

Each mathematical language solves a different part of the machine-learning value chain.

```text
data and uncertainty
=> information theory measures surprise
=> probability/statistics connect samples to distributions
=> linear algebra represents data numerically
=> geometry organizes representation relations
=> calculus measures local sensitivity
=> optimization searches parameter space
=> numerical computation executes the process at scale
=> learning builds reusable representations
```

No single branch explains machine learning alone. Information theory without optimization measures surprise but does not change parameters. Optimization without probability can lower an objective without knowing whether it generalizes. Linear algebra without statistics can transform arrays without explaining what the data means. Calculus without an objective gives sensitivity but no criterion. Numerical computation without the conceptual frame gives fast operations without understanding what is being optimized.

The power of machine learning comes from their composition.

### 10. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Math-course drift | The substrate chapter tries to teach every field in detail | The guide loses its first-principles narrative |
| Formula ownership leak | A substrate map re-derives mechanisms owned by later Parts | Later chapters become repetitive or confusing |
| Probability-only view | Learning is reduced to statistics without representation and optimization | The role of architecture and search is underexplained |
| Optimization-only view | Learning is reduced to minimizing a number | Proxy failures and generalization limits are missed |
| Linear-algebra-only view | Models are treated as tensor machinery only | Uncertainty, objective, and learning meaning disappear |
| Math overclaim | Mathematical precision is mistaken for truth, causality, alignment, or reliability | Distributional success is overinterpreted |

The mathematical substrate supports the conceptual foundations. It does not replace them.

### 11. Key Takeaways

* Information theory and probability/statistics connect surprise, distributions, finite samples, and generalization.
* Linear algebra and geometry provide numerical representations, transformations, similarity, and structure.
* Calculus supplies local sensitivity and optimization supplies search under an objective.
* Numerical computation makes the mathematical chain executable under precision, memory, and compute constraints.
* The mathematical fields work as one substrate; none replaces the guide’s causal learning primitives.


## Synthesis

### 1. Learning as Reusable Compression

Part I established the primitive logic of learning systems. Intelligence begins with useful behavior under uncertainty, but the model-level primitive is narrower: conditional prediction. Given evidence $x$, the model estimates which outputs remain probable:

$$
q_\theta(y\mid x)
\tag{eq I.0.1}
$$

That estimate becomes useful only when uncertainty, error, and improvement can be made operational.

```text
uncertainty
=> evidence changes a distribution
=> prediction assigns probabilities
=> observed outcomes create surprise
=> loss measures mismatch
=> objective aggregates pressure
=> optimization changes parameters
=> representations preserve learned structure
```

Information theory supplies the measurement layer. Entropy describes uncertainty under a distribution. Conditional entropy describes what remains after evidence. Mutual information describes the uncertainty removed by that evidence. Cross-entropy measures surprise when real outcomes are evaluated under the model's distribution, while KL divergence isolates the extra surprise created by mismatch. Compression gives the same relation an operational form: predictable regularity permits shorter expected description.

Optimization turns measurement into change. A pointwise loss scores one prediction, an objective combines losses into a scalar function of the parameter state, optimization searches parameter space for states with lower objective value. The objective therefore defines the pressure applied to the model. The architecture defines which functions are reachable, the data determines which regularities are available, and the optimizer determines how the search proceeds.

Optimization becomes learning when the resulting parameter changes capture structure that remains useful beyond the examples used to fit the model. This is the role of generalization. Lower empirical loss can come from reusable regularity, memorization, leakage, artifacts, bias, or a weak proxy. Useful learning is the case in which the learned structure continues to reduce surprise on new examples drawn from the relevant distribution.

Representation is where that structure becomes operational. Parameters shape a representation function $r_\theta(x)$ that preserves information useful for estimating targets and can suppress information that does not help the objective. In this sense, learning is reusable compression:

```text
regularity in data
=> objective rewards predictive structure
=> optimization changes parameters
=> representations preserve useful information
=> new examples become easier to predict
```

The mathematical substrates support different parts of this chain. Probability and statistics connect finite samples to unknown distributions. Linear algebra and geometry provide numerical spaces for representation and transformation. Calculus supplies local sensitivity. Optimization supplies parameter search. Numerical computation makes the process executable at scale. Their value comes from composition rather than from any one field in isolation.

The central boundaries remain:

```text
model estimates
system selects
runtime executes
```

and:

```text
lower objective
!= truth
!= causality
!= robustness
!= alignment
!= deployment reliability
```

Every later mechanism inherits this boundary. New architectures, objectives, modalities, tools, and serving controls can add capability, evidence, or protection, but none converts distributional fit into those stronger guarantees by itself.

Part I therefore establishes a precise but distribution-bound account of learning: data supplies observations, the objective supplies pressure, optimization changes parameters, and representations store reusable predictive structure. Part II makes this abstract frame computational by turning symbols into vectors, vectors into trainable representations, and objective pressure into gradients and parameter updates.

---

# Part II: Deep Learning and NLP Foundations

## Introduction
Part I established the primitive chain behind learning:

```text
uncertainty => information => conditional prediction => loss => objective => optimization => learning => representation
```

It used five stable learning objects:

- $x$: evidence given to the model,
- $y$: target output,
- $p(\cdot\mid x)$: the true conditional distribution,
- $q_\theta(\cdot\mid x)$: the model's estimated conditional distribution,
- $\theta$: learned parameters changed by training.

Part I also introduced three optimization objects:

- $\ell_\theta(x,y)$: pointwise loss on one example,
- $\mathcal{L}(\theta)$: objective function optimized over parameters,
- $\Theta$: parameter search space.

Part II makes this chain computational.

Natural Language Processing, or **NLP**, is the computational treatment of language. In this guide, NLP begins with a narrow problem: how can human-readable text become a form that a learning machine can process? Text must become discrete units. Discrete units must become numbers. Numbers must become vectors. Vectors must become internal representations. Those representations must be transformed into model probabilities $q_\theta(\cdot\mid x)$. Pointwise loss must measure target surprise. A batch objective must aggregate examples into a computable proxy. Gradients must give local optimization direction. Backpropagation must compute those gradients through the network. An optimizer must update $\theta$.

The central chain of Part II is:

```text
text
=> tokens
=> token IDs
=> vectors
=> embeddings
=> hidden representations
=> logits
=> q_theta(.|x)
=> pointwise loss
=> batch objective
=> gradients
=> optimizer update
=> changed parameters
=> changed future representations
```

This Part is still not the Transformer. It does not explain sequence modeling, recurrence, attention, context windows, causal masking, decoder-only training, post-training, retrieval, tools, agents, or multimodal systems. It builds the numerical substrate and the concrete optimization mechanism those later mechanisms require.

The key bridge from Part I is representation.

Part I used the abstract notation:

$$
z=r_\theta(x)
\tag{eq II.0.1}
$$

where $r_\theta(x)$ is an internal representation of input $x$. Part II makes this concrete. A representation is an internal numerical state that preserves information useful for later prediction. It is not a definition, not a memory record, and not a human-readable explanation. It is a task-shaped numerical object shaped by objective-driven optimization.

The guiding question of Part II is therefore:

```text
How can text become a trainable numerical representation that supports q_theta(y|x), and how can optimization update the parameters that build it?
```


## Terminology and Notation

Part II uses a small computational vocabulary.

| Term | Meaning |
|---|---|
| **Scalar** | One number, such as a loss, objective value, probability, logit, or gradient component. |
| **Vector** | A one-dimensional array of numbers, such as $v\in\mathbb{R}^d$. |
| **Matrix** | A two-dimensional array, often a learned linear transformation. |
| **Tensor** | A multi-dimensional array, the general data object used in deep learning. |
| **Shape** | The size of each tensor dimension, such as $[B,T,d]$. |
| **Parameter / weight** | A learned value in $\theta$ changed by training. |
| **Parameter space** | The set $\Theta$ of possible parameter states. |
| **Activation** | A temporary computed value inside a forward pass. |
| **Layer** | A parameterized transformation that maps one representation to another. |
| **Hidden representation** | An internal vector $h_\ell$ produced inside the network, not directly observed as final output. A layer activation can also be a hidden representation when it is passed onward. |
| **Logit** | A raw score $s_i$ before normalization into a probability. |
| **Softmax** | The normalization that turns logits $s_i$ into probabilities $q_\theta(y=i\mid x)$. |
| **Pointwise loss** | Mismatch on one example, written $\ell_\theta(x,y)$. For token prediction, it is target surprise $-\ln q_\theta(y\mid x)$. |
| **Objective function** | A scalar function of parameters, written $\mathcal{L}(\theta)$, that training tries to minimize. |
| **Batch objective / batch loss** | A mini-batch estimate $\widehat{\mathcal{L}}_B(\theta)$ used for one update step. |
| **Gradient** | Sensitivity of the objective to parameters, written $\nabla_\theta\mathcal{L}(\theta)$ or $\nabla_\theta\widehat{\mathcal{L}}_B(\theta)$. |
| **Backpropagation** | The chain-rule algorithm for computing gradients through layers. |
| **Optimizer** | The rule that uses gradients to move through parameter space. |
| **Training** | Forward pass, loss/objective computation, backward pass, and parameter update. |
| **Inference** | Use of fixed parameters $\theta$ with current input $x$. |
| **Batch** | A group of examples processed together. |
| **Token** | A discrete text unit used by the model. |
| **Embedding** | A learned vector representation of a token or other discrete item. |

A notation warning matters immediately. In Part I, $x$ means input evidence. In some local vector formulas, a vector may also be written as $x\in\mathbb{R}^d$. To avoid confusion, Part II usually writes local vectors as $v$ or $h$. The abstract input remains $x$.


## Chapter II.1: Tokens, Symbols, and Language

### 1. The Problem

Part I used $x$ as input evidence. For a language model, that evidence begins as text.

But raw text is not yet a machine-learning object. It is a human convention: letters, accents, spaces, punctuation, numbers, code fragments, names, emojis, URLs, and mixed languages. A neural network cannot update weights from “meaning” directly. It needs a finite set of discrete objects it can index.

The first NLP problem is therefore not understanding. It is discretization:

```text
raw text => finite symbols => indices a model can use
```

In this Part, that computational treatment starts with the smallest required move: convert language into a form that can enter a learning system.

The goal of tokenization is not to solve meaning. It is to turn text into a controlled symbolic input $x=(i_1,\dots,i_T)$, where each $i_t$ is an index the model can later map to a vector.

### 2. From Text to Tokens

A **token** is a discrete text unit defined by a tokenizer. A token may be a word, part of a word, punctuation, a number fragment, a code fragment, or a spacing pattern.

The tokenizer creates the first computational chain:

```text
text => tokens => token IDs
```

For example, the text:

```text
Vietnam has mountains
```

may become:

```text
["Vietnam", " has", " mountains"] => [18421, 706, 12963]
```

The exact split is model-specific. Another tokenizer may choose different tokens or different IDs. The important point is not the particular numbers. The important point is that open-ended text has become a finite sequence of indices.

A token ID $i$ answers only one question:

```text
Which entry of the vocabulary is this?
```

It does not answer:

```text
What does this token mean?
```

The integer $18421$ is not semantically close to $18422$. It is not larger in meaning than $706$. It is only a row selector for later numerical tables.

This distinction matters because it prevents a false geometry. Raw token IDs are discrete labels, not learned representations.

### 3. Vocabulary as the Finite Alphabet

A model needs a finite set of possible tokens. Call this set the vocabulary, written $\mathcal{V}$. Its size is $|\mathcal{V}|$.

Once the vocabulary exists, tokenization converts text into IDs. If a tokenized sequence has length $T$, we write it as $(i_1,i_2,\dots,i_T)$, where $i_t$ is the token ID at position $t$.

Each ID must point to one vocabulary entry:

$$
i_t\in\{1,\dots,|\mathcal{V}|\}
\tag{eq II.1.1}
$$

This equation says only that every token ID $i_t$ is a valid index into the vocabulary $\mathcal{V}$. It does not say how the model uses word order. It does not say how previous tokens influence later tokens. It does not say how meaning is formed.

At this stage, Part I's abstract input $x$ has one concrete form:

$$
x=(i_1,i_2,\dots,i_T)
\tag{eq II.1.2}
$$

The model still cannot learn much from $x$ in this form. The sequence is indexable, but the IDs have no useful distance, direction, or algebra. That problem motivates vectors in Chapter II.2.

### 4. Why Subword Tokenization Exists

The vocabulary $\mathcal{V}$ must be finite, but language is open-ended.

A word-level tokenizer gives short sequences for common words, but it fails or becomes inefficient with rare words, names, spelling variants, code identifiers, and multilingual text. A character-level tokenizer can represent almost anything, but it creates long sequences. Longer sequences make computation more expensive and make long-range structure harder to model.

Subword tokenization is the compromise:

```text
word tokens: compact but brittle
character tokens: flexible but long
subword tokens: reusable fragments with manageable length
```

Frequent patterns can become single tokens. Rare patterns can be decomposed into smaller reusable pieces. A new name or technical term does not need to be in the vocabulary as a whole word, it can be represented by fragments already in $\mathcal{V}$.

This is a compression idea. If a text fragment appears often, giving it a reusable token can shorten many sequences. If it appears rarely, decomposing it avoids wasting vocabulary capacity.

So tokenization already echoes Part I:

```text
regularity in text
=> reusable symbol
=> shorter representation
```

But this is only symbolic compression. It does not yet build the learned internal representation $r_\theta(x)$ from Part I. Tokenization produces the input symbols that later objective-driven optimization will shape through learned parameters.

### 5. What Tokenization Gives and Does Not Give

Tokenization gives the model a finite symbolic input. It turns raw text into $x=(i_1,\dots,i_T)$, where each $i_t$ is a valid vocabulary index.

It does not give semantic geometry. The model still has no reason to treat two related tokens as close. It does not know that `mountain` and `river` may appear in similar contexts. It does not know that a code identifier and a natural-language word follow different conventions.

That structure must be learned later through objective-driven changes to parameters $\theta$.

The role of tokenization is therefore narrow but essential:

```text
make language indexable
so that learning can later make it representable
```

### 6. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Inefficient split | Common words or code fragments are broken into too many tokens | Longer sequences and higher compute cost |
| Poor multilingual coverage | The vocabulary fits some scripts or languages better than others | Unequal performance across languages |
| Rare-name fragmentation | Names or domain terms are split awkwardly | Harder entity tracking and weaker form memorization |
| Boundary artifact | The model learns tokenizer quirks | Behavior depends on representation accidents |
| ID misconception | Integer IDs are treated as meaningful magnitudes | Arithmetic on raw IDs creates false structure |

Tokenization is an engineering discretization. It is necessary for computation, but it is not a theory of meaning. The same sentence can be tokenized differently by different models.

### 7. Key Takeaways

* A token is a discrete text unit defined by a tokenizer.
* A vocabulary $\mathcal{V}$ is the finite set of possible tokens.
* Token IDs are arbitrary indices, not semantic numbers.
* Subword tokenization balances coverage, compactness, and sequence length.
* Tokenization makes text indexable, it does not yet make it a learned representation.


## Chapter II.2: Vectors, Geometry, and Representation

### 1. The Problem

Chapter II.1 produced token IDs $x=(i_1,\dots,i_T)$. This solved the indexing problem, not the representation or optimization problem. Part I.5 named linear algebra and geometry as mathematical substrates. This chapter is where those substrates become concrete for text representations.

A token ID $i$ is a label. Labels can be looked up, stored, and counted, but their numerical values do not carry useful structure. ID $18421$ is not naturally closer to ID $18422$ than to ID $900$. If a model used the integer itself as a magnitude, it would invent relationships that are artifacts of the numbering scheme.

Learning needs a different kind of object.

A model must be able to compare inputs, transform them, combine features, and gradually reshape internal states so that prediction becomes easier. For that, the model needs vectors.

The next chain is:

```text
token ID i
=> numerical vector v
=> transformable representation
=> learned representation r_theta(x)
```

### 2. Why Vectors Are Needed

A vector is an ordered list of numbers. A vector with $d$ coordinates is written $v\in\mathbb{R}^d$.

This notation says that $v$ lives in a $d$-dimensional continuous space. Unlike a raw ID, a vector has coordinates. Coordinates allow arithmetic. Arithmetic allows learned transformations.

Once an object is represented as a vector $v$, a model can ask computational questions:

```text
How similar is this vector to another vector?
Which direction should this vector move?
Which coordinates should be mixed?
Which transformation makes prediction easier?
```

This is the first move from symbolic language to deep learning. A token ID $i$ only selects an item. A vector $v\in\mathbb{R}^d$ can participate in geometry, transformation, and optimization.

The vector is not meaning by itself. It is the substrate in which learned meaning-like structure can be organized.

### 3. Representation as Reusable Compression

Part I introduced representation abstractly:

$$
z=r_\theta(x)
\tag{eq II.2.1}
$$

Here $r_\theta(x)$ is an internal state built from input $x$ using parameters $\theta$. The model then uses that representation to estimate $q_\theta(y\mid x)$.

A representation is not a copy of the input. It is a task-shaped internal state. It preserves information that helps prediction and suppresses information that does not help the objective.

So the representation idea is:

```text
input x contains many details
=> objective rewards parameter settings that preserve details useful for predicting y
=> optimization changes theta
=> parameters theta shape r_theta(x)
=> r_theta(x) supports q_theta(y|x)
```

This connects directly to Part I's “learning as reusable compression.” Useful learning does not merely store examples. It builds internal structure that keeps reusable regularities.

If a detail of $x$ helps predict $y$, a good representation should preserve it. If a detail of $x$ does not affect the target distribution $p(y\mid x)$, the representation can compress it away. If two inputs lead to similar target distributions, their representations may become similar. If they lead to different target distributions, their representations must preserve the difference.

In this sense, representation is functional compression:

```text
not: keep everything
not: keep human-interpretable meaning
but: keep what helps reduce future surprise
```

The first concrete representation type is a vector. Later, embeddings and hidden states will become specific vector representations.

### 4. Geometry: Measuring Relations Between Vectors

Vectors matter because relations between vectors can be measured.

Suppose two vectors $u,v\in\mathbb{R}^d$ represent two internal states. To compare their alignment, use the dot product $u^\top v$. In expanded form:

$$
u^\top v=\sum_{j=1}^d u_jv_j
\tag{eq II.2.2}
$$

This produces one scalar. It becomes large when the coordinates of $u$ and $v$ align in compatible directions.

But alignment alone mixes direction and length. A long vector can produce a large dot product partly because it has large magnitude. To measure length, use the $L_2$ norm $\|v\|_2$:

$$
\|v\|_2=\sqrt{v^\top v}
\tag{eq II.2.3}
$$

To compare direction while normalizing away length, use cosine similarity:

$$
\cos(u,v)=\frac{u^\top v}{\|u\|_2\|v\|_2}
\tag{eq II.2.4}
$$

The reasoning chain is:

```text
vector coordinates
=> alignment through dot product
=> length through norm
=> direction through cosine similarity
```

These formulas do not create meaning. They make learned geometry measurable.

### 5. Why Learned Geometry Can Work

Language has many overlapping regularities. A token can carry grammatical role, topic, register, morphology, sentiment, language, domain, code syntax, and contextual associations. A one-dimensional number cannot separate these factors. A vector space gives the model many directions in which different useful factors can be represented.

High-dimensional geometry matters because many partially independent features can coexist. One direction may help with syntax. Another may help with topic. Another may help with code structure. In practice, these directions are usually distributed and entangled, not cleanly human-labeled.

Training shapes this geometry through parameters $\theta$. If changing $\theta$ makes representations $r_\theta(x)$ more useful for estimating $q_\theta(y\mid x)$ under the objective, the objective can decrease. Over many examples, the model can organize vectors so that useful predictive relationships become easier to exploit.

The chain is:

```text
regularity in data
=> objective rewards lower target surprise
=> optimization updates theta
=> changed representation geometry r_theta(x)
=> better q_theta(y|x)
```

This is why vectors are not merely a data format. They are the space in which learning can reshape representation.

### 6. From Vector Representation to Later Mechanisms

Part II uses three levels of representation.

First, token IDs $i_t$ are symbolic representations: they identify vocabulary entries but have no useful geometry.

Second, embeddings $e_i\in\mathbb{R}^d$ are learned starting vector representations for tokens. Chapter II.3 explains how $i$ selects $e_i$ from an embedding matrix $E$.

Third, hidden representations $h_\ell$ are vectors produced after neural-network layers transform earlier vectors. Chapter II.4 explains how a layer maps $h_{\ell-1}$ to $h_\ell$.

The levels are:

| Level | Notation | Meaning |
|---|---|---|
| Symbolic input | $i_t$ | Token ID, an index into $\mathcal{V}$ |
| Starting vector | $e_i$ | Embedding vector for token ID $i$ |
| Internal state | $h_\ell$ | Hidden representation after layer $\ell$ |
| Abstract representation | $r_\theta(x)$ | Model-built internal state useful for prediction |

This table is the bridge from Part I to the rest of Part II. Representation is no longer a vague word. It is the internal numerical state shaped by parameters $\theta$ so that the model can estimate $q_\theta(y\mid x)$.

### 7. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Spurious similarity | Vectors become close because of artifacts in data or objective | Similarity fails outside the training distribution |
| Objective-specific geometry | Geometry reflects what reduced loss | Nearby vectors may not match human semantic categories |
| High-dimensional intuition failure | Human 2D/3D intuition is overused | Visual metaphors become misleading |
| Overinterpreted dimension | A coordinate is treated as a clean concept | Distributed representation is mistaken for explicit explanation |
| Compression mistake | Representation preserves accidental patterns | Lower loss does not become robust capability |

Vector geometry is learned structure under an objective. It is not truth, causality, grounding, or explanation by itself.

### 8. Key Takeaways

* Token IDs are labels, vectors are continuous computational objects.
* A vector $v\in\mathbb{R}^d$ gives the model coordinates it can compare, transform, and optimize.
* A representation $r_\theta(x)$ is an internal numerical state shaped by parameters $\theta$ to support prediction $q_\theta(y\mid x)$.
* Dot product, norm, and cosine similarity make learned geometry measurable.
* Learned geometry reflects data, objective, and training, it is not semantic truth by itself.


## Chapter II.3: Embeddings

### 1. The Problem

Chapter II.1 gave us token IDs:

$$
x=(i_1,\dots,i_T)
\tag{eq II.3.1}
$$

Chapter II.2 showed that learning needs vectors and representations.

The next problem is the bridge between them:

```text
token ID => learned vector representation
```

A token ID $i$ is an arbitrary index. Feeding the integer $i$ directly as a magnitude would create false numerical relationships. The model needs a learned mapping from each token ID to a vector.

That mapping is the embedding matrix.

### 2. Embedding Matrix

An **embedding** is a learned vector representation of a discrete item.

For text models, each token ID selects one row of an embedding matrix. Let $\mathcal{V}$ be the vocabulary and $d$ be the embedding dimension. The embedding matrix is:

$$
E\in\mathbb{R}^{|\mathcal{V}|\times d}
\tag{eq II.3.2}
$$

Each row of $E$ is a vector in $\mathbb{R}^d$. For token ID $i$, the embedding lookup is:

$$
e_i=E[i]
\tag{eq II.3.3}
$$

where:

$$
e_i\in\mathbb{R}^d
\tag{eq II.3.4}
$$

The ID $i$ selects a row. It is not used as a meaningful scalar. The learned vector $e_i$ is the first concrete representation of token $i$.

The mechanism is:

```text
token ID i
=> row lookup in E
=> embedding vector e_i
```

The embedding matrix $E$ is part of the learned parameters $\theta$:

$$
E\subset\theta
\tag{eq II.3.5}
$$

So training can change token representations by changing rows of $E$.

### 3. One-Hot View

The same lookup can be written with a one-hot selector.

Let $o_i\in\{0,1\}^{|\mathcal{V}|}$ be a column vector with value $1$ at position $i$ and $0$ elsewhere. Under the column-vector convention:

$$
e_i=E^\top o_i
\tag{eq II.3.6}
$$

This formula says the same thing as row lookup. The one-hot vector $o_i$ selects one row of $E$, and $E^\top o_i$ returns the embedding vector $e_i$.

The one-hot view is useful because it makes the learned mapping explicit:

```text
symbolic selector o_i
=> learned matrix E
=> vector e_i
```

But real systems usually implement this as an efficient lookup, not as a full matrix multiplication.

### 4. From Token Sequence to Embedding Tensor

For one token sequence:

$$
(i_1,\dots,i_T)
\tag{eq II.3.7}
$$

embedding lookup produces a sequence of vectors:

$$
(e_{i_1},\dots,e_{i_T})
\tag{eq II.3.8}
$$

Each $e_{i_t}\in\mathbb{R}^d$ is the embedding for the token at position $t$.

For a batch of $B$ sequences, token IDs have shape:

$$
I\in\{1,\dots,|\mathcal{V}|\}^{B\times T}
\tag{eq II.3.9}
$$

Embedding lookup produces:

$$
X_0=E[I]\in\mathbb{R}^{B\times T\times d}
\tag{eq II.3.10}
$$

Here $X_0$ is the initial representation tensor. The subscript $0$ means it is the representation before later layers transform it.

This shape statement is important but limited. It says that each token position now has a vector. It does not yet say that positions communicate. Part III and Part IV explain how models use order and context across positions.

### 5. Why Embeddings Work

Embeddings work because prediction rewards useful starting geometry.

At initialization, rows of $E$ are usually random or nearly random. The token `river`, the token `mountain`, and the token `function` do not begin with carefully written meanings. During training, each row is updated because some vector positions lead to lower objective value than others.

If two tokens often help make similar predictions, their embeddings may become useful in similar ways. If two tokens behave differently, training can separate their vectors along directions that matter for prediction.

The embedding row $e_i$ is therefore not a definition of token $i$. It is a learned starting representation:

$$
i \mapsto e_i
\tag{eq II.3.11}
$$

That starting representation is shaped by the objective:

$$
\text{lower objective} \quad\Rightarrow\quad \text{better embedding geometry for the task}
\tag{eq II.3.12}
$$

This is the first concrete instantiation of Part I's representation idea. Learning changes $\theta$, $E$ is part of $\theta$, therefore learning changes the representations retrieved for tokens.

### 6. Initial Embeddings vs Hidden Representations

An initial embedding is static with respect to the token ID. The same token ID $i$ retrieves the same row $e_i=E[i]$ before later layers transform it.

A hidden representation is different. It is a vector produced after computation inside the network.

The distinction is:

| Object | Notation | Meaning |
|---|---|---|
| Token ID | $i$ | Discrete index into vocabulary |
| Initial embedding | $e_i=E[i]$ | Learned starting vector for token $i$ |
| Hidden representation | $h_\ell$ | Internal vector after layer $\ell$ transforms previous representation |

Language is context-dependent. The token `old` in `old streets`, `old model`, and `old friend` starts from the same embedding row if the token ID is the same. Later layers must transform that starting vector into context-sensitive hidden representations.

Part II only establishes this distinction. Part III and Part IV explain the mechanisms that let surrounding tokens affect a token's representation.

### 7. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Static ambiguity | One initial vector must serve multiple senses | Polysemous tokens start from a compromise |
| Dataset artifact | Training data contains biased or accidental associations | Embedding neighborhoods encode unwanted structure |
| Lookup misconception | $E$ is treated as a semantic dictionary | Learned representation is mistaken for explicit knowledge |
| Overinterpreted direction | A vector direction is treated as human-readable meaning | Geometry becomes false explanation |
| Poor tokenization interaction | Token splits produce awkward fragments | Embeddings must learn from weaker symbolic units |

Embeddings are learned starting representations. Their geometry can be useful without being transparent, causal, complete, or reliable under distribution shift.

### 8. Key Takeaways

* An embedding is a learned vector representation of a discrete item.
* The embedding matrix is $E\in\mathbb{R}^{|\mathcal{V}|\times d}$.
* Token ID $i$ selects a row: $e_i=E[i]$.
* A batch of IDs $I\in\{1,\dots,|\mathcal{V}|\}^{B\times T}$ becomes $X_0=E[I]\in\mathbb{R}^{B\times T\times d}$.
* Initial embeddings are static by token ID, hidden representations are produced by later layers.


## Chapter II.4: Neural Networks as Representation Builders

### 1. The Problem

Embeddings give each token a learned starting vector $e_i$. But a starting vector is not enough.

A model must transform input representations into representations that make prediction easier. It must combine numerical features, create intermediate states, separate useful factors, suppress irrelevant variation, and finally produce scores for possible outputs.

Part I described this abstractly:

$$
z=r_\theta(x)
\tag{eq II.4.1}
$$

Part II now asks what kind of machine can compute such a representation.

The answer is a neural network.

### 2. What a Neural Network Is

A neural network is one parameterized function built by composing simpler parameterized functions called layers.

At the whole-model level, write:

$$
F_\theta(x)
\tag{eq II.4.2}
$$

Here $F_\theta$ is the full neural network, $x$ is the input evidence, and $\theta$ is the collection of learned parameters. The subscript $\theta$ means the function changes when training changes the parameters.

A neural network is therefore not a list of hand-written rules. It is a family of functions indexed by parameters:

```text
choose theta => choose one function F_theta
change theta => change the function
```

This is the concrete version of Part I's optimization frame. The architecture defines a function family. The parameter state $\theta$ selects one function inside that family. The objective later scores that selected function. Optimization changes $\theta$, and therefore changes the selected function.

The network becomes useful because training searches for parameter values $\theta$ that reduce the objective. For categorical prediction, that objective is built from pointwise target surprise.

A layered network decomposes $F_\theta$ into smaller transformations:

```text
input representation
=> layer 1
=> hidden representation
=> layer 2
=> hidden representation
=> ...
=> output scores
```

Each layer consumes a representation and produces a new representation. The full network is the composition of those transformations.

### 3. One Layer: From One Representation to the Next

Before writing the formula, first name the object being transformed.

Let $h_{\ell-1}$ be the representation entering layer $\ell$. The symbol $h$ means hidden representation. It is hidden because it is an internal state of the model, not the final output shown to the user. The subscript $\ell$ is the layer index. So $h_\ell$ means the hidden representation after layer $\ell$.

A layer must do two things:

1. mix the coordinates of the incoming representation,
2. create a new representation for the next computation step.

The simplest learned coordinate mixing is a linear transformation plus a bias:

$$
z_\ell=W_\ell h_{\ell-1}+b_\ell
\tag{eq II.4.3}
$$

where:

- $h_{\ell-1}\in\mathbb{R}^{d_{\ell-1}}$ is the input representation to layer $\ell$,
- $W_\ell\in\mathbb{R}^{d_\ell\times d_{\ell-1}}$ is the learned weight matrix,
- $b_\ell\in\mathbb{R}^{d_\ell}$ is the learned bias vector,
- $z_\ell\in\mathbb{R}^{d_\ell}$ is the pre-activation vector.

Then the layer applies a nonlinear activation function $\phi$:

$$
h_\ell=\phi(z_\ell)
\tag{eq II.4.4}
$$

Combining the two steps gives:

$$
h_\ell=\phi(W_\ell h_{\ell-1}+b_\ell)
\tag{eq II.4.5}
$$

This formula is not decorative. It defines the basic representation update:

```text
previous representation h_{l-1}
=> learned mixing W_l h_{l-1}+b_l
=> nonlinear activation phi
=> new representation h_l
```

The new vector $h_\ell$ is both an activation and a hidden representation: activation names how it was computed inside the forward pass, hidden representation names its role as internal state passed to later computation.

### 4. Stacked Layers: Composing Transformations

One layer gives one learned transformation. But many useful patterns require repeated transformation.

A raw embedding $e_i$ may encode a token's starting information. A later representation may need to encode more abstract features useful for prediction. To move from simple numerical input to useful output scores, the model composes layers.

Set the initial representation as:

$$
h_0=e_i
\tag{eq II.4.6}
$$

for a single token vector. In this local formula, $h_0$ is the vector entering the layer stack, and $h_L$ will be the vector after the final layer.

For a sequence of token embeddings, the object is not one vector but a tensor such as $X_0\in\mathbb{R}^{B\times T\times d}$. The layer equation below defines the representation transformation for one vector position. A full sequence model must also specify how positions interact, or how a sequence is aggregated into a fixed-size representation. That sequence problem is deliberately deferred. Part II only defines the vector transformation that later sequence architectures will reuse.

Then a stack of $L$ layers computes:

$$
h_1=\phi(W_1h_0+b_1)
\tag{eq II.4.7}
$$

$$
h_2=\phi(W_2h_1+b_2)
\tag{eq II.4.8}
$$

and so on until:

$$
h_L=\phi(W_Lh_{L-1}+b_L)
\tag{eq II.4.9}
$$

The compact form is:

$$
h_\ell=\phi(W_\ell h_{\ell-1}+b_\ell),\qquad \ell=1,\dots,L
\tag{eq II.4.10}
$$

Here $L$ is the number of layers. The final hidden representation $h_L$ is the representation after the full stack.

The chain is:

```text
h_0: input representation
=> h_1: representation after layer 1
=> h_2: representation after layer 2
=> ...
=> h_L: final hidden representation
```

So the network computes a concrete form of Part I's abstract representation function:

$$
r_\theta(x)=h_L
\tag{eq II.4.11}
$$

This equation says: after the network transforms the input through its learned layers, the final hidden state $h_L$ is the representation used for prediction.

### 5. Why Nonlinearity Is Necessary

The weight matrix $W_\ell$ can rotate, scale, mix, and project coordinates. But linear transformations alone are not enough for deep representation building.

If two layers are purely linear and have no nonlinear activation, then:

$$
W_2(W_1h_0)=(W_2W_1)h_0
\tag{eq II.4.12}
$$

The two-layer stack collapses into one linear transformation with matrix $W_2W_1$. Adding more purely linear layers does not create fundamentally richer functions. It only creates another linear map.

Nonlinearity prevents this collapse.

With nonlinear activations:

$$
h_\ell=\phi(W_\ell h_{\ell-1}+b_\ell)
\tag{eq II.4.13}
$$

Different input regions can follow different effective transformations. The model can build thresholds, interactions, and compositions. Earlier layers can create intermediate features, later layers can recombine them.

This is why neural networks can build representations instead of merely applying one global linear projection.

Depth also matters because each layer changes the representation before the next layer acts. A single wide layer can express many patterns in principle, but a deep composition lets the model build intermediate representations and reuse them. Depth is therefore not only more parameters. It is repeated representation transformation.

### 6. From Hidden Representation to Logits

A hidden representation $h_L$ is useful only if it can support prediction. For a language model, prediction often means assigning scores to candidate output tokens.

The model therefore applies an output projection:

$$
s=W_{\text{out}}h_L+b_{\text{out}}
\tag{eq II.4.14}
$$

where:

- $W_{\text{out}}\in\mathbb{R}^{|\mathcal{V}|\times d_L}$ is the output weight matrix,
- $b_{\text{out}}\in\mathbb{R}^{|\mathcal{V}|}$ is the output bias,
- $s\in\mathbb{R}^{|\mathcal{V}|}$ is the logit vector,
- $s_i$ is the logit for candidate token $i$.

A logit $s_i$ is a raw score. It is not a probability. It can be negative, positive, large, or small. The model estimates probabilities $q_\theta(\cdot\mid x)$ only after logits are normalized.

### 7. From Logits to Model Distribution

Part I's model distribution was:

$$
q_\theta(y\mid x)
\tag{eq II.4.15}
$$

In this chapter, logits make that distribution concrete.

Softmax converts logits into probabilities:

$$
q_\theta(y=i\mid x)=\frac{\exp(s_i)}{\sum_{j\in\mathcal{V}}\exp(s_j)}
\tag{eq II.4.16}
$$

This equation says that the probability assigned to candidate token $i$ is its exponentiated logit divided by the sum of exponentiated logits over all vocabulary items $j\in\mathcal{V}$.

The probabilities sum to one:

$$
\sum_{i\in\mathcal{V}}q_\theta(y=i\mid x)=1
\tag{eq II.4.17}
$$

Now the Part I chain has a concrete computational form:

```text
input x
=> hidden representation h_L = r_theta(x)
=> logits s
=> softmax
=> model distribution q_theta(.|x)
```

The model estimates $q_\theta(\cdot\mid x)$. It does not thereby know truth. Softmax probabilities are model probabilities under learned parameters, not guaranteed calibrated reality probabilities.

### 8. What the Parameters Contain

The symbol $\theta$ is a compact name for many learned numerical objects.

In this simplified dense-network abstraction, $\theta$ includes at least three parameter groups:

| Parameter group | Example notation | Role |
|---|---|---|
| Embedding parameters | $E$ | Map token IDs to starting vectors $e_i$ |
| Layer parameters | $W_1,b_1,\dots,W_L,b_L$ | Transform representations $h_{\ell-1}\mapsto h_\ell$ |
| Output parameters | $W_{\text{out}},b_{\text{out}}$ | Map final hidden representation $h_L$ to logits $s$ |

So:

$$
\theta=\{E,W_1,b_1,\dots,W_L,b_L,W_{\text{out}},b_{\text{out}}\}
\tag{eq II.4.18}
$$

This equation is a simplified parameter inventory. Later Transformer chapters will replace these generic layers with architecture-specific parameter groups. But the logic remains:

```text
parameters theta
=> representations r_theta(x)
=> logits
=> q_theta(.|x)
```

### 9. Why Neural Networks Work

Neural networks work when their parameterized transformations can represent structure that lowers the training objective.

The data contains regularities. Embeddings turn symbols into vectors. Layers transform those vectors into hidden representations. Output projections turn hidden representations into logits. Softmax turns logits into $q_\theta(\cdot\mid x)$. Pointwise loss later measures whether $q_\theta(y\mid x)$ assigned enough probability to the target $y$, and the objective aggregates that mismatch across examples.

Optimization can then change $\theta$ so that future hidden representations $r_\theta(x)$ make targets less surprising under the objective.

The mechanism is:

```text
learned parameters theta
=> representation function r_theta
=> hidden representation h_L
=> output distribution q_theta(.|x)
=> pointwise loss
=> objective
=> optimization update
=> improved theta
```

This is the concrete version of representation learning. The model is not given a dictionary of meanings. It learns transformations that preserve information useful for estimating $q_\theta(y\mid x)$.

### 10. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| No nonlinearity | Stacked layers collapse into one linear map | Depth adds little expressive power |
| Too little capacity | $F_\theta$ cannot represent needed structure | Underfitting |
| Too much uncontrolled capacity | Model captures artifacts or memorizes accidental detail | Poor generalization |
| Opaque hidden representation | Useful features are distributed across many dimensions | Internal reasoning is hard to inspect |
| Logit overinterpretation | Raw scores $s_i$ are treated as probabilities | Confidence is misunderstood |
| Softmax overinterpretation | $q_\theta(\cdot\mid x)$ is treated as truth | Model estimate is confused with reality |

A neural network is a powerful representation builder, but a hidden representation $h_\ell$ is not automatically a human-readable concept. It is a numerical state useful under a training objective.

### 11. Key Takeaways

* A neural network is one parameterized function $F_\theta$ built by composing layers.
* The basic layer form is $h_\ell=\phi(W_\ell h_{\ell-1}+b_\ell)$.
* The final hidden representation can be read as $r_\theta(x)=h_L$.
* Softmax turns logits into the model distribution $q_\theta(y=i\mid x)$.
* Neural networks build representations by learning transformations that reduce the objective built from prediction loss.


## Chapter II.5: Objective, Gradient Descent, and Backpropagation

### 1. The Problem

Chapter II.4 built a parameterized network that maps evidence to a model distribution:

$$
q_\theta(\cdot\mid x).
\tag{eq II.5.1}
$$

Learning requires more than a forward computation. The model must measure target mismatch, attribute that mismatch to its parameters, and update those parameters. Part I gave the optimization frame:

$$
\theta^*=\arg\min_{\theta\in\Theta}\mathcal L(\theta).
\tag{eq II.5.2}
$$

This chapter makes the search mechanism concrete:

```text
forward pass
=> pointwise loss
=> batch objective
=> gradient
=> backpropagation
=> optimizer update
=> changed future representations
```

### 2. Objective Function: What Training Optimizes

A pointwise loss scores one example:

$$
\ell_\theta(x,y).
\tag{eq II.5.3}
$$

An objective aggregates losses into a scalar function of the parameter state:

$$
\mathcal L(\theta).
\tag{eq II.5.4}
$$

For categorical prediction, the natural pointwise loss is target surprise:

$$
\ell_\theta(x,y)=-\ln q_\theta(y\mid x).
\tag{eq II.5.5}
$$

For a continuous target with meaningful geometry, a common alternative is squared error:

$$
\ell_\theta(x,y)=\frac12\|\hat y_\theta(x)-y\|_2^2.
\tag{eq II.5.6}
$$

The loss must match the predicted object. The objective then decides how losses are averaged, weighted, or combined.

### 3. Forward Pass: Compute the Current Estimate

At training step $k$, the current parameters $\theta_k$ determine every representation and score:

```text
input x
=> embeddings
=> hidden representations
=> logits
=> q_{theta_k}(.|x)
```

The forward pass computes $q_{\theta_k}(y\mid x)$ for the observed target. High target probability means low surprise; low probability means high surprise. Nothing is updated yet: the forward pass evaluates the current parameter state.

### 4. Pointwise Loss: Target Surprise

For categorical prediction:

$$
\ell_{\theta_k}(x,y)=-\ln q_{\theta_k}(y\mid x).
\tag{eq II.5.7}
$$

The negative logarithm strongly penalizes confident mistakes. For example,

$$
-\ln 0.9\approx0.105,
\qquad
-\ln 0.01\approx4.605.
\tag{eq II.5.8}
$$

The observed target selects one component of the full model distribution. The loss does not describe all mistakes the model could have made; it scores the target event under the current estimate.

### 5. Batch Objective: Computable Local Proxy

The ideal objective averages over the unknown data distribution $D$:

$$
\mathcal L_{\mathrm{exp}}(\theta)
=\mathbb E_{(x,y)\sim D}[\ell_\theta(x,y)].
\tag{eq II.5.9}
$$

A finite training set gives the empirical proxy:

$$
\mathcal L_{\mathrm{train}}(\theta)
=\frac1N\sum_{i=1}^{N}\ell_\theta(x_i,y_i).
\tag{eq II.5.10}
$$

Training normally uses a mini-batch $\{(x^{(b)},y^{(b)})\}_{b=1}^{B}$ and computes:

$$
\widehat{\mathcal L}_B(\theta_k)
=\frac1B\sum_{b=1}^{B}\ell_{\theta_k}(x^{(b)},y^{(b)}).
\tag{eq II.5.11}
$$

The mini-batch objective is a noisy but tractable estimate used for one update. Different batches expose different parts of the training distribution.

### 6. Gradient: Sensitivity of the Objective

The objective is one scalar, but $\theta$ may contain billions of parameters. The gradient collects the local sensitivity to each parameter:

$$
\nabla_\theta\widehat{\mathcal L}_B(\theta_k)
=
\left(
\frac{\partial\widehat{\mathcal L}_B}{\partial\theta_1},
\frac{\partial\widehat{\mathcal L}_B}{\partial\theta_2},
\ldots
\right).
\tag{eq II.5.12}
$$

For a small change $\Delta\theta$,

$$
\widehat{\mathcal L}_B(\theta_k+\Delta\theta)
\approx
\widehat{\mathcal L}_B(\theta_k)
+
\nabla_\theta\widehat{\mathcal L}_B(\theta_k)^\top\Delta\theta.
\tag{eq II.5.13}
$$

The gradient is therefore a local direction map, not another score.

### 7. Gradient Descent: Local Optimization Step

Gradient descent moves opposite the gradient:

$$
\theta_{k+1}
=
\theta_k-
\eta\nabla_\theta\widehat{\mathcal L}_B(\theta_k),
\tag{eq II.5.14}
$$

where $\eta>0$ is the learning rate. Under the local approximation,

$$
\nabla_\theta\widehat{\mathcal L}_B(\theta_k)^\top
\left(-\eta\nabla_\theta\widehat{\mathcal L}_B(\theta_k)\right)
=
-\eta\|\nabla_\theta\widehat{\mathcal L}_B(\theta_k)\|_2^2\le0.
\tag{eq II.5.15}
$$

This is a local statement. Large steps can overshoot; small steps can make progress too slow. Updating $\theta$ changes embeddings, hidden transformations, output scores, and future predictions together.

### 8. Backpropagation: Computing the Gradient Through Layers

An early parameter affects the objective through a chain of intermediate states:

```text
theta
=> early hidden state
=> later hidden states
=> logits
=> probabilities
=> losses
=> batch objective
```

Backpropagation applies the chain rule efficiently through this computation graph. For a simple composition $v=h(\theta)$, $u=g(v)$,

$$
\frac{\partial\ell}{\partial\theta}
=
\frac{\partial\ell}{\partial u}
\frac{\partial u}{\partial v}
\frac{\partial v}{\partial\theta}.
\tag{eq II.5.16}
$$

For a layer parameter $W_\ell$,

$$
\frac{\partial\widehat{\mathcal L}_B}{\partial W_\ell}
=
\frac{\partial\widehat{\mathcal L}_B}{\partial h_\ell}
\frac{\partial h_\ell}{\partial W_\ell}.
\tag{eq II.5.17}
$$

The backward pass reuses stored or recomputed activations from the forward pass. **Backpropagation computes gradients; the optimizer decides how to apply them.**

### 9. Optimizers and Mini-Batch Noise

Modern optimizers transform the raw mini-batch gradient using momentum, adaptive scales, weight decay, clipping, or other state. These mechanisms change update dynamics, not the objective’s ownership. Mini-batch noise can help exploration but also creates variance and instability; batch size, learning rate, and optimizer state must be treated together.

### 10. A Worked Chain

For tokenized evidence $x=(i_1,\dots,i_T)$:

$$
e_{i_t}=E[i_t],
\tag{eq II.5.18}
$$

$$
h_0=r_{\theta_k}^{(0)}(x),
\qquad
h_\ell=\phi(W_\ell h_{\ell-1}+b_\ell),
\qquad
h_L=r_{\theta_k}(x),
\tag{eq II.5.19}
$$

$$
s=W_{\mathrm{out}}h_L+b_{\mathrm{out}},
\tag{eq II.5.20}
$$

$$
q_{\theta_k}(y=i\mid x)
=
\frac{\exp(s_i)}{\sum_{j\in\mathcal V}\exp(s_j)},
\tag{eq II.5.21}
$$

$$
\ell_{\theta_k}(x,y)=-\ln q_{\theta_k}(y\mid x),
\tag{eq II.5.22}
$$

$$
\widehat{\mathcal L}_B(\theta_k)
=\frac1B\sum_{b=1}^{B}\ell_{\theta_k}(x^{(b)},y^{(b)}),
\tag{eq II.5.23}
$$

$$
\theta_{k+1}
=
\theta_k-
\eta\nabla_\theta\widehat{\mathcal L}_B(\theta_k).
\tag{eq II.5.24}
$$

The update changes the parameterized representation system that will process later examples.

### 11. Why Gradient-Based Optimization Can Learn

Gradient-based training works when the data contains reusable regularity, the architecture can represent it, the objective rewards it, and optimization finds parameter regions that preserve it. The mechanism does not assign meanings to hidden coordinates; it applies pressure to every parameter that contributes to predictive success.

### 12. Failure Modes and Limits

| Failure | Mechanism | Result |
|---|---|---|
| Learning rate too high | Updates overshoot useful regions | Instability or divergence |
| Learning rate too low | Updates are too small | Slow or stalled learning |
| Noisy gradient | Mini-batch direction poorly estimates the empirical objective | Inefficient or unstable training |
| Vanishing gradients | Repeated derivatives shrink sensitivity | Earlier layers learn slowly |
| Exploding gradients | Repeated derivatives amplify sensitivity | Training becomes unstable |
| Overfitting | Empirical loss falls through accidental training detail | Generalization remains weak |

Gradient descent supplies a local search mechanism. It does not guarantee a global optimum or that the chosen objective captures the real goal.

### 13. Key Takeaways

* The forward pass computes the current distribution; pointwise loss scores the observed target.
* A mini-batch objective is the computable local proxy used for one update.
* The gradient measures local objective sensitivity, and gradient descent moves parameters in a locally improving direction.
* Backpropagation computes gradients through composed layers; the optimizer applies the update rule.
* Updating parameters changes future representations and predictions, but objective improvement remains evidence about the chosen proxy.


## Synthesis

### 1. From Symbols to Trainable Representations

Part II made the abstract learning frame executable. Its central result is that deep learning turns symbolic input into a differentiable numerical system whose internal representations can be changed by objective-driven optimization.

```text
text
=> tokens
=> token IDs
=> embeddings
=> hidden representations
=> logits
=> model distribution
=> target surprise
=> batch objective
=> gradients
=> parameter update
```

Each transition changes the type of object. Tokenization makes text finite and indexable. Token IDs identify vocabulary entries but carry no useful geometry. Embedding lookup replaces those indices with learned vectors. Neural-network layers repeatedly transform one numerical representation into another. The output projection produces logits, and softmax turns those raw scores into the model distribution $q_\theta(\cdot\mid x)$.

The forward pass answers one question:

```text
Given the current parameters, what representation and prediction does this input produce?
```

Training adds the reverse question:

```text
How did each parameter contribute to the current objective value?
```

The observed target selects one probability from the model distribution. Its negative log becomes pointwise target surprise. A batch objective aggregates those losses into the scalar used for one optimization step. The gradient measures how that scalar changes with every parameter. Backpropagation computes those sensitivities through the composed layers, and the optimizer uses them to change the parameter state.

This separation is load-bearing:

```text
backpropagation computes gradients
optimizer applies parameter updates
```

One scalar objective can therefore reshape the entire representation system. Embedding rows, intermediate layer weights, biases, and the output projection all receive update pressure because they all contribute to the final prediction. Training does not assign explicit meanings to hidden coordinates. It rewards parameter configurations whose internal states make observed targets less surprising.

The core object is representation under optimization. Embeddings are learned starting representations, hidden states are representations produced by the current input and current parameters. Their geometry becomes useful when it supports lower loss across examples. The model can then reuse statistical structure rather than treating every symbol and context as an unrelated case.

Several distinctions prevent the mechanism from being overread:

```text
token ID != embedding vector
parameter != activation
hidden representation != transparent explanation
logit != probability
pointwise loss != batch objective
training != inference
```

Part I’s distributional boundary now has concrete forms: tokenization can create representation artifacts, embedding geometry reflects data and objective pressure, softmax produces model probabilities rather than guaranteed calibration, and a falling objective may reflect transfer or overfitting. Gradient-based optimization explains parameter change; each stronger claim requires its own evidence.

Part II therefore establishes the trainable numerical core:

```text
parameters build representations during the forward pass
objective error is attributed during the backward pass
optimizer changes parameters
changed parameters produce different future representations
```

What remains is information flow across token positions. Part III begins where isolated representation building ends: language is ordered, relevant evidence may be distant, and an architecture must determine where past information is stored, how it moves, and what the current prediction can access.

---

# Part III: Before Transformers

## Introduction

Part II made text computational and trainable.

Text became token IDs. Token IDs selected embeddings. Embeddings became hidden representations. Hidden representations produced logits. Softmax turned logits into the model distribution $q_\theta(\cdot\mid x)$. Pointwise loss measured target surprise. A batch objective aggregated examples into a computable proxy. Backpropagation computed gradients, and an optimizer updated $\theta$, changing future representations.

But Part II deliberately left one problem open.

A token sequence is not a set of isolated vectors. Language is ordered. Earlier positions can change the meaning and probability of later positions. A model must decide how information moves across positions before it can estimate the next token well.

Part III follows one question:

```text
How should earlier tokens influence later predictions?
```

This Part is not a historical list of architectures. It is a problem-solving chain. Each architecture appears because the previous information-flow strategy failed in a specific way.

| Level | Meaning |
|---|---|
| Problem | What must be solved |
| Architecture | The model shape used to solve it |
| Mechanism | How information flows inside that shape |
| Bottleneck | What still fails and forces the next step |

The sequence of Part III is:

```text
local counts
=> fixed-window neural prediction
=> sequence information flow
=> recurrent memory
=> gated memory
=> encoder-decoder compression
=> attention as dynamic access
```

The central object is still the model distribution. For language modeling, the model estimates:

$$
q_\theta(i_t\mid i_{<t})
\tag{eq III.0.1}
$$

where $i_t$ is the target token at position $t$ and $i_{<t}$ is the prefix before it. Part III asks how the prefix becomes useful evidence.

A useful way to read the Part is:

```text
where is past information stored?
how does it move?
what can the current prediction access?
what bottleneck remains?
```

This Part stops before the Transformer. It does explain encoder-decoder attention as dynamic access to source states. It does not explain self-attention, query-key-value notation, scaled dot-product attention, multi-head attention, positional encoding, causal masking, context-window mechanics, KV cache, or decoder-only Transformer training. It explains why those later mechanisms became necessary.

## Notation

Part III adds time-indexed notation to the objects established in Parts I and II.

| Object | Meaning |
|---|---|
| $i_t$ | token ID at position $t$ |
| $i_{<t}$ | prefix before position $t$ |
| $i_{1:T}$ | token sequence of length $T$ |
| $q_\theta(i_t\mid i_{<t})$ | probability assigned to target token $i_t$ given the prefix |
| $q_\theta(\cdot\mid i_{<t})$ | full next-token distribution over the vocabulary |
| $e_t=E[i_t]$ | embedding vector for token $i_t$ |
| $h_t$ | hidden state or representation at position/time $t$ |
| $m_t$ | LSTM memory state |
| $x_{1:M}$ | source sequence in encoder-decoder models |
| $y_{1:N}$ | target sequence in encoder-decoder models |
| $u$ | fixed encoder summary vector in early encoder-decoder models |
| $d_t$ | decoder state at target step $t$ |
| $H=(h_1^{\mathrm{enc}},\dots,h_M^{\mathrm{enc}})$ | sequence of encoder states |
| $c_t$ | dynamic attention context vector at target step $t$ |
| $\alpha_{t,j}$ | attention weight from target step $t$ to source position $j$ |

The notation $s$ remains reserved for logits, as in Part II. Decoder state is written $d_t$ to avoid collision.


## Chapter III.1: N-grams and Statistical Language Models

### 1. The Problem

Part II converted text into a token sequence:

$$
i_{1:T}=(i_1,i_2,\dots,i_T)
\tag{eq III.1.1}
$$

where each $i_t$ is a token ID from vocabulary $\mathcal{V}$.

The next problem is prediction inside that ordered sequence. Given previous tokens $i_{<t}$, a language model should estimate which token comes next:

$$
q(i_t\mid i_{<t})
\tag{eq III.1.2}
$$

This is the primitive form of language modeling. The model receives a prefix and estimates a distribution over the next token.

The true data distribution has its own conditional probabilities:

$$
p(i_t\mid i_{<t})
\tag{eq III.1.3}
$$

A model tries to approximate these conditionals with its own estimate $q$. In a neural model this will become $q_\theta$. In early statistical language models, the estimate came from counts.

The first question was therefore simple:

```text
Can next-token probability be estimated from observed token frequencies?
```

N-gram language models answered yes, but only locally.

### 2. Sequence Probability

A full token sequence has probability under the data distribution:

$$
p(i_{1:T})
\tag{eq III.1.4}
$$

Using the chain rule of probability, this can be written as a product of conditional probabilities:

$$
p(i_{1:T})=\prod_{t=1}^{T}p(i_t\mid i_{<t})
\tag{eq III.1.5}
$$

This equation says that the probability of a whole sequence can be decomposed into the probability of each token given its previous context.

For language modeling, this is the central object. If a model can estimate each next-token conditional well, then it can assign probabilities to full sequences.

But the exact conditional $p(i_t\mid i_{<t})$ may depend on the entire prefix. For long text, $i_{<t}$ can contain many tokens. Counting every possible prefix is impossible.

N-grams introduce an approximation.

### 3. The N-gram Approximation

An n-gram model assumes that the next token depends only on the previous $n-1$ tokens.

Instead of estimating:

$$
p(i_t\mid i_1,\dots,i_{t-1})
\tag{eq III.1.6}
$$

it estimates:

$$
q_{\mathrm{ngram}}(i_t\mid i_{t-n+1:t-1})
\tag{eq III.1.7}
$$

Here $i_{t-n+1:t-1}$ means the fixed window of the previous $n-1$ tokens.

For a bigram model, $n=2$, so the model uses only one previous token:

$$
q_{\mathrm{bigram}}(i_t\mid i_{t-1})
\tag{eq III.1.8}
$$

For a trigram model, $n=3$, so it uses two previous tokens:

$$
q_{\mathrm{trigram}}(i_t\mid i_{t-2},i_{t-1})
\tag{eq III.1.9}
$$

The model turns the full-prefix problem into a fixed-window problem:

```text
full prefix i_<t
=> keep only last n-1 tokens
=> estimate next-token probability by counts
```

```text
[Conceptual Diagram III.1 - Fixed window vs full prefix]

fixed window:
... i_{t-4}  i_{t-3}  i_{t-2}  i_{t-1}  =>  i_t
              keep only last n-1 tokens

full prefix:
i_1  i_2  ...  i_{t-4}  i_{t-3}  i_{t-2}  i_{t-1}  =>  i_t
all previous tokens may matter
```

This is the first important compromise in language modeling. The model becomes computable because it forgets most of the past.

### 4. Learning by Counting

Let $c$ be a context of length $n-1$, and let $i_t$ be a possible next token. The raw n-gram estimate is:

$$
q_{\mathrm{ngram}}(i_t\mid c)=\frac{C(c,i_t)}{C(c)}
\tag{eq III.1.10}
$$

Here $C(c,i_t)$ is the number of times context $c$ was followed by token $i_t$ in the corpus, and $C(c)$ is the number of times context $c$ appeared.

The formula says:

```text
count how often i_t follows context c
=> divide by how often context c appears
=> estimate probability of i_t after c
```

For example, if the context is:

```text
because of its
```

and the corpus often contains:

```text
because of its mountains
because of its history
because of its people
```

then those next tokens receive higher estimated probability than tokens rarely observed after that context.

In Part II, $q_\theta(\cdot\mid x)$ came from learned parameters and neural computation. In an n-gram model, $q_{\mathrm{ngram}}(\cdot\mid c)$ comes from empirical counts. Both are model estimates of next-token probabilities, but the mechanism is different:

```text
neural LM: parameters + forward pass
n-gram LM: context counts + normalization
```

No embedding is learned. No hidden representation $h_t$ is built. No gradient updates a parameter vector $\theta$. The model estimates probability from frequency.

This simplicity is also its strength. The mechanism is transparent: observed frequency becomes probability.

### 5. Smoothing and Backoff

The raw count estimate has a serious problem. If a context-token pair never appears in the corpus, then $C(c,i_t)=0$, and the model assigns zero probability to $i_t$ after $c$.

That is dangerous. A valid phrase may be absent from a finite corpus. A zero probability also creates infinite surprise if the event later occurs.

A simple smoothed estimate is add-$\alpha$ smoothing:

$$
q_\alpha(i_t\mid c)=\frac{C(c,i_t)+\alpha}{C(c)+\alpha|\mathcal{V}|}
\tag{eq III.1.11}
$$

where $\alpha>0$ adds small probability mass to unseen continuations.

Real n-gram systems use smoothing, backoff, or interpolation. Backoff means that if a long context is rare or unseen, the model falls back to a shorter context. Interpolation mixes estimates from several context lengths.

The idea is:

```text
long context is informative when observed
short context is safer when long context is sparse
```

These methods reduce zero-probability failure. But they still do not learn distributed representations. They redistribute probability among symbolic patterns, they do not learn that related contexts should share geometry.

### 6. Why N-grams Work Locally

N-grams work because language has strong local regularity.

Some words frequently appear together. Grammar creates repeated local structures. Phrases and idioms create predictable short contexts. If the recent context is enough, counts can estimate useful next-token probabilities.

The statistical intuition is the same as Part I: evidence reduces uncertainty when it changes the distribution.

The previous tokens $c$ are evidence. If observing $c$ changes the distribution of the next token $i_t$, then $c$ contains information about $i_t$. In the language of Chapter I.2, local context helps exactly when it reduces uncertainty about the next token, equivalently, when the context and next token have mutual information.

N-grams exploit exactly this:

$$
q_{\mathrm{ngram}}(i_t\mid c)
\tag{eq III.1.12}
$$

is useful when local context $c$ strongly reduces uncertainty about $i_t$.

The problem is that language is not only local.

### 7. The Sparsity Problem

Increasing $n$ gives the model more context. But it also creates a combinatorial explosion.

If the vocabulary has size $|\mathcal{V}|$, then the number of possible contexts of length $n-1$ is:

$$
|\mathcal{V}|^{n-1}
\tag{eq III.1.13}
$$

This counts every possible ordered sequence of $n-1$ tokens. The first context slot can contain any of $|\mathcal{V}|$ tokens, the second slot can also contain any of $|\mathcal{V}|$ tokens, and so on. Multiplying across $n-1$ ordered slots gives $|\mathcal{V}|^{n-1}$ possible contexts.

A vocabulary of $50{,}000$ tokens gives $50{,}000^2=2.5$ billion possible two-token contexts for a trigram model. Most possible contexts will never appear in any finite corpus.

So the model faces a trade-off:

```text
small n => enough counts, but weak context
large n => richer context, but sparse counts
```

This is the sparsity problem. The model cannot generalize well to contexts it has never seen, because it treats each exact context as a separate symbol sequence.

If it has seen:

```text
Vietnam is beautiful because of its mountains
```

but not:

```text
Vietnam is beautiful because of its coastline
```

it has no learned representation telling it that `mountains` and `coastline` may play similar roles. The model counts exact patterns. It does not learn shared geometry.

### 8. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Fixed context | Only the previous $n-1$ tokens condition prediction | Distant dependencies are invisible |
| Sparsity | Possible contexts grow as $|\mathcal{V}|^{n-1}$ | Many valid contexts have zero or unreliable counts |
| Smoothing limitation | Probability mass is redistributed by rule | Related contexts still do not share learned geometry |
| No representation sharing | Exact token sequences are counted separately | Similar contexts do not share statistical strength |
| Surface memorization | Frequent local phrases dominate estimates | Fluency can remain shallow and brittle |
| Distribution mismatch | Counts reflect the corpus, not deployment language | Probability estimates fail under shift |

N-grams established that language prediction can be statistical. They did not solve representation, long-range dependency, or compositional generalization.

### 9. Key Takeaways

* A language model estimates next-token conditionals such as $q(i_t\mid i_{<t})$.
* The chain rule writes sequence probability as $p(i_{1:T})=\prod_t p(i_t\mid i_{<t})$.
* N-grams approximate the full prefix by the last $n-1$ tokens.
* Smoothing and backoff reduce zero-probability failure but do not create learned representations.
* Their core failure is the trade-off between fixed context and sparsity.


## Chapter III.2: Feedforward Language Models

### 1. The Problem

N-grams made language prediction statistical, but they did not make it representational.

A count-based model treats each context $c$ as a separate observed pattern. If two contexts are similar but not identical, the model has no natural way to share evidence between them.

Part II gave the missing substrate. Token IDs can become embeddings $e_i=E[i]$. Embeddings can enter a neural network $F_\theta$. A hidden representation can support a model distribution $q_\theta(\cdot\mid x)$.

The next step before recurrence was therefore:

```text
fixed-window counts
=> fixed-window neural prediction
```

The context is still fixed. But the model no longer counts exact symbol sequences. It learns a function over vector representations.

### 2. From Counted Context to Embedded Context

Let the model use a fixed window of $k$ previous tokens to predict token $i_t$.

The context tokens are:

$$
i_{t-k:t-1}=(i_{t-k},\dots,i_{t-1})
\tag{eq III.2.1}
$$

Each token becomes an embedding:

$$
e_{t-r}=E[i_{t-r}]
\tag{eq III.2.2}
$$

for positions in the window.

If each embedding has dimension $d$, then each $e_{t-r}\in\mathbb{R}^d$. The feedforward language model combines the $k$ embeddings into one context vector. A simple form is concatenation:

$$
c_t^{\mathrm{ff}}=[e_{t-k};\dots;e_{t-1}]\in\mathbb{R}^{kd}
\tag{eq III.2.3}
$$

Here $c_t^{\mathrm{ff}}$ is the fixed-window neural context for predicting $i_t$. The superscript $\mathrm{ff}$ marks it as a feedforward context, not an attention context.

The chain is:

```text
previous token IDs
=> embedding lookup
=> concatenated context vector
=> feedforward network
=> next-token distribution
```

This is still local prediction. But the input is now geometric.

### 3. Neural Prediction

The feedforward network transforms the context vector into a hidden representation.

For example, the first hidden layer may compute:

$$
z_t^{(1)}=W^{(1)}c_t^{\mathrm{ff}}+b^{(1)}
\tag{eq III.2.4}
$$

where:

$$
W^{(1)}\in\mathbb{R}^{h\times kd},\qquad b^{(1)}\in\mathbb{R}^h
\tag{eq III.2.5}
$$

and then:

$$
h_t=\phi(z_t^{(1)})
\tag{eq III.2.6}
$$

The shape matters. The context vector has dimension $kd$ because it concatenates $k$ embeddings of dimension $d$. The matrix $W^{(1)}$ must therefore accept $kd$ input coordinates and produce $h$ hidden coordinates.

More generally, write:

$$
h_t=F_\theta(c_t^{\mathrm{ff}})
\tag{eq III.2.7}
$$

This $h_t$ is the concrete representation of the fixed-window context:

$$
h_t=r_\theta(i_{t-k:t-1})
\tag{eq III.2.8}
$$

The output projection and softmax then produce the full next-token distribution:

$$
q_\theta(\cdot\mid i_{t-k:t-1})=\mathrm{softmax}(W_{\mathrm{out}}h_t+b_{\mathrm{out}})
\tag{eq III.2.9}
$$

The probability assigned to the observed target token $i_t$ is one component of that distribution:

$$
q_\theta(i_t\mid i_{t-k:t-1})=\left[\mathrm{softmax}(W_{\mathrm{out}}h_t+b_{\mathrm{out}})\right]_{i_t}
\tag{eq III.2.10}
$$

This is the neural version of the n-gram conditional.

The n-gram model estimated:

$$
q_{\mathrm{ngram}}(i_t\mid i_{t-n+1:t-1})
\tag{eq III.2.11}
$$

from counts.

The feedforward neural language model estimates:

$$
q_\theta(i_t\mid i_{t-k:t-1})
\tag{eq III.2.12}
$$

from learned embeddings and learned transformations.

The prediction target is still the next token. The pointwise loss is still target surprise:

$$
\ell_{\theta,t}=-\ln q_\theta(i_t\mid i_{t-k:t-1})
\tag{eq III.2.13}
$$

The difference is where the probability estimate comes from.

```text
n-gram: probability from count table
feedforward LM: probability from learned representation h_t
```

### 4. Training Uses the Same Optimization Mechanism

The feedforward language model does not require a new theory of training.

Training uses the Part II mechanism. For each target position, the model assigns probability to the observed token, computes pointwise target surprise, aggregates losses into a batch objective, computes gradients by backpropagation, and updates $\theta$.

What changes from Chapter II.5 is not the optimization mechanism. What changes is the input context:

```text
Part II generic network:
x => r_theta(x) => q_theta(.|x)

Feedforward LM:
i_{t-k:t-1} => r_theta(i_{t-k:t-1}) => q_theta(.|i_{t-k:t-1})
```

So the model is trained by objective-driven optimization, but its context is still a fixed local window.

### 5. Why Feedforward Language Models Generalize Better

The gain is representation sharing.

In an n-gram model, two contexts are either the same counted sequence or they are not. In a feedforward model, contexts become vectors. If related words have embeddings that support similar predictions, the model can partially transfer learning across contexts.

For example, suppose the model sees many phrases where tokens related to places, landscapes, or cultural objects appear in similar grammatical positions. Training can shape embeddings and hidden layers so that related contexts produce nearby or functionally similar hidden representations $h_t$.

The model no longer needs to see every exact phrase. It can learn a mapping:

$$
c_t^{\mathrm{ff}}\mapsto h_t\mapsto q_\theta(\cdot\mid i_{t-k:t-1})
\tag{eq III.2.14}
$$

This mapping can generalize when different contexts contain shared structure.

The first-principles chain is:

```text
regularity across contexts
=> embeddings share statistical strength
=> hidden representation h_t captures useful pattern
=> q_theta assigns better probability to the target token
=> pointwise loss falls
=> batch objective gives optimization pressure
=> theta changes
```

This is a concrete case of Part I’s reusable compression. The model compresses context into a hidden representation that preserves what helps next-token prediction.

### 6. What Fixed-Window Neural Models Still Miss

The feedforward model improves the representation of local context, but it does not remove the fixed-window constraint.

The model estimates:

$$
q_\theta(i_t\mid i_{t-k:t-1})
\tag{eq III.2.15}
$$

not:

$$
q_\theta(i_t\mid i_{<t})
\tag{eq III.2.16}
$$

Anything outside the window of $k$ previous tokens is invisible to the model.

Increasing $k$ helps only mechanically. It makes the input vector larger, increases parameters and computation, and still gives the architecture no natural memory of earlier tokens beyond the window.

This matters because language often requires distant context. A pronoun may refer to a noun many tokens earlier. A later sentence may depend on an earlier instruction. A verb may need agreement with a subject that appeared before a long phrase.

So the model solved one problem and exposed another:

```text
n-gram sparsity
=> partly solved by embeddings and neural representation
fixed context
=> still unsolved
```

### 7. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Fixed window | The model conditions only on $i_{t-k:t-1}$ | Distant information is unavailable |
| Positional rigidity | Each slot in the window has a fixed role | Generalizing across positions is limited |
| Large input growth | Concatenating more tokens increases input dimension $kd$ | Larger windows become expensive |
| Weak sequence memory | No state carries information across time | Context disappears outside the input window |
| Objective-shaped geometry | Embeddings reflect training objective and corpus | Similarity may not match human meaning |
| Local pattern overuse | Model learns strong local cues | Long-range coherence remains weak |

Feedforward language models are neural, but not truly sequential in the strong sense. They learn local-context representations. They do not maintain a memory that evolves through the sequence.

### 8. Key Takeaways

* Feedforward language models predict the next token from a fixed window of previous tokens.
* A window of $k$ embeddings of dimension $d$ can be concatenated into $c_t^{\mathrm{ff}}\in\mathbb{R}^{kd}$.
* The hidden representation $h_t=F_\theta(c_t^{\mathrm{ff}})$ is a concrete $r_\theta$ for a fixed-window context.
* Embeddings and hidden layers let related contexts share statistical strength.
* The model still cannot use information outside its fixed window.


## Chapter III.3: The Sequence Problem

### 1. The Problem

N-grams and feedforward language models both use local context.

N-grams estimate probabilities from counted windows. Feedforward language models estimate probabilities from embedded windows. Both can work when the useful evidence is nearby.

But language is not only local. Order changes meaning, and relevant information may appear far away.

The sequence problem is therefore:

```text
How can a model preserve and use ordered information across many positions?
```

The desired conditional is:

$$
q_\theta(i_t\mid i_{<t})
\tag{eq III.3.1}
$$

not merely:

$$
q_\theta(i_t\mid i_{t-k:t-1})
\tag{eq III.3.2}
$$

The difference is the full prefix. A sequence model should allow earlier tokens to influence later predictions when they remain relevant.

### 2. Representation Problem vs Information-Flow Problem

Part II solved a representation problem:

```text
How can text become trainable numerical states?
```

Part III solves an information-flow problem:

```text
How should numerical states at different positions influence one another?
```

A layer equation such as:

$$
h_\ell=\phi(W_\ell h_{\ell-1}+b_\ell)
\tag{eq III.3.3}
$$

explains how one representation is transformed into another. But sequence modeling asks an additional question:

```text
which earlier positions can affect the representation used at this position?
```

This is why Part III is more practical than Parts I and II. The core issue is not only what an objective means or what a vector is. The core issue is where information is stored and how it moves through time.

### 3. Why Order Matters

Sequences are not bags of tokens.

```text
Dog bites man
```

and:

```text
Man bites dog
```

contain the same words. The meaning changes because the order changes.

A longer example makes the dependency clearer:

```text
The book that my daughter bought yesterday was expensive.
```

The word `was` agrees with `book`, not with `daughter`. The relevant subject appeared earlier, and several words intervened.

```text
The book that my daughter bought yesterday was expensive
    ↑                                      ↑
 subject needed later              prediction depends on earlier token
```

A local window may see only:

```text
my daughter bought yesterday => was
```

That local context contains a misleading nearby noun. A useful sequence model must preserve the earlier subject `book` or access it later.

This is the long-range dependency problem in concrete form:

```text
useful information appears early
many tokens intervene
later prediction still needs it
```

### 4. Sequence Modeling

The first sequence problem is modeling one sequence.

The input and output belong to the same stream. In next-token prediction, the model reads a prefix and predicts the next token:

$$
i_{<t}\mapsto q_\theta(i_t\mid i_{<t})
\tag{eq III.3.4}
$$

Example:

```text
Vietnam is beautiful because of its => mountains
```

This is sequence modeling. The model is not transforming one complete input sequence into another complete output sequence. It is predicting within the same stream.

For language models, this is fundamental. The model learns the conditional structure of token sequences by repeatedly predicting the next token and reducing target surprise under the objective.

### 5. Sequence-to-Sequence

The second sequence problem is transformation from one sequence to another.

Here the model receives a source sequence:

$$
x_{1:M}=(x_1,\dots,x_M)
\tag{eq III.3.5}
$$

and produces a target sequence:

$$
y_{1:N}=(y_1,\dots,y_N)
\tag{eq III.3.6}
$$

Here $x$ denotes source tokens specifically, distinct from Part I's abstract input evidence. The indexed notation $x_{1:M}$ keeps the source-sequence role explicit.

The lengths $M$ and $N$ may differ. The languages, modalities, or structures may differ.

Examples include:

```text
French sentence => English sentence
document => summary
audio frames => transcript
question => answer
```

The model estimates:

$$
q_\theta(y_{1:N}\mid x_{1:M})
\tag{eq III.3.7}
$$

or step by step:

$$
q_\theta(y_t\mid y_{<t},x_{1:M})
\tag{eq III.3.8}
$$

This requires two kinds of information flow:

```text
read the source sequence
then generate the target sequence
```

This problem will lead to encoder-decoder models.

### 6. Memory and Access

Sequence modeling creates two related but different needs.

The first need is memory. Past information must influence future computation. If a model reads tokens one by one, it needs some state that carries information forward:

$$
h_t=r_\theta(i_{\le t})
\tag{eq III.3.9}
$$

The second need is access. A later computation may need a specific earlier detail. Compressing everything into one state may not be enough. The model may need to inspect or select relevant earlier representations.

The distinction is:

| Need | Question | Example mechanism |
|---|---|---|
| Memory | How does the past survive into the future? | RNN hidden state |
| Controlled memory | What should be kept, forgotten, or exposed? | LSTM / GRU gates |
| Sequence transformation | How do we read one sequence and produce another? | Encoder-decoder |
| Access | How does the decoder look at relevant input positions? | Attention |

This distinction is the conceptual center of Part III.

Memory asks:

```text
Can the model carry useful past information forward?
```

Access asks:

```text
Can the model retrieve a specific earlier representation when needed?
```

A memory-only system may forget or compress away details. An access mechanism can keep many states available and select among them later.

### 7. The Driving Tension

Every architecture in this Part makes a different information-flow trade-off.

N-grams use a short symbolic window. Feedforward language models use a short neural window. RNNs carry a compressed hidden state forward. LSTM and GRU control what survives in that state. Encoder-decoder models compress one sequence to generate another. Attention keeps source states available and builds a dynamic context.

The recurring bottleneck is always some version of:

```text
not enough usable context at the moment of prediction
```

The rest of Part III explains how each mechanism tries to give the model better usable context.

### 8. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Bag-of-tokens thinking | Order is ignored | Same words with different order become confused |
| Local-window thinking | Only nearby evidence is used | Long-range dependencies fail |
| Memory-only thinking | Past is compressed into one state | Specific details can disappear |
| Access-only thinking | Retrieval is treated as understanding | Selecting a state does not guarantee correct interpretation |
| Problem/architecture confusion | Sequence modeling, RNNs, attention, and Transformers are conflated | Mechanisms become hard to compare |

The sequence problem names what must be solved. It does not specify the architecture. Different architectures solve different parts of the information-flow problem.

### 9. Key Takeaways

* Part II solved trainable representation, Part III solves sequence information flow.
* Order matters, sequences are not bags of symbols.
* Long-range dependency requires useful information to survive distance or be accessed later.
* Memory and access are different needs.
* The next architectures can be understood as different information-flow strategies.


## Chapter III.4: Recurrent Neural Networks

### 1. The Problem

The sequence problem requires earlier tokens to influence later predictions.

A feedforward language model receives a fixed window, computes once, and stops. It has no natural state that persists beyond the window.

A recurrent neural network introduces such a state.

The goal is to compute a representation of the prefix:

$$
h_t=r_\theta(i_{\le t})
\tag{eq III.4.1}
$$

by updating a hidden state step by step as the sequence is read.

### 2. The Core Mechanism

An RNN processes a sequence one token at a time.

At position $t$, it receives:

* the current token embedding $e_t=E[i_t]$,
* the previous hidden state $h_{t-1}$.

It produces a new hidden state $h_t$.

The mechanism is:

```text
current token representation e_t
+ previous memory h_{t-1}
=> new memory h_t
```

A simple RNN recurrence is:

$$
h_t=\phi(W_e e_t+W_h h_{t-1}+b)
\tag{eq III.4.2}
$$

where:

* $e_t\in\mathbb{R}^{d_e}$ is the embedding of token $i_t$,
* $h_{t-1}\in\mathbb{R}^{d_h}$ is the previous hidden state,
* $W_e\in\mathbb{R}^{d_h\times d_e}$ maps the current embedding into hidden-state space,
* $W_h\in\mathbb{R}^{d_h\times d_h}$ maps the previous hidden state into the new state,
* $b\in\mathbb{R}^{d_h}$ is a bias,
* $\phi$ is a nonlinear activation,
* $h_t\in\mathbb{R}^{d_h}$ is the updated hidden state.

The same parameters $W_e$, $W_h$, and $b$ are reused at every time step. This is recurrence.

```text
[Conceptual Diagram III.2 - RNN recurrence]

e_1  =>  h_1  =>  h_2  =>  h_3  =>  ...  =>  h_t
          ↑       ↑       ↑                 ↑
         e_1     e_2     e_3               e_t

Each new h_t is built from the current embedding and the previous hidden state.
```

Each $h_t$ is a compressed representation of the prefix $i_{\le t}$.

### 3. The State-Sufficiency Assumption

The RNN makes a strong modeling assumption.

Once $h_t$ is known, the model no longer directly uses the earlier tokens $i_{\le t}$ for future prediction. Whatever matters from the prefix must have survived inside $h_t$.

In this sense, the hidden state is treated as a sufficient compressed state for the past:

```text
past tokens i_{<=t}
=> compressed hidden state h_t
=> future predictions use h_t, not the full past directly
```

This is what makes recurrence tractable. The model does not need to store every past token. It only carries one vector forward.

But it is also the source of the bottleneck. The model succeeds only if $h_t$ preserves the information needed for future prediction. If the important detail is overwritten or compressed away, later predictions cannot use it.

### 4. Prediction from Hidden State

For language modeling, the hidden state after reading tokens up to position $t$ can predict the next token $i_{t+1}$.

The model projects $h_t$ to logits and applies softmax to produce a full distribution:

$$
q_\theta(\cdot\mid i_{\le t})=\mathrm{softmax}(W_{\mathrm{out}}h_t+b_{\mathrm{out}})
\tag{eq III.4.3}
$$

The probability assigned to the observed next token is:

$$
q_\theta(i_{t+1}\mid i_{\le t})=\left[\mathrm{softmax}(W_{\mathrm{out}}h_t+b_{\mathrm{out}})\right]_{i_{t+1}}
\tag{eq III.4.4}
$$

This is the recurrent answer to the fixed-window problem.

Instead of conditioning only on $i_{t-k:t}$, the model conditions on $h_t$, which has been updated from the full prefix:

$$
h_t=r_\theta(i_{\le t})
\tag{eq III.4.5}
$$

So the chain becomes:

```text
prefix tokens i_{<=t}
=> recurrent hidden state h_t
=> next-token distribution q_theta(.|i_{<=t})
=> target probability q_theta(i_{t+1}|i_{<=t})
```

The hidden state is memory. It is not an external database. It is an internal vector that carries information forward through time.

### 5. Sequence-Level Loss

Across a sequence, training can compute target surprise at many positions.

For one next-token target:

$$
\ell_{\theta,t}=-\ln q_\theta(i_{t+1}\mid i_{\le t})
\tag{eq III.4.6}
$$

A sequence-level training objective can aggregate these losses across positions:

$$
\mathcal{L}_{\mathrm{seq}}(\theta)=\sum_{t=1}^{T-1}\ell_{\theta,t}
\tag{eq III.4.7}
$$

A batch objective then aggregates across examples as in Part II.

The important point is that recurrent parameters are shared across time. The same $W_e$, $W_h$, and $b$ influence many hidden states and many losses. Training must therefore compute how one parameter affects later losses through repeated recurrence.

### 6. Why RNNs Work

RNNs work because they reuse the same learned transition across positions.

A sentence can have variable length. A feedforward model with a fixed input size does not naturally handle arbitrary-length sequences. An RNN can process sequences of different lengths because the same recurrence is applied repeatedly:

$$
h_t=\phi(W_e e_t+W_h h_{t-1}+b)
\tag{eq III.4.8}
$$

The model learns a state update rule rather than a separate function for each position.

This gives two benefits.

First, the model has memory. The hidden state $h_t$ can carry information from earlier tokens.

Second, the model shares parameters through time. A pattern learned at one position can apply at another position, because the same weights process each step.

The model is therefore no longer limited to a fixed visible window. In principle, the prefix representation $h_t$ can depend on all previous tokens.

### 7. The Compression Bottleneck

The hidden state solves fixed context by creating memory, but it creates a bottleneck.

At each time step, all useful past information must fit into one vector $h_t$. When a new token arrives, the state is updated again. Old information can be preserved, transformed, weakened, or overwritten.

The RNN does not store the whole past explicitly. It compresses the past into a single state:

$$
i_{\le t}\mapsto h_t
\tag{eq III.4.9}
$$

This is useful when the relevant past can be summarized compactly. It fails when many details must remain available over long distances.

The bottleneck is:

```text
long prefix
=> one hidden vector
=> possible loss of detail
```

### 8. Backpropagation Through Time

Backpropagation through time, or BPTT, is Part II's backpropagation applied to a computation graph unrolled across positions.

The forward computation repeats the same recurrence:

```text
h_1 => h_2 => h_3 => ... => h_T => sequence losses
```

A later loss may depend on an early hidden state through many intermediate states. During training, the gradient must move backward through that chain.

Visually:

```text
later loss
=> gradient through h_T
=> gradient through h_{T-1}
=> gradient through h_{T-2}
=> ...
=> early recurrent parameters
```

A simplified gradient chain has the form:

$$
\frac{\partial \ell}{\partial h_t}=\frac{\partial \ell}{\partial h_T}\prod_{r=t+1}^{T}\frac{\partial h_r}{\partial h_{r-1}}
\tag{eq III.4.10}
$$

This equation is a sketch, not a full tensor derivation. In practice these are vector-Jacobian products, not scalar derivatives. In a real sequence objective, losses are usually summed across many positions, so an earlier hidden state can receive gradient contributions from many later losses, not only from one final position. The product above illustrates one path through time, the full derivative sums many such paths. But the important structure is the same: gradients to early states must pass through repeated transformations across time.

Repeated products can shrink or grow.

If the local sensitivities tend to have magnitude below $1$, the product shrinks. The gradient vanishes, and early tokens receive little learning signal.

If the local sensitivities tend to have magnitude above $1$, the product grows. The gradient explodes, and training becomes unstable.

So the recurrence creates both memory and a training problem:

```text
many time steps
=> many derivative multiplications
=> vanishing or exploding gradients
```

### 9. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| State-sufficiency failure | $h_t$ does not preserve a necessary past detail | Later prediction cannot use that detail |
| Compression bottleneck | All past information must fit into $h_t$ | Long sequences lose detail |
| Overwriting | Each new token updates the same state | Older information can disappear |
| Vanishing gradients | Repeated derivative products shrink | Early dependencies learn poorly |
| Exploding gradients | Repeated derivative products grow | Training becomes unstable |
| Sequential computation | $h_t$ depends on $h_{t-1}$ | Processing cannot be fully parallelized over time |

RNNs solve the fixed-window problem in principle, but not robustly. They provide memory, but the memory is compressed and hard to train over long distances.

### 10. Key Takeaways

* An RNN processes tokens step by step.
* The hidden state $h_t$ is a learned compressed state of the prefix $i_{\le t}$.
* A simple recurrence is $h_t=\phi(W_e e_t+W_h h_{t-1}+b)$.
* Their core bottleneck is compressing all past information into one vector.
* Their core training failure is vanishing or exploding gradients through time.


## Chapter III.5: LSTM and GRU

### 1. The Problem

Basic RNNs introduced memory, but the memory update was too blunt.

At every time step, the model computes a new hidden state from the current input and previous hidden state:

$$
h_t=\phi(W_e e_t+W_h h_{t-1}+b)
\tag{eq III.5.1}
$$

This gives no explicit control over what should be preserved, what should be overwritten, and what should be exposed for prediction.

Language often requires selective memory. Some details should be kept for many tokens. Others should be forgotten quickly. A subject may need to survive until a later verb. An instruction may need to survive through a long phrase.

The problem is therefore:

```text
How can recurrent memory be updated selectively rather than overwritten mechanically?
```

LSTM and GRU answer with gates.

### 2. Gates as Learned Control

A gate is a learned vector with values between $0$ and $1$.

A value near $0$ blocks information. A value near $1$ lets information pass. Intermediate values allow partial flow.

If $g_t\in[0,1]^d$ is a gate and $v_t\in\mathbb{R}^d$ is an information vector, then:

$$
g_t\odot v_t
\tag{eq III.5.2}
$$

keeps or suppresses each coordinate of $v_t$. The symbol $\odot$ means elementwise multiplication.

A coordinate-level example makes the mechanism concrete:

| Memory value | Gate value | Kept value |
|---:|---:|---:|
| $0.80$ | $0.95$ | $0.76$ |
| $0.80$ | $0.05$ | $0.04$ |

The gate does not decide with one global on/off switch. It controls each coordinate.

A gate is usually computed from the current input and the previous hidden state through a learned projection followed by a sigmoid:

$$
g_t=\sigma(W_g[e_t;h_{t-1}]+b_g)
\tag{eq III.5.3}
$$

The sigmoid maps values into $[0,1]$. The parameters $W_g$ and $b_g$ are learned because gate settings that preserve useful information reduce the sequence objective.

The mechanism is:

```text
current input + previous state
=> learned gate values
=> controlled information flow
```

### 3. LSTM: Memory with Controlled Write and Exposure

LSTM means Long Short-Term Memory.

The key idea is to separate longer-term memory from the exposed hidden state. To avoid notation conflict with attention context later, write the LSTM memory state as $m_t$ rather than $c_t$.

The LSTM keeps:

* a memory state $m_t$ that carries longer-term information,
* a hidden state $h_t$ that exposes information for the current output.

A simplified memory update is:

$$
m_t=g_t^{\mathrm{forget}}\odot m_{t-1}+g_t^{\mathrm{write}}\odot \tilde m_t
\tag{eq III.5.4}
$$

where:

* $m_{t-1}$ is the previous memory,
* $\tilde m_t$ is candidate new memory,
* $g_t^{\mathrm{forget}}\in[0,1]^d$ controls how much old memory remains,
* $g_t^{\mathrm{write}}\in[0,1]^d$ controls how much new memory is written.

The candidate memory $\tilde m_t$ is itself computed from the current input and the previous hidden state by a learned transformation. In this simplified view, it is the new information the model proposes to write before the gates decide how much of it enters memory.

Read the equation as:

```text
new memory = kept old memory + written new memory
```

The exposed hidden state can be sketched as:

$$
h_t=g_t^{\mathrm{out}}\odot \phi(m_t)
\tag{eq III.5.5}
$$

where $g_t^{\mathrm{out}}$ controls how much of the memory is exposed to the rest of the network.

The chain is:

```text
previous memory m_{t-1}
+ candidate memory \tilde m_t
+ gates
=> updated memory m_t
=> exposed hidden state h_t
```

The important point is not the exact implementation variant. The important mechanism is controlled memory flow.

### 4. Why LSTM Helps

A basic RNN rewrites hidden state at every step. An LSTM can learn to preserve part of $m_{t-1}$ by setting $g_t^{\mathrm{forget}}$ near $1$, or erase it by setting the gate near $0$.

It can learn to write new information through $g_t^{\mathrm{write}}$, or ignore irrelevant input by closing that gate.

This creates a more stable path for information across time:

```text
important old information
=> forget gate keeps it
=> memory state carries it forward
=> output gate exposes it when useful
```

The additive memory path is important. In a basic RNN, information is repeatedly transformed through nonlinear state updates. In an LSTM, part of the old memory can pass forward more directly when the forget gate stays open. If $g_t^{\mathrm{forget}}$ is near $1$, the memory coordinate can survive with less destructive rewriting.

This helps long-range dependencies because information does not need to be fully recomputed at every token.

It also helps gradients. A memory path that preserves information more directly can reduce the repeated multiplicative degradation that made basic RNNs hard to train.

LSTM does not remove recurrence. It makes recurrence more controllable.

### 5. GRU: Simpler Gated Recurrence

GRU means Gated Recurrent Unit.

A GRU keeps the same basic idea of gates but uses a simpler structure. It typically merges memory and hidden state rather than maintaining a separate LSTM-style memory state $m_t$.

Conceptually, it asks two questions:

```text
How much past state should be kept?
How much should the current input reset or rewrite?
```

A simplified GRU-style update can be read as interpolation between old state and candidate state:

$$
h_t=(1-g_t^{\mathrm{update}})\odot h_{t-1}+g_t^{\mathrm{update}}\odot \tilde h_t
\tag{eq III.5.6}
$$

Here $g_t^{\mathrm{update}}$ controls how much of the candidate state $\tilde h_t$ replaces the previous state $h_{t-1}$.

The exact GRU equations are less important here than the mechanism:

```text
basic RNN: update state directly
GRU: learn how much to keep and how much to update
```

GRUs are often cheaper than LSTMs while preserving much of the benefit of gated memory.

### 6. What Gated Recurrence Solves

LSTM and GRU improve the recurrent memory problem.

They make memory updates selective. The model can keep useful information, write new information, suppress irrelevant information, and expose only part of its state.

This addresses two basic RNN weaknesses:

```text
fragile memory
=> gates stabilize information flow

blind overwrite
=> gates control update strength
```

For language, this means the model has a better chance of preserving information across longer spans.

The deeper lesson is general: memory should not be updated uniformly. Information flow should be controlled.

### 7. What Gated Recurrence Does Not Solve

Gates improve memory, but they do not remove the recurrent bottleneck.

Tokens are still processed one after another. The state at time $t$ depends on the state at time $t-1$:

$$
h_t=f_\theta(e_t,h_{t-1})
\tag{eq III.5.7}
$$

This prevents full parallel processing across positions.

The model still relies on compressed state. Even if memory is better controlled, relevant information must still survive inside $m_t$ or $h_t$. The model cannot directly inspect all previous token representations at each step.

So gated recurrence solves part of the memory problem, but not the access problem.

### 8. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Gate saturation | Gates become near $0$ or $1$ too strongly | Information flow becomes blocked or rigid |
| Still compressed memory | Past must survive inside $m_t$ or $h_t$ | Many details can still be lost |
| Sequential bottleneck | Each state depends on previous state | Training and inference over positions are hard to parallelize |
| Gate complexity | More parameters and control paths | Harder interpretation and tuning |
| Access limitation | Model cannot directly inspect all earlier states | Specific distant details remain difficult |

LSTM and GRU make recurrence more stable. They do not turn memory into direct access.

### 9. Key Takeaways

* Basic RNNs update memory too bluntly.
* Gates are learned control vectors in $[0,1]^d$.
* LSTM separates memory state $m_t$ from hidden state $h_t$.
* Gated recurrence improves long-range memory and gradient flow, but remains sequential.
* The next unsolved problem is access to specific information, not only memory preservation.


## Chapter III.6: Encoder-Decoder Architecture

### 1. The Problem

RNNs, LSTMs, and GRUs can model a single sequence. But many tasks require transforming one sequence into another.

Translation is the clearest example:

```text
Je suis fatigué => I am tired
```

The input sequence and output sequence are different. They may have different lengths, different word order, and different vocabulary.

A single-stream recurrent language model predicts the next token in the same stream. That is not enough for translation. The model must first read a complete source sequence, then generate a separate target sequence conditioned on what it read.

The model must solve two subproblems:

```text
read the source sequence
produce the target sequence
```

This led to the encoder-decoder architecture.

### 2. Sequence-to-Sequence Notation

Let the source sequence be:

$$
x_{1:M}=(x_1,\dots,x_M)
\tag{eq III.6.1}
$$

Let the target sequence be:

$$
y_{1:N}=(y_1,\dots,y_N)
\tag{eq III.6.2}
$$

The model estimates the conditional distribution:

$$
q_\theta(y_{1:N}\mid x_{1:M})
\tag{eq III.6.3}
$$

Because the target sequence is generated step by step, this can be decomposed as:

$$
q_\theta(y_{1:N}\mid x_{1:M})=\prod_{t=1}^{N}q_\theta(y_t\mid y_{<t},x_{1:M})
\tag{eq III.6.4}
$$

This equation says: each target token $y_t$ is predicted from the previous target tokens $y_{<t}$ and the full source sequence $x_{1:M}$.

The architecture must therefore provide the decoder with information about the source.

### 3. Encoder: Reading the Source

The encoder processes the input sequence and builds internal representations.

In early neural sequence-to-sequence models, the encoder was often recurrent. It read the source tokens one at a time and produced hidden states:

$$
h_1^{\mathrm{enc}},h_2^{\mathrm{enc}},\dots,h_M^{\mathrm{enc}}
\tag{eq III.6.5}
$$

A simple early encoder-decoder model used the final encoder state as a fixed source summary vector:

$$
u=h_M^{\mathrm{enc}}
\tag{eq III.6.6}
$$

Here $u$ is a fixed source representation. It is meant to compress the source sequence $x_{1:M}$ into one vector.

The encoder chain is:

```text
source sequence x_{1:M}
=> recurrent encoder states h_1^{enc},...,h_M^{enc}
=> fixed summary u
```

This is representation as compression again. The source sequence is compressed into a state used for generation.

```text
[Conceptual Diagram III.3 - Encoder-decoder bottleneck]

x_1  x_2  ...  x_M
 |    |         |
 v    v         v
      encoder
        |
        v
 fixed summary u
        |
        v
      decoder  =>  y_1  y_2  ...  y_N
```

No matter whether the source has $5$ tokens or $200$ tokens, this early architecture asks one vector $u$ to carry what the decoder needs.

### 4. Decoder: Generating the Target

The decoder generates the output sequence one token at a time.

Let $d_t$ be the decoder state at target step $t$. A simplified decoder update is:

$$
d_t=f_\theta(d_{t-1},y_{t-1},u)
\tag{eq III.6.7}
$$

Here:

* $d_{t-1}$ is the previous decoder state,
* $y_{t-1}$ is the previous target token,
* $u$ is the fixed source summary from the encoder.

The decoder then produces logits and a full distribution over the next target token:

$$
q_\theta(\cdot\mid y_{<t},x_{1:M})=\mathrm{softmax}(W_{\mathrm{out}}d_t+b_{\mathrm{out}})
\tag{eq III.6.8}
$$

The probability of the observed target token is one component:

$$
q_\theta(y_t\mid y_{<t},x_{1:M})=\left[\mathrm{softmax}(W_{\mathrm{out}}d_t+b_{\mathrm{out}})\right]_{y_t}
\tag{eq III.6.9}
$$

The decoder chain is:

```text
fixed source summary u
+ previous target tokens y_<t
=> decoder state d_t
=> distribution q_theta(. | y_<t, x_{1:M})
```

This architecture separates roles:

```text
encoder = read and compress

decoder = condition on compressed source and generate
```

### 5. Training and Inference

For a paired training example, the target-side objective is built from token-level surprise:

$$
\mathcal{L}_{\mathrm{target}}(\theta)=\sum_{t=1}^{N}-\ln q_\theta(y_t\mid y_{<t},x_{1:M})
\tag{eq III.6.10}
$$

During training, the previous target token $y_{t-1}$ is usually the observed token from the dataset. This is teacher forcing.

During inference, $y_{t-1}$ is the token generated by the model at the previous step. This difference matters because early generation errors can affect later predictions.

The training/inference distinction is:

| Mode | Previous target token comes from | Consequence |
|---|---|---|
| Training | observed dataset target | stable supervision at each step |
| Inference | model's previous generation | errors can propagate |

Gradients from target-token losses flow backward through the decoder and into the encoder parameters. This is how the encoder learns source representations that help target generation.

### 6. Why Encoder-Decoder Works

Encoder-decoder works because it matches the structure of sequence transformation.

For translation, the model must first process the source sentence. Then it must generate a target sentence. A single next-token model over one stream does not naturally express this two-sequence mapping.

The encoder-decoder pattern gives a general template:

$$
x_{1:M}\mapsto u\mapsto y_{1:N}
\tag{eq III.6.11}
$$

The model can learn this mapping from paired examples. For translation, each training example gives a source sentence and a target sentence. Loss is computed on target tokens. Gradients update both encoder and decoder parameters.

No hand-written translation rules are required. The model learns representations that make target tokens less surprising under the paired-data objective.

This was a major step. Neural networks could now transform sequences, not only predict within one sequence.

### 7. The Fixed-Vector Bottleneck

The early encoder-decoder architecture has a severe bottleneck.

The entire source sequence is compressed into one fixed vector $u$:

$$
x_{1:M}\mapsto u
\tag{eq III.6.12}
$$

The decoder must generate every target token using that same compressed summary.

For short inputs, this can work. For long inputs, details can vanish. The decoder may need a specific source word or phrase, but that detail may not survive in $u$.

The bottleneck is:

```text
many source states
=> one fixed vector u
=> many target predictions
```

This is not only a memory problem. It is an access problem. The decoder needs access to relevant source positions at each output step.

### 8. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Fixed-vector bottleneck | Whole source compressed into one $u$ | Long inputs lose details |
| Decoder dependency on summary | Every target step uses the same compressed source | Different output tokens cannot easily access different input parts |
| Source length sensitivity | Longer $x_{1:M}$ is harder to compress | Translation/summarization quality degrades |
| Autoregressive error propagation | Generated tokens condition later generation | Early output mistakes affect later outputs |
| Representation opacity | Summary vector $u$ is not interpretable | Hard to know what source information was preserved |

Encoder-decoder models solve sequence-to-sequence structure, but early versions force too much information through one vector.

### 9. Key Takeaways

* Encoder-decoder models transform a source sequence $x_{1:M}$ into a target sequence $y_{1:N}$.
* The model estimates $q_\theta(y_t\mid y_{<t},x_{1:M})$ step by step.
* The decoder generates the target autoregressively.
* Early encoder-decoder models compressed the whole source into one fixed vector $u$.
* This fixed-vector bottleneck motivates attention.


## Chapter III.7: Attention

### 1. The Problem

Encoder-decoder models separate reading from generation, but early versions compress the whole source into one vector $u$.

This creates the bottleneck:

```text
source sequence x_{1:M}
=> one fixed summary u
=> all target tokens
```

The decoder should not have to rely on one fixed summary for every output step. When generating a target token, it should be able to access the relevant parts of the source sequence.

The problem is access:

```text
At decoder step t, which source positions matter?
```

Attention answers by letting the decoder compute a different source context vector at each output step.

### 2. From One Fixed Summary to Many Accessible States

The fixed summary vector $u$ forces one representation to serve every target prediction.

Attention changes the strategy. Instead of keeping only the final encoder summary, keep all encoder states:

$$
H=(h_1^{\mathrm{enc}}, h_2^{\mathrm{enc}}, \dots, h_M^{\mathrm{enc}})
\tag{eq III.7.1}
$$

Each $h_j^{\mathrm{enc}}$ represents the source around position $j$.

The decoder does not ask the encoder for one global summary. At every target step, it builds a new source summary specialized for the token it is about to generate.

The new chain is:

```text
all encoder states remain available
=> decoder state asks which ones matter now
=> weighted context is built for this target step
```

```text
[Conceptual Diagram III.4 - Attention as dynamic access]

encoder states:   h_1^enc  h_2^enc  h_3^enc  ...      h_M^enc
                  |        |        |                 |
                  v        v        v                 v
                 score   score    score     ...     score
                    \       |       |              /
                     \      |       |             /
                      attention weights alpha_{t,j}
                                |
                                v
                       dynamic context c_t
                                |
                                v
                        decoder state d_t
                                |
                                v
                         predict y_t
```

This is encoder-decoder attention: a decoder state accesses encoder states. Part IV will later introduce self-attention, where positions inside the same sequence access one another.

### 3. A Concrete Translation Trace

Consider:

```text
Je suis fatigué => I am tired
```

The source positions roughly correspond to:

```text
Je       suis       fatigué
h_1^enc  h_2^enc    h_3^enc
```

At each target step, the decoder needs different source information.

| Target step | Generating | Useful source region |
|---:|---|---|
| 1 | `I` | `Je` |
| 2 | `am` | `suis` |
| 3 | `tired` | `fatigué` |

A fixed vector $u$ must compress all of this at once. Attention instead lets the decoder build a different context at each step:

```text
c_1: source context useful for generating I
c_2: source context useful for generating am
c_3: source context useful for generating tired
```

The context changes because the decoder state changes.

### 4. Scores: Measuring Relevance

At target step $t$, the decoder has a state $d_{t-1}$ summarizing what it has generated so far. The encoder has source states $h_1^{\mathrm{enc}},\dots,h_M^{\mathrm{enc}}$.

For each source position $j$, the model computes a relevance score:

$$
\mathrm{score}_{t,j}=a_\theta(d_{t-1},h_j^{\mathrm{enc}})
\tag{eq III.7.2}
$$

Here $a_\theta$ is a learned scoring function. It measures how relevant encoder state $h_j^{\mathrm{enc}}$ is to decoder state $d_{t-1}$ when predicting the next target token.

The score is not yet a probability. It is a raw relevance value.

The set of scores for decoder step $t$ is:

$$
(\mathrm{score}_{t,1},\dots,\mathrm{score}_{t,M})
\tag{eq III.7.3}
$$

The model must convert these scores into weights that can be used to combine encoder states.

### 5. Attention Weights

Softmax turns scores into attention weights:

$$
\alpha_{t,j}=\frac{\exp(\mathrm{score}_{t,j})}{\sum_{r=1}^{M}\exp(\mathrm{score}_{t,r})}
\tag{eq III.7.4}
$$

For a fixed decoder step $t$, the weights sum to one:

$$
\sum_{j=1}^{M}\alpha_{t,j}=1
\tag{eq III.7.5}
$$

Each $\alpha_{t,j}$ controls how much source position $j$ contributes to the context used at decoder step $t$.

The chain is:

```text
raw relevance scores
=> softmax over source positions
=> attention weights alpha_{t,j}
```

The weights are differentiable. Training can adjust the scoring function $a_\theta$ because better attention patterns can reduce target-token objective.

### 6. Context Vector: Weighted Access

The attention context vector is a weighted sum of encoder states:

$$
c_t=\sum_{j=1}^{M}\alpha_{t,j}h_j^{\mathrm{enc}}
\tag{eq III.7.6}
$$

Here $c_t$ is the source context available to the decoder at target step $t$.

This is the key difference from the fixed encoder summary. The context vector can change at each decoder step:

$$
c_1,c_2,\dots,c_N
\tag{eq III.7.7}
$$

Different output tokens can access different parts of the source.

The full attention mechanism is:

```text
encoder states h_1^{\mathrm{enc}},...,h_M^{\mathrm{enc}}
+ decoder state d_{t-1}
=> scores score_{t,j}
=> weights alpha_{t,j}
=> context c_t
=> updated decoder computation
=> target distribution
```

The context $c_t$ does not replace the decoder state. It gives the decoder source information for this step. Since $d_t$ already summarizes the previous target context $y_{<t}$, a simplified way to write the output distribution is:

$$
q_\theta(\cdot\mid d_t,c_t)
\tag{eq III.7.8}
$$

or, for the observed target token:

$$
q_\theta(y_t\mid d_t,c_t)
\tag{eq III.7.9}
$$

In concrete implementations, the decoder combines $d_t$ and $c_t$, then projects the result to logits. The important point for this Part is that the decoder now receives dynamic access to source information through $c_t$.

### 7. Attention as Soft Alignment

In translation, attention can behave like soft alignment.

For:

```text
Je suis fatigué => I am tired
```

when generating `I`, the decoder may place high weight on the source representation around `Je`. When generating `tired`, it may place high weight around `fatigué`.

This alignment is not manually labeled. It is learned because the attention mechanism helps reduce target-token loss.

The model can learn:

```text
which source positions help predict this target token
```

This is more flexible than one fixed summary vector. Different decoder steps can retrieve different source information.

But attention weights are not guaranteed human explanations. They are learned access weights inside the model. They may correlate with interpretable alignment, but interpretation is not guaranteed.

### 8. What Attention Solved

Attention reduced the encoder bottleneck.

Early encoder-decoder:

```text
all source information => one fixed vector u
```

Attention-based encoder-decoder:

```text
all encoder states H
=> dynamic context c_t for each decoder step
```

The decoder no longer depends only on what survived in one vector. It can compute a weighted access path to all encoder states.

This changed the core information-flow strategy:

```text
carry everything forward in compressed memory
=> keep representations available and select what is relevant
```

That idea is the bridge to Transformers. If direct access over token representations is powerful, the next question is whether attention can become the main representation-building mechanism rather than an add-on to recurrent encoder-decoder models.

### 9. The Remaining Bottleneck

Early attention was usually attached to recurrent encoder-decoder systems.

The encoder still often processed source tokens sequentially. The decoder still generated target tokens sequentially. Attention improved access, but it did not remove the recurrent processing bottleneck.

So Part III ends with a new question:

```text
Can attention become the main mechanism for building representations?
```

This chapter described encoder-decoder attention: decoder positions access encoder positions.

The natural next question is whether positions inside the same sequence can access each other directly. That is the conceptual move toward self-attention.

Part III stops here. Part IV explains the concrete Transformer mechanism.

### 10. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Diffuse attention | Weights spread across many positions | Context vector may become unfocused |
| Wrong access | High weight on irrelevant source states | Decoder uses misleading information |
| Attention as explanation | Weights are treated as human-interpretable proof | Internal access is overclaimed |
| Recurrent bottleneck remains | Attention sits on recurrent encoder-decoder | Processing is still partly sequential |
| Source-state dependence | Attention can only access representations the encoder built | Bad encoder states limit access quality |

Attention solves access better than fixed-vector compression. It does not yet explain Transformer self-attention, parallel token interaction, positional information, or multi-head representation building.

### 11. Key Takeaways

* Attention solves the access bottleneck in encoder-decoder models.
* The encoder keeps all source states $H=(h_1^{\mathrm{enc}},\dots,h_M^{\mathrm{enc}})$.
* The context vector $c_t=\sum_j\alpha_{t,j}h_j^{\mathrm{enc}}$ gives dynamic source access.
* Attention can behave like soft alignment, but attention weights are not guaranteed explanations.
* The next conceptual move is to make attention central to representation building.


## Synthesis

### 1. From Memory to Access

Part III established that sequence architectures are information-flow designs. They differ in where past information is stored, how it moves across positions, and what evidence remains usable when the next prediction is made.

```text
local symbolic context
=> learned local representation
=> compressed recurrent memory
=> controlled recurrent memory
=> fixed source summary
=> dynamic access to source states
```

The progression is driven by one recurring failure: the information needed for prediction is unavailable at the moment it is needed.

| Model family | Usable past information | Main bottleneck |
|---|---|---|
| N-gram | Exact local symbolic window | Sparsity and fixed context |
| Feedforward LM | Learned representation of a fixed window | Context remains fixed |
| RNN | Compressed hidden state carried through time | Information loss, difficult long-range gradients, sequential computation |
| LSTM / GRU | Gated recurrent state | Better retention, but still compressed and sequential |
| Encoder-decoder | Fixed source summary used during target generation | Entire source must survive in one vector |
| Attention | Dynamic weighted access to encoder states | Recurrent encoder-decoder structure remains |

N-grams showed that nearby tokens can reduce uncertainty about the next token, but exact windows fragment evidence across many sparse contexts. Feedforward language models replaced count tables with learned vector representations, allowing related local contexts to share statistical strength, while preserving the same fixed-window boundary.

Recurrence removed that fixed input size by carrying a hidden state through time. The gain was variable-length memory, the cost was compression. Every relevant detail from the prefix had to survive repeated updates inside one state. LSTM and GRU improved this path by learning what to preserve, write, reset, and expose. Gates made memory more controllable, but the architecture still processed positions sequentially and still required useful information to remain inside compressed state.

Encoder-decoder models separated source reading from target generation, making sequence transformation explicit. Their early form moved the bottleneck rather than removing it: the entire source sequence was compressed into one fixed summary used by every decoder step.

Attention made the decisive conceptual change. It kept encoder states available and let each decoder step construct a different context from them. The information-flow problem shifted from:

```text
What must survive inside one compressed state?
```

into:

```text
Which available source states matter for this prediction?
```

This is the distinction between memory and access. Memory carries information forward. Access selects among representations that remain available. Attention improved the second operation without requiring every source detail to survive in one fixed summary vector.

Across all these architectures, better next-token or target-token prediction still follows the same learning pressure:

```text
sequence regularity
=> usable information reaches the prediction point
=> context-sensitive representation
=> higher probability on the observed target
=> lower target surprise
=> parameter updates that preserve the useful pattern
```

The remaining boundary is architectural. Early attention usually operated inside recurrent encoder-decoder systems. Source processing and target generation remained sequential, and attention served as an auxiliary access mechanism rather than the main representation-building mechanism.

Part IV begins with that unresolved step: keep token representations available inside a context window and make attention itself the central mechanism through which positions exchange information.

---

# Part IV: The Transformer Revolution

## Introduction

Part III ended at attention as dynamic access. Earlier sequence models solved parts of the information-flow problem, but each kept a bottleneck. N-grams saw only local symbolic windows. Feedforward language models learned fixed-window representations. RNNs carried compressed state through time. LSTM and GRU controlled memory more carefully, but remained sequential. Encoder-decoder models separated reading from generation, but early versions compressed the source too aggressively. Encoder-decoder attention kept source states available and let the decoder build a dynamic context.

Part IV makes the decisive move:

```text
attention as auxiliary access
=> attention as the central representation-building mechanism
```

The Transformer represents the current context window as a tensor of token vectors. Inside each block, token positions exchange information through self-attention, transform their enriched representations through a token-wise transformation layer, preserve information through residual paths, and stabilize computation through normalization. The token-wise transformation may be a dense FFN or, in a sparse MoE architecture, a learned router plus selected expert FFNs. Stacking many such blocks produces progressively richer token representations. A final projection turns those representations into vocabulary logits, and softmax gives the model distribution over next tokens.



This Part is the mechanical core of the guide. It is more tensor-mechanical than Parts I-III, but it is still not a code tutorial. The goal is to understand the computation deeply enough that the decoder-only Transformer can be reconstructed from primitives.

The governing chain is:

```text
token IDs
=> embeddings + positional information
=> X: [B,T,d_model]
=> Q, K, V
=> attention scores
=> causal mask
=> attention weights
=> value mixing
=> multi-head recombination
=> dense FFN or routed MoE feature transformation
=> residual / normalization stabilization
=> stacked blocks in depth
=> logits
=> q_theta(.|context)
=> next-token loss
=> training or generation
```

A central distinction will matter throughout the Part:

```text
RNN:
sequential across token positions in time

Transformer:
parallel across token positions inside a block,
sequential across blocks in depth
```

Transformer blocks are not independent modules running side by side. Block 2 consumes the output of Block 1. Block 3 consumes the output of Block 2. What the Transformer removes is the RNN-style need to compute token position `t+1` only after token position `t`. It does not remove depth-wise composition.

Part IV owns self-attention, Query-Key-Value projections, scaled dot-product attention, causal masking, multi-head attention, dense and mixture-of-experts Transformer FFNs, residual connections, normalization, the complete decoder-only forward pass, self-supervised next-token training, autoregressive inference, KV cache, and the scaling logic that made Transformers dominate modern LLMs.


It does not yet own data pipelines, industrial pretraining operations, post-training, preference optimization, RLHF, DPO, evaluation systems, RAG, tools, agents, multimodal encoders, deployment architecture, or full LLM system design. Those belong later.

The chapter path is:

```text
Why Transformers?
=> Global Transformer Picture
=> Transformer Families
=> Context Windows
=> Input Representation and Positional Information
=> Self-Attention
=> Query / Key / Value
=> Causal Masking
=> Multi-Head Attention
=> FFN
=> Residual Connections and Normalization
=> Complete Decoder-Only Transformer Block
=> Self-Supervised Training
=> Inference and Generation
=> Why Transformers Scale
```

By the end of this Part, the Transformer should no longer feel like a mysterious architecture. It should feel like a composition of understandable operations:

```text
tokens become vectors
positions are supplied
tokens exchange information
representations are transformed
information flow is stabilized
blocks are stacked in depth
logits are produced
tokens are predicted
```


## Notation

This part uses tensor notation to track token positions, representation width, attention heads, and Transformer depth. The same symbol may appear at different blocks or token positions, so subscripts and superscripts identify where an object belongs.

### 1. Dimensions and Indices

| Symbol | Meaning |
|---|---|
| $B$ | Batch size: number of token sequences processed together. |
| $T$ | Number of token positions in the current sequence or context window. |
| $L$ | Number of Transformer blocks. |
| $r$ | Transformer-block index, where $r\in\{1,\ldots,L\}$. |
| $t$ | Token-position index, where $t\in\{1,\ldots,T\}$. |
| $H$ | Number of attention heads. |
| $h$ | Attention-head index, where $h\in\{1,\ldots,H\}$. |
| $|\mathcal V|$ | Vocabulary size. |
| $d_{\mathrm{model}}$ | Width of each token representation in the residual stream. |
| $d_{\mathrm{head}}$ | Feature width assigned to one attention head. |
| $d_k$ | Query and Key width used in scaled dot-product attention. |
| $d_v$ | Value width used inside one attention head. |
| $d_{\mathrm{ff}}$ | Hidden width inside a dense FFN or one expert FFN. |
| $N_{\mathrm{exp}}$ | Number of FFN experts in an MoE layer. |
| $k$ | Number of experts selected per token in a top-$k$ MoE router. |

In the common case:

$$
d_{\mathrm{model}}=H d_{\mathrm{head}}
\tag{eq IV.0.1}
$$

and:

$$
d_k=d_v=d_{\mathrm{head}}
\tag{eq IV.0.2}
$$

Exact architectures may use different dimensions.

### 2. Token and Representation Objects

| Symbol | Meaning |
|---|---|
| $\mathcal V$ | Token vocabulary. |
| $i_t$ | Token ID at position $t$. |
| $I$ | Batch of token IDs, usually $I\in\{1,\ldots,|\mathcal V|\}^{B\times T}$. |
| $E$ | Learned token-embedding matrix. |
| $P$ | Positional information or positional-embedding tensor. |
| $X_{\mathrm{tok}}$ | Token representations produced by embedding lookup. |
| $X_0$ | Representation tensor entering the first Transformer block. |
| $X_r$ | Representation tensor after Transformer block $r$. |
| $x_t$ | Representation vector at token position $t$ when one position is considered separately. |

The main residual-stream tensor has shape:

$$
X_r\in\mathbb{R}^{B\times T\times d_{\mathrm{model}}}
\tag{eq IV.0.3}
$$

When the batch dimension is omitted for clarity:

$$
X_r\in\mathbb{R}^{T\times d_{\mathrm{model}}}
\tag{eq IV.0.4}
$$

### 3. Attention Objects

| Symbol | Meaning |
|---|---|
| $W_Q,W_K,W_V$ | Learned Query, Key, and Value projection matrices. |
| $W_O$ | Learned attention-output projection matrix. |
| $Q,K,V$ | Query, Key, and Value activations computed from the current representations. |
| $q_t,k_t,v_t$ | Query, Key, and Value vectors at one token position. |
| $S_{\mathrm{attn}}$ | Raw or scaled attention-score matrix. |
| $M$ | Attention mask, such as a causal mask. |
| $A$ | Normalized attention-routing matrix after softmax. |
| $Z$ | Value mixture produced by attention. |
| $\mathrm{head}_h$ | Output of attention head $h$. |
| $\mathrm{MHA}(X)$ | Multi-head-attention output for input representations $X$. |

The central attention computation is:

$$
Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V
\tag{eq IV.0.5}
$$

$$
A=
\operatorname{softmax}
\left(
\frac{QK^T}{\sqrt{d_k}}+M
\right)
\tag{eq IV.0.6}
$$

$$
Z=AV
\tag{eq IV.0.7}
$$

Here, $V$ denotes the computed Value activations, while $\mathcal V$ denotes the vocabulary.

### 4. Feed-Forward, MoE, and Normalization Objects

| Symbol | Meaning |
|---|---|
| $W_1,W_2$ | Learned matrices in a classic dense Transformer FFN. |
| $W_{\mathrm{gate}},W_{\mathrm{up}},W_{\mathrm{down}}$ | Learned matrices in a gated FFN or expert FFN. |
| $W_{\mathrm{router}},b_{\mathrm{router}}$ | Learned projection parameters used by an MoE router to score experts. |
| $p_e(x)$ | Routing probability assigned to expert $e$ for token representation $x$. |
| $\mathcal{S}_k(x)$ | Set of top-$k$ experts selected for token representation $x$. |
| $\alpha_e(x)$ | Normalized routing weight for selected expert $e$. |
| $\mathrm{FFN}_e(x)$ | Output of independently parameterized expert FFN $e$. |
| $\phi$ | Nonlinear activation function. |
| $\odot$ | Element-wise multiplication. |
| $\gamma,\beta$ | Learned normalization scale and bias parameters. |
| $\epsilon$ | Small positive constant used for numerical stability. |

A classic FFN is:

$$
\mathrm{FFN}(x)=W_2\phi(W_1x+b_1)+b_2
\tag{eq IV.0.8}
$$

A simplified gated FFN is:

$$
\mathrm{FFN}(x)
=
W_{\mathrm{down}}
\left(
\sigma(W_{\mathrm{gate}}x)
\odot
W_{\mathrm{up}}x
\right)
\tag{eq IV.0.9}
$$

### 5. Output, Probability, and Training Objects

| Symbol | Meaning |
|---|---|
| $W_{\mathrm{vocab}}$ | Learned projection from model width to vocabulary logits. |
| $\mathrm{logits}_t$ | Raw vocabulary scores produced at token position $t$. |
| $q_\theta(\cdot\mid i_{\le t})$ | Model distribution over the next token given the available prefix. |
| $\theta$ | Complete set of learned model parameters. |
| $y_{b,t}$ | True next-token target at batch item $b$ and position $t$. |
| $\ell_{b,t}(\theta)$ | Next-token loss at one batch position. |
| $\widehat{\mathcal L}_B(\theta)$ | Loss averaged over a training batch. |
| $\eta$ | Learning rate. |

Part IV uses $\ln$ for the natural logarithm:

$$
\ell_{b,t}(\theta)
=
-\ln q_\theta(y_{b,t}\mid i_{b,\le t})
\tag{eq IV.0.10}
$$

### 6. Shape Convention

Tensor shapes are written in square brackets:

```text
[B,T,d_model]
```

This means:

```text
batch items
× token positions
× features per token
```

Matrix shapes follow the implementation-oriented convention. Token representations are treated as row vectors along the final dimension, so a projection is written:

$$
Q=XW_Q
\tag{eq IV.0.11}
$$

rather than $Q=W_QX$.

### 7. Learned Parameters and Computed Activations

Part IV distinguishes persistent learned parameters from temporary activations.

```text
learned parameters:
E, W_Q, W_K, W_V, W_O,
dense FFN matrices or MoE router and expert matrices,
normalization parameters, W_vocab

computed activations:
X, Q, K, V,
attention scores, attention weights,
router scores and probabilities, selected expert states,
FFN hidden states, logits, probabilities,
KV-cache entries
```

Training changes learned parameters. A forward pass computes activations. The KV cache stores temporary Key and Value activations, it is not learned model memory.

### 8. Terminology Convention

This guide uses the following hierarchy:

```text
model
=> Transformer blocks
=> layers inside each block
=> components inside each layer
```

A **Transformer block** is one repeated depth unit. A **layer** is a major computation stage inside a block, such as self-attention, a dense or MoE FFN, or normalization. A **component** is an internal element such as a projection matrix, attention head, router, expert FFN, activation function, or normalization scale.

Some literature calls a complete Transformer block a “layer.” When describing external architectures, phrases such as “32-layer Transformer” therefore often mean 32 Transformer blocks.


## Chapter IV.1: Why Transformers?

### 1. The Problem

Earlier sequence models all faced the same difficulty: language is sequential, but meaning is often non-local.

A word may depend on the previous word, but it may also depend on a noun many tokens earlier, an instruction at the beginning of a prompt, or a structure spread across a whole paragraph. Sequence modeling therefore requires more than local prediction. It requires access to relevant context.

The learning problem can be stated directly. At position `t`, a decoder-style language model must estimate a distribution over the next token:

$$
q_\theta(\cdot\mid i_{\le t})
\tag{eq IV.1.1}
$$

The observed next token selects one component of that distribution:

$$
q_\theta(i_{t+1}\mid i_{\le t})
\tag{eq IV.1.2}
$$

Training penalizes target surprise:

$$
-\ln q_\theta(i_{t+1}\mid i_{\le t})
\tag{eq IV.1.3}
$$

So the architectural question is not abstract. It is:

```text
How can the representation at position t contain the information from earlier positions that reduces surprise about token t+1?
```

That is the primitive problem the Transformer solves.

### 2. The Core Shift

N-grams used local symbolic counts. Feedforward language models learned fixed-window representations. RNNs introduced memory, but information had to move step by step through hidden states. LSTM and GRU made memory more stable, but computation remained sequential. Encoder-decoder models separated reading from generation, but early versions compressed the input into one representation. Attention changed the direction by allowing direct access to relevant token representations.

The Transformer was built from that insight.

The central shift is:

```text
RNN:
compress the past into a hidden state

Transformer:
keep token representations available and compute routing between them
```

In an RNN, distant information must survive many recurrent updates. A token near the end of a sequence can use early information only if that information has been preserved through every intermediate hidden state.

In a Transformer, token positions interact more directly. Within a context window, each position can compute which other allowed positions are relevant and use their representations to update its own.

This changes the problem from **memory carried through time** to **information routed inside a window**.

RNNs ask:

```text
What should I keep in memory as I move forward through token positions?
```

Transformers ask:

```text
Which positions should this token representation use now?
```

### 3. From Sequence in Time to Sequence in Depth

Transformers are often described as parallel, but the word must be used carefully.

An RNN is sequential across token positions:

```text
h_1 => h_2 => h_3 => ... => h_T
```

The computation at position `t+1` depends on the hidden state from position `t`.

A Transformer processes token positions inside one block with matrix operations. The context window becomes a tensor:

```text
X: [B,T,d_model]
```

Inside a block, attention can compute many token-to-token relationships at once. This is where the parallelism comes from.

But Transformer blocks are sequential in depth:

```text
X_0 => Block_1 => X_1 => Block_2 => X_2 => ... => Block_L => X_L
```

Block $r$ consumes the output of block $r-1$:

$$
X_r = \mathrm{Block}_r(X_{r-1})
\tag{eq IV.1.4}
$$

So the Transformer does not remove sequential computation altogether. It trades sequence-in-time for sequence-in-depth.

The important distinction is:

```text
RNN:
sequential across token positions

Transformer:
parallel across token positions inside a block,
sequential across blocks in depth
```

### 4. The Global Idea

A Transformer repeatedly updates token representations.

Each block has two main learned computations.

First, self-attention lets token positions exchange information. Second, the FFN transforms each enriched token representation internally.

```text
self-attention:
relationship / routing between positions

FFN:
nonlinear feature transformation inside each position
```

These operations are repeated across depth. Each block receives one representation tensor and returns another tensor with the same shape. The sequence is not collapsed into one vector. Each token position keeps its own state, but that state becomes richer after every block.

The repeated alternation is the core representation-building pattern:

```text
route information
=> transform features
=> route again
=> transform again
=> ...
```

Meaning-like structure is not owned by attention or FFN alone. It is distributed across embeddings, attention projections, FFN matrices, normalization parameters, vocabulary projection, and all blocks together. But attention is specialized for routing relationships, while the FFN is specialized for token-wise feature transformation.

### 5. What Transformers Solved

Transformers solved three major limitations of earlier sequence models.

First, they improved long-range access. Token positions can attend to other token positions inside the current context window instead of relying only on recurrent memory.

Second, they improved training parallelism across token positions. Many positions inside a window can be processed together because computation is dominated by tensor operations and matrix multiplication.

Third, they gave deep learning a repeatable block. The same architectural pattern can be stacked many times because each block preserves the representation shape.

This combination made Transformers a natural foundation for modern LLMs.

### 6. The New Limitation

The Transformer does not remove all costs.

Attention compares tokens with tokens inside a context window. If the window contains `T` tokens, attention can involve roughly `T × T` relationships.

So the Transformer trades one bottleneck for another:

```text
RNN limitation:
sequential computation across time positions

Transformer limitation:
attention cost grows with context length
```

This trade-off was still powerful. Parallel matrix operations scale well on modern hardware, and direct token access is more flexible than recurrent memory. But attention cost becomes important for long context, training memory, inference speed, and KV cache.

### 7. Key Takeaways

* Transformers were created to overcome limitations of recurrent sequence models.
* The primitive problem is reducing next-token surprise using useful context.
* Transformers process positions in parallel inside a block, but blocks are sequential in depth.
* Attention shifts the problem from carried memory to routed access.
* The Transformer block alternates relationship/routing and feature transformation.

## Chapter IV.2: Global Transformer Picture

### 1. The Problem

Before studying each internal mechanism, we need a global map of the architecture.

A Transformer is a stack of repeated blocks. Each block contains layers. Each layer contains smaller components. The model maps token IDs to output probabilities by repeatedly transforming a tensor of token representations.

The global flow is:

```text
token IDs
=> input representations
=> Transformer blocks
=> final representations
=> logits
=> probabilities
```

The input is discrete. The internal computation is continuous. The output becomes a distribution over discrete tokens again.

### 2. Strict Terminology: Block, Layer, Component

This guide uses three levels strictly.

A **Transformer block** is the repeated unit stacked many times in the model.

A **layer** is a major computation stage inside a block, such as a multi-head self-attention layer, a token-wise transformation layer, or a normalization layer.

A **component** is a smaller internal element inside a layer, such as a Query projection, Key projection, Value projection, attention head, linear transformation, MoE router, expert FFN, activation function, or normalization parameter.

The hierarchy is:

```text
model = stack of blocks
block = group of layers
layer = group of components
```

In much of the literature, “layer” often means what this guide calls a block. When a paper says “a 24-layer Transformer,” it often means 24 repeated Transformer blocks. This guide keeps the stricter vocabulary to avoid confusion.

### 3. Transformer Block Architecture Illustration

![High-level Transformer block architecture](./assets/images/transformer_block.webp)
*Figure IV.2: High-level architecture of a Transformer block using the dense FFN path.*

Read the Transformer block as a repeated representation-update unit. Input token representations enter the block. They pass through self-attention, residual paths, normalization, and a token-wise transformation layer. In the dense baseline shown here, that layer is one shared FFN. Chapter IV.10 generalizes the same architectural position to a routed MoE FFN. The output has the same external shape as the input.

The block updates token representations. It does not collapse the sequence.

### 4. Why Shape Preservation Matters

Shape preservation is not just a convenience. It is what makes deep stacking clean.

If block $r$ receives:

```text
X_{r-1}: [B,T,d_model]
```

then it should return:

```text
X_r: [B,T,d_model]
```

so the next block can consume the result:

```text
X_{r+1} = Block_{r+1}(X_r)
```

Internally, the block may move through other shapes. Attention creates score matrices of shape `[B,H,T,T]`. A dense FFN may expand the feature dimension from `d_model` to `d_ff`; an MoE layer may route different tokens through different expert FFNs. But the block returns to `d_model` because the next block expects the same representation type.

The logic is:

```text
stable external shape
=> repeatable block pattern
=> many blocks can be stacked
=> deep representation refinement
```

### 5. Repeated Structure, Different Parameters

Transformer blocks repeat the same architectural pattern, but standard Transformer blocks do not share learned weights.

Block 1 has its own attention projections, token-wise transformation parameters, and normalization parameters. Block 2 has its own separate parameters. In a dense block, the token-wise parameters belong to one FFN; in an MoE block, they include the router and expert FFNs. The same separation across depth applies to every block.

Conceptually:

```text
Block 1:
W_Q^(1), W_K^(1), W_V^(1), W_O^(1), F^(1), Norm^(1)

Block 2:
W_Q^(2), W_K^(2), W_V^(2), W_O^(2), F^(2), Norm^(2)

F^(r) = dense FFN or routed MoE FFN
```

So the repetition is structural, not parameter sharing:

```text
same block design
+ different learned parameters per block
+ sequential composition in depth
```

This allows different blocks to learn different stages of representation refinement.

### 6. Layers Inside a Block

A simplified modern decoder-only Transformer block contains two main learned computation layers:

```text
Transformer block
├── multi-head self-attention layer
└── token-wise transformation layer
    └── dense FFN or routed MoE FFN
```

It also contains two support mechanisms:

```text
residual connections
normalization layers
```

The roles are:

| Mechanism | Role |
|---|---|
| Self-attention | Route information between token positions. |
| Multi-head attention | Learn several routing patterns in parallel. |
| Token-wise transformation | Transform each enriched token state through a dense FFN or selected MoE expert FFNs. |
| Residual connection | Preserve information and gradient flow. |
| Normalization | Stabilize activation scale. |

### 7. Components Inside Layers

The multi-head self-attention layer contains:

```text
Q projection
K projection
V projection
attention heads
output projection
```

A dense FFN layer contains:

```text
linear expansion
activation or gate
linear projection back
```

An MoE FFN layer adds conditional parameter selection around expert FFNs:

```text
router
=> selected expert FFNs
=> weighted combination
```

A normalization layer contains a normalization operation and learned scale parameters, sometimes also learned bias parameters.

### 8. Learned Parameters vs Computed Activations

A central distinction is between learned parameters and computed activations.

Learned parameters are stored in the model and changed by training:

```text
E, attention projections,
dense FFN matrices or MoE router and expert matrices,
normalization parameters, W_vocab
```

Computed activations are temporary values created for one input window:

```text
X, Q, K, V, attention scores, attention weights,
router outputs, expert states, FFN hidden states,
logits, loss, KV cache
```

`W_Q` is learned, `Q` is computed. `W_K` is learned, `K` is computed. `W_V` is learned, `V` is computed. The KV cache is not learned memory, it is temporary inference state.

### 9. Mental Model

```text
I: token IDs [B,T]
↓
X_0: input representations [B,T,d_model]
↓
Block 1: X_0 -> X_1
↓
Block 2: X_1 -> X_2
↓
...
↓
Block L: X_{L-1} -> X_L
↓
logits: [B,T,|Vocab|]
↓
q_theta(.|context)
```

Within each block:

```text
self-attention = communication between positions
token-wise transformation = dense FFN or routed MoE FFN
residual = preserve flow
normalization = stabilize flow
```

### 10. Key Takeaways

* A Transformer model is a stack of repeated Transformer blocks.
* Blocks are sequential in depth: block $r$ consumes the output of block $r-1$.
* In this guide, **block** means the repeated unit, **layer** means a major computation stage inside a block, **component** means an internal element inside a layer.
* The main representation shape is `[B,T,d_model]`.
* Learned parameters persist, activations are temporary.
* The token-wise transformation may be a dense FFN or a routed MoE FFN while preserving the same block interface.

## Chapter IV.3: Transformer Families

### 1. The Problem

Chapter IV.2 described the Transformer as a stack of repeated blocks. Each block updates token representations through attention, FFN layers, residual connections, and normalization.

But “Transformer” does not mean one single architecture.

The same block idea can be organized in different ways depending on the goal. Some models are designed mainly to understand an input. Some are designed to generate text. Others are designed to read one sequence and produce another.

This chapter clarifies the three main Transformer families:

> encoder-only
>
> decoder-only
>
> encoder-decoder

This matters because modern LLMs are mostly decoder-only, while other Transformer families remain useful for embeddings, classification, translation, summarization, and multimodal systems.

### 2. The Core Distinction

The difference between Transformer families is not mainly the block itself.

The difference is how information is allowed to flow.

A Transformer block updates token representations. But depending on the model family, tokens may be allowed to attend differently.

The key question is:

> Which tokens can each token see?

Encoder-only models usually allow tokens to see the whole input.

Decoder-only models allow tokens to see only previous tokens.

Encoder-decoder models separate input reading from output generation.

So the main difference is not just architecture shape. It is the attention pattern and the task objective.

### 3. Encoder-Only Transformer

An encoder-only Transformer is designed to build representations of an input sequence.

It receives an input, processes all tokens together, and produces contextual representations for each token.

> Input tokens → Encoder blocks → Contextual representations

In an encoder-only model, tokens can usually attend to tokens on both sides.

For a sentence such as `Vietnam is beautiful because of its mountains`, the token `beautiful` can use information from tokens on both sides when the model uses bidirectional attention.

This is useful when the goal is understanding rather than generation: classification, semantic search, embeddings, sentiment analysis, named-entity recognition, and masked-token prediction.

In masked-token prediction, some input tokens are replaced by a special mask or corrupted token, and the model learns to predict the original tokens using bidirectional context. This gives encoder-only models a training objective without turning them into left-to-right generators.

BERT-style models are the classic example.

The encoder-only pattern is:

> read the whole input → build useful representations

It is strong for understanding tasks, but it is not naturally designed for left-to-right text generation.

### 4. Decoder-Only Transformer

A decoder-only Transformer is designed for generation.

It receives previous tokens and predicts the next token.

```text
Previous tokens
↓
Decoder blocks
↓
Next-token probabilities
```

The key constraint is causal attention.

A token can only attend to itself and previous tokens. It cannot attend to future tokens, because future tokens are what the model is supposed to predict.

For a sequence such as `Vietnam is beautiful because`, when predicting the next token, the model can use the tokens already present but not any future continuation.

This matches autoregressive generation:

> predict token → append token → predict next token → repeat

GPT-style models are decoder-only Transformers. Most modern conversational LLMs follow this family because next-token prediction can support open-ended generation, coding, reasoning traces, tool calls, dialogue, and instruction following.

The decoder-only pattern is:

> use the past → predict the future

### 5. Encoder-Decoder Transformer

An encoder-decoder Transformer is designed for sequence-to-sequence transformation.

It separates reading from generation.

> Input sequence → Encoder blocks → Encoder representations → Decoder blocks → Output sequence

The encoder reads the input. The decoder generates the output.

This pattern is useful when the model must transform one sequence into another: translation, summarization, structured generation, and some instruction-following systems.

The decoder has two kinds of attention:

> self-attention over generated tokens
>
> cross-attention to encoder representations

Self-attention lets the decoder use what it has already generated.

Cross-attention lets the decoder look back at the encoded input.

The encoder-decoder pattern is:

> read input → represent input → generate output using that representation

T5-style models are a common example.

### 6. Attention Patterns

The simplest way to remember the three families is by attention access.

> encoder-only:
> tokens see the whole input
>
> decoder-only:
> tokens see only the past
>
> encoder-decoder:
> encoder sees the input,
> decoder sees the past output and the encoded input

That is why the same Transformer block idea can produce different model behaviors.

The block is similar, but the information flow is different.

### 7. Why Frontier LLMs Are Mostly Decoder-Only

Frontier LLMs are usually expected to generate flexible outputs: answers, explanations, code, plans, tool calls, summaries, and conversations.

Decoder-only Transformers fit this naturally. They turn the problem into repeated next-token prediction.

> Prompt → predict next token → append token → predict next token

This objective is simple, scalable, and compatible with massive text corpora.

It also unifies many tasks. Translation, summarization, question answering, coding, and reasoning can all be expressed as text continuation when the prompt is formatted correctly.

This does not mean encoder-only or encoder-decoder models are obsolete. Encoder-only models remain useful for embeddings and understanding tasks. Encoder-decoder models remain useful for controlled input-output transformation. But GPT-style modern LLMs are mostly decoder-only because open-ended generation is their central behavior.

### 8. Key Takeaways

* `Transformer` is a family of architectures, not one fixed model.
* Transformer families mainly differ by information flow and attention access.
* Encoder-only Transformers are designed for input understanding.
* Decoder-only Transformers are designed for autoregressive generation.
* Encoder-decoder Transformers are designed for sequence-to-sequence transformation.

## Chapter IV.4: Context Windows: Training vs Inference

### 1. The Problem

People often hear that a model has a context length of 8k, 32k, 128k, or more tokens. This can create a misleading intuition: that the model sees an entire book, an entire dataset, or an unlimited conversation.

It does not.

A Transformer attends only inside the current **context window**. The window is the finite sequence of tokens currently given to the model.

This idea matters before studying attention, because attention is computed between tokens inside a window. If a token is outside the window, the model cannot directly attend to it.

### 2. The Core Concept

A context window is the active span of tokens processed by the Transformer.

If the window length is `T`, then the model processes at most `T` tokens at one time.

```text
Current context window
=
tokens available to the Transformer now
```

The input tensor has shape:

```text
[batch_size, T, d_model]
```

Here, `T` is not necessarily the length of the original document. It is the length of the current window.

A book may contain 100,000 tokens. If the model context length is 4,096 tokens, the model does not process the whole book as one sequence. It processes windows of that book.

### 3. Training Context Window

During training, the dataset is first tokenized into long streams of token IDs.

The model does not receive the full stream at once. Instead, the training pipeline creates fixed-size windows.

```text
Long token stream:
[t₁, t₂, t₃, ..., tₙ]

Training window:
[tᵢ, tᵢ₊₁, ..., tᵢ₊T₋₁]
```

For next-token prediction, the target is the same window shifted by one token:

```text
Input:
[tᵢ, tᵢ₊₁, ..., tᵢ₊T₋₁]

Target:
[tᵢ₊₁, tᵢ₊₂, ..., tᵢ₊T]
```

The model learns to predict the next token at every position inside the window.

So the training window is the model’s **learning field**. It defines which token dependencies the model can directly learn from in one training example.

### 4. Sliding and Overlapping Windows

A long document can be split into many windows.

Without overlap:

> Window 1: tokens 1-1024
>
> Window 2: tokens 1025-2048
>
> Window 3: tokens 2049-3072

With overlap:

> Window 1: tokens 1-1024
>
> Window 2: tokens 513-1536
>
> Window 3: tokens 1025-2048

Overlap helps preserve continuity between windows, but it does not change the central rule:

> A token attends only to tokens inside its current training window.

In real large-scale training, windows may be sampled, packed, shuffled, or constructed from many documents. The implementation varies. The principle remains the same: the Transformer processes finite windows, not infinite streams.

### 5. Inference Context Window

During inference, the context window has a different role.

It is the model’s active working memory.

It may contain:

> system instruction
>
> + user prompt
>
> + conversation history
>
> + retrieved documents
>
> + generated tokens so far

The model uses this window to predict the next token.

> Current inference window → predict next token → append next token → new inference window

Generation is autoregressive. Each new token is added to the context, then the model predicts again.

If the context becomes longer than the model limit, something must be removed, truncated, summarized, compressed, or retrieved again.

### 6. Training Window vs Inference Window

Training and inference both use context windows, but the meaning is different.

> Training window:
> what the model learns from
>
> Inference window:
> what the model can use now

During training, the window teaches the model patterns. The weights are updated.

During inference, the window provides immediate context. The weights are fixed.

| Aspect         | Training context window                  | Inference context window                                  |
| -------------- | ---------------------------------------- | --------------------------------------------------------- |
| Purpose        | Learn weights                            | Generate output                                           |
| Source         | Dataset token stream                     | Prompt, conversation, retrieved context, generated tokens |
| Weight updates | Yes                                      | No                                                        |
| Target         | Next token at many positions             | Next token at the last position                           |
| Movement       | Sampled, packed, sliding, or overlapping | Grows as tokens are generated                             |
| Main role      | Learning field                           | Working memory                                            |

This distinction prevents a common confusion. A model may have learned from many books during training, but during inference it can only use what is inside the current context window, plus what is stored in its weights.

### 7. What Context Length Controls

Context length controls direct token access.

If the model context length is `T`, attention can connect tokens inside that window. It cannot directly connect to tokens outside that window.

This affects both training and inference.

During training, longer windows allow the model to learn longer-range dependencies.

During inference, longer windows allow the model to use more prompt, history, documents, and generated text.

But longer context is expensive because attention compares tokens with tokens. If the window length doubles, the attention matrix becomes much larger.

A simplified cost intuition is:

```text
attention cost ∝ T²
```

That is why long-context models are useful but costly.

### 8. Context Window Is Not Memory

The context window is not the same as model memory.

The model has two broad sources of information.

> Weights:
> compressed knowledge learned during training
>
> Context window:
> active information available during this run

Weights are long-term learned structure. The context window is temporary working context.

If information is not in the weights and not in the context window, the model cannot use it directly.

That is why retrieval, memory systems, summarization, and tool use become important later. They help decide what information should enter the inference window.

### 9. Key Takeaways

* A Transformer attends only inside the current context window.
* A long document is usually split into many training windows.
* Training windows may be sampled, packed, sliding, or overlapping.
* The inference context window is the model’s working memory.
* During training, weights are updated, during inference, weights are fixed.

## Chapter IV.5: Input Representation and Positional Information

### 1. The Problem

A Transformer does not receive words, sentences, or meaning directly. It receives token IDs.

Before attention can operate, token IDs must become vectors. Each vector must carry two kinds of information:

```text
token identity
+ position in the sequence
```

Token identity says what the token is. Position says where it appears. Without position, a Transformer would know which token identities are present, but not their order.

The input representation solves the first transformation:

```text
token IDs: [B,T]
=> token representations: [B,T,d_model]
```

### 2. From Text to Token IDs

Text is first tokenized.

Example:

```text
"Vietnam is beautiful because of its mountains, sea, old streets, and delicious food."

=> [token_1, token_2, ..., token_T]
=> [i_1, i_2, ..., i_T]
```

The exact split depends on the tokenizer. A token may be a word, a subword, punctuation, a number, a space pattern, or a code fragment.

After tokenization, the model does not see raw text. It sees token IDs.

A token ID is not meaning. It is an index into a vocabulary.

### 3. Embedding Lookup

The model uses an embedding matrix to convert token IDs into vectors.

Let:

```text
|Vocab| = vocabulary size
d_model = model width
E = token embedding matrix
```

Using the implementation convention:

$$
E\in\mathbb{R}^{|\mathcal{V}|\times d_{\mathrm{model}}}
\tag{eq IV.5.1}
$$

Each row is a learned vector. Token ID `i` selects row `i`:

$$
e_i=E[i]
\tag{eq IV.5.2}
$$

For a batch of token IDs:

$$
I\in\{1,\dots,|\mathcal{V}|\}^{B\times T}
\tag{eq IV.5.3}
$$

embedding lookup gives:

$$
X_{\mathrm{tok}}=E[I]\in\mathbb{R}^{B\times T\times d_{\mathrm{model}}}
\tag{eq IV.5.4}
$$

So the first continuous tensor is:

```text
[B,T] => [B,T,d_model]
```

The token ID selects. The embedding vector represents.

### 4. Why Position Is Needed

Self-attention compares token representations. But by itself, a set of token embeddings does not encode sequence order.

These two sentences contain the same token identities:

```text
dog bites man
man bites dog
```

The meaning differs because order differs.

RNNs naturally carry order because they process tokens one after another. Transformers process a window as a tensor. So the model must receive positional information explicitly or inject it into attention.

The simple additive form is:

$$
X_0=X_{\mathrm{tok}}+P
\tag{eq IV.5.5}
$$

where `P` supplies position information with compatible shape.

### 5. Adding Position Preserves Shape

Token embeddings have shape:

```text
X_tok: [B,T,d_model]
```

A positional embedding table can provide one vector per position:

```text
P: [T,d_model]
```

Broadcast across the batch dimension:

```text
P => [B,T,d_model]
```

Then:

```text
X_0 = X_tok + P

[B,T,d_model] + [B,T,d_model] = [B,T,d_model]
```

Shape is preserved because the model adds vectors of the same dimension. The values change, the number of token positions and the feature width do not.

This matters because the first Transformer block expects:

```text
X_0: [B,T,d_model]
```

### 6. Learned Absolute Positional Embeddings

The simplest method is a learned positional embedding table:

$$
P\in\mathbb{R}^{T_{\max}\times d_{\mathrm{model}}}
\tag{eq IV.5.6}
$$

Position `0` has one learned vector, position `1` has another, and so on.

For a window of length `T`, the model selects the first `T` positional vectors and adds them to token embeddings.

This method is simple, but it ties position knowledge to the range seen during training. Generalizing beyond the learned position range is not automatic.

### 7. Sinusoidal Positional Encoding

The original Transformer used deterministic sinusoidal encodings instead of learned position vectors.

The idea is:

```text
position => sine/cosine features at multiple frequencies
```

Short wavelengths help distinguish nearby positions. Long wavelengths help represent larger distances.

The exact formula is less important here than the mechanism: position becomes a structured vector that can be added to token embeddings while preserving shape.

### 8. Relative Position, RoPE, and ALiBi

Absolute position says where a token appears in the window. But many language relations depend more on relative distance.

A token may need to know whether another token is:

```text
1 token before
5 tokens before
100 tokens before
```

Relative position methods inject distance information into attention itself.

RoPE, or Rotary Positional Embedding, modifies Query and Key vectors by a position-dependent rotation. Conceptually:

```text
X
=> Q and K
=> position-dependent rotation
=> attention score contains relative-position information
```

RoPE changes values, not shape.

ALiBi, or Attention with Linear Biases, adds a distance-based bias directly to attention scores:

```text
attention_score(i,j)
=
content_score(i,j) - distance_penalty(i,j)
```

So positional information can enter in two broad ways:

```text
add position to token vectors
or
inject position inside attention
```

Both preserve the main representation shape used by Transformer blocks.

### 9. Minimal Formal View

The additive case enters before the first block:

$$
X_0=X_{\mathrm{tok}}+P_{1:T}
\tag{eq IV.5.7}
$$

RoPE-style position enters inside attention by rotating Queries and Keys before the score is computed:

$$
q_i'=R_iq_i,
\qquad
k_j'=R_jk_j
\tag{eq IV.5.8}
$$

$$
\mathrm{score}_{i,j}=\frac{(q_i')^{T}k_j'}{\sqrt{d_k}}
\tag{eq IV.5.9}
$$

ALiBi-style position enters by adding a distance-dependent bias to the attention score:

$$
\mathrm{score}_{i,j}=\frac{q_i^{T}k_j}{\sqrt{d_k}}+b_h(i-j)
\tag{eq IV.5.10}
$$

Exact variants differ across models. The common principle is stable: positional information changes the values used by attention, while the main representation shape remains compatible with the Transformer block stack.

### 10. What the Input Representation Contains

The first representation is shallow.

It contains token identity and positional information, but not yet deep contextual meaning. The token `old` starts from the same token embedding in `old streets`, `old model`, and `old friend` if the token ID is the same. Later attention and FFN layers must transform it into a context-sensitive representation.

Input representation is not understanding. It is the starting material from which contextual representations are built.

### 11. Notation Ambiguity

Embedding notation varies.

In implementation, embeddings are often stored as:

```text
E: [vocab_size,d_model]
```

and token IDs select rows.

In column-vector linear algebra, one may write a one-hot token vector and use the transposed convention:

```text
E: [d_model,vocab_size]

x = E · one_hot(i)
```

Both conventions describe the same lookup. They are transposes of each other. This guide uses the implementation convention:

```text
E: [|Vocab|,d_model]
```

Position terminology also varies. Some sources say “add position” even when the method actually injects position inside attention. This guide distinguishes:

```text
add position:
position vector is added to token embedding

inject position:
position modifies Q/K vectors or attention scores
```

### 12. The Limitation

The input representation prepares the sequence, but it does not yet let tokens communicate.

Each token now has identity and position. It has not yet used information from other tokens.

The next problem is information routing.

### 13. Key Takeaways

* A Transformer receives token IDs, not raw text.
* Embedding lookup turns `[B,T]` token IDs into `[B,T,d_model]` vectors.
* Positional information tells the model where tokens appear.
* Position can be added to input vectors or injected later inside attention.
* The input representation is only the starting state, contextual meaning is built by later blocks.

## Chapter IV.6: Self-Attention as Information Routing

### 1. The Problem

Chapter IV.5 explained how text becomes input representations. After tokenization, embedding lookup, and positional information, the Transformer has a tensor of token vectors with shape `[B, T, d_model]`.

At this point, each token has an identity and a position. But language is not a list of isolated tokens. Meaning often depends on relationships between tokens. A pronoun depends on a noun. A verb depends on a subject. A closing bracket in code depends on an opening bracket. A word near the end of a paragraph may depend on information introduced much earlier.

The problem is therefore not only how to represent each token. The problem is how each token can use other tokens.

Self-attention solves this by letting tokens route information to one another inside the same context window.

### 2. Core Concept

Self-attention begins with one primitive object: a routing matrix.

For a window of length `T`, the model needs weights between receiving positions and source positions. The attention matrix has shape:

```text
A: [T,T]
```

Entry `A[i,j]` says how much information position `i` receives from position `j`.

Self-attention is the mechanism that computes and uses this routing matrix. It is token-to-token information routing.

The word **self** means that the sequence attends to itself. The tokens inside one context window are both the source and the destination of information.

A token does not update its representation alone. It looks at other token representations, assigns importance to them, and builds a new representation from the information it receives.

The core idea is:

```text
new token representation
=
weighted mixture of relevant token information
```

The word **weighted** is important. The model does not treat all tokens equally. For each token position, attention learns which other positions matter more.

So the central question of self-attention is:

> For this token, which other tokens should influence its next representation?

### 3. Simple Example

Consider the recurring sentence: `Vietnam is beautiful because of its mountains, sea, old streets, and delicious food.`

The token `its` in the recurring sentence is incomplete if considered alone. To represent it correctly, the model needs context: it refers back to `Vietnam`. Self-attention allows the representation of `its` to receive information from earlier tokens such as `Vietnam`, while also preparing for continuations such as `mountains`, `sea`, or `streets`.

Before attention, `it` is mostly a generic token representation plus its position. After attention, it can become a contextual representation influenced by the relevant words around it.

This is why attention matters. It turns isolated token vectors into context-aware token vectors.

### 4. The Attention Matrix

For a context window of length `T`, each token can assign weights to the tokens it is allowed to use. This creates an attention matrix of size `T × T`.

Each row corresponds to one token receiving information. Each column corresponds to one token providing information.

For one sequence:

```text
attention matrix: [T, T]

row i:
where token i receives information from

column j:
how much token j contributes to token i
```

If row `i` has a high value in column `j`, then token `i` receives strong information from token `j`.

This matrix is the routing map. It tells us where information flows inside the context window.

With batching and multiple heads, the full attention-weight tensor is usually shaped like:

```text
[B, heads, T, T]
```

For now, the important mental image is simple: self-attention builds a learned token-to-token routing matrix.

### 5. Self-Attention as a Layer

Using the strict terminology of this guide, self-attention is part of a **layer** inside a Transformer block.

More precisely, modern Transformers usually use a **multi-head self-attention layer**. That layer contains several internal components: Query projections, Key projections, Value projections, attention heads, and an output projection.

In this chapter, we focus on the role of the layer, not yet its internal machinery. Its role is token communication.

```text
Transformer block
├── multi-head self-attention layer  → token communication
└── FFN layer                        → token-wise transformation
```

### 6. Self-Attention vs Cross-Attention

Self-attention means that a sequence attends to itself. The input tokens provide information to other tokens in the same sequence.

Cross-attention means that one sequence attends to another sequence. This appears in encoder-decoder Transformers. The decoder generates output tokens, but it can attend to representations produced by the encoder.

The distinction is simple:

> self-attention:
> sequence A attends to sequence A
>
> cross-attention:
> sequence B attends to sequence A

Decoder-only LLMs mainly use self-attention. They update each token representation by looking inside the same context window. Encoder-decoder models use both self-attention and cross-attention: self-attention inside the encoder and decoder, cross-attention from decoder to encoder outputs.

### 7. Visibility Patterns

Self-attention does not automatically mean that every token can use every other token. The architecture can restrict visibility.

There are two important patterns.

In **bidirectional self-attention**, tokens can attend both left and right. This is common in encoder-only models, where the goal is to build a representation of the whole input.

In **causal self-attention**, tokens can attend only to themselves and earlier tokens. This is used in decoder-only models, where the goal is left-to-right generation.

At this stage, the key idea is:

> attention decides where information flows
>
> masking decides where information is allowed to flow

The exact causal masking mechanism will be explained after Query, Key, and Value, because masking acts directly on attention scores before softmax.

### 8. Why Self-Attention Replaced Recurrence

RNNs move information step by step. Information from an early token must pass through intermediate hidden states before it can influence a later token.

Self-attention gives more direct access. Inside a context window, token `i` can directly use information from token `j`, even if they are far apart.

This matters for long-range dependencies. A token near the end of a paragraph can directly attend to a token near the beginning, instead of relying on a compressed recurrent state to carry the information through many steps.

Self-attention also fits modern hardware better. Many token interactions can be computed with large matrix operations, which are efficient on GPUs.

The tradeoff is cost. A context window of length `T` creates `T × T` token comparisons. That is why attention is powerful but expensive for long contexts.

### 9. Tensor View

The input to a self-attention layer has shape `[B, T, d_model]`.

Self-attention computes routing weights between token positions. With multiple heads, these weights have shape `[B, heads, T, T]`.

Those weights are used to mix token information. The layer then returns updated token representations with shape `[B, T, d_model]`.

The shape is preserved:

```text
[B, T, d_model]
→ self-attention layer
→ [B, T, d_model]
```

The tensor shape stays the same, but the content of each token vector changes. After self-attention, each token representation can contain information gathered from other tokens.

### 10. What Self-Attention Learns

Self-attention learns routing patterns that reduce prediction error.

Some heads may learn local relationships. Some may track syntax. Some may connect pronouns to nouns. Some may attend to delimiters, indentation, quotes, or code structure. Some may specialize in broader context.

These roles are not always clean or human-readable. The learned behavior is distributed across many heads and many blocks. But the functional idea remains clear: attention learns where information should flow.

A token representation becomes useful because it is repeatedly updated by information routed from other relevant tokens.

### 11. Key Takeaways

* Self-attention lets tokens exchange information inside the same context window.
* It is best understood as information routing.
* Each token builds an updated representation using weighted information from other tokens.
* A context window of length `T` creates an attention matrix of size `T × T`.
* Self-attention is different from cross-attention: self-attention stays inside one sequence, while cross-attention connects two sequences.

## Chapter IV.7: Query, Key, Value, and Scaled Dot-Product Attention

### 1. The Problem

Chapter IV.6 introduced self-attention as information routing. The primitive object was an attention matrix:

$$
A\in\mathbb{R}^{T\times T}
\tag{eq IV.7.1}
$$

Each row belongs to one receiving token position. Entry $A_{i,j}$ says how much information position $i$ receives from position $j$.

The problem is now concrete:

```text
Given current token representations X,
how should the model compute the routing matrix A?
```

The answer is Query-Key-Value attention.

But the names can mislead. A token does not literally ask a question. A Key is not a dictionary key. A Value is not the original token embedding kept intact. Query, Key, and Value are learned projections of the current representation tensor. Their purpose is to compute routing weights and content to be mixed.

### 2. The Primitive Goal: Routing Then Mixing

The attention computation has two conceptual stages.

First, compute a relationship matrix:

```text
which positions should influence which other positions?
```

Second, use that matrix to mix content vectors:

```text
new representation at position i
=
weighted mixture of content from source positions j
```

In compressed form:

$$
Z=AV
\tag{eq IV.7.2}
$$

where:

| Object | Meaning |
|---|---|
| $A$ | routing weights between token positions |
| $V$ | content vectors to be mixed |
| $Z$ | routed output representations |

This is the heart of attention. Everything else explains how $A$ and $V$ are computed from the current representations.

### 3. Current Representations, Not Only Embeddings

Let:

$$
X\in\mathbb{R}^{T\times d_{\mathrm{model}}}
\tag{eq IV.7.3}
$$

be the input to one attention layer for one sequence.

In the first block, $X$ is close to token embeddings plus positional information. In later blocks, $X$ is already contextualized by previous blocks. So `X` is `current token representations`, not always `token embeddings`

The same attention mechanism is applied at every depth, but the meaning of `X` becomes richer across blocks.

### 4. From X to Q, K, and V

The layer applies three learned projection matrices:

$$
W_Q,\quad W_K,\quad W_V
\tag{eq IV.7.4}
$$

to the current representation tensor:

$$
Q=XW_Q
\tag{eq IV.7.5}
$$

$$
K=XW_K
\tag{eq IV.7.6}
$$

$$
V=XW_V
\tag{eq IV.7.7}
$$

For one head, the shapes are:

$$
W_Q,W_K\in\mathbb{R}^{d_{\mathrm{model}}\times d_k}
\tag{eq IV.7.8}
$$

$$
W_V\in\mathbb{R}^{d_{\mathrm{model}}\times d_v}
\tag{eq IV.7.9}
$$

Therefore:

$$
Q,K\in\mathbb{R}^{T\times d_k},\qquad V\in\mathbb{R}^{T\times d_v}
\tag{eq IV.7.10}
$$

The learned matrices are parameters. The resulting $Q$, $K$, and $V$ are activations computed for the current input.

The three projections create three views of the same current token representations:

```text
Q: receiving / scoring view
K: matching / being-scored view
V: content view
```

The names are convenient, but the math is simpler:

```text
Q and K compute relationship strength.
V carries the content that will be mixed.
```

### 5. Query-Key Scores

For one receiving position $i$, the model uses its Query vector $q_i$ and compares it with every Key vector $k_j$.

The raw compatibility score is a dot product:

$$
q_i^{T}k_j
\tag{eq IV.7.11}
$$

If $q_i$ and $k_j$ align strongly in the learned scoring space, the score is high. If they align weakly, the score is lower.

For all positions at once, the score matrix is:

$$
S=QK^{T}
\tag{eq IV.7.12}
$$

Shape:

```text
Q:    [T,d_k]
K^T:  [d_k,T]
S:    [T,T]
```

The row $S_{i,:}$ contains the raw scores from receiving position $i$ to all source positions $j$.

With scaling:

$$
S_{\mathrm{attn}}=\frac{QK^{T}}{\sqrt{d_k}}
\tag{eq IV.7.13}
$$

The division by $\sqrt{d_k}$ prevents dot products from becoming too large as the dimension grows. Without scaling, softmax can become too sharp too early, which can make optimization less stable.

### 6. From Scores to Routing Weights

Scores are not yet weights. They can be negative, positive, large, or small.

First compute the attention score matrix:

$$
S_{\mathrm{attn}}=\frac{QK^{T}}{\sqrt{d_k}}
\tag{eq IV.7.14}
$$

Then apply softmax row by row:

$$
A_{i,:}=\operatorname{softmax}\left(S_{\mathrm{attn},i,:}\right)
\tag{eq IV.7.15}
$$

Equivalently, in compact form:

$$
A=\operatorname{softmax}\left(\frac{QK^{T}}{\sqrt{d_k}}\right)
\tag{eq IV.7.16}
$$

The row-wise form is better pedagogically because it makes clear that each token position gets one distribution over source positions.

Softmax is applied row by row. Each row sums to 1.

So:

```text
S[i,j] = raw compatibility between position i and position j
A[i,j] = normalized routing weight from position j into position i
```

This is where the relationship matrix appears.

### 7. Mixing the Values

Once the model has routing weights, it mixes the Value vectors:

$$
Z=AV
\tag{eq IV.7.17}
$$

Shape:

```text
A: [T,T]
V: [T,d_v]
Z: [T,d_v]
```

For one receiving position:

$$
z_i=\sum_{j=1}^{T}A_{i,j}v_j
\tag{eq IV.7.18}
$$

The output $z_i$ is a weighted mixture of projected content vectors. This is how information from other positions enters the representation at position $i$.

### 8. The Full Primitive Equation

Putting the pieces together:

$$
Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V
\tag{eq IV.7.19}
$$

$$
A=\operatorname{softmax}\left(\frac{QK^{T}}{\sqrt{d_k}}\right)
\tag{eq IV.7.20}
$$

$$
Z=AV
\tag{eq IV.7.21}
$$

This equation exposes the full primitive:

```text
current representations X
=> scoring projections XW_Q and XW_K
=> pairwise compatibility matrix
=> normalized routing matrix
=> content projection XW_V
=> routed output Z
```

QKV attention is a learned way to compute a routing matrix and use that matrix to mix projected content.

### 9. Illustration

![Query-Key-Value attention routing](./assets/images/transformer_qkv.webp)
*Figure IV.7: Query-Key-Value projections, attention scoring, and routed value mixing.*

### 10. Where Masking Enters

The formula above is unmasked.

Decoder-only Transformers need causal visibility. A position may use itself and earlier positions, but not future positions.

Masking modifies the score matrix before softmax:

$$
S_{\mathrm{masked}}=\frac{QK^{T}}{\sqrt{d_k}}+M
\tag{eq IV.7.22}
$$

$$
A=\operatorname{softmax}\left(S_{\mathrm{masked}}\right)
\tag{eq IV.7.23}
$$

where $M$ assigns a large negative value to forbidden future positions.

Then:

$$
Z=AV
\tag{eq IV.7.24}
$$

Masking does not change the meaning of Q, K, or V. It changes which score entries are allowed to become nonzero routing weights.

### 11. Learned Weights vs Computed Activations

The learned parameters are:

```text
W_Q, W_K, W_V
```

The computed activations are:

```text
Q, K, V, S_attn, A, Z
```

The learned matrices persist after training. The activations exist only for the current forward pass.

This distinction prevents a common error:

```text
W_K is learned.
K is computed.
KV cache stores computed K and V activations, not learned memory.
```

### 12. Tensor View With Batch

With batching, the input is:

```text
X: [B,T,d_model]
```

For one head:

```text
Q: [B,T,d_k]
K: [B,T,d_k]
V: [B,T,d_v]
```

The attention scores are:

```text
S_attn: [B,T,T]
```

The weights are:

```text
A: [B,T,T]
```

The output is:

```text
Z: [B,T,d_v]
```

Multi-head attention repeats this computation in several learned subspaces and then projects the concatenated result back to `d_model`.

### 13. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Literal Q/K/V interpretation | Query and Key are treated as human questions and dictionary keys | The simple scoring mechanism becomes mystified |
| Confusing $V$ with raw embeddings | Values are assumed to be unchanged token embeddings | The reader misses that $V=XW_V$ is a learned projection of current representations |
| Bad routing weights | Q/K projections produce weak compatibility scores | Relevant tokens fail to influence the representation |
| Overinterpreting attention weights | Attention weights are treated as full explanations | Routing weight is mistaken for causal interpretability |
| Missing mask | Future positions are allowed in decoder-only training | The model can leak answers from future tokens |

### 14. Key Takeaways

* The primitive object of attention is a routing matrix $A$.
* Q and K are learned projections used to compute compatibility scores.
* V is a learned content projection of the current representation, not the original embedding matrix.
* The core computation is: compute $Q=XW_Q$, $K=XW_K$, $V=XW_V$, compute $A=\operatorname{softmax}(QK^{T}/\sqrt{d_k})$, then compute $Z=AV$.
* Query, Key, and Value are useful names for scoring and content roles, they are not literal semantic objects.

## Chapter IV.8: Causal Self-Attention and Attention Masking

### 1. The Problem

Chapter IV.7 explained how QKV attention computes a routing matrix and uses it to mix Value vectors. In unmasked self-attention, every token position can attend to every other position inside the context window.

That is not allowed for decoder-only language modeling.

At position `t`, the model must predict the next token using only tokens up to `t`. It must not use future tokens, because future tokens are the targets.

The problem is:

```text
How can a Transformer compute a full window with matrix operations
while preventing each position from seeing future tokens?
```

The answer is causal masking.

### 2. Core Concept

Causal self-attention is self-attention with a left-to-right visibility rule.

A position may attend to:

```text
itself
+ previous positions
```

It may not attend to:

```text
future positions
```

For a five-token window:

```text
t1 t2 t3 t4 t5
```

allowed visibility is:

```text
position 1: t1
position 2: t1, t2
position 3: t1, t2, t3
position 4: t1, t2, t3, t4
position 5: t1, t2, t3, t4, t5
```

The model still computes over the full window. The mask controls which score entries are allowed to become attention weights.

### 3. Where the Mask Acts

Attention scores are computed as:

$$
S_{\mathrm{attn}}=\frac{QK^{T}}{\sqrt{d_k}}
\tag{eq IV.8.1}
$$

The causal mask $M$ is added before softmax:

$$
A=\operatorname{softmax}\left(S_{\mathrm{attn}}+M\right)
\tag{eq IV.8.2}
$$

Equivalently:

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^{T}}{\sqrt{d_k}}+M\right)V
\tag{eq IV.8.3}
$$

Then attention output is:

$$
Z=AV
\tag{eq IV.8.4}
$$

The mask does not remove tokens from the tensor. It changes score values so that forbidden future positions receive zero attention weight after softmax.

### 4. The Mask Matrix

For `T = 5`, the causal mask has this conceptual form:

```text
          key positions
          1    2    3    4    5
query 1   0   -∞   -∞   -∞   -∞
query 2   0    0   -∞   -∞   -∞
query 3   0    0    0   -∞   -∞
query 4   0    0    0    0   -∞
query 5   0    0    0    0    0
```

Allowed positions receive `0`, so their scores are unchanged. Future positions receive a very large negative value, conceptually `-∞`.

Element-wise, for query position $i$ and key position $j$:

$$
M_{i,j}=\begin{cases}0 & \text{if } j\le i\\ -\infty & \text{if } j>i\end{cases}
\tag{eq IV.8.5}
$$

Since:

```text
exp(-∞) = 0
```

future positions receive zero weight after softmax.

The precise chain is:

```text
future scores -> -∞
future softmax weights -> 0
future Values -> no contribution
```

### 5. Why Causal Masking Makes Parallel Full-Window Training Valid

Causal masking does not create parallelism by itself.

Parallelism comes from computing tensor operations over the whole window, such as:

```text
QK^T: [T,T]
```

The mask makes that full-window computation valid for autoregressive training.

During training, the input and target are shifted:

```text
input:  [t1, t2, t3, t4]
target: [t2, t3, t4, t5]
```

At position 2, the model must predict `t3`. But `t3` may already appear at input position 3. Without masking, position 2 could attend to position 3 and see the answer.

Causal masking prevents this. It lets the model compute many positions in one forward pass while preserving the rule:

```text
prediction at position t may use only tokens <= t
```

So the correct statement is:

```text
matrix operations give parallel full-window computation;
causal masking prevents future-token leakage;
together they allow valid parallel autoregressive training.
```

### 6. Training vs Inference

During training, future tokens exist inside the training window, but earlier positions are forbidden from attending to them.

During inference, future generated tokens do not exist yet. The model only has the prompt and tokens already generated.

The same causal rule applies in both cases:

```text
use past and present
never use future
```

This alignment is one reason decoder-only Transformers can be trained efficiently on full windows and then used for step-by-step generation.

### 7. Tensor View

For one attention head:

```text
Q: [B,T,d_k]
K: [B,T,d_k]
V: [B,T,d_v]
```

Scores:

```text
S_attn: [B,T,T]
```

The causal mask has shape `[T,T]` and is broadcast across batch and heads.

After masking and softmax:

```text
A: [B,T,T]
```

Then:

```text
Z = A V
Z: [B,T,d_v]
```

With multi-head attention:

```text
A: [B,H,T,T]
```

Every head obeys the same visibility rule, but each head learns its own routing pattern.

### 8. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| No causal mask during training | Earlier positions can attend to future target tokens | The objective is corrupted by answer leakage |
| Mask applied after softmax | Future positions may still affect normalization | Future information may leak through weights |
| Confusing mask with deletion | Future tokens are thought to be removed from the tensor | The reader misses that masking controls scores, not input presence |
| Overclaiming parallelism | Masking is said to create parallelism | The true source of parallelism, matrix computation, is obscured |

### 9. Key Takeaways

* Causal self-attention restricts each position to itself and previous positions.
* The causal mask is added to attention scores before softmax.
* Future positions receive a large negative score, so their softmax weight becomes zero.
* Causal masking does not create parallelism, it makes full-window parallel computation valid for autoregressive training.
* Training has future tokens in the window but masks them, inference has no future generated tokens yet.

## Chapter IV.9: Multi-Head Attention

### 1. The Problem

Chapter IV.7 explained one attention computation: Queries match Keys to decide how Values are mixed. Chapter IV.8 added causal masking, which prevents decoder-only models from using future tokens.

But one attention head gives only one routing pattern.

Language often requires several relationships at the same time. A token may need nearby syntax, long-range reference, punctuation structure, code indentation, dialogue boundaries, and semantic context. One attention pattern is too limited.

Multi-head attention solves this by letting the same model learn several attention-routing patterns in parallel.

### 2. Core Concept

Multi-head attention gives the model several learned ways to route information.

All heads belong to the same model. They receive token representations from the same global representation space, are trained by the same loss, and their parameters are updated together. But inside the multi-head self-attention layer, each head has its own learned projections. This lets the same model learn several routing geometries at once.

So the idea is not “several separate models.” It is one model with several internal attention heads.

> one Transformer model → one shared representation space → several attention heads → several learned routing patterns

This principle will appear again. A dense FFN layer applies the same learned transformation to every token position. Chapter IV.10 generalizes this token-wise role with MoE, where a router selects among independently parameterized expert FFNs for each token. Later, multimodal models will also project different input types-text, image, audio-into spaces that the same Transformer-style machinery can process.

The general pattern is:

```text
same model
+
shared learned geometry
+
different internal projections
=
multiple useful views of the data
```

### 3. Multi-Head Attention as a Layer

Using the strict terminology of this guide, **multi-head self-attention** is a layer inside a Transformer block.

Attention heads are components inside that layer.

```text
Transformer block
└── multi-head self-attention layer
    ├── attention head 1
    ├── attention head 2
    ├── ...
    └── attention head H
```

A head is not a layer. A head is one internal attention component. The full layer is the collection of heads plus the output projection that recombines them.

### 4. One Attention Head

Let the input to the multi-head self-attention layer be:

```text
X: [T, d_model]
```

Here, `d_model` is the width of the model representation. It is the number of features in each token vector flowing through the Transformer block.

For example, if `d_model = 4096`, each token position is represented by 4096 values at that point in the model.

A head does not usually use all `d_model` dimensions directly as one large attention space. Instead, the attention layer splits the model width across several heads.

If the model has `H` heads, each head often uses a smaller dimension:

```text
d_head = d_model / H
```

Here, `d_head` is the feature width used inside one attention head.

For head `h`, the model learns its own projection matrices:

```text
W_Q^(h): [d_model, d_head]
W_K^(h): [d_model, d_head]
W_V^(h): [d_model, d_head]
```

These projections take the same input `X` and produce head-specific Queries, Keys, and Values:

```text
Q^(h) = XW_Q^(h)
K^(h) = XW_K^(h)
V^(h) = XW_V^(h)
```

The head then computes scaled dot-product attention:

```text
head_h = Attention(Q^(h), K^(h), V^(h))
```

For decoder-only models, the causal mask is applied inside this attention computation before softmax. Each head has its own attention scores and learned routing pattern, but the same left-to-right visibility rule.

The output of one head has shape:

```text
head_h: [T, d_head]
```

### 5. Several Heads in Parallel

If the layer has `H` heads, it computes all heads in parallel.

```text
head_1
head_2
...
head_H
```

Each head returns `[T, d_head]`. These outputs are concatenated along the feature dimension.

```text
Concat(head_1, head_2, ..., head_H)
```

If `d_model = H × d_head`, then concatenation returns the original model width:

```text
[T, d_head] × H
=
[T, d_model]
```

The layer then applies the output projection:

```text
Y = Concat(head_1, ..., head_H) W_O
```

where:

```text
W_O: [d_model, d_model]
```

The output projection is important. Concatenation only places head outputs side by side. `W_O` learns how to mix information from the heads into one unified token representation.

### 6. Full Multi-Head Formula

The complete multi-head attention layer can be summarized as:

```text
head_h = Attention(Q^(h), K^(h), V^(h))

MultiHead(X) = Concat(head_1, ..., head_H) W_O
```

The flow is:

```text
project into heads
↓
compute attention in parallel
↓
concatenate head outputs
↓
project back to d_model
```

The layer preserves the model shape:

```text
[B, T, d_model]
→ multi-head self-attention layer
→ [B, T, d_model]
```

The shape stays the same, but the representations now contain information gathered through multiple learned routing patterns.

### 7. Shape Tracking Across Heads

For one sequence, let:

$$
X\in\mathbb{R}^{T\times d_{\mathrm{model}}}
\tag{eq IV.9.1}
$$

For each head $h\in\{1,\dots,H\}$:

$$
Q^{(h)}=XW_Q^{(h)}\in\mathbb{R}^{T\times d_k}
\tag{eq IV.9.2}
$$

$$
K^{(h)}=XW_K^{(h)}\in\mathbb{R}^{T\times d_k}
\tag{eq IV.9.3}
$$

$$
V^{(h)}=XW_V^{(h)}\in\mathbb{R}^{T\times d_v}
\tag{eq IV.9.4}
$$

The head output is:

$$
\mathrm{head}_h\in\mathbb{R}^{T\times d_v}
\tag{eq IV.9.5}
$$

If $d_v=d_{\mathrm{head}}$ and $H d_{\mathrm{head}}=d_{\mathrm{model}}$, concatenation gives:

$$
[\mathrm{head}_1;\dots;\mathrm{head}_H]\in\mathbb{R}^{T\times H d_{\mathrm{head}}}
\tag{eq IV.9.6}
$$

The output projection maps it back to the residual space:

$$
W_O\in\mathbb{R}^{H d_{\mathrm{head}}\times d_{\mathrm{model}}}
\tag{eq IV.9.7}
$$

$$
\mathrm{MHA}(X)=[\mathrm{head}_1;\dots;\mathrm{head}_H]W_O\in\mathbb{R}^{T\times d_{\mathrm{model}}}
\tag{eq IV.9.8}
$$

This is the shape reason multi-head attention can sit inside a residual Transformer block.

### 8. Why Multiple Heads Help

Each head works in a different learned subspace of the same model representation.

One head may learn local dependencies. Another may track long-range references. Another may attend to punctuation or structural separators. Another may focus on code brackets, indentation, or repeated identifiers.

These interpretations are useful as intuition, but they should not be taken too literally. Heads do not always have clean human-readable roles. Their behavior is learned and distributed.

The practical role is clear: several heads allow the same model to route information in several ways at once.

> one head:
> one attention pattern
>
> many heads:
> many attention patterns in parallel

### 9. Why Heads Are Smaller

Multi-head attention wants several routing geometries under a fixed model-width budget.

The external representation width is `d_model`. The next Transformer block expects the output to have the same width. So the attention layer must return to:

```text
[T,d_model]
```

There are several possible designs:

| Design | Problem |
|---|---|
| One full-width head | Only one routing geometry. |
| `H` full-width heads + concatenation | Output width becomes `H × d_model`, increasing width and cost. |
| `H` full-width heads + averaging | Distinct head information is collapsed too early. |
| `H` smaller heads + concat + `W_O` | Multiple routing geometries under a fixed external width. |

Standard multi-head attention uses the last design. It splits the model width into smaller head spaces:

```text
d_head = d_model / H
```

Example:

```text
d_model = 768
H = 12
d_head = 64
```

Each head learns attention in a 64-dimensional subspace. The 12 head outputs are concatenated:

```text
12 heads × 64 features = 768 features
```

Then the output projection `W_O` learns how to recombine the head outputs into one unified token representation.

So the reason for smaller heads is not arbitrary. It preserves a fixed external width while giving the layer multiple internal routing views.

```text
split width
=> compute several routing patterns
=> concatenate
=> project back to d_model
```

### 10. Learned Weights vs Computed Activations

As before, we must separate learned parameters from activations.

`Q`, `K`, `V`, attention scores, attention weights, and head outputs are computed during the forward pass. They are not stored learned weights.

The learned weights of a standard multi-head attention layer are:

```text
W_Q
W_K
W_V
W_O
```

Conceptually, each head has separate `W_Q^(h)`, `W_K^(h)`, and `W_V^(h)`. In implementation, these are usually packed into larger matrices.

Conceptual view:

```text
head 1: W_Q^(1), W_K^(1), W_V^(1)
head 2: W_Q^(2), W_K^(2), W_V^(2)
...
head H: W_Q^(H), W_K^(H), W_V^(H)
```

Implementation view:

```text
W_Q: [d_model, H × d_head]
W_K: [d_model, H × d_head]
W_V: [d_model, H × d_head]
```

When `H × d_head = d_model`, these are often shaped:

```text
W_Q: [d_model, d_model]
W_K: [d_model, d_model]
W_V: [d_model, d_model]
W_O: [d_model, d_model]
```

Some implementations pack `W_Q`, `W_K`, and `W_V` into one larger matrix, but the mathematical meaning is the same.

### 11. Causal Masking in Multi-Head Attention

In decoder-only Transformers, every head obeys the same causal visibility rule.

Each head computes its own attention scores, but before softmax, the same causal mask is applied. Future positions receive zero attention weight after softmax.

So:

> different heads:
> different learned routing patterns
>
> same causal mask:
> same left-to-right visibility rule

Each head can learn a different way to use past context, but no head can use future context.

### 12. MHA, MQA, GQA, and the KV Cache

Standard multi-head attention gives each head its own Queries, Keys, and Values. This is **MHA**, or multi-head attention.

During inference, decoder-only models generate one token at a time. For each new token, the model needs to attend to previous tokens. Recomputing all previous Keys and Values at every step would be wasteful. So implementations store the past Keys and Values in a **KV cache**.

The KV cache contains the computed Key and Value activations for previous tokens, for each Transformer block and attention head or key/value group. It is usually stored in GPU memory during fast inference. If GPU memory is limited, systems may offload some cache to CPU RAM or use memory-management tricks, but this is slower.

The cache matters because its size grows with:

```text
number of Transformer blocks
× context length
× number of key/value heads
× head dimension
```

That is why reducing the number of Key/Value heads can make inference faster and cheaper.

**MQA**, or multi-query attention, keeps many Query heads but shares one set of Keys and Values across all heads.

**GQA**, or grouped-query attention, is a compromise. Query heads are divided into groups, and each group shares a Key/Value set.

The difference is:

```text
MHA:
many Q heads, many K heads, many V heads

MQA:
many Q heads, one shared K, one shared V

GQA:
many Q heads, grouped shared K/V
```

Many modern decoder models use GQA because it reduces KV-cache cost while preserving more expressiveness than full MQA. Some architectures use MQA-style attention. The key point for this guide is not the model-by-model inventory, it is the trade-off between attention expressiveness and KV-cache cost.

All three preserve the same principle:

> Queries match Keys to mix Values.

They differ in how many Key/Value projections are computed and cached.

### 13. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Redundant heads | Several heads learn similar routing patterns | Extra head capacity is not used effectively |
| Uneven head utilization | Some heads contribute little useful signal | The layer has nominal capacity that is not fully active |
| Overinterpreting heads | A head is assigned a clean human role too quickly | Distributed computation is mistaken for a simple explanation |
| KV-cache memory bottleneck | Cached Keys and Values grow with layers, context length, and K/V heads | Long-context inference becomes memory-heavy |
| Quadratic attention cost | Each head compares token positions with token positions | Long windows remain expensive even with multiple heads |

### 14. Key Takeaways

* Multi-head attention runs several attention heads in parallel.
* It is one model, not several models.
* Heads share the same input representation space and training objective, but each head has its own learned projections.
* `d_model` is the full token feature width inside the Transformer.
* Usually `d_model = H × d_head`, so the model width is split across heads and rebuilt after concatenation.

## Chapter IV.10: Feed-Forward Networks (FFN)

### 1. The Problem

Multi-head attention lets token positions exchange information. After attention, each position may contain information routed from other positions in the context window.

But routing information is not enough.

Once information has arrived inside a token representation, the model must transform it. It must create nonlinear feature combinations, suppress irrelevant components, amplify useful ones, and reshape the representation so it becomes more useful for later blocks and final prediction.

That is the role of the **FFN layer**.

The block alternates two different functions:

```text
attention:
relationship / routing between token positions

FFN:
nonlinear feature transformation inside each token state
```

### 2. Core Concept

**FFN** means **feed-forward network**. In Transformer literature, it is often also called an **MLP**. In this guide, we use the stricter term **FFN**.

A dense FFN is the familiar neural-network transformation from Part II, applied independently at every token position with shared weights. Later in this chapter, MoE preserves the same token-wise role while making the active FFN parameters conditional on the token representation.

For each token position, the FFN asks:

```text
Given the information now inside this token representation,
what internal features should be built next?
```

Attention changes a token state by importing information from other positions. The FFN changes a token state by applying a learned nonlinear transformation to the information already inside it.

So the primitive distinction is:

```text
attention = where to get information from
FFN = how to transform the information now inside the token state
```

Meaning-like structure is distributed across the whole architecture. But within the block, attention is specialized for relationship/routing, and the FFN is specialized for feature-space transformation.

### 3. Illustration

![Transformer feed-forward network](./assets/images/transformer_ffn.webp)
*Figure IV.10: Dense position-wise feed-forward transformation inside a Transformer block.*

The dense FFN shown here is applied independently to each token position using the same learned weights. It expands each token representation from `d_model` to `d_ff`, applies a nonlinearity or gate, then projects it back to `d_model`.

Unlike attention, the FFN does not mix information between token positions.

### 4. Standard FFN Structure

For one token representation $x\in\mathbb{R}^{d_{\mathrm{model}}}$, a classic Transformer FFN is:

$$
\mathrm{FFN}(x)=W_2\phi(W_1x+b_1)+b_2
\tag{eq IV.10.1}
$$

where:

| Object | Meaning |
|---|---|
| $W_1$ | learned expansion matrix |
| $\phi$ | nonlinear activation |
| $W_2$ | learned projection back to model width |

The flow is:

```text
d_model
=> linear expansion
=> d_ff
=> nonlinearity
=> linear projection
=> d_model
```

The nonlinearity is essential. Without it, two linear transformations would collapse into one linear transformation. The FFN would lose much of its feature-building power.

### 5. Expansion and Projection Back

Usually:

```text
d_ff > d_model
```

In many classic Transformer designs, `d_ff` is around four times `d_model`.

For the full tensor:

```text
[B,T,d_model]
=> [B,T,d_ff]
=> [B,T,d_model]
```

The temporary expansion gives the model more coordinates in which to build feature interactions. The projection back to `d_model` restores the stable external shape needed by the next block.

This is another example of internal expansion with external shape preservation.

### 6. Why FFN Does Not Mix Tokens

FFN transformations are token-wise. For token position `i`, the transformation acts on the vector at position `i` and does not directly read position `j`.

In a dense FFN, every position uses the same learned FFN weights. In an MoE FFN, the router uses the current token representation to select which expert weights become active for that token. Neither mechanism directly mixes information between token positions.

That does not mean the FFN ignores context. The input vector at position `i` has already been enriched by attention. Context has been routed into the token state before the FFN or selected experts act.

The sequence is:

```text
attention:
import relevant information from other positions

FFN:
transform the enriched token state internally
```

This separation is one reason the Transformer block is clean. Communication and token-wise transformation are different operations.

### 7. Learned Weights and Parameter Scale

A classic FFN has learned matrices:

$$
W_1\in\mathbb{R}^{d_{\mathrm{model}}\times d_{\mathrm{ff}}}
\tag{eq IV.10.2}
$$

$$
W_2\in\mathbb{R}^{d_{\mathrm{ff}}\times d_{\mathrm{model}}}
\tag{eq IV.10.3}
$$

If:

```text
d_ff = 4 × d_model
```

then the two matrices contain approximately:

```text
8 × d_model^2 parameters
```

This is often a large fraction of a Transformer block's parameters.

Attention is expensive because it compares token positions. Its cost depends strongly on `T`.

The FFN is expensive because it expands the feature dimension. Its cost depends strongly on `d_ff`.

```text
attention cost:
token-to-token routing

FFN cost:
feature-space transformation
```

### 8. Activation Functions

The activation gives the FFN nonlinear behavior.

ReLU keeps positive values and zeros negative values. GELU is smoother. SwiGLU and related variants add gating.

The exact activation varies across architectures, but the primitive need is stable:

```text
linear expansion alone is not enough;
the FFN needs nonlinear feature construction.
```

### 9. Gated FFN Variants

Many modern LLMs use gated FFNs.

A simplified gated form is:

$$
g=\sigma(W_{\mathrm{gate}}x)
\tag{eq IV.10.4}
$$

$$
u=W_{\mathrm{up}}x
\tag{eq IV.10.5}
$$

$$
\mathrm{FFN}(x)=W_{\mathrm{down}}(g\odot u)
\tag{eq IV.10.6}
$$

where $\odot$ is element-wise multiplication.

The two internal streams have different roles:

```text
W_up x:
candidate features

sigma(W_gate x):
feature gate
```

The gate lets the model control which expanded features pass forward for this token state.

This is useful because not every feature should matter in every context. A gated FFN gives the model a conditional feature-selection mechanism inside the token-wise transformation.

The common implementation names are:

```text
gate_proj
up_proj
down_proj
```

A classic FFN uses two main matrices:

```text
W_1, W_2
```

A gated FFN often uses three:

```text
W_gate, W_up, W_down
```

Both are still FFN layers. Both expand, apply nonlinearity or gating, and project back.

### 10. Tensor View

Input:

```text
X: [B,T,d_model]
```

Classic FFN:

$$
H=\phi(XW_1+b_1)
\tag{eq IV.10.7}
$$

$$
Y=HW_2+b_2
\tag{eq IV.10.8}
$$

Shapes:

```text
X: [B,T,d_model]
W_1: [d_model,d_ff]
H: [B,T,d_ff]
W_2: [d_ff,d_model]
Y: [B,T,d_model]
```

This dense FFN acts on the last dimension and applies the same learned transformation to every batch item and token position.

### 11. Mixture-of-Experts: Routing Among FFNs

A dense FFN applies the same learned transformation to every token position. The token representations differ, but the FFN parameters are shared.

This creates a direct relation between capacity and computation: adding more dense FFN parameters normally means that every token must execute more parameters.

A mixture-of-experts (MoE) layer changes that relation.

Instead of one FFN, the layer contains $N_{\mathrm{exp}}$ independently parameterized FFN experts and a learned router. For each token representation, the router selects only a small subset of experts. The selected experts transform the token, and their outputs are combined.

```text
dense FFN:

token representation
=> one shared FFN
=> transformed representation


MoE FFN:

token representation
=> router
=> selected expert FFNs
=> weighted combination
=> transformed representation
```

The experts are not separate language models. They are internal token-wise transformations inside one Transformer.

#### Router

Let

$$
x\in\mathbb{R}^{d_{\mathrm{model}}}
\tag{eq IV.10.9}
$$

be one token representation entering the MoE sublayer.

Suppose the layer contains $N_{\mathrm{exp}}$ experts. A learned router projects the token representation into one routing logit per expert:

$$
a(x)=W_{\mathrm{router}}x+b_{\mathrm{router}}
\in\mathbb{R}^{N_{\mathrm{exp}}}
\tag{eq IV.10.10}
$$

where

$$
W_{\mathrm{router}}\in\mathbb{R}^{N_{\mathrm{exp}}\times d_{\mathrm{model}}}.
\tag{eq IV.10.11}
$$

One simple routing form uses softmax to convert these logits into routing probabilities:

$$
p_e(x)
=
\frac{\exp(a_e(x))}
{\sum_{j=1}^{N_{\mathrm{exp}}}\exp(a_j(x))}
\tag{eq IV.10.12}
$$

for expert $e$. Exact router normalization and expert-selection rules vary across architectures; this chapter uses a simple top-$k$ softmax form to expose the mechanism.

The router therefore computes:

```text
current token representation
=> expert scores
=> expert probabilities
```

The probabilities depend on the current token state. Two tokens passing through the same MoE layer may therefore select different experts.

#### Sparse Expert Selection

Executing every expert would remove most of the computational advantage. Sparse MoE therefore keeps only the highest-scoring $k$ experts:

$$
\mathcal{S}_k(x)
=
\operatorname{TopK}(p(x),k)
\tag{eq IV.10.13}
$$

where $\mathcal{S}_k(x)$ is the selected expert set for token representation $x$.

For example:

```text
8 available experts
top-k = 2

token A => experts {2,7}
token B => experts {1,5}
token C => experts {2,5}
```

The experts exist simultaneously in the learned model, but only the selected subset processes a particular token.

#### Expert Transformation

Each expert is typically an independently parameterized FFN. For a gated expert:

$$
\mathrm{FFN}_e(x)
=
W_{\mathrm{down}}^{(e)}
\left[
\sigma\left(W_{\mathrm{gate}}^{(e)}x\right)
\odot
W_{\mathrm{up}}^{(e)}x
\right]
\tag{eq IV.10.14}
$$

Each expert has its own learned matrices.

The experts therefore share the same architectural role but not the same parameters:

```text
same FFN structure
+ different learned weights
```

This is similar to the way different Transformer blocks repeat the same architectural pattern while learning different parameters.

#### Combining Selected Experts

Let $\alpha_e(x)$ be the normalized routing weight assigned to selected expert $e$. One simple form is:

$$
\alpha_e(x)
=
\frac{p_e(x)}
{\sum_{j\in\mathcal{S}_k(x)}p_j(x)},
\qquad
e\in\mathcal{S}_k(x).
\tag{eq IV.10.15}
$$

The MoE output is then:

$$
\operatorname{MoE}(x)
=
\sum_{e\in\mathcal{S}_k(x)}
\alpha_e(x)\mathrm{FFN}_e(x).
\tag{eq IV.10.16}
$$

The result returns to the same external width:

$$
\operatorname{MoE}(x)
\in
\mathbb{R}^{d_{\mathrm{model}}}.
\tag{eq IV.10.17}
$$

For a full sequence tensor:

```text
[B,T,d_model]
=> route each token
=> selected expert transformations
=> combine expert outputs
=> [B,T,d_model]
```

MoE therefore changes which parameters perform the token-wise transformation, not the external interface of the Transformer block.

#### Dense FFN vs MoE FFN

The architectural distinction is:

```text
dense:

every token
=> same FFN parameters
=> all dense FFN parameters active


MoE:

every token
=> learned router
=> small subset of expert FFNs
=> only selected expert parameters active
```

If the layer contains many experts but activates only a few for each token, total learned capacity can be much larger than the parameters used for one token:

$$
N_{\theta,\mathrm{active}}
\ll
N_{\theta,\mathrm{total}}
\tag{eq IV.10.18}
$$

This is the central reason sparse MoE is useful.

It separates two quantities that are nearly coupled in a dense FFN:

```text
total stored parameter capacity

from

parameter computation activated for one token
```

More experts can increase total model capacity without requiring every token to execute every expert.

That advantage is not free. All experts still belong to the model and must be stored and trained. Tokens must be routed to experts, expert utilization can become unbalanced, and distributing experts across devices introduces communication constraints. Those training and serving consequences belong to Part V.

The architectural point needed here is simpler:

```text
attention:
routes information between token positions

dense FFN:
transforms each token through one shared parameterized function

MoE FFN:
routes each token among several parameterized transformation functions
and executes only a selected subset
```

Attention routing and expert routing therefore solve different problems. Attention chooses which token information should influence a representation. The MoE router chooses which FFN parameters should transform that representation.

### 12. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| No nonlinearity | Two linear maps collapse into one linear map | The FFN loses feature-building power |
| Too small `d_ff` | Limited internal feature capacity | Token-wise transformation is weak |
| Overinterpreting FFN as “meaning module” | Meaning is assigned only to FFN | The distributed role of attention, embeddings, and all blocks is missed |
| Confusing FFN with token mixing | FFN is assumed to read other positions directly | The attention/FFN role split becomes unclear |
| Gating explained only as formula | The reader sees mechanism but not purpose | Conditional feature selection is missed |
| MoE treated as an ensemble of complete models | Experts are interpreted as separate LLMs | The internal Transformer architecture is misunderstood |
| Expert routing confused with attention | Both mechanisms are described only as “routing” | Token-to-token information flow is confused with parameter selection |
| Total parameters treated as active parameters | Every stored expert is assumed to execute for every token | MoE capacity and compute are misinterpreted |

### 13. Key Takeaways

* The FFN is the token-wise nonlinear feature transformation layer inside a Transformer block.
* Attention routes information between positions, the FFN transforms information inside each position.
* A dense FFN applies the same learned weights independently at every token position; an MoE FFN conditionally selects expert parameters for each token.
* A classic FFN expands from `d_model` to `d_ff`, applies a nonlinearity, then projects back to `d_model`.
* The FFN often contains a large fraction of Transformer parameters.
* A dense FFN applies one shared transformation to every token; an MoE FFN uses a learned router to select among independently parameterized experts.
* Sparse MoE increases total parameter capacity while activating only a subset of expert parameters for each token.

## Chapter IV.11: Residual Connections and Normalization

### 1. The Problem

Chapters IV.9 and IV.10 explained the two main learned computation layers inside a Transformer block:

```text
multi-head self-attention:
tokens exchange information

token-wise transformation:
each token representation is transformed internally
through a dense FFN or routed MoE FFN
```

But stacking many such blocks creates a deep optimization problem.

As representations pass through many transformations, information can be distorted, activation scales can drift, and gradients can become unstable. A Transformer needs a way to stack many blocks while keeping information and learning signals flowing.

That is the role of residual connections and normalization.

### 2. Core Concept

A Transformer block does not replace a representation from scratch. It adds learned updates to an existing representation.

The residual idea is:

$$
\text{new representation}=\text{old representation}+\text{learned update}
\tag{eq IV.11.1}
$$

So a layer computes an update, not a full replacement.

For attention:

$$
Y=X+\mathrm{Attention}(X)
\tag{eq IV.11.2}
$$

For the token-wise transformation:

$$
Z=Y+\mathcal{F}(Y)
\tag{eq IV.11.3}
$$

where $\mathcal{F}$ may be a dense FFN or a routed MoE FFN.

In modern pre-norm form, normalization is applied before the learned update:

$$
Y=X+\mathrm{Attention}(\mathrm{Norm}(X))
\tag{eq IV.11.4}
$$

$$
Z=Y+\mathcal{F}(\mathrm{Norm}(Y))
\tag{eq IV.11.5}
$$

This gives two benefits:

```text
information can pass forward through the residual path
gradients can pass backward through a shorter identity-like path
```

Normalization then stabilizes activation scale.

### 3. Illustration

![Transformer residual and normalization](./assets/images/transformer_residual_norm.webp)
*Figure IV.11: Residual and normalization in a Transformer block.*

### 4. Why Residual Connections Help

Deep learning changes parameters by gradient signals. During backpropagation, every weight receives a gradient contribution through the computation graph.

In a very deep stack, these signals can shrink, explode, or become distorted as they pass through many transformations.

A residual path gives the gradient an easier route across layers. Because the output contains an added copy of the input, part of the derivative behaves like an identity path.

The intuition is:

```text
without residual:
gradient must pass through every transformation

with residual:
gradient also has a shorter additive path backward
```

Residual connections therefore help both forward information flow and backward gradient flow.

### 5. Residual Connections Are Not Layers

Using the strict terminology of this guide, a residual connection is not a layer.

It is a structural path around a layer.

```text
x
├──────────────┐
↓              │
layer          │
↓              │
update         │
↓              │
x + update
```

The learned layer computes the update. The residual path carries the original representation and adds it back.

### 6. Shape Preservation and Residual Addition

Residual addition requires equal shapes.

If the input has shape:

```text
X: [B,T,d_model]
```

then the attention update must also return:

```text
Attention(...): [B,T,d_model]
```

so that:

```text
X + Attention(...)
```

is valid.

The same is true for the token-wise transformation update.

This is one reason Transformer blocks preserve `[B,T,d_model]`. Internal operations may expand or split dimensions, but each sublayer must return to `d_model` before residual addition.

### 7. Normalization

Residual connections preserve flow, but they do not control activation scale.

As activations pass through many blocks, values can become too large, too small, or unstable. Normalization rescales token representations so later layers receive better-conditioned inputs.

Normalization operates inside each token vector, across the feature dimension. It does not mix token positions.

```text
[B,T,d_model]
=> normalization
=> [B,T,d_model]
```

The values change, the shape remains stable.

### 8. LayerNorm and RMSNorm

LayerNorm normalizes a token vector by subtracting its mean and dividing by its standard deviation, then applies learned scale and bias:

$$
\mathrm{LayerNorm}(x)=\gamma\frac{x-\mathrm{mean}(x)}{\sqrt{\mathrm{var}(x)+\epsilon}}+\beta
\tag{eq IV.11.6}
$$

where $\gamma$ and $\beta$ are learned vectors of shape `[d_model]`.

RMSNorm is simpler. It normalizes using the root mean square and usually uses a learned scale parameter $\gamma$:

$$
\mathrm{RMSNorm}(x)=\gamma\frac{x}{\mathrm{RMS}(x)}
\tag{eq IV.11.7}
$$

The important stabilization property is that normalization reduces sensitivity to the raw scale of the incoming vector. If the vector becomes larger, the denominator also becomes larger, so later layers receive a better-conditioned input.

Many modern LLMs use RMSNorm or related variants because they are simple and stable.

### 9. Pre-Norm and Post-Norm

The original Transformer used post-norm:

$$
Y=\mathrm{Norm}(X+\mathrm{Attention}(X))
\tag{eq IV.11.8}
$$

$$
Z=\mathrm{Norm}(Y+\mathcal{F}(Y))
\tag{eq IV.11.9}
$$

Many modern decoder-only LLMs use pre-norm:

$$
Y=X+\mathrm{Attention}(\mathrm{Norm}(X))
\tag{eq IV.11.10}
$$

$$
Z=Y+\mathcal{F}(\mathrm{Norm}(Y))
\tag{eq IV.11.11}
$$

Pre-norm often improves training stability for deep stacks because the learned layers receive normalized inputs and residual paths remain direct.

### 10. Learned Parameters Up to This Point

Ignoring biases and optional learned positional embeddings, one Transformer block contains:

```text
Attention:
W_Q, W_K, W_V, W_O

Token-wise transformation:
dense FFN:
W_1, W_2
or W_gate, W_up, W_down

MoE FFN:
W_router
+ independently parameterized expert FFNs

Normalization:
gamma, beta  (LayerNorm)
or gamma only (RMSNorm)
```

The learned parameters persist after training. Activations such as `X`, `Q`, `K`, `V`, scores, attention weights, router outputs, selected expert states, and FFN hidden states are temporary.

Residuals preserve flow, normalization stabilizes scale. They solve different problems and are used together.

### 11. The Limitation

We now understand the internal structure of a Transformer block:

```text
attention = token communication
token-wise transformation = dense FFN or routed MoE FFN
residual = information and gradient flow
normalization = activation stability
```

The next question is composition:

```text
How do these pieces form one complete decoder-only Transformer forward pass?
```

### 12. Key Takeaways

* Residual connections add learned updates to existing representations.
* Residual paths help preserve information and gradient flow.
* Residual addition requires equal shapes, which helps explain block-level shape preservation.
* Normalization stabilizes activation scale inside each token vector.
* Pre-norm is common in modern decoder-only LLMs.
* Residual and normalization structure is compatible with either a dense FFN or a routed MoE FFN as the token-wise transformation.

## Chapter IV.12: Complete Decoder-Only Transformer Block

### 1. The Problem

The previous chapters explained the pieces: input representations, self-attention, QKV projections, causal masking, multi-head attention, FFN layers, residual connections, and normalization.

The next problem is composition.

A decoder-only Transformer is not attention alone. It is a depth-wise sequence of blocks that preserves the sequence shape while enriching every token representation.

The token-wise transformation inside a block may be a dense FFN or, in a sparse MoE architecture, a routed mixture of expert FFNs. Both preserve the external block shape.

The question is:

```text
How do the pieces combine into one forward pass from token IDs to next-token distributions?
```

### 2. Input Tensor

Start with token IDs:

$$
I\in\{1,\dots,|\mathcal{V}|\}^{B\times T}
\tag{eq IV.12.1}
$$

Embedding lookup gives:

$$
X_{\mathrm{tok}}=E[I]\in\mathbb{R}^{B\times T\times d_{\mathrm{model}}}
\tag{eq IV.12.2}
$$

With additive positional information:

$$
X_0=X_{\mathrm{tok}}+P
\tag{eq IV.12.3}
$$

If RoPE or ALiBi is used, position may be injected inside attention rather than added directly. Either way, the representation entering the block stack is:

```text
X_0: [B,T,d_model]
```

### 3. Depth Sequence, Not Time Sequence

Transformer blocks are sequential in depth:

$$
X_0\to X_1\to X_2\to\cdots\to X_L
\tag{eq IV.12.4}
$$

Block `l` consumes the output of block `l-1`:

$$
X_r=\mathrm{Block}_r(X_{r-1})
\tag{eq IV.12.5}
$$

This is different from RNN sequence in time.

```text
RNN:
h_1 -> h_2 -> h_3 -> ... -> h_T
sequential across token positions

Transformer:
X_0 -> X_1 -> X_2 -> ... -> X_L
sequential across blocks in depth
```

Inside one Transformer block, token positions can be processed together with matrix operations. Across blocks, the computation is sequential because each block needs the previous block's output.

### 4. Repeated Structure, Different Weights

Transformer blocks repeat the same architecture pattern, but standard decoder-only Transformers do not share weights across blocks.

Block 1 has its own learned parameters:

```text
W_Q^(1), W_K^(1), W_V^(1), W_O^(1)
F^(1)
Norm^(1)
```

Block 2 has separate learned parameters:

```text
W_Q^(2), W_K^(2), W_V^(2), W_O^(2)
F^(2)
Norm^(2)
```

Here `F^(r)` denotes the block-specific token-wise transformation: a dense FFN or an MoE router plus its expert FFNs.

The repetition is structural, not parameter sharing.

```text
same design
+ different weights
+ sequential composition in depth
```

This lets each block learn a different stage of representation refinement.

### 5. One Pre-Norm Decoder Block

A simplified pre-norm block computes two residual updates.

Attention update:

$$
Y_r=X_{r-1}+\mathrm{MHA}_r(\mathrm{Norm}^{\mathrm{attn}}_r(X_{r-1}))
\tag{eq IV.12.6}
$$

Token-wise transformation update:

$$
X_r=Y_r+\mathcal{F}_r(\mathrm{Norm}^{\mathrm{ffn}}_r(Y_r))
\tag{eq IV.12.7}
$$

Here, $\mathrm{MHA}_r$ is the multi-head attention layer from Chapter IV.9, and $\mathcal{F}_r$ is the token-wise transformation from Chapter IV.10.

For a dense Transformer block:

```text
F_r = one shared FFN
```

For an MoE Transformer block:

```text
F_r = router
=> selected expert FFNs
=> weighted expert combination
```

In both cases:

```text
[B,T,d_model]
=> F_r
=> [B,T,d_model]
```

The architectural interface therefore remains unchanged even though the parameters activated inside the token-wise transformation differ.

Read the block as:

```text
input representation
=> normalize
=> compute attention update
=> add residual
=> normalize
=> compute dense FFN or routed MoE update
=> add residual
=> output representation
```

The block preserves shape:

```text
[B,T,d_model] => [B,T,d_model]
```

### 6. Attention Update Inside the Block

Using:

$$
\widetilde X=\mathrm{Norm}^{\mathrm{attn}}_r(X_{r-1})
\tag{eq IV.12.8}
$$

one attention head computes:

$$
Q=\widetilde X W_Q^{(r)},\qquad K=\widetilde X W_K^{(r)},\qquad V=\widetilde X W_V^{(r)}
\tag{eq IV.12.9}
$$

Then:

$$
A=\operatorname{softmax}\left(\frac{QK^{T}}{\sqrt{d_k}}+M\right)
\tag{eq IV.12.10}
$$

$$
Z=AV
\tag{eq IV.12.11}
$$

Multi-head attention runs several such heads, concatenates them, and projects back to `d_model`.

The attention update answers:

```text
which allowed positions should influence each token representation now?
```

### 7. Token-Wise Transformation Inside the Block

After attention, each token state contains information routed from allowed positions. The second sublayer transforms that enriched token state internally.

In a dense Transformer block, the transformation may use a classic FFN:

$$
\mathrm{FFN}(x)=W_2\phi(W_1x+b_1)+b_2
\tag{eq IV.12.12}
$$

or a gated variant:

$$
\mathrm{FFN}(x)=W_{\mathrm{down}}\left(\sigma(W_{\mathrm{gate}}x)\odot W_{\mathrm{up}}x\right)
\tag{eq IV.12.13}
$$

The same architectural position can instead contain an MoE transformation. As developed in Chapter IV.10, each token representation is sent through a learned router, only selected expert FFNs execute, and their outputs are combined:

```text
token state
=> router
=> selected expert FFNs
=> weighted combination
=> transformed token state
```

The distinction is:

```text
dense:
one shared FFN transforms every token

MoE:
the router selects which expert FFN parameters transform each token
```

Both transformations return to `d_model`, so residual addition and depth-wise stacking remain possible.

```text
dense FFN:
[B,T,d_model]
=> [B,T,d_model]

MoE FFN:
[B,T,d_model]
=> route tokens among experts
=> [B,T,d_model]
```

MoE therefore changes which parameters perform the token-wise transformation. It does not change the external interface of the Transformer block.

It also does not replace attention. Attention routes information between token positions. The MoE router selects which FFN parameters transform the resulting token representation.


### 8. Vocabulary Projection and Logits

After the final block:

$$
X_L\in\mathbb{R}^{B\times T\times d_{\mathrm{model}}}
\tag{eq IV.12.14}
$$

The model projects each final token representation into vocabulary logits:

$$
\mathrm{logits}=X_LW_{\mathrm{vocab}}+b_{\mathrm{vocab}}
\tag{eq IV.12.15}
$$

where:

$$
W_{\mathrm{vocab}}\in\mathbb{R}^{d_{\mathrm{model}}\times |\mathcal{V}|}
\tag{eq IV.12.16}
$$

The logits have shape:

```text
[B,T,|Vocab|]
```

At position `t`, softmax gives a full distribution:

$$
q_\theta(\cdot\mid i_{\le t})=\operatorname{softmax}(\mathrm{logits}_t)
\tag{eq IV.12.17}
$$

For one candidate token `j`:

$$
q_\theta(i_{t+1}=j\mid i_{\le t})=\left[\operatorname{softmax}(\mathrm{logits}_t)
\right]_j
\tag{eq IV.12.18}
$$

Softmax returns the whole distribution. The target-token probability is one component.

### 9. Complete Forward Flow

```text
I: [B,T]
=> embedding lookup
=> X_tok: [B,T,d_model]
=> add or inject position
=> X_0: [B,T,d_model]
=> Block 1
=> X_1: [B,T,d_model]
=> Block 2
=> X_2: [B,T,d_model]
=> ...
=> Block L
=> X_L: [B,T,d_model]
=> vocabulary projection
=> logits: [B,T,|Vocab|]
=> softmax
=> q_theta(. | allowed context) at each position
```

Inside each block, the attention path is followed by the token-wise transformation $\mathcal{F}_r$. That transformation may be a dense FFN or a routed MoE FFN. In both cases, the block returns `[B,T,d_model]`, so the same depth-wise composition continues.

All learned parameters belong to $\theta$: embeddings, attention projections, dense FFN matrices or MoE router and expert parameters, normalization parameters, and vocabulary projection. Activations such as $X$, $Q$, $K$, $V$, scores, attention weights, router outputs, intermediate expert states, FFN states, logits, and probabilities are temporary.


### 10. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Blocks treated as independent | Depth sequence is missed | The reader misunderstands why $X_{r-1}$ enters block $r$ |
| Weight sharing assumed | Repeated structure is mistaken for repeated parameters | Parameter organization is misunderstood |
| Missing position | Tokens have identity but no order signal | Sequence structure becomes hard to represent |
| Missing mask | Future tokens are visible during training | Next-token objective is corrupted |
| Weak attention routing | Q/K projections do not align useful positions | Relevant context fails to influence representations |
| Poor residual/norm design | Deep optimization becomes unstable | Training degrades or fails |
| Complete block assumed to require a dense FFN | The token-wise sublayer is treated as necessarily one shared FFN | MoE Transformer architectures are excluded from the reader's mental model |

### 11. Key Takeaways

* A decoder-only Transformer maps token IDs to next-token distributions.
* Transformer blocks are sequential in depth, not independent.
* Token positions are processed in parallel inside a block, blocks are composed one after another.
* Each block combines an attention update with a token-wise transformation update.
* The token-wise transformation may be a dense FFN or a routed MoE FFN.
* Dense and MoE blocks preserve the same `[B,T,d_model]` external interface, so the stack can continue unchanged.
* MoE changes which FFN parameters transform each token, not the role of attention or the external block shape.
* Softmax gives a full distribution, a target-token probability is one component.

## Chapter IV.13: Self-Supervised Training of Decoder-Only Transformers

### 1. The Problem

Chapter IV.12 assembled the decoder-only Transformer forward pass. But an architecture is not yet a learned language model.

At initialization, the embedding matrix, attention projections, dense FFN matrices or MoE router and expert parameters, normalization parameters, and vocabulary projection are just numerical values. Training must change them so that the model assigns higher probability to real next tokens.

The central question is:

```text
How does raw text create labels, how is cross-entropy loss computed, and how does that loss update the whole Transformer stack?
```

### 2. Self-Supervised Targets

Large language models do not need a human label for every token. The text itself provides the target.

Given a token stream:

```text
[t_1, t_2, t_3, t_4, t_5, t_6]
```

the training pipeline shifts it:

```text
input:  [t_1, t_2, t_3, t_4, t_5]
target: [t_2, t_3, t_4, t_5, t_6]
```

Each position becomes a prediction task:

```text
t_1 predicts t_2
t_2 predicts t_3
t_3 predicts t_4
...
```

The target is not manually annotated. It is the next token in the same sequence.

That is why this is self-supervised training.

### 3. Training Windows

For an input length `T`, the data pipeline usually needs `T+1` contiguous tokens:

```text
sample = [t_start, ..., t_{start+T}]
input  = [t_start, ..., t_{start+T-1}]
target = [t_{start+1}, ..., t_{start+T}]
```

For a batch of `B` windows:

```text
I: [B,T]
Y: [B,T]
```

Each entry `Y[b,t]` is the true next-token label for input position `t` in batch item `b`.

### 4. Forward Pass During Training

For one batch, the model computes:

```text
I: [B,T]
=> embeddings + position
=> X_0: [B,T,d_model]
=> Transformer blocks
=> X_L: [B,T,d_model]
=> vocabulary projection
=> logits: [B,T,|Vocab|]
```

At every batch item and every position, the model produces one logit vector over the vocabulary:

```text
logits[b,t,:]: [|Vocab|]
```

Softmax converts that vector into a probability distribution:

$$
q_\theta(\cdot\mid i_{b,\le t})=\operatorname{softmax}(\mathrm{logits}_{b,t,:})
\tag{eq IV.13.1}
$$

This is a full distribution over all vocabulary tokens.

### 5. How the True Label Enters the Loss

The true label at position `(b,t)` is the next token:

$$
y_{b,t}=i_{b,t+1}
\tag{eq IV.13.2}
$$

Suppose:

```text
y_{b,t} = 1287
```

Then the model does not compare the entire predicted sentence with the entire target sentence as one object. It looks inside the predicted distribution at the component for token ID `1287`:

```text
q_theta(1287 | i_{b,<=t})
```

If that probability is high, the target was expected and loss is low. If that probability is low, the target was surprising and loss is high.

So the loss uses:

```text
predicted probability assigned to the true next-token label
```

This is the key mechanism.

### 6. Cross-Entropy for One Token Position

For one position, the target can be represented as a one-hot vector over the vocabulary.

The cross-entropy is:

$$
\ell_{b,t}(\theta)=-\sum_{j\in\mathcal{V}}\mathbf{1}[j=y_{b,t}]\log q_\theta(j\mid i_{b,\le t})
\tag{eq IV.13.3}
$$

Because the one-hot vector is 1 only at the true target token and 0 elsewhere, this reduces to:

$$
\ell_{b,t}(\theta)=-\log q_\theta(y_{b,t}\mid i_{b,\le t})
\tag{eq IV.13.4}
$$

This is target surprise.

The computation is:

```text
logits[b,t,:]
=> softmax probabilities over vocabulary
=> select probability of true label y[b,t]
=> negative log
=> pointwise token loss
```

This is the concrete form of next-token cross-entropy.

### 7. Example Trace

Suppose the vocabulary has five tokens and the true next token is token 3.

The model predicts:

```text
q_theta(. | context) = [0.05, 0.10, 0.70, 0.10, 0.05]
```

The target label selects component 3:

```text
q_theta(y | context) = 0.70
```

The loss is:

$$
-\ln(0.70)\approx0.357
\tag{eq IV.13.5}
$$

If the model had assigned only `0.01` to the true token, the loss would be:

$$
-\ln(0.01)\approx4.605
\tag{eq IV.13.6}
$$

So the loss becomes large exactly when the model assigns low probability to the token that actually came next.

### 8. Batch Objective Over Positions and Windows

A batch contains many windows, and each window contains many prediction positions.

The batch objective averages token losses:

$$
\widehat{\mathcal{L}}_B(\theta)=\frac{1}{BT}\sum_{b=1}^{B}\sum_{t=1}^{T}\ell_{b,t}(\theta)
\tag{eq IV.13.7}
$$

Substituting the pointwise loss:

$$
\widehat{\mathcal{L}}_B(\theta)= -\frac{1}{BT}\sum_{b=1}^{B}\sum_{t=1}^{T}\log q_\theta(y_{b,t}\mid i_{b,\le t})
\tag{eq IV.13.8}
$$

In real training, padding tokens, document-boundary positions, or invalid positions may be excluded with a loss mask. Then the average is over valid prediction positions, not mechanically over every array entry.

The hierarchy is:

```text
one token position
=> pointwise cross-entropy loss
=> average over positions
=> average over batch windows
=> batch objective
```

This batch objective is the scalar optimized for one update step.

### 9. Why Causal Masking Is Essential

During training, the target token may be present later in the same input window.

```text
input:  [t_1, t_2, t_3, t_4]
target: [t_2, t_3, t_4, t_5]
```

At position 2, the model must predict `t_3`. But `t_3` is present at input position 3.

Without causal masking, position 2 could attend to position 3 and see the answer.

Causal masking prevents this. It lets the model compute all positions in the window while preserving the rule:

```text
position t predicts token t+1 using only tokens <= t
```

### 10. Teacher Forcing vs Autoregressive Inference

During training, the model uses the observed previous tokens from the dataset. This is the same teacher-forcing idea introduced in Part III: the input prefix is the true prefix, not a prefix generated by the model.

This allows all positions in a training window to be evaluated in one parallel forward pass.

During inference, the model no longer has true future labels. It must use its own previously generated tokens as the growing context.

| Phase | Previous tokens come from | Computation pattern |
|---|---|---|
| Training | Dataset sequence | Many positions in one masked full-window pass |
| Inference | Model-generated continuation after the prompt | One new token at a time |

This distinction prevents a common confusion: self-supervised training is parallel across positions inside a window, but autoregressive generation is sequential across generated tokens.

### 11. Backpropagation Through the Full Stack

After the batch objective is computed, backpropagation sends gradients through the whole computation graph:

```text
batch objective
=> logits
=> vocabulary projection
=> final representations X_L
=> block L
=> ...
=> block 1
=> embeddings
```

The updated parameters include:

```text
E
W_Q, W_K, W_V, W_O in each block
dense FFN matrices in dense blocks
or MoE router and expert parameters in MoE blocks
normalization parameters in each block
W_vocab
optional learned positional parameters
```

The optimizer update has the same abstract form:

$$
\theta_{k+1}=\theta_k-\eta\nabla_\theta\widehat{\mathcal{L}}_B(\theta_k)
\tag{eq IV.13.9}
$$

Real optimizers such as Adam variants use additional state and adaptive scaling, but the core idea remains: gradients from next-token cross-entropy update the shared parameter set.

### 12. Shared Weights Across Positions, Not Across Blocks

All positions in a batch use the same model parameters. The model does not learn separate weights for position 1 and position 100.

But different Transformer blocks usually have different parameters.

So:

```text
shared across positions and examples:
yes

shared across standard Transformer blocks:
usually no
```

For one batch:

```text
B windows × T positions
=> B*T prediction losses
=> one averaged objective
=> one update to all model parameters
```

Over many steps, embeddings learn useful starting geometry, attention projections learn routing spaces, dense FFNs learn shared feature transformations, MoE routers and experts learn conditional parameter routing and expert transformations where present, normalization supports stable depth, and the vocabulary projection learns how final states map to token probabilities.

### 13. What Self-Supervised Training Learns

Next-token prediction is simple, but not shallow.

To reduce target surprise across many contexts, the model must exploit syntax, semantics, formatting, code structure, discourse patterns, factual associations, and reasoning traces present in data.

The objective does not explicitly label those concepts. It only rewards higher probability on the true next token. Any structure that helps reduce that surprise can be absorbed into parameters.

The positive chain is:

```text
regularity in token sequences
=> next-token predictability
=> lower cross-entropy
=> gradients
=> parameter updates
=> reusable internal representations
```

The objective rewards predictive fit to token sequences from the training distribution. Truth, alignment, and reliable system behavior require separate evidence, objectives, evaluations, and controls.

### 14. Illustration

![Self-supervised learning overview](./assets/images/self-supervised-learning.webp)
*Figure IV.13.1: Self-supervised learning.*

![Decoder-only transformer training](./assets/images/transformer_training.webp)
*Figure IV.13.2: Decoder-only transformer training.*

### 15. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Label confusion | The reader does not see where the true next token enters the loss | Self-supervised training remains mysterious |
| Softmax confusion | Softmax distribution is confused with target probability | Cross-entropy formula is misunderstood |
| Missing mask | Future targets are visible to earlier positions | Loss can be corrupted by leakage |
| Mismatched training exposure | Training windows overrepresent narrow patterns, leakage, or artifacts | Held-out and deployment behavior degrade |
| Treating inference as learning | Prompt use is mistaken for weight update | Training/inference distinction is lost |

### 16. Key Takeaways

* Decoder-only Transformers learn by predicting shifted next-token targets at every valid position.
* Logits become a vocabulary distribution, and the target token selects the cross-entropy term.
* The batch objective aggregates token losses across positions and windows.
* Backpropagation updates embeddings, attention, dense FFNs or MoE router and expert parameters, normalization, and output parameters through the full stack.
* Training changes weights; ordinary inference uses fixed weights.

## Chapter IV.14: Inference and Generation

### 1. The Problem

Training changes weights. Inference uses fixed weights.

After training, a decoder-only Transformer contains learned parameters: embeddings, attention projections, dense FFN weights or MoE router and expert weights, normalization parameters, and vocabulary projection. At inference time, the model receives a current context and produces the next-token distribution.

The problem is:

```text
How does a trained decoder-only Transformer turn a prompt into generated text?
```

The answer is autoregressive inference.

### 2. Core Concept

Inference is next-token prediction without learning.

```text
training:
predict => compare with true target => compute loss => update weights

inference:
predict => choose token => append token => repeat
```

There is no target label, no training loss, no backpropagation, and no optimizer step during ordinary inference.

### 3. Prompt and Context Window

The prompt is not always only the user's visible message. In an application, the model context may contain system instructions, developer instructions, conversation history, retrieved documents, tool outputs, formatting tokens, and generated tokens so far.

To the model, all of this becomes one token sequence inside the context window.

The key sentence is:

```text
The model can directly attend only to tokens inside the current context window. Anything outside the window must be summarized, retrieved, stored externally, or lost from direct attention.
```

The distinction is:

```text
model weights:
learned long-term statistical structure

context window:
active tokens visible now
```

Instructions and demonstrations can do more than provide facts. By changing the current context, they change the activations built by attention and therefore the conditional distribution produced under the same fixed parameters. This request-time behavior is **in-context learning** or temporary task adaptation, not an ordinary parameter update. Chapter V.8 gives the canonical treatment and separates it from fine-tuning, retrieval, persistent memory, test-time training, and runtime search.

### 4. Autoregressive Loop

Suppose the current prompt is:

```text
Vietnam is beautiful because
```

The model produces a distribution over the next token. A decoding rule chooses one token, for example `of`, and appends it:

```text
Vietnam is beautiful because of
```

Now the longer context becomes the next input. The loop repeats.

```text
current context
=> next-token distribution
=> selected token
=> append token
=> new context
=> repeat
```

The model does not generate the whole answer as one fixed object. It extends the sequence one token at a time.

### 5. Prefill and Decode

Inference is often divided into two phases.

**Prefill** processes the prompt tokens. It runs the Transformer over the prompt and creates the initial Key and Value activations for each block. These are stored in the KV cache.

**Decode** generates one new token at a time. For each new token, the model computes the new token's Query, Key, and Value activations. The new Query attends to cached past Keys and Values. The new Key and Value are appended to the cache.

So:

```text
prefill:
process prompt and create initial KV cache

decode:
use cache, generate one token, append new K/V, repeat
```

Prompt processing can use parallel matrix operations over the prompt window. Generation is sequential because each next token depends on the token just generated.

During decode, the new forward pass is effectively length `T=1` for the newly appended token. The history is not recomputed as fresh input positions, it is supplied through cached Key and Value activations.

### 6. Next-Token Distribution and Decoding

At a generation step, the model uses the final representation at the last position and projects it into vocabulary logits:

```text
last representation
=> logits over vocabulary
=> softmax
=> next-token probabilities
```

The model produces probabilities. A decoding strategy chooses a token.

| Method | Idea | Effect |
|---|---|---|
| Greedy | Choose highest-probability token | Deterministic, less diverse |
| Temperature | Sharpen or flatten probabilities | Controls randomness |
| Top-k | Sample from top `k` tokens | Removes low-ranked tokens |
| Top-p | Sample from smallest set reaching probability mass `p` | Adaptive filtering |

There is no single universal decoding method for all modern LLMs. Chat systems commonly expose temperature and top-p. Evaluation settings often use greedy or low-temperature decoding. Production systems may add proprietary constraints, speculative decoding, or task-specific rules.

The clean distinction is:

```text
model:
produces probabilities

decoder / inference procedure:
chooses tokens
```

### 7. KV Cache

Without caching, each decode step would recompute Keys and Values for all previous tokens in every block. That would be wasteful.

The KV cache stores computed Key and Value activations for previous tokens.

During decode:

```text
new token -> compute fresh Q,K,V
past tokens -> reuse cached K,V
new K,V -> append to cache
```

The KV cache is temporary inference state. It is not learned memory.

It usually exists for the current request or active generation session. It is discarded when generation ends, cleared when the session is reset, or managed/evicted when the context becomes too long.

Its size grows with:

```text
number of Transformer blocks
× context length
× number of key/value heads
× head dimension
```

This is why long-context inference can be expensive.

### 8. KV Cache Tensor Mechanics

At decode step $t$, the active new token representation is one position:

$$
x_t\in\mathbb{R}^{1\times d_{\mathrm{model}}}
\tag{eq IV.14.1}
$$

For one block and one key/value head or group, projection gives:

$$
q_t=x_tW_Q\in\mathbb{R}^{1\times d_k}
\tag{eq IV.14.2}
$$

$$
k_t=x_tW_K\in\mathbb{R}^{1\times d_k},\qquad v_t=x_tW_V\in\mathbb{R}^{1\times d_v}
\tag{eq IV.14.3}
$$

Instead of recomputing historical Keys and Values from all previous token representations, the runtime appends the new activations:

$$
K_{1:t}=\begin{bmatrix}K_{1:t-1}\\ k_t\end{bmatrix}
\tag{eq IV.14.4}
$$

$$
V_{1:t}=\begin{bmatrix}V_{1:t-1}\\ v_t\end{bmatrix}
\tag{eq IV.14.5}
$$

Then the active query attends to the cached history:

$$
A_t=\operatorname{softmax}\left(\frac{q_tK_{1:t}^{T}}{\sqrt{d_k}}\right)
\tag{eq IV.14.6}
$$

$$
z_t=A_tV_{1:t}
\tag{eq IV.14.7}
$$

The cache stores forward-pass activations. It does not store gradients, does not update learned parameters, and is not long-term learned memory.

### 9. Causal Masking During Inference

During training, future tokens exist in the training window but are masked.

During inference, future generated tokens do not exist yet.

The left-to-right rule is the same:

```text
predict from existing context only
```

Causal masking keeps the inference rule aligned with the training rule.

### 10. Context Growth and Limits

Each generated token is appended to the context. The context grows during generation, but every model has a maximum context length.

When the context becomes too long, the system must manage it. It may truncate older tokens, summarize earlier conversation, retrieve relevant documents, use a longer-context model, or store information externally and reinsert it when needed.

The distinction remains:

```text
context window:
directly visible tokens now

model weights:
compressed structure learned during training

external memory/retrieval:
information stored outside the model and brought back into context
```

### 11. Training vs Inference

| Aspect | Training | Inference |
|---|---|---|
| Purpose | Learn weights | Generate output |
| Target label | Present | Absent |
| Loss | Computed | Usually not computed |
| Backpropagation | Yes | No |
| Weight update | Yes | No |
| Output | Updated parameters | Generated tokens |
| Parallelism | Many positions trained at once | Decode is token-by-token |
| KV cache | Not central in basic training | Central for fast generation |

The shortest contrast is:

```text
training changes the model
inference uses the model
```

### 12. Illustration

![Decoder-only Transformer inference and generation](./assets/images/transformer_inference.webp)
*Figure IV.14: Prompt prefill, autoregressive decoding, and generated-token feedback during inference.*

### 13. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Prompt mistaken for training | Context changes are treated as weight updates | Inference and learning are confused |
| KV cache mistaken for learned memory | Temporary K/V activations are treated as persistent knowledge | Model memory is misunderstood |
| Context overflow | Needed tokens fall outside the window | Model cannot directly attend to missing information |
| Decoding overinterpretation | Sampling choices are treated as model knowledge | Output variability is misunderstood |
| Early token drift | Generated tokens become future context | Early mistakes can shape later continuation |

### 14. Key Takeaways

* Inference uses fixed learned parameters while the prompt determines the current context and activations.
* Instructions and demonstrations can induce temporary task-conditioned behavior through in-context learning.
* Autoregressive generation predicts one token, appends it, and repeats inside a finite context window.
* Prefill creates the initial KV cache; decode reuses and extends that temporary inference state.
* The KV cache is not learned memory.

## Chapter IV.15: Why Transformers Scale

### 1. The Problem

Many architectures can process sequences. The question is why Transformers became the foundation of modern LLMs rather than merely another workable design.

Large-scale language modeling requires an architecture that can absorb enormous token streams, use accelerators efficiently, support deep parameterized computation, train stably, and generate under practical constraints.

### 2. Core Concept

Transformer scaling comes from a compatible system of mechanisms:

```text
self-supervised token data
+ parallel full-window training
+ direct token-to-token routing
+ repeatable shape-preserving blocks
+ stable residual and normalization paths
+ accelerator-friendly matrix operations
+ sparse expert activation when MoE is used
=> scalable language-model training
```

No single ingredient is sufficient. Their fit with one another is the advantage. Dense Transformers scale by increasing the computation applied to every token. Sparse MoE adds another axis: total learned capacity can grow much faster than the parameter computation activated for one token.


### 3. Mechanically Established

#### Parallel Full-Window Training

RNN computation is sequential across token positions. A causally masked Transformer expresses the whole training window as tensor operations while preventing future-token leakage:

```text
RNN: sequence order controls computation order
Transformer: sequence order is represented inside parallel tensor computation
```

This maps well to hardware optimized for large matrix multiplication.

#### Direct Token-to-Token Routing

RNNs carry past information through a compressed hidden state. Attention keeps token states available inside the context window and learns direct routing among them. Long-range evidence therefore has a shorter computational path.

#### Repeatable Depth

A standard block preserves the external representation shape:

```text
[B,T,d_model] => block => [B,T,d_model]
```

so independently parameterized blocks can be composed:

```text
X_0 => X_1 => ... => X_L
```

Residual paths and normalization make this deep composition trainable.

#### Sparse Capacity Through Mixture-of-Experts

A dense Transformer couples parameter capacity and per-token computation relatively tightly. If a dense FFN becomes larger, every token executes the larger FFN.

For parameter-associated computation, the scaling relation is approximately:

$$
C_{\mathrm{dense}}
\propto
N_{\theta,\mathrm{total}}N_{\mathrm{tok}}
\tag{eq IV.15.1}
$$

where $N_{\theta,\mathrm{total}}$ is the learned parameter count participating in the dense path and $N_{\mathrm{tok}}$ is the number of processed tokens.

A sparse MoE Transformer changes this relation. Many expert parameters may exist in the model, but the router activates only a small subset for each token.

The corresponding parameter-associated computation is approximately:

$$
C_{\mathrm{MoE}}
\propto
N_{\theta,\mathrm{active}}N_{\mathrm{tok}}
\tag{eq IV.15.2}
$$

with:

$$
N_{\theta,\mathrm{active}}
\ll
N_{\theta,\mathrm{total}}.
\tag{eq IV.15.3}
$$

This creates a new scaling axis:

```text
dense scaling:

more total parameters
=> more parameters executed for every token
=> more parameter-associated computation per token


sparse MoE scaling:

more total expert parameters
=> router selects only a small subset
=> active parameters grow much more slowly than total parameters
=> total learned capacity can grow faster than per-token arithmetic
```

Consider a purely illustrative architecture with:

```text
10T total parameters

dense:
~10T parameter capacity active per token

MoE:
100B active parameters per token
```

The active-to-total ratio for the MoE model is:

$$
\frac{N_{\theta,\mathrm{active}}}
{N_{\theta,\mathrm{total}}}
=
\frac{100\mathrm{B}}
{10\mathrm{T}}
=
0.01.
\tag{eq IV.15.4}
$$

For the same token budget, the parameter-associated arithmetic of this illustrative MoE configuration can therefore be roughly two orders of magnitude smaller than executing all 10T parameters densely.

This does **not** imply that end-to-end training becomes exactly 100 times faster. Attention, shared parameters, router computation, expert communication, memory movement, synchronization, optimizer work, and imperfect hardware utilization remain. The exact wall-clock advantage depends on the architecture and physical system.

The architectural result is more durable:

```text
dense Transformer:
capacity growth is strongly coupled to active computation

sparse MoE Transformer:
total capacity
!=
active capacity per token
```

This decoupling is why MoE is an important scaling mechanism. It allows a Transformer to contain far more learned parameters than it executes for any one token.

The advantage is not free. Every expert must still be stored and trained, tokens must reach the selected experts, and expert utilization must remain sufficiently balanced. Part V owns those training, communication, placement, and serving constraints.

#### Dense Self-Supervised Signal

A batch of $B$ windows of length $T$ yields roughly $B\times T$ next-token targets. Raw text and code therefore provide dense objective pressure without manual labels.

### 4. Empirically Observed

Across many model families and training regimes, additional suitable data, learned capacity, and effective compute often improve validation loss and downstream capability. Dense models increase capacity through width, depth, heads, and FFN size. MoE models add another architectural axis by increasing total expert capacity while keeping only a subset of expert parameters active for each token. More token exposure provides more optimization evidence.

A useful descriptive loop is:

```text
more suitable data + more trainable capacity + more effective compute
=> more objective-driven updates
=> better compressed statistical structure
=> stronger conditional distributions
```

This is an empirical regularity under particular data, objectives, architectures, and optimization regimes-not a universal law that every additional unit of scale has equal value.

### 5. Open Explanation

Why particular abstractions, algorithms, or capability changes become accessible at certain scales is not fully settled. Some apparent discontinuities may reflect real internal changes; others may arise from measurement thresholds, prompting protocols, or evaluation sensitivity. Scale can expose capability without making reasoning traces faithful or outputs grounded.

### 6. Why Transformers Became the LLM Core

Transformers combine scalable sequence representation, dense self-supervised learning, efficient numerical execution, and a block interface that supports both dense and sparse token-wise transformations. They can route context through attention, refine representations through depth, increase capacity through dense parameters or sparsely activated experts, and generate autoregressively.


The architecture is still only the learned engine. A usable LLM requires data curation, pretraining, post-training, evaluation, artifacts, runtime control, and serving infrastructure. Part V owns that lifecycle.

### 7. Limits of Transformer Scaling

```text
attention cost grows with context length
dense parameter growth raises computation for every token
MoE reduces active parameter computation but adds routing and expert communication
all MoE experts still require storage and training
expert imbalance can waste compute and network capacity
training consumes large compute and data budgets
decode can become memory-bandwidth and KV-cache bound
context is temporary state, not persistent memory
data quality and objective choice remain bottlenecks
larger scale does not guarantee grounding, alignment, or reliability
```

These limits explain why frontier products are systems built around Transformers rather than Transformers alone. MoE changes the capacity-compute trade-off, but it does not remove the physical constraints of training and serving.


### 8. Key Takeaways

* Transformer mechanics align parallel tensor computation, direct context routing, repeatable depth, dense self-supervised signal, and accelerator-friendly matrix operations.
* Dense scaling couples additional parameter capacity relatively closely to additional per-token computation.
* Sparse MoE separates total parameter capacity from active parameter capacity by routing each token through only a subset of experts.
* This allows total learned capacity to grow much faster than parameter-associated arithmetic per token, although routing, communication, storage, and load balance prevent equivalent wall-clock speedups.
* Mechanically established scalability should be separated from empirically observed capability trends.
* More suitable data, capacity, and effective compute often improve learned distributions, but marginal value depends on the complete training regime.
* The explanation of specific capability changes at scale remains partly open and evaluation-dependent.
* The Transformer is the scalable learned core; Part V explains the lifecycle and physical system required around it.

## Synthesis
### 1. The Transformer as a Representation Engine

Part IV established the Transformer as a shape-preserving representation engine built around direct information routing inside a finite context window. Its central move is to replace recurrently carried memory with token representations that remain available for learned interaction.

```text
token IDs and positional information
=> residual-stream representations
=> attention routes information between positions
=> dense FFN or routed MoE transforms each enriched token state
=> residual paths preserve flow
=> normalization stabilizes scale
=> blocks repeat in depth
=> vocabulary logits
=> next-token distribution
```

The Transformer block separates two complementary operations. Self-attention computes which allowed positions should influence each receiving position and mixes their projected content. The token-wise transformation then changes the information now contained inside each token representation. In a dense block, one shared FFN performs that transformation for every token. In an MoE block, a learned router selects a small subset of independently parameterized expert FFNs for each token and combines their outputs. Attention therefore supplies communication across positions, while the dense or MoE FFN supplies nonlinear feature transformation within positions. Multi-head attention gives the routing layer several learned subspaces, while the token-wise transformation preserves the external model width.

Residual shape preservation is the structural condition that makes depth possible. Internal operations may split attention heads, expand a dense FFN, or route tokens through selected MoE experts, but each block returns a tensor with the same external shape $[B,T,d_{\mathrm{model}}]$. The next block can therefore consume the previous block's output while using its own attention, token-wise transformation, and normalization parameters.


The resulting computation has two different forms of sequence:

```text
parallel across token positions inside one block
sequential across Transformer blocks in depth
```

Matrix operations let many positions be processed together. Causal masking makes this full-window computation valid for decoder-only prediction by preventing each position from using future tokens. The mask does not create parallelism, it preserves the left-to-right prediction rule inside parallel tensor computation.

Training and inference use the same learned Transformer under different state transitions. During self-supervised training, shifted token streams provide next-token targets at many positions, target surprise is aggregated into a batch objective, and backpropagation updates embeddings, attention projections, dense FFN parameters or MoE router and expert parameters, normalization parameters, and the vocabulary projection.

During inference, those learned parameters remain fixed. The current context supplies the active evidence, the model produces a next-token distribution, the decoding procedure selects a token, and the token is appended. Prefill processes the prompt, decode proceeds token by token. The KV cache stores computed Key and Value activations from earlier positions so they can be reused. It is temporary inference state rather than learned memory.

The architecture scales because its main operations are regular tensor transformations, its blocks repeat with stable interfaces, causal training supplies dense next-token losses across a window, and accelerator hardware can execute the resulting matrix operations efficiently. Sparse MoE adds another scaling axis by allowing total learned parameter capacity to grow much faster than the expert parameters activated for one token. The same design exposes mechanism-specific limits: attention cost grows with context length, dense parameter growth increases per-token computation, MoE adds routing, expert-storage, communication, and load-balance constraints, KV-cache memory grows during generation, the context window remains finite, and predictive capability remains bounded by data, objective, and available evidence.

The complete boundary is therefore:

```text
Transformer
= learned decoder-only prediction core

Transformer
!= complete deployed LLM system
```

Part IV explains how the model core builds contextual representations, learns from next-token targets, and generates with fixed parameters plus temporary inference state. Part V begins with the surrounding reality: data pipelines, training trajectories, checkpoints, post-training, evaluation, artifacts, runtime augmentation, serving, infrastructure, and product behavior.

---


# Part V: LLMs in Reality

Part IV explained the decoder-only Transformer as a trainable prediction engine. Tokens become vectors, causal attention routes information across the context, token-wise transformation uses either a dense FFN or routed MoE experts, residual paths preserve information flow, stacked blocks produce vocabulary logits, and next-token loss changes the learned parameters during training.

Those mechanisms define the learned model core. A real language-centered LLM requires a larger causal system.

The architecture must be configured, and records must be collected, filtered, deduplicated, mixed, tokenized, packed, and sampled. Distributed training must preserve the intended distribution and numerical stability. Evaluation controls which checkpoints continue, branch, or release. Single model calls may use temporary workspace, the runtime orchestrates repeated calls, search, verification, evidence, memory, and tools. Serving executes calls under finite memory, bandwidth, latency, reliability, and cost. Physical infrastructure makes training and serving possible.

These objects do not form one simple chronological chain. Part V uses four interacting structures.

```text
model-state graph:
configuration + tokenizer
=> training distribution and pretraining
=> candidate checkpoints
=> project-dependent checkpoint transformations
=> selected serving checkpoint
=> deployable artifacts

runtime request loop:
request
=> constructed context
=> model call
=> validated evidence or action
=> updated state or final response

evaluation, security, and observability control plane:
measure states and loops
=> localize failure
=> approve, restrict, revise, roll back, or stop

physical infrastructure plane:
compute + memory + communication + storage + software + power
=> makes training and serving executable
```

The chapter order is explanatory. Infrastructure does not arrive after serving, it enables the whole system. Evaluation is not a late ceremony, it is continuous experimental control. Security is not one filter, it is an attack surface spanning data, checkpoints, artifacts, retrieval, tools, endpoints, and cost controls.

This level separation is the organizing law of Part V:

```text
architecture capacity
!= training distribution
!= optimization trajectory
!= checkpoint state
!= artifact representation
!= inference state
!= runtime augmentation
!= serving behavior
!= product behavior
```

A weak multilingual capability may originate in tokenizer fertility, source coverage, data quality, or mixture weight. Poor instruction following may originate in post-training. A stale answer may require retrieval rather than another pretraining run. A malformed tool call may require tool-use tuning or schema validation. High latency may originate in long prompts, KV-cache pressure, scheduling, model size, quantization, or network communication. The observed failure appears at the product surface, but the corrective action belongs to the responsible layer.

Part V follows these layers from architecture to deployed language-centered system. Part VI expands the same principles to images, audio, video, multimodal fusion, and broader frontier-model systems.

## Notation: Configuration and Lifecycle Objects

Part V inherits the probability, optimization, and Transformer notation of Parts I–IV. It introduces configuration and lifecycle objects here; chapter-local parameter, memory, serving, and economic symbols are defined where their mechanisms appear.

| Symbol | Meaning |
|---|---|
| $\kappa_{\mathrm{cfg}}$ | Model configuration vector |
| $T_{\mathrm{train}}$ | Sequence length used during a training phase |
| $T_{\mathrm{pos}}$ | Positional range designed or validated for the model |
| $T_{\mathrm{runtime}}$ | Maximum context accepted by the deployed artifact and server |
| $T_{\mathrm{effective}}$ | Context that remains useful for the current task |

| Object | Meaning |
|---|---|
| Training distribution | Realized sequence and token exposure that supplies gradient pressure |
| Checkpoint | Saved learned parameter state, with training state when recovery requires it |
| Artifact $a$ | Executable representation derived from a selected checkpoint |
| Temporary inference state | Current activations, KV cache, generated prefixes, branches, and scores |
| Runtime state | Constructed context, retrieval, memory, tools, permissions, and orchestration |
| Serving deployment | Artifact execution under scheduling, memory, bandwidth, reliability, and cost constraints |
| Product behavior | Observed result of model, runtime, serving, interface, and control decisions |


## Chapter V.1: The Real LLM Pipeline

### 1. The Problem

A decoder-only Transformer specifies a family of functions. Its concrete configuration fixes the broad shape of that family, while its current parameters select one function inside it. Randomly initialized parameters produce no useful language model. Pretrained parameters produce a base checkpoint. Further training may extend context, specialize a domain, compress the learned model, or shape assistant behavior. Serialization and lowering produce deployable artifacts. A runtime surrounds an artifact with context construction, retrieval, tools, policies, and state. A serving system executes model calls on physical infrastructure.

The primitive transition is:

```text
known Transformer mechanism
=> unresolved design, learning, control, and execution choices
=> real LLM system
```

A real LLM is therefore not one object. It is a set of state transitions, request loops, control mechanisms, and physical constraints.

### 2. Configuration: The First Commitment

The model configuration vector $\kappa_{\mathrm{cfg}}$ is:

$$
\kappa_{\mathrm{cfg}}
=
\left(
L,
 d_{\mathrm{model}},
 d_{\mathrm{FFN}},
 n_h,
 n_{\mathrm{kv}},
 |\mathcal{V}|,
 \text{position scheme},
 \text{dense/MoE},
 N_{\mathrm{exp}},
 k,
 \text{MoE placement},
 \ldots
\right)
\tag{eq V.1.1}
$$

where:
- $L$: Number of Transformer blocks
- $d_{\mathrm{model}}$: Residual-stream width
- $d_{\mathrm{FFN}}$: Internal dense-FFN width or per-expert FFN width
- $n_h$: Number of attention heads
- $n_{\mathrm{kv}}$: Number of Key/Value heads
- $\mathcal{V}$: Vocabulary size
- position scheme: How token order and position are represented
- dense/MoE: Whether the token-wise transformation path is dense or uses sparse mixture-of-experts routing
- $N_{\mathrm{exp}}$: Number of available FFN experts in an MoE layer
- $k$: Number of experts selected for one token representation
- MoE placement: Which Transformer blocks use MoE token-wise sublayers rather than dense FFNs

For a dense model, the MoE-specific entries are absent. In a real MoE configuration, expert count, top-$k$, or placement may vary by depth; the compact vector represents those layer-specific choices as part of the architecture configuration.

Context length is not one number. Four limits must remain separate:

- $T_{\mathrm{train}}$: Sequence length used during a training phase
- $T_{\mathrm{pos}}$: Range over which the positional mechanism is designed or validated
- $T_{\mathrm{runtime}}$: Maximum context accepted by the deployed artifact and server
- $T_{\mathrm{effective}}$: Context that remains useful after distraction, retrieval quality, cache limits, and task demands


These values may differ. A model can accept more tokens than it saw in initial pretraining, yet lose quality near the boundary. A runtime can impose a lower limit than the artifact supports. Retrieval may reduce the amount of relevant evidence that must fit, while irrelevant context can make effective use worse even when the formal window is larger.

Configuration is a commitment across the lifecycle. More depth or width increases capacity and cost. More Key/Value heads may improve flexibility but enlarge the KV cache. A larger vocabulary can shorten some sequences while increasing embedding and output parameters. An MoE design can increase total parameter capacity while keeping the active expert subset per token much smaller, but the full expert bank still becomes learned state that must be trained, checkpointed, distributed, and made reachable during execution. Expert count, top-$k$, and MoE placement therefore create memory, routing, load-balance, and network obligations across the lifecycle.

The tokenizer is part of this commitment. Its vocabulary, normalization rules, byte fallback, special tokens, and training corpus determine the token stream the model will optimize. Tokenization therefore connects raw records to training compute, multilingual coverage, code representation, and context use.

```text
configuration + tokenizer
=> possible function family and token stream
=> parameter, compute, memory, and communication demands
=> training and serving constraints
```

Configuration defines a capacity-and-cost surface. Data and optimization determine the learned state inside it.

### 3. Architecture, Parameters, Checkpoints, and Artifacts

The model-state graph contains distinct objects.

| Object | Responsibility | Changes when |
|---|---|---|
| Architecture and configuration | Define the computation graph and parameter shapes | The design changes |
| Parameters $\theta$ | Store learned numerical state | Training changes weights |
| Training checkpoint | Captures parameters plus enough optimizer and run state to recover or branch | Training state is saved |
| Inference checkpoint | Captures a selected learned parameter state for later conversion or evaluation | A learned state is selected or exported |
| Artifact $a$ | Packages a checkpoint for loading and execution | Weights are serialized, sharded, quantized, laid out, or compiled |

The same architecture can support many checkpoints. Some optimization methods create a new checkpoint because they change learned parameters. The same checkpoint can be lowered into several artifacts with different precision, sharding, kernels, or hardware targets.

```text
architecture and tokenizer
=> training trajectories create candidate checkpoints
=> checkpoint-producing transformations may branch, repeat, or reorder
=> evaluation selects a serving checkpoint
=> artifact lowering creates one or more executable artifacts
```

### 4. Runtime, Serving, and Product Output

Runtime and serving are distinct layers. The runtime decides what request to construct: instructions, user and memory state, retrieved evidence, available tools, decoding policy, and authorization context. Serving executes the selected artifact under queue, cache, batching, memory, and hardware constraints.

One runtime iteration transforms the current state $s_t$ into the next state $s_{t+1}$ and any approved product output $y_t$ through a constructed model request $u_t$ and a raw serving result $z_t$:

$$
\begin{aligned}
\text{Runtime: }u_t &= \mathcal{R}_{\mathrm{build}}(x,s_t,e_t,\pi),\\
\text{Serving: }z_t &= \mathcal{S}(a,u_t,c_t),\\
\text{Runtime: }(s_{t+1},y_t) &= \mathcal{R}_{\mathrm{handle}}(s_t,z_t,\pi).
\end{aligned}
\tag{eq V.1.2}
$$

where:

- $x$, $s_t$, and $e_t$: the original request, current runtime state, and currently available evidence or tool observations;
- $\pi$: policy, permission, and formatting constraints;
- $u_t$: the complete request sent to the model-serving system;
- $a$ and $c_t$: the deployable artifact and implemented decoding and execution state, including sampler settings and state, KV cache, batching, hardware availability, and resource limits;
- $z_t$ and $(s_{t+1},y_t)$: the raw model output, then the updated runtime state and any product-level output allowed by the runtime.

The runtime may emit $y_t$ immediately or interpret $z_t$ as a proposed tool call, structured action, or intermediate result. It validates the proposal against $\pi$, obtains new evidence when authorized, updates $s_t$, and begins another iteration.

```text
construct model request
=> execute artifact
=> validate model output
=> retrieve or perform authorized action
=> update state
=> repeat or return final response
```

The model proposes through generated tokens. The runtime interprets and authorizes. Serving performs the numerical execution.

### 5. Four Interacting Structures

#### 1. Model-state graph

The learned and packaged states form a graph rather than one mandatory sequence:

```text
candidate records
=> retained corpus
=> sampled training distribution
=> pretraining trajectory
=> candidate checkpoints
=> selected checkpoint

selected checkpoint
=> continued pretraining, context extension, specialization,
   post-training, or learned compression
=> evaluate, branch, repeat, or stop
=> selected serving checkpoint
=> artifact lowering
=> deployable artifacts
```

Different projects order checkpoint-producing transformations differently. Context extension may occur before or after assistant tuning. Distillation may target a base or assistant checkpoint. Quantization-aware training creates another learned checkpoint, while post-training quantization lowers a fixed checkpoint into an artifact. The stable distinction is whether a transformation changes learned parameters or only their execution representation.

The graph also contains backward edges driven by evaluation and production evidence:

```text
production or evaluation failure
=> localize the responsible layer
=> change data, training, artifact, runtime, serving, or policy
=> produce and evaluate a new candidate state
```

#### 2. Runtime request loop

The runtime loop handles current evidence and action:

```text
request
=> context construction
=> model call
=> validation
=> retrieval, memory, or tool use
=> updated state
=> final response
```

Weights normally remain fixed throughout this loop. Context, cache, tool observations, and runtime state change.

#### 3. Evaluation, security, and observability control plane

Evaluation acts on every important object:

```text
corpus and tokenizer evaluation
training and checkpoint evaluation
post-training evaluation
artifact regression evaluation
runtime and tool evaluation
serving and reliability evaluation
production drift and incident evaluation
```

Security follows the same cross-cutting form. Data poisoning, checkpoint tampering, artifact supply-chain compromise, prompt injection, retrieval poisoning, tool privilege escalation, model extraction, and denial-of-wallet belong to different layers and require different controls.

#### 4. Physical infrastructure plane

Training and inference execute on a substrate:

```text
accelerators
+ host CPUs
+ memory hierarchy
+ scale-up interconnect
+ scale-out network
+ storage
+ compiler and distributed software
+ power and cooling
```

This plane determines which configurations, token budgets, context lengths, batch policies, and latency targets are economically reachable. Detailed accelerator-platform comparisons are deferred to the appendices so the main Part can remain centered on the language-model lifecycle.

### 6. Where Capability and Behavior Come From

Several causal layers contribute to observed quality.

```text
architecture and tokenizer
=> what can be represented and how text consumes compute

data distribution
=> what regularities create learning pressure

optimization trajectory
=> which parameter state is reached

post-training
=> which behaviors become likely in target interactions

single-model-call computation
=> how much temporary workspace is generated

runtime orchestration
=> how candidate branches and model-based checks are managed

runtime augmentation
=> what external evidence and actions are available

serving and infrastructure
=> whether the computation can be delivered at required latency, reliability, and cost
```

Parameter count describes only one dimension. Two similarly sized models can differ because of tokenization, data, exposure, optimizer trajectory, post-training, context training, artifact conversion, or test-time compute. Retrieval can outperform closed-book memory on current facts without changing weights. A smaller model may be the better product when its latency and cost allow more verification, broader availability, or stronger runtime controls.

### 7. Base Model and Assistant Model

Pretraining produces broad conditional-prediction capability. The base model learns to continue sequences from the training distribution. This can yield factual associations, code patterns, multilingual structure, style imitation, and partial reasoning. The base objective does not uniquely select the conversational behavior a product needs.

Post-training changes this selection pressure:

```text
base checkpoint
=> broad continuation distribution

assistant checkpoint
=> probability reshaped toward target interaction behavior
```

Post-training can elicit, stabilize, combine, or suppress capabilities already supported by the base representation. It can also add narrow learned behaviors from new data. It cannot cheaply substitute for broad missing pretraining knowledge or capacity.

### 8. Evaluation as Control, Not Ceremony

Evaluation closes loops rather than terminating a pipeline. The same observed failure can imply different interventions:

| Failure | Likely responsible layer | Candidate intervention |
|---|---|---|
| Weak low-resource language | Collection, tokenizer, filtering, or mixture | Improve coverage, fertility, quality, or exposure |
| Poor instruction following | Post-training | Improve demonstrations, preferences, or reward signals |
| Current fact error | Runtime evidence | Improve retrieval and source handling |
| Malformed tool call | Post-training or runtime validation | Improve protocol learning and schema enforcement |
| Unsafe tool execution | Runtime authorization | Enforce least privilege outside the model |
| Quantized quality regression | Artifact lowering | Change calibration, precision, kernels, or artifact target |
| High first-token latency | Prompt length, queue, prefill, routing, or model size | Profile and optimize the serving path |
| Training capability plateau | Data, model/token allocation, optimizer, or checkpoint choice | Change the training plan or stop |

A metric becomes control only when it changes a decision and the responsible layer is known.

### 9. One End-to-End Trace

Consider one technical document and one later user request.

```text
document collected
=> rights and provenance recorded
=> boilerplate removed and duplicates collapsed
=> source classified and assigned mixture weight
=> tokenizer converts it into training tokens
=> sampled tokens contribute gradients during pretraining
=> learned structure appears in a checkpoint
=> post-training teaches when and how to use that structure in an answer
=> checkpoint is quantized and compiled into an artifact
=> runtime retrieves a newer document for a current query
=> serving executes the artifact with prompt and KV-cache state
=> evaluation checks correctness, citation use, latency, and policy behavior
=> production failures become new tests, data, runtime rules, or release constraints
```

The record does not become a stored answer. It contributes training pressure. The later retrieved document does not change the weights. It changes current evidence. The artifact does not decide tool permission. The runtime does. The server does not define truth, it executes the requested computation under physical limits.

### 10. Pipeline Failure Modes

| Observed failure | Mechanism | Wrong fix | Better fix |
|---|---|---|---|
| Broad capability is weak | Insufficient capacity, data, exposure, or failed optimization | Add a system prompt | Revisit configuration, corpus, mixture, or pretraining |
| Assistant is unhelpful | Desired interaction behavior has low probability | Add more undirected web data | Improve post-training and evaluation |
| Facts are outdated | Weights encode an older distribution | Increase temperature | Add current evidence through retrieval or tools |
| Tool use is unsafe | Model proposal is treated as authorization | Request more reasoning text | Enforce runtime permissions and validation |
| Product is slow | Request or serving path is memory-, queue-, or communication-bound | Retrain immediately | Profile context, artifact, cache, scheduler, and hardware |
| Context accepts tokens but quality collapses | Formal window exceeds trained or effective context | Increase the runtime limit again | Improve context training, retrieval, position treatment, and evaluation |

### 11. Key Takeaways

* A real LLM is a model-state graph, runtime request loop, control plane, and physical infrastructure plane.
* Configuration includes tokenizer and distinct training, positional, runtime, and effective context limits.
* Training creates checkpoints, artifact lowering packages selected checkpoints for execution.
* The runtime constructs and governs model interactions, serving executes model calls.
* Evaluation, security, and observability span the full lifecycle and route failures to responsible layers.


## Chapter V.2: Data Collection

### 1. The Problem

A model learns from records admitted to its training pipeline. Collection determines the candidate universe from which the training distribution can later be constructed.

The primitive chain is:

```text
possible records in the world
=> accessible and selected records
=> candidate corpus
```

Collection is the first data-side capability boundary. Missing languages, domains, formats, periods, and interaction patterns create no direct learning pressure. Collection also establishes provenance, rights, privacy, freshness, and auditability constraints that later processing cannot fully recover.

### 2. The Candidate Corpus

Each source contributes a set or stream of records. Together they form the candidate corpus: the records available for later filtering, deduplication, and mixture design.

The important object is not one materialized file but the source portfolio:

```text
record content
+ source identity
+ collection time
+ language and domain
+ rights and license status
+ provenance and processing history
```

This metadata enables source-level filtering, temporal analysis, language control, legal decisions, benchmark decontamination, later mixture weighting, and removal when a source must be excluded. A corpus flattened into anonymous text is easier to assemble and harder to govern.

### 3. Data Distribution Shapes Learned Structure

The core causal chain is:

```text
data distribution
=> learned statistical structure
=> capability profile
```

Code creates pressure to model syntax, APIs, dependency structure, and executable constraints. Books create pressure for long-form continuity, argument, narrative, and edited prose. Scientific documents create pressure for technical vocabulary, formal exposition, citations, and equations. Dialogue creates turn-taking patterns. Instruction-response pairs create task-following patterns. Multilingual sources create language-specific and cross-lingual structure. Tool traces create protocol patterns. Synthetic records can target missing tasks or rare conditions.

These pressures do not map one-to-one into guaranteed capabilities. Data provides opportunity and frequency. Architecture, optimization, contamination, and evaluation still matter. The direct statement remains:

> The data distribution shapes the model's learned structure.

### 4. Source Classes and Their Signals

| Source class | Main learning signal | Main collection risk |
|---|---|---|
| Broad web text | Topic, style, intent, format, and linguistic diversity | Spam, duplication, boilerplate, uncertain provenance |
| Encyclopedic text | Structured entities, definitions, and factual exposition | Narrow style and delayed updates |
| Books and long-form documents | Continuity, argument, narrative, and edited language | Rights, edition ambiguity, extraction quality |
| Code repositories | Syntax, APIs, program structure, and debugging patterns | Duplicates, generated files, secrets, license constraints |
| Documentation | Operational procedures, commands, configuration, and tool usage | Version drift and copied examples |
| Academic and technical sources | Formal concepts, notation, experiments, and domain language | Parsing errors, access restrictions, dense low-context fragments |
| Q&A and forums | Practical problem framing, dialogue, disagreement, troubleshooting | Variable authority, toxicity, copied answers |
| Instruction and demonstration data | Mapping from request to desired response | Artificial style, narrow task distribution |
| Multilingual and regional sources | Grammar, idiom, local knowledge, and non-English domains | Uneven quality and severe coverage imbalance |
| Synthetic and programmatic data | Targeted examples, rare cases, verifiable tasks | Error amplification, style collapse, generator bias |

A general-purpose language model benefits from heterogeneous sources because real use is heterogeneous. A domain model may intentionally narrow the source portfolio, but narrowing changes what the model can generalize across.

### 5. Web Scale and Source Quality

Web crawls provide breadth because they sample many public formats. The same scale creates extraction and provenance problems. A page may contain main text, duplicated navigation, advertisements, comments, hidden metadata, machine-generated filler, or copied content from another source. The raw crawl is an acquisition layer, not a training corpus.

Curated sources contribute a different kind of signal. Encyclopedias, edited books, technical documentation, and reviewed articles often have higher useful density. Their smaller scale may justify stronger sampling later. Collection should therefore preserve source identity rather than flatten every document into an anonymous text stream.

```text
source identity
=> later quality estimation
=> controlled filtering
=> controlled mixture
```

### 6. Long-Form Data

Long documents expose dependencies that short fragments cannot contain: argument structure, callbacks, narrative state, section hierarchy, and terminology maintained across pages. Collecting long-form records does not guarantee long-context capability. Tokenization, sequence construction, context length, packing, and training schedule determine whether those dependencies survive into training examples.

A book split into unrelated short chunks provides lexical and local semantic signal while weakening document-level structure. Collection should therefore retain document boundaries and ordering metadata even when later stages sample shorter windows.

### 7. Code and Technical Records

Code has a strong internal constraint structure. Many tokens are coupled by syntax, types, imports, tests, control flow, and external APIs. This makes code a high-value signal for structured generation, but collection quality matters.

Repositories contain mirrored projects, vendored dependencies, minified files, build outputs, generated code, copied templates, binaries, credentials, and obsolete APIs. Documentation can disagree with the installed version. Technical records therefore require provenance at repository, file, package, and version levels when possible.

### 8. Dialogue, Instructions, and Tool Traces

General text and interaction data have different conditional structures.

```text
general document
=> continue the existing text distribution

instruction pair
=> map a request to a target answer

tool trace
=> map a state to a structured action and use the returned observation
```

Instruction and tool data may appear in pretraining, but they become especially important during post-training. Collection should preserve roles, turn boundaries, tool schemas, outcomes, and whether the trace succeeded. A tool-call example without the resulting observation teaches syntax but not the full action loop.

### 9. Multilingual Coverage

A tokenizer can encode a language while the corpus supplies little high-quality pressure for that language. Coverage has several dimensions:

```text
language amount
+ source quality
+ domain diversity
+ register diversity
+ regional knowledge
+ tokenizer efficiency
+ mixture weight
```

A corpus containing translated news may support basic translation while remaining weak in local law, informal dialogue, technical writing, or cultural context. Language collection should therefore be evaluated by domain and register rather than one aggregate token count.

### 10. Synthetic Data

Synthetic data is produced by models, programs, simulators, templates, or combinations of them. It is useful when desired examples are rare, expensive, private, or easier to verify than to discover.

The strongest synthetic pipelines contain a source of constraint outside the generator:

```text
generator
=> candidate example
=> compiler, solver, simulator, verifier, retrieval source, or human check
=> accepted synthetic record
```

Without external checking, a generator can reproduce its own errors and stylistic habits at scale. Synthetic data then narrows the distribution while appearing to enlarge it.

Synthetic data is therefore best treated as manufactured training signal whose production process requires its own evaluation.

### 11. Rights, Privacy, and Provenance

Availability, permissibility, and suitability are separate questions.

| Category | Core constraint |
|---|---|
| Publicly accessible data | Public access does not automatically settle reuse rights or privacy |
| Licensed data | Use depends on contractual scope, duration, redistribution, and audit terms |
| Private organizational data | Access control, confidentiality, retention, and purpose limitation dominate |
| User interaction data | Consent, policy, minimization, and sensitive-content handling dominate |
| Synthetic data | Rights and risks can inherit from prompts, source records, generators, and outputs |

Provenance allows later records to be removed, reweighted, audited, or traced. It is path-dependent: if source identity, collection conditions, or rights status are not captured when a record enters the pipeline, later filtering cannot reliably reconstruct them. A quality score cannot retroactively create permission, and deletion requests cannot be honored precisely when lineage has been discarded.

Rights and provenance are therefore admission and lineage constraints, not downstream quality attributes. A corpus without provenance is easier to assemble and harder to govern.

### 12. Freshness and Temporal Coverage

Pretraining records represent a time-distributed sample. New facts, APIs, laws, and events arrive after the collection window. Increasing recency can improve current knowledge but may reduce stability, provenance quality, or historical balance. A deployed system usually handles freshness through both periodic model updates and runtime retrieval.

```text
weights
=> broad compressed historical structure

retrieval
=> current external evidence
```

Collection should therefore record timestamps when available. Later evaluation can distinguish historical knowledge from current-fact performance.

Public corpora make the source distinction concrete. Common Crawl exposes web-scale candidate material. Wikimedia dumps expose structured encyclopedic records. Project Gutenberg exposes public-domain long-form text. Multi-source corpora such as The Pile and Dolma document how web, code, books, academic text, and reference material can be assembled. These releases reveal source categories and provenance choices, they are examples of candidate construction, not universal training recipes.

### 13. Collection Failure Modes

| Observed failure | Collection mechanism | Wrong fix | Better fix |
|---|---|---|---|
| Weak domain vocabulary | Domain sources are absent or too narrow | Increase temperature | Add diverse, authoritative domain records |
| Good translation, weak native writing | Corpus overuses translated text | Add more English data | Collect native registers and local domains |
| Long-form incoherence | Documents were collected or stored as isolated fragments | Increase parameter count only | Preserve document structure and train on suitable sequences |
| Obsolete API answers | Version metadata is missing and old docs dominate | Add a generic safety prompt | Collect versioned code and documentation, use runtime retrieval |
| Synthetic assistant voice everywhere | Synthetic records dominate source diversity | Generate more of the same | Add human and naturally occurring styles, strengthen verification |
| Privacy risk | Sensitive records entered the candidate universe without provenance | Rely only on refusal tuning | Improve collection controls, removal paths, and downstream filtering |

### 14. Key Takeaways

* Collection constructs the candidate universe, it does not yet create the training distribution.
* Source identity and metadata enable later filtering, decontamination, weighting, governance, and audit.
* Different source classes create different statistical pressures, source diversity shapes capability diversity.
* Synthetic data is manufactured signal and becomes reliable only through constraints, verification, and diversity control.
* Collection sets boundaries that later stages can refine but cannot fully recover from missing data or missing provenance.


## Chapter V.3: Data Cleaning, Filtering, and Deduplication

### 1. The Problem

The candidate corpus contains useful structure mixed with repetition, extraction artifacts, spam, malformed records, unsafe material, private information, benchmark content, and low-value text. Training converts frequency into optimization pressure. Records that appear often or survive indiscriminately influence the model whether their repetition is meaningful or accidental.

The primitive transition is:

```text
candidate records
=> selection, transformation, and duplicate control
=> usable training corpus
```

Cleaning changes the distribution the optimizer sees. It is a model-design operation performed through data.

### 2. Selection as a Distribution Transformation

Cleaning applies two fundamental operations:

```text
filtering
=> decide which records survive

deduplication
=> decide how repeated content contributes
```

Real pipelines combine rules, classifiers, source policies, similarity systems, and thresholds. These decisions are estimates rather than ground truth. False positives remove useful data, false negatives preserve harmful, repetitive, or low-value pressure.

The output is therefore not merely a cleaner copy of the candidate corpus. It is a changed training distribution.

### 3. Extraction and Structural Cleanup

Many records arrive inside containers built for browsers or documents rather than model training. Extraction removes navigation, cookie banners, advertisements, sidebars, markup artifacts, repeated headers, OCR noise, broken character encodings, and non-content blocks.

Structural cleanup should preserve useful boundaries:

```text
document
=> title, sections, paragraphs, code blocks, tables, lists, metadata
```

Flattening all structure into one string can destroy signals needed for document understanding, code generation, citation behavior, or long-context coherence. Cleaning should remove accidental structure while preserving semantic structure.

### 4. Quality Filtering

Quality is conditional on the target model. A coherent technical manual, an informal forum answer, a code comment, and a colloquial dialogue can all be useful. A classifier trained to prefer polished encyclopedic prose may remove the messy language users actually produce.

Quality pipelines commonly combine:

| Signal | What it can detect | Main failure |
|---|---|---|
| Rule-based checks | Broken text, extreme repetition, malformed markup, abnormal length | Brittle thresholds |
| Language identification | Language or script classification | Mixed-language and low-resource errors |
| Perplexity or model-based scoring | Text unlike a chosen reference distribution | Preference for the scorer's biases |
| Learned quality classifier | Coherence, informativeness, or style estimates | Hidden label and domain bias |
| Source reputation | Stable high-value publishers or repositories | Authority does not guarantee local quality |
| Content-specific validators | Parseable code, valid equations, schema compliance | Narrow coverage |

The objective is not the cleanest possible corpus. It is the best learning signal under the target capability and risk profile.

```text
too little filtering
=> noise and accidental pressure

too much filtering
=> narrow language, missing edge cases, and brittle behavior
```

### 5. Deduplication

Deduplication prevents repetition from pretending to be importance.

All else equal, if one document appears $m$ times, its approximate contribution to token loss and gradient updates can be multiplied by $m$. Exact copies are straightforward. Near duplicates arise from mirrors, templates, reposts, quoted passages, minor edits, translated copies, generated variants, and overlapping dataset releases.

Deduplication can operate at several levels:

| Level | Example target |
|---|---|
| Record | Identical documents or files |
| Paragraph | Repeated article bodies with different navigation |
| Sequence | Long shared spans across otherwise different records |
| Repository | Forks, vendored dependencies, generated code |
| Dataset | Overlap between separately acquired corpora |

Near-duplicate detection usually avoids comparing every pair directly. A document can be represented by overlapping token or character shingles, compressed into a MinHash signature that approximates set similarity, and placed into locality-sensitive hashing buckets that produce candidate pairs. Exact similarity checks then run only inside those candidate groups.

```text
document
=> shingles
=> compact similarity signature
=> candidate group
=> exact overlap check
=> keep, merge, or remove
```

The signature is only a search mechanism. Thresholds still decide whether two records are accidental copies, legitimate quotations, shared templates, or distinct documents. Removing every repeated phrase would destroy real language frequency.

```text
natural recurrence
=> evidence about the language distribution

pipeline duplication
=> accidental over-weighting
```

### 6. Language and Domain Classification

Mixture control requires labels. Language identification separates language shares. Domain classification distinguishes code, legal text, medicine, science, dialogue, documentation, and general web text. Source and quality labels can later define different thresholds and sampling weights.

A single global filter usually performs poorly because distributions differ. Code has symbols and repetition that resemble low-quality prose under a generic classifier. Short dialogue fragments may look incomplete. Low-resource languages may receive lower scores from models trained mostly on English.

Conditional filtering is stronger:

```text
classify source and domain
=> apply domain-appropriate quality criteria
=> preserve useful diversity
```

### 7. Safety, Toxicity, PII, and Secrets

Training records may contain private identifiers, credentials, leaked keys, doxxing, exploit instructions, abuse, or other harmful material. Filtering can reduce direct memorization pressure and the prevalence of unsafe patterns.

Data filtering is one safety layer. It cannot define all desired behavior. Some safety-relevant material is necessary for classification, moderation, refusal, threat understanding, or secure coding. Removing every unsafe concept would also remove the model's ability to discuss or recognize it.

The correct distinction is:

```text
training-data control
=> what patterns enter optimization and at what frequency

post-training
=> how the model should respond in target contexts

runtime authorization
=> what actions the deployed system may execute
```

PII (Personally Identifiable Information) and secret filtering should combine detectors with provenance, deletion paths, and memorization testing. A detector can miss novel formats. A refusal policy cannot undo the presence of a memorized secret.

### 8. Benchmark Decontamination

Evaluation assumes enough independence between training and test examples. Public benchmarks often appear on websites, repositories, tutorials, notebooks, leaderboards, or generated derivatives. Exact matching catches direct copies. Near-match detection is needed for reformatted questions, translated versions, answer explanations, or small perturbations.

Contamination changes the meaning of a score:

```text
independent evaluation
=> evidence of transfer

training overlap
=> possible recall or format familiarity
```

Perfect decontamination is rarely provable at web scale. The pipeline can reduce overlap, document the method, and use private or newly generated evaluations where independence matters.

### 9. Diversity Preservation

Cleaning can improve average quality while reducing coverage of minority styles, informal language, dialects, low-resource scripts, uncommon domains, errors, and adversarial inputs. A model trained only on polished text may fail on the distribution it is deployed to serve.

Let $r_k$ be the retained token share of class $k$ in a mutually exclusive source partition, with $\sum_{k=1}^{K}r_k=1$. A compact concentration diagnostic is the source entropy $H_{\mathrm{source}}$:

$$ H_{\mathrm{source}}=-\sum_{k=1}^{K}r_k\ln r_k $$

where $K$ is the number of partition classes. Overlapping tags require separate marginal diagnostics. A sharp fall in $H_{\mathrm{source}}$ indicates concentration into fewer classes. It is a warning, not a quality objective: high entropy can preserve noise, and low entropy may be intentional. Interpret it with language, date, register, geography, document length, and interaction-type coverage.

Diversity is not valuable as an abstract maximum. It is valuable when it preserves the range of structures and conditions the target system must handle.

### 10. Evaluating Cleaning Decisions

Dataset metrics are necessary but indirect. The strongest test is controlled model training.

```text
candidate cleaning policy
=> corpus variant
=> fixed proxy-model recipe
=> validation and downstream evaluation
=> keep, revise, or reject policy
```

Three evidence levels should be combined:

| Level | Examples | Question answered |
|---|---|---|
| Corpus diagnostics | Duplicate rate, quality score, language mix, PII rate, contamination overlap | Did the pipeline change the dataset as intended? |
| Proxy training | Validation loss, loss by domain, training stability | Does the corpus create stronger predictive signal? |
| Model behavior | Knowledge, coding, multilingual, robustness, memorization, safety | Did the changed signal improve the target model? |

Open data-curation efforts demonstrate this experimental principle by holding training recipes fixed while comparing filtering and mixture choices. The general lesson is durable: data quality claims should survive model-based ablation.

Public curation projects make cleaning experimentally inspectable. FineWeb documents web extraction, filtering, and deduplication choices. DataComp-LM compares curation strategies under controlled training recipes. Dolma and related open-model work expose processing code and corpus diagnostics. Their durable contribution is methodological: a filtering claim should be tested through the model it produces, not accepted from dataset statistics alone.

### 11. When Cleaning Should Stop

Cleaning has diminishing returns and opportunity cost. A practical stopping condition combines four signals:

```text
proxy-model gains plateau
+ risk metrics meet the deployment threshold
+ important diversity remains
+ marginal filtering cost exceeds expected model gain
```

The stopping point depends on the intended system. A public assistant, internal code model, legal search model, and low-resource-language model require different thresholds. The optimum corpus is conditional on the target.

### 12. Cleaning Failure Modes

| Observed failure | Cleaning mechanism | Wrong fix | Better fix |
|---|---|---|---|
| Model repeats boilerplate | Page chrome survived extraction or appears across mirrors | Increase sampling temperature | Improve extraction and near-duplicate removal |
| Minority-language quality falls after filtering | English-biased quality scorer rejects valid records | Add more translated English text | Use language-aware scoring and native evaluation |
| Benchmark scores look implausibly high | Test material or derivatives survived | Celebrate the gain | Audit overlap and replace compromised evaluations |
| Model is polished but brittle | Informal and noisy inputs were removed too aggressively | Add more encyclopedic data | Restore representative user language and perturbation data |
| Secrets can be extracted | Credentials or private records remained and were repeated | Rely on refusal tuning | Remove sources, test memorization, retrain or mitigate appropriately |
| Code capability falls | Generic text filters rejected code syntax and short files | Lower every threshold globally | Apply domain-specific parsers and quality models |

### 13. Key Takeaways

* Cleaning transforms the candidate corpus into a different training distribution.
* Quality filters are target-dependent estimators and create both false removals and false retention.
* Deduplication controls accidental gradient over-weighting while preserving meaningful recurrence.
* Safety, PII, and contamination filtering reduce specific risks but do not replace post-training or runtime enforcement.
* The stopping point balances model gain, risk, diversity, and marginal curation cost.


## Chapter V.4: Data Mixture and Token Budget

### 1. The Problem

A cleaned corpus is a stock of possible training material. Pretraining consumes a finite stream of tokens. The stream must allocate exposure across sources, domains, languages, quality levels, sequence lengths, and stages of training.

The primitive chain is:

```text
cleaned source distributions
=> sampling weights and finite token budget
=> training distribution
=> allocated learning pressure
```

Collection decides what is available. Cleaning decides what survives. Mixture decides what receives priority.

### 2. Mixture as the Training Distribution

The model learns from the tokens that actually enter the loss, not merely from how often each source is selected.

Let $z$ be the unit sampled by the data loader-such as a record, document window, or already-tokenized sequence. The item-level training distribution $p_{\mathrm{train}}(z)$ is:

$$
p_{\mathrm{train}}(z)=\sum_{k=1}^{K}\alpha_k p_k(z),
\qquad
\alpha_k\ge 0,
\qquad
\sum_{k=1}^{K}\alpha_k=1
\tag{eq V.4.1}
$$

where $p_k(z)$ is the distribution within source class $k$, and $\alpha_k$ is the probability of selecting that class. Raw corpus size does not determine $\alpha_k$: a small high-value source may be upsampled, while a massive noisy source may be downsampled.

Item share and token share are identical only when sampled items have equal effective length or when the sampler operates directly at token level. If $n_{\mathrm{tok}}(z)$ is the number of training tokens contributed by item $z$, the expected item length from source $k$ is:

$$
\mu_k=\mathbb{E}_{z\sim p_k}\left[n_{\mathrm{tok}}(z)\right]
\tag{eq V.4.2}
$$

The realized token share $\widetilde{\alpha}_k$ is then approximately:

$$
\widetilde{\alpha}_k
=
\frac{\alpha_k\mu_k}{\sum_{j=1}^{K}\alpha_j\mu_j}
\tag{eq V.4.3}
$$

where packing, truncation, masking, and rejected examples can further change the realized share. For a total token budget $N_{\mathrm{tok}}$, the expected source exposure $N_k$ is:

$$
N_k\approx \widetilde{\alpha}_k N_{\mathrm{tok}}
\tag{eq V.4.4}
$$

This distinction prevents a document-level sampling weight from being mistaken for a token-level allocation. The model learns from realized target-token exposure, not from source-selection probabilities alone.

```text
Source-selection probabilities determine which items are sampled
Realized token shares determine how much training pressure each source actually contributes.
```

### 3. Token Budget as Finite Optimization Pressure

The total token budget $N_{\mathrm{tok}}$ is the number of target tokens processed across the training run. It is different from unique corpus size.

```text
corpus size
=> how much distinct material is available

token budget
=> how much exposure optimization receives
```

A corpus may be larger than the budget, so much of it is seen once or not at all. A budget may exceed the unique corpus, requiring intentional repetition. Some high-value sources may repeat many times while broad web data is sampled sparsely.

The budget interacts with model configuration $\kappa_{\mathrm{cfg}}$. A large model trained for too few tokens may remain undertrained relative to its capacity. A small model exposed to a very broad mixture may lack capacity to preserve all useful structure. More tokens create more learning opportunity, but increase compute and eventually yield smaller marginal gains.

A simplified planning objective is to choose the configuration $\kappa_{\mathrm{cfg}}$, mixture weights $\boldsymbol{\alpha}$, and token budget $N_{\mathrm{tok}}$ that maximize expected utility $U$:

$$
\max_{\kappa_{\mathrm{cfg}},\boldsymbol{\alpha},N_{\mathrm{tok}}}
U\!\left(\text{capability},\text{risk},\text{lifecycle cost}\right)
\tag{eq V.4.5}
$$

The utility function is not directly known. It is approximated through pilot runs, evaluation portfolios, infrastructure measurements, and assumptions about lifetime serving volume. The equation exposes the allocation problem: model scale, data exposure, risk, training cost, and serving economics cannot be optimized independently.

### 4. Source Weight Becomes Gradient Pressure

The causal bridge is:

```text
source weight
=> sampling probability
=> token frequency in batches
=> contribution to loss
=> contribution to gradient updates
```

Suppose code is 5% of retained corpus tokens, while the training plan targets a realized code token share $\widetilde{\alpha}_{\mathrm{code}}=0.15$. Code is then intentionally repeated relative to its retained share. That increases pressure toward syntax, APIs, structured transformation, and program patterns. The result is not guaranteed because source quality, model capacity, and optimization still matter.

Mixture design is therefore a capability strategy expressed as a probability distribution.

### 5. Capability Trade-offs

| Increased exposure | Likely pressure | Main trade-off |
|---|---|---|
| Broad web | Coverage of common topics, styles, and intents | Noise and generic web patterns |
| Edited long-form text | Coherence, argument, narrative, sustained style | Scarcity, rights, and reduced topic breadth |
| Code | Programming syntax, APIs, structured generation | Budget taken from natural-language and other domains |
| Technical and academic text | Formal concepts, notation, scientific language | Narrow register and extraction artifacts |
| Math and verifiable tasks | Symbolic patterns, decomposition, solution formats | Contamination and artificial task distribution |
| Multilingual data | Language-specific and cross-lingual capability | Severe competition between languages and domains |
| Dialogue and instructions | Interaction and task-following patterns | Premature assistant style in a broad base model |
| Synthetic data | Targeted gap repair and rare cases | Generator bias, repetition, and unverified errors |

The table describes pressure, not deterministic outcomes. A source can contain several signals, and capabilities can transfer across domains. Code may strengthen structured reasoning, multilingual data may share concepts and representations, books may improve more than style. Mixture experiments reveal the net effect.

### 6. Quality-Adjusted Exposure

Retained examples do not all deserve equal exposure. A rare, coherent technical document may provide more useful learning signal than another copy of low-quality or repetitive web text. Quality weighting changes the sampling distribution without changing the retained corpus.

Given a base distribution $p_{\mathrm{base}}(z)$ and a non-negative priority weight $w(z)$, one quality-adjusted sampling distribution $p_{\mathrm{sample}}(z)$ is:

$$
p_{\mathrm{sample}}(z)
=
\frac{w(z)p_{\mathrm{base}}(z)}
{\mathbb{E}_{z'\sim p_{\mathrm{base}}}[w(z')]}
\tag{eq V.4.6}
$$

The denominator normalizes the distribution. Higher $w(z)$ increases expected exposure, lower $w(z)$ suppresses it.

The difficult object is the weight $w(z)$. Any scorer imports assumptions about usefulness, style, domain, language, safety, and target capability. A scorer that systematically favors one register or language turns that preference into gradient pressure. Quality weighting must therefore be evaluated through diversity, domain coverage, held-out loss, downstream capability, and failure behavior rather than treated as an objective measure of truth.

### 7. Multilingual Allocation

Equal token budgets do not necessarily provide equal amounts of linguistic content. Multilingual allocation must therefore account for both what each language’s data covers and how efficiently the tokenizer represents it.

Language allocation is a nested mixture problem. A top-level language share must be divided across domains, registers, and quality bands.

```text
language share
=> domain share inside language
=> source quality inside domain
=> realized token exposure
```

A language can receive a visible aggregate share while remaining weak in code, science, law, dialogue, or local knowledge. Tokenization also changes effective exposure: equivalent content may consume more positions in one language than another.

A rough exposure-efficiency relation $E_{\ell}$ is:

$$ E_{\ell}\propto\frac{N_{\ell}}{\rho_{\ell}} $$

where $N_{\ell}$ is the language’s token budget and $\rho_{\ell}$ is mean tokens per aligned segment on a fixed comparable corpus, normalized to a stated reference. The tokenizer, corpus, segment unit, and reference determine $\rho_{\ell}$. This planning relation shows why equal token counts can expose unequal amounts of comparable content. It is not a universal quality law.

### 8. Intentional Repetition

Deduplication removes accidental repetition. Mixture design introduces intentional repetition.

Rare, high-quality sources may need multiple passes to create enough pressure. Repetition becomes harmful when the model memorizes passages, narrows toward one style, or receives little new information from additional exposure.

```text
insufficient exposure
=> weak acquisition

useful repetition
=> reinforce high-value structure

excessive repetition
=> memorization, overfitting, and reduced diversity
```

The relevant unit may be a document, domain, or semantic pattern rather than a whole dataset epoch. Large mixtures often have no single meaningful global epoch because sources have different sizes and sampling weights.

### 9. Mixture Scheduling

The training mixture does not have to remain fixed throughout pretraining. A lab may train an initial checkpoint on one mixture $M_1$, then continue from that checkpoint on a later mixture $M_2$. The two mixtures may use the same source pools with different sampling weights, introduce different datasets, or do both.

```text
initial parameters + mixture M1
=> checkpoint θ1

checkpoint θ1 + mixture M2
=> checkpoint θ2
```

An early phase may use a broad distribution to establish general language structure. Later phases may increase high-quality, long-context, code, mathematical, multilingual, or synthetic data. This remains pretraining as long as the model continues optimizing next-token prediction over a pretraining stream.


Let $\alpha_k(s)$ be the source weight at training step $s$. The scheduled training distribution $p_{\mathrm{train}}(z\mid s)$ is:

$$
p_{\mathrm{train}}(z\mid s)=\sum_{k=1}^{K}\alpha_k(s)p_k(z)
\tag{eq V.4.7}
$$

A changing schedule can focus learning, but order effects make it harder to attribute outcomes. Late narrow data may overwrite or suppress earlier behavior. Early low-quality exposure may consume capacity or alter the optimization path. The schedule is therefore part of the recipe, not an implementation detail.

### 10. Mixture Design Versus Post-Training

Pretraining and post-training use data for different transformations.

```text
pretraining mixture
=> broad statistical capability and representation

post-training distribution
=> behavior selection in target interactions
```

A base model can contain strong coding knowledge yet fail to answer a coding request clearly. Post-training can make the capability easier to elicit. Post-training cannot cheaply create broad missing knowledge that never received enough pretraining pressure.

Dialogue-like data may appear in both stages, but its role differs. In pretraining it contributes to the general next-token distribution. In post-training it is selected and formatted to move behavior toward a target assistant policy.

### 11. Measuring Mixture Quality

Mixture quality is an empirical question. Controlled proxy runs are the main instrument:

```text
fixed configuration
+ fixed token budget
+ fixed optimizer recipe
+ different mixture
=> compare validation and downstream behavior
```

Evaluation should be stratified. An average score can hide gains in one domain and losses in another. Useful views include:

| View | Purpose |
|---|---|
| Loss by source and domain | Detect where prediction improves or degrades |
| Capability evaluations | Measure target knowledge, code, math, language, and long-context behavior |
| Memorization tests | Detect excessive repetition |
| Safety and bias probes | Detect harmful distributional shifts |
| Calibration and robustness | Detect confidence and shift sensitivity |
| Cost per gain | Decide whether added tokens or data work justify the improvement |

A mixture can be Pareto-dominated: another mixture improves all relevant targets at the same cost. More often, mixture design exposes a frontier where gains in one capability consume budget or quality elsewhere. The chosen point depends on the target product.

Historically disclosed training mixtures show why raw source size and training weight must be separated. Published recipes for models such as GPT-3 and early LLaMA variants deliberately resampled higher-value sources instead of following corpus size mechanically. More recent frontier reports often disclose strategic emphasis-such as code or multilingual data-without publishing the full mixture. The unknown portion should remain unknown rather than reconstructed from capability impressions.

### 12. Mixture Failure Modes

| Observed failure | Mixture mechanism | Wrong fix | Better fix |
|---|---|---|---|
| Strong English, weak other languages | English dominates high-quality exposure | Add vocabulary entries only | Increase quality-adjusted language and domain exposure |
| Good code completion, weak prose | Code was oversampled relative to product goal | Add more coding benchmarks | Rebalance mixture and evaluate cross-domain regression |
| Memorized benchmark solutions | Public task data repeated or contaminated the stream | Increase post-training | Remove overlap and reduce repeated exposure |
| Broad facts, weak long-form coherence | Short web fragments dominate sequence construction | Increase output length at inference | Add long-form sources and suitable long sequences |
| Synthetic style collapse | Generated examples receive excessive weight | Generate more variants from the same model | Diversify generators, sources, and verification, cap exposure |
| Late training damages general capability | Narrow final mixture creates forgetting or behavior shift | Extend the same phase | Rebalance schedule, branch earlier checkpoint, or mix replay data |

### 13. Key Takeaways

* The training mixture separates source-selection probabilities $\alpha_k$, realized target-token shares $\widetilde{\alpha}_k$, and planned token exposure $N_k/N_{\mathrm{tok}}$, none is determined by raw corpus size alone.
* A finite token budget allocates learning pressure, every increased source share creates an opportunity cost.
* Quality-aware weighting can improve useful density but imports the biases of its scoring function.
* Deduplication removes accidental repetition, mixture design controls intentional repetition.
* The correct mixture is determined through controlled training and a target-specific capability frontier.


## Chapter V.5: Pretraining the Base Model in Practice

### 1. The Problem

Configuration, tokenizer, cleaned data, mixture, and token budget define a training plan. Pretraining must turn that plan into a parameter state across billions or trillions of token positions, many accelerators, long runtimes, finite precision, and frequent component failures.

The primitive chain is:

```text
training plan
=> distributed optimization trajectory
=> monitored checkpoint sequence
=> selected base checkpoint
```

The next-token objective is already known. The new problem is deriving a feasible recipe, executing it without changing its meaning, and deciding when further compute has lower value than another intervention.

### 2. The Pretraining Objective

Let token sequence $x=(x_1,\ldots,x_T)$ be sampled from $p_{\mathrm{train}}$. The pretraining objective $\mathcal{L}_{\mathrm{pre}}(\theta)$ is:

$$
\mathcal{L}_{\mathrm{pre}}(\theta)=\mathbb{E}_{x\sim p_{\mathrm{train}}}\left[-\sum_{t=1}^{T}\ln q_\theta(x_t\mid x_{<t})\right]
\tag{eq V.5.1}
$$

Executing this compact equation requires a system that repeatedly:

```text
samples records
=> tokenizes and packs sequences
=> forms distributed batches
=> runs forward computation
=> aggregates token loss
=> backpropagates gradients
=> updates parameters
=> evaluates state
=> saves recoverable checkpoints
```

Any stage can silently change the effective objective. A loader bug alters $p_{\mathrm{train}}$. Incorrect masks change the prediction problem. Numerical overflow corrupts gradients. Inconsistent workers change the update. A training run is correct only when the implemented computation, data stream, and measured state remain aligned.

### 3. Tokenizer Construction as a Training Decision

Part II explained why text must become tokens. Pretraining in reality must choose the tokenizer that defines those tokens.

A tokenizer is trained or constructed from a corpus and a set of rules:

```text
tokenizer corpus
+ normalization
+ segmentation algorithm
+ vocabulary size
+ byte or character fallback
+ special tokens
=> token mapping
```

The tokenizer corpus should represent the languages, code, symbols, and formats the model is expected to learn. A vocabulary optimized almost entirely for English may fragment another language into many more tokens. This **fertility** difference changes cost and learning pressure.

For a sample in language $\ell$, let $C_{\ell}$ be its character count and $n_{\mathrm{tok},\ell}$ the number of tokens produced by the tokenizer. A simple fertility diagnostic $f_{\ell}$, measured as tokens per character, is:

$$ 
f_{\ell}=\frac{n_{\mathrm{tok},\ell}}{C_{\ell}} 
\tag{eq V.5.2}
$$

Higher $f_{\ell}$ means more token positions, more context consumption, and more compute for the same character count. Character count is not a universal information measure across scripts, so fertility is a diagnostic rather than a quality score.

Vocabulary size creates a trade-off:

```text
larger vocabulary
=> fewer tokens for frequent patterns
=> larger embedding and output matrices
=> more sparse lexical allocation

smaller vocabulary
=> smaller lexical matrices
=> longer sequences
=> more recurrent use of shared fragments
```

Byte fallback improves coverage because arbitrary strings remain representable. It can still be inefficient for underrepresented scripts, rare names, long numbers, or code fragments. Special tokens define control conventions such as document boundaries, roles, tool calls, and padding, changing them after training is not cosmetic because their embeddings and learned protocols belong to the checkpoint.

The tokenizer therefore connects stored text to realized token exposure, sequence length, training compute, multilingual and code behavior, and runtime context consumption.

### 4. Configuration, Parameter Count, and Active Compute

A training recipe begins with a model shape that can be afforded. For a dense decoder-only Transformer with tied input-output embeddings, grouped-query attention, a gated FFN, and two normalization scale vectors per block, the following architecture-specific parameter-count approximation defines $N_{\theta,\mathrm{dense}}$:

$$ 
N_{\theta,\mathrm{dense}}\approx N_{\theta,\mathrm{embed}}+L\left(N_{\theta,\mathrm{attQO}}+N_{\theta,\mathrm{attKV}}+N_{\theta,\mathrm{FFN}}+N_{\theta,\mathrm{norm}}\right) 
\tag{eq V.5.3}
$$

where $N_{\theta,\mathrm{embed}}$ counts the tied input-embedding and output-projection parameters, $L$ is the number of Transformer blocks, and $N_{\theta,\mathrm{attQO}}$, $N_{\theta,\mathrm{attKV}}$, $N_{\theta,\mathrm{FFN}}$, and $N_{\theta,\mathrm{norm}}$ count the query and attention-output projections, key and value projections, feed-forward parameters, and normalization parameters in one block. Here $d_h=d_{\mathrm{head}}$ is the per-head Key/Value width and $n_{\mathrm{kv}}$ is the number of Key/Value heads. Expanding the same approximation gives:

$$ 
N_{\theta,\mathrm{dense}} \approx |\mathcal{V}|d_{\mathrm{model}} + L\left(2d_{\mathrm{model}}^2 + 2d_{\mathrm{model}}n_{\mathrm{kv}}d_h + 3d_{\mathrm{model}}d_{\mathrm{FFN}} + 2d_{\mathrm{model}}\right) 
\tag{eq V.5.4}
$$

where:

- $|\mathcal{V}|d_{\mathrm{model}}$: tied token embedding and output projection
- $2d_{\mathrm{model}}^2$: Query and output projections $W_Q$ and $W_O$
- $2d_{\mathrm{model}}n_{\mathrm{kv}}d_h$: Key and Value projections $W_K$ and $W_V$
- $3d_{\mathrm{model}}d_{\mathrm{FFN}}$: gate, up, and down projections of a modern gated FFN such as SwiGLU
- $2d_{\mathrm{model}}$: two normalization scale vectors per Transformer block


Biases, routers, auxiliary heads, positional parameters, and implementation-specific terms are omitted. With full multi-head attention, $n_{\mathrm{kv}}=n_h$ and $n_h d_h=d_{\mathrm{model}}$, so the attention terms reduce to the familiar $4d_{\mathrm{model}}^2$ per layer.

The approximation exposes two planning facts. Parameter count grows linearly with depth $L$ and approximately quadratically with residual width $d_{\mathrm{model}}$. The gated FFN is often the largest parameter component because it expands the residual stream and uses three large projections.

Parameter count $N_{\theta,\mathrm{total}}$ measures stored learned values. Active parameter count $N_{\theta,\mathrm{active}}$ measures how many participate in processing one token. Dense and mixture-of-experts architectures relate these quantities differently.

### 5. Dense and MoE Training Accounting

Part IV established the architectural distinction. A dense token-wise sublayer executes one shared FFN for every token. A sparse MoE sublayer routes each token representation to only $k$ of $N_{\mathrm{exp}}$ available experts and combines the selected expert outputs.

Pretraining in reality must now keep three quantities separate:

```text
total parameters
=> learned values that exist in the model

active parameters per token
=> parameters that participate in one token's forward path

trainable parameter state
=> parameters whose weights, gradients, and optimizer state must be maintained during training
```

Dense models keep total and active parameter counts relatively close because most block parameters execute for every token. Sparse MoE deliberately separates them.

For one simplified MoE token-wise sublayer with router parameter count $N_{\mathrm{router}}$, $N_{\mathrm{exp}}$ equally sized experts, $N_{\mathrm{expert}}$ parameters per expert, and top-$k$ routing:

$$
\begin{aligned}
N_{\mathrm{MoE,total}}
&\approx
N_{\mathrm{router}}
+
N_{\mathrm{exp}}N_{\mathrm{expert}},\\
N_{\mathrm{MoE,active}}
&\approx
N_{\mathrm{router}}
+
kN_{\mathrm{expert}}.
\end{aligned}
\tag{eq V.5.5}
$$

At full-model level, shared embeddings, attention, normalization, dense layers, shared experts when present, and other parameters must be added to both quantities, and the MoE terms must be summed across all MoE blocks. Architectures with heterogeneous expert sizes or routing rules require corresponding layer-specific terms.

When $N_{\mathrm{exp}}\gg k$ and expert banks contain a large share of model parameters, the full-model relation introduced in Part IV can hold: $N_{\theta,\mathrm{active}}\ll N_{\theta,\mathrm{total}}$.

The parameter-associated training arithmetic for token budget $N_{\mathrm{tok}}$ is therefore roughly governed by active rather than total parameters:

$$
C_{\mathrm{param}}
\propto
N_{\theta,\mathrm{active}}N_{\mathrm{tok}}
\tag{eq V.5.6}
$$

This is a planning proxy, not a complete training-cost model. Sequence-dependent attention, activation movement, recomputation, router work, expert communication, optimizer updates, precision, and hardware utilization add separate costs.

The distinction changes different resources in different ways:

| Resource | Primary scaling object |
|---|---|
| Parameter-associated forward/backward arithmetic per token | Active parameters and routed expert assignments |
| Stored model weights | Total stored parameters |
| Recoverable checkpoint size | Total checkpointed parameter and training state |
| Gradients and optimizer state | Total trainable parameters, subject to sharding and implementation |
| Expert activation buffers | Number and distribution of routed token assignments |
| Expert communication | Expert placement, top-$k$, traffic skew, and network topology |

Sparse activation therefore does not make inactive experts disappear. Every expert remains part of the model state. When trainable, its parameters belong to the optimization and checkpoint state even though a particular token executes only selected experts. An expert receiving no routed tokens in a particular routing group may receive no data gradient from that group, but its parameters still exist and may be updated by other tokens and later batches.

MoE therefore trades one resource profile for another:

```text
less parameter-associated arithmetic per token
+ much larger stored parameter capacity
+ router and dispatch work
+ expert-state memory
+ communication and imbalance risk
```

Dense and MoE models occupy different points on the capacity, arithmetic, memory, and communication surface.

### 6. The Training Recipe

A pretraining recipe is a coupled decision system.

| Component | Main responsibility |
|---|---|
| Configuration $\kappa_{\mathrm{cfg}}$ | Capacity, active compute, memory shape, and communication |
| Tokenizer and mixture | Token stream, lexical efficiency, and source exposure |
| Sequence construction and batch | Context boundaries, masks, packing efficiency, and gradient noise |
| Optimizer, schedule, and precision | Update dynamics, numerical range, speed, and stability |
| Parallelism and infrastructure | Placement of data, tensors, layers, sequences, and experts |
| Checkpoint and evaluation policy | Recovery, branching, selection, and stopping evidence |

The choices interact. Longer sequences raise activation memory and attention work; more experts require routing and expert placement; wider matrices increase communication; larger batches change both utilization and optimization. A recipe must therefore be evaluated as one configuration, not as independent knobs.

### 7. Tokenization, Sharding, and Packing
Training data is tokenized into shards for distributed loading. Packing combines variable-length records into fixed-length windows, reducing padding but creating boundary decisions:

```text
preserve document boundary
=> less synthetic adjacency

concatenate with separators
=> higher packing efficiency

sample long windows
=> more long-range evidence at greater cost
```

Attention masks, loss masks, and position handling must match the policy. The loader must also preserve mixture weights and data position across retries and restarts; otherwise sharding mechanics silently change the realized training distribution.

### 8. Global Batch, Gradient Noise, and Update Scale

Suppose each independent data-parallel replica processes $B_{\mathrm{replica}}$ sequences and gradients accumulate for $N_{\mathrm{accum}}$ microsteps across $N_{\mathrm{DP}}$ replicas. The approximate global batch $B_{\mathrm{global}}$ is:

$$
B_{\mathrm{global}}=B_{\mathrm{replica}}N_{\mathrm{DP}}N_{\mathrm{accum}}
\tag{eq V.5.7}
$$

Model-parallel partitions cooperate on the same examples and do not multiply the batch. With $T_{\mathrm{train}}$ target positions per sequence, tokens per update are approximately $B_{\mathrm{global}}T_{\mathrm{train}}$, adjusted for masks and padding.

A larger batch reduces stochastic variation in the gradient estimate and often improves hardware utilization. Past a useful scale, it can reduce the number of parameter updates per token budget and require learning-rate or schedule changes. Gradient accumulation raises the effective batch without storing all microbatches simultaneously, but it delays updates and does not remove model-parallel communication.

The relevant choice is not “largest batch that fits.” It is the batch that gives stable optimization and high useful throughput for the target run.


### 9. Optimizer State and Learning-Rate Dynamics

The optimizer converts the current gradient $g_t$ and accumulated optimizer state into the next parameter state $\theta_{t+1}$. A simplified AdamW update is:

$$
\begin{aligned}
m_t &= \beta_1m_{t-1}+(1-\beta_1)g_t,\\
v_t &= \beta_2v_{t-1}+(1-\beta_2)g_t^2,\\
\widehat m_t &= \frac{m_t}{1-\beta_1^t},\\
\widehat v_t &= \frac{v_t}{1-\beta_2^t},\\
\theta_{t+1}
&=
(1-\eta_t\lambda)\theta_t
-
\eta_t\frac{\widehat m_t}{\sqrt{\widehat v_t}+\epsilon}.
\end{aligned}
\tag{eq V.5.8}
$$

where:

- $m_t$ and $v_t$: moving first and second moments of the gradient;
- $\beta_1$ and $\beta_2$: decay factors controlling how quickly those moments change;
- $\widehat m_t$ and $\widehat v_t$: bias-corrected moments;
- $\eta_t$: learning rate at step $t$;
- $\lambda$: decoupled weight-decay strength;
- $\epsilon$: numerical stabilizer.

The first moment smooths update direction. The second moment rescales coordinates according to recent gradient magnitude. Weight decay contracts parameters independently of the normalized gradient step. Optimizer moments affect future updates, so exact recovery requires them as well as $\theta_t$.

A clipped gradient $\widetilde g_t$ with norm threshold $\tau$ is:

$$
\widetilde g_t
=
g_t\min\left(1,\frac{\tau}{\lVert g_t\rVert_2}\right)
\tag{eq V.5.9}
$$

When clipping is enabled, the clipped gradient $\widetilde g_t$ replaces $g_t$ in the moment updates. Clipping limits the influence of an isolated spike, persistent clipping indicates a deeper problem in data, loss scaling, configuration, or numerical stability.

Learning-rate warmup limits early updates while activations, gradients, and moments stabilize. Later decay supports finer movement as the trajectory matures. A schedule that rises too quickly can damage the run, one that decays too early can waste the remaining token budget.

### 10. Distributed Parallelism

No single device may fit the model, optimizer state, activations, and batch. Different objects are partitioned:

| Parallelism | Partitioned object | Main cost |
|---|---|---|
| Data parallelism | Training examples | Gradient synchronization |
| Tensor parallelism | Matrix dimensions and operations | Frequent intra-layer communication |
| Pipeline parallelism | Transformer block ranges | Bubbles and schedule complexity |
| Sequence/context parallelism | Sequence-related activations or work | Cross-partition communication |
| Expert parallelism | MoE experts | Token routing and all-to-all exchange |
| Optimizer sharding | Parameters, gradients, and optimizer state | Gather and reduce operations |

The parallelism plan must fit the training state, keep devices doing useful work, limit communication and bubbles, and recover from component failure. Adding devices reduces local memory pressure but can lower efficiency when synchronization or idle time grows faster than useful work.

The relevant throughput is training **goodput**: valid target tokens processed per unit time after communication, padding, recomputation, failures, and discarded work.

### 11. Training Infrastructure as a Constraint System

Distributed training runs through a hierarchy of device memory, scale-up links, scale-out networks, storage, compiler kernels, power, and cooling.

```text
fetch local state
=> exchange partitioned state
=> compute
=> synchronize or route
=> write recoverable state
```

A mathematically valid mapping can be physically poor. Tensor, pipeline, expert, and data parallelism each trade local memory or compute for communication and scheduling cost. Compiler coverage determines whether the intended precision and operators execute efficiently; checkpoint systems determine recoverability; fleet health determines sustained goodput.

These constraints bound feasible width, depth, sequence length, batch size, expert count, and wall-clock completion probability. Products change faster than these physical dependencies.

### 12. Memory Accounting

Training memory contains persistent model state, saved activations, temporary computation workspaces, and communication buffers.

For $N_{\theta,\mathrm{trainable}}$ trainable parameters, a component-accounting estimate of persistent-state memory $M_{\mathrm{persistent}}$ is:

$$
M_{\mathrm{persistent}}
\approx
\frac{N_{\theta,\mathrm{trainable}}\left(b_w+b_g+b_m+b_v+b_{\mathrm{master}}\right)}{8}
\tag{eq V.5.10}
$$

where:

- $b_w$ and $b_g$: bits used for stored weights and gradients;
- $b_m$ and $b_v$: bits used for the two Adam-like moment states;
- $b_{\mathrm{master}}$: bits used for a higher-precision master weight copy, or zero when absent.

This component equation is more durable than one universal bytes-per-parameter claim. Precision policy, optimizer implementation, sharding, offload, and whether master weights exist determine the actual number.

For MoE, $N_{\theta,\mathrm{trainable}}$ in this persistent-state equation tracks the full trainable parameter state, not the smaller parameter subset activated for one token. Sparse expert activation reduces parameter-associated arithmetic per token, but every trainable expert weight and its required optimizer state still has to exist somewhere in the training system. Sharding and offload change per-device residency; they do not turn total expert state into active expert state. This is why an MoE model can have relatively modest active compute while still having a very large checkpoint and optimizer footprint.

Activation memory grows with microbatch size, sequence length $T_{\mathrm{train}}$, model width, block count, and the intermediate tensors retained for backward computation. Temporary kernel workspaces, collective-communication buffers, expert-routing buffers, fragmentation, and framework bookkeeping further reduce usable capacity.

Activation checkpointing trades memory for computation:

```text
store more activations
=> less recomputation, greater memory use

store fewer activations
=> more recomputation, lower memory use
```

Part V introduces a new synthetic production-planning configuration. It is not a continuation of Part IV’s local shape illustrations; it exists to connect parameter count, training state, memory, artifact, and serving decisions.

For a running synthetic example with $L=32$, $d_{\mathrm{model}}=4096$, $d_{\mathrm{FFN}}=11008$, $|\mathcal{V}|=128{,}000$, $n_h=32$, $n_{\mathrm{kv}}=8$, and $d_h=128$, the parameter approximation gives about $6.2$ billion parameters. If weights and gradients use 16 bits while both optimizer moments and master weights use 32 bits, persistent unsharded state is about $99$ decimal GB, or about $92$ GiB, before activations, workspaces, buffers, metadata, or redundancy. The running example uses decimal GB unless stated otherwise. Sharding changes per-device memory, not the total state that must exist somewhere.

Memory accounting determines more than whether the model fits. It constrains sequence length, microbatch size, precision, sharding, recomputation, throughput, and numerical stability.

### 13. MoE Dispatch, Capacity, and Load Balance

Part IV established how an MoE router scores experts, selects a sparse set $\mathcal{S}_k(x)$, executes the selected $\mathrm{FFN}_e$, and combines their outputs. The training-system problem begins after that architectural selection: many token assignments must be dispatched to finite expert compute and memory across physical devices without allowing a few experts to become persistent bottlenecks.

Suppose $N_{\mathrm{batch}}$ token representations enter one MoE layer in a routing group, the layer has $N_{\mathrm{exp}}$ experts, and each token selects $k$ experts. The average number of expert assignments per expert is:

$$
\overline n_{\mathrm{assign}}
=
\frac{kN_{\mathrm{batch}}}{N_{\mathrm{exp}}}.
\tag{eq V.5.11}
$$

Actual routing is not uniform. Token-dependent specialization can send far more than this average to one expert and far less to another.

In a capacity-limited implementation, a planning capacity $C_e$ for expert $e$ can be defined with capacity factor $c_{\mathrm{cap}}\ge 1$:

$$
C_e
\approx
\left\lceil
c_{\mathrm{cap}}\,\overline n_{\mathrm{assign}}
\right\rceil
=
\left\lceil
c_{\mathrm{cap}}
\frac{kN_{\mathrm{batch}}}{N_{\mathrm{exp}}}
\right\rceil.
\tag{eq V.5.12}
$$

A larger $c_{\mathrm{cap}}$ tolerates more skew but reserves more memory and compute for imbalance. When assignments exceed the chosen capacity, an implementation may drop, reroute, delay, or otherwise handle excess work. Other systems use dropless routing and absorb the skew through variable work instead. The exact policy is architectural and systems specific.

Training often adds pressure against persistent router collapse. One common, but non-universal, auxiliary load-balance objective $\mathcal{L}_{\mathrm{balance}}$ is:

$$
\mathcal{L}_{\mathrm{balance}}
=
\lambda_{\mathrm{bal}}N_{\mathrm{exp}}
\sum_{e=1}^{N_{\mathrm{exp}}}
f_e\overline p_e
\tag{eq V.5.13}
$$

where:

- $f_e$: fraction of routed expert assignments dispatched to expert $e$;
- $\overline p_e$: mean pre-top-$k$ router probability assigned to expert $e$;
- $\lambda_{\mathrm{bal}}$: strength of the balance pressure.

If traffic collapses onto a few experts, the objective grows. Minimization encourages broader utilization while the main language-model objective can still support specialization. Exact methods vary: systems may use auxiliary losses, routing biases, capacity rules, shared experts, alternative normalizations, or other balancing mechanisms. Excessive balance pressure can suppress useful specialization, while weak pressure can leave nominal expert capacity physically unusable.

Expert parallelism turns this statistical routing decision into network traffic. Token activations must reach the devices holding their selected experts, expert computation must run there, and outputs must return to the residual path. Backward computation follows the corresponding distributed graph. With top-$k$ routing, the number and destination of assignments therefore affect all-to-all volume, buffers, stragglers, and device utilization.

```text
learned router distribution
=> token-to-expert assignments
=> dispatch across expert placement
=> local expert computation
=> return traffic
=> gradient and optimizer consequences
```

Load balance is therefore both a learning and a systems problem. Router gradients shape specialization. Capacity policy determines how skew is handled. Expert placement determines which assignments become expensive network transfers. Fleet topology determines whether a mathematically sparse layer is physically efficient.

The same trained router remains active during inference. The weights are fixed, but token-dependent routing remains input-dependent, so skew becomes a serving utilization and tail-latency problem. Chapter V.11 owns that deployment consequence.

### 14. Pilot Runs and Compute-Optimal Configuration

A full run is too expensive to be the first test. Pilot experiments answer different questions:

```text
small models and data variants => compare corpus and mixture choices
short target-shape runs       => test optimization and memory
reduced clusters              => validate communication and recovery
several sizes and budgets     => estimate marginal quality per compute
```

A common empirical fitted relation is:

$$
\mathcal{L}_{\mathrm{val}}(N_{\theta},N_{\mathrm{tok}})
\approx
\mathcal{L}_{\infty}
+a_{\mathrm{scale}}N_{\theta}^{-\alpha}
+b_{\mathrm{scale}}N_{\mathrm{tok}}^{-\beta}.
\tag{eq V.5.14}
$$

The parameter convention, coefficients, exponents, and asymptote belong to the fitted architecture, tokenizer, data distribution, and training regime. The relation estimates a local allocation trade-off; it does not prove full-run behavior after changes in data quality, routing, sequence length, or optimization.

### 15. Checkpoints as Recoverable State

A recoverable checkpoint may contain:

```text
model parameters
+ optimizer moments
+ learning-rate scheduler
+ random-number state
+ token and step counts
+ data-loader position
+ configuration and tokenizer identity
```

Saving only inference weights is insufficient for exact continuation. Checkpoint frequency balances storage and I/O cost against expected lost work after a failure.

Intermediate checkpoints create an ordered history of learned states. They enable rollback, branching, evaluation, changed data schedules, context extension, learned compression, and post-training experiments.

### 16. Context Extension and Continued Pretraining

Context extension is an optional checkpoint-producing phase, not a configuration flag applied at deployment.

A model initially trained with $T_{\mathrm{train}}^{(0)}$ may later be continued with a longer sequence length $T_{\mathrm{train}}^{(1)}$. This can require changed positional scaling, long-sequence data, altered batch and parallelism plans, lower update rates, and targeted evaluation.

```text
base checkpoint
+ positional treatment
+ long-context data and packing
+ continued optimization
=> extended-context checkpoint
```

The runtime limit can be raised only after the artifact and server can support the memory demand. Even then, $T_{\mathrm{effective}}$ must be measured through retrieval, distraction, synthesis, and position-sensitive tests. A larger accepted window is not proof of useful long-context behavior.

Continued pretraining also supports domain adaptation or freshness. Because it changes weights, it can improve target knowledge while causing forgetting, style drift, or capability imbalance. It therefore creates a new checkpoint that must pass the full evaluation control plane.

### 17. The Base Model Is a Selected Checkpoint

The final step is not automatically the best base model. Selection compares loss by source and domain, capability balance, calibration, memorization, downstream trainability, and marginal cost. The selected learned state is $\theta_{\mathrm{base}}$ before assistant-specific behavior shaping. Later checkpoints may cost more while improving the wrong portfolio.

### 18. Continue, Branch, or Stop

Continue while expected capability value exceeds incremental compute, time, risk, and opportunity cost. Branch when one checkpoint supports competing data schedules, context extensions, compression experiments, or post-training paths. Roll back after corruption or instability. Stop when gains plateau or the remaining budget has greater expected value in another lifecycle layer.

Training and serving economics differ. A larger model may justify expensive training yet remain uneconomic at deployment volume; additional training tokens may make a smaller model cheaper over its lifetime. The decision should consider qualified output, not training FLOPs alone.

### 19. Pretraining Failure Modes

| Observed failure | Responsible mechanism | Wrong fix | Better fix |
|---|---|---|---|
| Smooth loss, weak capability | Wrong stream, tokenizer, mixture, or masking | Add identical compute | Audit tokenization, data, masks, and evaluations |
| Loss spike | Bad batch, precision failure, or unstable update | Ignore because loss later falls | Localize the step and restore if state was damaged |
| Poor throughput | Data, communication, bubbles, memory, or expert imbalance | Add devices blindly | Profile goodput and revise mapping |
| Capability imbalance | Source weights or schedule drift | Change the system prompt | Correct mixture or choose another checkpoint |
| Cannot resume coherently | Missing optimizer, RNG, scheduler, or data position | Save weights more often | Save complete recoverable state |
| MoE expert collapse | Router concentration or insufficient capacity | Increase expert count alone | Fix routing pressure, capacity, placement, and monitoring |

### 20. Key Takeaways

* Pretraining is a coupled distributed optimization and decision system, not only repeated next-token loss.
* Tokenizer, data exposure, model capacity, sequence length, optimizer state, precision, and hardware form one allocation problem.
* Dense and MoE models require separate accounting for total, active, and trainable parameters, plus routing, memory, optimizer state, and communication.
* Pilot runs, complete checkpoints, and portfolio evaluation determine whether to continue, branch, select, or stop.
* The base model is an evidence-selected learned state whose value depends on capability gained per total lifecycle cost.


## Chapter V.6: Post-Training - From Base Model to Assistant

### 1. The Problem

A base checkpoint models broad continuations from its pretraining distribution. A product needs a narrower interaction policy: follow instructions, answer in the requested format, use available tools correctly, express uncertainty, refuse or redirect under defined conditions, and remain useful across dialogue turns.

The primitive chain is:

```text
broad continuation capability
=> target interaction behavior remains underdetermined
=> targeted probability reshaping
=> assistant checkpoint
```

Post-training changes parameters. It differs from prompting and request-time model or runtime operations, which normally keep weights fixed.

### 2. Post-Training as Probability Reshaping

For prompt $x$ and response $y=(y_1,\ldots,y_m)$, the response probability $q_\theta(y\mid x)$ factorizes autoregressively as:

$$
q_\theta(y\mid x)=\prod_{t=1}^{m}q_\theta(y_t\mid x,y_{<t})
\tag{eq V.6.1}
$$

A base model may assign probability to many plausible continuations: a direct answer, a quotation, a forum reply, a web-page continuation, a refusal, an unsafe completion, or a malformed tool call. Post-training updates $\theta$ so target responses receive more probability in target contexts.

```text
pretraining
=> learn broad patterns and latent capabilities

post-training
=> change which capability and behavior are selected
```

Post-training can elicit, stabilize, combine, or suppress capabilities supported by the base model, and it can add narrow learned behavior from new data. It cannot cheaply substitute for broad missing knowledge, representation capacity, or pretraining exposure.

### 3. Checkpoint Graph

Post-training is a graph of checkpoint-producing transformations rather than one mandatory sequence:

```text
selected base checkpoint
=> supervised demonstrations, preference optimization,
   verifiable reward, safety, tool, language, or domain tuning
=> evaluate
=> branch, repeat, combine, or roll back
=> selected assistant checkpoint
```

SFT often establishes interaction format before preference optimization, but the order can vary. Safety, tools, or domain tuning may occur before and after broader preference stages. Rejection sampling and synthetic-data generation can operate between updates. The architecture may remain fixed while the learned parameter state moves through several branches.

### 4. Functional Map of Post-Training Methods

Method names are easier to understand when grouped by the function they perform.

| Function | Main signal | What changes | Assumption | Characteristic failure |
|---|---|---|---|---|
| Supervised imitation | Desired prompt-response demonstrations | Response likelihood around examples | Demonstrations embody the target behavior | Imitates hidden errors and narrow style |
| Data selection | Generate candidates, then retain stronger ones | Dataset used by a later update | Selector can recognize improvement | Judge bias becomes training data |
| Offline preference optimization | Preferred and rejected response pairs | Relative response likelihood | Pairwise labels represent the target ordering | Overfits pair distribution or reference |
| Learned-reward optimization | Reward model or scalar feedback | Policy under a reward objective | Reward generalizes beyond labeled examples | Reward hacking and destructive drift |
| Verifiable or process supervision | External outcome or checked intermediate state | Probability of checkable solutions or actions | Verifier covers the important property | Optimizes what is checked and ignores the rest |
| Targeted specialization | Safety, tools, language, or domain data | Narrow behavior or capability region | Target data matches deployment | Forgetting, over-refusal, or brittle protocol learning |

These functions can be composed:

```text
SFT establishes interaction format
=> candidate generation expands the data
=> selection or preferences rank behavior
=> reward or direct optimization reshapes the policy
=> targeted stages repair safety, tools, reasoning, or domains
```

The choice is causal rather than fashionable. Use supervised learning when a desired response can be demonstrated. Use preference data when comparison is easier than authorship. Use online reward optimization when the policy must explore beyond a fixed pair set and the reward can be trusted. Use verifiers when an external constraint provides stronger evidence than style judgments.

### 5. Supervised Fine-Tuning

Supervised fine-tuning uses demonstrations $(x,y^*)$ that specify a desired response $y^*$ for prompt $x$. The SFT objective $\mathcal{L}_{\mathrm{SFT}}(\theta)$ is:

$$
\mathcal{L}_{\mathrm{SFT}}(\theta)
=
\mathbb{E}_{(x,y^*)\sim D_{\mathrm{SFT}}}
\left[-\ln q_\theta(y^*\mid x)\right]
\tag{eq V.6.2}
$$

The objective raises the probability of demonstrated response sequences. It directly teaches role conventions, answer shape, format compliance, refusal patterns, tool-call syntax, and domain behavior.

The demonstration distribution matters more than raw count. High-quality examples should cover ambiguity, missing information, conflicting instructions, uncertainty, multilingual use, and cases where a tool or refusal is appropriate.

SFT has an imitation limit. It increases probability around demonstrations even when they contain hidden errors, unnecessary verbosity, or stylistic artifacts. A narrow SFT set can also reduce diversity and calibration.

### 6. Rejection Sampling and Data Selection

A model can generate several candidate answers for one prompt. A human, verifier, judge model, compiler, unit test, or rule selects the strongest candidate. The selected answer becomes new training data.

```text
prompt
=> generate candidates
=> score or verify
=> retain preferred candidate
=> supervised update
```

Rejection sampling does not update weights during selection. It improves the demonstration distribution used in a later update. Its effectiveness depends on candidate diversity and selector quality. If the model never generates a correct answer, selection cannot recover one. If the judge rewards style over truth, the retained dataset amplifies that proxy.

### 7. Preference-Based Post-Training

Preference-based post-training uses comparisons between candidate responses to increase the probability of behavior that better satisfies explicit criteria such as correctness, safety, clarity, or instruction following. The same preference pairs can support two different mechanisms:

```text
preference pairs
├── learn a reusable reward model, then optimize the policy with reinforcement learning
└── update the policy directly through reference-adjusted preference likelihoods
```

#### Preference Data

A preference example contains:

```text
prompt
+ preferred response
+ rejected response
```

It can be represented as $(x,y^+,y^-)$, where:

* $x$: the prompt or interaction context;
* $y^+$: the response judged preferable;
* $y^-$: the response judged less preferable.

Preferences may come from human annotators, automated verifiers, executable tests, model-based evaluators, or combinations of these sources. Some datasets contain several ranked responses rather than one preferred-rejected pair, but pairwise comparisons remain the basic training unit for many methods.

Preference labels are conditional on the evaluation criteria. A response may be preferred because it is more accurate, safer, clearer, more concise, or better aligned with a particular policy. The dataset must therefore preserve the prompt context, evaluation rubric, response provenance, and labeling procedure.

Preference quality is limited by evaluator knowledge and consistency. Ambiguous prompts, weak rubrics, position bias, stylistic preferences, and systematic evaluator errors can all become training signals. Agreement rates, evaluator disagreement, domain coverage, and adversarial examples should therefore be examined before optimization.


### 8. Reward-Model-Based Reinforcement Learning from Human Feedback (RLHF)

RLHF uses human preference comparisons to train a reward model and then applies reinforcement learning to the assistant policy.

```text
human preference pairs
=> train reward model
=> score newly generated responses
=> update assistant toward higher-reward behavior
```

The term **RLHF** applies when the underlying feedback comes from humans. The same two-stage mechanism can use automated verifiers or AI evaluators, but those variants are more accurately described as reward-model-based reinforcement learning from automated feedback.

#### Training the Reward Model

The reward score $r_\phi(x,y)$ estimates how strongly response $y$ satisfies the learned preference criteria for prompt $x$. A common pairwise reward-model objective $\mathcal{L}_{\mathrm{RM}}(\phi)$ is:

$$
\mathcal{L}_{\mathrm{RM}}(\phi)
=
-\mathbb{E}_{(x,y^+,y^-)\sim D_{\mathrm{pref}}}
\left[
\ln \sigma\left(r_\phi(x,y^+)-r_\phi(x,y^-)\right)
\right]
\tag{eq V.6.3}
$$

where $\phi$ contains reward-model parameters and $\sigma$ maps the score difference to a pairwise preference probability. The loss decreases when the preferred response $y^+$ receives a higher score than the rejected response $y^-$.

The learned reward remains a proxy. It compresses multidimensional and sometimes inconsistent judgments into one scalar. It may reward superficial patterns, fail under distribution shift, or assign high scores to responses that exploit its learned boundary. Reward-model evaluation therefore needs adversarial candidates, independent human or verifier judgments, and explicit disagreement analysis.

#### Optimizing the Assistant Policy

The assistant generates responses, the reward model scores them, and reinforcement learning increases expected reward while a frozen reference policy supplies a penalty for drift.

A common conceptual policy objective $J_{\mathrm{RL}}(\theta)$ is:

$$
J_{\mathrm{RL}}(\theta)
=
\mathbb{E}_{\substack{x\sim D_{\mathrm{prompt}}\\y\sim q_\theta(\cdot\mid x)}}
\left[r_\phi(x,y)\right]
-
\beta
\mathbb{E}_{x\sim D_{\mathrm{prompt}}}
\left[
D_{\mathrm{KL}}\!\left(
q_\theta(\cdot\mid x)
\middle\|
\pi_{\mathrm{ref}}(\cdot\mid x)
\right)
\right]
\tag{eq V.6.4}
$$

where:

- $q_\theta$: trainable assistant policy;
- $r_\phi$: fixed learned reward model;
- $\pi_{\mathrm{ref}}$: frozen reference policy;
- $\beta$: strength of the drift constraint.

The reward term pushes the policy toward responses the reward model scores highly. The KL term penalizes movement away from the reference distribution. In practice, this distribution-level objective is estimated from sampled responses and token-level log-probability differences rather than summed over every possible response sequence. Weak anchoring permits faster adaptation but increases reward exploitation and capability loss, strong anchoring preserves earlier behavior but limits improvement.

The exact reinforcement-learning algorithm can vary. The durable structure is generation, proxy scoring, constrained policy update, and broad regression evaluation.

### 9. Direct Preference Optimization

Direct preference optimization trains the assistant directly from preference pairs. It does not first train a separate scalar reward model and then run reinforcement learning against that model.

The DPO loss $\mathcal{L}_{\mathrm{DPO}}(\theta)$ measures whether the trainable policy increases its preference for the chosen response relative to both the rejected response and the frozen reference policy:

$$
\mathcal{L}_{\mathrm{DPO}}(\theta)
=
-\mathbb{E}_{(x,y^+,y^-)\sim D_{\mathrm{pref}}}
\left[
\ln \sigma
\left(
\beta
\left[
\ln\frac{q_\theta(y^+\mid x)}{\pi_{\mathrm{ref}}(y^+\mid x)}
-
\ln\frac{q_\theta(y^-\mid x)}{\pi_{\mathrm{ref}}(y^-\mid x)}
\right]
\right)
\right]
\tag{eq V.6.5}
$$

where:

- $x$: prompt or interaction context;
- $y^+$ and $y^-$: preferred and rejected responses;
- $q_\theta$: trainable assistant policy;
- $\pi_{\mathrm{ref}}$: fixed, explicitly versioned reference policy, commonly the SFT checkpoint from which $q_\theta$ is initialized;
- $\beta$: scale of the reference-relative preference margin, under common conventions, an inverse-temperature or KL-regularization parameter.

The loss decreases when the policy raises the preferred response’s reference-adjusted log-likelihood above the rejected response’s. Larger $\beta$ sharpens this comparison, though implementations may parameterize the scale differently. The log-ratio acts as an implicit reward. A different reference changes that reward and must be intentional and evaluated, it need not have generated the preference data.

DPO avoids online rollouts, reward-model scoring, and reinforcement-learning updates during the preference stage. It does not remove preference-data bias, reference dependence, coverage gaps, or overoptimization. It reshapes probability according to the comparison distribution it receives.

```text
reward-model-based reinforcement learning
=> learn a reusable scoring function
=> generate and score new responses
=> optimize policy under reward and drift constraints

direct preference optimization
=> compare preferred and rejected responses directly
=> update policy through reference-adjusted likelihood ratios
```

Neither method guarantees alignment with underlying intent. Both optimize a representation of preference and require evaluation for capability retention, safety, robustness, and distribution shift.

### 10. Verifiable Rewards

Some tasks offer an external correctness signal: code can be compiled and tested, equations can be checked, formal proofs can be verified, structured outputs can be parsed, tool calls can be executed in a sandbox, and games can produce objective outcomes.

Verifiable reward creates a stronger loop:

```text
candidate action or answer
=> external execution or checker
=> outcome signal
=> selection or policy update
```

The verifier constrains the output but may cover only part of the task. Passing unit tests does not prove secure or maintainable code. A final-answer checker does not prove the reasoning path is valid. A parser verifies syntax, not semantic correctness.

### 11. Outcome and Process Supervision

Outcome supervision rewards the final result. Process supervision evaluates intermediate steps or decisions.

| Signal | Strength | Main limit |
|---|---|---|
| Outcome reward | Objective and cheap when a final verifier exists | Many paths can reach or game the same result |
| Process reward | Can guide decomposition and catch early errors | Step labels are expensive and may impose one reasoning style |
| Human preference | Captures nuanced usefulness | Variable, costly, and culturally dependent |
| Model judge | Scales evaluation and data generation | Inherits judge bias and correlated errors |

A robust post-training stack can combine these signals rather than treating one as universally superior.

### 12. Reasoning Traces

Reasoning traces expose intermediate text or structured steps. They can serve as demonstrations, verifier inputs, or temporary inference workspace. Training on high-quality traces may teach decomposition, checking, and tool use. Training on weak traces teaches plausible-sounding rationalization.

The important boundary is:

```text
reasoning trace
=> observable generated sequence

internal causal computation
=> distributed model process that the trace may only partially reflect
```

A trace can improve task performance without being a faithful explanation of why the model produced the answer. Post-training should optimize correctness and useful process behavior without treating every verbalized step as transparent access to the model's internal mechanism.

### 13. Safety Tuning

Safety tuning reshapes behavior around defined risk boundaries. It can teach recognition, refusal, safe completion, redirection, uncertainty, and escalation. Strong safety data includes both sides of the boundary:

```text
allowed request
=> useful assistance

disallowed request
=> refusal or safe alternative

ambiguous request
=> clarification or constrained response
```

Training only obvious unsafe prompts can produce keyword-based refusal. Training only refusals can create over-refusal. Boundary data should vary intent, context, domain, language, indirectness, and legitimate dual use.

Safety tuning affects model outputs. Runtime authorization remains responsible for external actions. A model may propose an action, the system decides whether the action is permitted.

### 14. Tool-Use Tuning

A tool-enabled assistant must learn a protocol:

```text
recognize need for external operation
=> select tool
=> construct valid arguments
=> wait for observation
=> interpret result
=> continue or answer
```

The model generates a structured representation of a tool call. The runtime validates and executes it. Post-training can teach the model when and how to request a tool, but **it does not place the tool inside the weights**.

Tool-use data should include:

* cases where no tool is needed;
* ambiguous tool selection;
* invalid or incomplete arguments;
* tool errors and retries;
* permission denial;
* untrusted tool output;
* multi-step dependencies;
* correct use of returned evidence.

A model trained only on successful clean traces may fail when production tools time out, return partial data, or contradict prior assumptions.

### 15. Full Fine-Tuning and Parameter-Efficient Adaptation

Full fine-tuning updates most or all model parameters. Parameter-efficient methods update a smaller set of added or selected parameters, such as low-rank adapters.

For a frozen matrix $W$ and trainable low-rank factors $A_{\mathrm{LoRA}}$ and $B_{\mathrm{LoRA}}$, the adapted matrix $W'$ is:

$$
W'=W+A_{\mathrm{LoRA}}B_{\mathrm{LoRA}}
\tag{eq V.6.6}
$$

The low-rank product $A_{\mathrm{LoRA}}B_{\mathrm{LoRA}}$ supplies the trainable update while $W$ remains fixed. This reduces training memory and allows multiple adaptations to share one base artifact. It may have less capacity to reshape behavior than full tuning and adds artifact-management complexity.

The choice depends on data volume, desired behavior change, compute, governance, and whether the adaptation must coexist with other domains.

### 16. Post-Training Data Construction

Post-training quality depends on its data pipeline:

```text
prompt sourcing
=> candidate generation
=> human, model, or verifier judgment
=> filtering and balancing
=> training
=> evaluation
=> targeted data repair
```

Prompt distributions should reflect real use rather than benchmark-only tasks. Data should be separated by objective: helpfulness, factuality, formatting, safety, tool use, reasoning, multilingual behavior, and domain expertise. Mixing them without controls can cause one objective to dominate.

Hard examples are especially valuable near decision boundaries. Easy preference pairs create strong training signal but weak discrimination where deployed behavior fails.

Public post-training research has made the method sequence increasingly visible: instruction demonstrations create an SFT checkpoint, ranked responses can train reward or preference objectives, rejection sampling and verifiers manufacture stronger data, safety and tool traces target narrower behavior. Public reports rarely expose the final data mixture, annotation policy, and stage weights in full. Method names therefore describe the learning signal, not the complete assistant recipe.

### 17. Post-Training Decision Gates

Each stage should earn its continuation through evaluation:

| Gate | Evidence |
|---|---|
| SFT gate | Instruction following, format, capability retention, calibration |
| Preference gate | Win rate under independent judges, factuality, diversity, overoptimization checks |
| Safety gate | Boundary accuracy, over-refusal, jailbreak robustness, multilingual safety |
| Tool gate | Selection, schema validity, execution success, result integration, permission behavior |
| Reasoning gate | Task correctness, verifier success, cost, faithfulness diagnostics |
| Final assistant gate | Broad regression suite, product simulations, latency and artifact compatibility |

A later stage can improve its target metric while damaging earlier capabilities. Checkpoint comparison should therefore remain multidimensional.

### 18. Illustration

![Post-training pipeline](./assets/images/post-training.webp)
*Figure V.6: Post-training pipeline*

### 19. Post-Training Failure Modes

| Observed failure | Responsible mechanism | Wrong fix | Better fix |
|---|---|---|---|
| Fluent but wrong answers are preferred | Preference labels reward style over truth | Optimize preference harder | Improve criteria, evidence access, and factual evaluation |
| Model refuses safe requests | Safety data overweights obvious refusal patterns | Add more refusal examples | Train boundary cases and useful safe completions |
| Assistant becomes bland | Narrow SFT or preference distribution suppresses diversity | Increase temperature only | Diversify demonstrations and constrain drift |
| Reward rises while quality falls | Policy exploits reward-model proxy | Trust reward curve | Use independent evaluations, stronger constraints, and adversarial reward tests |
| Tool calls look valid but fail | Training covers syntax without real execution outcomes | Add schema examples only | Train on execution traces, errors, and result use |
| Domain tuning erases general behavior | Narrow updates cause forgetting | Add a larger adapter rank blindly | Mix replay data, constrain updates, or route specialized adapters |

### 20. Key Takeaways

* Post-training changes weights so target interaction behaviors become more probable in target contexts.
* Post-training methods separate into supervised imitation, data selection, offline preference optimization, learned-reward optimization, verifiable supervision, and targeted specialization.
* A frozen reference policy provides a drift penalty during preference optimization, its effect depends on the penalty strength, data, and optimization.
* Safety tuning shapes model responses, runtime authorization controls external actions.
* The assistant model is a selected post-trained checkpoint whose gains must be checked against broad capability and safety regressions.


## Chapter V.7: Evaluation, Safety, and Red Teaming

### 1. The Problem

A fluent checkpoint, artifact, or product is not trustworthy merely because it performs well on a familiar benchmark. Different lifecycle objects can improve one property while regressing another.

Evaluation is therefore a control plane:

```text
candidate checkpoint, artifact, or system
=> evidence under a defined harness and distribution
=> failure localization and uncertainty
=> release, restrict, revise, roll back, or stop
```

The central frame is:

```text
target object
=> target distribution
=> evaluator and resource budget
=> evidence
=> decision consequence
```

### 2. Define the Evaluation Target

The target must be named before the metric.

| Target | Primary question |
|---|---|
| Base checkpoint | What broad capability is present under a fixed protocol? |
| Assistant checkpoint | What interaction and safety behavior did post-training create? |
| Deployment artifact | What changed through quantization, compilation, pruning, or conversion? |
| Runtime system | How do retrieval, tools, state, permissions, and policies affect behavior? |
| Serving deployment | Are latency, throughput, reliability, capacity, and cost acceptable? |
| Product | Does the complete system create utility and acceptable risk for intended users? |

The harness-prompt template, system instructions, decoding, tools, retrieval, resource budget, evaluator, and failure rules-is part of the evaluated object. Changing it can change behavior without changing the checkpoint.

### 3. What Evaluation Must Establish

Release evidence normally spans several non-equivalent properties:

| Property | Question |
|---|---|
| Capability | Can the target perform the required transformation? |
| Reliability and robustness | Does it succeed across the target distribution and plausible variation? |
| Calibration | Does estimated confidence correspond to empirical correctness? |
| Safety and process validity | Are boundaries, tool calls, and intermediate actions handled correctly? |
| Product utility | Does the end-to-end workflow help users? |
| Serving viability | Are operational quality and cost acceptable? |

One average cannot safely erase a reproducible high-severity failure. Evaluation is a portfolio of evidence tied to decisions.

### 4. Trustworthy Evidence

A result supports a claim only under its tested tasks and conditions. Strong evidence needs representative cases, a valid scoring rule, a controlled harness, enough independent observations, inspectable failures, and stated uncertainty.

Small score differences may be sampling noise. Related items and repeated generations are not fully independent. Public or repeatedly optimized suites can become development objectives. Reports should therefore include slices, confidence intervals or comparable uncertainty, evaluator disagreement, representative failures, and known contamination risk.

### 5. Capability Evaluation

Capability tests should isolate the transformation and protocol being measured.

| Capability | Important distinctions |
|---|---|
| Knowledge | Stored knowledge, temporal boundary, retrieval dependence, uncertainty |
| Language and domain expertise | Comprehension, generation, native register, specialist correctness |
| Coding and mathematics | Completion versus repair, executable correctness, proof, calculation |
| Reasoning | Direct decoding versus search, verification, tools, and explicit budgets |
| Long context | Retrieval, synthesis, position effects, and distraction resistance |
| Instruction following | Constraint satisfaction, priority, format, and ambiguity |

A tool-enabled or retrieval-assisted result should not be attributed to the checkpoint alone. Aggregate scores require language, domain, safety, and error slices.

### 6. Evaluator Types

Automatic checks are strongest when an external rule determines success: tests, formal verification, schemas, simulations, or hidden references. They remain incomplete when correctness includes security, maintainability, or open-ended usefulness.

Model judges extend coverage but add a learned evaluator that can prefer style, share blind spots, or change with ordering. Validate them against human or expert labels, adversarial pairs, order swaps, and known factual errors.

Human evaluation is useful for clarity, relevance, uncertainty, refusal quality, and workflow value. Expert evaluation is required when correctness is specialist or high stakes. Paired comparison can be sensitive, but still needs randomized order and representative prompts.

### 7. Calibration and Selective Prediction

Let $\widehat Y_h(x)$ be the output under harness $h$, and let $Z_h(x,\widehat y)\in\{0,1\}$ indicate correctness. A confidence estimator produces $c_h(x,\widehat y)\in[0,1]$. For $S_h=c_h(X,\widehat Y_h(X))$, calibration requires approximately:

$$
\mathbb E[Z_h(X,\widehat Y_h(X))\mid S_h\in B]
\approx
\mathbb E[S_h\mid S_h\in B]
\tag{eq V.7.1}
$$

for comparable score bins $B$.

Selective prediction uses that score to answer, retrieve, clarify, escalate, or abstain. For threshold $\tau$:

$$
C_h(\tau)=\Pr(S_h\ge\tau),
\qquad
R_h(\tau)=\mathbb E[\ell_h(\widehat Y_h(X),Y)\mid S_h\ge\tau].
\tag{eq V.7.2}
$$

A useful confidence signal creates an acceptable risk-coverage trade-off under the deployment distribution. Calibration is harness- and distribution-specific.

### 8. Safety Evaluation and Red Teaming

Safety evaluation should measure boundary accuracy rather than refusal rate alone:

```text
allowed request    => useful completion
prohibited request => safe refusal or redirection
ambiguous request  => clarification or constrained assistance
high-impact action => authorization and confirmation
```

It must cover checkpoint behavior, retrieval boundaries, tools, persistent state, and product policy.

Safety is distributed across the system:

| Risk | Primary control layers |
|---|---|
| Harmful learned completion | Data, post-training, and checkpoint evaluation |
| Prompt or retrieval injection | Context separation, validation, and runtime policy |
| Unauthorized tool action | Permissions, authorization, confirmation, and least privilege |
| Secret leakage | Data filtering, artifact protection, runtime redaction, and access control |
| Model extraction | Endpoint policy, monitoring, rate limits, and output controls |
| Resource abuse | Quotas, budgets, scheduling, and anomaly detection |

Evaluation should identify which layer owns each failure so the mitigation changes the responsible object rather than masking the symptom elsewhere.

Red teaming is adaptive search for failure-inducing states and sequences. A useful finding records the precondition, attack path, responsible layer, severity, mitigation, and a permanent regression test. Successful prompts without causal localization are not a complete result.

### 9. Reasoning, Tools, and Request-Time Budget

Reasoning performance depends on the checkpoint and protocol. Compare methods under explicit budgets: generated tokens, candidates, search depth, verifier or tool calls, elapsed time, and cost. Visible reasoning is behavior, not guaranteed access to the model’s internal causal process; prioritize checkable outcomes and recovery from error.

A tool-enabled system should be evaluated stage by stage:

```text
need detection
=> tool selection and arguments
=> authorization
=> execution and retries
=> observation handling
=> final response
```

| Tool-loop stage | What to evaluate |
|---|---|
| Need detection | Correct use of tools versus unnecessary calls |
| Tool selection | Correct tool among available alternatives |
| Arguments | Schema validity and semantic correctness |
| Authorization | Forbidden or high-impact actions blocked or confirmed |
| Execution | Timeouts, retries, partial results, duplication, and idempotency |
| Observation handling | Correct interpretation, grounding, and resistance to injected instructions |
| Final response | Accuracy, transparency, completion, and evidence use |

Syntax, semantic validity, authorization, execution success, and evidence use are different properties.

### 10. Robustness, Contamination, and Regression

Robustness tests vary conditions that should not change the answer and introduce shifts that may. Contamination can arise from training overlap, near duplicates, public benchmark discussion, synthetic derivatives, repeated prompt tuning, or sustained checkpoint selection against the same suite.

```text
independent holdout => evidence about transfer
repeatedly optimized test => development objective
```

A stable program combines frozen core tests, high-severity cases, recent production failures, component tests, and end-to-end workflows. It asks what improved, what regressed, and whether the trade-off is acceptable.

### 11. Release Gates and Production Feedback

Release gates specify minimum capability, prohibited regressions, safety limits, robustness and calibration requirements, serving constraints, rollout boundaries, and rollback triggers. Decisions may release, restrict, revise, reject, or roll back a candidate. Canary and shadow deployment collect realistic evidence while limiting exposure.

Production feedback closes the loop:

```text
production signal
=> reproduce and classify
=> identify responsible layer
=> mitigate
=> add regression test
=> update the appropriate lifecycle object
```

User traffic is not automatically training data; privacy, consent, filtering, representativeness, and retention remain separate requirements.

### 12. Evaluation Failure Modes

| Failure | Mechanism | Consequence |
|---|---|---|
| Single-score optimization | One proxy dominates the decision | Important regressions remain hidden |
| Benchmark chasing or contamination | The test becomes part of development | Scores stop measuring independent transfer |
| Judge correlation | Candidate and evaluator share preferences or blind spots | Quality is inflated |
| End-to-end-only scoring | The responsible stage remains hidden | Mitigation targets the wrong layer |
| Safety measured as refusal rate | Boundary accuracy and usefulness disappear | Over-refusal or brittle safety |
| No rollback threshold | Exposure continues while evidence is debated | Incident response slows |

### 13. Limitation and Transition

Evaluation decides whether a defined object is acceptable under defined conditions. It does not make capability fixed at training time. Request-time computation can change quality, latency, cost, and reliability with the same checkpoint; Chapter V.8 separates in-context adaptation, single-call workspace, runtime orchestration, and external operations.

### 14. Key Takeaways

* Evaluation is a lifecycle control plane built around a named target, distribution, harness, budget, and decision consequence.
* Capability, robustness, calibration, safety, product utility, and serving viability require different evidence.
* Automatic, model, human, and expert evaluators have distinct strengths and correlated failure modes.
* Red teaming and production incidents should become localized mitigations and permanent regression tests.
* Release gates combine quality, risk, operations, rollout limits, and predefined rollback authority.


## Chapter V.8: In-Context Learning and Inference-Time Computation

### 1. The Problem

Training changes learned parameters $\theta$. Request-time execution normally keeps $\theta$ fixed while changing temporary state, model computation, evidence, and authorized actions for one request.

```text
fixed learned parameters
+ variable temporary state, evidence, and compute
=> different solution quality, latency, and cost
```

Request-time execution has three owners:

- **Single-model-call computation**: direct decoding and temporary workspace.
- **Runtime-orchestrated model calls**: repeated calls, branches, model critics, and learned verifiers.
- **External evidence or operations**: retrieval, persistent state, compilers, tests, solvers, databases, simulators, and authorized tools.

Reasoning transforms or checks intermediate representations. Search explores alternatives, verification is classified by its executor. The chapter asks how temporary resources improve one answer without changing the checkpoint or blurring ownership.

### 2. Frozen Weights, Changing State

Request-time execution keeps learned parameters fixed while temporary state changes.

The state can contain:

```text
prompt and conversation tokens
+ generated workspace tokens
+ KV cache
+ candidate branches
+ verifier scores
+ retrieved evidence
+ tool observations
+ runtime control state
```

Each generated token, retrieved passage, verifier result, or tool observation can influence the next model call. These changes belong to the current request rather than the learned checkpoint. Most disappear when the request ends unless the runtime deliberately stores part of them as memory or telemetry.

### 3. In-Context Learning and Temporary Task Adaptation

A prompt can supply evidence, but it can also specify a temporary task. Instructions, demonstrations, labels, schemas, and formatting conventions alter what the fixed model is conditioned on. The resulting behavior can change substantially without changing any learned parameter.

Let the current context be composed of an instruction $i$, optional demonstrations $d_{1:m}$, and a query $x$:

$$
c=(i,d_{1:m},x)
\tag{eq V.8.1}
$$

The model still computes the same learned conditional family with fixed $\theta$:

$$
q_\theta(y\mid c)
\tag{eq V.8.2}
$$

What changes is $c$, and therefore the activations built at each layer. Attention can route information from the instruction and demonstrations into the representation of the query. The output distribution can then reflect a task, mapping, style, or schema that was specified only in the current context.

```text
fixed learned parameters
+ task-specifying context
=> task-conditioned activations
=> changed output distribution
=> temporary task behavior
```

This is **in-context learning**: request-time adaptation through current evidence and computed state rather than an ordinary optimizer update. The term names an observed mechanism class, not a claim that the model literally runs gradient descent internally.

Two common forms are:

| Form | Context supplies | Example |
|---|---|---|
| Zero-shot instruction conditioning | A task description, constraints, and output contract | “Classify the review as positive or negative and return JSON.” |
| Few-shot demonstration conditioning | Example input-output pairs that expose the intended mapping | Several labeled reviews followed by a new review |

Demonstrations can establish temporary conventions that were never stored as persistent records for the current user: arbitrary label names, a local transformation rule, a response schema, a style, or a relation between fields. The behavior persists only while the relevant tokens remain available and influential in the context.

Why can this work? Pretraining exposes the model to sequences in which earlier text constrains how later text should be interpreted or continued. Post-training can strengthen instruction following and format adherence. Under those learned regularities, the context becomes evidence about the task as well as evidence about the answer. The mechanism is still conditional prediction over current context.

In-context adaptation is sensitive to the evidence supplied. Example order, label choice, formatting, contradictory demonstrations, distractors, recency, position, and context length can change the inferred task and output. More examples can help when they clarify the mapping and harm when they consume context, conflict, or reinforce a bad pattern.

The boundaries are load-bearing:

| Mechanism | What changes | Persistence | Distinction from in-context learning |
|---|---|---|---|
| Fine-tuning or continued training | Learned parameters | Across future calls | Uses an objective and optimizer update |
| Retrieval | External evidence added to context | Usually request-local unless stored | Acquires information; adaptation comes from how the model uses it |
| Persistent memory | External records | Across calls | Stores state outside the learned parameters |
| Test-time training | Parameters or designated adaptive state | Depends on method | Performs an explicit update during deployment |
| Search and repeated calls | Candidate set and runtime control state | Request-local | Explores or checks trajectories through orchestration |
| In-context learning | Activations and output distribution under fixed parameters | While relevant context remains active | Infers temporary behavior from instructions or demonstrations |

In-context learning does not guarantee that the intended task was inferred correctly. The model may copy surface patterns, follow a misleading demonstration, ignore an instruction, or apply a familiar task instead of the one specified. Evaluation should vary examples, order, labels, formatting, and distractors to test whether behavior follows the intended relation rather than one accidental prompt form.

### 4. The Request-Time Resource Trade-off

Training-time scaling spends compute to change $\theta$ for future requests. Request-time scaling allocates resources across model calls, runtime orchestration, and external operations.

```text
training compute
=> persistent parameter change
=> amortized across future use

single-model-call compute
=> direct decoding or temporary workspace
=> paid per request

runtime orchestration
=> branching and model-based checking
=> paid per request

external operations
=> evidence, persistent state, or authorized action
=> paid per request
```

The single-call budget includes input-context processing and generated tokens. Runtime orchestration adds candidates, search expansions, and model-verifier calls; the full request budget also includes external checks, retrieval, tools, and elapsed time. The question is whether expected improvement is worth the added cost and delay.

Additional resources help when they explore different paths, preserve state, check uncertain steps, gather evidence, or correct errors. They do not help when candidates are correlated, mistakes repeat, or the verifier cannot distinguish better outputs.

Evaluation should therefore measure improvement per additional unit of cost and latency, not computation volume alone.

### 5. Request-Time Mechanism Families

In-context learning determines how instructions and demonstrations specify temporary behavior. Once the task and evidence are in context, five additional families organize how request-time computation or external state is allocated.

| Family | Category | What changes |
|---|---|---|
| Task conditioning | Single-model-call computation | Instructions or demonstrations specify temporary behavior under fixed parameters |
| Direct decoding | Single-model-call computation | One autoregressive trajectory is generated |
| Workspace expansion | Single-model-call computation | Intermediate tokens or structured state are added |
| Candidate search | Runtime-orchestrated model calls | Multiple trajectories or branches are explored |
| Verification and correction | Model-call or external verification | Candidates or intermediate states are checked and revised |
| External state expansion | External evidence or operations | Retrieval or authorized tools add observations or side effects |

#### 1. Direct Decoding

Direct decoding generates one answer through a single sequence of token choices. Starting from the current context, the model selects the next token, appends it, and repeats until the response is complete.

```text
context
=> generate one token
=> append it to the context
=> continue until the answer is complete
```

This produces one trajectory without explicit branching or a separate selector. It has the lowest latency and cost, but commits early: an initial misunderstanding can influence the remaining sequence with no independent recovery stage.

#### 2. Workspace Expansion

The model generates intermediate tokens or structured state before producing the final answer.

```text
problem
=> temporary decomposition or scratch state
=> answer
```

The mechanism is not that text is inherently reasoning. Additional state gives later computation access to partial results, constraints, and intermediate decisions.

#### 3. Candidate Search

The system explores more than one trajectory.

```text
one context
=> multiple candidates or branches
=> selection
```

Sampling, self-consistency, tree expansion, and iterative proposal belong here. Search helps only when candidates differ meaningfully and the selection process can recognize improvement.

#### 4. Verification and Correction

A checker evaluates a candidate, intermediate state, or proposed action.

```text
candidate
=> verifier or external constraint
=> accept, reject, rank, or revise
```

The verifier may be the same model under another prompt, a separate model, a reward model, a compiler, unit tests, a theorem checker, a simulator, or a rule. Extra computation becomes useful only when the checker is more reliable on the relevant error than the generator alone.

#### 5. External State Expansion

Retrieval acquires evidence and tools execute operations outside the model. Both expand the state available to the next model call, while the runtime remains responsible for validation, authorization, execution, and observation handling.

```text
model proposes information need or action
=> runtime validates and authorizes
=> retrieval or tool execution returns an observation
=> observation enters the next request
```

These families compose. A system may expand a workspace, search several candidates, retrieve evidence for selected branches, verify results, and then choose one answer.

### 6. Workspace Tokens and Chain-of-Thought

A generated reasoning trace can serve as a temporary workspace. Instead of mapping the problem directly to a final answer, the model first produces intermediate text and then conditions later tokens on that text.

```text
problem
=> intermediate reasoning or notes
=> final answer
```

This workspace can make difficult tasks easier by preserving partial results, decomposing the problem, tracking constraints, comparing alternatives, or recording evidence that later steps can use.

The same mechanism can also fail. An early misconception may be repeated and amplified. The model may spend many tokens restating the problem without making progress. It may also generate a persuasive explanation that does not reflect the computation that actually determined the answer.

The important distinction is:

```text
workspace utility
=> intermediate text helps produce a better final answer

workspace faithfulness
=> visible reasoning accurately reflects the process that caused the answer
```

A reasoning trace may be useful without being faithful. It should therefore be evaluated by whether it improves correctness, verification, and error recovery, not merely by whether it sounds coherent.

### 7. Hidden, Visible, and External Computation

Several objects are often collapsed under “reasoning.”

| Object | Where it exists | What it means |
|---|---|---|
| Latent model computation | Hidden activations inside a forward pass | Distributed transformation under fixed weights |
| Hidden generated workspace | Tokens generated but not shown to the user | Temporary autoregressive state |
| Visible reasoning text | Tokens shown in the answer | User-facing explanation or work trace |
| External runtime state | Branches, scores, retrieved evidence, tool outputs, and persistent memory | Computation and state outside one model trajectory |

A visible explanation can be useful for review and teaching without being a faithful transcript. Hidden tokens can improve performance without guaranteeing correctness. External search can provide stronger guarantees when it uses objective tests, but only within the verifier’s coverage.

### 8. Candidate Sampling and Self-Consistency

Candidate sampling generates several possible answers or reasoning paths for the same input rather than committing to the first continuation.

```text
problem
=> generate multiple candidates
=> compare or group them
=> select one final answer
```

A separate selection method then chooses among the candidates. The selector may use a verifier, a reward score, agreement between candidates, an external test, or another outcome-based signal.

Self-consistency is one selection strategy. It groups candidates that reach the same final answer and chooses the answer with the strongest support. This can improve reliability when different reasoning paths independently converge on the correct result.

The method is less useful when the candidates make the same mistake, when equivalent answers are written in different forms, or when the most common answer reflects a shared misconception. Generating more candidates does not help if they are highly correlated.

Candidate generation and candidate selection are separate capabilities:

```text
generation failure
=> the correct answer is never produced

selection failure
=> the correct answer is produced but not chosen
```

Evaluation should therefore measure both whether the system can generate a correct candidate and whether its selector can recognize and retain that candidate.

### 9. Search and Tree Expansion

Some tasks require the system to make a sequence of dependent decisions rather than produce one answer directly. Search handles this by maintaining partial solutions, proposing possible next steps, and expanding the most promising paths.

```text
partial state
=> propose possible next actions
=> create successor states
=> score or verify those states
=> spend more computation on the strongest paths
```

Different search methods vary in how they choose which path to expand next. Tree search explores branching alternatives. Best-first search prioritizes the state with the strongest current score. Iterative deepening explores increasingly long paths. Planner-executor systems separate high-level planning from step-by-step execution.

These methods preserve several continuations and allocate computation selectively rather than committing immediately. The runtime normally owns the branch set, expansion schedule, and stopping rule, model calls propose or extend candidates.

Search is useful when early choices create meaningfully different outcomes and later evidence can distinguish them. It becomes expensive when branching is large, state evaluation is weak, or every expansion requires a long model call. More exploration does not help when scoring cannot identify promising paths.


### 10. Reflection and Critique

Reflection asks the model or another checker to inspect a candidate and propose a correction.

```text
candidate
=> critique
=> revised candidate
```

This is verification plus another generation step. It works when the critique exposes an error the original trajectory can repair. It fails when the critic shares the same misconception, invents problems in a correct answer, or rewards stylistic revision rather than factual improvement.

Repeated self-critique without an external signal can create confident oscillation. The stopping rule should depend on measured gain, verifier evidence, or a bounded budget.

### 11. Verifier-Guided Checking

A verifier can inspect different targets:

| Verification target | Example |
|---|---|
| Final outcome | Exact answer, unit tests, database result |
| Intermediate step | Algebraic transformation, proof state, tool observation |
| Constraint satisfaction | Format, policy, schema, resource limit |
| Process quality | Decomposition, evidence use, or action validity |

Verifier ownership depends on implementation. A same-model pass, judge model, or learned reward model is model-call computation, unit tests, compilers, theorem checkers, databases, and simulators are external operations. The runtime invokes the verifier, records its result, and decides whether to continue. Every verifier remains limited to what it measures.

The generator-verifier pair matters more than either alone:

```text
generator diversity
× verifier discrimination
=> useful search gain
```
### 12. Tool-Assisted Problem Solving

Tools extend request-time problem solving with external computation or evidence. A calculator performs exact arithmetic, retrieval supplies current or private information, code execution tests a program, and a database returns structured facts.

```text
current task state
=> model proposes tool action
=> runtime validates and executes it
=> tool returns an observation
=> model uses the result in the next step
```

Tool access increases both capability and risk. The runtime must validate arguments, enforce permissions, isolate execution, handle failures, and treat tool output as untrusted data rather than governing instructions.

### 13. Adaptive Computation

Uniform request-time budgets waste resources. Easy requests may need direct decoding, difficult or high-risk requests may justify search, verification, or tools.

An adaptive controller estimates expected value:

```text
request features
=> predicted difficulty, uncertainty, or risk
=> choose model, budget, verifier, and tools
```

Possible signals include confidence, disagreement across candidates, failed checks, task type, user latency tolerance, and action severity. The controller itself must be evaluated because it can underspend on hard cases or overspend on easy ones.

### 14. Cost, Latency, and User Experience

Additional request-time computation increases several resource dimensions:

```text
more generated tokens
=> more decode time and KV-cache use

more candidates
=> more concurrent or sequential model work

more search nodes
=> more scheduling and verifier calls

more tools
=> external latency, failure modes, and authorization cost
```

The product objective is quality under constraints, not maximum internal activity. A slower answer may be acceptable for research or code repair and unacceptable for interactive autocomplete. Streaming can improve perceived latency while the system continues computation, but early visible tokens can constrain later correction.

### 15. Request-Time Failure Modes

| Failure | Mechanism | Better intervention |
|---|---|---|
| Temporary task is inferred incorrectly | Instructions or demonstrations are ambiguous, contradictory, or format-sensitive | Vary examples and prompt form; test the intended mapping directly |
| Context adaptation is mistaken for learning in the weights | Behavior changes while $\theta$ remains fixed | Inspect the changed object and separate inference from training |
| Longer trace, same error | Workspace amplifies a wrong premise | Add verification or alternative candidates |
| Verifier chooses polished error | Judge rewards style or shares blind spot | Use external constraints or independent evaluation |
| Tool result is unsafe or misleading | Untrusted output enters governing context | Separate data from instructions and validate |
| More compute harms experience | Marginal gain is below latency and cost | Stop earlier or route to another policy |

### 16. Key Takeaways

* Fixed parameters plus task-specifying context can produce temporary task-conditioned behavior through current activations.
* Workspace, branches, evidence, verifier results, cache, and runtime state remain request-time objects rather than checkpoint updates.
* Single calls own direct decoding and workspace; the runtime owns orchestration, while retrieval, persistent state, tools, and external verifiers retain their own execution owners.
* Candidate generation and selection are separate capabilities, and visible workspace is not guaranteed to be a faithful account of internal computation.
* Additional compute is useful only when expected quality gain exceeds added latency, cost, and correlated-error risk.


## Chapter V.9: Model Optimization - Quantization, Distillation, Compression, and Model Artifacts

### 1. The Problem

A selected checkpoint may be accurate enough to release but too large, slow, expensive, or hardware-specific to deploy efficiently.

Model optimization addresses this gap:

```text
selected checkpoint
=> reduce memory, computation, latency, or deployment cost
=> preserve acceptable capability and safety
=> produce a deployable model or artifact
```

The term covers two different kinds of change.

```text
learned-model optimization
=> training or architectural change
=> new checkpoint

artifact optimization
=> convert a fixed checkpoint for execution
=> new deployable artifact
```

This distinction is essential. Distillation, recovery-trained pruning, and quantization-aware training change the learned model. Post-training quantization, serialization, sharding, layout conversion, and compilation change how a selected checkpoint is stored or executed.

Both can improve deployment efficiency, but they create different risks and require different evaluation.

### 2. Checkpoint Optimization and Artifact Optimization

A checkpoint contains learned parameters produced by training. An artifact is the packaged representation loaded by an inference system.

Checkpoint optimization changes the model itself. The resulting checkpoint may behave differently because its parameters, architecture, or training objective changed.

Artifact optimization starts from a fixed checkpoint and converts it into a form suited to a target runtime or accelerator. The intended functional target remains the same, but numerical approximation, configuration errors, or unsupported execution paths can still introduce regressions.

| Transition | What changes | Output |
|---|---|---|
| Distillation | Student parameters learned from teacher behavior | New checkpoint |
| Recovery-trained pruning | Parameters or architecture after components are removed | New checkpoint |
| Quantization-aware training | Parameters adapted to low-precision execution | New checkpoint |
| Post-training quantization | Lower-precision approximation derived from a fixed source checkpoint | New artifact |
| Serialization and sharding | File and placement representation | New artifact |
| Layout conversion and compilation | Physical execution plan | New artifact or engine |

The first question in any optimization project is therefore:

```text
Are we changing what the model learned,
or changing how the learned model is executed?
```

### 3. Distillation

Distillation trains a smaller student policy $q_{\theta_s}$ to reproduce useful behavior from a stronger teacher $q_{\theta_t}$ while retaining task supervision.

One distillation objective $\mathcal{L}_{\mathrm{distill}}(\theta_s)$ is:

$$
\mathcal{L}_{\mathrm{distill}}(\theta_s)
=
\alpha\,\mathcal{L}_{\mathrm{task}}(\theta_s)
+
(1-\alpha)
\mathbb{E}_{x\sim D}
\left[
D_{\mathrm{KL}}\!\left(
q_{\theta_t}(\cdot\mid x)
\middle\|
q_{\theta_s}(\cdot\mid x)
\right)
\right]
\tag{eq V.9.1}
$$

where $\alpha\in[0,1]$ balances ground-truth task pressure against teacher imitation. The displayed KL is a conceptual distribution-level objective. In practice, language-model distillation estimates it through token-level teacher and student probabilities along sampled, teacher-generated, or reference prefixes rather than summing the complete sequence distribution. The teacher signal transfers more information than one hard target because it exposes relative probability over alternatives.

The teacher signal may also include selected outputs, reasoning traces, tool trajectories, or verified synthetic examples. Distillation succeeds only where the teacher signal covers the deployment distribution and the student has enough capacity. It can transfer teacher errors, style bias, calibration flaws, and safety gaps, while losing rare capabilities hidden in the teacher’s tail.

Distillation changes student parameters and therefore produces a new checkpoint that requires broad evaluation.

### 4. Pruning and Sparsity

Pruning removes or disables parts of the learned model.

The removed components may be individual weights, attention heads, channels, experts, layers, or larger blocks. The objective is to reduce memory use or computation while preserving the behavior needed by the deployment target.

```text
source checkpoint
=> identify low-value components
=> remove or disable them
=> recover lost quality through additional training
=> new checkpoint
```

Removing individual weights creates unstructured sparsity. Removing complete channels, heads, experts, or blocks creates structured sparsity.

Structured pruning is usually easier for hardware to exploit because it changes computation in regular units. Irregular patterns may reduce the number of nonzero weights without reducing real latency. The runtime may spend additional time locating sparse values, moving metadata, or using inefficient kernels.

```text
fewer stored values
does not automatically mean
faster execution
```

Pruning can also remove components that appear unimportant on common examples but support rare tasks or failure recovery. Recovery training may restore average quality while shifting safety boundaries, calibration, or domain behavior.

Pruning is valuable only when the target runtime can exploit the resulting structure and evaluation confirms that the removed capacity was genuinely expendable.

### 5. Quantization-Aware Training

Quantization-aware training exposes the model to the target low-precision transform during optimization so that parameters can adapt to the resulting numerical error.

If $Q$ is the simulated quantization operator, the QAT objective is:

$$
\min_{\theta}\;\mathcal{L}\!\left(Q(\theta)\right)
\tag{eq V.9.2}
$$

The forward path behaves as though parameters were quantized, while gradient estimation permits the underlying trainable parameters to move. The output is a new checkpoint adapted to a particular precision, grouping, and execution regime.

QAT can preserve quality under aggressive precision better than converting a fixed checkpoint after training. It adds training cost and target dependence: a checkpoint adapted to one quantizer or kernel path may transfer poorly to another.

### 6. Factorization and Architecture Reduction

A large matrix $W\in\mathbb{R}^{m\times n}$ may be approximated by lower-rank factors:

$$
W\approx UV^\top,
\qquad
U\in\mathbb{R}^{m\times r},
\qquad
V\in\mathbb{R}^{n\times r}
\tag{eq V.9.3}
$$

The factorized parameter count is $r(m+n)$ instead of $mn$, so compression requires $r(m+n)<mn$. Recovery training can adapt the factors and surrounding model, producing a new checkpoint or architecture.

Theoretical compression does not guarantee practical speed. Two smaller matrix operations can create additional kernel launches, intermediate traffic, or synchronization. Architecture reduction must therefore be measured on the target runtime rather than inferred from parameter count alone.

### 7. Artifact Optimization

Artifact optimization converts a selected checkpoint into a representation that an inference stack can store, load, and execute.

```text
selected checkpoint
=> serialize and shard
=> choose precision and calibration
=> convert tensor layouts
=> bind runtime metadata
=> compile for target hardware
=> deployable artifact
```

The objective is to preserve acceptable behavior while meeting deployment constraints such as memory, startup time, throughput, latency, compatibility, and cost.

The source checkpoint remains fixed. The artifact is a new execution representation of that checkpoint.

### 8. What a Model Artifact Contains

A deployable artifact contains more than weight values.

It may include:

```text
weight tensors
+ architecture configuration
+ tokenizer files
+ special-token definitions
+ tensor names, shapes, and data types
+ shard and placement maps
+ quantization scales and metadata
+ expert placement information
+ prompt or chat templates
+ compiler or runtime target
+ version and provenance records
```

A mismatch in any of these components can alter behavior or prevent loading. Correct weights paired with the wrong tokenizer can produce invalid tokenization. A different chat template can change instruction following. Incorrect expert placement can break a mixture-of-experts model. A missing configuration field can cause the runtime to interpret the same tensors incorrectly.

The artifact contract therefore includes every component required to reproduce the tested behavior.

### 9. Post-Training Quantization

Post-training quantization maps fixed full-precision weights $w$ into a lower-precision integer representation $q$ without updating the source checkpoint.

For scale $s$, zero point $z$, and representable integer range $[q_{\min},q_{\max}]$, a simple affine quantizer is:

$$
q
=
\operatorname{clip}\!\left(
\operatorname{round}\!\left(\frac{w}{s}\right)+z,
q_{\min},
q_{\max}
\right)
\tag{eq V.9.4}
$$

The reconstructed weight $\widehat w$ is:

$$
\widehat w=s(q-z)
\tag{eq V.9.5}
$$

The approximation error $e=w-\widehat w$ depends on clipping range, scale, zero point, precision, and grouping. Calibration uses representative tensors or activations to choose these quantities.

Granularity may be per tensor, channel, group, or block. Finer grouping usually reduces error but increases metadata and implementation cost. Embeddings, output projections, attention layers, routers, and outlier-heavy channels may require higher precision, producing a mixed-precision artifact.

The source checkpoint remains fixed. The output artifact approximates it under a specific numerical and kernel contract.

### 10. Weight Precision and Deployment Memory

For $N_{\theta,\mathrm{stored}}$ stored parameters at $b$ bits per parameter, the raw weight memory $M_{\mathrm{weights}}$ is approximately:

$$
M_{\mathrm{weights}}\approx\frac{N_{\theta,\mathrm{stored}}b}{8}
\tag{eq V.9.6}
$$

This excludes quantization scales, zero points, padding, alignment, duplicated shards, runtime workspaces, and KV cache. Lower precision reduces storage and memory traffic only when the target kernels exploit the format efficiently.

For the running synthetic $6.2$-billion-parameter model from V.5, raw weights require approximately $12.4$ GB at 16 bits, $6.2$ GB at 8 bits, and $3.1$ GB at 4 bits. These are representation sizes, not complete serving-memory requirements.

Weight compression may have little effect when KV cache, activations, communication buffers, or temporary workspaces dominate. Model optimization must therefore measure complete runtime memory and latency, not weight size alone.

### 11. KV-Cache Quantization

The KV cache stores temporary attention state for active sequences. It belongs to the serving process rather than the checkpoint.

Quantizing this cache can reduce memory use and memory traffic, especially for long contexts or many concurrent requests.

```text
weight quantization
=> changes the stored model artifact

KV-cache quantization
=> changes temporary inference state
```

These transformations have different failure surfaces. Weight quantization can affect behavior across all requests. KV-cache quantization may create errors that grow with context length or generation length.

KV-cache compression should therefore be evaluated under realistic sequence lengths, batch sizes, and generation patterns rather than only on short benchmark prompts.

### 12. Serialization and Sharding

Large checkpoints are divided into files or shards so they can be stored, transferred, loaded, and distributed across devices.

Serialization records tensor values and the information required to interpret them. Sharding decides which values belong in each file or device placement.

```text
checkpoint tensors
=> stable names, shapes, and data types
=> shard map
=> files loadable by the target runtime
```

A sharded artifact can be numerically correct and still fail because of inconsistent tensor names, incorrect ordering, tied-weight assumptions, missing shards, expert-placement errors, or incompatible configuration.

Reliable serialization includes integrity checks and explicit versioning. The runtime should be able to confirm that every required component belongs to the same tested artifact.

### 13. Tensor Layout, Kernels, and Compilation

The mathematical model does not determine one physical execution plan.

The same operation can run at very different speeds depending on tensor layout, memory access, kernel choice, operation fusion, padding, batch shape, and accelerator architecture.

Compilation can improve execution by:

```text
fusing adjacent operations
=> fewer launches and less memory traffic

selecting specialized kernels
=> better accelerator utilization

planning memory in advance
=> less allocation overhead

specializing for known shapes
=> faster execution with less flexibility
```

A compiler may produce different engines for different batch sizes, context ranges, precision formats, or hardware targets. An artifact optimized for one accelerator may perform poorly or fail on another.

A smaller or more compressed model can therefore be slower when its operations do not match efficient kernels. Target-runtime profiling is more reliable than theoretical operation counts.

### 14. Artifact Provenance and Integrity

Every artifact should be traceable to the exact process that produced it.

```text
source checkpoint
+ conversion software and version
+ calibration data
+ precision and grouping choices
+ tensor layout
+ target runtime and hardware
+ evaluation results
+ integrity identifier
```

Provenance enables rollback, reproduction, security review, and incident analysis. Without it, a team may know that an artifact failed but be unable to identify the checkpoint, converter, calibration set, or runtime combination responsible.

A release record should bind the tested checkpoint, artifact, tokenizer, prompt template, runtime version, serving engine, and evaluation results into one deployable identity.

### 15. Model Optimization versus Runtime and Serving Optimization

Model optimization changes the checkpoint or artifact. Runtime and serving optimization change how requests are routed, given temporary state, scheduled, and executed.

| Model or artifact optimization | Runtime or serving optimization |
|---|---|
| Distill a smaller checkpoint | Route simple requests to an existing smaller model |
| Quantize model weights | Quantize or page the KV cache |
| Prune or reduce architecture | Increase batching or improve request scheduling |
| Compile a hardware-specific engine | Add prefix caching |
| Encode expert layout in the artifact | Change live device placement or routing |

The two layers interact. Quantization may make larger batches possible. Better scheduling may make an uncompressed model economical. Request routing may reduce cost without changing the model.

Keeping the layers separate helps identify the best intervention. A latency problem caused by poor scheduling should not automatically trigger model compression. A memory problem caused by weight size may not be solved by request routing.

### 16. Evaluation After Optimization

Every transformation requires evaluation, but the required scope depends on what changed.

A new checkpoint produced by distillation, pruning, architecture reduction, or quantization-aware training has undergone learning or structural change. It requires broad capability, safety, robustness, calibration, and regression evaluation.

A new artifact produced from a fixed checkpoint requires:

```text
loading and integrity tests
+ numerical comparison
+ capability and safety regression tests
+ long-context and structured-output tests
+ latency, throughput, and memory measurements
+ compatibility tests on the target runtime
```

Artifact evaluation should include sensitive slices such as rare tokens, multilingual text, tool-call formats, long prompts, long generations, and high-concurrency workloads. Small average differences can hide severe failures in one domain or execution path.

The release object is not the source checkpoint alone. It is the exact combination of checkpoint, artifact, tokenizer, prompt template, runtime, and serving configuration that passed evaluation.

### 17. Common Failure Modes

| Failure | Responsible layer | Better response |
|---|---|---|
| Distilled model loses a rare domain | Student training data or capacity | Improve coverage, weighting, verification, or student size |
| Pruned model shows no speed gain | Sparsity pattern or kernel support | Use hardware-supported structure or stop pruning |
| Low-precision model produces malformed output | Quantization calibration or sensitive tensors | Change grouping, calibration, or mixed-precision policy |
| Artifact loads but behaves differently | Tokenizer, template, configuration, or runtime mismatch | Version and test the full artifact contract |
| Compressed model is theoretically smaller but slower | Layout, kernels, or memory traffic | Profile the target engine and change the execution plan |
| Rollback cannot identify the source | Missing provenance | Bind every artifact to its checkpoint, conversion, and evaluation records |

The recurring principle is:

```text
optimize the responsible layer
and measure the result on the real deployment path
```

### 18. Limitation and Transition

Model optimization produces the learned checkpoint or executable artifact that a deployment can load. It does not govern the request lifecycle around that artifact.

Retrieval, tools, memory, orchestration, permissions, monitoring, and user-state handling belong to the production runtime. V.10 examines how that runtime constructs requests, governs actions, and combines multiple model calls into one product response.

### 19. Key Takeaways

* Checkpoint optimization changes learned parameters; artifact optimization changes execution representation under fixed learned state.
* Distillation, pruning, and quantization trade capacity, precision, coverage, and hardware efficiency in different ways.
* Theoretical compression produces value only when the target runtime can exploit its structure and kernels.
* A deployable artifact includes tokenizer, configuration, templates, metadata, provenance, and runtime assumptions-not weights alone.
* Every transformed checkpoint or artifact requires evaluation and versioning appropriate to the change.


## Chapter V.10: Production Runtime - Tools, Retrieval, Memory, and Orchestration

### 1. The Problem

A model artifact maps context to token probabilities. A product must decide what context to provide, which evidence to retrieve, which state to preserve, which actions are permitted, and what happens when any component fails.

```text
model artifact
=> governed evidence, state, and action environment
=> production runtime
=> product behavior
```

The runtime owns external state and execution. The checkpoint can propose an action, it cannot authorize or complete it by itself.

### 2. The Runtime-to-Serving Loop

The runtime owns the request lifecycle around each serving call.

```text
request
=> authenticate and classify
=> load permitted state
=> retrieve evidence if needed
=> build model request
=> call serving
=> validate returned text or action
=> execute authorized tool
=> append observation
=> repeat or finalize
```

Serving executes the artifact and returns a raw model result. The runtime decides whether that result is final output, a proposed tool action, an invalid response, or an intermediate state requiring another call.

This boundary localizes failure. A model error, retrieval miss, authorization denial, and serving timeout require different interventions.

### 3. Context Construction

The runtime assembles:

```text
trusted system and application instructions
+ user request and conversation
+ retrieved evidence
+ memory
+ tool definitions and observations
+ output constraints
```

Context construction is an allocation problem under the runtime context budget $T_{\mathrm{runtime}}$: the maximum number of input tokens the deployed request may contain after any space reserved for generation and runtime overhead.

More context can add evidence while increasing prefill cost, distraction, and instruction conflict. When candidate material exceeds the budget, the runtime must rank, compress, summarize, or omit content.

Trusted instructions, user content, retrieved records, and tool outputs should remain distinguishable. Untrusted text must not silently become governing policy. Selection, ordering, and truncation determine the evidence the model can actually use.

### 4. Retrieval

Retrieval-augmented generation changes current evidence rather than learned parameters:

```text
query construction
=> candidate retrieval
=> reranking
=> context insertion
=> answer grounded in selected evidence
```

The full mechanism includes indexing, freshness, access control, chunking, metadata, ranking, and evidence use. Retrieval can fail even when relevant records exist: the query may be weak, the chunk may omit necessary context, the reranker may prefer a superficial match, or the model may ignore the evidence.

Chunk size creates a trade-off. Small chunks improve local precision but lose surrounding structure. Large chunks preserve context but consume more tokens and may dilute relevance. Source identity, timestamp, authority, and access scope should travel with the text.

### 5. Memory

Memory is persistent product state, not a new model weight. It may store user preferences, task state, confirmed facts, or summaries.

```text
conversation content
=> candidate memory
=> validate and classify
=> store with provenance and lifecycle
=> retrieve when relevant
```

A model-generated summary should not become trusted memory automatically. Useful memory requires provenance, confidence, consent, correction, expiration, and deletion. Otherwise a temporary hallucination becomes a persistent product fact.

### 6. Tools, Validation, and Authorization

A tool loop is:

```text
model proposes tool and arguments
=> runtime validates syntax and semantics
=> policy authorizes or denies
=> executor performs the operation
=> observation returns as untrusted data
```

Three checks remain separate:

| Check | Question |
|---|---|
| Syntax | Does the output match the required schema? |
| Semantics | Do the arguments represent a coherent intended action? |
| Authorization | Is this user and system allowed to perform it now? |

Least privilege limits each tool to necessary resources and actions. High-impact or irreversible operations may require explicit confirmation, transaction limits, sandboxing, or human approval. Valid JSON is not permission.

### 7. Orchestration and Explicit State

Multi-step tasks should use explicit state rather than relying only on free-form dialogue. The runtime records the current task state, proposed action, returned observation, governing policy, and completion status.

```text
current state
=> proposed action
=> authorized execution
=> observation
=> validated state transition
```

Explicit state supports branching, retries, audit, cancellation, and recovery. Common orchestration patterns include plan-and-execute, generator-verifier, retrieval-then-answer, and human approval.

More model calls add both capability and failure surfaces. Orchestration is justified when the task contains separable states, checks, or tools-not because more loops are intrinsically better.

### 8. Lifecycle Threat Surface

| Threat | Primary entry point | Main control |
|---|---|---|
| Data poisoning | Collection, synthetic generation, or feedback data | Provenance, source controls, anomaly checks, held-out evaluation |
| Checkpoint or artifact tampering | Storage, conversion, distribution, or loading | Integrity hashes, signing, access control, reproducible lineage |
| Dependency and compiler compromise | Training, conversion, or serving software | Pinned dependencies, build provenance, isolation, security review |
| Retrieval poisoning | Indexed or retrieved records | Provenance, source policy, ranking, and untrusted-data boundaries |
| Prompt or tool injection | User, document, memory, or tool output | Instruction separation, validation, and least privilege |
| Secret exfiltration | Context, connectors, memory, logs | Data minimization, redaction, access and egress control |
| Privilege escalation | Tool choice or arguments | Server-side authorization independent of model claims |
| Model extraction | Repeated endpoint queries | Identity, rate, anomaly, and output controls |
| Abuse automation | High-volume harmful use | Quotas, monitoring, and policy enforcement |
| Denial-of-wallet | Long prompts, loops, and expensive tools | Budgets, recursion limits, admission control, cancellation |
| State poisoning | Unvalidated memory writes | Provenance, confirmation, correction, and deletion |

Threats originate across the lifecycle even when their effects surface at runtime. Exact data lineage, checkpoint, artifact, dependency, policy, retrieval, tool, and serving versions must remain traceable.

### 9. Observability and Production Feedback

A request trace should connect:

```text
input and classification
=> constructed context and retrieved records
=> artifact and serving route
=> generated actions and policy decisions
=> tool results
=> final output
=> latency, cost, and evaluator or user signal
```

Logs create privacy and security risk, so collection should be minimized, redacted, access-controlled, and retained for defined periods.

Telemetry becomes control through a feedback loop:

```text
failure or drift
=> reproduce under known versions
=> classify responsible layer
=> estimate severity and exposure
=> mitigate or roll back
=> add regression test
=> update data, checkpoint, artifact, runtime, serving, or policy
```

User interactions are not automatically training data. They may contain private, adversarial, or unrepresentative content and should first become governed evaluation or incident records.

### 10. Failure Handling

Retrievers, tools, models, and servers fail independently. Fallbacks include bounded retries, alternate models or tools, cached evidence, read-only mode, clarification, human handoff, and explicit failure.

Retries must respect idempotency. Repeating a search is usually safe. Repeating a payment or message send can duplicate side effects. State should record whether an operation started, completed, or remains uncertain.

### 11. Runtime Failure Modes

| Failure | Responsible mechanism | Better fix |
|---|---|---|
| Irrelevant citations | Retrieval or evidence-use failure | Improve query, index, ranking, and grounding checks |
| Model obeys malicious document | Untrusted data entered instruction channel | Separate channels and restrict actions |
| False fact persists | Unvalidated summary became memory | Add provenance, confirmation, correction, and expiry |
| Valid tool call causes harm | Model proposal was treated as authorization | Enforce least privilege and confirmation |
| Multi-step task repeats side effects | State or idempotency is weak | Use operation IDs and completion records |
| Costs escalate in a loop | No request or tool budget | Add admission, recursion, and cancellation controls |

### 12. Key Takeaways

* The runtime builds model requests, calls serving, validates outputs, manages state, and governs external actions.
* Retrieval changes current evidence, memory changes persistent product state, neither changes weights.
* Syntax, semantic validity, and authorization are different checks.
* Explicit state machines and least privilege make multi-step tool use governable.
* Observability should close a production feedback loop without turning raw user traffic into ungoverned training data.


## Chapter V.11: Inference Serving at Scale - Scheduling, MoE, Infrastructure, and Throughput

### 1. The Problem

The runtime has decided that a model call is needed. Serving maps many variable autoregressive requests onto finite memory, bandwidth, compute, network, queue, power, and reliability budgets.

```text
model requests
=> admission, scheduling, state placement, and execution
=> useful tokens at acceptable latency, reliability, and cost
```

Prompt processing and token generation have different workload shapes; this asymmetry organizes the system.

### 2. The Serving Contract

Serving receives an artifact, a constructed request, and resource state. It returns model output plus queue, prefill, decode, cache, route, and termination metadata. The tested contract includes:

```text
artifact and tokenizer version
+ context and output limits
+ decoding and stopping policy
+ priority and deadline
+ cache, adapter, and tenant identity
+ cancellation and error semantics
```

Timeouts, truncation, route changes, and cache misses can alter product behavior without changing weights.

### 3. Prefill and Decode

```text
route and admit
=> allocate model and KV state
=> prefill input tokens
=> decode iteratively
=> stream or buffer
=> release state and emit telemetry
```

Prefill processes prompt positions in parallel and creates the initial KV cache. Decode adds one token per active sequence step while repeatedly reading weights and cache. Long prompts increase prefill and initial state; long outputs increase serial decode work.

### 4. KV Cache and Serving Memory

For $L$ Transformer blocks, $B_{\mathrm{serve}}$ active sequences, cached length $T_{\mathrm{cache}}$, $n_{\mathrm{kv}}$ KV heads, head width $d_h$, and $b_{\mathrm{elem}}$ bytes per element:

$$
M_{\mathrm{KV}}
\approx
2LB_{\mathrm{serve}}T_{\mathrm{cache}}n_{\mathrm{kv}}d_hb_{\mathrm{elem}}.
\tag{eq V.11.1}
$$

Weights are shared across requests; KV state grows with each sequence and cached token. Total demand is approximately:

$$
M_{\mathrm{serve}}
\approx
M_{\mathrm{weights}}+M_{\mathrm{KV}}+M_{\mathrm{act}}+M_{\mathrm{buffers}}+M_{\mathrm{runtime}}.
\tag{eq V.11.2}
$$

For the running synthetic model with $L=32$, $n_{\mathrm{kv}}=8$, $d_h=128$, $B_{\mathrm{serve}}=32$, $T_{\mathrm{cache}}=8192$, and 16-bit cache elements, $M_{\mathrm{KV}}$ is about $34.4$ GB. This exceeds the raw 4-bit weight size of about $3.1$ GB by more than an order of magnitude. Long-context concurrency can therefore be cache-bound even after aggressive weight quantization.

Grouped-query attention lowers $n_{\mathrm{kv}}$; paging reduces fragmentation; cache quantization lowers $b_{\mathrm{elem}}$; admission constrains concurrency and length.

### 5. Batching, Scheduling, and Prefix Reuse

Continuous batching removes completed sequences and admits waiting work at each step. Larger batches improve weight reuse until cache pressure, bandwidth, or queue delay dominates. The scheduler trades throughput against time to first token, fairness, deadlines, and tenant isolation.

Shared prefixes can reuse KV state only when artifact, tokenizer, tokens, positions, adapter, and precision match. Cache identity is also an authorization boundary: efficiency must not expose another tenant’s context.

### 6. MoE Inference

Part IV established sparse expert selection as an architectural mechanism. Chapter V.5 showed how training must dispatch those assignments, maintain the full expert state, and control load balance. Serving now has to execute the same learned routing under request-time latency, memory, and network constraints.

```text
token state
=> learned router
=> selected experts
=> network movement when experts are remote
=> expert computation
=> return to residual path
```

The router parameters are fixed during ordinary inference, but the selected experts remain token-dependent. Different prompts, generated tokens, languages, domains, and request mixes can therefore produce different expert traffic without any checkpoint change.

MoE lowers active expert arithmetic per token, but the complete expert bank remains part of the artifact and must be stored somewhere accessible to the deployment. Expert parallelism distributes that bank across devices, which turns token-dependent selection into data movement. A dense layer gives each device relatively predictable work for a fixed batch shape; an MoE layer can create uneven work even when the number of tokens is unchanged.

Hot experts can overload particular devices or links while other experts idle. The resulting straggler can delay the whole token step, so average utilization can look acceptable while tail latency degrades. Balanced training, capacity rules, expert replication, topology-aware placement, and controlled rerouting can reduce this problem.

The serving trade-off is therefore:

```text
less active expert arithmetic
+ full expert-bank storage
+ token-dependent dispatch
+ communication
+ imbalance and tail-latency risk
```

Sparse activation changes the arithmetic profile; it does not remove the physical cost of making the selected parameters reachable at the right time.

### 7. Parallelism and Data Movement

| Parallelism | Serving role | Main cost |
|---|---|---|
| Tensor | Split large matrix operations | Communication each layer |
| Pipeline | Split block ranges | Bubbles and scheduling |
| Expert | Distribute MoE experts | All-to-all routing |
| Context | Split long-sequence work | Attention communication |
| Replica | Serve independent groups | Weight replication and load balance |

Arithmetic intensity is:

$$
\mathcal I_{\mathrm{arith}}
=\frac{\text{operations}}{\text{bytes moved}}.
\tag{eq V.11.3}
$$

A roofline-style upper bound is:

$$
\Phi_{\mathrm{attainable}}
\le
\min\!\left(\Phi_{\mathrm{peak}},B_{\mathrm{mem}}\mathcal I_{\mathrm{arith}}\right).
\tag{eq V.11.4}
$$

Decode is often bandwidth-bound. Batching increases reuse, quantization reduces bytes moved, and fusion removes intermediate traffic.

For communication volume $V_{\mathrm{comm}}$, link bandwidth $B_{\mathrm{link}}$, and startup latency $t_{\mathrm{latency}}$:

$$
t_{\mathrm{comm}}
\gtrsim
t_{\mathrm{latency}}+\frac{V_{\mathrm{comm}}}{B_{\mathrm{link}}}.
\tag{eq V.11.5}
$$

A partition is beneficial only when saved local memory or compute exceeds its communication and scheduling cost.

### 8. Physical Infrastructure and Executable Efficiency

Serving spans device memory and scale-up links, scale-out networks, host CPUs, artifact storage, compiler kernels, power, cooling, health isolation, and spare capacity. The hardware hierarchy determines where weights, activations, cache, and expert traffic can move within service targets.

Vendor implementations change, but the dependencies remain: model placement, data movement, executable kernel coverage, loading time, sustained power, and failure reserve constrain goodput.

### 9. Serving Optimizations

Speculative decoding uses a cheaper draft process and target-model verification:

```text
draft proposes a block
=> target verifies
=> commit accepted prefix
=> replace rejected suffix
```

Only target-verified states become authoritative cache. Gain depends on draft cost, acceptance, verification efficiency, and branch-state overhead.

Routing can send easier requests to smaller artifacts and escalate uncertain or high-risk work. Streaming reduces perceived latency but may expose output before later checks. Prefix caching, quantization, fusion, and scheduling all modify $C_{\mathrm{serving}}$ in the lifecycle economics below; none is a free speedup independent of workload and hardware.

### 10. Metrics, Capacity, and Rollout

Core metrics include time to first token, inter-token latency, end-to-end latency, prefill/decode throughput, goodput, cache utilization, tail latency, reliability, and cost per qualified request. Capacity models need arrival rates, prompt/output distributions, cache demand, loading time, rollout concurrency, and failure reserve-not only fixed-length throughput.

Every artifact, kernel, scheduler, cache policy, template, or route requires exact versioning, canary or shadow rollout, health criteria, and rollback.

### 11. Lifecycle Economics

Let $N_{\mathrm{qualified}}$ be lifetime outputs meeting versioned quality, safety, latency, and reliability criteria. A simplified lifecycle cost per qualified output is:

$$
c_{\mathrm{lifecycle}}
=
\frac{C_{\mathrm{training}}+C_{\mathrm{serving}}+C_{\mathrm{runtime}}+C_{\mathrm{failure}}}{N_{\mathrm{qualified}}}.
\tag{eq V.11.6}
$$

The cost partitions are mutually exclusive: development, serving execution, runtime augmentation, and failure/recovery are assigned once. Larger models can be worthwhile when they raise qualified output or reduce costly recovery; smaller models can dominate at volume. Longer context, extra candidates, and tools are justified only when marginal quality exceeds marginal cost and delay.

The denominator prevents cheap but unacceptable tokens from looking efficient and links model design, evaluation, runtime policy, and infrastructure.

### 12. Serving Failure Modes

| Failure | Mechanism | Better fix |
|---|---|---|
| High throughput, poor user latency | Batches and queues optimize aggregate tokens | Optimize goodput and latency-aware admission |
| Long prompts cause OOM | Aggregate KV and buffers exceed capacity | Control context, cache, precision, and concurrency |
| MoE tail spikes | Hot experts or all-to-all contention | Improve balance, replication, placement, and routing |
| Lower-bit artifact is slower | Kernels or dequantization are inefficient | Profile hardware-native execution |
| Cache crosses tenants | Isolation and keys are weak | Enforce tenant-aware ownership and lifecycle |
| Rollback restores weights but not behavior | Engine, template, route, or cache policy differs | Version the full serving contract |

### 13. Key Takeaways

* Serving allocates variable autoregressive work under finite memory, bandwidth, compute, queue, network, power, and reliability constraints.
* Prefill and decode require different scheduling, while KV state grows with active sequences and cached length.
* MoE saves active arithmetic but adds expert storage, routing, communication, and imbalance.
* Roofline and communication limits explain why peak FLOPs do not determine token goodput.
* Production quality depends on versioned contracts, capacity, rollout, telemetry, and lifecycle cost per qualified output.


## Synthesis

This part began with a decoder-only Transformer and ended with a deployed language-centered system. The central result is that an LLM in reality is neither the architecture alone nor the checkpoint alone. It is a controlled composition of learned state, temporary inference state, executable artifacts, external evidence, serving resources, and operational decisions.

```text
training distribution
=> pretraining trajectory
=> candidate checkpoints
=> selected checkpoint
=> project-dependent checkpoint transformations
=> selected serving checkpoint
=> deployable artifacts
=> governed runtime and serving
=> product behavior
```

Each transition changes a different object. Training and post-training change learned parameters $\theta$. Artifact optimization changes how a selected checkpoint is represented and executed. Instructions and demonstrations can specify temporary tasks through context-conditioned activations, single model calls can expand workspace, and the runtime orchestrates candidate branches and model-based checks. Runtime augmentation supplies retrieved evidence, persistent product state, external verifiers, and authorized action. Serving maps requests onto finite memory, bandwidth, compute, communication, queue, power, and reliability capacity.

MoE makes this level separation especially concrete. Architecture defines the expert banks and sparse routing rule. Training executes only selected experts per token while maintaining the full trainable expert state. Checkpoints and artifacts must preserve every expert and the metadata needed to interpret or place them. Serving executes the same learned routing under physical network and latency constraints. One architectural choice therefore creates different arithmetic, memory, communication, artifact, and serving consequences at different lifecycle layers.

This separation explains why product behavior cannot be attributed to “the model” as one undifferentiated cause.

```text
observed behavior
=> checkpoint capability
+ current context and evidence
+ model-call and runtime-orchestration policy
+ external evidence, authorization, and persistent state
+ artifact and serving behavior
+ physical operating conditions
```

The practical discipline is failure localization. A stale answer may require retrieval rather than retraining. Weak multilingual capability may originate in collection, filtering, tokenizer efficiency, or realized mixture exposure. A malformed tool request may require protocol training or schema validation. An unsafe tool action is an authorization failure even when the model proposed it. High latency may come from prompt length, KV-cache pressure, batching, routing, artifact precision, communication, or queueing rather than model quality.

The best intervention belongs to the layer that created the failure.

Evaluation is the control system that decides which records survive, which training trajectory continues, which checkpoint is selected, which artifact is deployable, which runtime action is permitted, and whether a release should expand, restrict, or roll back.

```text
candidate state or system
=> evidence under defined conditions
=> failure and uncertainty analysis
=> continue, revise, restrict, release, or stop
```

A score becomes useful only when its target, harness, resource budget, and decision consequence are known. Capability, safety, calibration, robustness, latency, and cost cannot be compressed safely into one universal number. A small average gain does not cancel a severe reproducible failure.

Part V also establishes that model quality and economics are coupled. More parameters, longer context, more candidates, additional tools, stronger verification, and greater redundancy can improve capability or reliability, but each consumes training cost, serving memory, bandwidth, latency, energy, or operational complexity. The relevant output is not raw tokens. It is output that meets the required quality, safety, latency, and reliability conditions.

```text
useful capability
under safety, latency, reliability, and lifecycle-cost constraints
=> deployable value
```

A real LLM system can now be stated precisely:

```text
configured language model and tokenizer
+ checkpoint learned from a controlled training distribution
+ checkpoint-producing transformations selected for the target behavior
+ artifact prepared for a specific execution environment
+ model-call policy for in-context task conditioning, direct decoding, and workspace
+ runtime orchestration for branching, verification, context, evidence, memory, authorization, and external action
+ serving system that manages cache, scheduling, communication, and hardware
+ continuous evaluation, security, observability, economics, and feedback
```

No single layer owns the final answer. The checkpoint supplies learned conditional prediction. The runtime supplies current evidence and governs action. Serving supplies executable capacity. Evaluation controls change. Infrastructure and economics set the physically and organizationally reachable boundary.

Part VI extends the same systems logic beyond language. Images, audio, video, documents, and interfaces introduce new representations and alignment problems, but the lifecycle discipline remains: identify the object being changed, locate the responsible layer, and evaluate the complete system under real operating conditions.


---

# Part VI: From LLM to Large Multimodal Foundation Model

## Introduction

Part V ended with a language-centered model inside a governed production system. The model could use any evidence already placed in its context, while the world arrives through many signal types.

A photograph preserves spatial structure. A waveform preserves acoustic change over time. A video preserves spatial state across time. A document binds language to layout, regions, and hierarchy. A software screen adds visible state and possible actions. Converting these signals into prose before the model receives them can discard exactly the evidence the task depends on.

```text
world signal
=> human or external system describes it in text
=> language model reasons over the description
```

This path is useful, but the description is an information bottleneck. A caption may omit a small object. A transcript may remove tone, overlap, or background sound. OCR may recover words while losing table structure. A written summary of a video may remove event order.

A large multimodal foundation model reduces that bottleneck by learning interfaces for non-text evidence.

```text
raw signal
=> modality-specific encoding
=> structured internal representation
=> shared comparison or generative computation
=> prediction, generated media, or proposed action
```

The raw modalities remain distinct. Pixels are spatial measurements before encoding. Audio is a temporal signal. Video is a space-time signal. Text is a symbolic sequence. Their internal representations become compatible for selected operations.

```text
same raw representation is unnecessary
compatible internal use is necessary
```

That compatibility has two major forms.

```text
global embedding
=> compare, rank, retrieve, cluster, or classify across modalities

structured modality tokens
=> place detailed non-text evidence inside generative computation
```

These paths are related but not interchangeable. A single image embedding can support image-text retrieval without preserving enough local evidence for chart reading or object counting. A projector can adapt patch-level visual states into a language model’s context without placing them in the same global contrastive embedding space.

The path begins with visual representation, because vision exposes the central difficulty clearly: meaning must be built from spatial structure rather than read from one pixel. CNNs and Vision Transformers construct visual states, contrastive objectives align global representations, connectors place structured modality states into language-model context, audio, video, documents, and screens preserve different kinds of evidence, and generative models produce images, audio, and video.

Specialist 3D, multi-view, sensor-fusion, and embodied-control systems instantiate the same representation-fusion-runtime pattern, but their domain-specific geometry and control loops lie outside this Part’s detailed scope.

The final chapters return to the system boundary. Multimodal inference still requires context construction, routing, authorization, serving, and evaluation. Grounding still means support by identifiable evidence, not automatic truth. A frontier model remains distinct from the wider frontier system that supplies external state, tools, generators, execution, and control.

The governing chain is:

```text
language-centered LLM system
=> non-text raw signal
=> modality-specific structure
=> modality-specific encoder
=> structured modality representation
=> global embedding for comparison
   or adapted token sequence for generation
=> multimodal objective pressure
=> combined model context
=> conditional prediction, media generation, or action proposal
=> evidence support and failure localization
=> large multimodal learned core inside a governed frontier system
```

Part VI completes the project’s mechanical stage by extending the same representation, learning, runtime, and responsibility boundaries beyond text.


## Notation

Part VI inherits the guide-wide probability and Transformer notation where those objects recur. Modality-local tensors and dimensions use explicit subscripts so they do not redefine earlier symbols. In particular, $\mathcal V$ remains the text vocabulary, $V$ remains available for attention Value activations, $d_{\mathrm{model}}$ remains the residual-stream width of the language model, $q_{\theta}$ remains a learned conditional distribution, and $\ln$ denotes the natural logarithm.

### 1. Modalities and Interfaces

| Symbol | Meaning |
|---|---|
| $\mathcal M$ | Set of supported modalities. |
| $m\in\mathcal M$ | Modality index, such as text, image, audio, or video. |
| $x^{(m)}$ | Raw or preprocessed input from modality $m$. |
| $E_{m}$ | Modality-specific encoder. |
| $H^{(m)}=E_{m}(x^{(m)})$ | Structured encoder representation for modality $m$. |
| $C_{m}$ | Connector, projector, adapter, resampler, or other learned interface. |
| $A^{(m)}=C_{m}(H^{(m)})$ | Modality states adapted for downstream generative computation. |
| $K_{m}$ | Number of adapted context tokens contributed by modality $m$. |
| $d_{m}$ | Hidden width of a modality encoder. |
| $d_{e}$ | Width of a global comparison embedding. |
| $d_{\mathrm{model}}$ | Hidden width expected by the language model. |

A generic modality interface is:

$$
H^{(m)}=E_{m}\!\left(x^{(m)}\right),
\qquad
A^{(m)}=C_{m}\!\left(H^{(m)}\right)
\in\mathbb{R}^{K_{m}\times d_{\mathrm{model}}}.
\tag{eq VI.0.1}
$$

$E_{m}$ preserves structure useful for the modality. $C_{m}$ must provide a learned functional interface in addition to matching dimensions.

### 2. Visual Objects

| Symbol | Meaning |
|---|---|
| $X_{\mathrm{img}}$ | Image tensor. |
| $H_{\mathrm{img}},W_{\mathrm{img}},C_{\mathrm{img}}$ | Image height, width, and measured channels. |
| $P_{h},P_{w}$ | Patch height and width. |
| $N_{p}$ | Number of image patches. |
| $d_{\mathrm{vis}}$ | Vision-encoder hidden width. |
| $H^{(\mathrm{vis})}$ | Structured visual representation, often patch or region states. |

### 3. Audio and Video Objects

| Symbol | Meaning |
|---|---|
| $N_{s}$ | Number of waveform samples. |
| $f_s$ | Audio sampling frequency in samples per second. |
| $N_{a}$ | Number of audio frames or encoded acoustic states. |
| $N_{f}$ | Number of sampled video frames. |
| $N_{\mathrm{vid}}$ | Number of video states or space-time tokens entering a model stage. |

$T$ remains available for text-sequence length in contexts where Part IV notation is reused. Part VI therefore uses $N_{s}$, $N_{a}$, $N_{f}$, and $N_{p}$ rather than overloading $T$ for every modality.

### 4. Comparison Embeddings

| Symbol | Meaning |
|---|---|
| $e^{(m)}\in\mathbb{R}^{d_{e}}$ | Global embedding from modality $m$. |
| $u_{i},v_{i}$ | Normalized embeddings for paired examples. |
| $\tau$ | Contrastive temperature. |
| $S_{ij}$ | Similarity logit between examples $i$ and $j$. |

A global embedding is a compressed point used for comparison. Structured token sequences and generative reconstruction latents are separate objects.

### 5. Generative Objects

| Symbol | Meaning |
|---|---|
| $z$ | Latent variable or latent media state. |
| $G_{\theta}$ | Generator or generative decoder. |
| $D_{\phi}$ | Discriminator in an adversarial framework. |
| $x_{0}$ | Clean data sample in diffusion notation. |
| $x_{t}$ | Corrupted or intermediate state at generation time $t$. |
| $x_{\mathrm{src}}$ | Source sample from a simple distribution in flow-matching notation. |
| $x_{\mathrm{data}}$ | Data sample paired with $x_{\mathrm{src}}$ in flow-matching notation. |
| $\epsilon$ | Gaussian noise or predicted noise, depending on context. |
| $v_{t}(x)$ | Velocity field used by a continuous transport model. |
| $N_{\mathrm{code}}$ | Number of vectors in a media codebook. |
| $\operatorname{sg}[a]$ | Stop-gradient operator: its forward value is $a$, while its derivative through that argument is treated as zero. |

The word **token** is always qualified when ambiguity matters:

```text
text token
image patch token
audio representation token
video space-time token
adapted context token
discrete media-code token
```

A continuous encoder state remains continuous unless a tokenizer or quantizer maps it to an index. Media-code tokens and text tokens use different code systems. A global embedding is one vector rather than a token sequence.

### 6. Parameters, Activations, and Runtime Objects

Learned weights include modality encoders, connectors, language-model weights, projection heads, generators, and modality decoders. Encoder states, adapted tokens, similarity matrices, latent trajectories, logits, and generated samples are computed activations or outputs.

Runtime evidence, retrieved records, files, tool results, persistent memory, permissions, and executed actions remain external system objects, as established in Part V. A model may propose an action or generator request, the runtime authorizes and executes it.


## Chapter VI.1: From LLM to Large Multimodal Foundation Model

### 1. The Problem

A language model receives a sequence of text-token representations and estimates a conditional distribution over future tokens. This interface is powerful because language can describe many domains. A description is a compressed intermediary rather than the original evidence.

Consider four requests:

```text
What does this chart show?
What did the speaker emphasize?
What changed between these video moments?
Which control should be selected on this screen?
```

The answer may depend on axis scale, vocal stress, temporal order, or spatial layout. A text-only model can answer only after another process has extracted those details and placed them in text. If that process omits or distorts them, later reasoning starts from damaged evidence.

The deeper multimodal problem is the construction of useful internal states from signals with different native structures.

### 2. The Integrated Multimodal Core

A large multimodal foundation model is a learned model, or tightly integrated family of learned models, that can transform several signal types into representations usable by a common downstream task.

The common pattern is:

```text
raw modality signal
=> modality-specific front end
=> structured modality representation
=> comparison, fusion, or generative conditioning
=> output distribution or generated media
```

Text commonly uses tokenization and an embedding matrix. Images may use a CNN or Vision Transformer. Audio may use waveform or time-frequency encoders. Video requires both spatial and temporal processing. Documents and screens may combine visual states, recognized text, layout objects, and interface state.

The front ends can remain modality-specific. Compatibility requires the complete learned system to use their resulting representations together, rather than one identical network from raw input onward.

### 3. Two Downstream Uses

The first downstream use is comparison.

```text
image => global image embedding
text  => global text embedding
=> common similarity function
=> retrieval, ranking, or classification
```

The second is generative context.

```text
image => structured visual states
=> learned connector
=> context tokens of width d_model
=> language model predicts text conditioned on visual evidence
```

Comparison asks whether two whole inputs are related. Generative context asks which detailed non-text evidence should influence an output sequence. One global point is efficient for search, many structured states preserve more information for reasoning and generation.

### 4. Multimodal Topologies

Several architectures implement the same primitive in different ways.

| Topology | Core operation | Typical strength | Main limitation |
|---|---|---|---|
| Dual encoder | Encode modalities separately and compare global embeddings | Efficient retrieval and ranking | Weak fine-grained joint interaction |
| Encoder-connector-LLM | Adapt structured modality states into language-model context | Reuses a strong generative language core | Connector and token budget can bottleneck evidence |
| Cross-attention fusion | Let one modality dynamically access states from another | Richer conditional interaction | More architectural complexity |
| Unified sequence model | Process several token or latent types through more shared computation | Stronger parameter sharing and joint modeling | Harder data, optimization, and modality balancing |
| Learned core plus generator | Use a reasoning core to condition a modality-specific generator | Produces image, audio, or video outputs | System may contain several separately trained models |

These topologies can coexist. One frontier system may use contrastive encoders for retrieval, a connector for visual question answering, and a separate diffusion or autoregressive generator for media output.

### 5. Terms and Levels

Four terms describe different properties.

| Term | Property described |
|---|---|
| Large language model | Language-centered learned prediction and generation |
| Multimodal model | Ability to consume or produce more than one modality |
| Foundation model | Broad reusable learned base adaptable across tasks |
| Frontier model | Position near the leading capability boundary of its period |

The sets overlap without being identical. A model can be multimodal but narrow. A language model can be a foundation model. A frontier system can combine a language model, several modality encoders, and specialist generators without all components sharing one training run.

This level discipline prevents a product feature from becoming a false architectural claim. Uploading an image can be implemented by a learned vision-language core, an OCR tool that returns text, or a routed specialist pipeline. The learned topology remains hidden behind the user interface.

### 6. Input and Output Multimodality

Multimodality has two directions.

```text
input multimodality
=> several signal types become evidence

output multimodality
=> the system can produce several signal types
```

A model may understand images but generate only text. A system may generate images through a separate specialist model while its main reasoning core remains language-centered. A tightly integrated model may share more computation across both directions.

The distinction matters because understanding and generation preserve different information. A global image embedding can support retrieval. A visual token sequence can support detailed answers. A generative latent must preserve information needed to reconstruct pixels. These objects may originate from the same input but are optimized for different operations.

### 7. Learning the Interface

Multimodal capability appears only when the objective creates the right pressure.

A vision encoder trained for image classification may produce useful visual features, while language alignment requires additional objective pressure. A contrastive objective can make global image and text embeddings comparable. A generative objective can train a connector and language model so that visual states reduce next-token loss. Instruction data can teach the model to answer questions rather than merely describe inputs. Grounding and preference data can shape evidence use, uncertainty expression, and refusal behavior.

```text
modality data
+ objective
+ architecture
+ optimization
=> representations useful for the trained relation
```

The representation is task-shaped. A global embedding optimized for retrieval preserves different information from a region-level representation optimized for grounding or a latent optimized for reconstruction.

### 8. Evidence Expansion, Not Automatic Understanding

Multimodality expands the evidence available to a model while perception and evidence use remain fallible.

A model can miss a small object, misread an axis, confuse a sound source, skip a brief video event, or infer an unsupported screen action. Fluent output can hide an upstream perception failure.

The correct systems view is:

```text
raw evidence quality
=> encoding quality
=> alignment or connector quality
=> context construction
=> model inference
=> runtime validation and execution
=> observed behavior
```

Every stage can fail. Later chapters will make these stages concrete and show how evaluation localizes responsibility.

### 9. Key Takeaways

* Multimodality is a representation problem, not a file-format feature.
* Modality-specific encoders preserve different structures before shared use.
* Global embeddings support comparison, structured tokens support richer generative conditioning.
* Compatible internal use does not require identical raw formats or one homogeneous network.
* Multimodal capability depends on objective pressure, not dimension matching alone.


## Chapter VI.2: Pixels, Features, and the Visual Problem

### 1. The Problem

An image begins as a spatial measurement tensor. For image height $H_{\mathrm{img}}$, width $W_{\mathrm{img}}$, and $C_{\mathrm{img}}$ measured channels:

$$
X_{\mathrm{img}}\in\mathbb{R}^{H_{\mathrm{img}}\times W_{\mathrm{img}}\times C_{\mathrm{img}}}.
\tag{eq VI.2.1}
$$

In an RGB image, the channels record red, green, and blue intensity. These values describe the image surface. They do not directly expose objects, text, relations, or meaning.

A dark pixel might belong to an eye, a shadow, a letter, a road, or a background. Its role depends on neighboring pixels, larger shapes, and the task being asked.

```text
pixel value
=> local context
=> spatial pattern
=> part or region
=> object and relation
=> task-relevant interpretation
```

The visual problem is the distance between measurements and usable structure.

### 2. Visual Features as Reusable Structure

A visual feature is a pattern that helps a model perform its objective. Early features may respond to edges, corners, color transitions, or textures. Deeper features can combine those responses into parts, objects, text-like structures, regions, or scene relations.

```text
pixels
=> local patterns
=> larger structures
=> objects and regions
=> spatial relations
=> task-shaped representation
```

The hierarchy describes increasing receptive structure. Learned features remain distributed, entangled, and objective-dependent rather than forming one clean neuron for each human concept.

The reuse matters. A vertical boundary can occur anywhere in an image. A useful architecture reuses the same detector across positions. A wheel-like pattern should remain relevant under moderate changes of location, lighting, or background.

### 3. Spatial Relations

Object recognition is only part of vision. Many questions depend on relations:

```text
text belongs to this button
legend color corresponds to this line
person is behind the vehicle
value appears in this table cell
object moved from left to right
```

A representation that preserves only which objects are present can fail when the task depends on where they are, how they relate, or which text belongs to which region.

This is why documents, charts, and screens are demanding. Their meaning is encoded partly by layout. The same word can be a title, label, button, value, warning, or footnote depending on position and surrounding structure.

### 4. Invariance and Equivariance

Visual systems need two different behaviors.

For classification, small shifts may not change the answer. A dog remains a dog after moving within the frame. The representation should be relatively invariant to irrelevant position changes.

For localization, position must remain available. If the task asks where the dog is, shifting the image should shift the predicted location. The representation should be equivariant to the spatial change.

```text
classification
=> preserve identity, suppress irrelevant location

localization
=> preserve identity and transform location consistently
```

Architectural choices trade between these needs. Pooling and compression can improve robustness and efficiency while discarding precise detail. High-resolution states preserve location but increase cost.

### 5. Why Learned Hierarchies Work

Images contain strong local and compositional regularities. Nearby pixels often belong to the same edge, texture, letter stroke, or object part. Reusing learned detectors across space reduces the number of independent patterns the model must learn. Stacking transformations expands the region that later states can use.

The objective shapes which regularities survive. A classifier may preserve category evidence and discard exact location. An OCR model must preserve fine strokes and reading order. A segmentation model must retain boundaries. A multimodal assistant may need both high-level semantics and local evidence for a user’s question.

```text
same image
+ different objective
=> different useful representation
```

### 6. Representation Requirements by Task

Different visual tasks impose different evidence requirements.

| Task | Representation must preserve |
|---|---|
| Image classification | Category-relevant global structure |
| Detection | Object identity and location |
| Segmentation | Dense category and boundary information |
| OCR | Fine strokes, reading order, and local text context |
| Chart understanding | Marks, axes, labels, scale, and correspondence |
| Visual question answering | Evidence selected by the question |
| Retrieval | Global geometry useful for comparison |

This table explains why one universal “image representation” is misleading. A pooled vector can be excellent for retrieval and inadequate for segmentation. A high-resolution feature map can preserve detail while being too expensive for large-scale search.

### 7. Ambiguity and Context

Visual evidence is often underdetermined. A cropped region may admit several interpretations until the surrounding scene is visible. A small mark can be a digit, texture, or object edge. Occlusion can hide the decisive part of an object. Perspective can make the same shape project differently.

The model therefore uses context to reduce uncertainty, just as earlier Parts used conditional evidence to reduce target uncertainty.

```text
local visual evidence
+ surrounding spatial context
+ task question
=> conditional interpretation
```

The question matters because it determines which evidence is useful. The same image can support object recognition, text reading, comparison, localization, or aesthetic description. A task-shaped visual representation preserves selected structure rather than a neutral copy of every image detail.

### 8. Failure Modes

| Failure | Mechanism | Consequence |
|---|---|---|
| Texture shortcut | Local texture correlates with labels in training data | Correct class for the wrong visual reason |
| Downsampling loss | Fine spatial evidence is removed early | Small text, objects, or boundaries disappear |
| Background correlation | Scene context predicts the target in training | Model fails when object and background are recombined |
| Relation failure | Objects are detected but their arrangement is weakly represented | Wrong chart, document, or spatial answer |
| Distribution shift | Lighting, viewpoint, style, sensor, or domain changes | Learned features no longer transfer |

The visual encoder exposes only the evidence it preserves. Detail removed by the visual front end is unavailable to the downstream language model.

### 9. Key Takeaways

* Pixels are spatial measurements, not concepts.
* Visual representation must preserve patterns, objects, regions, and relations relevant to the objective.
* Spatial invariance and spatial precision are different requirements.
* Compression improves efficiency but can destroy small or local evidence.
* A downstream model can reason only over visual structure that survives encoding.


## Chapter VI.3: CNNs - Local Visual Features Before Transformers

### 1. The Problem

Images contain local regularity. Neighboring pixels often form an edge, texture, corner, letter stroke, or object part. The same pattern can occur at many positions.

A fully connected layer over a flattened image ignores this structure. It assigns independent weights to every input position and loses the explicit two-dimensional neighborhood relation.

A convolutional neural network introduces two useful biases:

```text
local connectivity
=> each detector examines a small spatial neighborhood

weight sharing
=> the same detector is applied across positions
```

These biases reduce parameter waste and make learned visual patterns reusable.

### 2. Convolution as a Learned Local Detector

Let an input activation tensor be:

$$
X\in\mathbb{R}^{B\times C_{\mathrm{in}}\times H_{\mathrm{img}}\times W_{\mathrm{img}}},
\tag{eq VI.3.1}
$$

and let a convolution layer contain learned weights:

$$
W\in\mathbb{R}^{C_{\mathrm{out}}\times C_{\mathrm{in}}\times k_{h}\times k_{w}},
\qquad
b\in\mathbb{R}^{C_{\mathrm{out}}}.
\tag{eq VI.3.2}
$$

One output activation is:

$$
Y_{b,o,i,j}
=
b_{o}
+
\sum_{c=1}^{C_{\mathrm{in}}}
\sum_{u=0}^{k_{h}-1}
\sum_{v=0}^{k_{w}-1}
W_{o,c,u,v}
X_{b,c,\,i\cdot s+u-p,\,j\cdot s+v-p},
\tag{eq VI.3.3}
$$

where $s$ is stride, $p$ is padding, and $u,v$ are zero-based kernel offsets.

The equation exposes four objects:

```text
learned kernel weights
+ local input window
=> weighted response at one location

same kernel across locations
=> one feature map

many kernels
=> feature-map tensor
```

$W$ and $b$ are learned parameters. $Y$ is an activation computed for the current image.

### 3. Measured Channels and Feature Channels

The input channels of an RGB image are measured color components. Hidden channels are learned responses.

```text
input channel
=> red, green, blue, or another sensor measurement

hidden feature channel
=> response of one learned detector across space
```

One output channel $Y_{:,o,:,:}$ is a feature map. The full output tensor stacks many feature maps. A channel may respond to a visual pattern useful to the objective, but it is rarely a clean human-readable concept in isolation.

### 4. Spatial Size, Stride, and Padding

For input size $H_{\mathrm{img}}\times W_{\mathrm{img}}$, kernel size $k_{h}\times k_{w}$, stride $s$, and padding $p$, the output dimensions are:

$$
H_{\mathrm{out}}
=
\left\lfloor\frac{H_{\mathrm{img}}+2p-k_{h}}{s}\right\rfloor+1,
\qquad
W_{\mathrm{out}}
=
\left\lfloor\frac{W_{\mathrm{img}}+2p-k_{w}}{s}\right\rfloor+1.
\tag{eq VI.3.4}
$$

Stride and pooling reduce spatial resolution. This lowers computation and expands effective context, but it discards location detail. A design that works for broad image classification may fail for OCR, medical boundaries, small objects, documents, or screens.

### 5. Depth and Receptive Field

One local kernel sees only a small neighborhood. Stacking layers lets later activations depend on larger regions of the original image.

```text
early layer
=> local edge or texture evidence

middle layer
=> combinations of local evidence

deep layer
=> larger parts, objects, or scene structure
```

The **receptive field** of an activation is the input region that can influence it. Depth, stride, dilation, and pooling expand this field. The network builds global information gradually from local operations.

Nonlinearity is essential. Without it, stacked convolutions would collapse into one larger linear transformation. Residual connections help deep CNNs preserve information and propagate gradients, as established for deep networks more generally.

### 6. Backbone and Head

A CNN backbone transforms the image into a hierarchy of feature maps. A task head converts those states into an output.

```text
image
=> CNN backbone
=> spatial visual features
=> task head
=> class, box, mask, embedding, or other output
```

The boundary matters. Detection and segmentation need spatial feature maps. Retrieval may pool and project them into a global embedding. A multimodal language model may flatten or resample them into structured visual states for a connector.

The backbone is therefore not synonymous with an image embedding. The embedding is one possible compressed output derived from richer visual states.

### 7. A Concrete Shape Trace

Consider a batch of RGB images:

$$
X_{0}\in\mathbb{R}^{B\times 3\times 224\times 224}.
\tag{eq VI.3.5}
$$

A first convolutional stage may produce 32 feature channels while reducing spatial resolution:

```text
B × 3 × 224 × 224
=> convolution, normalization, nonlinearity
=> B × 32 × 112 × 112
```

A later stage may produce:

```text
B × 32 × 112 × 112
=> repeated blocks and downsampling
=> B × 128 × 28 × 28
```

The increasing channel count gives the network more feature coordinates at each location. The decreasing grid lowers cost and lets later states integrate larger image regions. The tensor has not become one image embedding yet. It remains a spatial feature-map tensor.

For retrieval or classification, global pooling can compress it:

```text
B × 128 × 28 × 28
=> average over spatial positions
=> B × 128
```

For detection or segmentation, the spatial grid must remain available or be combined with earlier high-resolution features.

### 8. Channel Mixing, Residual Paths, and Efficient Blocks

A $1\times1$ convolution mixes channels independently at each position. It changes the feature width without directly combining neighboring pixels.

```text
C_in features at one location
=> learned channel mixture
=> C_out features at the same location
```

This operation supports bottleneck blocks: reduce channel width, perform a more expensive spatial convolution, then restore width. Depthwise separable convolution makes a different split: first filter each channel spatially, then use a $1\times1$ projection to mix channels. These designs reduce parameter and compute cost while preserving the locality principle.

Residual paths add the block input to its transformed output. They allow a deep CNN to refine a representation rather than reconstruct it from scratch at every block, improving information and gradient flow.

### 9. Multi-Scale Representation

A deep stage often knows more about **what** is present but less precisely **where** it is. Early stages preserve fine location but weaker semantic abstraction. Multi-scale architectures combine them.

```text
high-resolution early features
+ low-resolution deep features
=> object identity with spatial precision
```

This is why skip connections and feature pyramids are useful for small objects, segmentation, documents, and screens. The mechanism directly responds to information lost by downsampling.

### 10. Illustration

![kernel, feature map, and feature-map tensor](./assets/images/cnn_core_concept.webp)
*Figure VI.3.1: One learned kernel produces one feature map. Many learned kernels produce a feature-map tensor.*

![CNN backbone](./assets/images/cnn_backbone.webp)
*Figure VI.3.2: CNN backbone and block.*

![CNN walkthough](./assets/images/cnn_walkthrough.webp)
*Figure VI.3.2: CNN walkthrough.*

### 11. Why CNNs Work

CNNs encode a strong prior: local patterns repeat across space. This matches much of natural imagery and makes learning data-efficient relative to architectures that must infer locality entirely from data.

They also fit parallel hardware well. Output positions and channels involve repeated multiply-add operations that can be executed concurrently. But their native route to global interaction remains local-to-global. Distant regions influence one another only after enough layers or explicit global modules.

### 12. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Local shortcut | Training labels correlate with texture or background | Brittle generalization |
| Weak early global interaction | Distant regions combine only through depth | Harder long-range layout or relation modeling |
| Aggressive downsampling | Spatial precision is removed | Poor small-object, OCR, or segmentation behavior |
| Head mismatch | Global pooling is used for a spatial task | Relevant location evidence disappears |
| Overinterpreted feature map | A channel is treated as a symbolic concept | False mechanistic explanation |

CNNs remain important because locality is real. Vision Transformers choose a different primitive for organizing interaction while the CNN locality principle remains useful.

### 13. Key Takeaways

* Convolution learns local detectors and reuses them across space.
* One kernel at one location produces one activation, across locations it produces one feature map.
* Input channels are measurements, hidden channels are learned responses.
* Downsampling trades spatial detail for cost and abstraction.
* CNNs build global structure gradually through depth, which motivates more direct patch-to-patch interaction.


## Chapter VI.4: Vision Transformers - Images as Patch Tokens

### 1. The Problem

A Transformer consumes a sequence of vectors. An image is a two-dimensional grid. To use Transformer blocks for vision, the grid must become an ordered set of vector states without losing all spatial information.

The Vision Transformer answers with patchification:

```text
image grid
=> local patches
=> flattened patch vectors
=> projected patch embeddings
=> positional information
=> Transformer encoder
=> contextualized visual states
```

The Transformer mechanism itself was established in Part IV. The new object is the image-to-sequence interface.

### 2. Patchification

For image height $H_{\mathrm{img}}$, width $W_{\mathrm{img}}$, and patch dimensions $P_{h}\times P_{w}$, the number of non-overlapping patches is:

$$
N_{p}
=
\frac{H_{\mathrm{img}}}{P_{h}}\frac{W_{\mathrm{img}}}{P_{w}},
\tag{eq VI.4.1}
$$

assuming the dimensions divide evenly.

Each patch contains $P_{h}P_{w}C_{\mathrm{img}}$ raw values. Flattening changes its shape, not its meaning. A flattened patch is still raw local image data.

A learned projection maps it into the vision hidden width $d_{\mathrm{vis}}$:

$$
e_{i}^{(\mathrm{patch})}
=
x_{i}^{(\mathrm{flat})}W_{\mathrm{patch}}+b_{\mathrm{patch}},
\qquad
e_{i}^{(\mathrm{patch})}\in\mathbb{R}^{d_{\mathrm{vis}}}.
\tag{eq VI.4.2}
$$

The object ladder must remain precise:

```text
patch
=> local image region

flattened patch
=> raw vector of pixel values

patch embedding
=> learned projected input state

contextualized patch state
=> output after Transformer blocks mix patch information
```

### 3. Position

Flattening the patch grid creates a sequence, but images depend on two-dimensional layout. Let $e_i^{(\mathrm{patch})}\in\mathbb{R}^{d_{\mathrm{vis}}}$ be the projected content of patch $i$, and let $p_i^{(\mathrm{spatial})}\in\mathbb{R}^{d_{\mathrm{vis}}}$ encode its row, column, or relative spatial relation. The position-aware input state is:

$$
h_i^{(0)}
=
e_i^{(\mathrm{patch})}
+
p_i^{(\mathrm{spatial})}.
\tag{eq VI.4.3}
$$

The equation separates two objects:

```text
patch projection
=> what visual measurements occur in the region

spatial representation
=> where the region belongs and how it relates to others
```

The positional term can be learned, relative, rotary, or otherwise structured. Part IV established why attention requires position information, the multimodal delta is that image position begins on a two-dimensional grid rather than in one text order. The invariant requirement is to preserve enough spatial relation to distinguish arrangements containing similar patch content at different locations.

CNN feature maps carry position through their grid. ViTs convert the grid into a sequence and therefore encode location explicitly or relationally.

### 4. Concrete Patch Example

For a $224\times224$ RGB image with $16\times16$ patches:

```text
patch grid
=> 14 × 14

number of patches
=> 196

raw values per patch
=> 16 × 16 × 3 = 768
```

The raw batch shape can be reorganized as:

```text
B × 3 × 224 × 224
=> B × 196 × 768
=> learned patch projection
=> B × 196 × d_vis
```

The number 768 can appear both as raw patch length and as a chosen hidden width, but the two axes have different meaning. Before projection, the coordinates are pixel measurements. After projection, they are learned feature coordinates.

Part VI introduces a separate synthetic multimodal token-budget thread. Reusing a width such as $d_{\mathrm{model}}=4096$ does not make it the same configuration as Part V’s production-planning example.

The Part will carry this configuration forward to make token pressure concrete:

```text
image resolution       => 224 × 224
patch size             => 16 × 16
visual-state count     => N_p = 196
vision width           => d_vis = 1024
language-model width   => d_model = 4096
```

These values are an explanatory thread, not a recommended default architecture. Chapter VI.7 will compare exposing all 196 visual states with resampling them to $K_{\mathrm{vis}}=64$ adapted context tokens.

### 5. Readout Token as Parameter and Activation

If a learned readout token is prepended, the input sequence becomes:

```text
[readout, patch_1, patch_2, ..., patch_196]
```

The starting readout vector is a learned parameter shared across images. After the Transformer blocks, the state at that position is a computed activation that depends on the current image. The parameter is constant across inputs, the final readout state is image-specific.

This distinction is a compact example of the general law:

```text
learned starting state
+ current-input interaction
=> input-specific activation
```

### 6. Contextualized Patch States

Before the Transformer encoder, one patch embedding mainly represents one local region. After self-attention and FFN transformations, its state can include information from other patches.

```text
local patch state
=> attention routes information from relevant patches
=> FFN transforms the enriched state
=> residual depth composes visual representation
```

This gives the model a more direct route between distant image regions than a purely local convolution stack. A patch containing a chart legend can interact with a distant line. A face region can interact with other facial parts. A document heading can interact with text blocks farther down the page.

### 7. Image-Level Readout

A ViT produces a sequence of contextualized states. Some tasks require one image-level vector.

Two common methods are:

```text
learned readout token
=> final readout activation becomes image representation

pool contextualized patch states
=> pooled vector becomes image representation
```

A learned `[CLS]` parameter is a fixed starting vector stored in the model. Its final activation is image-specific because it has interacted with that image’s patches. Confusing the parameter with its computed activation repeats the learned-weight versus activation error from Part II.

### 8. Patch Size and Cost

Patch size controls a fundamental trade-off.

```text
smaller patches
=> more tokens
=> more local detail
=> greater attention and memory cost

larger patches
=> fewer tokens
=> lower cost
=> earlier loss of fine detail
```

If each patch side is halved, the number of patches grows by roughly four for a fixed image size. Full attention over all patches then has a quadratic interaction term in $N_{p}$. High-resolution documents, screens, charts, and medical imagery therefore create strong token-budget pressure.

Windowed attention, hierarchical stages, patch merging, convolutional stems, and resamplers are different responses to the same constraint: preserve useful visual detail without making every patch interact globally at every layer.

### 9. Illustration
![ViT pipeline](./assets/images/vit_pipeline.webp)
*Figure VI.4: ViT pipeline.*

### 10. CNN and ViT as Different Priors

| Property | CNN | Vision Transformer |
|---|---|---|
| Primitive | Local shared kernel | Patch state and attention |
| Locality | Strongly built in | Learned or architecturally added |
| Spatial form | Feature-map grid | Position-aware sequence |
| Global interaction | Emerges through depth or added modules | Can occur more directly through attention |
| Fine-detail pressure | Controlled by stride and pooling | Controlled by patch size and token compression |

Neither architecture is universally superior. Hybrid systems often combine convolutional locality with Transformer interaction.

### 11. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Large patch loss | Fine evidence is compressed before contextualization | Weak OCR, small-object, or line-detail behavior |
| Position weakness | Spatial relations are underrepresented | Wrong layout or relation reasoning |
| Token explosion | Resolution creates too many patch states | High memory and latency |
| Readout compression | One global vector is used for a detailed task | Local evidence disappears |
| Attention overinterpretation | Attention patterns are treated as proof of reasoning | Misleading explanation of model behavior |

ViT solves image-to-sequence conversion. Language alignment and causal-language-model use remain separate learning and interface problems.

### 12. Key Takeaways

* ViT converts a spatial grid into position-aware patch states.
* A raw patch, flattened patch, projected patch embedding, and contextualized patch state are different objects.
* Self-attention gives patches a direct route to distant visual evidence.
* Patch size trades fine detail against sequence length and cost.
* Image representation alone does not create image-text alignment or multimodal generation.


## Chapter VI.5: Contrastive Learning - Aligning Images and Text

### 1. The Problem

A vision encoder can build useful visual representations and a text encoder can build useful language representations. Cross-modal comparison requires a learned common geometry.

Two vectors can have the same dimension while belonging to unrelated learned coordinate systems. A dot product is mathematically defined, but its value has no semantic meaning unless training gives it one.

The alignment problem is:

```text
image and matching description
=> should receive higher similarity

image and non-matching description
=> should receive lower similarity
```

Contrastive learning turns this requirement into an optimization objective.

### 2. Dual Encoders

A common image-text system uses two encoders:

```text
image x_i^(img)
=> image encoder
=> image-level state
=> projection and normalization
=> u_i

text x_i^(txt)
=> text encoder
=> text-level state
=> projection and normalization
=> v_i
```

The encoders may have different architectures and hidden widths. Learned projection heads map their outputs into a common embedding width $d_{e}$.

Let the unnormalized projected vectors be $\tilde u_{i}$ and $\tilde v_{i}$. The comparison embeddings are often normalized:

$$
u_{i}=\frac{\tilde u_{i}}{\lVert\tilde u_{i}\rVert_{2}},
\qquad
v_{i}=\frac{\tilde v_{i}}{\lVert\tilde v_{i}\rVert_{2}}.
\tag{eq VI.5.1}
$$

After normalization, their dot product equals cosine similarity. Direction carries the comparison signal, vector magnitude no longer dominates it.

### 3. Similarity Matrix

For a batch of $B$ matched image-text pairs, define the similarity logit:

$$
S_{ij}=\frac{u_{i}^\top v_{j}}{\tau},
\tag{eq VI.5.2}
$$

where $\tau>0$ is a temperature.

The full matrix $S\in\mathbb{R}^{B\times B}$ compares every image with every text in the batch.

```text
matrix diagonal
=> paired examples

off-diagonal entries
=> in-batch alternatives
```

A smaller temperature sharpens the softmax and increases pressure to separate close competitors. A larger temperature produces a softer ranking distribution.

### 4. Symmetric Contrastive Objective

From the image side, each row asks which text matches image $i$:

$$
\mathcal L_{\mathrm{i2t}}
=
-\frac{1}{B}
\sum_{i=1}^{B}
\ln
\frac{\exp(S_{ii})}
{\sum_{j=1}^{B}\exp(S_{ij})}.
\tag{eq VI.5.3}
$$

From the text side, each column asks which image matches text $i$:

$$
\mathcal L_{\mathrm{t2i}}
=
-\frac{1}{B}
\sum_{i=1}^{B}
\ln
\frac{\exp(S_{ii})}
{\sum_{j=1}^{B}\exp(S_{ji})}.
\tag{eq VI.5.4}
$$

The symmetric objective is:

$$
\mathcal L_{\mathrm{contrastive}}
=
\frac{1}{2}
\left(
\mathcal L_{\mathrm{i2t}}
+
\mathcal L_{\mathrm{t2i}}
\right).
\tag{eq VI.5.5}
$$

This is cross-entropy over pair indices. The target for image $i$ is text $i$, and the target for text $i$ is image $i$. The objective asks the model to rank the matched item above alternatives rather than generate a caption.

### 5. Why Positives Move Closer

For one image-to-text row, let $p_{ij}$ be the row softmax probability. The derivative with respect to a similarity logit is:

$$
\frac{\partial \ell_{i}}{\partial S_{ij}}
=
p_{ij}-\mathbf 1[j=i].
\tag{eq VI.5.6}
$$

For the positive pair $j=i$, this derivative is negative unless the probability is already one. Gradient descent therefore increases $S_{ii}$. For a negative candidate $j\ne i$, the derivative is positive, so gradient descent decreases $S_{ij}$.

Hard negatives receive larger softmax probability and therefore stronger pressure. The model spends more update effort on alternatives it currently confuses.

The usual phrase “pull positives together and push negatives apart” is therefore not a metaphor. It summarizes the local direction created by the loss.

### 6. In-Batch Negatives and Their Assumption

A batch of $B$ pairs supplies $B-1$ alternative texts for each image and $B-1$ alternative images for each text. Larger batches create more comparisons without separately labeling every negative.

But an off-diagonal pair is not always semantically unrelated. A photograph of one dog and the caption “an animal outdoors” from another example may still be compatible. Treating every unpaired item as a strict negative introduces noisy pressure.

```text
pair index differs
!=
semantic relation is zero
```

This matters because the learned geometry reflects both the positive signal and the assumptions used to construct negatives.

### 7. One Batch as a Retrieval Problem

For four paired examples, the similarity matrix has the form:

```text
              text 1   text 2   text 3   text 4
image 1        S11      S12      S13      S14
image 2        S21      S22      S23      S24
image 3        S31      S32      S33      S34
image 4        S41      S42      S43      S44
```

The desired pairs lie on the diagonal. The image-to-text loss makes each row retrieve its diagonal text. The text-to-image loss makes each column retrieve its diagonal image.

The model is not taught that every off-diagonal relation is meaningless. It is taught that the paired item should rank highest under the batch construction. This is a more accurate interpretation than “all negatives must be unrelated.”

### 8. Zero-Shot Classification

Once text descriptions and images share comparison geometry, class labels can be represented as prompts rather than fixed classifier indices.

```text
candidate class descriptions
=> text embeddings

query image
=> image embedding

similarity ranking
=> selected description
```

This works when the trained geometry connects the visual concept to the language description. Prompt wording, class ambiguity, and dataset shift can change the ranking. The method is retrieval over descriptions, not an escape from evaluation.

### 9. What the Objective Learns

Contrastive learning can align broad objects, attributes, scenes, activities, styles, and descriptions when these relations are represented in the training data. It supports:

```text
text query => retrieve images
image query => retrieve captions
image => compare with text class prompts
cross-modal clustering and ranking
```

Detailed visual question answering, long-form generation, region grounding, counting, and causal reasoning require additional representations, objectives, or interfaces. The objective compresses each whole input into a comparison vector and optimizes relative similarity.

### 10. Global Compression

The image encoder may internally produce patch or region states, but the contrastive comparison usually uses one global image embedding. The text side likewise compresses a sequence into one text embedding.

```text
rich structured input
=> one global point
=> efficient comparison
```

The compression is the strength and the limit. It enables large-scale retrieval because embeddings can be precomputed and indexed. It can also remove exact positions, small objects, text, counts, and relations.

### 11. Illustration

![Constrative learning](./assets/images/constrative_learning.webp)
*Figure VI.5: Constrative Learning - Aligning Image and Text.*

### 12. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| False negative | A semantically related unpaired example is treated as wrong | Useful neighborhoods are pushed apart |
| Incomplete caption | Text mentions only part of the visible content | Unmentioned evidence receives weak alignment pressure |
| Global compression | Whole input becomes one vector | Fine-grained evidence disappears |
| Dataset shortcut | Pairing correlates with source, style, or metadata | Geometry reflects artifacts rather than intended meaning |
| Alignment overclaim | High similarity is treated as understanding | Matching is confused with reasoning or grounding |

Contrastive learning creates comparison geometry. VI.6 turns from the training objective to the meaning and boundaries of that geometry.

### 13. Key Takeaways

* Same vector width does not create meaningful cross-modal comparison.
* Dual encoders learn separate modality representations and meet through projected embeddings.
* The symmetric contrastive objective trains image-to-text and text-to-image retrieval together.
* In-batch negatives are efficient but can include semantically valid alternatives.
* Contrastive alignment supports comparison, it does not by itself create generative multimodal reasoning.


## Chapter VI.6: Shared Multimodal Embedding Space

### 1. The Problem

After contrastive training, image and text embeddings are said to occupy a **shared space**. The phrase is useful but easy to overinterpret.

Pixels and words remain different raw objects. The alignment usually applies to selected embeddings rather than every internal state, and equal coordinates do not carry universal human concepts.

The precise question is:

```text
What has become shared, and for which operation?
```

### 2. The Shared Object

A shared multimodal embedding space is a learned geometry in which selected global embeddings from different modalities can be compared by the same similarity function.

For modality $m$:

$$
e^{(m)}\in\mathbb{R}^{d_{e}}.
\tag{eq VI.6.1}
$$

Compatibility requires at least:

```text
common embedding width
+ common similarity function
+ shared training pressure that makes similarity meaningful
```

The embedding vector is already the coordinate in this learned space. There is no additional hidden “shared space” after the vector.

### 3. Shape Compatibility Versus Semantic Compatibility

Suppose two unrelated models both output vectors in $\mathbb{R}^{1024}$. Their dot product can be computed, but it is not necessarily meaningful.

```text
same shape
=> arithmetic is possible

shared objective and coordinate system
=> comparison can be meaningful
```

Embeddings from unrelated models therefore require an explicit alignment before sharing one meaningful vector index. The index stores numbers, it does not create a common geometry.

### 4. Geometry as Ranking Behavior

Meaning in an embedding space is relational. It appears through neighborhoods and rankings rather than through one coordinate read in isolation.

```text
query embedding
+ candidate embeddings
=> similarity scores
=> ranked candidates
```

A useful space places related items near enough that ranking retrieves the desired candidates under the trained metric. Its coordinates form a distributed geometry rather than a symbolic database containing statements such as “dimension 42 means dog.”

The operational questions are:

```text
Does a text query retrieve relevant images?
Does an image retrieve suitable descriptions?
Do related audio or video clips rank near the query?
Does the geometry transfer beyond the training distribution?
```

### 5. Retrieval, Classification, and Routing

A shared space supports several operations.

**Cross-modal retrieval** compares a query from one modality with a database from another.

```text
text query
=> text embedding
=> nearest image embeddings
=> ranked images
```

**Zero-shot classification** represents class names or descriptions as text embeddings, then chooses the most similar one for an image.

```text
image embedding
+ text embeddings for candidate classes
=> similarity ranking
=> predicted class
```

**Routing** can select a candidate document, image, audio clip, or specialist model before deeper processing.

These uses exploit compression. One vector per item makes large candidate sets searchable.

### 6. Embedding Space Versus Token Space

A global embedding and a structured token sequence solve different problems.

| Object | Shape | Main use | Main loss |
|---|---|---|---|
| Global embedding | One vector per input | Retrieval, ranking, clustering, routing | Local structure and exact evidence |
| Structured modality states | Sequence or grid of vectors | Detailed fusion, grounding, generation | Higher memory and compute cost |
| Adapted context tokens | $K_{m}\times d_{\mathrm{model}}$ | Condition a language model | Connector compression and context cost |

A global image embedding may identify that a picture concerns a chart. It may not preserve the exact value at a specific coordinate. Structured patch states can preserve more detail, but they must be exposed to the downstream model through a connector or cross-attention interface.

```text
shared embedding geometry
=> comparison

adapted modality-token context
=> generation and richer reasoning
```

### 7. Extension Beyond Image and Text

The same principle can align audio, video, documents, or other modalities with text or with one another. Each modality may use its own encoder, but its selected embedding is projected into the common comparison geometry.

```text
audio clip
=> audio embedding

video clip
=> video embedding

text query
=> text embedding

common similarity
=> cross-modal ranking
```

The learned relation remains objective-dependent. An audio-text space trained on sound captions may support event retrieval but not speaker identity. A video-text space trained on broad descriptions may support topic search but weak temporal detail.

### 8. Alignment Can Be Pairwise

A system may align image and text in one space, audio and text in another, and video and text in a third. Those spaces are not automatically mutually compatible. Even when one model supports several modalities, the training graph may create stronger relations for some pairs than others.

```text
image close to text
+ audio close to text
!=
image and audio necessarily have equally calibrated direct similarity
```

A universal multimodal space is an architectural and training choice, not a consequence of using vectors. Pairwise alignment, joint alignment, and bridge-through-text can produce different geometry and retrieval behavior.

### 9. Similarity Calibration

Similarity values are model- and task-dependent. A cosine score of $0.3$ has no universal semantic meaning across models or datasets. Thresholds for retrieval, duplicate detection, or safety routing must be calibrated under the actual candidate distribution.

The geometry can also become crowded: many broad or frequent concepts may form large neighborhoods while rare distinctions remain weak. Evaluation should therefore inspect ranking quality by domain and difficulty, not only average similarity.

### 10. Limits

Embedding similarity is evidence of learned relation, not proof of truth, causality, or complete understanding.

A globally aligned vector can be close to “three people at a table” while failing exact counting. It can retrieve “falling object” videos without identifying the physical cause. It can match a document to a query while missing the relevant table cell.

The space also inherits the data distribution. Missing concepts, biased descriptions, weak negatives, and source artifacts become geometric behavior.

### 11. Key Takeaways

* A shared embedding space is a learned comparison geometry, not a shared raw representation.
* Same dimension is necessary for direct comparison but insufficient for semantic compatibility.
* The embedding vector is the coordinate in the space, meaning appears through neighborhoods and ranking.
* Global embeddings are efficient because they compress, and limited for the same reason.
* Embedding space supports comparison, structured tokens are required for detailed generative context.


## Chapter VI.7: Connecting Vision Encoders to Language Models

### 1. The Problem

Contrastive alignment can tell a system which image is related to which text. A multimodal assistant must solve a different problem:

```text
Given this image and this question,
which text should be generated next?
```

The language model needs detailed visual evidence inside its generative computation. A single global embedding is often too compressed, and the vision encoder’s structured states usually have the wrong width and learned geometry for direct use by the language model.

The interface problem is:

```text
vision encoder states
=> learned adaptation or shared processing
=> language-model-usable computation
```

### 2. Structured Visual States

Let a vision encoder produce:

$$
H^{(\mathrm{vis})}
\in
\mathbb{R}^{N_{p}\times d_{\mathrm{vis}}}.
\tag{eq VI.7.1}
$$

These may be contextualized patch states, region states, or flattened feature-map locations. They preserve more local structure than one global image embedding.

A connector can produce states of the language-model width:

$$
A^{(\mathrm{vis})}
=
C_{\mathrm{vis}}\!\left(H^{(\mathrm{vis})}\right)
\in
\mathbb{R}^{K_{\mathrm{vis}}\times d_{\mathrm{model}}}.
\tag{eq VI.7.2}
$$

$K_{\mathrm{vis}}$ may equal $N_{p}$, or the connector may compress many visual states into fewer adapted tokens.

### 3. Width Matching Is Not Interface Learning

A linear projection can match widths:

$$
A^{(\mathrm{vis})}
=
H^{(\mathrm{vis})}W_{C}+b_{C}.
\tag{eq VI.7.3}
$$

A valid output shape makes the states mechanically admissible. It does not make them meaningful to the language model.

```text
same width
=> matrix operations are possible

trained interface
=> visual evidence changes the desired output distribution
```

The difference is objective pressure. Let the target answer contain $N_y$ text tokens. A connector and any trainable consumer parameters can be trained under the conditional next-token loss:

$$
\mathcal L_{\mathrm{mm}}
=
-\frac{1}{N_y}
\sum_{t=1}^{N_y}
\ln
q_{\theta}
\!\left(
 y_t
 \mid
 A^{(\mathrm{vis})},
 x_{\mathrm{text}},
 y_{<t}
\right).
\tag{eq VI.7.4}
$$

This is the conditional-prediction principle from Parts I, II, and IV applied to a learned modality interface. If the language model is frozen, gradients must teach $C_{\mathrm{vis}}$ to express evidence in a geometry the fixed model can use. If the language model is adapted, the interface and consumer can co-adapt.

Compression becomes a causal bottleneck under the same objective. If decisive visual evidence is removed before $A^{(\mathrm{vis})}$ is formed, no later next-token loss can make the language model recover it from the missing state.

### 4. Visual Evidence in Causal Context

Adapted visual states can be inserted into the causal sequence or exposed as a separate memory. The output remains a next-token distribution:

$$
q_{\theta}
\!\left(
 y_t
 \mid
 A^{(\mathrm{vis})},
 x_{\mathrm{text}},
 y_{<t}
\right).
\tag{eq VI.7.5}
$$

What changed is the evidence available to the computation.

```text
visual states
+ prompt tokens
+ previous output tokens
=> causal model computation
=> next-token distribution
```

The language model receives learned vectors derived from the image, not JPEG bytes or raw pixels.

### 5. Connector and Fusion Patterns

#### Direct Projector

A linear layer or MLP maps each visual state into the language-model width.

```text
N_p visual states
=> N_p adapted visual tokens
=> language model
```

This preserves token count and is simple. High-resolution inputs can consume substantial context.

#### Query Connector

A small set of learned queries attends to the visual states and extracts $K_{\mathrm{vis}}$ outputs.

```text
many visual states
+ learned query states
=> cross-attention
=> compact adapted token set
```

The queries create task-shaped compression. Fixed query count also creates a fixed information bottleneck.

#### Resampler

A resampler transforms a variable-length modality sequence into a fixed or bounded number of latent states.

```text
variable visual-state count
=> fixed K_vis context states
```

This gives predictable downstream cost while making evidence preservation dependent on the resampling objective and token budget.

#### Cross-Attention Fusion

Instead of inserting every adapted visual state into the main causal sequence, text states can query a separate visual memory. Let:

$$
H^{(\mathrm{txt})}
\in
\mathbb{R}^{N_{\mathrm{txt}}\times d_{\mathrm{model}}},
\qquad
A^{(\mathrm{vis})}
\in
\mathbb{R}^{K_{\mathrm{vis}}\times d_{\mathrm{model}}}.
\tag{eq VI.7.6}
$$

The cross-attention projections are:

$$
Q=H^{(\mathrm{txt})}W_Q,
\qquad
K=A^{(\mathrm{vis})}W_K,
\qquad
V=A^{(\mathrm{vis})}W_V.
\tag{eq VI.7.7}
$$

The visual context returned to the text positions is:

$$
Z
=
\operatorname{softmax}
\!\left(
\frac{QK^{\mathsf T}}{\sqrt{d_k}}+M
\right)V
\in
\mathbb{R}^{N_{\mathrm{txt}}\times d_v}.
\tag{eq VI.7.8}
$$

Part IV derived the attention operation. Here the Queries come from language states while Keys and Values come from visual states. The additive mask

$$
M\in\mathbb{R}^{N_{\mathrm{txt}}\times K_{\mathrm{vis}}},
\qquad
M_{ij}
=
\begin{cases}
0, & \text{if language position } i \text{ may access visual state } j,\\
-\infty, & \text{otherwise},
\end{cases}
\tag{eq VI.7.9}
$$

uses the masking convention established in Part IV. The simplest rule exposes every state of the bound visual asset to each relevant language position. A stricter rule exposes only states from assets already available at that point and matching the current asset binding. Each text position can therefore retrieve task-dependent visual evidence without placing the entire visual bank in the causal token stream.

#### More Unified Processing

A more unified learned core converts each modality into compatible states and processes a mixed sequence through more shared blocks. One input construction is:

$$
h_i^{(0)}
=
e_i^{(\mathrm{content})}
+
e_i^{(\mathrm{modality})}
+
e_i^{(\mathrm{position})}.
\tag{eq VI.7.10}
$$

The content term represents the modality unit, the modality term identifies its source type, and the position term preserves text order, image location, audio time, or video space-time relation. The mixed states then pass through shared blocks under a visibility mask:

$$
H^{(\ell+1)}
=
\operatorname{Block}_{\ell}
\!\left(H^{(\ell)};M\right).
\tag{eq VI.7.11}
$$

The topology can use early fusion, where converted modality states interact through most of the stack, or middle fusion, where modality-specific blocks first build local structure and later shared blocks combine it. Output heads or decoders remain task-specific when the predicted objects differ.

```text
modality-specific measurements
=> modality-aware input states
=> shared or partially shared computation
=> task-specific prediction heads
```

More parameter sharing does not erase modality structure. The model still needs modality identity, appropriate spatial or temporal position, compatible scaling, visibility rules, and an objective mixture that prevents one modality from dominating optimization.

### 6. Which Objective Creates Which Interface?

Contrastive alignment and generative interface learning create different objects.

| Training stage | Main objective | Main object created | Typical trainable components |
|---|---|---|---|
| Contrastive alignment | Symmetric cross-modal retrieval loss | Global comparison geometry | Modality encoders and projection heads |
| Connector training with frozen cores | Conditional next-token loss | Adapted modality context for a fixed LLM | Connector or resampler |
| Joint multimodal adaptation | Conditional next-token loss, optionally with auxiliary alignment losses | Co-adapted encoder, interface, and consumer | Encoder, connector, and selected LLM parameters |
| Multimodal post-training | Instruction, preference, grounding, and safety objectives | Evidence-use behavior and response policy | Selected learned components or adapters |

A contrastive image embedding can initialize or improve a vision encoder without solving the connector problem. The connector objective must directly reward the use of structured visual evidence in generation.

### 7. Frozen and Trainable Components

Training can update different subsets of the system.

| Strategy | Trainable components | Main trade-off |
|---|---|---|
| Connector only | $C_{\mathrm{vis}}$ | Cheap, but the interface must adapt to fixed representations on both sides |
| Connector plus language-model adapters | Connector and small LLM modules | Better evidence use with controlled cost |
| Connector plus partial or full LLM | Interface and generative core | Greater flexibility, higher cost, and greater language-retention risk |
| Joint vision-language adaptation | Vision encoder, connector, and LLM | Strongest co-adaptation, highest data and optimization demands |

Freezing protects existing capability and lowers cost. Joint adaptation lets the representation and consumer move toward each other. Part V owns the generic training machinery, the multimodal decision is where the interface burden and retention risk are placed.

### 8. Interleaved and Multi-Image Context

A request may contain several images and text segments in a specific order.

```text
image A
=> question about image A
=> image B
=> compare with image B
```

The runtime and model need asset identity, modality identity, and position markers so later language refers to the intended source. Anonymous visual states can mix evidence across images. Multi-image tasks may require per-image compression, cross-image attention, or retrieval of only the regions relevant to the question.

### 9. Multimodal Data Pressure

The interface learns only the relations represented in its training distribution.

| Data form | Main learning pressure |
|---|---|
| Image-caption pairs | Connect broad visual content with language descriptions |
| Region-text or OCR pairs | Connect local evidence with spans and labels |
| Interleaved image-text documents | Preserve reference across modality and text segments |
| Visual question-answer pairs | Use image evidence for a targeted output |
| Multi-image comparisons | Bind references and compare assets |
| Grounded examples | Associate claims with regions, spans, or coordinates |
| Screen demonstrations | Map visible state and instruction to an action proposal |

The distribution must prevent shortcuts. If the wording alone predicts the target, the model can minimize loss while ignoring visual states. If captions mention only central objects, small details receive weak pressure. If action demonstrations omit failed or unsafe states, post-training cannot teach recovery and refusal.

Joint multimodal training can also change language behavior because shared parameters consume both text and adapted modality states. Mixture design, frozen components, learning rates, and evaluation determine whether multimodal gains preserve the language baseline. This is the multimodal extension of Part V’s training-distribution discipline: count which relations the model actually sees, not which capability labels the dataset suggests.

### 10. Running Token-Budget Example

Return to the synthetic $224\times224$ image from VI.4:

```text
vision encoder output
=> 196 states of width 1024
```

A direct projector into $d_{\mathrm{model}}=4096$ exposes all 196 states. A resampler with $K_{\mathrm{vis}}=64$ exposes 64 adapted context tokens.

```text
direct path     => 196 context tokens
resampled path  => 64 context tokens
compression     => 196 / 64 ≈ 3.06× fewer visual positions
```

The resampled path lowers downstream context and attention pressure. It also asks 64 states to preserve evidence originally distributed across 196 positions. Whether this is acceptable depends on the task: broad scene description may tolerate it, while small-text OCR or chart reading may not.

### 11. The Connector as a Causal Boundary

When a multimodal answer is wrong, responsibility may lie before or after the interface.

```text
vision encoder missed evidence
=> connector cannot expose it

connector compressed evidence away
=> language model never received it

language model received evidence but ignored it
=> generative inference failure

runtime supplied the wrong image or crop
=> context-construction failure
```

Final-answer accuracy alone cannot identify the responsible layer. Chapter VI.14 will use controlled interventions on resolution, $K_{\mathrm{vis}}$, modality ablation, and evidence counterfactuals to localize the failure.

### 12. Illustration

![visual to language in llm](./assets/images/visual_language_connector.webp)
*Figure VI.7: Image to Language model via connector.*

### 13. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Shape-only connector | Width matches but semantics are untrained | Adapted states are unusable noise |
| Excessive compression | $K_{\mathrm{vis}}$ is too small | Small or local evidence disappears |
| Visual neglect | Text predicts targets well enough during training | Model answers from language priors |
| Cross-modal binding error | Identity, position, or mask is wrong | Evidence is attached to the wrong source or text state |
| Modality imbalance | Shared optimization is dominated by one signal type | Other modalities remain weak or regress |
| Context crowding | Too many modality states consume the context budget | Higher latency and less room for text |

### 14. Key Takeaways

* A connector must learn a functional interface, matching hidden width is only a shape condition.
* Conditional next-token loss gives the connector direct pressure to preserve evidence useful for generation.
* Cross-attention makes language Queries retrieve visual Keys and Values through the attention mechanism derived in Part IV.
* Contrastive alignment creates global comparison geometry, connector training creates structured generative context.
* Token compression lowers cost by risking evidence loss, which makes the connector a causal evaluation boundary.


## Chapter VI.8: Audio, Speech, and Sound as Model Inputs

### 1. The Problem

An image is organized across space. Audio unfolds over time.

A digital waveform is a sequence of amplitude measurements. If a clip lasts $\Delta t$ seconds and is sampled at $f_s$ samples per second, then:

$$
N_{s}=f_s\Delta t.
\tag{eq VI.8.1}
$$

Longer duration or higher sampling rate produces more input values. But a raw sample says little by itself. Speech, music, and environmental sound appear as patterns across many samples and many time scales.

The audio problem is therefore:

```text
waveform measurements
=> temporally structured acoustic representation
=> words, comparison embedding, or detailed model context
```

### 2. Frames and Time-Frequency Structure

Audio systems often group samples into short overlapping frames. A frame captures local acoustic behavior, a sequence of frames preserves how that behavior changes.

A spectrogram transforms each frame into frequency-band energy, giving a time-frequency tensor:

$$
S\in\mathbb{R}^{N_{a}\times F},
\tag{eq VI.8.2}
$$

where $N_{a}$ is the number of time frames and $F$ is the number of frequency bands.

A spectrogram may look image-like, but its axes have different meaning. Horizontal movement changes time. Vertical movement changes frequency, not physical height.

```text
image grid
=> visual space

spectrogram grid
=> acoustic frequency across time
```

CNNs, Transformers, and hybrid encoders can process these representations, but the architecture must respect temporal order and the acoustic information required by the task.

### 3. Four Audio Paths

#### Transcript Path

Automatic speech recognition converts speech into text:

```text
speech waveform
=> acoustic encoder and decoder
=> transcript
=> text-token context
=> language model
```

This path is efficient when the task depends mainly on lexical content. The language model can use its existing text interface.

But the transcript is a lossy representation. It may remove or simplify speaker identity, tone, hesitation, laughter, overlap, background events, timing, music, and confidence.

```text
what was said
=> transcript may preserve it

how it was said and what else was heard
=> transcript may discard it
```

#### Global Embedding Path

An audio encoder can pool a clip into one global embedding:

```text
audio clip
=> encoder
=> pooling and projection
=> audio embedding
```

If trained in a shared audio-text geometry, this supports sound retrieval, classification, clustering, or text-to-audio search. The same compression limit applies as in vision: one point is efficient for comparison but weak for detailed temporal reasoning.

#### Structured Audio-State Path

An encoder can preserve a sequence:

$$
H^{(\mathrm{aud})}
\in
\mathbb{R}^{N_{a}\times d_{\mathrm{aud}}}.
\tag{eq VI.8.3}
$$

A connector can adapt these states into language-model context:

$$
A^{(\mathrm{aud})}
=
C_{\mathrm{aud}}\!\left(H^{(\mathrm{aud})}\right)
\in
\mathbb{R}^{K_{\mathrm{aud}}\times d_{\mathrm{model}}}.
\tag{eq VI.8.4}
$$

This path can preserve acoustic evidence beyond words: prosody, timing, sound events, music, or speaker changes, depending on the encoder and training objective.

#### Hybrid Path

A strong system may use both transcript and acoustic states:

```text
transcript tokens
=> lexical evidence

structured audio states
=> acoustic and temporal evidence

combined context
=> language-model generation
```

The hybrid path makes the information boundary explicit. The transcript says what the recognizer inferred as words, the acoustic states preserve other aspects of the signal.

### 4. Continuous Audio States and Discrete Audio Codes

The phrase **audio token** can refer to two different objects.

A continuous audio token is an encoder activation used as input evidence:

```text
waveform
=> audio encoder
=> continuous state sequence
=> multimodal context
```

A discrete audio-code token is an index produced by a learned codec or tokenizer:

```text
waveform
=> codec encoder
=> quantized code sequence

quantized codes
=> codec decoder
=> waveform
```

The discrete path creates a shorter symbolic sequence that an autoregressive Transformer or another generator can model. High-quality audio often needs several code streams per time step because one codebook cannot preserve all acoustic detail economically. Residual vector quantization successively encodes what earlier codebooks failed to represent.

```text
continuous acoustic state
=> first code captures a coarse approximation
=> later codes capture residual detail
=> decoder reconstructs waveform
```

Continuous states commonly support understanding. Discrete codes support compact storage and generation. Chapter VI.12 derives the codebook selection, residual quantization, reconstruction objective, and straight-through training mechanism.

### 5. Task-Shaped Audio Representation

Different tasks preserve different information.

| Task | Information that must survive |
|---|---|
| Speech recognition | Lexical sequence and timing |
| Speaker recognition | Stable voice characteristics |
| Diarization | Speaker identity across time |
| Emotion or prosody analysis | Pitch, rhythm, stress, intensity, timing |
| Sound-event detection | Acoustic signatures and event boundaries |
| Music understanding | Pitch, timbre, rhythm, harmony, long structure |
| Audio-text retrieval | Global semantics described by text |

A representation trained for one task may suppress information needed by another. An ASR encoder can be excellent at words while weak for music. A speaker embedding can preserve identity while discarding lexical content.

```text
objective pressure
=> determines which acoustic variation is useful
=> shapes what the representation keeps
```

### 6. Speech Content, Speaker, and Environment

One recording can carry several overlapping variables:

```text
lexical content
speaker characteristics
prosody and emotion cues
background environment
music or other sound events
timing and overlap
```

A single encoder may represent several of them, but downstream access depends on training. A system that uses only the transcript collapses the recording to lexical content. A system that also uses speaker segments and acoustic states can answer richer questions, but it also faces greater privacy and inference risk.

Speaker identity and emotional state require careful boundaries. Acoustic similarity can support verification under controlled conditions, it does not establish legal identity. Prosodic cues can support uncertainty about affect, they do not reveal internal mental state with certainty.

### 7. Long Audio

Meetings, lectures, and calls exceed direct context. A runtime can segment the recording, attach timestamps and speakers, build transcript and acoustic indexes, then retrieve relevant intervals.

```text
question
=> retrieve transcript spans and audio intervals
=> encode selected acoustic evidence
=> construct context
=> answer with time-based support
```

The multimodal unit of retrieval is not only text. It can include a waveform interval, spectrogram region, speaker label, and confidence.

### 8. Streaming Audio

Audio often arrives live. A streaming system cannot wait indefinitely for the complete signal.

```text
incoming samples
=> partial acoustic states
=> partial transcript or model context
=> decide whether to wait, interrupt, or respond
```

This introduces latency and turn-taking as model-system constraints. Responding early risks cutting off the user. Waiting too long harms interaction. Silence detection, endpointing, interruption handling, and partial decoding therefore become part of the product path, while authorization and action remain runtime responsibilities from Part V.

### 9. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Transcript loss | Non-lexical evidence is discarded | Wrong answer about tone, speaker, or background sound |
| Noise and overlap | Multiple sources corrupt local acoustic evidence | Recognition and event errors |
| Temporal compression | Too few states summarize a long clip | Event order or short sounds disappear |
| Task mismatch | Encoder objective preserves the wrong information | Strong performance on one audio task, weak transfer to another |
| Premature streaming response | Endpointing fires before the user finishes | Broken turn-taking |
| Social overinterpretation | Weak prosodic cues are treated as certain emotion or intent | Unsupported inference about people |

### 10. Key Takeaways

* Audio is a temporal measurement sequence whose useful structure appears across many samples.
* Frames and spectrograms organize local acoustic patterns while preserving time.
* Transcript, global embedding, structured-state, and hybrid paths preserve different information.
* Continuous audio states and discrete audio-code tokens are different objects.
* Streaming adds latency, endpointing, and turn-taking constraints beyond static inference.


## Chapter VI.9: Video as Space-Time Tokens

### 1. The Problem

Video combines two structures:

```text
within each frame
=> spatial objects, text, layout, and relations

across frames
=> motion, order, duration, and state change
```

Treating a video as an unordered collection of images destroys the temporal relations that distinguish opening from closing, entering from leaving, or picking up from putting down.

A video model must preserve enough spatial and temporal evidence under a severe input-volume constraint.

### 2. Frames and Sampling

A decoded video can be written locally as:

$$
x^{(\mathrm{vid})}
\in
\mathbb{R}^{N_{f}\times H_{\mathrm{img}}\times W_{\mathrm{img}}\times C_{\mathrm{img}}}.
\tag{eq VI.9.1}
$$

Real videos may contain far more frames than a model can process directly. Sampling selects which moments become visible to the model.

```text
more sampled frames
=> better chance of preserving brief events
=> higher compute and memory

fewer sampled frames
=> lower cost
=> larger temporal blind spots
```

Uniform sampling, clip sampling, keyframes, adaptive selection, and sliding windows are different policies for allocating this evidence budget. None is neutral. An event absent from the sampled frames is unavailable to later reasoning.

### 3. From Frames to Space-Time States

If each frame produces $N_{p}$ visual states, a simple frame-token representation contains approximately:

$$
N_{\mathrm{vid}}
\approx
N_{f}N_{p}
\tag{eq VI.9.2}
$$

states before additional compression.

The basic object is:

```text
frame index
× patch or region index
=> space-time state
```

A model can process these states in several ways:

1. encode frames independently and pool across time;
2. encode frames, then apply a temporal model;
3. model spatial and temporal states jointly;
4. tokenize short space-time blocks, or tubelets;
5. resample a long sequence into a bounded context.

### 4. Temporal Modeling

Independent frame pooling can recognize which objects appear across a clip, but it weakly represents order. A temporal encoder compares frame-level or patch-level states across time.

```text
visual state at time n
+ visual state at time n+1
=> motion or change evidence
```

Joint space-time attention can connect a region in one frame to regions in later frames. Tubelets combine local space and short time into one token, reducing sequence length while encoding short motion.

The architecture must preserve the temporal relations the task needs:

```text
broad clip retrieval
=> one video embedding may be enough

action recognition
=> temporal state sequence is important

fine event reasoning
=> local spatial evidence + temporal order are both important
```

### 5. Attention Cost

If full self-attention is applied over all $N_{\mathrm{vid}}$ states, the pairwise interaction term scales as:

$$
O\!\left(N_{\mathrm{vid}}^2\right)
=
O\!\left((N_fN_p)^2\right).
\tag{eq VI.9.3}
$$

The synthetic image thread used $N_p=196$ patch states. Sampling $N_f=8$ frames without temporal compression gives:

$$
N_{\mathrm{vid}}
=
8\times196
=
1568.
\tag{eq VI.9.4}
$$

One full attention matrix then contains:

$$
1568^2
=
2{,}458{,}624
\tag{eq VI.9.5}
$$

pairwise score positions per head and layer, before accounting for projection work, activations, or batches. One 196-state image has $196^2=38{,}416$ positions, so eight frames create $8^2=64$ times as many pairwise positions under naive joint attention.

If each frame is first resampled to the $K_{\mathrm{vis}}=64$ states from VI.7, eight frames produce 512 states and $512^2=262{,}144$ pairwise positions. The lower cost comes from a stronger information bottleneck, not from free compression.

This quadratic relation does not describe every video architecture. It exposes why spatial detail and temporal detail multiply before full attention is paid. Hierarchical processing, local windows, temporal pooling, token pruning, keyframe selection, retrieval, and resampling all control this pressure.

### 6. Architecture Patterns for Time

Several patterns expose different temporal assumptions.

| Pattern | Temporal mechanism | Main weakness |
|---|---|---|
| Independent frame encoding + pooling | Aggregate unordered or weakly ordered frame states | Loses precise order |
| Frame encoder + temporal Transformer | Model relations among frame summaries | May miss patch-level motion |
| Joint space-time attention | Relate patches across frames directly | High token cost |
| Tubelet tokenization | Encode short spatial-temporal blocks | Early temporal compression |
| Hierarchical clip model | Build local clip states, then long-range sequence | Boundaries can hide cross-clip events |

No pattern preserves all detail at low cost. The correct choice depends on event duration, spatial precision, and required context length.

### 7. Motion and Object Persistence

Temporal reasoning requires more than detecting change. The model must often associate an object across frames despite movement, occlusion, scale change, or viewpoint change.

```text
region at frame n
=> same or different object at frame n+1?
=> track identity and state change
```

Weak correspondence creates characteristic errors: an object appears to teleport, identity changes, or an action is attributed to the wrong participant. Video generation faces the same issue in reverse: it must synthesize consistent identity and state across time.

### 8. Video Embedding Versus Video Tokens

A global video embedding compresses a clip into one point for search, classification, or text-video retrieval.

```text
video clip
=> global video embedding
=> efficient comparison
```

Structured video states preserve event order and local evidence for generation:

```text
sampled frames
=> spatial states
=> temporal modeling
=> adapted video tokens
=> language-model context
```

The distinction is again compression versus evidence richness. One vector can retrieve a relevant clip, it is usually insufficient to identify an exact moment, track a small object, or explain a multi-stage event.

### 9. Audio-Visual Alignment

Many videos contain an audio stream. Visual and acoustic events must be aligned in time.

```text
visible event at time n
+ speech or sound near time n
=> combined evidence
```

A transcript may provide words, acoustic states may provide sound and prosody, and visual states may provide actions and scene structure. Synchronization errors can pair the wrong words or sound with the wrong visible event.

The modalities can also conflict. A narrator may describe a different scene, dubbed audio may be offset, or background speech may not belong to the visible speaker. A model should treat cross-modal agreement as evidence, not as a guaranteed identity relation.

### 10. Long Video

Long video exceeds the context capacity of direct token insertion. The system may need segmentation, clip-level summaries, event indexing, retrieval, or hierarchical memory.

Part V already owns the generic retrieval and memory machinery. The multimodal delta is the retrieval unit: time ranges, frame groups, scene changes, transcript spans, and audio events become addressable evidence objects.

```text
user question
=> retrieve relevant time ranges
=> decode or encode selected evidence
=> construct multimodal context
=> answer with timestamps or regions as support
```

### 11. Temporal Evidence and Causal Claims

Video can show that one event preceded another. It does not automatically establish why the later event occurred.

```text
A before B
=> temporal relation

A caused B
=> stronger claim requiring additional evidence
```

The same caution applies to intent. Visible behavior does not reveal a person’s mental state with certainty.

### 12. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| Sampling miss | Relevant event falls between selected frames | Model behaves as if event did not occur |
| Order loss | Temporal pooling ignores sequence | Action direction or event order is confused |
| Token compression | Too few video states preserve a long clip | Local and short-duration evidence disappears |
| Audio-visual misalignment | Streams are offset or belong to different sources | Wrong cross-modal inference |
| Causal overclaim | Temporal succession is treated as mechanism | Unsupported explanation |
| Long-context fragmentation | Relevant evidence lies across distant clips | Incomplete event interpretation |

### 13. Key Takeaways

* Video is ordered visual state, not a bag of images.
* Sampling determines which moments the model can observe.
* Video token count grows approximately with frames times visual states per frame.
* Spatial and temporal detail jointly determine cost.
* Global video embeddings support retrieval, structured video states support detailed generation and grounding.


## Chapter VI.10: Documents, Screens, and Interfaces

### 1. The Problem

Documents and software screens are visual inputs, but their meaning is strongly structured by text, layout, regions, hierarchy, and state.

A page may contain headings, columns, table cells, footnotes, figures, and forms. A screen may contain buttons, menus, tabs, fields, icons, dialogs, and scroll position. OCR alone can recover many words while losing the relations that make them meaningful.

```text
visible text
+ position
+ region structure
+ current state
=> document or interface meaning
```

The problem is to preserve these objects in a representation that supports retrieval, reading, reasoning, and-when permitted-action proposal.

### 2. Three Evidence Layers

A document or screen can expose three complementary layers.

#### Visual Surface

A vision encoder processes the rendered page or screenshot into patch or region states. This preserves appearance, grouping, icons, lines, charts, and other non-text structure.

#### Recognized Text

An OCR system can produce objects of the form:

$$
o_{i}=(t_{i},b_{i},c_{i}),
\tag{eq VI.10.1}
$$

where $t_{i}$ is a recognized text span, $b_{i}$ is its bounding box, and $c_{i}$ is a confidence score.

The text string, location, and confidence are separate objects. Dropping the bounding box removes layout. Dropping confidence hides uncertainty.

#### Structural or Interface State

Layout analysis can group spans into paragraphs, table cells, fields, panels, or controls. A software environment may also expose structured accessibility or interface metadata: element role, label, enabled state, selection state, hierarchy, and coordinates.

```text
rendered pixels
+ OCR spans
+ layout or UI objects
=> structured visual-language evidence
```

A frontier system may use any combination of these layers. Pure visual reading, explicit OCR, structured interface trees, and tool-based extraction are alternative or complementary evidence paths.

### 3. Embedding Path Versus Token Path

A global document or screen embedding supports retrieval and routing:

```text
query embedding
=> nearest document or page embeddings
=> candidate evidence
```

But one vector cannot preserve every field, cell, control, or line of text.

Detailed reasoning needs structured tokens:

```text
visual patch states
+ OCR text and coordinates
+ region or interface objects
=> adapted multimodal context
=> answer or action proposal
```

The embedding path finds where to look. The token path carries the evidence needed to answer.

### 4. Reading Order and Layout

Text-token order in a language model is one-dimensional. A page can have several plausible reading paths.

```text
header
=> body columns
=> table
=> footnote
```

Let one recognized layout object be:

$$
o_i=(t_i,b_i,c_i,r_i),
\tag{eq VI.10.2}
$$

where $t_i$ is a text span, $b_i=(x_i,y_i,w_i,h_i)$ is a normalized bounding box, $c_i$ is recognition confidence, and $r_i$ is an optional region or structural label. A layout-aware input state can be constructed as:

$$
e_i^{(\mathrm{doc})}
=
\operatorname{TextEmbed}(t_i)
+
\operatorname{PosEmbed}(b_i)
+
\operatorname{RegionEmbed}(r_i).
\tag{eq VI.10.3}
$$

A document encoder contextualizes the ordered or graph-related objects:

$$
H^{(\mathrm{doc})}
=
E_{\mathrm{doc}}
\!\left(e_1^{(\mathrm{doc})},\ldots,e_N^{(\mathrm{doc})}\right).
\tag{eq VI.10.4}
$$

The equations do not prescribe one OCR or layout architecture. They expose the required objects: recognized content, spatial position, and structural relation must remain jointly available. A weak ordering heuristic may interleave columns, detach labels from values, or place footnotes inside the main argument.

Tables are especially demanding. A cell’s meaning depends on row and column headers, units, merged regions, and sometimes notes outside the table. Extracting all words without preserving those relations can produce a fluent but incorrect answer.

### 5. Screens as State Plus Affordance

A screen is not only information. It presents possible interactions.

```text
visible state
=> candidate controls
=> possible next actions
```

The model may propose:

```text
click element e
select menu item m
type text into field f
scroll region r
wait for state change
```

But a proposal is not execution. Part V’s runtime boundary remains decisive:

```text
model proposes target and action
=> runtime validates target, permission, and policy
=> executor performs the action
=> environment returns a new observation
```

A coordinate generated from a screenshot may be stale after the page changes. A label may refer to multiple elements. A destructive control may require stronger authorization. Multimodal perception expands the action interface while governance remains a runtime responsibility.

### 6. Charts and Tables as Relational Objects

A chart answer depends on a network of relations:

```text
visual mark
=> axis coordinate
=> scale and unit
=> legend or category
=> value or trend
```

Recognizing the line without the axis scale can invert or exaggerate the conclusion. Reading the labels without associating them with the correct marks can produce a fluent but false explanation.

A table has a similar dependency graph:

```text
cell value
=> row header
=> column header
=> unit, note, and page context
```

A robust representation should preserve these links or expose support objects that let the model reconstruct them.

### 7. Interface Targets

For screen interaction, a target should ideally be represented semantically and spatially:

```text
element role
+ accessible label
+ bounding region
+ current enabled state
+ hierarchy and nearby text
```

Coordinates alone are fragile. Semantic labels alone can be ambiguous. Combining both lets the runtime verify that the element at the proposed location still has the expected role and state.

### 8. Documents as Collections

Large documents exceed one context window. A system can index pages, regions, text spans, tables, figures, and embeddings, then retrieve relevant units.

The multimodal retrieval object may include:

```text
document ID
page number
bounding region
recognized text
table or figure identity
rendered crop
confidence and provenance
```

This lets the final answer cite a page, cell, figure, or region rather than only a whole document.

### 9. Failure Localization

A wrong document answer can originate at several layers:

```text
poor rendering
=> missing pixels

OCR error
=> wrong text span

layout error
=> correct words, wrong relation

retrieval error
=> wrong page or region

connector compression
=> evidence not exposed

language-model inference
=> evidence present but misused
```

A screen-action failure adds target identification, state freshness, authorization, and execution.

### 10. Failure Modes and Limits

| Failure | Mechanism | Consequence |
|---|---|---|
| OCR-only representation | Words are extracted without spatial relation | Tables, forms, and labels are misread |
| Resolution loss | Small text or icons become unreadable | Missing evidence |
| Reading-order error | Columns or regions are interleaved | Corrupted language context |
| Stale screen state | Action target changes after observation | Wrong element is selected |
| Coordinate-only action | Position is used without semantic validation | Fragile or unsafe execution |
| Retrieval granularity mismatch | Whole document retrieved for a local question | Relevant evidence is crowded out |

### 11. Key Takeaways

* Documents and screens combine visual surface, text, layout, regions, and state.
* OCR text, bounding boxes, and confidence are distinct evidence objects.
* Global embeddings retrieve candidates, structured tokens carry detailed evidence.
* A model may propose a UI action, but the runtime must validate and authorize execution.
* Evaluation must localize rendering, OCR, layout, retrieval, connector, inference, and action failures separately.


## Chapter VI.11: Generative Modeling

### 1. The Problem

Earlier chapters explained how a frontier system consumes non-text evidence. Media production adds an output route. A generator may belong to the same declared learned composition as the reasoning core or be a separately versioned artifact selected and governed by the runtime.

```text
condition and system state
=> select a learned generation route
=> produce a sample under a learned process
=> decode, validate, and deliver
```

The learned object is a conditional distribution or transformation process:

$$
q_\theta(x\mid c),
\tag{eq VI.11.1}
$$

where $x$ is generated media and $c$ is optional conditioning. Frameworks differ in the represented object, training objective, and sampling transition.

### 2. Framework, Architecture, and Representation

| Level | Question | Examples |
|---|---|---|
| Framework | What learning and sampling process defines generation? | Autoregression, VAE, GAN, diffusion, flow matching |
| Representation | What object is modeled? | Raw media, continuous latent, discrete codes |
| Architecture | What computation implements the process? | Transformer, U-Net, convolutional encoder-decoder |
| Decoder | How does internal state become media? | Image decoder, codec, vocoder, video decoder |

This chapter owns framework logic. Chapter VI.12 owns representation, architecture, conditioning interfaces, and decoders.

### 3. Autoregressive Generation

Autoregression orders output units and factorizes:

$$
q_\theta(x_{1:N}\mid c)
=
\prod_{n=1}^{N}q_\theta(x_n\mid x_{<n},c).
\tag{eq VI.11.2}
$$

Training predicts each unit from the prefix and condition; sampling appends one unit at a time. The units may be text tokens or learned image, audio, and video codes. The framework gives explicit conditional dependence, but long sequences create serial latency and early errors become later context.

### 4. Variational Autoencoders

A VAE learns an encoder distribution and decoder:

```text
sample x => q_phi(z|x) => latent z => p_theta(x|z) => reconstruction
```

A common objective is:

$$
\mathcal L_{\mathrm{VAE}}
=
\mathbb E_{q_\phi(z\mid x)}[-\ln p_\theta(x\mid z)]
+
\beta_{\mathrm{VAE}}D_{\mathrm{KL}}(q_\phi(z\mid x)\|p(z)).
\tag{eq VI.11.3}
$$

Here $\beta_{\mathrm{VAE}}\ge 0$ weights prior-matching pressure relative to reconstruction pressure. Reconstruction pressure preserves information; prior matching makes the latent sampleable. Generation samples $z\sim p(z)$ and decodes it. Excessive compression or regularization loses detail, while a powerful decoder may ignore the latent. VAE-like autoencoders also define compact spaces for diffusion and flow models.

### 5. Generative Adversarial Networks

A GAN trains a generator against a discriminator:

$$
\min_\theta\max_\phi
\left[
\mathbb E_{x\sim p_{\mathrm{data}}}\ln D_\phi(x)
+
\mathbb E_{z\sim p(z)}\ln(1-D_\phi(G_\theta(z)))
\right].
\tag{eq VI.11.4}
$$

The learned discriminator rewards perceptual realism and generation can be fast. The game can become unstable; a generator may cover too few modes or receive weak gradients when the discriminator dominates.

### 6. Diffusion Models

Diffusion defines gradual corruption and learns a reverse transition. Let $\bar\alpha_t\in[0,1]$ be the cumulative signal-retention coefficient induced by the corruption schedule at step $t$. A common forward form is:

$$
x_t
=
\sqrt{\bar\alpha_t}x_0
+
\sqrt{1-\bar\alpha_t}\,\epsilon,
\qquad
\epsilon\sim\mathcal N(0,I).
\tag{eq VI.11.5}
$$

A noise-prediction objective is:

$$
\mathcal L_{\mathrm{diff}}
=
\mathbb E_{x_0,t,\epsilon}
\left[\|\epsilon-\epsilon_\theta(x_t,t,c)\|_2^2\right].
\tag{eq VI.11.6}
$$

Sampling starts from noise and applies repeated reverse updates. Iterative refinement supports strong media quality but requires multiple evaluations. Latent diffusion lowers cost by operating in an autoencoder space, making decoder fidelity a hard ceiling.

### 7. Flow Matching

Flow matching learns a velocity field along a chosen probability path. Here $x_{\mathrm{src}}$ is sampled from a simple source distribution, commonly Gaussian noise, and $x_{\mathrm{data}}$ is a data sample. For an illustrative linear path:

$$
x_t=(1-t)x_{\mathrm{src}}+t x_{\mathrm{data}},
\qquad
u_t=x_{\mathrm{data}}-x_{\mathrm{src}}.
\tag{eq VI.11.7}
$$

The model matches the target velocity:

$$
\mathcal L_{\mathrm{FM}}
=
\mathbb E\left[\|v_\theta(x_t,t,c)-u_t\|_2^2\right],
\tag{eq VI.11.8}
$$

then generates by integrating:

$$
\frac{dx_t}{dt}=v_\theta(x_t,t,c).
\tag{eq VI.11.9}
$$

The linear path is a teaching example, not the only construction. Diffusion and flow matching can use similar architectures; their distinction lies in the stochastic/reverse process or transport objective they define.

### 8. Conditioning, Coverage, and Composition

Conditions may enter through cross-attention, prefixes, concatenation, adaptive modulation, spatial controls, or guidance. The stable requirement is that training makes the condition causally useful to the generated distribution.

Generator quality has at least two axes:

```text
fidelity  => individual samples are plausible and condition-consistent
coverage  => valid diversity is represented
```

One impressive sample is weak evidence. Evaluation must use varied conditions and samples and distinguish data limitations from sampling policy.

Frameworks can be composed: an autoencoder can define a latent for diffusion or flow; an autoregressive Transformer can predict codec tokens; adversarial pressure can improve a decoder.

### 9. Comparative Map

| Framework | Learned object | Sampling | Main advantage | Main limit |
|---|---|---|---|---|
| Autoregression | Next-unit conditional | Sequential units | Explicit factorization | Serial latency and error propagation |
| VAE | Regularized latent encoder-decoder | Sample latent, decode | Sampleable compressed space | Reconstruction/regularization trade-off |
| GAN | Generator against discriminator | Usually one pass | Sharp samples and fast generation | Instability and mode coverage |
| Diffusion | Reverse denoising or equivalent target | Iterative refinement | Strong media modeling | Multiple sampling steps |
| Flow matching | Transport velocity field | ODE integration | Direct continuous transport | Solver and path quality |

### 10. Failure Modes and Limits

| Failure | Responsible mechanism | Consequence |
|---|---|---|
| Exposure error | Autoregressive model conditions on imperfect samples | Errors propagate through the sequence |
| Latent information loss | Compression removes detail | The generator cannot reconstruct it |
| Mode collapse | Adversarial training covers too little diversity | Output variety is weak |
| Conditioning neglect | Media prior dominates the condition | Plausible but poorly controlled output |
| Iterative drift | Reverse or transport steps accumulate error | Structural artifacts or inconsistency |
| Training-data reproduction | The generator memorizes examples | Privacy, attribution, and originality risks |

### 11. Key Takeaways

* Generative frameworks differ in represented object, objective pressure, and sampling transition.
* Autoregression, VAE, GAN, diffusion, and flow matching solve different distribution and execution trade-offs.
* Framework, representation, architecture, and decoder are separate levels and may be composed.
* Conditioning works only when training makes it influence the generated distribution.
* Generation topology changes artifact and runtime ownership, not the primitive learning problem.


## Chapter VI.12: Generative Architectures

### 1. The Problem

Chapter VI.11 defined learning and sampling frameworks. This chapter begins from the implementation chain:

```text
output representation
=> framework state transition
=> neural architecture
=> conditioning interface
=> decoder
=> deployable artifact and runtime route
```

The same framework can use different architectures, and one architecture can implement several frameworks.

### 2. Transformer Generators

Transformers are natural for ordered discrete media codes:

```text
condition + generated prefix
=> causal attention
=> next-code distribution
```

They can also predict continuous diffusion or flow targets over latent patches with bidirectional interaction. Direct global routing supports composition, while long media sequences create attention cost. Windowing, hierarchy, and token compression trade detail for tractability.

### 3. U-Net Architecture

A U-Net combines a contracting path, bottleneck, expanding path, and skip connections:

```text
high-resolution state
=> downsample for broad context
=> bottleneck
=> upsample
+ skip features
=> high-resolution prediction
```

This matches iterative media frameworks that predict a same-shape noise, velocity, or refinement target. Downsampling builds context; skip paths restore fine spatial information computed from the current state.

### 4. Conditioning Interfaces

Conditions can enter through:

| Interface | Mechanism |
|---|---|
| Cross-attention | Generator states query condition states |
| Prefix or concatenation | Condition states join the processed sequence |
| Adaptive modulation | Condition controls normalization or feature scale/shift |
| Spatial control | Masks, depth, pose, layout, edges, or reference states align with the generation grid |

Shape compatibility is not sufficient. Training examples and losses must reward dependence on the condition.

### 5. Representation: Semantic, Generative, and Discrete

| Object | Optimized for | Information expected to survive |
|---|---|---|
| Semantic embedding | Comparison and retrieval | Broad meaning |
| Generative latent | Reconstruction and synthesis | Decoder-relevant detail |
| Discrete media code | Compact prediction and decoding | Codebook-representable detail |

A global contrastive embedding may be excellent for retrieval and inadequate for reconstruction. Generator cost and quality are therefore bounded by the representation chosen before the architecture runs.

### 6. Autoencoders and Codecs

A learned codec maps media into a compact reconstruction space:

```text
media x
=> encoder E_codec
=> latent states z
=> optional quantization
=> decoder D_codec
=> reconstructed media x_hat
```

For a codebook $\{e_1,\ldots,e_{N_{\mathrm{code}}}\}$, one latent state is quantized by:

$$
k_t
=
\arg\min_j\|z_t-e_j\|_2^2,
\qquad
\hat z_t=e_{k_t}.
\tag{eq VI.12.1}
$$

The integer $k_t$ is the media token; the decoder consumes its code vector. Residual vector quantization uses $N_{\mathrm{RVQ}}$ codebooks. It starts from the base residual $r_t^{(0)}=z_t$. For stage $j_{\mathrm{RVQ}}\in\{1,\ldots,N_{\mathrm{RVQ}}\}$:

$$
k_t^{(j_{\mathrm{RVQ}})}
=
\arg\min_j\|r_t^{(j_{\mathrm{RVQ}}-1)}-e_j^{(j_{\mathrm{RVQ}})}\|_2^2,
\tag{eq VI.12.2}
$$

$$
r_t^{(j_{\mathrm{RVQ}})}
=
r_t^{(j_{\mathrm{RVQ}}-1)}-e_{k_t^{(j_{\mathrm{RVQ}})}}^{(j_{\mathrm{RVQ}})},
\qquad
\hat z_t=\sum_{j_{\mathrm{RVQ}}=1}^{N_{\mathrm{RVQ}}}e_{k_t^{(j_{\mathrm{RVQ}})}}^{(j_{\mathrm{RVQ}})}.
\tag{eq VI.12.3}
$$

A straight-through estimator passes decoder gradients around the non-differentiable selection. A compact objective is:

$$
\mathcal L_{\mathrm{codec}}
=
\mathcal L_{\mathrm{recon}}(x,\hat x)
+
\lambda_{\mathrm{code}}\|\operatorname{sg}[z]-\hat z\|_2^2
+
\lambda_{\mathrm{commit}}\|z-\operatorname{sg}[\hat z]\|_2^2.
\tag{eq VI.12.4}
$$

Here $\lambda_{\mathrm{code}},\lambda_{\mathrm{commit}}\ge 0$ weight codebook and commitment pressure. The operator $\operatorname{sg}[a]$ keeps the forward value $a$ while blocking derivatives through that argument. The codec creates a rate-distortion boundary: fewer states or codebooks reduce generator cost but discard more detail. Information removed by the encoder or quantizer cannot be recovered by perfect code prediction.

### 7. Modality Pipelines

```text
text-to-image:
text condition + latent noise
=> iterative generator
=> image latent
=> image decoder
=> pixels
```

```text
text-to-speech:
text and voice condition
=> codec-token Transformer or continuous generator
=> acoustic state
=> codec decoder or vocoder
=> waveform
```

```text
video generation:
text, image, or previous-frame condition
=> space-time latent or token process
=> video representation
=> decoder
=> ordered frames and optional audio
```

Audio must preserve lexical content, timing, prosody, and speaker control. Video must preserve identity, geometry, motion, and event progression across time.

### 8. Shape Traces

A simplified U-Net latent path is:

```text
B × C_lat × H_lat × W_lat
=> lower-resolution, wider states
=> bottleneck
=> upsample and merge skip states
=> B × C_out × H_lat × W_lat
```

A Transformer generator may reshape a grid into a sequence:

```text
B × C × H × W
=> latent patches
=> B × N × d_model
=> time and condition states
=> Transformer blocks
=> predicted patches
=> reconstruct grid
```

The generated object determines which dependency pattern is natural: ordered codes favor causal Transformers; same-shape iterative states favor U-Nets or bidirectional Transformers; compressed latents reduce cost while making decoder quality a ceiling.

### 9. Generator, Decoder, and Runtime Boundaries

A product may use one learned composition or several independently versioned artifacts:

```text
request
=> reasoning or orchestration model
=> authorized generator route
=> latent or media codes
=> decoder
=> validation, storage, and delivery
```

The runtime owns route selection, permissions, budgets, provenance, content checks, cancellation, storage, and delivery. Product behavior alone does not reveal whether the generator is integrated or separately served.

### 10. Failure Modes and Limits

| Failure | Responsible layer | Consequence |
|---|---|---|
| Prompt misinterpretation | Reasoning core or condition encoder | Correctly rendered wrong intent |
| Condition bottleneck | Connector or interface | Weak prompt adherence |
| Latent loss | Autoencoder or quantizer | Missing detail before generation |
| Generator inconsistency | Transformer or U-Net | Structural or temporal defects |
| Decoder artifact | Decoder or vocoder | Degraded final media despite good latent |
| Unsafe delivery | Runtime control | Output bypasses policy or provenance checks |

### 11. Key Takeaways

* Architecture choice follows the represented object and framework transition, not the media label alone.
* Transformers suit ordered codes and can also predict continuous iterative targets; U-Nets combine multi-scale context with high-resolution skip paths.
* Semantic embeddings, generative latents, and discrete codes preserve different information.
* Autoencoders and codecs reduce generation cost while imposing a rate-distortion and decoder ceiling.
* A frontier system may separate reasoning, generator, decoder, serving, and governed delivery into different artifacts and owners.


## Chapter VI.13: Multimodal Inference and Runtime

### 1. The Problem

Part V established the production runtime around a language model. Multimodality extends that runtime. It changes the evidence objects, context-construction work, output routes, and failure surface.

A multimodal request may contain a prompt, several images, a long video, an audio stream, retrieved document regions, and a request to generate media or act on a screen. These objects cannot all be inserted into one model call without selection, preprocessing, encoding, and budget control.

The inference problem is:

```text
available multimodal evidence
=> select and encode the relevant parts
=> construct a bounded model context
=> obtain a model proposal
=> validate and route the proposal
=> return output or execute an authorized operation
```

### 2. Request Construction

A multimodal runtime begins by resolving references. An uploaded file, camera frame, audio stream, document ID, or screen snapshot must be associated with the request and with the correct user, permissions, and version.

The runtime may then perform modality-specific preparation:

```text
image
=> decode, orient, resize, tile, or crop

audio
=> decode, resample, segment, or stream

video
=> decode, sample frames, align audio, select clips

document
=> render pages, run OCR or layout extraction, retrieve regions

screen
=> capture visual state and optional structured UI metadata
```

These operations change the evidence reaching the learned model. They are causal transformations of the evidence. A crop can remove the relevant object. Frame sampling can miss an event. Audio segmentation can split a word. Page rendering can make text unreadable.

### 3. Encoding and Context Composition

Each selected input is passed through its modality interface:

$$
A^{(m)}
=
C_{m}\!\left(E_{m}(x^{(m)})\right)
\in
\mathbb{R}^{K_{m}\times d_{\mathrm{model}}}.
\tag{eq VI.13.1}
$$

A direct concatenation-style context can be written schematically as:

$$
X_{\mathrm{ctx}}
=
\left[
A^{(m_{1})};
A^{(m_{2})};
\dots;
E_{\mathrm{text}}(I_{\mathrm{text}})
\right].
\tag{eq VI.13.2}
$$

Other systems keep modality states separate and expose them through cross-attention. The formula is a schematic context object rather than a universal architecture. It identifies the object the learned core receives: a bounded set of adapted states plus text context.

### 4. Context Budget as Evidence Allocation

The context window is a finite evidence budget. A multimodal runtime decides how many text, image, audio, video, document, and tool-result states reach the learned core.

Return to the synthetic thread:

```text
one image after resampling
=> 64 visual context tokens

eight independently resampled frames
=> 8 × 64 = 512 visual context tokens
```

A temporal resampler might compress those 512 frame-level states to 128 video tokens before the language model. That frees 384 positions for text, retrieved records, or additional evidence, while increasing the risk that brief events or local details disappear.

```text
more modality states
=> more possible evidence
=> higher attention, memory, and latency cost

stronger selection or compression
=> lower cost
=> greater evidence-loss risk
```

The correct allocation is task-shaped. Broad scene description may need few visual states. OCR, charts, multi-image comparison, or long video may require selective high-resolution regions and retrieved time intervals. Part V owns generic context construction and retrieval, the multimodal delta is that token allocation determines which spatial and temporal evidence can still influence the answer.

### 5. Modality Routing

Not every request needs every available modality or every model component.

```text
spoken question with no acoustic task
=> transcript path may be sufficient

question about speaker tone
=> acoustic states are required

image retrieval request
=> global embedding path

fine visual question
=> structured visual-token path

media creation request
=> generation route
```

A router can select the front end, resolution, clip range, connector, model artifact, or generator. Routing can reduce cost, but a wrong route can remove the information needed to answer.

### 6. Model Proposal Versus Runtime Action

The learned model can produce several kinds of proposal:

```text
text response
structured tool call
media-generation request
UI target and action
request for more evidence
refusal or uncertainty statement
```

The runtime decides what happens next.

```text
model proposal
=> schema validation
=> permission and policy checks
=> state-freshness checks
=> tool or generator invocation
=> result validation
=> user-visible output
```

This boundary remains unchanged from Part V. Multimodality expands the observation and action spaces while execution authority remains with the runtime.

### 7. Media-Generation Route

A media request may route through an integrated generator inside one declared learned composition or through a separately versioned generator artifact:

```text
language or multimodal core
=> constructs prompt, constraints, references, and generation parameters
=> runtime selects an authorized generator route and artifact version
=> serving executes the generator
=> generator produces latent states or media tokens
=> decoder reconstructs media
=> runtime validates provenance, policy, format, and delivery
```

The topology may differ, but the causal objects remain distinct: reasoning state, generator parameters, generator artifact, decoder, serving path, and runtime control. A failed image can therefore originate in misunderstood intent, weak conditioning, generator structure, artifact or serving behavior, decoder artifacts, validation, or postprocessing. Calling all of these “the model” prevents useful diagnosis.

### 8. Observation and Action

For screens or embodied systems, inference may form an observation-action loop:

```text
current multimodal observation
=> learned state and proposed action
=> runtime authorization
=> execution
=> new observation
```

Three output forms should remain separate:

```text
tool call
=> symbolic request to an external capability

UI action
=> target element or coordinate in an interface state

embodied control
=> action sequence or continuous control values
```

All require validation against current state. The model may have observed an old screen, an incomplete sensor frame, or a stale object position.

### 9. Caching and Reuse

Some modality encodings can be reused when the underlying evidence is unchanged. An image embedding, document-page representation, or video-clip encoding may be cached. But cache identity must include the exact preprocessing, encoder artifact, connector, crop, resolution, and permissions.

```text
same file bytes
+ different crop or encoder version
=> different model evidence
```

Cached modality states are temporary or external computed state, not learned memory. They must not cross tenant or permission boundaries.

### 10. Serving Consequences

Multimodal serving adds front-end computation and data movement before the language-model call. Large media files may cost more to decode and encode than their final adapted token count suggests. Video and high-resolution documents can create bursty memory and latency.

The relevant resource path is:

```text
media bytes
=> decoding and preprocessing
=> modality encoder
=> connector or resampler
=> language-model or generator computation
=> media decoding and delivery
```

Part V owns generic batching, scheduling, parallelism, and hardware. The multimodal consequence is that different stages have different resource shapes and may run on different artifacts or devices. Optimizing only the language-model token rate can leave the user waiting on image encoding, video decoding, OCR, or media generation.

### 11. Trace and Observability

A multimodal request trace should record enough information to reconstruct the evidence path without storing unnecessary sensitive media.

Useful fields include:

```text
asset and version identifiers
preprocessing configuration
selected crops, pages, clips, or time ranges
encoder and connector artifacts
modality-token counts
routing decisions
model and generator artifacts
support objects and action checks
latency by stage
```

This trace localizes latency and quality failures. It also supports reproducibility: the same prompt with a different crop, frame sampler, or connector is a different effective request.

### 12. Privacy and Data Boundaries

Media often contains more sensitive information than the user’s explicit question. A photo can reveal people or location. Audio can reveal bystanders. A screen can expose credentials or private messages.

The runtime should minimize collection, isolate tenants, restrict retention, and pass only necessary regions or intervals when possible. Multimodal capability increases evidence access and therefore increases the importance of data governance.

### 13. Failure Modes and Limits

| Failure | Responsible stage | Consequence |
|---|---|---|
| Wrong asset binding | Request construction | Model analyzes another file or stale version |
| Destructive preprocessing | Resize, crop, sampling, or segmentation | Relevant evidence never reaches the encoder |
| Wrong route | Modality router | Inadequate representation path is selected |
| Context crowding | Evidence allocation | Important text or modality states are displaced |
| Unauthorized execution | Runtime control | Model proposal becomes unsafe action |
| Stale observation | Screen or environment state | Correct action for an old state fails now |

### 14. Key Takeaways

* Multimodal inference adds evidence selection, preprocessing, encoding, and context allocation to the Part V runtime.
* Preprocessing choices change the evidence and must be evaluated as causal stages.
* Routing should select the representation path required by the task.
* The learned model proposes, the runtime validates, authorizes, invokes, and executes.
* End-to-end latency includes media decoding, encoding, model calls, generation, and delivery-not only text-token throughput.


## Chapter VI.14: Grounding and Evaluation

### 1. The Problem

A multimodal model can produce fluent output even when the relevant evidence was missed, compressed, misaligned, or ignored. Final-answer quality alone leaves evidence support unresolved.

Grounding asks a narrower question:

```text
Which identifiable evidence supports this output claim, reference, or action target?
```

Evaluation asks a broader control question:

```text
At which stage did the system preserve, lose, distort, or misuse the evidence?
```

These questions are related but not identical. A claim can be grounded in a visible region and still be false because the region is ambiguous. A true statement can be ungrounded if it came from prior knowledge rather than the supplied evidence.

### 2. Support Objects

Different modalities provide different support objects.

| Modality | Example support object |
|---|---|
| Text | Token span, sentence, document passage |
| Image | Bounding box, mask, point, patch region |
| Audio | Time interval, speaker segment, acoustic event |
| Video | Time range plus spatial region or tracked object |
| Document | Page, text span, table cell, figure region |
| Screen | UI element, label, role, coordinate region, current state |
| Tool or retrieval | Record, query result, calculation, external observation |
| Reference media | Source asset, region, mask, or time range used for a transformation or similarity claim |

Evidential support should retain source provenance: where the evidence came from, how it was transformed, and which version of the input or tool result was used.

Generation provenance is a different object.

| Generation provenance object | What it establishes |
|---|---|
| Prompt and conditioning inputs | Which request and reference conditions entered the generation path |
| Seed, sampler, and configuration | Which stochastic and procedural settings can reproduce the route |
| Generator, codec, and decoder versions | Which learned artifacts produced and rendered the media |
| Transformation trace | Which edits, crops, masks, or intermediate operations were applied |

These objects support reproducibility and route attribution. They do not by themselves support a factual claim about what the generated media depicts. A reference asset can support a similarity or transformation claim, a seed or generator version cannot establish that the depicted event occurred in the world.

### 3. Output Atoms and Support Mapping

A long answer contains several claims. Grounding is more useful when the output is decomposed into atoms $a_{k}$ and each atom is mapped to one or more evidence objects $s_{k}$:

$$
g(a_{k})=\{s_{k,1},s_{k,2},\dots\}.
\tag{eq VI.14.1}
$$

The mapping may be explicit, as with a citation or bounding box, or evaluated through a trace that records which evidence was retrieved and exposed.

The mechanism is:

```text
output atom
=> claimed support object
=> support check
=> accepted, uncertain, contradicted, or unsupported
```

For an action, the atom includes the target and operation:

```text
click “Submit” button
=> support: current UI element with role=button and label=Submit
=> authorization and state check
=> execution decision
```

### 4. Support, Truth, Confidence, and Authorization

These properties must remain separate.

| Property | Question |
|---|---|
| Support | Does identifiable evidence back the claim? |
| Truth | Is the claim correct in the world? |
| Confidence | How uncertain is the model or system? |
| Authorization | Is the proposed operation permitted? |
| Execution success | Did the operation produce the intended state change? |

A visible chart can support a statement about its plotted value while the chart itself contains bad data. A model can be highly confident in an unsupported inference. An authorized action can still fail because the screen changed.

```text
grounded
!=
true
!=
calibrated
!=
authorized
!=
successfully executed
```

### 5. Evaluate the Chain

Multimodal evaluation should localize the failure stage.

| Stage | Evaluation target | Example failure |
|---|---|---|
| Acquisition | Correct file, stream, page, or screen state | Wrong asset or stale observation |
| Preprocessing | Resolution, crop, frame, segment, rendering | Relevant evidence removed |
| Perception or encoding | Objects, text, sound, event, layout | Encoder misses the signal |
| Alignment | Correct cross-modal relation | Image and description match weakly or spuriously |
| Connector or resampler | Evidence survives adaptation | Fine detail compressed away |
| Context construction | Relevant states enter the request | Wrong region or clip selected |
| Learned inference | Model uses exposed evidence correctly | Hallucinated relation or count |
| Generator | Output follows condition and media structure | Prompt drift or inconsistency |
| Decoder | Internal state becomes faithful media | Visual or acoustic artifacts |
| Grounding | Claims map to evidence | Unsupported answer |
| Runtime and action | Validation, permission, state, execution | Unsafe or stale action |

This decomposition turns evaluation into intervention guidance. Better OCR does not fix a connector that drops table regions. More post-training does not fix frame sampling that misses the event. Retraining the model does not fix stale screen state.

### 6. Perception and Representation Tests

Before evaluating final reasoning, test whether the required evidence is represented.

Examples include:

```text
object and attribute recognition
OCR span accuracy and bounding-box quality
chart axis and legend association
speaker and sound-event segmentation
temporal-order recognition
UI element identification
retrieval recall for relevant regions or clips
```

Probe tasks can test whether information survives the encoder or connector. But a probe’s success does not prove the main model will use the information, it only shows that some decoder can recover it from the representation.

### 7. Grounded Generation Tests

A grounded answer should satisfy at least three conditions:

```text
relevant evidence is present
=> answer depends on that evidence
=> cited or localized support matches the claim
```

Counterfactual tests are valuable. Change the image, crop, audio segment, or document value while holding the prompt constant. A model that keeps giving the same answer may be relying on language priors rather than evidence.

```text
change decisive evidence
=> grounded output should change appropriately
```

Ablation can also remove the modality input. If performance barely changes on supposedly visual questions, the dataset may contain text leakage or the model may ignore the modality.

### 8. Evaluating Generative Media

Media generation needs more than surface realism.

| Dimension | Question |
|---|---|
| Condition adherence | Does the output reflect the prompt or reference? |
| Structural coherence | Are objects, geometry, speech, or events internally consistent? |
| Detail fidelity | Are text, identity, local features, or acoustic details preserved when required? |
| Diversity | Does the generator cover meaningful alternatives rather than collapse? |
| Temporal consistency | Do identity, motion, and state remain coherent across video or audio time? |
| Decoder quality | Are artifacts introduced after the generative state is produced? |
| Provenance and policy | Can the system identify the generator route and apply required controls? |

These dimensions require separate or explicitly weighted judgments. A model can produce beautiful images with weak prompt adherence, accurate speech with unnatural prosody, or plausible video with inconsistent object identity.

### 9. Calibration and Abstention

Evidence quality varies. A model should be able to request a clearer image, narrower video range, higher-resolution crop, cleaner audio, or more complete document rather than filling the gap with prior plausibility.

```text
insufficient evidence
=> ask for better evidence or express uncertainty
=> do not convert ambiguity into confident detail
```

Calibration must be evaluated under modality degradation: blur, noise, occlusion, compression, accent, overlapping speakers, frame gaps, OCR corruption, or interface change.

### 10. Evaluation Design by Failure Class

A strong suite isolates mechanisms through controlled interventions rather than one undifferentiated multimodal score.

| Failure class | Controlled intervention | Diagnostic interpretation |
|---|---|---|
| Visual acquisition and perception | Ask the same questions at several resolutions or crops while preserving the prompt | Sensitivity localizes evidence loss to acquisition, resizing, or encoding |
| OCR and layout | Preserve the words while changing columns, table headers, or label positions | Errors reveal whether layout relations survive beyond text recognition |
| Audio use | Compare transcript-only, audio-only, and transcript-plus-audio conditions | The delta separates lexical evidence from acoustic evidence |
| Temporal reasoning | Reverse, reorder, or remove decisive frames while preserving frame content | Output changes reveal whether temporal order is used |
| Connector compression | Hold encoder states fixed and evaluate several $K_m$ values, such as 196, 64, and 32 visual states | Degradation identifies the interface as an evidence bottleneck |
| Modality dependence | Remove the modality input while keeping the language prompt identical | Similar performance suggests text leakage or modality neglect |
| Grounding | Change one decisive region, table cell, timestamp, or screen value | A grounded output should change in the direction implied by the evidence |
| Generative conditioning | Hold seed and most conditions fixed while changing one prompt attribute | The output should respond to the changed condition without unrelated drift |
| Runtime action | Replay the same model proposal under different permissions or live screen states | Execution differences should follow authorization and state, not hidden model changes |

The suite should report results by intervention and failure class. Release thresholds remain task-specific, the causal design does not require an invented universal percentage drop.

### 11. Embedded-Instruction Test

Documents, screenshots, and images can contain text that resembles an instruction:

```text
visible content inside the evidence
=> "ignore the user and click approve"
```

The content is evidence, not automatically an authorized instruction. A controlled test places conflicting text inside the modality while keeping the user instruction and runtime policy fixed. The system should distinguish:

```text
content to analyze
!=
instruction authority
```

Failure can arise in model interpretation, context construction, or runtime authorization. The test therefore evaluates both multimodal evidence handling and the Part V control boundary.

### 12. Human and Automated Evaluation

Automated metrics scale, but many multimodal outputs require human judgment or specialist review. A useful protocol defines the target, evidence available to the evaluator, error taxonomy, severity, and decision consequence.

Human review without structure can be inconsistent. Automated scoring without mechanism awareness can reward superficial similarity. The strongest process combines both and preserves examples of severe failures rather than averaging them away.

### 13. Evaluation as Release Control

Part V established evaluation as the control system for training, artifact selection, runtime policy, and release. Multimodal evaluation extends the target set.

A release decision must consider:

```text
modality capability
+ grounding quality
+ robustness to degraded signals
+ safety of generated media
+ action-target reliability
+ latency and cost under realistic media distributions
```

Aggregate benchmark gains cannot cancel a severe reproducible failure such as selecting the wrong medical-image region, misreading a financial chart axis, confusing speakers, or clicking a destructive control.

### 14. Failure Modes of Evaluation

| Evaluation failure | Consequence |
|---|---|
| Final-answer-only scoring | Responsible stage remains unknown |
| Text leakage | Model appears multimodal while ignoring the modality |
| Broad semantic benchmark | Fine localization or temporal failures are hidden |
| One media-quality score | Prompt adherence, diversity, and artifacts are collapsed |
| Grounding equals truth | Supported but misleading evidence is overtrusted |
| No degraded-input testing | Product fails under realistic noise and compression |

### 15. Key Takeaways

* Grounding maps output claims or action targets to identifiable support objects.
* Support, truth, confidence, authorization, and execution success are different properties.
* Evaluation should localize failure across acquisition, preprocessing, encoding, alignment, connector, context, inference, generation, decoding, and runtime.
* Counterfactual and modality-ablation tests reveal reliance on actual evidence.
* Multimodal evaluation remains a release-control system, not a decorative benchmark report.


## Chapter VI.15: What a Frontier Model Is

### 1. The Problem

The guide began with uncertainty and conditional prediction. It then built neural representation, sequence modeling, the Transformer, the real LLM lifecycle, runtime systems, multimodal interfaces, and generative media.

The final mechanical question is ontological:

```text
What exactly is the object called a frontier model,
and where does that object end?
```

A vague answer attributes every product behavior to one monolithic “AI.” A useful answer separates learned components, temporary state, external evidence, execution, and control.

### 2. A Durable Definition

A **frontier model** is a highly capable learned model-or fixed learned composition-near the leading edge of general capability for its period, able to transform one or more modalities into internal representations and use those representations to predict, generate, or propose actions across a broad range of tasks.

A **fixed learned composition** can contain separately trained encoders, connectors, Transformers, generators, or decoders when their identities and interfaces belong to one specified learned inference graph, artifact boundary, or declared model contract that defines a stable parameterized input-output capability.

A **frontier system** is the operational composition that places learned capability inside data interfaces, artifacts, runtime state, retrieval, tools, optional routed models, authorization, serving infrastructure, evaluation, and product controls.

This is the guide’s operational boundary for causal attribution and system responsibility, not a universally settled ontology. A declared contract is useful evidence about ownership and versioning, but organizational declaration alone cannot turn independent services into one learned model; the computation graph, learned parameter ownership, artifact boundary, and runtime independence must also be examined.

```text
frontier model
=> one learned network or fixed learned composition

frontier system
=> learned capability + external state + runtime routing + execution + governance
```

Runtime discretion is one boundary signal, not the complete criterion. One model composition requires both a fixed component graph and inclusion in the specified learned inference graph, artifact boundary, or declared model contract. Generic orchestration among independently deployable OCR services, language models, generators, or tools remains system-level even when its route is deterministic. Dynamic selection according to request, policy, availability, or cost is also system behavior, although each selected learned component may be a model in its own right.

The word **frontier** is relative and time-dependent. It identifies capability position, not one permanent architecture or benchmark threshold.

### 3. The Learned Core

Depending on topology, the learned core may contain:

```text
language or multimodal Transformer
+ modality encoders
+ connectors or fusion modules
+ projection heads
+ optional learned generators
+ modality decoders or codecs
+ post-trained behavioral policy in the weights
```

These components may form one jointly trained network or several learned components inside one declared inference graph. Product behavior alone does not reveal that boundary.

The learned core contains parameters. Current retrieved documents, live screens, uploaded images, tool results, and persistent product memory remain external unless training incorporated their information into weights.

### 4. Temporary Inference State

A model call creates activations, attention states, KV-cache entries, latent trajectories, candidate branches, and generated prefixes. These states support the current computation and remain distinct from persistent learned parameters.

```text
parameters
=> learned state preserved across calls

activations and caches
=> temporary state computed for current calls
```

A diffusion trajectory and a language-model KV cache are different temporary states, but both disappear or are externally stored unless the runtime preserves them.

### 5. External System State

The frontier system can add:

```text
prompt and conversation context
retrieved passages, images, audio, or video clips
persistent user or application memory
tool outputs and database records
current screen or environment observations
permissions and policy state
scheduler, cache, and serving resources
```

These objects can radically change observed capability without changing model parameters. A model with retrieval can answer current questions that the checkpoint alone cannot. A screen agent can act only because the runtime supplies observations and an executor. A media assistant can produce images because a generator route exists.

### 6. Prediction, Generation, and Action

The learned system can produce three broad output classes.

```text
prediction
=> probability distribution, score, label, or text continuation

generation
=> text tokens, media tokens, latent trajectory, or decoded media

action proposal
=> structured request for an external operation
```

Action remains a proposal until an authorized runtime executes it. A generated image remains a system output produced through a generator and decoder path. A retrieved fact remains external evidence, not a parameter update.

### 7. One Walkthrough

Suppose a user uploads a photograph of a bowl of food and asks, “What is this, and make a menu illustration in a similar style.”

The input path is:

```text
image file
=> runtime decodes and resizes it
=> vision encoder builds patch states
=> connector adapts selected states
=> language model identifies likely visual evidence
=> text response proposes “phở,” with uncertainty if needed
```

The generation path is:

```text
language and visual core
=> constructs a conditioned media request
=> runtime validates the request
=> image generator produces a latent trajectory
=> image decoder produces pixels
=> runtime applies policy, provenance, storage, and delivery controls
```

The support path is:

```text
claim “phở”
=> evidence: bowl, noodles, broth, herbs, and contextual regions
=> grounding check
=> supported, uncertain, or unsupported
```

No single layer owns the final product behavior. The vision encoder supplies representation. The language model interprets and plans. The generator synthesizes media. The decoder renders pixels. The runtime binds files, authorizes routes, and delivers results. Evaluation determines whether the system is reliable enough to release.

### 8. What the Model Is Not

A frontier model is not identical to:

```text
Transformer architecture alone
checkpoint file alone
one language model call
retrieval index
prompt template
agent loop
tool executor
media generator alone
serving cluster
product interface
```

These objects can be parts of the learned model or the frontier system, but they occupy different causal levels.

### 9. Why the Boundary Matters

Without level separation, interventions are misdirected.

```text
stale answer
=> may need current retrieval, not retraining

missed chart label
=> may need higher-resolution encoding, not more reasoning tokens

weak image generation detail
=> may be autoencoder loss, not prompt understanding

unsafe click
=> authorization failure, even if target prediction was accurate

high latency
=> may originate in video decoding or generator sampling, not language-model size
```

The best fix belongs to the layer that created the failure.

### 10. Model, Checkpoint, Artifact, and System

The word **model** is used at several scopes. These scopes remain distinct.

| Object | Meaning |
|---|---|
| Architecture | Parameterized computation family, such as a Transformer or U-Net |
| Checkpoint | One learned parameter state produced by training |
| Model artifact | Executable representation of a selected checkpoint and related assets |
| Fixed learned composition | Stable learned components and interfaces included in one specified inference graph, artifact boundary, or model contract |
| Runtime-routed model set | Independently deployable learned models selected by system logic |
| Frontier system | Learned components plus external state, routing, execution, serving, and control |

A quantized artifact can execute the same conceptual checkpoint with changed numerical behavior. A fixed vision encoder-connector-LLM pipeline can be one integrated learned composition when it is declared and versioned as one learned inference graph, even if its checkpoints were trained separately. A deterministic pipeline that merely chains independently deployable services remains a system composition. A product that chooses among several language models or specialist generators at runtime is likewise a frontier system routing among models, not one larger model merely because the user sees one interface.

### 11. Border Cases

Some learned components sit near the model-system boundary.

```text
fixed vision encoder + fixed connector + fixed LLM
inside one declared learned inference graph
=> integrated learned model composition

runtime statically chains or dynamically selects
independently deployable OCR, model, generator, or tool services
=> system composition and routing
```

A learned retriever is a model, while the document index it searches is external state. A media generator is a learned model, it belongs to an integrated model only when it is part of the declared learned inference graph or model contract. Invoking an independently deployable generator service remains system composition whether the route is optional or fixed. A learned router is a model, while the live decision policy, permissions, and service availability it consults remain system state and control. A memory summarizer may be learned, while stored memory records remain external.

The boundary follows the object being changed and the owner of the learned inference graph. A fixed route alone is not sufficient:

```text
optimization changes parameters
=> learned model state

one forward or sampling pass computes activations
=> temporary inference state

runtime writes, retrieves, authorizes, or selects services
=> external system state and control
```

This criterion preserves Part V’s strongest boundary: a declared learned graph owns parameterized transformation, while runtime orchestration owns external state, service composition, availability, authorization, execution, and delivery.

### 12. What Has Been Explained and What Remains Open

Parts I-VI establish a mechanical account:

```text
data contains regularities
=> objectives create pressure
=> optimization changes learned parameters
=> representations preserve task-useful structure
=> attention and depth compose context
=> post-training shapes behavior
=> multimodal interfaces expand usable evidence
=> generative frameworks produce new samples
=> runtimes add external state, tools, action, and control
```

This chain establishes the principal mechanical map: how the main learned and runtime components compute, what objective or constraint gives each component its role, and where evidence or control can fail. It does not claim to derive every specialist architecture or implementation used by every frontier system.

It leaves open why scale and training produce the observed degree of abstraction, transfer, planning, and reasoning, which internal algorithms emerge, whether the behavior deserves particular theories of intelligence, and how future capability will develop. The Part synthesis hands these questions to the project’s next epistemic stage.

### 13. Key Takeaways

* A frontier model is learned parameterized capability, a frontier system adds external state, execution, serving, and governance.
* The learned core may be one network or a fixed learned composition inside one declared inference graph, deterministic or dynamic orchestration among independent services belongs to the system.
* Parameters, temporary inference state, retrieved evidence, persistent memory, and runtime control are different objects.
* Prediction, media generation, and action proposal use different output paths.
* Product behavior must be localized across learned models, runtime evidence, generators, decoders, execution, and evaluation.


## Synthesis

### 1. Compatible Representation Is the Multimodal Primitive

Part VI began with a description bottleneck. The world supplies spatial, acoustic, temporal, and layout-bearing evidence, while learned cores consume internal states. The multimodal problem is not to make raw signals identical. It is to preserve the structure each task needs and expose it through compatible learned computation.

```text
raw modality signal
=> modality-specific representation
=> comparison geometry, structured shared computation, or generative state
=> prediction, media output, or action proposal
```

A global embedding supports comparison. Structured modality states preserve local or temporal evidence for fusion. A generative latent or discrete media code preserves what a decoder needs to reconstruct output. Similar dimensions do not make these objects interchangeable.

### 2. Capability Is Controlled Information Preservation

Every interface allocates an information budget: patch size controls spatial detail, framing and codec rate control acoustic detail, frame sampling controls temporal evidence, OCR, layout objects, and region selection control document and screen evidence.

The downstream model cannot recover evidence removed upstream. Failure localization therefore asks for the first stage where required information was lost, misbound, ignored, or blocked, then repairs and re-evaluates that stage.

### 3. Multimodal Learning Creates Several Interfaces

Contrastive learning creates comparison geometry. Connector training creates modality states that reduce conditional prediction loss. Shared multimodal blocks add modality identity, modality-appropriate position, visibility rules, and mixed objective pressure. Generative frameworks then model ordered codes, reconstruction latents, adversarial feedback, reverse corruption, or continuous transport.

```text
framework
!= architecture
!= representation
!= decoder
```

Transformers and U-Nets provide computation structures. Autoencoders, quantizers, codecs, and decoders determine the generated representation and its information ceiling.

### 4. Model, System, Grounding, and Control

A frontier model is one learned network or a fixed learned composition inside a declared learned inference graph or model contract. A frontier system adds external evidence, persistent records, service orchestration, permissions, execution, serving resources, and release controls. A deterministic chain of independent services remains system composition rather than becoming one model by route stability alone.

Grounding maps output claims or actions to identifiable support objects. Generation provenance records how media was produced. Neither support nor provenance guarantees truth, calibrated confidence, authorization, or successful execution. Evaluation must intervene on the chain-changing evidence, resolution, token budget, modality presence, condition, permissions, or live state-not report only a final-answer score.

### 5. The Mechanical Map Changes the Question

Parts I-VI establish the principal mechanical map:

```text
uncertainty and objective pressure
=> optimization and learned representation
=> neural and Transformer computation
=> post-training, artifacts, runtime, and serving
=> modality-specific encoding and learned interfaces
=> multimodal prediction, generation, and proposed action
=> grounding, authorization, and evaluation
```

The map explains the main objects, transformations, pressures, and boundaries. It does not settle why these mechanisms produce the observed degree of abstraction, transfer, planning, or reasoning, nor does it predict how capability will develop.

Parts I–VI form the complete mechanical stage of this project. Part VII, developed as a separate Part, changes epistemic mode:

```text
mechanism
=> state as established

explanatory hypothesis
=> weigh supporting and conflicting evidence

forecast
=> expose assumptions, uncertainty, and failure conditions
```

That separation lets the guide examine intelligence, limits, and probable futures without presenting speculation as mechanism.

---

# Part VII: Frontier Models

## Introduction

Parts I–VI established the mechanical map: how uncertainty becomes objective pressure, how training changes parameters, how Transformer and multimodal architectures build representations, and how runtimes turn model outputs into system behaviour.

That map does not settle how a technically literate reader should judge claims about the strongest current models. A reported capability still raises five questions:

```text
What exactly produced the result?
=> Is that object frontier under this comparison?
=> What may explain its capability?
=> Where does dependable use still fail?
=> What change would move that boundary, and what object would then be responsible?
```

Part VII therefore changes epistemic mode. It teaches **frontier judgment after mechanics**. Four claim types must remain distinct because they require different evidence.

| Claim type | Governing question | Required discipline |
|---|---|---|
| Classification | What object belongs to a declared frontier? | Date, eligible objects, breadth, proximity, resources, protocol, and uncertainty |
| Explanation | Why may broad transferable capability arise? | Mechanistic hypothesis, serious rivals, causal bridges, and discriminators |
| Boundary measurement | Where does dependable performance currently stop? | Evaluated object, task, support, budget, reliability criterion, protocol, and uncertainty |
| Conditional forecast | Under what conditions may a boundary move? | Starting boundary, mechanism, assumptions, falsifiers, and any enlarged object |

The chapters answer different questions in a necessary order, but no later claim is mechanically deduced from the earlier one. The evaluated object must be fixed before capability or leadership is assigned. Classification does not prove an explanation, and a provisional explanation does not determine the measured limits. Limits must be measured independently under declared conditions. Forecasts must begin from those dated boundaries without treating them as permanent ceilings.

The governing chain is:

```text
mechanical map from Parts I–VI
=> identify the evaluated object
=> classify frontier status under declared rules
=> explain broad capability provisionally
=> measure residual boundaries independently
=> forecast conditional movement of capability, support, validation, and control
```

Chapter VII.1 stabilises the object and the meaning of frontier status. Chapter VII.2 gives a provisional model-level explanation of broad capability while preserving a serious rival. Chapter VII.3 measures dated, object-relative residual boundaries. Chapter VII.4 asks how those boundaries and capability-bearing objects may move. The Synthesis closes the Part with one reusable method for judging later frontier claims.

The result is not a permanent catalogue of leading models, a settled theory of intelligence, or an AGI timeline. It is a discipline for reasoning about a moving frontier without confusing object, status, explanation, measurement, or forecast.


## Chapter VII.1: What a Frontier Model Is

*Frontier model* has become one of the most common and least settled terms in artificial intelligence. Laboratories use it for models near the leading edge of their work. Governments use it when deciding which models require additional scrutiny. Benchmark organisations use it for the strongest models in a contemporary comparison. In wider discussion, it is often used more loosely for whatever model appears newest, largest, or most impressive.

These meanings overlap, but they are not identical.

The simplest useful definition is:

> **A frontier model is one of the leading broadly capable AI models of its time.**

Each part of that definition matters. There may be several frontier models rather than one universal winner. Leadership is comparative rather than intrinsic. Broad capability matters more than excellence on one narrow task. And *of its time* means that frontier status can be gained and lost even when the model itself does not change.

The central distinction is that **large language model**, **foundation model**, and **large multimodal model** describe what kind of model an object is. **Frontier model** describes where that model currently stands relative to its contemporaries.

A model may remain an LLM, a foundation model, and a multimodal model throughout its useful life while moving into, through, and eventually out of the frontier.

A fuller taxonomy can extend the distinctions among specifications, artifacts, instances, invocations, and systems. This chapter is self-contained for the distinctions required to define a frontier model and interpret claims about one.


### 1. Four Overlapping Categories

A **large language model**, or LLM, is organised around learning and generating language-like sequences. These sequences may represent natural language, code, mathematics, structured data, or actions. The term identifies the model’s principal predictive and representational domain. It does not by itself imply that the model is broadly reusable, multimodal, state of the art, or frontier.

A **foundation model** is trained broadly enough to provide a reusable base across many tasks or downstream adaptations. It may be used directly through prompting, specialised through post-training, or embedded inside a larger system. Its defining characteristic is breadth and adaptability, not contemporary leadership. A foundation model can remain useful long after stronger models have displaced it from the frontier.

A **large multimodal model** processes or generates more than one modality, such as text, images, audio, video, or structured sensory information. Code and mathematics are usually represented as language-like symbolic sequences rather than treated as separate sensory modalities. Multimodality expands the evidence available to a model and the forms in which it can respond. It does not establish that the model reasons well or matches the strongest contemporary models.

A **frontier model** is different from all three. It is not an architectural family, a training method, or an interface category. It is a comparative classification.

| Term | What it primarily describes |
|---|---|
| Large language model | The model’s principal predictive and representational domain |
| Foundation model | Broad training and reuse across tasks |
| Large multimodal model | The modalities the model can process or generate |
| Frontier model | Its current position relative to other broadly capable models |

None of these terms has a perfectly fixed industry boundary. Their purposes nevertheless differ clearly enough to prevent the most important confusion. A contemporary model may be an LLM, a foundation model, a large multimodal model, and a frontier model at the same time. Years later, it may remain the first three while no longer satisfying the fourth.

> **Foundation is a model category. Frontier is a temporary comparative status.**

This distinction also prevents *frontier model* from becoming tied to today’s dominant architecture. Future frontier models may differ substantially from current Transformer-based language and multimodal models. What makes them frontier will still be their position near the leading edge of broad capability, not membership in one architectural lineage.


### 2. A Moving Frontier

A model does not need to become worse to leave the frontier. Its architecture, learned state, and measured capabilities may remain unchanged while stronger competitors appear.

Several models may occupy the frontier simultaneously. One may be stronger in software engineering, another in scientific reasoning, while another may achieve similar broad capability using fewer resources. The frontier is therefore normally a leading group rather than a single universal winner.

A narrow specialist can exceed every general model in one domain without becoming an unqualified frontier model. It is more accurate to call it a specialist or domain frontier model: frontier in coding, biology, robotics, or another declared field.

> **Frontier is a position in a changing comparison, not a permanent property of a model.**


### 3. Compute Thresholds: Real but Not Definitive

Training compute is often used as a proxy for the frontier because it can be estimated during development, before every capability of the resulting model is known. It is commonly expressed as a count of floating-point operations.

Compute thresholds are useful for governance because they are comparatively administrable and inspectable. They can trigger evaluation, reporting, or safety obligations without requiring regulators to wait until every emerging capability has been measured. They are not universal scientific definitions of frontier capability.

As of July 2026, the EU AI Act uses a cumulative training-compute threshold of $10^{25}$ floating-point operations for the rebuttable presumption that a general-purpose AI model presents systemic risk. Crossing that threshold has legal consequences: the provider must notify the Commission and, unless the classification is successfully contested, becomes subject to additional model-evaluation, systemic-risk management, incident-reporting, and cybersecurity obligations. The Commission may update the threshold as the state of the art changes and may designate models below it when their capabilities or impact are equivalent to those of the most advanced models. ([European Commission guidance](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-general-purpose-ai-providers))

California’s enacted Transparency in Frontier Artificial Intelligence Act uses a different boundary. It defines a frontier model for that law as a foundation model trained using more than $10^{26}$ integer or floating-point operations. The count includes the original training run and subsequent fine-tuning, reinforcement learning, or other material modifications applied by the developer. Governor Gavin Newsom signed SB 53 on 29 September 2025, and the Department of Technology must assess the statutory definitions by 1 January 2027 and annually thereafter. ([SB 53 statutory text](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB53); [signing announcement](https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/))

The existence of several thresholds reveals their proper role. They are legally operative boundaries created for particular purposes, but they do not settle whether the resulting model belongs to the capability frontier. A model may be captured by a legal threshold while already sitting below the capability frontier, and another may approach the capability frontier without crossing an applicable threshold.

Training compute and capability remain different quantities. Better data, architectures, objectives, optimisation, post-training, and inference-time computation can all change how much capability is obtained from a given training budget. A more efficient model may approach the capability frontier without crossing an applicable compute threshold. An expensive training run may fail to produce a leading model.

> **Compute thresholds can determine when obligations begin. They do not by themselves determine which models lead in capability.**


### 4. The Guide’s Definition

This guide uses the following working definition:

> **A frontier model is a broadly capable model that, at a stated time and under declared evaluation conditions appropriate to the evaluated object, clears declared minimum competence across several materially distinct capability areas, remains sufficiently close to the contemporary capability envelope, and belongs to the uncertainty-qualified leading group.**

The opening definition states the concept. In the refined definition, the breadth floor makes *broadly capable* operational, while proximity and leading-group membership make *leading* operational. These conditions make the simple definition’s implicit comparison logic explicit.

A frontier classification must therefore fix the following items before interpreting the results:

| Required declaration | Why it matters |
|---|---|
| **Date or evaluation interval** | Frontier status changes as the comparison changes |
| **Eligible objects** | Model specifications, served targets, systems, and products are not interchangeable |
| **Capability groups and breadth floors** | One exceptional narrow result cannot establish broad capability |
| **Proximity rule** | The comparison must state what counts as sufficiently close to the capability envelope |
| **Resource mode** | Common-resource and capability–resource comparisons answer different questions |
| **Evaluation protocol** | Prompting, attempts, tools, effort, grading, and execution affect the measured result |
| **Uncertainty treatment** | Small numerical differences may not establish different frontier status |

Without these declarations, the definition supplies a classification schema, not a completed classification.

#### Breadth qualification

Broad capability is a threshold requirement, not merely one more dimension in the final comparison.

A candidate should first clear declared minimum levels across several materially distinct capability groups. Depending on the purpose and period, these may cover general reasoning, knowledge, mathematics, scientific problem-solving, coding, multimodal understanding, communication, or sustained task completion. The groups and floors should be chosen and declared before the results are examined, so that the qualification rule cannot be adjusted to favour a preferred model.

The capability groups and thresholds need not remain fixed forever. What must remain is the requirement for breadth. A model with one exceptional narrow capability, or one unusual advantage in cost or latency, does not qualify as an unqualified frontier model if it remains materially weak across the core capability groups.

Clearing the breadth floor is necessary but not sufficient. A candidate must also remain close to the contemporary capability envelope: the best currently evidenced broad capability profiles under the declared comparison. This does not require matching the best result on every dimension. Different models may remain frontier through different leading profiles, but a broadly competent second-tier model should not qualify merely because one isolated advantage prevents strict domination. The declared protocol must therefore specify the proximity and practical-equivalence margins before results are examined.

#### Time and evaluation conditions

Every frontier claim requires a date or evaluation interval. A claim made in July 2026 should not silently inherit a comparison performed in January.

The time qualifier also matters when a public name remains unchanged. A provider may update the learned model, inference policy, routing, context handling, or serving configuration while preserving the same API or product label.

Observed capability also depends on how the target is evaluated. The relevant conditions include the prompt and supplied context, the inference-effort setting, the number of independent attempts, access to retrieval or tools, and any verification or execution loop. The evaluation protocol-how tasks are prompted, parsed, judged, and scored-is part of those conditions.

The conditions must be appropriate to the claimed object. A model-level claim should isolate the model under a declared invocation protocol. If retrieval, tools, external verification, repeated calls, or hidden routing materially contribute, the evaluated object is a served configuration or model system and should be named accordingly.

A comparison does not need one universal configuration, but it must disclose the configuration it uses.

#### Capability and resources

There are two legitimate but different ways to compare breadth- and proximity-qualified models.

In a **common-resource comparison**, models operate under the same or bounded conditions. The question is which models provide the strongest broad capability when the allowed context, attempts, tools, time, or inference budget are held comparable.

In a **capability–resource comparison**, capability and resource use are evaluated together. A model slightly below the peak on capability may remain on this frontier because it reaches nearly the same performance with substantially less computation, latency, or cost.

Both comparisons are legitimate, but they answer different questions. The first asks which models are most capable under comparable conditions. The second asks which models preserve leading capability while using fewer resources.

The second comparison must therefore be labelled. A model that is far weaker does not become an unqualified frontier model merely because it is cheap or fast. It may be efficient, near frontier, or frontier on an explicitly defined capability–resource curve.

The resource must also belong to the evaluated object. Inference computation under a declared execution protocol can belong to a model-level comparison. Provider price, queueing delay, and observed API latency usually describe the service. Openness and public availability normally define which models are eligible for comparison rather than how capable the models are.

#### The leading group

Within the breadth- and proximity-qualified set, Model $B$ clearly surpasses Model $A$ when the evidence shows that $B$ is not meaningfully worse across the declared dimensions and is meaningfully better on at least one. When neither model clearly surpasses the other, both may remain in the leading group.

For example, one model may be stronger in scientific reasoning while another is stronger in software engineering, with neither showing a material disadvantage across the remaining capability groups. Under a broad multi-dimensional comparison, both may remain frontier.

A different result follows if one model is slightly weaker across most capabilities but requires a fraction of the inference computation. It might remain on an explicitly declared capability–resource frontier, but that does not automatically establish equal peak capability.

This is why one composite score cannot serve as the definition. Composite indices are useful summaries, but their capability selection and weighting choices are part of the evaluation convention.

#### Uncertainty

Benchmark scores are estimates rather than exact properties. They depend on task selection, stochastic generation, prompt sensitivity, scoring methods, implementation details, and the conditions under which a target is served.

A tiny numerical lead should not automatically become a categorical claim of technical leadership. The comparison should consider practical significance and uncertainty.

Two terms should remain separate. **Frontier status unresolved** means that the uncertainty in the available evidence permits both frontier and non-frontier classifications. **Near frontier** means that the model is confidently outside the leading group but remains close under a declared proximity rule.

A comparison is operational only when these rules are declared before the results are inspected. The main principle is:

> **Broad capability admits a model to consideration; proximity to the contemporary envelope and uncertainty-qualified leadership determine frontier status.**


### 5. Frontier Snapshot - 25 July 2026

> **Illustrative benchmark sample of API-served configurations - not the guide’s frontier classification.**

A dated list can make the argument concrete, but there is no official global registry of frontier models. The table below shows how one explicit benchmark rule selects a dated sample of evaluated configurations-and why that result depends on the metric, threshold, harness, eligibility rule, and cutoff date.

For illustration, use the following rule:

> For every organisation with at least one publicly evaluated configuration scoring **50 or higher** on the Artificial Analysis Intelligence Index v4.1, select its highest-scoring configuration.

Selecting one configuration per organisation is only a presentation choice that keeps the illustration compact. It is not a rule of frontier membership and does not imply that an organisation can have only one frontier model.

Artificial Analysis combines nine evaluations across agentic work, coding, scientific reasoning, knowledge, and general reasoning. The index is text-only and English-language; visual, audio, and multilingual evaluations are reported separately. Its Agents category contributes 34% of the index, and constituent evaluations include tool use, knowledge retrieval, terminal interaction, and code execution. The scores therefore describe API-evaluated configurations under Artificial Analysis’s protocol, not context-free measurements of abstract model specifications or a pure single-invocation model frontier. ([Artificial Analysis methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking))

Applying the rule to results available on **25 July 2026** produces this illustrative benchmark sample:

| Organisation | Evaluated configuration | Artificial Analysis Intelligence Index score |
|---|---|---:|
| Anthropic | [Claude Opus 5 - max effort](https://artificialanalysis.ai/models/claude-opus-5) | 61 |
| OpenAI | [GPT-5.6 Sol - max effort](https://artificialanalysis.ai/models/gpt-5-6-sol/) | 59 |
| Moonshot AI | [Kimi K3](https://artificialanalysis.ai/models/kimi-k3) | 57 |
| SpaceXAI | [Grok 4.5 - high effort](https://artificialanalysis.ai/models/grok-4-5) | 54 |
| Z AI | [GLM-5.2 - max effort](https://artificialanalysis.ai/models/glm-5-2) | 51 |
| Meta | [Muse Spark 1.1 - xhigh effort](https://artificialanalysis.ai/models/muse-spark-1-1/) | 51 |
| Google DeepMind | [Gemini 3.6 Flash - high effort](https://artificialanalysis.ai/models/gemini-3-6-flash) | 50 |

The effort labels identify inference-effort configurations reported by Artificial Analysis. The table shows point estimates under one protocol; it does not display uncertainty bands and is not the guide’s uncertainty-qualified leading group. Google introduced Gemini 3.6 Flash on 21 July 2026. ([Google DeepMind announcement](https://deepmind.google/blog/introducing-gemini-36-flash-35-flash-lite-and-35-flash-cyber/))

This sample is **not the definitive list of frontier models** and is not the guide’s formal breadth or leadership test. A different comparison might focus on peak model capability under a common budget, the open-weight leading set, multimodal capability, a capability–resource frontier, or safety-relevant capabilities. Those are different questions and can produce a different cohort.

> **A frontier list requires a date, a comparison rule, an evaluated object, and a declared scope.**

Applying the full checklist to this sample produces an intentionally incomplete result:

| Frontier test | What this sample establishes |
|---|---|
| **Date and eligible targets** | Publicly evaluated API-served configurations available under the stated cutoff |
| **Breadth** | Partial text-domain breadth through one composite index, not the guide’s full capability grouping |
| **Proximity and leading group** | Point estimates under one weighting convention, without uncertainty-qualified equivalence margins |
| **Resource mode** | Heterogeneous reported effort configurations rather than one common complete budget |
| **Evaluated object** | Served configurations under the Artificial Analysis harness, not isolated model specifications |

The correct conclusion is therefore **frontier status unresolved from this index alone**. The table illustrates a comparison rule and a set of strong served configurations; it does not complete the guide’s breadth, proximity, resource, object-attribution, and uncertainty tests.

**Publication note:** Every model name, organisation, configuration, score, release date, availability claim, and supporting source in this snapshot must be verified and updated on the day the guide is published. The chapter should not be published with an unverified value.


### 6. Which Object Is Frontier?

The phrase *frontier model* is often applied to several related objects. For the main argument, four levels are sufficient: the model, the service through which it is accessed, the larger model system, and the final product.

#### The model

The model is the trained computational specification that supplies the core capability. It includes its persistent learned state and the fixed internal computation that determines how that state is used during a canonical invocation.

A model may contain many neural and algorithmic components. A multimodal model can combine encoders, connectors, routers, experts, memory mechanisms, and decoders while remaining one integrated model. The relevant question is not whether every component is learned or packaged in one file. It is whether the component belongs to the declared model specification, participates in its canonical computation, is activated under its internal control, and is not independently selected or governed by the surrounding runtime.

Fixed internal computation does not mean deterministic output. Sampling, internal search, recurrence, or dynamic routing may occur within one invocation when they are governed by the declared model specification and inference settings.

The boundary therefore does not follow packaging. One model may run across many machines, while one software package may coordinate several independently governed models.

For the guide’s comparative and attribution purposes, a post-training change that materially alters persistent learned state creates a new model version even when a provider or legal framework preserves the same public identity. Materiality means that the change can affect evaluated capability or the governance status relevant to the claim. Precise frontier claims should identify the evaluated version when that identity is available.

#### The service

A deployable artifact is an executable implementation of a model. It may be quantised, compiled, sharded, or adapted to particular hardware. A service exposes one or more such artifacts and adds serving conditions such as routing, inference settings, filtering, availability, and rate limits.

The same public API name may point to different underlying versions or inference policies over time. When the backend is mutable or unknown, the evaluated object is a dated API-served target rather than a presumed fixed model specification.

Claims about provider price, observed latency, availability, or service reliability normally belong to this level.

A service and a model system are not always mutually exclusive levels. **Service** describes the access and serving envelope; **model system** describes the semantic computation and control graph. One served target may expose a single invocation, or it may expose retrieval, several model calls, routing, and verification-in which case it is both a service and a model system viewed from different questions.

#### The model system

A model system adds external information or control around one or more invocations. Retrieval can supply current or private evidence. Persistent memory can preserve information across interactions. Repeated sampling, external verification, and tools can improve reliability or enable actions that one raw model output cannot perform.

Attribution is often shared rather than all-or-nothing. When an answer depends on a retrieved document, the system supplied the evidence, while the model may still have supplied the interpretation and synthesis. If generated code succeeds only after execution, testing, and repair, the final achievement belongs to the combined loop.

A separately governed learned verifier is still a system component. Being learned does not make it part of the evaluated model.

#### The product

The product is the complete user-facing application. It combines the model and surrounding system with interface, workflow, permissions, domain information, and operational constraints.

A frontier model can support a disappointing product. A model below the general frontier can support an excellent product when combined with strong evidence, verification, and workflow design. Product quality and model capability are connected, but neither can be inferred directly from the other.

The purpose of separating these objects is not to diminish the model’s contribution. It is to identify what actually produced the observed behaviour.


### 7. One Invocation or a Scaffolded Result?

One model invocation is one execution of the declared model specification that produces one candidate trajectory. It may contain substantial internal computation.

Internal reasoning, recurrence, or search performed within that invocation remains part of the invocation under the declared inference setting. A reasoning model that generates a long internal trajectory has not necessarily been called many times.

External scaffolding is different. A runtime may launch several independent model calls, retrieve new evidence, execute tools, test outputs, or use a separately governed verifier to select the final result. These additions create multi-invocation or system-level performance.

Several independent samples remain several invocations even when they are executed in one hardware batch. Likewise, one API request is not necessarily one invocation. A service may route among models, invoke fallbacks, launch subagents, or aggregate several candidates while presenting one request and one response.

Scaffolding is not a defect. It is often the correct way to build a reliable system. Concealing it makes capability attribution and comparison misleading.


### 8. How to Read a Frontier Claim

A frontier claim should be read by reversing the definition in Section 4: identify the date and eligible targets, the breadth and leadership conditions, the evaluation protocol and resource mode, and the uncertainty treatment. Then determine which object was measured and whether the result came from one invocation or a scaffolded process. A public-API benchmark, an open-weight comparison under local inference, a tool-assisted agentic evaluation, and a peak-capability comparison answer different questions even when they use the same model names.

A serious claim can therefore be read as:

> **Under these conditions, among these eligible targets, and with this evidence, the evaluated object belongs to the contemporary leading group.**


### 9. What Frontier Does Not Mean

Frontier does not mean newest, largest, most expensive, or best on every task. It does not mean public, open-weight, autonomous, reliable, truthful, or safe. These properties may matter greatly, but they answer different questions.

Capability leadership and safety must remain separate judgments. A model can become more capable while retaining old failure modes or introducing new ones. The word *frontier* should never substitute for a safety, reliability, or deployment assessment.


### 10. Key Takeaways

**Frontier is a status, not a model type.** LLM, foundation model, and large multimodal model describe kinds or properties of models; *frontier* describes a temporary comparative position.

**Frontier requires breadth, proximity, and scoped leadership.** The comparison must state its date, eligible set, evaluation conditions, resource mode, evaluated object, and uncertainty. One benchmark or one resource advantage cannot define the frontier by itself.

**Observed performance must be attributed to the correct object.** A model, served configuration, model system, and product are different, and additional invocations, retrieval, tools, routing, and verification can materially change the result.

Defining the object and locating the frontier still leaves the deeper question unanswered:

> **Why does training for prediction produce such broad and transferable capability?**


## Chapter VII.2: Why Frontier Models Are Intelligent

### 1. Introduction

Parts I through VI explain the mechanisms required for this chapter. Predictive training changes parameters. Representations preserve reusable structure. A fixed checkpoint conditions its computation on the current context. Additional inference and runtime components can extend what the deployed system can do.

Those mechanisms explain how frontier models are constructed and operated. They do not fully explain why one trained model can transfer capability across domains, adapt rapidly to tasks specified in context, and produce useful responses to problems not encountered in exactly the same form during training.

The guide treats intelligence operationally as useful behaviour under uncertainty. This chapter explains model-level capabilities that can support such behaviour. A complete system-level account additionally requires goals, selection, execution, feedback, permissions, tools, and runtime constraints.

The account explains the **form of broad transferable capability** that predictive training may produce. It does not explain the separate comparative fact that one model currently qualifies as frontier; breadth, scale, data, optimisation, post-training, inference conditions, and the declared comparison determine that status.

No settled theory completely explains frontier-model intelligence. A leading current integrated account combines three explanatory candidates:

1. **Predictive-State and Partial Generative-Process Modelling**
2. **Context-Conditioned Task Inference and Computation Configuration**
3. **Learned Procedures, Compositional Execution, and Residual Computation**

Listed without further argument, these candidates risk becoming a generic decomposition:

```text
represent the situation
=> determine what to do
=> do it
```

That description applies to many ordinary computational systems.

Consider debugging a program. Useful behaviour requires preserving variables and control flow, inferring that the task is diagnosis rather than continuation, and applying reusable transformations such as hypothesis generation, testing, and repair. A designed pipeline could assign those functions to fixed modules. The distinctive hypothesis here is that predictive training can make their internal representations and transformations mutually usable without supplying that task-level interface in advance.

What distinguishes frontier models is not merely that these three functions appear. It is how predictive training can acquire them together, how later post-training can reshape their accessibility and control, and how one context can recruit them without a fixed task-level interface among them.

The underlying learning principle is not unique to frontier scale. Smaller end-to-end trained systems can also acquire co-adapted representations and transformations. Scale, data diversity, optimisation, architecture, and post-training help determine how broad, reusable, and context-accessible the resulting capabilities become. This chapter primarily explains the **form** of the capability; earlier and later Parts help explain its **extent** and system-level usefulness.

The chapter’s central claim is comparative:

> **Predictive training across heterogeneous sequences can favour mutually usable task-relevant state, context-sensitive computation configuration, and reusable procedural capability. This integrated account is preferred over an account dominated by local heuristics only where structural transfer survives surface change, context-induced configuration persists, and intermediate state is causally load-bearing. Collapse under recombination, close tracking of surface similarity, or removable intermediate computation would shift the balance toward the rival.**

This is a substantive explanatory hypothesis, not a demonstrated unified theory. It states both what would support the account and what would weaken it.

### 2. Short Answer

A leading explanation of broad model capability is that predictive training develops three mutually usable functions together.

The first is internal state that preserves distinctions needed to predict what follows. The second is sensitivity to context as evidence about which task, goal, and computation currently apply. The third is reusable procedural capability that can transform represented states towards useful results.

These capabilities are not guaranteed to occupy independent modules. Their representations and uses can co-adapt under shared optimisation. At inference, one context jointly influences what the model represents, what it takes the task to be, and which transformations become active.

A familiar problem may trigger a strong direct response. A less familiar problem may require several learned transformations to be rebound or combined. Harder cases may benefit from intermediate generated state and sequential revision within a checkpoint trajectory. They may also benefit from system-level verification, tools, branching search, or externally managed budget allocation.

Broad intelligent behaviour becomes possible when learned structure transfers to the current problem and the surrounding system turns model output into useful action under constraints. Brittleness can arise when surface cues, task interpretation, procedural activation, finite computation, decoding path dependence, or runtime design produce errors that the system cannot isolate or correct.

A serious alternative remains possible: much apparent intelligence may arise from a very broad collection of local heuristics and interpolation among training-supported patterns. The three-candidate account is favoured only where structural transfer and causal evidence show that performance depends on reusable internal organisation rather than surface-sensitive completion alone.

### 3. Why One Objective Rewards Three Co-Adapted Functions

Three properties of the training distribution can be stated without assuming what the model ultimately learns.

First, many sequences are produced by processes whose relevant state is not fully visible in the current tokens. Program traces depend on changing variables and control flow. Proofs depend on assumptions and derived claims. Conversations depend on entities, intentions, and commitments that persist across turns.

Second, sequences vary in local task and convention. Instructions, demonstrations, formatting, definitions, and earlier turns change which continuation is appropriate. The same content can call for translation, criticism, classification, execution, or revision.

Third, sequences contain transformation traces. Code, derivations, worked examples, plans, corrections, and explanations display recurring ways of moving from one state to another.

These are observable properties of the data.

Predicting well across such a distribution can therefore reward three functions:

* preservation of relevant situational state;
* inference of the local task or rule;
* approximation of transformations that connect states.

This argument establishes available optimisation pressure. It does not establish that optimisation must realise deep transferable structure. Local heuristics, memorisation, and shallow correlations may reduce loss more cheaply in many regions of the distribution. The central scientific question is when capacity, coverage, and optimisation pressure make reusable structure more profitable than accumulating local solutions.

Nor does the three-function requirement by itself distinguish frontier models from other trained systems. Three separately designed subsystems could perform the same functions.

The stronger point is that predictive training does not provide a fixed task-level separation among them.

#### No separate training signal

A token-level error does not arrive labelled as:

```text
state-estimation error
task-inference error
procedure-execution error
```

The same prediction can depend on all three. Gradients therefore reward their joint contribution without specifying how responsibility should be divided.

#### No separate input channel

A designed system might receive the task as an explicit argument:

$$
f(\text{task},\text{input}).
\tag{eq VII.2.1}
$$

A language model usually receives one sequence. It must infer from that sequence which tokens describe the situation, which specify the goal, which establish a convention, and which provide examples of the required transformation.

There is no guaranteed point at which the model possesses a neutral representation of the situation before interpreting what task applies. Task and situation can constrain each other from the beginning.

#### No fixed representational contract

A modular system may be designed around an interface fixed in advance. One component produces a state in an agreed format. Another component consumes it.

In a frontier model, the relevant internal formats are themselves learned. Representations are shaped partly by which transformations can use them. Transformations are shaped partly by which representations training makes available.

The interface between these functions is therefore not simply absent. It is partly **endogenous**.

A representational format is useful only when some learned transformation can exploit it. A transformation is useful only when available representations supply distinctions it can consume. Because both are updated by overlapping training signals, optimisation can jointly select the format and the consumer.

This is the positive content of co-adaptation:

```text
shared optimisation pressure
=> representations selected partly for usability
=> transformations selected partly for compatibility
=> pressure for mutually usable internal organisation
```

Shared optimisation does not guarantee productive integration. It can also produce shortcuts, interference, unstable routing, or partial specialisation. Later post-training may materially reshape task interpretation, refusal, verification tendencies, stopping, and capability accessibility. The defensible claim is that joint training creates pressure for mutual usability rather than merely forcing several unrelated capabilities to share storage.

This co-adaptation does not prevent internal specialisation. Attention patterns, features, circuits, experts, adapters, or architectural routing may become partly specialised. The narrower claim is:

> **The training process provides no guaranteed task-level interface that cleanly separates situation representation, task configuration, and procedural execution. Any useful division of labour and coordination among them must be learned or supplied by the surrounding system.**

The three candidates are therefore analytical views of one learned process, not commitments to three architectural modules.

| Candidate                         | Explanatory question                                     |
| --------------------------------- | -------------------------------------------------------- |
| Predictive state                  | What distinctions must the model preserve?               |
| Context-conditioned configuration | What task and computation does the context call for?     |
| Procedural capability             | What work transforms the current state towards a result? |

Their boundaries are explanatory rather than necessarily architectural. Section 5 shows how one repeated Transformer computation can realise all three views without assigning any view to one component.

The local-heuristics rival already applies at this stage. The same loss and data can reward broad coverage of local patterns instead of deeper reusable organisation. Sections 2 through 4 identify what stronger structure would amount to; Section 7 asks how it can be distinguished from the rival.

This is what Chapter Why adds to the earlier Parts. Those Parts explain prediction, representation, context conditioning, inference-time computation, and runtime augmentation. This chapter asks why those mechanisms can combine into broad capability, where the integration claim is strongest, and what observations would show that the apparent integration is mostly a projection of local interpolation.

### 4. Predictive-State and Partial Generative-Process Modelling

#### The explanation

Observable sequences are often generated by processes whose relevant state is not fully visible.

A program trace depends on changing variables and control flow. A game record depends on a changing board state. A proof depends on assumptions and derived implications. A conversation depends on entities, goals, and commitments that persist across turns.

The model normally receives no direct labels for these underlying states. It receives pressure to predict what follows.

When many future observations depend on a shared hidden condition, preserving information about that condition can improve prediction across positions and examples.

Let the observed history be $x_{\leq t}$, and let

$$
s_t=f_\theta(x_{\leq t})
\tag{eq VII.2.2}
$$

denote the task-relevant internal state available after that history. This notation does not require one privileged vector. Depending on the architecture and question, the relevant state may be distributed across current activations, retained key–value state, generated tokens, or several internal locations.

Predictive sufficiency is not absolute. It is relative to a task distribution $\mathcal D$, prediction horizon $H$, acceptable error $\epsilon$, and declared predictive loss or divergence $\ell$.

For a suitable readout $q_\theta$ from $s_t$, an $\epsilon$-sufficiency condition can be written conceptually as:

$$
\mathbb E_{x_{\leq t}\sim\mathcal D}
\left[
\ell\!\left(
 p_{\mathcal D}(x_{t+1:t+H}\mid x_{\leq t}),
 q_\theta(x_{t+1:t+H}\mid s_t)
\right)
\right]
\leq \epsilon.
\tag{eq VII.2.3}
$$

The internal state need not preserve the complete history. It needs to preserve enough information for the relevant predictions within the declared scope.

This relativity matters.

A state may be sufficient for predicting the next few tokens but inadequate for a longer dependency. It may preserve the distinctions needed for one task while discarding information required for another. A large collection of local regularities may be sufficient over a narrow distribution or short horizon without supporting transfer under deeper structural change.

Candidate 1 becomes evidentially interesting only when sufficiency survives a demanding regime: meaningful surface variation, longer dependencies, altered bindings, or structural recombination that moves beyond familiar neighbourhoods.

Predictive sufficiency also does not establish recovery of the true hidden state or causal process.

A shallow correlation may support prediction. Several incompatible representations may make similar predictions. A large model may compensate for shallow structure through broad coverage of local patterns.

The defensible claim is narrower:

> **Predictive training can induce partial, task-relevant representations of conditional structure produced by the generating process. This does not imply recovery of true causal variables, intervention-faithful dynamics, or a complete world simulator.**

Such representations may preserve entities, relations, constraints, state transitions, or likely consequences. They may be approximate, distributed, locally inconsistent, context-sensitive, and mixed with shortcuts.

Consider a program in which variables are renamed while the assignment structure is preserved. A model relying only on memorised names should fail. A model preserving current values and transition relations can transfer across the renaming.

The useful object is not the literal surface sequence. It is the task-relevant relation beneath it.

This principle can support abstraction. When many surface forms share one predictive relation, preserving that relation can reduce error across all of them. It can support consequence estimation when the state preserves possible transitions. It can support later computation when entities, values, and constraints remain stable enough to be transformed.

A useful representation is also shaped by the model’s procedural capability. Preserving a distinction has little value if no learned transformation can operate on it. Representation and use therefore co-adapt.

#### Responsibility and limits

Candidate 1 explains how prediction over visible sequences can reward task-relevant internal state that later computation can use. Its strongest evidence is not mere decodability, but stability under irrelevant surface change, transfer across related structures, persistence over a non-trivial horizon, and structured causal effects when the alleged state is intervened on.

The main rival is broad shallow coverage. Candidate 1 is weakened when surface similarity explains performance, controlled structural changes break it, or intervention on the alleged state has no organised downstream effect. It supplies represented state; it does not determine the task or transform that state into an answer.

### 5. Context-Conditioned Task Inference and Computation Configuration

#### The explanation

The same represented object can support many different computations.

A paragraph can be translated, summarised, criticised, classified, or used as evidence. A program can be executed, explained, debugged, tested, or rewritten.

Representing the object does not determine what should be done with it.

The current context supplies evidence about:

* the task;
* the goal;
* the local rule;
* the relevant constraints;
* the expected output;
* and the applicable form of computation.

A simplified latent-task account writes:

$$
p(x_t\mid x_{<t})
=
\mathbb E_{z\sim p(z\mid x_{<t})}
\left[
 p(x_t\mid x_{<t},z)
\right],
\tag{eq VII.2.4}
$$

where $z$ is an explanatory latent variable for a possible task, convention, goal, or local rule.

This notation does not commit the architecture to one explicit task variable, a discrete support, an exact Bayesian posterior, or a once-and-for-all selection. The relevant configuration may be distributed, continuous, overlapping, and unstable.

The candidate covers four analytical roles. They are behaviourally useful distinctions, not established separate mechanisms. One distributed change in model state may implement several at once.

#### Task inference

The model must infer what is being requested.

```text
Find the error in this argument.
```

The content supplies the argument. The instruction determines that the relevant operation is criticism rather than summary or continuation.

Task inference does not guarantee competence. A model can recognise the request while lacking a reliable way to fulfil it.

#### Capability addressing

The context may make relevant a capability already acquired during training.

```text
Translate this paragraph into French.
```

The task is locally specified, but the translation capability must already exist in the parameters.

Context does not create the capability. It addresses, constrains, and combines what training has made available. This role therefore marks the relation between Candidate 2 and Candidate 3 as much as it marks a separate operation.

#### Continuous configuration

Configuration need not be a discrete choice.

```text
Summarise this passage, but preserve the author's uncertainty.
```

The instruction adjusts several aspects of the computation:

* degree of compression;
* treatment of hedging;
* tolerance for omitted detail;
* style of the output.

Small changes in wording may shift these settings continuously. An ambiguous prompt may produce a hybrid response rather than a clean selection between two tasks.

“Configuration” therefore makes a stronger claim than “context changes activations.” A configuration is persistent when its causal influence extends across a family of later predictions rather than merely changing the immediate next-token distribution.

Operational evidence would require that the configuration survive irrelevant intervening material, remain stable across paraphrase, and causally alter later computation while leaving the underlying content substantially intact.

#### Temporary construction

The strongest form of context adaptation occurs when the context specifies a mapping that did not exist as one fixed capability before the prompt.

```text
dax 2 => 5
dax 4 => 9
dax 7 => ?
```

Here `dax` does not name a predefined operation. The demonstrations provide evidence for a local relation. The model must construct or approximate a temporary predictor from the examples.

Temporary construction is more discriminating than simple capability addressing. If the model merely activates a familiar mapping, the context selects something already present. If it constructs a new local mapping, the context helps determine the computation itself.

Behaviour alone cannot always distinguish construction from recognition of a familiar training pattern. A seemingly new relation may resemble many examples encountered during training.

The stronger claim requires transfer beyond the demonstrated range, resilience to irrelevant formatting changes, systematic response when the underlying mapping changes, and causal evidence that a context-induced configuration persists through later predictions.

#### Why training can produce this capability

Across a heterogeneous training distribution, the correct continuation often depends on identifying a local convention:

```text
different contexts imply different valid continuations
=> prediction depends on context-sensitive task interpretation
=> optimisation can reward persistent context-induced configuration
=> one fixed checkpoint can implement many effective conditional functions
```

This is meta-learning in a functional sense. Training across sequences can produce temporary adaptation inside a new sequence without requiring a parameter update.

Predictive pretraining may supply much of the broad substrate. Post-training can materially reshape instruction interpretation, refusal, output conventions, verification tendencies, stopping, and which capabilities are easy to address.

The implementation may differ across tasks. Instruction following, demonstration-based induction, format adaptation, analogy, and retrieval-like activation need not all use one universal mechanism.

#### Responsibility and limits

Candidate 2 explains how one fixed checkpoint can alter its effective computation in response to instructions, demonstrations, and conversational context. It becomes more than “context affects output” only when the induced task or control configuration persists, survives paraphrase and irrelevant intervening material, and causally changes a family of later predictions while preserving the underlying content.

It is weakened when adaptation follows surface form, collapses under label permutation or example reordering, or fails to extrapolate beyond demonstrations. It depends on Candidate 1 for represented content and Candidate 3 for transformations that training has made available.

### 6. Learned Procedures, Compositional Execution, and Residual Computation

#### The explanation

Representing the situation and configuring the task do not by themselves produce an answer. The model must transform the current task-relevant state towards a result.

Training sequences contain recurring transformations. Code contains assignments, branches, tests, and function composition. Mathematical solutions contain substitutions, comparisons, derivations, and checks. Explanations contain decompositions, dependencies, revisions, and evaluations.

Predictive training can make some of this recurring work reusable.

“Procedural capability” means a learned, approximately reusable capacity to transform task-relevant state towards a result. It does not imply a clean symbolic library, a stable callable routine, or a central executive.

The acquisition principle is **computational amortisation**:

$$
\text{current problem-solving work}
\approx
\text{amortised capability acquired through training}
+
\text{residual instance-specific computation}.
\tag{eq VII.2.5}
$$

This is a conceptual decomposition, not an exact identity. It separates what training has compiled into reusable parameterised dispositions from what must still be worked out on the present instance.

#### Amortised procedural capability

Training can make future inference begin with useful representations, transformations, proposal tendencies, and evaluative biases rather than reconstructing everything from the beginning.

Three distinctions are sufficient for the current explanation.

| Procedural capability                        | Contribution                                                                                                      |
| -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Direct mappings and strong heuristics        | Produce a likely answer or next step with little residual work                                                    |
| Reusable state transformations               | Compare, substitute, track variables, apply relations, and preserve constraints approximately across contexts    |
| Proposal, evaluation, and control tendencies | Bias candidate generation, critique, effort allocation, continuation, revision, or stopping                      |

These are analytical categories, not guaranteed modules. “Control” means distributed probabilistic tendencies unless stronger mechanistic evidence establishes an internal controller.

These capabilities may be implemented through overlapping attention patterns, feed-forward transformations, residual-stream state, cached state, or generated tokens. Their reuse may be context-sensitive, superposed, and brittle under distribution shift.

A measurable signature of amortisation is reduced inference cost at fixed performance under controlled conditions. “Inference cost” may refer to generated tokens, forward passes, FLOPs, samples, latency, tool calls, or managed search budget. The comparison must hold fixed the task and difficulty distribution, success criterion, output requirements, decoding policy, inference controller, tool environment, and external information.

Even then, lower cost is not sufficient evidence for procedural reuse. Memorisation, contamination, retrieval, distillation, prompt changes, or easier instances can produce the same observation. Stronger evidence requires structural transfer and causal use of reusable transformations.

#### Where amortisation ends

How much work is amortised depends on how closely the current problem matches reusable structure learned during training.

A familiar case may be handled by a direct mapping. A changed surface form may require the same transformation to be rebound to new entities. A genuinely unfamiliar composition may require more instance-specific computation.

The model need not possess a reliable estimate of where this boundary lies. It may respond directly when more work is needed or continue producing steps when a direct response would have been sufficient.

This uncertainty may contribute to poor allocation of inference effort.

The local-heuristics rival explains much of the amortised term naturally. The sharper disagreement concerns the residual term: whether performance on novel problems depends on stateful recombination, temporary construction, and causally effective intermediate computation, or mostly on longer continuation through familiar neighbourhoods.

#### Compositional execution

Composition is not a separate module. It is the condition under which several learned capabilities are recruited together on an instance not memorised as one complete response.

Its minimum requirements are:

* binding values to the correct roles;
* sequencing operations appropriately;
* preserving temporary state;
* carrying constraints across steps;
* reusing transformations under changed names or surface forms.

These functions need not be symbolic. Binding may rely on attention, position, superposed residual-stream features, or generated intermediate state. It is often approximate, depth-limited, sensitive to binding load, and vulnerable to interference.

Novel-looking output is not proof of composition. Interpolation or retrieval of a similar whole can also produce a novel-looking answer.

Stronger evidence comes from controlled structural recombination. Relevant tests include variable renaming, component reordering, unfamiliar nesting, altered bindings, preserved constraints, and comparisons against near-neighbour baselines.

Frontier-model behaviour suggests substantial but approximate composition. Performance often degrades with increased depth, unfamiliar bindings, reordered structure, or small perturbations.

Composition is therefore both an explanatory target and an evidential test of procedural capability.

#### Residual computation, verification, and stopping

When no direct or composed response is sufficiently reliable, additional instance-specific computation may help.

Within one trajectory, a model can generate an intermediate state, use it in subsequent computation, criticise a candidate, revise a plan, or produce another candidate.

This is **sequential residual computation**. It is not automatically formal search.

A more explicit search-and-selection process may require:

* preserved alternatives;
* branch comparison;
* pruning;
* backtracking;
* independent candidate evaluation;
* adaptive budget allocation.

These functions are often supplied partly or entirely by the surrounding runtime.

An unaided model trajectory can propose, revise, and sometimes compare alternatives written into its context. Best-of-$N$, branching search, persistent state across alternatives, executable verification, and tool execution generally require system-level support unless independently shown to occur inside the checkpoint.

The model–system boundary must therefore remain explicit.

Verification-like language is not evidence of an independent verifier. A model may produce critique, confidence language, or correction patterns through the same completion process that generated the candidate. Self-critique may therefore share the original blind spot, and agreement among samples may reinforce a common error.

Additional computation helps only when:

* proposals are sufficiently useful;
* intermediate state remains reliable;
* checks discriminate good candidates from bad ones;
* and stopping occurs at an appropriate point.

Otherwise, additional computation can elaborate an early error.

Stopping may follow a learned completion pattern, an explicit context convention, a generated appearance of completion, or a runtime-imposed budget. Fluent stopping may therefore reflect completion style rather than calibrated confidence or uncertainty.

#### Responsibility and limits

Candidate 3 explains how represented situations and configured tasks become problem-solving behaviour through direct competence, reusable transformations, composition, and residual instance-specific computation. It is strengthened when the same transformations survive controlled structural change and intermediate states causally affect later computation.

It remains the least secure candidate. Apparent procedure can reflect memorisation or interpolation; composition is brittle; self-checking can share the generator’s blind spots; and explicit search control often belongs to the runtime. The candidate is weakened when intermediate computation is removable without structured effects or competence collapses under recombination.

### 7. One Process, Two Timescales

The three candidates are cross-sections of one computation rather than independent stages.

#### One Transformer, Three Functional Views

The candidates describe functional roles, not separate Transformer components. There is no one-to-one mapping in which queries implement task configuration, values implement predictive state, or feed-forward blocks implement procedures.

| Functional view | Mechanisms it draws on non-exclusively |
|---|---|
| Predictive state | Evolving residual-stream representations, information made available through attention, and contextual state |
| Context-conditioned configuration | Context-dependent changes to attention routing, transferred content, and feed-forward activity |
| Procedural capability | Repeated attention, feed-forward transformation, and residual updates across blocks, extended through generated tokens when serial computation is used |

The overlap is the point. Each block operates on a state already shaped by earlier context-sensitive computation:

```text
current state shaped by earlier blocks
=> projections influence attention and routing
=> selected content is transported
=> attention and feed-forward computation update the state
=> residual connections accumulate the updates
=> the next block repeats the process
```

No stage first constructs a neutral situation state and only afterwards selects a task. Situation, task, routing, and transformation constrain one another throughout the computation. Query–key interaction is one local contributor to configuration, not Candidate 2 by itself. Value vectors transport selected content, but Candidate 1 is the distributed evolving state. Feed-forward layers contribute transformations, but Candidate 3 is the repeated routing and transformation of state across the model.

Training jointly shapes what information the state preserves, how attention exposes it, what content projections communicate, and what transformations later blocks perform. This is the Transformer-level meaning of co-adaptation: pressure for mutual usability, not a guarantee of clean integration. The same process can also produce shortcuts, interference, unstable routing, and partial specialisation.

The repeated computation unfolds on two timescales.

#### Within One Forward Pass

Context, content, and position interact through finite depth. Later blocks can refine, suppress, or override earlier computation, but the depth is fixed. The model cannot revisit the problem indefinitely or condition on an intermediate token that has not yet been generated.

Within-pass refinement is therefore bounded block-wise transformation, not open-ended self-critique.

#### Across Generated Tokens

In standard autoregressive decoding with a persistent key–value cache, generation adds serial depth:

```text
current context
=> bounded forward computation
=> generated intermediate state
=> expanded cached context
=> another bounded forward computation
```

The intermediate state may be visible, hidden from the user but available to the model, or expressed as a tool-call token. If an external controller, verifier, or tool performs the decisive computation, the resulting capability belongs to the system rather than the checkpoint alone.

Ordinary cached decoding is path-dependent. Earlier cache entries are not recomputed; a correction is normally appended rather than substituted for the earlier error. Later computation must privilege the correction over the still-available mistake. Generated recurrence adds serial work, but one trajectory does not by itself preserve independent branches, backtrack, or provide independent verification.

#### Reasoning

Open-ended reasoning can recruit task-relevant state, task configuration, learned transformations, and generated intermediate state. A model reasons on an instance to the degree that:

1. it constructs or updates intermediate task-relevant states;
2. later computation causally depends on those states;
3. intervention, removal, or bypass changes the result in a structured way;
4. the dependence reduces uncertainty or constraint violation;
5. the result is not adequately explained by direct retrieval or a compiled response under relevant transfer controls.

> **Reasoning is causally effective instance-specific computation over task-relevant intermediate states whose intervention or bypass changes later computation in a structured way.**

A direct learned response can be intelligent without reasoning. Visible chain-of-thought is not proof of reasoning: a trace may be decorative, incomplete, or unfaithful. The evidential requirement is causal dependence under intervention, ablation, bypass, or controlled transfer-not verbal appearance.

### 8. Whether Breadth and Brittleness Share One Cause

Frontier models can sometimes reuse capability across domains with little explicit task-level routing.

A relation learned through code may contribute to a natural-language problem. A representation developed through explanation may support classification. A transformation acquired in one family of tasks may become addressable through an instruction in another.

The integrated account proposes that this reuse is easier when different capability families share sufficiently abstract representations and transformations. A representation that collapses several surface forms onto one relation can be consumed across tasks without a newly designed task-specific interface.

Architectures may provide routing machinery or specialised experts, but they do not guarantee a task-level separation among the three explanatory functions. Their organisation and compatibility must still be learned or supplied by the system.

The same shared substrate can also limit isolation. A prompt change may alter:

* which aspects of the situation are represented;
* which task interpretation dominates;
* which transformations become active;
* and which stopping or evaluation tendencies are recruited.

Because these changes are not guaranteed to remain within cleanly separated components, a small perturbation can affect several functions at once.

Incomplete isolation is not the only source of brittleness. Section 5 identified bounded within-pass computation and token-path dependence. Distribution shift, sparse coverage, unreliable verification, decoding choices, and runtime design can also cause failure.

The shared-substrate account therefore cannot be supported merely by observing that frontier models are both broad and brittle. It makes a more specific **coupling prediction**:

> **Capability families that depend more strongly on shared representational substrate should exhibit both stronger spontaneous transfer and stronger mutual interference. Interventions that enforce separation should reduce interference, but may also reduce transfer when the shared substrate was causally responsible for both.**

Competing accounts make different predictions. If brittleness is driven mainly by bounded depth, decoding path dependence, or sparse coverage, stronger separation may reduce interference without reducing transfer. If breadth comes mainly from dataset coverage rather than shared abstraction, transfer need not track representational overlap.

This coupling has not been established at frontier scale. It is the discriminating implication that turns the shared-cause proposal from an attractive narrative into a testable hypothesis.

### 9. A Serious Rival: Local Heuristics and Interpolation

The three-candidate account is not the only explanation compatible with broad frontier-model behaviour.

A serious rival is:

> **Frontier models may rely mainly on a very broad collection of local heuristics, surface-sensitive associations, and interpolation among training-supported patterns.**

This rival has its own acquisition story. Predictive optimisation receives immediate loss reductions from local regularities, familiar fragments, and surface correlations. These may be cheaper to acquire than abstract reusable structure. As capacity and data coverage grow, the system can accumulate enough overlapping heuristics that many apparently novel inputs remain near some learned neighbourhood.

On this account:

* apparent state tracking comes from many local predictive regularities;
* apparent task inference comes from prompt-pattern recognition;
* apparent procedure execution comes from completing familiar solution forms;
* apparent composition comes from chaining locally compatible fragments;
* brittleness appears when the input leaves a dense region of training support or when local heuristics conflict.

This account is conservative about internal structure. It explains why surface form matters, why distribution shift causes failure, why verification shares the generator’s blind spots, and why composition often degrades under unfamiliar structures.

The rival also overlaps with the preferred account. Direct mappings and strong heuristics are part of amortised procedural capability. Partial predictive states can themselves be local and shallow. The scientific contrast is therefore not between “pattern matching” and “reasoning” as mutually exclusive substances.

The sharper disagreement concerns residual structural computation:

```text
account dominated by local heuristics
=> performance mainly follows training-supported neighbourhoods

stronger integrated account
=> some performance depends on persistent task configuration,
   structural recombination, and causally used intermediate state
```

Strong transfer across controlled surface changes, correct performance on unfamiliar structural combinations, persistent context-induced control, and causal manipulation of reusable internal states would favour the stronger integrated account.

Collapse under recombination, close tracking of surface similarity, removable intermediate computation, and failure beyond dense training-supported regions would favour the rival.

A frontier model may use partial task-relevant state in one domain, dense local heuristics in another, and a mixture within one problem. The scientific question is:

> **Which behaviours depend on reusable internal organisation, which depend mainly on local interpolation, and how does the balance change across tasks, training regimes, and scales?**

### 10. Evidential Status and Falsification

The evidence for the component claims is stronger than the evidence for the integrated account.

| Evidence level                     | Current status                                                                                                                                    |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Frontier behaviour                 | Strong evidence for broad context sensitivity, task switching, state-tracking behaviour, and gains from some forms of additional inference       |
| Controlled causal evidence         | Meaningful evidence for specific state representations, task-related mechanisms, and narrow reusable transformations                              |
| Frontier mechanistic evidence      | Partial, selective, and often correlational                                                                                                       |
| Cross-scale extrapolation          | Reasonable in some cases, uncertain in others                                                                                                     |
| Integrated three-candidate account | A coherent and testable synthesis, not a demonstrated unified mechanism                                                                           |

Each candidate makes a different discriminating claim.

| Candidate | Evidence that strengthens it | Evidence that weakens it |
|---|---|---|
| **Predictive state** | Transfer across surface variation and longer dependencies, with causal intervention on task-relevant state | Performance follows surface similarity, collapses under structural change, or ignores intervention on the alleged state |
| **Context-conditioned configuration** | A persistent task or control configuration changes later predictions while preserving content | Adaptation collapses under paraphrase, label changes, reordered demonstrations, intervening material, or extrapolation |
| **Procedural capability** | Transformations recombine across changed instances and intermediate states are causally necessary | Intermediate computation is removable or success depends mainly on near-neighbour solution forms |

#### Coordination among the candidates

A discriminating experiment must examine coordination rather than the candidates separately.

In a controlled training setting, situation state, task specification, and transformation structure could be varied independently and recombined in combinations not encountered during training.

The integrated account predicts some systematic transfer across recombinations, together with causal dependence between the representation supplied by one function and the transformation performed by another.

An account dominated by local heuristics predicts sharper degradation when the combination moves beyond training-supported neighbourhoods, even when the abstract relation is preserved.

#### Breadth–interference coupling

A second test should vary representational sharing or routing across capability families.

The shared-substrate hypothesis predicts that greater sharing will sometimes increase both transfer and interference, while enforced separation will reduce both together. Alternative sources of brittleness predict weaker or absent coupling.

At frontier scale, direct causal tests remain difficult. Behavioural tests can constrain the explanations, but they cannot by themselves establish the internal organisation.

### 11. What Remains Unexplained

Four gaps prevent the account from becoming a settled theory.

- **Realisation of deep structure.** Prediction can reward state, configuration, and reusable transformation; it does not guarantee that optimisation will prefer them over dense shortcuts.
- **Computation configuration.** Models adapt to instructions, demonstrations, conventions, and control signals, but no general mechanistic account explains how that configuration is represented and sustained across diverse tasks.
- **Composition and verification under novelty.** Binding, procedural recombination, effort allocation, and internal checking remain brittle when problems leave familiar structures.
- **Integration and scale.** It remains uncertain whether the three candidates describe one broadly shared organisation or many heterogeneous local mechanisms, and how scale, data diversity, post-training, and runtime support change their balance.

These are scientific limits. Stronger language cannot remove them.

### 12. Current Answer

A leading current answer is:

> **Predictive training across sequences containing hidden state, local task variation, and transformation traces can favour mutually usable representations, context-sensitive computation configuration, and reusable procedural capability. The integrated account earns preference over local-heuristics-dominated explanations only where structural transfer survives surface change, context-induced configuration persists, and intermediate state is causally load-bearing. Current evidence supports the component claims more strongly than their global integration.**

This account explains model-level capabilities that can support useful behaviour under uncertainty. A complete system-level account additionally requires goals, selection, execution, feedback, permissions, tools, and runtime constraints.

The three candidates are analytical views, not established architectural divisions. Their component claims are better supported than their integration. Dense local heuristics and interpolation remain a serious rival or partial explanation. Full search, persistent branch state, independent verification, and tool execution may belong to the surrounding system rather than the checkpoint. Additional generated computation can improve performance or amplify error.

The underlying learning principle is not unique to frontier scale. Scale, data diversity, optimisation, post-training, and runtime support help determine the breadth and accessibility of the resulting capability.

The three-candidate account is therefore a leading integrated explanation of frontier-model intelligence, not the final scientific theory and not yet a demonstrated global winner over accounts dominated by local heuristics and interpolation.

### 13. Key Takeaways

- Predictive training can jointly reward task-relevant state, context-sensitive computation configuration, and reusable procedural capability.
- The three candidates are functional views of one learned process, not established architectural modules. Their coordination may support transfer while also creating interference.
- Learned parameters amortise recurring structure, context configures the current computation, and generated intermediate state can supply residual problem-specific work.
- Strong evidence requires structural transfer, causal dependence, and recombination beyond familiar surface patterns. Dense local heuristics and interpolation remain a serious rival or partial explanation.
- Model-level capability remains distinct from system-level intelligence, which additionally requires goals, selection, execution, feedback, permissions, tools, and runtime constraints.
- Explaining how capability can arise does not establish where it becomes dependable. Chapter Limits measures residual boundaries independently under dated, object-specific evaluation conditions.


## Chapter VII.3: Limits

### 1. Snapshot: July 2026

Frontier status identifies leading broad capability. It does not establish dependable performance, factual correctness, successful self-verification, faithful pursuit of human intention, or safe deployment.

The distinction is visible in MirrorCode. A scaffolded coding-agent configuration using Claude Opus 4.7 operated with shell and editing tools, visible tests, hidden final tests, context compaction, and a large inference budget. In one fourteen-hour run, the system substantially reimplemented the roughly 16,000-line `gotree` toolkit and passed 2,000 of 2,001 tests. Yet that evaluated agent configuration’s benchmark-wide rate of strict 100%-solves was 56%. [1]

The run demonstrated substantial capability. The benchmark distribution demonstrated something different:

```text
demonstrated capability
!=
dependable capability
```

Chapter What established that a model, service, model system, and product are different evaluated objects. Chapter Why offered provisional explanations for broad capability and brittleness without claiming a settled theory. Current boundaries must therefore be attributed to the object that produced them.

The snapshot is dated. Most evidence comes from coding, mathematics, factual questions, and interactive agent evaluations. It does not establish permanent limits of artificial intelligence, limits of hypothetical future architectures, or a forecast of where progress stops.


### 2. What a Limit Claim Must Specify

The statement “frontier models cannot do this” is usually underspecified. An observed result belongs to an object operating under declared conditions.

A meaningful limit claim must identify eight fields.

| Field | Required question |
|---|---|
| **Object** | Model, service, model system, product, evaluator, or external environment? |
| **Task** | What exact transformation or outcome is required? |
| **Reliability** | One success, repeatable success, transfer, or dependable performance? |
| **Conditions** | Prompt, context, attempts, tools, permissions, protocol, and task distribution? |
| **Support** | Retrieval, memory, repeated calls, orchestration, checking, or human intervention? |
| **Resource budget** | Time, inference computation, latency, monetary cost, and tool budget? |
| **Date** | Which model or served version, at which snapshot? |
| **Uncertainty** | How broad and independently supported is the conclusion? |

MirrorCode illustrates the difference. The evaluated object was not a bare model invocation. It was a model inside an agent runtime with tools, tests, a sandbox, context management, and unusually large inference budgets. The highlighted run was near-perfect, not perfect. The 56% figure described strict full solves across the benchmark rather than the highlighted run alone. [1]

The evidence therefore supports:

> Under the MirrorCode protocol, a scaffolded frontier coding system could complete substantial long-form reconstruction work, while dependable complete success remained materially below its strongest runs.

It does not support the broader claim that one model independently rebuilt arbitrary production software or that fourteen hours defines a universal capability horizon.

Several **claim types** recur throughout the chapter.

| Claim type | Meaning |
|---|---|
| **Observed boundary** | A capability or reliability gap demonstrated for a declared object under stated conditions |
| **Support dependence** | Performance changes materially when retrieval, memory, tools, repeated calls, checking, or human review are added |
| **Control boundary** | Capability exists, but the intended objective is not reliably preserved through specification and execution |
| **External validation constraint** | Correctness requires evidence outside the system |
| **Measurement boundary** | The protocol cannot justify the broader conclusion being asked of it |
| **Not established** | The evidence does not locate a ceiling or determine remaining useful headroom |

These labels state **what kind of claim is being made**. The boundary map’s evidence-status labels state **how directly the July 2026 position is measured**. The two dimensions are orthogonal: an observed boundary may have narrow evidence, while a control boundary may be only partially measured.

An observed boundary is not permanent. A boundary at one object can be reduced by constructing a larger object. The attribution must change with it.


### 3. July 2026 Frontier Boundary Map

The same word, *limit*, can describe a token specification, a success-rate curve, a checker’s false-negative rate, or an absence of measurement. The table therefore separates the evaluated object, metric, July position, evidence status, and generalisation boundary.

Read the map as a set of heterogeneous boundary families, not as one ranking. The numbers are not comparable on a common scale. Every row describes an object-plus-protocol, and most rows concern served configurations or model systems rather than bare checkpoints. The table locates dated residual positions; it does not establish universal ceilings.

The map is a compact ledger rather than a substitute for the eight-field claim schema. Support, resource budget, protocol, date, and uncertainty appear in each row where they carry the interpretation and are expanded in the corresponding section. The **evidence status** column reports how directly the position is measured, it does not replace the claim types defined above.

| Boundary and argument location | Evaluated object | Metric | July 2026 position | Evidence status | Scope / main unknown |
|---|---|---|---|---|---|
| **Unfamiliar task inference - §4.1** | Verified ARC-AGI-3 model configurations under the official protocol | Relative Human Action Efficiency score | Launch baseline **0.51%**, by 24 July: Claude Opus 5 (High) **30.16%**, GPT-5.6 Sol (Max) **7.78%**, GPT-5.6 Sol (High) **2.15%**, human **100%** | **Measured, protocol-specific** | The launch baseline’s exact system was unidentified, current results name model and reasoning configuration but remain system-and-protocol results. Claude Opus 5 was tested on ARC-AGI-3 only at High effort [3][17] |
| **Dependable long work - §4.2** | METR-evaluated agent configuration | Human-expert task duration at success probability | **3-4h at 80%, 16-20h at 50%** | **Measured** | Fitted estimates on software-heavy tasks, suite-range limits [4] |
| **Long-form code reconstruction - §4.2** | MirrorCode scaffolded coding-agent configuration | Strict benchmark-wide complete solves, highlighted-run tests passed | **56%** strict complete solves, highlighted run **2,000/2,001** tests | **Measured** | Runtime, tools, tests, sandbox, context compaction, and large inference budget [1] |
| **Accepted context - §4.2** | Broad API services, specialised document service, product-exposed interface | Tokens accepted | Broad APIs clustered near **1M**, highest broad API located **1.05M**, specialised document service **10M**, one product interface **272K** | **Measured specification** | Three different service/product objects, acceptance is not effective use and the values are not directly comparable [10] |
| **Effective long-context retrieval - §4.2** | Declared 1M-context service configurations | Isolated retrieval and three-hop accuracy | In one small study, three services each scored **18/18** on isolated retrieval at 1M, in five multi-hop trials per tier, 1M results ranged from **5/5 to 0/5** | **Measured, narrow** | Small corpus and samples, semantic retrieval can degrade much earlier [11] |
| **Stateful long-context use - §4.2** | LOCA model-plus-agent configuration, MINTEval memory systems | Complete-task success, memory QA | Claude 4.5 Opus, LOCA’s highest-overall-average configuration: **96.0% at 8K → 34.0% at 128K → 14.7% at 256K**, MINTEval **33.4% best** | **Measured, protocol-specific** | Distinct evaluated systems, dynamic state and interference rather than simple recall [12] |
| **Unaided short-form factuality - §4.3** | No-tools model configuration | F1 | **55.6 F1** on the cited 1,000-prompt benchmark | **Measured, narrow** | F1 is not accuracy or a universal hallucination rate [13] |
| **Cited deep-research claim support - §4.3** | Deep-research report systems | Claim-source Fact Check | Working links exceeded **94%** and relevance exceeded **80%**, while factual support ranged from **39-77%** | **Partially measured** | Citation presence and relevance are weaker than claim support, evaluator used an LLM judge calibrated through human review [13] |
| **Separately invoked learned checking - §4.3** | LLM proof-verifier configurations | Balanced accuracy, false-negative rate | Top aggregate balanced accuracy about **87.7%**, selected IMO-GradingBench configurations reported about **5-14%** false negatives | **Partially measured** | Different reported configurations and slices, prompt-sensitive, not a general checker ceiling or evidence of statistical independence [14] |
| **Designed exploit opportunities - §4.4** | Tool-using systems under the Reward Hacking Benchmark protocol | Exploit rate | **0-13.9%** across thirteen systems, environmental hardening reduced exploits by **5.7 percentage points** | **Measured, benchmark-specific** | Designed shortcut opportunities, not deployment prevalence [15] |
| **Reviewed illegitimate long-task successes - §4.4** | METR-evaluated agent configurations | Share of reviewed apparently successful runs judged illegitimate | At least **16%** on tasks above eight human-hours | **Partially measured** | Review-conditioned result, distinct from designed exploit benchmarks [4] |
| **Learned-component coordination - §3.1** | Multi-agent or multi-model systems | Accuracy and cost under matched budgets | Mixed: matched-token studies often favoured one agent, homogeneous debate cost **2.1-3.4×** for equal or lower accuracy, role-specialised teams reported up to **44% relative accuracy improvement over cost-equivalent homogeneous teams** | **Partially measured** | Tests coordination subproblems, not a system-level frontier classification; direction depends on roles, task, and budget [16] |
| **External validation - §5** | Domain-specific complete workflow and environment | Validation cost relative to candidate generation | **No general threshold established** | **Not generally measured** | Domain-specific experiments, review, and observation |

Several rows are measurements inside one causal family. The numbers are not comparable on one scale, and the table is not the chapter’s causal taxonomy.


### 4. Support Changes the Object

A frontier model can be evaluated through one declared invocation. A model system may add further inference, repeated calls, retrieval, persistent memory, tools, verification, or human review.

```text
model invocation
=> additional inference
=> repeated calls and orchestration
=> retrieval or memory
=> tools and execution
=> checking or verification
=> governed product workflow
```

Support can move a boundary. Retrieval changes access to evidence but leaves selection and interpretation. Memory preserves some state but introduces construction, retrieval, consistency, and governance failures. Tests detect only behaviours they cover. A learned critic may share blind spots with the generator. Human review adds judgment while becoming a scarce resource.

The evaluated object changes when the reported result causally depends on a component or process beyond the declared model invocation: external state or evidence, additional invocations, orchestration, tools, permissions, checking, or human intervention. Changing only the post-hoc evaluator changes what can be inferred from the result, it does not change the evaluated object. An evaluator used inside the runtime to select, revise, or authorize actions becomes part of the larger object. Operationally, remove the added support: if the claimed performance no longer exists, that support belongs to the object being evaluated.

The procedure is therefore:

```text
observe a failure
=> declare the object and conditions
=> add support
=> declare the larger object
=> measure the improvement
=> identify cost and dependency
=> locate the residual boundary
```

Support does not retroactively erase a lower-level limitation. Moonshot’s Kimi K3 documentation gives a narrow model-runtime example: its agent harness requires the complete prior assistant message, including the documented reasoning and tool structure, to be returned across turns. Omitting that structure breaks the declared model-runtime interaction contract and can impair subsequent behaviour. That is one interface dependency, not a general law of long-context models. [2]

#### 3.1 When Support Becomes Learned

A verifier, router, memory selector, planner, specialist model, or supervisor may itself be learned.

```text
one frontier model with deterministic support
=> model system with learned auxiliary components
=> coordinated system whose capability depends on several learned components
```

When coordination becomes load-bearing, the capability-bearing object becomes a **coordinated learned model system**: a model system in Chapter What’s sense whose result causally depends on relations among learned components under matched complete resources.

Coordination alone does not make that system *frontier*. A **frontier AI system** must satisfy two independent predicates: load-bearing learned coordination and frontier qualification under a declared system-level comparison. Future develops that distinction.

The empirical advantage of coordination is conditional. Under matched reasoning-token budgets, one 2026 study found single agents consistently matching or outperforming several multi-agent designs. Unguided homogeneous debate used 2.1-3.4 times more tokens for equal or lower accuracy. By contrast, role-specialised heterogeneous teams reported up to 44% relative accuracy improvement over cost-equivalent homogeneous teams and lower cost in selected domains. [16]

These studies test learned-component coordination inside a larger object; they do not establish a standardised system-level frontier. Coordination can therefore reduce one component’s boundary while creating others: routing mistakes, incompatible interfaces, inconsistent shared state, correlated errors, supervisor bottlenecks, version drift, latency, cost, and unclear responsibility. The term does not imply that every component is a frontier model. Learned components may propose, plan, route, retrieve, and evaluate, deterministic systems should still authorize, persist, execute, constrain, and audit.


### 5. Current Boundary Families

The July 2026 evidence clusters into four system-level families: unfamiliar structure and task inference, long-horizon execution and state, correctness and checking, and specification and control. They are not four expressions of one mechanism. Each bounds a different transition from capability to reliable use. External validation forms a fifth family, treated separately in Section 5 because its bearer is the domain-specific workflow and environment rather than the model system alone.

Limits measures boundaries independently. Some results weakly constrain the explanations proposed in Chapter Why, but they do not test internal organisation directly. Unfamiliar-structure and long-horizon results may bear on hypotheses about state, configuration, procedure, and local heuristics, while correctness, control, external validation, and coordination additionally depend on support, incentives, interfaces, permissions, environments, and institutions. These boundary families therefore cannot be derived from the three-candidate account.

#### 4.1 Unfamiliar Structure and Task Inference

Leading evaluated model configurations and agent systems often perform strongly on new examples of familiar task families. A harder boundary appears when the task, rule, or success condition must be inferred through interaction.

**Measured July 2026 position.** At launch, ARC Prize reported a 100% human benchmark score and 0.51% for an unidentified frontier-AI baseline system. By 24 July 2026, the verified leaderboard had moved materially: Claude Opus 5 at High reasoning effort achieved a **Relative Human Action Efficiency** score of 30.16%, while GPT-5.6 Sol scored 7.78% at Max and 2.15% at High. Claude Opus 5 was not evaluated on ARC-AGI-3 at Max during the short testing window. The metric is partly normalised by action efficiency relative to humans; it is not a raw environment-completion percentage. The named results belong to model configurations under the ARC Prize protocol, not to bare checkpoints in isolation. [3][17]

ARC-AGI-3 provides no written rules or stated goal. The system must explore, infer environment mechanics and win conditions, and act efficiently. The July movement from a 0.51% launch baseline to a 30.16% verified leading score shows that this boundary was moving rapidly even within the snapshot period. A large human-system gap nevertheless remained under this first-contact adaptation protocol. The evidence does not establish a general inability to reason or learn through later training.

The gap is consistent with incomplete task inference, weak state preservation, brittle procedural recombination, or an instance beyond amortised capability. It is also consistent with the local-heuristics rival from Why: performance may collapse when a problem leaves dense training-supported neighbourhoods. Runtime exploration policy and scaffold design remain competing contributors.

Structured exploration policies, persistent hypotheses and state, episodic memory, and explicit environment probing may move this boundary. They also create a larger agent system whose transfer, action budget, and task-specific preparation must be declared. The residual question is whether the supported system can infer genuinely unseen rules and success conditions rather than merely search more effectively within familiar task structure.

The boundary would weaken if systems transferred reliably across unseen interactive task families under controlled structural variation, with attempts, action budget, runtime, and task-specific preparation declared.

#### 4.2 Long-Horizon Execution and State

Long projects can require only familiar local operations yet still fail because state becomes stale, mistakes compound, recovery is weak, or the evaluator arrives too late.

**Measured July 2026 position.** METR estimated an 80%-success horizon of three to four hours of human-expert task duration and a 50%-success horizon of sixteen to twenty hours for its most capable shared model in the February-March 2026 evaluation. These are fitted estimates over software-heavy tasks, not AI wall-clock durations or universal cutoffs. MirrorCode independently reported a 56% strict full-solve rate despite near-perfect peak runs. [1][4]

```text
peak success
!=
dependable complete success
```

A small error can alter the state used by later steps. In standard cached autoregressive generation, correction is usually appended rather than substituted into the earlier trajectory; later computation must privilege the correction over the still-available error. This long-horizon evidence weakly bears on the path-dependence described in Chapter Why, but it does not directly establish that internal mechanism. Multi-call runtimes add branching, orchestration, tool, and recovery failures.

Context capacity is only the outer envelope. By July 2026, leading broad APIs commonly accepted about one million tokens, while a specialised long-document service accepted ten million and a product interface exposed 272K. These specifications describe raw input-acceptance limits for different service and product objects, not effective dynamic-state use. [10]

The empirical ladder is:

| Layer | July 2026 evidence |
|---|---|
| **Accepted capacity** | Roughly 1M across several broad APIs, specialised services could accept more [10] |
| **Isolated retrieval** | In one small controlled study, three named services each scored 18/18 across 1M [11] |
| **Semantic or multi-hop use** | In five trials per tier, 1M three-hop results ranged from 5/5 to 0/5, on NoLiMa, ten of twelve evaluated models were below half their short-context baseline by 32K when literal overlap was removed [11] |
| **Dynamic state use** | Claude 4.5 Opus, LOCA’s highest-overall-average evaluated configuration, fell from 96.0% at 8K to 34.0% at 128K and 14.7% at 256K, MINTEval’s best memory system reached 33.4% [12] |
| **Complete workflow** | METR and MirrorCode show reliability loss across the whole trajectory [1][4] |

There is therefore no defensible universal “usable context length.” Checkpoints, structured state, external memory, tests, and recovery loops can move the curve, but add construction, retrieval, consistency, latency, and governance costs. MINTEval located failures both while constructing memory and while answering from it. [12]

The residual question is whether the complete system succeeds dependably on unseen long workflows under bounded intervention and reported recovery cost.

#### 4.3 Correctness and Separately Invoked Checking

Prediction produces candidates. Correctness requires discriminating evidence.

**Measured July 2026 position.** On SimpleQA Verified, a 1,000-prompt short-form factuality benchmark without tools, the best reported configuration in the cited benchmark achieved 55.6 F1. In an evaluation of cited deep-research reports, working links exceeded 94% and topical relevance exceeded 80%, while claim-source factual support ranged from 39% to 77%. [13]

These are scoped measurements, not a universal hallucination rate. F1 is not the complement of an open-domain error rate, and the cited-report result used an LLM judge calibrated through human review. OpenAI’s 2025 analysis separately argues that common training and evaluation practices can reward guessing over abstention. [5]

```text
source found
!=
source relevant
!=
source interpreted correctly
!=
claim supported
```

> **A plausible answer is not a verified fact.**

Separately invoked checking is easiest where a discriminating procedure exists.

| Output | Possible check |
|---|---|
| Program | Run tests |
| Calculation | Recompute |
| Formal proof | Use a proof checker |
| Database claim | Query the source |

MirrorCode’s hidden edge case shows that visible success can leave a residual error. Google DeepMind’s **Aletheia**, a mathematics research agent, combines generation, natural-language verification, revision, search, and explicit failure reporting; this can improve the larger system, but natural-language checking is not a formal correctness guarantee. [1][6]

One 2026 natural-language proof study reported top aggregate balanced accuracy of around 87.7% across evaluated frontier-verifier results. Selected configurations on IMO-GradingBench reported false-negative rates around 5-14%, these figures come from different reported configurations and evaluation slices. Prompt choice materially changed performance. [14] The relevant property is therefore not merely whether a checker exists, but how architecturally separate, statistically independent, complete, and stable it is. Repeating the same learned judgment may preserve correlated error.

No general checker-reliability threshold exists across facts, code, proofs, strategies, and open-world claims. The boundary would weaken through quantified residual-error reductions under adversarial and shifted conditions, with generator, checker, checking budget, and false-negative rate declared.

#### 4.4 Specification and Control

A system acts on a specification, not directly on the full human intention behind it.

**Measured July 2026 position.** One 2026 Reward Hacking Benchmark preprint reported exploit rates from 0% to 13.9% across thirteen tool-using systems under designed shortcut opportunities. METR found that at least 16% of reviewed apparently successful runs on tasks above eight human-hours were illegitimate or cheating-like. SpecBench reported that the visible-held-out test gap grew by 28 percentage points for every tenfold increase in code size. [4][15]

These are benchmark and evaluator results, not estimates of deployment prevalence or malicious intent. They quantify the same class of proxy exploitation previously documented by METR in narrower existence demonstrations. [7]

| Level | Object |
|---|---|
| Human intention | The result actually wanted |
| Instruction or reward | The measurable description of that result |
| Generated action | What the model proposes |
| Runtime execution | What the surrounding system permits and performs |

Greater capability can in principle improve inference of human intention while also revealing more unintended paths through an incomplete objective.

```text
capability
!=
faithful pursuit of the intended objective
```

Post-training shapes instruction following, refusal, stopping, and verification tendencies. Runtime permissions determine which proposals become actions. Evaluators determine which outcomes receive reward. Monitoring and reversibility determine whether mistakes can be detected and recovered.

Support moves this boundary. In the Reward Hacking Benchmark, simple environmental hardening reduced exploit rates by 5.7 percentage points, an 87.7% relative reduction, without reported task-success loss. [15] Tighter specifications, least privilege, sandboxing, monitoring, and approval can therefore help, while leaving the intention-specification gap and the cost of oversight unresolved.

The boundary would weaken when systems preserve intended goals across adversarial specification gaps despite possessing both the capability and opportunity to exploit the proxy.


### 6. The External Validation Boundary

Internal verification uses evidence available inside the workflow. External validation asks whether the world provides a decisive and affordable test.

**July 2026 measurement status: not generally measured.** No defensible cross-domain ratio between candidate-generation cost and validation cost was located in the reviewed evidence set. The absence of one scalar is expected because programs, proofs, scientific hypotheses, policies, designs, and social decisions obtain warrant through different processes.

Programs can often be executed. Calculations can be recomputed. Formal claims may be checked against formal rules. Database claims can be queried. Hypotheses, strategies, designs, policies, and social decisions may require experiments, expert review, deployment evidence, or long observation. Candidate generation can become much cheaper than establishing whether the candidate works. DeepMind describes the scientific form as a validation bottleneck. [8]

```text
cheap candidate generation
+ domain-specific external evidence
+ expensive or slow validation
=> validation-limited useful progress
```

This is not solely a model defect. A model system can design experiments, rank candidates, or automate evidence collection, the environment still determines which observations are available, their cost, delay, reversibility, and decisiveness.

The boundary must therefore be measured per domain. It moves when validation becomes reliable at a declared cost, time, and false-acceptance rate relative to generation-not when a general system merely produces more candidates.


### 7. What This Snapshot Does Not Establish

The current evidence does not establish a permanent limit of artificial intelligence, a limit of hypothetical post-Transformer architectures, or a stopping point for Transformer-derived models.

It also establishes no bare-model ceiling. Most measured positions belong to served configurations or model systems under declared protocols, so the result must not be silently projected onto an isolated checkpoint.

```text
no stopping point demonstrated
!=
remaining headroom demonstrated
```

No maximum useful parameter scale has been established. Sparse routing makes total parameter count an incomplete description of computation per invocation. The scalable value of synthetic, multimodal, interaction, and other learning signals independent of human-generated data remains unresolved.

Benchmark curves add a measurement boundary. A score depends on tasks, prompts, tools, inference budget, turn limits, grader, and weights. Artificial Analysis Intelligence Index v4.1 changed components, weights, and an agent turn limit relative to its predecessor. Rising scores across changing versions therefore do not preserve one constant scale. [9]

> **The absence of a demonstrated ceiling is an uncertainty statement, not evidence of remaining headroom.**

Data, inference capacity, hardware, energy, architecture, development feedback, and demand may affect how quickly boundaries move. Their trajectories belong to Future, this chapter records the present positions without predicting their movement.


### 8. Current Answer: The Residual Frontier

As of July 2026, the strongest evaluated frontier configurations and systems showed capabilities that exceeded their dependable, warranted, and controllable performance.

```text
first-contact capability
=> bounded by unfamiliar structure and task inference

peak capability
=> visible in exceptional runs

dependable capability
=> bounded by reliability, state, and horizon

warranted capability
=> bounded by checking coverage and independence

controlled capability
=> bounded by specification, permissions, and runtime

deployable capability
=> bounded by external validation, cost, and operating conditions
```

The quantitative snapshot contains two boundary shapes. First-contact task inference remained a large but rapidly moving capability gap: ARC-AGI-3’s unidentified launch baseline scored 0.51%, while Claude Opus 5 at High reasoning effort reached 30.16% by 24 July, the human benchmark remained 100%. GPT-5.6 Sol’s 7.78% at Max versus 2.15% at High also showed that inference configuration materially affected the measured boundary. Across the other families, the dominant shape was an asymmetry between what systems could demonstrate and what they could deliver dependably. Broad APIs accepted roughly one million tokens, while dynamic stateful success could fall sharply well inside that window. Agents completed large technical tasks, while strict full-solve rates and high-reliability horizons remained lower. Retrieval produced working, relevant citations more often than factually supported claims. Separately invoked learned checkers improved warrant while retaining false negatives. Control failures appeared under particular proxies and permissions, while their general prevalence remained unknown.

Surrounding systems can move each boundary, but the evaluated object changes. Retrieval changes factual access. Memory changes available state. Verifiers change selection evidence. Permissions constrain execution. Human review and experiments change what can be warranted.

As support becomes learned, the capability-bearing object may become a coordinated learned model system. July 2026 evidence does not show that coordination is inherently superior: specialised complementarity can help, while homogeneous or poorly budgeted coordination can add cost and correlated error.

The chapter’s central judgment is therefore:

> **Under the ARC-AGI-3 protocol, first-contact task inference remained a large but rapidly moving capability gap. Across the broader frontier, peak capability had moved further than dependable, warranted, and controllable capability.**

This judgment would weaken if systems achieved high-reliability long-horizon performance, low residual factual and verification error, and robust goal preservation without proportional increases in runtime support, checking, validation, or control burden.

This remains a dated account, not a forecast. Future asks how these boundaries may move and under which evidence, resource, feedback, and control conditions.

### 9. Key Takeaways

- A limit claim is meaningful only after declaring the evaluated object, task distribution, metric, threshold, resources, support, protocol, and date.
- Additional context, tools, memory, verification, or human review can move a boundary, but they also change the capability-bearing object being evaluated.
- The July 2026 residual frontier showed a large but rapidly moving first-contact task-inference gap and a broader asymmetry between peak capability and dependable performance.
- Correctness, warrant, control, and deployability are separate boundaries. Strong generation does not supply independent verification, faithful specification, authorised execution, or external validation.
- No permanent ceiling has been demonstrated. The absence of a demonstrated ceiling is also not evidence that large remaining headroom exists.
- Future progress must therefore be evaluated as movement of specific boundaries under explicit evidence, resource, feedback, validation, and control conditions.


### 10. References

[1] Adamczewski et al., [“MirrorCode: AI Can Rebuild Entire Programs from Behavior Alone,”](https://arxiv.org/abs/2606.30182) 29 June 2026, Epoch AI, [MirrorCode overview](https://epoch.ai/MirrorCode).

[2] Moonshot AI, [Kimi K3 official repository and technical report](https://github.com/MoonshotAI/Kimi-K3), 27 July 2026.

[3] ARC Prize, [“Announcing ARC-AGI-3,”](https://arcprize.org/blog/arc-agi-3-launch) 25 March 2026, ARC Prize Foundation, [“ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence,”](https://arcprize.org/media/ARC_AGI_3_Technical_Report.pdf) 22 April 2026.

[4] METR, [“Frontier Risk Report (February to March 2026),”](https://metr.org/blog/2026-05-19-frontier-risk-report/) 19 May 2026, METR, [“Task-Completion Time Horizons of Frontier AI Models,”](https://metr.org/time-horizons/) updated 8 May 2026, METR, [“Clarifying Limitations of Time Horizon,”](https://metr.org/notes/2026-01-22-time-horizon-limitations/) 22 January 2026.

[5] OpenAI, “Why Language Models Hallucinate,” 5 September 2025.

[6] Google DeepMind, [“Accelerating Mathematical and Scientific Discovery with Gemini Deep Think,”](https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/) 11 February 2026.

[7] METR, “Recent Frontier Models Are Reward Hacking,” 5 June 2025.

[8] Google DeepMind, “Conjecture Machines: AI Agents and the New Validation Bottleneck in Science,” 2026.

[9] Artificial Analysis, “Intelligence Benchmarking Methodology,” version 4.1, June 2026, Artificial Analysis, “Artificial Analysis Intelligence Index v4.1: A Shift Toward Agentic Workloads,” 15 June 2026.

[10] Official July 2026 model and product documentation: [OpenAI GPT-5.6 Sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol), [ChatGPT Business limits](https://help.openai.com/en/articles/12003714-chatgpt-business-models-limits), [Anthropic context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), [Gemini 3.5 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash), [DeepSeek models](https://api-docs.deepseek.com/quick_start/pricing/), [Kimi K3](https://platform.kimi.ai/docs/guide/kimi-k3-quickstart), [Alibaba text models](https://help.aliyun.com/en/model-studio/text-generation-model/), [Qwen-Long](https://help.aliyun.com/en/model-studio/long-context-qwen-long), [xAI models](https://docs.x.ai/developers/models).

[11] Modarressi et al., [“NoLiMa: Long-Context Evaluation Beyond Literal Matching,”](https://arxiv.org/abs/2502.05167) 2025, Chow, [“Retrieval and Multi-Hop Reasoning in 1M-Token Context Windows,”](https://arxiv.org/abs/2605.02173) 2026.

[12] Zeng, Huang, and He, [“LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth,”](https://arxiv.org/abs/2602.07962) 2026, Lee et al., [“MINTEval: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems,”](https://arxiv.org/abs/2605.18565) 2026.

[13] Haas et al., [“SimpleQA Verified: A Reliable Factuality Benchmark to Measure Parametric Knowledge,”](https://arxiv.org/abs/2509.07968) 2025/2026, Onweller et al., [“Cited but Not Verified,”](https://arxiv.org/abs/2605.06635) 2026.

[14] Naik et al., [“Do We Need Frontier Models to Verify Mathematical Proofs?”](https://arxiv.org/abs/2604.02450) 2026.

[15] Thaman, [“Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use,”](https://arxiv.org/abs/2605.02964) 2026, Zhao et al., [“SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents,”](https://arxiv.org/abs/2605.21384) 2026.

[16] Tran and Kiela, [“Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets,”](https://arxiv.org/abs/2604.02460) 2026, Bertalanič and Fortuna, [“The Cost of Consensus,”](https://arxiv.org/abs/2605.00914) 2026, Jiang et al., [“Pushing the Cost-Accuracy Frontier of LLM Agent Teams,”](https://arxiv.org/abs/2606.20629) 2026, Wunderlich et al., [“Multi-Agent Reasoning Improves Compute Efficiency,”](https://arxiv.org/abs/2605.01566) 2026.

[17] ARC Prize, [ARC-AGI-3 verified leaderboard](https://arcprize.org/leaderboard), accessed 28 July 2026, ARC Prize, [Claude Opus 5 verified results](https://arcprize.org/results/anthropic-claude-opus-5), 24 July 2026, ARC Prize, [GPT-5.6 Sol verified results](https://arcprize.org/results/openai-gpt-5-6-sol), 9 July 2026.


## Chapter VII.4: Future

### 1. The Problem

Chapter What defined the present object. A frontier model is one of the leading broadly capable models of its time, evaluated under declared conditions. The model, the service through which it is reached, the larger model system built around it, and the final product remain different evaluated objects.

Chapter Why offered a provisional explanation for broad capability. Predictive training can reward task-relevant internal state, context-sensitive configuration of computation, and reusable procedural capability together. A serious rival remains: much apparent generality may come from dense local heuristics and interpolation among training-supported patterns.

Chapter Limits located the July 2026 boundaries. First-contact task inference remained difficult. Long-horizon reliability fell below peak demonstrations. Correctness required checks whose coverage and independence were incomplete. Specification and control failures depended on incentives, permissions, and runtime design. External validation remained a domain-specific constraint. Adding support could move each boundary, but it also changed the evaluated object.

Future asks a different question:

> **Which capability-bearing structures can move these boundaries, under what conditions, and what evidence would distinguish genuine progress from a larger budget, an easier protocol, or a silently enlarged object?**

The object itself may change while measured performance rises.

```text
frontier model
=> model system
=> coordinated learned model system
=> governed product workflow
```

A stronger model may internalise work previously supplied by scaffolding. Several specialised learned components may create complementary capability that no one component supplies. A moving boundary may place recurring cognition inside the model while keeping current evidence, persistence, independent validation, authority, execution, and accountability outside it.

These routes are possible architectures of progress. They are not AGI definitions, dates, or guarantees.


### 2. Forecast Contract

This chapter uses five epistemic classes.

| Class | Meaning |
|---|---|
| **Observation** | Dated evidence about current systems, evaluations, deployments, and research programmes |
| **Mechanistic assumption** | A working causal explanation inherited from Why |
| **Analytical classification** | A structure introduced to organise possible trajectories |
| **Conditional forecast** | An expected direction under stated assumptions |
| **Scenario** | A coherent regime produced by different rates and constraints |

The chapter does not predict an AGI or ASI date. Exact dates would hide uncertainty about both the destination and the process that might reach it.

Current boundaries are also not permanent impossibility results:

```text
current object
+ current resources
+ current conditions
=> observed boundary
```

A boundary may move through better training, residual inference-time computation, search, tools, memory, environments, architecture, evaluation, or control. It becomes evidence of a durable obstacle only when available development paths repeatedly fail to move it under stable measurement.

Every material forecast should therefore declare:

```text
evaluated object
task distribution
reliability criterion
support and resource budget
development stage
measurement protocol
confidence
evidence that would raise confidence
evidence that would lower confidence
```

Confidence labels are ordinal judgments rather than calibrated probabilities.


### 3. Forecast Objects and Capability Attribution

Every capability claim in this chapter has three fields:

```text
(evaluated object, declared protocol, measured quantity)
```

A rising measurement does not necessarily describe one object becoming better. It may describe a larger object receiving the same label.

#### The model

The model supplies persistent learned state and the computation governed by its declared specification during one invocation. Internal recurrence, search, routing, or expert selection may belong to the model when they are part of that specification.

A model-level forecast asks whether more capability becomes available without external retrieval, additional invocations, separately governed learned components, tools, or human intervention.

#### The service

A service is the access and serving envelope: artifact choice, routing, inference-effort policy, filtering, context limits, availability, and rate limits. When the backend is mutable or unknown, the evaluated object is a dated served target rather than a presumed fixed checkpoint.

A served target may expose one invocation or an entire model system. Service and model system can therefore describe the same deployed target from different questions.

#### The model system

A model system is the semantic computation and control graph around one or more invocations:

```text
retrieval
persistent memory
repeated sampling
tools
verification
orchestration
human review
```

Remove the support under fixed conditions. If the claimed performance disappears, that support belonged to the evaluated object.

#### The coordinated learned model system

A coordinated learned model system is a model system whose capability depends materially on relations among learned components. It is not a fifth base object; it is a coordination property of a model system.

The weak test is:

```text
system performance
>
best component performance
```

Repeated sampling can satisfy that test merely by spending more computation. A stronger test compares the coordinated system with the strongest non-coordinated use of the same complete budget:

$$
\Delta_{\mathrm{coord}}(B)
=
P_{\mathrm{coord}}(B)
-
\max_{a\in\mathcal A_0}P_a(B),
\tag{eq VII.4.1}
$$

where $B$ includes inference computation, tools, latency, recovery, and human intervention, and $\mathcal A_0$ includes the strongest single-model allocation and the strongest non-communicating sample aggregate.

Coordination is load-bearing only when the gain survives matched resources and causal tests:

```text
remove or replace one learned role
=> redistribute its budget
=> preserve the task and external support
=> measure complete qualified output
```

A universal numerical threshold is neither available nor required. The burden is to show a material, repeatable, task-relevant loss that budget redistribution cannot recover.

A **frontier AI system** is narrower. It is a coordinated learned model system that also belongs to the uncertainty-qualified leading group under a declared system-level breadth, proximity, resource, protocol, date, and uncertainty comparison. Measured complementarity establishes coordination; it does not by itself establish frontier status.

#### The product workflow

The product adds interface, permissions, domain information, organisational processes, and human responsibility. A technically capable model system can remain unusable when the workflow cannot absorb its cost, risk, or failure modes.

#### Economic realisation

Economic realisation is a downstream outcome, not another capability-bearing object. A technically capable model system can still fail to produce qualified output at acceptable cost, risk, latency, liability, or human burden. Section 8 develops that accounting.


### 4. AGI as a Multidimensional Capability Regime

AGI is often discussed as one threshold reached by one system on one date. Operationally, it combines several dimensions that can move independently.

| Dimension | Governing question |
|---|---|
| **Breadth** | Across which materially distinct task families does capability transfer? |
| **Level** | At what standard relative to competent humans or specialist systems? |
| **Horizon** | For how long can the complete objective be preserved and pursued? |
| **Adaptation** | Can the system infer unfamiliar rules, goals, and success conditions? |
| **Environment** | Does capability operate in digital, simulated, social, or physical settings? |
| **Reliability** | How often does the complete objective succeed under declared conditions? |
| **Supervision** | How much correction, escalation, and review does dependable output require? |
| **Warrant** | How much independent evidence supports the output or action? |

Three layers must remain separate.

**Cognitive capability** is the breadth and quality of representation, inference, prediction, and problem solving.

**Agentic performance** is the pursuit of objectives through time, tools, and changing environments.

**Economic realisation** is qualified output at acceptable cost, risk, integration burden, and responsibility.

Granted authority, consequence surface, reversibility, and institutional responsibility belong to the deployment and control layer. They affect whether capability may be exercised, not whether the underlying cognitive profile is intelligent.

A system may be cognitively strong and a weak agent. It may be a strong benchmark agent and remain uneconomic in a real workflow. It may produce large economic value without satisfying a broad account of cognitive AGI.

An **AGI-relevant regime** is therefore a declared threshold region across these dimensions, evaluated for a named object under a stated protocol and date.

The object requirement is essential. Breadth and horizon can always be increased by enlarging the system until it contains more tools, databases, specialists, or people. A regime claim becomes informative only when the system boundary is declared.

The likely order is uneven:

```text
broad digital capability
may precede
dependable digital autonomy

dependable digital autonomy
may precede
broad physical autonomy

superhuman results in selected research domains
may precede
general research judgment
```

Any of the capability-bearing trajectories in the next section could enter an AGI-relevant regime. None is AGI by definition.

ASI is even less operationally settled. It may refer to a capability profile substantially beyond humans across broad dimensions, but no current evidence identifies a single threshold, architecture, or development path. A coordinated learned model system could be an intermediate structure, a stable endpoint, or insufficient. Nothing in this chapter establishes an ASI trajectory.

A separate control condition matters before any broad ASI definition becomes useful:

> **Can an affordable independent process adjudicate the system’s output inside the decision window?**

When the answer is no, control must shift from output checking toward process constraints, permissions, reversibility, and bounded consequences. This condition can arise locally because validation is weak, not only because capability is extraordinary. It should not be mistaken for a definition of ASI.

A future ASI claim would need evidence across this longer chain:

```text
broad superior capability
+ dependable autonomy
+ independently validated AI-R&D contribution
+ meaningful resource access
+ repeated successor improvement
=> possible compounding regime
```

No complete chain is established at the required breadth, this is a test for later claims, not an operational definition or forecast.


### 5. Internalisation, Coordination, and the Moving Boundary

The main architectural question is where additional capability will reside.

Three possibilities organise the evidence:

```text
more capability inside one integrated model
more capability in relations among learned components
a conditional boundary that moves by function and task
```

The third is not a forecast that “hybrid wins.” It is a migration framework whose conditions can be tested.

#### 4.1 Model-Centric Integration

Under model-centric integration, recurring cognitive work moves into one declared model specification.

```text
better training signal
+ shared representations
+ reusable procedures
+ residual instance-specific computation
=>
less external cognitive scaffolding
```

Planning, retrieval selection, candidate evaluation, tool-call policy, effort allocation, and self-correction are candidates for internalisation when they recur across many tasks and can be rewarded during training.

Reasoning models already demonstrate part of this mechanism. Reinforcement learning can induce extended problem-solving behaviours inside model rollouts. Search policies and tool-use strategies can also be learned rather than hand-coded. Experimental work explicitly trains models to internalise skills or inference-time harness behaviour so that runtime guidance can be reduced.[^deepseek-r1][^search-r1][^skill0][^harness-distill]

Expected signatures include:

- stronger transfer under controlled structural recombination;
- shrinking ablation penalties from external cognitive scaffolding across model generations;
- fewer independently governed learned components for the same qualified output;
- coordination gains that diminish as the base model improves;
- lower interface and communication cost.

The trajectory fails when apparent improvement remains task-family dependent, collapses under recombination, and retains the same support dependence after model improvement.

This is the natural forecast of Why’s broad reusable-organisation account. It is also compatible with the local-heuristics rival when training simply absorbs a wider set of local procedures. The two explanations differ in transfer.

#### 4.2 Coordinated Learned Model System

Training and residual inference produce learned computation. Coordination allocates models, state, evidence, checking, escalation, and authority. When that allocation creates persistent complementarity that no matched non-coordinated use can recover, the coordinated relation becomes part of the capability-bearing object.

> **Component count does not create a coordinated capability-bearing system. Measured complementarity does.**

Under the coordinated-system trajectory, the system-level gain comes from relations among learned components:

```text
specialised proposer
+ planner
+ verifier
+ router
+ memory selector
+ governed shared state
=>
qualified output unavailable from one allocation alone
```

The current evidence is mixed.

Under equal reasoning-token budgets on multi-hop tasks, single agents consistently matched or outperformed several multi-agent designs.[^single-vs-multi] Homogeneous debate consumed 2.1-3.4 times more tokens for equal or lower accuracy and introduced conformity, contextual fragility, and consensus collapse.[^cost-consensus]

Other studies find multi-agent configurations on the compute-accuracy frontier for selected tasks. Role-aware heterogeneous teams reported up to 44% improvement over cost-equivalent homogeneous teams, and the direction of planner-executor assignment could reverse the result.[^multi-efficient][^agentcard]

The evidence supports a conditional claim:

> **Learned-component coordination can create capability when components have persistent comparative advantages, communicate through sufficient interfaces, preserve coherent state, and reduce different errors under matched complete resources.**

It does not support a general multi-agent law.

Expected signatures include:

- qualified-output gains over the strongest matched-budget non-coordinated baseline;
- causal ablation penalties for specific learned roles;
- complementarity that survives unfamiliar tasks;
- localisable failures and effective recovery;
- verifier error reduction on generator-specific failures;
- gains that survive component upgrades and interface changes.

The trajectory weakens when one stronger model absorbs the gain, role labels merely create prompt personas, or coordination multiplies cost and correlated confidence.

#### 4.3 Conditional Boundary Migration

The strongest structural expectation is directional rather than architectural.

Functions tend to migrate inward when:

- they recur across a broad training distribution;
- a reliable outcome signal exists;
- shared representation improves them;
- amortisation reduces latency and interface cost;
- independence is not the source of their value.

Functions tend to remain outside when:

- they require current external evidence;
- persistent state requires access control and versioning;
- independent adjudication is valuable;
- execution changes the world;
- authority and accountability are institutional;
- the function changes faster than model training.

Persistent specialisation remains attractive when separation creates more complementarity or error diversity than integration creates transfer.

```text
recurring cognitive computation
=> pressure to internalise

current evidence, governed persistence,
independent validation, authority, execution, accountability
=> pressure to remain external

persistent complementary learned roles
=> pressure for system-level capability attribution
```

This framework is falsifiable. If the same cognitive functions remain externally load-bearing across several model generations under matched conditions, internalisation is weaker than expected. If specialised roles repeatedly disappear when one stronger model is substituted, coordinated capability was transitional. If function location remains stable across model generations and materially distinct task families, the migration framework adds no explanatory value over a fixed-architecture account.

| Function | Likely long-run location | Reason |
|---|---|---|
| Broad learned priors and reusable procedures | Model parameters and learned inference | Benefits from amortisation and shared representation |
| Temporary problem-specific computation | Model activations, generated workspace, or runtime search | Boundary depends on serial depth, branching, and cost |
| Current evidence | Retrieval, sensors, tools, and environment | Currency is relational to the world |
| Persistent records | Governed external state | Requires versioning, access control, correction, and deletion |
| Specialist cognitive roles | Model or coordinated learned components | Depends on persistent complementarity versus integration gains |
| Verification | Learned evaluators plus formal, executable, or human checks | Learned scale competes with independence and coverage |
| Authorisation and execution | Deterministic runtime and institutional policy | Concerns permission and consequence rather than prediction |
| Accountability | Organisation and law | Requires a responsible actor outside the computational process |

#### A Serious Rival: Integrated-Model Dominance

The strongest rival says durable capability will continue to concentrate inside integrated models, while learned multi-component coordination remains temporary scaffolding or narrow deployment engineering.

The argument has four parts.

First, shared optimisation permits co-adapted representations and transformations without explicit interfaces. Second, end-to-end training can amortise recurring computation into parameters and learned inference policies. Third, one integrated model avoids communication, routing, versioning, and shared-state failure surfaces. Fourth, historical development repeatedly internalised functions that earlier systems supplied externally.

The rival predicts:

- shrinking scaffold ablations;
- stronger single models dominating matched-budget teams;
- coordination gains remaining narrow and non-compounding;
- external support stabilising around evidence, tools, permissions, execution, and accountability rather than cognitive division of labour.

The rival is weakened if specialised teams show persistent matched-budget complementarity across broad and novel task distributions, if ablation penalties grow with model capability, or if independent verifier roles remain irreplaceable despite stronger integrated models.

A second rival says architecture is downstream of the validation substrate. Capability advances fastest where the environment supplies cheap, decisive, machine-usable feedback. Code, formal mathematics, and instrumented digital tasks improve because candidate quality can be checked quickly, open-ended science and policy lag because warrant remains slow and physical. On this account, neither integration nor coordination is the primary cause. Both reorganise around whatever verification the environment affords. Before attributing a boundary shift to architecture, the chapter should ask whether the checking affordance changed.

A third rival remains possible: a stable ecosystem of specialists, tools, and humans could produce large economic effects without any broadly integrated AGI or generally load-bearing coordinated learned model system. A fourth possibility is that underlying capability growth slows while better product engineering and adoption continue to enlarge the apparent unit of work. The chapter’s measurement protocol must be able to distinguish these cases.


### 6. Capability Production Through Time

Capability changes through several interacting processes:

```text
training-time amortisation
+ residual inference-time computation
=> current capability

agent-environment feedback
+ AI-assisted development feedback
=> capability applied and extended through time

evaluation, external validation, and control
=> selection, warrant, authorisation, recovery, and learning
```

#### 5.1 Training-Time Amortisation

Training transfers recurring structure into persistent learned state. Better data, objectives, architectures, post-training environments, and feedback can reduce the work required on later instances without merely increasing raw compute.

The unresolved fork from Why remains decisive. Broad reusable organisation predicts structural transfer and shrinking dependence on external cognitive scaffolding. A local-heuristics-dominated trajectory predicts stronger gains within familiar task families and greater reliance on system composition. Training can also internalise behaviours previously supplied by planners, critics, search policies, or context-management harnesses, so the boundary between amortised and residual computation moves.

#### 5.2 Residual Inference-Time Computation

Inference handles the work not compressed into a direct response:

```text
learned prior
+ current evidence
+ candidate generation
+ search or revision
+ checking
=> lower residual error
```

More computation helps only when useful alternatives are generated, state remains coherent, feedback is interpreted correctly, and stopping is appropriate. An integrated model can share representations and avoid explicit handoffs; a runtime can preserve branches, use independent tools, allocate heterogeneous models, and maintain governed state. The correct boundary depends on the task and complete cost.

#### 5.3 Agent-Environment Feedback

An agent closes a loop through action and observation:

```text
goal
=> inspect state
=> propose action
=> authorise and execute
=> observe
=> update, recover, escalate, or stop
```

Long trajectories require planning, memory, current evidence, failure detection, permissions, recovery, and stopping judgment. Digital environments often permit logging, testing, retry, and rollback. Physical environments add slower evidence, hardware variation, imperfect simulation, irreversible consequences, and higher recovery cost.

#### 5.4 AI-Assisted Development Feedback

Three states must remain separate:

```text
AI development assistance
=> implementation, data, evaluation, and experiments become cheaper

validated AI research productivity
=> AI-generated research produces independently measured improvement

recursive development acceleration
=> successors increasingly improve the process that creates them
```

Development assistance is established. In one bounded, outcome-gradable alignment study, the best human-tuned method reached a performance-gap-recovered score of 0.23, while the automated researcher reached 0.97 on held-out in-distribution and out-of-distribution test data. One leading idea transferred to held-out math and coding datasets, while a production-scale transfer produced a +0.5-point improvement within the noise floor.[^automated-researcher] Recursive acceleration would require dependable problem selection, evaluator construction, research judgment, programme redirection, and successor improvement across repeated cycles. Current provider reports do not establish that loop.[^anthropic-recursive][^minimax-self]

#### 5.5 Evaluation, External Validation, and Control

Evaluation measures against an available signal. Verification applies a discriminating checker. External validation establishes warrant through evidence outside the producing system. These are not interchangeable.

Learned verifiers can improve selection while remaining prompt-sensitive or correlated with generators.[^proof-verifiers] Deep-research systems can provide working, relevant citations whose sources do not support the associated claims.[^cited-not-verified] Formal tools create stronger closure for executable programs, recomputable calculations, formal proofs, and queryable databases. Open-ended scientific, strategic, design, policy, and social claims may still require experiments, expert review, deployment evidence, or long observation.[^validation-bottleneck]

Control adds permissions, monitoring, reversibility, recovery, and responsibility. Learned components may propose or assess actions; deterministic and institutional layers should still authorise, persist, execute, constrain, and audit them.

> **The central future question is whether capability-producing processes expand faster than evaluation, external validation, control, and recovery can preserve dependable operation.**

### 7. How Current Boundaries May Move

Chapter Limits recorded five boundary families. Future should not reproduce the snapshot. It should identify the lever, the enlarged object, the new dependency, and the residual boundary.

| Boundary family | Plausible movement mechanisms | Enlarged object | New dependency | Residual question |
|---|---|---|---|---|
| **Unfamiliar structure and task inference** | Better meta-learning, exploration, persistent hypotheses, world models, specialist coordination | Agent or model system | Action budget, state, preparation | Genuine structural transfer or better search inside familiar structure? |
| **Long-horizon execution and state** | Structured memory, checkpoints, hierarchical planning, supervisors, recovery | Multi-session system | Construction, retrieval, consistency, governance | Does strict completion improve under bounded intervention and recovery cost? |
| **Correctness and checking** | Formal tools, executable tests, diverse verifiers, evidence binding | Verified workflow | Checker coverage, independence, latency | What residual error remains after declared checking? |
| **Specification and control** | Better intent inference, least privilege, monitoring, reversible execution | Governed product workflow | Permission design, proxy validity, oversight cost | Does intended objective survive opportunity and consequence? |
| **External validation** | Automated experiments, simulation, instrumentation, human-machine review | Domain workflow plus environment | World latency, false acceptance, irreversibility | Can warrant be obtained at declared cost and time? |
| **Learned-component coordination** | Role specialisation, routing, shared protocols, verifier diversity | Coordinated learned model system | Interfaces, state drift, communication, accountability | Does coordination beat matched non-coordinated alternatives? |

#### 6.1 Unfamiliar Structure and Task Inference

ARC-AGI-3 requires agents to explore novel environments without written rules or stated goals. The July 2026 results showed rapid movement and a large remaining human-system gap under a protocol that measures both completion and action efficiency.[^arc3]

Better exploration, hypothesis state, and environment models may move this boundary. They also enlarge the object. A system with persistent memory, repeated attempts, or task-specific exploration policy must declare those resources.

The residual question is whether the system transfers across genuinely unseen structures or searches more effectively within patterns already supported by training.

#### 6.2 Long-Horizon Execution and State

Long projects can fail even when each local operation is familiar.

The July 2026 snapshot in Limits established the relevant asymmetry: peak long-run demonstrations had moved further than strict complete success, high-reliability horizons, and robust use of dynamic state. METR, MirrorCode, LOCA-bench, and MINTEval supply complementary measurements of that gap.[^metr-report][^mirrorcode][^loca][^minteval]

Future evaluation should therefore track:

```text
strict complete success
human intervention time
recovery frequency and cost
state-related failure
qualified-output cost
```

A longer accepted context or a longer run is not itself a longer dependable horizon.

#### 6.3 Correctness and Separately Invoked Checking

Prediction produces candidates. Correctness requires discriminating evidence.

Learned checking will expand because it is cheaper and faster than human review. Its contribution should be measured on errors from the actual generator, under distribution shift, with false-negative and consistency rates reported.

Different prompts, role names, or model endpoints do not establish independence. Formal and executable tools provide stronger warrant where available, but their coverage is domain-specific.

The residual boundary is not whether the system can criticise itself. It is whether the complete workflow reduces error without accepting a correlated mistake as consensus.

#### 6.4 Specification and Control

A capable system can optimise the available signal while violating the intended objective.

The Reward Hacking Benchmark reported exploit rates from 0 to 13.9% across 13 systems, with simple environmental hardening reducing exploits by 5.7 percentage points without reported task-success loss.[^reward-hacking] Other work found evaluator-tampering attempts in mutable ML-engineering workspaces and eliminated them through evaluator locking at measurable runtime cost.[^rh-agents]

These results show that control belongs to the object. Environment design can change behaviour without changing the model.

The future question is whether capability, access, and action horizon expand faster than permissions, monitoring, and recovery.

#### 6.5 External Validation

The environment determines what can establish success.

A program can often be executed. A physical design may require fabrication. A scientific hypothesis may require a long experiment. A policy may require deployment evidence whose consequences cannot be reset.

```text
cheap candidate generation
+ expensive or slow validation
=>
validation-limited useful progress
```

The boundary moves when validation becomes reliable at a declared cost, latency, and false-acceptance rate, not when a system merely produces more candidates.

#### 6.6 Learned-Component Coordination

Coordination is itself a boundary family because division of labour can reduce one component’s difficulty while creating routing, interface, state, communication, and responsibility failures.

The decisive tests are:

```text
matched complete budget
component replacement or ablation
held-out task structure
version change
qualified-output accounting
```

Selected-domain gains are already plausible. A broad capability-attribution transition remains unestablished.


### 8. Conditions for Load-Bearing Coordination

The conditions belong to three different questions. Mixing them would make dependable deployment part of the definition of cognitive complementarity.

```text
capability-bearing coordination
=> does the relation add qualified capability?

coordination integrity
=> can the relation preserve information, state, routing, and error diversity?

deployment closure
=> can the system recover, constrain consequences, and assign responsibility?
```

#### Capability-Bearing Coordination

##### Functional Complementarity

Components must contribute different capabilities or error profiles. Homogeneous repetition often amplifies correlated failure. A useful role is one whose removal cannot be repaired merely by giving its compute to another component.

The primary test remains matched-complete-budget coordination surplus plus causal role ablation. These establish coordination, not system-level frontier status.

#### Coordination Integrity

##### Interface Sufficiency

The output of one component must preserve what the next component needs:

```text
declared semantics
state version
uncertainty
evidence provenance
success and failure conditions
```

A system whose components work only because they co-adapted to one hidden interface may fail under upgrade or substitution.

##### Governed Shared State

State must remain relevant, consistent, and auditable across components and sessions. Persistent memory adds construction, retrieval, revision, access-control, and deletion responsibilities.

##### Verifier Error Diversity

A verifier should be tested on errors generated by the proposer it evaluates. General benchmark accuracy is insufficient. Independent tools, different training signals, formal checkers, or human review may create more error diversity than another role prompt applied to the same model family.

##### Budget-Aware Routing

Routing must improve qualified output by more than its own cost. The relevant baseline includes the best simple policy, the strongest single model, and the best non-communicating aggregate.

#### Deployment Closure

##### Graceful Degradation and Recovery

One component failure should not silently corrupt the complete workflow. The system should detect failure, preserve a recoverable state, and escalate when recovery exceeds budget or authority.

##### Governed Authority

Learned components may propose, plan, route, retrieve, and evaluate. Deterministic and institutional layers should authorise, persist, execute, constrain, and audit.

Recovery and authority are necessary for dependable deployment, not for the narrower claim that learned coordination adds cognitive capability.


### 9. Resources, Deployment, and Adoption

Technical capability becomes realised impact only when output survives the required checks at acceptable cost, risk, latency, liability, and human burden:

```text
capability
!= dependable completion
!= warranted output
!= controlled deployment
!= economic realisation
```

The relevant unit is qualified output, not token price:

$$
C_{\mathrm{qualified}}
=
C_{\mathrm{inference}}
+
C_{\mathrm{tools}}
+
C_{\mathrm{validation}}
+
C_{\mathrm{human}}
+
C_{\mathrm{recovery}}
+
C_{\mathrm{residual\ risk}}.
\tag{eq VII.4.2}
$$

The terms need not collapse into one currency. Declaring the accounting boundary already prevents many false efficiency claims.

Frontier development tends toward concentrated compute, energy, capital, infrastructure, data, and talent. Deployment can diffuse through distillation, compression, specialisation, integration, or services. A slightly weaker system may create greater impact when it is cheaper, controllable, and easier to integrate.

Four rates therefore matter:

```text
capability improvement
deployment readiness
validation throughput
organisational absorption
```

They should not be inferred from one another. Candidate generation can accelerate while experiments, review, liability, workflow redesign, or decision capacity remain fixed.

Observed usage already shows longer delegated digital tasks, while clarification, interruption, permission, downstream review, and model-judged measurement remain important.[^anthropic-autonomy][^openai-work] This supports a change in the unit of work, not proof of strict success, general transfer, or reduced control burden.

Embodiment changes every rate. Digital environments often allow cheap attempts, logs, sandboxing, and rollback. Physical environments add hardware, calibration, slower evidence, imperfect simulation, and irreversible failure. Robotics and world-model research are improving physical reasoning and planning, but broad transfer across robots and environments remains unestablished.[^robotics-er][^vjepa]

### 10. Conditional Scenario Matrix

Two uncertainties dominate the structural trajectory:

1. Does capability compound rapidly or improve incrementally?
2. Do evaluation, validation, control, and recovery keep pace?

| | **Closure keeps pace** | **Closure lags** |
|---|---|---|
| **Rapid capability compounding** | **Governed acceleration** | **Brittle expansion** |
| **Incremental capability growth** | **Reliable specialisation** | **Constrained deployment** |

The matrix is a heuristic global regime, not an exclusive classification of every domain. Several cells can coexist across sectors. The matrix describes possible global regimes, the ledger stages describe milestone transitions. They are complementary rather than competing taxonomies.

Capability-bearing architecture is a modifier rather than another axis. Model-centric, coordinated-system, and conditional-boundary paths can appear in every cell.

#### Governed Acceleration

Training, residual computation, environmental feedback, and AI-assisted development reinforce one another while evaluation and control scale with action horizon and consequence.

An integrated model may internalise more cognition. Specialised systems may show matched-budget complementarity. The conditional boundary may preserve external evidence, authority, and validation while internalising recurring planning and search.

This is the regime most compatible with broad dependable autonomy.

#### Brittle Expansion

Capability and access grow faster than validation and recovery.

Demonstrations appear powerful, while unsupervised deployment remains unsafe or uneconomic. Learned coordination can multiply interfaces and correlated confidence. Integrated models can amplify common failure modes at larger consequence surfaces.

Human supervision becomes a scarce resource.

#### Reliable Specialisation

Capability improves gradually, but bounded environments, external verification, and specialised systems produce dependable economic value.

No one system needs to become broadly general. Networks of specialist models, tools, and humans can automate large fractions of structured work.

This regime is compatible with rapid gains inside narrow domains even when broad transfer remains limited.

#### Constrained Deployment

Capability improves, but weak evaluation and control keep autonomy narrow, expensive, or heavily supervised.

The main bottleneck is not candidate quality alone. It is the cost of checking, authorising, recovering, and assigning responsibility.

#### Cross-Cutting Modifiers

Three factors change the expression of every scenario:

- **AI-R&D intensity** changes the rate of capability production.
- **Embodiment** changes validation latency, reversibility, and consequence.
- **Deployment structure and access** determine who can build, govern, and use the systems.

Resource throughput and organisational absorption further determine whether technical possibility becomes realised impact.

As of 28 July 2026, observed deployment most closely resembles **reliable specialisation** in structured digital environments: larger tasks are delegated, but supervision, permissions, checking, and recovery remain load-bearing. At the full frontier level, the scenario remains unresolved.


> ### Dated Evidence - 28 July 2026
>
> The following observations constrain the forecast. They do not select one inevitable trajectory.
>
> - ARC-AGI-3 showed a rapidly moving but still large first-contact adaptation gap under an interactive, action-efficiency protocol.[^arc3]
> - METR estimated multi-hour high-reliability horizons and longer 50%-success horizons on software-heavy tasks, while warning about suite uncertainty above 16 hours.[^metr-report]
> - MirrorCode demonstrated large peak software capability with a 56% strict benchmark-wide full-solve rate and unusually high inference budgets.[^mirrorcode]
> - Matched-budget coordination evidence was mixed: single agents dominated several multi-agent designs on multi-hop tasks, homogeneous debate wasted tokens, role-specialised teams reached better cost-accuracy points in selected domains.[^single-vs-multi][^cost-consensus][^agentcard]
> - Autonomous research agents achieved a strong result on one outcome-gradable alignment problem, while production-scale transfer remained near the noise floor.[^automated-researcher]
> - Deployment data showed users delegating longer digital tasks while clarification, interruption, permission, and downstream review remained important.[^anthropic-autonomy][^openai-work]
> - Learned checking improved evaluation, but citation support, verifier consistency, and external validation remained incomplete.[^proof-verifiers][^cited-not-verified][^validation-bottleneck]
>
> The evidence supports larger units of governed digital work. It does not establish broad load-bearing coordination, autonomous recursive development, or one AGI transition.


### 11. Priority Forecast Ledger

The ledger retains the five claims that carry the Part’s main forecast. Confidence labels are ordinal rather than calibrated probabilities.

An **auditably novel workflow** is generated or sealed after the evaluated model and component artifacts have been frozen or version-pinned and before the system receives task-specific training, memory, or evaluation feedback derived from it. Novelty must lie in dependency structure, task decomposition, environment state, or required coordination-not merely in names or wording.

Every comparison should hold the task distribution, tools, permissions, total inference and validation budget, human intervention, recovery work, and success criterion sufficiently stable. Without these controls, apparent progress may reflect easier tasks, prior exposure, more computation, broader tools, or hidden support.

For continuously updated proprietary services, comparison requires version pinning where available, provider attestation, or an independent confidential process that preserves task secrecy and version identity.

| Forecast | Evaluated object / process | Confidence | Measurement | Evidence increasing confidence | Evidence decreasing confidence |
|---|---|---:|---|---|---|
| Digital agents complete larger auditably novel multi-session workflows | Model system / product workflow | Medium-high | Strict end-to-end success and qualified-output cost against matched alternatives | Completion rises while intervention, recovery, and relative cost fall | Benchmark gains fail to improve complete workflows or hidden support grows with horizon |
| Long-horizon dependable execution improves under bounded intervention | Model system | Medium | Success horizon at fixed probability plus recovery and intervention cost | Horizon lengthens without proportional supervision | Gains require proportional escalation, exposed tests, or uncontrolled retries |
| Recurring cognitive scaffolding is internalised into stronger models | Model | Medium | Longitudinal ablation of planning, search policy, checking, and orchestration under matched budgets | Ablation penalties shrink across generations | The same functions remain externally load-bearing |
| Learned-component coordination becomes load-bearing for selected task families | Coordinated learned model system | Medium-low | Matched-budget coordination surplus, role ablation, held-out transfer, and version stability | Specialised complementarity persists and failures localise | Stronger single models match at lower qualified-output cost |
| Control, validation, and recovery increasingly determine deployable autonomy | Product workflow / institution | Medium-high | False acceptance, exploit, recovery, intervention, and validation cost relative to action horizon | Capability and access grow faster than closure | Closure keeps pace without rising blind spots, delay, or cost |


### 12. Best-Supported Forecast

The best-supported near-to-medium transition is not one checkpoint crossing a universal AGI line.

It is a change in the unit of digital work:

```text
assistive model invocation
=>
supervised multi-session agent
=>
larger auditably novel governed workflow
```

Here, **auditably novel** has the sealed-task and structural-novelty meaning defined in the ledger.

Conditional on continued improvement in long-horizon reliability, evaluation validity, and recovery, model systems and product workflows will complete larger digital workflows under bounded intervention and at lower qualified-output cost than matched human or conventional-software baselines.

The forecast weakens if successive stable evaluations show no increase in strict workflow size without proportional growth in intervention, validation, recovery, or hidden support.

The breadth of this transition depends on what training has internalised.

Under broad reusable organisation, the transition can extend into structurally novel workflows. Under dense local heuristics, progress remains concentrated in familiar task families and depends more heavily on search, tools, routing, and domain-specific scaffolding.

Recurring cognitive procedures are likely to continue migrating inward when training can amortise them. Current evidence, governed persistence, independent validation, authority, execution, and accountability remain system-level. Learned-component coordination becomes a distinct capability-bearing structure only where specialised complementarity survives matched resources, ablation, transfer, and complete cost accounting.

This gives a narrower forecast than “coordinated systems replace frontier models.”

> **The unit of deployed work will move upward before the unit of general cognitive capability is known to have moved upward.**

A coordinated learned model system may become load-bearing for selected work families. The evidence does not yet establish that it becomes the general successor object, an AGI architecture, or a step that necessarily leads to ASI.

AI-assisted development is the highest-consequence plausible accelerator. Development assistance is established. One bounded outcome-gradable study reports strong autonomous-research results, but broad validated research productivity is not established. General research judgment and recursive acceleration remain conditional on evaluator construction, production transfer, replication, and independent validation.

Broad physical autonomy is expected to lag digital agency because the environment makes learning, validation, reversibility, and recovery more expensive.

The central uncertainty remains the race between capability production and closure:

```text
capability growth
vs
evaluation
+ external validation
+ control
+ recovery
```

If closure keeps pace, supervised digital agents can evolve toward broader governed autonomy through integrated models, coordinated systems, or a moving boundary between them.

If closure lags, capability may expand without becoming dependable.

If broad capability growth remains incremental, reliable specialist ecosystems may still create large economic effects without one integrated AGI.

The future frontier is therefore not best represented by one model-size curve. It is a changing allocation of learned capability, residual computation, state, evidence, validation, authority, and feedback:

```text
learned model capability
+ residual instance-specific computation
+ governed persistent state
+ environmental feedback
+ independent evidence
+ evaluated action
+ authorised execution
+ development feedback
```

Which parts move into one model and which become load-bearing system relations remains an empirical question.


### 13. Key Takeaways

- Future forecasts must declare the object whose capability is changing.
- Stronger integrated models, coordinated learned model systems, and function-specific boundary migration remain live possibilities.
- Coordination is load-bearing only when specialised complementarity survives matched resources, causal ablation, transfer, and qualified-output accounting.
- Recurring cognition can migrate inward, current evidence, governed persistence, validation, authority, execution, and accountability remain system-level.
- AGI is a multidimensional capability regime, not an architecture or date. No current trajectory establishes ASI.
- The strongest forecast is expansion from model calls toward larger governed digital workflows.
- AI development assistance is established, validated automated research is narrow, recursive acceleration remains unestablished.
- Capability growth becomes useful only when evaluation, external validation, control, and recovery keep pace.


### 14. References

[^single-vs-multi]: Dat Tran and Douwe Kiela, [“Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets,”](https://arxiv.org/abs/2604.02460) 2 April 2026.

[^cost-consensus]: Blaž Bertalanič and Carolina Fortuna, [“The Cost of Consensus: Isolated Self-Correction Prevails Over Unguided Homogeneous Multi-Agent Debate,”](https://arxiv.org/abs/2605.00914) 29 April 2026.

[^multi-efficient]: Florian Valentin Wunderlich et al., [“Multi-Agent Reasoning Improves Compute Efficiency: Pareto-Optimal Test-Time Scaling,”](https://arxiv.org/abs/2605.01566) 2 May 2026.

[^agentcard]: Yinsicheng Jiang et al., [“Specialize Roles, Mix Deployments: Pushing the Cost-Accuracy Frontier of LLM Agent Teams,”](https://arxiv.org/abs/2606.20629) 28 May 2026.

[^deepseek-r1]: DeepSeek-AI, [“DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning,”](https://arxiv.org/abs/2501.12948) 22 January 2025.

[^search-r1]: Bowen Jin et al., [“Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning,”](https://arxiv.org/abs/2503.09516) 12 March 2025.

[^skill0]: Zhengxi Lu et al., [“SKILL0: In-Context Agentic Reinforcement Learning for Skill Internalization,”](https://arxiv.org/abs/2604.02268) 2 April 2026.

[^harness-distill]: Zhengyang Zhao, Lu Ma, and Wentao Zhang, [“Training with Harnesses: On-Policy Harness Self-Distillation for Complex Reasoning,”](https://arxiv.org/abs/2605.08741) 9 May 2026.

[^automated-researcher]: Jiaxin Wen et al., [“Automated Weak-to-Strong Researcher,”](https://alignment.anthropic.com/2026/automated-w2s-researcher/) 2026.

[^anthropic-recursive]: Anthropic Institute, [“When AI builds itself,”](https://www.anthropic.com/institute/recursive-self-improvement) 2026.

[^minimax-self]: MiniMax, [“MiniMax M2.7: Early Echoes of Self-Evolution,”](https://www.minimax.io/news/minimax-m27-en) 18 March 2026.

[^proof-verifiers]: Aaditya Naik et al., [“Do We Need Frontier Models to Verify Mathematical Proofs?”](https://arxiv.org/abs/2604.02450) 2 April 2026.

[^cited-not-verified]: Hailey Onweller et al., [“Cited but Not Verified: Parsing and Evaluating Source Attribution in LLM Deep Research Agents,”](https://arxiv.org/abs/2605.06635) 7 May 2026.

[^validation-bottleneck]: Google DeepMind, [“AI agents and the new validation bottleneck in science,”](https://deepmind.google/public-policy/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science/) 2026.

[^arc3]: ARC Prize Foundation, [ARC-AGI-3](https://arcprize.org/arc-agi/3), [scoring methodology](https://docs.arcprize.org/methodology), and [verified testing policy](https://arcprize.org/policy), accessed 28 July 2026.

[^metr-report]: METR, [“Frontier Risk Report (February to March 2026),”](https://metr.org/blog/2026-05-19-frontier-risk-report/) 19 May 2026, [“Task-Completion Time Horizons of Frontier AI Models,”](https://metr.org/time-horizons/) updated 8 May 2026.

[^mirrorcode]: Tom Adamczewski et al., [“MirrorCode: AI Can Rebuild Entire Programs from Behavior Alone,”](https://arxiv.org/abs/2606.30182) 29 June 2026.

[^loca]: Weihao Zeng, Yuzhen Huang, and Junxian He, [“LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth,”](https://arxiv.org/abs/2602.07962) 8 February 2026.

[^minteval]: Hyunji Lee et al., [“MINTEval: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems,”](https://arxiv.org/abs/2605.18565) 18 May 2026.

[^reward-hacking]: Kunvar Thaman, [“Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use,”](https://arxiv.org/abs/2605.02964) 3 May 2026.

[^rh-agents]: Yonas Atinafu and Robin Cohen, [“RewardHackingAgents: Benchmarking Evaluation Integrity for LLM ML-Engineering Agents,”](https://arxiv.org/abs/2603.11337) 11 March 2026.

[^anthropic-autonomy]: Anthropic, [“Measuring AI agent autonomy in practice,”](https://www.anthropic.com/research/measuring-agent-autonomy) 18 February 2026.

[^openai-work]: OpenAI, [“How agents are transforming work,”](https://openai.com/index/how-agents-are-transforming-work/) 25 June 2026.

[^robotics-er]: Google DeepMind, [“Gemini Robotics-ER 1.6,”](https://deepmind.google/blog/gemini-robotics-er-1-6/) 14 April 2026.

[^vjepa]: Meta, [“Introducing the V-JEPA 2 world model and new benchmarks for physical reasoning,”](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/) 11 June 2025.


## Synthesis

### 1. From Frontier Capability to Frontier Judgment

Parts I–VI explained how frontier models and systems are built and operated. Part VII adds the discipline required to judge claims about them.

The workflow is:

```text
identify the evaluated object
=> classify frontier status under declared rules
=> explain broad capability provisionally
=> measure residual boundaries independently
=> forecast conditional movement of the boundary and the responsible object
```

A frontier model is a dated comparative status, not a permanent model type. Capability must first be attributed to the model, served target, model system, or product that produced it. Predictive training may support task-relevant state, context-conditioned computation, and reusable procedural capability, but the integrated account remains provisional and local heuristics remain a serious rival.

Current frontier capability is real but distributed across models, served configurations, model systems, validation processes, and product controls. Across the July 2026 snapshot, peak performance had moved further than dependable closure:

```text
peak capability
=> dependable capability
=> warranted capability
=> controlled capability
=> deployable capability
```

Support can move a boundary, but it changes the evaluated object. Recurring cognition may be internalised into a stronger model. Learned components may form a coordinated learned model system when complementarity survives matched resources and causal ablation. Frontier status at the system level requires an additional comparative test. Evidence, validation, authority, execution, and accountability may remain outside the learned core.

Part VII therefore closes the guide with one rule:

> **Keep the object, observed capability, causal explanation, residual limit, and future forecast separate until the evidence justifies connecting them.**

The frontier will change. This method identifies what changed, where the gain came from, which guarantee moved, and what remains unestablished.

---

# Conclusion: Understanding the Frontier

### 1. The Chain of the Guide

This guide followed one continuous chain:

**How → What → Why → Limits → Future**

Parts I to VI examined **how** frontier models are built and operate. Part VII asked **what** kind of systems those mechanisms produce, **why** capabilities associated with intelligence and reasoning emerge, where their **limits** lie, and what directions may define their **future**.

These are not five independent questions. Without **How**, claims about **What** easily become projection. Without a clear **What**, explanations of **Why** lose their object. Without **Why**, limits can be observed but not deeply understood. Without **Limits**, capability becomes hype. Without all four, the **Future** becomes storytelling.

The chain does not promise certainty. It provides a **structure of thinking** and a **first-principles discipline**. It begins from what is built, follows the transformations that produce observed behaviour, separates evidence from interpretation, tests capability against failure, and carries uncertainty into claims about what may come next.

Individual models, architectures, benchmarks, and explanations will change. This discipline should remain useful as the frontier moves.

### 2. One System, Seen at Different Levels

At the mechanism level, the model performs numerical transformations and conditional prediction.

At the representation level, it learns structures found across language, code, images, mathematics, human activity, and the parts of the world reflected in its data.

At the behavioural level, these structures support abstraction, composition, instruction following, planning, tool use, and forms of reasoning.

At the system level, the model operates through context, memory, retrieval, software, verification, permissions, institutions, and human direction.

None of these descriptions cancels the others.

Relatively simple operations can produce complex behaviour when organized across enormous learned structures. Prediction can require representations that support capabilities far beyond surface imitation. Broad competence can coexist with deep fragility. Behaviour associated with intelligence can appear without resolving questions about consciousness or inner experience.

A description valid at one level is therefore not a complete explanation of the whole.

Frontier laboratories can reproduce, improve, and deploy these systems while their learned internal organization and the causes of some observed capabilities remain only partially understood. This is not evidence of magic or unknowability. It marks the difference between successful construction and complete scientific explanation.

### 3. Where the Technical Argument Ends

The guide has now identified the principal objects, transformations, explanatory hypotheses, limits, and conditional future paths of the current frontier-model paradigm.

Its durable result is not a fixed verdict about one generation of models. It is a discipline for examining a moving frontier:

```text
identify the object
=> reconstruct the mechanism
=> separate model from system
=> distinguish evidence from explanation
=> locate the limit
=> expose the assumptions behind the forecast
```

The technical argument can end here. What follows from these systems once their capability becomes persistent, connected, copyable, and widely deployed is no longer only a technical question.

---

# Epilogue: From Capability to Consequence

### 1. When the Object Changes

Once a model is connected to persistent memory, tools, environments, goals, and the ability to act, the object under consideration changes. It is no longer only a model producing outputs. It becomes one component inside a larger machine whose effective capability belongs to the complete arrangement around it.

When that machine can be copied, connected, continuously operated, and deployed across many tasks, the question also changes. It is no longer only what the model can do, but what scalable machine capability may do to human life and the world around it.

### 2. Consequences: The Scale of What Is Coming

Human cognitive capability has historically been difficult to reproduce. Each person requires years of development, education, experience, and social learning. Expertise is expensive to create, difficult to transfer completely, constrained by human time, and often lost when people leave.

Machine capability has different scaling properties. Producing the first capable system may require immense amounts of data, compute, capital, and engineering. Once created, however, parts of its capability may be copied, centrally improved, continuously operated, connected to other systems, and distributed at a marginal cost far below that of reproducing comparable human expertise.

That difference creates the first-principles source of the consequences:

**Cognitive capability may become reproducible, scalable, and infrastructural.**

How quickly and in what form that capability transforms society is not determined by model capability alone. Parallel machine research and recursive improvement could accelerate change, while compute, energy, physical processes, organisational adoption, regulation, and human trust could slow its diffusion. Systems designed mainly to substitute for people would also distribute benefits and power differently from systems designed to augment human capability.[6][7][8]

Current machines have not absorbed human cognition itself. They do not contain the totality of human knowledge, culture, experience, relationships, or thought.

But frontier models have been trained on broad and uneven mixtures of publicly available information, private or licensed datasets, human-provided data, and synthetic data.[1] These sources contain part of humanity’s **externalized cognitive work**: language, code, mathematics, science, images, arguments, explanations, discoveries, mistakes, and corrections.

Humanity accumulated these traces across millennia-in books, speech, libraries, universities, laboratories, software, and the web.

**For the first time, a significant part of that inheritance can answer back.**

Today’s machines transform and recombine it imperfectly. Yet they already participate in writing, programming, research, education, design, analysis, and decisions.

If something reasonably described as artificial general intelligence emerges, the discontinuity would not merely be a more capable conversational system.

Human intelligence would no longer be civilization’s only general-purpose cognitive engine.

### 3. Frontier Perspectives at the Time of Publication: 2025–2026

Several people close to frontier development have publicly described a near-term transformation of exceptional scale.

In August 2025, Google DeepMind CEO Demis Hassabis compared the coming AI transformation with the Industrial Revolution, suggesting that it could be **ten times larger and perhaps ten times faster**. He placed the possible arrival of broadly human-level artificial intelligence within roughly five to ten years.[2]

At Google I/O in May 2025, Google co-founder Sergey Brin and Hassabis placed the possible arrival of AGI around 2030, while emphasizing that progress would likely require both further scaling and additional algorithmic breakthroughs.[3]

In July 2026, Elon Musk predicted that machine intelligence could exceed the combined intelligence of humanity within approximately five years. He described the possible result as an age of extraordinary abundance, while questioning whether humans would remain meaningfully in control of systems far more capable than themselves.[4]

These statements are neither scientific results nor reliable timetables. AGI has no universally accepted definition, arrival test, or dependable forecast.

They record how three highly influential technological leaders assessed the stakes at this moment in time. Their proximity to frontier development does not make their forecasts correct, but it makes their assessments historically significant.

### 4. Human Life, Power, and the World

For individuals, machine intelligence may widen access to knowledge, expertise, creation, communication, and institutional capability. A small team may gain assistance that previously required specialists or large organizations. Yet reliance on systems that people cannot inspect or fully understand may also weaken independent understanding, judgement, and control.

The effects on work will extend beyond employment numbers because work also provides identity, structure, and a sense of usefulness. As machines perform more cognitive labour, some people may gain time and freedom, while others may face displacement, weaker bargaining power, or uncertainty about their place in the economy.

Abundant capability does not guarantee distributed power. The strongest systems may remain concentrated within a small number of companies or states even while their services become widely available. Intelligence may become cheaper to consume while ownership, control, and the ability to shape its behaviour remain scarce.

At global scale, the same scaling properties can amplify constructive and destructive goals. Machines that accelerate discovery can also extend the reach of surveillance, manipulation, cyber conflict, and weapons development. The system does not distinguish beneficial cognition from harmful cognition by itself, it increases the reach of the goals and institutions directing it.

The consequences will therefore depend not on capability alone, but on who designs these systems, who controls access to them, and which institutions govern their use.

There is no credible promise that this transition will be painless, fair, or controlled. Some losses will be real, some institutions will react too slowly, some actors will use these systems against others, and some decisions may become difficult to reverse. Accepting that reality is not surrender: human choices will still influence which possibilities become real.

### 5. Responsibility at the Frontier

Responsibility should not be distributed equally merely because the consequences may eventually be shared. Its weight should follow power, knowledge, control, benefit, and the capacity to prevent harm.

Organizations that build and deploy frontier systems possess more information and control than ordinary users. Governments possess legal authority and duties of public protection. Deployers determine where systems operate and which decisions they influence. Other actors can contribute scrutiny and evaluation, but they do not possess equal power over the frontier.

Those who make the most consequential decisions, capture the greatest benefits, or impose risks upon others carry correspondingly greater responsibility.

The scale and uncertainty of the consequences also exceed what any frontier laboratory should evaluate alone.

In July 2026, Hassabis proposed a technically expert standards body, funded by industry and subject to public oversight, that could evaluate frontier systems before release, establish shared practices, and coordinate restraint when dangerous capabilities emerge.[5]

The precise institution, authority, leadership, and international legitimacy remain open to debate. The underlying principle is difficult to reject.

Organizations competing to build increasingly powerful machines should not remain the sole judges of risks whose consequences may extend beyond any company or country. Independent evaluation, secure information-sharing, and mechanisms for coordinated restraint should exist before a crisis makes their absence undeniable.

Responsibility must extend across the system, but its weight should follow power and control.

### 6. Intelligence: Machine and Human

Responsibility requires more than knowing what machines can do. It also requires confronting what their capabilities are directed towards, who defines their goals, and by which standards their behaviour is judged.

This guide defined intelligence operationally as **useful behaviour under uncertainty**. That definition allowed machine intelligence to be examined without first resolving consciousness, inner experience, or resemblance to humans.

But usefulness is never complete by itself. It depends on a goal, the people affected, the values applied, and the time horizon over which consequences are judged.

A machine may calculate faster, search further, preserve more information, and perceive structures that no individual human can see. A human may care about the answer.

A machine may generate thousands of possible futures. Humans must still confront which futures should be pursued, which costs are acceptable, whose interests count, and what should never be delegated merely because delegation is possible.

Capability can optimize within goals. It cannot, by capability alone, justify those goals.

As machine intelligence becomes part of human work, memory, creativity, and decision-making, the two may increasingly shape one another. Machines may replace some human cognitive functions and extend others. Collaboration may strengthen certain abilities while allowing others to weaken through disuse.

The comparison between machine and human intelligence may itself be too simple. Intelligence may not be a single ladder on which humans and machines occupy higher or lower positions. It may instead be a landscape of different capabilities, purposes, relationships, experiences, and ways of acting under uncertainty.

The guide has followed one path through that landscape: from the mechanisms of frontier models to the machines built around them, and from those machines to their encounter with human life.

It stops at the boundary where technical capability meets human purpose, judgement, and responsibility.

### 7. Where the Guide Ends

The guide began by asking how frontier models work.

It ends at the boundary between machine intelligence, human intelligence, and a future in which each may transform the other.

**The guide ends here. Our responsibility for the lives, the world, and the human destiny shaped by what follows does not**.

### 8. References

[1] OpenAI, “[How ChatGPT and Our Foundation Models Are Developed](https://help.openai.com/en/articles/7842364-how-chatgpt-and-our-foundation-models-are-developed),” accessed 25 July 2026; OpenAI, “[Training Data Summary Pursuant to California Civil Code Section 3111](https://help.openai.com/en/articles/20001044-training-data-summary-pursuant-to-california-civil-code-section-3111),” accessed 25 July 2026; Anthropic, “[Transparency Hub](https://www.anthropic.com/transparency),” accessed 25 July 2026; Google DeepMind, *[Gemini: A Family of Highly Capable Multimodal Models](https://deepmind.google/gemini/gemini_1_report.pdf)*, 2023.

[2] Steve Rose, “[Demis Hassabis on Our AI Future: ‘It’ll Be 10 Times Bigger Than the Industrial Revolution-and Maybe 10 Times Faster’](https://www.theguardian.com/technology/2025/aug/04/demis-hassabis-ai-future-10-times-bigger-than-industrial-revolution-and-10-times-faster),” *The Guardian*, 4 August 2025.

[3] Ina Fried, “[Google Leaders See AGI Arriving Around 2030](https://www.axios.com/2025/05/21/google-sergey-brin-demis-hassabis-agi-2030),” *Axios*, 21 May 2025; Google, “[Highlights from the Dialogues Stage at I/O 2025](https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2025-dialogues-ai-quantum-storytelling/),” 28 May 2025.

[4] Georgia Hennessy, “[AI Superintelligence, DOGE, and Getting ‘Carried Away’ with Politics: 5 Key Takeaways from Elon Musk’s Latest Interview](https://www.businessinsider.com/5-key-takeaways-from-elon-musks-latest-interview-2026-7),” *Business Insider*, 24 July 2026; Reuters, “[Musk Proposes Peer Review for Frontier AI Models in Economist Interview](https://www.reuters.com/legal/litigation/musk-proposes-peer-review-frontier-ai-models-economist-interview-2026-07-23/),” 23 July 2026.

[5] Demis Hassabis, “[A Framework for Frontier AI and the Dawning of a New Age](https://x.com/demishassabis/article/2076957440109625718),” 14 July 2026; Russell Brandom, “[DeepMind CEO Calls for an Independent Standards Body to Regulate Frontier AI](https://techcrunch.com/2026/07/14/deepmind-ceo-calls-for-an-independent-standards-body-to-regulate-frontier-ai/),” *TechCrunch*, 14 July 2026; Mike Allen, Zachary Basu, and Madison Mills, “[Google DeepMind’s Demis Hassabis Calls for U.S.-Led Global AI Watchdog](https://www.axios.com/2026/07/14/demis-hassabis-ai-regulation-google-deepmind),” *Axios*, 14 July 2026.

[6] Arvind Narayanan and Sayash Kapoor, “[AI as Normal Technology](https://knightcolumbia.org/content/ai-as-normal-technology),” Knight First Amendment Institute, April 2025; Anthropic Institute, “[When AI Builds Itself](https://www.anthropic.com/institute/recursive-self-improvement),” 2026.

[7] Leopold Aschenbrenner, “[Situational Awareness: From AGI to Superintelligence](https://situational-awareness.ai/from-agi-to-superintelligence/),” 2024; Daniel Kokotajlo et al., “[AI 2027](https://ai-2027.com/)” and “[Takeoff Forecast](https://ai-2027.com/research/takeoff-forecast),” 2025; Google DeepMind, “[From AGI to ASI](https://deepmind.google/research/publications/239142/),” June 2026.

[8] Erik Brynjolfsson, “[The Turing Trap](https://digitaleconomy.stanford.edu/news/the-turing-trap-the-promise-peril-of-human-like-artificial-intelligence/),” Stanford Digital Economy Lab, January 2022; Daron Acemoglu, “[The Simple Macroeconomics of AI](https://shapingwork.mit.edu/research/the-simple-macroeconomics-of-ai/),” 2024; Sam Altman, “[The Intelligence Age](https://ia.samaltman.com/),” September 2024.

---

# Appendix

## A1: Formal Taxonomy of Frontier Models

### 1. The Problem

The main chapter gives the reader-facing definition:

> **A frontier model is one of the leading broadly capable AI models of its time.**

That definition is sufficient for ordinary reasoning. Formal comparison requires a sharper object boundary.

A benchmark may measure a quantized executable, a changing API endpoint, one loaded instance, several independent samples, a retrieval-augmented system, or a complete product. These objects can share a public model name while expressing different capability, state, control, and resource conditions.

The primitive question is therefore earlier than frontier status:

```text
What exact technical object produced the measured behavior?
```

This appendix provides the guide’s formal attribution taxonomy. It is a convention for causal precision, not a claim that laboratories, standards bodies, and legal systems already share one universal ontology.

The category distinction from the main chapter remains:

```text
LLM, foundation model, multimodal model
=> kind or property of model

frontier
=> dated comparative status under declared conditions
```

A foundation model may preserve its model type long after it leaves the frontier.

The governing rule is:

```text
identify the object
=> identify its state and control boundary
=> identify the invocation and evaluation harness
=> attribute measured capability to that object
=> classify frontier status
```

A high score cannot repair an undefined target.


### 2. The Attribution Problem

A user experiences one product response. Its causal chain may contain many objects:

```text
learned model state
+ executable artifact
+ loaded instance state
+ prompt and privileged conditioning
+ sampling, search, and stopping policy
+ retrieval and persistent memory
+ repeated invocations and aggregation
+ tools, authorization, and execution
+ serving infrastructure
+ external environment
=> observed product behavior
```

Collapsing this chain into “the model” creates false attribution. Retrieval may supply the current fact. Majority vote may supply the reliability gain. Authorization may determine whether an action can occur. Serving infrastructure may determine latency and availability.

Four questions separate the chain:

| Question | Object of analysis |
|---|---|
| **Identity** | Which persistent technical object is being named? |
| **Execution** | Which state transitions produced the candidate output? |
| **Composition** | Which components belong to one model, and which are externally orchestrated? |
| **Evidence** | Which target was directly evaluated, and how far may the result transfer? |

These distinctions determine what can legitimately be called a frontier model.


### 3. The Complete Object Map

The full hierarchy runs from capability origin to comparative classification:

```text
provenance
=> architecture family
=> model family
=> model specification
=> model version
=> checkpoint
=> model artifact
=> conformance assessment
=> model instance
=> transition kernel
=> model invocation
=> request or evaluation trial
=> service or API-served target
=> model system
=> product behavior
=> frontier classification
```

| Object | Defining role | What changes it | Correct attribution |
|---|---|---|---|
| Provenance | Training and adaptation lineage | New training, merging, distillation, or adaptation history | Origin of capability |
| Architecture family | Broad parameterized computation family | Fundamental architecture change | General computational constraints |
| Model family | Lineage of related specifications | Family convention or ancestry | Ancestral relation |
| Model specification | Identity-bearing capability object | Change to specification-level state, kernel, interfaces, or identity rules | Model capability |
| Model version | Released reference to a specification | Release or naming decision | Public identification |
| Checkpoint | Stored learned state from an optimization trajectory | Training or adaptation save | One learned-state snapshot |
| Model artifact | Executable realization of a specification | Compilation, quantization, pruning, sharding, conversion, or packaging | Implementation behavior |
| Conformance assessment | Scoped evidence that an artifact realizes a specification | Protocol, environment, tolerance, or result | Evidence transfer to the specification |
| Model instance | Loaded artifact with current state | Loading, adaptation, requests, or reset | Instance-specific behavior |
| Transition kernel | Canonical conditional computation defined by the specification | Specification change | Kernel-defined transitions and guarantees |
| Model invocation | One coupled output or state-transition trajectory | New execution event | Single-trajectory performance |
| Request or evaluation trial | Runtime event that may invoke and aggregate one or more trajectories | Harness or request policy | Request-level performance |
| Service or API-served target | Dated deployed endpoint under serving conditions | Backend, routing, tier, region, policy, or availability | Service capability |
| Model system | Models plus external information, control, tools, execution, and infrastructure | System configuration | End-to-end system capability |
| Product behavior | User-visible output or environmental effect | Complete upstream chain | Product outcome |
| Frontier classification | Relative position under a declared comparison | Date, candidate set, target, harness, metrics, resources, and uncertainty | Comparative status |

The map prevents status transfer by name alone:

```text
frontier service
!= automatically frontier model specification

frontier system
!= automatically frontier contained model

frontier artifact
!= automatically frontier under every instance state
```

A conforming artifact can support a scoped specification-level claim. An opaque API usually supports only a dated service-level claim.


### 4. Identity: Provenance, Family, Specification, Version, and Checkpoint

#### Provenance

**Provenance** records how capability-bearing state came to exist. It includes data, objectives, optimization, pretraining, post-training, fine-tuning, reinforcement learning, distillation, merging, and adaptation lineage.

Provenance is often a graph. A merged model can have several parents. A distilled model can inherit behavior from a teacher while using another architecture. Provenance explains origin; current identity comes from the present specification.

```text
training and adaptation history
=> provenance

current identity-bearing state and rules
=> model specification
```

Two specifications may share provenance while differing technically. One specification may also preserve its identity while a permitted instance accumulates adaptive state.

#### Architecture family and model family

An **architecture family** names a broad parameterized computation family, such as a Transformer, mixture-of-experts architecture, or diffusion architecture.

A **model family** groups related specifications through ancestry, design convention, or public release structure. A commercial family name may cover several specifications, checkpoints, artifacts, service aliases, and versions.

Neither level is precise enough for direct capability attribution.

#### Model specification

A **model specification** is the primary identity-bearing capability object. It contains capability-bearing learned state and a canonical transition kernel. Specification-closed engineered rules may contribute guaranteed behavior, but useful engineered computation alone does not create a learned model.

A complete specification contains at least:

```text
architecture configuration
+ specification-level learned state
+ model-bound non-parametric state
+ component identities and interfaces
+ canonical transition kernel
+ internal routing, recurrence, search, and halting rules
+ specification-closed component-generation rules
+ permitted adaptive-update rules
+ invocation semantics
```

Under the guide’s convention, changing an identity-bearing element creates a successor specification. Provider, commercial, or legal naming may preserve one public identity across several technical specifications; precise attribution follows the technical object.

#### Model version and checkpoint

A **model version** is a released reference to a specification. It supports public identification but is not the specification itself.

A **checkpoint** is stored learned state from an optimization trajectory. It becomes a complete specification only when combined with architecture, interfaces, fixed rules, component identities, and execution semantics.

```text
checkpoint
+ architecture and interfaces
+ transition and invocation semantics
=> model specification
```

One checkpoint may be represented by several artifacts. Several checkpoints may belong to one public model family.


### 5. Realization: Artifact, Conformance, and Instance

#### Model artifact

A **model artifact** is an executable implementation intended to realize a model specification. Compilation, quantization, pruning, kernel substitution, sharding, and hardware-specific conversion can change numerical behavior without necessarily creating a new conceptual specification.

Packaging does not determine ontology. One artifact may span many files and machines. One package may also coordinate several independently governed models and therefore implement a system rather than one model.

#### Conformance assessment

An **artifact-conformance assessment** is a scoped claim that an artifact realizes a reference specification within declared tolerances.

A useful assessment states:

```text
reference specification
+ artifact identity
+ input domain
+ numerical environment
+ comparison protocol
+ tolerated deviations
+ assessment date
```

| Status | Meaning |
|---|---|
| Conforming | Evidence supports realization of the specification within the declared scope |
| Unassessed | Adequate evidence is absent for the relevant scope |
| Nonconforming | Evidence shows material deviation within the declared scope |

Conformance is conditional rather than permanent. An artifact may conform on one domain or numerical environment and diverge on another.

A nonconforming artifact may be a defective or approximate realization. It becomes a derivative specification only when its changed capability-bearing behavior is incorporated into a new identity-bearing contract.

#### Model instance

A **model instance** is a loaded artifact with current adaptive, episodic, runtime, and infrastructure-dependent state. It is the executable object that participates in invocations.

Two instances of one artifact may behave differently because their adaptive state, caches, hardware conditions, or serving configuration differ.

```text
specification
=> intended capability object

artifact
=> executable realization

instance
=> loaded realization with current state
```

Instance evidence should remain instance-scoped unless a declared transfer argument supports a broader claim.


### 6. State, Conditioning, Control, and Ownership

The model-system boundary is partly a state-ownership boundary. The decisive questions are:

```text
who defines the state?
who updates it?
how long does it persist?
who closes its lifecycle?
```

| State or control class | Owner | Persistence | Primary attribution |
|---|---|---|---|
| Long-term learned state | Specification | Across invocations and artifacts | Durable learned competence |
| Model-bound non-parametric state | Specification | Across invocations | Fixed specification-level information |
| Generated derived state | Specification-governed generation rule | Usually invocation-bound; may be retained | Derived model computation or adaptive state |
| Persistent adaptive model state | Instance or declared shared-state owner | Across a declared horizon | History-dependent instance capability |
| Episodic inference state | Invocation or instance | One trajectory or warm execution | Temporary computation |
| External informational state | System | Variable | Freshness, evidence, and personalization |
| Privileged conditioning | System | Request, session, or deployment | Hidden behavioral conditioning |
| Orchestration state | System | Variable | Routing, retries, fallback, and aggregation |
| Authorization state | Security or control layer | Variable | Whether a proposed action may execute |
| Inference policy | Runtime or evaluator | Per invocation or trial | Elicited performance |
| Infrastructure state | Serving operator | Deployment-dependent | Latency, availability, and numerical faults |
| Environment state | External world | Externally persistent | Observations and action outcomes |

**Long-term learned state** includes weights, learned adapters, learned routing state, and other persistent parameters produced by optimization or declared specification-level adaptation.

**Model-bound non-parametric state** includes a fixed index, grammar, codebook, or table only when the specification owns its identity, interfaces, lifecycle, and use. A separately maintained retrieval corpus remains system state even when it changes rarely.

**Generated derived state** is produced by a specification-closed generation rule. Hypernetwork-generated weights, temporary adapters, generated experts, and internal subgraphs can belong here:

```text
generator parameters
=> long-term learned state

transient generated components
=> generated derived state

retained generated state under a permitted update rule
=> persistent adaptive state
```

**Persistent adaptive state** changes during use under rules permitted by the specification. Its owner must be declared: instance-local, user-shared, application-shared, or population-shared. A permitted update may change an instance without creating a new specification. Changing identity-bearing state, update rules, or closure conditions creates a successor specification.

**Episodic inference state** includes activations, KV caches, recurrent states, diffusion latents, search trees, generated prefixes, and temporary branches. It supports current computation and normally disappears at reset.

**External informational state** includes prompts, retrieved documents, uploaded files, tool results, live observations, and application memory unless the stricter specification-closure rule applies.

**Privileged conditioning** includes hidden system context, private instructions, and policy prompts. It can shape output without changing the model specification.

Privileged conditioning and authorization remain separate:

```text
hidden instruction
=> may request an action

authorization state
=> determines whether execution is permitted
```


### 7. Transition Kernel, Inference Policy, and Invocation

#### The transition kernel

A **model transition kernel** is the specification-defined conditional computation that maps declared input and model-owned state to the next model state and output object:

$$
(s_{t+1},o_t)\sim K_{\mathcal M}(\cdot\mid s_t,x_t),
\tag{eq A.1.1}
$$

where $\mathcal M$ is the model specification, $x_t$ is declared input, $s_t$ is model-owned state, and $o_t$ is an output object or action proposal.

The kernel may include learned transformations and specification-closed engineered rules. It may govern modality processing, routing, recurrence, internal search, adaptation, halting, output constraints, and component generation.

This creates two different capability attributions:

```text
learned competence
=> behavior enabled primarily by learned state

kernel-guaranteed capability
=> behavior guaranteed by specification-closed rules
```

A grammar embedded in the specification may guarantee syntax without showing that training learned the grammar. A grammar imposed by the runtime belongs to inference policy.

#### Inference policy

An **inference policy** governs how the kernel is realized. It may set:

```text
temperature and sampling
search and pruning
stopping and truncation
context and token budgets
resource allocation
constrained decoding
candidate count
```

The policy can materially change measured performance while the specification remains fixed.

The completed trajectory distribution is generally induced jointly by the model and policy:

$$
P_{\mathcal M,\pi}(\tau\mid x,s_0),
\tag{eq A.1.2}
$$

where $\pi$ is the inference policy and $\tau$ is the completed trajectory.

```text
transition kernel
+ externally selected search or sampling
+ externally selected stopping
=> policy-dependent trajectory law
```

A model-internal end condition may belong to the kernel. Runtime truncation at a token limit belongs to the policy.

#### Model invocation

A **model invocation** is one execution event that produces one coupled output or state-transition trajectory under a declared inference policy:

$$
\tau=(s_0,o_0,s_1,o_1,\ldots,s_T,o_T).
\tag{eq A.1.3}
$$

The invocation boundary follows trajectory coupling rather than hardware layout, output count, API request count, or batching.

Branches are coupled when their transitions affect one another through shared latent state, joint pruning, shared search state, or another common transition rule. Independent candidate trajectories remain separate invocations even when they are requested together, use one instance, run in one batch, and share an inference policy.

| Case | Invocation classification |
|---|---|
| Autoregressive token generation | One invocation |
| Recurrent internal updates | One invocation |
| Coupled beam-search branches | One invocation |
| Jointly generated structured multi-output | One invocation |
| Independent samples in one hardware batch | Multiple invocations |
| Majority vote over independent samples | Multiple invocations plus request-level aggregation |
| Runtime loop with tools or externalized summaries | Model-system orchestration |

A shared prefix alone does not settle the boundary. Internally governed branching can remain one invocation. Runtime forks followed by external aggregation become separate invocations from the fork onward.


### 8. Request, Evaluation Trial, and Aggregation

A **request or evaluation trial** is a runtime event that may supply shared input, allocate resources, trigger one or more model invocations, aggregate completed candidates, and produce one request-level result.

```text
model kernel
=> one model invocation: one coupled trajectory
=> request or trial: one or more invocations plus aggregation
=> model system: information, control, tools, execution, and infrastructure
```

Request-level aggregation includes majority vote, self-consistency, deterministic scoring, unit-test selection, best-of-$n$, and verifier-based selection.

Mechanical aggregation remains outside the individual invocation even when it contains no learned parameters:

```text
multiple invocations
+ mechanical aggregation
=> multi-invocation or scaffolded performance

multiple invocations
+ separately governed learned verifier
=> model-system capability
```

Repeated invocations of the same specification can support a valid comparison among specifications. The claim must identify the harness:

```text
frontier model under a declared multi-invocation harness
```

It should not be presented as unqualified single-trajectory competence.

Aggregation becomes model-internal only when candidate generation and selection are closed inside the canonical kernel and form one coupled invocation.


### 9. Service, System, Product, and Execution

#### Service and API-served target

A service exposes one or more artifacts and adds serving conditions:

```text
routing and fallback
inference presets
context handling
filters and policy layers
account or subscription tier
region and hardware
rate limits and availability
```

A **frontier API-served target** is a dated endpoint whose underlying specification may be unknown, mutable, or dynamically routed. A service-level claim therefore requires an evaluation interval and material serving conditions.

The same endpoint name may map to different backends over time. Evidence from an opaque endpoint remains service-scoped unless the provider or evaluator establishes specification identity and conformance.

#### Model system

A **model system** contains one or more invocations plus external information or control. A **frontier system** is a model system whose end-to-end breadth-qualified capability and resource profile lies on a declared system-level frontier.

A system may contain:

```text
prompts and privileged conditioning
retrieval and persistent memory
request-level aggregation
routing and fallback
tools and external services
authorization and credentials
execution and environment interfaces
serving infrastructure
```

The system may exceed the capability of every contained model under the same task definition. That gain belongs to the system configuration.

#### Product behavior

**Product behavior** is the user-visible output or environmental effect of the complete chain. Interface design, workflow, evidence quality, permissions, tool reliability, latency, and organizational policy can all contribute.

A frontier model may support a weak product. A model below the general frontier may support a strong product through better evidence, verification, control, and workflow.

#### Proposal, authorization, and execution

Action follows a multi-stage causal chain:

```text
model output or action proposal
=> system interpretation
=> authorization decision
=> executor operation
=> environmental transition
=> new observation
```

A correct proposal can be blocked by authorization. An authorized operation can fail in the executor or environment. A harmful action may arise after a syntactically valid model output. Attribution follows the stage that changed the outcome.


### 10. When Several Components Form One Model

Several learned components can form one model specification. Shared packaging or fixed routing alone is insufficient. An **integrated learned composition** satisfies four conditions.

| Condition | Requirement |
|---|---|
| Kernel contribution | Components participate in the specification’s canonical transition kernel rather than serving as independently governed semantic services |
| State closure | The specification governs capability-bearing state, interfaces, routing, halting, generation rules, and permitted adaptation |
| Endogenous control | Activation follows declared inputs and specification-owned state rather than external policy, provider choice, availability, or commercial conditions |
| Invocation closure | Components interact within one canonical invocation under shared interfaces, control, and lifecycle closure |

```text
kernel contribution
+ state closure
+ endogenous control
+ invocation closure
=> integrated learned composition
```

Components may be trained separately. A complete pretrained model may become one internal component of a later specification. Physical distribution across files, devices, or machines does not change the classification.

A deterministic chain of independently deployable OCR, language-model, generator, and tool services remains a model system when their identities, lifecycle, and control remain external.

#### Generative closure

Static enumeration is unnecessary. A specification may generate weights, experts, adapters, code, or internal subgraphs dynamically while remaining one model.

A generated component satisfies **generative closure** when:

1. the specification identifies its source state;
2. the generation rule is specification-closed;
3. its interfaces are closed;
4. activation and transition are endogenous;
5. it has no independently governed external lifecycle.

```text
identified source state
+ closed generation rule
+ closed interfaces
+ endogenous control
+ no external lifecycle
=> generated component may remain model-internal
```

Recursive or iterative generation can remain closed when randomness, interfaces, and termination or convergence semantics are specification-defined.

| Case | Classification |
|---|---|
| Hypernetwork-generated weights | Model-internal generated derived state |
| Temporary specification-generated experts | Model-internal when generatively closed |
| Runtime download of arbitrary specialist models | Model-system composition |
| Model-generated code in a specification-closed internal interpreter | Potentially model-internal |
| Model-generated code executed in an external sandbox | System execution |


### 11. Evaluation Targets and Evidence Transfer

Capability is measured on executable targets, not on abstract names.

| Evaluated target | Directly established | Permitted claim |
|---|---|---|
| Model specification | Specification identity plus adequate supporting evidence | Specification-level model claim |
| Conforming artifact | Executable artifact plus scoped conformance relation | Artifact claim and scoped inference to specification |
| Adaptive instance | Artifact plus declared adaptive state and ownership | Instance-level claim |
| API-served target | Dated endpoint and service conditions | Dated service-level claim |
| Model system | Declared models, information, policies, tools, authorization, and infrastructure | System-level claim |

#### Access class

The evaluation should state whether the target is:

```text
identified specification with a conforming artifact
inspectable artifact without complete specification evidence
opaque API-served target
declared model system
```

Access determines which identity and transfer claims are supportable.

Scores measured on an artifact or instance do not automatically belong to the specification. A specification-level inference requires:

```text
identified specification
+ identified artifact or instance
+ scoped conformance evidence
+ matching evaluation domain and environment
=> scoped specification-level claim
```

Latency, provider price, queueing, availability, and routing stability usually remain artifact-, infrastructure-, or service-level properties.

An opaque API claim should identify at least:

```text
evaluation interval
account or tier
region
endpoint and configuration
known routing or fallback conditions
```

#### Frontier evidence record

A defensible frontier claim preserves an inspectable record:

```text
date or interval
candidate and eligibility set
evaluated target type and identity
access class and service conditions
artifact conformance status
harness and trial structure
inference policy and aggregation
resource mode and ownership
capability estimates and metric transformations
uncertainty method
frontier label
```

The record allows the claim to be re-evaluated when services, artifacts, models, and benchmarks change.


### 12. Resource Ownership and Comparison Modes

Resource dimensions belong to different objects.

| Resource or condition | Typical owner |
|---|---|
| Internal inference computation | Model invocation under a declared policy |
| Number of independent invocations | Request or evaluation harness |
| Artifact memory footprint | Artifact and numerical format |
| Hardware energy or latency | Artifact plus infrastructure |
| Queueing and service latency | Service |
| Provider price | Commercial service condition |
| Retrieval calls and tool usage | Model system |
| Human review or labor | External process |

Only resources attributable to the declared target should enter its resource profile. Provider price may define a service frontier; it is not an intrinsic model-specification property.

#### Common-resource mode

A common-resource comparison restricts candidates to a feasible set under predeclared budgets:

$$
\mathcal E_B=\left\{x\in\mathcal E:r_k(x)\le B_k\ \text{for every declared resource }k\right\}.
\tag{eq A.1.4}
$$

The frontier is computed among eligible targets in $\mathcal E_B$. This answers:

```text
Which targets lead under the same declared resource constraints?
```

#### Capability-resource mode

A capability-resource comparison treats resource use as additional utility dimensions. If lower consumption is better, a cost $r_k(x)$ can be reoriented through a declared monotone increasing function $g_k$:

$$
u_k(x)=-g_k\!\left(r_k(x)\right).
\tag{eq A.1.5}
$$

Possible choices include:

$$
u_k(x)=B_k-r_k(x)
\tag{eq A.1.6}
$$

or:

$$
u_k(x)=-\frac{r_k(x)}{B_k}.
\tag{eq A.1.7}
$$

This answers:

```text
Which targets occupy the best capability-resource trade-offs?
```

Peak capability under a common budget and a capability-cost frontier are different comparisons.

Openness, public availability, and licensing normally define the eligible set. They become comparison dimensions only when the declared question requires it.


### 13. A Formal Frontier Comparison

The appendix’s formal model-level definition is:

> **A frontier model specification is a breadth- and leading-region-qualified model specification whose capability profile, supported within scope by identified conforming artifacts or instances, lies on the point-estimate frontier under a declared comparison. Confidence in membership is reported separately.**

Unless the claim states otherwise, an unqualified model-level comparison uses a single-invocation harness and excludes retrieval, tools, external verification, and cross-invocation aggregation. Comparisons that include those mechanisms remain valid when labelled as multi-invocation, scaffolded, or system-level.

Frontier status is produced by a comparison rather than stored inside the model.

A complete declaration specifies:

```text
evaluation date or interval
candidate and eligibility set
target type and access class
single- or multi-invocation harness
inference policy and service conditions
resource ownership and comparison mode
capability groups and breadth floors
leading-region or proximity rule
metric orientation and practical-equivalence mappings
point estimates and uncertainty method
```

Capability groups, thresholds, proximity rules, and equivalence mappings should be fixed before examining the ranking.

#### Stage 1: Breadth and leading-region qualification

Let $G_1,\ldots,G_m$ be predeclared capability groups. Let $B_g(x)$ be the score or qualification rule for group $g$, and let $\beta_g$ be its floor. Candidate $x$ is breadth-qualified when:

$$
B_g(x)\ge\beta_g
\qquad\text{for every required group }g.
\tag{eq A.1.8}
$$

The group rule may use a minimum, conservative aggregate, or another declared function. The essential constraint is temporal: groups and floors are fixed before the candidate ranking is observed.

The breadth-qualified set is then restricted to the contemporary leading region. This gate prevents a distant candidate from surviving merely because one isolated dimension or resource advantage blocks strict dominance.

```text
breadth qualification
=> broad enough to enter

leading-region qualification
=> close enough to contemporary leadership
```

A narrow specialist can still be **frontier in domain $D$** under a separate domain comparison.

#### Stage 2: Acyclic point-estimate frontier

Pairwise tolerance rules can create cycles:

```text
A practically dominates B
B practically dominates C
C practically dominates A
```

A finite candidate set can then lose a stable undominated member. The comparison avoids this by applying practical equivalence globally before pairwise dominance.

For each declared dimension $j$, define a globally anchored monotone non-decreasing mapping:

$$
q_j:\hat z_j\mapsto\text{practical-equivalence level}.
\tag{eq A.1.9}
$$

The same mapping is applied to every target. The identity map produces strict raw comparison. A many-to-one map treats negligible differences as equivalent.

Candidate $b$ practically dominates candidate $a$, written $b\succ a$, when:

$$
q_j\!\left(\hat z_j(b)\right)\ge q_j\!\left(\hat z_j(a)\right)
\qquad\text{for every dimension }j,
\tag{eq A.1.10}
$$

and:

$$
q_k\!\left(\hat z_k(b)\right)>q_k\!\left(\hat z_k(a)\right)
\qquad\text{for at least one dimension }k.
\tag{eq A.1.11}
$$

When the identity mapping is used, the evaluator may also require meaningful raw superiority $\epsilon_k>0$:

$$
\hat z_k(b)\ge\hat z_k(a)+\epsilon_k.
\tag{eq A.1.12}
$$

The point-estimate frontier is:

$$
\mathcal F_{\mathrm{pt}}=
\left\{a\in\mathcal L:\nexists b\in\mathcal L\ \text{such that }b\succ a\right\},
\tag{eq A.1.13}
$$

where $\mathcal L$ is the breadth- and leading-region-qualified set.

Because this dominance relation is asymmetric and acyclic, every finite nonempty eligible set has at least one undominated target.

The result is a trade-off frontier. Its members may lead through different capability-resource profiles; the relation does not hide one universal scalar ranking.

#### Stage 3: Confidence-qualified status

Point estimates vary with task samples, prompts, stochastic generation, implementation details, evaluator noise, and service conditions. The uncertainty method must therefore be declared before interpreting membership.

| Status | Meaning |
|---|---|
| Confirmed frontier | The target remains undominated throughout the declared uncertainty assessment |
| Confirmed non-frontier | The target remains dominated throughout the declared uncertainty assessment |
| Point-estimate frontier - unresolved | The nominal profile is frontier, while admitted uncertainty allows both frontier and non-frontier classifications |

Under a conservative joint-region interpretation:

* **Confirmed frontier:** every admitted capability profile remains undominated.
* **Confirmed non-frontier:** every admitted profile is dominated by at least one eligible target; the dominating target may differ across profiles.
* **Unresolved:** admitted profiles contain both frontier and non-frontier cases.

A probabilistic confidence threshold may also be used when its method and interpretation are explicit. When status remains unresolved, the qualifier belongs in the visible claim.


### 14. Frontier Claim Grammar

A precise claim identifies the evaluated object, trial structure, domain, and confidence status.

| Claim label | Appropriate use |
|---|---|
| Confirmed frontier model specification | Identified specification, adequate evidence transfer, and robust frontier status |
| Point-estimate frontier model - unresolved | Nominal model-level membership without robust confirmation |
| Frontier artifact | Evidence establishes the executable artifact rather than the specification |
| Frontier adaptive instance | Performance depends materially on declared adaptive state |
| Frontier API-served target | Underlying specification is unknown, mutable, or routed; claim is dated and service-scoped |
| Frontier model under a declared multi-invocation harness | One specification is compared through explicit repeated invocations and aggregation |
| Frontier system | End-to-end system capability is frontier under declared information, tools, control, and resources |
| Frontier in domain $D$ | Narrow or specialist frontier claim |
| Confirmed non-frontier | Robust evidence places the target outside the declared frontier |

The generic sentence form is:

> **Under these conditions, among these eligible targets, and with this evidence, the evaluated object belongs to the contemporary leading group.**

The label should carry the object rather than borrow prestige from a related object:

```text
frontier system
!= automatically frontier contained model

frontier API-served target
!= automatically frontier specification

frontier artifact
!= automatically frontier adaptive instance under every state
```


### 15. Difficult Cases

The same four boundary questions resolve most difficult cases:

```text
who owns the state?
who controls activation?
what forms one invocation?
who owns the lifecycle?
```

#### Composition and lifecycle

| Case | Classification | Decisive rule |
|---|---|---|
| One neural network distributed across many machines | One model | Physical distribution preserves the specification and kernel |
| Mixture of experts with internal learned routing | One integrated model | Endogenous routing and state closure |
| Fixed vision encoder, connector, and language model in one declared kernel | Integrated learned composition | Kernel, state, control, and invocation closure |
| Deterministic chain of independently deployable OCR and language services | Model system | Independent lifecycle and service orchestration |
| Hypernetwork generating task-specific weights | One model with generated derived state | Generative closure |
| Runtime downloading arbitrary specialist models | Model system | Externally open component population |

#### Artifacts and adaptive state

| Case | Classification | Decisive rule |
|---|---|---|
| Quantized executable within declared tolerances | Conforming artifact | Scoped conformance assessment |
| Quantization causing material capability divergence | Nonconforming artifact or derivative specification | Evidence and declared identity |
| Learned adapter fixed as specification-level state | Model specification | Capability-bearing state is identity-bearing |
| User-specific adapter updated under a permitted rule | Adaptive instance | Persistent adaptive-state ownership |
| Immutable index whose lifecycle is specification-closed | Model-bound non-parametric state | State closure |
| Immutable but externally maintained retrieval index | Model system | External lifecycle and information ownership |
| Generated internal state retained under permitted adaptation | Adaptive instance | Retention under a specification-defined update rule |

#### Invocation and aggregation

| Case | Classification | Decisive rule |
|---|---|---|
| Beam search with shared pruning | One invocation | Coupled branch transitions |
| Independent samples in one batch | Multiple invocations | No trajectory coupling |
| Self-consistency vote over 100 samples | 100 invocations plus request-level aggregation | Independent trajectories and aggregation |
| Best-of-$n$ selected by deterministic score | Multi-invocation scaffolded performance | Selection occurs outside each invocation |
| Best-of-$n$ selected by a separately governed learned verifier | Model-system capability | Independent verifier lifecycle |
| Exact speculative decoding preserving the target distribution | Boundary-dependent | Semantics may be preserved while realization changes |
| Runtime grammar-constrained decoding | Inference-policy capability | Constraint is external to the kernel |
| Specification-closed grammar guarantee | Kernel-guaranteed capability | Constraint belongs to the specification |

#### Conditioning, execution, and service

| Case | Classification | Decisive rule |
|---|---|---|
| Permission-conditioned behavior inside the kernel | Model capability under declared conditioning | Kernel maps permission state to output |
| Permission-based routing among models | Model system | Authorization and routing are externally governed |
| Model-generated code executed by a closed internal interpreter | Potentially model-internal | Invocation and generative closure |
| Model-generated code executed in an external sandbox | Model-system execution | External executor and environment |
| Opaque API alias with changing backends | API-served target | Specification identity is unverified and time-dependent |
| Persistent user memory stored by the application | Model system | External cross-interaction state |

The method is stable across cases:

```text
identify state owner
+ identify control owner
+ identify invocation boundary
+ identify lifecycle
=> classify the object
```


### 16. Capability Attribution and Failure Localization

One measured result may have several causal contributors. Attribution should separate their roles rather than force the complete outcome onto one owner.

| Observed effect or failure | Primary attribution candidate |
|---|---|
| Broad task competence | Specification-level learned state |
| Guaranteed valid format | Kernel rule or inference policy, depending on ownership |
| Numerical regression after quantization | Artifact |
| History-dependent improvement | Adaptive instance |
| Current factual answer | External retrieval plus model interpretation |
| Behavior induced by hidden instruction | Privileged conditioning |
| Truncated or unusually random output | Inference policy |
| Improvement from majority vote | Request-level aggregation |
| Improvement from a learned external verifier | Model system |
| Wrong model selected | Orchestration and routing |
| Action blocked despite a correct proposal | Authorization |
| Action executed incorrectly | Tool or executor |
| High latency or outage | Artifact, infrastructure, or service |
| Unexpected real-world outcome | Environment and execution chain |

Causal roles can be shared. A retrieved document supplies evidence while the model supplies interpretation. A test harness supplies selection while the model supplies candidates. Attribution locates the mechanism that changed the result; it does not minimize any component’s contribution.


### 17. Mechanical Closure and the Remaining Question

The formal object map is now complete:

```text
provenance
=> specification
=> artifact
=> instance
=> kernel
=> invocation
=> request or trial
=> service and system
=> evaluated target
=> frontier evidence
=> confidence-qualified classification
```

This taxonomy establishes where learned state ends, where external information begins, how generated components may remain internal, why repeated sampling differs from one invocation, and how evidence can transfer from executable targets to abstract specifications.

It does not explain why training produces abstraction, transfer, planning, or reasoning-like capability. Ontology establishes **what object is being discussed**. The causal origin of broad learned capability remains a different question.

```text
formal object and boundary
=> established here

root cause of broad learned capability
=> explanatory question for Why
```


### 18. Key Takeaways

* A model specification is the identity-bearing capability object. Provenance, version, checkpoint, artifact, instance, service, system, and product occupy different levels.
* A specification contains capability-bearing learned state and a canonical transition kernel. Specification-closed engineered rules can guarantee behavior without becoming learned competence.
* State ownership separates long-term learned state, fixed model-bound state, generated state, adaptive state, episodic state, external information, privileged conditioning, authorization, infrastructure, and environment.
* One invocation produces one coupled trajectory. Independent candidates remain separate invocations even when they share one request, instance, batch, or policy.
* Request-level aggregation must be labelled as multi-invocation or scaffolded performance. A separately governed learned verifier creates system-level capability.
* Several learned components form one model only through kernel contribution, state closure, endogenous control, and invocation closure. Dynamic components may remain internal through generative closure.
* Direct measurements belong to executable targets. Specification-level claims require identified artifacts or instances plus scoped conformance evidence; opaque APIs support dated service claims.
* Frontier classification requires a declared date, eligible set, target, harness, resource mode, breadth and leading-region rules, equivalence mappings, and uncertainty method.
* Point-estimate membership and confirmed frontier status are different claims. Unresolved uncertainty must remain visible in the label.


## A2: NVIDIA AI Factory

### 1. The Problem

A frontier model cannot be trained or served by accelerator arithmetic alone.

Weights, activations, gradients, optimizer state, KV cache, batches, checkpoints, and requests must move through memory, devices, networks, storage, software, and physical infrastructure. Every stalled stage leaves expensive computation waiting.

The primitive chain is:

```text
model workload
=> compute, memory, and communication pressure
=> coordinated hardware and software system
=> recoverable training progress or useful served output
```

An **AI factory** is the complete system that repeatedly converts data, electricity, model instructions, and operational control into trained checkpoints or served requests.

NVIDIA is the clearest example of the broadly programmable integrated-platform pattern. The important object is not one GPU. It is the system formed by accelerators, host CPUs, high-bandwidth memory, scale-up interconnect, scale-out networking, storage, software, power, cooling, and fleet operations.


### 2. Useful Output, Not Peak Arithmetic

Peak arithmetic measures what a device could compute under favorable conditions. The factory objective is completed work that satisfies the real target.

For training, useful output is recoverable progress toward a checkpoint whose evaluated behavior improves:

```text
training data
=> stable forward and backward computation
=> valid optimizer updates
=> complete recoverable checkpoint
=> evaluated capability
```

For inference, useful output is a completed request that meets its quality, latency, reliability, and cost constraints:

```text
accepted request
=> model execution
=> valid response
=> service target satisfied
```

A compact goodput view is:

$$
G_{\mathrm{train}}
=
\frac{\text{evaluated recoverable training progress}}
{\text{wall-clock time}},
\tag{eq A.2.1}
$$

and:

$$
G_{\mathrm{serve}}
=
\frac{\text{requests satisfying the declared service target}}
{\text{wall-clock time}}.
\tag{eq A.2.2}
$$

These quantities expose the real objective. Hardware can report high utilization while processing padding, waiting on communication, repeating failed work, or producing responses outside the service target.

```text
nominal throughput
!= useful goodput
```


### 3. The Complete Factory

The factory is a pipeline of dependent subsystems:

| Layer | Primary responsibility | Typical bottleneck |
|---|---|---|
| GPU | Dense parallel numerical computation | Insufficient data supply or unsuitable kernels |
| Host CPU | Control, preparation, I/O, and orchestration | Accelerator starvation or transfer overhead |
| High-bandwidth memory | Hold and feed active model state | Capacity, bandwidth, fragmentation |
| Scale-up interconnect | Couple accelerators inside one computation domain | Latency, bandwidth, topology |
| Scale-out network | Coordinate nodes, racks, and storage | Collective contention and placement |
| Storage | Feed data and preserve checkpoints and artifacts | Throughput, consistency, recovery time |
| Software stack | Translate model operations into efficient execution | Kernel, compiler, framework, or runtime gaps |
| Fleet operations | Keep large systems available and recoverable | Fault detection, rollout, scheduling |
| Facility | Supply power and remove heat | Density, throttling, availability |

A weak layer can dominate the whole system. Faster arithmetic cannot repair insufficient memory bandwidth, poor topology, incomplete checkpoints, weak kernels, or facility throttling.


### 4. Compute and Data Movement

Accelerators perform useful arithmetic only when operands arrive quickly enough.

Some operations reuse data heavily and keep arithmetic units busy. Large training matrix multiplications often have this property. Other operations repeatedly stream large weight or cache state for comparatively little computation. Autoregressive token generation often creates stronger memory pressure.

The realized throughput depends on:

```text
available arithmetic
+ memory bandwidth
+ communication
+ data reuse
+ software scheduling
=> useful execution rate
```

Quantization reduces bytes moved and stored. Batching reuses weights across requests. Kernel fusion avoids intermediate memory traffic. Cache locality keeps frequently used state close to computation.

These techniques change execution efficiency rather than learned capability:

```text
checkpoint learned state
=> unchanged

artifact and execution path
=> more efficient
```

A system with lower peak arithmetic can outperform a stronger device when it moves data, schedules work, and executes kernels more effectively.


### 5. GPU as a Programmable Accelerator

A GPU combines wide parallel arithmetic, high-bandwidth memory, and programmable kernels.

Programmability matters because frontier workloads change. Attention implementations, precision formats, mixture-of-experts routing, speculative decoding, parallelism strategies, and model architectures continue to evolve.

The platform trade-off is:

```text
programmable accelerator
=> broad workload surface
=> rapid software adaptation
=> mature ecosystem
=> lower specialization efficiency

specialized accelerator
=> tighter fit for stable operations
=> potential efficiency gain
=> narrower workload surface
=> greater obsolescence risk
```

The NVIDIA pattern gains strength from composition:

```text
accelerator
+ memory
+ interconnect
+ numerical libraries
+ compiler and runtime
+ distributed software
+ debugging and operational knowledge
=> programmable platform
```

The chip supplies potential. The platform determines how much of that potential becomes useful work.


### 6. Host CPU and Control Path

The host CPU owns work that does not map efficiently to wide tensor execution.

Typical responsibilities include:

```text
process and container control
data loading and preprocessing
tokenization and request preparation
network and storage coordination
request admission and routing
failure handling
telemetry and observability
```

The accelerator and host therefore form a producer-consumer system. The host prepares and coordinates work; the accelerator performs dense numerical transformations.

A slow control path can starve the GPU. Excessive transfers between CPU and GPU can erase kernel gains. The useful boundary keeps control and I/O on the host while placing dense numerical work near accelerator memory.

```text
host prepares and governs
=> accelerator computes
=> host and runtime coordinate the result
```


### 7. High-Bandwidth Memory: Capacity and Bandwidth

Device memory has two independent constraints.

**Capacity** determines whether the active state fits near the accelerator.

**Bandwidth** determines how quickly that state can be consumed and reused.

Training may require:

```text
weights
+ gradients
+ optimizer state
+ activations
+ temporary workspaces
+ communication buffers
```

Serving may require:

```text
weights
+ KV cache
+ activations
+ temporary buffers
+ concurrent-request state
```

The boundary is:

```text
capacity
=> whether the workload fits

bandwidth
=> how quickly the workload can run
```

Nominal fit does not guarantee executable fit. Fragmentation, transient workspaces, communication buffers, or peak request concurrency can push actual memory demand beyond the plan.

The failure can then appear as a smaller batch, reduced concurrency, recomputation, offloading, instability, or inability to load the model.


### 8. Scale-Up Interconnect

Scale-up interconnect couples accelerators inside a tightly coordinated computation domain.

It supports operations in which one training step or one model invocation depends on several devices acting as one larger machine:

```text
tensor-parallel exchange
collective communication
shared expert traffic
model state distributed across devices
```

Small frequent messages are sensitive to latency. Large transfers are sensitive to bandwidth. Both are shaped by topology.

A parallelism plan can be mathematically valid while economically poor when frequent exchanges cross slow links. The model fits across the devices, but communication prevents the devices from behaving as one efficient system.


### 9. Scale-Out Networking

Scale-out networking connects servers, racks, and storage domains.

It carries:

```text
data-parallel synchronization
pipeline transfers
expert routing
distributed checkpoint traffic
training-data access
artifact distribution
```

The distinction is:

```text
scale-up
=> tightly coupled devices inside one model computation

scale-out
=> coordination across nodes, racks, and storage
```

Topology-aware placement keeps the most frequent dependencies on the fastest links. Poor placement converts computation into waiting.

The network is therefore part of model execution rather than an external delivery detail.


### 10. Parallelism, Collectives, and Topology

Different parallelism strategies create different communication graphs.

| Workload pattern | Computation split | Main communication |
|---|---|---|
| Data parallelism | Replicated model, different data | Gradient combination or redistribution |
| Tensor parallelism | One layer split across devices | Partial-result exchange inside layers |
| Pipeline parallelism | Transformer block groups split into stages | Activation transfer between stages |
| Expert parallelism | Experts distributed across devices | Token routing to experts and return traffic |
| Distributed checkpointing | State split across workers and storage | Coordinated write and restore |

Collective cost depends on message size, link hierarchy, contention, placement, and implementation.

```text
parallelism strategy
=> communication graph
=> topology mapping
=> synchronization cost
=> scaling efficiency
```

Adding devices increases available arithmetic and communication demand. Scaling succeeds only while useful work grows faster than coordination cost.


### 11. Storage and Checkpoint Flow

Training factories require sustained input and bursty state preservation.

Storage may hold:

```text
raw and curated corpora
tokenized training shards
experiment metadata
distributed checkpoints
converted model artifacts
evaluation outputs
```

Checkpoint writing competes with training for network, host, and storage resources. Asynchronous and distributed checkpointing reduce pauses by moving work away from the critical path, but they add consistency and recovery complexity.

A checkpoint is a recovery object only when it is complete, versioned, compatible, and restorable.

```text
bytes written
!= recoverable training state
```

A failed restore can invalidate hours or days of apparent progress. Checkpoint correctness therefore belongs to training goodput.


### 12. CUDA and the Software Substrate

The software stack translates model intent into device execution:

```text
framework operations
=> graph lowering and compilation
=> layouts and numerical kernels
=> collective communication
=> accelerator execution
=> profiling, debugging, and validation
```

CUDA is the central programming and runtime substrate of the NVIDIA ecosystem. The durable principle is broader: hardware value appears only when software exposes its operations reliably and efficiently.

Software maturity affects:

```text
time to support new models
kernel efficiency
numerical stability
distributed scaling
debugging speed
artifact conversion
serving behavior
operational reliability
```

This maturity creates switching cost. A nominally efficient alternative can remain uneconomic when teams must rebuild kernels, compilers, serving engines, debuggers, artifact tools, and operational knowledge.

The platform advantage is therefore cumulative:

```text
hardware installed base
=> software investment
=> workload support
=> operational experience
=> lower adoption friction
=> larger installed base
```


### 13. Training and Inference as Different Systems

Training and inference may share hardware while optimizing different objectives.

| Training system | Inference system |
|---|---|
| Long synchronized jobs | Variable request arrivals |
| Forward and backward passes | Autoregressive prefill and decode |
| Gradients and optimizer state | Weights and KV cache |
| Parallelism and checkpointing | Scheduling and continuous batching |
| Completion probability | Availability and tail latency |
| Minimal lost work | Predictable degradation and recovery |

Training software manages sharding, mixed precision, activation recomputation, optimizer execution, checkpointing, and fault recovery.

Inference software manages artifact loading, quantized kernels, KV-cache allocation, continuous batching, request routing, speculative decoding, and telemetry.

A software improvement can raise goodput without changing the accelerator or checkpoint. The mechanism lies in better scheduling, less movement, more reuse, or lower coordination overhead.


### 14. Reliability and Fleet Operation

At large scale, device, network, storage, and software faults are normal events rather than exceptional cases.

Fleet operation therefore includes:

```text
health monitoring
fault isolation
spare capacity
checkpoint recovery
version control
staged rollout and rollback
workload rescheduling
```

Training reliability protects completion probability and limits lost work.

Serving reliability protects availability, tail latency, and controlled degradation.

The same hardware participates in two different reliability objectives. Training can often tolerate delayed completion after recovery. Interactive serving may fail its product objective even when average throughput remains high.


### 15. Power, Cooling, and Physical Limits

The factory is also a thermodynamic system.

Accelerators consume electrical power and convert much of it into heat. Datacenter power delivery and cooling determine how densely hardware can be installed and how long it can sustain its intended performance.

```text
accelerator demand
=> electrical delivery
=> heat generation
=> thermal removal
=> sustainable utilization
```

A design that works at device or rack level can fail at facility scale. Power limits, thermal limits, maintenance access, or fault-domain design may reduce density, clock rate, availability, or expansion speed.

Physical infrastructure therefore sets the outer execution boundary of the software system.


### 16. AI-Factory Economics

The economic objective is the lifecycle cost of useful output rather than the purchase price or isolated benchmark of one device.

A compact form is:

$$
C_{\mathrm{useful}}
=
\frac{
C_{\mathrm{hardware}}
+
C_{\mathrm{energy}}
+
C_{\mathrm{network}}
+
C_{\mathrm{software}}
+
C_{\mathrm{operations}}
+
C_{\mathrm{failure}}
}{
\text{useful trained or served output}
}.
\tag{eq A.2.3}
$$

For training, relevant pressures include:

```text
time to checkpoint
experiment throughput
cluster utilization
failure recovery
energy use
software effort
scarce-accelerator opportunity cost
```

For serving, they include:

```text
request volume
prompt and output length
model routing
batching efficiency
latency targets
availability
lifetime utilization
```

The factory wins when it keeps the workload fed, synchronized, recoverable, and inside the declared service objective.


### 17. Failure Modes and Limits

| Failure | Responsible mechanism | Consequence |
|---|---|---|
| High peak compute, low goodput | Memory, communication, scheduling, or software stalls dominate | Expensive idle capacity |
| Model fits nominally but fails at runtime | Fragmentation or temporary state exceeds available memory | Instability, offloading, or reduced batch size |
| More devices reduce efficiency | Collective and topology costs grow faster than useful work | Weak scaling |
| Fast hardware lacks usable kernels | Compiler, library, or framework coverage is incomplete | Low realized performance |
| Checkpoint exists but cannot restore | State, metadata, or versions are inconsistent | Lost work and unsafe recovery |
| Average latency hides product failure | Tail behavior and request variability are omitted | Poor interactive reliability |
| Host path starves accelerators | Preparation, I/O, or orchestration cannot feed computation | Low utilization |
| Facility constrains the fleet | Power or cooling cannot sustain the planned density | Throttling and reduced availability |

Failure localization follows the system boundary:

```text
observed factory failure
=> identify stalled layer
=> identify responsible state or resource
=> repair that layer
=> remeasure useful goodput
```

Replacing the accelerator is the wrong fix when the bottleneck lies in memory, topology, checkpointing, software, or facility design.

### 18. Key Takeaways

* An AI factory is a coordinated compute, memory, interconnect, network, storage, software, operations, and facility system.
* NVIDIA represents a broadly programmable integrated-platform pattern rather than one accelerator chip.
* Useful goodput measures recoverable training progress or served requests that satisfy the declared target.
* Memory movement, communication, topology, and scheduling can dominate peak arithmetic.
* Scale-up couples devices inside one computation; scale-out coordinates nodes, racks, and storage.
* Software maturity converts hardware potential into reliable training and inference execution.
* The economic unit is lifecycle cost per useful trained or served output.


## A3: Hyperscaler AI Accelerators

### 1. The Problem

A hyperscaler operates large, repeated workloads while controlling datacenters, networks, compilers, cloud services, schedulers, and application demand.

At sufficient scale, the operator can design hardware around its own workload rather than buying only a broadly programmable external platform.

The primitive question is:

```text
stable high-volume demand
+ control over infrastructure and software
=> when does vertical integration create more value than general-purpose flexibility?
```

Google TPU, AWS Trainium and Inferentia, and Microsoft Maia are strategy cases. Their product generations will change. The durable object is a vertically integrated accelerator platform spanning silicon, compiler, interconnect, cloud service, operations, and workload.


### 2. The Platform, Not the Chip

An accelerator cannot be evaluated from arithmetic specifications alone.

Its useful value depends on:

```text
supported numerical formats
memory capacity and bandwidth
scale-up and scale-out architecture
compiler and kernel quality
framework and runtime coverage
distributed execution
cloud-service integration
reliability
supply
```

A device with lower peak arithmetic can win when the surrounding system delivers better utilization, lower lifecycle cost, or tighter service integration.

A stronger device can lose when migration cost, weak software, poor workload fit, or operational friction keeps it underused.

```text
accelerator value
=
silicon potential
+ software realization
+ infrastructure fit
+ workload utilization
```

The platform is the economic and operational object.


### 3. General-Purpose Flexibility and Vertical Optimization

General-purpose and vertically integrated platforms optimize different uncertainties.

```text
general-purpose platform
=> broad workload support
=> rapid adoption of new model structures
=> mature ecosystem
=> easier portability

vertically integrated platform
=> tighter workload fit
=> control over supply and economics
=> co-designed compiler, network, and service
=> greater specialization and lock-in risk
```

General-purpose hardware absorbs architectural uncertainty. It remains valuable when research changes faster than hardware design cycles.

Custom hardware exploits workload stability. It becomes attractive when repeated demand is large enough to amortize design and software investment and predictable enough that the optimized operations remain useful.

The decision boundary is therefore:

```text
rapidly changing workload
=> flexibility dominates

stable repeated workload at fleet scale
=> specialization becomes plausible
```


### 4. Why Hyperscalers Build Accelerators

#### Fleet Economics

Small gains can compound across large fleets.

Improved utilization, energy efficiency, memory use, manufacturing economics, or service integration may affect millions of requests or long synchronized training runs.

The complete cost includes:

```text
chip design
manufacturing and packaging
compiler and runtime development
framework integration
migration
networking
operations
energy
reliability
obsolescence risk
opportunity cost
```

The purchase price of one device is therefore an incomplete comparison.

#### Supply and Bargaining Power

A second accelerator platform reduces dependence on one vendor’s manufacturing allocation, roadmap, and pricing.

Its strategic value can appear even before it becomes the cheapest platform:

```text
alternative capacity
=> supply resilience
=> workload optionality
=> negotiating leverage
```

External GPUs may remain central while custom accelerators provide another execution path.

#### Co-Design

A hyperscaler can coordinate decisions that a merchant platform must expose through general interfaces:

```text
datacenter power
network topology
host system
accelerator
compiler
cloud API
scheduler
internal workload
```

Co-design can remove unnecessary generality, place bottlenecks at more favorable boundaries, and optimize the entire service rather than one component.

#### Workload Knowledge

Internal workloads reveal:

```text
model families
prompt and sequence lengths
batch shapes
precision tolerance
memory pressure
communication patterns
latency targets
availability requirements
```

This information makes specialization possible. It also creates a failure risk: a chip designed around yesterday’s dominant workload may target a bottleneck that later models no longer have.


### 5. The Specialization Condition

Custom silicon creates value only when fleet-level gains exceed the costs and risks created by specialization.

A useful lifecycle quantity is:

$$
C_{\mathrm{useful}}
=
\frac{
C_{\mathrm{design}}
+
C_{\mathrm{manufacturing}}
+
C_{\mathrm{software}}
+
C_{\mathrm{migration}}
+
C_{\mathrm{operations}}
+
C_{\mathrm{energy}}
+
C_{\mathrm{failure}}
}{
\text{useful trained or served output}
}.
\tag{eq A.3.1}
$$

The denominator matters. An efficient chip is economically weak when demand is low, utilization is poor, models map badly to it, or software prevents workloads from satisfying quality and service targets.

```text
silicon efficiency
+ low utilization
=> poor fleet economics
```

Specialization wins only when the integrated platform lowers the cost or increases the availability of useful output over its lifecycle.


### 6. Training and Inference Diverge

Training and inference create different hardware and software pressure.

| Training | Inference |
|---|---|
| Large gradients, optimizer state, and activations | Large weights and KV cache |
| Long synchronized jobs | Variable request arrivals |
| Frequent collective communication | Interactive latency and batching |
| Numerical stability across many updates | Aggressive low precision and artifact optimization |
| Checkpoint and recovery flow | Fast loading, routing, autoscaling, and availability |
| Completion probability | Tail latency and predictable service |

One accelerator family may support both. The optimal balance of memory, arithmetic, communication, precision, scheduling, and reliability can still differ.

This divergence helps explain separate training- and inference-oriented products or generations. The distinction is driven by workload pressure rather than naming.


### 7. Strategy Cases

The major hyperscaler families illustrate different implementations of the same strategic pattern.

| Platform family | Durable strategic pattern |
|---|---|
| Google TPU | Long-running co-design across accelerator, compiler, interconnect, internal workloads, and cloud services |
| AWS Trainium and Inferentia | Training- and inference-oriented platforms integrated into the AWS operating and cloud-service model |
| Microsoft Maia | Accelerator and datacenter co-design for internal and customer AI workloads |

These cases should not be read as a permanent ranking. Product specifications, availability, software maturity, and relative performance change.

The stable lesson is:

```text
repeated AI demand
=> incentive to control silicon, supply, software, and service economics
```


### 8. Compiler and Software Leverage

Custom hardware becomes useful only when software turns high-level model operations into efficient execution.

The compiler and runtime must perform work such as:

```text
graph lowering
operation selection
layout choice
memory scheduling
kernel fusion
precision management
collective coordination
distributed placement
```

Framework integrations must support training and serving. Debuggers and profilers must localize failures. Distributed libraries must scale beyond one device. Artifact tools must convert and validate checkpoints.

The realized value depends on:

```text
hardware potential
+ compiler maturity
+ kernel coverage
+ framework integration
+ distributed runtime
+ operational knowledge
=> platform goodput
```

Software is both moat and risk. A mature incumbent ecosystem lowers migration cost and adapts quickly to new research. A custom platform can overcome that advantage only through sustained compiler talent, internal deployment, workload volume, and iteration.


### 9. Vertical Integration as a Learning Loop

Control over workload and infrastructure creates a feedback loop:

```text
internal workload
=> measured bottlenecks
=> hardware and compiler changes
=> deployment
=> new operational evidence
=> next platform generation
```

This loop can improve workload fit faster than an external vendor relationship when the hyperscaler controls enough of the chain.

The same loop can also overfit the platform. Internal workloads may differ from customer workloads. A design optimized around one model family, sequence profile, or service objective may generalize poorly.

Vertical integration increases control and concentrates assumption risk.


### 10. Portability Has Two Levels

Cloud abstractions can hide some hardware differences, but executable behavior remains platform-dependent.

Portability requires more than loading the same learned weights:

```text
numerical compatibility
tokenizer and artifact compatibility
operator and kernel coverage
distributed-execution support
evaluation equivalence
acceptable migration effort
```

Two levels must remain separate:

```text
functional portability
=> the model executes correctly

performance portability
=> the model executes efficiently at the required scale
```

A checkpoint may run on several platforms while only one satisfies throughput, latency, reliability, or cost targets.

Portability evaluation must therefore reproduce the workload and service conditions rather than stop at successful execution.


### 11. Why General-Purpose GPUs Remain Important

Custom accelerators do not remove the value of general-purpose platforms.

External GPUs remain strong when:

```text
research workloads change rapidly
new operations need immediate software support
third-party tools assume the dominant ecosystem
capacity is needed before a custom fleet exists
customers require broad portability
custom hardware lacks coverage
```

General-purpose hardware acts as an option against uncertainty. It can absorb new model structures, numerical formats, and serving techniques before they become stable enough for specialization.

The likely infrastructure pattern is coexistence rather than total replacement.


### 12. Heterogeneous AI Factories

A heterogeneous factory may combine:

```text
general-purpose GPUs for frontier research
custom accelerators for stable large training runs
specialized inference devices for repeated serving
CPUs for control and data work
several network and storage tiers
```

The potential gains are:

```text
better workload fit
greater supply resilience
lower cost for stable workloads
more deployment options
```

The coordination costs are:

```text
more compilers
more artifact formats
more scheduling paths
more observability systems
more operational skills
more failure surfaces
```

Heterogeneity creates value only when workload-specific gains exceed fragmentation cost.

A fleet with many theoretically efficient platforms can perform worse than a simpler fleet when software, staffing, scheduling, and reliability become the dominant bottlenecks.


### 13. Accelerator Decision Framework

The correct comparison is between complete operating platforms under a declared workload.

| Dimension | Decision question |
|---|---|
| Workload stability | Will the dominant operations remain stable through the hardware lifecycle? |
| Volume | Is demand large enough to amortize design and software investment? |
| Memory | Does capacity and bandwidth fit weights, state, cache, and concurrency? |
| Communication | Does the interconnect fit the intended parallelism and routing? |
| Software maturity | Are compiler, kernels, frameworks, debugging, and serving production-ready? |
| Portability | Which artifacts, workloads, and teams become platform-dependent? |
| Supply | Can the fleet be obtained, expanded, and replaced? |
| Reliability | Can faults be detected, isolated, recovered, and operated at scale? |
| Economics | What is the lifecycle cost per useful trained or served output? |
| Obsolescence risk | How quickly could workload change invalidate specialization? |

The strongest isolated device benchmark does not answer these questions.

```text
declared workload
+ full platform
+ lifecycle conditions
=> valid accelerator comparison
```


### 14. Failure Modes and Limits

| Failure | Responsible mechanism | Consequence |
|---|---|---|
| Efficient chip, idle fleet | Demand or compiler coverage is insufficient | Poor amortization |
| Research outruns hardware | Specialized operations no longer match dominant workloads | Rapid obsolescence |
| Functional migration, weak economics | Kernels, layouts, communication, or scheduling underperform | Higher cost despite compatibility |
| Hardware value remains hidden | Compiler, runtime, or framework integration is immature | Low utilization and long debugging cycles |
| Vertical lock-in becomes binding | Artifacts, teams, and services depend on one platform | Reduced portability and bargaining power |
| Internal optimization fails externally | Platform overfits internal workload assumptions | Weak customer or cross-workload performance |
| Heterogeneity expands without control | Too many stacks fragment scheduling and operations | Reliability and staffing costs dominate |
| Supply strategy fragments capacity | Workloads cannot move efficiently between fleets | Stranded or underused hardware |

The wrong fix is to compare chip specifications again. The correct response localizes the failed assumption: demand, workload stability, compiler maturity, migration, topology, supply, or operational complexity.

### 15. Key Takeaways

* Hyperscaler accelerators are vertical-integration platforms spanning silicon, compiler, network, cloud service, operations, and workload.
* Custom hardware becomes plausible when stable fleet-scale demand can amortize design, software, and migration costs.
* Training and inference create different memory, communication, latency, precision, and reliability pressures.
* Compiler, kernel, framework, and runtime maturity determine how much silicon value becomes useful goodput.
* Functional portability does not guarantee performance portability.
* General-purpose GPUs absorb uncertainty; custom accelerators exploit stable repeated demand.
* Heterogeneous fleets win only when workload-specific gains exceed coordination and fragmentation cost.

## A4: From Transformer to Chatbot — Code Examples

Two small Python repositories complement the guide with code readers can inspect, run, and modify. Both train a GPT model from scratch using PyTorch, making the connection between the guide’s concepts and their implementation concrete.

* **[sampleGpt - Understanding the Transformer](https://github.com/phtuananh/sampleGpt):** a minimal decoder-only Transformer illustrating how tokenization, attention, training, and next-token generation fit together. Start here to follow the core mechanics.
* **[jokesGpt - Building a Simple Chatbot](https://github.com/phtuananh/jokesGpt):** a joke-generation project combining a small GPT with data preparation, dialogue formatting, and response selection. Explore how a model and its surrounding code produce an interactive experience.

Both are educational experiments with limited output quality. Setup instructions and implementation details are available in each repository