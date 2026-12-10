# ContractorSigned follow-up messages

These are saved in GoHighLevel as draft email templates in the folder "ContractorSigned". Nothing sends until a workflow is built and turned on.
Texts are not saved in GoHighLevel. Paste them into the SMS step of each workflow.

GoHighLevel objects: pipeline "ContractorSigned - Vendor" (id XwHoHmqDPw98ewRCrBMm). Contact fields: contact.cs_sells_to_contractors, contact.cs_arr, contact.cs_main_trade, contact.cs_extra_demos_per_week, contact.cs_role. Tags: cs-lead, cs-qualified, cs-not-qualified, cs-booked, cs-no-show, cs-later, cs-customer.

## CS LEAD-1 | Call booked, get ready

- When: Right after a call is booked
- Template: `CS LEAD-1 | Call booked, get ready | EM` (id 6b1a0c19e79a745a2e12a4fe)
- Subject: You're booked. Here is what to bring.

**Email**

Hi {{default contact.first_name "there"}},

You're booked for your call with ContractorSigned.

What the call is: 20 minutes. You tell us how you get contractor demos today and which contractors you want more of. Then we show you how it works, how we get paid, and whether this is the right solution for your company.

**One thing to do before we talk**

Bring 3 numbers: what one contractor customer pays you in a year, how many demos it takes to sign one, and how many more demos a week your sales team can take. Rough numbers are fine.

**How do we get paid?**

No setup fee and no retainer. We earn 20% of the subscription and onboarding revenue from new contractor accounts we bring and you sign, for the first 24 months of each account. Customers you already have, and customers you find yourself, stay 100% yours. If we bring you no customers, you pay nothing.

Talk soon,

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, you're booked for your 20-minute call. The invite is in your email, with 3 numbers to bring. Reply STOP to opt out.

## CS LEAD-2 | Answers in, pick a time

- When: Quiz done, qualified, no call booked after 10 minutes
- Template: `CS LEAD-2 | Answers in, pick a time | EM` (id 6b1a0c2316b9d0f5c071b444)
- Subject: Last step: pick a time

**Email**

Hi {{default contact.first_name "there"}},

We got your answers. Thanks.

The last step is to pick a time for your call.

In 20 minutes, we show you how it works, how we get paid, and whether this is the right solution for your company.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, this is Nick. We got your answers. Last step is to pick a time for your 20-minute call: https://contractorsigned.com/book.html Reply STOP to opt out.

## CS LEAD-3 | Email only, short version

- When: Left an email only, never finished the quiz, 1 hour later
- Template: `CS LEAD-3 | Email only, short version | EM` (id 6b1a0c2416b9d0f5c071b473)
- Subject: The short version

**Email**

Hi,

You left your email at contractorsigned.com but did not pick a call time. Here is the short version.

What we do. We reach out to home-service contractors about your software. We qualify the ones who respond and book demos on your sales team's calendar.

What it costs. No setup fee and no retainer. We earn 20% only on new contractor customers we bring you.

The next step. A 20-minute call. We show you how it works and whether this is the right solution for your company.

Book your call here

Nick

**Text**: none for this step.

## CS NB-1 | Looking or room

- When: Not booked, day 1
- Template: `CS NB-1 | Looking or room | EM` (id 6b1a0c2516b9d0f5c071b479)
- Subject: Looking, or room for more demos?

**Email**

Hi {{default contact.first_name "there"}},

Saw you checked us out at contractorsigned.com and didn't pick a time.

Were you just looking to see what this is?

Or does your sales team have room for more contractor demos right now?

Either answer is fine. Reply "looking" or "room" and we'll know what to send you. If it's the second, grab 20 minutes right here.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, were you just looking, or does your sales team have room for more contractor demos? Reply LOOKING or ROOM. Reply STOP to opt out.

## CS NB-2 | How we get paid

- When: Not booked, day 2
- Template: `CS NB-2 | How we get paid | EM` (id 6b1a0c26fa0f066bf9478429)
- Subject: How we get paid

**Email**

Hi {{default contact.first_name "there"}},

Most people ask about cost first. So here it is.

No setup fee and no retainer. We earn 20% of the subscription and onboarding revenue from new contractor accounts we bring and you sign, for the first 24 months of each account. Customers you already have, and customers you find yourself, stay 100% yours. If we bring you no customers, you pay nothing.

That is the whole price. There is no fee per demo and no fee per month.

Want to see how it would work for your software? Pick a time here.

Nick

**Text**

ContractorSigned: No setup fee and no retainer. We earn 20% only on new contractor customers we bring you. See how it works: https://contractorsigned.com/book.html Reply STOP to opt out.

## CS NB-3 | What counts as our customer

- When: Not booked, day 4
- Template: `CS NB-3 | What counts as our customer | EM` (id 6b1a0c279d4663a87562dc04)
- Subject: How we know which customers came from us

**Email**

Hi {{default contact.first_name "there"}},

A fair question: how do both sides know which customers we brought?

A customer counts as ours when all three are true:

1. They took a demo we booked.
2. They were not already a customer or an open deal in your CRM.
3. They sign and pay you within 180 days of that demo.

Every demo we book is tagged in your CRM. You share a revenue report each month. All of this is in the services agreement, in writing, before we start.

If that works for you, pick a time here.

Nick

**Text**

ContractorSigned: Every demo we book is tagged in your CRM, so both sides see which customers came from us. It is all in writing before we start. Pick a time: https://contractorsigned.com/book.html Reply STOP to opt out.

## CS NB-4 | What a customer is worth

- When: Not booked, day 7
- Template: `CS NB-4 | What a customer is worth | EM` (id 6b1a0c28c0826eb3f363f34b)
- Subject: What one new customer is worth

**Email**

Hi {{default contact.first_name "there"}},

Before you share revenue with anyone, work out what one new customer is worth to you.

Take what one contractor customer pays you in a year.

Example with made-up numbers: $6,000 a year. Our share is 20%, so $1,200 a year, for 2 years. You keep $4,800 a year, and all of it after month 24.

Now check us. If you can sign that same customer yourself for less than our share, we are not worth it.

On the call we work out the numbers for your company. Pick a time here.

Nick

**Text**

ContractorSigned: You keep 80% of every new customer we bring, and 100% of the ones you already have. Bring your numbers and we will run the math: https://contractorsigned.com/book.html Reply STOP to opt out.

## CS NB-5 | Close your file

- When: Not booked, day 10, last one
- Template: `CS NB-5 | Close your file | EM` (id 6b1a0c299d4663a87562dc37)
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

ContractorSigned: Last note from Nick, {{default contact.first_name "there"}}. Reply BOOK and we will send two times this week. Reply LATER and we will check back in 90 days. Reply STOP to opt out.

## CS NS-1 | Missed you

- When: Missed the call, 15 minutes after
- Template: `CS NS-1 | Missed you | EM` (id 6b1a0c2aeb95353676d7d047)
- Subject: We missed you

**Email**

Hi {{default contact.first_name "there"}},

We had a call set up and didn't see you on. No problem, things come up.

Reply with a time that works today or tomorrow and we'll move things around. Or grab a new time here.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, we missed you on our call. No problem. Grab a new time here: https://contractorsigned.com/book.html Reply STOP to opt out.

## CS NS-2 | Still want to talk

- When: Missed the call, next day
- Template: `CS NS-2 | Still want to talk | EM` (id 6b1a0c2bfa0f066bf94784a6)
- Subject: Still want to talk?

**Email**

Hi {{default contact.first_name "there"}},

Do you still want to talk about more contractor demos for your sales team?

Reply "yes" and we'll send two times that work this week. Reply "no" and we won't follow up about the call again.

Or book directly: contractorsigned.com/book

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, do you still want to talk about more contractor demos? Reply YES and we will send two times. Reply STOP to opt out.

## CS CX-1 | Call cancelled, rebook

- When: Call cancelled
- Template: `CS CX-1 | Call cancelled, rebook | EM` (id 6b1a0c2c2233bcef43b08b31)
- Subject: Your call was cancelled

**Email**

Hi {{default contact.first_name "there"}},

Your call with us was cancelled.

If you still want to talk, pick a new time here.

Nick

**Text**

ContractorSigned: Hi {{default contact.first_name "there"}}, your call with us was cancelled. If you still want to talk, pick a new time: https://contractorsigned.com/book.html Reply STOP to opt out.

## CS PRE-1 | How we get paid

- When: Booked, 1st email before the call
- Template: `CS PRE-1 | How we get paid | EM` (id 6b1a0c2ef5e67ac0df5d8e92)
- Subject: Before our call: how we get paid

**Email**

Hi {{default contact.first_name "there"}},

Before our call, here's how we get paid, word for word:

No setup fee and no retainer. We earn 20% of the subscription and onboarding revenue from new contractor accounts we bring and you sign, for the first 24 months of each account. Customers you already have, and customers you find yourself, stay 100% yours. If we bring you no customers, you pay nothing.

It comes with three conditions:

1. You define your ideal customer. You write down which contractors count: trade, size, state, and who the buyer is. We agree to it in writing.
2. Every demo we book gets tagged in your CRM. That is how both sides see which customers came from us.
3. You share a revenue report each month. We bill our 20% from that report.

Why no retainer? A retainer pays a vendor for effort. This way we only get paid when you do.

On our call, we'll work out your own numbers: what one new contractor customer is worth to you, and what our share of it would be. Once we lay out the math, the decision is yours.

Nick

**Text**: none for this step.

## CS PRE-2 | What counts as our customer

- When: Booked, 2nd email before the call
- Template: `CS PRE-2 | What counts as our customer | EM` (id 6b1a0c2ffa0f066bf94784f6)
- Subject: Before our call: which customers count

**Email**

Hi {{default contact.first_name "there"}},

Before our call, here is how we decide which customers came from us.

A customer counts as ours when all three are true:

1. They took a demo we booked.
2. They were not already a customer or an open deal in your CRM.
3. They sign and pay you within 180 days of that demo.

What we share in:

- Their subscription fees for the first 24 months.
- Their onboarding fee.

What we do not share in: customers you already have, their renewals and upgrades, and customers your team finds without us.

When we book a demo, you have 5 business days to tell us that contractor was already in your CRM. If they were, they do not count.

Bring any questions on this to the call.

Nick

**Text**: none for this step.

## CS PRE-3 | Questions your finance lead will ask

- When: Booked, 3rd email before the call
- Template: `CS PRE-3 | Questions your finance lead will ask | EM` (id 6b1a0c302233bcef43b08b94)
- Subject: Five questions your finance lead will ask

**Email**

Hi {{default contact.first_name "there"}},

Someone on your team will have questions before you share revenue with anyone. Here are five to expect, with short answers.

1. Do you take a cut of our current revenue? No. Our 20% is only on new contractor customers we bring and you sign.
2. What revenue counts? The subscription and onboarding fees you collect from those customers, for the first 24 months of each account. Refunds and sales tax are taken out.
3. How is it tracked? Every demo we book is tagged in your CRM. You send a revenue report each month and we invoice from it.
4. What do we pay if you bring no customers? Nothing. There is no setup fee and no retainer.
5. Who owns the list and the data? Your CRM, your customers and the details of every demo we book are yours. Our prospect data, templates and infrastructure stay ours.

Forward this email to your team before we talk. If they have other questions, send them to us and we'll answer them on our call.

Nick

**Text**: none for this step.

## CS OFFER-1 | Terms and how to start

- When: After the call, when you move the deal to "Rev-share terms sent"
- Template: `CS OFFER-1 | Terms and how to start | EM` (id 6b1a0c31fa0f066bf9478513)
- Subject: What you get, what it costs, how to start

**Email**

Hi {{default contact.first_name "there"}},

Here is what you get, what it costs, and how to start.

**What you get**

- We build lists of home-service contractors who match your ideal customer.
- We reach out to them every day about your software, from our own infrastructure. Each message names your software.
- We answer every response and ask your qualifying questions. Qualified contractors go on your sales team's calendar for a demo.
- Every Monday you get one report: outbound sent, responses, demos booked, demos held and customers signed.

**What it costs**

- No setup fee. No retainer. No fee per demo.
- 20% of the subscription and onboarding revenue from new contractor accounts we bring and you sign, for the first 24 months of each account.
- Customers you already have, and customers you find yourself, stay 100% yours.

**How to start**

Read the services agreement. It says all of this in writing.

Then reply "I agree" to this email, or ask us for a copy to sign. After that, we book your kickoff call. Our target is to launch within 30 days of your kickoff call.

Nick

**Text**: none for this step.

## CS ONB-1 | Welcome and kickoff

- When: Agreement signed (Closed - Won)
- Template: `CS ONB-1 | Welcome and kickoff | EM` (id 6b1a0c32f5e67ac0df5d8f0b)
- Subject: Welcome to ContractorSigned

**Email**

Hi {{default contact.first_name "there"}},

Welcome to ContractorSigned. Glad to have you on board.

If you have not done it already, book your kickoff call. It takes 90 minutes.

**What we cover on the kickoff call**

- Who your best contractor customers are, and who you want more of.
- What your software does best. We build the reason to respond around it.
- Your qualifying questions. For example: trade, number of trucks, state, owner or not.
- Your sales team's calendar. We set up the booking link for demos.
- Your CRM. We agree on the tag for every demo we book, and on the monthly revenue report.

**What happens after the kickoff**

- Setup. We get our infrastructure ready, build your contractor list and write the outreach.
- Launch. Our target is to launch within 30 days of your kickoff call.
- Every week. A Monday report and a short check-in.
- Your feedback. You tell us which demos were good and which were not. We change who we reach out to and what we ask.

Questions before then? Just reply to this email.

Nick

**Text**: none for this step.

## CS ONB-2 | Demos begin

- When: Day outreach goes live
- Template: `CS ONB-2 | Demos begin | EM` (id 6b1a0c339d4663a87562dd1c)
- Subject: Your outreach is live

**Email**

Hi {{default contact.first_name "there"}},

Your outreach is live as of today.

Here's what happens now:

- Contractors start getting our outreach.
- We answer every response.
- When a contractor matches your criteria, we book the demo straight onto your sales team's calendar.

Your first Monday report comes next week.

Thanks for trusting us with this.

Nick

**Text**: none for this step.
