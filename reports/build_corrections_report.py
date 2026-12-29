#!/usr/bin/env python3
"""Build the Tri-State Tree Service corrections report PDF source and workbook."""

from __future__ import annotations

import html
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path("/home/hassan-yousaf/Documents/Github/tri-state-tree-service-astro/reports")
LIVE = "https://tristatetree.com"
LOCAL = "http://127.0.0.1:4321"

OWNER = [
    ("Header (site-wide)", f"{LOCAL}/", "Header spacing, fonts, hover states, and the mobile menu did not match the live site during review", "Header matches the live spacing, fonts, hover opacity, sticky top bar, scroll color change, and smooth mobile menu; top-bar icons are not shown", "Matches the live header after review"),
    ("Site-wide", f"{LOCAL}/", "Buttons did not all use the requested rounded shape and hover state", "Buttons use a 100px radius and a visible hover state", "Owner request"),
    ("Home", f"{LOCAL}/", "Homepage layout, type, images, and section spacing needed to match the live homepage", "Homepage matches the live layout, content, images, typography, colors, and spacing", "Original URLs kept"),
    ("Site-wide", f"{LOCAL}/", "In-paragraph links and service titles needed the live link and hover styles", "Paragraph links are green and underlined; service titles have no underline and turn green on hover", "Owner request"),
    ("Home", f"{LOCAL}/", "FAQ items needed the live open-and-close animation", "Homepage FAQ opens and closes with the reviewed animation", "Owner request"),
    ("Footer (site-wide)", f"{LOCAL}/", "Inner pages showed more than one footer, and the four-column bottom layout did not match live", "One footer is used site-wide, with the four-column bottom layout matched to the live site", "Owner request"),
    ("Inner pages", f"{LOCAL}/about-us/", "Remaining pages still needed the live slugs, templates, meta, and local media", "Remaining pages use the original slugs, matching templates, kept titles and descriptions, and local WebP images", "SEO titles and descriptions kept from live"),
    ("Service pages", f"{LOCAL}/services/tree-trimming-pruning/", "Service-page font, sidebar, gallery heights, lightbox, and map button placement did not match live", "Service pages match the live font, sidebar, equal-height gallery row, lightbox, and in-map contact button", "Owner request"),
    ("Tree Removal and Stump Grinding", f"{LOCAL}/services/tree-removal/", "Gallery images were not placed after the first paragraph", "Gallery images sit after the first paragraph and use the same gallery style as the other service pages", "Also applied on /services/stump-grinding-root-removal/"),
    ("Site-wide", f"{LOCAL}/", "Pages showed rubber-band overscroll", "Page overscroll is disabled", "Owner request"),
    ("Service Areas", f"{LOCAL}/service-areas/", "Maps were missing, city names were plain links, and the container and icon did not match live", "Florida and Alabama maps are restored; cities are equal-height cards, 4 across on desktop, 2 on tablet, and 1 on phones, with the live leaf icon and matching container width", "Owner request"),
    ("Location pages", f"{LOCAL}/service-areas/crestview-fl-tree-service/", "FAQ heading, subheading, description, and spacing did not match live", "FAQ block uses the live Montserrat sizes, weights, colors, and top and bottom spacing", "Panama City and Tallahassee have no FAQ on live or the rebuild"),
    ("Blog", f"{LOCAL}/blog/", "Blog archive had no banner, and post title, excerpt, date, category, and gaps needed to match live", "Blog and pagination use the services-style banner with the heading Tree Care Tips and Advice; post type and gaps match live", "Owner request"),
    ("Sidebars (site-wide)", f"{LOCAL}/blog/", "Sidebar lists needed the live bottom lines and hover style; icons and line height were later changed by request", "Sidebar lists keep the bottom lines and hover color; title and list icons are removed and line height is reduced", "Owner request"),
    ("Reviews", f"{LOCAL}/reviews/", "Reviews hero type, button, link, and story width did not match the live page", "Reviews hero, button, Facebook link, and story width match the live page", "Owner request"),
    ("Contact Us", f"{LOCAL}/contact-us/", "Contact layout width and column styling did not match the live page", "Contact page uses the live full-width two-column layout, heading, divider, and form column", "Owner request"),
    ("Site-wide", f"{LOCAL}/404/", "The rebuild needed a custom not-found page and a sitemap of the published URLs", "Custom 404 page includes a Back to Home button; /sitemap.xml lists 193 URLs", "Owner request"),
    ("Contact Us and estimate popup", f"{LOCAL}/contact-us/", "The original GoHighLevel estimate and contact embeds needed to be restored", "Original estimate popup and contact form embeds are restored and resize on the page", "Forms were checked without submitting"),
    ("Privacy Policy", f"{LOCAL}/privacy-policy/", "Privacy Policy layout did not match the live no-sidebar page", "Privacy Policy uses the live container, left-aligned headings, body type, and spacing", "Wording was kept the same as live"),
    ("Site-wide", f"{LOCAL}/", "Live tracking and review widgets needed to be identified and added without running on the local rebuild", "NiceJob widgets render; Google tag GT-PBGNR4P, Facebook Pixel, and Clarity stay inactive unless the host is tristatetree.com", "Live site has no GTM container; GT-PBGNR4P routes to GA4 G-BKPLV4QC2L"),
]

PHONE = [
    ("Location and service pages", f"{LIVE}/service-areas/destin-fl-tree-service/", "Visible number 850-876-8003 dialed tel:+18504537302 (850-453-7302) on 76 pages", "tel:+18508768003", "Wrong dial target; the number on the page was already 850-876-8003"),
    ("Footer and repeated page links", f"{LIVE}/privacy-policy/", "Phone links used tel:+1850-876-8003 on 171 pages", "tel:+18508768003", "Same displayed number"),
    ("Call Now button (site-wide)", f"{LIVE}/", "Call Now used tel:18508768003", "tel:+18508768003", "Same displayed number"),
    ("Service pages", f"{LIVE}/services/tree-removal/", "Some service-page phone links used tel:+8508768003", "tel:+18508768003", "Found on 11 service pages"),
]

COMPANY = [
    ("Blog posts and location pages", f"{LIVE}/how-do-you-trim-tree/", "Tri-State Tree Services (79 live pages)", "Tri-State Tree Service", "Company name standardized; meaning unchanged"),
    ("5 Signs, Payments, and Tree Protection", f"{LIVE}/5-signs-you-need-emergency-tree-removal/", "Tri State Tree Service, Tri State Tree, and Tri State Tree Services", "Tri-State Tree Service", "Privacy Policy still uses Tri State Tree; see open items"),
]

LAYOUT = [
    ("Site-wide", f"{LIVE}/", "Mobile viewport blocked pinch-zoom (maximum-scale=1.0, user-scalable=0) on all 200 scanned pages", "Visitors can zoom on phones (width=device-width, initial-scale=1)", "Accessibility"),
]

# Open old-site issues. Not counted as corrections because the rebuild still matches live.
OPEN = [
    ("Spelling", "5 Tips for Tree Care", f"{LIVE}/5-tips-for-tree-care-for-different-types-of-florida-trees/", "Many Flordia trees do not do well in lower temperatures", "Many Florida trees do not do well in lower temperatures", "Still the same on the rebuild"),
    ("Grammar", "Emergency and Overnight Tree Services", f"{LIVE}/emergency-and-overnight-tree-services-for-pensacola-fl/", "Storm clean up just one of many reasons you might need an overnight tree service.", "Storm cleanup is just one of many reasons you might need an overnight tree service.", "Also appears in the blog, category, and author excerpts"),
    ("Punctuation", "Emergency and Overnight Tree Services", f"{LIVE}/emergency-and-overnight-tree-services-for-pensacola-fl/", "within a six month period", "within a six-month period", "Compound adjective"),
    ("Grammar", "Emergency Services", f"{LIVE}/services/emergency-services-storm-cleanup/", "accomplished storm clean up and debris removal services", "accomplished storm cleanup and debris removal services", "Same phrase also on two blog posts"),
    ("Grammar", "Does Topping a Tree Kill It?", f"{LIVE}/does-topping-tree-kill-it/", "a storm could force one of it branches into your house", "a storm could force one of its branches into your house", "Grammar"),
    ("Grammar", "Removing Surface Tree Roots", f"{LIVE}/removing-surface-tree-roots/", "prevent tree roots death", "prevent tree root death", "Grammar"),
    ("Grammar", "5 Signs You Need Emergency Tree Removal", f"{LIVE}/5-signs-you-need-emergency-tree-removal/", "Recognizing the need for emergency tree service is not always this obvious.", "The need for emergency tree service is not always obvious.", "Keeps the original meaning"),
    ("Place name", "Why Leaves Fall Off Trees", f"{LIVE}/why-leaves-fall-off-trees/", "certified arborist in Panama, FL", "certified arborist in Panama City, FL", "The linked URL is also wrong"),
    ("Compound adjective", "Tree Fertilization and Trees with Deep Roots", f"{LIVE}/tree-fertilization-essential-guide/", "over the long term / in the long term", "long-term, where the phrase modifies a noun", "Optional; the current noun phrase is understandable"),
    ("Compound adjective", "Emergency Services", f"{LIVE}/services/emergency-services-storm-cleanup/", "hurricane force winds", "hurricane-force winds", "Compound adjective"),
    ("Compound adjective", "Location pages", f"{LIVE}/service-areas/destin-fl-tree-service/", "Award Winning Full-Service Tree Company", "Award-Winning Full-Service Tree Company", "Repeated on the location-page template"),
    ("Compound adjective", "Home, About Us, Why Choose Us", f"{LIVE}/", "Family Owned / Family owned", "Family-owned, when used before a noun", "Homepage H1 currently reads Family Owned Since 1983, matching live"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "help spam detections", "help detect spam", "WordPress default privacy text"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "When visitors leave comments on the site we collect the data...", "When visitors leave comments on the site, we collect the data...", "Missing comma"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "the original transaction has occured", "the original transaction has occurred", "Spelling"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "To be accordance with CANSPAM", "To be in accordance with CAN-SPAM", "Grammar"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "contact information", "Contact Information", "Heading capitalization"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "Tri State Tree", "Tri-State Tree Service", "Company name"),
    ("Privacy Policy", "Privacy Policy", f"{LIVE}/privacy-policy/", "813 N. Old Corry Field Rd., Pensacola, FL 32506 and tristatetree@yahoo.com", "6146 Mobile Hwy, Pensacola, FL 32526 and sales@tristatetree.com", "Address and email do not match the rest of the site"),
    ("Broken link", "6 blog posts", f"{LIVE}/can-you-plant-tree-where-one-was-removed/", "https://tristatetree.com/service-areas/tree-service-panama-fl/ returns 404", "/service-areas/tree-service-panama-city-fl/", "Also on damaged-tree, leaf-scars, tree-transplant-shock, what-tree-does-not-lose-its-leaves-in-the-winter, and why-leaves-fall-off-trees"),
    ("Broken link", "Tree Fertilization", f"{LIVE}/tree-fertilization-essential-guide/", "https://tristatetree.com/press-releases/plant-health-care-specialists-available-in-crestview-fl/ returns 404", "Point the \"plant healthcare specialists\" link to /services/plant-healthcare/ or remove the link", "Confirm the intended destination"),
    ("Malformed link", "Removing Surface Tree Roots", f"{LIVE}/removing-surface-tree-roots/", "https://tristatetree.com/do-tree-roots-die-after-stump-grinding/. includes a trailing period", "https://tristatetree.com/do-tree-roots-die-after-stump-grinding/", "Live currently resolves after dropping the period; the href is still malformed"),
    ("Empty email link", "Destin and Gulf Breeze", f"{LIVE}/service-areas/destin-fl-tree-service/", "An empty link opens mailto:tristatetree@yahoo.com after the sales@ email", "Remove the empty Yahoo mailto link", "Also on /service-areas/gulf-breeze-fl-tree-service/"),
    ("Broken link", "When to Call an Emergency Tree Service", f"{LIVE}/when-to-call-an-emergency-tree-service/", "https://floridastorms.org/evacuate/ returns 404", "Replace with a current Florida storm or evacuation resource, or remove the link", "External"),
    ("Broken link", "Types of Trees and Where You Should Plant Them", f"{LIVE}/types-of-trees-and-where-you-should-plant-them-florida/", "https://fufc.org/tree_facts.php returns 404", "Replace with a current tree-facts source, or remove the link", "External"),
    ("Broken link", "Trees with Deep Roots", f"{LIVE}/trees-deep-roots/", "https://hort.ifas.ufl.edu/woody/tree-roots.shtml redirects to hos.ifas.ufl.edu and returns 404", "Replace with a current IFAS tree-roots page, or remove the link", "External"),
    ("Broken link", "Do Tree Roots Die After Stump Grinding?", f"{LIVE}/do-tree-roots-die-after-stump-grinding/", "https://www.nwf.org/en/Trees-for-Wildlife/About/Trees-101 returns 404", "Replace with a current NWF trees page, or remove the link", "External"),
    ("Broken link", "Where Trees Get Nutrients to Grow", f"{LIVE}/where-trees-get-nutrients-to-grow/", "https://www.srs.fs.usda.gov/pubs/gtr/gtr_srs038/gtr_srs038-jurgensen001.pdf did not resolve during this audit", "Replace with a current USDA PDF URL, or remove the link", "Host name lookup failed on December 29, 2026"),
    ("Phone link", "Blog posts", f"{LIVE}/how-do-you-trim-tree/", "Some post bodies still use tel:8508768003, and one post uses tel: 8508768003", "tel:+18508768003", "Displayed number is already 850-876-8003"),
    ("Style", "5 Tips for Tree Care", f"{LIVE}/5-tips-for-tree-care-for-different-types-of-florida-trees/", "help them to flourish; well maintained", "help them flourish; well-maintained", "Optional wording polish"),
    ("Style", "Many pages", f"{LIVE}/contact-us/", "Click Here is used as link text, including the financing link", "Use descriptive link text, such as See financing options", "Optional accessibility improvement"),
]

LIMITS = [
    ("Old-site wording still on the rebuild", "The spelling, grammar, privacy, and place-name issues listed on the Old Site Issues sheet are still the same as live. They were not rewritten during the visual rebuild.", "Approve the recommended wording and we will apply it."),
    ("Broken and malformed links still on the rebuild", "Six posts still link to /service-areas/tree-service-panama-fl/, the fertilization post still links to a missing press-release URL, Destin and Gulf Breeze still contain an empty Yahoo email link, and the external 404 links listed in this report are unchanged.", "Approve the replacement URLs and we will update them."),
    ("Privacy Policy contact block", "The Privacy Policy still shows 813 N. Old Corry Field Rd., Pensacola, FL 32506 and tristatetree@yahoo.com. The header, footer, and Contact page use 6146 Mobile Hwy, Pensacola, FL 32526 and sales@tristatetree.com.", "Confirm the address and email that should appear on the Privacy Policy."),
    ("Remaining phone link formats", "Header, footer, Call Now, and the corrected location and service links use tel:+18508768003. About 50 blog posts still use tel:8508768003, and /should-you-let-grass-grow-around-trees/ uses tel: 8508768003. All of those links show 850-876-8003.", "Normalize the remaining post links to tel:+18508768003."),
    ("Search engine visibility", "The local rebuild is set to noindex, nofollow, and robots.txt disallows crawling, so it does not compete with the live site.", "Turn indexing back on at launch."),
    ("Tracking on the live domain", "Google tag GT-PBGNR4P, Facebook Pixel 799474114260721, and Clarity sbp47jh2ge stay inactive unless the site is served on tristatetree.com or www.tristatetree.com. There is no public staging URL yet.", "After the site is on the live domain, confirm the tags in the browser Network panel."),
    ("Forms", "The estimate popup and Contact form use the original GoHighLevel embeds. This report did not submit a real form.", "Send one test estimate and one test contact after launch."),
    ("NiceJob", "NiceJob widgets are installed with company ID 6112448484868096. Reviews uses nj-stories and Contact uses nj-badge, matching live.", "No action needed unless the NiceJob account changes."),
    ("Heading check", "The 200 scanned live pages each had exactly one H1. No duplicate-H1 corrections were required.", "No action needed."),
    ("City punctuation", "No missing city-and-state commas were found in the scanned live titles or H1-H3 headings.", "No action needed."),
    ("Public staging URL", "Review is on the local rebuild at http://127.0.0.1:4321/. A public staging address has not been set up in this project.", "Add the public staging URL to this report when it is available."),
]


def all_corrections():
    rows = []
    for page, url, before, after, note in OWNER:
        rows.append((page, url, before, after, "Owner Requests", note))
    for page, url, before, after, note in PHONE:
        rows.append((page, url, before, after, "Phone Links", note))
    for page, url, before, after, note in COMPANY:
        rows.append((page, url, before, after, "Company Name", note))
    for page, url, before, after, note in LAYOUT:
        rows.append((page, url, before, after, "Layout & Accessibility", note))
    return rows


def counts():
    return {
        "Owner Requests": len(OWNER),
        "Links": 0,
        "Phone Links": len(PHONE),
        "Headings": 0,
        "Typos & Grammar": 0,
        "City ST Punctuation": 0,
        "Company Name": len(COMPANY),
        "Content": 0,
        "Layout & Accessibility": len(LAYOUT),
    }


def pdf_html() -> str:
    c = counts()
    total = sum(c.values())
    rows = all_corrections()

    def table(headers, data):
        head = "".join(f"<th>{html.escape(h)}</th>" for h in headers)
        body = []
        for row in data:
            body.append("<tr>" + "".join(f"<td>{html.escape(str(col))}</td>" for col in row) + "</tr>")
        return f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(body)}</tbody></table>"

    cat_rows = "".join(f"<tr><td>{html.escape(k)}</td><td>{v}</td></tr>" for k, v in c.items())
    owner_rows = [(p, a) for p, _u, _b, a, _n in OWNER]
    company_rows = [(p, b, a) for p, _u, b, a, _n in COMPANY]
    phone_rows = [(p, b, a) for p, _u, b, a, _n in PHONE]
    layout_rows = [(p, b, a) for p, _u, b, a, _n in LAYOUT]
    open_rows = [(kind, page, before, after) for kind, page, _u, before, after, _n in OPEN]
    limit_rows = LIMITS

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tri-State Tree Service — Final Corrections Report</title>
<style>
  @page {{ size: letter; margin: 0.62in 0.62in 0.7in; }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: Arial, Helvetica, sans-serif; color: #1d2a22; font-size: 10.5px; line-height: 1.38; margin: 0; }}
  h1 {{ font-size: 18px; margin: 0 0 10px; color: #0b3a1e; }}
  h2 {{ font-size: 13px; margin: 16px 0 6px; color: #008037; }}
  p {{ margin: 0 0 8px; }}
  .meta {{ width: 100%; border-collapse: collapse; margin-bottom: 8px; }}
  .meta td {{ padding: 2px 8px 2px 0; vertical-align: top; }}
  .meta td:first-child {{ width: 110px; font-weight: 700; }}
  table.data, table {{ width: 100%; border-collapse: collapse; margin: 4px 0 8px; }}
  th, td {{ border: 1px solid #d5ddd7; padding: 4px 6px; vertical-align: top; text-align: left; }}
  th {{ background: #eef6f0; color: #0b3a1e; }}
  ul {{ margin: 4px 0 8px 18px; padding: 0; }}
  li {{ margin: 0 0 4px; }}
  .note {{ color: #334; }}
  .small {{ font-size: 10px; }}
</style>
</head>
<body>
  <h1>Tri-State Tree Service — Final Corrections Report</h1>
  <table class="meta">
    <tr><td>Project</td><td>Tri-State Tree Service website rebuild (WordPress/Divi to Astro)</td></tr>
    <tr><td>Live site</td><td>https://tristatetree.com/</td></tr>
    <tr><td>Staging site</td><td>http://127.0.0.1:4321/ (local rebuild; no public staging URL yet)</td></tr>
    <tr><td>Report date</td><td>December 29, 2026</td></tr>
    <tr><td>Total corrections</td><td>{total}</td></tr>
  </table>

  <h2>Corrections by category</h2>
  <table>
    <thead><tr><th>Category</th><th>Count</th></tr></thead>
    <tbody>
      {cat_rows}
      <tr><td><b>Total</b></td><td><b>{total}</b></td></tr>
    </tbody>
  </table>
  <p class="note">Each correction is counted once. Owner requests are included in the total. Categories with no verified live-to-rebuild corrections are listed as 0. Full details (page, URL, before, after) for every counted row, and every old-site issue found, are in the accompanying Excel workbook.</p>

  <h2>Highlights</h2>
  <ul>
    <li>{len(OWNER)} owner requests completed, including the matched sticky header, rounded buttons with hover, service-page galleries and lightbox, service-area maps and city cards, blog banner, reviews and contact layouts, custom 404 page, sitemap, and restored GoHighLevel forms.</li>
    <li>4 groups of phone links now use tel:+18508768003. On 76 pages the visible number 850-876-8003 had dialed 850-453-7302.</li>
    <li>The company name is standardized to Tri-State Tree Service on the rebuilt blog, location, payments, and tree-protection pages. The Privacy Policy still says Tri State Tree.</li>
    <li>Pinch-zoom on phones is turned back on. All 200 scanned live pages had blocked zoom.</li>
    <li>Every scanned live page already had exactly one H1, so no heading-level corrections were required.</li>
    <li>{len(OPEN)} old-site spelling, grammar, content, and link issues were found and are still the same on the rebuild. They are listed below and in the workbook, and they are not counted in the total.</li>
  </ul>

  <h2>Owner requests</h2>
  {table(["Page", "Change"], owner_rows)}

  <h2>Company name, content and phone link fixes</h2>
  {table(["Page", "Before", "After"], company_rows + phone_rows)}

  <h2>Headings</h2>
  <p>No heading corrections were required. Each of the 200 scanned live pages had exactly one H1 heading.</p>

  <h2>Selected typo, grammar and punctuation fixes</h2>
  <p>No typo or grammar rewrites were applied on the rebuild. Page copy was kept the same as live, except for the company-name fixes above. The issues found on the old site are listed here with the recommended correction. They are not counted in the total.</p>
  {table(["Type", "Page", "Before", "Recommended after"], open_rows)}

  <h2>Layout and accessibility</h2>
  {table(["Page", "Before", "After"], layout_rows)}

  <h2>Known limitations and open items</h2>
  <p>These items are not counted as corrections.</p>
  {table(["Item", "Details", "Recommended action"], limit_rows)}

  <h2>Launch notes</h2>
  <p>The Privacy Policy is at /privacy-policy/, the same address as live. The Google tag (GT-PBGNR4P, which routes to GA4 G-BKPLV4QC2L), Facebook Pixel, and Microsoft Clarity are installed and stay inactive on the local rebuild. The live site has no Google Tag Manager container. Before go-live: turn search-engine indexing back on, confirm tracking on tristatetree.com, approve the open wording and link fixes, and send one test of the estimate form and the contact form.</p>
  <p class="small">This report lists the corrections made while rebuilding the Tri-State Tree Service website, and the mistakes found on the old live site. Ordinary rebuild work that simply copied the live site is not counted. Page URLs, SEO titles and descriptions, and images were kept the same as live.</p>
</body>
</html>
"""


def col_letter(n: int) -> str:
    s = ""
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def sheet_xml(rows: list[list[str]], widths: list[int] | None = None) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
        "<sheetData>",
    ]
    for r_idx, row in enumerate(rows, 1):
        lines.append(f'<row r="{r_idx}">')
        for c_idx, value in enumerate(row, 1):
            ref = f"{col_letter(c_idx)}{r_idx}"
            text = escape(str(value))
            lines.append(f'<c r="{ref}" t="inlineStr"><is><t xml:space="preserve">{text}</t></is></c>')
        lines.append("</row>")
    lines.append("</sheetData>")
    if widths:
        lines.append("<cols>")
        for i, w in enumerate(widths, 1):
            lines.append(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>')
        lines.append("</cols>")
    lines.append("</worksheet>")
    return "\n".join(lines)


def write_xlsx(path: Path) -> None:
    corrections = all_corrections()
    c = counts()
    total = sum(c.values())
    sheets = []

    summary = [
        ["Tri-State Tree Service - Final Corrections Report"],
        ["Project", "Tri-State Tree Service website rebuild (WordPress/Divi to Astro)"],
        ["Live site", "https://tristatetree.com/"],
        ["Staging site", "http://127.0.0.1:4321/ (local rebuild; no public staging URL yet)"],
        ["Report date", "December 29, 2026"],
        ["Total corrections", str(total)],
        ["Category", "Count"],
    ]
    for k, v in c.items():
        summary.append([k, str(v)])
    summary.append(["Total", str(total)])
    summary.append(["This report lists the corrections made while rebuilding the Tri-State Tree Service website, and the mistakes found on the old live site. Each counted correction appears once under one category. Owner requests are included in the total. Problems found on the old live site are counted only when they were fixed on the rebuild. Issues that are still the same as live are on Old Site Issues and Known Limitations, and they are not included in the total. Page URLs, SEO titles and descriptions, and images were kept the same as live."])
    summary.append(["Launch notes: The Privacy Policy is at /privacy-policy/. Tracking stays inactive until the site is served on tristatetree.com. Before go-live, turn indexing back on, confirm tracking, approve the open wording and link fixes, and send one form test."])
    sheets.append(("Summary", summary, [28, 120]))

    all_rows = [["#", "Page", "URL", "Before", "After", "Category", "Note"]]
    for i, row in enumerate(corrections, 1):
        all_rows.append([str(i), *row])
    sheets.append(("All Corrections", all_rows, [6, 32, 55, 55, 55, 24, 40]))

    def cat_sheet(name, items, kind):
        rows = [["#", "Page", "URL", "Before", "After", "Note"]]
        for i, item in enumerate(items, 1):
            if kind == "owner":
                page, url, before, after, note = item
            else:
                page, url, before, after, note = item
            rows.append([str(i), page, url, before, after, note])
        sheets.append((name, rows, [6, 32, 55, 55, 55, 40]))

    cat_sheet("Owner Requests", OWNER, "owner")
    sheets.append(("Links", [["#", "Page", "URL", "Before", "After", "Note"], ["", "No counted link corrections", "", "Broken and malformed links found on the live site are still present on the rebuild.", "See Old Site Issues", "Not counted"]], [6, 32, 55, 55, 55, 40]))
    cat_sheet("Phone Links", PHONE, "phone")
    sheets.append(("Headings", [["#", "Page", "URL", "Before", "After", "Note"], ["", "Site-wide", LIVE + "/", "200 scanned live pages each had exactly one H1", "No heading change required", "Not counted"]], [6, 32, 55, 55, 55, 40]))
    sheets.append(("Typos & Grammar", [["#", "Page", "URL", "Before", "After", "Note"], ["", "See Old Site Issues", "", "Live typos and grammar issues were found and left unchanged so the rebuild copy stays the same as live.", "Recommended wording is on Old Site Issues", "Not counted"]], [6, 32, 55, 55, 55, 40]))
    sheets.append(("City ST Punctuation", [["#", "Page", "URL", "Before", "After", "Note"], ["", "Site-wide", LIVE + "/", "No missing city-and-state commas found in scanned titles or headings", "No change required", "Not counted"]], [6, 32, 55, 55, 55, 40]))
    cat_sheet("Company Name", COMPANY, "company")
    sheets.append(("Content", [["#", "Page", "URL", "Before", "After", "Note"], ["", "Privacy Policy", LIVE + "/privacy-policy/", "Outdated address and Yahoo email are still on the Privacy Policy", "See Old Site Issues", "Not counted"]], [6, 36, 55, 55, 55, 40]))
    cat_sheet("Layout & Accessibility", LAYOUT, "layout")

    issue_rows = [["#", "Type", "Page", "Live URL", "Before", "Recommended after", "Status", "Note"]]
    for i, (kind, page, url, before, after, note) in enumerate(OPEN, 1):
        issue_rows.append([str(i), kind, page, url, before, after, "Open", note])
    sheets.append(("Old Site Issues", issue_rows, [6, 20, 36, 55, 55, 55, 12, 40]))

    limit_rows = [["Item", "Details", "Recommended action"]]
    limit_rows.extend([list(x) for x in LIMITS])
    sheets.append(("Known Limitations", limit_rows, [36, 90, 55]))

    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '<Default Extension="xml" ContentType="application/xml"/>',
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
    ]
    workbook_sheets = []
    rels = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
    ]
    for i, (name, _rows, _w) in enumerate(sheets, 1):
        content_types.append(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
        workbook_sheets.append(f'<sheet name="{escape(name)}" sheetId="{i}" r:id="rId{i}"/>')
        rels.append(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>')
    content_types.append("</Types>")
    rels.append("</Relationships>")

    workbook = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets>
{''.join(workbook_sheets)}
</sheets>
</workbook>'''

    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", "\n".join(content_types))
        z.writestr("_rels/.rels", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>''')
        z.writestr("xl/workbook.xml", workbook)
        z.writestr("xl/_rels/workbook.xml.rels", "\n".join(rels))
        for i, (_name, rows, widths) in enumerate(sheets, 1):
            z.writestr(f"xl/worksheets/sheet{i}.xml", sheet_xml(rows, widths))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    html_path = OUT / "Tri-State-Tree-Service-Corrections-Report.html"
    html_path.write_text(pdf_html(), encoding="utf-8")
    write_xlsx(OUT / "Tri-State-Tree-Service-Corrections-Report.xlsx")
    print("wrote", html_path)
    print("corrections", sum(counts().values()))
    print("open issues", len(OPEN))


if __name__ == "__main__":
    main()
