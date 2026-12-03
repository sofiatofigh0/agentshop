"""
What Sofia wants — preferences, goals, voice and tailoring rules.

Kept deliberately separate from experience_bank.py:

    candidate_profile.py  decides APPLY / MAYBE / SKIP and governs how things
                          are written. Preference, not evidence.
    experience_bank.py    the only source of factual claims about her work.

    resume_versions.py    how that evidence is positioned for one posting:
                          the four resume versions, routing, writing rules.

Nothing here may become a factual claim about Sofia's work history.

Load-bearing key names: `hard_constraints` and `strong_preferences` are
referenced by name in agent.py's system prompt, which weighs them differently.
Renaming them silently changes how recommendations are made.
"""

CANDIDATE_PROFILE = {
    "name": "Sofia Tofigh",
    "location": "New York, NY",

    "positioning": (
        "A commercially minded, technically fluent product manager: identifies "
        "opportunities, defines product strategy, makes investment decisions, "
        "prioritizes competing opportunities, runs customer research and drives "
        "measurable customer and business outcomes. Technical fluency and hands-on "
        "applied AI are the differentiators, not the identity. The goal of the "
        "current search is more interviews for product management roles — PM, AI "
        "PM, Senior PM, Technical PM, Growth PM, Platform PM — not only for "
        "deployment and AI-strategy roles, which the existing resume already wins."
    ),

    "career_narrative": (
        "A product manager who built a technical foundation first and then "
        "specialized in AI: Confluent (technical foundation, enterprise customers) -> "
        "Axial (autonomous customer-facing marketplace PM) -> JPMorgan Chase (applied "
        "and agentic AI). Never a technical consultant who drifted into "
        "implementation. Worth using often: it explains why she moves comfortably "
        "between users, business problems, data, AI systems and engineering."
    ),

    # -----------------------------------------------------------------------
    # Tenure. Never inflate to satisfy a job description.
    # -----------------------------------------------------------------------
    "experience_length": {
        "direct_pm": "four years of direct product management experience",
        "total_technical_and_product": (
            "five-plus years of technical and product experience when Confluent is "
            "relevant to the role"
        ),
        "approved_phrasing": (
            "Product Manager with four years of experience and an earlier technical "
            "consulting engineering foundation."
        ),
        "never_write": (
            "Do not hedge tenure ('approximately four years', '~4 years'): state it "
            "plainly or omit it. Do not write more than four years of PM experience, "
            "and do not stretch tenure to match a job description's stated minimum."
        ),
    },

    # -----------------------------------------------------------------------
    # HARD CONSTRAINTS — absolute dealbreakers only.
    #
    # Empty by design, not by omission. Nothing in Sofia's source material is
    # stated as absolute: location is explicitly "a factor to investigate and
    # weigh", not a refusal. An empty list means no single factor can force a
    # SKIP on its own, and every role is weighed holistically.
    #
    # Only add an entry here if Sofia states it as non-negotiable.
    # -----------------------------------------------------------------------
    "hard_constraints": [],

    # -----------------------------------------------------------------------
    # STRONG PREFERENCES — what she is actively looking for. Positive signals.
    # Several violations together can justify SKIP; one on its own cannot.
    # -----------------------------------------------------------------------
    "strong_preferences": [
        "Fast-moving environment with meaningful ownership",
        "Direct access to users",
        "Strong engineering partnership and the ability to ship and iterate",
        "Measurable product outcomes and technically substantive work",
        "AI-native or genuinely technical product problems",
        "Companies where product is central rather than a support function",
        "Roles where ambiguity is a feature rather than an organizational failure",
    ],

    # -----------------------------------------------------------------------
    # LOCATION — a factor to weigh, never an automatic SKIP.
    # -----------------------------------------------------------------------
    "location_policy": {
        "based_in": "New York, NY",
        "preferred": "New York",
        "also_attractive": "Remote",
        "relocation": (
            "Do NOT assume Sofia categorically refuses relocation. Treat a relocation "
            "requirement as a factor to investigate and weigh — note it, ask what would "
            "make it worth it, and let the rest of the opportunity carry the decision. "
            "A relocation requirement alone is not grounds for SKIP."
        ),
        "worth_investigating": [
            "Whether the company will consider remote or an NYC arrangement",
            "Whether relocation support is offered",
            "How much onsite presence is genuinely required",
        ],
    },

    # -----------------------------------------------------------------------
    # ROLE PREFERENCES — what she is and is not targeting.
    # -----------------------------------------------------------------------
    "role_preferences": {
        "primary_targets": [
            "Product Manager / Senior Product Manager — B2B SaaS, marketplace, growth, fintech, workflow",
            "AI Product Manager — applied, generative, agentic, evaluation",
            "Technical / Platform Product Manager — APIs, integrations, data, AI platform",
            "High-ownership startup product roles",
            "Deployment Strategist / Forward Deployed AI roles — still attractive; resumes for these use the deployment_strategist version, never the PM versions",
            "Product Operations roles — selectively, only when they include real product/AI ownership",
        ],
        "senior_roles": (
            "Senior PM roles are in scope, but be selective where a posting requires "
            "seven or more years of direct PM experience: she has four."
        ),
        "not_targeting": [
            "Pure project management",
            "Purely administrative product operations",
            "Low-ownership coordination roles",
            "Roles substantially below her level",
        ],
    },

    # -----------------------------------------------------------------------
    # DIFFERENTIATORS — why she is an unusual candidate rather than a good one.
    # Use these to decide what leads an application.
    # -----------------------------------------------------------------------
    "differentiators": [
        "Real infrastructure background: Kafka and event-streaming consulting for Fortune 500 banks and insurers, which very few PMs have",
        "Shipped customer-facing generative AI in a marketplace before most PMs had touched it, with guardrails and a quality fallback rather than a demo",
        "Has actually built LLM evaluation: rubrics, LLM-as-judge, hard-fail thresholds, and the harder upstream work of defining what correct means",
        "Replaced a failing legacy ML system with LLM + RAG and measured the result in operational hours, not model metrics",
        "Autonomous product ownership across a multi-sided marketplace — originated and pitched investments to the CEO, then grew supply 39% from strategic partners and helped lift pursuit-to-CIM conversion from 35% to 58%",
        "Product judgement with visible trade-offs: default-on automation with opt-out, API over CSV, responsive before native, a narrow AI MVP to isolate impact",
        "Ships AI agents by hand outside work, without a framework, including an eval harness",
        "Moves fluently between users, business problems, data, AI systems and engineers rather than specialising in one",
        "Trilingual, raised across New York and Tehran — use selectively, see personal_background_policy",
    ],

    # -----------------------------------------------------------------------
    # POTENTIAL CONCERNS — negative signals to weigh in a recommendation.
    # Distinct from strong_preferences: these are things to examine in a role,
    # not things she is seeking.
    # -----------------------------------------------------------------------
    "potential_concerns": [
        "Highly bureaucratic environments",
        "Roles where the PM has little or no user access",
        "Vague scope without real ownership",
        "Roles that are mostly project management",
        "Companies where 'AI' is superficial positioning rather than a real product capability",
        "Roles requiring the PM to substitute for an engineering team",
        "Compensation, seniority or ownership that appears materially below her experience",
    ],

    # -----------------------------------------------------------------------
    "career_goals": [
        "Grow into product leadership / Head of Product",
        "Eventually found a company",
        "Work closer to users",
        "Ship faster",
        "Own meaningful product outcomes",
        "Stay hands-on with AI rather than becoming purely programmatic or administrative",
    ],

    # -----------------------------------------------------------------------
    # WRITING VOICE — governs cover letters and any prose. Not the resume's
    # factual content, only its register.
    # -----------------------------------------------------------------------
    "writing_voice": {
        "should_feel": [
            "intelligent", "specific", "concise", "confident",
            "slightly unconventional", "human", "thoughtful", "evidence-driven",
            "capable of making a real observation about the company or industry",
        ],
        "banned_phrases": [
            "I am thrilled to apply",
            "I have always been passionate about",
            "I believe my skills make me an excellent fit",
            "I am excited to apply",
            "dynamic team",
            "innovative company",
            "leveraging synergies",
        ],
        "banned_habits": [
            "generic enthusiasm",
            "obvious AI phrasing",
            "unnecessary em dashes",
            "lists of adjectives",
            "corporate jargon",
            "repeating the job description back",
            "repeating the company's own About page back to them",
            "the generic three-paragraph cover-letter structure",
            "statements that could apply to a hundred other companies",
        ],
        "cover_letter_shape": (
            "Two to three strong paragraphs. It must contain: (1) one genuinely "
            "specific reason this company or problem is interesting, (2) one or two "
            "unusually relevant pieces of Sofia's experience, (3) a coherent reason "
            "her trajectory leads naturally to this role. It should read as though "
            "she had an actual reason to write to THIS company."
        ),
        "questions_to_answer_before_writing": [
            "What is genuinely unusual or interesting about this company?",
            "Why would someone with Sofia's exact trajectory care?",
            "Which one or two experiences create an unusually strong connection?",
            "Is there a more interesting opening than 'I am excited to apply'?",
        ],
        "opening_guidance": (
            "Good openings start from a product observation, an unusual connection "
            "between her experience and the company's problem, a tension in the "
            "industry, or why the problem itself is compelling. Never quirky for "
            "novelty. Specific over enthusiastic, evidence over adjectives, point of "
            "view over generic praise."
        ),
    },

    # How resumes are written and which evidence leads for which kind of role
    # now live in resume_versions.py (WRITING_RULES and VERSIONS). They used to
    # sit here, and two copies of the rules would drift apart.
    "resume_rules_location": "resume_versions.py — PLAYBOOK, shown to every writer as RESUME PLAYBOOK",

    "personal_background_policy": (
        "Personal background never appears in a resume by default. Use it only where "
        "it creates a genuinely relevant application narrative: international "
        "perspective, cross-cultural communication, global operations, heterogeneous "
        "users, founder-type applications, grit or unconventional-path questions, or "
        "'tell us something not on your resume'. See personal_background in the "
        "experience bank for what is available."
    ),

    "tailoring_rule": (
        "There is no single best resume. Each posting gets one of four versions — "
        "general_pm, ai_pm, technical_pm, deployment_strategist — chosen by the "
        "product mandate, and the versions differ in substance, not only in summary."
    ),
}
