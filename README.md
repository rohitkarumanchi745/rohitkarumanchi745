# Rohit Karumanchi

I work on **LLM post-training for tool use**. My focus is reward design, preference learning, and evaluation for text-to-SQL agents. I’m especially interested in how to distinguish a good tool call from a lucky one.

[Website](https://rohitkarumanchi.com) · [Email](mailto:rkkarumanchi98@gmail.com)

## Current research

*[Borrowed Watch](https://github.com/rohitkarumanchi745/borrowed-watch) — Learning When to Correct and When to Preserve Information Through Preference Optimization*

Investigating whether preference optimization can teach language models to correct inaccurate records while preserving valid information through supervised fine-tuning, DPO and counterfactual evaluation.

## Selected work

### Fine-tuning BitNet for text-to-SQL

For [Ken](https://studio-production-ac35.up.railway.app/), I built a training pipeline for BitNet LoRA adapters. It turns verified tool calls into examples for supervised fine-tuning (SFT) and human SQL corrections into preference pairs for direct preference optimization (DPO). The trainer skips conflicting preferences and checks candidate adapters against the base model for task performance and safety.

### When the wrong SQL gets the right answer

This experiment compares 13 SQL queries across 729 synthetic databases. On the first database, four incorrect queries returned the right answer, producing **28 invalid preference pairs out of 42**. Swapping the buyers on two orders exposed all four errors.

[Experiment notes](https://github.com/rohitkarumanchi745/rohitkarumanchi745/tree/main/notes/sql-rewards) · [Reproduce in Python](https://github.com/rohitkarumanchi745/rohitkarumanchi745/blob/main/notes/sql-rewards/check.py)

### Evaluating factuality with PyRIT

My [PyRIT harness](https://github.com/rohitkarumanchi745/pyrit-redteam-harness) scores factuality separately from safety and distinguishes abstentions from hallucinations. In [one example](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/hallucination_report.csv), the judge flagged a hallucination even though the response starts by disputing the existence of a supposed cold fusion study.

[Scorer](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/hallucination_check.py) · [Safety evaluation](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/score_report.py)

## Background

I’m a software engineer at **Neiman Marcus Group**, where I lead 18 engineers across two teams working on distributed data systems. I hold a master’s in software engineering from the University of Texas at Dallas.
