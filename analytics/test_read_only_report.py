"""Offline contract tests: never require Google credentials or external requests."""
import datetime as dt
import importlib.util
import os
from pathlib import Path
from unittest import TestCase, mock

MODULE = Path(__file__).with_name("read_only_report.py")
spec = importlib.util.spec_from_file_location("free_google_report", MODULE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def row(dimensions, values):
    return {"dimensionValues": [{"value": v} for v in dimensions],
            "metricValues": [{"value": str(x)} for x in values]}


class FreeOfficialMeasurementTests(TestCase):
    def test_exact_properties_are_not_other_sites(self):
        self.assertEqual(m.GA4_PROPERTY, "556462193")
        self.assertEqual(m.SITE, "https://choice-kurashi.com/kyo-bodo-jp/")
        self.assertEqual(m.GSC_PROPERTY, "sc-domain:choice-kurashi.com")
        self.assertEqual(m.CAMPAIGN, "gift_guide_20261119")

    def test_recent_publication_not_in_completed_ga4_days(self):
        dates = m.report_dates(dt.date(2026, 11, 20))
        self.assertIsNone(dates["ga4"])
        self.assertEqual(dates["gsc"][1], dt.date(2026, 11, 17))
        dates = m.report_dates(dt.date(2026, 11, 23))
        self.assertEqual(dates["ga4"], (dt.date(2026, 11, 20),
                                        dt.date(2026, 11, 21)))

    def test_unconfigured_is_neither_traffic_zero_nor_successful_auth(self):
        with mock.patch.dict(os.environ, {"GOOGLE_APPLICATION_CREDENTIALS": ""}):
            report = m.run(today=dt.date(2026, 11, 20))
        self.assertEqual(report["status"], "NOT_CONFIGURED")
        self.assertEqual(report["ga4"]["status"], "NOT_CONFIGURED")
        self.assertEqual(report["gsc"]["status"], "NOT_CONFIGURED")
        self.assertIsNone(report["gsc"]["metrics"])
        self.assertFalse(report["ga4"]["missing_is_zero"])
        md = m.to_markdown(report)
        self.assertIn("未取得・未観測", md)

    def test_gsc_missing_page_row_is_unknown(self):
        site = {"rows": [{"clicks": 2, "impressions": 31, "ctr": 2/31,
                          "position": 17.5}]}
        pages = {"rows": [{"keys": [m.SITE + "scenes/two-player/"],
                            "clicks": 1, "impressions": 10,
                            "ctr": 0.1, "position": 16.5},
                           {"keys": ["https://other.example/path/"],
                            "clicks": 777, "impressions": 888,
                            "ctr": 0.8, "position": 1.0}]}
        r = m.parse_gsc(site, pages, (dt.date(2026, 11, 1),
                                      dt.date(2026, 11, 18)))
        self.assertEqual(r["site_metrics"]["clicks"], 2)
        self.assertEqual(r["pages"]["scenes/two-player/"]["impressions"], 10)
        self.assertIsNone(r["pages"]["guides/gift-board-games/"])
        self.assertNotIn("https://other.example/path/", r["pages"])

    def test_gsc_empty_rows_are_unknown(self):
        r = m.parse_gsc({}, {}, (dt.date(2026, 10, 20), dt.date(2026, 11, 16)))
        self.assertEqual(r["status"], "NO_OBSERVED_ROWS")
        self.assertIsNone(r["site_metrics"])
        self.assertTrue(all(p is None for p in r["pages"].values()))

    def test_gsc_bad_metrics_rejected(self):
        self.assertIsNone(m.metrics({"clicks": -1, "impressions": 2,
                                     "ctr": 0.0, "position": 1.5}))
        self.assertIsNone(m.metrics({"clicks": "x", "impressions": 2,
                                     "ctr": 0.0, "position": 1.5}))

    def test_gsc_query_rows_are_site_scoped_and_missing_is_unknown(self):
        window = (dt.date(2026, 10, 24), dt.date(2026, 11, 20))
        valid = {"keys": [m.SITE + "scenes/children/", "小学生 ボードゲーム"],
                 "clicks": 0, "impressions": 5, "ctr": 0.0, "position": 47.8}
        other = {"keys": ["https://other.example/scenes/children/", "test"],
                 "clicks": 2, "impressions": 100, "ctr": 0.02, "position": 1}
        result = m.parse_gsc_queries({"rows": [valid, other]}, window)
        self.assertEqual(result["status"], "OBSERVED_ROWS")
        self.assertEqual(len(result["rows"]), 1)
        self.assertEqual(result["rows"][0]["query"], "小学生 ボードゲーム")
        empty = m.parse_gsc_queries({}, window)
        self.assertEqual(empty["status"], "NO_OBSERVED_ROWS")
        self.assertEqual(empty["rows"], [])
        self.assertEqual(m.parse_gsc_queries({"rows": None}, window)["status"],
                         "UNAVAILABLE")

    def test_organic_breakdowns_hide_unknown_sources_and_unsafe_paths(self):
        sources = m.parse_organic_breakdown({"rows": [
            row(["google"], [3]), row(["bing"], [2]), row(["arbitrary-source"], [7]),
            row(["(not set)"], [1])]}, "sessionSource")
        self.assertEqual(sources["status"], "OBSERVED_ROWS")
        self.assertEqual({r["label"]: r["sessions_including_tests"] for r in sources["rows"]},
                         {"google": 3, "bing": 2, "(other source)": 7, "(unknown source)": 1})
        landing = m.parse_organic_breakdown({"rows": [
            row(["/kyo-bodo-jp/scenes/children/"], [4]),
            row(["/kyo-bodo-jp/?sensitive=test"], [1])]}, "landingPage")
        self.assertEqual(landing["rows"][0]["label"], "/kyo-bodo-jp/scenes/children/")
        self.assertNotIn("sensitive", str(landing))
        self.assertEqual(m.parse_organic_breakdown({"rows": [
            row(["/daily-cost-jp/"], [1])]}, "landingPage")["status"], "QUALITY_RESTRICTED")
        self.assertEqual(m.parse_organic_breakdown({}, "sessionSource")["status"], "NO_OBSERVED_ROWS")

    def test_organic_funnel_is_site_scoped_and_unknown_not_zero(self):
        window = (dt.date(2026, 11, 16), dt.date(2026, 11, 22))
        event = row(["Organic Search", "affiliate_click", "/kyo-bodo-jp/games/scout/"], [2])
        visits = row(["Organic Search"], [4])
        result = m.parse_organic({"rows": [event]}, {"rows": [visits]}, window)
        self.assertEqual(result["status"], "OBSERVED_ROWS")
        self.assertEqual(result["event_counts"]["affiliate_click"], 2)
        self.assertIsNone(result["event_counts"]["game_detail_click"])
        self.assertEqual(result["sessions_including_tests"], 4)
        empty = m.parse_organic({}, {}, window)
        self.assertEqual(empty["status"], "NO_OBSERVED_ROWS")
        self.assertIsNone(empty["sessions_including_tests"])
        foreign = row(["Organic Search", "affiliate_click", "/daily-cost-jp/"], [20])
        self.assertEqual(m.parse_organic({"rows": [foreign]}, {}, window)["status"],
                         "QUALITY_RESTRICTED")

    def test_ga4_registered_operator_dimension_is_provisional(self):
        dims0 = ["20261120", "note_campaign_landing", m.CAMPAIGN,
                 "note / referral", "/kyo-bodo-jp/guides/gift-board-games/", "0"]
        dims1 = ["20261120", "note_campaign_landing", m.CAMPAIGN,
                 "note / referral", "/kyo-bodo-jp/guides/gift-board-games/", "1"]
        event_rows = {"rowCount": 2, "rows": [row(dims0, [2]),
                                                row(dims1, [1])]}
        session_rows = {"rowCount": 1,
                        "rows": [row([m.CAMPAIGN, "note / referral"], [2, 2])]}
        r = m.parse_ga4(event_rows, session_rows, True,
                        (dt.date(2026, 11, 20), dt.date(2026, 11, 21)))
        self.assertEqual(r["status"], "OBSERVED_ROWS")
        metric = r["event_counts"]["note_campaign_landing"]
        self.assertEqual(metric["raw_event_count"], 3)
        self.assertEqual(metric["known_operator_tests"], 1)
        self.assertEqual(metric["possibly_non_test_events"], 2)
        self.assertIsNone(r["event_counts"]["affiliate_click"]["raw_event_count"])
        self.assertEqual(r["visits"]["sessions_including_tests"], 2)

    def test_ga4_missing_custom_dimension_cannot_establish_non_tests(self):
        sample = row(["20261120", "affiliate_click", m.CAMPAIGN,
                      "note / referral", "/kyo-bodo-jp/games/dobble/"], [2])
        r = m.parse_ga4({"rows": [sample]}, {"rows": []}, False,
                        (dt.date(2026, 11, 20), dt.date(2026, 11, 21)))
        values = r["event_counts"]["affiliate_click"]
        self.assertEqual(values["raw_event_count"], 2)
        self.assertIsNone(values["possibly_non_test_events"])
        self.assertFalse(r["operator_dimension_registered"])

    def test_ga4_cross_site_or_campaign_is_rejected(self):
        bad = row(["20261120", "affiliate_click", "other_campaign",
                   "note / referral", "/daily-cost-jp/"], [250])
        r = m.parse_ga4({"rows": [bad]}, {"rows": []}, False,
                        (dt.date(2026, 11, 20), dt.date(2026, 11, 21)))
        self.assertEqual(r["status"], "QUALITY_RESTRICTED")
        self.assertIsNone(r["metrics"])

    def test_ga4_thresholding_and_truncation_are_not_zero(self):
        for raw in ({"metadata": {"subjectToThresholding": True}},
                    {"rowCount": 2, "rows": [row([], [1])]},
                    {"metadata": {"dataLossFromOtherRow": True}}):
            r = m.parse_ga4(raw, {}, False,
                            (dt.date(2026, 11, 20), dt.date(2026, 11, 21)))
            self.assertEqual(r["status"], "QUALITY_RESTRICTED")
            self.assertIsNone(r["metrics"])

    def test_no_ga4_rows_are_unknown(self):
        r = m.parse_ga4({}, {}, True,
                        (dt.date(2026, 11, 20), dt.date(2026, 11, 21)))
        self.assertEqual(r["status"], "NO_OBSERVED_ROWS")
        self.assertIsNone(r["visits"])
        self.assertTrue(all(x["raw_event_count"] is None for x in
                            r["event_counts"].values()))

    def test_ga4_fetch_filters_only_target_events_but_counts_all_sessions(self):
        """Mock the official REST API: pageviews must not pollute tracked events."""
        class Response:
            status_code = 200
            def __init__(self, data):
                self.data = data
            def json(self):
                return self.data

        class Session:
            def __init__(self):
                self.requests = []
            def get(self, url, **kwargs):
                assert url.endswith("/properties/556462193/metadata")
                return Response({"dimensions": [{"apiName": x} for x in (
                    "date", "eventName", "sessionManualCampaignName",
                    "sessionManualSourceMedium", "pagePath", "hostName"
                )]})
            def post(self, url, json, **kwargs):
                assert url.endswith("properties/556462193:runReport")
                self.requests.append(json)
                expressions = json["dimensionFilter"]["andGroup"]["expressions"]
                filters = {x["filter"]["fieldName"]: x["filter"] for x in expressions}
                assert filters["sessionManualCampaignName"]["stringFilter"]["value"] == m.CAMPAIGN
                assert filters["sessionManualSourceMedium"]["stringFilter"]["value"] == "note / referral"
                assert filters["hostName"]["inListFilter"]["values"] == ["choice-kurashi.com", "stusaurus.github.io"]
                if "eventCount" in [x["name"] for x in json["metrics"]]:
                    # Many real sessions also include page_view and session_start.
                    # Require a server-side filter before simulating only the allowed event row.
                    assert set(filters["eventName"]["inListFilter"]["values"]) == set(m.EVENTS)
                    assert filters["eventName"]["inListFilter"]["caseSensitive"]
                    return Response({"rowCount": 1, "rows": [row([
                        "20261120", "note_campaign_landing", m.CAMPAIGN,
                        "note / referral", "/kyo-bodo-jp/guides/gift-board-games/"
                    ], [2])]})
                assert "eventName" not in filters, (
                    "The session count must include sessions without custom clicks")
                return Response({"rowCount": 1, "rows": [
                    row([m.CAMPAIGN, "note / referral"], [3, 2])
                ]})
        session = Session()
        result = m.fetch_ga4(session, dt.date(2026, 11, 23))
        self.assertEqual(result["status"], "OBSERVED_ROWS")
        self.assertEqual(result["event_counts"]["note_campaign_landing"]["raw_event_count"], 2)
        self.assertIsNone(result["event_counts"]["game_detail_click"]["raw_event_count"])
        self.assertEqual(result["visits"]["sessions_including_tests"], 3)
        self.assertEqual(len(session.requests), 2)

    def test_all_note_campaigns_are_separate_and_fail_closed(self):
        self.assertEqual(set(m.NOTE_CAMPAIGNS), {
            "two_player_trial_20261118", "gift_guide_20261119", "preschool_gift_20261127"})
        for campaign, launch in m.NOTE_CAMPAIGNS.items():
            window = (launch, launch + dt.timedelta(days=1))
            event = row([launch.strftime("%Y%m%d"), "game_detail_click", campaign,
                         "note / referral", "/kyo-bodo-jp/games/scout/"], [2])
            visits = row([campaign, "note / referral"], [3, 2])
            good = m.parse_ga4({"rows": [event]}, {"rows": [visits]}, False, window, campaign)
            self.assertEqual(good["campaign"], campaign)
            self.assertEqual(good["visits"]["sessions_including_tests"], 3)
            self.assertEqual(good["event_counts"]["game_detail_click"]["raw_event_count"], 2)
            for other in set(m.NOTE_CAMPAIGNS) - {campaign}:
                self.assertEqual(m.parse_ga4({"rows": [event]}, {}, False, window, other)["status"],
                                 "QUALITY_RESTRICTED")
            self.assertEqual(m.report_dates(launch + dt.timedelta(days=1), launch)["ga4"], None)

    def test_run_preserves_legacy_field_and_reads_each_campaign_once(self):
        calls = []
        def fake_ga4(session, today, campaign=m.CAMPAIGN):
            calls.append(campaign)
            return {"status": "NO_OBSERVED_ROWS", "campaign": campaign}
        with mock.patch.object(m, "fetch_ga4", fake_ga4), \
             mock.patch.object(m, "fetch_gsc", return_value={"status": "NO_OBSERVED_ROWS"}), \
             mock.patch.object(m, "fetch_organic", return_value={"status": "NO_OBSERVED_ROWS"}):
            result = m.run(today=dt.date(2026, 12, 1), session=object())
        self.assertCountEqual(calls, list(m.NOTE_CAMPAIGNS))
        self.assertEqual(result["ga4"], result["note_campaigns"][m.CAMPAIGN])
        for campaign in m.NOTE_CAMPAIGNS:
            self.assertIn(campaign, m.to_markdown(result))

    def test_preschool_campaign_before_reportable_date_does_not_call_api(self):
        result = m.fetch_ga4(object(), dt.date(2026, 11, 28), "preschool_gift_20261127")
        self.assertEqual(result["status"], "NOT_YET_REPORTABLE")
        self.assertIsNone(result["metrics"])

    def test_unknown_pageview_row_still_fails_closed_if_api_ignores_filter(self):
        pageview = row(["20261120", "page_view", m.CAMPAIGN,
                        "note / referral", "/kyo-bodo-jp/guides/gift-board-games/"], [8])
        result = m.parse_ga4({"rows": [pageview]}, {"rows": []}, False,
                             (dt.date(2026, 11, 20), dt.date(2026, 11, 21)))
        self.assertEqual(result["status"], "QUALITY_RESTRICTED")
        self.assertIsNone(result["metrics"])

    def test_gsc_requires_exact_own_property_not_parent(self):
        class Fake:
            status_code = 200
            def json(self):
                return {"siteEntry": [
                    {"siteUrl": "https://stusaurus.github.io/",
                     "permissionLevel": "siteOwner"},
                    {"siteUrl": m.FORMER_SITE,
                     "permissionLevel": "siteOwner"}]}
        class Session:
            def get(self, *args, **kwargs):
                return Fake()
            def post(self, *args, **kwargs):
                raise AssertionError("Queries must not run on parent property")
        r = m.fetch_gsc(Session(), dt.date(2026, 11, 20))
        self.assertEqual(r["status"], "NOT_AUTHORIZED")
        self.assertEqual(r["reason"], "EXACT_SITE_PERMISSION_MISSING")

    def test_gsc_queries_are_limited_to_this_site_and_keep_the_former_address_apart(self):
        import re
        class Response:
            def __init__(self, data, status=200):
                self.data, self.status_code = data, status
            def json(self):
                return self.data
        class Session:
            former_status = 200
            def __init__(self):
                self.queries = []
            def get(self, url, **kwargs):
                return Response({"siteEntry": [{"siteUrl": m.GSC_PROPERTY,
                                                "permissionLevel": "siteRestrictedUser"}]})
            def post(self, url, json, **kwargs):
                former = m.quote(m.FORMER_SITE, safe="") in url
                self.queries.append((former, json))
                if former and self.former_status != 200:
                    return Response({}, self.former_status)
                shown = 100 if former else 7
                return Response({"rows": [] if json.get("dimensions") else [
                    {"clicks": 1, "impressions": shown, "ctr": 1 / shown, "position": 9}]})
        for status, expected in ((200, 100), (403, None)):
            session = Session()
            session.former_status = status
            with mock.patch.object(m, "fetch_inspections", return_value={"pages": {}}), \
                 mock.patch.object(m, "fetch_sitemap_status", return_value={"status": "UNAVAILABLE"}), \
                 mock.patch.object(m, "fetch_index_inventory", return_value={"status": "UNAVAILABLE"}):
                result = m.fetch_gsc(session, dt.date(2026, 12, 30))
            self.assertEqual(result["site_metrics"]["impressions"], 7)
            former = result["former_address"]["site_metrics"]
            self.assertEqual(former["impressions"] if former else None, expected)
            for is_former, body in session.queries:
                if is_former:
                    self.assertNotIn("dimensionFilterGroups", body)
                    continue
                pattern = body["dimensionFilterGroups"][0]["filters"][0]["expression"]
                self.assertTrue(re.search(pattern, m.SITE + "games/ito/"))
                for other in ("https://choice-kurashi.com/daily-cost-jp/", m.FORMER_SITE,
                              "https://choice-kurashi.com/kyo-bodo-jp-other/"):
                    self.assertIsNone(re.search(pattern, other))

    def test_inspection_missing_is_unknown_and_foreign_canonical_is_not_exposed(self):
        url = m.SITE + "scenes/children/"
        payload = {"inspectionResult": {"indexStatusResult": {
            "verdict": "PASS", "lastCrawlTime": "2026-11-09T10:29:00Z",
            "googleCanonical": "https://other.example/?private=secret",
            "userCanonical": url, "pageFetchState": "SUCCESSFUL",
            "robotsTxtState": "ALLOWED", "indexingState": "INDEXING_ALLOWED"}}}
        result = m.parse_inspection(payload, url)
        self.assertEqual(result["status"], "OBSERVED")
        self.assertFalse(result["google_canonical_matches"])
        self.assertTrue(result["user_canonical_matches"])
        self.assertEqual(result["last_crawl_time_utc"], "2026-11-09T10:29:00Z")
        self.assertNotIn("private", str(result))
        empty = m.parse_inspection({"inspectionResult": {"indexStatusResult": {
            "verdict": "NEUTRAL"}}}, url)
        self.assertIsNone(empty["last_crawl_time_utc"])
        self.assertIsNone(empty["google_canonical_matches"])
        self.assertEqual(m.parse_inspection({}, url)["status"], "UNAVAILABLE")

    def test_coverage_reason_is_allowlisted_and_not_inferred_from_verdict(self):
        url = m.SITE + "scenes/family/"
        for label, expected in (
                ("Crawled - currently not indexed", "CRAWLED_NOT_INDEXED"),
                ("Discovered – currently not indexed", "DISCOVERED_NOT_INDEXED"),
                ("URL is unknown to Google", "UNKNOWN_TO_GOOGLE"),
                ("Duplicate, Google chose different canonical than user", "DUPLICATE_GOOGLE_CANONICAL"),
                ("Indexed, not submitted in sitemap", "INDEXED"),
                ("Excluded by ‘noindex’ tag", "NOINDEX"),
                ("Blocked by robots.txt", "ROBOTS_BLOCKED"),
                ("https://other.example/private-secret", "UNRECOGNIZED_LABEL"),
                (None, None), (123, None), ("", None), ("x" * 201, None)):
            result = m.parse_inspection({"inspectionResult": {"indexStatusResult": {
                "verdict": "NEUTRAL", "coverageState": label}}}, url)
            self.assertEqual(result["coverage_reason"], expected)
            self.assertEqual(result["verdict"], "NEUTRAL")
            self.assertNotIn("private-secret", str(result))

    def test_coverage_report_separates_observed_reasons_and_unselected(self):
        row = {"status": "OBSERVED", "verdict": "NEUTRAL",
               "coverage_reason": "CRAWLED_NOT_INDEXED"}
        inventory = {"status": "PARTIAL", "inventory_size": 3,
                     "counts": {"pass": 0, "nonpass": 2, "unknown": 1},
                     "groups": {}, "pages": {"scenes/family/": row,
                        "games/ito/": {"status": "OBSERVED", "verdict": "NEUTRAL"},
                        "games/scout/": {"status": "UNAVAILABLE", "reason": "NOT_IN_DAILY_BATCH"}}}
        md = m.to_markdown({"ga4": {"status": "NO_OBSERVED_ROWS"},
                            "gsc": {"status": "OBSERVED_ROWS", "index_inventory": inventory}})
        self.assertIn("'CRAWLED_NOT_INDEXED': 1", md)
        self.assertIn("'UNKNOWN': 1", md)
        self.assertIn("scenes/family/：NEUTRAL、登録理由 CRAWLED_NOT_INDEXED", md)
        self.assertNotIn("games/scout/", md)

    def test_inspections_are_read_only_fixed_scope_and_partial_failure_isolated(self):
        class Response:
            status_code = 200
            def __init__(self, url):
                self.url = url
            def json(self):
                return {"inspectionResult": {"indexStatusResult": {
                    "verdict": "PASS", "googleCanonical": self.url}}}
        class Session:
            def __init__(self):
                self.calls = []
            def post(self, endpoint, json, **kwargs):
                assert endpoint == m.INSPECTION_API
                assert json["siteUrl"] == m.GSC_PROPERTY
                self.calls.append(json["inspectionUrl"])
                if json["inspectionUrl"].endswith("scenes/couple/"):
                    raise RuntimeError("untrusted response")
                return Response(json["inspectionUrl"])
        session = Session()
        result = m.fetch_inspections(session)
        self.assertEqual(session.calls, [m.SITE + p for p in m.PAGES])
        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["pages"]["scenes/couple/"]["status"], "UNAVAILABLE")
        self.assertTrue(result["pages"]["scenes/children/"]["google_canonical_matches"])
        md = m.to_markdown({"ga4": {"status": "NO_OBSERVED_ROWS"},
                            "gsc": {"status": "OBSERVED_ROWS", "url_inspection": result}})
        self.assertIn("公開URLテスト・再クロール要求・順位の保証ではありません", md)
        self.assertIn("scenes/couple/：不明", md)
        self.assertNotIn("untrusted response", md)

    def test_sitemap_status_pending_and_missing_are_not_zero(self):
        result = m.parse_sitemap_status({"path": m.SITE + "sitemap.xml",
            "isPending": True, "errors": "0", "warnings": "0",
            "lastSubmitted": "2026-11-29T11:26:00Z"})
        self.assertTrue(result["pending"])
        self.assertEqual(result["errors"], 0)
        self.assertIsNone(result["last_downloaded_utc"])
        self.assertIsNone(result["web_urls_submitted"])
        self.assertEqual(m.parse_sitemap_status({"path": "https://other.example/sitemap.xml"})["status"],
                         "UNAVAILABLE")
        result = m.parse_sitemap_status({"path": m.SITE + "sitemap.xml",
            "isPending": False, "lastDownloaded": "2026-11-29T11:28:00Z",
            "errors": "2", "contents": [{"type": "web", "submitted": "122", "indexed": "999"}]})
        self.assertFalse(result["pending"])
        self.assertEqual(result["web_urls_submitted"], 122)
        self.assertEqual(result["errors"], 2)
        self.assertNotIn("indexed", result)
        malformed = m.parse_sitemap_status({"path": m.SITE + "sitemap.xml",
            "isPending": "false", "errors": True, "warnings": "-1"})
        self.assertIsNone(malformed["pending"])
        self.assertIsNone(malformed["errors"])
        self.assertIsNone(malformed["warnings"])

    def test_sitemap_status_exact_read_only_endpoint(self):
        from urllib.parse import quote
        class Response:
            status_code = 200
            def json(self):
                return {"path": m.SITE + "sitemap.xml", "isPending": True}
        class Session:
            def get(self, endpoint, **kwargs):
                assert endpoint == (m.GSC_API + "/sites/" + quote(m.GSC_PROPERTY, safe="") +
                    "/sitemaps/" + quote(m.SITE + "sitemap.xml", safe=""))
                return Response()
        result = m.fetch_sitemap_status(Session())
        self.assertTrue(result["pending"])
        self.assertEqual(m.fetch_sitemap_status(object())["status"], "UNAVAILABLE")
        md = m.to_markdown({"ga4": {"status": "NO_OBSERVED_ROWS"},
            "gsc": {"status": "OBSERVED_ROWS", "sitemap_status": result}})
        self.assertIn("処理待ち：True", md)
        self.assertIn("エラー数：不明", md)

    def test_inventory_sitemap_rejects_foreign_duplicates_and_incomplete(self):
        def xml(paths):
            return ('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
                    ''.join('<url><loc>' + url + '</loc></url>' for url in paths) +
                    '</urlset>').encode()
        base = [m.SITE + p for p in m.PAGES]
        paths = m.parse_inventory_sitemap(xml(base + [m.SITE + "games/ito/"]))
        self.assertEqual(len(paths), 6)
        self.assertEqual(paths[-1], "games/ito/")
        for bad in (base + [base[0]], base + ["https://other.example/"],
                    base + [m.SITE + "games/ito/?x=1"], base[:-1]):
            with self.assertRaises(ValueError):
                m.parse_inventory_sitemap(xml(bad))

    def test_inventory_reuses_priority_and_stops_on_quota(self):
        class Response:
            status_code = 429
        class Session:
            def __init__(self):
                self.urls = []
            def post(self, endpoint, json, **kwargs):
                assert endpoint == m.INSPECTION_API
                assert json["siteUrl"] == m.GSC_PROPERTY
                self.urls.append(json["inspectionUrl"])
                return Response()
        session = Session()
        priority = {p: {"status": "OBSERVED", "verdict": "PASS"} for p in m.PAGES}
        paths = list(m.PAGES) + ["scenes/short/", "games/ito/"]
        with mock.patch.object(m, "read_public_inventory", return_value=paths):
            result = m.fetch_index_inventory(session, dt.date(2026, 12, 1), priority)
        self.assertEqual(session.urls, [m.SITE + "games/ito/"])
        self.assertEqual(result["counts"], {"pass": 5, "nonpass": 0, "unknown": 2})
        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(result["pages"]["scenes/short/"]["reason"], "API_AUTH_OR_QUOTA_STOP")
        self.assertEqual(result["pages"]["games/ito/"]["reason"], "API_AUTH_OR_QUOTA_STOP")

    def test_inventory_counts_observed_nonpass_separately(self):
        class Response:
            status_code = 200
            def json(self):
                return {"inspectionResult": {"indexStatusResult": {"verdict": "NEUTRAL"}}}
        class Session:
            def post(self, endpoint, json, **kwargs):
                return Response()
        priority = {p: {"status": "OBSERVED", "verdict": "PASS"} for p in m.PAGES}
        with mock.patch.object(m, "read_public_inventory", return_value=list(m.PAGES) + ["games/ito/"]):
            result = m.fetch_index_inventory(Session(), dt.date(2026, 12, 1), priority)
        self.assertEqual(result["counts"], {"pass": 5, "nonpass": 1, "unknown": 0})
        self.assertEqual(result["status"], "OBSERVED")


    def test_public_landing_aliases_only_emit_verified_canonical_paths(self):
        paths = [*m.PAGES, "games/scout/"]
        raw = {"rows": [
            row(["/kyo-bodo-jp/scenes/children"], [4]),
            row(["/kyo-bodo-jp/scenes/children/index.html"], [3]),
            row(["/kyo-bodo-jp/scenes/children/?private=secret"], [2]),
            row(["/kyo-bodo-jp/games/scout/"], [1]),
            row(["/kyo-bodo-jp"], [2]),
            row(["/kyo-bodo-jp/games/private-token/"], [5]),
            row(["(not set)"], [1])]}
        result = m.parse_organic_breakdown(raw, "landingPage", paths)
        self.assertEqual({r["label"]: r["sessions_including_tests"] for r in result["rows"]},
            {"/kyo-bodo-jp/scenes/children/": 9, "/kyo-bodo-jp/games/scout/": 1,
             "/kyo-bodo-jp/": 2, "(other site path)": 5, "(unknown landing page)": 1})
        self.assertEqual(result["path_classification_sessions"],
            {"normalized": 11, "canonical": 1, "unrecognized": 5, "missing": 1})
        self.assertNotIn("private", str(result))
        self.assertNotIn("secret", str(result))
        for foreign in ("/daily-cost-jp/", "/kyo-bodo-jp-other/", "https://evil.example/kyo-bodo-jp/"):
            self.assertEqual(m.parse_organic_breakdown({"rows": [row([foreign], [2])]},
                "landingPage", paths)["status"], "QUALITY_RESTRICTED")

    def test_unknown_path_is_not_normalized_into_known_page(self):
        paths = ["", "scenes/children/"]
        for value in ("/kyo-bodo-jp/scenes/children//", "/kyo-bodo-jp/scenes/../scenes/children/",
                      "/kyo-bodo-jp/scenes/%63hildren/", "/kyo-bodo-jp/secret/"):
            self.assertEqual(m.public_landing_label(value, paths),
                             ("(other site path)", "unrecognized"))


    def test_daily_partitions_cover_all_122_without_overlap(self):
        priority = {p: {"status": "OBSERVED", "verdict": "PASS"} for p in m.PAGES}
        paths = list(m.PAGES) + list(m.INVENTORY_FIRST) + ["games/g%d/" % n for n in range(115)]
        seen = set()
        for day in range(5):
            date = m.INVENTORY_EPOCH + dt.timedelta(days=day)
            batch, number, total = m.inventory_batch(paths, date, priority)
            self.assertEqual((number, total), (day + 1, 5))
            self.assertLessEqual(len(batch), 25)
            self.assertFalse(seen.intersection(batch))
            seen.update(batch)
            self.assertEqual(m.inventory_batch(list(reversed(paths)), date, priority)[0], batch)
            if day == 0:
                self.assertEqual(tuple(batch[:2]), m.INVENTORY_FIRST)
        self.assertEqual(seen, set(paths) - set(priority))
        self.assertEqual(m.inventory_batch(paths, m.INVENTORY_EPOCH + dt.timedelta(days=5), priority)[1], 1)

    def test_daily_snapshot_keeps_unselected_unknown(self):
        class Response:
            status_code = 200
            def json(self):
                return {"inspectionResult": {"indexStatusResult": {"verdict": "PASS"}}}
        class Session:
            def __init__(self):
                self.calls = 0
            def post(self, *args, **kwargs):
                self.calls += 1
                return Response()
        priority = {p: {"status": "OBSERVED", "verdict": "PASS"} for p in m.PAGES}
        paths = list(m.PAGES) + ["games/g%d/" % n for n in range(117)]
        session = Session()
        with mock.patch.object(m, "read_public_inventory", return_value=paths):
            result = m.fetch_index_inventory(session, m.INVENTORY_EPOCH, priority)
        self.assertEqual(session.calls, 25)
        self.assertEqual(result["counts"], {"pass": 30, "nonpass": 0, "unknown": 92})
        self.assertEqual(result["status"], "PARTIAL")
        self.assertEqual(sum(x.get("reason") == "NOT_IN_DAILY_BATCH" for x in result["pages"].values()), 92)


if __name__ == "__main__":
    import unittest
    unittest.main()
