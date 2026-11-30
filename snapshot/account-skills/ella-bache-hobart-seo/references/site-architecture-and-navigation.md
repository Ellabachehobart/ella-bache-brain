> Note: partly superseded by `price-first-design.md` (tile hubs, price menus, about 12 pages). The navigation logic and per-page elements below still apply where they do not conflict.

# Site architecture, navigation flow and page elements

Goal: move visitors from search, Google Business Profile and social into the right page, then to a booking click or phone call. Bookings happen on ellabache.com.au (not controllable), so every page persuades and hands off to the Book button or phone number. The Skin Journal feeds the hubs with trust and informational traffic.

## Site structure
```
Home
├── Skin Solutions (The Core)
│   ├── Skin care hub
│   ├── Facials hub (Hydrafacial, Microdermabrasion)
│   ├── IPL/SHR pigmentation and rejuvenation
│   ├── SHR/IPL hair reduction
│   └── Skin consultation
├── Beauty Rituals (The Enhancements)
│   ├── Waxing hub (face and body)
│   ├── Lashes (lift, tint, extensions)
│   └── Manicure and pedicure
├── Events and Bridal (The Experiences)
│   ├── Bridal
│   ├── Event facial
│   ├── Spray tan
│   └── Makeup
├── Skin Journal (three pillars)
└── Team and Reviews
```
Rules: use The Core / The Enhancements / The Experiences as hub subtitles, not menu labels; keep or redirect waxing and eyelash extension URLs; SHR/IPL hair reduction sits under Skin Solutions with a strong cross-link from Waxing (revisit if the owner prefers Beauty Rituals).

Header menu: Skin Solutions, Beauty Rituals, Events and Bridal, Skin Journal, Team and Reviews, Book Now button + tap-to-call number.

## Navigation flow (Mermaid)
```mermaid
flowchart TD
    subgraph ENTRY["How customers arrive"]
        G1["Google service searches:<br>facial, hydrafacial, pigmentation,<br>waxing, lashes, hair removal Hobart"]
        G2["Google Business Profile<br>and Maps"]
        G3["Instagram and Facebook"]
        G4["Brand search:<br>ella bache hobart"]
        G5["Informational searches:<br>skin questions"]
    end

    HOME["Home / Hobart location"]
    TEAM["Team and reviews"]

    subgraph SOLUTIONS["Skin Solutions - The Core"]
        SKIN["Skin care hub"]
        FAC["Facials hub"]
        HYD["Hydrafacial"]
        MICRO["Microdermabrasion"]
        IPL["IPL/SHR pigmentation<br>and rejuvenation"]
        HAIR["SHR/IPL hair reduction"]
        CONSULT["Skin consultation"]
    end

    subgraph RITUALS["Beauty Rituals - The Enhancements"]
        RIT["Beauty Rituals hub"]
        WAX["Waxing hub"]
        LASH["Lashes: lift, tint,<br>extensions"]
        NAILS["Manicure and pedicure"]
    end

    subgraph EVENTS["Events and Bridal - The Experiences"]
        EVT["Events and Bridal hub"]
        BRIDAL["Bridal"]
        EVFAC["Event facial"]
        SPRAY["Spray tan"]
        MAKEUP["Makeup"]
    end

    subgraph JOURNAL["Skin Journal"]
        JIDX["Journal index"]
        J1["The Science of Skin"]
        J2["In My Own Skin"]
        J3["Climate and Lifestyle"]
    end

    subgraph EXIT["Conversion points"]
        BOOK["Book online on<br>ellabache.com.au<br>(outbound click)"]
        CALL["Phone call"]
        DIR["Get directions"]
    end

    G1 --> FAC
    G1 --> HYD
    G1 --> MICRO
    G1 --> IPL
    G1 --> WAX
    G1 --> LASH
    G1 --> HAIR
    G2 -->|"profile link<br>(ask head office)"| HOME
    G3 -->|"offer posts"| FAC
    G3 -->|"team posts"| TEAM
    G3 -->|"reels and educational posts"| JIDX
    G4 --> HOME
    G5 --> J1
    G5 --> J3

    HOME --> SKIN
    HOME --> RIT
    HOME --> EVT
    HOME --> JIDX
    HOME --> TEAM

    SKIN --> FAC
    SKIN --> IPL
    SKIN --> HAIR
    SKIN --> CONSULT
    FAC --> HYD
    FAC --> MICRO
    HYD <-->|"compare"| MICRO

    RIT --> WAX
    RIT --> LASH
    RIT --> NAILS
    WAX -->|"longer-term results?"| HAIR
    WAX -->|"complete your ritual"| LASH

    EVT --> BRIDAL
    EVT --> EVFAC
    EVT --> SPRAY
    EVT --> MAKEUP
    EVFAC --> FAC
    BRIDAL --> WAX
    BRIDAL --> LASH
    BRIDAL --> SPRAY
    BRIDAL --> MAKEUP
    BRIDAL --> EVFAC

    JIDX --> J1
    JIDX --> J2
    JIDX --> J3
    J1 -->|"related treatments"| FAC
    J1 --> IPL
    J2 --> CONSULT
    J3 --> SKIN
    J3 --> RIT
    J3 --> EVT

    SOLUTIONS --> BOOK
    RITUALS --> BOOK
    EVENTS --> BOOK
    TEAM --> BOOK
    IPL --> CALL
    HAIR --> CALL
    BRIDAL --> CALL
    HOME --> CALL
    HOME --> DIR
```

## Elements every page must have
- Sticky Call + Book bar on mobile; Book button and phone number in the desktop header
- Same CTA wording everywhere (Book online, Call us) so tracking stays clean
- Breadcrumb (Home / Skin Solutions / Facials / Hydrafacial)
- Next step module linking to the two most relevant pages
- Trust strip: live Google rating and review count, Ella Baché brand, therapist names
- Offer banner when an offer is running [TO CONFIRM]
- Footer: address, phone, hours matching Google Business Profile exactly; social and service links
- Hobart-specific title tag and H1, unique meta description, LocalBusiness schema, fast mobile load

## Page elements

**Home:** hero (skin care, waxing and hair removal in Hobart; Book + Call); offer strip; four tiles (Skin Solutions leading with IPL/SHR pigmentation, Beauty Rituals, Events and Bridal, Skin Journal); skin consultation call-out; team strip [TO CONFIRM consent]; review highlights; location block (address, hours, map, Directions, parking [TO CONFIRM]); short FAQ; social links. Tracking: book_click, phone_click, directions_click.

**Skin Solutions hub (The Core):** hero "Skin care in Hobart"; "What would you like to improve?" concern cards (pigmentation and sun damage, dullness and texture, general facial care, unwanted hair, not sure) routing to IPL/SHR, Facials/Hydrafacial/Microdermabrasion, Hair reduction, Consultation; how a consultation works and costs [TO CONFIRM]; From the Skin Journal block (Science of Skin); home care guidance from the Ella Baché range (link out to ellabache.com.au) [TO CONFIRM]; therapist intro; FAQs.

**Facials hub:** hero with current offer [TO CONFIRM]; facial menu cards (name, duration, price, best for, link) [TO CONFIRM which offered]; comparison table; what-to-expect video (repurposed educational reel); event facial link to Events and Bridal; Journal block; therapist intro; FAQs; reviews; Book + Call after menu and FAQs.

**Hydrafacial / Microdermabrasion:** price, duration and Book above the fold; what it is, who it suits, steps, aftercare; cautious benefits wording; consent-based photos if approved; compare link between the two; FAQs; reviews; Book + Call; related Journal article.

**IPL/SHR pigmentation and skin rejuvenation:** hero with Book a skin consultation; who it suits and may not suit (skin types, conditions, medications, tanning) [TO CONFIRM]; concerns treated (only approved ones); how it works; what to expect (consultation, patch test, session length, number of sessions, downtime, aftercare, sun protection); cautious results wording; consent-based photos if head office approves; pricing/course options [TO CONFIRM]; therapist qualifications and machine training [TO CONFIRM]; FAQs; reviews; related Journal articles. Primary: consult. Secondary: Call.

**SHR/IPL hair reduction:** hero with Book a consultation; honest waxing vs SHR/IPL comparison table; areas, skin/hair suitability, sessions and spacing [TO CONFIRM]; consultation and patch test; course pricing [TO CONFIRM]; wording on "laser" agreed with head office; FAQs; reviews; Book + Call.

**Beauty Rituals hub (The Enhancements):** hero "Beauty rituals in Hobart"; cards for Waxing, Lashes, Manicure and pedicure with from-prices [TO CONFIRM]; "complete your ritual" combinations; Journal block (Climate and Lifestyle); Book + Call.

**Waxing hub:** hero with therapist feature (Kathryn, 27 years [TO CONFIRM wording/consent]); jump links (Brazilian, legs, face and brow, underarm, men's); price list by area + duration [TO CONFIRM]; first visit guide, prep, aftercare, hygiene statement, FAQs; cross-sell to SHR/IPL hair reduction; complete-your-ritual links to Lashes and Manicure/pedicure; waxing reviews; Book + Call.

**Lashes (extensions, lift, tint):** protects the existing extensions page (keep URL or redirect). Hero + Book; three sections with a which-one-is-right guide; extension style guide (doll eye, cat eye, natural, squirrel); maintenance/infill schedule [TO CONFIRM]; patch test; aftercare; price list; FAQs; reviews; consent-based gallery.

**Manicure and pedicure:** service list (Shellac/gel, Bio Sculpture, pedicure [TO CONFIRM]) with price/duration; gallery; aftercare; FAQs; Book; combine-with suggestion.

**Events and Bridal hub (The Experiences):** hero; cards for Bridal, Event facial, Spray tan, Makeup; enquiry route by phone or booking link [TO CONFIRM how bridal/group bookings are taken].

**Bridal:** connector page. Skin and beauty timeline (skin prep months ahead, then waxing, lashes, spray tan, makeup near the day) [TO CONFIRM timings]; package or enquiry options [TO CONFIRM]; trial and bridal party options [TO CONFIRM]; links to Facials, IPL/SHR consult, Waxing, Lashes, Spray tan, Makeup; consent-based gallery; FAQs; Call + Book.

**Event facial / Spray tan / Makeup:** event facial (when to book before an event, what to expect, link to Facials hub); spray tan (prep, aftercare, shade guide, longevity [TO CONFIRM]); makeup (services, trial, pricing [TO CONFIRM], consent-based gallery); all with Book + Call and links back to Bridal and the hub.

**Skin Journal index:** intro to the three pillars; latest articles grouped by pillar with filter; seasonal feature updated each season; consultation call-out; newsletter sign-up [TO CONFIRM]; links to the three service groups.

**Team and Reviews:** therapist cards (photo, name, experience, specialties) [TO CONFIRM bios/consent]; real Google review highlights + Leave a review button; about the salon and Ella Baché brand; location/hours; next step cards.
