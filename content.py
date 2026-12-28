"""Everything you are likely to edit lives here. Run `python3 build.py` afterwards."""

SITE = "https://www.bittercoder.net"

LINKS = {
    "linkedin": "https://www.linkedin.com/in/alexchenderson/",
    "github": "https://github.com/bittercoder",
    "blog": "https://blog.bittercoder.net/",
}

HATS = [
    ("Distinguished Engineer", "Auror", "https://www.auror.co",
     "Working across the whole engineering group on a retail crime intelligence platform, and helping shape technical engineering strategy as it scales."),
    ("CTO and co-founder", "Worklibrary (formerly Zoolibrary)", None,
     "Building Edison, a modern take on legal practice management."),
    ("Fractional CTO", "Birdeey", "https://birdeey.com/",
     "Helping companies show the right people why they should join, so hiring starts with real information."),
]

SERVICES = [
    ("AI and agentic engineering", "For teams that want coding agents to change how they deliver, with the guard rails to match.",
     ["Ways of working with agents", "Delivery pipeline and review", "Where AI belongs in the product"]),
    ("CTO and senior engineer coaching", "For new and solo CTOs, and Staff or Principal engineers looking for their next gear.",
     ["Regular one-to-one sessions", "A sounding board for the hard calls", "The product and engineering boundary"]),
    ("Architecture and scaling", "For SaaS teams where the system or the organisation you have is not yet the one you need.",
     ["Brown-field system design", "Distributed systems, APIs and decomposition strategies", "Migrations without planned downtime",
      "YAGNI: figuring out what you *ARE* gonna need",
      "Event-driven systems and event sourcing"]),
    ("Fractional CTO", "For early-stage companies that need senior technical leadership before they need it five days a week.",
     ["Technical and product strategy", "Hiring and shaping the first teams", "Architecture and build-or-buy calls"]),
]

TALKS = [
    ("2024", "Scaling for success", "Tech Waka podcast", "https://open.spotify.com/episode/3LdFEDKjsM1Wifv0NuvoJg"),
    ("2018", "No payment left behind", "PAYMENTSfn, Durham NC", "https://www.youtube.com/watch?v=CuzXxRUM0OU"),
    ("", "Strangling a monolith on AWS", "AWS This Is My Architecture", "https://www.youtube.com/watch?v=9Cg81Xgg7LQ"),
    ("2009", "Domain specific languages, with a side-order of Boo", "Auckland Code Camp", None),
    ("2007", "Inversion of control", "Architecture Camp, Auckland", None),
]

POSTS = [
    ("2023", "Engineering \"game\"", "engineering-game"),
    ("2018", "PAYMENTSfn: no payments left behind", "no-payment-left-behind"),
    ("2018", "Crossing the no-downtime chasm, part 1: migrations", "no-planned-downtime-chasm-part1"),
    ("2017", "Make those hidden queues visible", "make-those-hidden-queues-visible"),
]

# status: "public", "workshop" (not released yet) or "archive". Set show=False to hide one.
# This repo is public: don't add projects here before they can be seen.
PROJECTS = [
    dict(slug="lispish", name="Lispish", show=True, status="public", stack="C#, .NET, WebAssembly",
         line="Be sensible at work. Be Lispish at home.",
         home_line="Be sensible at work. Be Lispish at home. Lisp variant on the .NET runtime.",
         about="An indulgent, Lisp-derived language on the .NET runtime, for the project that is yours alone.",
         points=["Expressive macros", "Erlang-like processes, mailboxes and supervisors", "Error messages that teach",
                 "Every .NET library a call away", "A REPL that runs in your browser"],
         links=[("Read the docs", "https://lispish.bittercoder.net/"), ("Try the REPL", "https://lispish.bittercoder.net/repl.html"), ("Source", "https://github.com/bittercoder/lispish")]),
    dict(slug="devdefined-oauth", name="DevDefined.OAuth", show=True, status="archive", stack="C#, .NET",
         line="OAuth for .NET, from the early days of OAuth.",
         about="A library for building OAuth 1.0 and 1.0a consumers and providers on the .NET Framework. It is no longer maintained.",
         points=["Consumer and provider support", "Web and desktop applications"],
         links=[("Source", "https://github.com/bittercoder/DevDefined.OAuth")]),
    dict(slug="splicer", name="Splicer", show=True, status="archive", stack="C#, C++, DirectShow",
         line="Splice, encode and analyse video from .NET.",
         about="A library for splicing, encoding and frame analysis of video using DirectShow.Net.",
         points=["Version 1.0 released in 2008"],
         links=[("Source", "https://github.com/bittercoder/Splicer")]),
]
