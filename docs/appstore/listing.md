# App Store listing — Escape Plan

Paste these into App Store Connect. Character limits are Apple's; `scripts/check-appstore-listing.py` counts every
field below and fails if one is over. Every claim here must stay true of the shipped build (the pitch-truth rule in
the root `CLAUDE.md`): fire routes only, earthquake and tornado as guidance-based readiness, never a tool for use
during a fire.

## Name (30)

<!-- field:name max:30 -->
Escape Plan: Home Fire Safety
<!-- /field -->

If App Store Connect says the name is taken, try `Escape Plan – Fire Readiness` or `Escape Plan Home Safety`.

## Subtitle (30)

<!-- field:subtitle max:30 -->
Map your home. Know every exit
<!-- /field -->

## Promotional text (170)

<!-- field:promo max:170 -->
Scan or build your home in 3D and see a fire escape route from every room, for every person, plus a readiness score and checklist for fire, earthquake and tornado.
<!-- /field -->

## Keywords (100, comma-separated, no spaces needed)

<!-- field:keywords max:100 -->
fire,escape,evacuation,plan,smoke alarm,home safety,earthquake,tornado,emergency,family,floor plan
<!-- /field -->

## Description (4000)

<!-- field:description max:4000 -->
In a home fire you may have as little as two minutes to get out after the smoke alarm sounds. Escape Plan helps your household work out, ahead of time, how everyone gets out.

MAP YOUR HOME IN 3D
Scan your home room by room with the LiDAR scanner on supported iPhone Pro models, or build it by hand on any iPhone with the full 3D editor: rooms, doors, windows, stairs, floors and furniture, with undo and redo. Sample homes are ready to explore the moment you open the app.

A ROUTE FOR EVERY PERSON
Escape Plan finds a main escape route and, where one exists, a backup route out of every room. Add the people and pets in your household: a young child, an older relative or someone who cannot use stairs each get a route that fits them. A room with no way out is flagged.

WATCH A FIRE SIMULATION
Start a fire in any room and watch everyone's route change around it, animated on a 3D dollhouse of your home.

A READINESS SCORE YOU CAN READ
One score out of 100, with a sub-score for fire, earthquake and severe weather and the biggest gap explained. Fire readiness is measured against code thresholds such as the minimum size of an escape window. Earthquake and tornado readiness are clearly labelled as guidance-based.

A CHECKLIST THAT SHOWS ITS SOURCES
Concrete steps, from testing smoke alarms to finding a nearby tornado shelter, each showing the public safety guidance it comes from. Filter by hazard and tick items off.

ASK QUESTIONS ABOUT YOUR OWN HOME
The assistant answers using a curated library of published fire and disaster safety guidance, and every safety claim it makes carries a citation. It explains; it never draws your routes. Routes and scores come from a deterministic engine, so the same home always gets the same answer.

PRINT YOUR PLAN
Export a PDF escape plan to put on the fridge and practise together. You can also choose to share a snapshot of your home's layout with your local fire department.

PRIVATE BY DESIGN
No account, no ads, no tracking. Your homes are saved on your iPhone.

Escape Plan is a planning and practice tool for before an emergency. It is not for use during a fire. In an emergency, get out and call 911.

Escape Plan is not affiliated with or endorsed by FEMA, NFPA, the American Red Cross, the U.S. Fire Administration or NOAA. It cites their publicly available guidance.
<!-- /field -->

## What's New (version 1.0)

<!-- field:whatsnew max:4000 -->
First release.
<!-- /field -->

## URLs

- **Privacy Policy URL:** <https://github.com/vedang-123-ai/escape_plan/blob/main/docs/appstore/privacy-policy.md>
  (fill in the three bracketed blanks in that file first).
- **Support URL:** <https://github.com/vedang-123-ai/escape_plan/issues> (or a page with a contact email).
- **Marketing URL** (optional): <https://github.com/vedang-123-ai/escape_plan>

## Category

- Primary: **Lifestyle**. Secondary: **Utilities**.
  (Not Medical or Health & Fitness: the app gives no health advice.)

## App Privacy (the "nutrition label")

Answer **Yes, we collect data**, matching `escape_plan/PrivacyInfo.xcprivacy`. For each type below: **not linked to
the user's identity**, **not used for tracking**, purpose **App Functionality** only.

| App Store Connect type | Why |
| --- | --- |
| User Content → **Other User Content** | The home model and assistant messages go to our server and, after the user allows it, to Anthropic. |
| User Content → **Photos or Videos** | Import Plan sends the one photo the user picks to Anthropic. |
| Sensitive Info | Household tags such as mobility-limited or hearing-impaired travel with the home. |

Everything else (contact info, location, identifiers, usage data, diagnostics, purchases) is **not collected**.

## Age rating

Answer the questionnaire honestly. Nothing in the app is violent, sexual, gambling-related or mature. Two answers need
care:

- **Unrestricted web access:** No. The app has no web browser and opens no web pages.
- If asked about **AI-generated content or a chatbot**: Yes. The assistant generates text, limited to questions about
  home fire and disaster readiness, and cites its sources.

## App Review notes

Paste into **App Review Information → Notes**. No sign-in is needed, so leave the demo-account fields empty.

<!-- field:review max:4000 -->
Escape Plan needs no account. It opens on a sample two-story home, so every feature can be reviewed without scanning.

Suggested path (about two minutes):
1. Home tab: the readiness score for the sample home, and its next tasks.
2. House tab: the 3D model with fire escape routes drawn from every room. Switch the panel from "Escape routes" to "Fire simulation", then tap a room in the model (or "Choose a room…") to start a fire there and watch the routes change.
3. Tasks tab: the checklist, filterable by fire, earthquake and severe weather.
4. Assistant tab: ask "Which bedroom windows can we escape through?". The first question shows a one-time permission sheet (the assistant sends the question and a floor-plan summary to Anthropic); tap Allow. Answers name their published sources.

LiDAR scanning needs an iPhone with a LiDAR Scanner (iPhone 12 Pro or later Pro models). On other iPhones the scan button explains this, and homes can be built in the 3D editor instead.

Routes and scores are computed by our server from the floor plan. The server needs no credentials from the reviewer.

This is a readiness and planning app. It is not intended for use during an emergency, and it tells users to call 911 in one.
<!-- /field -->

## Screenshots still needed

App Store Connect requires iPhone screenshots at **6.9-inch** (1320 × 2868 or 1290 × 2796 portrait) — or 6.5-inch
(1284 × 2778 or 1242 × 2688). Take 3 to 10 on an iPhone 17 Pro Max / 16 Pro Max simulator or device. Suggested set,
in order: House with routes · fire simulation · readiness score · Tasks · Assistant answer with a citation.
Use the current build: the README images show a score the app no longer gives (BLOCKERS).
