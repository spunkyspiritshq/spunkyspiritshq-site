"""Guide content for spunkyspiritshq.com/guides/. Each guide grows out of one Spunky Spirits Holdings reel."""

CATS = {
    "start": "Starting a mobile bar business",
    "legal": "Legal and insurance basics",
    "event": "Event-day playbook",
    "season": "Holidays and New Year's Eve",
}

G = []

def g(**kw):
    G.append(kw)

# ---------------- Starting a mobile bar business ----------------

g(slug="mobile-bartending-contract", cat="start", reel="DgFjI4Ygbxe",
  title="6 Things Every Mobile Bartending Contract Needs",
  desc="Before your first booking, put these 6 lines in your mobile bartending contract: deposit, cancellation, weather, alcohol, refusal of service and setup times.",
  h1="Do not start a mobile bartending business until your contract has these 6 lines",
  dek="The contract is the first thing to build, before the bar, the logo or the Instagram page.",
  answer="Every mobile bartending contract should cover six things: a deposit that holds the date, cancellation terms, a weather plan, who buys the alcohol and who keeps the leftovers, your right to refuse service, and setup and breakdown times. Have a local attorney review it before you use it.",
  sections=[
    ("Why the contract comes first", "<p>Most problems at private events aren't about drinks. They're about money, timing and expectations that nobody wrote down. A host cancels a week out. A storm moves the party indoors. A guest who's had too much insists on another. If your contract already answers the question, the conversation is short. If it doesn't, you're negotiating at the worst possible moment.</p>"),
    ("The 6 lines", "<ol><li><b>A deposit that holds the date.</b> Say how much, when it's due and that the date isn't held until it's paid.</li><li><b>Cancellation terms.</b> Spell out what happens to the deposit, and any balance, at different points before the event.</li><li><b>A weather plan.</b> For outdoor events, say who decides when to move indoors, by what time, and what you need (cover, power, a flat surface) to keep serving.</li><li><b>Who buys the alcohol, and who keeps the leftovers.</b> In many states the client must buy it from a licensed retailer. Write that down, and say that unopened bottles go home with the client.</li><li><b>Your right to refuse service.</b> Your bartenders can decline to serve anyone who is underage, can't show ID or is visibly intoxicated, and the host agrees to back them up.</li><li><b>Setup and breakdown times.</b> The event is five hours, but the job isn't. List arrival time, setup time and when the bar comes down.</li></ol>"),
    ("Miss one and you'll find out at the worst moment", "<p>Each of these lines exists because something went wrong at somebody's event. Treat the contract as a living document: when something surprises you at an event, ask whether a sentence in the contract would have prevented it, and add it.</p>"),
  ],
  faq=[("Do I need a lawyer for a mobile bartending contract?", "It's a good idea. Laws on deposits, liability and alcohol service vary by state, so have a local attorney review your template once, then reuse it."),
       ("Should the client or the bartender buy the alcohol?", "In most states the client buys it from a licensed retailer. See our guide on whether a mobile bartender can buy the alcohol for a client.")],
  related=["can-mobile-bartender-buy-alcohol", "mobile-bartender-liquor-liability-insurance", "wedding-bartending-job-hours"],
  legal=True)

g(slug="wedding-bartending-job-hours", cat="start", reel="DfzqM_6ytED",
  title="The Wedding Is 5 Hours. The Bartending Job Is 12.",
  desc="What a 5-hour wedding really takes for a mobile bartender: prep, load-in, setup, service and breakdown, and why you should quote the whole job.",
  h1="The wedding is 5 hours. For the bartender, the job is 12.",
  dek="Here's the part of a wedding the host never sees, and why it belongs in your quote.",
  answer="A five-hour wedding bar is usually a ten-to-twelve-hour job once you count shopping and prep the day before, about 90 minutes of load-in and setup, the event itself and a full breakdown afterward. Quote the whole job, not just the party hours.",
  sections=[
    ("What happens before the first guest arrives", "<ul><li><b>The day before:</b> shopping, sorting and prep.</li><li><b>Loading the car:</b> giant Jenga, every time.</li><li><b>Load-in and setup:</b> 90 minutes, minimum.</li><li><b>Cups, garnish, ice and the look of the bar</b>, all before the doors open.</li></ul>"),
    ("Five hours of service, then everything in reverse", "<p>The bar breaks down, the car gets packed again, and somebody unloads at the other end. Yes, you're often still working at midnight.</p>"),
    ("Quote the job, not the party", "<p>When you price a mobile bartending job, count every hour you and your staff spend on it: prep, travel, setup, service and breakdown. Clients compare your quote to the number of hours on the invitation. Show them what the job actually involves, and get paid fairly for all of it.</p>"),
  ],
  faq=[("How early should a bartender arrive at a wedding?", "Plan on at least 90 minutes before service for setup, more for large bars or venues with long walks from the loading area."),
       ("Should I charge for setup and breakdown time?", "Yes. Build it into your packages or list it as its own line, so the quote reflects the whole job.")],
  related=["mobile-bartending-contract", "how-many-bartenders-for-100-guests", "do-you-need-a-mobile-bar-trailer"])

g(slug="how-many-bartenders-for-100-guests", cat="start", reel="Df-MiIqEeVs",
  title="How Many Bartenders Do You Need for 100 Guests?",
  desc="How many bartenders for 100 guests? Fewer than you think if they're good. Prep, batching and setup matter more than headcount.",
  h1="How many bartenders do you need for 100 guests?",
  dek="Fewer than you think, if they're good.",
  answer="For about 100 guests, two skilled, well-prepared bartenders can usually keep up. We've watched two Spunky Spirits bartenders clear a 40-person line in about 10 minutes at a 100-plus guest event. Speed comes from prep and skill, not headcount.",
  sections=[
    ("Where bar speed really comes from", "<ul><li><b>Batching</b> the signature cocktail so it's pour, garnish, hand over.</li><li><b>A station setup</b> where nothing is out of reach.</li><li><b>Experience:</b> bartenders who've worked events before and know how to handle a rush.</li></ul>"),
    ("When to add a third bartender", "<p>Add staff when the menu is complex, the guest count climbs well past 100, the bar is split across two locations, or cocktail hour hits all at once. Even then, a better-prepared bar beats an extra pair of hands behind a messy one.</p>"),
    ("Hire better before you hire more", "<p>Each extra bartender adds cost for you and the client. Train and equip the team you have, and the line moves faster without the extra payroll.</p>"),
  ],
  faq=[("What slows a bar line down the most?", "Made-to-order cocktails, a cluttered station and bartenders walking for every ingredient. Batching and a one-reach setup fix most of it."),
       ("Do I need more bartenders for a full open bar?", "Sometimes. A long cocktail menu takes longer per drink than beer, wine and one batched signature cocktail.")],
  related=["batch-signature-cocktails-for-150", "hiring-your-first-bartender", "bartender-no-show-before-wedding"])

g(slug="hiring-your-first-bartender", cat="start", reel="DgXoGUxNgGp",
  title="Hiring Your First Bartender: 3 Interview Questions",
  desc="Hiring your first bartender for a mobile bar? Ask these 3 interview questions to test judgment, hustle and reliability before you say yes.",
  h1="Hiring your first bartender? Ask these 3 questions before you say yes",
  dek="Anyone can learn to pour. These questions test what you can't teach in a week of shifts.",
  answer="Ask three things: what they do when a clearly drunk guest wants another drink, what they're doing when there's no line for 20 minutes, and what time they show up for a wedding that starts at 6. You're hiring for judgment, hustle and reliability.",
  sections=[
    ("The 3 questions", "<ol><li><b>\"A guest is clearly drunk and wants another. What do you do?\"</b> Listen for calm, quiet handling and bringing in the host, not a confrontation.</li><li><b>\"There's no line for 20 minutes. What are you doing?\"</b> Good answers: restocking, cutting garnish, wiping down, checking ice.</li><li><b>\"The wedding starts at 6. When do you show up?\"</b> The right answer is well before the guests, with time to set up.</li></ol>"),
    ("Why these beat a pouring test", "<p>Pour speed improves in a few events. Judgment with a drunk guest, using downtime well and showing up early are habits. Hire for the habits and train the rest.</p>"),
  ],
  faq=[("Should my first hire have event experience?", "It helps. Event bartending differs from bar work: setup, a fixed menu and serving people who aren't regulars."),
       ("Do bartenders need certification?", "It depends on your state. Some require alcohol server training. Check your state's rules.")],
  related=["how-many-bartenders-for-100-guests", "bartender-no-show-before-wedding", "cut-off-drunk-wedding-guest"])

g(slug="do-you-need-a-mobile-bar-trailer", cat="start", reel="Df7aNOLCdAo",
  title="Starting a Mobile Bar? You Don't Need a Trailer Yet",
  desc="Starting a mobile bar business? Your first 20 events can fit in an SUV. Here's what you actually need before you buy a mobile bar trailer.",
  h1="Starting a mobile bar? You don't need a trailer yet",
  dek="Your first 20 events can fit in an SUV.",
  answer="Most new mobile bars don't need a trailer to start. Folding tables, decor, buckets, coolers and ice cover most first events, and many venues don't have room for a trailer anyway. Buy one when your calendar needs it, not your Instagram.",
  sections=[
    ("What a first-event setup looks like", "<ul><li>Folding tables with linens, or a portable bar that packs flat</li><li>Decor that makes the setup look like yours</li><li>Buckets, coolers and plenty of ice</li><li>Cups, tools, garnish and a simple menu sign</li></ul>"),
    ("Why waiting on the trailer is smart", "<p>A trailer is a big purchase, and it doesn't fit every venue. Plenty of reception halls, backyards and rooftops can't take one. A setup that fits in one vehicle trip works almost everywhere, and keeps your costs down while you learn what clients actually book.</p>"),
    ("When a trailer makes sense", "<p>When you're turning down events, or clients keep asking for the trailer look, it may be time. Let bookings make the case.</p>"),
  ],
  faq=[("What's the cheapest way to start a mobile bar?", "Start with a portable setup that fits in one vehicle, and invest in gear as bookings grow."),
       ("Do venues allow mobile bar trailers?", "Some do and many don't, because of space, access or rules. Always ask during the venue walkthrough.")],
  related=["diy-portable-bar-build-questions", "how-to-get-first-mobile-bartending-clients", "wedding-bartending-job-hours"])

g(slug="diy-portable-bar-build-questions", cat="start", reel="DgGgzzjlXHa",
  title="Building a DIY Portable Bar: 3 Questions First",
  desc="Building your own portable bar or champagne wall? Ask these 3 questions before you cut a board: does it pack flat, can 1 person carry it, does it fit in 1 trip?",
  h1="Building your own bar? Ask these 3 questions before you cut a board",
  dek="Stop building bars you can't break down. Here's what to think about first.",
  answer="Before building a DIY portable bar, ask how flat it breaks down, whether one person can carry it, and whether the whole event still fits in one vehicle trip. If the answer is no, that's fine, but charge for the delivery and pickup it needs.",
  sections=[
    ("The 3 questions", "<ol><li><b>How flat does it break down?</b> It doesn't have to fold. Hinges, bolts, slide-apart panels and pop-off legs all count, as long as it packs flat.</li><li><b>Can one person carry it?</b> You won't always have help at load-in.</li><li><b>Does the whole event still fit in one trip?</b> A second trip doubles your drive time.</li></ol>"),
    ("Big and heavy is OK, if you price it", "<p>Some of the best-looking bars are big and heavy. That's fine. Just charge for the delivery, setup and pickup they need, and make sure the price covers the extra time.</p>"),
  ],
  faq=[("What's the best material for a portable bar?", "Lightweight panels and hardware that come apart cleanly matter more than any one material. Test the breakdown before your first event."),
       ("Is a champagne wall worth building?", "If clients ask for it and you can transport it easily, it can be a good add-on. Price the delivery in.")],
  related=["do-you-need-a-mobile-bar-trailer", "garnish-prep-for-events", "wedding-bartending-job-hours"])

g(slug="how-to-get-first-mobile-bartending-clients", cat="start", reel="DgDWSSUj7Mq",
  title="How to Get Your First Mobile Bartending Clients",
  desc="The first mobile bartending booking takes the longest. 4 habits that help: answer fast, let clients book online, post weekly and ask every host for a review.",
  h1="How do you get your first mobile bartending clients?",
  dek="Nobody tells you the first booking takes the longest. These habits stack the odds while you wait.",
  answer="Answer every inquiry fast, ideally within the hour. Let clients book online without waiting on you. Post every week, even in slow months. Follow up the day after every event and ask for a review. That's how one booking becomes ten.",
  sections=[
    ("4 habits that fill the calendar", "<ol><li><b>Answer fast.</b> Inquiries go cold quickly, and the first business to answer often wins.</li><li><b>Make booking easy.</b> Let clients see options and book without a week of back and forth.</li><li><b>Post every week.</b> Consistency builds trust, even when it feels like nobody's watching.</li><li><b>Ask for the review.</b> The day after the event, while the host is still happy, ask.</li></ol>"),
    ("Reviews and venues do the heavy lifting", "<p>A new mobile bar has no reviews, and planners and venues hesitate to recommend an unknown name. Each review and each relationship with a venue or planner makes the next booking easier. That's why the first one takes the longest.</p>"),
  ],
  faq=[("Where do mobile bartenders find clients?", "Referrals from venues, planners and caterers, online search and social media, and reviews from past hosts."),
       ("How fast should I respond to an inquiry?", "As fast as you can, within the hour if possible. Speed is one of the easiest ways to win a booking.")],
  related=["turn-bartending-into-a-business", "do-you-need-a-mobile-bar-trailer", "mobile-bartending-contract"])

g(slug="turn-bartending-into-a-business", cat="start", reel="DgENFifnGgK",
  title="Can You Turn Bartending Into a Business?",
  desc="Making the drink is the easy part. Selling is the business. What 20 years of mobile bars taught us about who grows fastest.",
  h1="Can you turn bartending into a business?",
  dek="Making the drink is the easy part. Selling is the business.",
  answer="Yes, but the skill that grows a mobile bar business is selling, not pouring. The people who grow fastest chase venues and planners and send the follow-up nobody answers. Venues and planners can multiply your effort by referring you again and again.",
  sections=[
    ("What 20 years of mobile bars taught us", "<p>The fastest-growing operators aren't always the best bartenders. They're the ones who walk into venues, build relationships with planners and caterers, and follow up when nobody calls back.</p>"),
    ("Why venues matter so much", "<p>One good venue relationship can send you event after event. A coordinator who trusts your team recommends you to every couple who asks. That's why we put venue outreach at the center of the Spunky Spirits playbook.</p>"),
    ("Where the Brand License fits", "<p>Spunky Spirits Holdings licenses our brand, playbook and Operations Portal to people who want to own a mobile bar business. You run it and keep the profits. The name, the system and 20 years of events are behind you from day one. <a href=\"/\">See how the Brand License works</a>.</p>"),
  ],
  faq=[("Do I need bartending experience to start a mobile bar?", "It helps, but sales, management and relationship skills matter just as much. Many successful owners hire experienced bartenders."),
       ("What's a mobile bar brand license?", "It lets you run your own mobile bar business under an established name and system. It's not a liquor license.")],
  related=["how-to-get-first-mobile-bartending-clients", "hiring-your-first-bartender", "mobile-bartending-contract"])

# ---------------- Legal and insurance basics ----------------

g(slug="can-mobile-bartender-buy-alcohol", cat="legal", reel="Df4tV9LSfPw",
  title="Can a Mobile Bartender Buy the Alcohol for a Client?",
  desc="In most states, no, not even at cost. Why being reimbursed for alcohol can count as an unlicensed sale, and how the three-tier system works.",
  h1="Can a mobile bartender buy the alcohol for a client?",
  dek="In most states, no. Not even at cost. Read this before your first event.",
  answer="In most states, a mobile bartender without a liquor license shouldn't buy alcohol and get repaid by the client, even at cost with a receipt. Most states treat that as a sale, and selling alcohol takes a license. The usual setup: the client buys from a licensed retailer, on their own card, in their own name.",
  sections=[
    ("Why reimbursement counts as a sale", "<p>If you buy the liquor and the client pays you back, many states see a transfer of alcohol for money, which requires a license. States such as Florida, Pennsylvania, Arizona and North Carolina are often cited for drawing this line, and others take a similar view.</p>"),
    ("The three-tier system, in short", "<p>When Prohibition ended in 1933, the 21st Amendment gave alcohol control to the states. Nearly every state built a version of the same chain:</p><ol><li>Producers sell to distributors</li><li>Distributors sell to retailers</li><li>Customers buy from retailers</li></ol><p>Because it's state law, every state wrote its own version, and some states run parts of the chain themselves through state-run stores.</p>"),
    ("The setup many mobile bars use", "<p>The client buys the alcohol from a licensed retailer, on their own card, with the receipt in their name. You bring the bar, the bartenders and the service. That keeps you out of the chain. Some operators call this \"dry hire.\"</p>"),
  ],
  faq=[("Is dry hire legal everywhere?", "Rules vary by state and locality. Always confirm with your state's alcohol authority before your first event."),
       ("Can I go to the store with the client?", "Helping them plan quantities is fine. Who pays, and whose name is on the receipt, is what matters. Check your state's rules.")],
  related=["mobile-bartender-liquor-liability-insurance", "mobile-bartending-contract", "guest-brings-own-bottle-open-bar"],
  legal=True)

g(slug="mobile-bartender-liquor-liability-insurance", cat="legal", reel="Df5S-4CyJ9M",
  title="Does General Liability Cover a Mobile Bartender's Alcohol Claims?",
  desc="Usually not. Why mobile bartenders need liquor liability coverage, what dram shop laws mean, and what venues ask for before you load in.",
  h1="Does general liability cover a mobile bartender's alcohol claims?",
  dek="Usually not. Check your certificate for two words: liquor liability.",
  answer="Most general liability policies exclude alcohol-related claims for businesses that serve alcohol. Mobile bartenders typically need liquor liability coverage, and most venues ask for the certificate before load-in. Talk to an insurance agent about your state before you quote your first event.",
  sections=[
    ("Why the gap matters", "<p>Many states have dram shop laws. If an over-served guest causes a crash or gets hurt, the business that served them can be sued, and in some states so can the bartender. A general liability policy that excludes alcohol won't help with that kind of claim.</p>"),
    ("Responsible service is part of your insurance", "<p>Watching how much each guest has had matters as much as keeping the line moving. At hour four of a wedding, it matters more. Train your team to slow down, offer water and bring in the host before there's a problem.</p>"),
    ("What venues will ask for", "<p>Most venues want a certificate of insurance showing liquor liability, often with the venue named as an additional insured. Have it ready before you book, not the week of the event.</p>"),
  ],
  faq=[("What's a dram shop law?", "A state law that can make a business that served alcohol liable for harm caused by a guest it over-served."),
       ("Do I need liquor liability if the client buys the alcohol?", "Usually yes, because you're still serving it. Ask an insurance agent in your state.")],
  related=["can-mobile-bartender-buy-alcohol", "cut-off-drunk-wedding-guest", "mobile-bartending-contract"],
  legal=True)

# ---------------- Event-day playbook ----------------

g(slug="how-to-card-wedding-guest", cat="event", reel="DgnEvDRBeK-",
  title="How to Card a Wedding Guest Without Making a Scene",
  desc="How wedding bartenders check ID without embarrassing anyone: ask the couple ahead, know where young guests sit, ask quietly, and have a great mocktail ready.",
  h1="How wedding bartenders card a guest without making a scene",
  dek="Four steps that keep it quiet, respectful and legal.",
  answer="Ask the couple which guests are under 21 before the wedding, and the planner where they're sitting. When a young face walks up, lean in and quietly ask for ID. If they're under 21, hand them a mocktail that looks just as good as everyone else's drink.",
  sections=[
    ("The 4 steps", "<ol><li><b>Before the wedding,</b> ask the couple which guests are under 21.</li><li><b>Ask the planner</b> where those guests are sitting.</li><li><b>When a young face walks up,</b> lean in and ask quietly for ID. No speech, no eye roll.</li><li><b>If they're under 21,</b> hand them a mocktail that looks as good as everyone else's drink.</li></ol>"),
    ("Why the mocktail matters", "<p>The guest leaves with something in their hand instead of a story about the bartender. Nobody feels singled out, and the bar stays the friendliest spot in the room.</p>"),
  ],
  faq=[("Do wedding bartenders have to check ID?", "Serving minors is illegal everywhere in the US. Check your state's rules on carding and acceptable IDs."),
       ("What's a good mocktail for younger guests?", "Something served in the same glass with the same garnish as the signature cocktail, so it looks like part of the party.")],
  related=["underage-guest-orders-drink-for-parent", "cut-off-drunk-wedding-guest", "wedding-last-call"],
  legal=True)

g(slug="cut-off-drunk-wedding-guest", cat="event", reel="Df-LmWpikZ_",
  title="How to Cut Off a Drunk Wedding Guest Without a Scene",
  desc="3 quiet moves bartenders use to cut off a drunk wedding guest: a signal with the host, water with a smile, and never arguing at the bar.",
  h1="How do bartenders cut off a drunk wedding guest without a scene?",
  dek="Three quiet moves. Watch the guest, not just the count.",
  answer="Set a signal with the host before guests arrive. When someone has had enough, slow down and hand them water with a smile. Never argue at the bar; bring in the host. A rough guideline is about one standard drink per hour, but people process alcohol at very different rates, so watch the guest, not just the count.",
  sections=[
    ("The 3 moves", "<ol><li><b>Set a signal with the host</b> before guests arrive, so you can bring them in quietly.</li><li><b>Slow down and hand them a water</b> with a smile.</li><li><b>Never argue at the bar.</b> Bring in the host.</li></ol>"),
    ("Watch the guest, not the count", "<p>The one-drink-an-hour guideline is an average. Research from the NIAAA shows people clear alcohol at very different rates. Look for the signs: louder, clumsier, repeating themselves, pushing for doubles.</p>"),
    ("If they get loud", "<p>Stay calm, keep your voice low and let the host or a family member walk them away. Responsible service is the bartender's number one job. Every pour has your name on it.</p>"),
  ],
  faq=[("Can a bartender refuse to serve a wedding guest?", "Yes. Bartenders should decline to serve anyone visibly intoxicated, and your contract should say so."),
       ("What if the host disagrees?", "Talk to the host privately and calmly. Put your right to refuse service in the contract ahead of time.")],
  related=["guest-tips-for-stronger-pour", "mobile-bartender-liquor-liability-insurance", "wedding-last-call"],
  legal=True)

g(slug="guest-tips-for-stronger-pour", cat="event", reel="DgvOOYICa44",
  title="A Guest Offers $20 for a Stronger Pour: What to Do",
  desc="A wedding guest slides you $20 for a stronger drink. Don't take it. Why every guest gets the same pour, and how to say no politely.",
  h1="A guest slides you $20 for a stronger pour. Don't take it.",
  dek="Same pour for everyone. Here's why, and how to say it nicely.",
  answer="Slide the twenty back, say thanks, and pour exactly what you poured for everyone else. The host bought every bottle, so the host decides how strong the drinks are, and one double tends to turn into six.",
  sections=[
    ("What to say", "<p>Keep it light: \"Thanks, I appreciate it. I keep every pour the same tonight.\" Then hand them a well-made drink at the normal strength.</p>"),
    ("Why it's a firm rule", "<p>At a private event, the host is paying for the alcohol and trusting you to serve it responsibly. One double turns into six, and six turns into the guest you're cutting off at 9 PM. A consistent pour protects the guest, the host and your business.</p>"),
  ],
  faq=[("Can bartenders accept tips at a wedding?", "Often yes, if the host allows it. A tip for great service is different from paying for a stronger drink."),
       ("What if the guest insists?", "Stay friendly and repeat that every pour is the same. If they push, involve the host.")],
  related=["cut-off-drunk-wedding-guest", "wedding-bartender-tips-cashless", "shots-at-a-wedding"])

g(slug="underage-guest-orders-drink-for-parent", cat="event", reel="Dg3mJV5yXch",
  title="A Teen Orders a Drink \"for His Mom\": What Bartenders Do",
  desc="A teenager orders a drink 'for his mom' at a wedding. The friendly line that stops it, and how to watch for the second try.",
  h1="A teenager orders a drink \"for his mom.\" Don't let him fool you.",
  dek="One friendly sentence handles it.",
  answer="Smile and say: \"Tell your mom to come grab it. I'll make it fresh for her.\" If she shows up, great. She almost never does. Then ask your other bartender to watch the end of the bar too, because a kid who tries once often tries again with a different cousin.",
  sections=[
    ("Why this works", "<p>You don't accuse anyone or make a scene. You offer better service to the adult, and the drink goes to the person who will drink it.</p>"),
    ("Watch for the second try", "<p>Let the rest of your team know. The same guest may come back in 20 minutes with someone else doing the ordering.</p>"),
  ],
  faq=[("Is it illegal to hand a drink to a minor for an adult?", "Rules vary by state, but serving or furnishing alcohol to minors is illegal. Check your state's rules."),
       ("What if the parent comes up and asks?", "Serve the adult directly. The drink goes to the person drinking it.")],
  related=["how-to-card-wedding-guest", "cut-off-drunk-wedding-guest", "guest-brings-own-bottle-open-bar"],
  legal=True)

g(slug="guest-brings-own-bottle-open-bar", cat="event", reel="Dgxsg7ds4Nz",
  title="A Guest Brings His Own Bottle to Your Open Bar",
  desc="A wedding guest shows up with his own bottle. 4 calm steps: hold it behind the bar, call the planner early, check venue and state rules, return it untouched.",
  h1="A guest brings his own bottle to your open bar. Don't panic, and don't fight.",
  dek="Four calm steps.",
  answer="Smile, take the bottle and offer to hold it behind the bar. Call the planner early, not after his third pour. Check your venue's rules and your state's. If the answer is no, he gets the bottle back untouched at the end of the night, with a thank-you.",
  sections=[
    ("The 4 steps", "<ol><li>Smile, take it, and offer to hold it behind the bar for him and the couple.</li><li>Call the planner before the party gets going, not after his third pour.</li><li>Check your venue's rules and your state's. Some allow it, some don't.</li><li>If it's a no, he gets the bottle back at the end of the night, untouched, with a thank-you.</li></ol>"),
    ("Why you don't fight it", "<p>An argument at the bar is the story guests remember. Taking the bottle politely keeps control of what's being poured without embarrassing anyone.</p>"),
  ],
  faq=[("Can guests bring their own alcohol to a wedding?", "It depends on the venue, the contract and state law. Many venues prohibit it."),
       ("Who decides?", "The host and the venue, within state law. Your contract should say what happens.")],
  related=["can-mobile-bartender-buy-alcohol", "mobile-bartending-contract", "cut-off-drunk-wedding-guest"],
  legal=True)

g(slug="wedding-last-call", cat="event", reel="Dglkq0goXaB",
  title="How to Call Last Call at a Wedding Without Killing the Party",
  desc="Last call at a wedding: have the DJ announce it 15 minutes before close, close the bar but not the party, and switch to water in the same cups.",
  h1="How to call last call at a wedding without killing the party",
  dek="Two things, never one.",
  answer="Tell the DJ first, so last call goes out over the mic about 15 minutes before close and sounds like part of the show. Then close the bar, not the party: lights stay low and music stays up. Switch to water in the same cups guests have used all night.",
  sections=[
    ("The 2 moves", "<ol><li><b>Tell the DJ first.</b> Last call over the mic 15 minutes before close sounds like part of the evening, not the bartender shutting things down.</li><li><b>Close the bar, not the party.</b> Lights stay low, music stays up.</li></ol>"),
    ("The water trick", "<p>Serve water in the same cups guests have used all night, so nobody feels cut off. It's in the Spunky Spirits playbook.</p>"),
  ],
  faq=[("When should last call be at a wedding?", "Usually 15 to 30 minutes before the bar closes. Agree on the time with the host and venue in advance."),
       ("Should the bar close before the music ends?", "Often, yes. Many hosts close the bar a bit before the end so guests leave on water.")],
  related=["should-the-bar-close-at-midnight-new-years-eve", "cut-off-drunk-wedding-guest", "where-to-put-the-bar-at-a-wedding"])

g(slug="where-to-put-the-bar-at-a-wedding", cat="event", reel="Dgz8s-boeRb",
  title="Where Should the Bar Go at a Wedding? 3 Rules",
  desc="Where to put the bar at a wedding reception: never by the entrance, not next to the speakers, and close to the guests, not the kitchen.",
  h1="Where should the bar go at a wedding? 3 rules",
  dek="Walk the room first, then place the bar.",
  answer="Keep the bar away from the entrance so the line doesn't block the door, away from the dance floor speakers so bartenders can hear orders, and close to the guests rather than the kitchen, so people can see it from their tables.",
  sections=[
    ("The 3 rules", "<ol><li><b>Never next to the entrance.</b> Your line ends up blocking the door.</li><li><b>Not beside the speakers.</b> Your bartender can't hear a single order.</li><li><b>Close to the guests, not the kitchen.</b> Guests should see it from their tables and grab a drink between songs.</li></ol>"),
    ("Do the walkthrough", "<p>Visit the venue before the event if you can. Check power, access for load-in, where the ice comes from and how guests will move through the room.</p>"),
  ],
  faq=[("Should there be two bars at a large wedding?", "For very large guest counts or split spaces, a second bar can shorten lines. Staff it properly."),
       ("What do I need from the venue for the bar?", "Space, a flat surface, access to ice and water, and sometimes power. Ask during the walkthrough.")],
  related=["how-many-bartenders-for-100-guests", "wedding-last-call", "batch-signature-cocktails-for-150"])

g(slug="garnish-prep-for-events", cat="event", reel="DgKskbnMZQj",
  title="Garnish Prep for Events: Do What the Pros Do",
  desc="Stop prepping garnish the night before. Cut citrus the day of, wheels for the rim, wedges for beer, keep it under a damp towel, and plan 1 per cocktail plus extra.",
  h1="Stop prepping garnish the night before. Do what the pros do.",
  dek="Fresh garnish from the first pour to the last.",
  answer="Cut citrus the day of the event, not the night before. Use wheels for the rim and wedges for beer. Keep cut garnish under a damp towel so it doesn't dry out, and plan about one garnish per cocktail, plus extra.",
  sections=[
    ("The pro routine", "<ul><li>Cut your citrus the day of the event</li><li>Wheels for the rim, wedges for the beer</li><li>Keep it under a damp towel so it doesn't dry out</li><li>Plan about one garnish per cocktail, plus extra</li></ul>"),
    ("Why it matters", "<p>Garnish is the first thing guests see and the first thing in photos. Dry, browning citrus at hour four makes the whole bar look tired.</p>"),
  ],
  faq=[("How much citrus do I need for 100 guests?", "Estimate your cocktail count, plan one garnish per drink, and add a buffer for spills and repeats."),
       ("Can I cut garnish ahead of time?", "Cut it the day of, ideally close to service, and keep it covered and cool.")],
  related=["batch-signature-cocktails-for-150", "where-to-put-the-bar-at-a-wedding", "diy-portable-bar-build-questions"])

g(slug="batch-signature-cocktails-for-150", cat="event", reel="DgSh78KBv17",
  title="How to Serve 150 Signature Cocktails: Batch Them",
  desc="Serve 150 signature cocktails without a 40-person line. Batch the spirit, juice and syrup the morning of, add a little water, and top bubbly drinks at the bar.",
  h1="How do you serve 150 signature cocktails without a 40-person line? Batch them.",
  dek="Every drink becomes pour, garnish, hand it over.",
  answer="The morning of the event, mix the spirit, juice and syrup in one big container. Many bartending guides suggest adding roughly 20% water so the batch tastes like it was shaken. Top anything bubbly at the bar. Now every drink is pour, garnish, hand it over.",
  sections=[
    ("How to batch", "<ol><li>Scale your recipe to the number of drinks you expect.</li><li>Mix spirit, juice and syrup in one container the morning of.</li><li>Add a little water for dilution (many guides suggest about 20%).</li><li>Keep it cold, and top sparkling ingredients at the bar.</li></ol>"),
    ("Why batching beats more bartenders", "<p>A shaken cocktail can take a minute or more. A batched one takes seconds. That's how two bartenders keep up with a crowd.</p>"),
  ],
  faq=[("How far ahead can I batch cocktails?", "Same day is safest for anything with fresh juice. Test your recipe first."),
       ("Do batched cocktails taste as good?", "Yes, if diluted correctly and kept cold. Taste before service.")],
  related=["how-many-bartenders-for-100-guests", "garnish-prep-for-events", "new-years-eve-champagne-toast-timing"])

g(slug="bartender-no-show-before-wedding", cat="event", reel="DgquLUKh7Ip",
  title="Your Bartender No-Shows 2 Hours Before the Wedding",
  desc="A bartender cancels 2 hours before a wedding. Call your backup list, work it yourself, tell the planner now and cut the menu so 1 bartender can handle the line.",
  h1="Your bartender no-shows 2 hours before the wedding. Don't panic.",
  dek="Four steps, in order.",
  answer="Call your backup list first, starting with whoever lives closest. If nobody picks up, work it yourself. Tell the planner now, not at 6. Cut the menu to beer, wine and one batched cocktail so one bartender can handle the line.",
  sections=[
    ("The 4 steps", "<ol><li>Call your backup list, starting with whoever lives closest.</li><li>Nobody picks up? Work it yourself.</li><li>Tell the planner now, not at 6.</li><li>Cut the menu to beer, wine and one batch cocktail so one bartender can handle the line.</li></ol>"),
    ("Build the backup list before you need it", "<p>Keep a short list of trusted bartenders who can fill in, and keep it current. It's one of the simplest things a mobile bar business can do to protect every booking.</p>"),
  ],
  faq=[("What if I can't find a replacement?", "Simplify the menu, tell the planner early and set expectations with the host. Honesty beats surprises."),
       ("How do I prevent no-shows?", "Confirm shifts a few days ahead and the day before, and keep a backup list.")],
  related=["hiring-your-first-bartender", "how-many-bartenders-for-100-guests", "batch-signature-cocktails-for-150"])

g(slug="shots-at-a-wedding", cat="event", reel="Dg5GS-7hfSQ",
  title="Should You Pour Shots at a Wedding? Check 3 Things",
  desc="Before pouring shots at a wedding, check 3 things: did the host approve in writing, do your state and venue allow it, and what time is it?",
  h1="Don't pour shots at a wedding until you check these 3 things",
  dek="The host, the rules and the clock.",
  answer="Check that the host approved shots in writing, that your state and venue allow them (some ban shots), and the time. Shots at 7 PM are a toast; shots at 10:30 can end the night early. If you pour them, pour them early, pour them once, and put water next to every one.",
  sections=[
    ("The 3 checks", "<ol><li><b>The host:</b> did they say yes to shots, in writing?</li><li><b>Your state and your venue:</b> some ban shots outright.</li><li><b>The clock:</b> shots at 7 PM are a toast. Shots at 10:30 end the night early.</li></ol>"),
    ("If you pour them", "<p>Pour them early, pour them once, and put a water next to every one.</p>"),
  ],
  faq=[("Are shots allowed at weddings?", "It depends on the venue, the host and local rules. Some venues prohibit them."),
       ("When's the best time for shots?", "Early, as part of a toast or moment, not late in the night.")],
  related=["guest-tips-for-stronger-pour", "cut-off-drunk-wedding-guest", "wedding-last-call"],
  legal=True)

g(slug="wedding-bartender-tips-cashless", cat="event", reel="DgBM8jDCinb",
  title="How Wedding Bartenders Get Tipped When Nobody Carries Cash",
  desc="How do wedding bartenders get tipped when guests don't carry cash? A tip cup plus a Venmo or Cash App QR code next to it.",
  h1="How do wedding bartenders get tipped when nobody carries cash?",
  dek="Here's what our bartenders do at every event.",
  answer="Put a tip cup on the bar, and right next to it a Venmo or Cash App QR code, so a guest with no cash can tip from their phone in seconds. The host doesn't pay extra and the bartender doesn't lose out. Check that the host is OK with a tip jar first.",
  sections=[
    ("The setup", "<ul><li>A small tip cup on the bar</li><li>A printed QR code for Venmo or Cash App beside it</li><li>Nothing pushy: no signs asking for tips, no comments</li></ul>"),
    ("Ask the host first", "<p>Some hosts prefer no tip jar because they're covering gratuity themselves. Ask during planning and put the answer in writing.</p>"),
  ],
  faq=[("Is a tip jar at a wedding tacky?", "Opinions vary. Ask the host. A discreet cup and QR code is common."),
       ("Can the host include the tip in the price?", "Yes. Some hosts prefer to prepay gratuity so guests aren't asked at all.")],
  related=["guest-tips-for-stronger-pour", "mobile-bartending-contract", "where-to-put-the-bar-at-a-wedding"])

# ---------------- Holidays and New Year's Eve ----------------

g(slug="should-the-bar-close-at-midnight-new-years-eve", cat="season", reel="Dg6LDZTg5qp",
  title="Should the Bar Close at Midnight on New Year's Eve?",
  desc="Should the bar close at midnight on New Year's Eve? No, but plan the close before the countdown: beer, wine and water at 12:30, last call at 12:45, close at 1.",
  h1="Should the bar close at midnight on New Year's Eve?",
  dek="No. But plan the close before the countdown.",
  answer="No. Agree on last call with the host before the night starts, about an hour after midnight. At 12:30, switch to beer, wine and water. At 12:45, last call over the mic. At 1:00, the bar closes, not the party.",
  sections=[
    ("A simple New Year's close", "<ol><li>Agree on last call with the host before the night starts, about an hour after midnight.</li><li>12:30: switch to beer, wine and water.</li><li>12:45: last call over the mic.</li><li>1:00: the bar closes. Not the party.</li></ol>"),
    ("Why plan it early", "<p>Nobody wants to negotiate a closing time at 12:40 with a happy crowd. Agree on it in advance and the night ends on time.</p>"),
  ],
  faq=[("What time should a New Year's Eve bar close?", "Many hosts close about an hour after midnight. Agree with the host and venue ahead of time."),
       ("Should we serve water at the end of the night?", "Yes. Put water out well before last call.")],
  related=["new-years-eve-champagne-toast-timing", "wedding-last-call", "office-party-open-bar-until-close"])

g(slug="new-years-eve-champagne-toast-timing", cat="season", reel="DgQP4hehdwq",
  title="New Year's Eve Champagne Toast: Start Pouring at 11:45",
  desc="The midnight champagne toast starts at 11:45, not 11:59. Pour early, line up trays, plan about 8 pours per bottle and have sparkling cider ready.",
  h1="The midnight champagne toast starts at 11:45, not 11:59",
  dek="How to hit midnight with a glass in every hand.",
  answer="Every guest wants a glass at the same second, and you can't pour 100 flutes in a minute. Start pouring at 11:45, line glasses up on trays, plan about 8 toast pours per 750 ml bottle (roughly 13 bottles for 100 guests), and have sparkling cider for guests who aren't drinking.",
  sections=[
    ("The plan", "<ul><li>One 750 ml bottle gives about 8 toast pours, so 100 guests is about 13 bottles.</li><li>Sparkling cider for guests who aren't drinking.</li><li>At 11:45, pull one bartender off the bar. Their only job is running trays.</li></ul>"),
    ("The result", "<p>A glass in every hand, the countdown right on time, and nobody still in line when the ball drops.</p>"),
  ],
  faq=[("How many bottles of champagne for 100 guests?", "For a single toast pour, about 13 standard bottles. Add more if you're serving it all night."),
       ("What do non-drinkers toast with?", "Sparkling cider or another festive zero-proof option in the same glass.")],
  related=["should-the-bar-close-at-midnight-new-years-eve", "batch-signature-cocktails-for-150", "office-party-open-bar-until-close"])

g(slug="office-party-open-bar-until-close", cat="season", reel="DgiifosvJsa",
  title="Office Party Bartending: The Boss Wants the Bar Open Until Close",
  desc="The boss wants the office party bar open until close. Say yes, with a plan: beer and wine for the last hour, no shots after 10, food and water early and a hard stop in writing.",
  h1="Office party bartending: the boss wants the bar open until close",
  dek="Say yes, with a plan.",
  answer="Say yes, with a plan: switch to beer, wine and one batched cocktail for the last hour, no shots after 10, put out water and food before last call, and agree on a hard stop with the host in writing before the party.",
  sections=[
    ("The plan", "<ol><li>For the last hour, switch to beer, wine and one batch cocktail.</li><li>No shots after 10.</li><li>Water and food out before last call, not after.</li><li>A hard stop agreed with the host before the party, in writing.</li></ol>"),
    ("Why it works", "<p>Nobody argues with the person signing the checks at 11:30, and the night still ends on time. That's straight out of the Spunky Spirits playbook.</p>"),
  ],
  faq=[("Should an office party have an open bar?", "Many do. A plan for the last hour and a firm end time keep it under control."),
       ("How do I end an office party bar on time?", "Agree on the end time in writing beforehand and have the host announce last call.")],
  related=["should-the-bar-close-at-midnight-new-years-eve", "shots-at-a-wedding", "wedding-last-call"])
