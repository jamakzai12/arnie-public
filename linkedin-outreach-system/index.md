# our linkedin outreach system

this is how we set up and run LinkedIn outreach: the accounts, the warm-up, the profile, the invites and messages, the follow up, and what to do when an account gets limited.

we send around 10,000 LinkedIn invites a month and book about 100 calls from them. those are our numbers, so test everything here on your own market.

![from account to booked call](warmup-to-outreach.png)

## the part most people miss: trust, not just volume

most advice about LinkedIn limits is about how many invites you send. volume matters, but LinkedIn restricts accounts based on trust, not just volume. so the work starts long before the first invite.

what we build trust on:

- the account's age
- a verified identity
- a profile that looks like a real person doing a real job
- the same browser, the same proxy and the same login every time
- a slow ramp before full volume

that is why we start with aged, ID-verified accounts instead of new ones.

no setup makes an account restriction-proof, and this one doesnt either. LinkedIn's [user agreement](https://www.linkedin.com/legal/user-agreement) limits automation, so read it and decide what risk you accept. everything below is about lowering that risk. none of it removes it.

## 1. the accounts

- **age first.** we only load accounts that are at least 6 months old. a younger account goes into quarantine and doesnt send. if you dont know an account's age, find out before you use it. the joined date is under "About this member" on the profile.
- **verified identity.** use ID-verified accounts.
- **authenticator two-factor login.** set up an authenticator app on every account before it is loaded. we dont load an account without one. a code sent by email is not the same thing.
- **one owner at a time.** we never load an account that is already attached to someone else's campaign.

## 2. one proxy and one browser per account

- give every account its own proxy. never share one between accounts, and keep it in the account's country.
- keep the account's browser profile, cookies and proxy together. each time an account moves between tools, those can change. we treat that as a risk, so we keep them paired and log every change. we cant prove a change like that causes a restriction, but it is easy to avoid.
- if the proxy fails, stop that account. dont fall back to a direct connection.

## 3. fix the profile before the first invite

the profile is what people open when your invite arrives. we fix it first, and no account sends until it is done. the order we work in:

1. turn off "notify your network" so the edits dont post updates.
2. banner: one clear idea, nothing from an old employer.
3. headline: role plus what you help with. the first 60 to 70 characters still have to make sense on a phone.
4. about: a short landing page, not a CV. start with the work, name the problem, show how you work, end on the outcome.
5. current experience: 3 to 5 plain bullets. what you do, how, and why it matters.
6. skills: only ones that fit the role.
7. featured: one useful proof asset if the account has the section.

no fake numbers, no fake client logos and no "helping companies 10x revenue".

## 4. warm-up

we use the sending tool's built-in warm-up on every account it loads. it starts at 100 connection requests a week and ramps up to 200 a week, on its slow speed setting.

- dont skip the ramp because an account is aged. age and ramp do different jobs.
- if a warm-up gets switched off, switch it back on before the account sends again.
- when you test something, change the note or the copy, never the volume.

## 5. the connection and message flow

1. **send the invite blank.** no note is our default. it's a choice for our campaigns, not a claim that blank invites always get more accepts.
2. **wait for a real accept.** a pending invite is not a connection.
3. **first message one day after they accept.** one real thing you saw (their post or their company), then the offer. under 350 characters, no links.
4. **one follow up seven days later,** only if they havent replied. it should add something, not ask "any thoughts?".
5. **stop on any reply, no, or opt out.** a person takes over the conversation from there.

a person approves every message before it sends: the exact copy, the person and the account. never send a placeholder, and never claim you saw a post when you only saw their website.

## 6. limits and restrictions

when an account gets stopped, write down which check it hit. they are different problems:

| what you see | what we do |
| --- | --- |
| asked to verify identity | pause the account and complete the check. log it as an identity check, not a ban |
| phone PIN | pause it and treat it as an identity check |
| security check or captcha | pause it until the check is solved. dont start the account again before that |
| a code sent by email | treat it as a login problem and take the account out of sending |
| password rejected | stop after three failed logins. dont keep retrying |
| proxy fails | swap the proxy. that is a proxy problem, not an account restriction |

- dont hammer a stuck login. more attempts wont fix it.
- log when each account was loaded and when it hit a problem. the gap between the last healthy check and the first problem is all you know. dont invent an exact time.
- before you change anything in the setup, save how things stand now. otherwise you cant tell if the change helped.
- an account that is quiet is not proof it is healthy. check it.

[LinkedIn help on restricted accounts](https://www.linkedin.com/help/linkedin/answer/a1340522).

## 7. what to track

- invites sent, accepts and replies per account and per campaign
- calls booked
- each account's age, load date and any check it hit
- one change at a time, so you know what moved the number

## where Linkedify fits

the hardest part of this to fix later is step 1. you cant make an account older and you cant fake a verified identity. that's the part we built [Linkedify](https://linkedify.net/) for: aged, ID-verified LinkedIn accounts for outreach. if you already have good accounts, use them. the rest of this system works the same either way.

## sources

- [LinkedIn user agreement](https://www.linkedin.com/legal/user-agreement)
- [LinkedIn help: restricted accounts](https://www.linkedin.com/help/linkedin/answer/a1340522)

the age rule, the warm-up ramp, the message timing and the call numbers are the ones we run on our own accounts. the email side is in the [cold email sop](../cold-email-sop/).

by @itzSaasified · arnies.ai
