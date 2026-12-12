---
title: "AI Weekly Reads - 2026-12-12"
aliases:
  - "AI Weekly Reads - 2026-12-12"
  - "AI Weekly Reads 2026-12-12"
created: "2026-12-12"
type: "weekly-book"
status: "ready"
language: "en"
---

# AI Weekly Reads

Week of 2026-12-12

[Download the latest EPUB for Kindle](latest.epub)

## Contents

1. [Latent Space / Podcast] 2026-12-10 - Inside Lovable: Engineering the $13B Vibe Coding Machine — A Latent Space × Syntax.fm Special
2. [No Priors / Podcast] 2026-12-10 - How Devin Hit $1.3B in 2 Years: Cognition CEO Scott Wu on Agentic AI
3. [The MAD Podcast with Matt Turck / Podcast] 2026-12-10 - Every Piece of Software Will Need to Be Rewritten | Matan Grinberg (Factory)
4. [AI & I by Every / Podcast] 2026-12-09 - Is AI a Bubble? A VC and a Hedge Fund CEO Weigh In
5. [Latent Space / Podcast] 2026-12-08 - ⚡️ The State of Agentic Commerce — Jan Čurn, CEO of Apify
6. [Latent Space / Podcast] 2026-12-07 - 🔬 Robotics for Personal Cell Therapy with batch size = 1 — Fred Parietti, Multiply Labs
7. [Latent Space / Podcast] 2026-12-06 - NeurIPS 2026 Preview: alphaXiv’s Top 100 Papers of 2026
8. [Lenny's Podcast / Podcast] 2026-12-06 - Inside tech’s fastest-growing role: Why everyone is hiring forward deployed engineers | Jack Gaul (Founding Deployed SWE @ Serval)

## Reading Notes

# Inside Lovable: Engineering the $13B Vibe Coding Machine — A Latent Space × Syntax.fm Special

- **Published:** 2026-12-10
- **Podcast:** [Latent Space](https://latent.space/p/lovable)
- **Speaker:** Fabian Haddin, CTO and co-founder, Lovable

## One-Sentence Takeaway
Lovable’s coding agents and integrated cloud/business infrastructure let non-technical users build, host, and monetize full-stack software at scale, turning "vibe coding" into a production-ready workflow.

## Short Summary
Lovable combines multi-agent coding, forking, and parallel exploration with a vertically integrated platform (compute, databases, payments, analytics) to let users—technical or not—build and operate entire businesses. The company emphasizes reliability through runtime optimizations, model routing, and rigorous evaluation, while expanding into business services like incorporation and banking to reduce friction further.

The conversation highlights Lovable’s technical depth (e.g., rewriting Vite in Rust for performance, dynamic model selection) and its ambition to replace traditional CMS, SaaS, and even legal/financial tooling with agent-driven automation.

## Main Ideas
- **Multi-agent orchestration**: Lovable runs hundreds of agents in parallel to explore solutions, merge results, and verify correctness via build/type errors, then scales to business-level validation (e.g., A/B testing, user metrics).
- **Vertical integration**: The platform bundles hosting, databases, payments, and analytics to eliminate the friction of stitching together disparate services, positioning itself as a one-stop "software factory."
- **Model routing and cost optimization**: A proprietary router directs simple tasks (e.g., button color changes) to smaller/fine-tuned models for speed and cost savings, while complex tasks use top-tier models, all under a token-based pricing scheme.
- **Design and anti-slop measures**: Lovable enforces opinionated defaults via curated eval sets and design systems to avoid the "generated slop" aesthetic, ensuring outputs look professionally designed even for non-technical users.
- **Infrastructure specialization**: Performance-critical tools (e.g., Vite) are forked and rewritten (e.g., in Rust) to optimize for Lovable’s scale, with changes open-sourced back to the community.

## Questions And Answers
**Q: How does Lovable handle the "all AI-generated sites look the same" problem?**
A: Lovable’s design team runs large-scale evals to set opinionated defaults, ensuring outputs avoid "purple slop" and resemble professional work unless users override them.

**Q: How do you prioritize model selection for cost vs. quality?**
A: A routing model assesses task complexity; simple requests go to smaller/fine-tuned models, while ambiguous or complex tasks default to the highest-quality model available.

**Q: What’s the next technical bottleneck after solving software generation?**
A: Real-world integrations like business incorporation, banking, and compliance—areas where code alone isn’t sufficient and human/agent collaboration is required.

## Notable Details
- Lovable reports $600M annualized revenue, $13B valuation, 70M+ projects built, and 1B+ monthly visits.
- Users can fork agents, computers, and previews to explore parallel solutions (e.g., 100 agents testing variations), then merge results.
- The company open-sourced *Orange Juice*, a Rust rewrite of Vite, optimized for Lovable’s workloads (e.g., reducing RAM usage at scale).
- Pricing shifted from per-message to output-token-based to accommodate model verbosity differences without margin erosion.
- 80% of Lovable users aim to monetize their projects, driving demand for business tooling (e.g., analytics, A/B testing, payments).
- Internal memo: "Kill CMS" argued that traditional CMSs are unnecessary when natural language + previews outperform schema-based editors.

## Actionable Takeaways
- Watch Lovable’s expansion into business services (incorporation, banking) as a signal of agent platforms moving beyond code into operational workflows.
- For agent systems, prioritize verifiable outputs (e.g., build errors) to enable parallel exploration; business-level validation remains harder.
- Optimize infrastructure for your specific scale (e.g., forking/open-sourcing tools like Vite) rather than relying on generic solutions.
- Use model routing to balance cost/quality, but anchor pricing in measurable units (e.g., output tokens) to avoid model-specific surprises.
- Evaluate agent outputs against "slop" risks by enforcing opinionated defaults and rigorous design evals.

## People, Companies, Tools, And Links Mentioned
- [Lovable](https://labo.dev)
- [Syntax.fm](https://syntax.fm/about)
- [AI Engineer CODE](https://latent.space/p/lovable)
- [DeepGram](https://dgram.com/contextiseverything)
- [Orange Juice (Rust rewrite of Vite)](https://github.com/lovableai/orange-juice)
- Estonia’s business incorporation API
- Vite
- Postgres
- Firebug (legacy Chrome extension)

## Reading Priority

High – Lovable’s scale, technical depth, and vertical integration make this a rare, concrete look at how coding agents are evolving into full-stack business platforms.

***

# How Devin Hit $1.3B in 2 Years: Cognition CEO Scott Wu on Agentic AI

- **Published:** 2026-12-10
- **Podcast:** [No Priors](https://traffic.megaphone.fm/PDP6562642866.mp3)
- **Speaker:** Scott Wu, Co-founder and CEO, Cognition

## One-Sentence Takeaway
Cognition’s Devin demonstrates that agentic AI can already deliver enterprise-scale productivity gains—like cutting Citibank’s outsourcing spend by 30%—while the broader shift to recursive self-improvement and intelligence saturation is poised to reshape knowledge work, cybersecurity, and strategic decision-making.

## Short Summary
Scott Wu argues that AI coding agents like Devin are not replacing software engineers but expanding what they can build, much like past tooling (cloud, Python) grew the profession from <1M to 35M engineers. Enterprises adopt Devin to accelerate in-house development and reduce vendor dependence, with Citibank reporting a 30% cut in outsourcing spend by bringing work back in-house.

Wu predicts a near-term “vuln-pocalypse” as AI lowers the barrier for attackers to nation-state-level capabilities, but believes defense can ultimately win if organizations deploy AI-driven security at scale. He also forecasts that recursive self-improvement (RSI) will accelerate AI progress, while intelligence saturation—where additional model capability yields diminishing returns for many tasks—will shift focus to change management and real-world adoption bottlenecks.

## Main Ideas
- **Agentic coding at scale**: Devin is deployed by enterprises (e.g., Citibank, US government) to reduce outsourcing and accelerate in-house development, with Citibank reporting a 30% reduction in outsourcing spend in 2026 by shifting work to internal teams augmented by Devin.
- **Model-agnostic approach**: Cognition integrates models from OpenAI, Anthropic, Google, and open-source providers, optimizing for task-specific tradeoffs (e.g., cost, speed, style) rather than relying on a single "smartest" model.
- **Cybersecurity arms race**: AI lowers the barrier for attackers to exploit vulnerabilities at scale, giving "every individual hacker nation-state capabilities from two years ago"; defense can win if organizations deploy AI-driven security (e.g., vulnerability scanning, remediation) as aggressively as attackers deploy offensive tools.
- **Recursive self-improvement (RSI)**: AI is increasingly contributing to its own development, from writing code to generating research hypotheses, which Wu expects to accelerate progress in AI and adjacent fields like robotics and biology.
- **Intelligence saturation**: Many tasks will soon hit a ceiling where additional model intelligence yields diminishing returns, shifting the bottleneck to change management, adoption, and real-world constraints (e.g., supply chains, regulation).

## Questions And Answers
- **Will AI kill software engineering jobs?**
  No—historically, tooling (e.g., Python, cloud) made engineering easier and expanded the profession from <1M to 35M engineers; Devin similarly enables more people to build more software, faster.

- **How is Citibank using Devin?**
  Citibank reduced outsourcing spend by 30% in 2026 by using Devin to bring development in-house, allowing internal teams to ship faster and handle more projects.

- **Is the "SaaS-pocalypse" overblown?**
  Yes—while AI reduces friction in switching software, complex systems (e.g., 20M engineering-hours of work) still justify SaaS, but competitive pressure and migration ease will increase.

- **Will AI break cybersecurity?**
  Short-term risk is high: AI enables attackers to find and exploit vulnerabilities at scale, but long-term, AI-driven defense (e.g., formal verification, automated remediation) can dominate if adopted rapidly.

## Notable Details
- Cognition reports revenue growth from $0 to $1.3B run rate in under 2 years (first dollar: Sept 2024; $1B: Sept 2026).
- Citibank’s CEO Jane Fraser cited a 30% reduction in outsourcing spend in 2026 due to Devin-enabled in-house development.
- Wu claims "every individual hacker now has nation-state attack capabilities from two years ago" due to AI-driven vulnerability exploitation.
- Devin evolved from a cloud-based agent for background tasks (e.g., version upgrades) to handling "everything" in the last 3–6 months.
- Wu predicts AI labs could become the most valuable companies in the world by 2027, potentially exceeding $10T in value.
- In poker, AI bots beat top humans by margins far larger than expected (e.g., 17 big blinds/100 hands in heads-up hold’em), suggesting humans underestimate the depth of intelligence gaps.

## Actionable Takeaways
- **Enterprise adoption**: Evaluate coding agents like Devin for in-house development to reduce outsourcing and accelerate delivery, especially for tasks with clear verification (e.g., tests, version control).
- **Security posture**: Prioritize AI-driven vulnerability scanning and remediation to counter the rising threat of AI-powered attacks; assume attackers are already using these tools.
- **Model selection**: Optimize for task-specific tradeoffs (cost, speed, style) rather than defaulting to the "smartest" model; model-agnostic approaches can yield better outcomes.
- **Intelligence saturation**: Focus on adoption and change management—many organizations are likely using AI for <10% of possible use cases, and the bottleneck is no longer just model capability.
- **Watch RSI**: Track progress in recursive self-improvement, as it may accelerate AI capabilities in research, robotics, and biology faster than expected.

## People, Companies, Tools, And Links Mentioned
- [Cognition](https://cognition.ai)
- [Devin](https://cognition.ai)
- Citibank
- Jane Fraser (CEO, Citibank)
- Alex Stamos (Security Advisor, Cognition)
- OpenAI
- Anthropic
- Google
- Harvey
- Base10
- Decagon
- US Government
- Noam Brown (OpenAI)
- [No Priors Podcast](https://no-priors.com)
- Twitter: [@NoPriorsPod](https://twitter.com/NoPriorsPod), [@Saranormous](https://twitter.com/Saranormous), [@EladGil](https://twitter.com/EladGil), [@ScottWu46](https://twitter.com/ScottWu46), [@cognition](https://twitter.com/cognition)

## Reading Priority

High – A rare, concrete look at how agentic AI is already delivering enterprise-scale value (e.g., Citibank’s 30% outsourcing cut) and reshaping cybersecurity, with actionable insights for adoption and strategy.

***

# Every Piece of Software Will Need to Be Rewritten | Matan Grinberg (Factory)

- **Published:** 2026-12-10
- **Podcast:** [The MAD Podcast with Matt Turck](https://podcasters.spotify.com/pod/show/firstmark/episodes/Every-Piece-of-Software-Will-Need-to-Be-Rewritten--Matan-Grinberg-Factory-e3tuaht)
- **Speaker:** Matan Grinberg, Co-founder and CEO, Factory

## One-Sentence Takeaway
Software will need continuous rewriting as frontier models expose new vulnerabilities, requiring enterprises to adopt model-agnostic software factories that automate security remediation, migrations, and development workflows at scale.

## Short Summary

The discovery that AI advances may break current encryption standards (e.g., RSA, Diffie-Hellman) signals a broader shift: software must be rewritten repeatedly as models improve and uncover new vulnerabilities. Matan Grinberg argues that static codebases are unsustainable, and enterprises must transition to "software factories"—automated, model-agnostic systems that orchestrate agents to handle tasks like post-quantum migration, legacy modernization, and product development.

The bottleneck isn’t coding but institutional knowledge: factories codify constraints, security, and workflows into deterministic validators (linters, tests, CI) to offload context from agents. Open models already account for over 50% of tokens at many Factory customers, driven by cost, control, and resilience (e.g., avoiding frontier model denials during cyber incidents). Yet, enterprises split on token spend trajectories—some embrace exponential growth, while others cap budgets, risking competitive lag.

## Main Ideas
- **Continuous rewriting as a necessity**: Frontier models will repeatedly expose vulnerabilities in existing software, forcing cycles of rewrites—first for post-quantum cryptography, then for other model-driven risks. Enterprises must reduce software cycle times from months to days to stay secure.
- **Software factories > IDEs or teammates**: Factories decouple workflows from org charts, allowing first-principles optimization of information flow, permissions, and validation. This avoids the "teammate paradigm" trap of mirroring human hierarchies, which limits scalability.
- **Institutional knowledge as the bottleneck**: The hard part of software isn’t writing code but encoding tribal knowledge (regulatory rules, design systems, security constraints) into deterministic checks. Factories turn this knowledge into reusable, agent-accessible artifacts (e.g., linters, MCP tools).
- **Model-agnostic harnesses outperform specialized ones**: Supporting diverse models (OpenAI, Anthropic, open-source) forces harnesses to generalize, improving performance across all models—akin to how models trained on broad data outperform those fine-tuned on narrow datasets.
- **Open models gain share for cost, control, and resilience**: Enterprises use open models for non-frontier tasks, cost savings, and to avoid dependency on frontier providers that may block requests (e.g., during cyber incidents). Token share for open models exceeds 50% at many Factory customers, though dollar share lags due to lower prices.

## Questions And Answers
**Q: How urgent is the post-quantum migration?**
A: Companies should act within months, not weeks, but the bigger lesson is to permanently accelerate software update cycles. Critical infrastructure may need phased model releases to allow red-teaming before public deployment.

**Q: Why are agents better than humans for tasks like cryptographic migration?**
A: Migration involves formulaic but repetitive work (e.g., replacing RSA/Diffie-Hellman instances across a codebase). Agents scan, triage, and implement changes at scale, handling nuances in interfaces faster than humans. Factory’s open-source *Migrate Post Quantum* skill automates this end-to-end, including PR submissions.

**Q: What’s the biggest barrier to enterprise AI ROI today?**
A: The architecture of context and information—not model capability. Factories must codify tribal knowledge into deterministic validators (tests, linters) to reduce agent context load and human review bottlenecks.

**Q: Will model providers absorb harnesses?**
A: Not inevitably. Harnesses can stay relevant by expanding faster than models (e.g., via model-agnostic orchestration, dynamic routing) and by leveraging enterprise demand for optionality. Model providers would need a overwhelming performance lead to avoid commoditization.

## Notable Details
- Factory shipped an open-source *Migrate Post Quantum* skill within 24 hours of the U.S. government’s post-quantum advisory, enabling agents to scan codebases, identify vulnerable cryptographic methods, and submit remediation PRs.
- At many Factory customers, open models now carry **over 50% of tokens** (though dollar share is lower due to pricing). Grinberg previously predicted 90% open-model token share within 12 months; progress is tracking toward this but not yet achieved.
- **70% of Factory’s own codebase** in some parts is written by Factory’s agents, according to Grinberg.
- A Harvard study cited in the conversation found AI agents increased pull requests by 36% but finished work by only 14%, with review time rising 56%—highlighting the need to address bottlenecks beyond code generation.
- Factory’s model router dynamically routes tasks to optimal models based on language, context, and codebase size, achieving **10x cost efficiency** for some customers versus competitors, according to Grinberg.
- Missions (long-running agent tasks) and Workstreams (continuous or lump-sum workflows) enable agents to work coherently for weeks, with orchestration to avoid conflicts (e.g., overlapping code changes).

## Actionable Takeaways
- **Audit cryptographic dependencies**: Prioritize post-quantum migration for RSA/Diffie-Hellman usage, using automated tools like Factory’s *Migrate Post Quantum* skill to accelerate remediation.
- **Codify tribal knowledge**: Convert institutional constraints (security, compliance, design systems) into deterministic validators (linters, CI checks) to reduce agent context load and human review overhead.
- **Adopt model-agnostic harnesses**: Avoid vendor lock-in by designing workflows that route tasks dynamically across models, balancing cost, capability, and resilience.
- **Start with high-ROI use cases**: Enterprises should begin with cybersecurity remediation, legacy modernization (e.g., COBOL to Java), or product lifecycle automation to demonstrate value and drive adoption.
- **Watch token spend trajectories**: Monitor whether your organization’s AI budget follows an exponential (frontier-focused) or S-curve (cost-constrained) path, as this may signal competitive risk.

## People, Companies, Tools, And Links Mentioned
- [Factory](https://factory.ai)
- [Droid (Factory’s coding agent)](https://factory.ai)
- [Migrate Post Quantum (Factory’s open-source skill)](https://github.com/factoryai)
- Anthropic
- OpenAI
- Google (Neon model)
- AWS (Ergo model)
- Thinking Machines
- Neumotron
- Kimi 3
- Cognition
- Cursor
- Cloud Code
- Fable
- MCP (Model Context Protocol)
- Figma
- WhatsApp
- Signal
- Jira
- Linear
- Slack
- Teams
- DataDog
- [U.S. Government post-quantum advisory](https://www.nist.gov)
- [Jack Dorsey’s blog post on organizational structure](https://blueskyweb.xyz)

## Reading Priority

High – The conversation offers a rare, concrete look at how enterprises are operationalizing AI agents for security and development, with actionable insights on software factories, model-agnostic harnesses, and the rising dominance of open models.

***

# Is AI a Bubble? A VC and a Hedge Fund CEO Weigh In

- **Published:** 2026-12-09
- **Podcast:** [AI & I by Every](https://episode.flightcast.com/01M9B9FC696D85JJPWTMWJDJBH.mp3)

## One-Sentence Takeaway
AI’s economic impact will be uneven and path-dependent, with near-term returns concentrated in compute and infrastructure while broader diffusion hinges on solving real-world integration and adoption bottlenecks.

## Short Summary
The conversation centers on whether AI’s rapid scaling and lofty valuations are justified, contrasting venture capital’s long-term bets with public markets’ demand for near-term fundamentals. Will England (Walleye Capital) argues that AI’s advances in closed systems like math and coding do not automatically translate to open, physical-world problems, warning of uneven progress and overhyped timelines. Lauren Reeder (Sequoia) highlights early-stage opportunities in AI infrastructure and robotics, emphasizing founder depth and market pull as key signals. Both agree that returns are currently concentrated in hardware and compute, with broader diffusion dependent on solving adoption, scalability, and economic viability.

## Main Ideas
- AI’s progress in deterministic domains (e.g., coding, math) does not guarantee success in open, stochastic systems (e.g., biology, physical robotics, markets), where real-world constraints and feedback loops complicate outcomes.
- Near-term AI returns are disproportionately accruing to compute providers and hardware makers (e.g., data centers, GPUs), while broader economic benefits remain uncertain and unevenly distributed.
- Early-stage investing in AI prioritizes founders with deep, lived experience in a problem space (e.g., chip stacks, robotics control systems) and unique insights into emerging gaps, such as purpose-built inference infrastructure for agents.
- Adoption in enterprise and consumer markets depends on solving workflow-specific problems (e.g., security, IP concerns) and achieving the right form factor, not just technological capability.
- The AI build-out (projected at 3.5% of GDP over five years) may face a demand-supply mismatch if VC-backed startups fail to sustain usage, though corporate adoption could offset some volatility.

## Questions And Answers
**Q: Where will the returns on AI’s massive build-out (3.5% of GDP) come from?**
A: Returns are currently concentrated in compute and hardware (e.g., data centers, GPUs), but broader diffusion requires solving real-world integration, scalability, and economic viability—outcomes that are not guaranteed.

**Q: How do you evaluate terminal value in AI investing?**
A: Public markets (England) focus on tangible, asset-based businesses with clear fundamentals, while early-stage VC (Reeder) bets on founder quality, market pull, and long-term execution in growing markets.

**Q: What’s missing for broader AI diffusion beyond frontier labs?**
A: Companies building customer-specific solutions (e.g., Harvey, Pace) that tailor models to niche workflows and verticals, bridging the gap between raw capability and practical adoption.

## Notable Details
- Walleye Capital projects **3.5% of GDP** will be spent on AI build-out over the next five years, exceeding historical spending on highways, electricity, and canals combined.
- England describes current compute demand as driven by a **"WeWork model"**: VC-backed startups rent liquid-cooled GPU space at high markups, while corporate adoption lags due to security and IP concerns.
- Reeder cites **Sale Research** (inference infrastructure for agents) as an example of a founder with deep domain expertise (chip stacks, NVIDIA, Together AI) addressing a niche gap in the market.
- Robotics progress: A startup reduced robotic arm setup time from **6 months to 2 weeks** using models to automate control system parameterization, but scaling remains constrained by physical and economic bottlenecks.
- England skepticism: **"Flying cars are physically possible but not economically or legally viable yet"**—highlighting the gap between technical feasibility and real-world deployment.
- Compute supply: England expects constraints through **2028**, with new capacity already in progress, but demand from non-VC sources (e.g., corporates) remains uncertain.

## Actionable Takeaways
- Watch for **infrastructure and compute providers** as near-term beneficiaries, but scrutinize their long-term moats beyond hardware arbitrage.
- In early-stage investing, prioritize founders with **deep, hands-on experience** in their problem domain and a clear "customer pull" dynamic.
- Assess AI adoption in **enterprise and physical-world use cases** (e.g., robotics, healthcare) for realistic timelines and economic viability, not just technical feasibility.
- Monitor **corporate AI spend** (vs. VC-backed demand) as a signal of sustainable growth in compute and tooling.
- Avoid assuming **exponential progress** in open systems (e.g., biology, markets) without addressing real-world constraints (e.g., liability, manufacturing, regulation).

## People, Companies, Tools, And Links Mentioned
- [Sequoia Capital](https://www.sequoiacap.com)
- [Walleye Capital](https://www.walleyecapital.com)
- [Anthropic](https://www.anthropic.com)
- [Sale Research](https://www.saleresearch.com)
- [Harvey](https://www.harvey.ai)
- [Pace](https://www.pace.com)
- [Serval](https://www.serval.ai)
- [Profound](https://www.profound.com)
- [Instinct](https://www.instinct.ai)
- [Together AI](https://www.together.ai)
- [DeepMind](https://deepmind.com)
- [SpaceX](https://www.spacex.com)
- [Thesis: 2027](https://every.to/youtube-every-offer?utm_source=youtube&utm_campaign=thesis2027&utm_content=thesistalkisitpricedin)
- [Every](https://every.to)

## Reading Priority

Medium – A nuanced debate on AI’s economic realities, with concrete examples and cautious optimism about diffusion beyond early adopters.

***

# ⚡️ The State of Agentic Commerce — Jan Čurn, CEO of Apify

- **Published:** 2026-12-08
- **Podcast:** [Latent Space](https://latent.space/p/apify)

## One-Sentence Takeaway
Agentic commerce will likely begin with agents autonomously purchasing API calls and tools rather than physical goods, requiring new payment rails and economic autonomy for agents to scale.

## Short Summary
Apify operates a two-sided marketplace of 100,000+ tools (primarily web scrapers and automation workflows) built by 5,000+ developers and used by ~100,000 customers, growing to ~$100M ARR. The company argues that agentic commerce will first emerge in API/tool purchases, not physical goods, and is preparing for this shift by supporting emerging payment protocols like MPP.

The conversation highlights the challenges of scaling a two-sided marketplace, the strategic value of being the "one API key to unlock all others," and the growing importance of distribution as software creation costs approach zero. Security and agent infrastructure (e.g., MCP integrations) are also top concerns.

## Main Ideas
- Agentic commerce will likely start with agents buying API calls and digital tools rather than physical products, as this is a natural first step toward economic autonomy.
- Apify’s marketplace model (100,000+ tools, 5,000+ creators) demonstrates that distribution—not just creation—is the bottleneck as AI lowers software development costs.
- The company is positioning itself as the "OpenRouter for tools," aiming to be the default integration layer for agents to access a vast library of services via a single API key.
- Current agentic payment protocols (e.g., X402, MPP) have negligible volume (~$1.5M/month globally for X402, ~$1.5K for MPP), but Apify is early adopter to avoid future billing system overhauls.
- Security is a growing concern: Apify recently faced an incident (under investigation) and believes systems are increasingly difficult to protect as attack surfaces expand.

## Questions And Answers
**Q: Why focus on agentic commerce when volume is still low?**
A: Apify views it as a strategic bet—preparing now avoids scrambling later. Their variable billing model (e.g., pay-per-event or compute) requires early adaptation to agent payment standards.

**Q: What’s the biggest challenge in scaling Apify’s marketplace?**
A: Demand is the current constraint. Supply (creators) grows easily when demand exists, but attracting users is harder. Apify is investing in marketing and integrations (e.g., Laravel, MCP) to expand adoption.

**Q: Why not expand into LLM routing (like OpenRouter)?**
A: Focus and the innovator’s dilemma: Apify’s core business (tools, not inference) is already complex. Spinning off a new team for LLM routing would divert resources from their network-effect advantage in tools.

## Notable Details
- Apify pays ~$2M/month to creators (4x YoY growth), with some creators earning primary income from the platform.
- The marketplace includes long-tail tools (e.g., niche Asian data sources) that serve small but profitable customer segments.
- Apify’s ARR is ~$80M, growing 3x YoY, with 100,000+ customers and 100,000+ tools ("actors").
- Most users interact with Apify only once (to get an API key), then integrate it into agents/workflows without returning to the UI.
- Apify built its own billing system (now handling 10,000+ invoices/day) after outgrowing early providers like Braintree and Stripe Billing.
- Recent security incident involved a breach via an employee’s computer; Apify is reworking infrastructure to prevent recurrence.

## Actionable Takeaways
- Watch for agentic payment protocols (e.g., MPP, X402) gaining traction—early adoption could be a moat for tool marketplaces.
- Distribution is becoming the critical bottleneck as AI reduces software creation costs; platforms like Apify solve this for creators.
- If building agent workflows, prioritize integrations with tool marketplaces (e.g., Apify) to access a broad library via a single API key.
- Security audits and SOC 2 certification are table stakes, but expect breaches to rise as attack surfaces grow; plan for rapid response and transparency.

## People, Companies, Tools, And Links Mentioned
- [Apify](https://apify.com)
- [Stripe](https://stripe.com)
- [OpenRouter](https://openrouter.ai)
- [MCP (Model Context Protocol)](https://modelcontextprotocol.io)
- [MPP (MicroPayment Protocol)](https://mpp protocol)
- [X402](https://x402.com)
- [Sequoia Capital](https://www.sequoiacap.com)
- Alfred Lin (Sequoia)
- [Airbyte](https://airbyte.com)
- [Temporal](https://temporal.io)
- [Laravel](https://laravel.com)
- [Notion](https://notion.so)
- [Fireworks AI](https://fireworks.ai)
- [Jira by Atlassian](https://jira.dev)

## Reading Priority

Medium – A concrete look at how agentic commerce may emerge first in digital tooling, with insights from a fast-growing marketplace at the center of this shift.

***

# 🔬 Robotics for Personal Cell Therapy with batch size = 1 — Fred Parietti, Multiply Labs

- **Published:** 2026-12-07
- **Podcast:** [Latent Space](https://latent.space/p/multiply)
- **Speaker:** Fred Parietti, Co-founder and CEO, Multiply Labs

## One-Sentence Takeaway
Personalized cell therapies require sterile, high-precision robotic automation to achieve mass-production economics at batch size = 1, with learning-from-video demonstration now enabling rapid task replication.

## Short Summary
Multiply Labs builds robotic systems for GMP-compliant manufacturing of advanced biological therapies (e.g., CAR-T, gene therapies), where sterility, reproducibility, and regulatory constraints demand purpose-built hardware and software. Unlike lab automation, manufacturing requires closed, contamination-proof processes—making human involvement a liability and robots a necessity.

The company leverages learning-from-video demonstration (now requiring only 1–10 examples per task) to replicate complex manual steps without altering biology, while parallelizing workflows to scale personalized therapies. Humanoids on wheels handle loading/unloading, but core processes rely on high-precision robotic arms in sealed, electropolished stainless-steel environments.

## Main Ideas
- **Sterility as a constraint**: GMP-compliant manufacturing demands closed, contamination-proof processes—unlike lab automation, where cross-contamination is acceptable. Humans in clean rooms are the biggest contamination risk, making full automation ideal.
- **Learning from video > teleoperation**: Video demonstration (now requiring only 1–10 examples per task) is the dominant approach for teaching robots, as it scales better than teleoperation (expensive, data-poor) and avoids disturbing experts.
- **Parallelism over speed**: Biology’s rigidity (fixed processes, no arbitrary changes) allows scaling via parallelism (e.g., 100+ incubators running identical workflows) rather than accelerating individual steps.
- **Purpose-built vs. general-purpose robots**: Core manufacturing uses high-precision, fixed robotic arms, while loading/unloading leverages wheeled humanoids for flexibility—avoiding the inefficiency of full humanoid deployment.
- **Geopolitical supply chain hurdles**: US lacks hardware manufacturing ecosystems; Europe (Italy, Germany) and allied nations are viable alternatives to China for robotics production.

## Questions And Answers
**Q: Why not redesign lab processes for easier automation?**
A: Biology is unpredictable—even minor changes (e.g., reagent swaps, container types) can kill cells or invalidate regulatory approval. Multiply’s motto: *"Never mess with biology."*

**Q: How do you handle contamination or failures?**
A: Closed processes isolate each patient’s batch; robots detect leaks via camera monitoring and eject failed batches. Rare spills are sterilized with vaporized hydrogen peroxide (validated for FDA compliance).

**Q: What’s the business model?**
A: Fee-per-batch aligns costs with usage, letting Multiply participate in therapy value without owning drugs or taking regulatory risk.

**Q: Where do humanoids fit?**
A: Wheeled, legless humanoids (e.g., from Almond Robotics) load/unload robots outside clean rooms—flexible for varied facility layouts, but purpose-built arms dominate inside.

## Notable Details
- CAR-T therapy involves ~5,000–6,000 tasks over 2 weeks; a single contamination event ruins the entire batch.
- Current CAR-T manufacturing costs: $100K–$300K per patient (therapy price: $400K–$500K).
- Multiply’s robots use electropolished stainless steel, sealed clean rooms, and redundant sensors to meet FDA sterility standards.
- Video-based imitation learning now requires only 1–10 demonstrations (down from 100–1,000), enabled by recent algorithmic advances.
- Humanoid design preferences: no legs (costly, risky), two arms with pinch grippers (sufficient for 90% of tasks), and swappable articulated hands for rare dexterous needs.
- Supply chain: Relies on European (e.g., Formula One suppliers) and US (e.g., Almond Robotics) manufacturers to avoid geopolitical bans.

## Actionable Takeaways
- For personalized therapies, prioritize **parallelism** and **sterility** over process speed—biology’s constraints make reproducibility non-negotiable.
- Adopt **video-based demonstration** for robot training where possible; teleoperation is costly and scales poorly.
- Evaluate **purpose-built robots** for core tasks and **humanoids** for flexible logistics (e.g., loading/unloading).
- Audit supply chains for **geopolitical resilience**—US hardware manufacturing remains nascent, while Europe offers existing ecosystems.
- Watch for **auto-cleaning** advancements (e.g., vapor sterilization) to reduce human intervention in clean rooms.

## People, Companies, Tools, And Links Mentioned
- [Multiply Labs](https://www.multiplylabs.com)
- Fred Parietti
- [Almond Robotics](https://www.almondrobotics.com)
- Unitree (robotics manufacturer)
- AstraZeneca (partner)
- Tesla Optimus
- NVIDIA (partner)
- FDA (regulatory body)
- CAR-T (Chimeric Antigen Receptor T-cell therapy)
- GMP (Good Manufacturing Practices)

## Reading Priority

High – This conversation reveals a rare, concrete intersection of robotics, AI, and biomanufacturing, with actionable insights on scaling personalized therapies and the practical limits of automation in regulated environments.

***

# NeurIPS 2026 Preview: alphaXiv’s Top 100 Papers of 2026

- **Published:** 2026-12-06
- **Podcast:** [Latent Space](https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/neurips_2026_preview_alphaxiv_s_top_100_papers_of_2026)
- **Speakers:** Rayhan: Co-founder, alphaXiv; Lino: CTO/Engineering, alphaXiv; Daniel: Co-founder, alphaXiv

## One-Sentence Takeaway
The AI research landscape in 2026 is defined by a shift toward cost-effective, architecture-driven, and post-training innovations—such as recursive agents, self-distillation, and custom inference kernels—while pre-training regains momentum as a key lever for performance gains.

***

## Short Summary

The most consequential trends in AI research this year center on practical, compute-efficient advances: recursive and multi-agent systems (e.g., RLM harnesses), post-training techniques like self-distillation and fine-tuning with sampling, and inference optimizations (e.g., diffusion-based speculative decoding, Hawkeye’s kernel generation). Pre-training is resurging as a focus, with labs reporting renewed perplexity improvements after a period of stagnation.

Architecture innovation—loop transformers, DeepSeek’s V4.1, and Mamba 3—demonstrates that model design remains a high-impact lever, particularly for reasoning and memory efficiency. Meanwhile, interpretability work grapples with reproducibility, as papers like *Dead Salmon* expose pitfalls in sparse autoencoder analyses.

***

## Main Ideas

- **Post-training is the new frontier for accessible research**: Self-distillation, on-policy distillation, and fine-tuning with sampling offer compute-efficient ways to improve models without massive pre-training budgets, though they face tradeoffs like catastrophic forgetting or biased teacher signals.
- **Recursive and multi-agent systems are maturing**: The RLM (Recursive Language Model) harness reframes context as an external variable, enabling nested agent decomposition and scaling test-time compute—already influencing commercial systems like Prime Agent and Cloud Code.
- **Pre-training is back**: After a lull, labs report renewed gains in base model perplexity (e.g., OpenAI’s published graph), signaling a shift away from the "pre-training gains are exhausted" narrative of 2024–2025.
- **Inference and systems work is becoming democratized**: Models can now write high-performance custom kernels (e.g., Hawkeye), and diffusion-based speculative decoding (D-Flash, D-Spark) improves latency without sacrificing quality, lowering the barrier for engineers to optimize inference stacks.
- **Architecture matters more than ever**: Loop transformers, DeepSeek’s V4.1 (with causal encoder-decoder and KV cache compression), and Mamba 3 show that tailored architectures can outperform brute-force scaling for specific tasks like reasoning or long-context inference.

***
## Questions And Answers

**Q: Why are self-distillation papers controversial?**
A: Early hype framed them as a silver bullet for continual learning, but follow-up work (e.g., *The Limits of On-Policy Self-Distillation*) shows tradeoffs: models either forget prior tasks or fail to generalize beyond biased teacher data. The techniques remain valuable for niche, compute-efficient improvements.

**Q: How are models changing inference engineering?**
A: Frontier models can now generate performant custom kernels (e.g., Hawkeye) and optimize inference stacks (e.g., OpenAI’s 80% price cut for o5.6, attributed to model-written inference improvements). Diffusion models are also being repurposed as drafters in speculative decoding.

**Q: What’s driving the resurgence of pre-training?**
A: After a period of diminishing returns, new architectural and data strategies (e.g., DeepSeek’s V4.1, Xiaomi’s Mimo 2.6) have unlocked further perplexity reductions, as evidenced by OpenAI’s internal metrics and industry chatter.

**Q: Are multi-agent systems scaling meaningfully?**
A: Research is shifting from single-agent harnesses (e.g., RLM) to swarms of hundreds or thousands of agents, with open questions about scaling laws, alignment, and real-world applicability (e.g., OpenAI’s Navier-Stokes solution using 1,000 agents).

***
## Notable Details

- alphaXiv’s Top 100 list combines readership metrics, researcher input, and NeurIPS highlights, filtering ~40,000 arXiv submissions/month.
- **Hawkeye**: Frontier models can write state-of-the-art custom kernels for diverse hardware after context learning from examples, a capability that emerged only in 2026.
- **D-Flash/D-Spark**: Use diffusion models as drafters in speculative decoding, dynamically optimizing for multi-request serving scenarios.
- **DeepSeek V4.1**: Introduced a causal encoder-decoder architecture, aggressive KV cache compression, and n-gram attention, diverging sharply from V4. According to the guest, the architecture change was so significant that some called it "DC V5."
- **Xiaomi Mimo 2.6**: Demonstrated multi-post teacher distillation for continual learning, with a 5-day, 3.5M-token RL run and live updates on training fixes.
- **Dead Salmon**: Showed that sparse autoencoders can produce "interpretability" signals in randomly initialized models, paralleling the dead salmon fMRI meme and casting doubt on some interpretability claims.

***
## Actionable Takeaways

- **Explore post-training for quick wins**: Fine-tuning with sampling or self-distillation can yield meaningful improvements with modest compute, but validate for catastrophic forgetting and generalization.
- **Watch for architecture-driven gains**: Loop transformers and other non-standard designs (e.g., Mamba 3, Gated DeltaNet) may offer efficiency or reasoning benefits over brute-force scaling.
- **Leverage models for inference optimization**: Use frontier models to generate custom kernels (Hawkeye) or speculative decoding drafts (D-Flash) to reduce latency/cost.
- **Monitor pre-training’s comeback**: If OpenAI’s perplexity trends hold, expect a wave of new pre-training techniques and data strategies in 2027.
- **Treat interpretability claims skeptically**: Replicate results (e.g., *Dead Salmon*’s critique of sparse autoencoders) before adopting new methods.

***
## People, Companies, Tools, And Links Mentioned
- [alphaXiv](https://lspace.beehiiv.com/podcast/s/latent_space_the_ai_engineer_podcast/neurips_2026_preview_alphaxiv_s_top_100_papers_of_2026)
- OpenAI
- DeepSeek
- Xiaomi (Mimo 2.6)
- Prime Intellect (Prime Agent)
- Cloud Code
- Anthropic
- Cognition
- Harvey
- Base 10
- NVIDIA
- AMD
- Google (TPUs)
- VLLM
- SGLang
- D-Flash
- D-Spark
- Hawkeye
- Loop Transformers
- Mamba 3
- Gated DeltaNet
- Dead Salmon (paper)
- RLM (Recursive Language Model)
- OS World (eval)
- Agent’s Last Exam (eval)
- RKGI (eval)
- TB and TB Science (evals)
- CL Bench
- Poolside (open model)
- Nemotron (open model)
- Grokbot
- Dot (Anthropic)
- 3Blue1Brown
- Karpathy
- Jan LeCun
- Jan Stoica
- Yann LeCun
- Alex Zhang
- Demis Hassabis
- Sebastian Roschka
- Swix
- Ashilang
- Fialem
- Tridau
- [NeurIPS 2025 alphaXiv interview](https://www.youtube.com/watch?v=T0mZJjl_dsA)
- [OpenAI o5.6 price cut announcement](https://openai.com)
- [Hugging Face](https://huggingface.co)
- [Local Llama](https://github.com/jmorganca/ollama)

***
## Reading Priority

Medium – A dense but practical overview of 2026’s most impactful AI research trends, with concrete examples and actionable insights for engineers and founders.

***

# Inside tech’s fastest-growing role: Why everyone is hiring forward deployed engineers | Jack Gaul (Founding Deployed SWE @ Serval)

- **Published:** 2026-12-06
- **Podcast:** [Lenny's Podcast](https://www.lennysnewsletter.com/p/inside-techs-fastest-growing-role)

## One-Sentence Takeaway
Forward deployed engineers (FDEs) shorten the feedback loop between customers and product development, enabling faster, more accurate iterations—especially critical in AI-driven markets where speed and precision determine competitive advantage.

## Short Summary
Forward deployed engineering (FDE) is surging (400% YoY growth in job postings) because it collapses the traditional chain of customer requests → sales → product → engineering, replacing it with engineers embedded directly with customers. This model thrives in high-ACV, complex enterprise environments (e.g., Serval’s $3B AI-native ServiceNow challenger) where rapid, customer-informed iteration is essential. The role demands a rare blend of engineering skill, product sense, and communication—bridging gaps that legacy org structures (e.g., PMs as intermediaries) struggle to fill.

Serval’s approach—no central PMs, deployment teams under engineering, and AI agents (like Catalyst) accelerating prototyping—shows how FDEs can co-design products with customers while avoiding feature bloat through high talent bars, distributed ownership, and rigorous prioritization.

## Main Ideas
- **FDEs eliminate the "telephone game" of customer feedback**: Traditional chains (AE → SE → PM → Engineer) distort or drop critical requests; FDEs own the full loop from discovery to deployment, reducing drift and missed opportunities.
- **AI accelerates the need for FDEs**: The gap between cutting-edge tech (e.g., LLMs, coding agents) and legacy enterprise tools is historically wide, requiring on-the-ground engineers to bridge it—especially for AI-native products where workflows must be reimagined, not just ported.
- **The role demands a "45-degree" skill mix**: FDEs must excel at **communication**, **product sense**, and **engineering** (e.g., understanding data models to reframe customer requests into generalizable solutions). Serval splits this into *Deployment Strategists* (product/relationship-focused) and *Deployed SWEs* (technical builders).
- **No PMs ≠ No product discipline**: Serval replaces centralized PMs with distributed ownership: DSs and D-SWEs collaborate with core engineering pods, using high talent density and rapid prototyping (via AI agents like Catalyst) to validate ideas before full builds.
- **Speed enables co-design with customers**: FDEs can prototype features *during* customer calls (e.g., spinning up a working demo in hours), making customers feel heard and turning them into active collaborators—critical for adoption in competitive markets.

## Questions And Answers
**Q: How do FDEs avoid building everything customers ask for?**
A: By combining deep product knowledge (e.g., data models) with communication skills to reframe requests into generalizable solutions, and using a tiered review process (DS → D-SWE → pod leads) to assess impact and feasibility. High talent bars and rapid prototyping (via AI) help validate ideas before full investment.

**Q: What types of companies benefit most from FDEs?**
A: High-ACV, complex enterprise SaaS (e.g., ServiceNow competitors) where customization and speed are decisive. Serval’s model scales from mid-market (DSs handling 30+ pilots) to strategic accounts (1:1 FDE embeds). AI-native products especially need FDEs to guide customers through workflow reinvention.

**Q: Are PMs obsolete?**
A: No. Traditional PMs still add value, but FDEs (or "Deployment Strategists") evolve the role by increasing direct customer exposure. PMs may transition into FDE orgs for higher impact, while engineering-heavy teams (e.g., Serval’s pods) absorb product thinking.

## Notable Details
- Serval’s **Catalyst** (internal coding agent) lets FDEs prototype features in real-time during customer calls, often delivering working demos within days.
- **Pilot programs** (4-week hackathons) are Serval’s primary proof mechanism for enterprise prospects, with FDEs leading the technical validation.
- **Talent density is non-negotiable**: Serval’s deployment team (~40 people in a 200-person company) requires engineers with strong systems thinking to distribute product decisions safely.
- **Hardware engineering** is the fastest-growing role *outside* software, per Serval’s data—highlighting broader shifts in tech hiring.
- **Pod structure**: Core engineering teams own product areas (e.g., ticketing), while FDEs overlay across customers, ensuring alignment without centralized PMs.

## Actionable Takeaways
- **For engineers**: Develop product sense and communication skills to transition into FDE roles; AI tools (e.g., coding agents) will amplify your impact.
- **For PMs**: Consider FDE/Deployment Strategist roles to gain direct customer exposure and faster feedback loops.
- **For companies**: Adopt FDEs if you sell complex, high-ACV products where speed and customization drive adoption—but only if you can hire for the rare 3-axis skill set.
- **Watch for**: AI agents (like Catalyst) turning FDEs into "force multipliers" by automating prototyping and configuration.
- **Avoid**: Assuming FDEs replace PMs entirely; they redefine the collaboration model, not the need for product discipline.

## People, Companies, Tools, And Links Mentioned
- [Serval](https://www.lennysnewsletter.com/p/inside-techs-fastest-growing-role)
- [ServiceNow](https://www.servicenow.com/)
- [Palantir](https://www.palantir.com/)
- [Sequoia Capital](https://www.sequoiacap.com/)
- [WorkOS](https://workos.com/)
- [DX](https://getdx.com/lenny)
- [Cursor](https://www.cursor.com/)
- [Sierra](https://www.sierra.ai/)
- [Decagon](https://decagon.ai/)
- [The Mythical Man-Month](https://www.amazon.com/Mythical-Man-Month-Software-Engineering-Anniversary/dp/0201835959)
- [Sapiens: A Brief History of Humankind](https://www.amazon.com/dp/B0741F3M7C)
- [The Mathematical Theory of Communication](https://www.amazon.com/dp/0252725484)
- [Jack Gaul’s LinkedIn](https://www.linkedin.com/in/jack-tone-gaul)
- [Jack Gaul’s X](https://x.com/tone_it_downn)
- [Lenny’s Newsletter](https://www.lennysnewsletter.com)
- [Lenny’s Podcast](https://lennyspodcast.com/mostreplayedmoments)
- [Lenny’s Data](https://lennysdata.com/)

## Reading Priority

Medium – A deep dive into a rapidly growing role (FDE) that redefines product-customer collaboration, with concrete examples from Serval’s AI-native enterprise model.

***
