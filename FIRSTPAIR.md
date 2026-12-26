# The Blood Guide on First Pair

slug: blood-guide
shelf: programming
default_edition: full

## Ownership

This repository owns the opening, the typesetting, the cover and the headboard, and copies the guide from Blood's repository. See NOTICE. First Pair owns the builder, the catalog, the readers and the uploads. Read `~/src/firstpair/AGENTS.md` before you publish.

## Build

```sh
python3 scripts/assemble.py
"$HOME/src/firstpair/publishing/scripts/build-library-book.sh" --repo-root "$PWD"
```

For a newer Blood, replace the files in `upstream/` from the new tag, change the version and date in `book/opening.md`, `book/layout.typ`, `metadata.yaml`, `scripts/assemble.py` and `upstream/README.md`, and raise the version in `book.build.json`.

## Publish

Commit and push, build from that commit, and then run this in `~/src/firstpair`:

```sh
publish_blood_guide() {
  npm run library:publish -- "$HOME/src/blood-guide" \
    --title "The Blood Guide" \
    --kicker "Fourteen cards from the compiler" \
    --accent "#b01e2e" \
    --source "https://github.com/firstpair/blood-guide" \
    --website "https://blood.fast/" \
    --tags "Blood,Anomaly,Systems programming,Ownership,Effects" \
    --version-label "Original Edition" \
    --lang en "$@"
}
publish_blood_guide --dry-run --no-build --no-smoke --no-deploy --no-icloud
publish_blood_guide --no-deploy
```

Pushing First Pair deploys it. Compare the public PDF and EPUB with the build, and open the reader. Then change the book card on blood.fast as its README says.
