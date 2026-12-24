# Steal Nothing

A Codex skill for studying design references, exploring visual directions and learning from explicit feedback.

## Installation

Copy the [steal-nothing](steal-nothing/) directory into `~/.codex/skills/`. Start a new Codex session. Refresh the installed copy after updating this checkout.

## Try it

- “Study these screenshots. What makes the hierarchy easy to scan?”
- “Explore three directions for a shared calendar. Hold the rationale until I give feedback.”
- “What did my feedback change about the direction?”

## Optional private collection

Use supplied references directly or put the absolute path of a separate local collection in `~/.codex/steal-nothing-library.txt` on one line. The collection contains Markdown in `records/`, matching images in `previews/`, and a `build.py` viewer generator. Follow the collection README for its record format. The local collection is the only destination for saved references. Imported source labels are historical metadata.

Keep personal notes, screenshots, experiment results and credentials outside this repository. The [experiment template](steal-nothing/assets/experiment.md) is blank. Complete it in a private project.

## Discovery and critique

Start with supplied evidence and relevant local records. For fresh references or gaps, [Discover](steal-nothing/references/discover.md) searches the local `sources.jsonl` directory. Each line holds a category, title, url and notes describing what to study. Use focused web search when requested or when the directory cannot resolve the question. Motion studies can use 60fps and Hoverstat.es.

Try “Find an unexpected influence for this portfolio” or “Give me a short design critique exercise.” The [discovery guide](steal-nothing/references/discover.md) sets the research budget. The [practice guide](steal-nothing/references/practice.md) separates feedback from teaching and keeps reactions private.

## Optional implementation search

Once a web interaction is chosen, [FGLibs](https://fglibs.com/) can help find a library or component for a difficult implementation. Steal Nothing works without it. To enable the remote catalog, run `codex mcp add fglibs --url https://fglibs.com/mcp` and start a new session.

Try “We chose a draggable gallery with momentum across layout changes. Check FGLibs for a vanilla JS option and compare it with native browser APIs.”

The [lookup guide](steal-nothing/references/fglibs.md) limits what leaves the project and how many results to inspect. Routine UI work and creative exploration skip the catalog.

## Reference boards

Try “Expand this shopping study with different ways of browsing and let me compare pairs.” Then “Save the selected references to my local library.” The [board guide](steal-nothing/references/boards.md) covers evidence, comparison controls and batch saves. An explicit save can cover the whole study. The collection stays separate from this package.
