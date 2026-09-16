# AJJAH Site collaboration rules

## Git workflow

- Treat `main` as the release branch. Do not make feature work directly on it.
- At the beginning of a task, inspect `git status` and fetch the current remote state before creating a task branch.
- Use a focused branch named `codex/<short-task-name>` for each change.
- Do not push, open a pull request, merge, alter GitHub settings, or deploy unless the user explicitly asks in the current conversation.
- Never discard, overwrite, or reset uncommitted user changes. Stop and report them if they affect the task.

## Review and validation

- For visual changes, use the local preview server and report the local URL.
- Before requesting approval to commit, run an appropriate local link/asset check and report the result.
- Summarise changed files and any deployment, privacy, accessibility, SEO, or performance implications before a push is requested.
