#!/usr/bin/env python3
"""Make one ContractorSigned revenue share invoice in Stripe, as a DRAFT.

  python3 invoice.py --client "Acme Software" --email ap@acme.com --period "November 2026" \
      --collected 48250.00 --percent 20

The amount billed is percent x collected, rounded to the cent. The invoice is due 30 days after it is sent
and can be paid by ACH or bank transfer (wire), as section 8.3 of the agreement says. Nothing is emailed:
the draft waits in Stripe until someone reviews it and clicks Send, or this script is run with --send.

The Stripe key is not in this file. In a Claude cloud session the network adds it; anywhere else set STRIPE_KEY.
"""
import argparse, json, os, subprocess, sys
from decimal import Decimal, ROUND_HALF_UP

PRODUCT = 'prod_VmVzRQbGMkkPvs'   # "ContractorSigned Revenue Share"
FOOTER = ('Revenue share under the Performance Partnership Agreement. Based on the monthly revenue report. '
          'Due 30 days after the invoice date, by ACH or wire, in U.S. dollars. '
          'Questions or disputes: info@contractorsigned.com within 15 days of the invoice date.')

def call(method, path, data=None):
    cmd = ['curl', '-s', '-m', '30', '-X', method, '-H', 'Authorization: Bearer ' + os.environ.get('STRIPE_KEY', 'sk_test_placeholder'),
           'https://api.stripe.com' + path]
    if method == 'GET' and data: cmd.insert(1, '-G')
    for k, v in (data or []): cmd += ['--data-urlencode', '%s=%s' % (k, v)]
    out = json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout)
    if out.get('error'): sys.exit('Stripe said no: ' + out['error'].get('message', str(out['error'])))
    return out

def money(d): return '${:,.2f}'.format(d)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--client', required=True); ap.add_argument('--email', required=True)
    ap.add_argument('--period', required=True, help='the month the report covers, e.g. "November 2026"')
    ap.add_argument('--collected', required=True, help='net collected revenue from qualifying customers, in dollars')
    ap.add_argument('--percent', required=True, help='revenue share percent from Schedule A: 15, 20, 25 or any other number')
    ap.add_argument('--send', action='store_true', help='finalize and email the invoice now (default: leave it a draft)')
    a = ap.parse_args()
    collected = Decimal(a.collected.replace(',', '').replace('$', '')); pct = Decimal(a.percent.replace('%', ''))
    if collected < 0 or not (0 < pct <= 100): sys.exit('Check the numbers: collected must be 0 or more, percent between 0 and 100.')
    share = (collected * pct / 100).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP); cents = int(share * 100)
    pct_s = ('%f' % pct).rstrip('0').rstrip('.')

    found = call('GET', '/v1/customers', [('email', a.email), ('limit', '10')])['data']
    cust = next((c for c in found if (c.get('metadata') or {}).get('brand') == 'contractorsigned'), None)
    if not cust:
        cust = call('POST', '/v1/customers', [('name', a.client), ('email', a.email), ('metadata[brand]', 'contractorsigned'),
                                              ('metadata[share_percent]', pct_s)])
    inv = call('POST', '/v1/invoices', [
        ('customer', cust['id']), ('collection_method', 'send_invoice'), ('days_until_due', '30'), ('auto_advance', 'false'),
        ('description', 'Revenue share for %s' % a.period), ('footer', FOOTER),
        ('custom_fields[0][name]', 'Report period'), ('custom_fields[0][value]', a.period),
        ('custom_fields[1][name]', 'Revenue share'), ('custom_fields[1][value]', pct_s + '%'),
        ('payment_settings[payment_method_types][0]', 'us_bank_account'),
        ('payment_settings[payment_method_types][1]', 'customer_balance'),
        ('payment_settings[payment_method_options][customer_balance][funding_type]', 'bank_transfer'),
        ('payment_settings[payment_method_options][customer_balance][bank_transfer][type]', 'us_bank_transfer'),
        ('metadata[brand]', 'contractorsigned'), ('metadata[period]', a.period),
        ('metadata[collected]', str(collected)), ('metadata[share_percent]', pct_s)])
    call('POST', '/v1/invoiceitems', [
        ('customer', cust['id']), ('invoice', inv['id']), ('amount', str(cents)), ('currency', 'usd'),
        ('description', '%s%% of %s net collected revenue from qualifying customers, %s' % (pct_s, money(collected), a.period)),
        ('metadata[product]', PRODUCT)])
    if a.send:
        call('POST', '/v1/invoices/%s/finalize' % inv['id'])
        inv = call('POST', '/v1/invoices/%s/send' % inv['id'])
    else:
        inv = call('GET', '/v1/invoices/' + inv['id'])
    print(json.dumps({'invoice': inv['id'], 'status': inv['status'], 'customer': cust['id'], 'client': a.client,
                      'period': a.period, 'collected': money(collected), 'percent': pct_s + '%', 'amount_due': money(Decimal(inv['amount_due']) / 100),
                      'pay_by': inv['payment_settings']['payment_method_types'], 'link': inv.get('hosted_invoice_url')}, indent=1))

if __name__ == '__main__': main()
