# Architecture Guide

## Overview

This course uses an **event-driven step progression** pattern built on GitHub Actions. Each course step has two components:

1. **Instruction content** (`.github/steps/N-*.md`) — Markdown displayed in the README
2. **Progression workflow** (`.github/workflows/N-*.yml`) — GitHub Actions workflow that detects step completion

## How Step Progression Works

```
Learner Action
     │
     ▼
GitHub Event (push, page_build, etc.)
     │
     ▼
Workflow Trigger (filtered by branch/path)
     │
     ▼
Step Guard Check (is current_step == expected?)
     │
     ▼
skills/action-update-step@v2
     │
     ├── Updates .github/steps/-step.txt
     ├── Reads next step's .md content
     └── Replaces README.md content
```

### The Step Tracker

The file `.github/steps/-step.txt` stores a single character representing the current step. The `skills/action-update-step` action reads and writes this file atomically.

Valid values: `0`, `1`, `2`, `3`, `4`, `5`, `X`

### Guard Pattern

Every workflow follows the same guard pattern to prevent running at the wrong time:

```yaml
jobs:
  get_current_step:
    steps:
      - uses: actions/checkout@v4
      - id: get_step
        run: echo "current_step=$(cat ./.github/steps/-step.txt)" >> $GITHUB_OUTPUT
    outputs:
      current_step: ${{ steps.get_step.outputs.current_step }}

  main_job:
    needs: get_current_step
    if: >-
      ${{ !github.event.repository.is_template
          && needs.get_current_step.outputs.current_step == N }}
```

This two-job pattern ensures:
- The step file is read in a clean checkout
- The step value is passed as an output to the conditional job
- Template repositories don't run the course logic

## Event Triggers by Step

| Step | GitHub Event | Filter |
|------|-------------|--------|
| 0 | `push` | `branches: [main]` |
| 1 | `page_build` | (none) |
| 2 | `push` | `branches: [my-pages]`, `paths: [_config.yml]` |
| 3 | `push` | `branches: [my-pages]`, `paths: [index.md]` |
| 4 | `push` | `branches: [my-pages]`, `paths: [_posts/*.md]` |
| 5 | `push` | `branches: [main]` |

All workflows also support `workflow_dispatch` for manual triggering during testing.

## Customization Guide

### Changing Step Content

Edit the corresponding `.github/steps/N-*.md` file. The `action-update-step` action injects this content into the README between marker comments.

### Adding a New Step

1. Create `.github/steps/N-new-step.md` with your instruction content
2. Create `.github/workflows/N-new-step.yml` following the guard pattern above
3. Update the previous step's workflow to set `to_step: N` (your new step number)
4. Set your new workflow's `from_step: N` and `to_step:` to the next step

### Changing Triggers

Modify the `on:` section of the relevant workflow file. Common trigger types:
- `push` with `branches` and `paths` filters for file change detection
- `page_build` for GitHub Pages deployment events
- `pull_request` with `types: [closed]` for merge detection
- `issues` for issue-based progression

### Permissions

Each workflow declares minimal permissions. If your custom steps need additional permissions (e.g., creating issues), add them to the `permissions:` block:

```yaml
permissions:
  contents: write
  pull-requests: write
  issues: write  # Add as needed
```
