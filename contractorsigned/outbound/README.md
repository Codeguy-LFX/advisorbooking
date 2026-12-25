# Cold outreach system: one account, many brands

This is how to run ContractorSigned cold email from the same sending account and the same lead database
that other brands use, without the brands stepping on each other.

It sits on top of the Cold Email Master wizard. The wizard assumes one brand per account. These rules and
the database add-on in `multi-brand.sql` fill that gap.

Files here:

- `README.md`: the rules (this file)
- `strategy-contractorsigned.md`: who we email and what we offer, ready to hand to the wizard
- `sequence.md`: the four emails, nine versions
- `multi-brand.sql`: database add-on, tested against the wizard's table layout

## 1. Every brand gets a short key

| Key | Brand | Who it emails |
|---|---|---|
| `cs` | ContractorSigned | Software, payments and lead companies that sell to contractors or MSPs |
| add a row per brand | | |

The key goes in four places, always the same way:

1. **Mailbox tag in the sending tool.** Tag every mailbox with its brand, for example `CS`.
   A campaign may only use mailboxes that carry its own brand's tag.
2. **Campaign name:** `KEY | who | angle | year-month`. Example: `CS | FSM vendors | pay on signed | 2027-01`.
3. **Campaign folder:** `scripts/campaigns/cs-fsm-vendors-2027-01`.
4. **Database:** the `brands` table, and `brand_id` on domains, mailboxes, scrape jobs and campaigns.

## 2. Domains and mailboxes belong to one brand at a time

- A sending domain's redirect must match the signature of the campaign using it.
  ContractorSigned mailboxes sit on domains that redirect to contractorsigned.com.
- Never move a mailbox between brands in the middle of a campaign. Finish or pause the campaign first,
  change the redirect and the tag, then reuse it.
- Never send cold email from contractorsigned.com itself.

## 3. Sending limits

- 4 weeks of warmup and a warmup score of 95 or more before a mailbox sends.
- Start at 20 emails a day per mailbox. Go to 30 after 7 clean days. Never above 30.
- About 3 mailboxes per domain.
- Verify every list. Verify again if the list is more than 30 days old.
- Stop a list that verifies at 3% bad or more. Pause a campaign that goes above 5% bounces.
- First batch for a new campaign: 100 to 200 leads. Do not change versions before day 7.
- Every campaign is loaded paused. A person presses start.

## 4. One project folder, one `.env`

Run the wizard for every brand from the same project folder, so all campaigns share one `.env` and one database.
Each campaign gets its own folder under `scripts/campaigns/`.

## 5. Three places where the wizard mixes brands, and what to do

The wizard's database keeps one row per email address, with one status for everything. With several brands
that causes three problems. Until its scripts are changed, follow these rules:

1. **Scoring leads.** The scoring step scores every unscored lead against the current campaign's strategy,
   whatever brand it was pulled for, and marks the ones it rejects as do-not-contact for everyone.
   Rule: always run it for one list at a time (its `--scrape-job` option), and never run the all-in-one
   pipeline while another brand has unscored leads waiting.
2. **Importing leads.** A lead already in the database for one brand is silently skipped when another brand
   imports it. For ContractorSigned this hardly matters, because these vendors do not overlap with the
   other brands' lists. For two brands that could email the same people, record the lead in `lead_brands`.
3. **Do not contact.** The wizard's do-not-contact flag is one switch for all brands. Use the `suppressions`
   table from the add-on instead. An opt-out or a complaint blocks every brand. A reason like "already our
   customer" blocks only the brand it was filed under.

`v_sendable` in the add-on lists who each brand may email right now. `v_brand_counts` gives one line per brand.

## 6. Every email carries an opt-out line and the mailing address

The wizard removes opt-out lines by default. Keep the override that is already in place: every cold email,
for every brand, ends with a plain opt-out sentence and the mailing address. A "no thanks" reply goes into
`suppressions` the same day.

## 7. Order of work for a new brand

1. Add the brand to the table above and to `brands` in the database.
2. Pick its domains and mailboxes. Set the redirect. Tag them in the sending tool.
3. Write its strategy file and sequence. Copy the two ContractorSigned files as a starting point.
4. Run the wizard from the shared project folder with the brand key at the front of the campaign name.
5. Pull the list, score it one list at a time, verify it.
6. Load the campaign paused. Check the mailbox tag, the footer and the first 5 leads by eye. Then start.
