"""
How Sofia's evidence is positioned for a given posting: the resume playbook.

Three files, three jobs:

    experience_bank.py    what is true. The only source of facts.
    candidate_profile.py  what Sofia wants. Decides APPLY / MAYBE / SKIP.
    resume_versions.py    how to position the truth for one posting: which of
                          four resume versions to write, which projects lead,
                          how much space each employer gets, which metric each
                          bullet carries, and how bullets are written.

Nothing here is evidence. A version can tell the writer to lead with a project;
it can never add a claim the bank does not make. Projects are referred to by
the bank's `id`, and tests/test_versions.py fails if one does not exist.

The model chooses the version. It reads the posting against VERSIONS and the
routing rules while building the evidence map — a judgement about what the
hiring manager is actually hiring for, which a keyword count cannot make. Python
then reads the choice back (parse_version), and if the model did not state one
cleanly, falls back to a plain keyword score (keyword_route) so a run never
stalls on formatting. Both are recorded in run.json.
"""

import re

# ---------------------------------------------------------------------------
# The governing principle, stated once and repeated to every writer.
# ---------------------------------------------------------------------------

PRINCIPLE = (
    "Describe the career as a series of customer and business problems Sofia "
    "identified, product investments she evaluated, decisions she made, products "
    "she developed and outcomes she helped achieve. AI, APIs, automation, analytics "
    "and infrastructure are the tools that enabled those outcomes. Product "
    "management is the primary identity; technical sophistication is the "
    "competitive advantage. A resume that reads like a list of technical "
    "implementations has failed and must be rewritten."
)

CAREER_PROGRESSION = (
    "Confluent: technical foundation and enterprise customer understanding -> "
    "Axial: autonomous customer-facing product management with commercial outcomes "
    "-> JPMorgan Chase: specialization in applied AI and agentic product development."
)

# ---------------------------------------------------------------------------
# The four versions. Each is genuinely different — identity, space per
# employer, which projects lead, which part of each project is emphasized,
# which metric, how much technical depth, which skills — not one resume with a
# new summary. `lead` lists bank project ids in the order they should appear
# under each employer; `optional` may replace or join them when the posting
# calls for it. Reverse chronological employer order is fixed in every version.
# ---------------------------------------------------------------------------

VERSIONS = {
    "general_pm": {
        "label": "General Product Manager",
        "identity": (
            "A commercially oriented B2B product manager with autonomous product "
            "ownership, marketplace experience, analytical decision-making and a "
            "technical foundation. AI is an added competency, not the identity."
        ),
        "target_roles": [
            "Product Manager", "Senior Product Manager", "B2B SaaS Product Manager",
            "Marketplace Product Manager", "Growth Product Manager",
            "Customer Experience Product Manager", "Fintech Product Manager",
            "Workflow Product Manager", "early-stage startup Product Manager",
            "Product Manager for activation, engagement or conversion",
        ],
        "choose_when": [
            "own a customer-facing product and roadmap",
            "improve activation, conversion, engagement or retention",
            "grow a two-sided marketplace",
            "improve customer experience or customer workflows (including fintech)",
            "product strategy, discovery, product-market fit, experimentation and go-to-market are the core of the posting",
        ],
        "headline_hint": "PRODUCT MANAGER | B2B PRODUCTS, MARKETPLACES & GROWTH",
        "summary_default": {
            "default": "omit",
            "when": (
                "Exclude by default, including for growth and marketplace roles: the "
                "Axial bullets establish the match on their own. Include only when the "
                "final_test passes — for example a fintech workflow role where the "
                "JPMorgan and Axial experience must be connected for the recruiter."
            ),
        },
        "summary_hint": (
            "Product Manager with four years of experience building B2B marketplaces "
            "and customer-facing products, driving growth, engagement and conversion "
            "through customer research, product strategy and experimentation. "
            "Technical foundation in enterprise software engineering, with recent "
            "specialization in applied AI."
        ),
        "allocation": {"JPMorgan Chase": 3, "Axial": "5-6", "Confluent": 1, "Projects": "usually omit"},
        "lead": {
            "Axial": ["axial.partner_integrations", "axial.smartshare", "axial.mobile",
                      "axial.ai_headlines"],
            "JPMorgan Chase": ["jpm.feedback_classification", "jpm.meeting_summarization",
                               "jpm.advisor_intelligence"],
            "Confluent": ["confluent.kafka"],
        },
        "optional": ["axial.passport", "jpm.eval_framework", "axial.notifications"],
        "axial_scope_bullet": (
            "Open Axial with portfolio ownership: promotion, three to four concurrent "
            "initiatives, pitching investments to the CEO and Head of Product on "
            "customer demand, commercial impact and engineering effort."
        ),
        "emphasis": [
            "Axial is the substantive centerpiece even though JPMorgan appears first",
            "For JPMorgan, emphasize discovery, root cause and outcome; one bullet at most on evaluation mechanics",
            "AI headlines framed as experimentation and buyer engagement, not as an AI feature",
        ],
        "sub_tailoring": {
            "growth": "Lead with supply acquisition, engagement and conversion metrics.",
            "marketplace": (
                "Connect supply growth, buyer demand, transaction progression and trust "
                "(Passport earns a bullet). Never claim marketplace liquidity metrics "
                "that were not measured."
            ),
            "customer_experience": "Elevate the mobile redesign, SmartShare and the 44% support-ticket reduction.",
            "fintech_workflow": "Elevate SmartShare's transaction workflow and JPMorgan's advisor workflows.",
        },
        "metric_priority": [
            "growth, transaction progression and conversion",
            "engagement, adoption and retention",
            "customer experience",
            "operational efficiency",
            "technical delivery",
        ],
        "skills": ["Product Strategy", "Roadmap Prioritization", "Customer Discovery",
                   "Funnel Optimization", "Product Analytics", "Controlled Experimentation",
                   "Go-to-Market", "SQL", "Hex", "GA4", "FullStory", "Figma"],
        "deprioritize": [
            "detailed Kafka architecture", "regulatory approval detail",
            "deep LLM evaluation mechanics", "infrastructure migration",
            "long lists of AI tools", "unquantified personal projects",
        ],
        "recruiter_takeaway": (
            "An autonomous product manager who grows customer-facing B2B products, "
            "understands customer behavior, prioritizes investments and improves "
            "measurable business outcomes."
        ),
    },

    "ai_pm": {
        "label": "AI Product Manager",
        "identity": (
            "A product manager specializing in applied AI — customer-facing generative "
            "AI, evaluation strategy, LLM-powered workflows and agentic products — who "
            "has the product fundamentals too. Not an implementation specialist or a "
            "prompt engineer."
        ),
        "target_roles": [
            "AI Product Manager", "Applied AI Product Manager", "Generative AI Product Manager",
            "Senior AI Product Manager", "Agentic AI Product Manager",
            "AI Automation Product Manager", "AI Evaluation Product Manager",
            "Conversational AI Product Manager", "Enterprise AI Product Manager",
            "Product Manager for AI-powered vertical SaaS", "Product Manager at an applied AI startup",
        ],
        "choose_when": [
            "build AI-powered user experiences",
            "develop AI agents or agentic workflows",
            "define AI evaluation, model behavior or AI quality",
            "RAG, prompt design, human-in-the-loop systems or AI reliability are core to the posting",
        ],
        "headline_hint": "AI PRODUCT MANAGER | APPLIED AI, AGENTS & EVALUATION",
        "summary_default": {
            "default": "conditional",
            "when": (
                "Include when it connects traditional PM experience (Axial's marketplace ownership and experimentation) with applied AI expertise (JPMorgan's evaluation, RAG and agentic work) — the combination is the differentiator. Omit when the AI bullets alone already make the case."
            ),
        },
        "summary_hint": (
            "Product Manager with four years of experience developing B2B and AI-powered "
            "products, combining product strategy and experimentation with applied "
            "generative AI, LLM evaluation and agentic workflows. Launched customer-facing "
            "AI features and develops enterprise AI products in financial services."
        ),
        "allocation": {"JPMorgan Chase": 4, "Axial": "4-5", "Confluent": 1,
                       "Projects": "one line if space permits"},
        "lead": {
            "JPMorgan Chase": ["jpm.feedback_classification", "jpm.eval_framework",
                               "jpm.meeting_summarization", "jpm.advisor_intelligence"],
            "Axial": ["axial.ai_headlines", "axial.smartshare", "axial.partner_integrations",
                      "axial.mobile"],
            "Confluent": ["confluent.kafka"],
            "Projects": ["personal.ai_daily_brief"],
        },
        "optional": ["personal.job_agent"],
        "axial_scope_bullet": (
            "Include portfolio ownership and executive pitches as one bullet if space "
            "allows; AI headlines lead Axial because they prove customer-facing AI "
            "outside an enterprise incubator."
        ),
        "emphasis": [
            "Every AI bullet ties to a customer or business outcome, not to AI terminology",
            "AI headlines establish customer-facing AI with controlled experimentation",
        ],
        "sub_tailoring": {
            "evaluation": (
                "Lead JPMorgan with the evaluation framework: defining acceptable AI "
                "behavior, user expectations as criteria, factuality, hard-fail "
                "thresholds, prompt iteration, evaluation-informed release decisions. "
                "Never imply foundation-model training or research-scale benchmarks."
            ),
            "agentic": (
                "Elevate the multi-agent initiative — producer-critic workflows, "
                "Jobs-to-be-Done taxonomy, evaluation strategy, problem decomposition — "
                "in the present tense and clearly in development. Claim only the "
                "capabilities the bank states."
            ),
            "automation": "Lead JPMorgan with feedback classification and its 80% triage reduction.",
            "ai_growth": "Lead Axial with AI headlines' engagement lift and keep SmartShare's conversion story.",
        },
        "metric_priority": [
            "measurable customer or business outcomes from AI",
            "AI product quality and evaluation",
            "customer discovery and adoption",
            "experimentation",
            "technical implementation",
        ],
        "skills": ["AI Product Strategy", "Generative AI", "LLM Evaluation", "LLM-as-Judge",
                   "Prompt Design", "RAG", "Agentic Workflows", "Multi-Agent Systems",
                   "Human-in-the-Loop", "AI Quality Metrics", "Product Experimentation",
                   "Customer Discovery", "SQL", "Product Analytics"],
        "deprioritize": [
            "notification infrastructure", "extensive traditional UX detail",
            "unrelated marketplace functionality", "compliance coordination",
            "AI terminology without a customer or business outcome",
        ],
        "recruiter_takeaway": (
            "Real product management experience plus the ability to define AI product "
            "behavior, run experiments, set quality standards and ship AI that solves "
            "real customer problems."
        ),
    },

    "technical_pm": {
        "label": "Technical / Platform Product Manager",
        "identity": (
            "A technically sophisticated product manager who defines API products, "
            "integrations, data requirements and technically complex capabilities while "
            "staying grounded in customer needs and commercial outcomes. Must not read "
            "like a technical project manager or implementation engineer."
        ),
        "target_roles": [
            "Technical Product Manager", "Platform Product Manager", "API Product Manager",
            "Integrations Product Manager", "Data Product Manager", "AI Platform Product Manager",
            "Enterprise Platform Product Manager", "Product Manager, Developer Experience",
            "Product Manager for infrastructure or financial technology",
            "Product Manager for technically complex B2B SaaS",
        ],
        "choose_when": [
            "own API products or integrations",
            "build internal data platforms",
            "own enterprise infrastructure capabilities",
            "technically complex fintech infrastructure",
            "technical requirements, architecture, data quality and scalability dominate the posting",
        ],
        "headline_hint": "TECHNICAL PRODUCT MANAGER | APIs, PLATFORMS & AI",
        "summary_default": {
            "default": "conditional",
            "when": (
                "Include when it establishes the combination of engineering fluency "
                "(Confluent, Flatiron) and product judgement (Axial, JPMorgan). For "
                "developer-tools roles, include when it connects enterprise engineering "
                "experience, technical customer empathy and product ownership."
            ),
        },
        "summary_hint": (
            "Technical Product Manager with four years of product management experience "
            "and an enterprise software engineering foundation. Experienced in API "
            "integrations, marketplace platforms, data-driven workflows and AI products, "
            "translating complex customer requirements into product capabilities and "
            "measurable business outcomes."
        ),
        "allocation": {"JPMorgan Chase": "3-4", "Axial": "4-5", "Confluent": "1-2",
                       "Projects": "optional"},
        "lead": {
            "JPMorgan Chase": ["jpm.feedback_classification", "jpm.eval_framework",
                               "jpm.advisor_intelligence"],
            "Axial": ["axial.partner_integrations", "axial.smartshare", "axial.mobile",
                      "axial.notifications"],
            "Confluent": ["confluent.kafka"],
        },
        "optional": ["jpm.meeting_summarization", "axial.ai_headlines", "axial.design_system"],
        "axial_scope_bullet": (
            "Fold investment prioritization into the partner-integrations bullet rather "
            "than spending a separate bullet on it, unless the role is senior."
        ),
        "emphasis": [
            "Partner integrations: API specifications, validation rules, required fields, listing update logic — and the 39% supply result. One bullet, not two, unless space is generous",
            "SmartShare: business rules and MVP trade-offs between confidentiality, adoption and engineering complexity",
            "Mobile: responsive architecture that preserved the native option",
            "Confluent gets slightly more space: enterprise infrastructure, requirements, event streaming",
        ],
        "sub_tailoring": {
            "developer_experience": "The design system may appear, but its velocity metric is unconfirmed and must not.",
            "ai_platform": "Lead with evaluation and feedback-classification architecture: taxonomy, retrieval and quality standards.",
            "data_platform": "Lead with partner data validation and the classification taxonomy; SQL and Hex reporting support.",
        },
        "metric_priority": [
            "business impact of technical investments",
            "scale and reliability",
            "technical product decisions",
            "customer adoption",
            "operational efficiency",
        ],
        "skills": ["Technical Product Management", "API Integrations", "Product Requirements",
                   "Data Validation", "Business Rules", "Enterprise Software", "Apache Kafka",
                   "Event Streaming", "SQL", "Product Analytics", "RAG", "LLM Evaluation",
                   "AI Workflows"],
        "deprioritize": [
            "generic stakeholder coordination", "marketing or GTM detail",
            "unrelated personal projects", "claims of developer-platform ownership",
            "implementation detail without a product or business outcome",
        ],
        "limits": (
            "No API marketplaces, SDKs, self-service developer portals, developer "
            "onboarding platforms or reusable integration infrastructure. The strongest "
            "evidence is owning strategically important API integrations, defining "
            "technical product requirements and understanding enterprise infrastructure."
        ),
        "recruiter_takeaway": (
            "The technical depth to lead complex products and the product judgement to "
            "decide which technical investments create customer and business value."
        ),
    },

    "deployment_strategist": {
        "label": "Deployment Strategist / Forward Deployed",
        "identity": (
            "A customer-facing AI deployment and product strategist: enterprise technical "
            "fluency, customer workflow discovery, AI rollout with guardrails, partner "
            "relationships and operational ROI. This is the version that already earns "
            "interviews for deployment roles — use it only for them, never as the default "
            "for product management roles."
        ),
        "target_roles": [
            "Deployment Strategist", "AI Strategist", "Forward Deployed Product Manager",
            "Forward Deployed AI roles", "AI Deployment / Implementation Strategist",
            "Solutions or customer-facing AI strategy roles",
        ],
        "choose_when": [
            "the job is to deploy AI or software into customer organizations and make it work there",
            "customer-embedded, forward-deployed, implementation or solutions work is the core mandate",
            "success is measured by customer rollout, adoption and operational ROI rather than by owning a product roadmap",
        ],
        "headline_hint": "AI DEPLOYMENT STRATEGIST | ENTERPRISE AI, WORKFLOWS & ROLLOUT",
        "summary_default": {
            "default": "conditional",
            "when": (
                "Include when the titles on the page do not announce deployment "
                "relevance — usually the case, since both recent titles say Product "
                "Manager — by connecting enterprise technical consulting, customer "
                "workflow discovery and AI rollout. Omit when the posting is a near-PM "
                "role the bullets already match."
            ),
        },
        "summary_hint": (
            "Product and deployment strategist with four years of product management "
            "experience and an enterprise technical consulting foundation, taking AI "
            "products from customer workflow discovery through guarded rollout and "
            "measurable operational ROI in financial services and B2B marketplaces."
        ),
        "allocation": {"JPMorgan Chase": 4, "Axial": "3-4", "Confluent": 2,
                       "Projects": "optional"},
        "lead": {
            "JPMorgan Chase": ["jpm.meeting_summarization", "jpm.feedback_classification",
                               "jpm.eval_framework", "jpm.advisor_intelligence"],
            "Axial": ["axial.partner_integrations", "axial.smartshare", "axial.ai_headlines"],
            "Confluent": ["confluent.kafka"],
        },
        "optional": ["axial.mobile", "personal.job_agent"],
        "axial_scope_bullet": "Not needed; partner onboarding and adoption carry Axial.",
        "emphasis": [
            "Customer workflow discovery and translating it into requirements",
            "Enterprise technical fluency — Confluent may carry two bullets",
            "AI deployment: pilots, phased rollout, human review and guardrails",
            "Partner relationships, onboarding and adoption (partner integrations, SmartShare's Customer Success rollout)",
            "Operational ROI: triage hours, manual work eliminated, estimated time saved",
            "Cross-functional coordination with Legal, Risk, Compliance, GTM and engineering — allowed here, unlike the PM versions",
        ],
        "sub_tailoring": {},
        "metric_priority": [
            "operational ROI and adoption",
            "customer outcomes",
            "AI quality and guardrails",
            "scale of rollout (stated as targets where they are targets)",
        ],
        "skills": ["AI Deployment", "Customer Discovery", "Workflow Analysis", "Enterprise AI",
                   "LLM Evaluation", "Human-in-the-Loop", "API Integrations", "Apache Kafka",
                   "Pilot Programs", "Stakeholder Management", "SQL"],
        "deprioritize": [
            "roadmap and portfolio language that does not bear on deployment",
            "mobile UX detail", "design-system work",
        ],
        "limits": (
            "Do not imply hands-on software engineering beyond the bank's caveat; a "
            "Forward Deployed ENGINEER posting that requires writing production code is "
            "a gap to name, not to paper over."
        ),
        "recruiter_takeaway": (
            "Someone who can walk into an enterprise customer, understand the workflow, "
            "deploy AI safely and prove the operational return."
        ),
    },
}

VERSION_KEYS = tuple(VERSIONS)
DEFAULT_VERSION = "general_pm"

# ---------------------------------------------------------------------------
# Routing: what the evidence-map step is told to weigh.
# ---------------------------------------------------------------------------

ROUTING = {
    "rule": (
        "Do not choose by job title. Choose by the actual product mandate: what "
        "business problem is the hiring manager hiring this person to solve? For an "
        "overlapping role, choose the version that addresses the hiring manager's "
        "primary problem, then use that version's sub_tailoring for the secondary one."
    ),
    "analyze_first": [
        "primary product mandate", "customer type", "business model", "product maturity",
        "required technical depth", "how central AI is", "expected commercial responsibility",
        "required seniority", "most important explicit and implied PM competencies",
    ],
    "table": [
        ["own a customer-facing product and roadmap", "general_pm"],
        ["improve activation, conversion or retention", "general_pm"],
        ["grow a two-sided marketplace", "general_pm"],
        ["improve customer experience", "general_pm"],
        ["improve fintech customer workflows", "general_pm"],
        ["build AI-powered user experiences", "ai_pm"],
        ["develop autonomous agents", "ai_pm"],
        ["define AI evaluation or model behavior", "ai_pm"],
        ["own API products and integrations", "technical_pm"],
        ["build internal data platforms", "technical_pm"],
        ["own enterprise infrastructure capabilities", "technical_pm"],
        ["build technically complex fintech infrastructure", "technical_pm"],
        ["build an AI platform with technical users", "ai_pm or technical_pm, by mandate"],
        ["lead AI-powered growth initiatives", "general_pm or ai_pm, by primary KPI"],
        ["deploy AI into customer organizations; forward-deployed or deployment strategy", "deployment_strategist"],
    ],
    "overlap_examples": [
        "AI features owning engagement and conversion -> ai_pm, with marketplace experimentation evidence",
        "Enterprise AI governance and evaluation platform -> ai_pm, evaluation emphasis",
        "API product responsible for partner acquisition -> technical_pm, commercial supply-growth emphasis",
        "Marketplace role that wants AI experience -> general_pm, AI headlines elevated",
        "Wealth management or advisor products -> general_pm, or ai_pm when AI is central to the mandate",
        "Forward Deployed Engineer requiring daily production coding -> deployment_strategist, with the coding requirement named as a gap",
    ],
    "senior": (
        "Senior PM postings do not get a separate version. Within the chosen version, "
        "make portfolio-level evidence prominent: three to four concurrent initiatives, "
        "executive investment pitches, autonomous decisions, roadmap contribution, "
        "impact-versus-effort prioritization, multi-quarter investments, research at "
        "scale, competing stakeholder incentives, significant engineering trade-offs "
        "and commercial outcomes — most of it from Axial. Never claim company-wide "
        "strategy, P&L, people management, sole roadmap ownership, more PM years than "
        "four, or staff/principal scope. A posting asking for 7+ years of PM experience "
        "is a real gap to name in the evidence map. A Summary is included for a senior "
        "posting only when it communicates meaningful scope, autonomy or strategic "
        "responsibility that the bullets do not already make plain."
    ),
}

# Which projects best evidence which competency — for filling a posting's
# requirements from the bank. Project ids, strongest first.
COMPETENCY_MAP = {
    "product strategy": ["axial.mobile", "axial.smartshare", "axial.partner_integrations"],
    "product origination": ["axial.smartshare", "axial.partner_integrations"],
    "commercial judgement": ["axial.partner_integrations", "axial.smartshare"],
    "prioritization and roadmap": ["axial (scope)", "axial.mobile"],
    "executive influence": ["axial.smartshare", "axial (scope)"],
    "customer discovery": ["axial.mobile", "axial.smartshare", "axial.partner_integrations",
                           "jpm.meeting_summarization"],
    "customer segmentation": ["axial.mobile", "jpm.meeting_summarization"],
    "product-led growth": ["axial.partner_integrations", "axial.mobile", "axial.ai_headlines",
                           "axial.smartshare"],
    "marketplace": ["axial.partner_integrations", "axial.smartshare", "axial.passport",
                    "axial.mobile"],
    "experimentation": ["axial.ai_headlines"],
    "product analytics": ["axial.smartshare", "axial.mobile", "axial.analytics"],
    "MVP definition and trade-offs": ["axial.smartshare", "axial.ai_headlines",
                                      "axial.partner_integrations", "axial.mobile"],
    "go-to-market and adoption": ["axial.smartshare", "axial.partner_integrations",
                                  "jpm.meeting_summarization"],
    "technical product management": ["axial.partner_integrations", "confluent.kafka",
                                      "jpm.feedback_classification"],
    "AI product development": ["axial.ai_headlines", "jpm.meeting_summarization",
                               "jpm.feedback_classification"],
    "AI evaluation and quality": ["jpm.eval_framework", "axial.ai_headlines"],
    "agentic AI": ["jpm.advisor_intelligence", "personal.job_agent"],
    "root cause analysis": ["jpm.feedback_classification", "axial.smartshare"],
    "UX and product design": ["axial.mobile", "axial.smartshare", "axial.passport"],
    "zero-to-one": ["axial.smartshare", "axial.passport", "axial.ai_headlines"],
    "regulated products": ["jpm.meeting_summarization", "jpm.eval_framework", "confluent.kafka"],
    "independent building": ["personal.ai_daily_brief", "personal.job_agent"],
}

# ---------------------------------------------------------------------------
# Writing rules for every version.
# ---------------------------------------------------------------------------

WRITING_RULES = {
    "bullet_shape": (
        "Problem or opportunity -> the product decision or ownership -> the measurable "
        "outcome. Not every bullet needs all three; one to three lines each, ideally two."
    ),
    "examples": [
        {"weak": "Shipped API integrations with two brokerage partners, automating manual ingestion.",
         "strong": "Identified CRM friction as a barrier to marketplace growth and led API integrations with the two largest brokerage partners, increasing their new deal supply by 39%."},
        {"weak": "Redesigned confidential document workflows with automated document distribution.",
         "strong": "Conceived and launched automated document distribution after finding friction in the transaction funnel, contributing to pursuit-to-CIM conversion rising from 35% to 58%."},
        {"weak": "Designed and executed an LLM evaluation framework.",
         "strong": "Defined AI product quality standards through a 36-scenario evaluation framework, setting measurable criteria for factual accuracy, compliance and pilot readiness."},
    ],
    "show_decisions": (
        "Where space allows, show the decision behind the work — who identified the "
        "opportunity, why it was worth solving, the alternative rejected, what the MVP "
        "left out, how success was measured. The bank's `decisions`, `origination` and "
        "product_judgment_examples are the material."
    ),
    "preferred_verbs": ["identified", "conceived", "defined", "prioritized", "evaluated",
                        "launched", "redesigned", "validated", "established", "measured",
                        "developed", "led", "diagnosed", "pitched"],
    "execution_verbs": (
        "'Shipped' and 'implemented' are fine when the same bullet also shows product "
        "ownership. Do not mechanically replace every execution verb."
    ),
    "banned_phrases": [
        "spearheaded", "leveraged cutting-edge", "transformative solutions",
        "drove cross-functional alignment", "unlock value", "passionate",
        "results-driven", "full-stack product transformation", "strategic visionary",
        "revolutionized", "synergized", "dynamic and innovative",
        "end-to-end ownership (more than once on the page)",
        "strings of ATS keywords", "impactful, scalable or robust used as filler",
    ],
    "metrics": (
        "Use each version's metric_priority. A credible decision or statement of "
        "ownership beats a weak number; never force a metric into every bullet. Never "
        "reuse one outcome across two bullets as if it were two achievements — "
        "summarization and its evaluation framework may be separate bullets, but must "
        "read as one product."
    ),
    "ats": (
        "Use the posting's terminology where it truthfully describes the work (a "
        "control group supports 'experimentation', not 'A/B testing'). Never add a "
        "skill or tool because the posting names it. The skills section supplements "
        "the bullets; it never substitutes for evidence."
    ),
    "length": "One page. Five highly relevant bullets beat eight loosely relevant ones.",
}

# ---------------------------------------------------------------------------
# The professional summary: conditional, omitted by default.
# ---------------------------------------------------------------------------

SUMMARY_RULES = {
    "default": (
        "Omit. A Summary is included only when it gives a clear positioning advantage "
        "for this specific posting. Never write one because the template has a slot."
    ),
    "include_when": [
        "the role needs a combination of competencies shown across different employers or experiences",
        "the most relevant qualifications are spread through the resume and a recruiter might not see them at once",
        "the role needs specialized positioning: AI product management, technical product management, developer tools, infrastructure or platform products",
        "the current title or employer does not fully communicate relevance to the target role",
        "it establishes a differentiated identity the recruiter would otherwise have to assemble from several experiences",
        "the candidate is moving into an adjacent product domain and needs to establish transferable experience",
        "the combination of traditional product management, applied AI and engineering experience is a real competitive advantage for this position",
    ],
    "exclude_when": [
        "the experience section already establishes a clear, compelling match",
        "it would repeat accomplishments, skills, employers or technologies already on the page",
        "it would be mostly generic product management competencies or unsupported personal attributes",
        "the space would hold a stronger bullet on product ownership, customer discovery, strategic decisions or business impact",
        "it introduces no differentiated narrative specific to this posting",
        "it would hurt readability or push the resume past one page",
    ],
    "construction": [
        "Two or three sentences, 40-65 words, no more than four rendered lines",
        "Establish the identity as a Product Manager first, then the technical or domain specialization",
        "Connect the most relevant experiences into one narrative tailored to this role",
        "Emphasize the specific combination that differentiates the candidate from other applicants",
        "Product ownership, domain expertise and demonstrated capability over lists of technologies",
        "A number only when it materially strengthens the positioning and does not duplicate a prominent bullet",
        "Mention the engineering background only when technical depth is a real hiring criterion",
        "Mention AI expertise only when AI is central to the product mandate — not because the employer is an AI company",
        "No tentative tenure ('approximately four years', '~4 years', 'about four years'): write 'four years' plainly or leave the number out",
        "Never inflate seniority, technical expertise, product ownership or experience",
    ],
    "final_test": [
        "Does it tell the recruiter something meaningful they would not get at once from the experience section?",
        "Does it explain why this particular combination of experiences is valuable for this particular role?",
        "Is it worth more than one more accomplishment bullet?",
        "Could it apply to hundreds of other candidates? If so, omit it.",
    ],
    "by_version": (
        "Each version's summary_default gives its starting point: general_pm (and "
        "growth / marketplace roles) omits by default; ai_pm, technical_pm (including "
        "developer tools) and deployment_strategist include only under their stated "
        "condition. Senior postings: see routing.senior. The summary_hint is raw "
        "material for an included Summary, never text to copy."
    ),
}

# ---------------------------------------------------------------------------
# The playbook as the models see it: one JSON block in the cached prefix.
# ---------------------------------------------------------------------------

PLAYBOOK = {
    "principle": PRINCIPLE,
    "career_progression": CAREER_PROGRESSION,
    "versions": VERSIONS,
    "routing": ROUTING,
    "competency_map": COMPETENCY_MAP,
    "writing_rules": WRITING_RULES,
    "summary_rules": SUMMARY_RULES,
}


# ---------------------------------------------------------------------------
# Reading the model's choice back, and a plain fallback.
# ---------------------------------------------------------------------------

_VERSION_LINE = re.compile(r"resume\s+version\s*[:=-]\s*\**\s*`?([a-z_ /]+)", re.IGNORECASE)

_ALIASES = {
    "general": "general_pm", "general pm": "general_pm", "general product manager": "general_pm",
    "ai": "ai_pm", "ai pm": "ai_pm", "ai product manager": "ai_pm",
    "technical": "technical_pm", "technical pm": "technical_pm", "platform": "technical_pm",
    "technical / platform product manager": "technical_pm",
    "deployment": "deployment_strategist", "deployment strategist": "deployment_strategist",
    "forward deployed": "deployment_strategist",
}


def parse_version(evidence_map: str):
    """The version the evidence map chose, or None if it did not say clearly."""
    match = _VERSION_LINE.search(evidence_map or "")
    if not match:
        return None
    raw = match.group(1).strip().strip("`*").lower()
    if raw in VERSIONS:
        return raw
    for key in VERSION_KEYS:          # "ai_pm — evaluation emphasis" and the like
        if raw.startswith(key):
            return key
    return _ALIASES.get(raw.replace("_", " ").strip())


# Phrases that point at each version, lowercase. Deliberately coarse: this is a
# fallback for a run whose evidence map did not state a version, not the
# routing decision itself.
SIGNALS = {
    "general_pm": ["growth", "conversion", "activation", "retention", "engagement",
                   "marketplace", "customer experience", "product-market fit",
                   "funnel", "go-to-market", "monetization", "onboarding"],
    "ai_pm": ["llm", "generative ai", "genai", "gen ai", "ai agent", "agentic", "agents",
              "evals", "evaluation", "rag", "machine learning", "prompt", "model behavior",
              "ai-powered", "ai product", "copilot", "conversational ai"],
    "technical_pm": ["api", "apis", "platform", "integrations", "developer", "sdk",
                     "infrastructure", "data platform", "architecture", "technical product manager",
                     "scalability", "distributed systems", "data pipeline"],
    "deployment_strategist": ["forward deployed", "forward-deployed", "deployment strategist",
                              "deploy", "deployment", "implementation", "customer-embedded",
                              "solutions", "onsite with customers", "work directly with customers"],
}


def keyword_route(job_description: str) -> dict:
    """{"version": key, "scores": {key: n}} from a plain phrase count.

    General PM wins ties — it is the safe default for a PM posting — and the
    deployment route needs at least one explicit deployment phrase, so ordinary
    talk of 'deploying features' alone cannot send a PM role there.
    """
    text = " " + re.sub(r"[^a-z0-9+#/-]+", " ", (job_description or "").lower()) + " "
    scores = {}
    for key, phrases in SIGNALS.items():
        scores[key] = sum(text.count(f" {p} ") for p in phrases)
    strong = (" forward deployed ", " forward-deployed ", " deployment strategist ")
    if not any(s in text for s in strong):
        scores["deployment_strategist"] = min(scores["deployment_strategist"], 1)
    best = max(VERSION_KEYS, key=lambda k: (scores[k], k == DEFAULT_VERSION))
    if scores[best] == 0:
        best = DEFAULT_VERSION
    return {"version": best, "scores": scores}


def route(evidence_map: str, job_description: str) -> dict:
    """The version for this run, where it came from, and the fallback's view."""
    fallback = keyword_route(job_description)
    chosen = parse_version(evidence_map)
    return {
        "version": chosen or fallback["version"],
        "label": VERSIONS[chosen or fallback["version"]]["label"],
        "source": "evidence_map" if chosen else "keyword_fallback",
        "keyword_scores": fallback["scores"],
        "keyword_version": fallback["version"],
    }


_SUMMARY_LINE = re.compile(r"^\W*summary\W*[:=-]\s*\**\s*`?(include|omit)", re.IGNORECASE | re.MULTILINE)


def parse_summary(evidence_map: str):
    """"include", "omit", or None if the evidence map did not decide."""
    match = _SUMMARY_LINE.search(evidence_map or "")
    return match.group(1).lower() if match else None


def summary_decision(evidence_map: str, version: str) -> dict:
    """The map's Summary decision, falling back to the version's default.

    A version whose default is "omit" stays omitted when the map is silent;
    a conditional one is left to the writer's judgement under the rules.
    """
    stated = parse_summary(evidence_map)
    if stated:
        return {"decision": stated, "source": "evidence_map"}
    default = VERSIONS[version]["summary_default"]["default"]
    return {"decision": "omit" if default == "omit" else "writer",
            "source": "version_default"}


def drop_summary(resume_md: str) -> tuple:
    """Remove a `## Summary` section. Returns (markdown, removed?).

    Python's half of the rule: when the plan says omit, no Summary reaches the
    page, however the writer read the template.
    """
    lines = resume_md.splitlines(keepends=True)
    out, skipping, removed = [], False, False
    for line in lines:
        heading = line.strip()
        if heading.startswith("## "):
            skipping = heading[3:].strip().lower() in ("summary", "professional summary", "profile")
            removed = removed or skipping
        if not skipping:
            out.append(line)
    return "".join(out), removed


def summary_words(resume_md: str) -> int:
    """Words in the Summary section, 0 when there is none."""
    inside, words = False, 0
    for line in resume_md.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            inside = stripped[3:].strip().lower() in ("summary", "professional summary", "profile")
            continue
        if inside:
            words += len(re.findall(r"[A-Za-z0-9][A-Za-z0-9%'.,+/-]*", stripped))
    return words


def summary_instructions(decision: dict) -> str:
    """The per-step line telling the resume writer what to do with the Summary."""
    if decision["decision"] == "omit":
        return ("\n\nSUMMARY FOR THIS RUN: OMIT. Write no Summary section at all — "
                "no heading, no placeholder.")
    if decision["decision"] == "include":
        return ("\n\nSUMMARY FOR THIS RUN: INCLUDE, as the evidence map planned it, "
                "under RESUME PLAYBOOK -> summary_rules -> construction (40-65 words). "
                "If what you can write fails the final_test, omit it instead.")
    return ("\n\nSUMMARY FOR THIS RUN: decide under RESUME PLAYBOOK -> summary_rules. "
            "The default is to omit.")


def version_instructions(key: str) -> str:
    """The per-step reminder naming this run's version. Short on purpose: the
    full playbook is already in the cached prefix, so this only points at it."""
    v = VERSIONS[key]
    return (
        f"\n\nRESUME VERSION FOR THIS RUN: {key} ({v['label']}). Position the "
        f"candidate as RESUME PLAYBOOK -> versions -> {key} describes. In the resume, "
        f"follow its allocation, lead order, emphasis, metric_priority, skills and "
        f"deprioritize lists together with the evidence map's Selected experience "
        f"plan. In every document, land the same takeaway: {v['recruiter_takeaway']}"
    )
