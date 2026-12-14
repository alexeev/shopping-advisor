# Analysis cases

Product records taken verbatim from real validation crawls, one JSON object
per line, as written by the `amazon_product` spider. Each file is the evidence
one category's rules were built against, and `../test_analysis.py`,
`../test_mounting_paste.py`, `../test_school_backpack.py`, `../test_smartwatch.py`
and `../test_mobile_split_ac.py` assert the verdict on every record in it.

They are here because `data/` is gitignored, so the evidence every validation
rule was written against would otherwise live on one machine.

Each category's `Lifecycle` declaration names its file here as evidence and
cites ASINs from the tables below as the product classes it declines;
`../test_capabilities.py` re-classifies every cited record on each run, so an
applicability claim in the capability index stays true of these records or
fails loudly.

```
pasta_v1.jsonl.gz           25 records · dry pasta
mounting_paste_v1.jsonl.gz  34 records · tyre mounting paste
school_backpack_v1.jsonl.gz 43 records · school backpack
smartwatch_v1.jsonl.gz      55 records · smartwatch
mobile_split_ac_v1.jsonl.gz 57 records · mobile split air conditioner
```

## `pasta_v1.jsonl.gz`

| Group | ASINs | Why |
|---|---|---|
| Disputed pack quantity | `B08JLSVW3J` `B08HQSZR3D` `B0173KFFIG` `B0BG28G6SZ` `B0C3WCFKHT` `B0C5XK2QFR` `B0BTPZ7TXJ` `B0GQ5BKHPT` | Amazon's attribute table contradicts the title or the pack-size name. Left unchecked these report €62.56/kg for a €3.91/kg pasta, and €0.32/kg for a €6.47/kg one. |
| Corroborated quantity | `B0CH3MHVF8` `B08BNQ2D54` `B0D4R7K82Q` `B0C2VN9NCD` `B00XUMS46W` | False-positive guards. Every one of these was disputed by an earlier version of the reconciler and is in fact correct. |
| Amazon's own figure is wrong | `B0G6D354JV` | Pack size confirmed by the title (20×500 g); Amazon's published price per kilo is the value that does not fit. |
| Implausible nutrition | `B089HJPK5T` `B0FWXQ6NWM` `B0FWXCDCYV` `B07NZ1K8L3` `B086K1MFSL` `B0BP2QDLPQ` | 534 g of protein per 100 g, a mistyped kJ column, a table header parsed as its own value, 7 g of carbohydrate in dry pasta. Five of the six come from Amazon's *structured* nutrition card. |
| Clean pasta | `B08WJGD5Z5` `B0DQ2N5HRW` `B0CT3Q17FP` | The comparison path, and proof the rules do not fire on ordinary records. |
| Not pasta | `B0CZ473RQT` `3969301173` | A cleaning brush and a cookbook, both returned by pasta searches. Classification is not optional. |

## `mounting_paste_v1.jsonl.gz`

The second category, added in R2. Its job is partly to guard the category's
own rules and partly to keep the *contract* honest: this is the set that made
three latent defects in the generic layer visible.

| Group | ASINs | Why |
|---|---|---|
| Mounting paste | `B01M25SBQ5` `B000RW5FVA` `B00295ER76` `B0GNMRKPGQ` `B0GNMSWB7D` `B0DHS9JHLJ` `B01LB62GQ2` `B01LB4QIEU` `B071JNV24H` `B001NYY87I` `B0FSRM9TBK` `B0055Y6M7Q` `B076HTCT4J` | Tubs, tubes, a sponge tin, an aerosol and three kits. `B0GNMRKPGQ` states the drying criterion the whole category turns on in the one phrasing the original pattern recognised. |
| Near-miss product classes | `B097C8JJY4` `B0D1RJ1HLC` `B00CSRY8OC` `B0FJG6YJ2X` `B08VNDJJS6` | All five have "Montagepaste" in the title and none is one. Carbon paste is a *friction* paste — the opposite function; anti-seize and ceramic paste are designed never to dry; the last is a lubricant for repair plugs, caught by the `für` rule. |
| Accessories | `B01MXXA922` `B01M6WXE0X` | A brush named before the paste it is for. The positional rule that excludes them must not also exclude "5 kg paste **with** a brush". |
| Other products entirely | `B07V48PZY5` `B0CRTZ5ZJN` `B0C1GHMX8V` | Tubeless sealant, wheel weights, a pressure gauge — all returned by the same searches. |
| "Fett" is grease *and* fat | `B0068ICY70` `B07J2W1S6Q` `B0DGPV9TWZ` `B0F4PQ7NMM` | The food parser reads a pack size as a nutrition declaration: `"Fett wird in einer 100 g Tube geliefert"` → 100 g of fat per 100 g. Two of the four satisfy the per-100 g basis test, so only the single-nutrient corroboration rule stops them. |
| Volume pricing | `B0D6N5HYKB` `B007MFMN9W` | Priced per litre by Amazon. The first also states `2 x 75ml` against a 75 ml attribute total, which is a disputed pack quantity. |
| How vendors actually write "dries" | `B000RW5FVA` `B0GXK9CM2D` `B0H94J1QZW` | Added when the drying pattern was widened. None of the three says "trocknet ab": they say "Schnelltrocknend", "schnell trocknend" and "vollständig lufttrocknet", and the first files it as an attribute row as well. The original pattern matched none of them, which cost the smallest pack on the shelf its decisive claim. |
| A title that names nothing | `B086BX8M3C` | "Rema Tip Top 501004 - Schwammdose, Transparent, 50 ml" — container, colour, volume, and never the product class. Thirteen queries across five crawls never surfaced it, and the title-based classifier filed it as "other" when it finally arrived. It is a bicycle tyre mounting gel, and its description says so. The only record in the corpus classified on body text rather than on its title. |
| The pack size a ranking dropped | `B087WQJQDS` | A 5 g tube — the smallest pack in a 127-record corpus, and the only listing that states both "trocknend" and freedom from mineral oil. Its title ends "Schwarz Einheitsgröße" and its size field says "Einheitsgröße", so the 5 g exist only in a feature bullet; until bullets were read for corroboration, the quantity stayed unverified and unverified values are not ranked. The product the ranking exists to surface was the one it hid. |
| A drying claim and its own negation | `B0BJRG3K8Y` | "TROCKNET NICHT EIN IM EIMER UND AM PINSEL" and "Abtrocknungsverhalten: schnell trocknend", on one page, with the negated bullet printed first. Both are true of the product; only the second answers this category's question. |

## `school_backpack_v1.jsonl.gz`

The fourth category, and the first non-consumable, written on 2026-09-17
during an intake conversation under the unsupported-category rule. The 43
unique records are what two bounded Amazon.de probes returned for
"Schulrucksack Mädchen", "Schulrucksack Jugendliche" and eight brand queries
(Satch, Coocazoo, Deuter, Dakine, Eastpak, Jack Wolfskin, 4YOU, Beckmann),
re-extracted from their retained pages after the extractor learned to read the
weight Amazon.de appends to the dimensions row. Titles here stuff
"Schulrucksack" and "Schulranzen" into one line, and Amazon files Satch and a
first-grader's set under the same node, so the classifier is positional on the
title the way mounting paste is.

| Group | ASINs | Why |
|---|---|---|
| School backpacks | `B0GM19PXKV` `B0DXJJ861V` `B0DXJLY2L2` `B0DWXLM44P` `B0DXJDZDB9` `B09MCRN848` `B09MCT66NR` `B0GGJHD7M6` `B0GGV5ZNFC` `B09MCSCQGD` `B0F8NJ5TGL` `B0DVTDG2G2` `B07V3FR8V3` `B003OSUDOS` `B00JPZ0B2S` `B0DY8BN2BJ` `B08Y5WHP98` `B0DNZBZSR6` `B099PLV2F4` `B0C1BVTCR1` `B0DTD4KXGD` `B0G6KJYRSB` `B0GCHZ4RYR` | Five colour variants of one Satch Pack, three Coocazoo listings, a Deuter "ab der 5. Klasse", two Beckmann, three daypacks sold as school bags, and the low-price shelf the generic queries returned. |
| An adult's pack with a school word stuffed in | `B0BRKHTWB1` `B07RW36W3K` `B0CYBW4V5H` `B0DSPQ96PH` `B0B2RC7F6M` | "Rucksack Herren, Schulrucksack Jungen Teenager, Laptop Rucksack": the head noun comes first in a German title, and it is a men's laptop pack. |
| First-grader's set, and the satchel-set node | `B0GYS582DH` `B0CYZKT2V5` | A "Schulranzen Set 5-TLG. ... 1. Klasse", and a satchel whose title says nothing and whose node says primary school. |
| Other backpack classes | `B0D5R73HZ2` `B0FHKWFVDR` `B0FHL3BH68` `B0F8W25VDC` `B000RE5A4U` `B07DNZCRVX` `B07P6M89HV` `B0DCH9D4H9` `B0B1VXPQF9` `B0CKTHQVXF` `B0B6H24C3H` `B0GPNQ54YZ` `B0HCPS1THW` | Trekking, hiking, leisure and adults' daypacks the brand queries returned. None names a school use in its title. |
| Weight only in the dimensions row | `B0GM19PXKV` `B0DXJJ861V` `B0DXJLY2L2` `B0DWXLM44P` `B0DXJDZDB9` `B09MCSCQGD` `B07V3FR8V3` `B099PLV2F4` | "Produktabmessungen: 22 x 30 x 45 cm; 1,1 Kilogramm" and no Artikelgewicht row. The A+ copy confirms the Satch and Porter weights; the other two stay unverified. |
| Weight only in prose | `B09MCRN848` | "Mit einem Gewicht von 1.250 Gramm" in the A+ copy and no structured row anywhere: unverified, never promoted. |
| The warranty row | `B0GGV5ZNFC` `B0GGJHD7M6` `B00JPZ0B2S` `B003OSUDOS` `B0CKTHQVXF` | "Garantie für das Produkt: 4 Jahre" / "20+ Jahre" state a manufacturer warranty; "Gesetzlich" on the Puma states only the statutory right and is not one. |
| Body-height ranges | `B0GM19PXKV` `B09MCRN848` `B09MCSCQGD` | "1,40 - 1,80 m" and "von 135 cm bis 180 cm": shown on the card, ranked on by nobody. |
| A weight in pounds | `B00JPZ0B2S` `B0B6H24C3H` | "1,32 Pfund" and "1,5 Pfund" in the Artikelgewicht row, which the extractor keeps as text and does not yet convert. |

## `smartwatch_v1.jsonl.gz`

The fifth category, and the first written through R15's procedure, on
2026-09-18. The 55 unique records are the three committed probe feeds of the
third R13 conversational trial (`data/evidence/probe-amazon-de-smartwatch-*`)
merged on ASIN, first occurrence kept: two class queries, five named-model
queries whose candidates the agent supplied from manufacturer documentation
(the ledger records that as selection bias), and seven ASIN fetches. The
classifier was written against the 48 unique records of the two search feeds;
the 7 ASIN-fetched records were run once when the rules were fixed and are a
check, not a validation. Titles here name the class in most cases and stuff
"Smart Watch" into a fitness band's title for the traffic, and Amazon files
dive computers, smartwatches and trackers under several nodes, so the
classifier is positional on the title the way mounting paste is and consults
the node or the body text only when the title names nothing.

| Group | ASINs | Why |
|---|---|---|
| Smartwatches that state a scuba function | `B0CZ6S2SX7` `B0CZ6G2XC1` `B0CZ6KJVZZ` `B0DX21FHWP` `B0DX1T7JQ3` `B0CNSG78ZQ` `B0CNSF5DK2` `B0CPF2Q5PB` `B0CNSCY41D` `B0CPF5C7XH` `B0B45XTKRN` `B0FL1YW13Z` `B0DBV9ZV69` `B0FL2JXW3B` `B0GKPJLHNH` | Suunto Ocean in three colours, Garmin Descent G2, Mk3, Mk3i and G1, Huawei Watch Ultimate ("Bühlmann ZHL-16C Dekompressionsalgorithmus") and Ultimate 2 ("Tauchtechnologie"). A dive mode, a dive computer or a decompression model in the vendor's sentence; whether the watch may replace a dive computer is on no page. |
| Dive-capable or freediving, not a scuba function | `B0DC6ZD321` `B0DC71V3ZD` `B0DC6ZD31R` `B0FPMK7KYX` `B0FR8LXTWP` | Method version 1 read these as a stated dive function: the fenix 8 in three sizes on "Wasserdichte Tasten machen sie tauchfähig bis 40m Tiefe" (a water-resistance sentence; the manual's dive apps are not on the page, and the A+ image alt text that says "Tauchfunktion" is not a searched field), the fenix 8 Pro on "Apnoe-Tauchaktivitäten" and "Tauchleistung", and a 178 EUR KOSPET Tank T4 on "Freitauchen bis zu 45 Metern" under an IP69K sentence. The study revision over the trial's plan found the KOSPET credited with a dive function, and version 2 (R15's second adaptation) stopped reading those words: `not_claimed`, which is not evidence of absence. |
| Smartwatches without a dive statement | `B0DSG9VCRH` `B0DSC8GLRX` `B0BXM1RQR5` `B0DFLTQTDB` `B0HFP18YKP` `B0H7HZNYRC` `B0H7J5FZ99` `B0HFSHKPJL` `B0G1ZGK7MV` `B0CXHJRWN9` `B0HCN4V5KD` `B0HG9QLSLY` `B0GT96NZX8` `B0H98JPZRT` `B0GVMTW5CD` `B0H6F8LPVX` `B0FQFJQK5K` `B0FQFBW86Q` | Garmin Instinct and fenix 9, Huawei GT 7 Pro and D3, Amazfit, Polar, the low-price shelf, and Apple Watch Ultra 3. `not_claimed` on the dive function, which is not evidence of absence: the Instinct names diving in a list of eighty sport apps, Apple names it as an activity the case is protected for and detects *sleep* apnoea, and the pattern reads a dive function, not the word. |
| Titles that name no class | `B0CP819M6S` `B0CPF5C7XH` `B0DFLYZ28M` | Two Descent Mk3 listings named by model and finish only: the first is accepted from Amazon's Smartwatches node, the second from a description that calls it a smartwatch, both as `unverified`. The fenix 8 51 mm listing names no class in its title, node or bullets and is filed as `other`: a stated limit of a title classifier. |
| Dive computers | `B0CRDZ35S8` `B082B8WMBD` `B0DQ2MHKHW` `B0719H6GGH` `B07P1WV8VP` `B0G1S9FV62` | Mares Quad, three Cressi, Suunto D5 and Suunto Nautic S: "Tauchcomputer" and no smartwatch word in the title. The Nautic S bullets list GPS and offline maps; the classifier reads the title, and the declaration says so. |
| Accessories | `B0F9WXLL2X` `B0H8P8FT5Q` `B0D4F71WQC` `B07D6HM812` `B09V7CJZWQ` `B07DJ92CFR` `B09TRS84XP` | A case, two straps, a charging adapter, a screen protector, a charger and a dive-computer interface, returned for watch queries. The accessory noun heads the title or a compatibility phrase names the watch it fits; the Apple Watch's own "Armband" after the watch word is not one. |
| Bands and trackers | `B0DYF82545` `B0GNNFBJ3H` | A Xiaomi Smart Band with "Smart Watch" stuffed in after the head noun, and a 4G GPS tracker. |
| A payment service stated | `B0BXM1RQR5` `B0CNSF5DK2` `B0CNSG78ZQ` `B0CP819M6S` `B0CPF2Q5PB` `B0CPF5C7XH` `B0DC6ZD31R` `B0DC6ZD321` `B0DC71V3ZD` `B0DSC8GLRX` `B0DSG9VCRH` `B0DX1T7JQ3` `B0DX21FHWP` `B0G1ZGK7MV` `B0HFP18YKP` | "bezahlen Sie kontaktlos mit Garmin Pay", "Mit Zepp Pay und NFC bezahlst du", a Garmin Pay cell in the own column of an A+ comparison table: the vendor names a payment service or contactless payment. Whether it works with the buyer's card in Germany is on no page. |
| NFC alone, not a payment statement | `B0FL1YW13Z` `B0FL2JXW3B` `B0H7HZNYRC` `B0H7J5FZ99` `B0HFSHKPJL` | "Konnektivitätstechnologie: Bluetooth, GPS, NFC" and nothing about paying. Method version 2 credited these five Huawei listings with `nfc_payment` on that word; version 3 (R15's fourth adaptation, found by the independent review of plan revision 8) reads a chip as connectivity: `not_claimed`, which is not evidence of absence. |
| No price | `B0DC6ZD321` `B0CPF5C7XH` `B0B45XTKRN` | Listed without a buyable offer at crawl time; excluded from a price ranking with the reason. |
| Runtimes on incompatible scales | `B0CZ6S2SX7` `B0DSG9VCRH` `B0CPF5C7XH` `B0HCN4V5KD` `B0FQFJQK5K` | "bis zu 40 Stunden GPS-Tracking", "bis zu 28 Tage Akkulaufzeit", "bis zu 10 Tage im Smartwatch-Modus und bis zu 30 Stunden im Tauchmodus", "Standby-Zeit von bis zu 25 Tagen", "bis zu 42 Stunden bei normaler Nutzung". Shown with the mode the vendor named; ranked on by nobody, because the independent review of the trial's plan failed exactly that ranking twice. |
| Depth in metres and pressure in ATM | `B0CZ6S2SX7` `B0CPF5C7XH` `B0DYF82545` `B0GT96NZX8` `B0FL1YW13Z` | "wasserdicht bis 100 m", "200-Meter-Tauch-bewertetes Gehäuse", "5ATM Wasserdichtigkeit (50 Meter)", "20 ATM". Metres and ATM are two axes, never converted into each other. |

## `mobile_split_ac_v1.jsonl.gz`

The sixth category, and the second written through R15's procedure, on
2026-12-11, inside a buyer's study of a mobile split air conditioner for a
living room with a balcony. The 56 unique records are the two collections of
that study merged on ASIN, first occurrence kept: two class queries ("mobile
split klimaanlage", "mobiles split klimagerät", 32 records) and three
named-model probes whose candidates came from an unverified lead and from a
manufacturer's product page (24 further records; the ledger of the study
records that as selection bias). The classifier was written against the 32.
The 24 were then run once as a check, and it failed on two: a window
feed-through and a drip tray "kompatibel mit Midea PortaSplit" were accepted
as units on the model name alone. One positional rule was added (a
compatibility phrase before the first air-conditioner noun makes the item a
part), which turns the 24 into development records: no record here is an
independent validation. The collection ran in December, out of season: the two units the
probes asked for by name (Midea PortaSplit, Argo Ulisse 13 DCI) were not on
the shelf, and their searches returned accessories. "Split" and "mobil" both
appear on fixed systems and on monoblocks, so the classifier is positional on
the title and asks for both words there; one listing that says "mobil" only in
its description is accepted as `unverified`.

One record was added the same day with method version 2. The study's third
collection (a coverage check the buyer asked for) returned a camper unit whose
title says "Split" and no mobility word, and the classifier declined it as a
fixed system. Amazon's attribute row "Formfaktor: Tragbar" now accepts such a
listing as `unverified`. Of the 21 fixed split systems in the three
collections none carries that value. The other 32 new records of the third
collection are not in this file.

| Group | ASINs | Why |
|---|---|---|
| Mobile split units | `B07YZ5ZMSP` `B0GZ4WM9BW` `B0GSFNHGCN` `B0HTT2HTH6` `B0H8LSF4VW` `B0CFX77HNS` | REMKO RKL 495 DC ("lokales Raumklimagerät - Split-Ausführung"), TROTEC PAC-S 3510 SH, a 12 000 BTU unit with a fixed hose, and three camper units between 1.0 and 2.1 kW. Split and a mobility word in the title. |
| Mobile only in the body | `B0HQ6VCWFF` | "Unicraft Split-Klimaanlage PAC S 3500 H" in the title, "Mobiles Split-Klimagerät" in the description: accepted as `unverified`, with the description as its evidence. |
| Mobile only in Amazon's row | `B0D4VGJ566` | "MEDION P502 Smarte Split Klimaanlage (für Wohnwagen Wohnmobil … Mobilheim" in the title, where "Wohnmobil" and "Mobilheim" are no mobility word; the bullets say "Camping-Klimaanlage mit Innen- & Außengerät". The row "Formfaktor: Tragbar" is the evidence: accepted as `unverified`. Declined as a fixed system under method version 1. |
| Fixed split systems | `B09VPZSY9C` `B08YGYLZDG` `B0H7VHKW9P` `B0H2HK4P6S` `B0FMK1ZL8C` `B0H2BDXCZC` `B0D2LG6HG7` `B0GN3G8MZ1` `B0GN3D847L` `B0GN3CZH12` `B0863X91GZ` | Quick-connect and wall-mounted systems. Several say "ohne Kältetechniker": that is a claim about installation, and it does not make a wall unit mobile. |
| Monoblocks | `B093FCJ4R4` `B0D17TXVY3` `B096TDRP4G` `B0C6Q7WM2X` `B08P3PVGQ5` `B0BPZHKY25` `B0H25Z6TZ3` `B0H25PJ2JM` `B0F2GKBP25` `B07QC2X2TM` | Mobile units with an exhaust hose and two wall monoblocks without an outdoor unit: the class the buyer excluded, returned for every query. |
| Coolers, fans, heaters, luggage | `B0D3FVM7DK` `B0FD2FR4TT` `B0GSV3V2SK` `B0F1YDZRGR` `B0CCYMBNQD` `B0FW5M1D4H` `B0DQY23GFB` `B004G6K2ZM` `B0G8WNPZ62` `B0BMMBJHDH` | An evaporative cooler is not an air conditioner whatever its title says after the noun; two suitcases came back sponsored for a model query. |
| Accessories | `B09KY8MWSP` `B074T19RVP` `B0FMH5BQSW` `B0BYJL8QV7` `B087D6GJBC` `B0DBW6R17N` `B0HQ7CTPMG` `B0H94GYHP9` `B0HN83QGH3` `B0HR1PMK79` `B0HFT1QLX4` `B0HFRQGWRJ` `B0HFRQY7RF` `B0HFD5JSC4` `B0HFCNXGYG` `B0HFCWF6VQ` `B0HFCYSJR5` `B019H9FT28` | Window seals, a condensate pump, brackets, drip trays and hose covers "für" or "passend für" a unit. Thirteen of them name the PortaSplit or the Ulisse they fit: a model name in a title is not the model. |
| Parts the accessory list does not name | `B0HQ7CTPMG` `B0HN83QGH3` | "Fensterdurchführung kompatibel mit Midea PortaSplit" and "Kondenswasser-Auffangschale kompatibel mit Midea PortaSplit Klimaanlage": the two the check found. Declined on the phrase standing before the unit's name. |
| A capacity the page states twice | `B0CFX77HNS` | "4200 BTU" in the title, "3500 Britische Wärmeeinheiten" in the attribute row. Shown as the first statement with a note that the page contradicts itself; neither is chosen. |
| No capacity stated | `B0GZ4WM9BW` | The Trotec listing's rows read "Kapazität: 3,5 Tonnen" and "Wattzahl: 3500 Watt"; no row or sentence states a cooling capacity with a unit. `unknown`, not 3.5 kW. |
| Placeholder rows | `B0BYJL8QV7` `B0HTT2HTH6` | "Kühlleistung: 50 Kilowatt" on a condensate pump and "Geräuschpegel: 1 Dezibel" on a camper unit: outside any air conditioner's range and read as no statement. |
| One noise row, two quantities | `B07YZ5ZMSP` `B0GZ4WM9BW` | REMKO's row says 62 dB, which is the sound power of its outdoor part in the EU product fiche; the Trotec bullet says "Schalldruckpegel 51 dB(A)" for the indoor part while its row says 59. The axis shows what the vendor filed and ranks nothing. |
| "Kein Wechselrichter" | `B0GSFNHGCN` `B0HQ6VCWFF` `B0CFX77HNS` | Amazon's row "Typ des Wechselrichters: Kein Wechselrichter" contains the word and states its absence: `not_claimed`. |

## Privacy

These are product records, not page captures: they contain published product
data and the product URL, and no session identifiers, customer data or account
state. Unlike `../corpus/`, no redaction step is needed — the spider never
wrote anything per-session into a record.

## Updating

Add a record when a new rule needs evidence, or when a rule fires where it
should not. Take it verbatim from a crawl; do not hand-edit, or the case stops
being evidence of what Amazon actually publishes. A record may legitimately be
*re-extracted* from a retained page when the schema moves — that is not an
edit, it is the same bytes read by newer code, and it is what the page store
exists for.
