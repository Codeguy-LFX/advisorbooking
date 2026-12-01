# Advisor Booking Command Center

One private page in four tabs. Today: your 5 numbers with red lines, the five prospects to talk to
with a drafted email each, and what needs you. Pipeline: every active prospect with why it stalled,
calls, CRM cleanup proposals and new prospects per week. Marketing: Google, Meta and LinkedIn ads.
Money: Stripe and Karat. Built from the Advisor Booking GoHighLevel sub-account and (once connected) Gmail for
nick@advisorbooking.com. Read only, everywhere.

| File | What it is |
| --- | --- |
| `build_data.py` | Pulls GoHighLevel (and the Gmail bridge), writes `data.json`. GET requests only. |
| `config.json` | Location ID, your own test contacts to leave out, the 14-day rule, founding seats. |
| `dashboard/index.html` | The page. It loads `data.json` next to it. |
| `gmail-bridge/` | The read-only Apps Script for nick@advisorbooking.com, plus `GMAIL-SETUP.md`. |
| `PROMPTS.md` | The three prompts, rewritten for independent RIA prospects and your compliance rules. |
| `STANDING-ORDER.md` | What the weekday 7am refresh does. |

The page is a private Claude artifact. Prospect data and drafts are never committed here: this repo
is public. The GoHighLevel key lives only as a network secret on the `advisorbooking` cloud
environment; the scripts send the placeholder `proxy-injected` and the proxy adds the key.

Run by hand: `python3 -I build_data.py --out /tmp/cc --drafts /tmp/cc/drafts.json`
(set `GMAIL_BRIDGE_URL` and `GMAIL_BRIDGE_KEY` for that one command to include Gmail).

Your 5 numbers and their red lines live in `config.json` under `kpis`. Change a label or a red line
there (for example `"redIf": "<3"`) and the next refresh uses it. CRM cleanup items are proposals
only; nothing in GoHighLevel is ever changed by this tool.
