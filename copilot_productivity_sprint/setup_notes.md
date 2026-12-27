# Setup Notes

## Environment

| Tool | Version |
|---|---|
| macOS | 27.2.1 (arm64) |
| VS Code | 1.151.1 |
| GitHub Copilot | 0.79.0 (built into VS Code) |
| Copilot plan | Copilot Free |
| Python | 3.9.6 |
| Node.js | v26.15.0 |
| npm | 11.21.3 |
| Git | 2.54.0 |

## VS Code extensions

- areebahmer.spdev-vscode@0.4.1
- arieldev.sql-visual-debugger@3.2.5
- chireia.darker-plus-material-red@1.0.2
- epolicardo.sql-server-profiler-tool@0.5.1
- esbenp.prettier-vscode@12.4.0
- fralyx.evil-red-theme@1.2.0
- hudadamar21.elegant-red@0.0.4
- ms-dotnettools.vscode-dotnet-runtime@3.2.0
- ms-mssql.data-workspace-vscode@0.8.1
- ms-mssql.mssql@1.48.1
- ms-mssql.sql-bindings-vscode@0.4.1
- ms-mssql.sql-database-projects-vscode@1.9.1
- ms-python.debugpy@2026.6.0
- ms-python.python@2026.14.0
- ms-python.vscode-pylance@2026.4.1
- ms-python.vscode-python-envs@1.46.0
- ritwickdey.liveserver@5.7.10
- rogeraabbccdd.dark-red-theme@1.0.8

## Setup steps

1. Opened VS Code and selected the Copilot icon in the Status Bar.
2. Signed in with my GitHub account and confirmed that the plan was active.
3. Turned on "Ghost text suggestions". The status was still "Disabled" for Python files.
4. Turned on "Ghost text suggestions for Python", because the language setting was overriding the general one.
5. Tested it by typing `def is_even(number):` in a Python file. Copilot suggested the body of the function and I accepted it with Tab.

## Rules for the sprint

- **Without AI**: the setting `chat.disableAIFeatures` is turned on in VS Code, which turns off chat and inline suggestions. No other AI assistant is used, only documentation.
- **With AI**: the setting is turned off again and Copilot is used.
- The time of every task is measured with a stopwatch, from reading the task until its tests pass.
