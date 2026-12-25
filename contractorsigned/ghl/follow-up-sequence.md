# ContractorSigned follow-up messages

These are saved in GoHighLevel as draft email templates in the folder "ContractorSigned". Nothing sends until a workflow is built and turned on.
Every email here is saved as a v3 draft template (new offer: all vendor types, sales calls, 20% for as long as the customer stays). Older versions are kept. The 14 CS workflows were switched to these v3 templates and the new texts on 2026-12-25. They are still drafts. Some subjects are set inside the workflow steps and can differ from the ones here.
Texts are built inside the CS workflows in GoHighLevel. They do not end with an opt-out line, because the account adds that on its own.

GoHighLevel objects: pipeline "ContractorSigned - Vendor" (id XwHoHmqDPw98ewRCrBMm). Contact fields: contact.cs_sells_to_contractors, contact.cs_arr, contact.cs_main_trade, contact.cs_extra_demos_per_week, contact.cs_role. Tags: cs-lead, cs-qualified, cs-not-qualified, cs-booked, cs-no-show, cs-later, cs-customer.

## CS LEAD-1 | Call booked, get ready

- When: Right after a call is booked
- Template: `CS LEAD-1 v3 | Call booked, get ready | EM` (id 6b2e9e8bef708b28cf13b9a3)
- Subject: You're booked. Here is what to bring.

**Email**

Hi {{default contact.first_name "there"}},

You're booked for your call with ContractorSigned.

What the call is: 20 minutes. You tell us how you get sales calls today and which customers you want more of. Then we show you how it works, how we get paid, and whether this is the right solution for your company.

**One thing to do before we talk**

Bring 3 numbers: what one customer pays you in a year, how many sales calls it takes to sign one, and how many more calls a week your sales team can take. Rough numbers are fine.

**How do we get paid?**

No setup fee and no retainer. We keep 20% of the money you collect from new customers we bring you, for as long as they stay your customer. Customers you already have, and customers you find yourself, stay 100% yours. If we bring you no customers, you pay nothing.

Talk soon,

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, you're booked for your 20-minute call. The invite is in your email, with 3 numbers to bring.

## CS LEAD-2 | Answers in, pick a time

- When: Quiz done, qualified, no call booked after 10 minutes
- Template: `CS LEAD-2 v3 | Answers in, pick a time | EM` (id 6b2e9e8cef708b28cf13b9ab)
- Subject: Last step: pick a time

**Email**

Hi {{default contact.first_name "there"}},

We got your answers. Thanks.

The last step is to pick a time for your call.

In 20 minutes, we show you how it works, how we get paid, and whether this is the right solution for your company.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, this is Nick. We got your answers. Last step is to pick a time for your 20-minute call: https://contractorsigned.com/book.html

## CS LEAD-3 | Email only, short version

- When: Left an email only, never finished the quiz, 1 hour later
- Template: `CS LEAD-3 v3 | Email only, short version | EM` (id 6b2e9e8d2f48c45ce3d67acd)
- Subject: The short version

**Email**

Hi,

You left your email at contractorsigned.com but did not finish the questions. Here is the short version.

What we do. We find home-service contractors or MSPs who match your best customers. We book them on calls with your sales team and help you close them.

What it costs. No setup fee and no retainer. We keep 20% only of what new customers we bring pay you.

The next step. A few quick questions, then you pick a time for a 20-minute call.

Answer the questions here

Nick

**Text**: none for this step.

## CS NB-1 | Looking or room

- When: Not booked, day 1
- Template: `CS NB-1 v3 | Looking or room | EM` (id 6b2e9e8e4a77c45d77a5eb2c)
- Subject: Looking, or room for more sales calls?

**Email**

Hi {{default contact.first_name "there"}},

Saw you checked us out at contractorsigned.com and didn't pick a time.

Were you just looking to see what this is?

Or does your sales team have room for more sales calls right now?

Either answer is fine. Reply "looking" or "room" and we'll know what to send you. If it's the second, grab 20 minutes right here.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, were you just looking, or does your sales team have room for more sales calls? Reply LOOKING or ROOM.

## CS NB-2 | How we get paid

- When: Not booked, day 2
- Template: `CS NB-2 v3 | How we get paid | EM` (id 6b2e9e8fef708b28cf13b9cf)
- Subject: How we get paid

**Email**

Hi {{default contact.first_name "there"}},

Most people ask about cost first. So here it is.

No setup fee and no retainer. We keep 20% of the money you collect from new customers we bring you, for as long as they stay your customer. Customers you already have, and customers you find yourself, stay 100% yours. If we bring you no customers, you pay nothing.

That is the whole price. There is no fee per call and no fee per month.

Want to see how it would work for your company? Pick a time here.

Nick

**Text**

ContractorSigned: No setup fee and no retainer. We keep 20% only of what new customers we bring pay you. See how it works: https://contractorsigned.com/book.html

## CS NB-3 | What counts as our customer

- When: Not booked, day 4
- Template: `CS NB-3 v3 | What counts as our customer | EM` (id 6b2e9e9034127f12f76ca588)
- Subject: How we know which customers came from us

**Email**

Hi {{default contact.first_name "there"}},

A fair question: how do both sides know which customers we brought?

A customer counts as ours when all three are true:

1. They took a sales call we booked.
2. They were not already a customer, or an open deal your team worked in the last 90 days.
3. They sign up with you within 180 days of that sales call.

If they miss the sales call but take a later one or sign up with you within 180 days, they still count.

Every sales call we book is tagged in your CRM. You have 5 business days after we book one to tell us that company was already yours. You share a revenue report each month. All of this is in the services agreement, in writing, before we start.

If that works for you, pick a time here.

Nick

**Text**

ContractorSigned: Every sales call we book is tagged in your CRM, so both sides see which customers came from us. It is all in writing before we start. Pick a time: https://contractorsigned.com/book.html

## CS NB-4 | What a customer is worth

- When: Not booked, day 7
- Template: `CS NB-4 v3 | What a customer is worth | EM` (id 6b2e9e914af5d7c674170f17)
- Subject: What one new customer is worth

**Email**

Hi {{default contact.first_name "there"}},

Before you share revenue with anyone, work out what one new customer is worth to you.

Take what one customer pays you in a year.

Example with made-up numbers: $6,000 a year. Our share is 20%, so $1,200 a year for as long as they stay. You keep $4,800 a year from a customer you did not have before.

Now check us. If you can sign that same customer yourself for less than our share, we are not worth it.

On the call we work out the numbers for your company. Pick a time here.

Nick

**Text**

ContractorSigned: You keep 80% of what each new customer we bring pays you. If we bring none, you pay nothing. Run the math with us: https://contractorsigned.com/book.html

## CS NB-5 | Close your file

- When: Not booked, day 10, last one
- Template: `CS NB-5 v3 | Close your file | EM` (id 6b2e9e939c85c42dd4c8b4c8)
- Subject: Should we close your file?

**Email**

Hi {{default contact.first_name "there"}},

You checked us out a few days ago and haven't picked a time. No problem. One question so we know what to do next:

- Reply "book" and we'll send you two times this week.
- Reply "later" and we'll check back in 90 days.
- Reply "no" and we'll take you off our list.

If we don't hear back, we'll stop emailing you about the call.

Or pick a time yourself: contractorsigned.com/book

Nick

**Text**

ContractorSigned: Last note from Nick, {{default contact.first_name "there"}}. Reply BOOK and we will send two times this week. Reply LATER and we will check back in 90 days.

## CS NS-1 | Missed you

- When: Missed the call, 15 minutes after
- Template: `CS NS-1 v3 | Missed you | EM` (id 6b2e9e94ac3bd33fc3265f39)
- Subject: We missed you

**Email**

Hi {{default contact.first_name "there"}},

We had a call set up and didn't see you on. No problem, things come up.

Reply with a time that works today or tomorrow and we'll move things around. Or grab a new time here.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, we missed you on our call. No problem. Grab a new time here: https://contractorsigned.com/book.html

## CS NS-2 | Still want to talk

- When: Missed the call, next day
- Template: `CS NS-2 v3 | Still want to talk | EM` (id 6b2e9e95586ed1668f2bf76a)
- Subject: Still want to talk?

**Email**

Hi {{default contact.first_name "there"}},

Do you still want to talk about more new customers for your sales team?

Reply "yes" and we'll send two times that work this week. Reply "no" and we won't follow up about the call again.

Or book directly: contractorsigned.com/book

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, do you still want to talk about more new customers? Reply YES and we will send two times.

## CS CX-1 | Call cancelled, rebook

- When: Call cancelled
- Template: `CS CX-1 v3 | Call cancelled, rebook | EM` (id 6b2e9e96586ed1668f2bf77f)
- Subject: Your call was cancelled

**Email**

Hi {{default contact.first_name "there"}},

Your call with us was cancelled.

If you still want to talk, pick a new time here.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, your call with us was cancelled. If you still want to talk, pick a new time: https://contractorsigned.com/book.html

## CS PRE-1 | How we get paid

- When: Booked, 1st email before the call
- Template: `CS PRE-1 v3 | How we get paid | EM` (id 6b2e9e974af5d7c674170f2c)
- Subject: Before our call: how we get paid

**Email**

Hi {{default contact.first_name "there"}},

Before our call, here's how we get paid, word for word:

No setup fee and no retainer. We keep 20% of the money you collect from new customers we bring you, for as long as they stay your customer. Customers you already have, and customers you find yourself, stay 100% yours. If we bring you no customers, you pay nothing.

It comes with three conditions:

1. You define your ideal customer. You write down which customers count: trade or type of business, size, state, and who the buyer is. We agree to it in writing.
2. One owner or sales lead joins the weekly check-in. It is short. We go over the week's sales calls and what to change. We can also review calls with the customers we send.
3. Every sales call we book is tagged in your CRM, and you share a revenue report each month. That is how both sides see which customers came from us. We bill our 20% from that report.

Why no retainer? A retainer pays a vendor for effort. This way we only get paid when you do.

On our call, we'll work out your own numbers: what one new customer is worth to you, and what our share of it would be. Once we lay out the math, the decision is yours.

Nick

**Text**: none for this step.

## CS PRE-2 | What counts as our customer

- When: Booked, 2nd email before the call
- Template: `CS PRE-2 v3 | What counts as our customer | EM` (id 6b2e9e984c0b207aac33f714)
- Subject: Before our call: which customers count

**Email**

Hi {{default contact.first_name "there"}},

Before our call, here is how we decide which customers came from us.

A customer counts as ours when all three are true:

1. They took a sales call we booked.
2. They were not already a customer, or an open deal your team worked in the last 90 days.
3. They sign up with you within 180 days of that sales call.

If they miss the sales call but take a later one or sign up with you within 180 days, they still count.

What we share in:

- What they pay you for your product or service, for as long as they stay: subscriptions, retainers, and usage or processing fees you keep.
- Added users and upgrades.
- Their onboarding or setup fee.

What we do not share in: customers you already have and anything they pay you, customers your team finds without us, taxes, refunds, and costs you pass through like hardware or ad spend.

When we book a sales call, you have 5 business days to tell us that company was already in your CRM. If they were, they do not count.

Bring any questions on this to the call.

Nick

**Text**: none for this step.

## CS PRE-3 | Questions your finance lead will ask

- When: Booked, 3rd email before the call
- Template: `CS PRE-3 v3 | Questions your finance lead will ask | EM` (id 6b2e9e9918e8961eb7f97b04)
- Subject: Six questions your finance lead will ask

**Email**

Hi {{default contact.first_name "there"}},

Someone on your team will have questions before you share revenue with anyone. Here are six to expect, with short answers.

1. Do you take a cut of our current revenue? No. Our 20% is only on new customers we bring and you sign.
2. What revenue counts? What you collect from those customers for your product or service, for as long as they stay. Refunds and sales tax are taken out.
3. How is it tracked? Every sales call we book is tagged in your CRM. You send a revenue report each month and we invoice from it.
4. What do we pay if you bring no customers? Nothing. There is no setup fee and no retainer.
5. Who owns the list and the data? Your CRM, your customers and the details of every sales call we book are yours. Our prospect data, templates and infrastructure stay ours.
6. Can we cancel? Yes. It is month to month with 30 days' notice. Our share on customers we already brought keeps running for as long as they stay your customer.

Forward this email to your team before we talk. If they have other questions, send them to us and we'll answer them on our call.

Nick

**Text**: none for this step.

## CS OFFER-1 | Terms and how to start

- When: After the call, when you move the deal to "Rev-share terms sent"
- Template: `CS OFFER-1 v3 | Terms and how to start | EM` (id 6b2e9e9a8449addca095acb6)
- Subject: What you get, what it costs, how to start

**Email**

Hi {{default contact.first_name "there"}},

Here is what you get, what it costs, and how to start.

**What you get**

- We build lists of contractors or MSPs who match your ideal customer.
- We reach out to them every day about what you sell, from our own infrastructure. Each message names your company and product.
- We answer every response and ask your qualifying questions. Qualified prospects go on your sales team's calendar for a sales call.
- Every Monday you get one report: outbound sent, responses, sales calls booked, sales calls held and customers signed.
- We build or fix the page and emails that get them to book, and we review sales calls to help you close more.

**What it costs**

- No setup fee. No retainer. No fee per sales call.
- 20% of the money you collect from new customers we bring you, for as long as they stay your customer.
- Customers you already have, and customers you find yourself, stay 100% yours.

**How to start**

Read the services agreement. It puts the price and the rules in writing.

Then tell us you are ready. We will send you a copy to sign, with your details filled in. After that, we book your kickoff call. Our target is to launch within 30 days of your kickoff call.

Nick

**Text**: none for this step.

## CS ONB-1 | Welcome and kickoff

- When: Agreement signed (Closed - Won)
- Template: `CS ONB-1 v3 | Welcome and kickoff | EM` (id 6b2e9e9b2f48c45ce3d67b51)
- Subject: Welcome to ContractorSigned

**Email**

Hi {{default contact.first_name "there"}},

Welcome to ContractorSigned. Glad to have you on board.

We will email you times for your kickoff call. It takes 90 minutes.

**What we cover on the kickoff call**

- Who your best customers are, and who you want more of.
- What your product does best. We build the reason to respond around it.
- Your qualifying questions. For example: trade or type of business, size, state, owner or not.
- Your sales team's calendar. We set up the booking link for sales calls.
- Your CRM. We agree on the tag for every sales call we book, and on the monthly revenue report.

**What happens after the kickoff**

- Setup. We get our infrastructure ready, build your list and write the outreach.
- Launch. Our target is to launch within 30 days of your kickoff call.
- Every week. A Monday report and a short check-in.
- Your feedback. You tell us which sales calls were good and which were not. We change who we reach out to and what we ask.

Questions before then? Just reply to this email.

Nick

**Text**: none for this step.

## CS ONB-2 | Sales calls begin

- When: Day outreach goes live
- Template: `CS ONB-2 v3 | Sales calls begin | EM` (id 6b2e9e9c2f48c45ce3d67b64)
- Subject: Your outreach is live

**Email**

Hi {{default contact.first_name "there"}},

Your outreach is live as of today.

Here's what happens now:

- The companies on your list start getting our outreach.
- We answer every response.
- When one matches your criteria, we book the sales call straight onto your sales team's calendar.

Your first Monday report comes next week.

Thanks for trusting us with this.

Nick

**Text**: none for this step.
