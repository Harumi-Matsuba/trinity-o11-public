# The invented letters in Trinity College Cambridge MS O.1.1

Trinity College, Cambridge, MS O.1.1 is a German and Latin book of alchemical and medical recipes of
the 16th–17th century; the catalogue attributes the hand to Leonhard Thurneisser. Here and there a
word is written in angular invented letters. This repository gives the alphabet (the key) and a
reading of every such word we found.

日本語: [README.md](README.md)

**Status: full reading** (of the cipher words found). 14 pages, 46 lines, 422 signs, 66 words were
transcribed and read. All are names of drugs, ingredients and operations (Augen, Calaminaris, Tucia,
Berberis, Laudanum, Terpentin, Colofonium, Tartari crudi, Arseniko, Lingno Gaiako …).

- Signs standing in words that make sense: 411 of 422 (**97.4%**). The other eleven are conjectural
  or uncertain (`docs/OPEN.en.md`).
- Control with 1,000 shuffled keys: **none** reached the real key.
- Agreement with independent transcriptions by other readers: OpenAI Codex **99.5%** (421/423),
  Claude Sonnet **93.9%** (400/426).
- On f.48r plain letters (TARTARI, TARTARI CRUDI) are written above the cipher; they match the
  reading 19/19.
- **No human has checked the transcription.** Agreement between AI readers does not replace that.
- All 79 images of the manuscript were viewed, most of them at low resolution; short words may have
  been missed (`docs/OPEN.en.md`).

## Relation to earlier work
The Trinity College catalogue (Anke Timmermann's inventory) notes cipher on six leaves and replaces
those passages by "[cipher]". Daniel Bourdeau's catalogue of unsolved ciphers lists them as entry
3770 and, as of 23 November 2026, records that no published reading was found. In the places we
checked on 6 December 2026 (`docs/PRIOR_CHECK.en.md`) we found neither a reading nor a key. Some
literature could not be consulted, so we do not claim to be first.

What is added here: the key; the reading of the six leaves the catalogue marks; eight further pages
with cipher words that the inventory does not mark (5r, 16r, 17v, 35r, 36r, 48r, 72r, 73r), and
their reading; the checks; and a list of open points.

## System and key
A one-to-one substitution, one invented sign per Latin letter. Word breaks are kept.

| letter | A | B | C | D | E | F | G | H | I | K |
|---|---|---|---|---|---|---|---|---|---|---|
| shape of the sign | λ (tall) | diamond with a vertical stem | ⊐ | square with a stem on top | z | mirrored F | diamond with a slanted stroke | long s descending | i | K |

| letter | L | M | N | O | P | R | S | T | U/V | Z |
|---|---|---|---|---|---|---|---|---|---|---|
| shape of the sign | 7 | m | π | small square | q | 3 | b | x | short ∧ | z with a bar |

J, Q, W, X, Y do not occur. Evidence for each value is in `data/key.tsv`.

## Support for the key
- The eye recipe on f.60r: below the five-sign heading the plain text has "das auge" and "zun
  Augen" → AUGEN. The page ends in plain "mit der Tutia", and five signs follow another "mit der"
  → TUCIA.
- f.52r: two lines above the cipher word KALTE the plain text has "eine kalte distilatz".
- f.48r: above the cipher words TARTARI and TARTARI CRUDI the same words are written in plain
  letters in another ink. We found this gloss after the key had been fixed.

## Examples
| folio | cipher words | plain context |
|---|---|---|
| 60r | AUGEN (+ sign for water) / CALAMINARIS / TUCIA | an eye-water; "Erstlich di preparatio …" |
| 56r | BERBERIS / EIERSHALE | "Sucus …", "presse aus … das er wol saur wirt" |
| 52r | PREPARCIO SPIRITUS VINI / BALNEO / SEGE SPENE / KALTE | "℞ wein so fil du wilt" |
| 16v | LAUDANUM | "℞ den opium klein gestossen" |
| 5r | POLIPODIUM / HIRSTZUNGE / FARREN KRAUT | three ferns |
| 72r, 73r | VOM ARSENIKO / FISATIO ARSENICI ALBI / SALIS PETRE | the chapter on arsenic |

Every line, with English glosses, is in `docs/READING.en.md`. The recipes themselves are in plain
writing; only the word that says what a recipe is for, or which ingredient is meant, is in the
invented letters.

## Figures
| item | value |
|---|---|
| pages with cipher words | 14 (six leaves marked in the catalogue + eight found by survey) |
| lines, signs, words | 46, 422, 66 |
| signs in words that make sense | 411 / 422 (97.4%) |
| control (1,000 shuffled keys) | real key 40 of 66 words; shuffles at most 17, mean 7.03; none ≥ real |
| agreement with an independent transcription (OpenAI Codex) | 421/423 = 99.5% (by group of leaves 99.4, 99.2, 100.0%) |
| agreement with an independent transcription (Claude Sonnet) | 400/426 = 93.9% (by group 95.0, 90.8, 95.6%) |
| two comparison runs before the review (not counted as independent) | 88.5%, 92.0% |
| plain gloss on f.48r | 19/19 |
| calibration (contemporary decipherment, edition) | none (apart from the gloss on f.48r no answer is known) |

How these are counted, and the course of the work, is in `docs/METHOD.en.md`.

## Use of AI
Transcription, key, control, review and write-up were done by Anthropic's Claude. The independent
transcriptions are by OpenAI's Codex (gpt-6-astra) and Claude Sonnet, each given only the line
images and a description of the sign shapes. A spot check of doubtful places was done by Claude
Sonnet and Claude Haiku. The human part was the choice of subject and the decision to publish; the
transcription has not been checked by a human.

## Contents
- `data/transcription.tsv` transcription by sign name (46 lines); `data/key.tsv` key and evidence; `data/reading.tsv` reading
- `docs/READING.en.md` reading; `docs/METHOD.en.md` method and figures; `docs/OPEN.en.md` open points; `docs/PRIOR_CHECK.en.md` prior work
- `second/` the other readers' transcriptions and prompts; `src/`, `tests/` scripts and tests
- `SOURCES.en.md` the source and where the images are. **No image is included in this repository.**

```
python3 src/decode.py
python3 -m unittest discover -s tests
```

## Licence
Code MIT; own documents and data CC BY 4.0 (`LICENSE`). The manuscript images are published by
Trinity College under CC BY-NC 4.0.
