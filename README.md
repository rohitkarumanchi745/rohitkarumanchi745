# Rohit Karumanchi

I work on **LLM post-training for tool use**. My focus is reward design, preference learning, and evaluation for text-to-SQL agents. I’m especially interested in how to distinguish a good tool call from a lucky one.

[Website](https://rohitkarumanchi.com) · [Email](mailto:rkkarumanchi98@gmail.com)

## Current research

*[Borrowed Watch](https://github.com/rohitkarumanchi745/borrowed-watch) — Learning When to Correct and When to Preserve Information Through Preference Optimization*

Investigating whether preference optimization can teach language models to correct inaccurate records while preserving valid information through supervised fine-tuning, DPO and counterfactual evaluation.

## Selected work

### [Ken](https://studio-production-ac35.up.railway.app/) · Post-training for SQL agents

I integrated [Microsoft Agent Lightning](https://github.com/microsoft/agent-lightning) so Ken can update a rollout’s reward when a verified query or user feedback changes the verdict.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/ken-rewards-mobile-dark.svg" />
  <source media="(max-width: 620px)" srcset="assets/ken-rewards-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/ken-rewards-dark.svg" />
  <img width="100%" src="assets/ken-rewards.svg" alt="Example from Ken’s tests. The agent counted all 2,785 orders and missed the six-unit filter. A verified query returned 243. Ken revised the reward from 0.75 to 0.00 on the same Agent Lightning rollout." />
</picture>

<details>
<summary>Pipeline recovery and BitNet fine-tuning (SFT and DPO)</summary>

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/ken-training-mobile-dark.svg" />
  <source media="(max-width: 620px)" srcset="assets/ken-training-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/ken-training-dark.svg" />
  <img width="100%" src="assets/ken-training.svg" alt="For a failed Airflow task, Agent Lightning proposes a repair. Ken checks the fix and rewards the actual outcome. A separate BitNet trainer uses verified SQL for SFT and corrections for DPO, then tests candidate adapters for accuracy and safety." />
</picture>

I built Ken’s BitNet LoRA trainer to learn from verified tool calls through **supervised fine-tuning (SFT)** and from human SQL corrections through **direct preference optimization (DPO)**.

</details>

### When the wrong SQL gets the right answer

This experiment compares 13 SQL queries across 729 synthetic databases. On the first database, four incorrect queries returned the right answer, producing **28 invalid preference pairs out of 42**. Swapping the buyers on two orders exposed all four errors.

[Experiment notes](https://github.com/rohitkarumanchi745/rohitkarumanchi745/tree/main/notes/sql-rewards) · [Reproduce in Python](https://github.com/rohitkarumanchi745/rohitkarumanchi745/blob/main/notes/sql-rewards/check.py)

### Evaluating factuality with PyRIT

My [PyRIT harness](https://github.com/rohitkarumanchi745/pyrit-redteam-harness) scores factuality separately from safety and distinguishes abstentions from hallucinations. In [one example](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/hallucination_report.csv), the judge flagged a hallucination even though the response starts by disputing the existence of a supposed cold fusion study.

[Scorer](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/hallucination_check.py) · [Safety evaluation](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/score_report.py)
