# the cold email sop

this is the order i set up and run cold email in: domains, inboxes, warmup, a placement test, the list, the copy, the follow ups, then what to do when replies drop.

in a lot of our campaigns we get 2 to 8% positive replies. 8% is the outliers, the best campaigns, not a flat rate. we book 50-100 calls a month in strong months. those are our numbers, so test everything here on your own market.

use it as a checklist. work top to bottom and dont skip a step because it looks boring. the boring steps are where most dead campaigns die.

## the rule that runs all of it

when replies are low, fix things in this order:

1. offer
2. who you send to
3. the email

and change one thing at a time, so you know what fixed it.

when replies were fine and then drop, the order flips. check the technical side first: inboxes, then spintax, then targeting, then copy. most of the time the emails stopped landing, and no copy rewrite fixes that.

## 1. write the offer before you buy anything

if you cant say who it helps and what they get in one line, cold email wont fix it.

write it as: who it is for, the problem, what they get, and what you ask them to do next. the ask should be something they get, not "a quick call". more on that in step 9.

## 2. domains

- send cold email from lookalike domains only. never from your main domain. your main domain carries real mail (customers, invoices, your own team) and a reputation problem on a sending domain must never reach it.
- run three inboxes per domain.
- every sending domain must open a real website. a parking page on a sending domain looks like spam infrastructure. forward the root and the www version to your real site, on both http and https, and open all four combinations yourself to check they land on your site.
- keep brands separate. one brand's domains send that brand's mail. an inbox that has ever sent one brand's campaigns never gets reused for another brand.
- you log in to the registrar and you pay. dont hand registrar logins to a supplier.

## 3. inboxes

- we use Google Workspace mailboxes. google caps each workspace user at 2,000 messages a day (google says limits can change without notice). that is a ceiling, not a target. cold sending volume should sit far below it.
- if a supplier sets the mailboxes up for you, they will ask for your sequencer login so they can upload them. decline. connect the mailboxes to your sequencer yourself, or make a scoped account for the supplier that you can revoke. never put a password or an api key in an email body. if you already did, change it.
- capacity is not permission. owning 30 inboxes doesnt mean you send 30 inboxes worth of email. you approve a volume per campaign.

## 4. dns: spf, dkim, dmarc

set all three on every sending domain before warmup starts.

- SPF: one record that lists who may send for the domain.
- DKIM: the signing key your mailbox provider gives you.
- DMARC: a record at _dmarc.yourdomain with at least p=none.

what the big inboxes say publicly (links at the bottom):

- Gmail: since 1 February 2024 every sender needs SPF or DKIM. anyone sending 5,000+ messages a day to Gmail needs SPF, DKIM and DMARC, and one click unsubscribe on marketing mail. keep your spam rate in Postmaster Tools under 0.3%.
- Yahoo: the same bulk sender rules, spam rate under 0.3%, unsubscribes honoured within 2 days.
- Outlook.com, Hotmail and Live: from 5 May 2025, senders of 5,000+ a day need SPF, DKIM and DMARC at p=none or stricter.

you will send far less than 5,000 a day from any one domain, but those are the rules the filters are built around, so meet them anyway.

check the records after you write them. one thing that bit us: an SPF record that looked right but had a non-breaking space before the final ~all. it failed SPF across a batch of our domains and we only caught it in an inbox audit. paste the record in as plain text, then run it through a lookup tool and read the result. check again any time you change nameservers.

## 5. warmup

- connect the inboxes to your sequencer and switch warmup on. expect 14 to 21 days.
- we treat an inbox as ready after 21 or more actual warmup days and a 7 day warmup health of at least 95%.
- a warmup score is not inbox placement. a score near 100% only proves the warmup network is swapping mail. it says nothing about whether your real emails reach real inboxes.
- use more than one warmup provider if you can.
- keep spares. before the first send, keep about half as many extra inboxes warming for up to three weeks. when inboxes start dying, you swap in warm ones that day instead of waiting three weeks.

## 6. the placement test

do this before you attach any inbox to a campaign.

1. send a real email (your actual copy, with a placeholder name) from the inbox to a Gmail address and an Outlook address that you own.
2. check where it landed: inbox, promotions, spam.
3. reply from each. check the reply reaches the sending inbox and shows in your sequencer.
4. run an inbox placement test tool across the domain. we use InboxKit for this.

if it lands in spam, the inbox is not ready, however good the warmup score is.

## 7. the daily gate

an inbox sends today only if it passes all of these. this is the gate we run on our own inboxes:

- status is active and warmup is running
- 7 day warmup health at 97% or better
- 7 day spam at 3% or lower
- 3 day bounce under 5%
- SPF passes

pause an inbox when its campaign bounce rate reaches 5% of its sends. check the list before you put it back.

## 8. the list

the full workflow is in the [list building workflow](../list-building-workflow/). the short version for this sop:

- only send to emails that came back valid. skip invalid, catch-all and unknown.
- dedupe against everyone you have already emailed, your customers, your competitors and anyone who opted out.
- rate every company for fit before you pay to find emails. only clear mismatches get dropped, everything else goes ahead.
- the person must be in the right role, at the right company, today. an email being findable is not proof they are a valid prospect.

## 9. the copy

**first three lines.** these show in the inbox preview before anyone opens it.

- line 1: something true about them. not "hope you're well". example: "saw you're hiring 3 recruiters in Leeds."
- line 2: the problem that comes with that fact, in their words, before anything about you. example: "new recruiters need people to call on day one, and building that list by hand takes a week."
- line 3: what you do, as what it does for them. your name can wait for the signature.

(example rewrite with made up names, not a sent email of ours.)

**the rest of the rules we write by:**

- one idea per email, in plain buyer language. a concrete consequence beats "save time" or "grow revenue".
- 60 to 90 words is a good place to start for a simple cold email. cut filler before you cut useful detail. no word count guarantees replies, so test it.
- the subject says what the email is about and matches the body. about seven words is a fair starting point. no fake "Re:", no fake urgency.
- one ask. swap "quick call?" for something they get: "want me to send you 10 companies that fit your offer, and why i picked each one?" or "i wrote a first cold email for your new product, want me to send it over?" keep the call for after they have seen something worth talking about.
- no video and no link in the first email. put one relevant example in the text instead.
- one personal opening line at most, two sentences max: what they do or said, then why that makes your offer useful. if you have no real fact, send the plain version with no line. a fact that doesnt connect to your offer ("congrats on the new office") is decoration. a guess about their pain ("your team must be overwhelmed") is a claim you cant back up. cut both.
- only offer what you can actually give. dont call an idea a report, and dont promise a free audit nobody asked for.
- hiring, a launch or a funding round tells you something changed. it does not tell you what hurts.

**merge tag check.** before you activate, open the saved emails inside the sender tool and read them. we once caught a campaign, saved and set to start, where the name fields would have printed as the literal words first_name and company_name because the curly braces were stripped on the way in. nothing had sent yet. send yourself a test with a real lead row, and read it.

## 10. the sequence and the follow ups

- keep it short. a campaign we set up recently had four emails. i dont have a logged gap between emails that beats the others, so dont trust anyone's universal number, including mine. pick waits that give a person time to see it, then test.
- every follow up has to add something: a relevant proof point, a useful comparison, an answer to a likely objection, or a different consequence of the same problem. "just checking in" isnt a reason to reply.
- if you cant name what a follow up adds, delete it and run a shorter sequence.
- put the waits and the sending window in the sequencer's campaign settings.
- stop the whole sequence the moment anyone replies, and stop it if they decline.
- a follow up that is only the first email again is worse than no follow up.

## 11. launch

1. read the first 10 rows and their drafted emails yourself before anything sends.
2. check each one: right person, right company, fact is true, merge tags render.
3. start small. widen only after the first batch looks right.
4. set the volume per campaign yourself. dont let the number of inboxes you own set it.

## 12. read your replies

read your last 20 replies and find the line you see most.

- mostly out of office, or nothing at all: people may not be seeing it. rule this out first. send the email to a Gmail and an Outlook address you own and see if it lands.
- "not interested" or "we already have something": they understood and dont want it. that's the offer. ask the next 5 who say no: "was it the timing, or is this just not something you need?"
- "not my area" or "we're too small": it reached the wrong people. that's the list. put 10 of them next to your best 3 customers and compare job title and company size.
- "what is this?" or "what do you actually do?": they couldn't tell what you offer. that's the copy. read your first 2 lines to someone outside your industry and ask what you sell.

fix in this order: offer, then who you send to, then the email.

## 13. answer a positive reply

someone writes "sounds interesting, how does it work?"

- dont send "thanks for getting back to me" and a calendar link. their question is still open, and they have to leave the email, find a slot and remember why they said yes.
- answer what they asked, in one line.
- offer two real times in their time zone, so they can reply with one word.
- put your calendar link last, as the backup.

if they book and dont turn up, the usual causes are: the invite doesnt say why they booked ("your 10 best fit companies, 15 min" beats "intro call"), the call is too far away, nobody messaged them the day before, the invite went to spam, or you chased them with guilt. send one easy note with two new times: "no worries, missed you today. tuesday 10 or thursday 3?"

## 14. when replies drop

check in this order. dont touch the copy first.

1. inboxes: are the emails landing in spam? run the placement test again.
2. if they are, swap in warm spare inboxes. you kept them warming for exactly this.
3. spintax and other variables that can hurt placement.
4. targeting.
5. copy. only now, and test new angles that offer the same thing a different way.

## the legal minimum

this is not legal advice. the US CAN-SPAM Act has no business to business exception. in short: dont fake the from line or the subject, give a working way to opt out, honour opt outs within 10 business days, and include a valid postal address. check the rules where your recipients live (the UK and EU have their own).

## sources

public facts used above, all read on 9 December 2026:

- Gmail email sender guidelines: https://support.google.com/a/answer/81126
- Gmail sending limits in Google Workspace: https://support.google.com/a/answer/166852
- Yahoo sender best practices: https://senders.yahooinc.com/best-practices/
- Microsoft, Outlook requirements for high volume senders (2 April 2025): https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730
- FTC, CAN-SPAM Act compliance guide for business (published 9 August 2023): https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business

everything else is how we run it, from our own notes. the example emails use made up names.

the one page version of the setup steps: [pre-launch deliverability checklist](../deliverability-checklist/).

by @itzSaasified · arnies.ai
