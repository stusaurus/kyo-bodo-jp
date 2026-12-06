#!/usr/bin/env python3
"""Read-only, secret-safe exact listing probe. Never follows an affiliate link."""
import argparse
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse as url
import urllib.request as request
from pathlib import Path

ENDPOINT="https://openapi.rakuten.co.jp/ichibams/api/IchibaItem/Search/20260701"
PLATFORMS=(0,2)
CODE=re.compile(r"[a-zA-Z0-9_-]+:[a-zA-Z0-9_.~-]+")
SIGNING_HOST="hb.afl.rakuten.co.jp"


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def folded(s):
    return " ".join(unicodedata.normalize("NFKC",s).casefold().split())


def safe_parts(raw,hosts,schemes=("https",)):
    if not isinstance(raw,str) or len(raw)>4096:
        return None
    try:
        p=url.urlsplit(raw)
        if p.scheme in schemes and p.netloc in hosts and p.hostname in hosts and not p.fragment:
            return p
    except ValueError:
        pass
    return None


def destination(p,code,k):
    # The numeric legacy mobile internal ID is not assumed to be the SKU.
    shop,sku=code.split(":")
    host=("item.rakuten.co.jp",) if k=="pc" else ("m.rakuten.co.jp","item.rakuten.co.jp")
    q=safe_parts(p,host,("http","https") if k=="m" else ("https","http"))
    if not q or q.query:
        return "unsafe_or_unexpected"
    parts=q.path.strip("/").split("/")
    if q.hostname=="item.rakuten.co.jp" and parts==[shop,sku]:
        return "exact_responsive_item"
    if q.hostname=="m.rakuten.co.jp" and len(parts)==3 and parts[:2]==[shop,"i"] and re.fullmatch(r"[0-9]+",parts[2]):
        return "same_shop_legacy_id_unconfirmed"
    return "not_exact_item"


def link_shape(raw,code):
    p=safe_parts(raw,(SIGNING_HOST,))
    if not p or not p.path.startswith("/hgc/"):
        return {"status":"not_official_affiliate"}
    try:
        q=url.parse_qs(p.query,strict_parsing=True,max_num_fields=32,keep_blank_values=True)
    except ValueError:
        return {"status":"invalid_query"}
    d={}
    for k in ("pc","m"):
        v=q.get(k,[])
        d[k]="absent" if not v else destination(v[0],code,k) if len(v)==1 else "ambiguous"
    # Opaque URLs and account-bearing query fields stay in memory.
    return {"status":"generated_affiliate",**d}


def check_platform(payload,code,title):
    hits=payload.get("items",payload.get("Items",[])) if isinstance(payload,dict) else []
    if not isinstance(hits,list):
        return {"status":"invalid_response"}
    rows=[]
    for x in hits:
        if isinstance(x,dict):
            r=x.get("item",x.get("Item",x))
            if isinstance(r,dict) and r.get("itemCode")==code:
                rows.append(r)
    if len(rows)!=1:
        return {"status":"ambiguous_exact_matches" if rows else "exact_item_missing"}
    row=rows[0]
    if not isinstance(row.get("itemName"),str) or folded(title) not in folded(row["itemName"]):
        return {"status":"title_evidence_missing"}
    if row.get("availability") not in (0,1,"0","1") or isinstance(row.get("availability"),bool):
        return {"status":"availability_unknown"}
    return {"status":"exact_item_response","available_observed":int(row["availability"])==1,
            "affiliate_shape":link_shape(row.get("affiliateUrl"),code)}


def fetch(code,carrier,creds):
    a,k,f=creds
    params={"applicationId":a,"affiliateId":f,"itemCode":code,"carrier":carrier,
            "format":"json","formatVersion":2,"hits":1,
            "elements":"itemCode,itemName,availability,affiliateUrl"}
    q=request.Request(ENDPOINT+"?"+url.urlencode(params),headers={
        "accessKey":k,"Origin":"https://stusaurus.github.io",
        "Referer":"https://stusaurus.github.io/kyo-bodo-jp/",
        "User-Agent":"kyo-bodo-jp-read-only-merchant-probe/1.0"})
    with request.build_opener(NoRedirect()).open(q,timeout=12) as response:
        raw=response.read(256*1024+1)
    if len(raw)>256*1024:
        raise ValueError("response too large")
    return json.loads(raw)


def run(code,title,fixture=None,op=fetch,env=None):
    if not CODE.fullmatch(code) or not isinstance(title,str) or len(title)>100 or not folded(title):
        raise ValueError("invalid exact listing inputs")
    env=os.environ if env is None else env
    result={"version":1,"item_code":code,"source":"fixture" if fixture is not None else "official_api",
            "public_link_modified":False,"verified_affiliate_click":False,"publication_gate":"hold","platforms":{}}
    creds=tuple(env.get(x,"").strip() for x in ("RAKUTEN_APPLICATION_ID","RAKUTEN_ACCESS_KEY","RAKUTEN_AFFILIATE_ID"))
    if fixture is None and not all(creds):
        result["reason"]="existing_rakuten_credentials_unavailable"
        return result,2
    for n in PLATFORMS:
        try:
            p=fixture.get(str(n),{}) if fixture is not None else op(code,n,creds)
            result["platforms"][str(n)]=check_platform(p,code,title)
        except urllib.error.HTTPError as e:
            result["platforms"][str(n)]={"status":"api_http_error","code":e.code}
        except (OSError,ValueError,TypeError):
            result["platforms"][str(n)]={"status":"unavailable"}
    responses=list(result["platforms"].values())
    exact=all(x["status"]=="exact_item_response" for x in responses)
    available=exact and all(x["available_observed"] for x in responses)
    generated=available and all(
        x["affiliate_shape"].get("status")=="generated_affiliate"
        and x["affiliate_shape"].get("pc")=="exact_responsive_item"
        and x["affiliate_shape"].get("m") in ("exact_responsive_item","same_shop_legacy_id_unconfirmed","absent")
        for x in responses)
    if fixture is not None:
        result["reason"]="fixture_not_live_evidence"
    elif not exact:
        result["reason"]="exact_api_evidence_missing"
    elif not available:
        result["reason"]="availability_not_confirmed"
    elif not generated:
        result["reason"]="generated_link_shape_unconfirmed"
    else:
        result["reason"]="device_and_rule_evidence_still_required"
    return result,0 if generated else 2


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--item-code",required=True)
    parser.add_argument("--title-evidence",required=True,help="Manually verified exact edition text from retailer/publisher")
    parser.add_argument("--fixture",type=Path,help="Synthetic carrier-keyed JSON; never treated as live")
    args=parser.parse_args(argv)
    try:
        fixture=json.loads(args.fixture.read_text()) if args.fixture else None
        if args.fixture and not isinstance(fixture,dict):
            raise ValueError("invalid fixture")
        out,code=run(args.item_code,args.title_evidence,fixture)
    except (OSError,ValueError,TypeError):
        out,code={"reason":"invalid_input_or_fixture","publication_gate":"hold"},2
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return code


if __name__=="__main__":
    sys.exit(main())
