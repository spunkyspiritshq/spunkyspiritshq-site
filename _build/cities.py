"""City data for the Brand License landing pages. Every figure carries its source.
Run: python3 cities.py <site_dir>"""
import os, sys

def a(url, name):
    return f'<a href="{url}">{name}</a>'

CITIES = [
 dict(slug="orlando", city="Orlando", eyebrow="Orlando &amp; Central Florida · Territory open",
  why_h="A city that never stops celebrating.",
  why_p="Weddings, corporate events, resort parties and backyard birthdays: Central Florida hosts a lot of gatherings, and every one needs someone behind the bar.",
  f1="76.7 million", f1t="visitors to Orlando in 2025, the most of any U.S. destination",
  f2="185 events", f2t="projected at the Orange County Convention Center in fiscal 2025–26",
  src=a("https://www.visitorlando.org/about/corporate-blog/post/orlando-welcomed-767-million-visitors-in-2025/","Visit Orlando")),
 dict(slug="fort-lauderdale", city="Fort Lauderdale", eyebrow="Greater Fort Lauderdale &amp; Broward County · Territory open",
  why_h="Waterfront parties, all year long.",
  why_p="Beach weddings, yacht parties, waterfront venues and backyard celebrations: Broward County hosts events every season, and every one needs someone behind the bar.",
  f1="20.9 million+", f1t="visitors to Greater Fort Lauderdale in 2025",
  f2="24 miles", f2t="of beaches and 300+ miles of navigable waterways",
  src=a("https://www.traveldailynews.com/statistics-trends/tourism-drives-strong-economic-performance-in-broward-county-in-early-2026/","Visit Lauderdale via TravelDailyNews")+" and "+a("https://www.visitlauderdale.com/media/press-releases-and-resources/post/visit-lauderdale-spotlights-never-lose-your-splash-2026-plans-at-annual-marketing-luncheon/","Visit Lauderdale")),
 dict(slug="miami", city="Miami", eyebrow="Miami &amp; Miami-Dade · Territory open",
  why_h="One of the biggest party markets in the country.",
  why_p="Weddings, quinceañeras, corporate events, rooftop parties and backyard celebrations: Miami-Dade never slows down, and every event needs someone behind the bar.",
  f1="28.3 million", f1t="visitors to Greater Miami &amp; Miami Beach in 2025",
  f2="$32.2 billion", f2t="in total economic impact from visitors in 2025",
  src=a("https://www.miamiandbeaches.com/press-and-media/miami-press-releases/gmcvb-reports-strong-tourism","Greater Miami Convention &amp; Visitors Bureau")),
 dict(slug="jacksonville", city="Jacksonville", eyebrow="Jacksonville &amp; Northeast Florida · Territory open",
  why_h="Florida's biggest city by area, and full of reasons to celebrate.",
  why_p="Beach weddings, game-day parties, corporate events and family reunions: Northeast Florida hosts gatherings all year, and every one needs someone behind the bar.",
  f1="8.2 million", f1t="visitors to Jacksonville in fiscal 2024",
  f2="$7.4 billion", f2t="in economic impact from tourism in fiscal 2024",
  src=a("https://www.visitjacksonville.com/about/research-information/2024-economicimpact/","Visit Jacksonville")+" and "+a("https://www.jaxdailyrecord.com/news/2025/jun/27/tourism-a-41-billion-business-in-jacksonville","Jacksonville Daily Record")),
 dict(slug="tallahassee", city="Tallahassee", eyebrow="Tallahassee &amp; the Capital Region · Territory open",
  why_h="A capital city with a packed calendar.",
  why_p="Weddings, university events, tailgates, galas and graduation parties: Tallahassee's calendar stays full, and every event needs someone behind the bar.",
  f1="2.6 million", f1t="visitors to Tallahassee and Leon County in 2025",
  f2="$1.4 billion+", f2t="in economic impact from visitor spending in fiscal 2025",
  src=a("https://www.talchamber.com/?p=54086","Greater Tallahassee Chamber of Commerce")+" and "+a("https://cms.leoncountyfl.gov/Portals/0/DeptFiles/Tourism/Docs/TDC%20Meetings/20260205.pdf","Leon County Tourist Development Council")),
 dict(slug="daytona-beach", city="Daytona Beach", eyebrow="Daytona Beach &amp; Volusia County · Territory open",
  why_h="Race weeks, bike weeks and beach weddings.",
  why_p="Speedway events, Bike Week, beach weddings and backyard parties: the Daytona Beach area draws crowds all year, and every celebration needs someone behind the bar.",
  f1="2.97 million", f1t="visitors to the Daytona Beach area in 2025",
  f2="$2.7 billion", f2t="in economic impact from tourism in 2025",
  src=a("https://assets.simpleviewinc.com/sv-daytonabeach/image/upload/v1/clients/daytonabeach/Daytona_Beach_CY2025_Annual_Visitor_Tracking_and_Economic_Impact_Full_Report_058ca808-0483-449d-9c6a-5a64c8decd92.pdf","Daytona Beach Area Convention &amp; Visitors Bureau")),
 dict(slug="fort-myers", city="Fort Myers", eyebrow="Fort Myers &amp; Southwest Florida · Territory open",
  why_h="Beaches, islands and a busy season.",
  why_p="Beach weddings, island celebrations, spring training parties and family gatherings: Southwest Florida hosts a lot of events, and every one needs someone behind the bar.",
  f1="3.2 million", f1t="visitors to the Fort Myers area in 2024",
  f2="$5.1 billion", f2t="in total economic impact from visitors in 2025",
  src=a("https://www.visitfortmyers.com/sites/default/files/2025-03/The%20Beaches%20of%20Fort%20Myers%20and%20Sanibel%20CY%202024%20Visitor%20Tracking%20Report.pdf","Lee County VCB (2024)")+" and "+a("https://www.visitfortmyers.com/sites/default/files/2026-03/2025%20Visitor%20Tracking%20Report.pdf","Lee County VCB (2025)")),
 dict(slug="sarasota", city="Sarasota", eyebrow="Sarasota &amp; Southwest Florida · Territory open",
  why_h="Gulf beaches and a social calendar to match.",
  why_p="Beach weddings, arts galas, waterfront parties and backyard celebrations: Sarasota County has an active social scene, and every event needs someone behind the bar.",
  f1="2.9 million", f1t="visitors to Sarasota County in fiscal 2024",
  f2="$3.6 billion", f2t="in total economic impact from tourism in fiscal 2025",
  src=a("https://www.businessobserverfl.com/news/2024/nov/20/sarasota-tourism-normalizing/","Visit Sarasota County via Business Observer")+" and "+a("https://www.visitsarasota.com/sites/default/files/2026-02/_VSCFY2025EconomicImpactofTourismReport.pdf","Visit Sarasota County")),
 dict(slug="palm-beach", city="Palm Beach", eyebrow="The Palm Beaches &amp; Palm Beach County · Territory open",
  why_h="Galas, waterfront weddings and a packed season.",
  why_p="Country club weddings, charity galas, waterfront parties and backyard celebrations: Palm Beach County's social calendar runs full, and every event needs someone behind the bar.",
  f1="10.7 million+", f1t="visitors to The Palm Beaches in 2025, a new record",
  f2="$11.3 billion", f2t="in economic impact from tourism in fiscal 2024–25",
  src=a("https://www.thepalmbeaches.com/press-releases/the-palm-beaches-surpass-10-million-visitors-for-the-first-time-setting-a-new-benchmark-for-tourism-growth","Discover The Palm Beaches")+" and "+a("https://www.wptv.com/news/palm-beach-county/palm-beach-county-celebrates-record-high-tourism-numbers-for-2024-2025-fiscal-year","WPTV")),
 dict(slug="destin", city="Destin", eyebrow="Destin, Pensacola &amp; the Emerald Coast · Territory open",
  why_h="White-sand weddings and beach-house parties.",
  why_p="Destination weddings, beach-house rentals, family reunions and waterfront celebrations: the Emerald Coast draws crowds every season, and every event needs someone behind the bar.",
  f1="7.8 million", f1t="visitors to Destin–Fort Walton Beach in 2023",
  f2="$966 million", f2t="in economic impact from Pensacola Beach tourism (2024 visitor survey)",
  src=a("https://myokaloosa.com/sites/default/files/users/tdcuser/2024%20Annual%20Meeting%20Presentation.pdf","Destin–Fort Walton Beach Tourism")+" and "+a("https://www.yahoo.com/news/pensacola-beach-tourism-vital-local-193416249.html","Pensacola News Journal via Yahoo")),
 dict(slug="lakeland", city="Lakeland", eyebrow="Lakeland, Winter Haven &amp; Polk County · Territory open",
  why_h="One of the fastest-growing markets in the country.",
  why_p="New neighborhoods, growing families, weddings, corporate events and backyard celebrations: Polk County keeps adding people, and every new celebration needs someone behind the bar.",
  f1="874,790", f1t="people in the Lakeland–Winter Haven metro in 2025, up 2.7% in a year",
  f2="5.7 million+", f2t="visitors to Polk County in the past year",
  src=a("https://www.orlandoweekly.com/news/orlando-area-news/census-data-show-population-increases-in-orlando/","U.S. Census Bureau via Orlando Weekly")+" and "+a("https://www.cfdc.org/polk-county-tourism-powers-growth-through-unforgettable-experiences/","Central Florida Development Council")),
 dict(slug="ocala", city="Ocala", eyebrow="Ocala, The Villages &amp; Marion County · Territory open",
  why_h="The Horse Capital of the World, and growing fast.",
  why_p="Equestrian events, farm weddings, community parties in The Villages and backyard celebrations: Marion County is booming, and every event needs someone behind the bar.",
  f1="3.4%", f1t="population growth in the Ocala metro from 2024 to 2025, the fastest of any U.S. metro",
  f2="Nearly $1 billion", f2t="in local economic impact from tourism (Oct 2024–Sept 2025)",
  src=a("https://www.aol.com/news/ocala-metro-area-continues-growth-090101689.html","U.S. Census Bureau via Ocala Star-Banner")+" and "+a("https://www.ocalamarion.com/media/press-releases/marion-county-celebrates-tourisms-impact-during-national-travel-and-tourism-week/","Ocala/Marion County VCB")),
]

if __name__ == "__main__":
    site = sys.argv[1]
    tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "template.html")).read()
    for c in CITIES:
        out = tpl
        for k, v in dict(CITY=c["city"], SLUG=c["slug"], EYEBROW=c["eyebrow"], WHY_H=c["why_h"], WHY_P=c["why_p"],
                         F1=c["f1"], F1T=c["f1t"], F2=c["f2"], F2T=c["f2t"], SRC=c["src"]).items():
            out = out.replace("{{" + k + "}}", v)
        assert "{{" not in out, c["slug"]
        os.makedirs(os.path.join(site, c["slug"]), exist_ok=True)
        open(os.path.join(site, c["slug"], "index.html"), "w").write(out)
        print("built", c["slug"])
