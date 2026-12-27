# Your private library

Open **index.html** in a browser. Search locally or choose Discover for a directory of external links. Ask your assistant to save a reference using Steal Nothing, or add it by hand.

## First record

Save a UTF-8 file in records/ with a short lowercase name such as `sample.md`. Use letters, digits and hyphens. Keep both blank lines in this fictional example.

```md
# Sample print index

url: https://example.org/
category: Print
date: 2026-01-15
tags: catalog, grouping, format

Observation — The fictional index groups editions by paper size.
Transfer — Try a size comparison before the filter menu.
```

Use the actual source, capture date and a concrete detail. Check for the same URL and section first. Category and URL are required. Date, tags and collection are optional. For an inspected image add a matching previews/sample.jpg, .png or .webp. For a second view, add previews/sample-second.jpg and end the note with `[Second view](../previews/sample-second.jpg)`. Replace sample with your stem. For motion add the original playback link, a timestamp and the behavior you observed.

Run `python3 build.py` here, refresh the page and search by title. To remove an item, remove its record and associated previews, then rebuild. The viewer embeds every record, including its notes. Never edit or share the generated page as a public document.

## What stays here

- The viewer reads records, previews and sources.jsonl. Each directory entry has category, title, url and notes. Use an HTTPS link.
- preferences.md holds confirmed, reusable preferences. practice/feedback.md holds your reactions. experiments/ holds private mappings and results. These stay outside the viewer.
- The supplied .gitignore excludes the entire library. It cannot protect against sync services, attachments or uploads. Avoid shared folders. Back up this folder privately.
- The setup script writes two path files under ~/.steal-nothing. To move this library, update the absolute paths in library.txt and preferences.txt. To disconnect it, remove only the pointers you created. Updating the skill leaves the library and its copy of the viewer unchanged.

## Typography

Choose Typography in the viewer to browse local specimens, compare up to three families or test a pairing. [Search, licensing and contribution guide](typography/README.md). Live text requests only selected files from GitHub. Keep original fonts and notices outside this repository.
