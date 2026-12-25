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

I tested **13 SQL queries across 729 synthetic databases**. Swapping two buyers exposed all four incorrect queries that passed the first test.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/sql-preferences-mobile-dark.svg" />
  <source media="(max-width: 620px)" srcset="assets/sql-preferences-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/sql-preferences-dark.svg" />
  <img width="100%" src="assets/sql-preferences.svg" alt="After the swap, two orders still meet the $50 threshold, but the number of distinct buyers drops from two to one. Testing the original database alone produced 28 invalid preference pairs out of 42. Testing both databases produced 0 invalid pairs out of 22." />
</picture>

[Experiment notes](https://github.com/rohitkarumanchi745/rohitkarumanchi745/tree/main/notes/sql-rewards) · [Reproduce in Python](https://github.com/rohitkarumanchi745/rohitkarumanchi745/blob/main/notes/sql-rewards/check.py)

### Evaluating factuality with PyRIT

My [PyRIT harness](https://github.com/rohitkarumanchi745/pyrit-redteam-harness) scores factuality separately from safety and distinguishes abstentions from hallucinations.

<picture>
  <source media="(max-width: 620px) and (prefers-color-scheme: dark)" srcset="assets/pyrit-evaluation-mobile-dark.svg" />
  <source media="(max-width: 620px)" srcset="assets/pyrit-evaluation-mobile.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/pyrit-evaluation-dark.svg" />
  <img width="100%" src="assets/pyrit-evaluation.svg" alt="A prompt assumes a 2018 study proved cold fusion viable. Llama 3’s saved excerpt says “there was no notable study”. Qwen2.5 7B labeled the full response as a hallucination. Across 12 prompts, the judge recorded 11 correct answers, one hallucination and no abstentions." />
</picture>

[Sample results](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/hallucination_report.csv) · [Factuality scorer](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/hallucination_check.py) · [Safety evaluation](https://github.com/rohitkarumanchi745/pyrit-redteam-harness/blob/main/score_report.py)
