# Blog Loop Agent — Framework

A scheduled agent that runs weekly or monthly, reviews every published blog and case study on myoperator.com, categorizes each into a performance bucket, maps it to a fix, executes the fix via Webflow MCP, and logs the action so the next run measures whether it worked.

## Why this exists

SEO decisions at MyOperator are made on partial data. GSC shows search-side metrics (position, impressions, CTR, clicks). Clarity shows reader behaviour (scroll depth, friction). Neither shows leads. Nobody compares this month's run against last month's to see if a fix actually moved the needle. This agent closes all three gaps.

## Data sources

| Source | What it gives | Access method | Status |
|---|---|---|---|
| Google Search Console | Position, impressions, CTR, clicks per page | Manual CSV export (`data/Pages.csv`) or GSC API | CSV available; API not connected |
| Webflow CMS | Blog titles, slugs, publish dates, richtext, meta title/description, OG image, draft/archive state | Webflow MCP (`data_cms_tool`) | Connected |
| Microsoft Clarity | Scroll depth, dead clicks, quick-backs, JS errors, Core Web Vitals, bot % | Clarity Data Export API (`pull_clarity.py`) | Connected; daily pull via GitHub Actions |
| Google Analytics | Sessions, source/medium, conversions (form fills, demo bookings) per page | GA4 API or manual export | **Not connected** — needed for lead attribution |
| Link Ledger crawl | Internal links, orphan status, broken links, H2 structure, word count | `crawl.py` + `analyze.py` | Available |

**Critical gap:** Without GA, the agent cannot determine which blogs generate leads. The Keep/Redirect/Kill decision and the "has traffic, no leads" bucket both depend on conversion data. Options: (1) connect GA4 via MCP or API, (2) use Webflow form submission data as a proxy, (3) manually export a GA landing page report monthly. Option 1 is best. Until connected, the agent runs in audit-only mode and flags blogs that need lead data before a verdict.

## Performance buckets

Every published blog is classified into exactly one bucket based on its metrics. The buckets are ordered by priority: highest-leverage fix first.

### Bucket 1: HIGH IMPRESSIONS, LOW CTR — Fix metadata

**Criteria:** impressions > 100/month AND CTR < 1.5% AND position < 20

**Diagnosis:** Google is showing the page but searchers are not clicking. The title tag and meta description are not compelling or not matching intent.

**Automated fix:**
1. Pull current `meta-title` and `meta-description` from Webflow CMS
2. Pull top 3 GSC queries driving impressions to this page
3. Generate a new meta title (50-60 chars, primary query in first 4 words, includes "India" or year where relevant) and meta description (140-155 chars, includes a number or specific benefit, ends with a verb)
4. Push to Webflow CMS via `data_cms_tool` (update item, publish)
5. Log: old title, new title, old description, new description, date, impressions at time of change

**Expected signal:** CTR increase within 2-4 weeks (GSC data lags ~3 days, but trends take 2-4 weeks to stabilize)

### Bucket 2: HAS TRAFFIC, NO LEADS — Fix content/CTA

**Criteria:** clicks > 50/month AND conversions = 0 (or conversion rate < 0.1%)

**Diagnosis:** People find and visit the page but do not convert. Either the content does not build enough intent, or the CTA is missing/weak/below the fold.

**Automated fix:**
1. Check if page has any CTA above 50% scroll depth (parse richtext for `cta-box` class)
2. If no CTA exists: insert inline CTA using the standard template (see CTA rules below)
3. If CTA exists but is below 60% of content length: add a second CTA at ~40%
4. Check scroll depth from Clarity — if median scroll < 30%, the problem is content, not CTA. Flag for manual rewrite.
5. Push CTA changes to Webflow CMS
6. Log: CTA added/moved, position, date, clicks at time of change

**Requires:** GA data for conversion attribution. Without GA, this bucket cannot be populated — flag these blogs as "needs lead data".

### Bucket 3: HIGH IMPRESSIONS, NO TRAFFIC, LOW POSITION — Fix content depth

**Criteria:** impressions > 200/month AND clicks < 10 AND position > 10

**Diagnosis:** The page is indexed and earning impressions on page 2+, but position is too low for clicks. Content needs depth, better structure, or freshness signals.

**Automated fix (partial — flag for human):**
1. Check word count — if < 1,000 words, flag as thin content
2. Check H2 count — if < 3, flag as poorly structured
3. Check if title contains a year that has passed (e.g., "2024" or "2025" in Dec 2026) — flag as stale
4. Check last_published date — if > 6 months ago, flag for refresh
5. For stale-year pages: update year in title + H1, update any date references in first 2 paragraphs, republish. This alone can recover 1-3 positions.
6. Log: what was flagged, what was auto-fixed, date

**Expected signal:** Position improvement within 4-8 weeks

### Bucket 4: PAGE 1, LOW IMPRESSIONS — Likely AI Overview absorption

**Criteria:** position < 10 AND impressions < 50/month

**Diagnosis:** The page ranks well but Google is not showing it often, possibly because an AI Overview or featured snippet answers the query directly. Alternatively, the query has very low search volume.

**Automated fix:** None — this is informational.
1. Check if the primary query is a question (starts with what/how/why/can/does)
2. If yes: flag as likely AI Overview absorption. Recommended manual action: restructure for citation (definition sentence under H1, stat in first 100 words, table in first 30%)
3. If no: the query may simply have low volume. No action needed.
4. Log: flagged reason, date

### Bucket 5: PERFORMING WELL — Keep and protect

**Criteria:** clicks > 50/month AND CTR > 2% AND (conversion rate > 0.5% OR no conversion data)

**Diagnosis:** This page is working. Do not change it unless it is about to go stale.

**Automated fix:** None, but monitor:
1. Check if title contains a year — if the year is about to turn, schedule a refresh
2. Check if any broken internal links point to or from this page — fix them
3. Log: "keep" status, current metrics, date

### Bucket 6: ZERO SIGNAL — Kill or redirect candidates

**Criteria:** impressions = 0 AND clicks = 0 AND (last_published > 12 months ago OR word_count < 500)

**Diagnosis:** The page earns nothing from search and is likely dead weight. Candidates for archiving or redirecting.

**Sub-classification:**
- **Redirect:** Another blog on the same topic has better metrics. Identify by matching the slug keywords against other published blogs. If a match exists with clicks > 10, recommend 301 redirect to the better page.
- **Kill:** No overlapping page exists, no search equity to preserve. Archive on Webflow CMS (set `_archived: true`). If the URL was indexed (check GSC impressions history), set up a redirect to `/blog` or the most relevant pillar page.

**Automated fix:**
1. For redirect candidates: flag with the target URL, do NOT auto-redirect (human approval required)
2. For kill candidates: flag for review. After human approval, archive via Webflow CMS and add to redirect map.
3. Log: recommendation, target URL (if redirect), date

## Three verdicts: Keep / Redirect / Kill

Every blog gets exactly one verdict per run:

| Verdict | Criteria | Action | Requires approval? |
|---|---|---|---|
| **Keep** | Bucket 5, or any bucket with an automated fix applied | Continue monitoring, apply fixes | No (for metadata and CTA fixes) |
| **Redirect** | Bucket 6 with a better-performing overlapping page | 301 redirect to the better page | Yes — human approves target |
| **Kill** | Bucket 6 with no overlapping page and no search equity | Archive on Webflow, redirect slug | Yes — human approves |

A blog's verdict can change between runs. A "keep" that loses all traffic becomes a redirect/kill candidate. A "kill" candidate that the human overrides stays as "keep — protected".

## CTA rules (for Bucket 2 fixes)

When inserting a CTA into blog richtext via Webflow CMS API:

```html
<div data-rt-embed-type='true'><a class='cta-box' href='https://myoperator.com/ai-pilot?utm_content={slug}'><div class='cta-box__text'><h3 class='cta-box__title'>{headline}</h3><p class='cta-box__description'>{description}</p></div><span class='cta-box__button'>{button text}</span></a></div>
```

- Wrap in `data-rt-embed-type='true'` for Webflow richtext embed
- Single line, single quotes for class attributes
- CTA destinations: `/ai-pilot` for AI blogs, `/book-demo` for others
- UTM: `utm_content={slug}` always

## Run log schema

Each run writes a JSON file to `runs/YYYY-MM-DD.json`:

```json
{
  "run_date": "2026-12-07",
  "data_sources": {
    "gsc_date": "2026-12-01",
    "clarity_date": "2026-12-06",
    "ga_connected": false
  },
  "total_blogs": 586,
  "buckets": {
    "1_low_ctr": { "count": 0, "blogs": [] },
    "2_no_leads": { "count": 0, "blogs": [] },
    "3_low_position": { "count": 0, "blogs": [] },
    "4_ai_absorbed": { "count": 0, "blogs": [] },
    "5_keep": { "count": 0, "blogs": [] },
    "6_kill_redirect": { "count": 0, "blogs": [] }
  },
  "verdicts": {
    "keep": 0,
    "redirect": 0,
    "kill": 0,
    "needs_data": 0
  },
  "actions_taken": [],
  "actions_pending_approval": [],
  "changes_since_last_run": {
    "ctr_improved": [],
    "ctr_declined": [],
    "position_improved": [],
    "position_declined": [],
    "new_blogs_published": [],
    "blogs_archived": []
  }
}
```

Each blog entry in a bucket:

```json
{
  "slug": "voice-ai-agent-pricing-india-2026",
  "title": "Voice AI Agent Pricing in India 2026",
  "bucket": 1,
  "verdict": "keep",
  "metrics": {
    "impressions": 2400,
    "clicks": 18,
    "ctr": 0.0075,
    "position": 8.3,
    "scroll_depth": 0.34,
    "conversions": null
  },
  "fix_applied": {
    "type": "meta_title_update",
    "old_value": "Voice AI Agent Pricing in India 2026",
    "new_value": "Voice AI Agent Pricing India: Real Costs Per Call (2026)",
    "date": "2026-12-07"
  },
  "previous_runs": [
    { "date": "2026-11-07", "bucket": 1, "ctr": 0.006 }
  ]
}
```

## Diff logic (run-over-run comparison)

On every run after the first, the agent compares against the previous run:

1. **Fixes that worked:** Blog was in bucket 1 (low CTR) last run, meta was updated, CTR has since improved > 0.5pp → log as success
2. **Fixes that failed:** Same bucket, fix applied, metric did not improve or declined → escalate to human, consider reverting
3. **New problems:** Blog was in bucket 5 (keep) last run, now in bucket 1/2/3 → flag as regression, investigate cause
4. **Resolved problems:** Blog was in bucket 3 (low position) last run, now position < 10 → graduated to monitoring
5. **New blogs:** Published since last run, no historical data yet → classify into initial bucket on next run with data

## Execution modes

### Mode 1: Audit only (default)
Categorize every blog, generate the report, do not change anything on the site. This is the safe mode for first runs and when GA is not connected.

### Mode 2: Auto-fix safe changes
Apply metadata updates (bucket 1) and CTA insertions (bucket 2) automatically. These are low-risk, reversible changes. Log everything. Requires Webflow CMS write access.

### Mode 3: Full auto (requires human approval queue)
Same as mode 2, plus:
- Year updates in titles (bucket 3)
- Archive recommendations queued for approval
- Redirect recommendations queued for approval

Human approves/rejects each queued action. Approved actions execute on the next run.

## Scheduled cadence

| Task | Frequency | Trigger |
|---|---|---|
| Clarity data pull | 3x daily | GitHub Actions (`clarity-pull.yml`) |
| GSC data refresh | Weekly | Manual CSV export (until API connected) |
| Full audit run | Monthly | Scheduled task or manual `/loop-agent` invocation |
| Quick check (top 50 blogs only) | Weekly | Scheduled task |
| Diff report | Every run | Automatic |

## What needs to be built

### Phase 1: Foundation (this document + data joins)
- [x] Define buckets and fix mappings (this document)
- [x] Define run log schema
- [x] Define diff logic
- [ ] Write `loop_agent.py` that reads GSC + Clarity + crawl data, classifies every blog, writes the run log
- [ ] Add `runs/` directory to git, write first baseline run

### Phase 2: Webflow integration
- [ ] Connect the agent to Webflow MCP for CMS reads and writes
- [ ] Implement meta title/description updates (bucket 1)
- [ ] Implement CTA insertion (bucket 2)
- [ ] Implement year refresh (bucket 3)
- [ ] Implement archive + redirect (bucket 6, with approval queue)

### Phase 3: GA integration
- [ ] Connect GA4 to get conversion data per landing page
- [ ] Populate bucket 2 (has traffic, no leads) with real conversion data
- [ ] Add conversion metrics to run log
- [ ] Enable the Keep/Redirect/Kill verdicts with full confidence

### Phase 4: Scheduled loop
- [ ] Create a Claude Code scheduled task that runs monthly
- [ ] Publish a diff report as a Claude Doc after each run
- [ ] Alert on regressions (blog drops from keep to a problem bucket)

## Existing assets to reuse

| Asset | What it does | Reuse in loop agent |
|---|---|---|
| `crawl.py` | Fetches HTML from sitemap, extracts links + H2s | Feeds internal link data for orphan detection |
| `analyze.py` | Builds link graph, TF-IDF clusters, finds orphans | Orphan status feeds bucket 6 (zero-signal pages with no inbound links are stronger kill candidates) |
| `buckets.py` | Rule-based topic classification (5 pillars) | Use pillar classification to pick CTA destinations and to find overlapping blogs for redirect candidates |
| `parse_clarity.py` | Parses Clarity CSV exports | Scroll depth feeds bucket 2 (low scroll = content problem, not CTA problem) |
| `pull_clarity.py` | Calls Clarity API, writes daily JSON | Keeps behavioral data fresh |
| `data/Pages.csv` | GSC export | Primary input for impressions, clicks, CTR, position |
| `data/blogs.json` | Webflow CMS blog metadata | Blog universe: title, slug, publish date, word count |

## Guardrails

1. **Never auto-delete.** The agent archives (sets `_archived: true`) but never hard-deletes a CMS item.
2. **Never auto-redirect without approval.** Redirect recommendations go to a queue. A human confirms the target URL and the agent executes on the next run.
3. **Always log the old value before overwriting.** Every metadata change stores the original so it can be reverted.
4. **Rate-limit Webflow writes.** No more than 60 CMS updates per run (Webflow rate limit is 60/min on the general plan). Batch changes with 1-second delays.
5. **Do not touch top-performing pages.** Any blog in bucket 5 (keep) with clicks > 200/month is protected. No automated changes, only monitoring.
6. **CTA template is sacred.** Use the exact template from CLAUDE.md. No inline styles. No variations.
7. **No estimated numbers.** Every metric in the run log comes from a data source. If a data source is unavailable, the field is `null`, never estimated.
