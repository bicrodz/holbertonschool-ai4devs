# AI Configuration

## Assistant
- **Tool**: GitHub Copilot (Free plan), built into VS Code
- **Used for**: inline suggestions while typing, and code review in the chat

## Files

| File | Purpose |
|---|---|
| `.copilot-settings.yaml` | Summary of the rules and workflows. Copilot does not read this file |
| `.vscode/settings.json` | Turns the suggestions on or off per language and sets the editor rules |
| `.github/instructions/python.instructions.md` | Rules for the Python code that Copilot writes in the chat |
| `.github/instructions/javascript.instructions.md` | Rules for the JavaScript code that Copilot writes in the chat |
| `.github/prompts/code-review.prompt.md` | The `/code-review` workflow |

## Language Rules

| Language | Suggestions | Style guide | Main rules |
|---|---|---|---|
| Python | On | pycodestyle | 4 spaces, 79 characters per line, docstrings |
| JavaScript | On | semistandard | 2 spaces, single quotes, semicolons, no `var` |
| Markdown and plain text | Off | - | Written by hand or in the chat |

- Python is turned on explicitly because its suggestions were disabled in my editor, as described in `workflow_baseline.md`.
- Prettier does not format JavaScript on save, because it removes the space before the parentheses that semistandard requires.

## Specialized Workflow: Code Review
1. Open the folder `ide_workflow_integration` in VS Code, so the configuration is loaded.
2. Select the code to review.
3. Open the Copilot chat, choose a local session and type `/code-review`. A focus can be added, for example `/code-review security`.
4. Copilot lists every problem with its line, severity, reason and a small fix. It does not change the code.
5. Check each suggestion before applying it, and run the tests again.

## Limits
- The instruction files apply to the chat, not to the inline suggestions.
- Copilot can ignore a rule or be wrong, so its code is always reviewed and tested.
- No keys, passwords or private data are pasted in the chat or saved in these files.
