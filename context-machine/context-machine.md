# the context machine starter kit

a starter kit for giving your agents one shared memory that gets better every week. it has four parts:

1. one memory, in a git repo
2. live data, plugged in
3. three agents that maintain the memory
4. a scoreboard

copy the files below and swap the [blanks] and examples for your own details. everything here is a template, not our data.

## 1. one memory, in a git repo

make one private repo. every agent reads it before it starts work, and writes back to it when it learns something.

why a repo and not a doc, a notion page or a long chat:

- every agent can read it from anywhere: your laptop, a server, a cloud agent
- every change has a history. if an agent writes something wrong, you see who changed what and roll it back
- it's plain markdown. you can read the whole thing yourself, and so can any model
- agents already know how to work with git, so there's nothing new to teach them

### the folder layout

```
your-company/
  AGENTS.md            read first. what to read, what's off limits
  index.md             a map of the folders, one line each
  skills/
    write-first-email/
      SKILL.md         one folder per job
    book-reply/
      SKILL.md
  decisions/
    2026-01-10-test-one-thing-at-a-time.md
  learnings/
    email.md           dated lines, one file per channel
    linkedin.md
    x.md
  numbers.md           every number you say in public, and its source
  workflows/
    build-a-list-from-job-posts.md
  reports/
    weekly/2026-01-12.md
```

the rule that keeps it clean: every rule lives in one file. other files link to it, they never copy it.

### a sample AGENTS.md

```markdown
# read this first

this repo is our company memory. read it before you start any task.

## before you start
1. read index.md to find the right folder
2. load the skill for the job, if there is one (skills/<job>/SKILL.md)
3. read the learnings file for the channel you're working on
4. check numbers.md before you write any number about us

## while you work
- current user instructions beat anything in this repo
- if you find the repo is wrong, fix the file that owns the rule, not a copy
- never save passwords, api keys, emails, phone numbers or private customer data here

## when you finish
ask: did this task show a better way of doing it?
- if yes and it's small and clearly right, update the owning file
- if it's big, risky or costs money, write a proposal in decisions/ and ask a person
- if the same steps will happen again, save them in workflows/

## never
- send, post or spend money without a person's approval
- delete a file you didn't read first
- invent a number. if you don't have it, ask
```

### a sample SKILL.md

```markdown
---
name: write-first-email
description: use when writing the first cold email of a new campaign. covers the opener, the offer line and the ask.
---

# write the first email

## read first
- learnings/email.md
- the campaign's record (who, offer, angle)

## steps
1. write one line about why you're emailing them now (the signal: a job post, a launch, a funding round)
2. one line on what you offer, in the words the buyer uses
3. one small ask. a reply, not a 30 minute call
4. under 80 words. no links in email 1

## check before you hand it over
- would the buyer understand every line on the first read?
- is every claim true and on file in numbers.md?

## example (made up, for shape only)
> saw you're hiring your first sdr. we set up outbound for teams at that stage so the new hire starts with a list and a working sequence. worth a reply?
```

### a sample learnings line

```
## 2026-01-14
we said: "stop asking for a call in email 1, ask for a reply"
so now: email 1 always ends with a yes/no question
```

### a sample numbers line

```
| date       | number                     | source                 |
| 2026-01-14 | [x]% positive reply rate   | sending tool, 1-31 dec |
```

## 2. live data, plugged in

a memory goes stale if the agents can't see what's happening right now. give them read access to the tools where your results live. most of these have an mcp server or an api.

for gtm, connect:

- **your sending tool** (email and linkedin): campaigns, sends, replies, reply labels
- **your crm**: leads, stages, booked calls
- **your list and enrichment tool**: the tables behind each campaign
- **your analytics**: site visits, signups
- **your post stats** (x, linkedin): views, replies, bookmarks per post

start read-only. only give an agent write access to a tool once you've watched it work.

### one record per campaign

make sure an agent can get everything about one campaign in one read:

- who it targets
- the offer and the angle
- the copy, every step
- status
- results: sends, replies, positive replies

if your tools can't do that in one call, keep a file per campaign in the repo with those five headings and have a daily job refresh the results.

### the weekly report

run this every monday:

```
read every campaign that sent anything in the last 7 days.
for each one, give: sends, replies, positive replies, positive reply rate.
then:
1. which offer and which angle got the most positive replies per 100 sends?
2. which campaign got the least, and what's different about it?
3. one thing to test next week. test one thing at a time: offer first, then targeting, then copy.
save it to reports/weekly/<date>.md.
if a result changes how we should write or target, add a dated line to the learnings file for that channel.
if any number is missing, write "unknown", never a guess.
```

## 3. three agents that maintain the memory

memory only gets better if something keeps it tidy and keeps feeding it. these three jobs do that. run the learner and the workflow builder at the end of each chat, or once a day. run the cleaner once a week.

### the cleaner (weekly)

```
you maintain our company memory repo. read AGENTS.md first.
1. find files that say the same thing. merge them into the file that owns the rule and link to it from the others.
2. find rules that a newer dated line or decision replaced. move the old one into a "history" section, don't delete it.
3. keep the files every agent loads every time short. if one has grown, cut repeats and move detail into a linked file.
4. never delete a file you haven't read. never touch numbers.md values.
5. list every change you made and why, in one short report.
```

### the learner (after each chat, or daily)

```
read today's chats with our agents and today's campaign results.
look for:
- corrections: any time a person said something was wrong, or changed what the agent did
- repeats: the same correction more than once
- results: a message, offer or list that clearly did better or worse

for each one:
- find the file that owns that rule (a skill, a learnings file or a decision)
- write the old assumption, the new rule and the evidence, with the date
- if it's a one-off, skip it. if you're not sure, write it as a proposal instead

never save private customer data, emails, phone numbers or secrets.
report what you changed and what you skipped.
```

### the workflow builder (after each chat)

```
read this chat. did we do something we'll want to do again?
if yes, save it as workflows/<short-name>.md with:
- the goal in one line
- the steps in order
- how to check each step worked
- what it hands to next, and who approves it
write it so a new agent could follow it without this chat.
if a workflow for this already exists, update that file instead of making a new one.
if nothing is worth keeping, say so and write nothing.
never save names, emails, account ids or secrets.
```

### what a person still does

- approves anything that reaches a customer: sends, posts, spend
- says so when an agent gets something wrong. that correction is what the learner learns from
- reads the weekly report

## 4. a scoreboard

two numbers, every week. if the memory is working, the first goes up and the second goes down.

```
| week of    | positive reply rate | times we corrected an agent | note                    |
|------------|---------------------|-----------------------------|-------------------------|
| 2026-01-05 |                     |                             |                         |
| 2026-01-12 |                     |                             |                         |
| 2026-01-19 |                     |                             |                         |
```

- **positive reply rate**: positive replies divided by people emailed, from your sending tool. label replies first (positive, objection, not now, no, out of office) so out-of-office replies don't count as wins
- **times we corrected an agent**: count the corrections the learner logged that week

if corrections aren't going down after a month, look at which rule keeps getting corrected. it usually lives in two places, or nobody wrote it down.

## where to start

1. make the repo and write AGENTS.md (30 minutes)
2. add one skill for the job you hand to agents most
3. connect your sending tool read-only and run the weekly report once by hand
4. turn on the workflow builder. it's the one that compounds
5. start the scoreboard this week, even if the first row is "unknown"

built by @itzSaasified. we run a version of this for our own outbound. arnies does the campaign memory and live data part for you.
