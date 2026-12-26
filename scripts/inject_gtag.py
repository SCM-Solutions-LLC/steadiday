#!/usr/bin/env python3
"""
Inject Google Ads gtag + App Store conversion tracking into all HTML files.

What it does:
1. Finds every .html file in the repo
2. Injects the gtag.js base snippet after <head> (if not already present)
3. Injects an App Store click conversion tracker before </body> (if not already present)
4. Replaces any old conversion labels with the current one
5. Adds the GA4 config call next to the Ads config call (if not already present)

Safe to run multiple times - skips files that already have the tags.
"""

import os
import sys
import re

# --- Configuration ---

GTAG_ID = "AW-17929124014"

# GA4 web stream of property 519208517. One gtag.js load serves both IDs, so
# pages only need a second config call. Without it a page sends nothing to GA4.
GA4_ID = "G-LF8H890XTV"
ADS_CONFIG_RE = re.compile(r"gtag\(\s*'config'\s*,\s*'" + GTAG_ID + r"'\s*\)\s*;")

# The "App Store Click" conversion action in Google Ads (Primary, Outbound
# clicks). generate_blog.py sends to the same label.
CONVERSION_LABEL = "AW-17929124014/gDbcCLbkio4cEK7xouVC"

# Old labels to find and replace in already-injected files: the original
# placeholder, and the "Purchase" action's label, which non-blog pages used
# by mistake (a Secondary action, so those clicks never reached campaign goals)
OLD_LABELS = [
    "AW-17929124014/REPLACE_WITH_YOUR_CONVERSION_LABEL",
    "AW-17929124014/gtKACKzG_Y8cEK7xouVC",
]

GTAG_SNIPPET = f'''<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GTAG_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GTAG_ID}');
  gtag('config', '{GA4_ID}');
</script>'''

CONVERSION_SNIPPET = f'''<!-- Google Ads: App Store click conversion tracking -->
<script>
  document.addEventListener('DOMContentLoaded', function() {{
    // Track clicks on all App Store links as conversions
    var links = document.querySelectorAll('a[href*="apps.apple.com"]');
    for (var i = 0; i < links.length; i++) {{
      links[i].addEventListener('click', function() {{
        if (typeof gtag === 'function') {{
          gtag('event', 'conversion', {{
            'send_to': '{CONVERSION_LABEL}',
            'event_callback': function() {{
              // Allow the link to proceed after tracking
            }}
          }});
        }}
      }});
    }}
  }});
</script>'''

# --- Markers to detect existing injections ---

GTAG_MARKER = f"googletagmanager.com/gtag/js?id={GTAG_ID}"
# Blog posts carry generate_blog.py's own listener under the second marker;
# adding ours as well would fire the conversion twice per click
CONVERSION_MARKERS = ("App Store click conversion tracking", "GTAG_CONVERSION_INJECTED")

# Pages carrying this marker get no Google tags: links to them hold sign-in
# tokens, which gtag would send to Google as part of the page URL.
NO_ANALYTICS_MARKER = "<!-- no-analytics"

# --- File discovery ---

SKIP_DIRS = {'.git', 'node_modules', '.github', '__pycache__'}


def find_html_files(root_dir):
    """Find all .html files, skipping irrelevant directories."""
    html_files = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f.endswith('.html'):
                html_files.append(os.path.join(dirpath, f))
    return html_files


def inject_into_file(filepath):
    """Inject gtag and conversion snippets into a single HTML file."""
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    if NO_ANALYTICS_MARKER in content:
        return False

    modified = False

    # 1. Inject gtag after <head>
    if GTAG_MARKER not in content:
        # Try <head> with attributes first, then plain <head>
        for tag in ['<head>', '<HEAD>']:
            if tag in content:
                content = content.replace(tag, tag + '\n' + GTAG_SNIPPET, 1)
                modified = True
                break
        else:
            # Try regex-style match for <head ...>
            head_match = re.search(r'<head[^>]*>', content, re.IGNORECASE)
            if head_match:
                insert_pos = head_match.end()
                content = content[:insert_pos] + '\n' + GTAG_SNIPPET + content[insert_pos:]
                modified = True

    # 1b. Add the GA4 config call after the Ads one
    if GA4_ID not in content:
        content, n = ADS_CONFIG_RE.subn(
            lambda m: m.group(0) + f"gtag('config','{GA4_ID}');", content, count=1)
        if n:
            modified = True
        else:
            print(f"  WARNING: no Ads config call to attach GA4 to: {filepath}")

    # 2. Replace old conversion labels if present
    for old_label in OLD_LABELS:
        if old_label in content:
            content = content.replace(old_label, CONVERSION_LABEL)
            modified = True

    # 3. Inject conversion tracking before </body>
    if not any(marker in content for marker in CONVERSION_MARKERS):
        for tag in ['</body>', '</BODY>']:
            if tag in content:
                content = content.replace(tag, CONVERSION_SNIPPET + '\n' + tag, 1)
                modified = True
                break

    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    html_files = find_html_files(root)

    if not html_files:
        print(f"No .html files found in {os.path.abspath(root)}")
        return

    injected = 0
    skipped = 0

    for filepath in html_files:
        rel = os.path.relpath(filepath, root)
        if inject_into_file(filepath):
            print(f"  Injected: {rel}")
            injected += 1
        else:
            print(f"  Skipped (already has tags, or opted out): {rel}")
            skipped += 1

    print(f"\nDone! {injected} files updated, {skipped} already had tags.")


if __name__ == '__main__':
    main()
