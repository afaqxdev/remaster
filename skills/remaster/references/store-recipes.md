# Store picture recipes

Methods studied from strong store sets. Use the method, never the look, words or pictures of the set it came from. Every picture needs **an idea** (something happens) before it gets a layout.

## The test for an idea
Say it in one line: "*[thing]* does *[action]*, so you see *[benefit]*". "The screen is shown on a phone" is not an idea. If the line also fits any other app, it is too weak.

## Recipes for screenshots
| # | Recipe | How to build it | Ruined by |
|---|---|---|---|
| R1 | **Poster first** | Picture 1 is a poster, not a feature: one huge subject from the app's world, 2 to 4 large words, at most one piece of UI. It must work without its text | Starting with a plain screen |
| R2 | **Pop-out card** | One part of the real screen (the part that proves the headline) is redrawn at 115 to 140%, wider than the phone, with a soft shadow. The rest of the screen is quieter: fewer rows, faded at the edge | Everything equally loud; a card that is not in the app |
| R3 | **Bridge** | One object crosses the gap between two pictures: half here, half there. It makes people swipe. Draw both pictures as one wide board, then cut. Each half must still make sense alone. The object must fit the story of every picture it crosses | Text or a face on the cut |
| R4 | **No phone: problem, switch, result** | A messy pile on top, one real control in the middle, the calm result below, joined by a drawn arrow or a cable | More than three steps |
| R5 | **Object in front** | A large real-world object of this app's job (tool, animal, hand, stick) overlaps the phone or the card and is cut by the edge, so there is depth: back, middle, front | A small icon in a corner; clip art |
| R6 | **Focus stack** | Several cards or photos in depth: the middle one sharp and large, those behind smaller, blurred or grey | All the same size |
| R7 | **Guide figure** | A character or object returns in every picture and does something different each time | The same pose pasted again |
| R8 | **Window** | The photo or scene fills a shape that belongs to the app (beam, arc, opening) instead of a rectangle | A shape with no meaning |
| R9 | **Close-up crop** | The phone is cut by the top or bottom edge, so the screen is large and readable | Showing the whole phone to be complete |

## Getting a real-world object (R1, R5, R8, banner)
This makes the biggest difference between a poster and a template. Generate or photograph the object **blank** (no text, no logo), from straight above or with one flat side facing you, light from one side, with free space for the words. Then lay the app's real content on it as live layers, following its angle, folds and shadow. Record the source. Print that must follow folds or perspective may be a picture made at final size from the live document; keep the live original in Figma and note it. Do not show a cleaner result than the app really gives: if the app is not built, list it as a promise to test.

**Looks real, not pasted:** print follows the folds and is shaded by them; every object has an edge and a contact shadow; one light direction in the whole picture; a shadow is never cut off by another layer.
**Before and after:** show it happening on ONE object (half and half, with the app's edge between), not as two similar objects side by side: those look the same when small.
**Family:** the main object of picture 1 comes back in some form in picture 2, so they are clearly one set. The thing the headline names is the largest thing in the picture. Filler objects that explain nothing go out.

## Words are part of the picture
- Big size contrast: the key word is about 1.5 to 2 times the others, or sits in a coloured sticker, a pill or a hand-drawn ring. One emphasis per picture.
- The text may touch the scene: slightly behind the phone or object, never so that a letter becomes unreadable.
- Text position changes through the set: top, bottom, side. Headline 2 to 5 words; a small line only if the picture needs it.

## The set
- Use **at least 4 different recipes in a set of 6 or more**; never the same recipe twice in a row (R3 may join any other).
- At most 2 pictures show a whole phone. No picture is "phone in the middle, text above or below, decoration in the corner". Tilting the phone does not change that.
- One colour world, 2 or 3 backgrounds inside it. Same light direction and shadow everywhere.
- Real content on the screens: good, sharp photos at the size they are shown (papers, screens and text are live layers, never enlarged pictures), believable names and numbers. Before enlarging a kit part, check whether it is a flat image; if so, find its live original. An AI photo used as background may be enlarged up to 1.3 times.
- **How far a real screen may change:** leave out rows, enlarge a part, add one arrow or marking. Never add a control, a result or words the app does not have. List each change in `store-assets.md`.

## Banner (feature graphic)
- **One scene that shows the result of the app**, filling the whole width, with depth (R5, R6 or R8). Cover the words: it must still say what the app does.
- The name and a few words sit inside the scene's free space. The icon is optional and small: Play shows it next to the banner anyway.
- Banned: icon + name + another icon; a row of screens; a plain gradient with a logo.

## What these sets often do wrong: do not take it over
Laurel wreaths, "#1", "10M+ people", stars, "most premium": never, unless it is true and the store allows it. Also: small grey text, two or three floating phones with dots and stars around them, other companies' names, misspelled sample text.

## Check before the user sees it
1. Idea line written for each picture, and recipe number noted.
2. **Shelf test:** in a temporary image (never in Figma or the project), put the pictures you have at about 200 px wide beside the first pictures of 5 competitors. Judge the banner alone at 50% if competitor banners are not visible. Look for one second: is ours the first you see? Can you say what the app does?
3. A separate reviewer, who did not design them and sees only the pictures, gives 1 to 5 for: catches the eye, clear without reading, depth and craft, words readable, different from the others. Anything under 4 is redone, not adjusted.
