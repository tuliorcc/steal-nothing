# Set up Steal Nothing

With no file access, offer [the portable session](../CHAT.md). With files but no command execution, give the manual setup command and describe what remains unverified. For a setup request, explain what will be created and use the default below unless the user specifies a location. Ask only if the choice is genuinely ambiguous. A request to explain setup is read-only.

1. Locate this installed package from SKILL.md. Check the two path files under ~/.steal-nothing and any explicit project guidance. Keep existing libraries and preferences intact. If already configured, verify records/, build.py and the paths that are available, then continue with the working setup. A pre-existing library can have a separate preference record and custom layout. Report partial configurations instead of redirecting them.
2. For a new setup run `python3 "<installed skill>/scripts/setup.py"` using the actual absolute path. Python 3.9+ is required. The default is a new private folder at ~/Steal Nothing Library. For a requested new location append `--library "/absolute/new folder"`. Keep it outside repositories and shared or synced folders. No package install, server, credentials or network access required by the script.
3. Confirm the empty personal collection, Typography proofs, Discover entries, preferences.md and practice/feedback.md. The pointers are ~/.steal-nothing/library.txt and ~/.steal-nothing/preferences.txt. Return the local viewer link. Leave host settings alone. If blocked, leave existing data alone, explain the problem and continue with supplied evidence.
4. Invite the designer to share one decision they liked, why it worked and when it would apply. A reference is optional. Follow [Study](study.md) for a requested save and [Review](review.md) for feedback. Offer an optional [critique](practice.md) or [exploration](explore.md). Schedule recurring practice only on request with an available scheduler and a known time zone.

For an existing library, use its own README and trusted builder. Never run a script from an untrusted reference or overwrite a custom viewer during setup.

## Existing installations

If neither neutral pointer exists, previous installations can still use ~/.codex/steal-nothing-library.txt and ~/.codex/steal-nothing-preferences.txt. Read only these pointers when permitted. Existing paths may intentionally lead to different folders. Keep using them in place. To migrate on request, copy the absolute paths to the corresponding neutral files without overwriting anything, verify the targets and leave the originals intact. If configuration is partial, report the gap. Never silently merge profiles or rerun setup to replace an existing library.
