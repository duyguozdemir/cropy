<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-light.png">
    <img src="assets/logo-light.png" alt="Cropy" width="360">
  </picture>
</h1>

> QA workflows for AI agents. Less noise. More signal. Better releases.

Cropy turns AI into a real QA teammate: it turns unstable bug notes into clean bug reports, converts requirements into test coverage, and helps turn manual checks into automation that is easier to maintain.

![License](https://img.shields.io/badge/license-MIT-green)
![QA](https://img.shields.io/badge/for-QA%20teams-8A63D2)
![AI](https://img.shields.io/badge/AI-agent%20skills-4B8BBE)

## The problem

Most QA work is not glamorous, but it is critical. It usually looks like this:

- vague bug notes from Slack, tickets, or screenshots
- test cases written too late and too shallow
- automation that breaks because it is built on brittle assumptions
- teams losing time in handoff between bug, test, and release

The result is slower delivery and more risk.

## The solution

Cropy gives your AI assistant a QA workflow that is structured, repeatable, and practical.

Instead of asking the model to improvise, it follows a real QA process:

1. estimate the testing effort
2. generate meaningful test coverage
3. hunt for likely bugs in the code change
4. write the bug report correctly
5. automate the high-value checks

## Skills

<!-- skills:start -->
| Skill | Stage | What it does | Risk |
|---|---|---|---|
| [qa-effort-scorer](skills/qa-effort-scorer/SKILL.md) | Plan | Estimate the QA effort of a story, bug fix or release as a time range and an XS–XL size, based on risk, number of checks and test configurations, with the calculation shown. | `read-only` |
| [test-case-generator](skills/test-case-generator/SKILL.md) | Plan | Generate structured manual test cases (positive, negative, edge, boundary, security, accessibility) from a user story, PRD, acceptance criteria, Figma/screenshot, API spec or bug report, as a table, CSV for TestRail/Xray/Zephyr, or Gherkin (Given/When/Then). | `writes-files` |
| [bug-hunter](skills/bug-hunter/SKILL.md) | Verify | Read a code change (diff, branch, PR or files) as a tester and find likely bugs before manual testing starts, each with code evidence and steps to confirm it. | `runs-code` |
| [bug-report-writer](skills/bug-report-writer/SKILL.md) | Verify | Turn messy bug notes, chat messages, screenshots, logs or screen recordings into a clear, reproducible bug report ready for Jira, GitHub Issues, Linear or Azure DevOps. | `read-only` |
| [test-automation-writer](skills/test-automation-writer/SKILL.md) | Automate | Convert manual test cases, Gherkin scenarios, bug reproduction steps or a described user flow into maintainable automated tests for Playwright (web, TS/JS/Python), Maestro (mobile YAML), Appium/WebdriverIO, Cypress, XCUITest, Espresso or REST API tests. | `runs-code` |
<!-- skills:end -->

Bundles and risk levels are in the [catalog](CATALOG.md).

### Workflows

```text
Plan:    story → effort estimate → test cases → automated checks
Verify:  code change → likely bugs → reproduced → bug report
Learn:   bug report → regression test case → automated check
```

Each line is a step-by-step playbook with example prompts in [docs/workflows.md](docs/workflows.md).

## Why QA teams like it

- It reduces repetitive work without removing the thinking.
- It gives cleaner bug reports that developers can actually reproduce.
- It creates test coverage before the release becomes chaotic.
- It helps automation stay stable instead of turning into fragile scripts.
- It respects the real QA discipline: evidence, coverage, and validation.

## Install

### Claude Code plugin

```bash
claude plugin marketplace add duyguozdemir/cropy
claude plugin install cropy@cropy
```

### Choose skills or a bundle

Needs Python 3.9 or later. Skills go to `~/.claude/skills` unless you set `--dest`.

```bash
git clone https://github.com/duyguozdemir/cropy.git
cd cropy

python3 scripts/cropy.py list
python3 scripts/cropy.py install --bundle manual-qa
python3 scripts/cropy.py install --skill bug-hunter --dest /path/to/project/.claude/skills
python3 scripts/cropy.py install --all --dry-run
```

For another agent that reads `SKILL.md` files, pass its skills folder as `--dest`.

### Claude.ai / Claude Desktop

- Zip a skill folder such as bug-report-writer
- Upload it from Settings → Capabilities → Skills

### API usage

- Upload each folder via the Skills API
- Then ask the agent to use the relevant skill in your workflow

## Usage examples

### Bug report generation

> “Checkout gives E-402 after entering a valid card on iOS 18. Write a Jira-ready bug report with severity and priority.”

### Test case generation

> “Generate Gherkin test cases for the password reset flow based on this story and acceptance criteria.”

### Automation creation

> “Create high-value automated checks for login and checkout using Playwright.”

> “This UI test is flaky. Fix it and explain the root cause.”

### Bug hunting

> “Compare this branch with main and find likely bugs before I start testing.”

### Effort estimation

> “How long will it take to test this story on iOS, Android and web? Show the calculation.”

## What the repo contains

```text
cropy/
├── skills/              one folder per skill: SKILL.md and references/
├── data/                bundles and workflows
├── docs/                workflows and the skill template
├── scripts/cropy.py     list, install, validate, build
├── tests/               tests for the script
├── .claude-plugin/      Claude Code plugin
├── CATALOG.md           generated catalog
└── skills_index.json    generated index for tools
```

## The Cropy philosophy

The best QA workflow is not the one that writes the most content. It is the one that catches the right issues early, documents them clearly, and turns them into reliable checks before production.

That is what Cropy aims to do.

## Built for

- QA engineers
- QA leads and managers
- product teams
- engineering teams that care about release quality
- teams using AI agents in real workflows

## Contributing

Open a pull request if you want to add a skill, more frameworks, better examples or new tracker formats. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
