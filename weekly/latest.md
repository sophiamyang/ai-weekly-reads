---
title: "AI Weekly Reads - 2026-12-26"
aliases:
  - "AI Weekly Reads - 2026-12-26"
  - "AI Weekly Reads 2026-12-26"
created: "2026-12-26"
type: "weekly-book"
status: "ready"
language: "en"
---

# AI Weekly Reads

Week of 2026-12-26

[Download the latest EPUB for Kindle](latest.epub)

## Contents

1. [Latent Space / Podcast] 2026-12-24 - The Death of Human Code Review? — Greptile CEO Daksh Gupta
2. [AI & I by Every / Podcast] 2026-12-23 - How Sahil Lavingia Built an IRS App With Claude
3. [Lenny's Podcast / Podcast] 2026-12-22 - Why AI is creating a boom of new artists | Inside the next creator economy
4. [No Priors / Podcast] 2026-12-22 - A Conversation with Jensen Huang: Rebuilding Trust Through Action
5. [Latent Space / Podcast] 2026-12-21 - How Y Combinator Reinvented Itself for AI — Jared Friedman | Forward Deployed
6. [Lex Fridman Podcast / Podcast] 2026-12-20 - #507 – Anthropic, Claude, Claude Code, AI Agents & the Future of Programming

## Reading Notes

# The Death of Human Code Review? — Greptile CEO Daksh Gupta

- **Published:** 2026-12-24
- **Podcast:** [Latent Space](https://latent.space/p/greptile)
- **Speaker:** Daksh Gupta, cofounder and CEO of Greptile

## One-Sentence Takeaway
Independent, high-precision code validation is becoming the critical gatekeeper for AI-driven software factories, as coding agents outpace human review and the cost of false positives rises.

## Short Summary
Greptile automates code validation for AI-generated pull requests, positioning itself as the independent evaluator in software factories where agents write and review code. The company argues that validation must be decoupled from coding agents to avoid blind spots, and that precision (minimizing false positives) is as critical as recall (catching bugs) because agents will implement every suggestion, including nitpicks that degrade code quality.

The conversation highlights the rapid evolution from context-window optimization to agent-native workflows, with Greptile’s advantage stemming from early focus on validation, large-scale evals from 2% of GitHub PRs, and a semantic cache to reduce inference costs. The market is competitive but consolidating, with customers increasingly standardizing on one validator as code volume grows.

## Main Ideas
- **Validation as the first step in automation**: While most start with coding agents, Greptile argues that independent validation is the logical first step to automate software factories, as it acts as the gatekeeper for code quality and safety.
- **Precision matters as much as recall**: False positives in code review are uniquely damaging with agents, as they will implement every suggestion, leading to overly defensive or "sloppy" code. Greptile prioritizes precision to avoid degrading codebases.
- **Scale creates network effects for evals**: Processing 2% of GitHub PRs daily gives Greptile a corpus where "everything that can go wrong in code goes wrong," enabling high-confidence optimizations in model selection, inference spend, and workflow design.
- **Agents require new tooling**: As agents replaced flowchart-based systems, Greptile rebuilt its stack around agent-native tools, including a semantic cache (knowledge base) to avoid stateless, inefficient file reads and to retain institutional knowledge (e.g., tracking reverts).
- **Inference efficiency is a moat**: Greptile reports that coding agents spend most of their tokens on file reads and cache writes, creating an opportunity to optimize costs without sacrificing performance. Labs have little incentive to improve token efficiency, as it reduces their revenue.

## Questions And Answers
- **Why not let the coding agent review its own code?**
  Independent review is critical at scale. In a software factory with thousands of agents, the validator must act as the final gate, and self-review introduces blind spots. Independence ensures evals are robust and not biased by the agent’s own limitations.

- **How do you balance precision and recall in validation?**
  Greptile weights precision nearly as heavily as recall because false positives lead agents to implement unnecessary changes, degrading code quality. The tradeoff is managed by optimizing workflows and model selection using real-world PR data.

- **What’s the role of a semantic cache in validation?**
  Agents are stateless and inefficiently re-learn the codebase for each task. Greptile’s knowledge base acts as a living model of the codebase, tracking connections between files, functions, and modules, as well as user contracts and expected behavior, to validate changes without redundant inference.

## Notable Details
- Greptile processes ~2% of all GitHub pull requests daily, serving ~10,000 companies, including NVIDIA, Coinbase, and Scale.
- According to Greptile, its $1 Base review (v6) caught 69.8% of severe and critical bugs on its own Validation Bench.
- A 1,000-person AI-native company reportedly spent $15–$20 of inference per code request using a competitor’s tool; Greptile claims higher recall at a fraction of the cost due to optimization.
- Greptile estimates that ~10% of GDP growth in the prior year was driven by inference, with ~8 percentage points attributed to coding agent inference (mostly file reads and cache writes).
- Customers increasingly standardize on one validator as code volume grows; ~25% of Greptile’s customers still run multiple validators, down from higher levels a year prior.
- Greptile’s origin: A customer built the first code review bot using Greptile’s API in mid-2024, leading the company to pivot from "chat with your codebase" to validation.

## Actionable Takeaways
- **Prioritize independent validation** in agent-driven workflows to avoid compounding errors and ensure robustness, especially for high-stakes code (e.g., billing, security).
- **Optimize for precision** in code review to prevent agents from degrading code quality with false positives; treat nitpicks as costly, not harmless.
- **Invest in semantic caching** to reduce inference costs and improve agent efficiency, as stateless agents waste tokens re-learning context.
- **Leverage scale for evals**: Large volumes of real-world PRs enable confident optimizations in model selection, workflow design, and cost-performance tradeoffs.
- **Expect rapid depreciation of advantages**: Short-term software optimizations (e.g., workflow tweaks) must be constantly refreshed, while durable advantages (e.g., context understanding, eval quality) require deeper investment.

## People, Companies, Tools, And Links Mentioned
- [Greptile](https://greptile.com)
- [Greptile v6 and Validation Bench](https://latent.space/p/greptile)
- [How to Build a Code Review Agent](https://greptile.com/blog/how-to-build-a-code-review-agent)
- [Greptile’s $50M Series B](https://techcrunch.com/2025/12/20/greptile-raises-50m-series-b/)
- [How to Kill the Code Review](https://greptile.com/blog/how-to-kill-the-code-review)
- [GiveDirectly](https://www.givedirectly.org/latent)
- NVIDIA, Coinbase, Scale (customers)
- Y Combinator (YC)
- Benchmark (VC firm)
- Eric Vishria (Benchmark)
- Cursor (IDE)
- Cloud Code (competitor)
- TreeSitter (parsing tool)
- Cognition (DeepWiki)
- Andrej Karpathy
- Paul Graham

## Reading Priority

Medium – A concrete, firsthand look at the emerging market for code validation in AI-driven development, with actionable insights on precision, independence, and inference efficiency.

***

# How Sahil Lavingia Built an IRS App With Claude

- **Published:** 2026-12-23
- **Podcast:** [AI & I by Every](https://episode.flightcast.com/01MA51MA3AWSEDE2M8QFGPVQAF.mp3)
- **Speaker:** Sahil Lavingia

## One-Sentence Takeaway

AI coding tools like Claude can compress multi-year government software projects into months by enabling one-person teams to prototype, iterate, and ship end-to-end, but the bigger bottleneck shifts from implementation to approvals and cultural buy-in.

## Short Summary

Sahil Lavingia, founder of Gumroad and an IT specialist at the IRS, rebuilt the IRS mobile app in three months using AI coding assistants, demonstrating how modern tooling can overcome decades of legacy inertia in large institutions. The conversation highlights how AI reduces the marginal cost of software delivery to near-zero, reframing bureaucratic constraints as solvable engineering problems rather than immovable barriers.

The discussion also surfaces the cultural and organizational hurdles that persist even after technical feasibility is achieved, emphasizing the need for iterative prototyping, clear communication, and alignment with institutional incentives to turn technical wins into production releases.

## Main Ideas

- The IRS mobile app was rebuilt in three months by one engineer using AI coding tools, a process that historically would have taken years due to vendor dependencies and bureaucratic cycles.
- AI has made routine software engineering "boring," pushing skilled engineers toward higher-complexity, high-impact problems like government systems where automation can unlock outsized public value.
- Zeno’s paradox is used as a metaphor for bureaucratic inertia: small, continuous progress (e.g., shipping in months instead of years) can break the illusion of impossibility and make previously "unshippable" projects feasible.
- Government software lags not primarily due to incompetence but because top engineering talent has been drained by higher private-sector compensation and incentives, leaving agencies reliant on slow-moving contractors.
- The IRS processes $5.3 trillion annually and serves 150–200 million taxpayers, making it the largest "product" in the U.S.; improving its digital experience has national-scale impact.
- AI reduces the cognitive and operational load of navigating legacy systems by enabling engineers to query codebases, Jira tickets, and documentation in natural language, accelerating decision-making and approvals.

## Questions And Answers

**Q: How did you build the IRS mobile app in three months when it would normally take years?**
A: I used AI coding tools to prototype, iterate, and ship end-to-end. The app already had backend infrastructure (IMF, authentication via ID.me and Login.gov), so the bottleneck was frontend and integration. AI let me move from idea to working prototype in days, and from prototype to production in months.

**Q: What’s the biggest cultural hurdle when working inside a large institution like the IRS?**
A: Learned helplessness and the assumption that motion is impossible. People assume big projects require years and massive teams. But once you show something working in days, the conversation shifts from “Is this possible?” to “How do we ship it?”

## Notable Details

- The IRS mobile app had 3,000 merged pull requests before the rewrite; rebuilding it with AI took three months.
- Sahil reports burning about 5 billion tokens across recent releases during development.
- The IRS has 75,000 employees, 5,000 in IT, and processes $5.3 trillion annually.
- Gumroad operates at $100M/year with a team of one and a half people (one full-time, one part-time DevOps, and Sahil working one hour per week).
- The IRS is open-sourcing the rebuilt app to set a standard for accessible, inclusive government software.
- Dark mode is planned for IRS.gov this year.
- The app's authentication layer connects to ID.me and, as of a launch shortly before the recording, Login.gov.

## Actionable Takeaways

- If you’re blocked by bureaucracy, build a working prototype first—it reframes the conversation from feasibility to prioritization.
- Use AI to query internal systems (code, tickets, docs) to accelerate decision-making and reduce institutional memory loss.
- Target high-impact, low-competition domains (e.g., government, healthcare, education) where automation can deliver outsized public value.
- Assume institutional intent is aligned with mission; frame proposals in terms of taxpayer or user benefit, not personal preference.
- Start with small, visible wins to build credibility and reduce skepticism about rapid delivery.

## People, Companies, Tools, And Links Mentioned

- **Sahil Lavingia** – Founder of Gumroad; IT specialist at the IRS
- **Brandon Gell** – COO of Every
- **Gumroad** – E-commerce platform for creators
- **IRS** – Internal Revenue Service
- **Claude** – AI coding assistant used to build the IRS mobile app
- **ID.me** – Identity verification service
- **Login.gov** – Federal identity service
- **Jira** – Issue tracking system queried via AI
- **Expo / React Native** – Cross-platform framework proposed for IRS mobile/web app
- **Blockers** – Book by Michael Lewis featuring Sahil and the IRS story

## Reading Priority

Medium – A compelling case study on AI-driven software delivery in government, with practical insights on navigating bureaucracy through rapid prototyping and clear communication.

***

# Why AI is creating a boom of new artists | Inside the next creator economy

- **Published:** 2026-12-22
- **Podcast:** [Lenny's Podcast](https://www.lennysnewsletter.com/p/why-ai-is-creating-a-boom-of-new)

## One-Sentence Takeaway

AI is turning creation into a frictionless experience that rivals consumption, enabling products like Suno to serve both novices and experts while building reinforcing loops between them.

## Short Summary

Suno’s product strategy rejects the conventional wisdom of narrow ICP targeting, instead building for a broad spectrum of users—from first-time creators to Grammy-winning producers—because the underlying AI model naturally supports diverse use cases. The company pairs this breadth with deep partnerships in the music industry to address rights concerns and create revenue-sharing models, positioning AI as a tool that expands the market rather than disrupts it.

The conversation also explores how AI changes product development, team structure, and strategy. Foundational models allow small teams to achieve outsized impact, but they require new approaches to product management, design, and retention. Suno’s flywheel—where creation inspires listening, which inspires more creation—exemplifies how AI-native products can compound value over time.

## Main Ideas

- The conventional product wisdom of tightly defining an ICP is outdated in the AI era; models like Suno’s can serve both extreme users (novices and experts) effectively, creating reinforcing loops between them.
- AI enables creation to be as frictionless as consumption, unlocking new behaviors like “creative entertainment” where users repeatedly return to listen to and remix their own creations.
- Suno addressed music rights controversies by partnering with major labels (e.g., Warner Music, BMG, Believe) to retrain models and establish revenue-sharing mechanisms, positioning AI as additive to the industry.
- Product development in the AI era often starts with technology exploration rather than user needs, leveraging non-deterministic models to discover emergent capabilities and user behaviors.
- The demand for product managers is rising because AI amplifies engineering output, requiring more PMs to manage larger, faster-moving roadmaps and align teams.
- Innovation thrives in cultures that encourage early, unrefined idea sharing and give designers and employees permission to pursue unconventional solutions despite initial skepticism.
- Retention in AI-native products often hinges on identifying and optimizing the unique loop that drives repeat usage—e.g., creation followed by listening and remixing in Suno’s case.

## Questions And Answers

**How did Suno address the backlash over AI and music rights?**
Suno partnered with major labels like Warner Music, BMG, and Believe to retrain its models and launch V6, establishing revenue-sharing mechanisms with artists. These partnerships created new monetization pathways and positioned AI as a tool to grow the industry rather than disrupt it.

**Why is the demand for product managers increasing despite AI’s rise?**
AI amplifies engineering output, allowing a small team to do the work of many. This increases the need for PMs to manage larger, faster-moving roadmaps, align teams, and maintain focus amid rapid experimentation.

**What’s the most important factor in hiring for AI-era roles?**
Aggressive curiosity and adaptability are critical. Candidates should demonstrate hands-on use of AI tools, entrepreneurial initiative, and a willingness to embrace ambiguity and change as their roles evolve.

## Notable Details

- Suno’s model naturally appeals to both first-time creators and Grammy-winning producers, creating a reinforcing loop where serving one group strengthens the other.
- The company’s revenue-sharing model with artists was called a “watershed moment” by Warner Music Group’s CEO, marking the first time an AI company paid royalties to rights holders.
- Suno’s design includes a feature that generates two song outputs per prompt, providing users agency, preference data for the model, and an affordance for the generative nature of the technology.
- The company’s employee-to-revenue ratio is unusually lean, enabled by AI’s leverage in product development and operations.
- At Snap, a failed 2018 redesign taught the team that over-reliance on algorithms to personalize feeds can harm usability; the eventual fix came from improving performance on Android, which reignited growth.
- Suno’s retention is most strongly correlated with users making a song they’re proud of and returning to listen to it, a unique loop in creative tools.

## Actionable Takeaways

- Reevaluate ICP assumptions: If your product is built on a foundational model, consider whether it can serve a broader audience than previously thought.
- Build feedback loops into the product: Use generative outputs (e.g., multiple options per prompt) to collect preference data that drives model improvements.
- Invest in PMs over designers: The AI era increases the need for PMs to manage amplified engineering output and maintain alignment.
- Prioritize retention loops: Identify the unique behavior that correlates with long-term usage and optimize for it, even if it requires layering new product-market fit.
- Design for adaptability: Hire for curiosity and comfort with ambiguity, and structure teams to pivot quickly as the landscape evolves.

## People, Companies, Tools, And Links Mentioned

- **Jack Brody** – [X](https://x.com/jackdbrody) | [LinkedIn](https://www.linkedin.com/in/jack-brody-84936737)
- **Suno** – [Website](https://suno.com) | [MCP](https://suno.com/mcp) | [Careers](https://suno.com/careers)
- **Snap** – [Website](https://www.snap.com)
- **Warner Music Group** – [Website](https://www.wmg.com)
- **BMG** – [Website](https://www.bmg.com)
- **Believe** – [Website](https://www.believe.com)
- **Georg Kucsko** – [LinkedIn](https://www.linkedin.com/in/georgkucsko)
- **Bob Dylan** – [Website](https://www.bobdylan.com)

## Reading Priority

Medium – Suno’s approach to AI music rights and revenue-sharing offers a blueprint for other generative media companies navigating similar controversies. - Medium - The shift from narrow ICP targeting to broad, model-driven user bases is a key insight for AI-native product strategy. - Medium - Rising PM-to-engineer ratios highlight a counterintuitive but critical staffing trend in the AI era.

***

# A Conversation with Jensen Huang: Rebuilding Trust Through Action

- **Published:** 2026-12-22
- **Podcast:** [No Priors](https://traffic.megaphone.fm/PDP9010028082.mp3)
- **Speaker:** Jensen Huang, Founder, President, and CEO of NVIDIA

## One-Sentence Takeaway
AI is an industrial revolution requiring end-to-end leadership across chips, data centers, models, energy, and manufacturing—with NVIDIA positioning itself as both a technology leader and a critical infrastructure company to secure America’s economic and national security future.

## Short Summary
Jensen Huang frames AI as a multi-layered industrial revolution that demands U.S. dominance across the entire stack—chips, data centers, models, and manufacturing—to reshape the economy and bolster national security. NVIDIA’s strategy includes retaining ownership of its computing infrastructure through the supply chain to ensure compliance and security, while shifting to a recurring revenue model that monetizes technology over its full lifecycle.

Open-source models are positioned as essential for cybersecurity, enabling asymmetric defense through swarms of low-cost, specialized AI. Huang also details NVIDIA’s internal architecture: a distributed, transparent leadership model that empowers autonomous teams to co-design solutions across functions, alongside new governance structures for compliance, intelligence partnerships, and succession planning.

## Main Ideas
- **AI as industrial revolution**: Huang argues AI is not just a technology shift but a multi-generational opportunity to rebuild America as a manufacturing and builder economy, creating millions of jobs across sectors like chips, data centers, robotics, and energy.
- **End-to-end ownership for security**: NVIDIA plans to retain ownership of its computing infrastructure throughout the supply chain to monitor and control technology for its entire lifecycle, addressing national security risks and export compliance.
- **Recurring revenue model**: By renting rather than selling hardware, NVIDIA aims to create one of the world’s largest recurring revenue businesses while lowering capital barriers for ecosystem partners and extending monetization of versatile, software-upgradable computing.
- **Open-source for cybersecurity asymmetry**: Huang advocates for open-source models to dominate 99% of cybersecurity work, enabling swarms of low-cost AI defenders to counter high-margin attacks, with NVIDIA’s Nemotron models playing a key role in partnerships (e.g., CrowdStrike).
- **Specialized intelligence over AGI**: NVIDIA focuses on frontier models in domains like robotics, biology, and physical AI (e.g., Groot, Bionemo), enabling companies to post-train specialized intelligence that general-purpose models cannot match.

## Questions And Answers
- **Q: What is NVIDIA’s role in national security?**
  A: To lead in technology, ensure export control compliance, and retain ownership of infrastructure through the supply chain to monitor and control usage, while partnering with U.S. intelligence agencies for threat detection and information sharing.

- **Q: Why are open-source models critical for cybersecurity?**
  A: They enable asymmetric defense—swarms of free or low-cost models can counter high-margin attacks—making cybersecurity scalable and affordable for all companies.

- **Q: How does NVIDIA’s management structure enable extreme co-design?**
  A: A distributed, transparent system empowers 60 autonomous leaders (functional, vertical, and corporate) to collaborate without permission, aligned by shared vision and real-time problem-solving, with Huang orchestrating only the most complex, cross-functional challenges.

## Notable Details
- NVIDIA’s "five-layer cake" for AI leadership: chips, data centers, models (open/closed), enterprise adoption, and energy/manufacturing, with a goal of 80–90% global market share in each layer.
- New business model: Renting computing infrastructure instead of selling it, enabling long-term monetization and lifecycle control; Huang estimates this will create a "fantastic" outcome for shareholders.
- Compliance and security upgrades: New chief compliance officer reporting to the board, embedded intelligence community veterans, enhanced physical/cybersecurity, and board oversight of AI safety and compliance.
- Open-source strategy: Nemotron (language) aims to stay near the frontier via partnerships (e.g., Mistral, Perplexity, Cognition), while NVIDIA already leads in physical AI, robotics (Groot), and biology (Bionemo).
- Succession planning: No heir apparent; instead, a large pool of internal candidates and an "Interim Chief Operating Team" (supply chain, sales, CFO) to ensure continuity if Huang is incapacitated.

## Actionable Takeaways
- Watch for NVIDIA’s shift to infrastructure-as-a-service and its impact on capital efficiency and national security compliance.
- Assess how open-source AI models (e.g., Nemotron) could reduce cybersecurity costs while improving defense scalability.
- Monitor NVIDIA’s progress in specialized AI (robotics, biology) as a potential counterbalance to general-purpose frontier models.
- Consider the implications of end-to-end supply chain ownership for other critical tech industries.
- Evaluate NVIDIA’s distributed leadership model as a template for scaling complex, cross-functional innovation.

## People, Companies, Tools, And Links Mentioned
- [NVIDIA](https://www.nvidia.com)
- [No Priors podcast](https://www.no-priors.com)
- Jensen Huang
- CrowdStrike
- Palo Alto Networks
- Cisco
- Mistral AI
- Perplexity
- Cognition
- OpenAI
- Anthropic
- Google Gemini
- Grok (xAI)
- Muse
- Nemotron
- Groot
- Bionemo

## Reading Priority

Medium – A strategic, high-level discussion of NVIDIA’s evolving role in AI, national security, and industrial transformation, with concrete business model shifts and governance updates.

***

# How Y Combinator Reinvented Itself for AI — Jared Friedman | Forward Deployed

- **Published:** 2026-12-21
- **Podcast:** [Latent Space](https://latent.space/p/yc-ai)
- **Speaker:** Jared Friedman

## One-Sentence Takeaway
Y Combinator’s AI-native reinvention—fueled by agentic coding, internal tooling, and post-training—has accelerated startup growth to unprecedented speeds, with companies now routinely hitting $2M ARR during a single batch.

## Short Summary
YC has transformed into an AI-native software company, using agentic coding to build a suite of internal tools (e.g., Bookface, legal/financial automation) and rapidly prototype products for founders. Startups in recent batches are growing far faster—reaching $2M ARR in three months—due to AI’s ability to compress build time and increase product value. YC partners now code alongside founders, acting as early customers for batch companies and gaining empathy for AI-era challenges like compute bottlenecks, post-training, and agent economies.

The shift reveals new dynamics: smaller teams achieve more, sales-heavy hiring persists, and open-source models enable niche post-training (e.g., fan fiction, humor). Compute scarcity and data center constraints are driving creative solutions, from space-based GPUs (StarCloud) to jet-engine-powered generators (Boom Supersonic).

## Main Ideas
- **AI-native productivity**: YC’s internal codebase grew from <1M lines (2007–2025) to >4M lines in 9 months (2025–2026) using agentic coding tools like Claude Code, enabling rapid development of founder-facing software (e.g., CRM, hiring tools, legal automation).
- **Accelerated startup growth**: Companies now routinely reach $2M ARR during a single YC batch (previously impossible), driven by faster builds and higher-value AI products (e.g., vertical agents signing 10x larger contracts than traditional B2B SaaS).
- **Post-training resurgence**: Open models (e.g., GLM, DeepSeek) are now strong enough that niche post-training (e.g., storytelling, humor) is viable without massive investment, reversing earlier failures when base models were weaker.
- **Compute as a bottleneck**: GPU scarcity, data center opposition, and power constraints are pushing solutions like space-based data centers (StarCloud) and repurposed jet engines (Boom Supersonic’s Superpower), with YC assembling a GPU cluster for startups.
- **Founder archetypes**: The most effective AI-native builders are either (1) young founders intuitive with agentic tools or (2) experienced engineers (e.g., Gary Tan) who excel at managing agent teams, not non-technical users leveraging AI.

## Questions And Answers

**Q: Why are YC startups growing so much faster now?**
A: Two factors: AI lets teams build and iterate far faster (e.g., shipping V1 before YC starts), and AI products deliver more value, enabling larger early contracts (e.g., 10x typical B2B SaaS deals).

**Q: Is post-training models worth it now?**
A: Yes. Open models are now near-frontier, so niche post-training (e.g., fan fiction, humor) can outperform general models for specific tasks without prohibitive cost, unlike 2020–2023 when base models were weaker.

**Q: How is YC addressing the GPU shortage?**
A: YC partnered with Together AI and others to build a GPU cluster for its startups, though demand outstripped supply. Long-term, solutions like space-based data centers (StarCloud) or alternative power (Boom Supersonic) may be necessary.

**Q: What’s changing in YC’s founder profile?**
A: Teams are smaller (e.g., 4 people at $10M ARR), with fewer engineers but more sales hires. The most effective founders are either young, AI-native builders or experienced engineers who manage agents like elite human teams.

## Notable Details
- YC’s internal tools (e.g., Bookface, CRM, legal automation) are used by >50% of recent batches as their primary workflow, with adoption tracked by % of batch relying on them.
- YC partners now code extensively (e.g., Gary Tan shipped millions of lines in 2026), improving empathy and advice for founders.
- YC acts as an early customer for batch companies (e.g., Conductor, Cmux, Cappy), providing feedback and validation.
- Office Hour Simulator (public demo) combines 5 YC companies: Lemon Slice (avatars), Wafer (GPU inference), DeepGram (speech-to-text), Corgi (café kiosks), and Ploy (3D animations).
- Data center buildout is the largest in history by dollar spent, with bottlenecks at TSMC, ASML, power grids, and even electrical components like transformers.
- StarCloud has launched test GPUs into orbit, solving radiation and heat dissipation (vacuum conditions make cooling non-intuitive).

## Actionable Takeaways
- **For founders**: Expect to pivot multiple times during a batch—AI reduces the cost of experimentation. Prioritize sales hires if your product requires human-led go-to-market.
- **For builders**: Post-training on open models is now feasible for niche use cases (e.g., creative writing, humor) where frontier models underperform.
- **For investors**: Watch for startups solving compute bottlenecks (e.g., power, cooling, space) or enabling agent economies (e.g., tools for agent identities, email inboxes).
- **For enterprises**: AI-native startups can reach $2M ARR in 3 months—adjust expectations for traction and team size accordingly.

## People, Companies, Tools, And Links Mentioned
- **People**: Jared Friedman, Gary Tan, Pete Kuman, Paul Graham, Peter Steinberger, Boris Cherney, Blake Scholl, Nat Friedman, Danny Gross
- **Companies**: Y Combinator, Scribd, Conductor, Cmux, Cappy, Lemon Slice, Wafer, DeepGram, Corgi, Ploy, StarCloud, Boom Supersonic, Scale AI, Optimizely, OpenClaw, CloudCode, Agent Mail, Instinct, Grokbot, Dot, Muse, Harvey, Libora, Together AI, Modal, Andromeda (Nat Friedman/Daniel Gross)
- **Tools/Projects**: Bookface, Work at a Startup, Co-Founder Matching, Startup School, Office Hour Simulator, QM (harness), GLM (model), DeepSeek (model), Claude Code, Codex, Hermés
- **Links**: [Forward Deployed Podcast: How Y Combinator Reinvented Itself for AI](https://latent.space/p/yc-ai)

## Reading Priority

Medium – YC’s firsthand account of AI-native transformation reveals concrete, reproducible patterns in startup growth, tooling, and infrastructure that are reshaping the entire ecosystem.

***

# #507 – Anthropic, Claude, Claude Code, AI Agents & the Future of Programming

- **Published:** 2026-12-20
- **Podcast:** [Lex Fridman Podcast](https://lexfridman.com/boris-cherny-katelyn-lesse/?utm_source=rss&utm_medium=rss&utm_campaign=boris-cherny-katelyn-lesse)

## One-Sentence Takeaway

Claude Code has moved from assisting human engineers to autonomously writing 100% of its own code, enabling 10x–100x productivity gains and shifting the bottleneck from implementation to ideation and coordination.

## Short Summary

Boris Cherny and Katelyn Lesse describe how Anthropic’s Claude Code now writes all the code it needs, freeing engineers to focus on high-level design and collaboration. They argue that multi-agent systems and persistent agents are the next frontier, allowing software creation to scale beyond traditional engineering teams. The conversation frames AI as a force that democratizes programming, letting non-engineers solve niche problems that companies would never prioritize.

## Main Ideas

- Claude Code now autonomously writes 100% of the code it produces, eliminating the need for human hand-tuning in most cases.
- Engineers report 10x–100x productivity gains by offloading implementation to AI, shifting their time to ideation, design, and coordination.
- Multi-agent systems and persistent agents enable longer-running, autonomous tasks, reducing constant human-in-the-loop interruptions.
- Projects mode abstracts away individual agent sessions, letting users focus on high-level goals rather than terminal tab management.
- Non-engineers will soon write the majority of software, as AI lowers the barrier to building and iterating on applications.

## Questions And Answers

**Q: How much of your day do you spend interacting with Claude?**
A: For Boris, roughly 50% of the day is spent talking to Claude, with the rest spent collaborating with other humans. Katelyn notes that engineers now juggle many more projects simultaneously because agents handle more of the low-level work.

**Q: What parts of software development are still hard for AI?**
A: Coming up with new features and high-level design remain the hardest tasks for models, while code review, security scanning, and performance optimization are largely automated.

## Notable Details

- Anthropic’s Opus 4.5 (late 2025) marked the point where Boris stopped using an IDE for most coding.
- Projects mode aggregates multiple autonomous agents under a single abstraction, reducing attention fragmentation.
- Auto Mode lets agents decide when to ask for human help, enabling longer autonomous runs.
- Engineers at Anthropic now routinely handle 10–20 concurrent projects per person, a shift from the traditional one-project-per-engineer model.
- Recent hackathon winners have included people who don't write software professionally, such as a doctor, an electrician, and a carpenter.

## Actionable Takeaways

- Start small with persistent agents to automate repetitive tasks, then expand their scope as models improve.
- Use Projects mode to reduce context switching and maintain focus on high-level goals.
- Invest in tooling that lets agents run autonomously overnight or during offline periods.
- Expect non-engineers in your organization to begin building software; prepare for governance and review automation.
- Track productivity metrics (e.g., pull requests merged per engineer) to quantify AI-driven gains and identify bottlenecks.

## People, Companies, Tools, And Links Mentioned

- Boris Cherny – [x.com/bcherny](https://x.com/bcherny), [borischerny.com](https://borischerny.com/)
- Katelyn Lesse – [x.com/katelyn_lesse](https://x.com/katelyn_lesse), [katelynlesse.com](https://katelynlesse.com)
- Claude – [claude.ai](https://claude.ai)
- Claude Code – [claude.com/product/claude-code](https://claude.com/product/claude-code)
- Anthropic – [anthropic.com](https://anthropic.com)

## Reading Priority

Medium – A practical look at how leading engineers are integrating AI agents into daily workflows, with concrete examples and measurable productivity shifts.

***
