---
name: cv-tailor
description: "Genera un PDF del CV del usuario adaptado a una vacante concreta, en el idioma de la oferta y sin inventar nada, y opcionalmente registra la postulación en su base de Notion. Úsala cuando comparta una oferta de empleo o pida adaptar su hoja de vida."
---

# CV Tailor

Generates a tailored, polished PDF of the user's CV for a specific job posting, and can log the application in their Notion tracker.

## Where the data lives

The CV data is in the user's Notion page titled **About me**. Find it with `notion-search` and read it with `notion-fetch`. If the page doesn't exist, is empty, or several pages match and it isn't clear which holds the CV, follow the `juki-personal:setup` skill or ask. Never fill gaps from a template or from memory.

## What this skill does

1. Reads a job posting (pasted text, link, or uploaded file)
2. Rewrites the professional summary to lead with the most relevant strengths for that posting
3. Reorders/re-emphasizes existing skills and experience bullets to match the posting's requirements
4. Renders everything into a clean, single-column, ATS-safe PDF
5. Optionally logs the application as an item in the user's Notion job-tracking database

**Golden rule — never fabricate.** All content must come from the **About me** page. Follow the "Tailoring Notes" section of that page. Tailoring means reordering, re-emphasizing, and lightly rephrasing existing facts — never inventing skills, technologies, employers, dates, achievements, or a stronger language-proficiency level than what's stated. If a posting wants something the base data doesn't support, don't claim it on the CV — flag the gap to the user in your reply instead, so they can decide how to handle it elsewhere (cover letter, interview). This rule applies to the CV only — the Notion log in step 9 is explicitly different: there, "skills requested" should reflect what the posting asks for, gaps included, since the point of that field is to track what the market wants against what the user has.

## Workflow

### 1. Get the job posting
- Pasted text → use directly.
- A link → try fetching it. Most job boards (especially LinkedIn) require login and can't be fetched directly; if it fails, ask the user to paste the job description text instead rather than guessing at the content.
- An uploaded file → read it (see the file-reading / pdf-reading skills for extraction).

### 2. Detect the posting's language
Output the tailored CV in whichever language the posting is in (English or Spanish). If genuinely mixed or ambiguous, ask.

### 3. Read the base data
Always re-read the **About me** page — it's the single source of truth for every fact that can appear on the CV. Don't rely on facts recalled from earlier in the conversation; the page may have been updated since.

### 4. Analyze the posting
Identify the top requirements, technologies, seniority level, and keywords it emphasizes. If a large share of the posting's core requirements aren't backed by the **About me** page (several must-have technologies missing, not just one), it's worth surfacing that to the user before generating — they may have real experience that just hasn't been captured yet (see "Updating the base data" below), in which case getting it into the base data first produces a stronger, still-honest CV.

### 5. Tailor the content
- **Title line**: reword to lead with whichever of the user's strengths best match the posting, using only technologies/roles present in the base data.
- **Summary** (2–4 sentences): rewrite to foreground the matching experience first.
- **Experience bullets**: reorder each job's existing bullets so the most relevant ones lead. Never delete a bullet or invent a new one; light rewording for clarity is fine as long as it stays factually equivalent to the base data.
- **Skills section**: reorder categories so the most relevant lead.
- **Certifications, education, languages**: carry over unchanged — never upgrade a stated language level or add a credential not listed.
- If outputting in Spanish, translate faithfully; keep technology/product/framework names in their original form (e.g. "AWS EventBridge", "Vue.js").
- Watch for false equivalence between similar-sounding technologies (e.g. Nuxt.js vs. Next.js — same category of tool, different ecosystem). Don't relabel one as the other on the CV even if they're conceptually close; note the transferable-skill angle to the user for the cover letter/interview instead.

### 6. Generate the PDF
Use `${CLAUDE_SKILL_DIR}/scripts/cv_template.py`'s `build_cv_pdf(data, output_path)`. Build the `data` dict per the schema in that file's docstring — don't build a new template from scratch, so every version stays visually consistent and ATS-safe (single column, standard fonts, plain text bullets, no tables/graphics/columns).

For Spanish output, pass translated section labels, e.g.:
```python
"labels": {
    "summary": "RESUMEN PROFESIONAL",
    "experience": "EXPERIENCIA PROFESIONAL",
    "skills": "HABILIDADES TÉCNICAS",
    "certifications": "CERTIFICACIONES Y EDUCACIÓN",
    "languages": "IDIOMAS",
}
```

### 7. Name and save the file
Save to the environment's output folder, or to `~/Documents/cv` when running on the user's machine, as:
`CV-{Name}-{Company}-{RoleShort}-{EN|ES}.pdf`

### 8. Present and summarize
Give the user the file path (or share the file if the environment allows it). Then briefly summarize, as a few bullets not a wall of text:
- What was reprioritized/reworded and why, tied to specific posting requirements.
- Any honesty flags: requirements the base data doesn't support, so the user knows what the CV can't claim for them.

### 9. Log the application in Notion (when the user asks, or offer once after step 8)
The tracker is usually called "postulaciones laborales"; confirm it rather than assuming the name has stayed the same:

- Use `notion-search` to find the job-applications tracking database, then `notion-fetch` it to read the *current* schema — property names, types, and status/multi-select options can change, so don't reuse a schema from a previous run without re-checking.
- Known shape at time of writing: `Name` (title), `Empresa` (text), `Dónde apliqué` (text), `Link oferta` (url), `Fecha de envío` (date), `Estado` (status: Enviada/En proceso/Entrevista/Oferta/Rechazada), `Habilidades pedidas` (multi_select), `CV enviado` (file).
- Ask the user for whatever isn't already established in the conversation: where they applied (platform/URL), whether the CV has actually been sent and when, and what `Estado` to set. This is tracking data they'll rely on later — don't guess dates or status.
- `Name`: `"{Company} — {Role}"`.
- `Habilidades pedidas`: populate with the posting's actual key requirements — this is the one place in this skill where the content should reflect the posting, not just what the user's CV backs up, because the point is to see demand vs. their skill set over time. Reuse existing multi-select options where they match. If the posting needs options that don't exist yet, add them with `notion-update-data-source` (`ALTER COLUMN "Habilidades pedidas" SET MULTI_SELECT(...)`) — the ALTER replaces the *entire* option list, so always include every existing option with its original color alongside the new ones, or earlier options get silently deleted.
- Page content: summarize the posting's required stack, what matches the user's base CV, and the honest gaps from step 4/8 — so the Notion item is useful on its own without reopening this conversation.
- Store the CV PDF in Google Drive and point `CV enviado` at it, instead of uploading the file into Notion:
  1. Upload with the Google Drive `create_file` tool: `title` set to the filename, `contentMimeType: application/pdf`, `disableConversionToGoogleType: true` (without it the PDF is converted to a Google type), and `parentId` set to the id of the user's CV folder, found with `search_files` by name ("hoja de vida"). Pass the file the way the tool accepts it in your environment; never hand-encode the bytes. If it can't be uploaded, say so and give the user the local path.
  2. Put the returned `viewUrl` into `CV enviado` as a single-element array. Notion keeps an external URL in a file property as a link, so this needs no new property and no schema change.
  3. Link the Drive file from the page's CV section too, so the Notion item reads well on its own.
  - Always pass `parentId`, or the file lands in the Drive root. If the folder isn't found, ask for its name instead of uploading to the root.
  - Drive files are private by default. If the user plans to share the Notion item, tell them the link won't open for others until they change the file's sharing in Drive — don't change sharing yourself.
  - Do NOT use `notion-create-file-upload` followed by a POST to `upload_url` from a sandbox: `api.notion.com` can be blocked by the egress proxy.

## Updating the base data

If the user shares a correction or clarifying detail about their actual experience (e.g. "the real focus of that work was X, not Y", or new experience like a side project), update the **About me** page directly so future tailored CVs reflect it going forward — write it in as its own bullet/entry/skill line rather than folding it into an existing one, so the source stays traceable to what they actually said. Ask for whatever's needed to keep entries accurate (dates, company/project names) rather than filling gaps with a placeholder. For a substantive rewrite (title/summary/bullet reordering), regenerate the base preview and confirm it looks right before moving on. Minor factual edits (email, phone, a date) can just be applied.

## Files in this skill
- `scripts/cv_template.py` — reusable ATS-safe PDF builder (`build_cv_pdf(data, output_path)`); see its docstring for the full data schema.

The CV data is not part of the plugin: it lives in the user's Notion.
