# subscriptions.sgit.ai — a subscription is a discount, not rent

> A subscription is a discount for committing to regular use. It is not rent on
> something you have the right to ignore.

The subscription standard, a record-only register, and the UK legal levers
behind it — all on one domain, with the future commercial claims service
designed to split out later to its own property if a business partner emerges
(the `riskmandate.ai` / `risks.sgit.ai` pattern, run in the other direction).

Live site: https://subscriptions.sgit.ai (GitHub Pages, deployed from `dev`).

## This site's constitution

Publish the record, never the verdict. No adjectives, no scores, anywhere. The
rule is enforced by CI rather than by intention: every register entry is
checked against a published blocklist of verdict words, and a hit fails the
build.

## Structure

- `index.html` / `index.md` — the front page and its markdown twin
- `standard/` — the five clauses · `standard/proposal/` — the draft-law version
- `register/` — the question, the entry format, the inconsistency test, the
  governance that ships before entry one (launches with **zero entries**)
- `exit/` — the exit-path measurement method (published; not yet run)
- `law/` — the UK levers, dated, statused, with a named owner
- `workflows/` — the sgit business-model showcase: vaults, parsers, BYOM-first
- `service/` — the thin future-commercial directory (moves at the split)
- `shipped/` — what this site asserts versus what is built versus pending on a
  human — the five items blocking the register's first entry, named plainly
- `documents/` — reader pages for the source pack · `briefs/` — those sources,
  verbatim, including both raw strategy briefs and the override between them
- `admin/` — comms, release history, build tooling
- `admin/build/chrome.py` — the single definition of nav, footer and the
  version badge
- `admin/build/validate.js` — the pre-release gate
- `admin/build/gen_documents.py` — generates the `documents/` reader pages
- `admin/build/gen_sitemap.py` — generates `sitemap.xml` from the tree and git
  dates
- `admin/build/gen_llms_full.py` — generates `llms-full.txt`, the whole set in
  one fetch
- `assets/site.css` — shared stylesheet (sgit.ai design language)

## Release process

1. Bump `admin/build/version.txt` (vX.Y.Z, exactly once per release) and add a
   row to `admin/versions.html`; update `admin/comms.html` if the state of
   play changed.
2. `python3 admin/build/gen_documents.py` — only if a source document changed.
3. `python3 admin/build/chrome.py` — propagates the version badge and any
   nav/footer change to every page, and stamps the version into `llms.txt`,
   `llms-full.txt` and `index.md`.
4. `python3 admin/build/gen_sitemap.py && python3 admin/build/gen_llms_full.py`
5. `node admin/build/validate.js`
6. `git commit -am "site vX.Y.Z: ..." && git push origin dev`

Every push to `dev` runs `.github/workflows/deploy-pages.yml`: validate →
auto-tag (`vX.Y.Z`, verified against `version.txt` and the commit subject,
next-minor enforced) → deploy to GitHub Pages. Pull requests run validation
only. Same pipeline as
[SGit-AI__Website](https://github.com/SGit-AI/SGit-AI__Website),
[SGit-AI__Website__PKI](https://github.com/SGit-AI/SGit-AI__Website__PKI) and
[SGit-AI__Website__NFRs](https://github.com/SGit-AI/SGit-AI__Website__NFRs).

## What the gate checks

Beyond the house checks (version agreement, internal links, canonical host,
key-leak tripwire), the gate enforces the rule this site's exposure actually
depends on: **every register entry (`.regentry`) is checked against a
published blocklist of verdict words** — "unfair", "dishonest", "scam",
"worst", "best", and similar — and a hit fails the build. Record, never
verdict, structurally rather than by editorial care.

## Why the register launches empty

Five items block the register's first entry — solicitor review of the
publishing rule and entry one, the selection rule, the refusal interval, the
versioned question template, and the authority-capture workflow for
representative access requests. None of them is complete, so this release
ships the register's question, schema, and governance requirements with zero
rows, and says so on the page rather than seeding the table with the
founder's own cases. Tracked on `admin/comms.html`.

All content CC BY 4.0 unless noted. Code under the repository licence.
