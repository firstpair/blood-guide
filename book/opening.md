# About this edition

Blood’s guide is built into its compiler. Type `blood guide ownership` and you get one card, a few thousand characters long, without a network connection and from any folder. There are fourteen of these cards, and Anomaly keeps each one under a size limit, so every sentence has work to do.

This book has all fourteen as they were in Blood 0.0.24, released on December 26, 2026. Before them come the two pages that the `blood` command writes itself: the one-screen start, and the signatures of the everyday standard library. After them comes Anomaly’s list of the packages it ships.

## How to read it

The cards were written for somebody, or some agent, with the compiler at hand. They tell you what to type and which error you’ll meet, and they rarely stop to explain. If you’re new to Blood, read [the language](#blood-language), [ownership](#ownership-and-memory) and [effects](#effects-errors-and-diagnostics) in that order, then keep [traps](#traps-gotchas-and-current-gaps) open while you write your first program.

Try things as you go. `blood new hello` makes a project, and `blood test` tells you quickly whether you understood a card. When a card names a function, `blood map --sig` shows its exact signature, and `blood show` its source.

| Card | What’s on it |
|---|---|
{contents}

## What we changed

The words of the cards are Anomaly’s, and the script that made this book checks that they still are. We made three changes for reading outside a terminal:

- A mention of another card, such as `blood guide effects`, opens its chapter.
- A link to a file in Blood’s repository goes to the file of this release.
- The list of packages, which the packages card includes, has a chapter of its own.

## Before you rely on it

Blood is early pre-alpha, and Anomaly promises no compatibility before 1.0. A later compiler may print different cards, so when the book and `blood guide` disagree, believe the one that came with your compiler. Anomaly also says that the ownership checker still accepts some unsafe programs, and that nobody independent has audited Blood’s cryptography and TLS. Don’t use those in production.

First Pair Press made this edition and isn’t affiliated with Anomaly. The newest cards are in [Blood’s repository](https://github.com/anomalyco/blood/tree/dev/docs/guide), and [blood.fast](https://blood.fast/) has more places to start.
