# Using GitHub — a Plain-English Guide

*A printable, step-by-step guide · for KE4CON Engineering Standard 1.5.1 · Jim Rospopo, KE4CON*

<!-- GENERATED from docs/github-guide/chapters/*.json by scripts/build_github_guide.py — do not edit by hand. -->

> **Read it on the web.** The same guide, always current, with search, is on this standard's web page at <https://ke4con.github.io/Engineering-Standards/>. On an iPad: open it in Safari, tap **Share**, then **Add to Home Screen**.

## Contents


**Part 1 · The basics**

1. GitHub in plain words
2. Finding your way around the busy pages

**Part 2 · Setting up and the everyday routine**

3. One-time setup
4. Your routine working with Claude
5. GitHub Desktop

**Part 3 · Safety and money**

6. Keeping private things private
7. Money and minutes

**Part 4 · Help and reference**

8. Tips and tricks
9. When something goes wrong
10. Glossary and cheat sheet

<div style="page-break-before: always"></div>

## 1. GitHub in plain words

*Seven words you will see every day, each with an everyday comparison*

> **In a nutshell.** GitHub is a website that keeps every version of a project safe, shows who changed what and why, and runs automatic checks before a change is accepted. You only need seven words to use it: repository, commit, branch, main, pull request, checks and merge.

GitHub pages look busy because they are built for programmers. Almost everything on them can be ignored. This guide shows you the few spots that matter on each page and tells you, every time, what you will see.

### The seven words

| Word | What it is | Everyday comparison |
|---|---|---|
| **Repository** ("repo") | One project's folder on GitHub: every file, plus the full history of every change. | A filing cabinet for one project, with a copy of every old version in the back drawer. |
| **Commit** | One saved change, with a short note saying what changed and why. | A dated entry in a logbook. |
| **Branch** | A separate working copy where a change is made without touching the real thing. | A photocopy of a form you fill in first, so the original stays clean. |
| **main** | The branch that holds the real, approved version. Everything ends up here. | The original form in the file. |
| <mark class="acro">**Pull request (PR)**</mark> | A request to bring a branch's changes into main. It shows the changes, the checks and the discussion on one page. | Handing the filled-in photocopy to the supervisor and asking "OK to copy this onto the original?" |
| **Checks** | Automatic tests GitHub runs on every pull request. A green check mark means they passed; a red ✗ means something failed. | A spell-checker and a calculator that look over the form before the supervisor sees it. |
| **Merge** | Accepting a pull request: its changes are copied into main. | The supervisor signs it, and the changes go onto the original. |

A **pull request (PR)** is where you spend most of your time. Claude makes the branch, the commits and the pull request; you read the summary, look for the green check marks, and merge.

### How the words fit together

1. Claude makes a **branch** off **main** for one piece of work.
2. Claude saves the work on that branch as one or more **commits**.
3. Claude opens a **pull request** (PR) asking to bring the branch into main.
4. GitHub runs the **checks** on the pull request. You see a yellow dot while they run, then a green check mark or a red ✗.
5. You (or Claude, when you tell it to) **merge** the pull request. The branch is deleted automatically.
6. Every computer that has a copy of the project **pulls** the new main, so all copies match.

> **Tip.** If you remember only one thing: **nothing reaches main without a pull request, and you decide when it is merged.**

### Words you can ignore for now

Fork, star, issue, release, tag, rebase, squash, cherry-pick. You will see them on the pages, but none is needed for the everyday routine. The Glossary at the end explains them if you are curious.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| A word on a page that is not in this chapter | Most of GitHub is for programmers. | Look it up in the Glossary chapter. If it is not there, you can ignore it. |
| You are not sure whether a change is "in" yet | It is in only when its pull request says **Merged**. | Open the pull request and look at the colored badge under its title (next chapter). |

<div style="page-break-before: always"></div>

## 2. Finding your way around the busy pages

*The repository page, the pull-request page and the Actions (checks) page — only the circled spots matter*

> **In a nutshell.** Three pages matter: the repository's front page, a pull request, and the Actions page where the checks run. On each, only three or four spots matter. They are circled and numbered in the pictures below. Ignore everything else.

The pictures in this chapter come from this guide's own public repository. Yours will look the same, except that you will see your own picture at the top right instead of **Sign in**, and a **Settings** tab at the end of the row of tabs.

### The repository's front page

To get there: open github.com, click your picture at the top right, click **Repositories**, then click the project's name. You will see a list of folders and files.

![The repository's front page. Only the four circled spots matter.](../docs/internal/screenshots/repo-home.png)

*The repository's front page. Only the four circled spots matter.*

1. **Pull requests** — the list of changes waiting for you. The number beside it says how many are open.
2. **Actions** — the checks. Open it when you want to see whether checks passed or are still running.
3. **The branch button** — it should say **main**. If it says something else, you are looking at a work-in-progress copy. Click it and pick **main**.
4. **The check mark beside the latest change** — green ✓ means the checks passed on main; red ✗ means something failed; a yellow dot means they are still running.

Everything else — Issues, Projects, Security, Insights, Fork, Star, the green **Code** button, the file list — can be ignored for everyday use.

### A pull request

To get there: on the repository page, click **Pull requests**, then click the title of the <mark class="acro">**pull request (PR)**</mark>.

![A pull request. This one is already finished, so its badge says Merged.](../docs/internal/screenshots/pr-page.png)

*A pull request. This one is already finished, so its badge says Merged.*

1. **The state badge** under the title: green **Open** (waiting for you), gray **Draft** (Claude is still working on it), purple **Merged** (done), red **Closed** (abandoned).
2. **Checks** tab — the list of checks and whether each passed.
3. **Files changed** tab — every line that changed. Green lines were added, red lines were removed. You do not have to read it; the summary at the top of the Conversation tab tells you what changed in plain words.
4. **The checks line** — "All checks have passed" (or, after merging, "1 check passed") is what you are looking for.

On an open pull request, scroll to the bottom. There you will find the box with the merge button (next picture).

<div class="shot-missing">Picture to come (pr-open-merge-box.png, see the shot list): The bottom of an open pull request: the checks line and the Merge pull request button. (Picture to be taken by the owner, signed in.)</div>

### The Actions (checks) page

To get there: on the repository page, click **Actions**. Each row is one run of the checks.

![The Actions page. The newest run is at the top.](../docs/internal/screenshots/actions-page.png)

*The Actions page. The newest run is at the top.*

1. **The status icon** — green check mark passed, red ✗ failed, yellow dot still running, gray circle with a line through it cancelled or skipped.
2. **The title** — which change was checked. Click it to see the details of that run.
3. **The branch** — **main** means the change was already merged; any other name means it was a pull request.

> **Tip.** You do not need to understand a red run. Copy its title and tell Claude: "The checks failed on this — please find out why and fix it."

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| You cannot see a **Settings** tab | You are not signed in, or the repository belongs to someone else. | Click **Sign in** at the top right. Settings shows only for repositories you own. |
| The branch button does not say **main** | You clicked into another branch. | Click the branch button and choose **main**. |
| The page looks different from the picture | GitHub changes its pages from time to time. | Look for the same words (Pull requests, Actions, Checks, Merged). The words change far less often than the layout. |

<div style="page-break-before: always"></div>

## 3. One-time setup

*Two-factor sign-in, fewer emails, merge settings, branch protection, public or private*

> **In a nutshell.** Do these once and forget them: turn on <mark class="acro">**two-factor authentication (2FA)**</mark>, trim the notification emails, set each repository to merge commits only and delete branches after merging, and decide whether each repository is public or private.

### Turn on two-factor sign-in

**Two-factor authentication (2FA)** means that signing in needs your password **and** a second proof, such as a code from an app on your phone. GitHub requires it for accounts that change code. If you already set it up, skip this section.

1. On any GitHub page, click your picture at the top right, then click **Settings**. You will see your profile settings, with a list down the left side.
2. In the left list, under **Access**, click **Password and authentication**.
3. In the **Two-factor authentication** section, click **Enable two-factor authentication**.
4. Follow the steps on the screen. The easiest second proof is the **GitHub Mobile** app on your phone or iPad, or an authenticator app.
5. **Save the recovery codes** GitHub shows you. Print them or keep them with your important papers. They are the only way back in if you lose your phone.

<div class="shot-missing">Picture to come (settings-2fa.png, see the shot list): Settings → Password and authentication, the two-factor section. (Picture to be taken by the owner, signed in.)</div>

> **Important.** Never type your recovery codes into a chat, an email or a file in a repository.

### Trim the notification emails

GitHub can send an email for every comment and every check. You only need the ones about you.

1. Click your picture at the top right, then **Settings**, then **Notifications** in the left list. (You can also open github.com/settings/notifications.)
2. Under **Participating**, choose **Email** if you want an email when someone mentions you or a pull request you are part of changes. This is the useful one.
3. Under **Watching**, untick **Email**. You will still see these on GitHub, in your notifications inbox, without the emails.
4. Further down, under **Actions**, choose to be told **only about failed workflows**. You then get an email only when a check fails.

<div class="shot-missing">Picture to come (settings-notifications.png, see the shot list): Notification settings. (Picture to be taken by the owner, signed in.)</div>

> **Tip.** For one noisy repository: open it, click **Watch** (or **Unwatch**) near the top right, and pick **Participating and @mentions**.

### Merge settings for each repository

The KE4CON standard keeps a full record of every change, so each repository allows **merge commits only** and **deletes a branch automatically** once it is merged. Claude normally sets this up; here is how to check it.

1. Open the repository and click **Settings** (the last tab). You will see the **General** page.
2. Scroll down to the **Pull Requests** section.
3. **Allow merge commits** — ticked.
4. **Allow squash merging** and **Allow rebase merging** — not ticked.
5. **Automatically delete head branches** — ticked. ("Head branch" is GitHub's name for the pull request's work branch.)
6. The page saves each box as you click it. There is no Save button for these.

<div class="shot-missing">Picture to come (settings-merge.png, see the shot list): Settings → General → Pull Requests. (Picture to be taken by the owner, signed in.)</div>

### What branch protection does

**Branch protection** is a rule on **main** that says "no change gets in unless its checks are green". It stops a mistake (yours, Claude's or anyone's) from going straight into the real version. GitHub calls these rules **branch protection rules** or **rulesets**, and they are in the repository's **Settings**. Some kinds need a paid plan on private repositories. You do not have to set them up yourself: ask Claude, and Claude will explain what it changes before it does it.

> **Say to Claude.** "Check this repository's merge settings and branch protection against the KE4CON standard, and tell me in plain words what you would change before you change it."

### Public or private?

A **public** repository can be read by anyone on the internet; only you can change it. A **private** repository can be seen only by you and the people you invite. Chapter "Keeping private things private" explains how to choose, and chapter "Money and minutes" explains why public repositories cost nothing to check.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| You do not see **Settings** in your repository | You are not signed in, or you are not the owner. | Sign in. If it still does not show, the repository belongs to another account. |
| You lost the phone with your two-factor app | Your recovery codes are the way back in. | On the sign-in page, choose to use a recovery code and type one of the codes you saved. |
| You still get too many emails | You are "watching" many repositories. | Open github.com/watching and choose **Unwatch** for the ones you do not need, or set them to **Participating and @mentions**. |
| A merge-setting box will not stay ticked | At least one way of merging must be allowed. | Tick **Allow merge commits** first, then untick the other two. |

<div style="page-break-before: always"></div>

## 4. Your routine working with Claude

*What Claude does, what you do, and the four checks before you merge*

> **In a nutshell.** Claude does the typing: branch, changes, tests, pull request and the written record. You decide: read the summary, look for green checks, merge (or tell Claude to), then make sure every computer has the update.

### Who does what

| Step | Claude | You |
|---|---|---|
| 1. Ask | — | Say what you want in plain words, one piece of work at a time. |
| 2. Build | Makes a branch, changes the files, runs the tests. | Nothing — or answer a question if Claude asks one. |
| 3. Pull request | Opens a draft <mark class="acro">**pull request (PR)**</mark> with a plain-English summary, what was tested and what was **not** covered. Updates the change log. | — |
| 4. Checks | Waits for the checks; fixes anything red. | — |
| 5. Review | Tells you it is ready. | Read the summary. Look for green checks. Ask questions if anything is unclear. |
| 6. Merge | Merges only when you say so. | Click **Merge pull request**, or say "merge it". |
| 7. Update | Pulls main on the computer it is working on. | Pull main on your other computers (next chapter). |

### The four checks before you merge

1. **The summary makes sense to you.** It should say what changed and why, in words you understand. If it does not, ask Claude to explain it again more simply.
2. **The checks are green.** Near the bottom of the pull request you should see a green check mark and "All checks have passed". A yellow dot means wait; a red ✗ means do not merge yet.
3. **"Not covered" is honest.** Every KE4CON pull request says what was not tested. Make sure nothing in it worries you (for example, "not tried on the real radio").
4. **It is only one topic.** One pull request, one piece of work. If it mixes things, ask Claude to split it.

### Merging it yourself

1. Open the pull request. If its badge says **Draft**, scroll to the bottom and click **Ready for review**. The badge turns green and says **Open**.
2. Scroll to the bottom box. Check that it shows a green check mark and "All checks have passed".
3. Click the green **Merge pull request** button. A box opens for the merge message; leave it as it is.
4. Click **Confirm merge**. The badge turns purple and says **Merged**. A moment later you will see that the branch was deleted.

<div class="shot-missing">Picture to come (pr-open-merge-box.png, see the shot list): Where to click: the checks line, then Merge pull request. (Picture to be taken by the owner, signed in.)</div>

> **Say to Claude.** "The checks are green and I've read the summary — please merge it, then pull main."

### Afterwards: update every computer

Each computer keeps its own copy of the project. After a merge, the copy on each computer is one step behind until it **pulls** main. Do this in GitHub Desktop (next chapter), or tell Claude in a session on that computer: "Pull the latest main."

> **Tip.** Only one open pull request per repository at a time. They all touch the change log, so two at once trip over each other. Merge one before starting the next.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| The **Merge pull request** button is gray | The checks are not finished, have failed, or the pull request is still a draft. | Wait for green; click **Ready for review** if it is a draft; if a check is red, ask Claude to fix it. |
| You merged by mistake | The change is in main, but nothing is lost. | Tell Claude: "I merged pull request number … by mistake — please undo it with a new pull request." GitHub also shows a **Revert** button on a merged pull request. |
| Claude says it cannot merge | Claude merges only with your say-so, and some repositories need the checks to pass first. | Check the four points above, then say "merge it". |

<div style="page-break-before: always"></div>

## 5. GitHub Desktop

*Fetch and pull, switching projects, and the two mistakes to avoid*

> **In a nutshell.** GitHub Desktop keeps the copy of each project on your computer in step with GitHub. Your everyday job in it is one thing: pick the project, make sure the branch is **main**, click **Fetch origin**, and if it then says **Pull origin**, click that too.

<div class="shot-missing">Picture to come (desktop-main.png, see the shot list): GitHub Desktop's main window: Current Repository, Current Branch and Fetch origin. (Picture to be taken by the owner.)</div>

### The three buttons along the top

| Button | What it does |
|---|---|
| **Current Repository** | Which project you are looking at. Click it to switch to another project. |
| **Current Branch** | Which branch your computer's copy is on. For everyday use it should say **main**. |
| **Fetch origin** / **Pull origin** / **Push origin** | One button that changes its label. **Fetch origin** asks GitHub "is there anything new?". If there is, the button turns into **Pull origin** — click it to bring the changes down. **Push origin** sends your computer's changes up; Claude normally does this, so you rarely need it. |

### Bring a project up to date (after every merge)

1. Open **GitHub Desktop**.
2. Click **Current Repository** at the top left and click the project's name. You will see that project's changes (usually "No local changes").
3. Look at **Current Branch**. If it does not say **main**, click it and click **main**.
4. Click **Fetch origin** at the top right. After a moment the button either says **Fetch origin** again (you were already up to date) or changes to **Pull origin** with a number (that many new changes are waiting).
5. If it says **Pull origin**, click it. When it goes back to **Fetch origin**, this computer is up to date.

> **Tip.** Do this on **every** computer that has the project, after every merge. It takes ten seconds and prevents most of the problems in the troubleshooting chapter.

### Mistakes to avoid

- **Editing files while on main.** Changes made directly on main skip the pull request and the checks. If GitHub Desktop shows changes you did not expect while on main, do not click **Commit** — ask Claude what they are.
- **Leftover branches.** The **Current Branch** list can fill up with old branches from finished work. They do no harm on your computer, but do not work on one. Switch to **main**. Ask Claude to tidy them: "Delete the local branches that are already merged."
- **Two computers, same project, both changing.** Pull first, every time, before asking Claude to start new work on that computer.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| **Pull origin** stays after you click it | Something on this computer is in the way. | Do not force anything. Tell Claude: "GitHub Desktop won't pull this project — please look." |
| It says "behind" or shows a number on **Pull origin** | GitHub has newer changes than this computer. | Click **Pull origin**. |
| It shows "changes" you did not make | A program or a build wrote files into the project folder. | Do not commit them. Ask Claude whether they should be kept, ignored or thrown away. |
| You cannot find a project in **Current Repository** | It was never copied to this computer. | Click **File**, then **Clone repository**, pick it from the list, and click **Clone**. |

<div style="page-break-before: always"></div>

## 6. Keeping private things private

*Public or private, what never goes in, and what to do if something slips in*

> **In a nutshell.** Anything in a public repository can be read, copied and kept by anyone, forever. Passwords, keys, your home address and anything else private never go in any repository, public or private. If something slips in, change the password or key first, then ask Claude to clean up.

### Public or private — how to choose

|  | Public | Private |
|---|---|---|
| Who can read it | Anyone on the internet. | Only you and the people you invite. |
| Who can change it | Only you (and people you invite). | Only you (and people you invite). |
| Checks (GitHub Actions) | Free. | Use a monthly allowance; then cost money or stop (see "Money and minutes"). |
| Web manuals (GitHub Pages) | Free. | Needs a paid plan. |
| Good for | Programs and manuals you are happy to share. | Work that is not ready, or that holds other people's material you may not share. |

**Making a repository public is easy to do and hard to undo**: once people or search engines have copied it, making it private again does not call those copies back. Before you switch, ask Claude to check the whole history for anything private.

> **Say to Claude.** "Before I make this repository public, check every file and the whole history for passwords, keys, personal details or anything we may not share, and tell me what you find."

To switch: open the repository, click **Settings**, scroll to the bottom (**Danger Zone**), click **Change visibility**, and follow the prompts.

### What never goes in — public or private

- Passwords, and the codes from your two-factor app or recovery sheet.
- Keys and tokens: signing certificates, server tokens, the long secret strings a service gives you.
- Your home address, phone number, personal email, and anyone else's personal details.
- Account names, endpoints or profile names for signing services (they live only on your own computers).
- Other people's copyrighted material: manufacturer photos, manuals, data you were not given the right to share.

> **Important.** Private repositories are not a safe for secrets. Keep secrets in GitHub's **Secrets** settings (Claude sets these up) or on your own computers only.

### If something private slips in

1. **Make it useless first.** Change the password, or cancel the key or token and make a new one, at the service it belongs to. This is the step that actually protects you; deleting the file later does not, because the history keeps a copy.
2. Tell Claude exactly what slipped in and where: "I put my … in the repository. I've already changed it. Please remove it and tell me whether the history needs cleaning."
3. Claude removes it with a <mark class="acro">**pull request (PR)**</mark>, and tells you whether the old history needs a deeper clean. A history clean rewrites the project's record, so Claude will ask you first.
4. Write it in the findings ledger, so the same slip is caught next time.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| GitHub sends an email about a "secret" it found | GitHub scans for keys and tokens it recognizes. | Treat it as real: change or cancel that key first, then ask Claude to remove it. |
| You are not sure whether something is private | When in doubt, it is. | Leave it out and ask Claude where it should live instead. |
| You made a repository public by mistake | It has been visible since the switch. | Switch it back to private right away, then assume anything secret in it is known: change it. |

<div style="page-break-before: always"></div>

## 7. Money and minutes

*What GitHub Actions minutes are, why public is free, and a hard-stop safety net*

> **In a nutshell.** The checks run on computers GitHub rents to you by the minute. In **public** repositories they are free. In **private** repositories they come out of a monthly allowance, and Mac computers use it up about ten times faster than Linux ones. Set a small **budget** that **stops** usage when it is reached, so you can never get a surprise bill.

### What "Actions minutes" are

Every time a check runs, GitHub starts a computer for it, runs the tests, and switches it off. You are charged for the minutes that computer runs. That service is called **GitHub Actions**, and the time is **Actions minutes**.

- **Public repositories:** the standard computers are **free**, with no limit you need to watch.
- **Private repositories:** your plan includes a monthly allowance. When it runs out, either you pay for more, or — if you set a budget that stops usage — the checks stop until next month.
- **Not all minutes are equal.** A minute on a Mac costs about **ten times** a minute on Linux; a minute on Windows costs nearly **twice** a Linux minute (worked out from GitHub's published per-minute prices). A check that runs on Mac, Windows and Linux uses the allowance much faster than one that runs on Linux only.

### What happened, and the lesson (December 2026)

A private repository ran its checks on Mac and Windows as well as Linux, and ran them **twice for every change**: once on the <mark class="acro">**pull request (PR)**</mark>, and again when it was merged into main. The monthly allowance ran out, checks stopped starting, and work was blocked. Making that repository **public** made its checks free, and they started again.

- If nothing in a repository is private (chapter "Keeping private things private"), making it public is the simplest fix.
- If it must stay private, ask Claude to run the expensive Mac and Windows checks once per change (on the pull request) instead of twice, and to keep Linux for the rest.
- Set a budget with a hard stop (below), so running out is a pause, not a bill.

> **Say to Claude.** "Look at this repository's checks and tell me how many minutes each change uses on Mac, Windows and Linux, and how to cut it without losing anything important."

### See how much you have used

1. Open **github.com/settings/billing** (or click your picture at the top right, then **Settings**, then the billing entry in the left list). You will see your billing overview.
2. Look at the tab or card for **Actions**. It shows how much of this month's allowance has been used.
3. Click **View details** for a day-by-day breakdown, by repository.

> **Important.** These pages show money. Never take a picture of them for a public repository or share them in a chat.

### Set a hard-stop budget (the safety net)

A **budget** is a spending limit you choose. With **Stop usage when budget limit is reached** ticked, GitHub stops the checks instead of charging more. Without that tick, it only sends an email and keeps charging.

1. Open **github.com/settings/billing**.
2. Click **Budgets and alerts**.
3. Click **New budget**.
4. Under **Budget Type**, choose **Product-level budget**, and choose **Actions** as the product.
5. Under **Budget**, type a small amount you are comfortable with. Zero is allowed if you never want to pay.
6. Tick **Stop usage when budget limit is reached**. This is the important box.
7. Leave the alerts ticked so you get an email at 75%, 90% and 100%.
8. Click **Create budget**. You will see it in the list.

<div class="shot-missing">Picture to come (budgets.png, see the shot list): Budgets and alerts, with New budget. (Picture to be taken by the owner, with no amounts showing.)</div>

> **Tip.** A budget protects you from a surprise bill; it does not make the checks run. When it is reached, private repositories' checks wait until the next month starts. Public repositories are not affected.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| A check says the job was not started and mentions a spending limit or payments | The private allowance or your budget is used up. | Wait for next month, raise the budget, or — if nothing in it is private — make the repository public. Ask Claude to cut the minutes each change uses. |
| Checks are "queued" for a long time | GitHub's computers are busy, or Mac computers are scarce. | Wait ten minutes. If nothing starts, open the Actions page and look for a message on the run. |
| You do not see **Budgets and alerts** | GitHub moves billing pages from time to time. | Open github.com/settings/billing and look for the word **Budgets** in the left list or along the top. |

<div style="page-break-before: always"></div>

## 8. Tips and tricks

*Pins, the notifications inbox, search, keyboard shortcuts and the iPad app*

> **In a nutshell.** Pin your projects so they are one click away, read notifications in the inbox instead of email, use search to find any pull request, learn three keyboard shortcuts, and use the GitHub app on your iPad to check and merge from the couch.

### Pin your projects

1. Click your picture at the top right, then **Your profile**.
2. In the **Popular repositories** (or **Pinned**) area, click **Customize your pins**.
3. Tick up to six projects and click **Save pins**. They now show first on your profile.

### The notifications inbox

Click the bell (or inbox) icon at the top right. Every mention, review request and failed check is listed there. Click one to open it; click **Done** to clear it. This is calmer than email: one list, cleared as you go.

### Search

- On a repository's **Pull requests** page, the search box already says `is:pr is:open`. Remove `is:open` to see finished ones too, then type a word from the title.
- The **Search** box at the top of every page searches all of GitHub; to stay inside one project, start from that project's page.
- Type **is:merged** in the pull request search box to list only finished, merged pull requests.

### Keyboard shortcuts (on a computer)

| Press | What it does |
|---|---|
| **?** | Shows every shortcut for the page you are on. |
| **/** or **S** | Jumps to the search box. |
| **G** then **P** | Goes to the repository's Pull requests. |
| **G** then **A** | Goes to the repository's Actions (checks). |
| **G** then **C** | Goes back to the repository's code (front page). |
| **T** | Finds a file by typing part of its name. |

### The GitHub app on your iPad or phone

The free **GitHub Mobile** app (App Store) shows your notifications, pull requests and checks, and can merge a pull request. It is also the easiest second proof for two-factor sign-in.

<div class="shot-missing">Picture to come (ipad-app.png, see the shot list): The GitHub app on the iPad. (Picture to be taken by the owner.)</div>

Read this guide on the iPad, too: open its web page in Safari, tap the **Share** button, then **Add to Home Screen**. It then opens like an app and works without internet once it has been opened.

### Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| A shortcut does nothing | The cursor is in a text box. | Click on an empty part of the page, then press the keys again. |
| The app does not show a project | Notifications only show for projects you take part in or watch. | In the app, open the project from your profile or by searching, and tap **Watch**. |
| **Customize your pins** is missing | You are on someone else's profile. | Click your picture, then **Your profile**. |

<div style="page-break-before: always"></div>

## 9. When something goes wrong

*The six things you are most likely to see, and the fix for each*

> **In a nutshell.** Almost nothing on GitHub is lost for good, and none of the problems below is your fault. Read what the page says, find it below, and do the fix. When in doubt, copy the message and give it to Claude.

### A red ✗ on a check

**What it means:** one of the automatic tests failed. The change is not in main yet (or, if it is on main, it was found after merging).

1. Do not merge.
2. Open the <mark class="acro">**pull request (PR)**</mark> and click the **Checks** tab to see which check failed.
3. Tell Claude: "The checks failed on pull request number … — please find the cause and fix it, don't skip the test."

### "This branch is out-of-date with the base branch"

**What it means:** main has changed since the pull request was made (usually because another pull request was merged). The pull request needs those changes too.

1. If you see an **Update branch** button, click it. The checks run again.
2. Or tell Claude: "Bring this pull request up to date with main."

### "This branch has conflicts that must be resolved"

**What it means:** the same lines were changed in two places, and GitHub cannot tell which to keep. This usually happens when two pull requests were open at once.

1. Do not use the **Resolve conflicts** editor on the website.
2. Tell Claude: "Pull request number … has conflicts with main. Please resolve them and tell me what you chose."

### GitHub Desktop says "behind" or shows **Pull origin**

**What it means:** GitHub has newer changes than your computer. Click **Pull origin** (chapter "GitHub Desktop").

### "The job was not started" … spending limit

**What it means:** a private repository has used up its Actions allowance or your budget. The checks did not fail; they did not run. See chapter "Money and minutes": wait for next month, raise the budget, make the repository public if nothing in it is private, or ask Claude to cut the minutes.

### "I think I lost my changes"

**What it means:** almost always, the changes are on another branch or in a pull request that is not merged yet.

1. Do not delete anything, and do not click anything that says **force**, **discard** or **reset**.
2. On GitHub, open the repository's **Pull requests**, and remove `is:open` from the search box. Look for the work there.
3. In GitHub Desktop, click **Current Branch** and look for a branch with the work's name.
4. Tell Claude: "I can't find the work on … — please look in every branch, pull request and the recent history, and don't change anything until you've told me what you found."

> **Tip.** GitHub keeps a deleted branch's pull request, with all its changes, forever. A merged pull request also has a **Revert** button that undoes it with a new pull request.

### Troubleshooting

| What you see | What to do |
|---|---|
| A message not listed here | Copy it word for word and give it to Claude, with the address of the page. |
| A yellow dot that never turns green or red | Open the Actions page. If the run says "queued" for over ten minutes, tell Claude. |
| Something on the page asks you to "force push" | Never do this on main. Ask Claude. |

<div style="page-break-before: always"></div>

## 10. Glossary and cheat sheet

*Every GitHub word in this guide, and one page to print and keep by the computer*

> **In a nutshell.** The glossary explains every GitHub word in this guide, in plain words. The cheat sheet at the end is one page you can print and keep by the computer.

### Glossary

| Word | Meaning |
|---|---|
| Actions | GitHub's service that runs the automatic checks. Also the tab where you see them. |
| Branch | A separate working copy of the project, where a change is made before it goes into main. |
| Budget | A spending limit you set for Actions. With "Stop usage" ticked, it is a hard stop. |
| Checks | Automatic tests run on every pull request. Green ✓ passed, red ✗ failed, yellow dot running. |
| Clone | Copy a repository from GitHub onto your computer for the first time. |
| Commit | One saved change, with a note saying what and why. |
| Conflict | Two changes to the same lines; Claude resolves it. |
| Draft | A pull request that is not ready yet. Click **Ready for review** when it is. |
| Fetch | Ask GitHub whether there is anything new. Changes nothing on your computer. |
| Fork | Your own copy of someone else's repository. Not needed for your own projects. |
| Issue | A to-do or bug report on GitHub. Optional. |
| main | The branch holding the real, approved version. |
| Merge | Accept a pull request: its changes go into main. |
| Notifications | GitHub's messages to you, in the inbox (bell) and, if you choose, by email. |
| Pages (GitHub Pages) | GitHub's free web hosting for public repositories; this guide's web page uses it. |
| Pull | Bring GitHub's new changes down to your computer. |
| <mark class="acro">**Pull request (PR)**</mark> | A request to bring a branch's changes into main, with the summary, checks and discussion. |
| Push | Send your computer's changes up to GitHub. |
| Rebase, squash | Other ways of merging that rewrite the record. KE4CON repositories do not use them. |
| Release, tag | A named, numbered version of a program for people to download. |
| Repository (repo) | One project's folder on GitHub, with its full history. |
| Revert | Undo a merged pull request with a new pull request. Nothing is lost. |
| Ruleset, branch protection | Rules on main, such as "checks must pass before merging". |
| Secret | A password or key stored in GitHub's settings for the checks to use. Never in a file. |
| Star | A bookmark on someone's repository. Not needed. |
| <mark class="acro">**Two-factor authentication (2FA)**</mark> | Signing in with your password plus a second proof, such as a code from your phone. |
| Watch | Choose which notifications you get from one repository. |

### Cheat sheet — print this page

#### Every change

1. Tell Claude what you want, one topic at a time.
2. Wait for Claude to say the pull request is ready.
3. Read the summary and the "Not covered" list.
4. Look for the green check mark: "All checks have passed".
5. Merge (**Ready for review** → **Merge pull request** → **Confirm merge**), or say "merge it".
6. On every computer: GitHub Desktop → **Current Branch: main** → **Fetch origin** → **Pull origin**.

#### Colors

| You see | It means |
|---|---|
| Green ✓ | Checks passed. |
| Yellow dot | Checks still running. Wait. |
| Red ✗ | A check failed. Do not merge. Ask Claude. |
| Gray **Draft** | Claude is still working. |
| Green **Open** | Waiting for you. |
| Purple **Merged** | Done. |

#### Never

- Never put passwords, keys, recovery codes or personal details in any repository.
- Never click **force**, **discard** or **reset** without asking Claude.
- Never merge with a red ✗.
- Never make a repository public without asking Claude to check it first.

#### Words to say to Claude

- "Explain this pull request to me in plain words."
- "The checks failed — find out why and fix it; don't skip the test."
- "Bring this pull request up to date with main."
- "I can't find my work — look everywhere and don't change anything until you tell me."
- "How many Actions minutes does each change use, and how can we cut it?"
