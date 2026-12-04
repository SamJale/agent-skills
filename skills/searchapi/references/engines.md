# SearchApi engines

Every engine on the docs site, grouped by job. "needs" lists required params other than `q`: a token or id comes from the field of the same name in an earlier result. Get params from the MCP tool schema or `https://www.searchapi.io/openapi/ENGINE.yaml`. "docs only" engines have no OpenAPI file: their params are on the docs page shown, under https://www.searchapi.io.

**Web search**: `google`, `google_light`, `google_rank_tracking`, `bing`, `duckduckgo`, `duckduckgo_light`, `yahoo`, `yandex`, `baidu`, `naver`

**Google result parts**: `google_ai_overview` (needs `page_token`), `google_related_questions` (needs `next_page_token`), `google_autocomplete`, `google_forums`, `google_about_this_domain`, `google_about_this_store`, `google_place` (needs `kgmid`), `google_events`, `google_events_details` (needs `event_token`), `google_local` (docs only: `/docs/google-local-api`)

**AI answers**: `google_ai_mode`, `chatgpt`, `gemini`, `perplexity`, `bing_copilot`

**News**: `google_news`, `google_news_light`, `google_news_portal` (docs only: `/docs/google-news-portal-api`), `bing_news`

**Images and video**: `google_images`, `google_images_light`, `google_videos`, `google_videos_light`, `google_shorts` (docs only: `/docs/google-shorts-api`), `google_lens` (needs `url`), `google_reverse_image` (needs `url`), `yandex_reverse_image` (docs only: `/docs/yandex-reverse-image-api`), `bing_images`, `bing_videos`, `duckduckgo_images`, `duckduckgo_videos`

**YouTube**: `youtube`, `youtube_video` (needs `video_id`), `youtube_transcripts` (needs `video_id`), `youtube_comments` (needs `video_id`), `youtube_channel` (needs `channel_id`), `youtube_channel_videos` (needs `channel_id`), `youtube_channel_shorts` (needs `channel_id`), `youtube_channel_lives` (needs `channel_id`), `youtube_channel_posts` (needs `channel_id`), `youtube_playlist` (needs `playlist_id`), `youtube_post`, `youtube_hashtag` (needs `hashtag`), `youtube_autocomplete`, `youtube_trends` (docs only: `/docs/youtube-trends`)

**Maps and local**: `google_maps`, `google_maps_place`, `google_maps_reviews`, `google_maps_photos`, `google_maps_directions` (needs `from`, `to`), `google_maps_directions_search_along_route`, `apple_maps`, `apple_maps_places` (needs `place_ids`), `apple_maps_guides` (needs `guide_id`), `yelp_search` (needs `location`), `yelp_place` (needs `place_id`), `yelp_reviews` (needs `place_id`), `tripadvisor`, `tripadvisor_place` (needs `place_id`), `tripadvisor_reviews` (needs `place_id`), `facebook_business_page`, `facebook_business_page_reviews`

**Shopping**: `google_shopping`, `google_shopping_filters` (needs `all_filters_token`), `google_shopping_autocomplete` (docs only: `/docs/google-shopping-autocomplete-api`), `google_product` (needs `product_token`), `google_product_offers` (needs `product_token`), `google_product_reviews` (needs `product_token`), `google_product_page` (docs only: `/docs/google-product-page`), `google_product_specs` (docs only: `/docs/google-product-specifications`), `amazon_search`, `amazon_product` (needs `asin`), `amazon_offers` (needs `asin`), `amazon_bestsellers`, `amazon_categories`, `walmart_search`, `walmart_product` (needs `product_id`), `walmart_reviews` (needs `product_id`), `ebay_search`, `ebay_product`, `ebay_shipping_calculator` (needs `weight`, `length`, `width`, `height`, `ship_from_zip`), `bestbuy_search`, `bestbuy_product` (needs `product_id`), `bing_shopping`, `bing_product` (needs `product_token`), `shein_search` (docs only: `/docs/shein-search-api`), `shein_product` (docs only: `/docs/shein-product-api`), `apple_product` (needs `product_id`), `apple_product_reviews` (needs `product_id`)

**Travel**: `google_flights`, `google_flights_calendar` (needs `departure_id`, `arrival_id`, `outbound_date`), `google_flights_deals` (needs `departure_id`), `google_flights_location_search`, `google_travel_explore` (needs `departure_id`), `google_travel_explore_destination` (needs `departure_id`, `arrival_id`), `google_hotels` (needs `check_in_date`, `check_out_date`), `google_hotels_autocomplete`, `google_hotels_property` (needs `property_token`, `check_in_date`, `check_out_date`), `airbnb`, `airbnb_property`, `airbnb_property_reviews` (needs `property_id`), `airbnb_property_availability_calendar` (needs `property_id`), `airbnb_experiences`, `airbnb_experience_details` (needs `experience_id`), `booking`, `booking_autocomplete`, `booking_property` (needs `url`)

**Jobs**: `google_jobs`, `linkedin_jobs`, `linkedin_job_details` (needs `job_id`)

**Research**: `google_scholar`, `google_scholar_author`, `google_scholar_cite` (needs `data_cid`), `google_scholar_case_law` (needs `caselaw_id`), `google_patents`, `google_patents_details` (needs `patent_id`), `google_books` (docs only: `/docs/google-books-api`)

**Trends and finance**: `google_trends` (needs `data_type`), `google_trends_autocomplete`, `google_trends_trending_now`, `google_trends_trending_now_news` (needs `news_token`), `google_finance`

**Apps**: `google_play_store` (needs `store`), `google_play_product` (needs `store`, `product_id`), `apple_app_store` (needs `term`), `apple_app_store_top_charts`, `apple_app_store_top_grossing`

**Social and code**: `tiktok_search`, `tiktok_video`, `tiktok_comments`, `tiktok_transcripts`, `tiktok_profile` (needs `username`), `tiktok_profile_videos` (needs `username`), `tiktok_autocomplete`, `instagram_post` (needs `post_id`), `instagram_comments` (needs `post_id`), `instagram_profile` (docs only: `/docs/instagram-profile-api`), `github_search`, `github_profile` (needs `username`), `github_trending`, `reddit_search`, `reddit_comment_search`, `reddit_post`, `reddit_comments`, `reddit_subreddit` (needs `subreddit`), `reddit_subreddit_about` (needs `subreddit`), `reddit_user` (needs `username`), `reddit_user_comments` (needs `username`), `reddit_user_posts` (needs `username`)

**Ad libraries**: `meta_ad_library`, `meta_ad_library_page_search`, `meta_ad_library_page_info` (needs `page_id`), `meta_ad_library_ad_details`, `google_ads_transparency_center`, `google_ads_transparency_center_advertiser_search`, `google_ads_transparency_center_ad_details` (needs `advertiser_id`, `creative_id`), `google_ads_advertiser_info` (needs `advertiser_info_token`), `tiktok_ads_library`, `tiktok_ads_library_advertiser_search`, `tiktok_ads_library_ad_details` (needs `ad_id`), `linkedin_ad_library`, `linkedin_ad_library_ad_details` (needs `ad_id`), `reddit_ad_library`

**Real estate and cars**: `zillow`, `zillow_property` (needs `zpid`), `autoscout24`, `autoscout24_listing` (needs `url`)

**Any other public web page**: the Scrape API, `GET /api/v1/scrape` (needs `url`). Not an engine: see `references/scrape.md`.
