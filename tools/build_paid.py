#!/usr/bin/env python3
"""Builds the paid landing pages from the parts in tools/paid/.

    python3 tools/build_paid.py           write the pages
    python3 tools/build_paid.py --check   exit 1 if a page on disk differs from what the parts produce

The four landers share almost every section, so the sections live once in tools/paid/*.html and this
script stamps them into the pages. Edit the part, run the script, commit both. Never edit the built pages by hand:
the next build would undo it. Python 3, standard library only.

In a part:  {{name}}    is replaced by the page's value for that name (see PAGES below)
            {{> name}}  includes tools/paid/<name>.html (or the part the page maps that name to)
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, 'tools', 'paid')

BRAND = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect x="3" y="5" width="26" height="24" rx="6" fill="#0d0f0e"/>'
         '<rect x="6" y="12" width="20" height="14" rx="3" fill="#fff"/><rect x="9.5" y="2" width="3" height="7" rx="1.5" fill="#fff"/>'
         '<rect x="19.5" y="2" width="3" height="7" rx="1.5" fill="#fff"/><rect x="15" y="15" width="8" height="8" rx="2" fill="#0F7A62"/>'
         '<path d="M16.9 19.1l1.5 1.5 2.8-3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARROW = '<span class="k-btn__chip"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>'

COMMON = {
    'brand_svg': BRAND, 'arrow': ARROW, 'tel_top': '', 'tel_bar': '',
    'sub': 'We run outbound email from our own infrastructure to prospects who match your ideal client. At least 15 attended, qualified meetings in your first <span class="p-nb">90 days</span> from launch, or we keep working free.',
    # what V5 leaves out (the owner's call); every other page keeps them
    'facts_note': '    <p class="p-facts__note">The first two are our team’s past work, not RIA work. The third is our commitment to you.</p>',
    'founder_new': '        <p>Advisor Booking is new to RIAs. We have no RIA clients or case studies yet. That is why the commitment is written into your agreement.</p>',
    'founder_receipt': '      <figure class="p-receipt">\n        <div class="p-receipt__img">\n          <picture>\n            <source media="(min-width:700px)" type="image/webp" srcset="/assets/proof-ads-4.webp" width="1142" height="556">\n            <source media="(min-width:700px)" srcset="/assets/proof-ads-4.png" width="1142" height="556">\n            <source type="image/webp" srcset="/assets/proof-ads-3.webp" width="874" height="556">\n            <img src="/assets/proof-ads-3.png" width="874" height="556" alt="A table from Meta Ads Manager. Amount spent on five lines: $791,359.37, $191,145.19, $922,529.15, $1,873.59 and $316.39, with the impressions and reach of each." loading="lazy" decoding="async">\n          </picture>\n        </div>\n        <figcaption><b>Past work in another channel, shown for scale.</b> One of the ad accounts Nick has managed: Meta Ads Manager, Dec 12, 2024 to Dec 12, 2025. Its three largest lines add up to $1.9M. That is one account in one year. The 8 figures is his total across accounts. We run no ads for RIAs, so this is not RIA work and not a result to expect.</figcaption>\n      </figure>',
    'cond1': 'Agree on your ideal client and the messages at kickoff', 'cond2': 'One advisor or owner on the weekly call',
    'def_end': ' You set the criteria in advance. The 90 days start at launch, so compliance review time does not count against them.',
    # the email box (V4, V5 and V6): its button, the line under it, and what the no-JavaScript line offers
    'ec_attrs': '', 'ec_label': 'Get the free Playbook', 'ec_ns': 'send you the Playbook',
    'ec_fine': 'Free: the Past Prospect Playbook, a <span class="p-nb">7-day</span> sequence you can run yourself on the past prospects in your CRM. Then a <span class="p-nb">60-second</span> fit check.',
    'close_h': 'Get the Playbook. Then see if we’re a fit.',
    'pb_h': 'The Past Prospect Playbook', 'pb_lead': 'A step-by-step guide to finding the meetings that already exist in your CRM. One <span class="p-nb">7-day</span> sequence you can run yourself, without buying a single new lead.',
    'faq_top': '', 'faq_open': ' open',   # the Google sitelink pages put one question of their own first
    'who_home': 'For independent RIAs with $50M to $250M+ AUM',   # the tag over the home-style headline
    'commit_label': 'Our <span class="p-nb">90-day</span> commitment',   # the label over the commitment
    # the step titles of the look inside the Playbook
    'lt1': 'Who to pull from your CRM',
    'lt2': 'The <span class="p-nb">7-day</span> schedule',
    'lt3': 'Messages you can copy',
    'lt4': 'What to say when they reply',
    'lt6': 'A tracker and a compliance checklist',
    'close_f': 'At least 15 attended, qualified meetings in your first 90 days from launch, or we keep working free.',
    'description': 'For independent RIAs with $50M to $250M+ AUM. At least 15 attended, qualified meetings in your first 90 days from launch, or we keep working free. Outbound email to high-net-worth and business-owner prospects who match your ideal client.',
}

LONG = ['sec-callout', 'sec-look', 'sec-week', 'sec-stuck', 'sec-mechanism', 'sec-different', 'sec-included', 'sec-extras',
        'sec-commitment', 'sec-pricing', 'sec-fit', 'sec-founder', 'sec-faq-long', 'sec-close']

PAGES = {
    # V1: the quiz on the first screen
    'ria-meetings.html': {
        'title': 'RIA appointment setting. Not leads. Attended meetings. | Advisor Booking',
        'css': ['kit', 'rm', 'paid', 'pd'], 'body_class': 'p p--quiz', 'preload': ['funnel'],
        'parts': ['hero-quiz'] + LONG, 'tail': 'tail-quiz',
        'map': {'mech_demo': 'stage-demo-inline'},
        'vars': {
            'cta_href': '#book', 'cta_attrs': '', 'bar_label': 'Start the fit check',
            'pb_eyebrow': 'Free with the fit check',
            'pb_get': '<strong>How to get it:</strong> finish the <a href="#book"><span class="p-nb">60-second</span> fit check</a> and we’ll email it to you, whether we’re a fit or not.',
            'cta1_label': 'Start the <span class="p-nb">60-second</span> <span class="p-nb">fit check</span>', 'cta1_fine': 'Five questions and your contact details. You get the free Past Prospect Playbook, fit or not.',
            'cta2_label': 'Start the fit check', 'cta2_fine': 'Five questions and your contact details. Then you pick a time for a <span class="p-nb">20-minute</span> call.',
            'cta3_label': 'Start the fit check', 'cta3_fine': 'Takes 60 seconds. You get the free Past Prospect Playbook, fit or not.',
            'faq_next_q': 'What happens after the fit check?',
            'faq_next_a': 'You pick a time for a <span class="p-nb">20-minute</span> call on Google Meet. It ends with a yes or a no. Either way, we email you the Past Prospect Playbook.',
        },
    },
    # V2: every button goes straight to the iClosed event
    'ria-meetings-direct.html': {
        'title': 'RIA appointment setting. Not leads. Attended meetings. | Advisor Booking',
        'css': ['kit', 'paid', 'pd'], 'body_class': 'p p--direct',
        'parts': ['hero-center'] + LONG, 'tail': 'tail',
        'map': {'hero_action': 'action-button', 'hero_stage': 'stage-demo', 'mech_demo': 'none'},
        'vars': {
            'hero_mode': 'demo',
            'cta_href': 'https://app.iclosed.io/e/advisorbooking/advisor-booking-meeting', 'cta_attrs': ' data-iclosed', 'bar_label': 'Book your fit call',
            'pb_sub': 'A step-by-step guide to restarting conversations with the past prospects in your CRM. Free when you book a 20-minute fit call.',
            'pb_fine': 'Book your call and we’ll email you the Playbook. <a href="#playbook">See what’s inside.</a>',
            'pb_eyebrow': 'Free with your fit call',
            'pb_get': '<strong>How to get it:</strong> <a href="https://app.iclosed.io/e/advisorbooking/advisor-booking-meeting" data-iclosed>book your fit call</a> and we’ll email it to you, whether we’re a fit or not.',
            'cta1_label': 'Book your fit call', 'cta1_fine': 'A few questions, then you pick a time. You get the free Past Prospect Playbook, fit or not.',
            'cta2_label': 'Book your fit call', 'cta2_fine': 'A few questions, then you pick a time.',
            'cta3_label': 'Book your fit call', 'cta3_fine': 'A few questions, then you pick a time. You get the free Past Prospect Playbook, fit or not.',
            'faq_next_q': 'What happens on the call?',
            'faq_next_a': '20 minutes on Google Meet. We look at your CRM, your current marketing and your goals, and how we’d set this up for your firm. It ends with a yes or a no.',
        },
    },
    # V3: the calendar on the page, under the first screen
    'ria-meetings-embed.html': {
        'title': 'RIA appointment setting. Not leads. Attended meetings. | Advisor Booking',
        'css': ['kit', 'rm-after', 'paid', 'pd'], 'body_class': 'p p--embed', 'preconnect': True,
        'parts': ['hero-center'] + LONG, 'tail': 'tail',
        'map': {'hero_action': 'action-button', 'hero_stage': 'stage-calendar', 'mech_demo': 'stage-demo-inline'},
        'vars': {
            'hero_mode': 'cal',
            'cta_href': '#schedule', 'cta_attrs': '', 'bar_label': 'Book your fit call',
            'pb_sub': 'A step-by-step guide to restarting conversations with the past prospects in your CRM. Free when you book a 20-minute fit call.',
            'pb_fine': 'Book your call and we’ll email you the Playbook. <a href="#playbook">See what’s inside.</a>',
            'pb_eyebrow': 'Free with your fit call',
            'pb_get': '<strong>How to get it:</strong> <a href="#schedule">book your fit call</a> and we’ll email it to you, whether we’re a fit or not.',
            'cta1_label': 'Book your fit call', 'cta1_fine': 'A few questions, then you pick a time. You get the free Past Prospect Playbook, fit or not.',
            'cta2_label': 'Book your fit call', 'cta2_fine': 'A few questions, then you pick a time.',
            'cta3_label': 'Book your fit call', 'cta3_fine': 'A few questions, then you pick a time. You get the free Past Prospect Playbook, fit or not.',
            'faq_next_q': 'What happens on the call?',
            'faq_next_a': '20 minutes on Google Meet. We look at your CRM, your current marketing and your goals, and how we’d set this up for your firm. It ends with a yes or a no.',
        },
    },
    # V4: the lead-magnet page. An email box, then the quiz at /fit-check
    'ria-playbook.html': {
        'title': 'RIA appointment setting. Not leads. Attended meetings. | Advisor Booking',
        'css': ['kit', 'paid', 'pd'], 'body_class': 'p p--email',
        'parts': ['hero-center', 'sec-facts', 'sec-look', 'sec-steps', 'sec-different', 'sec-commitment', 'sec-founder', 'sec-faq-short', 'sec-close-email'],
        'tail': 'tail',
        'map': {'hero_action': 'action-email', 'hero_stage': 'stage-demo'},
        'vars': {
            'hero_mode': 'demo',
            'cta_href': '#get', 'cta_attrs': '', 'bar_label': 'Get the free Playbook',
            'pb_sub': 'A step-by-step guide to restarting conversations with the past prospects in your CRM. Free. Tell us where to send it.',
            'pb_fine': 'Yours, fit or not. <a href="#playbook">See what’s inside.</a> Next is a <span class="p-nb">60-second</span> fit check.',
            'pb_eyebrow': 'The free Playbook',
            'pb_get': '<strong>How to get it:</strong> <a href="#get">enter your work email</a> and we’ll send it, whether we’re a fit or not.',
            'cta1_label': 'Get the free Playbook', 'cta1_fine': 'Your work email, then a <span class="p-nb">60-second</span> fit check.',
        },
    },
    # V5: V4 with the home page's first screen (its ground, its changing headline) and the animated card under it
    'ria-v5.html': {
        'title': 'We fill financial advisors’ calendars | Advisor Booking',
        'css': ['kit', 'paid', 'pd', 'home-sec'], 'body_class': 'p p--email p--home',
        # the first screen and its three figures, the commitment right under it, the founder, then the home page's own
        # "Three steps" and "Everything you get", then the Playbook, what is different, the questions, the email box
        'parts': ['hero-home', 'sec-commitment', 'sec-founder', 'sec-how-home', 'sec-gets-home', 'sec-look', 'sec-different', 'sec-faq-short', 'sec-close-email'],
        'tail': 'tail-home',
        'map': {'hero_action': 'action-email', 'hero_stage': 'stage-demo'},
        'vars': {
            'h1_who': 'financial advisors’', 'how_meet': 'first meetings', 'how_pill': 'First meetings booked',
            'hero_mode': 'demo', 'facts_note': '', 'founder_new': '', 'founder_receipt': '',
            'cond1': 'Agree on your ideal client and the messages before we start',
            'cond2': 'One meeting every week to track results and improve them',
            'def_end': ' You set the criteria before we begin.',
            'cta_href': '#get', 'cta_attrs': '', 'bar_label': 'Get the free Playbook',
            'pb_eyebrow': 'The free Playbook',
            'pb_get': '<strong>How to get it:</strong> <a href="#get">enter your work email</a> and we’ll send it, whether we’re a fit or not.',
            'cta1_label': 'Get the free Playbook', 'cta1_fine': 'Your work email, then a <span class="p-nb">60-second</span> fit check.',
        },
    },
    # V6: V5 with no lead magnet, for Google Ads. The email box reads "See If You Qualify" and leads to the quiz
    'vg.html': {
        'title': 'We fill financial advisors’ calendars | Advisor Booking',
        'css': ['kit', 'paid', 'pd', 'home-sec'], 'body_class': 'p p--email p--home p--v6',
        'li': True,   # the LinkedIn Insight Tag (assets/li.js): /vg and its sitelink copies only
        # the first screen and its three figures, the commitment right under it, the founder, then the home page's own
        # "Three steps" and "Everything you get", then the Playbook, what is different, the questions, the email box
        'parts': ['hero-home', 'sec-commitment', 'sec-founder', 'sec-cta', 'sec-how-home', 'sec-gets-home', 'sec-faq-v6', 'sec-close-email'],
        'tail': 'tail-home',
        'map': {'hero_action': 'action-email', 'hero_stage': 'stage-demo', 'pd': 'pd-home', 'pd-note': 'pd-note-home'},
        'vars': {
            'commit_label': 'Our guarantee', 'who_home': 'For independent RIAs with $50M+ AUM', 'h1_who': 'independent RIAs’',
            # the phone number in the header: beside the brand on the first screen, and in the floating bar on wider screens
            'tel_top': '<a class="p-tel" href="tel:+19542314847" aria-label="Call 954-231-4847"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.6 3.5h2.5l1.4 4-1.9 1.5a11.5 11.5 0 0 0 6.4 6.4l1.5-1.9 4 1.4v2.5a2.6 2.6 0 0 1-2.8 2.6C10.6 19.4 4.6 13.4 4 6.3A2.6 2.6 0 0 1 6.6 3.5z"/></svg><span>954-231-4847</span></a>',
            'tel_bar': '<a class="p-tel p-tel--bar" href="tel:+19542314847" aria-label="Call 954-231-4847"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.6 3.5h2.5l1.4 4-1.9 1.5a11.5 11.5 0 0 0 6.4 6.4l1.5-1.9 4 1.4v2.5a2.6 2.6 0 0 1-2.8 2.6C10.6 19.4 4.6 13.4 4 6.3A2.6 2.6 0 0 1 6.6 3.5z"/></svg><span>954-231-4847</span></a>',
            'how_meet': 'attended, qualified meetings', 'how_pill': 'Attended, qualified meetings booked',
            'hero_mode': 'demo', 'facts_note': '', 'founder_new': '', 'founder_receipt': '',
            'cond1': 'Agree on your ideal client and the messages before we start',
            'cond2': 'One meeting every week to track results and improve them',
            'def_end': ' You set the criteria before we begin.',
            'cta_href': '#get', 'cta_attrs': '', 'bar_label': 'See If You Qualify',
            'cta1_label': 'See If You Qualify', 'cta1_fine': '',
            'ec_attrs': ' data-magnet="" data-cta="qualify"', 'ec_label': 'See If You Qualify', 'ec_ns': 'set up your call',
            'ec_fine': 'At least 15 attended, qualified meetings in your first <span class="p-nb">90 days</span> from launch, or we keep working free.',
            'close_h': 'See if your firm qualifies.',
        },
    },
    # /vl, the lead-magnet page (made for LinkedIn ads): V6's look and order with the lead magnet first. The free Playbook is the first screen and the action.
    'vl.html': {
        'title': 'Free guide for independent RIAs: book a second meeting with prospects who never signed | Advisor Booking',
        'css': ['kit', 'paid', 'pd', 'home-sec'], 'body_class': 'p p--email p--home p--v6 p--li',
        'parts': ['hero-magnet', 'sec-look', 'sec-cta', 'sec-founder', 'sec-faq-li', 'sec-close-email'],
        'tail': 'tail-home',
        'map': {'hero_action': 'action-email'},
        'vars': {
            'facts_note': '', 'founder_new': '', 'founder_receipt': '',
            'cond1': 'Agree on your ideal client and the messages before we start',
            'cond2': 'One meeting every week to track results and improve them',
            'def_end': ' You set the criteria before we begin.',
            'cta_href': '#get', 'cta_attrs': '', 'bar_label': 'Get the free guide',
            'pb_eyebrow': 'The Past Prospect Playbook', 'pb_h': 'What’s inside the guide', 'pb_lead': 'Six pages from the guide, word for word. Pick one to see it.',
            'lt1': 'Who to reach out to, and who to skip', 'lt2': 'A <span class="p-nb">7-day</span> plan: what to send and when',
            'lt3': 'Messages you can copy and change', 'lt4': 'What to say when they write back so you actually book meetings',
            'lt6': 'A simple tracking sheet plus a checklist for your compliance team',
            'pb_get': '',
            'cta1_label': 'Send me the free guide', 'cta1_fine': '',
            'ec_fine': 'Free. We email it right away. Then take a <span class="p-nb">60-second</span> quiz to see if you qualify for us to run it for you, with 15 attended, qualified meetings guaranteed in your first <span class="p-nb">90 days</span>.', 'ec_label': 'Send me the free guide',
            'close_h': 'Get the free guide.', 'close_f': 'Free. Sent to your work email.',
            'description': 'A free guide for financial advisors who own their firm (independent RIAs, $50M+ in client assets): who to pull from your CRM, 6 emails to send over 7 days, and what to say when prospects who never signed reply.',
        },
    },
}


# GOOGLE SITELINK PAGES. Google wants each sitelink of an ad to open a page of its own, so each of these is /vg with
# one question of its own first in "Questions" (open) and its own title. Nothing else differs, so they convert as /vg does.
def _faq(q, a):
    return '<details name="faq" open><summary>%s</summary><div><p>%s</p></div></details>\n      ' % (q, a)


for _name, _title, _q, _a in [
    ('vg-how.html', 'How we book qualified meetings for independent RIAs | Advisor Booking', 'How does it work?',
     'Three steps. We agree on your ideal client, build the list and write the emails. We send them from our own infrastructure to prospects who match, and can also re-engage your past prospects if your compliance team approves. A real person answers every reply and books the meetings onto your calendar.'),
    ('vg-guarantee.html', 'Our guarantee to independent RIAs | Advisor Booking', 'What is the guarantee?',
     'In your first <span class="p-nb">90 days</span> from launch, we commit to at least 15 attended, qualified meetings that match your written criteria. If we’re short, we keep working free until you’ve taken 15 such meetings.'),
    ('vg-who.html', 'Built for independent RIAs with $50M+ AUM | Advisor Booking', 'Who is this for?',
     'Independent RIAs with $50M+ in assets under management and room for more meetings with high-net-worth individuals and business owners. It is not for firms that want to buy leads.'),
    ('vg-qualify.html', 'See if your independent RIA qualifies | Advisor Booking', 'How do I find out if my firm qualifies?',
     'Enter your work email, then answer five questions. It takes about 60 seconds. Then you can pick a time for a <span class="p-nb">20-minute</span> call.'),
]:
    PAGES[_name] = dict(PAGES['vg.html'], title=_title, vars=dict(PAGES['vg.html']['vars'], faq_top=_faq(_q, _a), faq_open=''))


# every page shows the same example card: the four-step one (find, email, human reply, booked meeting)
DEFAULT_MAP = {'pd': 'pd-home', 'pd-note': 'pd-note-home'}


def part(name):
    with open(os.path.join(PARTS, name + '.html'), encoding='utf-8') as f:
        return f.read().rstrip('\n')


def render(text, page, depth=0):
    if depth > 8:
        raise SystemExit('parts include each other in a loop')

    def include(m):
        name = page.get('map', {}).get(m.group(2), DEFAULT_MAP.get(m.group(2), m.group(2)))
        if name == 'none':
            return ''
        body = render(part(name), page, depth + 1)
        pad = m.group(1)
        return '\n'.join((pad + line) if line else line for line in body.split('\n'))

    text = re.sub(r'^([ \t]*)\{\{>\s*([\w-]+)\s*\}\}[ \t]*$', include, text, flags=re.M)

    def var(m):
        k = m.group(1)
        v = page['vars'].get(k, COMMON.get(k))
        if v is None:
            raise SystemExit('no value for {{%s}} on a page that uses it' % k)
        return v

    return re.sub(r'\{\{(\w+)\}\}', var, text)


def build(name, page):
    page = dict(page, vars=dict(page['vars']))
    page['vars']['title'] = page['title']
    page['vars']['body_class'] = page['body_class']
    page['vars']['css'] = '\n'.join('<link rel="stylesheet" href="/assets/%s.css%s">' % (c, '?v=6' if c == 'pd' else '') for c in page['css'])   # ?v: a saved older copy of the card's styles must never meet newer markup
    page['vars']['gads'] = '<script src="/assets/gads.js" async></script>\n<script src="/assets/leadsy.js" async></script>' + ('\n<script src="/assets/li.js" async></script>' if page.get('li') else '')   # not in the part: /tools/paid/page.html must never start the tag
    # scripts the first screen cannot work without are asked for from the head, not when the end of the page arrives
    page['vars']['preconnect'] = (''.join('\n<link rel="preload" as="script" href="/assets/%s.js">' % j for j in page.get('preload', []))
                                  + ('\n<link rel="preconnect" href="https://app.iclosed.io">' if page.get('preconnect') else ''))
    sections = '\n\n'.join(render('{{> %s}}' % p, page) for p in page['parts'])
    page['vars']['sections'] = sections
    page['vars']['tail'] = render('{{> %s}}' % page['tail'], page)
    out = render(part('page'), page)
    out = re.sub(r'\n{3,}', '\n\n', out) + '\n'
    left = re.findall(r'\{\{[^}]*\}\}', out)
    if left:
        raise SystemExit('%s: unresolved %s' % (name, left[:3]))
    return out


def main():
    check = '--check' in sys.argv
    bad = 0
    for name, page in PAGES.items():
        out = build(name, page)
        path = os.path.join(ROOT, name)
        old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
        if check:
            if old != out:
                bad += 1
                print('out of date:', name)
        elif old != out:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(out)
            print('wrote', name)
        else:
            print('same ', name)
    if check and bad:
        sys.exit(1)


if __name__ == '__main__':
    main()
