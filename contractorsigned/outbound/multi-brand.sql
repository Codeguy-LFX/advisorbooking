-- Multi-brand add-on for the cold email lead database (Turso / SQLite).
-- Run once, after the base tables exist. It only ADDS tables, columns and views.
-- It does not change or delete anything that is already there.
-- The ALTER TABLE lines fail with "duplicate column" if run twice. That is safe to ignore.

CREATE TABLE IF NOT EXISTS brands (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  key TEXT NOT NULL UNIQUE,              -- short code used in every campaign name and tag: cs, ab, oi
  name TEXT NOT NULL,                    -- what the prospect sees in the signature
  website TEXT,                          -- where this brand's sending domains redirect
  sender_name TEXT,
  mailing_address TEXT,                  -- printed in every email for this brand
  sequencer TEXT DEFAULT 'instantly',
  sequencer_tag TEXT,                    -- the mailbox tag in the sending tool that belongs to this brand
  status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','paused','retired')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS campaigns (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  brand_id INTEGER NOT NULL REFERENCES brands(id),
  slug TEXT NOT NULL UNIQUE,             -- folder name, for example cs-fsm-vendors-2027-01
  name TEXT NOT NULL,                    -- name in the sending tool, for example CS | FSM vendors | pay on signed | 2027-01
  icp TEXT,                              -- one line: who this campaign is for
  sequencer_campaign_id TEXT,
  status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','paused','live','done')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- One row per lead per brand. Holds what the base "leads" table keeps only once per lead.
CREATE TABLE IF NOT EXISTS lead_brands (
  lead_id INTEGER NOT NULL REFERENCES leads(id),
  brand_id INTEGER NOT NULL REFERENCES brands(id),
  campaign_id INTEGER REFERENCES campaigns(id),
  scrape_job_id INTEGER REFERENCES scrape_jobs(id),
  qualification_status TEXT,             -- pending | qualified | disqualified, for THIS brand
  qualification_reason TEXT,
  qualification_score INTEGER,
  icp_tier TEXT,
  status TEXT NOT NULL DEFAULT 'new' CHECK(status IN ('new','verified','assigned','active','replied','bounced')),
  interest_status TEXT DEFAULT 'unknown',
  replied_at TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now')),
  PRIMARY KEY (lead_id, brand_id)
);
CREATE INDEX IF NOT EXISTS idx_lead_brands_brand ON lead_brands(brand_id, status);

-- Who must not be emailed. brand_id NULL means no brand may email them.
CREATE TABLE IF NOT EXISTS suppressions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT,                            -- one address, lower case
  domain TEXT,                           -- or a whole company domain
  brand_id INTEGER REFERENCES brands(id),
  reason TEXT NOT NULL CHECK(reason IN ('opt_out','bounce','complaint','customer','competitor','manual')),
  note TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  CHECK (email IS NOT NULL OR domain IS NOT NULL)
);
CREATE INDEX IF NOT EXISTS idx_suppressions_email ON suppressions(email);
CREATE INDEX IF NOT EXISTS idx_suppressions_domain ON suppressions(domain);

ALTER TABLE domains ADD COLUMN brand_id INTEGER REFERENCES brands(id);
ALTER TABLE mailboxes ADD COLUMN brand_id INTEGER REFERENCES brands(id);
ALTER TABLE scrape_jobs ADD COLUMN brand_id INTEGER REFERENCES brands(id);
ALTER TABLE campaign_assignments ADD COLUMN brand_id INTEGER REFERENCES brands(id);
ALTER TABLE copy_variants ADD COLUMN brand_id INTEGER REFERENCES brands(id);

-- Leads a brand is allowed to email right now.
-- An opt-out or complaint blocks every brand. Other reasons block only the brand they were filed under,
-- or every brand when filed with no brand.
CREATE VIEW IF NOT EXISTS v_sendable AS
SELECT lb.brand_id, b.key AS brand_key, lb.campaign_id, l.id AS lead_id, l.email, l.first_name, l.last_name,
       l.company_name, l.company_domain, lb.icp_tier, lb.status
FROM lead_brands lb
JOIN leads l ON l.id = lb.lead_id
JOIN brands b ON b.id = lb.brand_id
WHERE lb.qualification_status = 'qualified'
  AND lb.status IN ('verified','assigned')
  AND l.email IS NOT NULL
  AND NOT EXISTS (
    SELECT 1 FROM suppressions s
    WHERE (s.email = lower(l.email) OR (s.domain IS NOT NULL AND s.domain = lower(l.company_domain)))
      AND (s.brand_id IS NULL OR s.brand_id = lb.brand_id OR s.reason IN ('opt_out','complaint'))
  );

-- One line per brand: how many leads sit at each step.
CREATE VIEW IF NOT EXISTS v_brand_counts AS
SELECT b.key AS brand_key,
       COUNT(*) AS leads,
       SUM(lb.qualification_status = 'qualified') AS qualified,
       SUM(lb.status = 'verified') AS verified,
       SUM(lb.status IN ('assigned','active')) AS in_campaign,
       SUM(lb.status = 'replied') AS replied,
       SUM(lb.status = 'bounced') AS bounced
FROM lead_brands lb JOIN brands b ON b.id = lb.brand_id
GROUP BY b.key;

-- Starting brands. Edit the tags to match the mailbox tags in the sending tool.
INSERT OR IGNORE INTO brands (key, name, website, sender_name, mailing_address, sequencer_tag) VALUES
  ('cs', 'ContractorSigned', 'https://contractorsigned.com', 'Nick De Jesus', '19657 Dinner Key Dr, Boca Raton, FL 33498', 'CS');
