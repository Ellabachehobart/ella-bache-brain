# Data pulling playbook (Windsor.ai / Metricool)

1. Load tools with tool_search (e.g. "Windsor get_connectors get_data get_fields"). Call `get_connectors` to confirm accounts.
2. Always call `get_fields` before `get_data`. For large connectors, pass a short guessed `fields` list to get just those definitions.
3. If a tool returns "No approval received", ask the user to approve the permission prompt, then retry once.
4. Windows: `date_preset` such as `last_3m`; use `last_12m`/`last_year` for trends.

## Known-good pulls
- Search Console (`searchconsole`): fields `query, clicks, impressions, ctr, position`; also `page` or `pagepath` for URL-level data. Output can be very long; add filters (e.g. impressions > 20) or group by `page`. Fields also include `device`, `country`, `branded_vs_nonbranded`.
- GA4 (`googleanalytics4`): `source, medium, sessions, users, conversions` (conversions = key events). Extra field IDs must be verified with get_fields.
- Google Business Profile (`google_my_business`): `impressions, call_clicks, website_clicks, direction_requests, business_bookings`; profile details: `location_website_uri, location_primary_category_name, review_total_count, review_average_rating_total, location_service_items`; also `search_keyword, search_keyword_value` (profile search terms), review and post fields.
- Instagram (`instagram`): `media_caption, media_product_type, media_like_count, media_comments_count, media_reach, media_saved, media_shares, media_views, followers_count`.
- Facebook (`facebook_organic`): `post_message, post_created_time, post_impressions, post_clicks, page_fans` (other field IDs unverified).
- Not yet pulled: TikTok, YouTube, Metricool analytics (needs brand ID from getBrandSettings), GBP search keywords and reviews.

## Do next time
- Pull GBP `search_keyword` data and review text (themes to reuse on pages).
- Pull Search Console by `page` to build the redirect/keep list.
- Compare quarter on quarter once tracking events exist.
