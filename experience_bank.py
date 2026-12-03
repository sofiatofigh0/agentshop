"""
The factual source of truth for everything the agent writes about Sofia Tofigh.

Every claim in a generated resume or cover letter must trace back to this file.
How that evidence is *positioned* for a given posting — which of the four resume
versions, which projects lead, which metric each bullet carries — lives in
resume_versions.py. This file says what is true; that one says what to lead with.

METRIC TYPES
------------
  verified_metric              An exact figure. State it as written.
  approximate_supported_metric A real measurement Sofia has stated with
                               approximation. Use ONLY with approximation
                               language: "~", "approximately", "roughly",
                               "more than". Never sharpen it into an exact number.
  possible_metric_to_validate  An open question, not an achievement. NEVER
                               appears in a generated document in any form.

PROVENANCE (the "source" field)
-------------------------------
  verified_resume     Appears on Sofia's existing resume.
  candidate_provided  Stated directly by Sofia (including her positioning brief).
  supported_inference A reasonable reading of verified work that she approved.
  needs_validation    Unconfirmed. The generator MUST NOT use these.

The first three are usable. `needs_validation` is not, until Sofia promotes it.
Every needs_validation entry lives in a project's `possible_metric_to_validate`
list (or the role-level list of the same name), which is stripped before any
model sees the bank. Keeping them in one kind of place is what makes that
stripping complete; tests/test_bank.py enforces it.

The system may improve framing aggressively. It may never manufacture a number.

Never invent employers, dates, degrees, titles, direct reports, technologies,
certifications, revenue ownership, customers, promotions, funding events, or
projects. If a job requires something absent here, it is a gap — say so.

FIELD CONVENTIONS
-----------------
  id / label        id is how resume_versions.py points at a project; label is
                    the two-or-three-word name a resume bullet opens with.
  origination       who first identified the opportunity. Never claim to have
                    originated work whose origination says otherwise.
  owned / shared    what Sofia owned independently vs. with others. A shared
                    item may not be written as a solo achievement.
  decisions         product decisions and trade-offs, each with its rationale.
                    These are the product-judgement evidence the brief asks the
                    resume to foreground.
  status            "launched" or "in_development". In-development work is
                    written in the present tense and claims no outcomes.
  caveat / note / metric_warning / ownership_note / restrictions
                    rules about how something may be said. Obey them exactly.
"""

import os

from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Identity. Email and phone come only from Sofia's existing resume/profile
# configuration and are never printed to logs or traces.
# ---------------------------------------------------------------------------

IDENTITY = {
    # All contact fields below are verified_resume: they appear on Sofia's
    # current resume and MAY appear in generated resumes and cover letters.
    # They must NEVER appear in debugging logs, eval output, API trace
    # summaries, or terminal diagnostics. Nothing in this project prints them.
    "name": "Sofia Tofigh",
    "location": "New York, NY",
    "linkedin": "linkedin.com/in/sofia-tofigh/",
    "portfolio": "sofia-tofigh.netlify.app",
    # Read from the environment, never committed — this repo is public.
    # Set these in .env, which is gitignored.
    "email": os.environ.get("CANDIDATE_EMAIL", ""),
    "phone": os.environ.get("CANDIDATE_PHONE", ""),
    # The portfolio is password-gated. The password is a secret and must never
    # be committed — it would be published in the repo that describes the site
    # it protects. Anything that includes the portfolio link should include this
    # alongside it, or the reader hits a login wall and gives up.
    "portfolio_password": os.environ.get("PORTFOLIO_PASSWORD", ""),
    "contact_source": "verified_resume",
    "contact_logging_policy": (
        "never log, trace, or print these fields — including portfolio_password, "
        "which may appear in a generated resume or cover letter but nowhere else"
    ),
    "experience_length": (
        "Four years of direct product management experience (Axial from October "
        "2022, then JPMorgan Chase); five-plus years of technical and product "
        "experience including Confluent. Write 'four years' plainly — never hedged "
        "('approximately', '~', 'about') — or leave the number out. Never write more "
        "than four years of PM experience, and never stretch tenure to match a job "
        "description."
    ),
    "career_narrative": (
        "A product manager who built a technical foundation first and then "
        "specialized in AI: Confluent (technical foundation and enterprise customer "
        "understanding) -> Axial (autonomous, customer-facing marketplace product "
        "management with commercial outcomes) -> JPMorgan Chase (applied AI and "
        "agentic product development in a regulated enterprise)."
    ),
    "core_identity": {
        "source": "candidate_provided",
        "claims": [
            "Commercially minded, technically fluent product manager with four years of direct product management experience",
            "Identifies opportunities, defines product strategy, prioritizes competing investments, runs customer research, leads product development and measures customer and business outcomes",
            "Earlier background in software engineering and enterprise technical consulting",
            "Hands-on applied AI product experience: customer-facing generative AI, LLM evaluation, LLM + RAG workflows and multi-agent products",
        ],
        "positioning_rule": (
            "Product management is the primary professional identity; technical "
            "fluency is the competitive advantage. Never describe the career as a "
            "series of technologies implemented, and never as a technical consultant "
            "who moved into software implementation."
        ),
    },
    "resume_summary_claims": {
        "source": "verified_resume",
        "claims": [
            "Over three years of product management experience",
            "End-to-end ownership across a fintech B2B SaaS marketplace serving the capital markets ecosystem",
            "Shipped full-stack product transformations that expanded deal-sourcing supply through partner API integrations, improved onboarding, and modernized mobile workflows for M&A teams",
            "Worked cross-functionally with data science, sales and UX design teams to interpret customer needs, translate user behavior into actionable insights, and refine machine-learning-driven recommendations",
        ],
        "conflict": (
            "The resume says 'over three years'; Sofia has since said four years of "
            "direct PM experience. Use 'four years' — the resume line is the older of "
            "the two — and never more. The 'full-stack product "
            "transformations' wording is retired: it is execution language the new "
            "positioning deliberately moves away from."
        ),
    },
}


# ---------------------------------------------------------------------------
# Personal background. NOT professional evidence. Never appears in a resume by
# default. Informs voice and storytelling only, and only when genuinely relevant.
# ---------------------------------------------------------------------------

PERSONAL_BACKGROUND = {
    "origin": {
        "fact": "Grew up across New York and Tehran",
        "source": "candidate_provided",
        "use_when": (
            "international perspective, cross-cultural communication, global "
            "operations, or heterogeneous users genuinely matter, or the "
            "application asks for unusual background"
        ),
    },
    "languages": [
        {"language": "English", "level": "native/fluent", "source": "candidate_provided"},
        {"language": "Persian (Farsi)", "level": "fluent", "source": "candidate_provided"},
        {"language": "German", "level": "intermediate", "source": "candidate_provided"},
    ],
    "transition_story": {
        "fact": "Completed the Flatiron School full-stack coding bootcamp in 2020 while transitioning deeper into technology",
        "source": "candidate_provided",
        "use_when": "founder-type applications, grit questions, unconventional-path questions, 'tell us something not on your resume'",
    },
    "college_work": {
        "fact": "Worked and bartended during college",
        "source": "candidate_provided",
        "use_when": "same as transition_story",
    },
    "education_angle": {
        "fact": "Economics plus technical consulting plus product",
        "source": "supported_inference",
        "use_when": "explaining the combination of business intuition, systems thinking, quantitative reasoning and product judgement",
    },
}


# ---------------------------------------------------------------------------

EXPERIENCE_BANK = {
    "identity": IDENTITY,
    "personal_background": PERSONAL_BACKGROUND,

    "roles": [
        {
            "company": "JPMorgan Chase",
            "employment_source": "verified_resume",
            "title": "AI Product Manager, Senior Associate",
            "title_source": "candidate_provided — confirmed by Sofia as the official title",
            "dates": "March 2026 - Present",
            "team": "Product Accelerator Garage",
            "context": (
                "A GenAI product incubator within JPMorgan Chase Wealth Management, "
                "building AI products for financial advisors and internal stakeholders."
            ),
            "location": "New York",
            "domain": "Financial services / wealth management / enterprise AI",
            "summary": (
                "Builds LLM-powered and agentic AI products for financial advisors in a "
                "regulated enterprise: customer discovery, AI quality standards and "
                "evaluation, LLM + RAG workflows and multi-agent product intelligence, "
                "working with engineering, data science, design, GTM, Advisor "
                "Experience, Legal, Risk and Compliance."
            ),
            "positioning": (
                "Communicate AI product ownership and judgement, not stakeholder "
                "coordination, governance or implementation. Four distinct stories at "
                "different maturities — pick the ones the role rewards rather than "
                "blending them. For general PM roles JPMorgan gets ~3 bullets and Axial "
                "carries the resume; for AI PM roles JPMorgan leads with ~4."
            ),
            "projects": [
                {
                    "id": "jpm.meeting_summarization",
                    "label": "Meeting summarization",
                    "name": "AI meeting summarization for financial advisors",
                    "status": "pilot / phased rollout",
                    "story_id": "A",
                    "origination": "The initiative was already established by the team. Never claim Sofia originated it.",
                    "primary_strengths": [
                        "customer discovery", "enterprise AI", "AI personalization",
                        "pilot-led development", "GTM collaboration", "regulated AI products",
                    ],
                    "problem": (
                        "Financial advisors spend substantial time documenting meetings; "
                        "AI-generated summaries can reduce that administrative burden and "
                        "improve advisor productivity."
                    ),
                    "discovery": [
                        "Conducted advisor discovery interviews that revealed differences in advisor workflows and documentation needs",
                        "Those differences drove differentiated prompts and summary formats rather than one template",
                    ],
                    "actions": [
                        "Led product development of an AI meeting summarization product for financial advisors",
                        "Conducted and translated advisor discovery interviews into product requirements",
                        "Turned that research into 3 differentiated LLM-powered summarization templates",
                        "Defined requirements for advisor workflows, client consent, sensitive-information redaction and output quality",
                        "Partnered with the GTM team to select pilot advisors who had expressed interest",
                        "Collected pilot feedback through weekly advisor town halls",
                        "Partnered with Legal, Risk and Compliance",
                        "Defined a phased rollout approach and participated in quality and evaluation design",
                    ],
                    "owned": [
                        "advisor research", "translating research into product requirements",
                        "differentiated summarization templates",
                    ],
                    "shared": [
                        "overall product delivery within a ~10-person team",
                        "rollout planning with GTM",
                    ],
                    "ownership_note": (
                        "Sofia owned meaningful parts of product development and advisor "
                        "research inside a team of roughly ten. The exact split with "
                        "engineering, design and leadership is not established: never "
                        "claim she managed the team, and advisor education was not her "
                        "team's responsibility."
                    ),
                    "results": [
                        "Phased rollout targeting approximately 5,000 advisors",
                        "Expected user value of approximately 30 minutes of documentation time saved per meeting",
                    ],
                    "metrics": [
                        {"claim": "3 LLM-powered summarization templates",
                         "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "phased rollout targeting ~5,000 advisors",
                         "type": "verified_metric", "source": "verified_resume",
                         "caveat": "A rollout target, not adoption. Always write 'targeting'."},
                        {"claim": "~30 minutes of documentation time saved per meeting (estimated)",
                         "type": "approximate_supported_metric", "source": "verified_resume",
                         "caveat": "An estimate. Write 'estimated' or 'expected'; never present it as measured."},
                    ],
                    "metric_variants": [
                        {"claim": "conducted and translated advisor discovery interviews into product requirements",
                         "type": "framing", "source": "candidate_provided",
                         "basis": "the candidate has confirmed the real interview count is well above the "
                                  "figure printed on the resume, but has not yet supplied the exact number",
                         "use_when": "the default choice — describe the discovery work without a count"},
                        {"claim": "6+ advisor interviews conducted and translated into product requirements",
                         "type": "verified_metric", "source": "verified_resume",
                         "basis": "the figure printed on the existing resume",
                         "use_when": "only where a numeric anchor genuinely earns its place in a bullet"},
                    ],
                    "metric_warning": (
                        "The resume's '6+' advisor interviews is a floor the candidate has already "
                        "exceeded, not the total. Never write it as the total, never state it as "
                        "'six', and never round it up into a larger number: the real count is not "
                        "in this bank yet. Prefer the count-free phrasing until it is."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "Exact number of advisor discovery interviews conducted (known to be well above 6)", "source": "needs_validation"},
                        {"claim": "Advisor adoption rate during the phased rollout", "source": "needs_validation"},
                        {"claim": "Measured (rather than estimated) time saved per meeting", "source": "needs_validation"},
                        {"claim": "Current rollout status beyond the pilot", "source": "needs_validation"},
                        {"claim": "Secured pilot approval through collaboration with Legal, Risk and Compliance", "source": "needs_validation"},
                        {"claim": "Trade-off: standardized templates versus unlimited customization", "source": "needs_validation"},
                        {"claim": "Trade-off: automation versus advisor control", "source": "needs_validation"},
                        {"claim": "Trade-off: factual accuracy versus comprehensiveness", "source": "needs_validation"},
                        {"claim": "Trade-off: rollout speed versus quality assurance", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Customer research translated into differentiated AI product workflows", "source": "supported_inference"},
                        {"claim": "AI product management in a regulated environment", "source": "supported_inference"},
                        {"claim": "Pilot-led development with continuous customer feedback", "source": "supported_inference"},
                    ],
                    "skills": [
                        "AI product management", "LLMs", "customer discovery", "user research",
                        "regulated AI", "product requirements", "pilot programs",
                        "go-to-market", "enterprise rollout", "workflow automation",
                    ],
                    "technologies": ["LLMs"],
                    "keywords": ["meeting summarization", "financial advisors", "consent",
                                 "redaction", "enterprise AI", "pilot", "phased rollout"],
                },
                {
                    "id": "jpm.eval_framework",
                    "label": "Eval framework",
                    "name": "LLM evaluation framework",
                    "status": "in use for the summarization pilot",
                    "story_id": "B",
                    "primary_strengths": [
                        "AI product quality strategy", "defining acceptable AI behavior",
                        "LLM-as-judge", "rubric design", "prompt iteration", "release readiness",
                    ],
                    "problem": (
                        "Generative output needs explicit, repeatable standards for quality, "
                        "accuracy and safety before it can be relied on; deterministic "
                        "software testing cannot judge it."
                    ),
                    "actions": [
                        "Designed and executed an LLM evaluation framework for AI-generated advisor meeting summaries",
                        "Translated advisor expectations and relevant compliance requirements into measurable evaluation criteria",
                        "Built an evaluation set of 36 representative scenarios scored against 12 criteria including factual accuracy, compliance and tone",
                        "Used LLM-as-judge scoring with explicit criteria and hard-fail thresholds for critical errors",
                        "Ran iterative prompt refinement against the evaluation set to guide pilot readiness",
                    ],
                    "results": ["Approximately 80% first-run pass rate against the defined criteria"],
                    "metrics": [
                        {"claim": "36 evaluation scenarios", "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "12 evaluation criteria including factual accuracy, compliance and tone",
                         "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "~80% first-run pass rate", "type": "verified_metric",
                         "source": "verified_resume",
                         "caveat": "A pass rate against the defined criteria — not model accuracy, "
                                   "customer satisfaction or a final quality rate."},
                    ],
                    "metric_variants": [],
                    "possible_metric_to_validate": [
                        {"claim": "Pass-rate improvement from the first rubric version to current", "source": "needs_validation"},
                        {"claim": "Reduction in advisor-reported summary corrections", "source": "needs_validation"},
                        {"claim": "Calibration of the LLM judge against human reviewers", "source": "needs_validation"},
                        {"claim": "Quantified reduction in QA effort", "source": "needs_validation"},
                        {"claim": "Adoption of the framework by other teams", "source": "needs_validation"},
                        {"claim": "Authority to independently block releases", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Defined what acceptable AI behavior means for the product, turning subjective advisor expectations into repeatable criteria",
                         "source": "supported_inference"},
                        {"claim": "AI quality standards that inform user trust, product readiness and launch decisions — product work, not QA execution",
                         "source": "supported_inference"},
                    ],
                    "skills": ["AI evaluation", "LLM-as-judge", "AI quality metrics", "rubric design",
                               "prompt iteration", "release readiness", "failure analysis",
                               "regulated AI"],
                    "technologies": ["LLMs", "LLM-as-judge"],
                    "keywords": ["evaluation", "evals", "rubric", "hard-fail thresholds",
                                 "factual accuracy", "AI quality", "pilot readiness"],
                },
                {
                    "id": "jpm.feedback_classification",
                    "label": "Feedback classification",
                    "name": "AI feedback classification (LLM + RAG)",
                    "status": "launched",
                    "story_id": "C",
                    "origination": "Sofia identified the limitations of the existing classification workflow.",
                    "primary_strengths": [
                        "problem reframing", "root cause analysis", "taxonomy design",
                        "LLM + RAG", "replacing legacy ML", "measurable efficiency",
                    ],
                    "problem": (
                        "An existing machine-learning classifier for advisor feedback ran at "
                        "roughly 30-60% error rates, forcing substantial manual review and "
                        "correction of 400-500 monthly submissions."
                    ),
                    "discovery": [
                        "Studied how internal stakeholders reviewed, corrected and consumed classified advisor feedback",
                    ],
                    "root_causes": [
                        "Poorly defined and overlapping taxonomy categories made accurate classification difficult — a product definition problem as much as a model problem",
                    ],
                    "actions": [
                        "Diagnosed the failing classifier as a taxonomy and product definition problem, not only a model-performance problem",
                        "Redesigned the taxonomy and replaced incremental model tuning with an LLM + RAG approach",
                        "Defined taxonomy requirements, classification logic, contextual retrieval requirements and output quality expectations",
                        "Set success metrics: classification accuracy, manual review and triage time, and operational scalability",
                    ],
                    "results": [
                        "Manual triage fell from approximately 50 hours/month to approximately 10 hours/month across 400-500 monthly submissions",
                        "A foundation for identifying recurring advisor pain points to inform product decisions",
                    ],
                    "metrics": [
                        {"claim": "legacy ML classification tool had 30-60% error rates", "type": "verified_metric",
                         "source": "verified_resume"},
                        {"claim": "400-500 monthly advisor feedback submissions",
                         "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "manual triage reduced from ~50 hours/month to ~10 hours/month",
                         "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "80% reduction in manual triage time", "type": "verified_metric",
                         "source": "verified_resume",
                         "caveat": "Same measurement as the 50->10 hours figure; use one or the other. "
                                   "It measures triage TIME, never classification errors or accuracy."},
                    ],
                    "metric_variants": [],
                    "possible_metric_to_validate": [
                        {"claim": "Post-migration classification accuracy or error rate of the LLM + RAG pipeline", "source": "needs_validation"},
                        {"claim": "Dollar value of the operational hours recovered", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Reframed the problem: the taxonomy, not only the model, was failing", "source": "supported_inference"},
                        {"claim": "Moved from operational automation toward product intelligence", "source": "supported_inference"},
                        {"claim": "Human-in-the-loop system design", "source": "supported_inference"},
                    ],
                    "skills": ["LLMs", "RAG", "classification", "taxonomy design", "root cause analysis",
                               "workflow automation", "AI evaluation", "human-in-the-loop",
                               "product metrics"],
                    "technologies": ["LLMs", "RAG"],
                    "keywords": ["classification", "triage", "legacy ML replacement", "RAG",
                                 "taxonomy", "operational efficiency"],
                },
                {
                    "id": "jpm.advisor_intelligence",
                    "label": "Advisor intelligence",
                    "name": "Multi-agent advisor experience intelligence",
                    "status": "in_development",
                    "story_id": "D",
                    "primary_strengths": [
                        "agentic AI product management", "multi-agent workflows",
                        "Jobs-to-be-Done", "root cause analysis", "product intelligence",
                        "evaluation planning",
                    ],
                    "problem": (
                        "Advisor feedback is spread across sources, which makes it hard to "
                        "find recurring pain points, separate symptoms from root causes and "
                        "decide which product opportunities deserve investment."
                    ),
                    "context": [
                        "Product vision: turn fragmented advisor feedback into actionable product opportunities and root causes that inform Wealth Management roadmap and investment decisions",
                        "Initial sources are annual and weekly advisor surveys; advisor call summaries are a planned later source",
                    ],
                    "actions": [
                        "Developing a multi-agent AI product with coordinator, producer and critic agents",
                        "Developing a Jobs-to-be-Done taxonomy and root-cause classification framework for unstructured feedback",
                        "Working on product requirements, taxonomy design, agent workflow definition, evaluation strategy and prioritization",
                        "Partnering with the Advisor Experience team so outputs are actionable for product teams and investment decisions",
                        "Planning a golden dataset, after the taxonomy, to assess classification accuracy, root-cause quality and output consistency",
                    ],
                    "results": [],
                    "metrics": [],
                    "metric_variants": [],
                    "ownership_note": (
                        "Individual versus shared ownership is not yet established. Use "
                        "'developing', 'working on', 'contributing to' — never 'built', "
                        "'launched' or 'led' alone."
                    ),
                    "status_rule": (
                        "In development. Present tense only. Claim no adoption, time "
                        "savings, roadmap influence or other outcome. The golden dataset is "
                        "planned, not built."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "Multi-critic voting mechanism to improve output reliability (proposed, not built)", "source": "needs_validation"},
                        {"claim": "Analytical scope of ~600-1,000 comments", "source": "needs_validation"},
                        {"claim": "~30-40 root causes identified", "source": "needs_validation"},
                        {"claim": "Whether Sofia owns the product individually or as part of a team", "source": "needs_validation"},
                        {"claim": "Any adoption, time saved or roadmap decision attributable to it", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Agentic AI applied to product intelligence and roadmap prioritization", "source": "supported_inference"},
                        {"claim": "Problem decomposition into producer-critic agent workflows with evaluation planned from the start", "source": "supported_inference"},
                    ],
                    "skills": ["agentic AI", "multi-agent systems", "Jobs-to-be-Done",
                               "taxonomy design", "root cause analysis", "AI evaluation",
                               "product intelligence", "roadmap prioritization"],
                    "technologies": ["LLMs", "multi-agent workflows"],
                    "keywords": ["multi-agent", "agents", "coordinator agent", "critic agent",
                                 "producer agent", "Jobs-to-be-Done", "voice of customer",
                                 "product intelligence"],
                },
            ],
        },

        {
            "company": "Axial",
            "employment_source": "verified_resume",
            "title": "Product Manager",
            "dates": "October 2022 - November 2025",
            "title_history": [
                {"title": "Associate Product Manager", "dates": "October 2022 - December 2023",
                 "source": "candidate_provided"},
                {"title": "Product Manager", "dates": "January 2024 - November 2025",
                 "source": "candidate_provided"},
            ],
            "title_history_source": "candidate_provided — the resume supports the overall October 2022 - November 2025 span, not the split",
            "title_note": (
                "May be compressed to a single 'Product Manager, October 2022 - November 2025' "
                "entry when space requires. The promotion is real and must never be "
                "misstated if shown; 'Promoted from Associate Product Manager to Product "
                "Manager' is a usable claim in a scope line or bullet."
            ),
            "location": "New York",
            "domain": "B2B M&A marketplace / fintech / capital markets",
            "context": (
                "A B2B marketplace connecting business buyers, sellers, brokers and "
                "financial intermediaries in the lower-middle-market acquisition "
                "ecosystem. Product work meant balancing the incentives of different "
                "marketplace participants, moving transactions forward, growing deal "
                "supply and improving the customer experience."
            ),
            "summary": (
                "Autonomous, customer-facing product management: independently identified "
                "opportunities, pitched investments to the CEO and Head of Product, and "
                "owned scope, requirements, design, prioritization, launch and iteration "
                "across supply, conversion, engagement, trust and customer experience."
            ),
            "positioning": (
                "The strongest evidence of traditional product management, commercial "
                "impact and autonomy. Give Axial more space than JPMorgan on general PM "
                "resumes. Describe each initiative by the customer or business problem it "
                "served, not the technology it used."
            ),
            "scope": {
                "source": "candidate_provided",
                "claims": [
                    "Promoted from Associate Product Manager to Product Manager",
                    "Managed three to four concurrent product initiatives",
                    "Worked across multiple parts of the marketplace before specializing in the sell-side (seller) experience in the final year",
                    "Independently identified new product opportunities and judged whether they were worth pursuing",
                    "Evaluated opportunities on customer demand, expected commercial impact, engineering effort, revenue potential and company objectives",
                    "Pitched product investments to the CEO and Head of Product",
                    "Participated in roadmap planning and prioritization, weekly executive product discussions and design reviews",
                    "Once an initiative was approved, had considerable autonomy over scope, requirements, business rules, user flows, MVP definition and development priorities, including discretion to deprioritize or change features",
                    "Collaborated with engineering, design, data science, Customer Success, sales and executive leadership, with engineering teams of up to seven engineers and two designers",
                ],
                "ownership_note": (
                    "Leadership kept approval authority over strategically important "
                    "features. Never claim company-wide product strategy, sole ownership of "
                    "the roadmap, P&L, revenue targets, company-level OKRs or people "
                    "management. Ownership varied by initiative; do not claim sole "
                    "ownership of every activity on every project."
                ),
            },
            "commercial_logic": {
                "source": "candidate_provided",
                "claims": [
                    "Connected product improvements to the transaction funnel and to signed letters of intent (LOIs)",
                    "More deal supply creates more opportunities for transactions",
                    "Better deal discovery and engagement encourage buyers to pursue more businesses",
                    "Better document exchange moves participants through the transaction funnel",
                    "Timely NDA signature and CIM receipt correlate with better customer experiences and signed LOIs",
                    "Marketplace trust helps participants evaluate transaction counterparties",
                ],
            },
            # Higher-level themes so Axial reads as a coherent story, not a feature list.
            "narrative_themes": [
                "multi-sided B2B marketplace",
                "autonomous product ownership",
                "marketplace supply growth",
                "transaction funnel conversion",
                "customer discovery",
                "controlled experimentation",
                "staged product investment",
                "marketplace trust",
                "customer-facing generative AI",
            ],
            "possible_metric_to_validate": [
                {"claim": "Size and composition of the product organization (~4 people)", "source": "needs_validation"},
            ],
            "projects": [
                {
                    "id": "axial.partner_integrations",
                    "label": "Partner integrations",
                    "name": "Partner CRM / API integrations (Transworld, Sunbelt) — marketplace supply growth",
                    "status": "launched",
                    "origination": "Sofia identified declining supply and partner CRM friction as the business problem.",
                    "problem": (
                        "Axial was losing deal supply, and its largest brokerage partners "
                        "complained about friction in CRM and deal-submission workflows. "
                        "Advisors already worked in their own CRMs and did not want another "
                        "platform to publish deals; some advisors inside partner brokerages "
                        "would not use Axial at all. An adoption problem, a partner-retention "
                        "risk and a constraint on supply growth."
                    ),
                    "discovery": [
                        "Received direct feedback from brokerage partners about CRM-related friction",
                        "Recognized that requiring customers to change existing workflows would limit adoption",
                        "Prioritized Transworld and Sunbelt for their deal volume and potential contribution to closings",
                    ],
                    "business_case": [
                        "Transworld and Sunbelt, Axial's two largest brokerage partners, represented 60% of deal supply",
                        "More supply correlated with signed LOIs and downstream transaction opportunities",
                        "Goals: grow new deal supply, retain strategic partners, expand advisor participation inside partner firms, reduce publishing friction, automate ingestion of existing supply",
                    ],
                    "alternatives": [
                        "CSV uploads, rejected: they kept manual effort and needed new user-facing workflow development",
                        "API integrations, chosen: less partner time, minimal behavior change for advisors, advisors stay in their CRMs, no major redesign of the Axial experience, automated ingestion",
                    ],
                    "decisions": [
                        {"claim": "Chose API integrations over CSV uploads to bring the product into customers' existing workflows",
                         "rationale": "minimize behavioral change and partner effort, which is what drives adoption",
                         "source": "candidate_provided"},
                        {"claim": "Defined data validation requirements, required fields, listing update logic and business rules for duplicate, incomplete and outdated listings",
                         "rationale": "data integrity was the main risk of automated ingestion",
                         "source": "candidate_provided"},
                    ],
                    "actions": [
                        "Identified CRM friction as a barrier to marketplace supply growth",
                        "Led integrations with Axial's two largest brokerage partners, Transworld and Sunbelt, using APIs and webhooks",
                        "Defined product requirements, integration specifications, data requirements and business rules",
                        "Led conversations with external brokerage partners, gathered requirements directly from them and managed scope and competing priorities",
                        "Worked with two engineers",
                        "Took part in advisor onboarding and demos, collected feedback and monitored adoption after launch",
                    ],
                    "owned": [
                        "product requirements", "integration specifications", "data requirements",
                        "business rules", "partner requirements gathering", "scope decisions",
                    ],
                    "results": [
                        "Increased new deal supply from the two partners by 39%",
                        "Automated ingestion of existing partner supply",
                        "Expanded participation among advisors who previously would not use Axial and helped retain the relationships",
                        "Eliminated 10+ hours/week of manual work",
                    ],
                    "metrics": [
                        {"claim": "39% increase in new deal supply from Transworld and Sunbelt",
                         "type": "verified_metric", "source": "candidate_provided",
                         "caveat": "Applies to these two partners only — never to total marketplace supply. "
                                   "The measurement period is not confirmed; do not state one."},
                        {"claim": "the two partners represented 60% of Axial's deal supply",
                         "type": "verified_metric", "source": "candidate_provided",
                         "caveat": "A SHARE of supply, never a 60% increase, and not a claim that the "
                                   "integrations carry 60% of deal flow. Write '60%', not '60%+'."},
                        {"claim": "10+ hours/week of manual work eliminated",
                         "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "partner-sourced supply accounted for roughly one-third of closures in prior analysis",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "caveat": "Cohort and period are unconfirmed. Interview context only; keep off the resume."},
                    ],
                    "metric_variants": [],
                    "possible_metric_to_validate": [
                        {"claim": "Measurement period for the 39% increase", "source": "needs_validation"},
                        {"claim": "Ingestion SLA reduced from 48 hours to 24 hours", "source": "needs_validation"},
                        {"claim": "Quantified partner-retention improvement", "source": "needs_validation"},
                        {"claim": "Revenue growth attributable to the integrations", "source": "needs_validation"},
                        {"claim": "Reusable integration infrastructure for additional partners (identified as a next step, not built)", "source": "needs_validation"},
                        {"claim": "Specific synchronization design or API protocols", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Marketplace supply growth and partner retention, not an integration project", "source": "supported_inference"},
                        {"claim": "Customer-centric B2B product strategy: meet customers in their existing workflows", "source": "supported_inference"},
                        {"claim": "Technical / API product management grounded in a commercial goal", "source": "supported_inference"},
                    ],
                    "skills": ["API integrations", "partner products", "marketplace supply growth",
                               "B2B SaaS", "product-led adoption", "data integrity",
                               "technical product management", "go-to-market"],
                    "technologies": ["APIs", "webhooks", "CRM integrations"],
                    "keywords": ["API integration", "CRM", "partner supply", "deal supply",
                                 "ingestion", "data validation", "partner retention"],
                },
                {
                    "id": "axial.smartshare",
                    "label": "SmartShare",
                    "name": "SmartShare and NDA / CIM document workflows — marketplace conversion",
                    "status": "launched",
                    "origination": "SmartShare was Sofia's idea. She conceived it and pitched it to the CEO and Head of Product.",
                    "context": [
                        "Funnel: deal discovery -> pursuit -> NDA sent -> NDA signed -> CIM sent -> CIM reviewed -> transaction discussions -> signed LOI",
                        "An NDA is a non-disclosure agreement; a CIM (Confidential Information Memorandum) holds the detailed information buyers need to evaluate a business",
                    ],
                    "problem": (
                        "Buyers pursued businesses, but document exchange created friction in "
                        "the later stages of the funnel: customer complaints and low NDA "
                        "signature and CIM viewing rates. Timely document sharing correlated "
                        "with better customer experiences and signed LOIs — a marketplace "
                        "conversion bottleneck, not just inefficient document handling."
                    ),
                    "discovery": [
                        "Reviewed customer complaints and support tickets",
                        "Interviewed buyers and sellers directly",
                        "Partnered with a data scientist on SQL and Hex funnel reporting",
                    ],
                    "root_causes": [
                        "Sellers forgot to share documents",
                        "Document distribution took manual effort, and sellers were too busy to complete the steps",
                        "Confidentiality concerns and a desire to vet buyers individually",
                        "Cumbersome existing workflows",
                    ],
                    "decisions": [
                        {"claim": "Made SmartShare default-on with seller opt-out",
                         "rationale": "balanced buyer demand for timely information with seller confidentiality and control; default automation drives adoption and removes unnecessary manual steps",
                         "source": "candidate_provided"},
                        {"claim": "Excluded buyer-level permissions from the MVP",
                         "rationale": "the engineering complexity was not justified at that stage",
                         "source": "candidate_provided"},
                    ],
                    "actions": [
                        "Identified a marketplace conversion bottleneck through complaint and support-ticket review, buyer and seller interviews and funnel analysis",
                        "Conceived SmartShare: CIMs shared automatically once an NDA is signed",
                        "Pitched the initiative to the CEO and Head of Product",
                        "Defined the MVP, initial wireframes and user flows, requirements, business rules and feature priorities",
                        "Shipped automated distribution, multi-document uploads and rule-based document sharing",
                        "Owned the release and adoption strategy: Customer Success outreach to existing sellers, in-product prompts and a new default setting",
                        "Led subsequent iterations",
                    ],
                    "owned": [
                        "customer research", "complaint and support-ticket analysis", "root cause identification",
                        "executive pitch", "MVP definition", "wireframes and user flows",
                        "requirements and business rules", "prioritization", "engineering trade-offs",
                        "release strategy", "adoption strategy", "iterations",
                    ],
                    "shared": [
                        "funnel analysis", "success metrics and targets",
                        "post-launch measurement", "executive reporting of outcomes",
                    ],
                    "results": [
                        "Contributed to pursuit-to-CIM conversion rising from 35% to 58%",
                        "Seven-day CIM receipt rose from approximately 16% to 37% over the same broader conversion effort",
                    ],
                    "metrics": [
                        {"claim": "marketplace pursuit-to-CIM conversion increased from 35% to 58%",
                         "type": "verified_metric", "source": "candidate_provided",
                         "caveat": "Other initiatives also contributed. Write 'contributing to', 'helped lift' "
                                   "or 'as part of a broader conversion initiative' — never sole attribution."},
                        {"claim": "CIM receipt within seven days increased from ~16% to 37%",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "caveat": "Same attribution rule as 35%->58%. 'More than doubled' is an accurate paraphrase."},
                    ],
                    "metric_variants": [
                        {"claim": "improved document access rate by 16%, reducing turnaround time",
                         "type": "verified_metric", "source": "verified_resume",
                         "basis": "the old resume's measurement of the redesigned document workflow",
                         "use_when": "only when neither conversion figure fits; never alongside the 16%->37% figure"},
                        {"claim": "CIM activity up ~64% year over year",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "basis": "historical YoY reporting",
                         "use_when": "activity-volume framing; always keep 'year over year'"},
                        {"claim": "NDA activity up ~43% year over year",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "basis": "historical YoY reporting",
                         "use_when": "activity-volume framing; always keep 'year over year'"},
                        {"claim": "NDA sends following a pursuit rose from 79% to 89% year over year",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "basis": "historical YoY reporting",
                         "use_when": "seller-behavior framing"},
                        {"claim": "69% of new members adopted automated distribution against an 80% target; 43% of tenured members",
                         "type": "verified_metric", "source": "candidate_provided",
                         "basis": "adoption reporting",
                         "use_when": "interviews about adoption strategy — it missed target, so not a resume metric"},
                    ],
                    "metric_warning": (
                        "Lead with pursuit-to-CIM (35%->58%) or seven-day CIM receipt "
                        "(16%->37%). Never confuse the old '16% document access' improvement "
                        "with the 16% baseline of seven-day CIM receipt, and never present both."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "How much of the 35%->58% and 16%->37% movement SmartShare alone caused", "source": "needs_validation"},
                        {"claim": "Ownership and delivery of watermarking, reminders, workflow statuses, document tracking, consolidated document access and NDA standardization (historical requirements)", "source": "needs_validation"},
                        {"claim": "Downstream signed-LOI impact of faster CIM sharing", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Product origination: conceived, pitched and launched the feature", "source": "supported_inference"},
                        {"claim": "Conversion optimization grounded in marketplace incentives", "source": "supported_inference"},
                        {"claim": "Behavioral product design: defaults over instructions", "source": "supported_inference"},
                    ],
                    "skills": ["conversion optimization", "funnel analysis", "customer discovery",
                               "MVP definition", "behavioral product design", "go-to-market",
                               "product adoption", "SQL", "workflow automation"],
                    "technologies": ["SQL", "Hex"],
                    "keywords": ["NDA", "CIM", "conversion", "funnel", "document sharing",
                                 "default settings", "adoption", "SmartShare"],
                },
                {
                    "id": "axial.ai_headlines",
                    "label": "AI deal headlines",
                    "name": "AI-generated deal headlines — customer-facing AI and experimentation",
                    "status": "launched",
                    "origination": "Sofia identified headlines as a critical buyer decision point.",
                    "problem": (
                        "Deal headlines are the first thing buyers see and strongly shape "
                        "whether they engage with or pursue a business. Inconsistent headline "
                        "quality was a buyer-engagement opportunity."
                    ),
                    "discovery": [
                        "Identified the importance of headlines through direct customer feedback and behavioral analysis",
                    ],
                    "business_case": [
                        "Better first engagement with listings encourages more pursuits, and pursuits correlate with signed LOIs",
                        "Generative AI offered a scalable, consistent way to improve headlines — the goal was a better buyer experience, not an AI feature",
                    ],
                    "decisions": [
                        {"claim": "Limited the MVP to headlines instead of the whole deal teaser",
                         "rationale": "changing several listing elements at once would have hidden which change moved engagement; a narrow MVP isolated the incremental impact",
                         "source": "candidate_provided"},
                        {"claim": "Fell back to the original headline when generated quality was insufficient",
                         "rationale": "optimize for safe improvement, not generation rate",
                         "source": "verified_resume"},
                    ],
                    "actions": [
                        "Led three engineers in launching AI-generated deal headlines in a customer-facing marketplace",
                        "Defined MVP scope, prompt design, evaluation criteria, user experience and launch criteria",
                        "Worked with Customer Success to define what a high-quality headline is",
                        "Built QA and rubric-based audits covering factual accuracy, relevance and salience, alignment with customer expectations and avoidance of misleading output",
                        "Used human review, a control group and a phased rollout, with quality evaluation built into the launch process",
                    ],
                    "owned": [
                        "MVP scope", "prompt design", "evaluation criteria", "user experience",
                        "launch criteria",
                    ],
                    "results": ["15% engagement lift on affected deals against a control group"],
                    "metrics": [
                        {"claim": "15% engagement lift on AI-enhanced listings against a control group",
                         "type": "verified_metric", "source": "verified_resume",
                         "caveat": "Do not call it click-through, pursuit conversion or statistically "
                                   "significant, and do not call it an A/B test — 'against a control "
                                   "group' is the established method."},
                    ],
                    "metric_variants": [],
                    "possible_metric_to_validate": [
                        {"claim": "The exact engagement metric behind the 15% lift", "source": "needs_validation"},
                        {"claim": "Experiment duration, sample size and statistical significance", "source": "needs_validation"},
                        {"claim": "Share of listings where the AI headline was kept over the original", "source": "needs_validation"},
                        {"claim": "Rubric audit pass rate", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Customer-facing generative AI before the JPMorgan AI work", "source": "supported_inference"},
                        {"claim": "Hypothesis-driven product development and experimental discipline", "source": "supported_inference"},
                        {"claim": "Evaluation and guardrail design with human-in-the-loop review", "source": "supported_inference"},
                    ],
                    "skills": ["generative AI", "controlled experimentation", "AI evaluation",
                               "prompt design", "guardrails", "MVP prioritization",
                               "human-in-the-loop", "buyer engagement"],
                    "technologies": ["LLMs"],
                    "keywords": ["generative AI", "control group", "experimentation", "guardrails",
                                 "fallback", "content quality", "engagement"],
                },
                {
                    "id": "axial.mobile",
                    "label": "Mobile redesign",
                    "name": "Mobile product strategy and redesign",
                    "status": "launched",
                    "origination": (
                        "The initial request came from customer demand and leadership, not "
                        "Sofia. She then owned the product strategy and execution. Never claim "
                        "she originated the initiative."
                    ),
                    "problem": (
                        "Customers asked for a better mobile experience. Buyers used Axial on "
                        "mobile far more than sellers, so the buy side was the priority."
                    ),
                    "discovery": [
                        "Research with approximately 30-40 customers: interviews and usability testing",
                        "Behavioral analytics from FullStory sessions and GA4",
                    ],
                    "decisions": [
                        {"claim": "Prioritized responsive web before committing to a native app",
                         "rationale": "validate the experience before a native investment, avoid an immature app drawing poor App Store reviews, choose a codebase that eases a future app, and keep the native option open",
                         "source": "candidate_provided"},
                        {"claim": "Scoped to high-frequency buyer touchpoints: deal discovery, pursuits, document access and messaging",
                         "rationale": "focus investment on validated customer needs",
                         "source": "candidate_provided"},
                    ],
                    "actions": [
                        "Defined mobile product strategy through research with approximately 30-40 customers",
                        "Owned roadmap, requirements, workflow prioritization, release strategy and performance measurement",
                        "Led product work across seven engineers and two designers over six to eight months",
                        "Measured mobile usage with GA4; learned that routine interactions had to be simplified",
                    ],
                    "results": ["Mobile engagement up 127% at launch"],
                    "metrics": [
                        {"claim": "led the initiative across 7 engineers and 2 designers",
                         "type": "verified_metric", "source": "candidate_provided",
                         "caveat": "A cross-functional team, never direct reports."},
                        {"claim": "research with ~30-40 customers",
                         "type": "approximate_supported_metric", "source": "candidate_provided"},
                        {"claim": "six-to-eight-month (multi-quarter) initiative",
                         "type": "approximate_supported_metric", "source": "candidate_provided"},
                    ],
                    "metric_variants": [
                        {"claim": "mobile engagement up 127% at launch",
                         "type": "verified_metric", "source": "verified_resume",
                         "basis": "launch measurement",
                         "use_when": "the default — the primary resume metric for this project"},
                        {"claim": "~15% sustained mobile usage lift",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "basis": "longer-term measurement; period unconfirmed",
                         "use_when": "only when a role explicitly rewards durable outcomes over launch spikes"},
                    ],
                    "metric_warning": (
                        "Separate measurements of the same project. Use exactly ONE per bullet; "
                        "never combine or sum them. Prefer 127% at launch."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "~18% mobile buyer retention improvement (old resume; definition unconfirmed)", "source": "needs_validation"},
                        {"claim": "Mobile deal pursuits up ~12% (period unconfirmed)", "source": "needs_validation"},
                        {"claim": "Measurement period for the sustained-usage figure", "source": "needs_validation"},
                        {"claim": "A native app was later built", "source": "needs_validation"},
                        {"claim": "Specific design changes made after launch", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Staged product investment: validate before committing to native", "source": "supported_inference"},
                        {"claim": "Customer segmentation: prioritized buyers, the heavier mobile users", "source": "supported_inference"},
                        {"claim": "Multi-quarter cross-functional product leadership", "source": "supported_inference"},
                    ],
                    "skills": ["mobile", "product strategy", "user research", "usability testing",
                               "customer segmentation", "roadmap prioritization", "product analytics",
                               "cross-functional leadership", "engagement"],
                    "technologies": ["GA4", "FullStory", "responsive web"],
                    "keywords": ["mobile", "responsive", "deal discovery", "usability testing",
                                 "engagement", "native app"],
                },
                {
                    "id": "axial.passport",
                    "label": "Passport",
                    "name": "Passport — marketplace identity, trust and reputation",
                    "status": "launched",
                    "problem": (
                        "Marketplace participants needed better information about the "
                        "identity, credibility and transaction history of counterparties; "
                        "ordinary profiles did not convey reputation."
                    ),
                    "actions": [
                        "Owned Passport across discovery, product strategy, requirements, design and launch",
                        "Surfaced historical transaction activity on user profiles — signed NDAs, CIMs viewed, signed LOIs and closed deals",
                    ],
                    "results": ["A marketplace identity and reputation product designed to improve trust and transparency between participants"],
                    "metrics": [],
                    "metric_variants": [],
                    "metric_warning": (
                        "No outcome is attributable to Passport. Never attach the ~18% "
                        "month-over-month signed-LOI figure (down-funnel reporting) to it."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "Any measured outcome of Passport", "source": "needs_validation"},
                        {"claim": "Specific product trade-offs and later iterations", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Zero-to-one marketplace trust and reputation product", "source": "supported_inference"},
                    ],
                    "use_when": "marketplace, identity, trust, reputation and fintech roles",
                    "skills": ["marketplace trust", "identity", "reputation systems",
                               "user profiles", "zero-to-one"],
                    "technologies": [],
                    "keywords": ["trust", "reputation", "identity", "profiles", "transparency"],
                },
                {
                    "id": "axial.notifications",
                    "label": "Notification platform",
                    "name": "Notification infrastructure migration",
                    "status": "launched",
                    "problem": "Email notification infrastructure was unreliable and hard to maintain, generating support tickets.",
                    "actions": [
                        "Migrated 15 email notification types to Courier",
                        "Resolved notification threading issues",
                        "Documented the notification architecture",
                    ],
                    "results": ["Notification-related support tickets reduced 44%"],
                    "metrics": [
                        {"claim": "15 email notification types migrated to Courier",
                         "type": "verified_metric", "source": "verified_resume"},
                        {"claim": "notification-related support tickets reduced 44%",
                         "type": "verified_metric", "source": "verified_resume"},
                    ],
                    "metric_variants": [],
                    "positioning": (
                        "Useful for technical, platform, infrastructure and customer-experience "
                        "roles. Low priority on general and AI PM resumes: it reinforces "
                        "execution positioning."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "Deliverability or open-rate change after the migration", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Platform reliability work measured in customer support load", "source": "supported_inference"},
                    ],
                    "skills": ["platform", "notifications", "migration", "customer experience",
                               "support reduction"],
                    "technologies": ["Courier"],
                    "keywords": ["notifications", "email", "migration", "infrastructure",
                                 "support tickets"],
                },
                {
                    "id": "axial.analytics",
                    "label": "Product analytics",
                    "name": "Product analytics and instrumentation",
                    "status": "launched",
                    "problem": "Product decisions needed behavioral and funnel evidence across web and mobile.",
                    "actions": [
                        "Instrumented GA4 and FullStory across web and mobile",
                        "Partnered with data science on SQL and Hex funnel and transaction reporting",
                        "Used behavioral data for discovery, roadmap prioritization, post-launch monitoring and iteration",
                    ],
                    "results": ["Behavioral and funnel data available for prioritization and post-launch monitoring"],
                    "metrics": [],
                    "metric_variants": [],
                    "positioning": (
                        "Prefer folding these capabilities into project bullets (SmartShare's "
                        "funnel analysis, mobile's GA4 research) over a standalone "
                        "instrumentation bullet."
                    ),
                    "possible_metric_to_validate": [
                        {"claim": "Number of shipped decisions attributable to the instrumentation", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Data-driven iteration as a working practice", "source": "supported_inference"},
                    ],
                    "skills": ["product analytics", "instrumentation", "funnel analysis", "SQL"],
                    "technologies": ["GA4", "FullStory", "SQL", "Hex"],
                    "keywords": ["analytics", "instrumentation", "behavioral data", "funnel reporting"],
                },
                {
                    "id": "axial.transaction_reporting",
                    "label": "Transaction reporting",
                    "name": "Down-funnel / transaction reporting",
                    "status": "launched",
                    "problem": "Down-funnel transaction activity was under-measured.",
                    "actions": ["Built down-funnel and transaction reporting"],
                    "results": ["Increased visibility into down-funnel and LOI activity"],
                    "metrics": [
                        {"claim": "down-funnel reporting activity ~+238% year over year",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "caveat": "Always keep the YoY timeframe attached."},
                        {"claim": "LOI-related activity ~+18% month over month",
                         "type": "approximate_supported_metric", "source": "candidate_provided",
                         "caveat": "Always keep the MoM timeframe attached. Never attribute it to Passport."},
                    ],
                    "metric_warning": "Never restate either number without its original timeframe.",
                    "metric_variants": [],
                    "possible_metric_to_validate": [
                        {"claim": "Whether the +238% reflects reporting coverage or genuine activity growth", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Marketplace funnel and transaction analytics", "source": "supported_inference"},
                    ],
                    "skills": ["analytics", "B2B SaaS funnels", "transaction products"],
                    "technologies": [],
                    "keywords": ["down-funnel", "LOI", "transaction reporting"],
                },
                {
                    "id": "axial.design_system",
                    "label": "Design system",
                    "name": "Storybook design system",
                    "status": "launched",
                    "problem": "Front-end development needed shared, reusable UI components.",
                    "actions": ["Worked on Axial's Storybook design system"],
                    "results": [],
                    "metrics": [],
                    "metric_variants": [],
                    "use_when": "platform, developer-experience and design-systems roles only",
                    "possible_metric_to_validate": [
                        {"claim": "~60% improvement in front-end development velocity (definition and attribution unconfirmed)", "source": "needs_validation"},
                        {"claim": "Sofia's specific role in the design system work", "source": "needs_validation"},
                    ],
                    "framing": [],
                    "skills": ["design systems", "developer experience"],
                    "technologies": ["Storybook"],
                    "keywords": ["design system", "Storybook", "component library"],
                },
            ],
            "resume_claims_without_detail": [
                {"claim": "improved onboarding", "source": "verified_resume",
                 "gap": "No project detail, actions or metrics supplied. Cannot be expanded beyond this phrase."},
                {"claim": "refined machine-learning-driven recommendations, working with data science",
                 "source": "verified_resume",
                 "gap": "No project detail, actions or metrics supplied. Cannot be expanded beyond this phrase."},
            ],
            "additional_themes": [
                "onboarding", "buyer/seller marketplace matching", "anonymized matching",
                "buyside digest", "deal discovery", "transaction funnel",
                "customer feedback and behavior analysis", "sell-side experience",
            ],
        },

        {
            "company": "Confluent",
            "employment_source": "verified_resume",
            "title": "Associate Consulting Engineer",
            "dates": "June 2021 - October 2022",
            "location": "Remote",
            "domain": "Enterprise data infrastructure / event streaming",
            "summary": (
                "Technical consulting for Fortune 500 banking and insurance clients on "
                "Apache Kafka and enterprise event-streaming systems."
            ),
            "positioning": (
                "A technical foundation, not product management: never frame it as PM "
                "experience or imply formal product ownership, and never manufacture a "
                "metric for it. General and AI PM resumes: one concise bullet. Technical / "
                "platform resumes: one to two bullets on enterprise infrastructure, "
                "requirements and architecture. Deployment-strategist resumes: up to two "
                "bullets on customer-embedded technical work. It stays in reverse "
                "chronological position on every version."
            ),
            "projects": [
                {
                    "id": "confluent.kafka",
                    "label": "Kafka adoption",
                    "name": "Enterprise Kafka adoption and modernization",
                    "status": "consulting engagement",
                    "problem": (
                        "Fortune 500 banking and insurance organizations needed to modernize "
                        "toward real-time, event-driven data infrastructure."
                    ),
                    "actions": [
                        "Advised Fortune 500 banking and insurance clients on Apache Kafka adoption strategies",
                        "Translated business, technical, security and compliance requirements into modernization plans",
                        "Worked with enterprise engineering stakeholders on infrastructure, data latency, security and compliance",
                    ],
                    "results": [
                        "Modernized event-streaming infrastructure to reduce data latency and meet security and compliance requirements",
                        "Clients equipped with multi-year Kafka adoption strategies",
                    ],
                    "results_source": "verified_resume",
                    "metrics": [],
                    "metric_variants": [],
                    "possible_metric_to_validate": [
                        {"claim": "Number of enterprise clients advised", "source": "needs_validation"},
                        {"claim": "Scale of any specific deployment (throughput, cluster size)", "source": "needs_validation"},
                        {"claim": "Named industries or deal sizes that can be disclosed", "source": "needs_validation"},
                    ],
                    "framing": [
                        {"claim": "Customer-embedded technical work with enterprise clients", "source": "supported_inference"},
                        {"claim": "Technical foundation in APIs, streaming data, distributed systems and enterprise architecture", "source": "supported_inference"},
                        {"claim": "Regulated-industry exposure in banking and insurance", "source": "supported_inference"},
                    ],
                    "skills": ["Apache Kafka", "event streaming", "distributed systems",
                               "enterprise architecture", "technical consulting",
                               "security and compliance", "client communication"],
                    "technologies": ["Apache Kafka", "event streaming", "distributed/real-time data systems"],
                    "keywords": ["Kafka", "event-driven", "real-time data", "enterprise",
                                 "modernization", "infrastructure"],
                },
            ],
        },
    ],

    # -----------------------------------------------------------------------
    # Personal / builder projects. Real work, no commercial scale.
    # -----------------------------------------------------------------------
    "personal_projects": [
        {
            "id": "personal.ai_daily_brief",
            "label": "AI Daily Brief",
            "name": "AI Daily Brief Highlights",
            "type": "Personal / builder project",
            "label_rule": (
                "Always label as a personal project. Never imply it was a commercial "
                "product, had external users, or ran at scale. Include a link only once "
                "a live URL is confirmed."
            ),
            "origination": "Identified independently, from Sofia's own need to keep up with AI news.",
            "problem": (
                "The AI industry moves fast, and staying informed meant listening to "
                "long daily podcasts."
            ),
            "actions": [
                "Built an AI-powered news tool that turns daily AI Daily Brief podcast episodes into concise highlights",
                "Added calendar-based navigation across episodes and dates",
                "Linked related articles for deeper reading on selected developments",
                "Built a pipeline covering podcast ingestion, transcription and retrieval, with AI-generated summaries",
            ],
            "decisions": [
                {"claim": "Prioritized features from her own use case: less time to stay informed, easy navigation of past updates, deeper exploration through related reading",
                 "rationale": "a product built for a user she understood directly",
                 "source": "candidate_provided"},
            ],
            "results": ["A working personal AI news-intelligence tool"],
            "metrics": [],
            "possible_metric_to_validate": [
                {"claim": "Users, traffic or engagement", "source": "needs_validation"},
                {"claim": "Exact stack (OpenAI API, podcast RSS feeds)", "source": "needs_validation"},
                {"claim": "Live URL", "source": "needs_validation"},
            ],
            "use_as_evidence_of": [
                "independent product development", "hands-on AI experimentation",
                "LLM APIs", "summarization", "retrieval", "building outside formal job responsibilities",
            ],
            "skills": ["summarization", "retrieval", "pipelines", "product design"],
            "technologies": ["LLMs", "transcription", "retrieval"],
            "keywords": ["summarization", "news intelligence", "podcast", "AI tools"],
        },
        {
            "id": "personal.job_agent",
            "label": "Job Opportunity Agent",
            "name": "Job Opportunity Agent",
            "type": "Personal / builder project",
            "label_rule": (
                "Always label as a personal learning project. Never imply users, "
                "customers or scale."
            ),
            "problem": "Wanted to understand agent architecture directly rather than through a framework.",
            "actions": [
                "Built a Python agent on the Anthropic API with tool use and web search, deliberately without LangChain or CrewAI",
                "Started from a non-agentic single-call baseline before adding tools, to have a control to measure against",
                "Gave the model discretion over whether research is necessary, what to query, and whether another search is warranted",
                "Kept tool execution, maximum search count, loop termination and message-state handling in deterministic Python",
                "Built an evaluation harness tracking both recommendation accuracy and tool-use behavior",
            ],
            "results": [
                "Agent takes a job description, compares it against a structured candidate profile, and returns APPLY / MAYBE / SKIP",
                "Distinguishes hard constraints from strong preferences",
                "Decides whether external research could materially change the recommendation and searches selectively",
                "Generates a tailored resume, choosing among four positioning versions for each posting",
            ],
            "metrics": [],
            "possible_metric_to_validate": [],
            "lessons": [
                "Evaluate both outcomes and trajectories",
                "Tool-use behavior can vary across runs while recommendations stay stable",
                "Poor fixtures create misleading eval results",
                "Profile and schema design strongly affect model reasoning",
            ],
            "use_as_evidence_of": [
                "agent architecture", "tool calling", "LLM APIs", "evals", "Python",
                "prompt iteration", "state representation", "cost and latency awareness",
                "building outside formal job responsibilities",
            ],
            "skills": ["agent architecture", "tool use", "eval design", "prompt iteration",
                       "state design", "Python"],
            "technologies": ["Python", "Anthropic API", "tool use", "web search"],
            "keywords": ["agent", "tool use", "evals", "APPLY/MAYBE/SKIP", "no framework"],
        },
    ],

    # `include` decides which entries a resume lists:
    #   always         every resume, newest first
    #   when_relevant  only when `use_when` genuinely fits the posting
    "education": [
        {
            "institution": "Flatiron School",
            "credential": "Full-Stack Coding Bootcamp",
            "dates": "2020",
            "source": "candidate_provided",
            "include": "always",
            "notes": (
                "Year only: no months were given, and none should be invented. The "
                "credential wording is Sofia's own; swap in Flatiron's official program "
                "name if she confirms it. It backs the technical-foundation positioning "
                "on every resume, not only technical roles."
            ),
        },
        {
            "institution": "Columbia University",
            "credential": "BA, Economics",
            "dates": "September 2015 - May 2019",
            "source": "verified_resume",
            "include": "always",
            "notes": "",
        },
        {
            "institution": "Tehran International School",
            "location": "Tehran, Iran",
            "credential": "International Baccalaureate",
            "dates": "",
            "source": "candidate_provided",
            "include": "when_relevant",
            "use_when": (
                "the posting values an international or cross-cultural background, "
                "global or multi-region work, or Middle East or Persian-language "
                "markets; or the application asks for full education history"
            ),
            "notes": (
                "Secondary school. A resume with a bachelor's degree and several years "
                "of experience conventionally leaves high school off, so by default "
                "this line is better spent on evidence. Where the posting rewards an "
                "international background it earns its place, alongside the origin "
                "and language entries in personal_background. No dates were given."
            ),
        },
    ],

    "skills": {
        "product": ["Product strategy", "roadmap prioritization", "customer discovery",
                    "user research", "MVP definition", "funnel optimization",
                    "conversion optimization", "product analytics",
                    "controlled experimentation", "go-to-market", "product adoption",
                    "zero-to-one product development", "marketplace products",
                    "cross-functional leadership"],
        "ai": ["AI product strategy", "generative AI", "LLM-powered products", "RAG",
               "LLM evaluation", "LLM-as-judge", "AI quality metrics",
               "prompt design and iteration", "rubric design", "agentic workflows",
               "multi-agent systems", "human-in-the-loop systems", "guardrail design",
               "Jobs-to-be-Done taxonomy"],
        "technical": ["API integrations", "webhooks", "data validation", "business rules",
                      "Apache Kafka", "event streaming", "SQL",
                      "analytics instrumentation", "enterprise technical architecture"],
        "tools": ["SQL", "Hex", "GA4", "FullStory", "Figma", "Courier", "Python",
                  "Anthropic API"],
        "domains": ["B2B SaaS", "marketplaces", "fintech / capital markets", "M&A",
                    "enterprise AI", "wealth management", "regulated products"],
        "collaboration": ["Engineering", "Design", "Data Science", "Customer Success",
                          "Sales", "GTM", "Legal / Risk / Compliance", "Executive leadership"],
        "on_resume": {
            "source": "verified_resume",
            "items": ["Apache Kafka", "API integrations", "Figma", "FullStory",
                      "Google Analytics", "LLM-powered products", "SQL",
                      "German", "Persian/Farsi"],
            "note": "Everything else in this skills section is candidate_provided.",
        },
        "positioning_caveat": (
            "Do not claim expert-level hands-on software engineering. Sofia is "
            "technically fluent with an engineering/consulting foundation, but "
            "positioning stays product-first unless the role specifically rewards "
            "technical implementation. Do not claim formal A/B testing: the established "
            "method is a control-group comparison."
        ),
    },

    # Product decisions with their reasoning. The evidence the brief most wants
    # on the page, and the material for "tell me about a hard trade-off".
    "product_judgment_examples": [
        {"project_id": "axial.smartshare",
         "claim": "Enabled document automation by default with seller opt-out, and left buyer-level permissions out of the MVP because their engineering cost was not justified",
         "demonstrates": ["adoption design", "marketplace incentives", "customer autonomy", "engineering trade-offs"]},
        {"project_id": "axial.partner_integrations",
         "claim": "Chose API integrations over CSV uploads to bring the product into customers' existing CRM workflows rather than adding manual steps",
         "demonstrates": ["customer-centric B2B strategy", "adoption thinking", "investment prioritization"]},
        {"project_id": "axial.ai_headlines",
         "claim": "Limited the first AI release to headlines rather than the whole teaser so the engagement lift could be attributed",
         "demonstrates": ["experimental discipline", "MVP prioritization", "hypothesis-driven development"]},
        {"project_id": "axial.mobile",
         "claim": "Shipped responsive web before a native app, validating the experience while keeping the native option open and avoiding launch risk",
         "demonstrates": ["staged investment", "technical judgement", "risk management"]},
        {"project_id": "jpm.feedback_classification",
         "claim": "Redesigned the taxonomy instead of treating classification failures purely as a model problem",
         "demonstrates": ["root cause analysis", "problem reframing"]},
    ],

    # Rules that apply everywhere, in addition to each claim's own caveats.
    "restrictions": [
        "No revenue, ARR, profitability, P&L or company-level OKR claims",
        "No formal people management or direct reports",
        "No adoption or measured savings for a rollout that is only targeted",
        "No accuracy figure for the new feedback classifier",
        "No experiment sample sizes, durations or statistical significance",
        "No measurement periods that the bank does not state",
        "No technologies or architecture choices the bank does not name",
        "No outcomes for in-development work",
        "No exclusive ownership of shared or team accomplishments",
        "No metrics for personal projects",
        "No NPS or formal retention improvements",
        "No SDKs, developer portals, API marketplaces or reusable integration platforms",
        "No foundation-model training, research-scale benchmarks or ML infrastructure",
    ],

    "interview_stories": [
        {"id": 1, "title": "Defining correct for an AI product",
         "source": "JPMorgan Chase — LLM evaluation framework",
         "story": "The hard problem was not 'make the model better'. It was defining what correct meant: advisor expectations and compliance requirements turned into 36 scenarios, 12 criteria and hard-fail thresholds that guided prompt iteration and pilot readiness.",
         "use_for": ["ambiguous product problems", "AI evals", "product quality", "release readiness",
                     "working without a playbook", "model reliability"]},
        {"id": 2, "title": "Reframing a failing system",
         "source": "JPMorgan Chase — AI feedback classification",
         "story": "A legacy classifier ran at 30-60% errors. The root cause was an overlapping taxonomy, not just the model. Redesigned the taxonomy, moved to LLM + RAG, and cut manual triage from ~50 to ~10 hours a month.",
         "use_for": ["root cause analysis", "problem reframing", "measurable AI impact",
                     "replacing legacy ML", "human-in-the-loop systems"]},
        {"id": 3, "title": "Customer discovery in a regulated AI product",
         "source": "JPMorgan Chase — AI meeting summarization",
         "story": "Advisor interviews showed different documentation needs, which became 3 differentiated summarization templates; pilot advisors chosen with GTM, weekly town-hall feedback, phased rollout targeting ~5,000 advisors.",
         "use_for": ["customer discovery", "customer segmentation", "regulated environments",
                     "pilot programs", "enterprise rollout"]},
        {"id": 4, "title": "Originating a conversion feature",
         "source": "Axial — SmartShare",
         "story": "Found a conversion bottleneck in complaints, interviews and funnel data; conceived SmartShare, pitched it to the CEO, shipped it default-on with seller opt-out and without buyer-level permissions; it contributed to pursuit-to-CIM conversion rising from 35% to 58%.",
         "use_for": ["product origination", "executive influence", "funnels", "conversion",
                     "MVP trade-offs", "go-to-market", "adoption"]},
        {"id": 5, "title": "Supply growth through workflow fit",
         "source": "Axial — partner integrations",
         "story": "Declining supply and partner CRM friction; chose API integrations over CSV uploads so advisors could stay in their CRMs; defined validation and update rules; new supply from the two partners (60% of deal supply) rose 39%.",
         "use_for": ["B2B strategy", "marketplace supply", "technical PM", "APIs",
                     "partner management", "alternatives considered"]},
        {"id": 6, "title": "Staged mobile investment",
         "source": "Axial — mobile redesign",
         "story": "Research with ~30-40 customers and GA4/FullStory data; chose responsive web before native and focused on high-frequency buyer workflows; led 7 engineers and 2 designers for six to eight months; engagement up 127% at launch.",
         "use_for": ["product strategy", "user research", "cross-functional leadership",
                     "staged investment", "customer experience", "mobile"]},
        {"id": 7, "title": "Experimental discipline with generative AI",
         "source": "Axial — AI-generated deal headlines",
         "story": "Scoped the first AI release to headlines only so the effect could be isolated; prompts, rubric audits, human review, fallback to the original copy, phased rollout; 15% engagement lift against a control group.",
         "use_for": ["GenAI", "experimentation", "guardrails", "evaluation", "MVP scoping"]},
        {"id": 8, "title": "Agentic product intelligence (in progress)",
         "source": "JPMorgan Chase — multi-agent advisor experience intelligence",
         "story": "Developing coordinator, producer and critic agents on a Jobs-to-be-Done taxonomy to turn scattered advisor feedback into root causes and product opportunities, with a golden-dataset evaluation planned. No outcomes yet.",
         "use_for": ["agentic AI", "multi-agent systems", "product intelligence", "evaluation planning"]},
        {"id": 9, "title": "Builder / agent story",
         "source": "Personal — Job Opportunity Agent and AI Daily Brief Highlights",
         "story": "Built an agent with tool use and an eval harness from scratch, without a framework, starting from a non-agentic baseline as a control.",
         "use_for": ["agents", "hands-on AI", "side projects", "building without a framework",
                     "learning quickly", "product and technical fluency"]},
    ],
}


# ---------------------------------------------------------------------------
# Deterministic helpers. Plain Python, no model judgement.
# ---------------------------------------------------------------------------

USABLE_SOURCES = {"verified_resume", "candidate_provided", "supported_inference"}
BLOCKED_SOURCE = "needs_validation"


def _walk_projects():
    for role in EXPERIENCE_BANK["roles"]:
        for project in role["projects"]:
            yield role["company"], project
    for project in EXPERIENCE_BANK["personal_projects"]:
        yield "Personal", project


def project_ids() -> dict:
    """{project id: (company, project)} — how resume_versions.py points in."""
    return {project["id"]: (company, project) for company, project in _walk_projects()}


def missing_fields() -> list:
    """TODO placeholders still left in the bank."""
    found = []

    def walk(node, path):
        if isinstance(node, dict):
            for key, value in node.items():
                walk(value, f"{path}.{key}" if path else key)
        elif isinstance(node, list):
            for i, value in enumerate(node):
                walk(value, f"{path}[{i}]")
        elif isinstance(node, str) and node.strip().startswith("TODO"):
            found.append(path)

    walk(EXPERIENCE_BANK, "")
    return found


def is_populated() -> bool:
    return not missing_fields()


def blocked_claims() -> list:
    """Every needs_validation claim. These must never reach a document."""
    out = []
    for role in EXPERIENCE_BANK["roles"]:
        for entry in role.get("possible_metric_to_validate", []):
            out.append((role["company"], "(role)", entry["claim"]))
    for company, project in _walk_projects():
        for entry in project.get("possible_metric_to_validate", []):
            out.append((company, project["name"], entry["claim"]))
    return out


def provenance_counts() -> dict:
    """Count every sourced claim in the bank by provenance label."""
    counts = {"verified_resume": 0, "candidate_provided": 0,
              "supported_inference": 0, "needs_validation": 0}

    def walk(node):
        if isinstance(node, dict):
            src = node.get("source")
            if isinstance(src, str) and src in counts:
                counts[src] += 1
            for key, value in node.items():
                if key != "source":
                    walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(EXPERIENCE_BANK)
    return counts


def usable_metrics() -> list:
    """Every metric the generator is allowed to state, with its type and source."""
    out = []
    for company, project in _walk_projects():
        for entry in project.get("metrics", []) + project.get("metric_variants", []):
            if entry.get("source") in USABLE_SOURCES:
                out.append((company, project["name"], entry["type"], entry["source"], entry["claim"]))
    return out
