# the x to linkedin to email workflow

this is the workflow we used to build a launch list in arnies: find people posting about something they just built, match them to linkedin, find a work email, and open with their post.

our x campaigns got 3 positive replies from 249 people. our best other list got 1 from 420. those are our results, so test the workflow on your own market.

## what you need

- arnies
- a description of your market and the products or launches you want to find
- your offer and who it helps
- a place to review the resulting leads and campaign

replace the [blanks] in each prompt with your own details. before a run, arnies shows you 10 rows and the cost first. nothing sends until you approve.

## find launch posts on x

we found 2,316 people posting about products they had just built.

```text
find people on x posting about a product they recently built or launched in [market]. look for posts about [product types or keywords]. save the post and any public profile details for review.
```

## filter for real founders

ai read the posts and dropped brands and noise, leaving 461 real founders.

```text
read the posts in [list]. keep people who appear to be founders or builders who recently launched a product relevant to [market]. remove brand accounts, unrelated posts, and noise. include a short reason for each decision.
```

## match people to linkedin

we kept only high-confidence linkedin matches, leaving 122.

```text
match the people in [filtered list] to their linkedin profiles using their public x profiles, posts, product details, and other available evidence. keep only high-confidence matches. show the evidence for each match and mark uncertain ones for review.
```

this is the hard part. an x profile may give you a handle without a clear name, company, or email. a similar name alone isnt enough to know youve found the right person. check the post, product, and profile details together, and leave uncertain matches out.

## find and check work emails

we found 53 work emails and emailed 51 people.

```text
find and verify a work email for each high-confidence match in [matched list]. use the person's current company and available public evidence. mark emails that cant be verified for review and leave them out of the send-ready list.
```

## write the outreach

open with the post that made the person relevant, then connect it to your offer. review the message and the send-ready list before approving anything.

```text
draft a short cold email for each person in [verified list]. open with their launch post using the pattern "saw your tweet about launching [product]..." and connect it naturally to [offer] for [audience]. use only details supported by the post or profile, and prepare the campaign for my review.
```

arnies shows you 10 rows and the cost first. nothing sends until you approve.