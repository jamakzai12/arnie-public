# our agent setup for outbound

this is the setup that runs our outbound and our content every day. it is a handful of systems with clear jobs, plus a person who says yes or no. not a hundred agents.

the one rule that holds it together: a human approves every draft before it goes out. nothing below changes that.

![how the systems and lanes fit together](system-map.png)

## the systems and their jobs

| system | its job | what it never does |
| --- | --- | --- |
| Grok Bot | the business orchestrator. runs the agents and keeps every lane moving | approve its own work |
| Claude Code | writes the code, plans the work, does the research and builds the data | ship without review |
| Claude Opus | drafts the posts | publish |
| humanizer | passes or fails each draft | post, or fix the draft itself |
| Codex | the reviewer. nothing ships until Codex has checked it | write the thing it reviews |
| Airtable | holds every account, draft and campaign, and the status of each | hold the rules (those live in GitHub) |
| Arnie | holds the GTM context, so an agent gets all of a campaign's context in one tool call | decide what gets sent |
| GitHub | stores the docs and the skill files every agent reads | hold live records |
| a human | approves every draft before it goes out | get skipped |

## the lanes

each lane is one area of work with its own skill file and its own queue. Grok Bot runs them side by side.

- **X.** drafts posts from our interviews and research and puts them in the queue for review.
- **LinkedIn content.** drafts LinkedIn posts from the same sources and sends them through the same review.
- **LinkedIn ops.** gets accounts ready, connects the ones that pass every check and builds the campaigns. the full setup is in [our LinkedIn outreach system](../linkedin-outreach-system/).
- **Reddit ops.** research and drafts. the humanizer reviews every draft. a person posts.
- **GTM infra.** domains and inboxes: checks authentication and warmup, and separates senders that are ready from ones that are held. the steps are in the [cold email sop](../cold-email-sop/).

## where everything lives

keep one home for each kind of information. if two places hold the same thing, they drift apart and the agents start acting on the stale copy.

- **Airtable: the live records.** every account, draft and campaign, with a status column. approval lives here too. a draft is approved when its row says so, not when someone says so in a chat.
- **GitHub: the rules.** the docs and the skill files. a skill file says how a lane does its job, what it must check, and what it must never do. every agent reads its skill file before it starts work.
- **Arnie: the GTM context.** the buyer, the offer, the lists and the campaign. one tool call gives an agent all of it, so it never works from half a brief.

## how a draft goes out

![how a draft goes from first version to live](draft-flow.png)

1. Claude Opus writes the draft, using the context from Arnie and the lane's skill file.
2. the humanizer reads it. pass or fail, nothing else. a fail goes back to step 1 with the reason.
3. Codex checks it: facts against the source, numbers against what we have already said in public, and the lane's rules. a fail goes back to step 1.
4. the draft sits in Airtable for a person to read.
5. a person approves it, edits it, or rejects it. only an approved row goes out.

code works the same way. Claude Code writes it, Codex reviews it, and it ships only after the review.

## the weekly routines

three jobs run every week so the setup gets better instead of messier.

- **clean up.** tidy the files and the memory: merge duplicate notes, fix stale summaries, and keep the history instead of deleting it.
- **learn from the chats.** read the week's chats for the corrections and patterns that keep coming up, then write them into the skill files. only save a lesson if it would change what an agent does next time.
- **report.** write one weekly report on what's working in GTM and what isnt, from the real numbers.

## the rules we run by

- a saved routine is not proof it ran. check the run, the receipt and the record it changed.
- a number comes from a real source or it doesnt go in. no source means ask, never guess.
- missing access means unknown, not zero.
- having permission to run is not approval to publish. those are two different gates.
- separate planned, built, tested and live. only call something done when it is.

## start your own with one lane

1. pick the lane where you spend the most time today.
2. write its skill file and put it in GitHub (template below).
3. make the queue in Airtable with a status column: draft, passed, reviewed, approved, live.
4. let your orchestrator run that one lane on a schedule.
5. put the humanizer, the reviewer and your own approval between the draft and the post.
6. add the weekly clean up, learn and report jobs.
7. once it runs a week without you fixing it, add the next lane.

```text
# skill: [lane name]

## job
[one line: what this lane produces, for whom]

## reads before starting
- [where the context comes from, for example the campaign in Arnie]
- [the queue in Airtable and which status to pick up]

## steps
1. [step]
2. [step]

## checks before handing over
- [fact checked against its source]
- [number already stated in public, or a source for it]

## never
- post, send or publish
- invent a number, quote or client name
- mark its own work approved

## hands over to
[the next system, and the status it sets in Airtable]
```

this is a template to fill in, not one of our own skill files.

by @itzSaasified · arnies.ai
