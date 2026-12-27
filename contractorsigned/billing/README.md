# ContractorSigned billing

`invoice.py` makes one revenue share invoice in Stripe from a client's monthly revenue report.

- Amount = percent x net collected revenue, rounded to the cent. Any percent works (15, 20, 25, 17.5).
- Due 30 days after it is sent. Payable by ACH or bank transfer. Cards are off.
- It makes a draft. Nothing is emailed until someone clicks Send in Stripe, or the script is run with `--send`.
- One Stripe customer per client email, reused each month.

Not on the public site: this folder stays out of the `contractorsigned` repo.
