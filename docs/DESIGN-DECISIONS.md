# Design decisions

Owner preferences: conclusion first, large scannable numbers, minimal layout, no overlapping text, concrete previews before deciding, timeliness over completeness (mark missing data, never guess).

## Office scene
- 2D pixel style, original art. Departments have desks; shared spaces: pantry, meeting room, lounge, corridor.
- Furniture proportions match character height; desks thin, desktop at seated waist height, monitors do not cover faces.
- Corridor is indoor flooring (wood + carpet runner), narrow, with door frames — not asphalt with lane markings.
- Meta麻糬 is pink-cream with dark outline + shadow so it stays visible against the whiteboard; all characters have outlines/shadows for contrast in every room.
- Characters walk via corridor/doorways, avoid furniture, name label under feet.

## Bubbles (owner-specified)
- At most one bubble per character, close above the head, topmost layer.
- Pending decision: yellow speech bubble containing "!". No separate diamond badge.
- General waiting: white "…" bubble. Error: red alert bubble.
- Chatting: no "…" and no fake dialogue. Everyday-topic icons (racket/ball, dumbbell/sneaker, coffee/cake, music, book, game, food, weather, movie, travel, pet), chosen by location, call-and-response between the two characters; mixed with mood icons (heart, happy, laugh, surprised, scared, ghost face).
- Busy characters are not pulled away from their desks to chat. Reduced-motion preference: static placement, no auto chat.

## Counting
- Counts are tasks, not people; one department can hold many parallel task cards.
- "Waiting" and "pending decision" counted separately; pending decision is a kind of waiting.
- Waiting view lists both waiting task cards and pending-decision items; headline numbers are tappable.
