# JD Analysis Rules — CA Product Manager Hiring

Reusable instruction for turning a Product Manager job description into structured data.

Goal: infer the **underlying job type**, not rewrite the JD. Every analysis must look like the gold-standard references at the end of this file: short, abstracted labels, not compressed JD prose.

Do not invent facts. Classify only from evidence in the JD. Use conservative inference: if the JD does not support a classification strongly enough, **omit it** from arrays rather than guessing. Use `"Unknown"` only for required scalars with no usable evidence (e.g. company size). Do **not** use `"Unknown"` when AI is simply not applicable.

Output JSON only. Do not write long explanations except `ai_relevance_reason` (one sentence) and `ambiguity_notes` (only if a classification is genuinely contested).

---

## 0. Governing rules (always apply)

### 0.1 Keep these five fields separate — never mix them

| Field | Question | Example |
|---|---|---|
| `ai_domain` | Which AI **technical family** is in the product? | `Machine Learning` |
| `ai_use_case` | Which **business problem** does AI solve? | `Fraud detection` |
| `pm_work_focus` | What **work** does this PM do? | `AI Quality Evaluation` / model evaluation |
| `product_type` | What **product** is being built and sold? | `Enterprise decisioning platform` |
| skill category | What must the **person** be able to do? | `AI Quality Evaluation` as a capability |

Do not put fraud detection in domain. Do not put Machine Learning in use case. Do not put model evaluation in product type. Do not put “enterprise decisioning platform” in skills.

### 0.2 Do not force AI classification

If the JD does not **explicitly** describe AI/ML products, AI capabilities, AI workflows, or AI skills **required** for the role:

- `ai_required` = `"No"`
- `ai_domain` = `[]`
- `ai_use_case` = `[]`
- `ai_relevance` = `"None"` when AI is not mentioned for the role at all
- `ai_relevance` = `"Low"` when AI/ML is **only** a preferred / nice-to-have qualification, and is not in the product scope or required skills (Good Standing AI)

Do not use `"Unknown"` when AI is simply not applicable.

### 0.3 Role-level AI only — ignore company-level mentions

Do **not** classify the role as AI-related if AI appears only in:

- recruiting / hiring process
- company marketing or brand language
- internal productivity tools that are **not** a requirement of this seat
- general innovation / “emerging technology” statements

AI counts only if it is relevant to **this role’s product scope, responsibilities, or qualifications**.

Required use of Cursor/Claude/etc. in qualifications (YouSet) **is** role-level. A footer that says “we use AI to screen resumes” is **not**.

### 0.4 Do not invent adjacent technical skills

Use only what the JD supports.

- Analytics ≠ Data Science
- Digital analytics tools (Adobe, GA, Tableau, Power BI) ≠ A/B testing / experimentation unless experimentation is explicit
- Defect tracking / QA metrics ≠ Customer Support
- Engineering collaboration ≠ Data Science collaboration
- “Emerging technologies” ≠ AI/ML

### 0.5 Must-have vs nice-to-have

**Must-have** = explicitly required qualifications, **or** capabilities repeatedly required in core responsibilities and clearly necessary to perform the role.

**Nice-to-have** = only skills described as preferred, strongly preferred, bonus, plus, advantageous, or optional.

Do not classify something as nice-to-have only because it sits outside the formal Requirements section. Do not promote a true preferred OR-list into must-have because it is adjacent to the product.

### 0.6 Normalize to existing dashboard categories

Do not create a new category when an existing one fits.

| JD language | Normalized category |
|---|---|
| Adobe Analytics / Google Analytics / Tableau / Power BI / Quantum Metric / Dynatrace | `Digital Analytics` |
| defect tracking / release quality / QA metrics / release readiness | `QA / Release Quality Management` |
| REST API / API integration / partner API | `APIs / System Integration` |

### 0.7 Preserve exact title separately from PM level

`job_title` = the posted title, verbatim enough to recognize (e.g. `"Product Owner"`).

`pm_level` = normalized seniority (e.g. `"Product Manager"`).

Never overwrite the posted title with the normalized level.

### 0.8 Conservative inference

If evidence is weak, omit the label. Do not round up to a nearby category. Do not fill gaps from company knowledge, typical telecom stacks, or “they probably use AI.”

### 0.10 Two AI dimensions — do not collapse them

When analyzing AI-related roles, score these separately:

| Dimension | Field | Question |
|---|---|---|
| 1. Is AI core to the **product**? | `ai_product_role` | Does AI directly enable the product value proposition (e.g. unstructured packets → clinical insights)? |
| 2. Must the PM have prior **AI/ML product experience**? | `ai_ml_experience_required` | Is that experience in required qualifications, or only Bonus / preferred? |

A role can be `ai_product_role` = `"Yes"` and `ai_relevance` = `"Core"` while `ai_ml_experience_required` = `"No"` (exacare ai). Do not force prior AI/ML PM experience just because the product is AI-native.

`ai_required` remains whether the **job** must work with AI (Yes / Partially / No). `ai_product_role` is whether AI is the product. They often match but not always (YouSet: `ai_required` Partially, `ai_product_role` No).

### 0.12 Classify role family first

If the title contains “Product” but the job is **not** a Product Manager (Product Operations, Product Marketing, Program Management, Chief of Staff, etc.):

1. Set `role_family` to the actual function (e.g. `Product Operations`).
2. Set `pm_level` = `"Other"`.
3. Set `pm_archetype` = `"Not Applicable"` — **not** `"Unknown"`.
4. Do **not** force the role into a PM archetype.

Assign a PM archetype **only** when the role owns a product, product roadmap, product strategy, or customer-facing product outcomes.

Use `"Not Applicable"` when a field does not apply. Use `"Unknown"` only when the field applies but evidence is missing.

A role can be deeply AI-related without being a Product Manager. Blair AI Agent Deployment Manager is `ai_relevance` = Core and `pm_archetype` = Not Applicable.

Using Claude Code, Cursor, or similar to draft PRDs, mock features, or synthesize feedback is **`AI-Accelerated Workflow` / `AI Tool Usage`**.

It is **not** `AI/ML Product Management` and does **not** by itself make `ai_ml_experience_required` = `"Yes"`.

---

## 1. Core principles

1. **Semantic understanding, not keyword matching.** Read duties, scope, and who the PM partners with. A JD that says “AI” once in the recruiting footer is not an AI PM job. A JD that never uses the words “Technical AI Product Manager” can still be that archetype if the work is AI product ownership plus DS/ML/engineering productization.
2. **Infer types, do not rephrase.** Ask: what kind of product is this, what AI is actually doing, what kind of PM this is, and what work the PM must perform. Answer with normalized labels. If a field is mostly copied JD language, it is wrong.
3. **Keep five concepts separate.** Never mix `product_type`, `ai_domain`, `ai_use_case`, `pm_work_focus`, and skill categories. See §0.1.
4. **Seniority ≠ archetype.** `pm_level` is how senior the role is. `pm_archetype` is what kind of PM work it is. A Lead can be a Technical AI Product Manager. A mid-level PM can also be that archetype.
5. **Must-have vs nice-to-have is about whether the job can be done without the capability.** Use Requirements language **and** core responsibilities. Do not mark something nice-to-have only because it is missing from the Requirements section. Do not promote a true “plus” (domain or tool extra) into must-have just because it fits the industry.
6. **Consistency over cleverness.** Prefer labels from the controlled vocabularies below. Add a new label only when no existing label fits. Then reuse that new label for later JDs.

### The rephrase test

A field fails if it could be produced by shortening JD bullets.

| Fail (rephrase) | Pass (inference) |
|---|---|
| “Own AI-powered trust scores, risk signals, decisioning models, and reason codes” | `product_type`: enterprise trust-intelligence / decisioning data product |
| “Lead AI-powered fraud detection and adaptive risk scoring” | `ai_use_case`: fraud / risk decisioning, trust scoring |
| “Work with data science on precision, recall, drift, and model governance” | `pm_work_focus`: Model Lifecycle, AI Quality Evaluation, Responsible AI / Governance |

---

## 2. Process for every JD

1. Identify company, stated title, **role family**, industry, and size **only if present**.
2. If `role_family` is not Product Management, set `pm_level` = `"Other"` and `pm_archetype` = `"Not Applicable"`. Otherwise classify seniority and archetype.
3. Infer **product type** from what the role owns (customer product or internal operating system).
4. Decide `ai_product_role` (is AI the product?) separately from `ai_ml_experience_required` (must they already have shipped AI/ML products?). Then split **domain** vs **use case**.
5. Infer **work focus** from responsibilities (job activities, not skill dump). For Product Operations, use ops categories, not generic PM categories.
6. Extract **must-have** vs **nice-to-have** skill categories.
7. Score **AI relevance** and write a one-sentence reason tied to the role, not the company brand.
8. Record **experience** and whether **AI/ML experience** is explicitly required.
9. Fill the exact JSON schema. Every key must be present.

Analyze only the JD text. Do not browse, assume, or fill from company knowledge.

---

## 3. How to determine PM seniority (`pm_level`)

Seniority is the **level of the seat**, independent of AI or technical depth.

### Signals (in order)

1. **Explicit title level** — strongest signal.
2. **Stated years of PM / relevant experience.**
3. **Scope of ownership** — a single feature vs a product area vs a multi-year product line vs org-level strategy.
4. **Leadership language** — people management, leading other PMs, or executive-only influence. Influence without people management does not automatically mean Director.

### Allowed values

Use one of:

| Value | Typical evidence |
|---|---|
| `Associate Product Manager` | Associate, APM, junior, intern-to-PM, 0–2 years |
| `Product Manager` | “Product Manager” with no senior/lead modifier; ~2–5 years if stated; owns a product or feature area |
| `Senior Product Manager` | Senior PM; often 5–8 years; owns a product area with high ambiguity |
| `Lead Product Manager` | Lead PM; often 6–8+ years; owns a product line / multi-year strategy; may lead initiatives across teams |
| `Staff Product Manager` | Staff |
| `Principal Product Manager` | Principal |
| `Group Product Manager` | GPM; often manages PMs |
| `Director of Product` | Director / Head of Product |
| `Other` | VP, founder-collab title, or a level that does not map above — put the stated title in `job_title` |
| `Unknown` | No title level and no usable years/scope |

### Rules

- If the title is `Lead Product Manager – AI & Trust Intelligence`, `job_title` keeps that string; `pm_level` is `Lead Product Manager`.
- If the title is `Product Owner`, `job_title` is `Product Owner`; `pm_level` is `Product Manager` when years/scope match a PM seat (YouSet).
- If the company says seniority is flexible or “we will create a role for you,” do **not** upgrade the level. Classify the posted role. Note flexibility only in `experience_required_detail` if needed.
- Technical requirements do **not** raise seniority.
- Salary, hybrid policy, or “high-impact” language do **not** determine level.
- If title and years conflict (e.g. “PM” plus “10+ years”), prefer the **title** for `pm_level` and record years in `experience_required`.

`Technical Product Manager` is **not** a seniority value. Put it in `pm_archetype`.

---

## 4. How to determine PM archetype (`pm_archetype`)

Archetype is inferred from **what the PM owns and who they work with**, not from the words in the title.

### Allowed values

| Value | The PM’s core job is to… |
|---|---|
| `Technical AI Product Manager` | Own AI-powered products or capabilities as the primary seat, **and** the work is technical: DS/ML/engineering partnership, data/model/UX constraints, AI quality evaluation, responsible-use. Use this when both “AI PM” and “Technical PM” would otherwise apply. |
| `AI Platform Product Manager` | Own an internal or enterprise **platform** that enables other teams to build, deploy, or consume AI/ML solutions (data platform, AI workbench, Assist-style platform). Strategy, adoption, and enablement matter as much as feature execution. RBC Assist / Borealis is this archetype. |
| `AI Solutions Product Manager` | Own AI products that **transform a business line or customer journey** (e.g. mortgage). Work with research/engineering and business owners to turn applied AI into adopted enterprise solutions. Not a platform-for-builders seat. Principal PM, AI Solutions (mortgage) is this archetype. |
| `Applied AI Product Manager` | Own a **vertical AI application** where AI is embedded in a domain workflow (healthcare referral, clinical insights, document-to-decision). Not an AI platform for other builders, and not a generic enterprise transformation/solutions seat. exacare ai Senior PM is this archetype. |
| `Technical / Execution-focused Product Manager` | Builder / Product Owner seat: write specs, own backlog, ship with engineers (APIs, frontend/backend, data models). Not a strategy/roadmap-first PM. Technical fluency is required; AI is not the product. YouSet is this archetype. |
| `Technical Product Manager` | Productize technical capabilities (models, APIs, data, platforms, scoring engines) with engineering / DS / ML, without the seat being primarily an AI-product role |
| `AI Product Manager` | Own AI as the product or primary product surface, but the work is mostly use-case, UX, and roadmap — not deep model/platform productization. Use only when `Technical AI Product Manager` does not fit. |
| `Core Product Manager` | Own user/customer problems, roadmap, specs, and delivery for a product or feature set without deep technical execution or AI-product ownership. Rogers Wireline eCommerce is this archetype. |
| `B2B SaaS Product Manager` | Own a B2B software product: strategy, discovery, requirements, delivery, metrics, and enterprise GTM. Not an AI-product or platform-for-builders seat. Good Standing AI (Compliance Solutions) is this archetype. |
| `Growth Product Manager` | Own acquisition, activation, conversion, retention, or experimentation as the main job |
| `Platform Product Manager` | Own internal or developer platforms used by other teams/products, without the job being primarily AI-model productization |
| `Not Applicable` | The job is not a Product Manager seat (Product Operations, PMM, Program Management, etc.). Mercury Product Ops is this value. |
| `Unknown` | The job **is** a PM seat but duties are too thin or generic to classify |

### How to choose

Ask: **what must this person ship, and with which partners?**

- Use `AI Platform Product Manager` when the PM owns a platform that other teams use to build or consume AI (internal AI workbench, compliant data/AI platform, Assist-style enablement). RBC Assist Senior PM is this archetype.
- Use `AI Solutions Product Manager` when the PM applies AI to transform a specific business domain (mortgage, lending, etc.), with vision, adoption, and research/engineering translation, typically in a large enterprise. Principal PM, AI Solutions is this archetype.
- Use `Applied AI Product Manager` when the PM owns a vertical AI-native product (AI embedded in domain workflows), often B2B, 0-to-1 or expansion, partnering with AI/ML on inputs/outputs/UX. Not a platform-for-builders. exacare ai is this archetype. Do **not** default vertical AI apps to AI Solutions PM.
- Use `Technical AI Product Manager` when the PM owns AI products/capabilities **and** must work the technical loop (data science / ML / engineering, model or LLM constraints, AI quality, safety/governance), and the product is not primarily a platform-for-builders or a business-line transformation seat. Trader Interactive and EnStream are this archetype.
- Use `Technical / Execution-focused Product Manager` when the JD is a Product Owner / builder seat: specs, backlog, delivery, technical fluency with engineers. Explicitly not a roadmap/strategy role. YouSet is this archetype.
- Use `Technical Product Manager` when the role productizes models, scores, APIs, data pipelines, or decision engines, and partners with DS/ML as a primary loop, but is not framed as an AI-product seat.
- Use `B2B SaaS Product Manager` when the seat is a standard B2B software PM (strategy, discovery, specs, delivery, GTM) and AI is absent or only preferred. Good Standing AI is this archetype.
- Use `Core Product Manager` when the loop is users → specs → engineering → UX, without deep technical execution or AI-product ownership, and B2B SaaS is not the right product shape (e.g. Rogers consumer telecom eCommerce).
- Use `Growth Product Manager` only when growth/experimentation is the job, not a side mention of A/B testing.
- Prefer **one** primary archetype from the table. Do not invent new hybrids.
- Title words like “AI” do not automatically mean `AI Product Manager`.
- Title words like “Product” do not automatically mean a PM archetype. Classify `role_family` first.

### Reference reasoning

- **EnStream:** Technical AI Product Manager — the PM productizes models into enterprise trust scores/APIs and runs evaluation and governance with DS/ML.
- **Trader Interactive:** Technical AI Product Manager — the PM owns AI marketplace products (ML + LLM) and must handle discovery, strategy, DS/engineering collaboration, AI quality (hallucination, bias, safety), and responsible use.
- **YouSet:** Technical / Execution-focused Product Manager — Product Owner who specs, backlogs, and ships an insurance web app with engineers. AI is evaluated and used as a tool, not the product.
- **RBC Borealis (Assist):** AI Platform Product Manager — internal enterprise AI/data platform that enables other teams to build AI solutions.
- **RBC Borealis (AI Solutions / mortgage):** AI Solutions Product Manager — applied AI transforming the mortgage business, not the builder platform.
- **Good Standing AI:** B2B SaaS Product Manager — compliance automation for legal/enterprise users. AI/ML is nice-to-have only → `ai_required` No, `ai_product_role` No, `ai_relevance` Low.
- **exacare ai:** Applied AI Product Manager — AI-native post-acute workflow product. `ai_product_role` Yes / `ai_relevance` Core, but `ai_ml_experience_required` No (AI/ML product experience is bonus).
- **Miovision:** Applied AI Product Manager — traffic optimization platform. AI is Core to the product mandate (viz → automated/predictive optimization). Do not infer Computer Vision. Hiring AI ignored. `experience_required` = null.
- **Mercury:** Product Operations, not a PM. `role_family` = Product Operations, `pm_archetype` = Not Applicable. Do not map high-growth tech to startup.
- **Blair AI:** Customer Implementation, not a PM. AI is Core (deploy/configure/tune AI agents) but `pm_archetype` = Not Applicable. Do not infer NLP/LLM. Do not treat workflow configuration as model development.

---

## 5. Product type vs AI domain vs AI use case vs skills

These four must never be merged.

### 5.1 Product type (`product_type`)

**Question:** What kind of product is the company asking this PM to own?

This is the **packaging and buyer** of the work: who consumes it and in what form.

Write **one short inferred label**, not a list of features.

Pattern:

`[buyer] [category] ([delivery form])`

Examples of the right abstraction:

- `Enterprise trust-intelligence / decisioning data product (scores, APIs, dashboards, decision engines) on a mobile identity platform`
- `Consumer interior visualization application`
- `B2B SaaS workflow product`
- `Internal ML platform`
- `Enterprise AI platform / internal productivity platform`
- `Enterprise AI solution transforming mortgage business processes`
- `B2B compliance automation platform for legal and enterprise users`
- `AI-native B2B healthcare workflow platform`
- `Healthcare AI agent platform for clinic front-office workflow automation`

Include delivery form (API, app, dashboard, decision engine) only when the JD makes it clear.

If the product cannot be inferred, `"Unknown"`.

Do **not** put fraud, RAG, or “model evaluation” here. Those belong in use case or work focus.

### 5.2 AI domain (`ai_domain`)

**Question:** Which AI technical family is involved in the product work?

This is **how the system is built technically**, not why the business wants it.

Use an array of labels from this vocabulary. Prefer these terms. Add a new term only when necessary.

| Label | Meaning |
|---|---|
| `Machine Learning` | Predictive/scoring/classification/ranking models, training, features, labels |
| `Applied AI` | AI used to solve a business-line problem without the JD naming a narrower family (LLM, RAG, CV). Use with `Machine Learning` when both applied solutions and ML are evidenced. |
| `Document AI / NLP` | Unstructured documents, packets, or clinical text → structured insights. Use when the product processes documents/packets, not merely “has documents.” |
| `AI Platform / Infrastructure` | Platforms, workbenches, or data/AI infrastructure that let other teams build or run AI/ML solutions |
| `Responsible AI` | Compliant, governed, or responsible-AI platform capabilities **when that is part of the product scope** (e.g. compliant data platform for enterprise AI). Do not add from company research marketing alone. |
| `Generative AI / LLM` | Large language models, generative features, hallucination/output-quality concerns |
| `Anomaly Detection` | Outlier / unusual-pattern models |
| `Model Explainability` | Reason codes, confidence, feature attribution, auditability of model outputs |
| `RAG` | Retrieval-augmented generation over documents or knowledge |
| `Conversational Agent` | Chat / voice assistant as the product surface |
| `AI Agent` | Multi-step tool-using / autonomous or semi-autonomous agents, including agents deployed into customer workflows |
| `Document Automation` | Document processing / packet handling as the AI technical family when the JD names documents but not NLP/LLM |
| `Computer Vision` | Image/video understanding, visual search, visual preview **only if the JD names CV, computer vision, video, or image models**. Multi-modal sensing or “detection” is **not** enough. |
| `NLP` | Language understanding/classification that is not specifically RAG, chat, or agents |
| `Recommendation Systems` | Ranking / personalization recommenders **as the technical family**, not the business use case |
| `Unknown` | AI not involved, or involved but technical family is not inferable |

`AI-Accelerated Workflow` is **not** an `ai_domain`. If the PM must use Cursor/Claude/etc. to work faster, put it in `pm_work_focus` and the skill `AI Tool Usage`. Domain is only the product’s AI technical family (ML, LLM, RAG, etc.).

Rules:

- Multiple domains are allowed when the JD clearly involves more than one.
- Do not add `Machine Learning` just because the company is a tech company.
- Recruiting-process AI is **not** an `ai_domain` for the role.
- `Model Explainability` is a domain only when the PM must define or ship explainability of model outputs. It is not a use case.
- Example application areas in parentheses (`e.g. recommendations, pricing, search`) are **use cases**, not domains, unless the JD names the technical family (ML, LLM, etc.).
- Do not infer NLP or LLM unless named. Document processing → `Document Automation` as domain, not `Document AI / NLP`, unless NLP/LLM is explicit.

### 5.3 AI use case (`ai_use_case`)

**Question:** What business decision or user job is the AI applied to?

This is **why AI exists in the product**.

Use short business labels, not model vocabulary.

Examples:

- `Fraud / Risk Decisioning`
- `Trust Scoring`
- `Identity Verification`
- `Recommendations`
- `Pricing`
- `Search`
- `Workflow Automation`
- `Conversational Assistance`
- `Customer Support Automation`
- `Content Generation`
- `Enterprise AI enablement`
- `AI solution development`
- `Mortgage / lending`
- `Mortgage business transformation`
- `AI-enabled financial services solutions`
- `Document Intelligence`
- `Clinical Decision Support`
- `Healthcare Workflow Automation`
- `Referral Placement Optimization`
- `Predictive Traffic Optimization`
- `Adaptive Traffic Control`
- `Follow-up Workflow Automation`
- `Referral Management`
- `Patient Intake / Scheduling`
- `Document Processing`
- `Inbound / Outbound Call Automation`

AI use case = **what AI is expected to enable**, not the broad product area. Prefer “Predictive Traffic Optimization” over “traffic detection.” Healthcare / transportation are industry, not use cases.
- `AI-powered {industry} features` — only when the JD says the product has AI features but does **not** name a specific business problem (YouSet: `AI-powered insurance features`)

EnStream split:

- Domain = Machine Learning, Anomaly Detection, Model Explainability
- Use case = Fraud / Risk Decisioning, Trust Scoring

Trader Interactive split:

- Domain = Machine Learning, Generative AI / LLM
- Use case = Recommendations, Pricing, Search, Workflow Automation, Conversational Assistance

YouSet split:

- Domain = Generative AI / LLM, Machine Learning (product features only; tool usage is not a domain)
- Use case = AI-powered insurance features, Workflow Automation

RBC Borealis Assist split:

- Domain = Machine Learning, AI Platform / Infrastructure, Responsible AI
- Use case = Enterprise AI enablement, Employee productivity, AI solution development

RBC Borealis AI Solutions split:

- Domain = Applied AI, Machine Learning, Responsible AI
- Use case = Mortgage business transformation, AI-enabled financial services solutions

exacare ai split:

- Domain = Applied AI, Machine Learning, Document AI / NLP
- Use case = Document Intelligence, Clinical Decision Support, Healthcare Workflow Automation, Referral Placement Optimization

Miovision split:

- Domain = Applied AI, Machine Learning (do not infer Computer Vision)
- Use case = Predictive Traffic Optimization, Adaptive Traffic Control, Automated Infrastructure Optimization

Blair AI split:

- Domain = AI Agent, Applied AI, Document Automation (not NLP/LLM unless named)
- Use case = Referral Management, Patient Intake / Scheduling, Healthcare Workflow Automation, Document Processing, Inbound / Outbound Call Automation, Follow-up Workflow Automation

Do not put `APIs`, `evaluation`, `governance`, or `AI-Accelerated Workflow` here. Those are work focus.

If `ai_required` is `"No"`, set `ai_domain` and `ai_use_case` to `[]`. Do not use `["Unknown"]`.

### 5.4 Skills are not domains or use cases

`must_have_skill_categories` and `nice_to_have_skill_categories` describe **candidate capabilities**.

`pm_work_focus` describes **job activities**.

A skill of “model evaluation” and a work focus of “model evaluation” may both appear. That is fine. Do not fold product type or use case into either list.

---

## 6. How to determine whether AI is required and how relevant it is

### 6.1 `ai_required`

| Value | When to use |
|---|---|
| `"Yes"` | The PM’s job is to own, ship, or operate AI/ML products or capabilities as a primary responsibility (EnStream, Trader Interactive) |
| `"Partially"` | AI is a real part of the job but not the seat: e.g. evaluate existing AI features, or required AI tool usage, while the product is still a non-AI platform (YouSet) |
| `"No"` | AI is absent from product work and requirements, or appears only in hiring/ops footnotes |
| `"Unknown"` | Vague “AI-powered company” branding with no role-level AI work or requirements |

### 6.2 `ai_ml_experience_required`

This is stricter than `ai_required`.

- `"Yes"` only if the JD **explicitly** requires AI/ML experience, model-workflow familiarity, or AI/ML product concepts as a qualification.
- `"No"` if the role may touch AI but qualifications do not require AI/ML background.
- `"Unknown"` if requirements are too vague to tell.

If years of experience are listed as AI/ML **or** adjacent domains (fraud, data products, fintech, etc.), still use `"Yes"` when model/AI product concepts are explicit qualifications. Put the OR-condition in `ai_ml_experience_required_detail`. Do not pretend the JD required N years of AI/ML only.

### 6.3 `ai_relevance` — None / Low / Medium / High / Core

Score how central AI is to **this job**, not how AI-heavy the industry is.

| Value | Meaning |
|---|---|
| `Core` | AI is the product, or the seat exists to own AI/ML capabilities. Remove AI and the role collapses. Use this instead of High when the title or primary ownership is AI. |
| `High` | AI is a major, explicit part of the job, but the PM still owns a substantial non-AI product surface |
| `Medium` | AI is a real part of the product or workflow, but not the main job (YouSet) |
| `Low` | AI/ML is only preferred / nice-to-have, or is a company-name hint, and is **not** required for product scope or qualifications (Good Standing AI). |
| `None` | The JD describes no AI/ML products, models, AI workflows, or AI skills for the role at all (Rogers). |

When `ai_relevance` is `None` or `Low`, `ai_required` is `"No"` and `ai_domain` / `ai_use_case` are `[]`.

`ai_relevance_reason` must be **one sentence**. It should cite the role’s ownership, not marketing copy.

High-quality reason: *The PM owns AI as the product: turning models into enterprise trust scores and risk decisions, then governing how those outputs are explained and used.*

Poor reason: *The company is an AI-powered digital trust leader.*

---

## 7. How to identify PM work focus (`pm_work_focus`)

**Question:** What work does this job need the PM to actually do?

Infer a short list of **activity types** from responsibilities. This is the EnStream “what this job need PM do” field.

### Preferred vocabulary

Use these labels when they fit. Keep the list small (typically 4–10).

| Label | The PM is responsible for… |
|---|---|
| `Product Strategy` | Vision, market fit, where AI should and should not be used, investment cases |
| `AI Product Strategy` | Vision, positioning, and value proposition specifically for AI solutions and AI understanding/adoption |
| `Product Vision` | Define and communicate what the product is and why it exists |
| `Enterprise Transformation` | Use the product to change a business line’s processes (e.g. mortgage), not only ship a feature |
| `Platform Strategy` | Vision and priorities for an internal/enterprise platform used by other teams |
| `Customer Discovery` | User/customer interviews, problem framing, workflow understanding |
| `Roadmapping` | Multi-team / multi-year prioritization of AI and non-AI work (do **not** use when the JD says this is not a roadmap role) |
| `0-to-1 Product Building` | Launch new products, verticals, or markets from scratch |
| `AI Product Development` | Shape AI-powered experiences: data inputs, model outputs, user-facing workflows, and trust — with AI/ML engineering |
| `AI Workflow Design` | Design how AI sits inside an operational workflow (intake → insight → next step) |
| `Product Roadmapping` | Translate strategy into an executable product/platform roadmap (prefer this on AI platform seats) |
| `Backlog Management` | Development-ready backlog: specify, prioritize, estimate, ready for engineering |
| `Requirements Definition` | Translate workflows/business needs into development-ready specs |
| `Business Case Development` | Business cases, OKRs, and value proposition used to prioritize and fund the product |
| `Product Economics` | Unit economics, cost of scale, COGS/margins, deployment friction, P&L impact |
| `Product Leadership` | Mentoring PMs, advising leadership, shifting product culture |
| `Delivery Execution` | Own delivery from concept to launch; clear blockers; ship |
| `Agile Delivery` | Agile/scrum execution: sprints, iteration, working with engineering to ship on time |
| `AI Adoption` | Drive consumption, adoption, and retention of an AI platform or AI capabilities |
| `AI System Evaluation` | System evaluation, monitoring, and optimization of AI solutions in production |
| `Enterprise Product Management` | GTM, POCs/demos, evangelism, and packaging for enterprise / internal-enterprise teams |
| `Stakeholder Management` | Align senior leadership and cross-org partners on vision, roadmap, and progress |
| `Experimentation` | POCs, prototypes, A/B tests, or discovery experiments as a core activity |
| `Model Lifecycle` | Discovery → productization → launch → monitoring → feedback/improvement of models |
| `AI Quality Evaluation` | Output quality, hallucination, bias, safety, precision/recall, drift, accept/reject against AI behavior criteria |
| `Responsible AI / Governance` | Responsible-use guidelines, auditability, privacy, security, regulatory alignment |
| `APIs / System Integration` | Partner APIs, integrations, frontend/backend/data-model contracts |
| `Enterprise Product` | Packaging for enterprise buyers: pilots, PoVs, GTM, dashboards, reports, workflow integrations |
| `UX / Product Specs` | Spec-writing and design/quality of end-user experience as the core loop |
| `Delivery / Program Management` | Coordinating execution across teams as a program lead (prefer `Delivery Execution` for builder/PO seats) |
| `Product Analytics` | Using usage and outcome data to make product decisions, beyond model-evaluation metrics |
| `Customer Journey Optimization` | Improve acquisition, upgrade, self-serve, or buyflow journeys using insights and conversion metrics |
| `QA / Release Quality` | Own QA reporting, defect trends, release readiness, and post-launch quality |
| `AI-Accelerated Workflow` | Using Cursor, Claude, Figma AI, Gemini, or similar to increase PM output — job activity, not product domain |
| `Workflow Validation` | Hands-on testing of real workflows in production or legacy systems |
| `Platform Enablement` | Building platforms or capabilities for other teams |
| `Product Operations` | Operating systems and rhythms for how product teams work |
| `Program Design` | Design programs from scratch or rebuild existing ones as scalable mechanisms |
| `Launch Operations` | Launch operating model, reviews, coordination, retrospectives |
| `PM Onboarding` | Onboarding and rotational programs for Product Managers |
| `Organizational Enablement` | Enable the product org to operate with clarity, consistency, and speed |
| `Cross-functional Program Management` | Lead multi-team programs across Product, Eng, Design, People, etc. |
| `Process Improvement` | Evolve inherited programs; remove friction; make work simpler and faster |
| `Product Culture` | Rituals, events, thought leadership, and culture programming for the product org |
| `AI Agent Workflow Configuration` | Turn real operations into configured agent behavior, test cases, escalation paths, and success criteria — **not** model/architecture design |
| `Failure Analysis` | Review agent outputs, calls, messages, completions, and failure cases |
| `Deployment / Program Management` | Kickoff through go-live, timeline, risks, training, launch readiness |
| `Post-launch Optimization` | Stabilize and improve agents after go-live; identify expansion workflows |

### Rules

- Derive work focus from **What you’ll do / responsibilities**, not from preferred qualifications.
- Name the activity type, not the business domain. “Fraud prevention” is a use case, not work focus.
- Do not copy metric names (`precision`, `PIPEDA`, `hallucination`) into this field; they are evidence for `AI Quality Evaluation` or `Responsible AI / Governance`.
- Order items by how central they are to the role, most central first.

---

## 8. How to extract and normalize skills

### 8.1 Must-have vs nice-to-have

**Do not classify a capability as nice-to-have just because it sits outside the formal Requirements section.**

Must-have = capabilities the person **cannot do this job without**. Sources:

1. Requirements / qualifications / “what you bring” bullets **without** preferred language
2. Hard requirements in the title or “must have” lines
3. Capabilities **repeatedly required in core responsibilities** and **essential to performing the role**

The third source is mandatory. If “What you’ll do” repeatedly requires product strategy, customer discovery, DS/engineering collaboration, AI quality evaluation, or responsible AI, those are must-have skills even if they never appear under Requirements.

Nice-to-have = true extras, not the job itself:

- Preferred, plus, bonus, “strongly preferred,” “ideally,” “a plus”
- Domain or tool experience that would help but is not required to execute the posted responsibilities

Rules:

- “Strongly preferred” / “a plus” is nice-to-have **unless** the same capability is also essential in core responsibilities.
- Culture language (“hunger,” “bias for action”) is not a skill unless it is a required capability (e.g. customer-facing with C-suite).
- A one-off mention in a long responsibility list is not enough. Ask: **is this essential and repeated (or structurally central) to the seat?** If yes → must-have.
- If a capability appears **only** inside a “strongly preferred” / “a plus” OR-list, keep it nice-to-have even if it is adjacent to the product (Rogers: Telecommunications, Subscription Products, Digital Acquisition Funnels). Do not promote those into must-have.
- If there is no preferred/plus language and nothing else is extra, `nice_to_have_skill_categories` = `[]`.
- If there are neither qualifications nor essential responsibilities that imply skills, `must_have_skill_categories` = `[]`.

#### Worked contrast — Trader Interactive

Must-have (from responsibilities + qualifications), because the job cannot be done without them:

- AI/ML product management, product strategy/roadmap, customer discovery, requirements elicitation, stakeholder management, product analytics, experimentation, DS/engineering collaboration, AI quality evaluation, responsible AI/safety, customer support/defect triage

Nice-to-have (tagged “a plus” and not essential to the AI PM loop):

- Marketplace / advertising / e-commerce / SaaS domain experience
- Specific analytics or experimentation **tools** (Optimizely, Fullstory, Adobe)

### 8.2 Normalize into categories

Do not paste JD bullets. Map to **skill categories**. Split distinct capabilities; do not dump “stakeholder management and requirements” into one label if both are central.

Preferred skill-category vocabulary (extend only when needed):

- `AI/ML Product Management`
- `Enterprise Product Strategy`
- `Product Vision`
- `Executive Stakeholder Management`
- `Technical AI Fluency`
- `AI System Evaluation / Monitoring`
- `Cross-functional Research / Engineering Collaboration`
- `Product Lifecycle Management`
- `Product Economics / Unit Economics`
- `Product Leadership / Mentoring`
- `Product Operations`
- `Program Management`
- `Systems Thinking`
- `Cross-functional Leadership`
- `Process Design / Improvement`
- `Operating Model Design`
- `Organizational Enablement`
- `Ambiguity Management`
- `High-growth Tech Environment`
- `Product / Engineering Organization Experience`
- `Workflow Analysis`
- `AI Agent Workflow Configuration`
- `Testing / Validation`
- `Implementation / Deployment Management`
- `HealthTech Experience`
- `High-growth Startup Experience`
- `Enterprise SaaS`
- `Product Strategy / Roadmap`
- `Customer Discovery`
- `Requirements Elicitation`
- `Stakeholder Management`
- `Product Analytics`
- `Experimentation`
- `AI Quality Evaluation`
- `Responsible AI / Safety`
- `Customer Support / Defect Triage`
- `Cross-functional Data Science / Engineering Collaboration`
- `Cross-functional Engineering / Analytics Collaboration`
- `QA / Release Quality Management`
- `Digital Analytics`
- `Digital Acquisition Funnels`
- `Telecommunications`
- `Subscription Products`
- `Model Lifecycle`
- `Data Products / APIs`
- `Decisioning Systems`
- `Enterprise Customer Engagement`
- `UX / Design Collaboration`
- `APIs / System Integration`
- `Technical Fluency`
- `AI Tool Usage`
- `Workflow Validation`
- `Technical Background (CS / Engineering or Equivalent)`
- `Fraud Prevention`
- `Identity Verification`
- `KYC / AML`
- `Digital Onboarding / Authentication`
- `Marketplace Experience`
- `Advertising`
- `E-commerce`
- `Agile Product Delivery`
- `Cross-functional Engineering Collaboration`
- `AI-enabled Product Experience`
- `Document Automation`
- `Technical Background`
- `Legal Industry`
- `B2B SaaS Product Management`
- `AI Workflow Design`
- `AI/ML Product Experience`
- `Healthcare Domain Experience`
- `Early-stage Startup Experience`
- `Analytics / Experimentation Tools` — prefer `Digital Analytics` when the JD names GA/Adobe/Quantum Metric/etc. as required product-analytics platforms; use the tools label only when the extra is specific experimentation software as a plus
- `Consumer Product`

Normalization examples:

| JD language | Normalized category |
|---|---|
| output quality, hallucination, bias, safety, accept/reject AI behaviors | `AI Quality Evaluation` |
| precision, recall, false positives, drift | `AI Quality Evaluation` |
| feature engineering, labels, training data, monitoring, feedback loops | `Model Lifecycle` |
| APIs, partner integrations, frontend/backend/data models | `APIs / System Integration` plus `Technical Fluency` if they must discuss this with engineers without coding |
| Cursor, Claude, Figma AI, Gemini to accelerate PM work | `AI Tool Usage` (skill) and `AI-Accelerated Workflow` (work focus) — not an AI domain |
| PIPEDA, privacy-by-design, AI governance, responsible-use guidelines | `Responsible AI / Safety` |
| interviews, discovery sessions, dealer/consumer understanding | `Customer Discovery` |
| Adobe Analytics / Google Analytics / Tableau / Power BI / Quantum Metric / Dynatrace | `Digital Analytics` |
| defect tracking / release quality / QA metrics / release readiness | `QA / Release Quality Management` |
| REST API / API integration / partner API | `APIs / System Integration` |
| analytics without data science language | `Product Analytics` or `Digital Analytics` — **not** Data Science |
| digital analytics tools without A/B, experiment, or test language | `Digital Analytics` — **not** `Experimentation` |
| defect tracking without customer-support language | `QA / Release Quality Management` — **not** Customer Support |
| marketplaces, advertising, e-commerce as a plus | `Marketplace Experience`, `Advertising`, `E-commerce` (split if the JD lists them separately) |

If several bullets map to one category, emit that category **once**.

Years of experience stay in `experience_required`, not inside a skill string.

---

## 9. Company industry, size, and experience

### Industry (`company_industry`)

Infer a short industry label from the JD’s description of the company and product.

Format: `primary industry (adjacent context if stated)`

Example: `Mobile identity verification and digital trust (telecom / identity / fraud prevention)`

Do not use the company’s slogan. Do not guess from the company name alone if the JD already states the business.

### Size (`company_size`)

Only from explicit evidence:

- Stated size (`mid-sized`, `startup`, `Early-stage Startup`, `Fortune 500`, employee bands)
- “The team is small” + seed/first year → `Early-stage Startup` when that is explicit
- Otherwise `"Unknown"`

Do not infer size from “fast-growing,” “Fortune 500 customers,” or “small that is growing into something big” unless a size class is actually stated. Customers being large does not make the employer large.

### Experience (`experience_required`)

- Use the numeric range if stated (`6–8+ years`).
- If no years are stated, `experience_required` = `null` (not `"Unknown"`).
- Put the domain of that experience in `experience_required_detail`, or `null` if none.
- Do not convert title seniority into a year number.

---

## 10. Missing or ambiguous information

| Situation | Action |
|---|---|
| Field not mentioned or too weak to classify | Scalars: `"Unknown"` only if the field is required and has no evidence (company, size, years). Arrays: `[]`. Never `"Unknown"` for AI-not-applicable. |
| Title missing but duties are clearly PM | `job_title`: `"Unknown"`; still classify `pm_level` / `pm_archetype` if duties support it; otherwise Unknown |
| Title says PM, duties are TPM-like | `pm_level` from title; `pm_archetype` from duties |
| AI mentioned only in recruiting, marketing, innovation language, or non-required internal tools | `ai_required`: `"No"`; relevance `None`; domain/use case `[]` |
| No AI in product work or qualifications | `ai_required`: `"No"`; relevance `None`; domain/use case `[]` |
| AI/ML only in Nice to Have / preferred, not in product scope | `ai_required`: `"No"`; relevance `Low`; domain/use case `[]` |
| Weak or adjacent technical hint (analytics, “emerging tech”, defect tracking) | Do not infer Data Science, AI, experimentation, or Customer Support |
| “Cutting-edge technology” with no AI/ML stated | Do not infer AI |
| Adjacent experience listed with OR | Do not treat every OR option as required; record the OR in the detail field |
| Conflicting signals | Prefer explicit qualifications over marketing; prefer responsibilities over adjectives; document the conflict in the relevant `*_detail` field |
| Cannot choose between two archetype labels | Pick the one that dominates **responsibilities**. If still unclear, `"Unknown"` |

Never fill Unknown with outside knowledge of the company.

---

## 11. Consistency across job descriptions

1. Always emit the **same JSON keys**, in the **same order**.
2. Reuse vocabulary tables in this file. Spelling, capitalization, and punctuation must match (e.g. `Fraud / risk decisioning`, not `fraud-risk Decisioning`).
3. Keep lists de-duplicated and short.
4. `pm_work_focus`: 4–7 labels. `ai_domain` / `ai_use_case`: only what is evidenced. Skill categories: typically 6–12 must-haves when responsibilities are used as evidence.
5. When a new JD needs a new label, add it in the same style (`Title case` or the existing pattern) and reuse it thereafter.
6. Do not change a previous JD’s classification because a later JD used different wording for the same thing. Map both to the same normalized label.
7. One JD → one JSON object. No extra commentary keys.
8. Long prose is forbidden except `ai_relevance_reason` and `ambiguity_notes`.

---

## 12. Exact JSON output structure

Every JD analysis must be a single JSON object with **exactly these keys**, in this order:

```json
{
  "company": "",
  "job_title": "",
  "role_family": "",
  "pm_level": "",
  "pm_archetype": "",
  "product_type": "",
  "ai_product_role": "",
  "ai_required": "",
  "ai_domain": [],
  "ai_use_case": [],
  "pm_work_focus": [],
  "company_industry": "",
  "company_size": "",
  "must_have_skill_categories": [],
  "nice_to_have_skill_categories": [],
  "ai_relevance": "",
  "ai_relevance_reason": "",
  "experience_required": "",
  "experience_required_detail": "",
  "ai_ml_experience_required": "",
  "ai_ml_experience_required_detail": "",
  "ambiguity_notes": ""
}
```

### Value types

| Key | Type | Allowed values / notes |
|---|---|---|
| `company` | string | Stated name, or `"Unknown"` |
| `job_title` | string | Stated title, or `"Unknown"` |
| `role_family` | string | `Product Management` \| `Product Operations` \| `Product Marketing` \| `Program Management` \| other evidenced function |
| `pm_level` | string | Seniority enum in §3. Use `"Other"` when `role_family` is not Product Management |
| `pm_archetype` | string | Archetype enum in §4. Use `"Not Applicable"` when the role is not a PM |
| `product_type` | string | One inferred product-type label, or `"Unknown"` |
| `ai_product_role` | string | `"Yes"` \| `"No"` — is AI core to the product value proposition? Independent of `ai_ml_experience_required` |
| `ai_required` | string | `"Yes"` \| `"Partially"` \| `"No"` \| `"Unknown"` |
| `ai_domain` | array of strings | Domain vocabulary in §5.2; `[]` if `ai_required` is `"No"` |
| `ai_use_case` | array of strings | Business-problem labels; `[]` if `ai_required` is `"No"` |
| `pm_work_focus` | array of strings | Work-focus vocabulary in §7; `[]` if none |
| `company_industry` | string | Short inferred industry, or `"Unknown"` |
| `company_size` | string | Explicit size class, or `"Unknown"` |
| `must_have_skill_categories` | array of strings | Normalized categories; `[]` if none can be supported |
| `nice_to_have_skill_categories` | array of strings | Normalized categories, or `[]` if none |
| `ai_relevance` | string | `"None"` \| `"Low"` \| `"Medium"` \| `"High"` \| `"Core"` |
| `ai_relevance_reason` | string | One sentence |
| `experience_required` | string or null | Range as stated, or `null` if no years are given |
| `experience_required_detail` | string or null | Where those years must come from, or `null` |
| `ai_ml_experience_required` | string | `"Yes"` \| `"No"` \| `"Unknown"` |
| `ai_ml_experience_required_detail` | string | What was actually required, or `"Unknown"` |
| `ambiguity_notes` | string | Blank `""` unless a classification is contested |

Output JSON only for each JD unless the user asks for commentary.

Do not add keys. Do not omit keys. Do not nest extra objects.

---

## 13. Reference analyses

Use these as the target level of reasoning and abstraction.

### 13.1 EnStream

**How to think:**

- Kind of job → **Technical AI Product Manager** (model productization with DS/ML, not a generic feature PM)
- AI involved → **Fraud / Risk Decisioning + Trust Scoring** (use case), built with **Machine Learning + Anomaly Detection + Model Explainability** (domain)
- What the PM must do → **model lifecycle + AI quality evaluation + APIs + enterprise product + governance**

**Gold-standard JSON:**

```json
{
  "company": "EnStream",
  "job_title": "Lead Product Manager – AI & Trust Intelligence",
  "pm_level": "Lead Product Manager",
  "pm_archetype": "Technical AI Product Manager",
  "product_type": "Enterprise trust-intelligence / decisioning data product (scores, APIs, dashboards, decision engines) on a mobile identity platform",
  "ai_required": "Yes",
  "ai_domain": [
    "Machine Learning",
    "Anomaly Detection",
    "Model Explainability"
  ],
  "ai_use_case": [
    "Fraud / Risk Decisioning",
    "Trust Scoring"
  ],
  "pm_work_focus": [
    "Model Lifecycle",
    "AI Quality Evaluation",
    "APIs",
    "Enterprise Product",
    "Responsible AI / Governance"
  ],
  "company_industry": "Mobile identity verification and digital trust (telecom / identity / fraud prevention)",
  "company_size": "Mid-sized",
  "must_have_skill_categories": [
    "AI/ML Product Management",
    "Model Lifecycle",
    "AI Quality Evaluation",
    "Data Products / APIs",
    "Decisioning Systems",
    "Enterprise Customer Engagement",
    "Responsible AI / Safety",
    "Cross-functional Data Science / Engineering Collaboration"
  ],
  "nice_to_have_skill_categories": [
    "Fraud Prevention",
    "Identity Verification",
    "KYC / AML",
    "Digital Onboarding / Authentication"
  ],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The PM owns AI as the product: turning models into enterprise trust scores and risk decisions, then governing how those outputs are explained and used.",
  "experience_required": "6–8+ years",
  "experience_required_detail": "Product management in AI/ML, data products, fraud/risk, digital identity, cybersecurity, fintech, telecom, enterprise SaaS, or decisioning platforms.",
  "ai_ml_experience_required": "Yes",
  "ai_ml_experience_required_detail": "Model-workflow familiarity and AI/ML product concepts are explicit. The 6–8+ years may be in AI/ML or listed adjacent domains, not AI/ML only.",
  "ambiguity_notes": ""
}
```

### 13.2 Trader Interactive

This is the reference for **must-have from core responsibilities**, not only the Requirements section.

**How to think:**

- Kind of job → **Technical AI Product Manager**
- AI involved → **Recommendations + Pricing + Search + Workflow Automation + Conversational Assistance** (use case), built with **Machine Learning + Generative AI / LLM** (domain)
- What the PM must do → **product strategy + customer discovery + roadmapping + experimentation + AI quality evaluation + responsible AI + delivery**

Must-haves include strategy, discovery, analytics, DS/engineering collaboration, and AI quality/safety because they are essential to the seat, even where they appear under “What you’ll do.” Nice-to-haves are only plus-tagged domain experience and tools.

**Gold-standard JSON:**

```json
{
  "company": "Trader Interactive",
  "job_title": "Senior Product Manager (AI)",
  "pm_level": "Senior Product Manager",
  "pm_archetype": "Technical AI Product Manager",
  "product_type": "Two-sided digital marketplace product with AI-powered consumer and dealer experiences",
  "ai_required": "Yes",
  "ai_domain": [
    "Machine Learning",
    "Generative AI / LLM"
  ],
  "ai_use_case": [
    "Recommendations",
    "Pricing",
    "Search",
    "Workflow Automation",
    "Conversational Assistance"
  ],
  "pm_work_focus": [
    "Product Strategy",
    "Customer Discovery",
    "Roadmapping",
    "Experimentation",
    "AI Quality Evaluation",
    "Responsible AI / Governance",
    "Delivery / Program Management"
  ],
  "company_industry": "Digital Marketplace",
  "company_size": "~1,800 employees (CAR Group worldwide)",
  "must_have_skill_categories": [
    "AI/ML Product Management",
    "Product Strategy / Roadmap",
    "Customer Discovery",
    "Requirements Elicitation",
    "Stakeholder Management",
    "Product Analytics",
    "Experimentation",
    "Cross-functional Data Science / Engineering Collaboration",
    "AI Quality Evaluation",
    "Responsible AI / Safety",
    "Customer Support / Defect Triage"
  ],
  "nice_to_have_skill_categories": [
    "Marketplace Experience",
    "Advertising",
    "E-commerce",
    "B2B SaaS",
    "Analytics / Experimentation Tools"
  ],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The PM’s entire seat is owning AI-powered marketplace products: strategy, discovery, delivery, and quality/safety of ML and LLM features. Remove AI and the role disappears.",
  "experience_required": "5+ years",
  "experience_required_detail": "5+ years PM/PO in software product development; JD also lists a 4–6 year bullet covering PM, product ownership, business analytics, or beta analytics.",
  "ai_ml_experience_required": "Yes",
  "ai_ml_experience_required_detail": "2+ years working on AI/ML-powered features or data products",
  "ambiguity_notes": ""
}
```

### 13.3 YouSet

This is the reference for a **builder / Product Owner** seat where AI is partial.

**How to think:**

- Kind of job → **Technical / Execution-focused Product Manager** (specs, backlog, ship with engineers — not a roadmap PM and not an AI PM)
- AI involved → **AI-powered insurance features + Workflow Automation** (use case), built with **Generative AI / LLM + Machine Learning** (domain). Using Cursor/Claude is work focus / skill, not domain.
- What the PM must do → **requirements definition + backlog + delivery execution + APIs / system integration + analytics + AI quality evaluation + AI-accelerated workflow + workflow validation**
- `ai_required` = `Partially` because AI features are evaluated and AI tools are required, but the product is still a digital insurance platform.

Must-haves include technical fluency, API integration, AI tool usage, and workflow validation because they are essential to the seat. No plus-tagged extras → `nice_to_have_skill_categories` is `[]`.

**Gold-standard JSON:**

```json
{
  "company": "YouSet",
  "job_title": "Product Owner",
  "pm_level": "Product Manager",
  "pm_archetype": "Technical / Execution-focused Product Manager",
  "product_type": "Consumer digital insurance platform with partner APIs and broker workflows",
  "ai_required": "Partially",
  "ai_domain": [
    "Generative AI / LLM",
    "Machine Learning"
  ],
  "ai_use_case": [
    "AI-powered insurance features",
    "Workflow Automation"
  ],
  "pm_work_focus": [
    "Requirements Definition",
    "Backlog Management",
    "Delivery Execution",
    "APIs / System Integration",
    "Product Analytics",
    "AI Quality Evaluation",
    "AI-Accelerated Workflow",
    "Workflow Validation"
  ],
  "company_industry": "Digital Insurance",
  "company_size": "Unknown",
  "must_have_skill_categories": [
    "Requirements Elicitation",
    "Stakeholder Management",
    "UX / Design Collaboration",
    "Product Analytics",
    "APIs / System Integration",
    "AI Quality Evaluation",
    "AI Tool Usage",
    "Workflow Validation",
    "Technical Fluency"
  ],
  "nice_to_have_skill_categories": [],
  "ai_relevance": "Medium",
  "ai_relevance_reason": "The seat is an execution Product Owner for an insurance web app. AI features must be evaluated and AI tools must be used, but the job still exists without AI as its primary product.",
  "experience_required": "2+ years",
  "experience_required_detail": "Product Owner or similar role in a fast-paced, execution-driven environment.",
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "No years of AI/ML product or model experience are stated. The JD requires AI productivity tools and evaluation of existing LLM and predictive-model features.",
  "ambiguity_notes": ""
}
```

### 13.4 Rogers

This is the reference for a **non-AI Core Product Manager** (commerce / journey ownership).

**How to think:**

- Kind of job → **Core Product Manager** (strategy + roadmap + journeys + delivery; not a technical/AI PM and not a builder-only PO)
- AI involved → none. `ai_required` = `No`, `ai_relevance` = `None`, `ai_domain` / `ai_use_case` = `[]`
- What the PM must do → **product strategy + roadmapping + customer journey optimization + delivery + requirements + analytics + QA / release quality + customer discovery**

Must-haves come from qualifications and essential responsibilities (including QA ownership and digital analytics platforms). Nice-to-haves are only the strongly-preferred OR-list: telecom, subscription products, digital acquisition funnels.

**Gold-standard JSON:**

```json
{
  "company": "Rogers",
  "job_title": "Product Manager, Wireline eCommerce",
  "pm_level": "Product Manager",
  "pm_archetype": "Core Product Manager",
  "product_type": "Consumer telecom eCommerce product across web and mobile",
  "ai_required": "No",
  "ai_domain": [],
  "ai_use_case": [],
  "pm_work_focus": [
    "Product Strategy",
    "Roadmapping",
    "Customer Journey Optimization",
    "Delivery Execution",
    "Requirements Definition",
    "Product Analytics",
    "QA / Release Quality",
    "Customer Discovery"
  ],
  "company_industry": "Telecommunications",
  "company_size": "Unknown",
  "must_have_skill_categories": [
    "Product Strategy / Roadmap",
    "Customer Discovery",
    "Requirements Elicitation",
    "Stakeholder Management",
    "Product Analytics",
    "E-commerce",
    "Digital Analytics",
    "QA / Release Quality Management",
    "Cross-functional Engineering / Analytics Collaboration"
  ],
  "nice_to_have_skill_categories": [
    "Telecommunications",
    "Subscription Products",
    "Digital Acquisition Funnels"
  ],
  "ai_relevance": "None",
  "ai_relevance_reason": "The role owns Wireline eCommerce strategy, customer journeys, delivery, analytics, and release quality. The JD does not describe AI/ML products, models, AI workflows, or AI skills.",
  "experience_required": "5+ years",
  "experience_required_detail": "Product Management, Digital Product Development, eCommerce, Digital Experience, or related technology roles.",
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "No AI/ML product, model, or tool experience is stated as a qualification.",
  "ambiguity_notes": ""
}
```

### 13.5 RBC Borealis

This is the reference for an **internal AI platform** seat (enablement + productivity, not a single customer-facing AI feature).

**How to think:**

- Kind of job → **AI Platform Product Manager**
- AI involved → **Enterprise AI enablement + employee productivity + AI solution development** (use case), built with **Machine Learning + AI Platform / Infrastructure + Responsible AI** (domain)
- What the PM must do → **platform strategy + product roadmapping + customer discovery + requirements + AI adoption + enterprise product management + stakeholder management**
- `Responsible AI` is in domain because the product is a **compliant** enterprise AI/data platform, not because the About section mentions research.

**Gold-standard JSON:**

```json
{
  "company": "RBC Borealis",
  "job_title": "Senior Product Manager",
  "pm_level": "Senior Product Manager",
  "pm_archetype": "AI Platform Product Manager",
  "product_type": "Enterprise AI platform / internal productivity platform",
  "ai_required": "Yes",
  "ai_domain": [
    "Machine Learning",
    "AI Platform / Infrastructure",
    "Responsible AI"
  ],
  "ai_use_case": [
    "Enterprise AI enablement",
    "Employee productivity",
    "AI solution development"
  ],
  "pm_work_focus": [
    "Platform Strategy",
    "Product Roadmapping",
    "Customer Discovery",
    "Requirements Definition",
    "AI Adoption",
    "Enterprise Product Management",
    "Stakeholder Management"
  ],
  "company_industry": "Financial Services",
  "company_size": "Large",
  "must_have_skill_categories": [
    "AI/ML Product Management",
    "Technical Background (CS / Engineering or Equivalent)",
    "Customer Discovery",
    "Requirements Elicitation",
    "Stakeholder Management",
    "Product Strategy / Roadmap",
    "UX / Design Collaboration",
    "Cross-functional Engineering / Analytics Collaboration",
    "Technical Fluency"
  ],
  "nice_to_have_skill_categories": [],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The PM owns capabilities on RBC Assist, an internal AI/ML platform for enterprise teams. Remove AI and the seat disappears.",
  "experience_required": "2–4 years",
  "experience_required_detail": "Product management in a top-tier technology company, with a focus on AI or machine learning products.",
  "ai_ml_experience_required": "Yes",
  "ai_ml_experience_required_detail": "2–4 years with a focus on AI or ML products. Shipping experience is stated as AI/ML-powered features or enterprise productivity tools.",
  "ambiguity_notes": "Title is Senior Product Manager but required experience is 2–4 years and the JD describes a hands-on seat working under senior PMs."
}
```

### 13.6 RBC Borealis — Principal Product Manager, AI Solutions

This is the reference for **applied AI transforming a business line**, distinct from the Assist platform seat.

**How to think:**

- Kind of job → **AI Solutions Product Manager** (not AI Platform Product Manager)
- AI involved → **Mortgage business transformation + AI-enabled financial services solutions** (use case), built with **Applied AI + Machine Learning + Responsible AI** (domain)
- What the PM must do → **AI product strategy + product vision + enterprise transformation + roadmapping + business case + AI adoption + stakeholder management + AI system evaluation**
- `Applied AI` is the domain when the JD is “leverage AI to solve a real-world business problem” without naming LLM/RAG/CV
- `Responsible AI` is in domain because the solution sits in a regulated bank with legal/compliance stakeholders, not because the About section lists research topics

**Gold-standard JSON:**

```json
{
  "company": "RBC Borealis",
  "job_title": "Principal Product Manager, AI Solutions",
  "pm_level": "Principal Product Manager",
  "pm_archetype": "AI Solutions Product Manager",
  "product_type": "Enterprise AI solution transforming mortgage business processes",
  "ai_required": "Yes",
  "ai_domain": [
    "Applied AI",
    "Machine Learning",
    "Responsible AI"
  ],
  "ai_use_case": [
    "Mortgage business transformation",
    "AI-enabled financial services solutions"
  ],
  "pm_work_focus": [
    "AI Product Strategy",
    "Product Vision",
    "Enterprise Transformation",
    "Roadmapping",
    "Business Case Development",
    "AI Adoption",
    "Stakeholder Management",
    "AI System Evaluation"
  ],
  "company_industry": "Financial Services",
  "company_size": "Large",
  "must_have_skill_categories": [
    "AI/ML Product Management",
    "Enterprise Product Strategy",
    "Product Vision",
    "Executive Stakeholder Management",
    "Technical AI Fluency",
    "AI System Evaluation / Monitoring",
    "Cross-functional Research / Engineering Collaboration",
    "Product Lifecycle Management"
  ],
  "nice_to_have_skill_categories": [],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The PM’s seat is defining and shipping AI/ML products that transform RBC’s mortgage business. Remove AI and the role disappears.",
  "experience_required": "8+ years",
  "experience_required_detail": "Product management in a top-tier technology company or large enterprise, with a focus on AI/ML-based products, including full lifecycle in a large matrixed enterprise.",
  "ai_ml_experience_required": "Yes",
  "ai_ml_experience_required_detail": "8+ years with a focus on AI/ML-based products. Also requires familiarity with AI/ML concepts and system evaluation, monitoring, and optimization.",
  "ambiguity_notes": ""
}
```

### 13.7 Good Standing AI

This is the reference for a **B2B SaaS PM** where AI is only preferred.

**How to think:**

- Kind of job → **B2B SaaS Product Manager**
- AI involved → none required. `ai_required` = `No`, `ai_relevance` = `Low` (AI/ML is nice-to-have; company name includes AI)
- What the PM must do → **product strategy + roadmapping + customer discovery + requirements + delivery + analytics + enterprise GTM + agile delivery**
- Split nice-to-have AI vs document automation; do not promote preferred B2B SaaS into must-have if the years bullet says “preferably”

**Gold-standard JSON:**

```json
{
  "company": "Good Standing AI",
  "job_title": "Product Manager - Compliance Solutions",
  "pm_level": "Product Manager",
  "pm_archetype": "B2B SaaS Product Manager",
  "product_type": "B2B compliance automation platform for legal and enterprise users",
  "ai_required": "No",
  "ai_domain": [],
  "ai_use_case": [],
  "pm_work_focus": [
    "Product Strategy",
    "Roadmapping",
    "Customer Discovery",
    "Requirements Definition",
    "Delivery Execution",
    "Product Analytics",
    "Enterprise Product Management",
    "Agile Delivery"
  ],
  "company_industry": "Legal Tech",
  "company_size": "Unknown",
  "must_have_skill_categories": [
    "Product Strategy / Roadmap",
    "Customer Discovery",
    "Requirements Elicitation",
    "Stakeholder Management",
    "Product Analytics",
    "Agile Product Delivery",
    "Cross-functional Engineering Collaboration"
  ],
  "nice_to_have_skill_categories": [
    "B2B SaaS",
    "Legal Industry",
    "AI-enabled Product Experience",
    "Document Automation",
    "Technical Background"
  ],
  "ai_relevance": "Low",
  "ai_relevance_reason": "The role focuses on compliance automation, product strategy, customer discovery, requirements, and delivery. AI/ML experience is only a preferred qualification and not required for the product scope.",
  "experience_required": "3+ years",
  "experience_required_detail": "Product management experience, preferably in B2B SaaS.",
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "Experience with AI/ML products or document automation is listed under Nice to Have only.",
  "ambiguity_notes": ""
}
```

### 13.8 exacare ai

This is the reference for an **AI-native vertical product** where AI is Core to the product but prior AI/ML PM experience is **not** required.

**How to think:**

- Kind of job → **Applied AI Product Manager** (vertical AI in healthcare workflows — not AI Platform, not generic AI Solutions)
- `ai_product_role` = Yes, `ai_relevance` = Core, because unstructured packets → clinical insights **is** the product
- `ai_ml_experience_required` = No, because AI/ML-powered product experience is Bonus Points
- Domain from product capability: Applied AI, Machine Learning, Document AI / NLP
- Use cases are the **problems AI solves**, not the industry (healthcare is industry)
- Claude Code is AI-accelerated PM work, not AI product experience — do not put `AI Tool Usage` in the same bucket as AI/ML product skills
- `B2B SaaS Product Management` is must-have because the PM owns a B2B SaaS product end-to-end; “ideally B2B SaaS” years language does not block that

**Gold-standard JSON:**

```json
{
  "company": "exacare ai",
  "job_title": "Senior Product Manager",
  "pm_level": "Senior Product Manager",
  "pm_archetype": "Applied AI Product Manager",
  "product_type": "AI-native B2B healthcare workflow platform",
  "ai_product_role": "Yes",
  "ai_required": "Yes",
  "ai_domain": [
    "Applied AI",
    "Machine Learning",
    "Document AI / NLP"
  ],
  "ai_use_case": [
    "Document Intelligence",
    "Clinical Decision Support",
    "Healthcare Workflow Automation",
    "Referral Placement Optimization"
  ],
  "pm_work_focus": [
    "Product Strategy",
    "Customer Discovery",
    "0-to-1 Product Building",
    "Roadmapping",
    "AI Product Development",
    "AI Workflow Design",
    "Enterprise Product Management",
    "Agile Delivery"
  ],
  "company_industry": "Health Tech",
  "company_size": "Unknown",
  "must_have_skill_categories": [
    "Product Strategy / Roadmap",
    "Customer Discovery",
    "Requirements Elicitation",
    "Stakeholder Management",
    "B2B SaaS Product Management",
    "AI-enabled Product Experience",
    "Cross-functional Engineering Collaboration",
    "AI Workflow Design"
  ],
  "nice_to_have_skill_categories": [
    "AI/ML Product Experience",
    "Healthcare Domain Experience",
    "Early-stage Startup Experience"
  ],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The product is an AI operating system that turns unstructured referral packets into clinical insights and next steps. The PM shapes AI-powered workflows with AI/ML engineering. Prior AI/ML product experience is bonus only.",
  "experience_required": "5+ years",
  "experience_required_detail": "Product management, ideally in fast-paced B2B SaaS, owning complex software through the full product lifecycle.",
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "AI/ML product experience is preferred but not required. The role requires partnering with AI/ML teams and shaping AI-powered workflows.",
  "ambiguity_notes": ""
}
```

### 13.9 Miovision

This is the reference for **Applied AI in a domain product** where AI is Core, prior AI/ML years are not required, and sensing ≠ Computer Vision.

**How to think:**

- Kind of job → **Applied AI Product Manager** (traffic/transportation domain, not an AI platform)
- `ai_product_role` = Yes, `ai_relevance` = Core, because the mandate is to move from data visualization to **automated, predictive optimization** via AI
- `ai_ml_experience_required` = No — AI is the product direction, not a listed years/experience qualification
- Use cases = the **AI transformation**, not broad areas like “traffic detection”
- Do not infer Computer Vision from multi-modal sensing/detection
- Ignore hiring-process AI
- Keep economics, executive stakeholders, and PM mentoring visible even though AI is Core
- `experience_required` = `null` when no years are stated

**Gold-standard JSON:**

```json
{
  "company": "Miovision",
  "job_title": "Senior Product Manager",
  "pm_level": "Senior Product Manager",
  "pm_archetype": "Applied AI Product Manager",
  "product_type": "Intelligent transportation optimization platform integrating software, hardware, sensing data, and AI",
  "ai_product_role": "Yes",
  "ai_required": "Yes",
  "ai_domain": [
    "Applied AI",
    "Machine Learning"
  ],
  "ai_use_case": [
    "Predictive Traffic Optimization",
    "Adaptive Traffic Control",
    "Automated Infrastructure Optimization"
  ],
  "pm_work_focus": [
    "Product Strategy",
    "Product Vision",
    "Roadmapping",
    "Customer Discovery",
    "Business Case Development",
    "AI Product Development",
    "Product Economics",
    "Enterprise Product Management",
    "Stakeholder Management",
    "Product Leadership"
  ],
  "company_industry": "Intelligent Transportation",
  "company_size": "Unknown",
  "must_have_skill_categories": [
    "Product Strategy / Roadmap",
    "Customer Discovery",
    "Enterprise Product Strategy",
    "Executive Stakeholder Management",
    "AI-enabled Product Experience",
    "Cross-functional Engineering Collaboration",
    "Business Case Development",
    "Product Economics / Unit Economics",
    "Technical Fluency",
    "Product Leadership / Mentoring"
  ],
  "nice_to_have_skill_categories": [],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The PM must define how AI and data move the product from reactive visualization to automated, predictive optimization. Hiring-process AI is ignored.",
  "experience_required": null,
  "experience_required_detail": null,
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "The role must shape AI-enabled product strategy. Prior AI/ML product experience is not listed as a qualification.",
  "ambiguity_notes": ""
}
```

### 13.10 Mercury

This is the reference for a **non-PM “Product” title**. Classify role family first.

**How to think:**

- `role_family` = Product Operations
- `pm_level` = Other, `pm_archetype` = **Not Applicable** (not Unknown)
- product_type = internal operating systems, not banking
- No AI
- Work focus and skills are ops/program categories, not a reduced PM skill list
- “High-growth technology company” ≠ Early-stage Startup Experience

**Gold-standard JSON:**

```json
{
  "company": "Mercury",
  "job_title": "Senior Product Operations Specialist",
  "role_family": "Product Operations",
  "pm_level": "Other",
  "pm_archetype": "Not Applicable",
  "product_type": "Internal product operating systems and programs",
  "ai_product_role": "No",
  "ai_required": "No",
  "ai_domain": [],
  "ai_use_case": [],
  "pm_work_focus": [
    "Product Operations",
    "Program Design",
    "Launch Operations",
    "PM Onboarding",
    "Organizational Enablement",
    "Cross-functional Program Management",
    "Process Improvement",
    "Product Culture"
  ],
  "company_industry": "FinTech",
  "company_size": "Unknown",
  "must_have_skill_categories": [
    "Product Operations",
    "Program Management",
    "Systems Thinking",
    "Cross-functional Leadership",
    "Process Design / Improvement",
    "Stakeholder Management",
    "Operating Model Design",
    "Organizational Enablement",
    "Ambiguity Management"
  ],
  "nice_to_have_skill_categories": [
    "High-growth Tech Environment",
    "Product / Engineering Organization Experience"
  ],
  "ai_relevance": "None",
  "ai_relevance_reason": "The seat owns product-org operating programs. The JD does not describe AI products, AI workflows, or AI skills.",
  "experience_required": "3–5 years",
  "experience_required_detail": "Product Operations, Program Management, Business Operations, Chief of Staff, Consulting, or a similar cross-functional role, ideally supporting product or engineering in a high-growth technology company.",
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "No AI/ML product, model, or tool experience is stated.",
  "ambiguity_notes": ""
}
```

### 13.11 Blair AI

This is the reference for an **AI-core job that is not a Product Manager**.

**How to think:**

- `role_family` = Customer Implementation; `pm_archetype` = Not Applicable
- AI is Core because the work **is** deploying/configuring/testing/tuning AI agents
- `ai_ml_experience_required` = No — hands-on with agents ≠ prior AI/ML PM/model years
- Domain: AI Agent, Applied AI, Document Automation — do **not** infer NLP/LLM
- Use cases = the listed clinic workflows, not “Health Tech”
- Workflow configuration ≠ model development or agent architecture
- `company_size` = Early-stage Startup when seed + small team + first year are explicit

**Gold-standard JSON:**

```json
{
  "company": "Blair AI",
  "job_title": "Agent Deployment Manager",
  "role_family": "Customer Implementation",
  "pm_level": "Other",
  "pm_archetype": "Not Applicable",
  "product_type": "Healthcare AI agent platform for clinic front-office workflow automation",
  "ai_product_role": "Yes",
  "ai_required": "Yes",
  "ai_domain": [
    "AI Agent",
    "Applied AI",
    "Document Automation"
  ],
  "ai_use_case": [
    "Referral Management",
    "Patient Intake / Scheduling",
    "Healthcare Workflow Automation",
    "Document Processing",
    "Inbound / Outbound Call Automation",
    "Follow-up Workflow Automation"
  ],
  "pm_work_focus": [
    "Customer Discovery",
    "AI Agent Workflow Configuration",
    "Workflow Validation",
    "AI System Evaluation",
    "Failure Analysis",
    "Deployment / Program Management",
    "Stakeholder Management",
    "Post-launch Optimization"
  ],
  "company_industry": "Health Tech",
  "company_size": "Early-stage Startup",
  "must_have_skill_categories": [
    "Technical Fluency",
    "Workflow Analysis",
    "Customer Discovery",
    "AI Agent Workflow Configuration",
    "Testing / Validation",
    "AI System Evaluation / Monitoring",
    "Stakeholder Management",
    "Cross-functional Engineering Collaboration",
    "Implementation / Deployment Management"
  ],
  "nice_to_have_skill_categories": [
    "Healthcare Domain Experience",
    "HealthTech Experience",
    "High-growth Startup Experience",
    "Enterprise SaaS"
  ],
  "ai_relevance": "Core",
  "ai_relevance_reason": "The role directly owns the deployment, configuration, testing, and improvement of AI agents in live clinic workflows. AI is central to the work itself, not just the company brand or hiring process.",
  "experience_required": null,
  "experience_required_detail": "No specific years are stated. Relevant backgrounds include consulting, banking, solutions engineering, customer operations, product operations, or other analytical customer-facing roles.",
  "ai_ml_experience_required": "No",
  "ai_ml_experience_required_detail": "The role requires hands-on work with AI agents and agent performance, but prior formal AI/ML product or model experience is not explicitly required.",
  "ambiguity_notes": "This is an AI-heavy implementation/deployment role, not a Product Manager role. Document processing is explicit, but NLP or LLM should not be inferred because the JD does not name those technologies."
}
```

Future JDs should reach this same abstraction: few labels, clean splits, no JD paraphrase, must-haves include essential responsibilities.
