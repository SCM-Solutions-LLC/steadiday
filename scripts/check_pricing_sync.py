#!/usr/bin/env python3
"""Fail if the homepage or the on-page assistant drifts from pricing.html.

Covers two kinds of number: the prices, and the free plan's caps - how many
medications, reminders and trusted contacts the free tier allows. It also
covers one kind of sentence: a page description that calls the app free and
names a Premium feature without ever saying Premium.

pricing.html is the source of truth: it carries the full comparison and the
monthly/annual toggle. index.html repeats the headline numbers in a summary
section, the homepage FAQ states them again in prose, and the assistant's
knowledge base in steadiday-assistant.js quotes them a fourth time to answer
"how much does it cost". Four copies means four chances to go stale - five,
counting what the pages tell search engines before <body>: pricing.html's
meta description and the homepage's structured data.

The assistant is the copy most likely to be forgotten: it is one JavaScript
file rather than a visible section of a page, so a price change can ship with
the site looking right and the assistant still quoting last quarter's number
to anyone who asks it. The caps have it worse still - three separate answers
state them, so raising the free medication limit means editing three strings
nobody can see from the page.

This is not hypothetical. The page deleted in #33 still advertised a
"Community Phase" in which every feature was free, and listed three features
as included that had since moved to Premium. It had been wrong for a long time
because nothing checked it.

Exits non-zero on a mismatch.
"""

from html import unescape
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANONICAL = ROOT / "pricing.html"
SUMMARY = ROOT / "index.html"
ASSISTANT = ROOT / "steadiday-assistant.js"
GENERATOR = ROOT / "scripts" / "generate_blog.py"

PRICE_RE = re.compile(r"\$\d[\d,]*(?:\.\d{2})?")
# The headline figure on a plan card, and the one the monthly/annual toggle
# swaps in. Narrower than PRICE_RE on purpose: a price quoted in prose
# somewhere on pricing.html is not a price we charge for a plan.
PLAN_PRICE_RE = re.compile(r'<span class="amount">(\$[\d,]+(?:\.\d{2})?)</span>')
# Structured data states prices as bare numbers ("price": "3.99"), so
# PRICE_RE alone never sees them. Quotes optional: a number is valid JSON-LD.
JSONLD_PRICE_RE = re.compile(r'"price"\s*:\s*"?(\d[\d,]*(?:\.\d{2})?)"?')

# The free plan's numeric caps. Prices are not the only figure the assistant
# repeats: it also tells people how many medications, reminders and contacts
# the free plan allows, and those numbers live on the Free card too.
#
# Each noun pattern has to match both the card ("Medication Reminders (up to
# 5)") and the assistant's prose ("up to 5 medications"), which is why the
# "reminder" half is optional. Keep this list short and literal; it is the
# brittle part of this script, and a concept nobody states as a bare number
# does not belong here.
FREE_CAPS = [
    ("medications", r"medication(?:\s+reminder)?s?"),
    # "7 task reminders" on the card and in two answers, but a third says
    # "5 medications and 7 reminders". The lookbehind is what lets the bare
    # form count without "Medication Reminders (up to 5)" reading as the task
    # cap.
    ("task reminders", r"(?<!medication )(?:task\s+)?reminders?"),
    ("trusted contacts", r"trusted\s+contacts?"),
]

# Counts appear as digits on the card and sometimes as words in prose: the
# assistant says "one trusted contact" in one answer and "1 trusted contact"
# in another, and both are good copy.
WORD_NUMBERS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}
COUNT = r"(\d+|" + "|".join(WORD_NUMBERS) + r")"

# Features that sit on the Premium card and not the Free one, each as the
# wording the page descriptions use for it. The homepage's structured data
# once read "Free all-in-one wellness and safety app ... Apple Health
# integration, food and water tracking, mind games, magnifier, Find My Car,
# and calendar sync", and no price or cap in it was wrong, so the checks
# above passed it.
#
# Each pattern must match a bullet on the Premium card and none on the Free
# card; main() fails loudly otherwise, so a feature that moves to Free cannot
# go on failing good copy. Same rule as FREE_CAPS: short and literal.
PREMIUM_ONLY = [
    ("Share Activity", r"share\s+activity|family\s+link|caregiver\s+(?:sharing|page)"),
    ("Apple Health", r"apple\s+health|health\s+tracking"),
    ("Steady Moves", r"steady\s+moves|balance\s+exercises?"),
    ("food and water tracking", r"food\s+(?:and|&)\s+water"),
    ("calendar sync", r"calendar\s+(?:sync|(?:and|&)\s+reminders?\s+sync)"),
    ("Mind Breaks", r"mind\s+(?:breaks|games)|brain\s+games"),
    ("helpful tools", r"helpful\s+tools|magnifier|flashlight|find\s+my\s+car"),
]
FREE_RE = re.compile(r"\bfree\b", re.I)
# Any of these means the description admits a paid tier exists. Deliberately
# loose: the check is only after descriptions that never mention one, and
# "a subscription adds Apple Health" is good copy even without the word.
PAID_RE = re.compile(r"\bpremium\b|\bsubscri|\bupgrad", re.I)


def section(html, start_marker, end_marker):
    try:
        s = html.index(start_marker)
    except ValueError:
        return None
    e = html.index(end_marker, s) if end_marker in html[s:] else len(html)
    return html[s:e]


def prices_in(text):
    return set(PRICE_RE.findall(text or ""))


def head_copy(html):
    """What a page says about itself before <body>: meta tags and JSON-LD.

    Search results, link previews and crawlers read this and visitors never
    do, so nobody notices when it goes stale. <style> and ordinary <script>
    are dropped; JSON-LD is kept, with each bare "price" rewritten as "$3.99"
    so the same price checks apply to it.
    """
    end = html.find("<body")
    head = html[:end] if end != -1 else ""
    head = re.sub(r"<style\b.*?</style>", " ", head, flags=re.S)
    head = re.sub(r"<script\b(?![^>]*application/ld\+json)[^>]*>.*?</script>",
                  " ", head, flags=re.S)
    return JSONLD_PRICE_RE.sub(lambda m: '"price": "$%s"' % m.group(1), head)


def card_features(canonical_body, tier_name):
    """One plan card's feature list, one line of plain text per bullet.

    Scoped to a single card on purpose: "Unlimited Medications" sits on the
    Premium card, and a cap check that read the whole page would compare the
    free limits against it.
    """
    tier = re.search(r'<div class="card-tier">\s*%s\s*</div>' % re.escape(tier_name),
                     canonical_body)
    if not tier:
        return []
    features = section(canonical_body[tier.end():], '<ul class="card-features"', "</ul>")
    if features is None:
        return []
    return [unescape(re.sub(r"<[^>]+>", " ", li)) for li in
            re.findall(r"<li>(.*?)</li>", features, re.S)]


def head_descriptions(head):
    """Every description a page gives of itself in head_copy() output: meta
    description, og:description, twitter:description and each JSON-LD
    "description". FAQ answers are left out: "a free account is needed for
    Share Activity" is true, and an answer is not where a search result gets
    its one-line summary of the app.
    """
    found = [unescape(c) for c in re.findall(
        r'<meta\b[^>]*?(?:name|property)="[^"]*description"[^>]*?content="([^"]*)"',
        head)]
    found += re.findall(r'"description"\s*:\s*"((?:[^"\\]|\\.)*)"', head)
    return found


def caps_in(texts, noun_re):
    """Every count stated against a noun across these texts.

    Two shapes, both taken from the copy as written: a count immediately
    before the noun ("5 medications", "1 Trusted Contact"), and the
    parenthetical the cards use ("Medication Reminders (up to 5)").

    The count has to sit flush against the noun. Allowing words in between
    would let "5 medications and 7 task reminders" read 5 as the task cap,
    and a check that reports a wrong number is worse than one that reports
    none - the loud failures below cover the case where the copy moves out
    of reach of both shapes.
    """
    before = re.compile(COUNT + r"\s+" + noun_re + r"\b", re.I)
    after = re.compile(noun_re + r"\s*\(\s*up to\s*" + COUNT + r"\s*\)", re.I)
    found = set()
    for text in texts:
        for pattern in (before, after):
            for raw in pattern.findall(text or ""):
                found.add(int(raw) if raw.isdigit() else WORD_NUMBERS[raw.lower()])
    return found


def kb_entries(js):
    """Pull the KB array out of steadiday-assistant.js.

    Regex rather than a JS parser: the array is hand-written with one entry per
    brace at a fixed indent, and the alternative is a Node dependency for CI to
    read three fields. If the file is ever restructured this returns nothing
    and main() fails loudly, which is the point - a drift check that quietly
    matches zero entries is worse than no check.
    """
    try:
        start = js.index("var KB = [")
        end = js.index("\n    ];", start)
    except ValueError:
        return []
    block = js[start:end]
    entries = []
    for body in re.findall(r"^        \{(.*?)^        \}", block, re.S | re.M):
        entries.append({
            "q": field(body, "q"),
            "a": field(body, "a"),
            "link": field(body, "link"),
        })
    return entries


def field(entry_body, name):
    m = re.search(r"\b%s:\s*'((?:[^'\\]|\\.)*)'" % name, entry_body)
    return m.group(1) if m else ""


# While the App Store version has no paid plan, pricing.html carries one card,
# Free, and nothing on the site may sell a plan or a feature people cannot
# download. Adding the Premium card back to pricing.html switches this off and
# the full price, cap and Premium-only checks back on.
UNRELEASED_RE = re.compile(
    r"steadiday(?:'s|&rsquo;s|\u2019s)?\s+premium|premium\s+(?:adds|removes|plan\b)|"
    r"always-on\s+(?:protection|fall)|share\s+activity|steady\s+moves|simple\s+mode|"
    r"\$(?:3\.99|29\.99|99\.99)", re.I)


# 1.2.19 is not confirmed to deliver its automatic text after a fall, so the
# site must not promise one. 1.4.0 does; this goes when that version ships.
FALL_TEXT_RE = re.compile(
    r"tries to text|(?:automatically|automatic(?:ally)?)\s+(?:text|alert)s?\b|"
    r"alert texts?\b|fall alert goes out|screenshot-07-fall-detection", re.I)


def check_free_only():
    problems = []
    pages = [CANONICAL, SUMMARY, ROOT / "fall-detection.html", GENERATOR]
    pages += sorted((ROOT / "blog").glob("*.html"))
    for path in pages:
        text = path.read_text(encoding="utf-8")
        if path == GENERATOR:
            text = "\n".join(l for l in text.splitlines()
                             if not l.lstrip().startswith("#"))
        hits = {m.group(0) for m in UNRELEASED_RE.finditer(text)}
        # Blog posts use these words about other products, so only check ours.
        if path.parent != ROOT / "blog" or "steadiday" in path.name:
            hits |= {m.group(0) for m in FALL_TEXT_RE.finditer(text)}
        for hit in sorted(hits):
            problems.append(f'{path.relative_to(ROOT)} mentions "{hit}"')
    entries = kb_entries(ASSISTANT.read_text(encoding="utf-8"))
    if not entries:
        problems.append(f"no knowledge base entries found in {ASSISTANT.name}")
    for entry in entries:
        answer = entry["q"] + " " + entry["a"]
        for hit in UNRELEASED_RE.findall(answer) + FALL_TEXT_RE.findall(answer):
            problems.append(f'the assistant answer "{entry["q"]}" mentions "{hit}"')
    if problems:
        print("FAILED: pricing.html offers no paid plan, but the site still sells one\n"
              "or describes a feature that is not in the App Store version:")
        for p in problems:
            print("  - " + p)
        return 1
    print(f"PASSED: free-only site; {len(pages)} files and {len(entries)} assistant answers checked")
    return 0


def main():
    if not CANONICAL.exists() or not SUMMARY.exists():
        print("FAILED: pricing.html or index.html missing")
        return 1

    canonical_html = CANONICAL.read_text(encoding="utf-8")
    summary_html = SUMMARY.read_text(encoding="utf-8")

    # Only look at rendered content, not <style>/<script>.
    canonical_body = canonical_html[canonical_html.index("<body"):]
    canonical_prices = prices_in(canonical_body)

    summary = section(summary_html, '<section class="pricing-summary"', "</section>")
    if summary is None:
        print("FAILED: index.html has no .pricing-summary section.\n"
              "  Either restore it or delete this check.")
        return 1

    if re.findall(r'<div class="card-tier">([^<]+)', canonical_body) == ["Free"]:
        return check_free_only()

    problems = []

    summary_prices = prices_in(summary)
    if not summary_prices:
        problems.append("the homepage pricing summary quotes no prices at all")

    unknown = summary_prices - canonical_prices
    if unknown:
        problems.append(
            "price(s) on the homepage that do not appear in pricing.html: "
            + ", ".join(sorted(unknown))
        )

    # The FAQ answer states the same numbers in prose.
    faq = section(summary_html, '<section class="faq-section"', "</section>")
    faq_prices = prices_in(faq)
    faq_unknown = faq_prices - canonical_prices
    if faq_unknown:
        problems.append(
            "price(s) in the homepage FAQ that do not appear in pricing.html: "
            + ", ".join(sorted(faq_unknown))
        )

    # Tier names must line up both ways.
    canonical_tiers = {t.strip().lower() for t in
                       re.findall(r'<div class="card-tier">([^<]+)', canonical_body)}
    summary_tiers = {t.strip().lower() for t in
                     re.findall(r'<div class="plan-tier">([^<]+)', summary)}
    if canonical_tiers and summary_tiers and canonical_tiers != summary_tiers:
        problems.append(
            f"tier names differ - pricing.html has {sorted(canonical_tiers)}, "
            f"homepage has {sorted(summary_tiers)}"
        )

    # The summary must link through rather than trying to be the full page.
    if 'href="pricing.html"' not in summary:
        problems.append("the homepage pricing summary does not link to pricing.html")

    # ---- What the pages say before <body> ----
    # pricing.html's meta description quotes the Premium prices, and the
    # homepage's structured data lists every plan's price and the free caps.
    # Search engines show these; nobody browsing the site ever sees them.
    head_copies = [("pricing.html <head>", head_copy(canonical_html)),
                   ("index.html <head>", head_copy(summary_html))]
    head_prices = set()
    for label, text in head_copies:
        found = prices_in(text)
        head_prices |= found
        unknown = found - canonical_prices
        if unknown:
            problems.append(
                f"price(s) in the {label} (meta tags or structured data) that "
                "do not appear in pricing.html: " + ", ".join(sorted(unknown))
            )
        # Same loud-failure rule as kb_entries(): structured data offering a
        # plan with no price this script can read means the check went blind.
        if '"offers"' in text and '"price": "$' not in text:
            problems.append(
                f"the {label} has structured-data offers but no price this\n"
                "  check can read. Fix JSONLD_PRICE_RE so it keeps watching them."
            )

    # ---- The assistant's knowledge base ----
    kb_prices = set()
    entries = []
    if not ASSISTANT.exists():
        problems.append(f"{ASSISTANT.name} is missing.\n"
                        "  Either restore it or delete the assistant half of this check.")
    else:
        entries = kb_entries(ASSISTANT.read_text(encoding="utf-8"))
        if not entries:
            problems.append(
                f"no knowledge base entries found in {ASSISTANT.name}.\n"
                "  The KB array moved or changed shape; fix kb_entries() so this\n"
                "  check keeps watching the assistant's prices and caps."
            )
        for entry in entries:
            entry_prices = prices_in(entry["a"])
            if not entry_prices:
                continue
            kb_prices |= entry_prices

            unknown = entry_prices - canonical_prices
            if unknown:
                problems.append(
                    f'the assistant answer "{entry["q"]}" quotes '
                    + ", ".join(sorted(unknown))
                    + ", which does not appear in pricing.html"
                )

            # An answer that states a price owes the reader the full comparison,
            # same rule the homepage summary follows.
            if not entry["link"].startswith("pricing.html"):
                problems.append(
                    f'the assistant answer "{entry["q"]}" quotes a price but links '
                    f'to {entry["link"] or "nothing"} instead of pricing.html'
                )

        # Every price we actually charge has to survive the trip into the
        # assistant. $0 is excluded: the free tier is a card reading "$0" on
        # pricing.html and the words "free forever" in the assistant, and
        # demanding a literal "$0" there would be demanding worse copy.
        chargeable = set(PLAN_PRICE_RE.findall(canonical_body)) - {"$0"}
        if not chargeable:
            problems.append(
                "no plan prices found in pricing.html.\n"
                "  The pricing cards changed shape; fix PLAN_PRICE_RE so this check\n"
                "  keeps noticing prices the assistant has not caught up with."
            )
        forgotten = chargeable - kb_prices
        if forgotten and entries:
            problems.append(
                "price(s) charged on pricing.html that the assistant never mentions: "
                + ", ".join(sorted(forgotten))
                + "\n  Update the KB answers in steadiday-assistant.js to match."
            )

    # ---- The free plan's caps ----
    # Prices are not the only figure the assistant repeats. It also tells
    # people how many medications, reminders and contacts the free plan
    # allows, in three different answers, and those numbers come off the
    # same Free card.
    free_features = card_features(canonical_body, "Free")
    if not free_features:
        problems.append(
            "no Free plan feature list found in pricing.html.\n"
            "  The pricing cards changed shape; fix card_features() so this\n"
            "  check keeps watching the free plan's caps."
        )
    caps_found = []
    answers_stating_a_cap = 0
    for name, noun in FREE_CAPS:
        canonical_caps = caps_in(free_features, noun)
        if len(canonical_caps) != 1:
            if free_features:
                problems.append(
                    f"the Free card gives {len(canonical_caps)} cap(s) for {name}"
                    + (f" ({', '.join(str(n) for n in sorted(canonical_caps))})"
                       if canonical_caps else "")
                    + "; it needs exactly one.\n"
                    "  Fix the card or the FREE_CAPS entry in this script - a cap\n"
                    "  this check cannot pin down is a cap it cannot defend."
                )
            continue
        cap = canonical_caps.pop()
        caps_found.append(f"{name} {cap}")

        for entry in entries:
            said = caps_in([entry["a"]], noun)
            if not said:
                continue
            answers_stating_a_cap += 1
            wrong = said - {cap}
            if wrong:
                problems.append(
                    f'the assistant answer "{entry["q"]}" caps {name} at '
                    + ", ".join(str(n) for n in sorted(wrong))
                    + f"; the Free card says {cap}"
                )

        for label, text in head_copies:
            wrong = caps_in([text], noun) - {cap}
            if wrong:
                problems.append(
                    f"the {label} caps {name} at "
                    + ", ".join(str(n) for n in sorted(wrong))
                    + f"; the Free card says {cap}"
                )

    # What is checked above is the contradiction: no answer may state a cap that
    # disagrees with the Free card. There used to be a second half requiring
    # every cap to still be stated somewhere in the KB, and it cried wolf -
    # rewording an answer to "a single trusted contact" is good copy, and
    # failing CI over it taught the wrong lesson about the check.
    #
    # The contradiction half only defends anything while these patterns still
    # reach the copy, so one coarse tripwire stays: fail if they reach none of
    # it at all. A single reworded answer is not worth a failure; a KB that has
    # stopped stating the free limits in any form this script can read is.
    if entries and caps_found and not answers_stating_a_cap:
        problems.append(
            "no assistant answer states any of the free plan's caps ("
            + ", ".join(caps_found) + ").\n"
            "  Either the answers dropped the numbers or every one of them was\n"
            "  reworded out of reach of FREE_CAPS in this script, which leaves\n"
            "  the cap check defending nothing. Widen the patterns there if the\n"
            "  new wording is the wording you want."
        )

    # ---- Premium features described as free ----
    # A description that calls the app free and lists Apple Health alongside
    # SOS tells a search result that Apple Health is free. The rule is narrow
    # on purpose: it fires only when the description never mentions a paid
    # tier at all. One that says "free SOS ... plus premium health tracking"
    # passes, even though a mis-sorted list in it would too; telling which
    # half of a sentence a feature belongs to is not a job for a regex.
    premium_features = card_features(canonical_body, "Premium")
    if not premium_features:
        problems.append(
            "no Premium plan feature list found in pricing.html.\n"
            "  The pricing cards changed shape; fix card_features() so this\n"
            "  check keeps watching for Premium features described as free."
        )
    premium_only = []
    for name, pattern in PREMIUM_ONLY:
        feature_re = re.compile(pattern, re.I)
        on_premium = any(feature_re.search(f) for f in premium_features)
        on_free = any(feature_re.search(f) for f in free_features)
        if premium_features and (on_free or not on_premium):
            problems.append(
                f'PREMIUM_ONLY lists {name}, but pricing.html '
                + ("puts it on the Free card" if on_free else
                   "has no Premium card bullet it matches")
                + ".\n  Update PREMIUM_ONLY in this script so the check stops"
                " defending the old plan."
            )
            continue
        premium_only.append((name, feature_re))

    descriptions_checked = 0
    for label, text in head_copies:
        descriptions = head_descriptions(text)
        if not descriptions:
            problems.append(
                f"no meta or structured-data description found in the {label}.\n"
                "  Fix head_descriptions() so this check keeps reading them."
            )
        descriptions_checked += len(descriptions)
        for desc in descriptions:
            if not FREE_RE.search(desc) or PAID_RE.search(desc):
                continue
            named = [name for name, feature_re in premium_only if feature_re.search(desc)]
            if named:
                problems.append(
                    f'a description in the {label} calls the app free and names '
                    f'Premium features ({", ".join(named)}) without saying they '
                    f'are Premium:\n    "{desc[:120]}..."'
                )

    print(f"pricing.html prices : {', '.join(sorted(canonical_prices)) or '(none)'}")
    print(f"homepage summary    : {', '.join(sorted(summary_prices)) or '(none)'}")
    print(f"homepage FAQ        : {', '.join(sorted(faq_prices)) or '(none)'}")
    print(f"assistant KB        : {', '.join(sorted(kb_prices)) or '(none)'}")
    print(f"page <head> copies  : {', '.join(sorted(head_prices)) or '(none)'}")
    print(f"head descriptions   : {descriptions_checked} checked for Premium features"
          f" described as free ({len(premium_only)} feature(s) watched)")
    print(f"free plan caps      : {', '.join(caps_found) or '(none)'}"
          f" (stated in {answers_stating_a_cap} assistant answer(s))")

    if problems:
        print("\nFAILED:")
        for p in problems:
            print(f"  - {p}")
        print("\npricing.html is the source of truth; update the homepage, the\n"
              "assistant knowledge base and the page <head> copies to match.")
        return 1

    print("\nPASSED: homepage and assistant pricing and caps are consistent with\n"
          "pricing.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
