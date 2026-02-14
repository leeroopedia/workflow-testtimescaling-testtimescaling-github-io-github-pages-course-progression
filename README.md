# GitHub Pages Course Progression

> An interactive, event-driven GitHub Skills course that teaches GitHub Pages and Jekyll through automated step-by-step progression.

## Overview

### What is this?

This is a self-paced learning course built on the [GitHub Skills](https://skills.github.com/) platform. It walks learners through creating and configuring a GitHub Pages website powered by Jekyll. Each step is automatically validated and advanced by GitHub Actions workflows, so learners get immediate feedback as they progress.

### Why use this?

Setting up a GitHub Pages site involves multiple tools (GitHub settings, Jekyll configuration, Markdown, Git branching, pull requests) that can be overwhelming for beginners. This course breaks the process into six manageable steps with clear instructions at each stage, and the automation removes the guesswork about whether you completed a step correctly.

### When to use this?

Use this course when you want to:

- Learn how to set up a GitHub Pages site from scratch
- Understand Jekyll configuration and blog post creation
- Practice Git branching and pull request workflows
- Teach others GitHub Pages fundamentals with a hands-on exercise

**Example use cases:**

- Onboarding new developers to GitHub Pages and Jekyll
- Classroom exercises for web development or DevOps courses
- Self-study for anyone wanting a personal blog or project site on GitHub

---

## Quick Start

### Prerequisites

- A GitHub account
- Basic familiarity with Git (clone, commit, push)
- A web browser

### Getting Started

1. **Create a new repository from this template:**

   Click the **Use this template** button at the top of the repository, or use the GitHub CLI:

   ```bash
   gh repo create my-github-pages-course --template leeroopedia/workflow-testtimescaling-testtimescaling-github-io-github-pages-course-progression --public
   ```

2. **Follow the instructions in the README:**

   After creating your repository, the welcome workflow triggers automatically. It sets up your working branch and displays Step 1 instructions in the README.

3. **Install the workflow files:**

   The GitHub Actions workflow files need to be copied into `.github/workflows/`. Run:

   ```bash
   bash scripts/install_workflows.sh
   git add .github/workflows/
   git commit -m "Install course progression workflows"
   git push
   ```

   > **Note:** Workflow files are stored in `workflow_templates/` because pushing them requires a GitHub PAT with the `workflow` scope. After installation, the course will operate automatically.

4. **Complete each step:**

   Follow the activity instructions shown in the README. When you complete a step, GitHub Actions detects your changes and advances to the next step automatically.

---

## Course Steps

| Step | Title | Trigger | What You Learn |
|------|-------|---------|----------------|
| 0 | Welcome & Branch Setup | Push to `main` (auto) | Repository initialization, branch creation |
| 1 | Enable GitHub Pages | `page_build` event | GitHub Pages settings, site deployment |
| 2 | Configure Your Site | Push `_config.yml` | Jekyll configuration, themes |
| 3 | Customize Your Homepage | Push `index.md` | Markdown content, Jekyll front matter |
| 4 | Create a Blog Post | Push `_posts/*.md` | Jekyll blog conventions, YAML front matter |
| 5 | Merge Your Pull Request | Push to `main` (merge) | Pull request workflow, branch merging |

---

## Project Structure

```
.
├── README.md                          # Course README (updated dynamically per step)
├── .github/
│   └── steps/
│       ├── -step.txt                  # Current step tracker (single digit: 0-5 or X)
│       ├── 0-welcome.md              # Step 0 instructions
│       ├── 1-enable-github-pages.md  # Step 1 instructions
│       ├── 2-configure-your-site.md  # Step 2 instructions
│       ├── 3-customize-your-homepage.md  # Step 3 instructions
│       ├── 4-create-a-blog-post.md   # Step 4 instructions
│       ├── 5-merge-your-pull-request.md  # Step 5 instructions
│       └── X-finish.md               # Course completion message
├── workflow_templates/                # GitHub Actions workflows (see Setup below)
│   ├── 0-welcome.yml                 # Creates branch, starter files, advances to step 1
│   ├── 1-enable-github-pages.yml     # Detects page_build, advances to step 2
│   ├── 2-configure-your-site.yml     # Detects _config.yml push, advances to step 3
│   ├── 3-customize-your-homepage.yml # Detects index.md push, advances to step 4
│   ├── 4-create-a-blog-post.yml      # Detects _posts/*.md push, advances to step 5
│   └── 5-merge-your-pull-request.yml # Detects PR merge, marks course complete
├── docs/
│   └── architecture.md               # Detailed architecture and customization guide
├── scripts/
│   ├── reset_course.py               # Utility to reset course state for re-use
│   └── install_workflows.sh          # Copies workflow templates into .github/workflows/
└── .gitignore
```

**Why this structure?**

This follows the [GitHub Skills course template](https://github.com/skills) conventions:

- **`workflow_templates/`** — GitHub Actions workflow files are stored here as templates. To activate them, copy them to `.github/workflows/` using the install script (see [Setup](#setup)).
- **`.github/steps/`** — Instruction content is separated from workflow logic. The `skills/action-update-step` action swaps step content into the README dynamically.
- **`docs/`** — Architecture documentation lives separately from the course content that learners see.
- **`scripts/`** — Utilities for course maintainers (e.g., resetting the course state, installing workflows).

---

## Configuration

### Step Tracker

The file `.github/steps/-step.txt` contains a single character indicating the current step:

| Value | Meaning |
|-------|---------|
| `0` | Course not started (initial state) |
| `1` | Step 1: Enable GitHub Pages |
| `2` | Step 2: Configure your site |
| `3` | Step 3: Customize your homepage |
| `4` | Step 4: Create a blog post |
| `5` | Step 5: Merge your pull request |
| `X` | Course completed |

### Workflow Guards

Each workflow includes two guards that prevent it from running at the wrong time:

1. **Template check:** `!github.event.repository.is_template` — Prevents workflows from running in the template repository itself.
2. **Step check:** `current_step == N` — Only runs when the learner is on the matching step.

### Customization

To adapt this course for different content:

1. Edit the step instruction files in `.github/steps/`
2. Modify the workflow triggers in `.github/workflows/` to match the new step requirements
3. Update the `from_step` / `to_step` parameters in each workflow's `action-update-step` call

See [docs/architecture.md](docs/architecture.md) for a detailed customization guide.

---

## Detailed Usage

### Step-by-Step Walkthrough

#### Step 0: Welcome (Automatic)

When you create a repository from this template, the welcome workflow:

1. Creates a `my-pages` branch
2. Adds starter files (`_config.yml` and `index.md`)
3. Pushes the branch and advances to Step 1
4. Updates the README with Step 1 instructions

#### Step 1: Enable GitHub Pages

1. Go to **Settings > Pages** in your repository
2. Under **Source**, select **Deploy from a branch**
3. Select `main` as the branch and click **Save**
4. Wait for the page build to complete — the workflow detects the `page_build` event and advances to Step 2

#### Step 2: Configure Your Site

1. Switch to the `my-pages` branch
2. Edit `_config.yml` to add: `theme: minima`
3. Commit the change — the workflow detects the push and advances to Step 3

#### Step 3: Customize Your Homepage

1. Edit `index.md` on the `my-pages` branch
2. Add your custom content using Markdown
3. Commit — advances to Step 4

#### Step 4: Create a Blog Post

1. Create a new file: `_posts/YYYY-MM-DD-my-first-post.md`
2. Add YAML front matter with `title` and `date`
3. Write your blog content and commit — advances to Step 5

#### Step 5: Merge Your Pull Request

1. Open a pull request from `my-pages` to `main`
2. Merge the pull request
3. The workflow detects the merge and marks the course complete

### Resetting the Course

To reset the course and start over:

```bash
python scripts/reset_course.py
```

Or manually set `.github/steps/-step.txt` to `0` and push.

---

## Development

### How the Step Progression Works

Each workflow uses the [`skills/action-update-step@v2`](https://github.com/skills/action-update-step) action, which:

1. Reads the current step from `.github/steps/-step.txt`
2. Validates it matches the expected `from_step`
3. Writes the new `to_step` value
4. Updates the README with content from the corresponding `.github/steps/{to_step}-*.md` file

### Testing Workflows Locally

You can manually trigger any workflow using `workflow_dispatch`:

```bash
gh workflow run "Step 0, Welcome"
```

### Adding New Steps

1. Create a new step instruction file: `.github/steps/N-step-name.md`
2. Create a new workflow file: `.github/workflows/N-step-name.yml`
3. Update the previous step's workflow to advance to your new step number
4. Update the step after yours (or add `X-finish.md` handling)

---

## References

- [GitHub Skills](https://skills.github.com/) — The platform this course is built on
- [GitHub Pages Documentation](https://docs.github.com/en/pages) — Official GitHub Pages docs
- [Jekyll Documentation](https://jekyllrb.com/docs/) — Jekyll static site generator docs
- [GitHub Actions Documentation](https://docs.github.com/en/actions) — GitHub Actions reference
- [skills/action-update-step](https://github.com/skills/action-update-step) — The action used for step progression

---

## License

MIT License. See [LICENSE](LICENSE) for details.
