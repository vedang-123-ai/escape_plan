# Escape Plan — Privacy Policy

_Effective: **[DATE OF FIRST APP STORE RELEASE]** · Developer: **[DEVELOPER NAME, as enrolled with Apple]** ·
Contact: **[CONTACT EMAIL]**_

Escape Plan helps a household prepare for a home fire, an earthquake or a tornado. This policy says what leaves your
iPhone, where it goes and what is kept. It matches the "What leaves this iPhone?" section in the app's Settings.

## The short version

- Your homes, checklist progress and assistant chats are saved **on your iPhone**.
- To work out escape routes, your readiness score and the fire simulation, the app sends your home to our server.
  The server uses it to answer and **does not store it**.
- The assistant and Import Plan send what you give them on to **Anthropic**, the AI provider, only after you allow it.
- There is **no account, no analytics, no advertising and no tracking**. The app never asks for your location.

## What is sent to our server, and why

Each time the server works something out for you, the app sends:

- **The whole home:** the floor plan and room names, the names you gave household members and pets, their tags
  (child, elderly, pet, mobility-limited, hearing- or vision-impaired) and the room each one sleeps in.
- **Which checklist items you have ticked**, so the score can count them.
- **A new LiDAR scan's measurements and labels** (walls, doors, windows, furniture), the name you give it, the app
  version and the model of iPhone that took it, to turn them into a floor plan. No camera image or video frame from a
  scan is sent.
- **What you are looking at:** which hazard, household member or starting room.
- **Your messages to the assistant, and the photo, PDF page or description you give Import Plan.**

The server uses this only to answer that request. It does not write it to a database, and it does not log what you
send beyond short technical notes when a scan does not convert cleanly (for example, that a room the scanner labelled
"Bedroom" needed a fallback outline). Like any server, it records when each request arrived and from which internet address, and it keeps
internet addresses briefly in memory to limit how often one device can call it.

Our server runs on Render (render.com), and traffic to it passes through Cloudflare. They process requests on our
behalf.

## What is sent on to Anthropic

The assistant and Import Plan use Anthropic's Claude AI service. The app asks for your permission before the first
time either one sends anything, and you can withdraw it in Settings → AI features. With your permission, our server
sends Anthropic:

- **Assistant:** your messages, its earlier replies, a summary of the floor plan (the home's name, its floor and
  room names and types, its exits and its stairs) and the escape routes our server works out from it. **Not** the
  household members you added.
- **Import Plan:** the photo, or the first page of the PDF, that you pick, and any description you type. A photo is
  first re-saved as a smaller JPEG, without the location or date your camera stored in it.

Anthropic handles what it receives under its own policies: <https://www.anthropic.com/legal/privacy>. Escape Plan's
routes and score never come from the AI; they are computed by our own deterministic engine.

## What never leaves your iPhone

- Camera images from a scan (Import Plan is the one exception, and only for the picture you choose).
- Your location. The app never asks for it.
- Analytics or tracking data. There is none.

## Sharing with your fire department

If you choose "Share with your fire department", the app makes a snapshot and hands it to the iOS share sheet. You
pick who receives it. We do not send it anywhere ourselves.

## Children

Escape Plan is meant to be used by adults planning for their household. It is not directed at children and does not
knowingly collect personal information from children. Household member names are entered by the adult using the app.

## Deleting your data

Everything Escape Plan keeps is on your iPhone. Delete a home inside the app, or delete the app to remove all of it.
Our server keeps no copy to delete.

## Changes

If this policy changes, the new version will be posted at this address with a new effective date.

## Contact

Questions: **[CONTACT EMAIL]**
