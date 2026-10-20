# SearchApi task recipes

Read only the recipe for the user's task. Each one gives the calls, the fields to `pick`, the report shape and the claims the data cannot back. Commands are script calls (`python3 scripts/searchapi.py` plus the line shown). On MCP, call the matching tool with the same params. Check each engine's params once with `params ENGINE`.

## Contents

- Evidence rules
- Where a site ranks
- Keyword and content research
- Competitor share of search
- Brand visibility in AI answers
- News and brand monitoring
- Local lead list
- Price comparison
- Flights and hotels
- Ad research
- Research with sources

## Evidence rules

- Every row in a report carries its source `link` (places: `website`) and the date of the search.
- Report what the data shows, never why. No "ranks because of backlinks", no search volume, no traffic estimates: SearchApi returns results, not analytics.
- Name the scope: engine, `gl`, `hl`, `location`, depth checked, number of samples. "Not in the top 100 for gl=uk" is a finding. "Does not rank" is not.
- Anything a recipe cannot measure goes in a short "Not checked" list at the end, never into the findings.

## Where a site ranks

Ask: "Where does example.com rank for running shoes in the UK?"

1. One call for 100 rows: `google_rank_tracking q="running shoes" gl=uk hl=en`
2. `pick ID --fields 'organic_results:position,domain,link'` and find the domain. Rows are in order, so `position` is the rank.
3. SERP features (AI Overview, ads, local pack, questions) need `google`: `google q="running shoes" gl=uk hl=en`, then list its top-level keys.

Report: keyword, rank or "not in top 100", ranking URL, top 3 domains above it. Several keywords: one `batch` file, one line per keyword.

## Keyword and content research

Ask: "What do people ask about standing desks?"

1. Suggestions: `google_autocomplete q="standing desk" gl=us hl=en`, field `suggestions:value`.
2. Questions: `google q="standing desk" gl=us hl=en`, field `related_questions`. Each question carries a `next_page_token`: pass it to `google_related_questions` for the questions it opens.
3. Real threads: `google_forums q="standing desk" gl=us hl=en`, fields `organic_results:title,link,source`.
4. What Google's AI says: the `google` result's `ai_overview` (Rule 5 in SKILL.md).

Report: a table of phrases and questions with the engine each came from. No volumes or difficulty scores: SearchApi has none.

## Competitor share of search

Ask: "Who shows up most for our 20 keywords?"

1. A file with one `google_rank_tracking q="KEYWORD" gl=us hl=en num=10` line per keyword, then `batch FILE`.
2. `pick` each raw file for `organic_results:position,domain`.
3. Count, per domain, the keywords where it is in the top 10 and its best position.

Report: domain, keywords in top 10, share of keywords, best position, sorted by share. Say the keyword set and country. Ads are a separate question: see Ad research.

## Brand visibility in AI answers

Ask: "Is our brand cited by ChatGPT, Gemini and Google AI Mode for best crm?"

1. Same `q` on each engine, 3 samples each (answers vary run to run, so Rule 1 allows this): `google_ai_mode q="best crm" gl=us hl=en`, `chatgpt q="best crm"`, `gemini q="best crm"`, `perplexity q="best crm"`, `bing_copilot q="best crm"`. Add `google q="best crm" gl=us hl=en` for the AI Overview.
2. Per answer: is the brand named in `markdown` (mentioned), and is the brand's domain in `reference_links[].link` (cited)?
3. List the domains cited most across all answers: those are the pages to be on.

Report: one row per engine, columns mentioned (x of 3), cited (x of 3), position of first mention, top cited domains. 15 to 18 calls: state the count first (Rule 8). "Not cited in 3 samples" is the claim, never "never cited".

## News and brand monitoring

Ask: "What was said about Acme this week?"

1. `google_news q="Acme" gl=us hl=en time_period=last_week sort_by=most_recent link=resolved`, fields `organic_results:title,link,source,iso_date`.
2. Discussions: `google_forums q="Acme" gl=us hl=en time_period=last_week`.
3. Dedupe by `link`, sort by `iso_date`.

Report: date, source, title, link, one line on what it says. Quote, never paraphrase into a sentiment score. For a repeat check, keep the last run's links and report only new ones.

## Local lead list

Ask: "Plumbers in Norwich with a phone number and rating 4.5+"

1. `google_maps q="plumbers in Norwich" gl=uk hl=en`, then `page=2`, `page=3` until a page is empty or repeats.
2. `pick` `local_results:title,phone,website,rating,reviews,address,place_id`. Dedupe by `place_id`, then filter.
3. Reviews for a short list only: `google_maps_reviews place_id=ID sort_by=newest`.

Report: a table, one row per place, in the user's filter order. Say how many pages were read. Missing phone or website stays blank, never guessed.

## Price comparison

Ask: "Cheapest AirPods Pro in the US, with delivery"

1. `google_shopping q="airpods pro" gl=us hl=en sort_by=price_low_to_high`, fields `shopping_results:title,extracted_price,seller,product_token`.
2. For the top matches: `google_product_offers product_token=TOKEN gl=us hl=en`, fields `offers:merchant,extracted_total_price,link`. The total includes delivery.
3. Amazon side: `amazon_search q="airpods pro" amazon_domain=amazon.com`, fields `organic_results:title,extracted_price,asin,link`.

Report: product, seller, price, delivery, total, link, checked at. Check titles match the same model before comparing: used, refurbished and bundles sit in the same results.

## Flights and hotels

Ask: "Cheapest London to Lisbon return next month"

1. Cheapest dates first: `google_flights_calendar departure_id=LHR arrival_id=LIS outbound_date=YYYY-MM-DD return_date=YYYY-MM-DD` (prices for the days around them. `outbound_date_start` and `outbound_date_end` widen the range)
2. Then the day: `google_flights departure_id=LHR arrival_id=LIS outbound_date=YYYY-MM-DD return_date=YYYY-MM-DD sort_by=price`. A round trip shows outbound legs first: pass a `departure_token` for return legs, then `booking_token` for booking options.
3. Stays: `google_hotels q="Lisbon" check_in_date=YYYY-MM-DD check_out_date=YYYY-MM-DD sort_by=lowest_price`, or `airbnb q="Lisbon" check_in_date=YYYY-MM-DD check_out_date=YYYY-MM-DD`.

Report: dates, airline, stops, duration, price with currency, checked at. Prices move: say they are a snapshot.

## Ad research

Ask: "What ads is Acme running?"

1. Meta: `meta_ad_library q="Acme" country=US active_status=active`. For one advertiser, find its `page_id` with `meta_ad_library_page_search` first.
2. Google: `google_ads_transparency_center domain=acme.com region=US`. Ad text needs `google_ads_transparency_center_ad_details` per ad.
3. TikTok: `tiktok_ads_library q="Acme" country=all time_period=YYYY-MM-DD..YYYY-MM-DD` (start on or after 2022-10-01).

Report: platform, ad id, first and last seen, format, text or "no text listed", link. Counts are what the library shows, never spend.

## Research with sources

Ask: "Summarise the evidence on X"

1. Web: `google_light q="X" gl=us hl=en`. Academic: `google_scholar q="X" as_ylo=2022`. Patents: `google_patents q="X"`. Talks: `youtube q="X"`, then `youtube_transcripts video_id=ID`.
2. Open only the sources you cite. Two to five calls usually answer it: plan them first (Rule 1).

Report: claims, each with its link. Say where sources disagree. Mark anything from a single source.
