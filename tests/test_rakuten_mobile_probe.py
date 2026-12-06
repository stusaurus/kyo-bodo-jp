from urllib.error import HTTPError
from urllib.parse import quote
from scripts.probe_rakuten_mobile import check_platform,link_shape,run

SKU="treasure-village:saboteur1"
PC="https://item.rakuten.co.jp/treasure-village/saboteur1/"
M="http://m.rakuten.co.jp/treasure-village/i/10000232/"
TITLE="お邪魔者 日本語版"

def signed(pc=PC,m=M):
    return "https://hb.afl.rakuten.co.jp/hgc/synthetic-secret/"+"?pc="+quote(pc,safe="")+"&m="+quote(m,safe="")+"&fake=do-not-print-me"

def offer(href=None,code=SKU,title=TITLE,availability=1):
    return {"Items":[{"Item":{"itemCode":code,"itemName":title,"availability":availability,"affiliateUrl":href or signed()}}]}

def test_exact_both_platforms_is_still_not_mobile_publication_proof():
    out,code=run(SKU,TITLE,{"0":offer(),"2":offer()},env={})
    assert code==0 and out["publication_gate"]=="hold" and out["reason"]=="fixture_not_live_evidence"
    assert out["platforms"]["2"]["affiliate_shape"]=={
       "status":"generated_affiliate","pc":"exact_responsive_item","m":"same_shop_legacy_id_unconfirmed"}
    assert "do-not-print-me" not in str(out) and "synthetic-secret" not in str(out)
    assert out["verified_affiliate_click"] is False

def test_wrong_sku_ambiguous_wrong_edition_and_unknown_stock_are_not_exact():
    for payload,want in (
       (offer(code="treasure-village:saboteur2"),"exact_item_missing"),
       (offer(title="お邪魔者 拡張"),"title_evidence_missing"),
       (offer(availability=True),"availability_unknown"),
       ({"Items":offer()["Items"]*2},"ambiguous_exact_matches"),
       ({"Items":False},"invalid_response"),
    ):
        assert check_platform(payload,SKU,TITLE)["status"]==want

def test_link_shapes_never_accept_wrong_shop_misleading_host_or_ambiguous_query():
    assert link_shape(signed(m="https://item.rakuten.co.jp/another-shop/saboteur1/"),SKU)["m"]=="not_exact_item"
    assert link_shape(signed(m="https://m.rakuten.co.jp@other.example/treasure-village/i/10000232"),SKU)["m"]=="unsafe_or_unexpected"
    assert link_shape(signed().replace("&fake=","&pc="),SKU)["pc"]=="ambiguous"
    assert link_shape(signed().replace("hb.afl.rakuten.co.jp","hb.afl.rakuten.co.jp.example"),SKU)["status"]=="not_official_affiliate"

def test_unavailable_credentials_never_attempt_request():
    def fail(*_): raise AssertionError("no network")
    out,code=run(SKU,TITLE,op=fail,env={})
    assert code==2 and out["platforms"]=={} and out["reason"]=="existing_rakuten_credentials_unavailable"

def test_live_adapter_requests_only_exact_pc_and_smartphone_and_redacts_http_error():
    calls=[]
    def mocked(code,n,keys):
        calls.append((code,n))
        if n==2:
            raise HTTPError("https://example.invalid?secret=do-not-print-me",503,"secret",None,None)
        return offer()
    out,code=run(SKU,TITLE,op=mocked,env={x:"do-not-print-me" for x in
      ("RAKUTEN_APPLICATION_ID","RAKUTEN_ACCESS_KEY","RAKUTEN_AFFILIATE_ID")})
    assert calls==[(SKU,0),(SKU,2)] and code==2
    assert out["platforms"]["2"]=={"status":"api_http_error","code":503}
    assert "do-not-print-me" not in str(out)


def test_live_no_stock_or_mismatching_destinations_keep_the_distinct_blocker():
    creds={x:"present" for x in ("RAKUTEN_APPLICATION_ID","RAKUTEN_ACCESS_KEY","RAKUTEN_AFFILIATE_ID")}
    for abnormal,reason in (
       (offer(availability=0),"availability_not_confirmed"),
       (offer(href=signed(pc="https://item.rakuten.co.jp/another-shop/saboteur1/")),"generated_link_shape_unconfirmed"),
    ):
        r,code=run(SKU,TITLE,op=lambda item,c,auth: abnormal if c==2 else offer(),env=creds)
        assert code==2 and r["reason"]==reason and r["publication_gate"]=="hold"
