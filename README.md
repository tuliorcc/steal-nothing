# Steal Nothing

A portable design skill that uses what you like, what you reject and **why** to explore original directions for a new brief.

Tell your assistant “I like seeing a lot of options at once because I want to compare them.” One project could call for a shelf of covers. Another could use a compact table or an index with an expandable preview. Compare the results, critique them and decide what should carry forward.

The skill learns through **explicit, editable feedback**. It keeps project reactions separate from reusable preferences. Your brief and audience still come first. References are optional.

![Three illustrated directions for the same reading catalog](examples/reading-room.svg)

*Same books, three decisions. Browse by cover, follow a recommendation or find something short.* [Try the fictional exercise](examples/README.md).

## Choose how to use it

**In a chat** — Paste or attach [CHAT.md](steal-nothing/CHAT.md) with your brief and any preferences you want to share. This standalone exercise covers feedback and ideation. In a new session, bring the notes you want to reuse. No installation or file access required.

**In an agent that supports skills** — Copy the entire inner [steal-nothing](steal-nothing/) folder to the skills location supported by your host. Select Steal Nothing or ask the agent to read SKILL.md and the relevant guides. Automatic discovery and invocation syntax depend on the host. The optional agents/openai.yaml metadata is only for clients that use it.

**With a local library** — Use the same private Markdown preferences and references across assistants you trust with these files. Agents need access to the configured paths. If home directories differ, provide the paths explicitly. Setup and the viewer are optional.

Experimental 0.1.0. Installation was tested locally with Codex. Other clients may require manual loading. There is no automatic cross-device sync.

<details>
<summary>Codex installation example for macOS or Linux</summary>

From the repository root, for a first installation:

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/steal-nothing" && cp -R steal-nothing "$HOME/.agents/skills/"
```

The command skips an existing installation. If you already installed the skill, update the existing copy instead of installing a second one. Keep personal data outside the package. Open a new Codex session and choose `$steal-nothing`. If it is missing, check that `~/.agents/skills/steal-nothing/SKILL.md` exists and restart Codex. See [Codex skill locations](https://developers.openai.com/codex/skills/).

</details>

## Your first five minutes

1. **Study.** Attach a screenshot you can share, or use the [sample](examples/reading-room.svg). Ask “Use Steal Nothing. What do I notice first, and which detail makes that happen?”
2. **Explore.** “Use that principle to suggest three directions for a small bookshop. Keep the catalog and audience fixed.”
3. **Review.** “I like the shelf for browsing, but the list is clearer when I’m in a hurry. Keep that reaction specific to this project.”

These work with supplied evidence alone. For recurring use, set up your own private library.

## Start a collection

With a local agent, ask **“Use Steal Nothing to set up my private reference library.”** The [setup guide](steal-nothing/references/setup.md) covers first use and existing installations. The optional viewer needs Python 3.9+ and a modern browser. No extra Python packages or hosted service are required. From the repository root you can also run setup yourself.

```sh
python3 steal-nothing/scripts/setup.py
```

The script creates a new folder at `~/Steal Nothing Library` and two local path files under `~/.steal-nothing`. Use `--library "/absolute/path/to/new folder"` for a different private location. It leaves existing libraries and settings intact. Open the generated `index.html` to search, or choose **Discover** to browse 32 external sources. [Library format and removal instructions](steal-nothing/assets/starter-library/README.md).

Try “Save this page for its product photography. I like how the hand gives the object scale.” Reopen the viewer and search for the title. A URL and a short note are enough when an image is unavailable.

## Typography

Choose **Typography** in the optional viewer for offline type proofs, adjustable live text and pairings. The starter includes 47 families and 16 pairings, separate from your saved work. Only a requested live cut goes online. No font binaries are included.

Try “Compare three type directions for a mobile game with Portuguese labels and offline embedding.” The [agent guide](steal-nothing/references/typography.md) starts with a compact index. See [catalog and contributions](steal-nothing/assets/starter-library/typography/README.md) for setup, source credits, verification and license checks.

## What else can I do?

| Ask your assistant | What happens |
| --- | --- |
| “Find an unexpected influence for a gift shop.” | [Discover](steal-nothing/references/discover.md) looks for a specific gap, with focused web searches when useful. |
| “Show me how these stores help me choose a set.” | [Reference boards](steal-nothing/references/boards.md) compare relevant states. Save a batch when you choose. |
| “Where would motion help this flow?” | [Motion](steal-nothing/references/motion.md) considers stillness, interruption, repetition and reduced motion. |
| “Compare two versions without revealing the rationale.” | [Explore](steal-nothing/references/explore.md) stores the mapping privately before presentation. |
| “Give me a critique exercise from my unreviewed references.” | [Practice](steal-nothing/references/practice.md) asks for a first impression before teaching vocabulary. Scheduling is optional and requires a scheduler. |

## Privacy and limits

- Personalization uses your files and explicit feedback. The skill does not train a model. A saved reference carries no automatic endorsement. [Review](steal-nothing/references/review.md) separates project feedback from confirmed preferences.
- The starter is empty. The local viewer embeds your record notes. Keep it, screenshots, preferences, journal and experiment keys outside public repositories. Git ignore rules do not protect files from sharing or cloud sync.
- The setup script and local search work offline. Your assistant can process selected material in your session. External searches send queries to other services. Ask for “supplied material only” or “library only” to restrict research. Some sources require accounts. Check rights before redistributing third-party work.
- Other design skills are optional. For a difficult web interaction, an optional [FGLibs lookup](steal-nothing/references/fglibs.md) can compare dependencies with the existing stack. For MCP-capable hosts, the optional endpoint is `https://fglibs.com/mcp`. Its catalog receives generic queries. Check current licenses and documentation before adoption.
- Screenshots cannot verify motion or usability. The example is illustrative. There is no claim that the skill improves every design.

[Validation and release checks](tests/README.md) · [MIT license](LICENSE)
