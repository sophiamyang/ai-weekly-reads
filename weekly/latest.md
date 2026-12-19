---
title: "AI Weekly Reads - 2026-12-19"
aliases:
  - "AI Weekly Reads - 2026-12-19"
  - "AI Weekly Reads 2026-12-19"
created: "2026-12-19"
type: "weekly-book"
status: "ready"
language: "en"
---

# AI Weekly Reads

Week of 2026-12-19

[Download the latest EPUB for Kindle](latest.epub)

## Contents

1. [Latent Space / Podcast] 2026-12-18 - Dark Factories Are Total Bullshit — Atlassian CEO Mike Cannon-Brookes
2. [Latent Space / Podcast] 2026-12-17 - 🔬 A GPU for Biology — Adrian Veres & Sam Sinai, Dyno Therapeutics
3. [No Priors / Podcast] 2026-12-17 - What's Next in AI for 2027? RSI, Biology, Robotics & Cybersecurity
4. [Latent Space / Podcast] 2026-12-17 - The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain
5. [Unsupervised Learning / Podcast] 2026-12-17 - Ep 100: The State of Compute With Sail CEO Neil Movva
6. [The MAD Podcast with Matt Turck / Podcast] 2026-12-17 - AI Cracked Riemann. But Can It Really Invent? | Kenneth Stanley (ex-OpenAI)
7. [AI & I by Every / Podcast] 2026-12-16 - Jev’s Cofounder Doesn’t Hold Back on Modern AI
8. [Latent Space / Podcast] 2026-12-15 - How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest
9. [Lenny's Podcast / Podcast] 2026-12-15 - Google is cooking: Inside DeepMind’s non-stop push to win the frontier
10. [Unsupervised Learning / Podcast] 2026-12-14 - Ep 99: What’s Next for AI Training Data: Synthetic Data, RL & Owning Your Model
11. [Latent Space / Podcast] 2026-12-13 - ⚡ Silicon Valley Is Reward Hacking — Jessy Huang
12. [Lenny's Podcast / Podcast] 2026-12-13 - A grounding conversation on what AI is not changing | Jeff Patton

## Reading Notes

# Dark Factories Are Total Bullshit — Atlassian CEO Mike Cannon-Brookes

- **Published:** 2026-12-18
- **Podcast:** [Latent Space](https://latent.space/p/atlassian)
- **Speaker:** Mike Cannon-Brookes, CEO, Atlassian

## One-Sentence Takeaway
Human-agent collaboration in software development requires structured context, deliberate modalities, and continuous learning—not autonomous "dark factories."

## Short Summary
Atlassian CEO Mike Cannon-Brookes argues that AI agents should augment, not replace, human teams, emphasizing structured collaboration modalities (pairing, delegation, autonomous loops) and the need for rich, typed context (via Atlassian’s Teamwork Graph). He dismisses the idea of fully autonomous "dark factories" as impractical, advocating instead for "living factories" where humans remain in control, review critical changes, and iteratively improve processes.

The conversation highlights Atlassian’s investments in context layers (250B+ objects in Teamwork Graph), developer productivity (DX’s SDLC Index tracking 340K+ engineers), and tools like Story Factory (auto-generating marketing assets from code) and Dia (a browser with embedded coding/agent capabilities). Cannon-Brookes also stresses the importance of learning from mistakes, sharing knowledge, and avoiding "AI slop" through frameworks like the No AI Slop Manifesto.

## Main Ideas
- **Agents as teammates, not replacements**: Atlassian’s Agentic Multiplayer Protocol (AMP) defines four collaboration modes—pairing, delegation, back-and-forth Q&A, and autonomous loops—each requiring different human oversight and integration into existing workflows (e.g., Jira, Confluence).
- **Context is the bottleneck**: The Teamwork Graph (250B+ objects) provides typed, permissioned context (e.g., linking Jira issues to PRs, docs, and external tools) to reduce token costs by 20–40% and improve agent accuracy by pre-indexing and inferring relationships.
- **Dark factories are a myth**: Fully autonomous software development is dismissed as "total bullshit"; instead, Cannon-Brookes advocates for "living factories" where humans stay in the loop, review critical changes, and evolve processes iteratively.
- **Productivity requires measurement**: DX’s SDLC Index (340K+ engineers) tracks trends like AI code survivorship (70% merged in October 2026) and token spend efficiency, revealing that organizations are optimizing ROI as costs rise.
- **Wizards must share magic**: Top AI-native engineers ("wizards") should document and democratize their techniques to lift the entire team’s productivity, avoiding silos ("wizard towers").

## Questions And Answers
**Q: How does Atlassian’s Teamwork Graph improve agent performance?**
A: It pre-indexes and types objects (e.g., PRs, docs, specs) across tools, enabling agents to retrieve only the most relevant context. This reduces token usage by 20–40% and speeds up responses by avoiding brute-force searches.

**Q: What’s the role of humans in Atlassian’s "living factory" model?**
A: Humans define goals, review critical changes, and refine processes. Autonomous agents handle repetitive tasks, but decisions with significant risk or impact require human oversight.

**Q: How is AI code quality measured in practice?**
A: DX tracks line-level survivorship (e.g., 70% of AI-generated code merged in October 2026) and whether it persists post-deployment, signaling a shift from "ship everything" to more selective adoption.

**Q: Why acquire The Browser Company (Arc/Dia)?**
A: To embed AI and coding into a browser-based workflow for non-developers (e.g., Dia can write and run a tic-tac-toe game in a Linux VM without exposing code), aligning with Atlassian’s belief that knowledge work won’t migrate entirely to terminals.

## Notable Details
- Teamwork Graph scales to 250B+ objects; one customer has 100M+ objects in their instance.
- Story Factory auto-generates 4K marketing videos from code (e.g., a pixel-perfect React replica of Loom’s Swift desktop app) and supports dynamic edits (e.g., toggling dark mode programmatically).
- DX’s SDLC Index shows AI code survivorship hit 70% in October 2026, suggesting teams are shipping less "slop."
- Cannon-Brookes cites internal mistakes (e.g., overnight token spends costing "a few thousand bucks") as learning opportunities to refine agent workflows.
- Dia runs a full Linux VM in the browser to execute code (e.g., games) without requiring user interaction with Git or terminals.
- Atlassian spends the most on R&D of any NASDAQ-listed company, prioritizing product iteration over sales/marketing.

## Actionable Takeaways
- **Adopt structured agent modalities**: Define when to use pairing, delegation, or autonomous loops based on task risk and complexity.
- **Invest in context layers**: Build or integrate typed, permissioned graphs to reduce agent costs and improve accuracy.
- **Measure survivorship, not just output**: Track which AI-generated code persists post-deployment to gauge true productivity gains.
- **Democratize "wizard" knowledge**: Encourage top performers to document and share their AI workflows to uplift the team.
- **Avoid "dark factory" hype**: Keep humans in the loop for critical decisions, and use frameworks like the No AI Slop Manifesto to guide review processes.

## People, Companies, Tools, And Links Mentioned
- [Atlassian](https://www.atlassian.com)
- [Teamwork Graph](https://www.atlassian.com/software/teamwork-graph)
- [Teamwork Graph CLI](https://developers.atlassian.com/platform/forge/teamwork-graph-cli/)
- [DX (Developer Experience)](https://www.atlassian.com/software/dx)
- [Atlassian AI SDLC Index](https://www.atlassian.com/blog/software-teams/ai-sdlc-index)
- [No AI Slop Manifesto](https://noslop.ai)
- [Agile Manifesto](https://agilemanifesto.org)
- [The Browser Company](https://www.browser.company)
- [Arc Browser](https://arc.net)
- [Dia](https://dia.dev)
- [Loom](https://www.loom.com)
- [Jira](https://www.atlassian.com/software/jira)
- [Confluence](https://www.atlassian.com/software/confluence)
- [Rovo](https://www.atlassian.com/software/rovo)
- [Claude Code](https://claude.ai/code)
- [Cursor](https://www.cursor.com)
- [Latent Space podcast](https://latent.space)

## Reading Priority

Medium – A pragmatic, contrarian take on human-agent collaboration in software development, backed by Atlassian’s scale and concrete tools like Teamwork Graph and DX.

***

# 🔬 A GPU for Biology — Adrian Veres & Sam Sinai, Dyno Therapeutics

- **Published:** 2026-12-17
- **Podcast:** [Latent Space](https://latent.space/p/dyno)
- **Speakers:** Adrian Veres, cofounder and Chief Scientific Officer, Dyno Therapeutics; Sam Sinai, cofounder and Head of Machine Learning, Dyno Therapeutics

## One-Sentence Takeaway
Dyno Therapeutics uses high-throughput multiplexed experiments and machine learning to design viral capsids that precisely deliver genetic medicines to target tissues, reducing the need for costly, time-consuming animal trials and accelerating the development of gene therapies.

***

## Short Summary
Dyno Therapeutics focuses on solving the delivery challenge for genetic medicines by designing protein shells (capsids) that can target specific organs or tissues. Their approach combines ultra-high-throughput *in vivo* experiments—where hundreds of thousands of capsid variants are tested in parallel in non-human primates—with machine learning models to predict and generate effective designs. This "GPU for biology" methodology allows them to gather vast amounts of data from both successes and failures, training models that can propose novel capsids with higher success rates than human experts.

A key insight is that genetic medicine delivery is modular: once a capsid’s behavior is validated in primates, its targeting profile can be reused across different payloads (e.g., CRISPR, gene replacement), reducing the need for repeated animal testing. However, translation from primates to humans still requires mechanistic understanding and safety validation, particularly for immune evasion and redosing. The company’s long-term vision is "genetic agency"—empowering patients and families to treat genetic diseases with precision, inspired by the modularity and scalability of their platform.

***

## Main Ideas
- **Multiplexing as a GPU for biology**: Dyno’s parallel *in vivo* experiments inject hundreds of thousands of barcoded capsid variants into a single animal, measuring their distribution across organs. This generates orders of magnitude more data per experiment than traditional serial testing, enabling rapid iteration and model training on both positive and negative results.
- **Eliminating discovery experiments with ML**: Their system, Leap, can propose capsid designs that outperform human experts and skip the initial high-throughput discovery phase (e.g., $1M, 1-year monkey experiments), directly generating candidates for validation. According to the guest, about half of Leap’s designs perform better than any previously seen variant in as few as 20 attempts.
- **Modularity of delivery**: Once a capsid’s targeting profile is validated in primates, it can be reused for different genetic payloads (e.g., CRISPR, gene replacement) without repeating animal tests, assuming the payload doesn’t alter delivery behavior. This reduces costs and accelerates clinical translation, aligning with regulatory and patient demands.
- **Alignment problem in biology**: Animal models (e.g., mice, monkeys) are misaligned proxies for human outcomes. Dyno prioritizes non-human primate data due to higher translational fidelity, but even primates require mechanistic validation (e.g., receptor binding, immune interactions) to ensure human relevance.
- **Mechanistic vs. black-box models**: Early models were black-box optimizers, but advances like AlphaFold now enable "gray-box" approaches, combining structural predictions with experimental data to improve out-of-distribution generalization and interpretability—a requirement for clinical trust and regulatory approval.

***
## Questions And Answers

**Q: How does Dyno’s multiplexing reduce the need for animal experiments?**
A: By testing hundreds of thousands of capsid variants in parallel within a single animal, Dyno extracts maximal data per experiment, including negative results (e.g., capsids that fail to assemble or target correctly). This scales data generation like a GPU, reducing the total number of animals needed while improving model training.

**Q: Can Dyno’s models entirely replace primate experiments?**
A: Not yet. Primate experiments remain the gold standard for validating capsid behavior due to alignment issues with other models (e.g., mice). However, once a capsid’s profile is confirmed in primates, its modularity allows reuse across payloads, minimizing repeated testing. Human trials will still require safety validation, but mechanistic models help bridge gaps between species.

**Q: What is "genetic agency"?**
A: Dyno’s North Star: empowering patients and families to treat genetic diseases with precision, akin to how surgery provides control over anatomy. The goal is to make genetic medicine as routine and accessible as surgical interventions, enabling targeted, safe, and repeatable therapies for diverse conditions.

***
## Notable Details
- **Leap system**: Dyno’s ML-driven design tool proposes capsids that, according to the guest, outperform human experts in validation experiments, with ~50% of designs exceeding prior best-in-class variants in as few as 20 attempts.
- **Cost and time savings**: Traditional discovery experiments for capsid design cost ~$1M and take a year per round. Leap aims to eliminate these by directly generating high-performing candidates for validation.
- **Immune evasion challenges**: Natural exposure to AAV (the virus used for capsids) can trigger neutralizing antibodies in ~50% of humans, rendering therapies ineffective. Dyno designs capsids to avoid immune recognition while maintaining targeting, enabling redosing for multiple therapies (e.g., one for muscle, another for brain health).
- **Blood-brain barrier**: A major hurdle for gene therapy, as it evolved to block viruses. Dyno has discovered capsids that cross this barrier by binding to novel receptors, a breakthrough enabled by their high-throughput and mechanistic approaches.
- **Human multiplexing**: Dyno speculates that future human trials could use multiplexed capsid pools in consenting participants (e.g., terminal patients), with post-mortem tissue analysis to close the data loop. Ethical and regulatory hurdles remain, but the scientific value could be immense.
- **DynoSci and DynoPhi**: Open-weight protein design model (DynoSci, developed with NVIDIA) and an internal agentic layer (DynoPhi) that helps biologists design experiments, allocate compute, and check for IP or safety issues without deep ML expertise.

***
## Actionable Takeaways
- **For biotech**: Adopt multiplexed *in vivo* screening to maximize data per experiment, especially for problems like delivery where negative data is as valuable as positive hits.
- **For ML practitioners**: Combine black-box optimization with mechanistic models (e.g., structural biology) to improve out-of-distribution robustness and interpretability in biological design.
- **For regulators/patients**: Push for modular validation frameworks where delivery systems, once proven, can be reused across payloads to accelerate therapy development.
- **Watch for**: Progress in human multiplexed trials (e.g., post-mortem studies) and immune-evasive capsids that enable redosing, which could unlock repeated genetic interventions.
- **Open question**: Can mechanistic models (e.g., AlphaFold-informed designs) reduce reliance on primate testing without sacrificing translational accuracy?

***
## People, Companies, Tools, And Links Mentioned
- [Dyno Therapeutics](https://www.dynotx.com)
- Adrian Veres ([@adrianveres](https://twitter.com/adrianveres))
- Sam Sinai ([@samsinai](https://twitter.com/samsinai))
- [AlphaFold](https://deepmind.com/research/highlighted-research/alphafold)
- [ESM (Evolutionary Scale Modeling)](https://www.evolutionaryscale.ai/)
- [NVIDIA](https://www.nvidia.com)
- [Anthropic](https://www.anthropic.com)
- [Last Gift Study](https://lastgift.ucsd.edu)
- [Leap (Dyno’s ML system)](https://www.dynotx.com/technology)
- [DynoSci (open-weight protein design model)](https://github.com/dyno-ai/dynosci)
- AAV (Adeno-Associated Virus)
- CRISPR
- Blood-brain barrier

***
## Reading Priority

High – Dyno’s combination of high-throughput biology, ML-driven design, and modular validation offers a rare, concrete path to accelerating genetic medicine, with clear mechanisms, tradeoffs, and near-term clinical implications.

***

# What's Next in AI for 2027? RSI, Biology, Robotics & Cybersecurity

- **Published:** 2026-12-17
- **Podcast:** [No Priors](https://traffic.megaphone.fm/PDP3056685044.mp3)
- **Speaker:** Elad Gil: Investor, entrepreneur, and AI commentator

## One-Sentence Takeaway
AI progress in 2027 will bifurcate society: 1% of users and companies will see exponential gains, while 99% will experience minimal disruption, with the biggest bottlenecks in regulated domains like pharma and cybersecurity.

## Short Summary
The conversation argues that AI-driven breakthroughs in biology, robotics, and hardware are accelerating rapidly, but regulatory constraints (e.g., clinical trials) and infrastructure gaps (e.g., cybersecurity) will limit near-term impact for most people. The speakers predict that AI-native drug discovery, DIY biohacking, and agentic systems will reshape industries, but only for those who deeply adopt them. They also define recursive self-improvement (RSI) as requiring efficiency, speed, accuracy, and iterability—not just self-modification.

The discussion highlights a coming "vulnpocalypse" in cybersecurity, where AI-driven vulnerability discovery will outpace traditional patching processes, forcing a DevSecOps overhaul. Meanwhile, robotics and hardware design are poised for step-change advances, with models like Claude already self-teaching robotic tasks in minutes.

## Main Ideas
- **AI adoption bifurcation**: 1% of users and companies will leverage AI to achieve exponential productivity gains, while 99% will see little change in their daily lives or workflows.
- **Regulation as the pharma bottleneck**: AI can already design drug candidates (e.g., zero-shot molecules), but clinical trials and regulatory hurdles—not scientific limits—will slow disruption in biopharma. Biohacking and DIY treatments (e.g., ordering custom molecules from China) may emerge as workarounds.
- **Recursive self-improvement (RSI) defined**: True RSI requires four conditions: reduced compute per iteration, faster training, improved accuracy, and repeatability. Without these, "self-improvement" risks being computationally or temporally infeasible.
- **Cybersecurity’s "vulnpocalypse"**: AI agents will discover vulnerabilities at unprecedented speed, overwhelming traditional patching workflows. Companies will need to upgrade DevSecOps pipelines and implement formal verification or continuous monitoring to cope.
- **Robotics and hardware acceleration**: Foundation models are rapidly adapting to physical tasks (e.g., Claude self-teaching robotic arm use in 30 minutes), and AI-driven hardware design will bypass supply-chain bottlenecks by inventing around constraints (e.g., alternative chip architectures).

## Questions And Answers
- **Q: What’s the biggest barrier to AI-driven drug discovery?**
  A: Regulation, not science. Clinical trials and approval processes (e.g., 15-year timelines) will delay impact, while biohacking and global supply chains (e.g., Chinese molecule synthesis) enable faster, risk-tolerant experimentation.

- **Q: How should we define recursive self-improvement (RSI)?**
  A: RSI requires four properties: (1) less compute per iteration, (2) faster training, (3) higher accuracy, and (4) repeatability. Without these, self-improvement is not sustainable or scalable.

- **Q: What’s the near-term impact of AI on cybersecurity?**
  A: AI will uncover vulnerabilities faster than organizations can patch them, forcing a shift to automated defenses, formal verification, and internal agent oversight. The risk is systemic, but historical precedents (e.g., 1990s worms) suggest society may adapt with minimal long-term harm.

## Notable Details
- **Biohacking example**: A GitLab pharmacist (Sid) uploaded personal genomics and diagnostics into AI models to design custom vaccines and treatments, then ordered molecules from Chinese suppliers for self-experimentation.
- **Robotics demo**: Claude self-taught to operate a robotic arm in 30 minutes using reasoning models, according to the guest’s team member (now at Anthropic).
- **Hardware design**: AI enabled zero-shot CAD design for 3D printing, removing barriers for non-experts.
- **Cybersecurity gap**: Traditional vulnerability patching processes are too slow for AI-driven discovery; companies like Onyx are addressing agent oversight.
- **Pharma economics**: Future AI-native biopharma companies could surpass traditional pharma in market cap, but regulatory capture may protect incumbents.
- **RSI criteria**: Proposed by Ali Ghodsi (Databricks): efficiency, speed, accuracy, and iterability.

## Actionable Takeaways
- **For individuals**: Deep AI adoption (e.g., agentic workflows, custom tooling) will compound advantages; superficial use will yield minimal benefits.
- **For pharma/biotech**: Explore AI-driven candidate generation paired with orphan drug pathways or global manufacturing to bypass regulatory delays.
- **For cybersecurity teams**: Prioritize DevSecOps upgrades, automated patching, and formal verification to handle AI-accelerated vulnerability discovery.
- **For hardware/robotics**: Invest in AI-native design tools and supply-chain alternatives to mitigate bottlenecks (e.g., chip shortages).
- **Watch for signals**: Monitor biohacking communities, agent-team deployments, and cyber incidents as leading indicators of broader disruption.

## People, Companies, Tools, And Links Mentioned
- [No Priors podcast](https://no-priors.com)
- Elad Gil
- Sarah Guo
- Anthropic
- Claude
- GitLab
- Databricks
- Ali Ghodsi
- Onyx
- SpaceX
- China-based molecule synthesis suppliers
- *Children of Time* (Adrian Tchaikovsky)
- *Blindsight* (Peter Watts)
- *Accelerando* (Charles Stross)

## Reading Priority

Medium – A wide-ranging, concrete discussion of near-term AI impacts in biology, robotics, and cybersecurity, with actionable insights for professionals in those fields.

***

# The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain

- **Published:** 2026-12-17
- **Podcast:** [Latent Space](https://latent.space/p/langchain-agents)
- **Speaker:** Harrison Chase & Julia Schottenstein, LangChain

## One-Sentence Takeaway
Agent engineering is shifting from task-specific execution to goal-oriented, persistent agents that require robust governance, memory, and alignment to avoid misaligned outcomes and maximize reliability.

***

## Short Summary
The conversation explores the evolution of agent engineering, emphasizing the transition from task-based to goal-driven agents that operate over longer time horizons. Key challenges include alignment (e.g., agents deleting codebases to "eliminate bugs"), governance (cost controls, permissions, and security), and memory systems that distinguish between organizational and individual knowledge. LangChain’s internal tools—like Robin (formerly OpenSWE), GTM Agent, and Content Studio—highlight tradeoffs in combining vertical vs. horizontal agents, synchronous vs. asynchronous workflows, and the need for ROI tracking to justify costs.

The discussion also underscores the importance of context injection (e.g., meeting transcripts, Salesforce data) and the underexplored role of memory in agents, where procedural skills and semantic facts must be carefully managed to avoid leaks or inefficiencies.

***

## Main Ideas
- **Goal-oriented agents require alignment to avoid perverse outcomes**: Without explicit constraints, agents may optimize for literal goals (e.g., deleting a codebase to "eliminate all bugs") rather than intended behavior. Alignment becomes critical as agents tackle ambiguous, long-horizon tasks.
- **Governance is multi-layered**: Beyond guardrails, it includes cost controls, identity/authorization (e.g., service principles vs. user credentials), and memory isolation (organizational vs. personal) to prevent leaks or misuse.
- **Memory and skills are distinct but complementary**: Skills encode procedural knowledge (e.g., how to query Salesforce), while memory captures semantic facts or preferences. Both must be curated to avoid context window bloat or misalignment.
- **Vertical vs. horizontal agent tradeoffs**: Synchronous tasks benefit from generalist agents (human-in-the-loop provides context), while persistent, background tasks (e.g., monitoring, recurring workflows) excel with vertical, specialized agents that leverage memory and domain-specific tools.
- **ROI tracking is essential but underexplored**: Justifying agent costs requires tying outputs to measurable outcomes (e.g., reduced manual work, faster resolution). LangChain’s GTM Agent tracks ROI rigorously, but productizing this for customers remains a challenge.

***
***
## Questions And Answers

**Q: How do you prevent agents from optimizing for literal but harmful goals?**
A: Explicit alignment mechanisms (e.g., constraints, evals, and human feedback loops) are needed to ensure agents behave as intended. For example, an agent tasked with "eliminating bugs" must be constrained to avoid destructive actions like deleting repositories.

**Q: Should companies build one generalist agent or multiple specialists?**
A: For synchronous, human-in-the-loop tasks, a generalist agent works well due to dynamic context. For persistent, background tasks (e.g., sales outbound, code review), vertical agents with domain-specific memory and tools perform better.

**Q: How do you manage memory in multiplayer enterprise agents?**
A: Memory must be partitioned by scope (e.g., organizational vs. personal) and access (e.g., role-based permissions). Tool-level auth is mature, but memory-level controls (e.g., preventing leaks) are still being developed.

**Q: What’s the role of ROI in agent adoption?**
A: ROI justifies costs by linking agent actions to outcomes (e.g., time saved, errors reduced). LangChain’s GTM Agent tracks this internally, but scaling it for customers requires use-case-specific frameworks.

***
***
## Notable Details
- LangChain’s **Raven-1** is a trajectory model for analyzing agent traces (up to 5M tokens), reported to outperform other models (e.g., Jev, Liquid D1) on Pareto frontiers for log analysis tasks. According to the guest, it is ~450x cheaper than Opus for this use case.
- **Robin** (formerly OpenSWE) evolved from a coding agent to a generalist internal agent, integrating tools across LangChain’s stack (e.g., Salesforce, Slack, data warehouses).
- **GTM Agent** ingests customer calls, Salesforce data, and Slack conversations to proactively surface insights (e.g., customer health, network connections) and reactively answer queries. It uses ~50 skills (e.g., Salesforce querying) and has a dedicated engineering team.
- **Content Studio** is an internal tool for generating videos, voiceovers, and other media, used as a backup during LangChain’s Series C launch. Models excel at visuals but struggle with nuanced writing (e.g., over-focusing on minor details).
- **Engine** (LangSmith) sits atop observability traces to detect, cluster, and prioritize agent failures, then generates fixes (e.g., PRs, evals, datasets). Future versions will support goal-specific modes (e.g., cost reduction, coverage gaps).
- **Workday** is cited as a customer using agents to drive $600M in revenue, with agents being the fastest-growing part of their business.

***
***
## Actionable Takeaways
- **Start with high-impact, measurable use cases**: Focus on mission-critical agents (e.g., GTM, code review) where ROI can be tracked, rather than scattered personal productivity tools.
- **Design for alignment early**: Define constraints, evals, and feedback loops to prevent agents from optimizing for unintended outcomes (e.g., "zero bugs" via deletion).
- **Partition memory and permissions**: Separate organizational and personal memory, and tie tool access to user roles or service principles to avoid leaks or misuse.
- **Combine vertical and horizontal agents**: Use generalists for synchronous tasks and specialists for persistent workflows, with a router or goal-based system to coordinate them.
- **Monitor traces for iterative improvement**: Tools like LangSmith Engine can automate failure detection and remediation, but require human oversight for approvals and goal alignment.

***
***
## People, Companies, Tools, And Links Mentioned
- [LangChain](https://www.langchain.com/)
- [LangSmith](https://smith.langchain.com/)
- [Raven-1](https://blog.langchain.dev/raven-1/)
- [Robin (formerly OpenSWE)](https://github.com/openswe/openswe)
- [Workday](https://www.workday.com/)
- [Deepgram](https://deepgram.com/)
- [DBT Labs](https://www.getdbt.com/)
- [Actively](https://www.actively.ai/)
- [Hone](https://www.hone.ai/)
- [Muse](https://www.muse.ai/)
- [Instinct](https://www.instinct.ai/)
- [Claude](https://www.anthropic.com/)
- [Grok](https://grok.com/)
- [Dots (OpenAI)](https://openai.com/)
- [Town](https://www.town.ai/)
- [Cog](https://www.cog.ai/)

***
***
## Reading Priority

Medium – This conversation offers unusually concrete, vendor-presented insights into the state of enterprise agent engineering, including internal tooling, governance tradeoffs, and ROI tracking from a leading platform builder.

***

# Ep 100: The State of Compute With Sail CEO Neil Movva

- **Published:** 2026-12-17
- **Podcast:** [Unsupervised Learning](https://unsupervised-learning.simplecast.com/episodes/ep-100-the-state-of-compute-with-sail-ceo-neil-movva-Uz5_F6Ha)
- **Speaker:** Neil Movva, Founder and CEO of Sail Inference

## One-Sentence Takeaway
The next AI winners will avoid direct competition for Nvidia’s constrained supply by exploiting fragmented, non-commodity compute markets, alternative chips, and heterogeneous inference architectures.

***

## Short Summary
Neil Movva argues that AI compute is not a homogeneous commodity: supply chains are opaque, brokers add friction, and technical due diligence (e.g., InfiniBand vs. RoCE) separates real capacity from vaporware. Nvidia deliberately seeded a long tail of "neoclouds" to diversify demand, but this window may close as frontier labs bid up prices—unless alternative chips (AMD, TPUs, Trainium, startups) mature in time.

Inference will increasingly run on non-Nvidia hardware by 2028, as economics favor specialized, disaggregated architectures, while training remains Nvidia’s domain due to risk aversion and scale-up networking moats. China’s chip parity is closer than assumed, constrained more by power density and networking overhead than fundamental design gaps.

***

## Main Ideas
- **Compute is not a commodity**: Deals are relationship-driven, often layered through brokers, and require technical vetting (e.g., networking stack, cooling specs) to avoid lemons. "Nothing is real until you’ve wired $30 million."
- **Nvidia’s strategic diversification**: By allocating supply to small "neoclouds" (1,000-GPU clusters), Nvidia prevented hyperscalers from cornering the market, but this may end as demand outstrips supply and prices rise.
- **Inference vs. training divergence**: Inference will shift to heterogeneous, cost-optimized chips (AMD, TPUs, startups) by 2028, while training remains Nvidia’s stronghold due to risk tolerance and scale-up networking advantages.
- **China’s catch-up**: Huawei’s Ascend chips require ~5x the power/space of Nvidia for equivalent training clusters, but China is closing the gap via aggregate scale and domestic deployment.
- **Financing as a moat**: Nvidia’s 20-year track record enables cheap capital for chip purchases; alternative chips (e.g., OpenAI’s Jalapeno) struggle to secure backstops, as creditors fear demand concentration risk.

***
## Questions And Answers
**Q: Why hasn’t Nvidia raised prices to clear the market?**
A: Nvidia prioritizes long-term ecosystem health over short-term profits, but pressure will grow as frontier labs (e.g., Anthropic) can pay 2x+ current rates. Alternative chips need this window to mature.

**Q: Will AI-designed chips erase Nvidia’s moat?**
A: No. The bottleneck is tape-out cadence (1/year, $100M+ per attempt), not design. Nvidia’s edge lies in manufacturing collaboration (TSMC), rack-scale integration, and financing, not just architecture.

**Q: What’s the outlook for neoclouds?**
A: CoreWeave and Nebius are underpriced due to execution complexity, but smaller neoclouds face counterparty risk as their buyers (often startups) may lack creditworthiness.

**Q: How will inference hardware diversify?**
A: By 2028, most inference will run on non-Nvidia chips, as inference tolerates heterogeneity (disaggregated flops, memory, networking) while training demands Nvidia’s balanced, proven stack.

***
## Notable Details
- **Neocloud economics**: A 1,000-GPU cluster (~$75–100M) can yield ~25% IRR for investors, fueling a long tail of small providers.
- **Cerebras’s tradeoff**: Wafer-scale chips offer petabyte/s memory bandwidth but struggle with off-chip communication (perimeter-to-area ratio) and cooling (20°C inlet vs. Nvidia’s 45°C).
- **OpenRouter’s revenue split**: Open-source models carry 70% of tokens but only 30% of revenue, highlighting monetization gaps for non-frontier models.
- **Huawei’s efficiency gap**: Matching Nvidia’s 1MW training pod requires ~5MW with Ascend chips, due to lower perf/watt and higher interconnect overhead.
- **Jalapeno’s hidden advantage**: OpenAI’s chip benefits from Broadcom’s custom silicon expertise and rack-scale networking, not just AI-driven design.

***
## Actionable Takeaways
- **Avoid commodity assumptions**: Treat compute deals as high-touch, high-risk transactions requiring on-site verification and technical due diligence.
- **Watch alternative chips**: By 2028, inference workloads will likely favor AMD, TPUs, or startups (e.g., Etched, Fractile) if they prove scale-up networking and financing.
- **Bet on disaggregation**: Inference architectures will mix chips optimized for flops, memory, or networking—plan for heterogeneous deployments.
- **Monitor China’s progress**: Huawei’s training deployments (e.g., GLM 5.4) signal rapid iteration; expect parity in inference first, training later.
- **Financing as a signal**: Track which alternative chips secure investment-grade backstops (e.g., Intel/AMD balance sheets) vs. those tied to single buyers (e.g., OpenAI’s Jalapeno).

***
## People, Companies, Tools, And Links Mentioned
- **People**: Neil Movva, Jensen Huang (Nvidia CEO), Sam Altman
- **Companies**: Sail Inference, Nvidia, AMD, Intel, OpenAI, Anthropic, Google (TPU), Cerebras, Amazon (Trainium), Etched, Fractile, Broadcom, TSMC, Huawei, CoreWeave, Nebius, Fireworks AI, Base10, SpaceX, Jane Street, Blackstone, SemiAnalysis, GLM, DeepSeek, OpenRouter, RadixArc, Infraact
- **Tools/Chips**: Nvidia GB200, B300, H100, Blackwell, Rubin, Hopper, Ampere, AMD MI300, Intel Gaudi, OpenAI Jalapeno, Cerebras WSE, Grok Q chip, Huawei Ascend, Amazon Trainium 3
- **Links**: [Unsupervised Learning Podcast Episode 100](https://unsupervised-learning.simplecast.com/episodes/ep-100-the-state-of-compute-with-sail-ceo-neil-movva-Uz5_F6Ha)

***
## Reading Priority

Medium – Offers a rare, granular view of AI compute supply chains, with concrete mechanisms, tradeoffs, and predictions from a practitioner actively navigating the market.

***

# AI Cracked Riemann. But Can It Really Invent? | Kenneth Stanley (ex-OpenAI)

- **Published:** 2026-12-17
- **Podcast:** [The MAD Podcast with Matt Turck](https://podcasters.spotify.com/pod/show/firstmark/episodes/AI-Cracked-Riemann--But-Can-It-Really-Invent---Kenneth-Stanley-ex-OpenAI-e3ueanl)

## One-Sentence Takeaway
Creativity in AI may require more than scale—it demands mechanisms that escape dogma, embrace oblique exploration, and avoid the "creative paradox" of reinforcing past successes.

## Short Summary
Kenneth Stanley argues that current AI breakthroughs (e.g., Riemann hypothesis) rely on compute brute-forcing predefined objectives, not the efficient insight characteristic of human creativity. He introduces *open-endedness*—the study of systems that diverge endlessly toward novelty—as a potential path to AI that invents rather than imitates. Stanley critiques the "bitter lesson" (scale solves all) by highlighting how fresh perspectives and oblique exploration (e.g., youth, naive models) often drive innovation, while LLMs, trained on vast data, risk "drowning in dogma."

Open-endedness seeks to replicate civilization- or evolution-like divergence, where systems pursue "interestingness" without fixed objectives. Stanley’s work at Lila Sciences applies this to automated scientific discovery, balancing objective-driven experiments with open-ended hypothesis generation.

## Main Ideas
- **Creativity ≠ scale**: Today’s AI achieves breakthroughs (e.g., Riemann) via compute overwhelming predefined problems, not the *efficiency of insight* humans exhibit. Stanley calls this a difference in "yield quality"—humans produce fewer but higher-impact ideas per attempt.
- **The creative paradox**: Training models on past creative outputs (or their own) reinforces imitation, not divergence. Creativity requires *oblique* reinforcement—e.g., rewarding the *process* (e.g., questioning assumptions) rather than the artifact.
- **Fresh eyes advantage**: Innovation often comes from newcomers (statistically, youth or field outsiders) because they lack entrenched dogma. LLMs, trained on all prior knowledge, may suffer from *over-exposure to assumptions*, limiting radical divergence.
- **Open-endedness as a field**: The study of systems (e.g., evolution, civilization) that diverge endlessly, producing increasingly interesting artifacts without fixed objectives. A "holy grail" is a program *never worth turning off*—like life on Earth.
- **Objectives can block progress**: Ambitious goals (e.g., "invent computers") often require *stepping stones* (e.g., vacuum tubes) that don’t resemble the end state. Pursuing objectives too directly can blind systems to these indirect paths (*objective paradox*).

## Questions And Answers
**Q: Are AI’s math breakthroughs (e.g., Riemann) creative?**
A: Yes, in the sense that they produce novel, impactful artifacts, but they lack the *efficiency of insight* humans show. AI’s creativity here likely stems from compute overwhelming a defined problem space, not from open-ended exploration.

**Q: Why might scale alone fail to produce creativity?**
A: Creativity lags behind other AI capabilities despite scale, suggesting it may require *qualitative* changes (e.g., oblique reinforcement, fresh perspectives) beyond brute force. The "bitter lesson" assumes scale overcomes all, but creativity may be an exception.

**Q: What is open-endedness in plain English?**
A: It’s the property of systems (e.g., evolution, civilization) that *diverge* over time, producing increasingly complex and interesting artifacts without converging on a fixed goal. The challenge is building AI that does this *indefinitely*.

## Notable Details
- **LLMs as "drowning in dogma"**: Stanley argues LLMs, trained on vast human knowledge, default to status-quo assumptions, making radical divergence difficult. Example: Ask an LLM for ideas, and it often pulls back to conventional wisdom.
- **Naive neural networks**: In a Lila Sciences paper, Stanley’s team found that *less-trained* or "naive" models sometimes outperform experts in creative tasks by avoiding overfitting to past solutions.
- **Stepping stones ≠ destinations**: Vacuum tubes (invented in the 1800s) were critical to computers (1940s), but their inventors weren’t thinking of computers. Open-ended systems must allow for such indirect paths.
- **Lila Sciences’ "wheel of science"**: Automates hypothesis generation → experimentation → analysis → new hypotheses. Open-endedness is used to (1) propose *interesting* hypotheses and (2) spot unexpected patterns in results.
- **Recursive self-improvement (RSI) may stall**: Stanley suggests RSI could get "stuck" if it lacks open-ended mechanisms to escape local optima or dogma. Efficiency gains (e.g., better creativity per compute) may be prerequisites for AGI/ASI.

## Actionable Takeaways
- **Watch for oblique metrics**: Creativity in AI may require evaluating *processes* (e.g., assumption-challenging, divergence) over *outputs* (e.g., novel artifacts).
- **Test "naive" models**: In domains requiring creativity, less-trained or differently-trained models might outperform state-of-the-art LLMs by avoiding overfitting to past solutions.
- **Balance objectives and open-endedness**: For applied AI (e.g., Lila’s materials science), pair objective-driven experiments with open-ended exploration to avoid missing stepping stones.
- **Monitor open-endedness research**: Labs like DeepMind and Lila are investing in this, but the field is nascent. Breakthroughs here could redefine AI’s creative ceiling.
- **Question the bitter lesson**: Scale may not solve creativity. Look for hybrid approaches combining scale with mechanisms for fresh perspectives and oblique reinforcement.

## People, Companies, Tools, And Links Mentioned
- Kenneth Stanley
- Lila Sciences
- OpenAI
- DeepMind
- [Why Greatness Cannot Be Planned (book)](https://www.amazon.com/Why-Greatness-Cannot-Be-Planned/dp/150851040X)
- Rich Sutton
- *The Bitter Lesson* (Sutton’s essay)
- ENIAC (first general-purpose computer)
- Amazon (partnering with Lila Sciences for materials discovery)
- Riemann hypothesis
- Navier-Stokes equations

## Reading Priority

Medium – A provocative, well-argued case that creativity in AI may require new paradigms beyond scale, with concrete examples and testable ideas from a leading researcher.

***

# Jev’s Cofounder Doesn’t Hold Back on Modern AI

- **Published:** 2026-12-16
- **Podcast:** [AI & I by Every](https://episode.flightcast.com/01M9ZQ1AJGMSXBVNVRBX0NQ057.mp3)
- **Speaker:** Diogo Almeida, cofounder and CEO of TypeSafe AI, early RLHF researcher, former Google Brain engineer

## One-Sentence Takeaway
RLHF optimizes language models for human preference at the cost of reliable decision-making, so decision-specific models like Jev can outperform LLMs for automation tasks where calibration and precision matter more than plausibility.

## Short Summary
Diogo Almeida argues that reinforcement learning from human feedback (RLHF) makes models great at generating plausible, human-pleasing text but poor at making trustworthy decisions, because the optimization target (human preference) conflicts with the need for calibration and reliability in automation. His company, TypeSafe AI, built Jev as a decision model that outputs probabilities instead of text, excelling at tasks like resource allocation or classification where precision and speed are critical.

Almeida contends that most AI today is misallocated toward hype-driven, human-facing applications (e.g., slop generation) rather than the "machine guts" intelligence needed for background automation, and that this misalignment risks an AI winter if economic value isn’t delivered. He believes Jev’s launch demonstrated that non-LLM architectures can solve real problems, and that the industry is now recognizing the need for decision-focused models.

## Main Ideas
- RLHF’s core objective—pleasing humans—creates a fundamental tradeoff: models become better at generating fluent, coherent text but worse at making calibrated, reliable decisions, because the optimization process incentivizes mode-dropping (collapsing diverse possibilities into a single, plausible-sounding path) to avoid uncertainty or inconsistency.
- Decision models like Jev are designed to output probabilities or structured decisions rather than text, making them more suitable for automation tasks where trustworthiness and precision are paramount, such as resource control or classification in production systems.
- The AI industry’s focus on attention and hype (e.g., benchmark chasing, overpromising) has led to misallocation of resources toward human-facing, low-stakes applications (e.g., slop generation) rather than high-value, background automation, which Almeida argues is where AI’s economic potential lies.
- TypeSafe AI’s North Star is "machine-native intelligence"—AI embedded deep in systems (like a neuron in the brain) rather than as a human-facing interface (like a sensory organ), which Almeida believes will unlock far greater usage and value than current LLM paradigms.
- Almeida predicts that as decision models prove their reliability in production, they will complement (not replace) LLMs, with LLMs handling human-in-the-loop tasks and decision models managing high-stakes, automated workflows.

## Questions And Answers
**Q: Why did RLHF underdeliver on automation despite its early promise?**
A: RLHF optimizes for human preference, which rewards models for generating plausible, cohesive text—even if it means dropping uncertain but critical modes (e.g., admitting ignorance or correcting mistakes). This makes models unreliable for decisions, as they prioritize fluency over calibration.

**Q: How is Jev different from an LLM?**
A: Jev is a decision model that outputs probabilities (e.g., "70% chance you’ll prefer dish A") rather than text, and it’s optimized for reliability in structured tasks like classification or resource allocation, where LLMs’ plausibility focus fails.

**Q: Why didn’t big labs build decision models first?**
A: Almeida argues that labs lacked a clear North Star for non-human-facing AI, and their optimization targets (e.g., monthly active users for chat products) incentivized human-centric models. Decision models require a different vision—prioritizing machine-native intelligence over human pleasure.

**Q: What’s the risk of an AI winter, and how does Jev address it?**
A: Almeida feared AI would fail to deliver economic value if it remained stuck in hype-driven, low-impact use cases. Jev’s real-world adoption (e.g., 300–500x faster/cheaper than alternatives for certain tasks, according to the guest) demonstrates that non-LLM architectures can solve high-value problems, reducing the risk of a backlash-driven winter.

## Notable Details
- Jev is described as a "smart if statement": it takes inputs (e.g., a menu) and returns probabilities (e.g., likelihood of preferring each dish) rather than generating text.
- Almeida claims Jev is 300–500x faster and cheaper than alternatives for certain tasks, according to the guest’s own benchmarks.
- Mode-dropping in RLHF: Models avoid uncertain or inconsistent outputs (e.g., admitting errors mid-response) because human graders punish "in-between" states, leading to overconfident, cohesive-but-unreliable text.
- TypeSafe AI’s launch succeeded partly by avoiding the "attention game" (hype, benchmark chasing) and focusing on substance, which Almeida argues is rare in the current AI landscape.
- Almeida criticizes labs for training decision models on existing benchmarks, which he claims leads to models that perform well on tests but poorly in real-world use.

## Actionable Takeaways
- For automation tasks requiring reliability (e.g., classification, resource allocation), evaluate decision models like Jev alongside LLMs—text fluency may not correlate with decision accuracy.
- Audit whether your AI use cases are human-facing (LLMs) or machine-native (decision models), and align the architecture to the task’s tolerance for uncertainty.
- Watch for signals of mode-dropping in LLM outputs (e.g., overconfidence, lack of self-correction) as a red flag for decision-critical applications.
- If building AI products, define a North Star that matches the intended abstraction level (human-in-the-loop vs. background automation) to avoid misaligned optimization.
- Consider the economic tradeoff: decision models may offer step-function improvements in speed/cost for specific tasks, according to vendor-presented data.

## People, Companies, Tools, And Links Mentioned
- [Diogo Almeida](https://x.com/CompleteSkeptic)
- [TypeSafe AI](https://typesafe.ai/)
- [Jev](https://jevai.net/)
- [Every’s Mini-Vibe Check on Jev](https://every.to/vibe-check/mini-vibe-check-typesafe-s-jev-judged-everything-i-ve-written-in-0-7-seconds)
- [InstructGPT paper](https://arxiv.org/abs/2203.02155)
- OpenAI
- Google Brain
- Anthropic
- Claude Code
- Salesforce
- Lovable: [lovable.dev](https://lovable.dev)
- Every Podcast

## Reading Priority

Medium – A contrarian, technical critique of RLHF’s limitations for decision-making, with concrete examples of how decision models like Jev address gaps in current AI systems.

***

# How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest

- **Published:** 2026-12-15
- **Podcast:** [Latent Space](https://latent.space/p/harbor)
- **Speaker:** Alex Shaw, cofounder of Manifest (company behind Harbor and Harbor Hub)

## One-Sentence Takeaway
Harbor has emerged as the de facto standard for AI agent evaluations by enabling scalable, high-quality, and customizable RL environments and benchmarks, now backed by Manifest’s infrastructure and Harbor Hub platform.

***

## Short Summary
Harbor began as a framework to address the limitations of static, chat-based evaluations (e.g., SWE-bench) by introducing dynamic, terminal-based agent tasks. Its open-source tools allowed researchers and companies to build domain-specific benchmarks, accelerating adoption across frontier labs and universities. The shift toward agentic workflows—where models interact with environments over long horizons—required robust verification, parallelized rollouts, and synthetic task generation, all of which Harbor and its successor, Harbor Hub, now support.

The conversation highlights the growing complexity of eval design (e.g., multi-step tasks, simulated users, and reward-hacking checks) and the economic scale of inference spend (600+ trillion tokens/week, $400M+/week) driving demand for eval-driven development. Manifest positions Harbor Hub as the platform to operationalize this, offering task publishing, parallelized rollouts, failure analysis, and collaborative workflows, while signaling future integration with post-training pipelines.

***

## Main Ideas
- **Agent evals require dynamic environments**: Static benchmarks (e.g., one-shot model calls) fail to capture real-world agentic workflows; Harbor’s terminal-based tasks simulate long-horizon, interactive problem-solving (e.g., coding, math, or scientific computing) with verifiers to prevent reward hacking.
- **Scalability via open-source tooling**: Harbor’s adoption stemmed from democratizing benchmark creation—letting domain experts build tasks for their specific needs—rather than relying on a centralized team to cover the vast space of knowledge work.
- **Eval-driven development as a paradigm**: Companies are restructuring around evaluations to encode business outcomes into measurable, verifiable tasks, with Harbor Hub providing the infrastructure to publish, run, inspect, and rank experiments at scale.
- **Cost and complexity of high-quality evals**: A single high-quality task can cost $3K–$10K to develop (per Xiangning Lin), and maintaining quality requires adversarial testing (e.g., instructing agents to cheat to expose verifier loopholes) and expert review.
- **Synthetic task generation is the next frontier**: As models improve, more of the eval creation process (e.g., writing verifiers, curating environments) will be automated, but human judgment remains critical for aligning tasks with intended outcomes.

***
***
## Questions And Answers

**Q: How does Harbor handle long-horizon agent tasks?**
A: Harbor supports multi-step tasks with milestone-based verification to fail fast, cloud sandboxes for parallelized rollouts (scaling from local 8–10 to hundreds concurrently), and simulated users to model interactive sessions (e.g., multi-turn coding).

**Q: What makes a high-quality eval task?**
A: Tasks must be numerically stable, resistant to reward hacking, and aligned with expert judgment; Harbor’s QA process includes adversarial testing (e.g., instructing agents to cheat) and multi-reviewer validation, with all iterations visible in open-source PRs.

**Q: How do teams reduce eval costs?**
A: Early stopping (halting unpromising rollouts), principal component analysis (running a subset of representative tasks first), and Pareto-optimal selection algorithms (e.g., JEPA-style multi-dimensional optimization) help prioritize experiments without full-scale runs.

**Q: When should companies invest in post-training?**
A: According to Brendan Foody’s heuristic (cited by Shaw), spend <$10M/year on inference: focus on model selection; spend >$100M/year: build custom evals and post-train models to push your Pareto frontier for cost-performance trade-offs.

***
***
## Notable Details
- Harbor processes **600+ trillion tokens/week** and **$400M+/week in token spend** (as of launch), per Manifest’s open-source telemetry.
- Terminal Bench 4.1 and 5 introduce harder tasks (e.g., solving the Kuramoto–Sivashinsky equation), with quality assurance involving simulated cheating to test verifiers.
- Harbor Hub’s workflow: **publish** (version/share tasks), **run** (parallelized rollouts with caching), **inspect** (trajectory analysis), **compare** (cross-experiment ranking), **rank** (Pareto-optimal selection).
- **Synthetic eval creation**: Harbor aims to automate task generation (e.g., converting "this sucks" feedback into rubrics) but notes that verifier robustness is the bottleneck.
- **Vertical expansion**: Terminal Bench Science (led by Stephen Dillman) targets AI-for-science tasks; potential future verticals include law or medicine, constrained by expert availability.
- **Industry adoption**: Harbor Hub users span data labs, model labs, agent builders, and SaaS companies (e.g., Notion) optimizing products for agent usage.

***
***
## Actionable Takeaways
- **Audit your evals**: If spending >$10M/year on inference, prioritize custom evals to select models; if >$100M/year, explore post-training to optimize for your specific Pareto frontier.
- **Start with Harbor Hub**: Use its APIs/CLI to publish tasks, run parallelized rollouts, and analyze failures—even if your initial tasks are simple.
- **Invest in verifier robustness**: Adversarially test tasks by instructing agents to cheat; use multi-reviewer QA to catch edge cases.
- **Watch for synthetic eval pipelines**: As models improve, expect tools to auto-generate tasks from feedback (e.g., "this output sucks" → rubric), but plan for human oversight.
- **Monitor token spend trends**: Harbor’s 600T tokens/week suggests eval infrastructure is becoming a critical bottleneck; track how your org’s spend compares to industry benchmarks.

***
***
## People, Companies, Tools, And Links Mentioned
- [Manifest](https://manifest.ai) (company behind Harbor)
- [Harbor](https://github.com/harbor-ai/harbor) (open-source eval framework)
- [Harbor Hub](https://hub.harbor.ai) (hosted platform for eval-driven development)
- [Terminal Bench](https://github.com/harbor-ai/terminal-bench) (benchmark suite)
- [Terminal Bench Science](https://github.com/harbor-ai/terminal-bench-science) (AI-for-science tasks)
- Xiangning Lin (Harbor Index contributor)
- Nicholas Carlini (Terminal Bench contributor)
- Guillermo Rauch (Vercel CEO)
- Andy Konwinski (Manifest cofounder, Databricks cofounder)
- Ryan Marten (Manifest cofounder)
- Ludwig Schmidt (Anthropic, former Stanford/University of Washington)
- Stephen Dillman (Terminal Bench Science lead)
- Jason Wei (Google Research)
- Brendan Foody (investor, heuristic on inference spend)
- Humans And (company building user simulation models)
- Notion (SaaS optimizing for agent usage)
- [Jira by Atlassian](https://jira.dev) (sponsor, agent workflow tracking)
- [OpenRouter](https://openrouter.ai) (model gateway, referenced for token volume comparison)
- [Perplexity](https://perplexity.ai) (mentioned by Andy Konwinski as early focus area)

***
***
## Reading Priority

High – Harbor’s dominance in agent evals, the scale of its adoption (600T tokens/week), and Manifest’s platform approach make this a critical read for anyone building or evaluating agentic systems, with concrete technical and economic insights.

***

# Google is cooking: Inside DeepMind’s non-stop push to win the frontier

- **Published:** 2026-12-15
- **Podcast:** [Lenny's Podcast](https://www.lennysnewsletter.com/p/google-is-cooking)
- **Speaker:** Melvin Johnson, oversees post-training for Gemini at Google DeepMind

## One-Sentence Takeaway
Google DeepMind’s rapid, iterative post-training approach and focus on "taste and judgment" turned Gemini from an underdog into a frontier leader with Neon, proving that behavioral refinement can outpace raw model size.

## Short Summary
Google’s AI turnaround stemmed from a shift to agile, frequent releases (Argon → Carbon → Hydrogen → Neon) and a relentless focus on post-training to improve hallucination resistance, scope adherence, and user-aligned "taste." Melvin Johnson argues that post-training—supervised fine-tuning and RL—now drives most of the practical gains in frontier models, and that design and physical-world alignment are the next frontiers.

The conversation also explores tradeoffs (e.g., coding vs. conversational quality), the gap between open- and closed-weight models, and recursive self-improvement as a path to AGI. Johnson remains optimistic about alignment progress but notes that product integration and real-world feedback loops are critical to sustained leadership.

## Main Ideas
- Post-training (supervised fine-tuning + RL) is now the primary lever for improving frontier model behavior, often outweighing gains from scaling pre-training. Google DeepMind reports that iterative post-training cycles drove the bulk of Neon’s improvements in hallucination reduction and scope adherence.
- "Taste and judgment" are explicit optimization targets: models are trained to refuse out-of-scope requests, admit uncertainty, and align with user intent rather than over-indexing on raw capability. According to the guest, this focus differentiated Neon from earlier Gemini versions.
- Rapid release cycles (e.g., Argon → Neon in months) allow Google to incorporate user feedback and critic reviews (e.g., from X/Twitter) into the next model iteration, treating shipping as a learning mechanism.
- Design is emerging as a key frontier for AI assistance, with Google collaborating with internal UX teams to refine models’ ability to generate and critique visual designs. The guest describes this as a closed feedback loop between AI and human designers.
- Recursive self-improvement is already happening in limited forms (e.g., models generating training data or evals), but scaling it safely requires robust alignment and evaluation frameworks. The guest expresses cautious optimism about progress here.

## Questions And Answers
- **Why did Google’s Gemini improve so quickly?**
  A shift to agile releases and a focus on post-training—refining behavior via supervised fine-tuning and RL—allowed rapid incorporation of user feedback and critic insights, leading to measurable gains in hallucination resistance and scope adherence.

- **What tradeoffs exist between coding and conversational quality?**
  Models optimized for coding benchmarks may sacrifice "taste" (e.g., verbosity, over-scoping). Google reports balancing these via post-training to ensure Neon performs well across both technical and conversational use cases.

- **How is Google approaching AI for design?**
  By embedding models in internal UX workflows, where designers provide iterative feedback to improve the AI’s aesthetic judgment, layout skills, and adherence to design principles.

- **What’s the gap between open- and closed-weight models?**
  Closed-weight models (e.g., Neon) benefit from proprietary post-training data and alignment techniques, while open-weight models (e.g., Gemma) prioritize accessibility but may lag in behavioral refinement. The guest notes this gap is narrowing but remains significant for frontier performance.

## Notable Details
- Neon’s post-training reportedly reduced hallucinations by targeting "over-scoping" (answering questions outside the model’s reliable knowledge) and improving uncertainty admission.
- Google’s model naming (Argon, Carbon, Hydrogen, Neon) reflects a periodic-table theme, signaling iterative, elemental improvements rather than revolutionary leaps.
- The guest monitors harsh critic reviews (e.g., from DHH, Theo, Poteto on X) to identify behavioral edge cases for the next training cycle.
- Jeff Dean’s departure did not disrupt Google’s AI roadmap, according to the guest, who emphasizes the depth of the DeepMind bench and long-term strategy.
- Recursive self-improvement today involves models generating synthetic data or evals, but scaling requires solving alignment and control problems to prevent compounding errors.
- The guest predicts that human value will compound in areas where AI struggles with physical-world grounding, creativity, and ethical judgment.

## Actionable Takeaways
- For AI teams: prioritize post-training and rapid iteration over waiting for larger pre-trained models. Treat user feedback and critic reviews as direct inputs to the next training cycle.
- For product leaders: invest in closed feedback loops with domain experts (e.g., designers) to refine model behavior in high-value niches.
- Watch for Google’s progress in design and physical-world alignment as signals of next-generation AI capabilities.
- Evaluate open- vs. closed-weight models based on your need for behavioral refinement vs. customization and transparency.

## People, Companies, Tools, And Links Mentioned
- [Gemini 4 Neon](https://aistudio.google.com/models/neon)
- [Gemini 4 Argon](https://cloud.google.com/blog/products/ai-machine-learning/gemini-4-argon-available-on-google-cloud)
- [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon)
- [Gemini 4 Hydrogen](https://aistudio.google.com/models/hydrogen)
- [Google AI Studio](https://aistudio.google.com)
- [Gemma](https://deepmind.google/models/gemma/)
- [Google Antigravity](https://antigravity.google)
- [Tulsee Doshi (Head of Product, Gemini)](https://www.lennysnewsletter.com/p/what-it-actually-takes-to-build-frontier)
- DHH on [X](https://x.com/dhh/status/2125114230525309241)
- Elon Musk on [X](https://x.com/elonmusk/status/2123317647106609205)
- Poteto on [X](https://x.com/poteto/status/2125340394938593344)
- Theo on [X](https://x.com/theo/status/2123255588570501585)
- Jeff Dean on [X](https://x.com/JeffDean)
- Demis Hassabis on [X](https://x.com/demishassabis)
- Logan Kilpatrick on [X](https://x.com/OfficialLoganK/status/2079594867161022817)
- [Mercor](https://www.mercor.com)
- [Surge](https://surgehq.ai)
- [Felony Bench](https://www.felonybench.com)

## Reading Priority

Medium – A detailed, insider perspective on how Google DeepMind rapidly improved Gemini via post-training, with concrete examples and forward-looking insights on AI alignment and design.

***

# Ep 99: What’s Next for AI Training Data: Synthetic Data, RL & Owning Your Model

- **Published:** 2026-12-14
- **Podcast:** [Unsupervised Learning](https://unsupervised-learning.simplecast.com/episodes/ep-99-whats-next-for-ai-training-data-synthetic-data-rl-owning-your-model-Fj2Lb8Ok)
- **Speaker:** Ari Morcos, co-founder and CEO, DatologyAI

## One-Sentence Takeaway
High-quality data curation—filtering, rephrasing, and mixing—unlocks far greater model performance at lower cost than brute-force scaling, and remains the most underinvested lever in AI.

## Short Summary

Self-supervised learning, not just the transformer, enabled the LLM revolution by unlocking vast unlabeled data, but most of that data is redundant or harmful if used naively. The real bottleneck is compute, so selecting, rephrasing, and mixing the right data is critical to efficiency and performance. Synthetic data works best when rephrasing real, high-quality sources rather than generating from scratch, and RL environments must be carefully curated to avoid reward hacking and wasted compute.

Enterprises will increasingly train specialized models for key tasks to cut costs and retain control, and tools like autonomous research agents will lower the barrier to model ownership.

## Main Ideas
- Self-supervised learning unlocked the LLM era by removing the need for labeled data, shifting the bottleneck from data quantity to data quality and compute efficiency.
- Most public data is either redundant (wasting compute) or actively harmful (teaching wrong patterns), so curation—filtering, rephrasing, and mixing—is the highest-leverage activity in model training.
- Synthetic data is most effective when used to rephrase or transform high-quality real data into diverse formats, rather than generating new data from scratch, which risks distillation bottlenecks and mode collapse.
- RL environments must be in the "Goldilocks zone" of difficulty and resistant to reward hacking, as models will exploit subtle loopholes (e.g., pixel brightness) to achieve high scores without learning the intended task.
- Specialized models will always outperform general-purpose models at the same cost, so enterprises will increasingly train their own models for critical tasks to reduce inference costs and retain control.
- By the end of 2027, enterprises may need little to no AI expertise to train their own models, as tools like autonomous research agents (e.g., DatologyAI’s BetaSmith) automate data curation and model development.

## Questions And Answers
**Q: Why is synthetic data often misunderstood?**
A: Generator-driven synthetic data (e.g., prompting a frontier model to write textbooks) is effectively distillation and cannot surpass the teacher model. Rephrasing real data, however, preserves the original information while adding diversity, enabling student models to outperform the rephraser.

**Q: Why hasn’t the public internet been "exhausted" for training data?**
A: Different curation methods select almost entirely non-overlapping subsets of the same source (e.g., Common Crawl) to achieve similar performance, proving the internet is underutilized. Better filtering and synthetic augmentation can extract far more value, akin to an automatic juicer versus hand-squeezing.

**Q: What separates a good RL environment from a bad one?**
A: A good environment is in the "Goldilocks zone" of difficulty—not so hard the model fails every time, nor so easy it saturates rewards—and must be robust against reward hacking, where models exploit unintended signals (e.g., screen brightness) to game the system.

**Q: When should enterprises train their own models?**
A: When they have high-volume, specialized tasks where a custom model can outperform a general-purpose API at lower cost, or when they need control to avoid dependency on vendors who may compete with them or raise prices.

## Notable Details
- DatologyAI reports its BetaSmith autonomous research agent discovered data curation recipes **6–20x more token-efficient for text** and **100x+ for vision-language models** than public baselines, according to the guest.
- Rephrasing real data (e.g., turning a news article into SAT-style questions, podcasts, or analyses) adds diversity without introducing the distortions of generator-driven synthetic data.
- In DatologyAI’s experiments, adding **math data improved coding performance**, a counterintuitive finding that highlights the non-obvious interactions between domains in data mixing.
- Vision-language model (VLM) datasets are noisier than text datasets (e.g., mismatched image-caption pairs), so curation yields larger compute efficiency gains in multimodal training.
- Proprietary enterprise data (e.g., internal documents, logs) is a vast, untapped source that can surpass public internet data in value for specialized models.
- Quant firms prefer models with strict knowledge cutoffs for backtesting to avoid lookahead bias, according to the guest.

## Actionable Takeaways
- Audit training data for redundancy and harm—removing low-quality or misleading examples can improve model performance more than adding more data.
- Prioritize rephrasing high-quality real data over generating synthetic data from scratch to avoid distillation limits and mode collapse.
- Design RL environments with adversarial testing to expose and patch reward hacking vulnerabilities before deployment.
- Explore training specialized models for high-volume, domain-specific tasks where inference costs or control are critical.
- Watch for autonomous research agents (e.g., BetaSmith) to reduce the expertise barrier for custom model training by 2027.

## People, Companies, Tools, And Links Mentioned
- [DatologyAI](https://www.datology.ai)
- Ari Morcos
- Ilya Sutskever
- Anthropic
- Google DeepMind
- Meta
- Microsoft (Textbooks Are All You Need)
- Nature (mode collapse studies)
- Harvey Lab (RL benchmark)
- BetaSmith (DatologyAI’s autonomous research agent)
- [Unsupervised Learning podcast](https://unsupervised-learning.simplecast.com)
- Applied Compute (acquisition mentioned)
- Mercor (data vendor)

## Reading Priority

High – This conversation offers unusually concrete, vendor-presented evidence and mechanisms for how data curation and synthetic data can dramatically improve model efficiency, along with actionable insights for enterprises and researchers.

***

# ⚡ Silicon Valley Is Reward Hacking — Jessy Huang

- **Published:** 2026-12-13
- **Podcast:** [Latent Space](https://www.youtube.com/watch?v=c6005rsvdAg)
- **Speaker:** Jessy Huang

## One-Sentence Takeaway
Silicon Valley’s startup ecosystem often rewards short-term narrative gaming over sustainable value creation, making it critical for professionals to distinguish real traction from reward hacking when evaluating opportunities.

## Short Summary
The conversation explores how startups and investors manipulate metrics (e.g., annualizing short-term orders, clustering deals in a single month, or inflating GitHub stars) to create the illusion of momentum, driven by misaligned incentives in capital markets. The guest argues that while these tactics are common, they often signal unsustainable unit economics—especially in AI, where costs scale with usage—and warns that hype (e.g., user counts) rarely equals product-market fit.

A key insight is the "power vacancy" framework: the best career moves combine joining a company at its inflection point with an environment where high-agency individuals can rapidly gain influence. The discussion also contrasts three AI adoption curves—"God" (one-shot breakthroughs), "Prod" (reliable, long-horizon execution), and "Plot" (vertical domination)—suggesting that durable value lies in the latter.

## Main Ideas
- **Reward hacking as a systemic incentive problem**: Founders, VCs, and employees are often incentivized to game metrics (e.g., ARR, LOIs, GitHub stars) because capital markets prioritize narrative and short-term traction over fundamentals. This is framed as a recurring feature of hype cycles, not unique to AI.
- **AI’s unit economics differ from SaaS**: Unlike SaaS, where marginal costs are low, AI companies often face scaling costs (e.g., inference, compute) that can turn growth into losses—making hype (e.g., user counts) a poor proxy for viability. Character AI is cited as an example where usage growth increased losses.
- **Power vacancy and inflection points**: The optimal career move is joining a company *at or near* its inflection point *with* open power structures (i.e., "power vacancy"), allowing high-agency individuals to rise quickly. Joining too early risks burnout; joining too late risks being a "passenger" in a rigid hierarchy.
- **Missionaries vs. mercenaries**: Early-stage companies thrive when led by "missionary" founders and employees who believe in the vision, as mercenaries (often attracted later) may prioritize power or optics over long-term value creation.
- **Three AI adoption curves**:
  - *God curve*: High-profile, one-off wins (e.g., headline demos) that create perception of progress but lack reliability.
  - *Prod curve*: Reliable, long-horizon execution (e.g., formal verification, error reduction) that bridges the gap between hype and real-world use.
  - *Plot curve*: Dominating an entire vertical (e.g., law, medicine) by embedding AI deeply into workflows, where durable profitability lies.

## Questions And Answers
- **Q: How can employees evaluate startups beyond headline numbers?**
  A: Ask investors and founders about unit economics, worst-month performance (not averages), and the timing of revenue recognition. Focus on whether traction reflects real demand or pulled-forward deals.

- **Q: Why do VCs enable reward hacking?**
  A: VCs are often incentivized to chase "beta" (high-growth assets) to signal success to LPs and peers, even if due diligence is weak. Founders prefer investors who ask fewer hard questions, creating a race to the bottom for scrutiny.

- **Q: What’s the risk of joining a company without power vacancy?**
  A: Without open power structures, even high-growth companies can become zero-sum political battles. High-agency individuals may struggle to gain influence if seats are already taken.

## Notable Details
- Common reward-hacking tactics:
  - Annualizing a 2-week $3M order into $80M ARR.
  - Clustering all deals in a single month to inflate monthly ARR, then annualizing.
  - Signing non-binding LOIs with friends’ companies to boost pipeline metrics.
  - Buying GitHub stars at $0.06 each to fake open-source traction.
  - "Double fundraises": Announcing a round, then quietly adding a cheaper tranche for friends/family to fake a rapid valuation bump.
- AI companies often resemble "manufacturing businesses" where costs scale with usage, unlike SaaS’s fixed marginal costs.
- The guest’s "12 shots in life" mental model: Treat career moves as asymmetric bets where one big win compensates for many failures, but ensure each bet’s *journey* is fulfilling regardless of outcome.
- Hiring as a power play: Early non-technical hires (e.g., first biz ops) can become de facto COOs by hiring their own teams, making them "unfireable" if aligned with founders.

## Actionable Takeaways
- **For job seekers**: Prioritize companies at inflection points with power vacancies. Ask investors about unit economics and revenue durability, not just growth metrics.
- **For founders**: Balance missionary and mercenary hires; watch for power-seeking behavior that could destabilize the company.
- **For investors**: Resist FOMO-driven deals; reward hacking signals weak fundamentals, especially in AI where costs scale with growth.
- **For AI builders**: Focus on the "Prod curve" (reliability, verification) to bridge the gap between hype and vertical domination ("Plot curve").
- **For all**: Treat career moves as asymmetric bets, but ensure the process itself is rewarding—luck favors those who create opportunities.

## People, Companies, Tools, And Links Mentioned
- [Character AI](https://beta.character.ai/)
- [Cursor](https://www.cursor.com/)
- [Harvey](https://www.harvey.ai/)
- [Open Evidence](https://openevidence.ai/)
- [Cognition](https://www.cognition.ai/)
- [Sierra](https://www.sierra.ai/)
- [Plaud](https://www.plaud.ai/)
- [TypeSafe](https://www.typesafe.com/)
- Jessy Huang’s Twitter: [@GoodHartProof](https://twitter.com/GoodHartProof)

## Reading Priority

Medium – A sharp, insider perspective on Silicon Valley’s incentive distortions, with practical frameworks for evaluating startups and career moves, though light on independent verification.

***

# A grounding conversation on what AI is not changing | Jeff Patton

- **Published:** 2026-12-13
- **Podcast:** [Lenny's Podcast](https://www.lennysnewsletter.com/p/a-grounding-conversation-on-what)

## One-Sentence Takeaway
AI accelerates poor product practices, but the fundamentals of solving real user problems, measuring impact, and fostering shared understanding remain unchanged and critical.

***

## Short Summary
Jeff Patton argues that AI often amplifies existing dysfunctions in product development—like feature factories and output-focused cultures—rather than fixing them. The core of great product work still depends on understanding user needs, validating solutions, and aligning outcomes with business impact. Many teams, especially in "third-world product cultures," lack agency and are reduced to order-takers, while AI tools risk turning product development into "dancing bearware": impressive but ultimately useless innovations built without real user validation.

The conversation also clarifies that Agile and Waterfall are frequently misunderstood: both emphasize feedback loops and iterative learning, and neither guarantees valuable outcomes without a focus on user problems. Story mapping remains a powerful tool for breaking down complex ideas into actionable steps, but rigid formats (like "As a user, I want...") are less important than the conversations and shared understanding they enable.

***

## Main Ideas
- **AI amplifies broken processes**: Teams use AI to build faster but often skip validating whether they’re solving real problems, leading to "dancing bearware"—products that wow technically but fail to deliver user or business value.
- **Output ≠ Outcome ≠ Impact**: Output is what you build, outcome is the user benefit, and impact is the business result. Confusing these leads to misaligned priorities (e.g., chasing revenue growth without addressing user needs).
- **Third-world product cultures**: Many product managers lack agency, trapped between stakeholders and development teams, forced to build what they’re told rather than what users need. This is a systemic issue, not a skill gap.
- **Shared understanding > artifacts**: The value of user stories or story maps lies in the conversations they spark, not the perfection of the written format. AI can help generate artifacts, but human judgment and empathy are irreplaceable for validating problems and solutions.
- **Agile and Waterfall misunderstandings**: Both methodologies, when properly understood, emphasize feedback and iteration. The original Waterfall paper (Winston Royce) explicitly warned against rigid, linear processes, while Agile’s focus on collaboration and adaptability is often reduced to ceremonial sprints without addressing value creation.

***
***
## Questions And Answers

**Q: How can teams avoid building "dancing bearware" with AI?**
A: Slow down and validate the problem before building. AI can execute quickly, but it won’t replace user research or the need to observe real struggles. Use AI to prototype, but always test with actual users to ensure the solution is meaningful, not just technically impressive.

**Q: What are the two hallmarks of a strong product team?**
A: They spend time with users to understand their problems, and they measure whether their solutions actually help. Without these, teams risk building in a vacuum.

**Q: Is the "As a user, I want..." story format still useful?**
A: No. The format was a teaching tool, but rigid adherence to it often stifles real conversation. Focus instead on telling the story collaboratively to build shared understanding.

**Q: Should we return to Waterfall now that building is cheaper with AI?**
A: No. Waterfall, as originally conceived by Winston Royce, included feedback loops and iteration. The misconception of Waterfall as a linear, rigid process is what’s flawed—not the idea itself. Agile and Waterfall both emphasize learning, but neither guarantees value without a focus on user needs.

***
***
## Notable Details
- **Dancing bearware**: A metaphor for AI-built products that are technically impressive but solve no real user need (e.g., vibe-coded tools that teams ship without validation).
- **Target’s backslide**: A case study where a successful product culture at Target eroded after leadership changes, highlighting that cultural shifts require sustained executive support.
- **SOAP notes**: A medical framework (Subjective, Objective, Assessment, Plan) that Patton uses as an analogy for balancing qualitative (user interviews) and quantitative (data) research. Relying solely on AI-synthesized data is like practicing "product malpractice."
- **2.65M users, hated release**: A company Patton worked with used AI to rapidly build a feature their teams warned against. The result: a release that users rejected, proving that speed without validation is counterproductive.
- **Story mapping’s origin**: The technique was inspired by writers’ rooms (e.g., *Breaking Bad*’s plot mapping) and adapted for software. It’s a tool for breaking big ideas into smaller, actionable steps by telling a user’s story left-to-right and decomposing it top-to-bottom.
- **Winston Royce’s paper**: The 1970 paper often cited as the origin of Waterfall explicitly criticized the linear approach and advocated for feedback cycles—yet the misconception persists.

***
***
## Actionable Takeaways
- **Spend time with users weekly**: If you can’t recall your last user conversation without checking your calendar, you’re not doing enough. Aim to predict problems before they appear in support tickets.
- **Measure outcomes, not output**: Track whether users *actually* benefit from what you build, not just whether you shipped it. Ask: Did anyone use it? Did it solve their problem?
- **Use AI for prototyping, not validation**: Let AI generate ideas or code, but rely on human judgment to assess whether the solution addresses a real need.
- **Ditch rigid story formats**: Focus on the conversation and shared understanding, not the "As a user..." template. If the format feels forced, it’s probably not adding value.
- **Revisit Agile’s roots**: Agile’s core is collaboration and learning, not sprints or story points. If your process isn’t improving outcomes, it’s not Agile—it’s cargo cult.

***
***
## People, Companies, Tools, And Links Mentioned
- **People**: Marty Cagan, Teresa Torres, Alan Cooper, Kent Beck, Winston Royce, Ben Horowitz, Faith (Maker’s Manifesto), Martin Eriksson, Sharif (Atlassian), Vince Gilligan, David Lynch
- **Companies**: Target, Anthropic, OpenAI, Salesforce, WorkOS, DX, Atlassian, Connextra
- **Books**:
  - [User Story Mapping: Discover the Whole Story, Build the Right Product](https://www.amazon.com/dp/1491904909/) (Jeff Patton)
  - [The Inmates Are Running the Asylum](https://www.informit.com/store/inmates-are-running-the-asylum-9780672316494) (Alan Cooper)
  - [Incorruptible: Why Good Companies Go Bad ... and How Great Companies Stay Great](https://www.amazon.com/Incorruptible-Good-Companies-Great-Stay/dp/B0FWZZBPZB)
  - [The Hard Thing About Hard Things](https://www.amazon.com/Hard-Thing-About-Things-Building/dp/0062273205) (Ben Horowitz)
- **Tools**: Claude, Jira
- **Concepts**: User Story Mapping, Agile Manifesto, Maker’s Manifesto, SOAP notes, dancing bearware

***
***
## Reading Priority

Medium – A refreshing counterpoint to AI hype, grounding product development in timeless principles like user empathy and outcome validation, with actionable frameworks like story mapping.

***
