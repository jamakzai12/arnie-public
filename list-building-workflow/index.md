# the list building workflow

this is the order i build an outbound list in, from "who do i sell to" to a list of verified emails that is safe to send to. the columns, the prompts and the checks are all here.

we book 50-100 calls a month in strong months. the list is where every campaign starts, so i get this part right before anything is written or sent. that number is ours, so test the workflow on your own market.

i run it in arnies. the order works in any table tool, a clay table or a spreadsheet, because each step is just a column and a gate. the prompts below are templates with [blanks] to adapt. they are not an export of my live setup.

## the order, in one list

1. write the market down: the circle, the stars, and who to leave out
2. split the circle into slices and count each one
3. take one company all the way through before you build the whole set
4. build the company table
5. add the lists no database has
6. rate every company for fit, with a reason
7. find people only at the companies that fit
8. find emails last, one source at a time
9. check every row, then check the emails
10. over-provision, dedupe, read the funnel, then hand off to the campaign

## 1. write the market down

split your rules into two kinds.

- **the circle** is what a search tool can actually filter: industry, country, company size.
- **the stars** are what makes a company a great fit but cant be filtered reliably: hiring for a role, sells to other businesses, uses a certain tool, raised money recently.

search the circle. check the stars after you have the list. make the circle big enough to hold every star, and no bigger. if you put the stars into the search itself, the filter quietly drops companies that fit but arent tagged the way the database expects.

write down who to leave out as well: customers, competitors, anyone you have already emailed, anyone who opted out.

prompt:

```text
build a company list of my whole market.

the circle (search filters): [industry], [company size], [countries]
the stars (check after, with a reason): [what makes a great fit]
leave out: [customers, competitors, past contacts, opt-outs: list or link]

before you search anything, show me the filters and the segments you plan to use, and count each segment. dont pull any pages yet.
```

check what comes back. fixing a sentence is free. fixing a few thousand rows you paid for isnt.

## 2. slice it and count it

search tools cap what they show you. linkedin sales navigator, for example, shows at most 2,500 lead results (100 pages) or 1,000 account results (40 pages) for one search. if your search says 40,000 companies, you have seen a small part of the market and it is easy to mistake that part for the whole thing.

split the circle until every slice fits under the cap. country, company size band and industry are the usual cuts. keep one row per slice: the filters, the page you have reached, what came back, the next page to pull. if a slice fails you can see which one and fix it without starting again.

dont split smaller than your volume. there is never enough volume to give every tiny slice its own campaign. slice to pull the whole market, then group the slices back into a few angles when you write.

then count before you pull. run each search for a single result and read the total. a count isnt a list, so nothing goes in your table yet. then read the first page and ask: are these the kind of companies we wanted? keyword search matches company names too. search "outbound" and you can get a travel firm called Outbound Explorers. if the first page is wrong, fix the search before you buy more pages.

## 3. take one company all the way through

before you build or score the full set, carry one company through: the company, the right person, a checked email, a drafted message. if that works, the full pull is worth doing. if it breaks, you found the problem on one row instead of a thousand.

## 4. the company table

one row per company. these are the columns:

| column | what goes in it |
|---|---|
| company name | as the source gives it |
| website / domain | validated, never guessed |
| segment | which slice it came from |
| source | the search or list it came from, with a link |
| size, location, funding | whatever the search already returned, so you dont pay twice |
| fit | High, Medium, Low, No match or Unknown (step 6) |
| fit reason | one line of evidence |
| status | pulled, kept, dropped, held |

pull every page of every slice into the same table. a company that turns up in two slices appears once. dedupe on the source's own company id first, then on the website.

if you only have a company name, the domain is a lookup, not a guess. use a domain resolver or a search column, store the candidate and the evidence, and check it against the company name, location or product. never build "companyname.com" with a formula.

## 5. add the lists no database has

big databases are weakest on niche markets, young companies and companies outside the US. those companies usually sit on a list someone already maintains:

- investor portfolio pages
- accelerator batches
- industry associations and member directories
- conference and event speaker, sponsor and exhibitor pages
- job boards
- your competitors' audiences

each one becomes its own slice in the same table, with the source link on every row. the page decides who is on the list. you only clean up the names and find websites. never add a company the page doesnt list.

prompt:

```text
add every company on this page as its own segment: [link]

only include companies that are actually listed there. keep the source link on every row, find each company's website, and remove any we already have in the company table.
```

for a worked example of a list built from posts on x, see [the x to linkedin to email workflow](../xleads/)

## 6. rate every company before you look for anyone

search filters give you candidates. fit is a separate decision. rate every company before you pay for people or emails.

the rating has five outcomes: High, Medium, Low, No match, Unknown.

- High and Medium continue to paid people search, email finding and writing.
- Low and No match stop there, behind a visible condition.
- Unknown is held for research. dont reject it and dont pass it.

keep the rubric the same on every row: who the buyer is, the criteria that count, kinds of company that fit, and common mix-ups that dont. put only the row's evidence in front of the rater, and ask it for the label. add a separate column for the reason when you want to read why.

if the evidence is missing, read the company's homepage for free before you pay for any scraper. if essential facts are still missing, hold the row and write down which fact.

prompt:

```text
score every company in the table: High, Medium, Low, No match or Unknown.
a great fit is: [your stars, in one or two sentences].
common mix-ups that are not a fit: [one or two kinds of company].
write the reason next to each score, with the evidence you used.
dont look for people at Low or No match companies.
```

then open ten rows and read the reasons. if the reasons are wrong, fix the description of a good fit and rescore. dont fix rows one by one.

signals decide who goes first, not who is a fit. the ones i use: hiring for the role you help with, just raised, new office or region, new leader, new product launch, switched tools. a signal tells you something changed. it doesnt tell you what hurts, so dont write as if it does.

## 7. find people only at the companies that fit

people go in a second table, each one linked to their company. dont use a broad people search to discover your market. companies first.

search each kept company by its website, using one or two broad words for the job plus a seniority level. for example "sales" or "revenue" plus head, director or VP. dont use exact job titles. at companies under about 500 people, exact titles often come back empty. under about 50 people, the big databases may have almost nobody listed.

prompt:

```text
for companies rated High or Medium, find the person who owns [function]. search each company by its website with one or two broad words plus seniority, like "sales" or "revenue" plus head, director or VP. show me one finished company first, then do the rest.
```

the person row keeps these columns:

| column | what goes in it |
|---|---|
| person name | |
| current title | the latest active role, not an old board or advisor role |
| current company | |
| company domain | |
| profile url | |
| work email | filled in step 8 |
| email verification status | filled in step 9 |
| source | where the row came from, with link and date |
| identity evidence | why you think this is the right person |
| current role evidence | why you think they work there now |
| failure reason | when a step didnt work |
| action status | READY, REVIEW, MISSING_IDENTITY, STALE_ROLE, COMPANY_MISMATCH, EMAIL_UNVERIFIED or NO_MATCH |

when a fact is missing, write Unknown. dont guess.

## 8. emails last, one source at a time

only run this for people at companies that fit. you never pay to find an email for someone who was never a fit.

build the email waterfall as one column per source:

1. one column per email finder, each given the strongest identity you have: first name, last name, company domain.
2. each column has a visible condition so it only runs after the one before it completed with no result. a job that is still pending or rate limited is not a miss.
3. keep each finder's raw result separate from the email you take from it.
4. one final column picks the first acceptable email from the columns above. everything after this reads the final column, never a raw one.

a starting order we have used when all three were live and fitting: Dropleads, then Hunter, then LeadMagic. the order isnt permanent. check each tool's current price, coverage and results on a small sample before you lock it. one tool failing is not a reason to swap your whole table.

stop and fix the route if the first rows show wrong-person matches, the wrong company, or a high cost per email you recover. dont widen a failing route.

if someone has no email after the waterfall, that is a property of the company, not of effort. dont rerun the whole table to fill a few gaps.

## 9. check every row, then the emails

validate in this order:

1. confirm the company
2. confirm the person's identity
3. confirm their current role
4. confirm they match the buyer you want
5. find contact details for the channel you will use
6. verify those contact details
7. approve the outreach separately

an email being findable is not proof the person is a valid prospect.

compare the email domain with the person's current company domain. flag free mail, agency and previous employer domains. a mismatch is a review, not proof of fraud. if more than about 20% of a decent sample mismatch, treat the contact finding route as failed and fix how you match companies and people before you spend any more.

then verify every email with a checker. only emails that come back valid go in the send list. skip invalid, catch-all and unknown, and write down how many you skipped. a finder saying it found an email is not the same as an email that is verified.

give every row one action status and a reason. only READY rows go to the campaign.

## 10. over-provision, dedupe, read the funnel

- if you need N complete prospects, source about 1.4 times N candidates, then filter down to the best N complete rows at the end. dont chase missing rows one at a time.
- i plan a first batch of at least 300 people unless the campaign needs a different size.
- dedupe against everyone you have already contacted, your customers, your competitors and anyone who opted out. a campaign tool that blocks duplicates will drop some of your list. thats the tool doing its job.
- a list is not a campaign. nothing sends from this workflow.

read the funnel, not the headline number. the number a data source shows you is a claim. your market is what is left after the checks. count every stage:

raw rows, then real companies, then after duplicates, then rated High or Medium, then people found, then emails found, then emails verified.

prompt:

```text
show me the funnel for this list: what each source said it had, companies pulled, real companies, after duplicates, rated High or Medium, with the right person found, emails found, and emails verified. then list the segments we havent pulled yet.
```

the list of segments you havent pulled yet is your next move.

## when you really have run out

dont start again from scratch. widen one step at a time:

1. new slices: the next country, the next size band, a closely related industry, another list from step 5.
2. new situations: the same companies at a different moment, using the signals in step 6.
3. new angles: the same people with a different reason to reply. change the offer angle first, then who you target, then the copy. one at a time.

each of these is a new slice in the same table, with the same checks and the same funnel.

## quality check before it goes to a campaign

- right company, right person, in the right role today
- fit rating and written reason on every kept row
- every email verified, catch-all and unknown skipped
- duplicates removed, including against past contacts and opt-outs
- one finished row read end to end by you
- the first 10 rows and their drafted emails read by you before anything sends

## sources

- LinkedIn search result limits (2,500 lead results across 100 pages, 1,000 account results across 40 pages), as quoted from LinkedIn Help by Supered, 2 October 2026: https://www.supered.io/blog/sales-navigator-search-filters/ (read 9 December 2026)
- everything else is how we run it, from our own notes. provider names are examples of tools we have used, not an endorsement of any price or coverage.

by @itzSaasified · arnies.ai
