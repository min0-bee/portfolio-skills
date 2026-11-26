# portfolio-skills

[한국어](README.md)

Claude skills I made for building my own portfolio. I've only used them to make product planning portfolios and haven't tried them on any other kind of work.

Here's how they work:
- The portfolio is a 16:9 deck. Each page is drawn in HTML, then all pages are merged into one PDF.
- Pages fall into 11 types by purpose (cover, contents, divider, context, structure, decision, screen, definition, result, closing, appendix), and each type has a default layout.
- Rules come in three tiers. Fixed rules (font, 11pt minimum, colors, margins) always hold. Defaults can change with a stated reason. Everything else is a per-page judgment call.
- After building, every page is opened at real size and measured for fill, smallest text, empty space, and where the eye lands first, then fixed.
- A loop skill for the whole application (job-post analysis, picking experiences, editing, review) is included.

Feel free to use them however you like ([MIT License](LICENSE)).

The skill files are written in Korean. Claude reads them fine and can produce decks in either language; set the language in your prompt.

![Sample preview](samples/sample_en_preview.png)

## Sample (English)

A 13-page sample for a fictional person. See every page in [samples/README.md](samples/README.md) or the PDF at [samples/sample_en.pdf](samples/sample_en.pdf).

| Divider | Context | Structure |
|---|---|---|
| ![](samples/pages/03.jpg) | ![](samples/pages/04.jpg) | ![](samples/pages/05.jpg) |
| **Decision** | **Screen** | **Result** |
| ![](samples/pages/06.jpg) | ![](samples/pages/07.jpg) | ![](samples/pages/11.jpg) |

## What's inside

| Path | What it is |
|---|---|
| `skills/portfolio-deck-html/` | Portfolio deck skill: 11 page types, three rule tiers, UI tokens, auto-fit, real-size review |
| `skills/application-doc-loop/` | Application loop skill: job post → pick experiences → edit table → apply → review → publish, repeated until done |
| `templates/build_deck.py` | Build script: content JSON in, one HTML per page out, merged into a PDF |
| `samples/` | An English sample deck for a fictional person (content JSON, PDF, page images) |
| `examples/prompts.en.md` | Prompt examples for common situations |

The two skills work together. **application-doc-loop** runs the whole application and follows **portfolio-deck-html**'s rules when it builds a deck. Installing both is recommended.

## Download

**As a ZIP**
1. Click the green **Code** button at the top of this page.
2. Click **Download ZIP** and unzip it.

**With git**
```bash
git clone https://github.com/min0-bee/portfolio-skills.git
```

## Install

**Claude app (claude.ai, desktop)**
1. Zip one skill folder (`skills/portfolio-deck-html`) as a whole. The ZIP should contain a `portfolio-deck-html` folder at the top with `SKILL.md` inside it.
2. Upload the ZIP from the skills section of settings. Skills and code execution / file creation need to be turned on.
3. Do the same for `skills/application-doc-loop`.

**Claude Code**
```bash
cp -r skills/portfolio-deck-html skills/application-doc-loop ~/.claude/skills/
```

Once installed, call a skill by name in a new chat (`/portfolio-deck-html`) or just ask for a portfolio deck.

## Run the build template yourself (optional)

The skills alone are enough for Claude to build a deck. Use the template if you want to edit things by hand.

```bash
pip install playwright && playwright install chromium
# requires poppler-utils (pdfunite, pdfinfo). macOS: brew install poppler
python templates/build_deck.py samples/sample_en.json out/
# to use the Pretendard font offline, point to a local woff2 folder
python templates/build_deck.py samples/sample_en.json out/ --font-dir path/to/pretendard/woff2
```

Copy `samples/sample_en.json` and replace the content to make your own deck. Each page's `type` is one of `cover`, `toc_axes`, `toc_row`, `divider`, `cards3`, `structure`, `screen`, `definition`, `verify`, `closing`, `appendix`.

## Quick start

Attach your resume or a career summary in a new chat and start like this. More examples are in [examples/prompts.en.md](examples/prompts.en.md).

```
/portfolio-deck-html

Build a test portfolio deck from the attached career summary, in English.
- One project, 8 pages or fewer
- One page each: cover, contents, divider, context, structure, decision, result, closing
- Write outcomes as "what changed", and use only numbers that appear in the document
- Show me the page plan first and wait for my answer
```

## Core principles

1. **Outcomes are what changed.** Not how much you produced (page counts, row counts), but whether the business moved, something new now exists, or a proposal was adopted.
2. **Rules come in three tiers.** Fixed rules never break, defaults change only with a reason, and judgment calls show two options when unsure.
3. **Every page is reviewed at real size.** No judging from thumbnails.
4. **Ask instead of guessing.** Facts and numbers that aren't in your documents are never invented.

## About the sample

Everyone, every company, project, and number in `samples/` is fictional. The screen images are mock screens drawn for the sample.

## License

[MIT](LICENSE). Modify, redistribute, or use commercially, as long as the copyright notice stays.
