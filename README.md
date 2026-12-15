---
license: cc-by-4.0
language:
- en
pretty_name: "Kitanesque vintage sizing and labels: tape measurements and label data for second-hand clothing"
size_categories:
- 1K<n<10K
tags:
- fashion
- clothing
- sizing
- size-chart
- vintage
- second-hand
- denim
- jeans
- low-rise
- inseam
- flare-jeans
- knitwear
- cashmere
- dresses
- coats
- clothing-labels
- care-labels
- rn-number
- country-of-origin
- size-conversion
- measurements
- tabular
- uk
- open-data
configs:
- config_name: jeans
  data_files: data/kitanesque-vintage-jeans-measurements-2026-12-07.csv
  default: true
- config_name: knitwear
  data_files: data/kitanesque-vintage-knitwear-measurements-2026-12-07.csv
- config_name: dress
  data_files: data/kitanesque-vintage-dress-measurements-2026-12-07.csv
- config_name: rise
  data_files: data/kitanesque-vintage-rise-measurements-2026-12-07.csv
- config_name: labels
  data_files: data/kitanesque-vintage-labels-measurements-2026-12-07.csv
- config_name: garments
  data_files: data/kitanesque-vintage-garments-measurements-2026-12-07.csv
- config_name: runs_small
  data_files: data/kitanesque-vintage-runs-small-measurements-2026-12-07.csv
- config_name: inseam
  data_files: data/kitanesque-vintage-inseam-measurements-2026-12-07.csv
- config_name: jeans_cuts
  data_files: data/kitanesque-vintage-jeans-cuts-measurements-2026-12-07.csv
- config_name: label_sizes
  data_files: data/kitanesque-vintage-label-sizes-measurements-2026-12-07.csv
- config_name: coat_lengths
  data_files: data/kitanesque-vintage-coat-lengths-measurements-2026-12-07.csv
---

# Kitanesque vintage sizing and labels: tape measurements and label data for second-hand clothing

Eleven tables, 3095 rows, from the stock of Kitanesque, an independent online vintage shop in the UK. Every garment was measured by hand, laid flat, before it was listed for sale, and the labels in the listing photographs were read by OCR. The tables set what the label says (a W number, a UK size, an EU size, a fibre, a country, an RN number) against what the tape measure and the public registers say. The same garment can sit in several tables, so the row total counts table rows, not garments.

This is the snapshot of 2026-12-07 (version 5). The previous snapshot, 2026-11-29, had 2854 rows; this one has 3095: 241 rows more than the previous version. No table was added; the eleven tables and their columns are the same as in the previous version. The first version (2026-10-18) had two tables, jeans and knitwear; dresses, the front rise, the labels and the full garment table were added on 2026-10-26, and the tables on label size against listed size, inside leg, jeans cuts, label size systems and coat lengths on 2026-11-29.

- **Live versions, rebuilt as pieces are listed and sold:** [Jeans sizing by brand](https://kitanesque.co.uk/jeans-sizing-by-brand/) · [Knitwear sizing by brand](https://kitanesque.co.uk/knitwear-sizing-by-brand/) · [Dress sizing by brand](https://kitanesque.co.uk/dress-sizing-by-brand/) · [What counts as low-rise](https://kitanesque.co.uk/what-counts-as-low-rise/) · [Date vintage clothing by its label](https://kitanesque.co.uk/date-vintage-clothing-by-label/) · [Size guide](https://kitanesque.co.uk/size-guide/) · [Do vintage clothes run small?](https://kitanesque.co.uk/do-vintage-clothes-run-small/) · [Jeans inseam: L30, L32, L34 measured](https://kitanesque.co.uk/jeans-inseam-l30-l32-l34-measured/) · [Flare vs bootcut vs straight jeans](https://kitanesque.co.uk/flare-vs-bootcut-vs-straight-jeans-measured/) · [EU size to UK: what real labels say](https://kitanesque.co.uk/eu-size-to-uk-what-real-labels-say/) · [Vintage coat lengths measured](https://kitanesque.co.uk/vintage-coat-lengths-measured/) · all of them on [Guides & data](https://kitanesque.co.uk/guides/)
- **Shop:** [kitanesque.co.uk](https://kitanesque.co.uk/)
- **Snapshot date:** 2026-12-07 · **Licence:** CC BY 4.0 · **DOI of this version:** 10.5281/zenodo.24923721 · **DOI for all versions:** 10.5281/zenodo.23452245

## What is in it

| Config / file | Rows | What one row is |
|---|---|---|
| `jeans` · `data/kitanesque-vintage-jeans-measurements-2026-12-07.csv` | 165 | One pair of jeans (denim only) with a W number in its listing title and a measured waistband, from 102 labels. 69 of them have the W printed on the label (W23–W33); for the rest the label is in US, junior or European sizes, or not on record, and `label_waist` is blank. 105 in stock, 60 sold on the snapshot date. |
| `knitwear` · `data/kitanesque-vintage-knitwear-measurements-2026-12-07.csv` | 146 | One women's knitted piece with a measured bust and a UK size on its listing, from 97 labels (jumper/knit top 85 · cardigan 41 · knit dress 15 · knit vest/top 4 · knit jacket 1). 73 cashmere. 63 in stock, 83 sold. |
| `dress` · `data/kitanesque-vintage-dress-measurements-2026-12-07.csv` | 57 | One women's dress with a measured bust and a UK size on its listing, from 46 labels; 29 of them stretch or wrap dresses, flagged. 26 in stock, 31 sold. |
| `rise` · `data/kitanesque-vintage-rise-measurements-2026-12-07.csv` | 169 | One pair of jeans with a measured front rise and the band it falls in (ultra-low, low, mid, high), with or without a brand or a W label. 107 in stock, 62 sold. |
| `labels` · `data/kitanesque-vintage-labels-measurements-2026-12-07.csv` | 574 | One piece whose brand or care label was photographed and read: country, fibre composition, care wording, sizes printed, RN/CA number with its registrant, number of label photographs. 289 in stock, 285 sold. |
| `garments` · `data/kitanesque-vintage-garments-measurements-2026-12-07.csv` | 778 | One garment with at least one tape measurement: bust, waist and hips flat and round, length, sleeve, front rise, inside leg, with the listed size, era, give, material and cut. 271 tops, 293 bottoms, 77 dresses, 137 outerwear. Accessories left out. 385 in stock, 393 sold. |
| `runs_small` · `data/kitanesque-vintage-runs-small-measurements-2026-12-07.csv` | 682 | One measured garment in at least one of three comparisons: the UK size on its label (where the listing records it) against the UK size it was listed as; the W on the label against the waistband; the tape against the UK standard body for the listed size. Stretch pieces are kept and flagged. No brand column. 342 in stock, 340 sold. |
| `inseam` · `data/kitanesque-vintage-inseam-measurements-2026-12-07.csv` | 169 | One pair of denim jeans with an inside leg on the tape, the leg-length band it falls in, and the label's own leg length and length name where the listing records them; leg opening, front rise, listed size. 106 in stock, 63 sold. |
| `jeans_cuts` · `data/kitanesque-vintage-jeans-cuts-measurements-2026-12-07.csv` | 165 | One pair of denim jeans with a hem on the tape: the cut as the listing title names it (bootcut, flare, both words, straight…), the hem flat and round, the thigh, hem ÷ thigh, inside leg, front rise, listed size. 105 in stock, 60 sold. |
| `label_sizes` · `data/kitanesque-vintage-label-sizes-measurements-2026-12-07.csv` | 60 | One size tab that prints a size in more than one system (UK, EU, FR, DE, IT, US, AU, CA, MEX), as read from the label photographs (48 with two or more values read, 12 with one), with the size the piece was listed as and, for the 20 tabs with a UK and an EU number, which scale the EU number follows. 19 in stock, 41 sold. |
| `coat_lengths` · `data/kitanesque-vintage-coat-lengths-measurements-2026-12-07.csv` | 130 | One coat or jacket with a length on the tape (shoulder to hem) and the band it falls in (cropped to maxi), its type from the title, shoulders, two sleeve figures, chest and listed size. Waistcoats and gilets left out. 56 in stock, 74 sold. |

Column-by-column definitions are in [`data_dictionary.md`](data_dictionary.md).

**How the tables relate.** The same garment can appear in several tables: a pair of jeans is in `jeans`, `rise`, `inseam`, `jeans_cuts`, `garments` and `runs_small`, and in `labels` if its label was read; a jumper is in `knitwear`, `garments` and `runs_small`; a coat is in `garments`, `coat_lengths` and `runs_small`. `listing_url` is the same value everywhere and joins them. `rise` and `inseam` keep pairs without a brand; `garments` is the widest of the measurement tables; `labels` and `label_sizes` are independent of the measurements.

## What is measured, and how

- **Girths** (bust, waist, hips): the garment is laid flat and unstretched and measured straight across; the `*_round_in` columns are that number doubled. Bust straight across under the arms; waist across the waistband or the narrowest point; hips across the widest point. In `garments` both the flat number and the doubled one are given; the flat column is blank when the listing gave the measurement round.
- **Lengths:** length from the shoulder seam (or the top of the waistband on bottoms) to the hem, and on coats from the highest point of the shoulder to the hem; sleeve from the underarm seam to the cuff; front rise from the crotch seam, where the four seams meet, straight up to the top of the waistband; inside leg along the inseam from the crotch seam to the hem; hem (leg opening) flat across the bottom edge of one leg; thigh flat across one leg an inch below the crotch seam.
- **Unit:** inches, as written on the listing, usually to the nearest 0.5 in. Second-hand garments as sold, not as made.
- **The listed size** (`listed_uk_size`, `listed_size`, `listed_as`) is the size the piece was sold as, judged by hand from its flat measurements. It is never computed from the label or from a chart. The `uk_standard_*` columns give the body measurement a UK woman of that size is usually made for, from the one size table used across the shop, so garment and standard can be compared.
- **Bands** are the shop's working bands on a measured length: `rise_band` ultra-low under 7 in, low 7 in to under 8.5 in, mid 8.5 to 10.5 in, high over 10.5 in (since 10 November 2026); `leg_band` petite to tall after New Look's UK leg lengths; `length_band` cropped to maxi, set where hems fell in the shop's photographs on its 5 ft 6 in model.
- **Cuts and coat types** come from the words in the listing title (the site category only when the title names no cut); never from the numbers.
- **Labels** (`labels`, `label_sizes`): every photograph in the listing gallery was read by optical character recognition, run locally (Apple Vision); country, fibre percentages, sizes, care phrases and RN/CA numbers were parsed from the text with rules. RN numbers were looked up in the US Federal Trade Commission's RN register and CA numbers in the Canadian Competition Bureau's register, and the registrant was compared with the brand on the listing. A reading that disagreed with the listing was flagged for review, never corrected automatically. The columns are facts as printed on the label; none of them is a judgement of authenticity. In `runs_small` and `inseam` the label size and the label leg length come from the listing text ("Tagged UK 14", "Tagged W29 L32"), only where the listing records them.

## Some numbers from the snapshot

- **Jeans:** on the 69 pairs whose label prints a W (of 165), the waistband measured from -2 to +6 in against that W; +2.4 in on average. Era tags: 106 Y2K, 3 1990s.
- **Front rise:** across the 169 pairs the median front rise is 8.5 in (lowest 6, highest 12.5); 74 of them at 8 in or under. By band: 7 ultra-low, 67 low, 82 mid, 13 high. Y2K pairs: 110, median 8.5 in.
- **Knitwear:** the bust came out +2 in against the UK standard for the listed size on average (146 pieces compared); 39 of them within 1.5 in of it.
- **Dresses:** on the 28 woven dresses the bust came out +0.2 in against the standard on average (28 compared). Stretch or wrap dresses, listed but not compared: 29 (a stretch dress measured flat reads well under the body it is made for). Dresses with a waist measurement as well: 32.
- **Labels:** of the 574 pieces, 332 name a country of manufacture (34 countries), 347 give a fibre composition, 217 carry care wording, 152 a printed size and 155 an RN or CA number. Numbers registered to the brand on the listing: 73; to a different company: 81. 809 label photographs in all.
- **Garments:** 778 pieces from 468 labels; 480 with a bust, 378 with a waist, 37 with hips, 229 with a front rise. Stretch fabrics (knit, jersey), measured unstretched: 279. Cut for women 718, for men 38, unisex 22.
- **Label size against listed size:** 52 pieces have both a UK size from the label (as the listing records it) and a listed UK size: 6 were listed wholly below the label size, 19 as a range that starts below it and reaches it, 25 at the label size, 2 from the label size up, 0 above it. Against the UK standard body for the listed size (420 pieces: bust for tops, dresses and coats, waistband less an allowance for where it sits for bottoms) the median gap is +1 in: 38 fitted (more than 1.5 in under), 277 standard, 105 relaxed (more than 2.5 in over). Bottoms with a W on the label: 40, waistband +2.5 in against the W (median), 10 within 1 in.
- **Inside leg:** 169 pairs, median 30.5 in (25.5 to 35): 23 petite (under 29 in), 67 short (29–30.5), 55 regular (31–32.5), 22 long (33–34.5), 2 tall (35 and over). The listing records the label's own leg length on 18 pairs; on those the tape reads -1 in against it (median), and 27 listings in the file say the hems were altered or shortened.
- **Jeans cuts:** median hem, flat across one leg: 8.5 in on the 52 bootcuts, 9.5 in on the 54 flares, 9 in on the 29 pairs whose title uses both words. 4 pairs name two shapes and 1 none; they stay out of the comparison.
- **Label size systems:** 60 size tabs; 20 print both a UK and an EU number: on 13 of them the EU number is the UK number plus 28 (the French scale), on 7 plus 26 (the German scale); 0 follow neither. 13 print a UK and a US number. 12 tabs have a single readable value.
- **Coat lengths:** 130 coats and jackets, median length 27 in (15 to 52): 23 cropped (21 in or under), 40 hip length (21.5–26.5), 34 thigh length (27–34.5), 14 knee length (35–40.5), 12 calf length (41–47.5), 7 maxi (48 and over).

## How it was collected

Kitanesque is a small online shop: one buyer chooses every piece, and one person measures, photographs and lists it. The measurements were written into each listing on kitanesque.co.uk between 29 August 2026 and 6 December 2026 and read back from the listings for these files; the label facts were read from the listing photographs as described above. Sold pieces stay in the data, so the sample does not shrink as stock sells; sold pieces stay online, marked as sold.

## Limitations and biases

- **One shop, one buyer.** Brands and eras reflect what the shop stocks: mostly US and UK labels, with a strong Y2K denim lean and a lot of cashmere. Not a random sample of the market.
- **Mostly women's.** All knitwear and dresses, and most jeans and coats, are women's.
- **Second-hand garments.** Fabric may have stretched or shrunk with wear and washing; measurements describe the garment as sold. A hem that was taken up shortens the inside leg; `inseam` flags only the listings that say so.
- **Measured flat, by hand.** About ±0.5 in.
- **Label sizes as printed.** W numbers and letter sizes are vanity-sized differently by every brand and era; that difference is the point of the data. The listed size is the one on the listing, which usually but not always matches the label.
- **Small counts.** Most labels appear once or twice. Some comparisons rest on few rows: label size against listed size on 52 pieces, label leg length against the tape on 18 pairs, the EU-to-UK scale on 20 tabs (of 60).
- **Label reading.** A worn, curled or blurred label can be misread by the OCR, and a percentage can be mis-parsed; `country` is as printed, and a reprinted label can lie. `rn_matches_brand` compares the registrant's name with the brand on the listing, so licensees, parent companies and renamed firms show as `no`. `label_as_read` keeps misreads as read.
- **Grouping columns are coarse.** `garment` in `labels` is a word taken from the listing title; `material` in `garments` is the listing's material term, not the label's composition (that is in `labels`); `cut` in `jeans_cuts` and `coat_type` in `coat_lengths` follow the words in the title.
- **Bands** (rise, leg length, coat length) are one shop's working definitions, not an industry standard; the coat-length bands were set on one model's height.
- **Rounding.** In `runs_small` the standard and the allowance are written to one decimal while the gap was worked out before rounding, so recomputing it can differ by up to about 0.15 in.
- **Snapshot.** The live files on the website keep changing; these files are fixed at 2026-12-07.

## Guides and listings as plain text

The shop's sizing, fabric and data pages, and a text page for every piece in stock, are kept as Markdown next to the data (`docs/` on GitHub, `guides/` on Hugging Face) and served at https://guides.kitanesque.co.uk/. They are copies, refreshed daily: the pages with photos, live prices and checkout are on https://kitanesque.co.uk/.

## Versions

| Version | Files | Rows | Where |
|---|---|---|---|
| 2026-10-18 | jeans, knitwear | 198 | Zenodo version 1, DOI 10.5281/zenodo.23452246 |
| 2026-10-26 | jeans, knitwear, dress, rise, labels, garments | 1378 | Zenodo version 2, DOI 10.5281/zenodo.23674846 |
| 2026-11-22 | jeans, knitwear, dress, rise, labels, garments | 1642 | Zenodo version 3, DOI 10.5281/zenodo.24443705 |
| 2026-11-29 | jeans, knitwear, dress, rise, labels, garments, runs_small, inseam, jeans_cuts, label_sizes, coat_lengths | 2854 | Zenodo version 4, DOI 10.5281/zenodo.24664334 |
| 2026-12-07 | jeans, knitwear, dress, rise, labels, garments, runs_small, inseam, jeans_cuts, label_sizes, coat_lengths | 3095 | this version, DOI 10.5281/zenodo.24923721 |

New versions are made in the first week of a month, and skipped when fewer than 20 rows have been added since the last one. The concept DOI 10.5281/zenodo.23452245 always resolves to the latest version. Older files stay in the git history of this repository.

## Licence and how to cite

[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Free to use, share and adapt, including commercially, with credit and a link back.

> Dălcăran, A. (2026). *Kitanesque vintage sizing and labels: tape measurements and label data for second-hand clothing* (Version 2026-12-07) [Data set]. Kitanesque Ltd. https://doi.org/10.5281/zenodo.24923721

Concept DOI for all versions: https://doi.org/10.5281/zenodo.23452245. A `CITATION.cff` file is included. Please link to [kitanesque.co.uk](https://kitanesque.co.uk/) when you quote the numbers.

## Maintainer

Kitanesque Ltd (company no. 17442810, England and Wales) · [kitanesque.co.uk](https://kitanesque.co.uk/) · hello@kitanesque.co.uk

Measurements and label photographs by Andra Dălcăran, founder of Kitanesque ([ORCID 0009-0002-7786-6702](https://orcid.org/0009-0002-7786-6702)). Corrections and questions are welcome by email.
