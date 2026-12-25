# Cropy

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

## The five skills

| Skill | What it does | Typical use |
|---|---|---|
| [bug-report-writer](skills/bug-report-writer/SKILL.md) | Turns rough notes, logs, screenshots, and crash details into a clear, reproducible report for Jira or GitHub | Bug logging and triage |
| [test-case-generator](skills/test-case-generator/SKILL.md) | Builds positive, negative, edge, boundary, security, and accessibility test cases | Requirement coverage and QA planning |
| [test-automation-writer](skills/test-automation-writer/SKILL.md) | Converts manual scenarios into stable automation for Playwright, Cypress, Maestro, Appium, and API testing | Automation and regression reduction |
| [bug-hunter](skills/bug-hunter/SKILL.md) | Reads a code change as a tester and lists likely bugs with evidence and steps to confirm them | Pre-test scan of a PR or branch |
| [qa-effort-scorer](skills/qa-effort-scorer/SKILL.md) | Estimates QA effort as a time range and an XS–XL size, with the calculation shown | Sprint and release planning |

### Flow

```text
Plan:    story → effort estimate → test cases → automated checks
Verify:  code change → likely bugs → reproduced → bug report
Learn:   bug report → regression test case → automated check
```

## Why QA teams like it

- It reduces repetitive work without removing the thinking.
- It gives cleaner bug reports that developers can actually reproduce.
- It creates test coverage before the release becomes chaotic.
- It helps automation stay stable instead of turning into fragile scripts.
- It respects the real QA discipline: evidence, coverage, and validation.

## Install

### Claude Code / local install

```bash
git clone https://github.com/<your-username>/qa-skills.git
cd qa-skills

# use globally across projects
cp -r skills/* ~/.claude/skills/

# or install only in a specific project
mkdir -p .claude/skills
cp -r skills/* .claude/skills/
```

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
qa-skills/
├── LICENSE
├── README.md
├── skills/
│   ├── bug-report-writer/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── severity-guide.md
│   ├── test-case-generator/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── test-design-techniques.md
│   ├── test-automation-writer/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── frameworks.md
│   ├── bug-hunter/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── bug-patterns.md
│   └── qa-effort-scorer/
│       ├── SKILL.md
│       └── references/
│           └── effort-baselines.md
└──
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

Open a pull request if you want to add more frameworks, better examples, new tracker formats, or stronger testing patterns.

## License

[MIT](LICENSE)

---

If you want this project to feel even more like a premium open-source product, the next step is adding a stronger hero banner, a quick “before vs after” section, and a few product-style screenshots or workflow visuals.
