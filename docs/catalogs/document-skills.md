# Document Skills Catalog

This catalog covers the 21 skills under `skills-market/documents/`.

## Office and File Workflows

| Skill | Location | Focus |
|-------|----------|-------|
| [`officecli`](../../skills-market/documents/office/officecli/SKILL.md) | `documents/office/officecli` | General Office document inspection and modification via `officecli` |
| [`officecli-docx`](../../skills-market/documents/office/officecli-docx/SKILL.md) | `documents/office/officecli-docx` | Word-specific editing with `officecli` |
| [`officecli-pptx`](../../skills-market/documents/office/officecli-pptx/SKILL.md) | `documents/office/officecli-pptx` | PowerPoint-specific editing with `officecli` |
| [`officecli-xlsx`](../../skills-market/documents/office/officecli-xlsx/SKILL.md) | `documents/office/officecli-xlsx` | Spreadsheet-specific editing with `officecli` |
| [`docx`](../../skills-market/documents/formats/docx/SKILL.md) | `documents/formats/docx` | General `.docx` creation, editing, and document automation |
| [`pptx`](../../skills-market/documents/formats/pptx/SKILL.md) | `documents/formats/pptx` | Presentation creation and editing workflows |
| [`xlsx`](../../skills-market/documents/formats/xlsx/SKILL.md) | `documents/formats/xlsx` | Spreadsheet creation, cleanup, and restructuring |
| [`pdf`](../../skills-market/documents/formats/pdf/SKILL.md) | `documents/formats/pdf` | PDF extraction, assembly, OCR, and form handling |

## Design and Presentation

| Skill | Location | Focus |
|-------|----------|-------|
| [`algorithmic-art`](../../skills-market/documents/design/algorithmic-art/SKILL.md) | `documents/design/algorithmic-art` | Generative art with p5.js |
| [`canvas-design`](../../skills-market/documents/design/canvas-design/SKILL.md) | `documents/design/canvas-design` | Static visual design for posters and report-style artifacts |
| [`figure-assets`](../../skills-market/documents/design/figure-assets/SKILL.md) | `documents/design/figure-assets` | Pick and adapt editable workflows, model diagrams and Python plots from the [Figure Assets gallery](https://chenyiru3.github.io/Figure_assets/gallery/) |
| [`scientific-figure-polish`](../../skills-market/documents/design/scientific-figure-polish/SKILL.md) | `documents/design/scientific-figure-polish` | Assemble and refine manuscript panels with [measured layouts](../../skills-market/documents/design/scientific-figure-polish/references/figure-assets.md), aligned data frames, shared legends and print checks |
| [`theme-factory`](../../skills-market/documents/design/theme-factory/SKILL.md) | `documents/design/theme-factory` | Theme systems for slides, docs, and web artifacts |
| [`brand-guidelines`](../../skills-market/documents/design/brand-guidelines/SKILL.md) | `documents/design/brand-guidelines` | Applying Anthropic brand colors and typography |
| [`slack-gif-creator`](../../skills-market/documents/media/slack-gif-creator/SKILL.md) | `documents/media/slack-gif-creator` | Slack-optimized animated GIF creation |

## Web and Interactive Artifacts

| Skill | Location | Focus |
|-------|----------|-------|
| [`frontend-design`](../../skills-market/documents/design/frontend-design/SKILL.md) | `documents/design/frontend-design` | Production-grade frontend styling and layout |
| [`web-artifacts-builder`](../../skills-market/documents/design/web-artifacts-builder/SKILL.md) | `documents/design/web-artifacts-builder` | Multi-component HTML and React artifacts |
| [`webapp-testing`](../../skills-market/documents/design/webapp-testing/SKILL.md) | `documents/design/webapp-testing` | Playwright-based local app testing and debugging |

For a new scientific figure, choose a template with `$figure-assets` and arrange the panels with `$scientific-figure-polish`. For an existing figure, start with the latest approved artwork and the panel skill.

> Use $figure-assets to show four markers on the same embedding. Then use $scientific-figure-polish to align those maps with a marker summary at 183 mm and verify the exported PDF.

## Collaboration and Media

| Skill | Location | Focus |
|-------|----------|-------|
| [`doc-coauthoring`](../../skills-market/documents/collaboration/doc-coauthoring/SKILL.md) | `documents/collaboration/doc-coauthoring` | Structured collaboration for writing docs, specs, and proposals |
| [`internal-comms`](../../skills-market/documents/collaboration/internal-comms/SKILL.md) | `documents/collaboration/internal-comms` | Internal updates, FAQs, incident reports, and status writing |
| [`imgur-cli`](../../skills-market/documents/media/imgur-cli/SKILL.md) | `documents/media/imgur-cli` | Uploading and deleting images through the local `imgur` CLI |

## Meta-Documentation and Workflow Utilities

| Skill | Location | Focus |
|-------|----------|-------|
| [`skill-creator`](../../skills-market/core/dev/skill-creator/SKILL.md) | `core/dev/skill-creator` | Creating and refining skills for this ecosystem |
| [`skill-cutter`](../../skills-market/core/dev/skill-cutter/SKILL.md) | `core/dev/skill-cutter` | Auditing or trimming skills to reduce context cost and narrow activation triggers |

`skill-cutter` is imported from [swyxio/skills](https://github.com/swyxio/skills/tree/main/skill-cutter), including its `agents/openai.yaml` metadata.

## Notes

- The document domain is broader than office files; it also includes web artifacts, visual design, and meta-tools for creating skills and documentation.
- `officecli-*` and the generic `docx`/`pptx`/`xlsx` skills overlap by intent but differ in execution method.
