#!/usr/bin/env python3
"""Free, read-only, site-scoped official GA4 + GSC measurement.

No private identifiers, no service account keys, no analytics events sent.
Missing credentials, unavailable dimensions and absent rows are NEVER zeroes.
"""
import datetime as dt
import json
import os
import re
from pathlib import Path
import time
import xml.etree.ElementTree as ET
from urllib.request import Request, urlopen
from urllib.parse import quote
from zoneinfo import ZoneInfo

SITE = "https://choice-kurashi.com/kyo-bodo-jp/"
# The new address is one Search Console domain property shared with other
# sites, so every query below carries SITE_FILTER.
GSC_PROPERTY = "sc-domain:choice-kurashi.com"
SITE_FILTER = {"dimensionFilterGroups": [{"groupType": "and", "filters": [{
    "dimension": "page", "operator": "includingRegex",
    "expression": r"^https://choice-kurashi\.com/kyo-bodo-jp/"}]}]}
# Before 2026-12-22 the site was here. GA4 kept one property for both hosts;
# Search Console keeps the former address separately, for comparison only.
FORMER_SITE = "https://stusaurus.github.io/kyo-bodo-jp/"
HOSTS = ("choice-kurashi.com", "stusaurus.github.io")
HOST_FILTER = {"filter": {"fieldName": "hostName", "inListFilter": {
    "values": list(HOSTS), "caseSensitive": True}}}
GA4_PROPERTY = "556462193"
CAMPAIGN = "gift_guide_20261119"
CAMPAIGN_LAUNCH = dt.date(2026, 11, 20)
NOTE_CAMPAIGNS = {
    "two_player_trial_20261118": dt.date(2026, 11, 18),
    CAMPAIGN: CAMPAIGN_LAUNCH,
    "preschool_gift_20261127": dt.date(2026, 11, 27),
}
EVENTS = ("note_campaign_landing", "game_detail_click",
          "affiliate_click", "rakuten_search_click")
PAGES = ("", "scenes/two-player/", "scenes/couple/",
         "scenes/children/", "guides/gift-board-games/")
SCOPES = ("https://www.googleapis.com/auth/analytics.readonly",
          "https://www.googleapis.com/auth/webmasters.readonly")
AUDIT_DIR = Path("audit-results/free-google")
GSC_API = "https://www.googleapis.com/webmasters/v3"
INSPECTION_API = "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"
GA_API = "https://analyticsdata.googleapis.com/v1beta"


def report_dates(today, campaign_launch=CAMPAIGN_LAUNCH):
    """Use only completed and lagged days; the publication day is never guessed."""
    gsc_end = today - dt.timedelta(days=3)
    gsc_start = gsc_end - dt.timedelta(days=27)
    ga_end = today - dt.timedelta(days=2)
    ga_start = max(campaign_launch, ga_end - dt.timedelta(days=6))
    return {"gsc": (gsc_start, gsc_end),
            "ga4": (ga_start, ga_end) if ga_start <= ga_end else None}


def unavailable(source, reason, status="UNAVAILABLE"):
    return {"source": source, "status": status, "reason": reason,
            "metrics": None, "missing_is_zero": False}


def metrics(row):
    if not isinstance(row, dict):
        return None
    try:
        clicks = int(row["clicks"])
        impressions = int(row["impressions"])
        ctr = float(row["ctr"])
        position = float(row["position"])
        if clicks < 0 or impressions < 0 or not 0 <= ctr <= 1 or position < 0:
            return None
        return {"clicks": clicks, "impressions": impressions,
                "ctr": round(ctr, 5), "average_position": round(position, 2)}
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def parse_gsc(site_payload, page_payload, window):
    """No row is unknown, never an implied zero; top rows can be incomplete."""
    site_rows = site_payload.get("rows", [])
    page_rows = page_payload.get("rows", [])
    if not isinstance(site_rows, list) or not isinstance(page_rows, list):
        return unavailable("GSC", "MALFORMED_RESPONSE")
    if len(site_rows) > 1:
        return unavailable("GSC", "UNEXPECTED_AGGREGATION")
    top_pages = {}
    for row in page_rows:
        keys = row.get("keys", [])
        if isinstance(keys, list) and len(keys) == 1:
            url = keys[0]
            if isinstance(url, str) and url.startswith(SITE):
                top_pages[url] = metrics(row)
    return {"source": "GSC Search Analytics API", "status": (
                "OBSERVED_ROWS" if site_rows else "NO_OBSERVED_ROWS"),
            "site": SITE, "site_property": GSC_PROPERTY, "window": [d.isoformat() for d in window],
            "site_metrics": metrics(site_rows[0]) if site_rows else None,
            "pages": {p: top_pages.get(SITE + p) for p in PAGES},
            "page_rows_returned": len(page_rows),
            "page_coverage": ("TOP_ROWS_POSSIBLY_TRUNCATED"
                              if len(page_rows) >= 25000 else "TOP_ROWS_NONEXHAUSTIVE"),
            "notes": ["Missing page rows are unknown, not zero.",
                      "GSC reports Google Search, not note referrals or Rakuten sales.",
                      "Three-day final-data lag; newly published pages may not be covered."]}



def parse_gsc_queries(payload, window):
    """Report disclosed query rows only; GSC anonymization is not zero demand."""
    rows = payload.get("rows", [])
    if not isinstance(rows, list):
        return {"status": "UNAVAILABLE", "reason": "MALFORMED_QUERY_ROWS",
                "rows": None}
    selected = []
    for item in rows:
        keys = item.get("keys", [])
        if not isinstance(keys, list) or len(keys) != 2:
            return {"status": "UNAVAILABLE", "reason": "MALFORMED_QUERY_KEYS",
                    "rows": None}
        page, query = keys
        if not isinstance(page, str) or not isinstance(query, str):
            return {"status": "UNAVAILABLE", "reason": "MALFORMED_QUERY_KEYS",
                    "rows": None}
        if page not in (SITE + "scenes/children/", SITE + "scenes/two-player/"):
            continue
        value = metrics(item)
        if value is None:
            return {"status": "UNAVAILABLE", "reason": "MALFORMED_QUERY_METRICS",
                    "rows": None}
        selected.append({"page": page[len(SITE):], "query": query,
                         **value})
    return {"status": "OBSERVED_ROWS" if selected else "NO_OBSERVED_ROWS",
            "rows": selected[:30],
            "returned_rows": len(rows),
            "window": [d.isoformat() for d in window],
            "notes": ["GSC may anonymize low-volume queries.",
                      "No disclosed query row does not mean zero searches.",
                      "Only two site-owned search landing pages are included."]}


def ga4_quality(response):
    meta = response.get("metadata") or {}
    if meta.get("subjectToThresholding") or meta.get("dataLossFromOtherRow"):
        return "THRESHOLDED_OR_OTHER_ROW"
    rows = response.get("rows", [])
    if not isinstance(rows, list):
        return "MALFORMED_ROWS"
    if int(response.get("rowCount", len(rows))) > len(rows):
        return "TRUNCATED_ROWS"
    return None


def parse_ga4(events_response, visits_response, operator_registered, window, campaign=CAMPAIGN):
    if campaign not in NOTE_CAMPAIGNS:
        return unavailable("GA4", "UNKNOWN_CAMPAIGN", "DATA_LIMITED")
    for response in (events_response, visits_response):
        reason = ga4_quality(response)
        if reason:
            return unavailable("GA4 Data API", reason, "QUALITY_RESTRICTED")
    names = ["date", "eventName", "sessionManualCampaignName",
             "sessionManualSourceMedium", "pagePath"]
    if operator_registered:
        names.append("customEvent:operator_test")
    summary = {}
    for name in EVENTS:
        summary[name] = {"raw_event_count": None, "known_operator_tests": None,
                         "possibly_non_test_events": None, "unknown_operator_events": None}
    for row in events_response.get("rows", []):
        try:
            vals = [v["value"] for v in row["dimensionValues"]]
            raw = dict(zip(names, vals))
            count = int(row["metricValues"][0]["value"])
            if (len(vals) != len(names) or count < 0 or
                raw["eventName"] not in EVENTS or
                raw["sessionManualCampaignName"] != campaign or
                raw["sessionManualSourceMedium"].strip().lower() != "note / referral" or
                not raw["pagePath"].startswith("/kyo-bodo-jp/")):
                return unavailable("GA4 Data API", "UNEXPECTED_EVENT_SCOPE", "QUALITY_RESTRICTED")
        except (KeyError, TypeError, ValueError, IndexError):
            return unavailable("GA4 Data API", "MALFORMED_EVENT_ROW", "QUALITY_RESTRICTED")
        item = summary[raw["eventName"]]
        item["raw_event_count"] = (item["raw_event_count"] or 0) + count
        if operator_registered:
            flag = raw["customEvent:operator_test"]
            key = {"1": "known_operator_tests", "0": "possibly_non_test_events"}.get(
                flag, "unknown_operator_events")
            item[key] = (item[key] or 0) + count
    visits = None
    if visits_response.get("rows"):
        if len(visits_response["rows"]) != 1:
            return unavailable("GA4 Data API", "MULTIPLE_SESSION_ROWS", "QUALITY_RESTRICTED")
        try:
            row = visits_response["rows"][0]
            dims = [x["value"] for x in row["dimensionValues"]]
            nums = [int(x["value"]) for x in row["metricValues"]]
            if (dims != [campaign, "note / referral"] or len(nums) != 2
                    or min(nums) < 0):
                raise ValueError("Invalid aggregate")
            visits = {"sessions_including_tests": nums[0],
                      "active_users_including_tests": nums[1]}
        except (KeyError, TypeError, ValueError, IndexError):
            return unavailable("GA4 Data API", "MALFORMED_SESSION_ROW", "QUALITY_RESTRICTED")
    return {"source": "GA4 Data API", "status": (
                "OBSERVED_ROWS" if events_response.get("rows") or visits
                else "NO_OBSERVED_ROWS"),
            "property_id": GA4_PROPERTY, "campaign": campaign,
            "window": [d.isoformat() for d in window],
            "operator_dimension_registered": operator_registered,
            "event_counts": summary, "visits": visits,
            "notes": ["Event count is not user count or confirmed purchase.",
                      "operator_test=0 can include unmarked owner tests.",
                      "No row means unknown; no fabricated zero.",
                      "If customEvent:operator_test is absent, non-test events are unknowable."]}


def safe_json(response, source):
    if response.status_code != 200:
        raise RuntimeError(source + "_HTTP_" + str(response.status_code))
    return response.json()


# Google documents coverageState as free-form text, not an enum.
# Map only recognized English API labels; never emit arbitrary response text.
COVERAGE_REASONS = {
    "submitted and indexed": "INDEXED",
    "indexed, not submitted in sitemap": "INDEXED",
    "indexed": "INDEXED",
    "url is unknown to google": "UNKNOWN_TO_GOOGLE",
    "discovered - currently not indexed": "DISCOVERED_NOT_INDEXED",
    "crawled - currently not indexed": "CRAWLED_NOT_INDEXED",
    "duplicate without user-selected canonical": "DUPLICATE_NO_USER_CANONICAL",
    "duplicate, google chose different canonical than user": "DUPLICATE_GOOGLE_CANONICAL",
    "alternate page with proper canonical tag": "ALTERNATE_CANONICAL",
    "excluded by 'noindex' tag": "NOINDEX",
    "blocked by robots.txt": "ROBOTS_BLOCKED",
    "not found (404)": "NOT_FOUND",
    "soft 404": "SOFT_404",
    "server error (5xx)": "SERVER_ERROR",
    "page with redirect": "REDIRECT",
    "redirect error": "REDIRECT_ERROR",
}


def coverage_reason(data):
    value = data.get("coverageState")
    if not isinstance(value, str) or not value or len(value) > 200:
        return None
    label = value.strip().lower().replace("–", "-").replace("—", "-").replace("’", "'").replace("‘", "'")
    return COVERAGE_REASONS.get(label, "UNRECOGNIZED_LABEL")


def parse_inspection(payload, expected_url):
    """Allowlist index evidence; never publish arbitrary URLs or response bodies."""
    try:
        data = payload["inspectionResult"]["indexStatusResult"]
        verdict = data["verdict"]
        if verdict not in ("PASS", "FAIL", "NEUTRAL", "PARTIAL", "VERDICT_UNSPECIFIED"):
            raise ValueError("invalid verdict")
    except (KeyError, TypeError, ValueError):
        return {"status": "UNAVAILABLE", "reason": "MALFORMED_INDEX_RESULT"}
    def enum_value(key):
        value = data.get(key)
        return value if isinstance(value, str) and re.fullmatch(r"[A-Z_]{1,80}", value) else None
    def canonical_match(key):
        value = data.get(key)
        return value == expected_url if isinstance(value, str) and value else None
    stamp = data.get("lastCrawlTime")
    if not isinstance(stamp, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z", stamp):
        stamp = None
    else:
        try:
            dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        except ValueError:
            stamp = None
    return {"status": "OBSERVED", "verdict": verdict,
            "coverage_reason": coverage_reason(data),
            "last_crawl_time_utc": stamp,
            "indexing_state": enum_value("indexingState"),
            "robots_txt_state": enum_value("robotsTxtState"),
            "page_fetch_state": enum_value("pageFetchState"),
            "google_canonical_matches": canonical_match("googleCanonical"),
            "user_canonical_matches": canonical_match("userCanonical")}


def fetch_inspections(session):
    """Fixed property and five public URLs only; no live test or reindex request."""
    pages = {}
    for path in PAGES:
        url = SITE + path
        try:
            payload = safe_json(session.post(INSPECTION_API, json={
                "inspectionUrl": url, "siteUrl": GSC_PROPERTY, "languageCode": "en-US"
            }, timeout=30), "GSC_INSPECTION")
            pages[path] = parse_inspection(payload, url)
        except Exception:
            pages[path] = {"status": "UNAVAILABLE", "reason": "INSPECTION_API_FAILED"}
    observed = sum(row["status"] == "OBSERVED" for row in pages.values())
    return {"status": "OBSERVED" if observed == len(PAGES) else
            ("PARTIAL" if observed else "UNAVAILABLE"), "pages": pages}


INVENTORY_LIMIT = 160
INVENTORY_SECONDS = 240
INVENTORY_BATCH_SIZE = 25
INVENTORY_EPOCH = dt.date(2026, 12, 2)
INVENTORY_FIRST = ("games/lost-cities/", "scenes/family/")


def parse_inventory_sitemap(raw):
    """Accept only a bounded list of paths on this exact project."""
    if len(raw) > 262144 or b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
        raise ValueError("unsafe sitemap")
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    root = ET.fromstring(raw)
    if root.tag != ns + "urlset":
        raise ValueError("not a sitemap urlset")
    paths = []
    for node in root:
        locs = node.findall(ns + "loc")
        if node.tag != ns + "url" or len(locs) != 1:
            raise ValueError("invalid sitemap entry")
        loc = locs[0].text
        if not loc or not loc.startswith(SITE):
            raise ValueError("foreign sitemap URL")
        path = loc[len(SITE):]
        if not re.fullmatch(r"(?:[a-z0-9-]+/)*", path) or path in paths:
            raise ValueError("noncanonical or duplicate path")
        paths.append(path)
    if not paths or len(paths) > INVENTORY_LIMIT or not set(PAGES).issubset(paths):
        raise ValueError("incomplete or oversized inventory")
    return sorted(paths, key=lambda p: (p not in PAGES, p.startswith("games/"), p))


def read_public_inventory():
    # Never send Google credentials to the public website.
    url = SITE + "sitemap.xml"
    with urlopen(Request(url, headers={"User-Agent": "KyoBodo-Measurement/1.0"}), timeout=15) as response:
        if response.status != 200 or response.geturl() != url:
            raise ValueError("unexpected sitemap response")
        return parse_inventory_sitemap(response.read(262145))


def inventory_batch(paths, today, priority):
    """Stable daily partition; prefer remaining uninspected games in the first cycle."""
    remaining = set(paths) - set(priority)
    ordered = [p for p in INVENTORY_FIRST if p in remaining]
    ordered += sorted(remaining - set(ordered))
    batches = max(1, (len(ordered) + INVENTORY_BATCH_SIZE - 1) // INVENTORY_BATCH_SIZE)
    index = (today - INVENTORY_EPOCH).days % batches
    return ordered[index * INVENTORY_BATCH_SIZE:(index + 1) * INVENTORY_BATCH_SIZE], index + 1, batches


def fetch_index_inventory(session, today, priority):
    """Daily bounded snapshot, not a cumulative index count."""
    try:
        paths = read_public_inventory()
    except Exception:
        return {"status": "UNAVAILABLE", "reason": "PUBLIC_SITEMAP_INVALID_OR_UNAVAILABLE"}
    batch, batch_number, batch_total = inventory_batch(paths, today, priority)
    results = {p: priority[p] if p in priority else
               {"status": "UNAVAILABLE", "reason": "NOT_IN_DAILY_BATCH"}
               for p in paths}
    deadline = time.monotonic() + INVENTORY_SECONDS
    stop_reason = None
    for path in batch:
        if stop_reason or time.monotonic() >= deadline:
            results[path] = {"status": "UNAVAILABLE", "reason": stop_reason or "TIME_BUDGET_STOP"}
            continue
        try:
            response = session.post(INSPECTION_API, json={
                "inspectionUrl": SITE + path, "siteUrl": GSC_PROPERTY, "languageCode": "en-US"
            }, timeout=8)
            if response.status_code in (401, 403, 429):
                stop_reason = "API_AUTH_OR_QUOTA_STOP"
                results[path] = {"status": "UNAVAILABLE", "reason": stop_reason}
                continue
            results[path] = parse_inspection(safe_json(response, "GSC_INSPECTION"), SITE + path)
        except Exception:
            results[path] = {"status": "UNAVAILABLE", "reason": "INSPECTION_API_FAILED"}
    groups = {g: {"pass": 0, "nonpass": 0, "unknown": 0} for g in ("games", "scenes", "guides", "other")}
    counts = {"pass": 0, "nonpass": 0, "unknown": 0}
    for path, row in results.items():
        key = ("pass" if row.get("status") == "OBSERVED" and row.get("verdict") == "PASS"
               else "nonpass" if row.get("status") == "OBSERVED" and row.get("verdict") in ("NEUTRAL", "FAIL", "PARTIAL")
               else "unknown")
        counts[key] += 1
        group = path.split("/")[0]
        groups[group if group in ("games", "scenes", "guides") else "other"][key] += 1
    return {"status": "OBSERVED" if not counts["unknown"] else "PARTIAL",
            "inventory_size": len(paths), "counts": counts, "groups": groups, "pages": results,
            "batch_number": batch_number, "batch_total": batch_total,
            "batch_size": len(batch), "snapshot_date": today.isoformat()}


def parse_sitemap_status(payload):
    """Report only the exact public sitemap, without treating missing data as zero."""
    if not isinstance(payload, dict) or payload.get("path") != SITE + "sitemap.xml":
        return {"status": "UNAVAILABLE", "reason": "UNEXPECTED_SITEMAP"}
    def count(value):
        if isinstance(value, bool):
            return None
        if isinstance(value, (int, str)) and re.fullmatch(r"[0-9]{1,18}", str(value)):
            return int(value)
        return None
    def timestamp(key):
        value = payload.get(key)
        if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z", value):
            return None
        try:
            dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
        return value
    pending = payload.get("isPending")
    pending = pending if isinstance(pending, bool) else None
    entries = payload.get("contents")
    web = [row for row in entries if isinstance(row, dict) and row.get("type") == "web"] if isinstance(entries, list) else []
    return {"status": "OBSERVED", "pending": pending,
            "last_submitted_utc": timestamp("lastSubmitted"),
            "last_downloaded_utc": timestamp("lastDownloaded"),
            "errors": count(payload.get("errors")), "warnings": count(payload.get("warnings")),
            "web_urls_submitted": count(web[0].get("submitted")) if len(web) == 1 else None}


def fetch_sitemap_status(session):
    endpoint = (GSC_API + "/sites/" + quote(GSC_PROPERTY, safe="") +
                "/sitemaps/" + quote(SITE + "sitemap.xml", safe=""))
    try:
        return parse_sitemap_status(safe_json(session.get(endpoint, timeout=30), "GSC_SITEMAP"))
    except Exception:
        return {"status": "UNAVAILABLE", "reason": "SITEMAP_API_FAILED"}


def fetch_former_address(session, window):
    """Site-wide totals of the old address; failure never affects the new one."""
    result = {"site": FORMER_SITE, "window": [d.isoformat() for d in window], "site_metrics": None}
    try:
        rows = safe_json(session.post(
            GSC_API + "/sites/" + quote(FORMER_SITE, safe="") + "/searchAnalytics/query",
            json={"startDate": window[0].isoformat(), "endDate": window[1].isoformat(),
                  "type": "web", "dataState": "final"}, timeout=45), "GSC_FORMER").get("rows", [])
        if not isinstance(rows, list) or len(rows) > 1:
            raise ValueError("unexpected aggregation")
        result.update(status="OBSERVED_ROWS" if rows else "NO_OBSERVED_ROWS",
                      site_metrics=metrics(rows[0]) if rows else None)
    except Exception:
        result["status"] = "UNAVAILABLE"
    return result


def fetch_gsc(session, today):
    windows = report_dates(today)
    access = safe_json(session.get(GSC_API + "/sites", timeout=30), "GSC_ACCESS")
    authorized = access.get("siteEntry", [])
    if not any(x.get("siteUrl") == GSC_PROPERTY and x.get("permissionLevel") in
               ("siteOwner", "siteFullUser", "siteRestrictedUser") for x in authorized):
        return unavailable("GSC", "EXACT_SITE_PERMISSION_MISSING", "NOT_AUTHORIZED")
    start, end = windows["gsc"]
    base = {"startDate": start.isoformat(), "endDate": end.isoformat(),
            "type": "web", "dataState": "final", **SITE_FILTER}
    endpoint = GSC_API + "/sites/" + quote(GSC_PROPERTY, safe="") + "/searchAnalytics/query"
    def query(payload):
        return safe_json(session.post(endpoint, json=payload, timeout=45), "GSC_QUERY")
    site = query(base)
    pages = query({**base, "dimensions": ["page"], "rowLimit": 25000})
    result = parse_gsc(site, pages, (start, end))
    try:
        disclosed = query({**base, "dimensions": ["page", "query"], "rowLimit": 25000})
        result["search_queries"] = parse_gsc_queries(disclosed, (start, end))
    except Exception:
        result["search_queries"] = {"status": "UNAVAILABLE", "reason": "QUERY_API_FAILED", "rows": None}
    result["former_address"] = fetch_former_address(session, (start, end))
    result["url_inspection"] = fetch_inspections(session)
    result["sitemap_status"] = fetch_sitemap_status(session)
    result["index_inventory"] = fetch_index_inventory(session, today, result["url_inspection"]["pages"])
    return result


def fetch_ga4(session, today, campaign=CAMPAIGN):
    if campaign not in NOTE_CAMPAIGNS:
        return unavailable("GA4", "UNKNOWN_CAMPAIGN", "DATA_LIMITED")
    window = report_dates(today, NOTE_CAMPAIGNS[campaign])["ga4"]
    if window is None:
        return unavailable("GA4", "PUBLICATION_NOT_IN_COMPLETED_DATA", "NOT_YET_REPORTABLE")
    property_resource = "properties/" + GA4_PROPERTY
    metadata = safe_json(session.get(GA_API + "/" + property_resource + "/metadata",
                                     timeout=30), "GA4_METADATA")
    available = {x.get("apiName") for x in metadata.get("dimensions", [])}
    required = {"date", "eventName", "sessionManualCampaignName",
                "sessionManualSourceMedium", "pagePath"}
    if not required.issubset(available):
        return unavailable("GA4", "REQUIRED_DIMENSIONS_UNAVAILABLE", "DATA_LIMITED")
    has_operator = "customEvent:operator_test" in available
    date_range = [{"startDate": window[0].isoformat(),
                   "endDate": window[1].isoformat()}]
    def exact(field, value):
        return {"filter": {"fieldName": field, "stringFilter": {
            "matchType": "EXACT", "value": value}}}
    def scoped_filters(only_target_events=False):
        expressions = [
            exact("sessionManualCampaignName", campaign),
            exact("sessionManualSourceMedium", "note / referral"),
            HOST_FILTER,
        ]
        if only_target_events:
            # Real GA4 sessions also contain page_view, session_start, etc.
            # Restrict the event query at the API; do not accidentally reject
            # legitimate visits as unexpected eventName rows.
            expressions.append({"filter": {
                "fieldName": "eventName",
                "inListFilter": {"values": list(EVENTS), "caseSensitive": True},
            }})
        return {"andGroup": {"expressions": expressions}}
    def query(body):
        return safe_json(session.post(GA_API + "/" + property_resource +
                                      ":runReport", json=body, timeout=45), "GA4_QUERY")
    dimensions = ["date", "eventName", "sessionManualCampaignName",
                  "sessionManualSourceMedium", "pagePath"]
    if has_operator:
        dimensions.append("customEvent:operator_test")
    raw = query({"dateRanges": date_range,
                 "dimensions": [{"name": name} for name in dimensions],
                 "metrics": [{"name": "eventCount"}],
                 "dimensionFilter": scoped_filters(only_target_events=True), "limit": 10000})
    visits = query({"dateRanges": date_range,
                    "dimensions": [{"name": "sessionManualCampaignName"},
                                   {"name": "sessionManualSourceMedium"}],
                    "metrics": [{"name": "sessions"}, {"name": "activeUsers"}],
                    "dimensionFilter": scoped_filters(), "limit": 1000})
    return parse_ga4(raw, visits, has_operator, window, campaign)



def parse_organic(events_response, visits_response, window):
    """Site-scoped organic-search events, not verified users or purchases."""
    for response in (events_response, visits_response):
        reason = ga4_quality(response)
        if reason:
            return unavailable("GA4 organic", reason, "QUALITY_RESTRICTED")
    counts = {name: None for name in ("game_detail_click", "affiliate_click",
                                      "rakuten_search_click")}
    for row in events_response.get("rows", []):
        try:
            values = [x["value"] for x in row["dimensionValues"]]
            count = int(row["metricValues"][0]["value"])
            if (len(values) != 3 or values[0] != "Organic Search"
                    or values[1] not in counts or count < 0
                    or not values[2].startswith("/kyo-bodo-jp/")):
                raise ValueError("invalid organic event")
            counts[values[1]] = (counts[values[1]] or 0) + count
        except (KeyError, TypeError, ValueError, IndexError):
            return unavailable("GA4 organic", "MALFORMED_ORGANIC_EVENT", "QUALITY_RESTRICTED")
    sessions = None
    if visits_response.get("rows"):
        try:
            rows = visits_response["rows"]
            if len(rows) != 1 or rows[0]["dimensionValues"][0]["value"] != "Organic Search":
                raise ValueError("invalid channel")
            sessions = int(rows[0]["metricValues"][0]["value"])
            if sessions < 0:
                raise ValueError("negative sessions")
        except (KeyError, TypeError, ValueError, IndexError):
            return unavailable("GA4 organic", "MALFORMED_ORGANIC_SESSIONS", "QUALITY_RESTRICTED")
    return {"status": "OBSERVED_ROWS" if events_response.get("rows") or sessions is not None
            else "NO_OBSERVED_ROWS", "window": [x.isoformat() for x in window],
            "sessions_including_tests": sessions, "event_counts": counts,
            "note": "Event counts are not distinct users, purchases, or confirmed commissions."}



def public_landing_label(value, public_paths):
    """Never emit arbitrary analytics path text; return only known public routes."""
    prefix = "/kyo-bodo-jp/"
    if value in ("", "(not set)"):
        return "(unknown landing page)", "missing"
    # Drop query and fragment without saving any values.
    path = value.split("?", 1)[0].split("#", 1)[0]
    if path == prefix.rstrip("/"):
        path = prefix
    if not path.startswith(prefix):
        raise ValueError("foreign landing")
    relative = path[len(prefix):]
    if relative == "index.html" or relative.endswith("/index.html"):
        relative = relative[:-len("index.html")]
    elif relative and not relative.endswith("/"):
        relative += "/"
    if relative in public_paths:
        return prefix + relative, "canonical" if value == prefix + relative else "normalized"
    return "(other site path)", "unrecognized"


def parse_organic_breakdown(response, dimension, public_paths=None):
    reason = ga4_quality(response)
    if reason:
        return unavailable("GA4 organic breakdown", reason, "QUALITY_RESTRICTED")
    counts = {}
    path_kinds = {}
    public_paths = set(PAGES if public_paths is None else public_paths)
    known_sources = {"google", "bing", "yahoo", "duckduckgo", "baidu", "yandex",
                     "ecosia", "brave", "naver", "aol", "ask"}
    for row in response.get("rows", []):
        try:
            values = row["dimensionValues"]
            if len(values) != 1 or len(row["metricValues"]) != 1:
                raise ValueError("invalid dimensions")
            value = values[0]["value"]
            count = int(row["metricValues"][0]["value"])
            if count < 0 or not isinstance(value, str):
                raise ValueError("invalid value")
            if dimension == "sessionSource":
                label = value.lower()
                if label not in known_sources:
                    label = "(unknown source)" if label in ("(not set)", "") else "(other source)"
            elif dimension == "landingPage":
                try:
                    label, kind = public_landing_label(value, public_paths)
                except ValueError:
                    return unavailable("GA4 organic breakdown", "UNEXPECTED_LANDING_SCOPE",
                                       "QUALITY_RESTRICTED")
                path_kinds[kind] = path_kinds.get(kind, 0) + count
            else:
                raise ValueError("unexpected dimension")
            counts[label] = counts.get(label, 0) + count
        except (KeyError, TypeError, ValueError, IndexError):
            return unavailable("GA4 organic breakdown", "MALFORMED_BREAKDOWN", "QUALITY_RESTRICTED")
    result = {"status": "OBSERVED_ROWS" if counts else "NO_OBSERVED_ROWS",
              "rows": [{"label": k, "sessions_including_tests": v}
                       for k, v in sorted(counts.items(), key=lambda x: (-x[1], x[0]))]}
    if dimension == "landingPage":
        result["path_classification_sessions"] = path_kinds
    return result


def fetch_organic(session, today):
    """GA4 organic-search funnel for this host only; never mix note campaigns."""
    window = (today - dt.timedelta(days=8), today - dt.timedelta(days=2))
    property_resource = "properties/" + GA4_PROPERTY
    metadata = safe_json(session.get(GA_API + "/" + property_resource + "/metadata",
                                     timeout=30), "GA4_ORGANIC_METADATA")
    dimensions = {x.get("apiName") for x in metadata.get("dimensions", [])}
    required = {"sessionDefaultChannelGroup", "eventName", "pagePath", "hostName"}
    if not required.issubset(dimensions):
        return unavailable("GA4 organic", "REQUIRED_DIMENSIONS_UNAVAILABLE", "DATA_LIMITED")
    def exact(field, value):
        return {"filter": {"fieldName": field, "stringFilter": {
            "matchType": "EXACT", "value": value}}}
    def query(dims, metric, filters):
        return safe_json(session.post(GA_API + "/" + property_resource + ":runReport",
            json={"dateRanges": [{"startDate": window[0].isoformat(),
                                   "endDate": window[1].isoformat()}],
                  "dimensions": [{"name": x} for x in dims],
                  "metrics": [{"name": metric}],
                  "dimensionFilter": {"andGroup": {"expressions": filters}},
                  "limit": 10000}, timeout=45), "GA4_ORGANIC_QUERY")
    channel = exact("sessionDefaultChannelGroup", "Organic Search")
    host = HOST_FILTER
    site_path = {"filter": {"fieldName": "pagePath", "stringFilter": {
        "matchType": "BEGINS_WITH", "value": "/kyo-bodo-jp/"}}}
    events = query(["sessionDefaultChannelGroup", "eventName", "pagePath"],
                   "eventCount", [channel, host, site_path, {"filter": {
                       "fieldName": "eventName", "inListFilter": {
                           "values": ["game_detail_click", "affiliate_click",
                                      "rakuten_search_click"], "caseSensitive": True}}}])
    visits = query(["sessionDefaultChannelGroup"], "sessions", [channel, host, site_path])
    result = parse_organic(events, visits, window)
    if result['status'] not in ('OBSERVED_ROWS', 'NO_OBSERVED_ROWS'):
        return result
    for field, dimension in (('sources', 'sessionSource'), ('landing_pages', 'landingPage')):
        if dimension not in dimensions:
            result[field] = unavailable('GA4 organic breakdown', 'DIMENSION_UNAVAILABLE', 'DATA_LIMITED')
            continue
        try:
            raw = query([dimension], 'sessions', [channel, host, site_path])
            if dimension == "landingPage":
                try:
                    public_paths = read_public_inventory()
                    coverage = "PUBLIC_SITEMAP"
                except Exception:
                    public_paths = PAGES
                    coverage = "PRIORITY_ONLY"
                result[field] = parse_organic_breakdown(raw, dimension, public_paths)
                result[field]["allowlist_coverage"] = coverage
            else:
                result[field] = parse_organic_breakdown(raw, dimension)
        except Exception:
            result[field] = unavailable('GA4 organic breakdown', 'BREAKDOWN_QUERY_FAILED')
    return result


def to_markdown(report):
    a, b = report["ga4"], report["gsc"]
    lines = ["## きょうボド｜Google公式API 無料・読み取り専用計測", "",
             "- GA4：**" + a["status"] + "**（" + a.get("reason", "計測結果は下記") + "）",
             "- GSC：**" + b["status"] + "**（" + b.get("reason", "計測結果は下記") + "）",
             "- 対象：GA4 property " + GA4_PROPERTY + " ／ GSC " + SITE,
             "- Google検索クリック ≠ note流入 ≠ 楽天確定報酬。",
             "- 未取得・未観測は **0ではなく不明** として記録します。", ""]
    if "site_metrics" in b:
        lines += ["### GSC（確定データだけ）", "- 期間：" + " ～ ".join(b["window"]),
                  "- 全体：" + str(b["site_metrics"] or "不明")]
        if "former_address" in b:
            lines.append("- 旧住所の全体（比較用）：" + str(b["former_address"]["site_metrics"] or "不明"))
        lines.append("")
        for p, m in b["pages"].items():
            lines.append("- " + (p or "トップ") + "：" + (str(m) if m else "不明"))
    if "search_queries" in b:
        q = b["search_queries"]
        lines += ["", "### GSC 検索クエリ（公開可能な行のみ）",
                  "- 状態：" + q["status"],
                  "- 少数検索語はGoogle側で匿名化されるため、行がない場合も検索需要0とは判断しません。"]
        if q.get("rows"):
            for item in q["rows"]:
                lines.append("- " + item["page"] + " ／ " + item["query"] +
                             "：表示 " + str(item["impressions"]) +
                             "、クリック " + str(item["clicks"]) +
                             "、平均順位 " + str(item["average_position"]))
    inventory = b.get("index_inventory")
    if inventory:
        lines += ["", "### GSC 全公開URL登録監査（日次分割、読み取り専用）",
                  "- 状態：" + inventory["status"]]
        if "counts" in inventory:
            c = inventory["counts"]
            lines += ["- サイトマップ掲載：" + str(inventory["inventory_size"]),
                      "- PASS：" + str(c["pass"]) + "、非PASS：" + str(c["nonpass"]) +
                      "、不明：" + str(c["unknown"]),
                      "- 非PASSは一律の未登録判定ではありません。不明を未登録とみなしません。"]
            if "batch_number" in inventory:
                lines += ["- 本日の分割：" + str(inventory["batch_number"]) + "/" +
                          str(inventory["batch_total"]) + "（追加対象 " + str(inventory["batch_size"]) + " URL）",
                          "- 日次スナップショットです。別日の結果を足して現在の登録数とは判断しません。"]
            for group, counts in inventory["groups"].items():
                lines.append("- " + group + "：" + str(counts))
            reason_counts = {}
            for row in inventory["pages"].values():
                if row.get("status") == "OBSERVED":
                    reason = row.get("coverage_reason") or "UNKNOWN"
                    reason_counts[reason] = reason_counts.get(reason, 0) + 1
            if reason_counts:
                lines.append("- 今回検査済みの登録理由：" + str(dict(sorted(reason_counts.items()))))
            for path, row in inventory["pages"].items():
                if row.get("verdict") != "PASS" and row.get("reason") != "NOT_IN_DAILY_BATCH":
                    lines.append("- 要確認 " + (path or "トップ") + "：" +
                                 row.get("verdict", row.get("reason", "不明")) +
                                 ("、登録理由 " + (row.get("coverage_reason") or "不明")
                                  if row.get("status") == "OBSERVED" else ""))
    sitemap = b.get("sitemap_status")
    if sitemap:
        lines += ["", "### GSC サイトマップ処理状況（読み取り専用）",
                  "- 状態：" + sitemap["status"]]
        if sitemap["status"] == "OBSERVED":
            def known(value):
                return str(value) if value is not None else "不明"
            lines += ["- 処理待ち：" + known(sitemap["pending"]),
                      "- 最終送信UTC：" + known(sitemap["last_submitted_utc"]),
                      "- 最終ダウンロードUTC：" + known(sitemap["last_downloaded_utc"]),
                      "- エラー数：" + known(sitemap["errors"]),
                      "- 警告数：" + known(sitemap["warnings"]),
                      "- web URL数（Google報告）： " + known(sitemap["web_urls_submitted"]),
                      "- URL数はインデックス登録数ではありません。処理待ち・欠損値は取得失敗や0と同一視しません。"]
    inspection = b.get("url_inspection")
    if inspection:
        lines += ["", "### GSC URL検査（Googleインデックス内の保存情報）",
                  "- 状態：" + inspection["status"],
                  "- 公開URLテスト・再クロール要求・順位の保証ではありません。"]
        for path, item in inspection["pages"].items():
            if item["status"] != "OBSERVED":
                lines.append("- " + (path or "トップ") + "：不明（取得失敗）")
                continue
            def match_label(value):
                return "一致" if value is True else ("不一致" if value is False else "不明")
            lines.append("- " + (path or "トップ") + "：判定 " + item["verdict"] +
                         "、登録理由 " + (item.get("coverage_reason") or "不明") +
                         "、最終クロールUTC " + (item["last_crawl_time_utc"] or "不明") +
                         "、Google canonical " + match_label(item["google_canonical_matches"]) +
                         "、宣言 canonical " + match_label(item["user_canonical_matches"]) +
                         "、取得 " + (item["page_fetch_state"] or "不明") +
                         "、robots " + (item["robots_txt_state"] or "不明") +
                         "、indexing " + (item["indexing_state"] or "不明"))
    campaigns = report.get("note_campaigns", {CAMPAIGN: a})
    for campaign, a in campaigns.items():
        lines += ["", "### GA4（note：" + campaign + "）", "- 状態：" + a["status"]]
        if "event_counts" not in a:
            lines.append("- 計測値：不明（" + a.get("reason", "未取得") + "）")
            continue
        lines += [
                  "- 期間：" + " ～ ".join(a["window"]),
                  "- 実顧客数・購入確定：未検証", ""]
        for name, counts in a["event_counts"].items():
            lines.append("- " + name + "：" + str(counts))
        lines += ["- セッション・ユーザー（運営者テスト含む）：" +
                  str(a["visits"] if a["visits"] else "不明")]
    organic = report.get("organic")
    if organic:
        lines += ["", "### GA4 自然検索（運営者テスト混在の可能性）",
                  "- 状態：" + organic["status"]]
        if "event_counts" in organic:
            lines += ["- 期間：" + " ～ ".join(organic["window"]),
                      "- セッション：" + str(organic["sessions_including_tests"] if organic["sessions_including_tests"] is not None else "不明")]
            for name, count in organic["event_counts"].items():
                lines.append("- " + name + "：" + str(count if count is not None else "不明"))
            lines.append("- イベント回数は購入者数・確定報酬ではありません。")
            for field, label in (("sources", "検索参照元別"), ("landing_pages", "入口ページ別")):
                detail = organic.get(field, {})
                lines += ["", "#### " + label, "- 状態：" + detail.get("status", "不明")]
                for item in detail.get("rows", []):
                    lines.append("- " + item["label"] + "：" + str(item["sessions_including_tests"]) + " セッション")
            lines.append("- 参照元はGA4の帰属情報で、実訪問者やGSCクリックの証明ではありません。")
    return "\n".join(lines) + "\n"


def run(today=None, session=None):
    today = today or dt.datetime.now(ZoneInfo("Asia/Tokyo")).date()
    if session is None:
        if not os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"):
            return {"status": "NOT_CONFIGURED",
                    "ga4": unavailable("GA4", "MISSING_WORKLOAD_IDENTITY", "NOT_CONFIGURED"),
                    "gsc": unavailable("GSC", "MISSING_WORKLOAD_IDENTITY", "NOT_CONFIGURED"),
                    "note_campaigns": {campaign: unavailable("GA4", "MISSING_WORKLOAD_IDENTITY", "NOT_CONFIGURED")
                                       for campaign in NOTE_CAMPAIGNS},
                    "tested_at": today.isoformat()}
        import google.auth
        from google.auth.transport.requests import AuthorizedSession
        credentials, _ = google.auth.default(scopes=list(SCOPES))
        session = AuthorizedSession(credentials)
    def read(fn, source):
        try:
            return fn(session, today)
        except Exception as exc:
            # Never publish sensitive API response details or credential contents.
            reason = str(exc) if str(exc).startswith(("GA4_", "GSC_")) else "READ_FAILED"
            return unavailable(source, reason)
    result = {"status": "READ_ONLY",
              "ga4": read(fetch_ga4, "GA4"),
              "gsc": read(fetch_gsc, "GSC"),
              "organic": read(fetch_organic, "GA4 organic"),
              "tested_at": today.isoformat(),
              "revenue": "NOT_QUERIED",
              "contains_personal_information": False}
    # Preserve the legacy ga4 field for existing consumers; no duplicate query.
    result["note_campaigns"] = {
        campaign: result["ga4"] if campaign == CAMPAIGN else
        read(lambda sess, day: fetch_ga4(sess, day, campaign), "GA4")
        for campaign in NOTE_CAMPAIGNS
    }
    return result


def main():
    report = run()
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    (AUDIT_DIR / "report.json").write_text(json.dumps(
        report, ensure_ascii=False, indent=2), encoding="utf-8")
    text = to_markdown(report)
    (AUDIT_DIR / "report.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
