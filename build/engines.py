"""Rebuild skills/searchapi/references/engines.md from the live SearchApi docs. Never edit that file by hand.

    python3 build/engines.py           rewrite the file
    python3 build/engines.py --check   exit 1 when the file is out of date with the live docs

Reads public pages only, no key: the docs sidebar, each engine's docs page and its OpenAPI file.
A new engine on the docs site stops the run until it is placed in GROUPS. Standard library only.
"""
import concurrent.futures
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "skills", "searchapi", "references", "engines.md")
BASE = "https://www.searchapi.io"
NOT_ENGINES = {"account-api", "locations-api", "scrape-api", "search-analytics-api", "search-history-api"}
GROUPS = [
    ("Web search", "google google_light google_rank_tracking bing duckduckgo duckduckgo_light yahoo yandex baidu naver "
     "brave brave_resolve seznam so360 sogou"),
    ("Google result parts", "google_ai_overview google_related_questions google_autocomplete google_forums "
     "google_about_this_domain google_about_this_store google_place google_events google_events_details "
     "google_local google_sports google_resolve"),
    ("AI answers", "google_ai_mode chatgpt gemini bing_copilot brave_ai_mode duck_ai meta_ai yahoo_scout baidu_ai_mode "
     "naver_ai_mode yandex_ai_overview"),
    ("News", "google_news google_news_light google_news_portal bing_news baidu_news duckduckgo_news naver_news "
     "yahoo_news"),
    ("Images and video", "google_images google_images_light google_images_related_content google_videos google_videos_light "
     "google_shorts google_lens google_reverse_image yandex_reverse_image bing_images bing_videos "
     "duckduckgo_images duckduckgo_videos naver_images yahoo_images yahoo_videos yandex_images "
     "yandex_videos dailymotion_video rumble_video niconico_video"),
    ("YouTube", "youtube youtube_video youtube_transcripts youtube_comments youtube_channel youtube_channel_videos "
     "youtube_channel_shorts youtube_channel_lives youtube_channel_posts youtube_playlist youtube_post "
     "youtube_hashtag youtube_autocomplete youtube_trending_shorts"),
    ("Maps and local", "google_maps google_maps_place google_maps_reviews google_maps_photos google_maps_photo_meta "
     "google_maps_posts google_maps_contributor_reviews google_maps_autocomplete google_maps_directions "
     "google_maps_directions_search_along_route google_local_services google_place_products bing_maps "
     "duckduckgo_maps apple_maps apple_maps_places apple_maps_guides yelp_search yelp_place yelp_reviews "
     "yellowpages_search yellowpages_place tripadvisor tripadvisor_place tripadvisor_reviews "
     "facebook_business_page facebook_business_page_reviews"),
    ("Shopping", "google_shopping google_shopping_light google_shopping_filters google_shopping_autocomplete "
     "google_product google_product_offers google_product_reviews google_product_page amazon_search "
     "amazon_autocomplete amazon_product amazon_offers amazon_stock amazon_deals amazon_bestsellers "
     "amazon_book_charts amazon_categories amazon_store amazon_author amazon_reviewer amazon_wishlist "
     "walmart_search walmart_autocomplete walmart_product walmart_product_sellers walmart_reviews "
     "ebay_search ebay_autocomplete ebay_product ebay_seller ebay_shipping_calculator bestbuy_search "
     "bestbuy_product target_search target_product costco_search home_depot_search home_depot_product "
     "home_depot_reviews kroger_product bing_shopping bing_product naver_shopping shein_search "
     "shein_product temu_search tiktok_shop_search tiktok_shop_product shopify_products shopify_product "
     "shopify_collections alibaba_search aliexpress_search aliexpress_product aliexpress_product_reviews "
     "aliexpress_store_products coupang_search coupang_product flipkart_search flipkart_product "
     "myntra_search lazada_search lazada_product rakuten_search mercari_jp_search idealo_search "
     "geizhals_search vinted_search vinted_product vinted_seller craigslist_search facebook_marketplace "
     "facebook_marketplace_item"),
    ("Travel", "google_flights google_flights_calendar google_flights_deals google_flights_location_search "
     "google_travel_explore google_travel_explore_destination google_hotels google_hotels_autocomplete "
     "google_hotels_property google_hotels_photos google_hotels_price_calendar airbnb airbnb_property "
     "airbnb_property_reviews airbnb_property_availability_calendar airbnb_experiences "
     "airbnb_experience_details booking booking_autocomplete booking_property booking_reviews "
     "expedia_hotels kayak_flights kayak_hotels skyscanner_flights skyscanner_flights_itinerary "
     "skyscanner_hotels skyscanner_car_hire ryanair_flights ryanair_flight"),
    ("Jobs", "google_jobs google_jobs_listing linkedin_jobs linkedin_job_details indeed_jobs indeed_salaries "
     "indeed_company_reviews indeed_company_salaries glassdoor_reviews ziprecruiter_jobs ziprecruiter_job "
     "ziprecruiter_company naukri_jobs seek_jobs seek_job hellowork_jobs bdjobs_jobs greenhouse_jobs "
     "greenhouse_job"),
    ("Research", "google_scholar google_scholar_author google_scholar_cite google_scholar_case_law google_patents "
     "google_patents_details google_books google_dataset_search google_dataset_info openalex_search "
     "kaggle_dataset_search kaggle_dataset kaggle_notebook_search kaggle_notebook wikipedia_search "
     "wikipedia_article wayback_captures"),
    ("Trends and finance", "google_trends google_trends_autocomplete google_trends_trending_now google_trends_trending_now_news "
     "google_finance google_finance_markets tradingview_symbol_search polymarket_events polymarket_event"),
    ("Apps", "google_play_store google_play_product apple_app_store apple_app_store_top_charts "
     "apple_app_store_top_grossing apple_product apple_product_reviews"),
    ("Reviews", "trustpilot_reviews capterra_reviews reviews_io_reviews smartcustomer_reviews "
     "shopify_app_store_reviews"),
    ("Social and code", "tiktok_search tiktok_video tiktok_comments tiktok_transcripts tiktok_profile tiktok_profile_videos "
     "tiktok_profile_collections tiktok_profile_playlists tiktok_profile_followers "
     "tiktok_profile_following tiktok_profile_live tiktok_profile_region tiktok_autocomplete "
     "tiktok_hashtag tiktok_music tiktok_music_videos tiktok_playlist tiktok_collection tiktok_explore "
     "tiktok_trending tiktok_short_drama instagram_post instagram_comments instagram_profile "
     "instagram_hashtag instagram_highlight facebook_post facebook_comments facebook_video_search "
     "facebook_transcripts facebook_group facebook_group_posts facebook_profile_posts "
     "facebook_profile_photos facebook_profile_reels facebook_profile_events facebook_event "
     "facebook_events facebook_events_search facebook_location_search x_profile pinterest_search "
     "linkedin_people linkedin_top_content reddit_search reddit_comment_search reddit_post reddit_comments "
     "reddit_subreddit reddit_subreddit_about reddit_user reddit_user_comments reddit_user_posts "
     "hacker_news_search hacker_news_item kick_channel kick_video github_search github_profile "
     "github_repository github_trending"),
    ("Entertainment", "imdb_search letterboxd_search justwatch_search goodreads_search goodreads_book genius_search "
     "deezer_search shazam_search steam_search steam_game steam_reviews steam_news"),
    ("Ad libraries", "meta_ad_library meta_ad_library_page_search meta_ad_library_page_info meta_ad_library_ad_details "
     "google_ads_transparency_center google_ads_transparency_center_advertiser_search "
     "google_ads_transparency_center_ad_details google_ads_advertiser_info tiktok_ads_library "
     "tiktok_ads_library_advertiser_search tiktok_ads_library_ad_details linkedin_ad_library "
     "linkedin_ad_library_ad_details"),
    ("Real estate and cars", "zillow zillow_property zillow_agents zillow_agent_profile redfin_search redfin_property "
     "realtor_search autoscout24 autoscout24_listing autotrader_search autotrader_listing "
     "autotrader_uk_search cargurus_search mobile_de_search"),
]
HEAD = """# SearchApi engines

Every engine on the docs site, grouped by job and built from the live docs by `build/engines.py`. "needs" lists required params other than `q`: a token or id comes from the field of the same name in an earlier result. Get params from the MCP tool schema or `https://www.searchapi.io/openapi/ENGINE.yaml`. "docs only" engines have no OpenAPI file: their params are on the docs page shown, under https://www.searchapi.io."""
TAIL = "**Any other public web page**: the Scrape API, `GET /api/v1/scrape` (needs `url`). Not an engine: see `references/scrape.md`."
ENGINE_REF = re.compile(r"""engine(?:=|&quot;\s*:\s*&quot;|"\s*:\s*"|'\s*:\s*')([a-z0-9_]+)""")


def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "searchapi-skills-build"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return ""
        raise


def engine_of(slug, page):
    """The engine a docs page documents: the one named after the page, else the one it names most."""
    found = ENGINE_REF.findall(page)
    if not found:
        return None
    want = re.sub(r"-api$", "", slug).replace("-", "_")
    return want if want in found else max(set(found), key=found.count)


def keys_at(lines, start, step, col):
    """Sibling keys of a YAML parameter object, scanning from start in direction step."""
    keys = {}
    for j in range(start, len(lines) if step > 0 else -1, step):
        s = lines[j]
        if not s.strip():
            continue
        lead = len(s) - len(s.lstrip(" "))
        item = s.lstrip().startswith("- ") and lead == col - 2
        if lead == col or (item and step < 0):
            k = re.match(r"\s*(?:- )?(\w+):\s*(.*)$", s)
            if k:
                keys[k.group(1)] = k.group(2).strip().strip("\"'")
            if item:
                break
        elif lead < col or item:
            break
    return keys


def needs(spec):
    """Required query or path params other than engine, api_key and q (inline or under components)."""
    lines = spec.replace("\r", "").split("\n")
    out = []
    for i, line in enumerate(lines):
        m = re.match(r"(\s*)(- )?name:\s*[\"']?([\w\[\]]+)[\"']?\s*$", line)
        if not m:
            continue
        col = len(m.group(1)) + (2 if m.group(2) else 0)
        keys = keys_at(lines, i + 1, 1, col)
        if not m.group(2):
            keys.update(keys_at(lines, i - 1, -1, col))
        name = m.group(3)
        if keys.get("in") in ("query", "path") and keys.get("required", "").lower() == "true" \
                and name not in ("engine", "api_key", "q") and name not in out:
            out.append(name)
    return out


def live():
    slugs = sorted(set(re.findall(r'href="/docs/([\w-]+)"', get("/docs/google"))) - NOT_ENGINES)
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        pages = dict(zip(slugs, pool.map(lambda s: get("/docs/" + s), slugs)))
        engines = {}
        for slug in slugs:
            e = engine_of(slug, pages[slug])
            if e:
                engines.setdefault(e, slug)
        specs = dict(zip(engines, pool.map(lambda e: get("/openapi/%s.yaml" % e), engines)))
    return engines, specs


def entry(e, slug, spec):
    if not re.match(r"(---\n)?openapi:", spec):
        return "`%s` (docs only: `/docs/%s`)" % (e, slug)
    if re.search(r"(?m)^\s+post:\s*$", spec) and not re.search(r"(?m)^\s+get:\s*$", spec):
        return "`%s` (POST with a JSON body)" % e
    need = needs(spec)
    return "`%s`" % e + (" (needs %s)" % ", ".join("`%s`" % n for n in need) if need else "")


def render(engines, specs):
    listed = [e for _, names in GROUPS for e in names.split()]
    new, gone = sorted(set(engines) - set(listed)), sorted(set(listed) - set(engines))
    twice = sorted({e for e in listed if listed.count(e) > 1})
    if new or gone or twice:
        raise SystemExit("engines.py: place new engines in GROUPS, drop gone ones\n  new: %s\n  gone: %s\n  listed twice: %s"
                         % (" ".join(new), " ".join(gone), " ".join(twice)))
    parts = [HEAD] + ["**%s**: %s" % (g, ", ".join(entry(e, engines[e], specs[e]) for e in names.split()))
                      for g, names in GROUPS] + [TAIL]
    return "\n\n".join(parts) + "\n"


def main():
    text = render(*live())
    if "--check" in sys.argv:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text:
                raise SystemExit("engines.py: references/engines.md is out of date with the live docs: run python3 build/engines.py")
        print("engines: ok (%d)" % sum(len(n.split()) for _, n in GROUPS))
        return
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d engines)" % (os.path.relpath(OUT, ROOT), sum(len(n.split()) for _, n in GROUPS)))


if __name__ == "__main__":
    main()
