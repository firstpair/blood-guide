#!/usr/bin/env python3
"""Put The Blood Guide together from Anomaly's cards: python3 scripts/assemble.py

Reads upstream/ and book/opening.md, and writes build/blood-guide.md. The words of the cards stay as they are.
What changes is listed in book/opening.md, and the last step checks that nothing else did."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
UP = ROOT / "upstream"
TAG = "https://github.com/anomalyco/blood/blob/v0.0.24/"


def anchor(title):
    """The name that Pandoc's gfm reader gives a heading."""
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def literal(text):
    """The value of a Blood string literal without its quotes, except for the names it interpolates."""
    marks = {"n": "\n", '"': '"', "\\": "\\", "t": "\t"}
    return re.sub(r"\\(.)", lambda m: marks[m[1]], text)


source = (UP / "cli_guide.blood").read_text()
values = {name: literal(value) for name, value in re.findall(r'^priv const (\w+): str = "((?:[^"\\]|\\.)*)"$', source, re.M)}
verbs = re.findall(r'verb: "(\w+)"', (UP / "verbs.blood").read_text().split("VERB_SPECS", 1)[1].split("\n]", 1)[0])
assert len(verbs) == 19


def printed(function):
    """What guide_text() or guide_std_text() returns."""
    body = source.split(f"pub fn {function}() -> str {{", 1)[1].split("std.text.join([\n", 1)[1].split('\n    ], "\\n")', 1)[0]
    lines = []
    for item in body.split("\n"):
        item = item.strip().removesuffix(",")
        if item in values:
            lines.append(values[item])
            continue
        assert item[0] == item[-1] == '"', item
        text = literal(item[1:-1])
        text = text.replace("${verbs.len()}", str(len(verbs))).replace('${std.text.join(verbs, ",")}', ",".join(verbs))
        text = text.replace("$GUIDE_STD_ROOTS", values["GUIDE_STD_ROOTS"]).replace("${d}", "$")
        lines.append(text)
    # GUIDE_HOST_CLI is a literal of its own, and prints a dollar for each `$$`.
    return "\n".join(lines).replace("$$", "$")


topics = [line.split("\t") for line in (UP / "guide/topics.tsv").read_text().splitlines() if not line.startswith("#")]
assert len(topics) == 14
cards = {name: (UP / f"guide/{name}.md").read_text() for name, *_ in topics}
packages = (UP / "packages.md").read_text().replace("# Blood packages", "# Blood’s own packages", 1)
places = {name: anchor(text.splitlines()[0][2:]) for name, text in cards.items()}
places |= {"std": "the-everyday-standard-library", "list": "about-this-edition"}
include = "<!-- include: pkg/README.md -->"
assert cards["packages"].count(include) == 1

chapters = []
for name, text in cards.items():
    was = text
    # `blood guide effects` opens the chapter that has the card.
    text = re.sub(r"`blood guide (\w+)`", lambda m: f"[{m[0]}](#{places[m[1]]})" if m[1] in places else m[0], text)
    text = text.replace("This list is [`pkg/README.md`](../../pkg/README.md):\n\n" + include,
                        "This list is [`pkg/README.md`](#bloods-own-packages), the last chapter but one.")
    text = text.replace("](../releasing.md", f"]({TAG}docs/releasing.md")
    assert not re.search(r"\]\((?!#|https:)", text), name
    # Undo the links, and the words have to be Anomaly's again.
    back = re.sub(r"\[(`blood guide \w+`)\]\(#[\w-]+\)", r"\1", text)
    back = back.replace(f"]({TAG}docs/releasing.md", "](../releasing.md").replace(
        "This list is [`pkg/README.md`](#bloods-own-packages), the last chapter but one.",
        "This list is [`pkg/README.md`](../../pkg/README.md):\n\n" + include)
    assert back == was, name
    chapters.append(text.strip())
assert not re.search(r"\]\((?!#|https:)", packages)

overview = printed("guide_text")
start = f"""# The one-screen start

`blood guide` prints this:

```text
{overview.strip()}
```

A project with these two files passes `blood check`, and Anomaly tests that it does."""
std = f"""# The everyday standard library

`blood guide std` prints this card. In a signature, `str` is an argument’s type, and `->` comes before what you get back.

```text
{printed("guide_std_text").strip()}
```"""
contents = "\n".join(f"| [`blood guide {name}`](#{places[name]}) | {summary} |" for name, _, _, summary in
                     (("std", "", "", "Signatures you need every day: text, bytes, vectors, maps, files, JSON and tests"),
                      *((n, b, t, s.replace("<", "\\<")) for n, b, t, s in topics)))
opening = (ROOT / "book/opening.md").read_text().replace("{contents}", contents)
rights = "# License\n\nThe text of the cards comes from Blood, under this license.\n\n```text\n" + (ROOT / "LICENSE-Blood").read_text().strip() + "\n```"

book = "\n\n".join([opening.strip(), start, std, *chapters, packages.strip(), rights]) + "\n"
# Pandoc has no colors for Blood, and Rust's are close.
book = re.sub(r"^```blood$", "```rust", book, flags=re.M)
titles = [anchor(t) for t in re.findall(r"^# (.+)$", re.sub(r"^```.*?^```$", "", book, flags=re.M | re.S), re.M)]
assert len(titles) == len(set(titles)) == 19, titles
for target in re.findall(r"\]\(#([\w-]+)\)", book):
    assert target in titles, target
(ROOT / "build").mkdir(exist_ok=True)
(ROOT / "build/blood-guide.md").write_text(book)
print(f"{len(titles)} chapters, {len(book.split())} words; `blood guide` is {len(overview.encode())} bytes of at most 2200, "
      f"std {len(printed('guide_std_text').encode())} of at most 5120")
