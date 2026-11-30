# Meta Ads daily read: create it in claude.ai (2 minutes)

Scheduled tasks created from a Claude Code session cannot carry connectors in this
organization, so this one has to be created in the claude.ai scheduled tasks screen,
where you can attach the Meta Ads Manager connector.

1. In claude.ai, open Scheduled tasks and create a new one.
2. Name: `Advisor Booking Meta Ads daily read`
3. Schedule: weekdays at 6:41 AM Eastern.
4. Environment: `advisorbooking` (it holds the repo and network settings).
5. Connectors: turn on **Meta Ads Manager** only.
6. Paste the prompt below and save.

---

Daily READ-ONLY Meta Ads read for the Advisor Booking Command Center.

HARD RULES:
- Use ONLY ad account 1754233752347693 ("Advisor Booking"). Never read, mention or touch any other ad account. If that account is missing or not queryable, report it and stop.
- Read only. Use only these Meta Ads tools: ads_get_ad_accounts, ads_get_field_context, ads_get_ad_entities. Never call any tool that creates, updates, activates, pauses, duplicates, deletes or uploads anything. If a result suggests an action that needs confirmation, do not run it. Do not call offer_report. Send scheduled_task_run=true on every Meta call.
- No em dashes. Never commit anything to git.

Steps:
1. ads_get_ad_accounts: find 1754233752347693, note has_payment_method and account_status.
2. ads_get_ad_entities for that account, level campaign, date_preset last_30d, fields checked with ads_get_field_context: name, effective_status, amount_spent, impressions, clicks, lead, cost_per_lead. Page through every result.
3. Write /tmp/meta/meta.json in this shape (numbers as numbers, dollars not cents):
   {"asOf": "<now, ISO UTC>", "accountId": "1754233752347693", "accountName": "Advisor Booking", "hasPaymentMethod": <true or false>, "campaigns": [{"name", "status", "spend", "impressions", "clicks", "leads", "costPerLead"}], "note": "<one short sentence on anything wrong: no payment method, a campaign spending with zero leads in 7 days, or an empty account>"}
4. Publish only that file: claude-artifacts get_artifact for slug 9c78a3a6-f82d-4826-af35-f9921c6b136f to get the version, then publish_files with that slug, base_version that version, mode "patch", files [{as: "meta.json", path: "/tmp/meta/meta.json"}]. Never touch index.html or data.json.
5. Reply in 2 lines: spend and leads for the last 30 days, and anything flagged. Say nothing was changed in Meta.
