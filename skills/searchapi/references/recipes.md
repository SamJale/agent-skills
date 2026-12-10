# SearchApi task recipes

Read only the recipe for the task. Calls are written as `ENGINE param=value`: pass them as MCP tool params, or as curl `-d` params with `engine=ENGINE`.

## Contents

- Evidence rules
- Real URLs for Google links
- Where a site ranks
- Keyword and content research
- Competitor share of search
- Brand visibility in AI answers
- News and brand monitoring
- Local lead list
- Price comparison
- Ad research

## Evidence rules

- Every row carries its source URL (places: `website`) and the date of the search. A `google.com/goto` link is not a source URL: resolve it first.
- Report what the data shows, never why. No search volume or traffic estimates: SearchApi returns results, not analytics.
- Name the scope: engine, `gl`, `hl`, `location`, depth, samples. "Not in the top 100 for gl=uk" is a finding. "Does not rank" is not.
- Anything you could not measure goes in a short "Not checked" list, never into the findings.

## Real URLs for Google links

Google wraps most result links, and many AI Overview and AI Mode citations, in `google.com/goto` redirects that only open inside a Google session. To name the site, read `domain` or `displayed_link`. For the real URL, send the rows' `link_token`s to the free `google_resolve` engine: a POST with a JSON body, up to 25 rows a call (a GET returns 400).

```bash
jq -c '{engine: "google_resolve", results: [.organic_results[] | select(.link_token) | {link_token, id: (.position|tostring)}][:25]}' /tmp/searchapi-1.json > /tmp/resolve-1.json
curl -s --max-time 120 https://www.searchapi.io/api/v1/search -H "@$HOME/.config/searchapi/auth" \
  -H 'Content-Type: application/json' --data @/tmp/resolve-1.json | jq -c '.results[] | {id, link, error}'
```

Rows come back in the order sent, with your fields and the real `link`. Send a row that still has a `link_token` and no `error` again after `retry_after` seconds; a row with an `error` won't resolve. For AI citations, build the list from `ai_overview.reference_links[]` (`google`) or `reference_links[]` (`google_ai_mode`), with `index` as the id. `google_news` needs none of this: send `link=resolved`. With MCP only, name sites from `domain` or `displayed_link`.

## Where a site ranks

`google_rank_tracking q="running shoes" gl=uk hl=en` returns up to 100 rows in one call. Match on `organic_results[].domain`, never `link`: most links are `google.com/goto` redirects, and video rows have no `domain`. `position` is the rank. Get the ranking URL from the row's `link_token` (Real URLs for Google links). SERP features (AI Overview, ads, local pack) need `google`. Report the rank or "not in top 100", the ranking URL and the 3 domains above it.

## Keyword and content research

Suggestions: `google_autocomplete`. Questions: `related_questions` in a `google` result, each opened with `google_related_questions next_page_token=...`. Real threads: `google_forums`. Report phrases and questions with the engine each came from. No volumes or difficulty: SearchApi has none.

## Competitor share of search

One `google_rank_tracking q=KEYWORD gl=us hl=en num=10` per keyword. Count, per domain, the keywords where it is in the top 10 and its best position. Report domain, keywords in top 10, share, best position, sorted by share.

## Brand visibility in AI answers

1. Same `q` on `google_ai_mode`, `chatgpt`, `gemini`, `bing_copilot`, 3 samples each. Add `google` for the AI Overview. State the call count first (12 to 13).
2. Per answer: is the brand named in `markdown` (mentioned), and is its domain in `reference_links[].link` (cited)? ChatGPT also lists its sources in `web_results[].link`: count those too. Resolve Google `goto` citations before you match domains.
3. List the domains cited most across all answers: those are the pages to be on.

Report one row per engine: mentioned (x of 3), cited (x of 3), top cited domains. "Not cited in 3 samples", never "never cited".

More AI engines take the same `q` and return the same fields (`markdown`, `reference_links`, `web_results`): `brave_ai_mode`, `duck_ai`, `meta_ai`, `yahoo_scout`, and for those markets `baidu_ai_mode`, `naver_ai_mode` and `yandex_ai_overview`. Add the ones the user names, 3 samples each, and count them in the call total.

## News and brand monitoring

`google_news q="Acme" gl=us hl=en time_period=last_week sort_by=most_recent link=resolved`, plus `google_forums` for discussions. Dedupe by `link`, sort by `iso_date`. Quote sources, never a sentiment score. On a repeat check, report only links not seen last time.

## Local lead list

`google_maps q="plumbers in Norwich" gl=uk hl=en`, then `page=2`, `page=3` until a page is empty or repeats. Dedupe `local_results` by `place_id`, then filter (rating, phone, website). Reviews for a short list only: `google_maps_reviews place_id=ID`. Say how many pages you read. A missing phone or website stays blank.

## Price comparison

`google_shopping q="airpods pro" gl=us hl=en`, then for the top matches `google_product_offers product_token=TOKEN gl=us hl=en`: its total price includes delivery. Amazon side: `amazon_search q="airpods pro" amazon_domain=amazon.com`. Check titles are the same model (used, refurbished and bundles mix in). Report seller, price, delivery, total, link and when you checked.

## Ad research

Meta: `meta_ad_library q="Acme" country=US active_status=active` (one advertiser: find its `page_id` with `meta_ad_library_page_search`). Google: `google_ads_transparency_center domain=acme.com region=US`, ad text per ad from `google_ads_transparency_center_ad_details`. TikTok: `tiktok_ads_library q="Acme" country=all time_period=YYYY-MM-DD..YYYY-MM-DD`. Counts are what the library shows, never spend.
