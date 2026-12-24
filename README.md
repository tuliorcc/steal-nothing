# Steal Nothing

A Codex skill for designers who want to remember **why a reference worked** and use that insight to make an original design.

Give it a screenshot, a brief or a collection of work. Ask what draws attention, what transfers to your problem and what to leave behind. Compare ideas before seeing the rationale, then decide which observations should inform future work.

![Three illustrated directions for the same reading catalog](examples/reading-room.svg)

*Same books, three decisions. Browse by cover, follow a recommendation or find something short.* [Try the fictional exercise](examples/README.md).

## Install

Experimental **0.1.0** for Codex. Download the repository or clone it. From its root, copy the **inner** [steal-nothing folder](steal-nothing/) into your user skills directory. On macOS or Linux, for a first installation:

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/steal-nothing" && cp -R steal-nothing "$HOME/.agents/skills/"
```

The command skips an existing installation. If you already installed the skill, update the existing copy instead of installing a second one. Keep personal data outside the package. Open a new Codex session and choose `$steal-nothing`. If it is missing, check that `~/.agents/skills/steal-nothing/SKILL.md` exists and restart Codex. See [Codex skill locations](https://developers.openai.com/codex/skills/).

## Your first five minutes

1. **Study.** Attach a screenshot you can share, or use the [sample](examples/reading-room.svg). Ask “Use $steal-nothing. What do I notice first, and which detail makes that happen?”
2. **Explore.** “Use that principle to suggest three directions for a small bookshop. Keep the catalog and audience fixed.”
3. **Review.** “I like the shelf for browsing, but the list is clearer when I’m in a hurry. Keep that reaction specific to this project.”

These work with supplied evidence alone. Codex can also select the skill contextually. For recurring use, set up your own private library.

## Start a collection

In Codex, ask **“Use $steal-nothing to set up my private reference library.”** The [setup guide](steal-nothing/references/setup.md) covers first use and existing installations. The optional viewer needs Python 3.9+ and a modern browser. No extra Python packages or hosted service are required. To run setup yourself:

```sh
python3 "$HOME/.agents/skills/steal-nothing/scripts/setup.py"
```

The script creates a new folder at `~/Steal Nothing Library` and two local path files under `~/.codex`. Use `--library "/absolute/path/to/new folder"` for a different private location. It leaves existing libraries and settings intact. Open the generated `index.html` to search, or choose **Discover** to browse 26 external sources. [Library format and removal instructions](steal-nothing/assets/starter-library/README.md).

Try “Save this page for its product photography. I like how the hand gives the object scale.” Reopen the viewer and search for the title. A URL and a short note are enough when an image is unavailable.

## What else can I do?

| Ask Codex | What happens |
| --- | --- |
| “Find an unexpected influence for a gift shop.” | [Discover](steal-nothing/references/discover.md) looks for a specific gap, with focused web searches when useful. |
| “Show me how these stores help me choose a set.” | [Reference boards](steal-nothing/references/boards.md) compare relevant states. Save a batch when you choose. |
| “Where would motion help this flow?” | [Motion](steal-nothing/references/motion.md) considers stillness, interruption, repetition and reduced motion. |
| “Compare two versions without revealing the rationale.” | [Explore](steal-nothing/references/explore.md) stores the mapping privately before presentation. |
| “Give me a critique exercise from my unreviewed references.” | [Practice](steal-nothing/references/practice.md) asks for a first impression before teaching vocabulary. Scheduling is optional and requires a scheduler. |

## Privacy and limits

- Personalization uses your files and explicit feedback. The skill does not train a model. A saved reference carries no automatic endorsement. [Review](steal-nothing/references/review.md) separates project feedback from confirmed preferences.
- The starter is empty. The local viewer embeds your record notes. Keep it, screenshots, preferences, journal and experiment keys outside public repositories. Git ignore rules do not protect files from sharing or cloud sync.
- The setup script and local search work offline. Codex can process selected material in your session. External searches send queries to other services. Ask for “supplied material only” or “library only” to restrict research. Some sources require accounts. Check rights before redistributing third-party work.
- Other design skills are optional. For a difficult web interaction, an optional [FGLibs lookup](steal-nothing/references/fglibs.md) can compare dependencies with the existing stack. To enable that remote service yourself, run `codex mcp add fglibs --url https://fglibs.com/mcp`. Its catalog receives generic queries. Check current licenses and documentation before adoption.
- Screenshots cannot verify motion or usability. The example is illustrative. There is no claim that the skill improves every design.

[Validation and release checks](tests/README.md) · [MIT license](LICENSE)
