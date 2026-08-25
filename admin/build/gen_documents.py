#!/usr/bin/env python3
"""Generates the documents/ reader pages from the manifest below.

Run from anywhere: python3 admin/build/gen_documents.py

Each source document lives verbatim under briefs/ and is the source of truth. The
page generated here is presentation: a fixed apparatus (summary, key concepts
linked to where they live on this site, key ideas) and then the raw markdown
rendered in-page. Nothing here rewrites a source document, and no page restates a
figure from one.

Adding a document: drop the .md under briefs/, add a DOCS entry, run this, then
chrome.py, then validate.js.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
GH_BLOB = "https://github.com/SGit-AI/SGit-AI__Website__Subscriptions/blob/dev/briefs/"
PACK = "v0.33.62__subscriptions-brief-pack__"

# slug, source filename stem, title, type, date, one-liner, summary,
# [(concept, href)], [idea, ...], on-this-site
DOCS = [
    ("pack-readme", "README",
     "The brief pack: how to read it",
     "Pack README", "24 August 2026",
     "The reading order, the naming rules, and the five things that make this site unusual in the network.",
     "The pack's own front matter, published for the same reason the site publishes its sources: a reader checking whether the site is faithful to its brief should not have to reconstruct the brief from the site. It states the decision of 24 August — everything lives on subscriptions.sgit.ai, with the commercial service designed to split out later if a business partner emerges, the riskmandate.ai / risks.sgit.ai pattern run in the other direction — and names the five things that make this site unusual: its own rules bound its own name, it can launch before contacting anyone, its strongest instrument is also its fairest, its legal pages expire on a known date, and it is the sgit business-model showcase.",
     [("The five clauses", "../standard/index.html"),
      ("The exit-path method", "../exit/index.html"),
      ("The workflows &amp; vault showcase", "../workflows/index.html"),
      ("Before anything publishes", "../register/index.html#governance")],
     ["The second source brief overrides the first's framing and keeps all of its research.",
      "Draft the standard first, because a standard can be adopted by one company next week and a law cannot be adopted by anybody.",
      "Five blocking items sit ahead of the register's first row, and the governance page goes live before it.",
      "The abbreviation trap is real: Discount-Not-Rent (DNR) was rejected during naming, and the reasoning is kept so nobody rediscovers it."],
     "Followed as the site's own build order: the standard and the method ship, the register ships with its schema and governance and zero rows, and the blocking items are published rather than absorbed."),

    ("brief", "00__BRIEF",
     "The brief: subscriptions.sgit.ai",
     "Commissioning brief", "24 August 2026",
     "The naming decision, the three load-bearing rules, the split designed in from day one, and the build order.",
     "The document that commissions this site. It records which of the two source briefs governs (the second, the register-is-the-product framing) and which naming decision follows from it: everything ships on one domain, with the commercial service designed to refactor out later if a business partner emerges. It states the front-page thesis verbatim — a subscription is a discount for committing to regular use, not rent on something you have the right to ignore — and the operating insight that makes the site launchable this month: the first question is not how much you used it, which nobody can prove, but whether the company holds a record of your usage at all, which every company can answer. Three load-bearing rules follow: publish the record, never the verdict; \"we do not hold that\" is a legitimate answer, recorded neutrally; and every access request is genuine, never leverage. It closes with the honesty constraints, the numbers, and the build order taken directly from the source's own \"what ships first\".",
     [("The thesis", "../index.html#thesis"),
      ("The three load-bearing rules", "../register/index.html#governance"),
      ("What moves at the split", "../service/index.html"),
      ("The build order", "../shipped/index.html")],
     ["The naming decision bound its own headline: no adjectives killed every \"fair/honest\" candidate.",
      "It can launch before contacting anyone — the exit-path measurement needs no cooperation.",
      "The register data lives in a vault, so the future move to a neutral domain or non-profit is a re-point, not a migration.",
      "The acceptance test: a stranger can read the site, adopt the principle, run the exit-path measurement, send the question, and add a register row, without asking anybody for permission."],
     "Implemented as the site's structure and its front page. The build order in section 7 is the order this release was built in, and the parts that need cooperation or legal review are published as pending rather than faked."),

    ("standard", "01__the-standard",
     "The standard: five clauses, and the proposal for legislation",
     "Source document", "24 August 2026",
     "The principle, the five externally-checkable clauses, and the standard-before-law sequencing.",
     "The anchor document for /standard/. It gives the front-page principle its full weight — a subscription is a discount for committing to regular use, not rent on something you have the right to ignore — and derives five clauses from it, each one a company either meets or does not, and each observable from outside: it can tell you how much you used it, it tells you without being asked, leaving is as easy as joining, it warns before renewal once you stop using it, and it never charges for a period you could not use. It argues for publishing the standard before the law — a standard can be adopted by one company next week and a law cannot be adopted by anybody — with the draft law reserved as a later artefact for consumer groups and committees, explicitly labelled a proposal rather than an enacted text. A four-axis maturity model follows: knows, tells, speed, and exit — the last needing no cooperation at all, which is why it is built first.",
     [("The five clauses", "../standard/index.html#clauses"),
      ("The conformance route", "../standard/index.html#conformance"),
      ("The proposal (draft law)", "../standard/proposal/index.html"),
      ("The maturity model", "../standard/index.html#maturity")],
     ["Every clause is checkable by somebody other than the company — the property that makes it a standard rather than a pledge.",
      "A published policy page is accepted as conformance — answering becomes a one-time cost.",
      "Not a scoreboard: no scores exist anywhere in the design.",
      "Three of the five clauses go beyond the spring-2027 regime — that delta is the legislative argument."],
     "Published as /standard/, in full, with the adopters list started empty rather than seeded with sympathetic friends."),

    ("register", "02__the-register",
     "The register: the question, the entry format, the inconsistency test",
     "Source document", "24 August 2026",
     "\"Do you hold a record of my usage of this service?\" — the entry format, the three answers, and the reflexivity defences.",
     "The document behind /register/. It states the register's sharpest design move: asking whether a company holds a usage record, rather than how much was used, because the first question is answerable by everybody, comparable, and produces a publishable table on day one. The entry format has no verdict field anywhere — company, date asked, exactly what was asked (quoting the published template by version), date replied or silence as at a date, and the reply verbatim with the requester's details removed. Three answers are distinguished and none is penalised for existing: holding and disclosing, holding and refusing, and not holding at all — the last a legitimate data-minimisation choice, recorded neutrally. Its sharpest instrument is the inconsistency test: a company that holds no usage record cannot simultaneously claim personalisation or engagement analytics built on that same data. Three reflexivity defences keep the register from teaching companies to refuse: a published policy page counts as an answer, the good path is published as loudly as the bad, and a first refusal is never published. It closes with the governance the register must publish before its first row.",
     [("The register table", "../register/index.html"),
      ("The entry format", "../register/index.html#schema"),
      ("The inconsistency test", "../register/index.html#inconsistency"),
      ("Governance, before entry one", "../register/index.html#governance")],
     ["Silence is a row, not a blank.",
      "\"We do not hold that\" is recorded neutrally — scoring it as evasion would punish privacy and discredit the register in one exchange.",
      "A founder-led list is a founder's grievances until the selection rule is published.",
      "The register data lives in a vault, so the move to a neutral domain or non-profit is a re-point, not a migration."],
     "Published as /register/: the question, the schema, the three-answer model, and the governance page — with zero entries at launch, pending the solicitor review the source itself names as blocking."),

    ("workflows", "03__the-workflows-and-vaults",
     "The workflows, and why this is the sgit showcase",
     "Source document", "24 August 2026",
     "The March pipeline reused, the three-vault architecture, the honest vault claim, and BYOM-first.",
     "The document behind /workflows/. It traces the service's plumbing to a pipeline already run in March 2026 — statements shared into a vault by short token, an agent working inside the vault, committing and pushing back — and argues that only the destination changes: parsing a ledger becomes parsing a subscription inventory, and the accountant-ready pack becomes a claim file. It defines three vault stores with three different rules: the person's own vault holds anything identifying them; the public register vault holds only company behaviour, never a person's case; and per-provider parser workspaces are the crowdsourced asset, so one person's parser becomes free for everyone after. Its most important discipline is publishing the honest limit of the vault claim: vaults buy portability and controlled sharing, not zero knowledge, and an agent reading bank statements is reading plaintext — which is why bring-your-own-model is the default rather than the hosted option. It closes with the SAR workflow's own constitution: every access request is genuine, never leverage, tested for merit before it is sent, with the decline rate published.",
     [("The vault architecture", "../workflows/index.html#vaults"),
      ("The honest vault claim", "../workflows/index.html#honest"),
      ("BYOM-first", "../workflows/index.html#byom"),
      ("The SAR workflow", "../workflows/index.html#sar")],
     ["\"Only the destination changes\" — the novel work is the legal mapping and the claim file, not the plumbing.",
      "The unit of the register is a company's behaviour, never a person's case.",
      "Being the meter puts the operator in the request path, and the content here is bank statements — so BYOM is the default, inverted from the usual ordering.",
      "No new infrastructure was invented for this business: it was assembled from primitives that already existed."],
     "Published as /workflows/, as the sgit business-model showcase this pack instructs be featured from sgit.ai and the wider network."),

    ("legal-pages", "04__the-legal-pages",
     "The legal pages: the levers, the dates, the perimeter",
     "Source document", "24 August 2026",
     "The levers ranked, the closing window stated honestly, the dating discipline, and the perimeter question.",
     "The document behind /law/. It ranks the available legal levers, with cancellation information not given at the top — it can end the contract and return money for services already supplied, and the evidence needed is a screenshot rather than an opinion — down to the last row, published deliberately: \"you did not use it\" yields nothing on its own. It names the claim pool's honest tension: it is largest now, before traders are forced to tidy sign-up flows, and it shrinks from spring 2027, which the source calls the product's best year and its least defensible pitch. Every legal page is required to carry an as-at date, a commencement status, source links, and a named owner, because a page describing rights that are not yet in force is actively harmful. The card-issuer lever is flagged as a perimeter question that may cross into regulated claims management, so the instruction is to launch without it and take advice first.",
     [("The levers table", "../law/index.html#levers"),
      ("The status table", "../law/index.html#status"),
      ("The perimeter", "../law/index.html#perimeter"),
      ("\"You did not use it\"", "../index.html#thesis")],
     ["\"The top row is the product\" — cancellation-information failures are arithmetic once the evidence exists.",
      "The distance-selling cancellation regime has been in force since 2014 and is the workhorse; the 2027 regime slipped from autumn 2026 to spring 2027.",
      "A page describing cooling-off rights without stating they are not yet in force is treated as a leak, not a draft.",
      "The first brief's framing (law-as-product) is superseded; none of its research is."],
     "Published as /law/, dated 25 August 2026, with a named owner and the perimeter question stated rather than resolved."),

    ("architecture", "05__site-architecture-and-the-split",
     "Site architecture, and the split designed in from day one",
     "Source document", "24 August 2026",
     "Page by page, and the three mechanisms that make the future commercial split a DNS change.",
     "The document this site's structure is built from directly. It names the decision the whole architecture serves: everything ships unified now, and the commercial service splits out later to its own property if a partner emerges — the riskmandate.ai / risks.sgit.ai pattern, run in the other direction. Three mechanisms make that cheap: the register data lives in a vault the site only renders, so re-pointing moves the register without touching an entry; the service pages live entirely under /service/, with nothing else linking into their internals; and the licence boundary is drawn now, CC BY everywhere except that a partner's branding and pricing stay thin. It then lists the site page by page, which this release follows directly.",
     [("The page-by-page architecture", "../shipped/index.html"),
      ("The register's vault design", "../workflows/index.html#vaults"),
      ("The /service/ boundary", "../service/index.html"),
      ("Sibling boundaries", "../network/index.html")],
     ["Design for the split now and it is a DNS change; ignore it and it is a migration.",
      "The register vault re-pointing structurally answers the founder-led-register criticism: the data was never coupled to the founder's domain.",
      "/workflows/ doubles as the sgit showcase and should be linked from sgit.ai.",
      "The law pages are the ones with a known expiry date."],
     "Followed page by page. /service/ is thin at launch, exactly as specified, and every other page ships in this release."),

    ("boundaries", "06__publishing-rules-and-boundaries",
     "Publishing rules and boundaries",
     "Source document", "24 August 2026",
     "The register's constitution, the hard lines on personal data, licensing, and what this site will not publish.",
     "The document with the strictest instructions in the pack, because this site publishes other companies' words and handles individuals' financial lives. It sets the register's constitution as build requirements rather than editorial guidance: record, never verdict, no adjectives anywhere, checked by a CI blocklist; verbatim replies with requester details redacted as a pipeline step; silence recorded as a row; \"we do not hold that\" recorded neutrally; never publish a first refusal; a published policy page counted as an answer; and a solicitor reviewing the publishing rule and the first entry before it goes live — the one external dependency in the launch list. It draws the hard personal-data lines: the unit of the register is a company's behaviour, never a person's case, and no register entry is traceable to a requester. It states the do-not-publish list explicitly: any client's personal or financial data, any characterisation of a named company, the card-issuer lever as an offered service, and any legal page without its as-at date and status.",
     [("The pre-release gate's verdict-word check", "../admin/index.html#validate"),
      ("The register's governance page", "../register/index.html#governance"),
      ("What this site will not publish", "../shipped/index.html#boundaries"),
      ("The as-at date discipline", "../law/index.html")],
     ["\"A CI check should grep register pages for a published adjective blocklist; cheap, and it makes the rule structural.\"",
      "An undated legal page is treated as a leak, not a draft.",
      "Company replies quoted in entries are quotation for reporting: verbatim, attributed, dated.",
      "The tensions are published rather than resolved, including that the best year is the least defensible pitch."],
     "Enforced structurally: the pre-release gate greps every register entry for a blocklisted verdict word before a release can tag, and the do-not-publish list is restated on the shipped page."),

    ("gaps", "07__gaps-and-open-questions",
     "Gaps, open questions and honest tensions",
     "Source document", "24 August 2026",
     "Five blocking items before launch, nine open questions, and the honest gaps this site carries rather than hides.",
     "The document that keeps this site honest about its own state. Five items block the register's first row: solicitor review of the publishing rule and entry one, the published selection rule, the published refusal interval, the versioned template, and the authority-capture workflow for representative access requests. Nine open questions are carried, three of them new to this pack: whether a published policy page counts as a full answer, whether the card-issuer lever sits inside the perimeter, how a sign-up flow is evidenced retrospectively, what happens structurally at spring 2027, who owns each dated legal page, when the register moves to a non-profit, how the site should signal jurisdiction given the levers are UK-specific and the standard is not, whether the founder's own ten-company ask list would pass the selection rule he is publishing, and where international exit-path measurements belong. The honest gaps section states plainly that there are no adopters at launch, that the service is one client deep and unrepresentative, and that the exit measurements age the fastest of anything on the site.",
     [("The five blocking items", "../register/index.html#governance"),
      ("Jurisdiction signalling", "../law/index.html"),
      ("What this site ships versus proposes", "../shipped/index.html"),
      ("The empty adopters list", "../standard/index.html#adopters")],
     ["\"A founder-led list is a founder's grievances until the selection rule is published.\"",
      "Publish the adopters list empty rather than seeding it with sympathetic friends.",
      "The exit measurements age fastest — a flow can change overnight — so the re-run cadence is part of the method.",
      "The inconsistency test needs a documented, repeatable method before it is run in anger."],
     "Every blocking item and every open question is carried onto /shipped/ and /admin/comms.html rather than being quietly resolved or dropped for launch."),
]


def render(d):
    (slug, stem, title, dtype, date, oneline, summary, concepts, ideas, onsite) = d
    src = f"../briefs/{PACK}{stem}.md"
    gh = f"{GH_BLOB}{PACK}{stem}.md"
    concept_lis = "\n".join(
        f'  <li><a href="{href}"><b>{text}</b></a></li>' for text, href in concepts)
    idea_lis = "\n".join(f'  <li>{i}</li>' for i in ideas)
    body = f'''<main class="doc">
<div class="crumb"><a href="../index.html">subscriptions.sgit.ai</a> / <a href="index.html">documents</a> / {slug}</div>
<h1>{title}</h1>

<div class="docmeta">
  <span class="k">Type</span><span class="v">{dtype}</span>
  <span class="k">Version</span><span class="v">v0.33.62</span>
  <span class="k">Date</span><span class="v">{date}</span>
  <span class="k">Author</span><span class="v">Dinis Cruz, via the SG/Send Librarian</span>
  <span class="k">Licence</span><span class="v">CC BY 4.0</span>
  <span class="k">Source</span><span class="v"><a href="{src}">raw markdown</a> · <a href="{gh}">view on GitHub</a></span>
</div>

<h2 id="summary">Summary</h2>
<p>{summary}</p>

<h2 id="concepts">Key concepts</h2>
<ul>
{concept_lis}
</ul>

<h2 id="ideas">Key ideas</h2>
<ul>
{idea_lis}
</ul>

<h2 id="on-site">On this site</h2>
<p>{onsite}</p>

<h2 id="read">Read the document</h2>
<div class="mdread-label">📄 Original document · v0.33.62 · {date} · rendered from the <a href="{src}">raw markdown</a> (the source of truth)</div>
<div class="mdread" id="mdread" data-src="{src}"><noscript><p class="dim">In-page rendering needs JavaScript — <a href="{src}">open the raw markdown</a>.</p></noscript></div>

<div class="pagenav">
  <a href="index.html">← All documents</a>
  <a href="{src}">The raw markdown →</a>
</div>
</main>'''
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} — subscriptions.sgit.ai</title>
<meta name="description" content="{oneline}">
<link rel="canonical" href="https://subscriptions.sgit.ai/documents/{slug}.html">
<meta property="og:type" content="article">
<meta property="og:site_name" content="subscriptions.sgit.ai">
<meta property="og:url" content="https://subscriptions.sgit.ai/documents/{slug}.html">
<meta property="og:title" content="{title} — subscriptions.sgit.ai">
<meta property="og:description" content="{oneline}">
<meta name="twitter:card" content="summary">
<link rel="alternate" type="text/markdown" href="{src}" title="The source document">
<link rel="stylesheet" href="../assets/site.css">
</head>
<body>

<nav class="site"><div class="row"></div></nav>

{body}

<footer class="site"><div class="cols"></div></footer>

<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>
<script src="../assets/mdreader.js"></script>
</body>
</html>
'''
    p = ROOT / "documents" / f"{slug}.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html)
    return f"documents/{slug}.html"


def main():
    written = [render(d) for d in DOCS]
    print(f"gen_documents: {len(written)} reader page(s)")
    for w in written:
        print("  ·", w)


if __name__ == "__main__":
    main()
