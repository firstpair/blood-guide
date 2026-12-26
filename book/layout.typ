#let night = rgb("#101b36")
#let ink = rgb("#1c2436")
#let blood = rgb("#b01e2e")
#let drop = rgb("#e5484d")
#let paper = rgb("#f4f5fa")
#let sans = "Avenir Next"
#let mono = ("Menlo", "STIX Two Math")
#let rule() = line(length: 100%, stroke: .65pt + rgb("#c9cfdf"))
#let label(words) = text(font: sans, weight: "bold", size: 8.8pt, tracking: 1.1pt, words)
#let sun(size) = box(width: size, height: size, baseline: 11%)[#circle(radius: size / 2, fill: drop)]
#set document(title: "The Blood Guide", author: "Anomaly", description: "Anomaly’s guide to the Blood programming language")
#set page(paper: "us-letter", margin: (x: 64pt, top: 65pt, bottom: 62pt),
  header: [
    #set text(fill: night)
    #sun(9pt) #h(3pt) #label("THE BLOOD GUIDE") #h(1fr) #label("BLOOD 0.0.24")
    #v(-4pt)
    #rule()
  ],
  footer: [
    #rule()
    #v(-4pt)
    #set text(font: sans, size: 9pt, fill: night)
    #link("https://github.com/anomalyco/blood")[github.com/anomalyco/blood]
    #h(1fr)
    #context counter(page).display("1")
  ])
#set text(font: ("STIX Two Text", "STIX Two Math"), size: 11pt, fill: ink, lang: "en")
#set par(leading: .57em, spacing: 1em)
#set enum(spacing: 7pt, indent: 3pt)
#set list(spacing: 7pt, indent: 2pt)
#show link: set text(fill: blood)
#show heading: set text(font: sans, fill: night, weight: "bold")
#show heading.where(level: 1): set text(size: 22pt)
#show heading.where(level: 2): set text(size: 15pt, fill: blood)
#show raw: set text(font: mono, size: 8.9pt, fill: night)
#show raw.where(block: true): it => block(
  width: 100%, inset: (x: 11pt, y: 9pt), fill: paper, stroke: (left: 1.8pt + drop), breakable: it.text.split("\n").len() > 22,
)[
  #set par(leading: .46em)
  #show raw: set text(font: mono, size: 8pt)
  #it
]
#set table(inset: 5pt, stroke: none, fill: (x, y) => if y == 0 { night } else if calc.odd(y) { paper } else { white })
#show table: set text(font: sans, size: 9.4pt)
#show table.cell: set align(left)
#show table.cell.where(y: 0): set text(fill: white, weight: "bold")
#show table: it => {
  show raw: set text(size: 8pt)
  it
}
// What Blood prints about itself has long lines: let them break after a comma, and indent what is carried over.
#show raw.where(block: true, lang: "text"): it => block(
  width: 100%, inset: (x: 11pt, y: 9pt), fill: paper, stroke: (left: 1.8pt + drop), breakable: it.lines.len() > 22,
)[
  #set text(font: mono, size: 8pt, fill: night)
  #set par(leading: .46em, spacing: .5em, hanging-indent: 2.2em)
  #show ",": it => it + sym.zws
  #for line in it.lines { if line.text.trim() == "" { v(.5em) } else { par(line.body) } }
]
#show heading: it => {
  show raw: set text(size: 1.12em, fill: if it.level == 1 { night } else { blood })
  it
}
#show figure: set block(breakable: true)
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  it
}
#align(left)[
  #v(55pt)
  #block(width: 100%, fill: night, inset: (x: 24pt, y: 28pt))[
    #set text(font: sans, fill: white)
    #sun(14pt) #h(5pt) #text(fill: drop)[#label("FOURTEEN CARDS FROM THE COMPILER")]
    #v(12pt)
    #text(size: 39pt, weight: "bold")[$title$]
    #v(2pt)
    #text(size: 21pt, weight: "medium")[$subtitle$]
  ]
  #v(16pt)
  #text(font: sans, size: 18pt)[$for(author)$$author$$endfor$]
  #v(1fr)
  #rule()
  #v(9pt)
  #text(font: sans, weight: "bold", fill: night)[$firstpair-publisher$] \
  // Pandoc escapes the second slash in a URL passed as Typst markup.
  #link("$firstpair-publisher-url$".replace("\\/", "/"))[firstpair.press]
  #v(10pt)
  Version $firstpair-version$ \
  Source commit #text(font: "Menlo", size: 9pt)[$firstpair-commit$]
  #v(33pt)
]
#pagebreak()
#{
  set text(size: 10.3pt)
  set par(leading: .42em, spacing: .5em)
  show outline.entry.where(level: 1): set text(weight: "bold")
  outline(depth: 2, indent: 1.2em)
}
$body$
