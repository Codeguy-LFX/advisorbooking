# ContractorSigned cold email sequence

Brand key: `cs`. Who it goes to: founders and sales leaders at field service software companies.
Sending tool format: Instantly (`{{firstName}}` and `{{RANDOM | a | b | c}}`).
Four emails. Nine versions in all: 3 for email 1, then 2 each.

Rules these follow: under 100 words, one number at most, no dashes, no money signs, no links in email 1,
only the first name is merged in, email 1 does not ask for a call, and every email ends with the same footer.

**Footer on every email**

```
Nick De Jesus
ContractorSigned
19657 Dinner Key Dr, Boca Raton, FL 33498
If you would rather not hear from me, reply "no thanks" and I will take you off my list.
```

---

## Email 1. Day 0. The pitch

### E1-A (control)
Subject: contractor demos

```
Hi {{firstName}},

{{RANDOM | Do your reps have room for more contractor demos right now? | Does your sales team have room for more contractor demos? | Could your reps take more contractor demos this quarter?}}

We reach out to HVAC, plumbing, electrical and roofing contractors about your software. We qualify the ones who respond and book them onto your sales team's calendar.

There is no setup fee and no retainer. You pay us only when a contractor we brought becomes a paying customer.

Want me to send the one page on how it works?

Nick
```

### E1-B (leads with how we get paid)
Subject: paid only on signed customers

```
Hi {{firstName}},

{{RANDOM | Most outbound vendors charge a retainer whether demos turn into customers or not. | Most outbound vendors get paid before you sign a single customer. | A retainer pays a vendor for effort, not for customers.}}

We work the other way. We book demos with home-service contractors for your sales team, and you pay us only when one of them becomes a paying customer.

Customers you already have stay 100% yours.

Should I send over how the tracking works?

Nick
```

### E1-C (leads with the sales team)
Subject: your sales calendar

```
Hi {{firstName}},

{{RANDOM | A question about your sales team's calendar. | One question about your reps' week. | A short question about your reps' calendars.}}

If we put more qualified contractor owners on it, could your reps take the demos?

That is all we do. We find HVAC, plumbing, electrical and roofing contractors, reach out about your software, and book the ones who qualify. You pay only when one signs.

Want the one page on how it works?

Nick
```

---

## Email 2. Day 3. The nudge (same thread)

### E2-A
```
Hi {{firstName}},

{{RANDOM | Adding one thing to my last note. | One more detail on my last note. | A short follow-up on my last note.}}

Every demo we book gets tagged in your CRM. So both sides can see which customers came from us, and which did not.

Our share is 20% of what those new customers pay you. Nothing on anyone else.

Want me to send how it works?

Nick
```

### E2-B
```
Hi {{firstName}},

{{RANDOM | Following up on my note about contractor demos. | Circling back on contractor demos. | Coming back to my note on contractor demos.}}

The short version: we do the outreach, we qualify the contractor, and your rep runs the demo. You set who counts as a good customer, in writing, before we start.

Is this worth a look, or is the timing wrong?

Nick
```

---

## Email 3. Day 6. The pivot (new angle: your risk)

### E3-A
Subject: if it does not work

```
Hi {{firstName}},

{{RANDOM | A fair question to ask any outbound vendor: what happens if it does not work? | Here is the question I would ask any outbound vendor: what if it does not work? | One thing worth asking any outbound vendor: what if it does not work?}}

With us, you pay nothing. No setup fee and no retainer. We earn only on new contractor customers we bring and you sign.

So the cost of trying is your reps' time on the demos.

Want the one page that spells it out?

Nick
```

### E3-B
Subject: your current customers

```
Hi {{firstName}},

{{RANDOM | One worry I hear about revenue share: does the vendor take a cut of customers you already have? | A common worry with revenue share: does it touch the customers you already have? | People ask if a revenue share touches customers they already have.}}

With us, no. Customers you have, deals already open in your CRM, and customers your team finds without us all stay yours.

It is in the agreement, in plain words.

Should I send it over?

Nick
```

---

## Email 4. Day 13. The last note

### E4-A
Subject: close your file?

```
Hi {{firstName}},

{{RANDOM | I have not heard back, so I will keep this short. | No reply yet, so I will keep this short. | I will keep this one short.}}

Should I close your file?

If more contractor demos would help your reps later this year, reply "later" and I will check back then. If it would help now, reply "now" and I will send how it works.

Nick
```

### E4-B
Subject: wrong person?

```
Hi {{firstName}},

{{RANDOM | Last note from me. | This is my last note. | One last note.}}

If someone else at your company owns new customer growth, could you point me to them?

If it is you and the timing is wrong, reply "later" and I will check back.

Nick
```

---

## What to send when they say yes

The emails promise "the one page on how it works". Send this, as plain text, from the same thread:

```
Hi {{firstName}},

Here it is.

What we do: we reach out to home-service contractors about your software. We qualify the ones who respond and book demos on your sales team's calendar.

What it costs: no setup fee and no retainer. We earn 20% of what new customers we bring pay you, for the first 24 months of each one.

What stays yours: customers you already have, deals already open in your CRM, and customers your team finds without us.

How it is tracked: every demo we book is tagged in your CRM. You send a revenue report each month and we invoice from it.

The full agreement is here: https://contractorsigned.com/services-agreement.html

If it looks right, pick a time for a 20-minute call: https://contractorsigned.com/book.html

Nick
```
