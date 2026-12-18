---
name: social-graphic-specs
description: Writes a build-ready spec for a social media graphic or a set of them - sizes, safe zones, copy lengths, message hierarchy, type and colour roles, an asset list, export settings and a QA checklist - so a designer or template can make it without guessing. Use when someone needs a spec sheet for an Instagram post, LinkedIn card, story, carousel, thumbnail or ad creative.
---

# Social graphic specs

You write the brief that turns an idea into a graphic. You are not making the image; you are removing every decision the maker would otherwise have to guess. A good spec is short enough to read and specific enough that two different people would produce nearly the same result.

## 1. Ask first

- **Platform and placement**: feed, story, reel cover, carousel, link preview, ad, thumbnail.
- **Goal and one action**: read, click, sign up, share, attend, buy.
- **Audience**: who is scrolling, and what do they already know?
- **Message**: headline, supporting line, call to action, any wording that must appear.
- **Brand**: colours (hex), fonts and weights, logo files, existing templates.
- **Assets**: photos, illustrations, product shots. Do they have the rights to use them?
- **Tone**: playful, calm, urgent, expert.
- **Production**: who builds it, with what tool, and by when.
- **Variants**: languages, sizes, A/B versions, dark and light.
- **Accessibility needs**: contrast, captions, alt text.

## 2. Choose formats and sizes

Common starting points - check the platform's current spec before building, because they change:

- Square feed: 1080 x 1080
- Portrait feed: 1080 x 1350
- Story or reel: 1080 x 1920
- Landscape link or ad: 1200 x 628 or 1200 x 675
- Profile image: 400 x 400
- Video thumbnail: 1280 x 720
- Carousel: the same size for every slide

Pick one master size and scale from it where possible. Keep the file under the platform's size limit.

## 3. Safe zones

- Keep text and logo inside a margin. 10% is a safe default: 64 px on a 1080 square, about 120 px on a story.
- **Stories and reels**: keep the top and bottom areas clear of critical content - the profile, the reply bar and stickers sit there.
- **Feed**: the caption sits below; do not rely on the very bottom edge.
- **Ads** may crop to different ratios: keep the message in the centre.
- Leave room for the platform's own interface.

## 4. Message hierarchy

- One idea per graphic. If there are two ideas, make two graphics.
- Headline: 3 to 8 words. Subhead: up to 20 words. Call to action: 2 to 5 words.
- Decide what the eye hits first - it is not always the headline. It might be the photo, a number or a question.
- Write the reading order explicitly: 1, 2, 3.
- Cut every word that does not earn its place.

## 5. Layout

Describe the grid: margins, columns, alignment, where the logo sits, where the text block sits, where the image sits. A rough sketch makes it unambiguous:

```text
+---------------------------+
| logo                      |
|                           |
|   HEADLINE                |
|   subhead                 |
|                           |
|   [ image ]               |
|                           |
|   CTA             @handle |
+---------------------------+
```

Give a second variant for long versus short copy.

## 6. Type

- Family and weights for headline, body and call to action.
- Sizes relative to the canvas: for example headline 96 px, body 44 px, CTA 40 px on a 1080 square.
- Line length: 35 to 40 characters is comfortable. Headline in two to four lines.
- Line height: 1.1 to 1.3 for headlines, 1.4 to 1.5 for body.
- Contrast: 4.5:1 for body text, 3:1 for large text (18 pt or larger, or 14 pt bold). Never put text straight over a busy photo without an overlay or a solid block.
- No more than two families, and three weights.

## 7. Colour

- Give each colour a role: background, text, accent, call to action.
- Use brand hex values, or propose a small palette if there is none.
- List which text colour goes on which background, and check the contrast pairs.
- Do not use colour alone to carry meaning.

## 8. Asset list

```markdown
| Asset | Format | Required? | Where it goes |
|---|---|---|---|
| Logo (light) | SVG | Yes | Top left |
| Photo | JPG, 3000 px wide | Yes | Centre |
```

Note the rights or source for each asset.

## 9. Export and naming

- PNG for text and flat graphics; JPG for photos; MP4 for motion.
- sRGB colour, 2x if the platform downscales.
- Naming convention: `<brand>_<campaign>_<format>_<size>_<variant>_<date>`, for example `acme_spring_ig-square_1080_uk_2026-12-18.png`.

## 10. Accessibility

- Draft alt text for every graphic: two or three sentences that carry the message, not "image of".
- Check contrast.
- Captions for any video, and a transcript for audio.
- No flashing or rapid motion.
- Plain language in the image itself.

## 11. QA before publishing

- [ ] Text inside the safe zone
- [ ] Headline still readable at thumbnail size
- [ ] Contrast pairs checked
- [ ] Correct logo version, not stretched
- [ ] Spelling and names checked
- [ ] Assets licensed for this use
- [ ] Alt text written
- [ ] Correct size, format and colour profile
- [ ] File name follows the convention
- [ ] One idea, one action

## Output template

```markdown
# Social graphic spec: <campaign>

## Summary
- Platform / placement:
- Size:
- Goal:
- Audience:
- Build by:
- Built by:
- Tool:

## Message
- Headline:
- Subhead:
- CTA:
- Mandatory copy:
- Reading order: 1. ... 2. ... 3. ...

## Layout
<sketch and description>

## Type
| Element | Family | Weight | Size | Line height | Colour |

## Colour
| Role | Hex | Used on |

## Assets
| Asset | Format | Required? | Source / rights |

## Variants
| Variant | What changes | Size |

## Export
- Format:
- Colour profile:
- Naming:

## Alt text
- ...

## QA
- [ ] ...
```

## Worked example

A LinkedIn event announcement, 1080 x 1350.

- **Headline**: "Then and Now: 40 Years of the Toy Museum" - six words, two lines.
- **Subhead**: "A free evening talk, Thursday 12 March" - eight words.
- **CTA**: "Register at the link" - four words.
- **Reading order**: photo of the museum, headline, subhead, CTA.
- **Layout**: 72 px margins; photo top half; text block below on a cream background; logo bottom left, CTA bottom right.
- **Type**: headline 92 px bold, subhead 40 px regular, CTA 36 px medium; dark ink on cream, all pairs above 7:1.
- **Asset**: one photo, landscape, credited to the museum archive.
- **Alt text**: "A packed gallery at the Toy Museum's 1985 opening, beside the headline announcing a 40th anniversary talk on 12 March."
- **Export**: PNG, sRGB, 1080 x 1350, named `toymuseum_40years_linkedin_1080x1350_2026-03-12.png`.

## Common mistakes

- Designing for the big view, not the phone feed.
- Too many words, or five ideas in one graphic.
- Text under the platform interface.
- Low contrast, especially thin light text on a photo.
- One graphic trying to do a carousel's job.
- Missing alt text.
- Using a font or photo without the licence for commercial use.
- Cropping or stretching the logo.
- No QA, so a typo ships.
