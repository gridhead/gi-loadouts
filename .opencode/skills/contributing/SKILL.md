---
name: Contributing to gi-loadouts
description: "Contribution rules for gi-loadouts: the tox quality gate, code style, and step-by-step workflows for adding characters, weapons, and artifacts from the Genshin Impact Wiki. Use this when changing code in this repository, adding game content, editing UI files, or running testing suite."
---

# Contributing to gi-loadouts

`CONTRIBUTING.md` at the repository root is the single source of truth for how to contribute here. Read it and follow the section that matches the task:

- Adding characters, weapons or artifacts → **Content updates**
- UI changes → **Application improvements → UI/UX enhancements**
- Any other code change → **Development guidelines** and **Application improvements**
- Writing or running tests → **Testing codebase**

**Project structure** maps the repository layout for orientation. The remaining sections (i.e. Getting started, Reporting bugs, Requesting features, Contributing guidelines, license statement, disclaimer information etc.) describe the human-facing project processes.

Every change is done when it passes the gate: `tox -e cleaning` exits zero and the full suite passes with its 100% required coverage floor, and a `py<python-vers>` environment actually executes instead of being skipped. Tox provisions its own test environments but comes from the development extras, so run it through `uv run --extra dev tox`.
