"""Check static, followable internal links, independently of sitemap submission.

This is a local reachability check, not a Google crawl/indexing prediction.
"""
from collections import Counter, deque
from urllib.parse import urljoin, urlsplit, urlunsplit


def audit_discovery(home, sitemap_urls, follow_links):
    pages = set(sitemap_urls)
    if home not in pages:
        raise ValueError("Homepage missing from sitemap")
    depths = {home: 0}
    queue = deque([home])
    while queue:
        source = queue.popleft()
        for href in follow_links.get(source, ()):
            parsed = urlsplit(urljoin(source, href))
            if parsed.scheme not in ("http", "https"):
                continue
            # Ignore query/fragment variations; count only exact canonical pages.
            target = urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", ""))
            if target not in pages or target in depths:
                continue
            depths[target] = depths[source] + 1
            queue.append(target)
    games = sorted(p for p in pages if p.startswith(home+"games/") and p != home+"games/")
    return {
        "sitemap_pages": len(pages),
        "reachable_pages": len(depths),
        "depth_counts": dict(sorted(Counter(depths.values()).items())),
        "unreachable": sorted(pages-depths.keys()),
        "game_pages": len(games),
        "games_within_two_clicks": sum(depths.get(g, 999) <= 2 for g in games),
        "games_beyond_two_clicks": [g for g in games if depths.get(g, 999) > 2],
        "scope": "static HTML followable links only; not search engine indexing",
    }
