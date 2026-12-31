# Plumbing & Water Systems: PRD summary and build status

Source: Tahir's PRD delivered 1 January 2027 (premium plumbing and water
systems website: service discovery, pipe repair, water heaters, sewer,
emergency information, drainage, water damage prevention, maintenance and
cost guides, enquiries and quote requests).

## Implemented

- Brand system exactly as specified: primary #173D50, secondary #247F91,
  accent #E5A45B, background #F5F8F9, surface #FFFFFF, heading #172B35,
  body #667680, border #E2EAED; Manrope headings, Inter body; SVG logo and
  favicon. Brand name is a working placeholder.
- Sticky header with utility bar (professional statement only, no unverified
  phone/email/emergency claim), nav Home, Plumbing Services, Water Systems,
  Drainage & Sewer, Projects, Guides & Resources, About; search icon;
  Get a Plumbing Quote CTA; animated mega dropdowns (Plumbing Services in
  4 columns of 6 with thumbnails and descriptions; Drainage & Sewer 8,
  Water Systems 7, Projects 7, Guides & Resources 8); mobile slide-out with
  accordions; keyboard access (aria-expanded, Esc closes); active indicator.
- Homepage: all 17 PRD sections, including the exact H1, hero CTAs, 8 service
  cards, pipe/leak and water heater splits, sewer/drainage cards, deep-blue
  emergency section with safety guidance and no emergency contact claim,
  water damage prevention (plumbing repair distinguished from restoration),
  6 fixture cards, 4 cost guides with factors and no fabricated prices,
  filterable gallery with lightbox (illustrative examples labelled),
  4 maintenance tips, 6 latest articles, why-it-matters cards, 10 FAQ
  accordions, final CTA, newsletter with validation and privacy link.
- Real pages for every menu, card and footer link: 24 services, 8 drainage/
  sewer, 7 water systems, tank vs tankless comparison, 7 project categories,
  guides hub and guide pages, 4 cost guides, 6 articles, FAQs, about,
  contact, quote form (validated, prepared summary, honest not-connected
  notice), working client-side search, privacy, terms, cookie policy,
  editorial policy, sitemap page, custom 404. 83 HTML pages total.
- Each detail page: unique title/meta/canonical, breadcrumbs, single H1,
  warning signs, options, process, safety notes, when to call a professional,
  FAQs, related links, topic-matched hero image. No fabricated prices,
  reviews, ratings, licences, warranties, locations, statistics or
  credentials. Em dash count 0. No emojis in UI.
- Images: 48 unique Pexels photos, all HTTP-verified 200, descriptive alt,
  lazy loading except heroes, aspect ratios to avoid CLS.
- SEO: sitemap.xml (81 URLs), robots.txt, Organization, WebSite,
  BreadcrumbList and Article schema, FAQPage on the FAQ page only, Open
  Graph, manifest. Homepage title and meta description as specified.
- Interactions: scroll reveal with reduced-motion support, card hover
  zoom/arrow, gallery filters and lightbox, FAQ accordion, search with
  suggestions and no-results state, mobile menu, back-to-top, smooth
  dropdowns. No scroll-jacking, no autoplay.

## Deliberate deviations (honest)

- Static Python generator instead of Next.js/React/TypeScript/Tailwind/
  Framer Motion/Lucide, for speed and reliability on Vercel. Content is
  structured in `data.py` for a future port.
- No CMS, GA4 or Search Console: pending Tahir's credentials, not faked.
- Forms prepare summaries locally; no backend connected yet, stated on-page.
- Social icons in the footer are shown as "profiles pending confirmation"
  rather than linking to invented profiles.
- Analytics event tracking from PRD section 13 starts once GA4 is connected.

## Pending owner items (Tahir)

1. Final brand name and domain (then regenerate canonicals from `BASE`).
2. Verified phone number and email for header, footer and contact page.
3. Whether genuine emergency service is offered (only then publish emergency
   contact CTAs).
4. GA4 property and Google Search Console verification.
5. CMS decision (headless CMS vs structured content in `data.py`).
6. Form and newsletter backend (inbox/provider) so enquiries actually send.
7. Social profile URLs for footer icons.
8. Service area and business credentials, if the site is to present as an
   operating plumbing business rather than an information resource.
