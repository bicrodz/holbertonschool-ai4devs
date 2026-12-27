# Workflow Baseline

## Current IDE Setup
- **Computer**: MacBook Air (Apple Silicon) with macOS and the zsh terminal
- **IDE**: VS Code 1.151.1
- **AI assistants**: GitHub Copilot (Free plan) inside VS Code, and Claude in a separate chat
- **Main extensions**: Python, Pylance, Prettier, Live Server and SQL Server
- **Languages and tools**: Python 3.9.6, Node.js 26.15.0, Git and GitHub

## Current Workflow
1. Read the task on the intranet.
2. Send the task to Claude, which prepares the files and the commands in one block.
3. Paste the block in the terminal. It creates the files, runs the checks and makes the commit.
4. Compare the output with the expected result and send any error back to the chat.
5. Run `git push`.

## Pain Points
- **Switching between windows**: the task, the chat and the terminal are in different places, so every task and every output is copied by hand.
- **Long command blocks are fragile**: a block that was cut off when it was copied left the terminal waiting at `heredoc>`, and nothing was created.
- **Repetitive manual steps**: every task repeats the same work of updating the README, running the checks, making the commit and reviewing the output.
- **AI not integrated in the editor**: Copilot suggestions were turned off for Python, so most of the AI help came from outside the IDE.

## Productivity Metrics
Measured on 2026-12-27 from the Git history of my Holberton repositories (last 28 days, 159 commits).

| Metric | Value |
|---|---|
| Weekly commits (average of the last 4 weeks) | 39.8 |
| Commits in the last 7 days | 11 |
| Average time per task | 3 min |
| Commits that fix previous work | 5 of 159 (3%) |

**How they were measured**:
- The time per task is the average time between two commits of the same repository, without the breaks longer than 60 minutes (152 intervals). It is an estimate, because one commit is close to one task but not always the same.
- The fixes are the commits with the word "fix" in the message, so corrections with a different message are not counted.

## What to Improve
- Run the checks and the repetitive steps from VS Code tasks
- Keep the AI help inside the editor
- Measure again with the same method to compare the results
