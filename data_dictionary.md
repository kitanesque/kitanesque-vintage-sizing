# Data dictionary — Kitanesque vintage sizing and labels, snapshot 2026-12-07

Eleven CSV files, UTF-8 without byte-order mark, comma-separated, LF line endings, one header row each. An empty cell means not measured, not recorded or not read; it never means zero. Lengths are in inches, as written on the listing: at most one decimal in `jeans`, `knitwear`, `dress`, `rise`, `runs_small`, `inseam` and `jeans_cuts` (two in `hem_to_thigh`, a ratio), up to two decimals in `garments` and `coat_lengths` (trailing zeros dropped, so `34` not `34.0`). The first six files have been in the dataset since 2026-10-26 (jeans and knitwear since 2026-10-18); `runs_small`, `inseam`, `jeans_cuts`, `label_sizes` and `coat_lengths` since 2026-11-29. The same piece can appear in several files; `listing_url` joins them.

Every measurement was taken by Andra Dălcăran (Kitanesque Ltd) with the garment laid flat and unstretched, before the piece was listed for sale, and written into the listing. The website reads the numbers back from the listings; nothing in these files is estimated, interpolated or converted, with these documented exceptions: the `uk_standard_*` columns, `uk_standard_in` and `waistband_allowance_in` are reference values from the shop's size table and fit rule, `rise_band`, `leg_band` and `length_band` are bandings of a measured length, `vs_standard_in`, `label_w_gap_in`, `tape_minus_label_in`, `hem_round_in` and `hem_to_thigh` are arithmetic on the columns beside them, and `garment`, `cut`, `coat_type` and `garment_word` are grouping words read from the listing's kind, URL, title or category. The label facts in `labels` and `label_sizes` were read from the listing photographs by optical character recognition and parsed by rules; they are what the label prints, not a judgement of authenticity.

Columns shared by the files (`runs_small` has no `brand` column; `label_sizes` has no `listed_on` column):

| Column | Meaning |
|---|---|
| `brand` | Brand as listed (the shop's canonical brand term for the piece, normally the first word of the title). Blank in `rise`, `labels`, `garments`, `inseam`, `jeans_cuts`, `label_sizes` and `coat_lengths` when the listing has no brand term; `jeans`, `knitwear` and `dress` leave such pieces out. |
| `in_stock` | `yes` if the piece was for sale on 2026-12-07, `no` if it had sold. Sold pieces are kept so the sample does not shrink as stock sells. |
| `listed_on` | Date the piece was first published on kitanesque.co.uk, `YYYY-MM-DD`. Not a manufacturing date. |
| `listing_url` | The product page. Sold pieces stay online, marked as sold. The same value in every file, so it joins the tables. |

**The UK women's size table** behind every `uk_standard_*` column (body measurements in inches a UK woman of that size is usually made for; the one table used across the shop):

| UK size | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|
| bust | 30.5 | 31.5 | 33 | 35 | 37 | 39 | 41 | 43.5 | 46 | 48.5 |
| waist | 23.5 | 24.5 | 26 | 28 | 30 | 32 | 34 | 36.5 | 39 | 41.5 |
| hips | 33.5 | 34.5 | 36 | 38 | 40 | 42 | 44 | 46.5 | 49 | 51.5 |

For a two-size listing such as `8-10` the standard is the mean of the two (bust 34). Blank when the listed size is outside the table.

## 1. `data/kitanesque-vintage-jeans-measurements-2026-12-07.csv` — 165 rows

One row per pair of jeans: denim (the title says jeans or denim, or the material term does), a W number in the listing title, a measured waistband, a brand. The W in the title is the label's own W only when the label prints one; for brands sized in US, junior or European numbers the title carries the measured waist instead, and `label_waist` is then blank (69 of the 165 rows have a printed W). Shorts (inside leg under 18 in), skirts, dresses, jumpsuits, dungarees, trousers, chinos, cords, skorts and leggings are excluded at the source. Sorted by brand, then label waist, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Never blank in this file. |
| `garment` | string | — | `jeans` for every row. The live file has held denim only since 18 Oct 2026; the column is kept for forward compatibility (the snapshot script would write `trousers` or `skort` if such a row ever came through). |
| `label_waist` | string | — | Waist size printed on the label, e.g. `W28`. Blank when the label carries a US, junior or European size, or when the label size is not on record (until 2026-10-26 those rows carried the measured waist written as a W). W23 to W33 in this file; rows with a value: 69. |
| `era` | string | — | Decade tag on the listing where known: `Y2K` (roughly 1998–2008), `90s`, `80s`, `70s` or `60s`. Blank = not tagged; it does not mean modern. 106 Y2K and 3 90s in this file. |
| `waistband_round_in` | number | in | Waistband measured straight across the top, laid flat, and doubled. The garment's waistband, not the wearer's waist. Never blank. |
| `rise_in` | number | in | Front rise, from the crotch seam to the top of the waistband. The same measurement is called `front_rise_in` in `rise` and `garments`. Blank when not recorded. |
| `inside_leg_in` | number | in | Inside leg, along the inseam from the crotch seam to the hem. Blank when not recorded. |
| `listed_uk_size` | string | UK women's size | The UK size the pair was listed as, judged by hand from its flat measurements. Never computed. A range such as `8-10` means it fits across both. Blank when the listing carries no UK size (men's pairs, for instance). |
| `cut_for` | string | — | `women` (163), `men` (1) or `unisex` (1). |
| `in_stock` | string | — | `yes` (105) / `no` (60). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 2. `data/kitanesque-vintage-knitwear-measurements-2026-12-07.csv` — 146 rows

One row per women's knitted piece (jumpers, cardigans, knit dresses, knit vests, knitted jackets) with a measured bust, a UK size on its listing and a brand. Knitted means the title or material says so (jumper, cardigan, knit, crochet…) or, for a roll-neck or V-neck, the fibre is a knitting fibre; sweatshirts, hoodies and fleeces are out, as are woven coats, jackets, shirts, blouses and dresses. Sorted by brand, then listed size, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Never blank in this file. |
| `garment` | string | — | `jumper/knit top`, `cardigan`, `knit dress`, `knit vest/top` or `knit jacket`, read from the listing URL by the snapshot script (jumper/knit top 85 · cardigan 41 · knit dress 15 · knit vest/top 4 · knit jacket 1). |
| `listed_uk_size` | string | UK women's size | The UK size on the listing, chosen by hand (see the jeans table). Usually the size on the label; where they disagree, the listing wins. `8-10` = fits both. Never blank in this file. |
| `bust_round_in` | number | in | Bust measured straight across under the arms, laid flat, and doubled. Never blank. |
| `uk_standard_bust_in` | number | in | Reference body bust for `listed_uk_size` from the table above (mean for a range). A reference value, not a measurement. Blank when the size is outside the table. |
| `length_in` | number | in | From the shoulder seam to the hem. Blank when not recorded. |
| `sleeve_in` | number | in | From the underarm seam to the cuff. Blank when sleeveless, short-sleeved or not recorded. |
| `material` | string | — | Main fibre from the listing's material terms, first match in this order: Cashmere, Merino, Lambswool, Alpaca, Mohair, Angora, Wool, Silk, Cotton, Linen, Viscose, Acrylic, Blend. Blank when none of these is on the listing. 73 cashmere in this file. |
| `in_stock` | string | — | `yes` (63) / `no` (83). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 3. `data/kitanesque-vintage-dress-measurements-2026-12-07.csv` — 57 rows

One row per women's dress with a measured bust, a UK size on its listing and a brand, in stock and sold. A dress is what the measurer tagged as a dress, minus jumpsuits, playsuits, rompers, co-ords, two-pieces, skirt sets and trouser suits. Sorted by brand, then listed size, then listing id. Listed 2026-08-29 to 2026-11-23.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Never blank in this file. |
| `listed_uk_size` | string | UK women's size | The UK size on the listing, judged by hand from the flat measurements. `8-10` = fits both. Never blank in this file. |
| `bust_round_in` | number | in | Bust straight across under the arms, laid flat, doubled. Never blank. |
| `uk_standard_bust_in` | number | in | Reference bust for the listed size (table above). Blank when the size is outside the table. |
| `waist_round_in` | number | in | Waist across the narrowest point, laid flat, doubled. Blank when the dress has no waist to measure (shifts, slips, straight cuts) or it was not recorded. Rows with a value: 32. |
| `uk_standard_waist_in` | number | in | Reference waist for the listed size. Blank whenever `waist_round_in` is blank, or the size is outside the table. |
| `hips_round_in` | number | in | Hips across the widest point of the skirt, laid flat, doubled, where the cut has one. Blank when not measured. Rows with a value: 8. |
| `uk_standard_hips_in` | number | in | Reference hips for the listed size. Blank whenever `hips_round_in` is blank, or the size is outside the table. |
| `length_in` | number | in | From the shoulder seam (or the top of the bodice on a strapless dress) to the hem. Blank when not recorded. |
| `decade` | string | — | Decade on the listing, from its tags or its title: `Y2K`, `00s`, `90s`, `80s`, `70s` or `60s`. Blank when none. Called `era` in the other files. |
| `stretch` | string | — | `yes` for a stretch or wrap dress: the measurer recorded the fabric as stretch (bodycon, ribbed knit, jersey) or the title says bodycon, liquid metal, wet look, stretch, jersey, ribbed, elastane, lycra, spandex or wrap. Such a dress is in the file with its measurements, but the live page never compares it against the standard, because a stretch dress measured unstretched reads well under the body it is made for and a wrap dress has no fixed bust. `no` otherwise. 29 yes, 28 no. |
| `in_stock` | string | — | `yes` (26) / `no` (31). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 4. `data/kitanesque-vintage-rise-measurements-2026-12-07.csv` — 169 rows

One row per pair of jeans (denim, the same test as the jeans file) with a front rise on the tape, in stock and sold; shorts (inside leg under 18 in) are out. Unlike the jeans file, pairs without a brand term or without a W label are kept. Sorted by front rise, lowest first, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Blank when the listing has no brand term (3 rows). |
| `label_waist` | string | — | Waist printed on the label, e.g. `W28`. Blank when the label carries no W number (US, junior or European sizes) or the label size is not on record; until 2026-10-26 some of those rows carried the measured waist written as a W. Rows with a value: 69. |
| `era` | string | — | Decade tag on the listing: `Y2K`, `90s`, `80s`, `70s` or `60s`. Blank when not tagged. 110 Y2K in this file. |
| `front_rise_in` | number | in | Front rise, from the crotch seam, where the four seams meet, straight up to the top of the waistband, measured flat and buttoned. Never blank. 6 to 12.5 in this file, median 8.5. |
| `rise_band` | string | — | The shop's working band for that rise (scale A, the same as the fit checker and the size guide on the website): `ultra-low` under 7 in; `low` 7 in to under 8.5 in (on a tape read to the half inch, 7 to 8 in); `mid` 8.5 in to 10.5 in; `high` over 10.5 in. `ultra-low` and `low` together are the low-rise band, under 8.5 in. Changed on 10 November 2026: until the snapshot of 26 October 2026 `mid` was over 8 in and under 10 in and `high` 10 in and over, so pairs at 10 and 10.5 in moved from `high` to `mid`; `ultra-low` and `low` did not change. A banding of the column to its left, nothing else. 7 / 67 / 82 / 13 in this file. |
| `waistband_round_in` | number | in | Waistband straight across the top, laid flat, doubled. Blank when not recorded. |
| `inside_leg_in` | number | in | Inside leg, crotch seam to hem. Blank when not recorded. |
| `listed_uk_size` | string | UK women's size | The UK size on the listing, chosen by hand; `8-10` = fits both. Blank when the listing has no UK size. |
| `cut_for` | string | — | `women`, `men` or `unisex`, as listed. |
| `in_stock` | string | — | `yes` (107) / `no` (62). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 5. `data/kitanesque-vintage-labels-measurements-2026-12-07.csv` — 574 rows

One row per published piece, in stock and sold, whose brand or care label was photographed and read and gave at least one of: country, fibre composition, care wording, printed size, RN/CA number. Garments and accessories alike. Sorted by brand (pieces without a brand last), then `listed_on`, then listing id. Listed 2026-08-29 to 2026-12-06.

How the reading was done: every photograph in the listing gallery went through optical character recognition run locally (Apple Vision); country, fibre names with percentages, sizes, care phrases and RN/CA numbers were parsed from the text with rules written for the labels seen in the shop (English and the main European label languages). RN numbers were looked up in the US Federal Trade Commission's RN register, CA numbers in the Canadian Competition Bureau's register, and the registrant compared with the brand on the listing. A reading that disagreed with the listing was flagged for review; nothing was corrected automatically. No raw OCR text, prices or confidence scores are in the file.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Blank when the listing has no brand term (28 rows). |
| `garment` | string | — | A coarse grouping word from the listing title (URL slug as a fallback), first match in this order: `other` (shorts, jumpsuits, swimwear, scarves, belts, hats, gloves…), `bag`, `shoes`, `jacket`, `coat`, `dress`, `skirt`, `cardigan`, `jumper`, `top`, `trousers`, `jeans`; `other` when nothing matches. A grouping, not a classification (a denim jacket is `jacket`, a denim skirt `skirt`). |
| `era` | string | — | Decade on the listing, from its tags or title: `Y2K`, `00s`, `90s`, `80s`, `70s` or `60s`. Blank when none. |
| `country` | string | — | Country of manufacture as printed on the label (after "Made in"), e.g. `Italy`, `Hong Kong`, `the EU`. Blank when no country was read. Rows with a value: 332, naming 34 distinct countries. |
| `composition` | string | — | Fibres and percentages as printed, lower-case fibre names, `; `-separated, e.g. `cotton 98; elastane 2`; the percentage is left off when the label gave none (`cashmere`). Blank when no composition was read. Rows with a value: 347. |
| `care_label` | string | — | Care phrases read from the care tag, `; `-separated, e.g. `wash at 30°; do not tumble dry`. Blank when none. Rows with a value: 217. |
| `label_size` | string | — | Sizes printed on the label, `; `-separated, e.g. `W28; L32`, `UK 10; EU 38`, `M`. What the label says, not the size the piece was listed as. Blank when none was read. Rows with a value: 152. |
| `rn_ca` | string | — | RN (US FTC) or CA (Canada) registration numbers on the label, `; `-separated, e.g. `RN 12345; CA 67890`. Blank when none. Rows with a value: 155. |
| `rn_registrant` | string | — | The registrant of each number as the public register prints it. Blank when there is no number or the register returned nothing. Rows with a value: 154. |
| `rn_matches_brand` | string | — | `yes` when a number on the label is registered to the brand on the listing; `no` when the registrant is known and is a different company (licensees, parent companies and renamed firms show as `no`); blank when there is no number or the registrant is unknown. 73 yes, 81 no. |
| `label_photos` | integer | count | Number of label photographs in the listing gallery (the photographs the facts were read from). 809 in all. |
| `in_stock` | string | — | `yes` (289) / `no` (285). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 6. `data/kitanesque-vintage-garments-measurements-2026-12-07.csv` — 778 rows

One row per published garment with at least one tape measurement on its listing, in stock and sold; accessories (bags, belts, scarves) are out, and so is a record that only has the label sizes and no tape number. Sorted by brand (pieces without a brand last), then garment, then `listed_on`, then listing id. Listed 2026-08-29 to 2026-12-06. Numbers to two decimals at most.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Blank when the listing has no brand term (60 rows). |
| `garment` | string | — | The kind the measurer tagged: `top` (jumpers, cardigans, shirts, blouses, tops; 271), `bottom` (jeans, trousers, shorts, skirts; 293), `dress` (dresses, also jumpsuits and playsuits; 77), `outer` (coats, jackets, blazers; 137). When the record has no kind, a word from the title decides; blank when neither says (0 rows). |
| `listed_size` | string | — | The size on the listing, never calculated: the UK size term(s) when there are any, written `UK 8` or `UK 8-10` (note the `UK ` prefix, unlike the other files), otherwise the first size term as listed (`W26`, `M`). Blank when the listing carries no size. |
| `era` | string | — | Decade tag on the listing: `Y2K`, `00s`, `90s`, `80s`, `70s`, `60s` or `50s`. Blank when not tagged. |
| `bust_flat_in` | number | in | Bust straight across under the arms, laid flat. Blank when not measured, or when the listing gave the bust round only. |
| `bust_round_in` | number | in | Bust round: the flat number doubled, or as written when the listing measured round. Blank when not measured. Rows with a bust: 480. |
| `waist_flat_in` | number | in | Waist across the waistband or the narrowest point, laid flat. Blank as for bust. |
| `waist_round_in` | number | in | Waist round (flat doubled, or as written). Rows with a waist: 378. |
| `hip_flat_in` | number | in | Hips across the widest point, laid flat. Blank as for bust. |
| `hip_round_in` | number | in | Hips round (flat doubled, or as written). Rows with hips: 37. |
| `length_in` | number | in | From the shoulder seam, or the top of the waistband on bottoms, to the hem. Blank when not recorded. Rows with a value: 539. |
| `sleeve_in` | number | in | From the underarm seam to the cuff (a shoulder-to-cuff sleeve is a different measurement and is not in the file). Blank when sleeveless or not recorded. |
| `front_rise_in` | number | in | Front rise, crotch seam to the top of the waistband. Blank for anything but bottoms, and for bottoms where it was not recorded. Rows with a value: 229. |
| `inside_leg_in` | number | in | Inside leg along the inseam, crotch seam to hem. Blank as above. |
| `give` | string | — | How much the fabric gives, as the measurer recorded it: `none`, `some` (a little stretch, or an adjustable waist) or `stretch` (knit, jersey; measured unstretched, so the numbers read small). Blank when the record has no give class. 279 stretch, 179 some. |
| `material` | string | — | Main material from the listing's material terms, first match in a fixed preference order (fibres such as Cashmere, Merino, Wool, Silk, Linen; skins such as Leather, Suede, Shearling; fabrics such as Denim, Corduroy, Velvet, Tweed; faux phrases; then Cotton, Viscose and the rest; the first term as listed if none matches). Blank when the listing has no material term. The label's own composition is in `labels`. |
| `cut_for` | string | — | `women` (718), `men` (38) or `unisex` (22). |
| `in_stock` | string | — | `yes` (385) / `no` (393). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 7. `data/kitanesque-vintage-runs-small-measurements-2026-12-07.csv` — 682 rows

The figures behind the page *Do vintage clothes run small?* (https://kitanesque.co.uk/do-vintage-clothes-run-small/). One row per published garment with a tape record (accessories out), in stock and sold, that enters at least one of three comparisons, or that is a stretch piece with a UK size (the page counts those but does not set them against the standard). The comparisons: (1) the size printed on the label, as the listing text records it ("Tagged UK 14", "Label size UK 10", "Tagged W29 L32"), against the UK size the piece is listed as; (2) for bottoms with a W on the label, the waistband against that W; (3) the tape against the UK standard body for the listed size. (1) and (3) use women's and unisex pieces only, because the size table is women's; (2) would also take men's pieces (none in this snapshot). There is no `brand` column. Sorted by garment, then the smallest listed UK size, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `garment` | string | — | The kind recorded with the measurements: `top` (tops and shirts), `dress` (dresses and jumpsuits), `bottom` (jeans, trousers, skirts, shorts) or `outer` (coats and jackets). |
| `cut_for` | string | — | `women` (675), `men` (0) or `unisex` (7), as recorded with the measurements. |
| `listed_uk_size` | string | UK women's size | The UK size the piece is listed as (the listing's size terms, set by hand from the flat measurements, never computed), written `UK 8`, or `UK 8-10` from the lowest to the highest when the listing carries several. |
| `label_size` | string | — | The size printed on the label, as the listing text records it, taken only when it is an explicit UK size or a W: `UK 14`, `UK 18/20`, `W29`. US, EU, letter and bare-number sizes are not read here. Blank when the listing records none; rows with a value: 94. |
| `label_vs_listed` | string | — | Where the listed UK size sits against a UK label size: `listed below label` (the whole listing is under the label size), `listed from a size below label` (a range that starts under the label size and reaches it, e.g. label UK 14, listed UK 12-14), `listed at label size` (also a wide range with the label size inside it), `listed from label size up`, `listed above label`. Blank unless the piece has both a UK label size and a listed UK size and is women's or unisex. Stretch pieces are included here (two sizes are compared, no tape). 52 rows: 6 / 19 / 25 / 2 / 0 in the order above. |
| `compared` | string | — | Which tape measurement was set against the UK standard: `bust` (tops, dresses, coats and jackets) or `waistband` (bottoms). Blank when the piece is not in that comparison: stretch pieces, bottoms with an adjustable waist, men's pieces, or a size or measurement the table cannot use. 173 bust, 247 waistband. |
| `measured_round_in` | number | in | The measurement named in `compared`, laid flat and doubled (the bust, or the waistband). Blank when `compared` is blank. |
| `uk_standard_in` | number | in | The standard body bust (for `bust`) or waist (for `waistband`) for the listed size, from the UK women's size table above; the mean over a range. Rounded to one decimal, so UK 6-8's waist of 25.25 is written `25.3`. A reference value, not a measurement. Blank when `compared` is blank. |
| `waistband_allowance_in` | number | in | `waistband` rows only: the allowance taken off for where a waistband sits below the natural waist (the fit checker's rule on the website): 3 for a front rise under 8.5 in, 2 for 8.5 to 10.5 in, 1 over 10.5 in, 0.75 when the rise is not recorded, each 1 less when the fabric has some give. Rounded to one decimal (0.75 is written `0.8`, −0.25 `-0.3`). Blank for `bust` rows. |
| `vs_standard_in` | number | in | `measured_round_in` minus `waistband_allowance_in` (if any) minus `uk_standard_in`, worked out before those columns were rounded, so recomputing it from the file can differ by up to about 0.15. Positive = the garment measures over the standard body for its listed size. Blank when `compared` is blank. Median +1 over 420 rows. |
| `cut_for_listed_size` | string | — | `fitted` when `vs_standard_in` is under −1.5, `relaxed` when it is over 2.5, `standard` in between: how the cut sits for the size it was listed as (the words of the knitwear page on the website), not whether a label runs small. 38 fitted, 277 standard, 105 relaxed. Blank when `compared` is blank. |
| `label_w_gap_in` | number | in | Bottoms whose listing records a W on the label: the waistband laid flat and doubled minus that W, inch for inch, no allowance. Blank otherwise, and for stretch bottoms and adjustable waists. 40 rows; median +2.5; 10 within 1 in of the W. |
| `stretch` | string | — | `yes` when the measurement record gives the fabric as stretch (the `stretch` value of `give` in the garments file: knit, jersey) or the title says bodycon, liquid metal, wet look, stretch, jersey, ribbed, elastane, lycra, spandex or wrap; such pieces stay out of both tape comparisons, because measured unstretched they read under the body they are made for. `no` otherwise. 261 yes. |
| `decade` | string | — | Decade tag on the listing when it carries exactly one: `Y2K`, `00s`, `90s`, `80s`, `70s`, `60s` or `50s`. Blank when it carries none or more than one. |
| `in_stock` | string | — | `yes` (342) / `no` (340). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 8. `data/kitanesque-vintage-inseam-measurements-2026-12-07.csv` — 169 rows

The figures behind *What do L30, L32 and L34 mean on jeans?* (https://kitanesque.co.uk/jeans-inseam-l30-l32-l34-measured/). One row per published pair of denim jeans (the same denim test as the jeans file) with an inside leg on the tape of 18 in or more, in stock and sold. Capri, cropped, culottes, pedal-pusher, ankle-grazer and three-quarter cuts are left out (cut short on purpose); a title that uses "Short" as the leg length stays in when the title without that word passes the jeans test and the inside leg is 24 in or more. Pairs without a brand term are kept. Non-denim trousers, which the page shows in a table of their own, are not in this file. Sorted by inside leg, shortest first, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Blank when the listing has no brand term (3 rows). |
| `era` | string | — | The first decade tag found on the listing in the order `Y2K`, `90s`, `80s`, `70s`, `60s` (as in the jeans file). Blank = not tagged. |
| `inside_leg_in` | number | in | Inside leg along the inseam, crotch seam to hem, laid flat. Never blank. 25.5 to 35 in this file, median 30.5. |
| `leg_band` | string | — | The page's band for the inside leg, named after New Look's UK leg lengths (Petite 28, Short 30, Regular 32, Long 34, Tall 36 in; read on help-uk.newlook.com on 29 November 2026). Each band takes New Look's number and the inch below it, by the whole inch of the tape: `petite` under 29 in, `short` 29 to 30.5 in, `regular` 31 to 32.5 in, `long` 33 to 34.5 in, `tall` 35 in and over. A banding of `inside_leg_in`, nothing else. 23 / 67 / 55 / 22 / 2 in this file. |
| `label_leg_in` | number | in | The leg length printed on the label, as the listing text records it ("Tagged W29 L32" → 32, "Tagged 29/33" → 33, "30 x 33 1/2" → 33.5, "US 7/8 x 34" → 34). Never taken from the L in the listing title, which on these listings is the measured inside leg. Blank when the listing records no label length; rows with a value: 18. |
| `tape_minus_label_in` | number | in | `inside_leg_in` minus `label_leg_in`. Negative = the tape is shorter than the label. Blank when `label_leg_in` is blank. Median -1. |
| `label_length_name` | string | — | The length name printed on the label, as the listing text records it: `short` (Short, Petite, or a size ending in S or P such as 8S), `regular` (Regular, Reg, 8R), `long` (Long, Tall, or a size ending in L or T). Blank when none; rows with a value: 26. |
| `hem_altered_noted` | string | — | `yes` when the listing says the hems were altered, shortened or taken up (27 rows); `no` otherwise, which only means the listing does not say so. |
| `leg_opening_flat_in` | number | in | The leg opening (hem), measured flat across the bottom edge of one leg. Not doubled. Blank when not recorded. |
| `front_rise_in` | number | in | Front rise, crotch seam to the top of the waistband. Blank when not recorded. |
| `listed_uk_size` | string | UK women's size | The UK size on the listing, as a bare number (`8`, or `8-10` from the lowest to the highest; no `UK` prefix, unlike `runs_small` and `garments`), never computed. Blank when the listing has no UK size. |
| `cut_for` | string | — | `women`, `men` or `unisex`, as recorded with the measurements. |
| `in_stock` | string | — | `yes` (106) / `no` (63). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 9. `data/kitanesque-vintage-jeans-cuts-measurements-2026-12-07.csv` — 165 rows

The figures behind *Flare vs bootcut vs straight jeans* (https://kitanesque.co.uk/flare-vs-bootcut-vs-straight-jeans-measured/). One row per published pair of denim jeans (the jeans file's test) with a hem on the tape, in stock and sold; a pair with an inside leg under 18 in is shorts and left out (an inside leg that was not recorded does not exclude it). The cut is never read from the numbers: it comes from the shape words in the listing title, and from the site category only when the title names no cut. Sorted by hem, narrowest first, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Blank when the listing has no brand term (3 rows). |
| `cut` | string | — | The group: `skinny & slim`, `mom & tapered` (mom, boyfriend, girlfriend, tapered), `straight`, `bootcut` (bootcut, boot cut, boot leg), `both words` (the title says bootcut and flare), `flare` (flare, flared, flares, bell bottom), `wide & baggy` (wide, baggy, barrel, palazzo); `mixed` when the title, or the categories, name two shapes other than bootcut and flare; `unnamed` when nothing names a cut. "Slim" alone means `skinny & slim`; next to another shape word, that word decides. The site's flare category holds bootcuts as well as flares, so it never decides between them: a pair named only by that category is `unnamed`. The page leaves `mixed` and `unnamed` out of its comparisons. In this file: 12 / 4 / 3 / 52 / 29 / 54 / 6 / 4 / 1 in the order above. |
| `cut_named_in` | string | — | `title` when the cut comes from the listing title (163), `category` when it comes from the site category because the title names none (1), blank when neither names it (1). |
| `shape_words_in_title` | string | — | The shape words found in the title, `+`-separated, from `bootcut`, `flare`, `mom`, `skinny`, `straight`, `wide` (e.g. `bootcut+flare`); "slim" alone shows as `skinny`. Blank when the title has none. |
| `hem_flat_in` | number | in | The hem (leg opening), measured flat across the bottom edge of one leg. Never blank. |
| `hem_round_in` | number | in | `hem_flat_in` doubled. |
| `thigh_flat_in` | number | in | Across one leg, laid flat, an inch below the crotch seam. Blank when not recorded (164 rows have one). |
| `hem_to_thigh` | number | ratio | `hem_flat_in` divided by `thigh_flat_in`, two decimals; it takes the overall size out of the comparison. 1 or more = the hem is as wide as the thigh or wider. Blank without a thigh. |
| `inside_leg_in` | number | in | Inside leg, crotch seam to hem. Blank when not recorded. |
| `front_rise_in` | number | in | Front rise, crotch seam to the top of the waistband. Blank when not recorded. |
| `listed_uk_size` | string | UK women's size | As in `inseam`: a bare number (`8`, `8-10`), never computed. Blank when the listing has no UK size. |
| `cut_for` | string | — | `women`, `men` or `unisex`, as recorded with the measurements. |
| `in_stock` | string | — | `yes` (105) / `no` (60). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## 10. `data/kitanesque-vintage-label-sizes-measurements-2026-12-07.csv` — 60 rows

The figures behind *EU size to UK: what real labels say* (https://kitanesque.co.uk/eu-size-to-uk-what-real-labels-say/). One row per size tab on a published piece that prints a size in more than one system, read from the label photographs in the listing gallery; plus, while the piece is in stock, tabs that print a single EU number (shown on the page, never counted: 5 rows here). 48 rows have values in two or more systems and 12 have one readable value (a lone EU tab, or a tab whose other systems could not be read; see `left_out`). Shoes are left out (another scale). The same label on two listings (a relisted piece, or a second piece of the same style: same brand, one tab's numbers inside the other's) counts once. Sources: a snapshot of the per-photograph OCR readings, refreshed by hand, plus, for pieces read since, the stored label reading when it holds exactly one UK size and one EU or IT size. 20 of the 60 rows print both a UK number and an EU number. There is no `listed_on` column. Sorted by brand, then listing id.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. |
| `label_as_read` | string | — | The size lines of the tab as the OCR read them, ` \| ` between lines, misreads included (`UK Б` is a misread digit). For a stored reading, its sizes joined with ` · `. |
| `uk`, `eu`, `fr`, `de`, `it`, `us`, `au`, `ca`, `mex` | string | label size | The value printed beside each system: a number (`10`, `38`) or a letter size (`M`, `XS`, `1X`, and others as printed). `eu` = EU, EUR or EURO on the tab; `fr` and `de` = a French (F) or German (D) number printed as such; `it` = IT; `us` = US or USA; `au` = AUS; `ca` = CA or CAN; `mex` = MEX or MX. Blank when the tab does not print that system, or when the value could not be read or is not a clothing size (UK and AU 2 to 32, EU, FR and DE 30 to 60, IT 34 to 62, US and CA up to 28); such reads are named in `left_out`. `it` is blank in every row of this snapshot. |
| `eu_scale` | string | — | For tabs with a UK number and an EU number: `french` when EU = UK + 28, `german` when EU = UK + 26, `italian` when EU = UK + 32, `other` for any other gap. Blank otherwise. 13 french, 7 german, 0 italian, 0 other. |
| `left_out` | string | — | What was read but not counted, `; `-separated: a system with no number read, a value that is not a clothing size, two photographs that disagree, or the label reader's flag that the label does not match the listing (then the system columns are blank). Blank when nothing was left out; rows with a note: 10. |
| `listed_as` | string | — | The size the piece is listed as (the listing's size terms, set by hand from the tape, never computed from the label): `UK 10` or `UK 10–12` (written with an en dash, unlike the `-` of the other files), or letter sizes when the listing has no UK size. |
| `cut` | string | — | `men` when the piece is in a men's category, `women` otherwise (59 women, 1 men). |
| `in_stock` | string | — | `yes` (19) / `no` (41). |
| `listing_url` | url | — | See above. |

## 11. `data/kitanesque-vintage-coat-lengths-measurements-2026-12-07.csv` — 130 rows

The figures behind *How long is a maxi coat?* (https://kitanesque.co.uk/vintage-coat-lengths-measured/). One row per published coat or jacket (kind `outer` in the measurement record) with a length on the tape, in stock and sold; waistcoats and gilets are left out (no sleeves), and so is a hidden piece that is in stock (a test product). Length is measured laid flat from the highest point of the shoulder to the hem (the size guide's definition). Sorted by length, shortest first, then listing id. Listed 2026-08-29 to 2026-12-06.

| Column | Type | Unit | Meaning |
|---|---|---|---|
| `brand` | string | — | See above. Blank when the listing has no brand term (16 rows). |
| `coat_type` | string | — | From the words in the listing title (brand name taken off the front first), first rule that matches: `pennylane` (Penny Lane, Afghan), `shearling` (shearling or sheepskin, not faux), `trench` (trench, mac), `puffer` (puffer, down-filled), `leather` (leather, suede, lambskin, nappa, unless only a collar, trim, cuff, hood, lining, belt or patch), `denim` (denim, trucker, jean jacket, or the denim-jackets category), `blazer`, `wool` (wool, woollen, cashmere, camel hair, mohair, bouclé, tweed, merino, alpaca, lambswool), `faux` (faux fur or faux shearling, unless only a trim), `other`. Never from the numbers. |
| `garment_word` | string | — | The first garment word in the title: `coat` (coat, overcoat, trench, mac, parka), `blazer`, otherwise `jacket` (jacket, bomber, biker and the rest, or no garment word). 42 coat, 69 jacket, 19 blazer. |
| `title_length_words` | string | — | The length words in the title, `;`-separated, in this order: `cropped` (crop, cropped), `longline` (longline, long line, long-line), `long`, `midi`, `maxi`. "Long line" gives both `longline` and `long`. Blank when the title has none. |
| `length_in` | number | in | Length, laid flat, from the highest point of the shoulder to the hem. Never blank. 15 to 52 in this file, median 27. |
| `length_band` | string | — | The page's working bands on `length_in`: `cropped` (21 in or under), `hip length` (21.5 to 26.5 in), `thigh length` (27 to 34.5 in), `knee length` (35 to 40.5 in), `calf length` (41 to 47.5 in), `maxi` (48 in and over), set where hems fell in the shop's own photographs on its 5 ft 6 in model; nothing about other heights. The page does not call the 41 to 47.5 in band "midi", because the listings titled midi measure shorter (compare `title_length_words`). 23 / 40 / 34 / 14 / 12 / 7 in this file. |
| `shoulders_in` | number | in | The shoulder measurement as written on the listing (see the page). Blank when not recorded (64 rows have one). |
| `pit_to_cuff_in` | number | in | Sleeve from the underarm seam to the cuff. Blank when not recorded (67 rows have one). |
| `sleeve_listed_in` | number | in | What the listing calls "sleeve" or "shoulder to cuff": a different measurement from `pit_to_cuff_in`, kept as written. Blank when not recorded (57 rows have one). |
| `chest_round_in` | number | in | Chest, pit to pit, laid flat and doubled. |
| `listed_size` | string | — | The size exactly as listed, never computed: `UK 8`, or `UK 8-10` when the listed UK sizes run in steps of two and `UK 8/16` when they do not; otherwise the listing's letter sizes (`XL`, `L/XL`). Blank when the listing has no size. |
| `cut_for` | string | — | `women` (113), `men` (14) or `unisex` (3). |
| `in_stock` | string | — | `yes` (56) / `no` (74). |
| `listed_on` | date | YYYY-MM-DD | See above. |
| `listing_url` | url | — | See above. |

## Differences from the live CSVs on the website

The website serves the same data live, rebuilt as pieces are listed and sold, at `/kitanesque-jeans-measurements.csv`, `/kitanesque-knitwear-measurements.csv`, `/kitanesque-dress-measurements.csv`, `/kitanesque-rise-measurements.csv`, `/kitanesque-label-data.csv`, `/kitanesque-garment-measurements.csv`, `/kitanesque-vintage-runs-small.csv`, `/kitanesque-inseam-measurements.csv`, `/kitanesque-jeans-cuts-measurements.csv`, `/kitanesque-label-size-systems.csv` and `/kitanesque-coat-lengths.csv`. This snapshot removes the UTF-8 byte-order mark and writes LF line endings; the jeans file gains the `garment` column, the knitwear file gains `garment` (and would rename a pre-18-Oct-2026 `label_uk_size` header to `listed_uk_size`); the other nine files are the live rows and columns as they stand. The snapshot is rebuilt from the live files by a script that applies these rules and stops when a live header differs from the one documented here.

## Guide copies (Zenodo and Kaggle)

The Zenodo record and the Kaggle dataset of this release also carry `guide-*.md`: Markdown text of 17 guide and data pages on kitanesque.co.uk, taken on 7 December 2026, with the photos left out, and `guide-index.md`, the list of them. Kaggle also gets `guide-in-stock-catalogue.md`, the pieces in stock that day; Zenodo does not, because a Zenodo version is permanent and the pieces sell. They are text, not data: nothing in the CSV files depends on them, and the live pages carry the current figures. On Hugging Face the same pages are kept, refreshed daily, in `guides/`.

