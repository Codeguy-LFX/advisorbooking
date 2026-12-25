# ContractorSigned cold email strategy

Hand this to the wizard at the strategy step instead of answering the interview from scratch.

## Who we email

- **Company:** sells to U.S. home-service contractors (HVAC, plumbing, electrical, roofing and similar trades).
  Three kinds: software, payments, and lead or marketing vendors. Companies that sell to MSPs are a second
  list with their own campaign.
- **Size:** about 3 to 30 million a year, with 50 or more paying customers. Based in the U.S. or Canada,
  selling in the U.S.
- **Paid again and again:** subscriptions, retainers, processing or usage. Not one-time sales.
- **Has 2 or more full-time closers.** A company with no reps cannot take what we book.
- **People, in this order:** founder or CEO; head of sales (CRO, VP Sales); head of growth or marketing
  (CMO, VP Marketing, VP Growth); head of revenue operations.
- **One or two people per company.** Start with the founder or CEO and the head of sales.

## Who we leave out

- Companies that sell to homeowners, not to contractors or MSPs.
- Companies under 3 million a year, under 50 paying customers, or with no full-time closer.
- Very large companies (over 500 employees). They buy differently.
- Staffing firms and one-time project shops.
- Current customers and anyone in an open deal. File them in `suppressions` with reason `customer`.

## List filters to start from

- Run one list per kind of company, so the first line of each email can match.
- Software: field service software, field service management, HVAC software, plumbing software, roofing software,
  contractor software, dispatch software, home services software.
- Payments: contractor payments, home services payments, contractor financing, field service payments.
- Lead and marketing vendors: contractor leads, home services leads, contractor marketing, HVAC marketing,
  call answering for contractors, contractor coaching.
- MSP list (separate campaign): MSP software, PSA, RMM, MSP marketing, MSP leads.
- Head count: 20 to 200.
- Location: United States, Canada.
- Titles: founder, co-founder, CEO, CRO, VP Sales, Head of Sales, VP Marketing, CMO, VP Growth, Head of Growth.

Expect a small list. There are only so many of these companies. A few hundred companies and under a thousand
people is normal. That makes every email count: check the first 50 leads by eye before sending.

## The offer

- We find contractors or MSPs who match your best customers, book them on calls with your sales team,
  and help you close them.
- No setup fee and no retainer.
- We keep 20% of what new customers we bring pay you, for as long as they stay your customer.
- Customers you already have, and customers you find yourself, stay yours.
- If we bring no customers, you pay nothing.

## What we never say

- No results, case studies, client names or numbers of clients.
- No promise of sales calls, customers or revenue.
- No money signs, no links in the first email, no request for a call in the first email.
- Not the word "fit". No exclamation points. No dashes.

## What we ask for

A reply. The first three emails offer "the one page on how it works". That page is in `sequence.md`.
A call is offered only after they reply.

## Replies

- "Yes", "send it", "now": send the one page the same day. Tag the contact `cs-lead` in the CRM.
- "Later": note the month and check back then.
- "No thanks" or anything like it: add to `suppressions` with reason `opt_out` the same day.
- "Wrong person": thank them, ask who owns new customer growth, add that person as a new lead.
