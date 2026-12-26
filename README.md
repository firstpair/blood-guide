# The Blood Guide, a First Pair edition

Anomaly's guide to the [Blood](https://github.com/anomalyco/blood) programming language, made into a book by [First Pair Press](https://firstpair.press). It has the fourteen cards of `blood guide` as they were in Blood 0.0.24, the two pages that the command writes itself, and the list of Blood's own packages.

- `upstream/` holds Anomaly's files, copied without change. `upstream/README.md` names the commit.
- `book/opening.md` is ours: what the book is, how to read it, and what we changed.
- `scripts/assemble.py` puts the book together, and stops if any word of a card has changed.
- `book/layout.typ` and `book/reader.css` set the type. The builder is First Pair's.

The cards are under Blood's MIT license, in `LICENSE-Blood`. First Pair Press isn't affiliated with Anomaly.

[FIRSTPAIR.md](FIRSTPAIR.md) says how to build and publish the book.
