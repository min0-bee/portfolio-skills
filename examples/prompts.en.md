# Prompt examples

Attach your materials (resume, career summary, an existing portfolio PDF, the job post) in a new chat and paste the example that fits. Replace only the `[ ]` parts.

## 1. Build a test deck (first try)

```
/portfolio-deck-html

Build a test portfolio deck from the attached career summary and resume, in English.
The goal is to check that the skill follows its rules.

Scope
- Only [project name], 8 pages or fewer
- One page each: cover, contents, divider, context, structure, decision, result, closing

Conditions
- Cover line: "[one-line pitch]"
- Write outcomes as "what changed"; use only numbers from the attached documents
- Don't invent anything that isn't in the documents; leave a blank and ask

Process
1. Before building, show the page plan (page | type | title | content | to confirm) and wait
2. After building, review every page at real size and give me a per-page review table
3. If you changed a default anywhere, say why
```

## 2. Build a full master deck

```
/portfolio-deck-html

Build a master portfolio from the attached materials that I can trim per company.
- Projects: [Project A], [Project B], [Project C]
- Cover line: [one-line pitch]; contents style: [two axes / one row of cards / one list]
- One divider per project, with "what changed" and "what I did"
- First, show a table of dates, titles, or numbers that disagree across my resume, career summary, and old portfolio
- Then show the page plan and wait for my answer
```

## 3. Trim a deck for one company

```
/application-doc-loop

Pick pages from my master deck for this job post.
[paste job post]

1. List the 3–5 things this company wants to see
2. Match pages in a table (what they want | matching page | what changed | weak spot)
3. Propose a deck of 15 pages or fewer and update the company name on the closing page
```

## 4. Review an existing deck only

```
/portfolio-deck-html

Review the attached portfolio PDF. Don't change anything.
Look at every page at real size and, per page, list:
① page type ② content fill ③ smallest text ④ where the eye lands first ⑤ fixed-rule violations.
For pages with large empty areas or text under 11pt, suggest fixes only.
```

## 5. Get options for a page that breaks the defaults

```
/portfolio-deck-html

Page [number] doesn't follow the default layout for its type.
Suggest whether to keep it or follow the default. Build both versions and give one line of pros and cons for each.
```

## 6. Write a cover letter or application page

```
/application-doc-loop

I'm applying to [company] for [role]. The job post and questions are below.
[job post]
[questions]

My experience materials are attached. Start with the job-post analysis and experience-matching table.
Once I pick an experience per question, continue with the edit table.
Only [my email] can be public.
```

## Tips

- **Keep the decisions yours.** The skills stop and ask whenever there's a choice. Reply "go with your recommendation" if you want to move faster.
- **Give feedback with screenshots.** Send a capture and say something like "too much empty space here"; the skill reproduces it at the same width before fixing.
- **Spell out anything that reads two ways.** "Fill the page" can mean "go wider than the text column" or "remove empty space", and the result differs.
