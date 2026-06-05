# Walkthrough Script: Better CLI Alarm Clock

**Duration:** ~5 Minutes
**Target Audience:** Hiring Manager / Engineering Panel

---

## 0:00 - Introduction & Discovery (The "Why")
"Hi everyone, I'm excited to walk you through the Better Alarm CLI. 
When I received the prompt, my first step wasn't to write code. Instead, I put on my product engineer hat. I started with a blank `engineering-journal.md` and explicitly documented my questions: Who is the user? Does this need multi-device sync? What is the core value loop?

I scoped this specifically as a single-user, local terminal utility for focused engineers. From there, I drafted my `requirements.md` and `assumptions.md`. I wanted to demonstrate that building the right thing matters just as much as building it well."

## 1:30 - Architecture & AI Collaboration (The "How")
"Because I firmly established the scope as a local utility, making architectural decisions became much simpler. 

I leaned heavily on an AI pair-programmer to bounce ideas around, and I've detailed this in the `ai-collaboration.md` file. For instance, the AI strongly suggested using SQLite and `APScheduler`—tools I am very familiar with. But I rejected those suggestions. A senior engineer knows that dependencies are liabilities. For a local CLI tool, a robust JSON layer with automatic backups (`failure-analysis.md`) and a simple background thread provide the exact same product value without the ceremony of database migrations or heavy worker queues. 

I did, however, accept the AI's help in generating `pytest` scaffolding and boilerplate dataclasses, which allowed me to ship faster. The one significant dependency I adopted was `dateparser`, specifically because natural language parsing is an edge-case minefield where a proven library adds massive product value."

## 3:15 - Live Demo (The "What")
*(Screen share the terminal)*
"Let's look at the product.

I'll run `better-alarm add 'in 2 minutes' -c 'Screen Break'`. You can see the `Typer` framework provides clean, type-safe argument handling, and the natural language parsing works perfectly.

But what I'm most proud of are two self-documenting features I built in to demonstrate engineering transparency:
I'll run `better-alarm explain`. This prints out the core architectural choices and tradeoffs right in the terminal, so the system explicitly states its own constraints. 
Next, I'll run `better-alarm doctor`. This executes a health check verifying storage access, database validity, logging, and backup file status. This is the kind of operational thinking I bring to production systems.

Finally, in this bottom pane, I'll run `better-alarm start`. This spins up the lightweight background scheduler thread, polling our JSON state, and in a moment, our alarm will trigger."

## 4:30 - Testing & Wrap Up
"The core logic is covered by unit and integration tests achieving over 80% coverage. 
I believe this submission demonstrates my ability to navigate ambiguous requirements, validate AI output through a lens of pragmatism, and build clean, robust Python architectures. 
Thank you, I'd love to answer any questions."
