# pre-launch deliverability checklist

one page. tick every box before a cold email campaign goes out. if one fails, dont send.

in a lot of our campaigns we get 2 to 8% positive replies. 8% is the outliers, the best campaigns, not a flat rate. none of that happens if the email lands in spam, so this runs first.

## domains

- [ ] sending from lookalike domains only, never your main domain
- [ ] three inboxes per domain
- [ ] every sending domain opens a real website (root and www, http and https all land on your site)
- [ ] one brand per domain, and no inbox is reused across brands

## dns (all three on every domain)

- [ ] SPF record present and read back as plain text. no stray characters, for example a non-breaking space before the final ~all
- [ ] DKIM signing on and passing
- [ ] DMARC record at _dmarc.yourdomain, at least p=none
- [ ] all of the above checked again after any nameserver change

## inboxes

- [ ] mailboxes connected to your sequencer by you, no passwords handed to a supplier or put in an email
- [ ] warmup has run 21 or more actual days, with 7 day warmup health at 95% or better
- [ ] spare inboxes (about half as many again) are warming for the next three weeks
- [ ] your daily volume is set per campaign by you, far below the provider's hard cap (Google Workspace: 2,000 messages a day per user)

## placement (a warmup score is not placement)

- [ ] real copy sent from each inbox to a Gmail and an Outlook address you own
- [ ] it landed in the inbox, not promotions or spam
- [ ] you replied from each, and the reply reached the sending inbox and your sequencer
- [ ] an inbox placement test run across the domain

## the daily gate (an inbox sends only if all five pass)

- [ ] active, warmup running
- [ ] 7 day warmup health 97% or better
- [ ] 7 day spam 3% or lower
- [ ] 3 day bounce under 5%
- [ ] SPF passes

## the list

- [ ] only emails that verified as valid. invalid, catch-all and unknown skipped
- [ ] deduped against past contacts, customers, competitors and opt-outs
- [ ] right person, right company, in the role today
- [ ] you read the first 10 rows

## the email

- [ ] subject says what the email is about, no fake Re:
- [ ] one idea, one ask, about 60 to 90 words
- [ ] no video and no link in the first email
- [ ] every fact in the opening line is true and connects to your offer, or there is no opening line
- [ ] saved copy opened in the sender tool: merge tags show real values, not first_name or company_name
- [ ] test email to yourself read on a phone
- [ ] every follow up adds something new, and the sequence stops on any reply

## compliance and stop rules

- [ ] working opt out, honoured within 10 business days, valid postal address, honest from line (US CAN-SPAM, no business to business exception)
- [ ] spam rate in Gmail Postmaster Tools under 0.3%
- [ ] pause an inbox when its campaign bounce reaches 5% of sends
- [ ] if replies drop later: check inboxes first, then spintax, then targeting, then copy

## sources (read 9 December 2026)

- [Gmail sender guidelines](https://support.google.com/a/answer/81126)
- [Gmail sending limits in Google Workspace](https://support.google.com/a/answer/166852)
- [Yahoo sender best practices](https://senders.yahooinc.com/best-practices/)
- [Microsoft, Outlook requirements for high volume senders, 2 April 2025](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)
- [FTC, CAN-SPAM Act compliance guide for business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)

the thresholds in the daily gate and the warmup line are the ones we run on our own inboxes. the full steps are in the [cold email sop](../cold-email-sop/).

by @itzSaasified · arnies.ai
