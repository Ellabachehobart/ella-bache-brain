# Tracking specification – ellabachehobart.com.au

Booking happens on ellabache.com.au, so conversions are clicks and taps on the Hobart site. Google Tag Manager (GTM-NGHBTJ5) is already on the current site: confirm access. GA4 property 379022137 (Ella Bache Hobart) is connected.

## Events (mark book_click and phone_click as GA4 key events)
| Event | Fires when | Parameters |
|---|---|---|
| book_click | A link to the booking page is clicked (URL contains ellabache.com.au/pages/hobart) | page, service, hub, button_position, special (if any) |
| phone_click | Any tel: link is tapped | page, button_position |
| directions_click | Directions or map link clicked | page |
| picker_select | Homepage concern picker option chosen | concern |
| filter_select | Facial outcome chip chosen | outcome |
| details_open | Facial Details opened | facial |
| homecare_click | A Continue at home or After your facial link is clicked | facial, destination |
| offer_click | A special card, bar or tag is clicked | special, placement |
| journal_related_click | Related treatments link clicked in a Journal article | article, pillar, destination |
| review_button_click | Leave a review button clicked | page |
| concern_card_click | Concern card on Skin Solutions clicked | concern |

## Implementation notes
- Build with GTM click triggers (link URL contains, tel:, custom data attributes on buttons such as data-service and data-hub). Add the data attributes in the page templates.
- Use consistent button wording (Book online, Call us) so triggers stay simple.
- The site platform is unknown: check whether custom code, GTM and data attributes can be added before choosing the build route.
- Link Search Console to GA4 and verify the domain property.
- Add UTM parameters to the Google Business Profile website and booking links (for example utm_source=google, utm_medium=organic, utm_campaign=gbp) so profile traffic is separated in GA4. Check with head office before changing the profile link.
- Test every event in GTM preview and GA4 DebugView before launch.

## KPIs and reporting
Monthly: Search Console clicks, impressions and position for priority terms; GA4 organic sessions, book_click, phone_click; Google profile calls, website clicks, directions, new reviews; social clicks and posting cadence; Journal article views and journal_related_click; homecare_click as a share of book_click (book clicks must not fall). Compare to the Sept 2026 baseline in Project-Overview-and-Decisions.md.
