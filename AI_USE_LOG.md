# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Assignment 2
- Student name: , Wong Zi Ning
- Matric no: , A24CS0313
- Group ID: G08
- AI level: 2
- Tools cited: <UTM format, e.g. OpenAI (2026). ChatGPT (GPT-5). Retrieved 12 October 2026 from https://chat.openai.com>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: <Date and time of the interaction>
- Tool: <Tool name, version, access date and URL (UTM citation format)>
- Purpose: <One of: explain, hint, review, debug, generate-code, generate-text, tests-plan, other>
- Prompt: <The exact prompt you typed (paste it)>
- Output: <What the AI gave back, in 1 to 3 lines (attach the full text if you used it)>
- Verified by: <How you checked it: ran pytest, read the docs, compared with data, asked lecturer>
- My change: <What you accepted, rejected or rewrote, and why>
- Used in: <File and function, or report section, where it ended up (or 'not used')>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->

## Entry 1 – WONG ZI NING

- Date: 17 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved 17 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: Guide me through implementing metadata merging and group summary functions.
- Output: Suggested Pandas implementations for metadata validation, merging and grouped statistics.
- Verified by: Reviewed the code against the requirements and ran Ruff successfully.
- My change: Integrated the suggested implementations into the starter code.
- Used in: src/a2_expression.py (with_metadata and group_summary).

## Entry 2 – WONG ZI NING

- Date: 17 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved 17 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: Help me implement CSV export functions according to the assignment requirements.
- Output: Suggested implementations for directory creation, CSV export and numerical rounding.
- Verified by: Code review and Ruff checks.
- My change: Integrated both export functions into the existing code.
- Used in: src/a2_expression.py (to_csv and export_ranking).

## Entry 3 – WONG ZI NING

- Date: 17 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved 17 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: How can I write and run unit tests for my assigned functions?
- Output: Suggested three pytest tests covering metadata validation, group statistics and CSV exports.
- Verified by: Ran pytest and Ruff. Ruff passed, but functional tests are pending the core dataset implementation.
- My change: Added the suggested tests and corrected formatting issues.
- Used in: tests/test_a2_expression.py.

## Entry 4 - ALLISYA MAISARAH BINTI SURAIZAL

- Date: <18 December 2026 >
- Tool: <Google (2026). Gemini. Retrieved 18 December 2026 from https://gemini.google.com>
- Purpose: <explain>
- Prompt: <for unit test and hand calculation part, how do i know how to do the hand calculation?>
- Output: <Provided a 4-step walkthrough using a tiny 4-sample dataset to compute group means, sample variances, log2_fold_change, and the Welch t_stat, and showed how to assert those values with pytest.approx.>
- Verified by: <Re-calculated the mean, variance, log2_fold_change, and Welch t_stat by hand and ran python -m pytest>
- My change: <Accepted the 4-step calculation method and adapted the example values into a simpler unit test matching my group's test style.>
- Used in: <tests/test_a2_expression.py>

## Entry 5 - ALLISYA MAISARAH BINTI SURAIZAL

- Date: <18 December 2026>
- Tool: <Google (2026). Gemini. Retrieved 18 December 2026 from https://gemini.google.com>
- Purpose: <explain>
- Prompt: <can we not do branch and just straight push to main?>
- Output: <Explained that pushing directly to main is allowed under the R12 Git rubric as long as each member sets their own user.name/email, makes at least 3 commits, runs git pull before pushing, coordinates with the group to avoid merge conflicts, and documents the rule in GROUP_CONTRACT.md.>
- Verified by: <Checked the Assignment 2 brief (R12 Git contribution requirements) and reviewed the team's GitHub branch and commit history.>
- My change: <Accepted the recommendation and updated Section 5 of GROUP_CONTRACT.md to accurately reflect that teammates use branches while my commits are pushed directly to main.>
- Used in: <GROUP_CONTRACT.md (Section 5: Rules for Git and for code)>

## Entry 6 - ALLISYA MAISARAH BINTI SURAIZAL

- Date: <18 December 2026>
- Tool: <Google (2026). Gemini. Retrieved 18 December 2026 from https://gemini.google.com>
- Purpose: <explain>
- Prompt: <can you draft how can i do rank_genes part?>
- Output: <Provided a 6-step plan to implement rank_genes() using NumPy boolean masks, group mean, log2 fold change, Welch t-statistic, sorting by t_stat with alphabetical tie-breaking, and top_n slicing, plus a checklist for testing and linting.>
- Verified by: <Cross-checked every step and formula against the rank_genes docstring in src/a2_expression.py and the Assignment 2 brief, then ran python -m pytest and ruff check src.>
- My change: <Accepted the 6-step structure and wrote the implementation inside src/a2_expression.py so it passes all unit tests.>
- Used in: <src/a2_expression.py (rank_genes)>

