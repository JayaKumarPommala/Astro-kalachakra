# Kālachakra period order and the limits of finer timing

The app uses directional family continuation for major periods and same-row rotation for subperiods. These are two separate decisions. The six selectable profiles do not represent six competing Antardaśā schemes.

## What happens after sign nine?

[BPHS 46.91–95](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par4650.html) says **गणयेन्नवपर्यन्तं** (count through nine). It gives the starting balance and identifies the starting ends of the two directions. Neither the count nor the movement names in 46.96–100 uniquely specify a tenth sign.

[Mantreśvara, Phaladīpikā 22.10–11](https://karmasakha.com/texts/phaladipika) discusses pāda order and mnemonic order. The qualification **केचिदाहुः** attributes a position to some authorities. The two works also label directions differently. Compare the actual sign sequences before transferring an instruction.

[P. V. R. Narasimha Rao, Vedic Astrology, rules 4–5, printed pp. 256–257](https://storage.yandexcloud.net/j108/library/rptviqw0/P.V.R._Narasimha_Rao_-_Vedic_Astrology_-_An_Integrated_Approach.pdf#page=265) explicitly alternates the two patterns in the same direction at the fourth pāda. The app adopts rule 4 for the default Mahādaśā. For instance, after Bharaṇī 4 it uses the Aśvinī 1 pattern. The displayed pāda is a sequence index. The natal Moon stays fixed.

## Which nine subperiods?

[BPHS 51.1–2](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par5160.html) gives a general proportional rule and puts the period ruler first. Other schemes follow in the same chapter. [Phaladīpikā 22.13–14](https://ignca.gov.in/Asi_data/6945.pdf#page=285) ties the weights and divisor to a formula. Compare the [Sanskrit transcription](https://karmasakha.com/texts/phaladipika), **तद्वाक्यवर्णक्रमशो** (in the syllable order of that formula). [Santhanam’s example, p. 625](https://sanjayrath.com/wp-content/uploads/BPHS-BJC2.pdf#page=42) gives 7 × 7 / 100 and 7 × 10 / 100 for Aries and Sagittarius in Aries. Starting at slot one cannot distinguish the two wrap rules.

We start at the exact occurrence of the major sign and cycle through that same row. This preserves its nine weights, including repeated signs. Choosing an occurrence and wrapping are implementation inferences. Rao explicitly crosses rows for subperiods under rule 5. The app does not use that rule.

### A boundary that distinguishes the readings

Take the last major period of Aśvinī 1. Sagittarius lasts ten years. The two choices give these orders.

| Method | Nine signs | Sum of weights | First duration |
| --- | --- | ---: | ---: |
| Current row | Sagittarius, Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio | 100 | 100/100 years |
| Cross into Aśvinī 2 | Sagittarius, Capricorn, Aquarius, Pisces, Scorpio, Libra, Virgo, Cancer, Leo | 86 | 100/86 years |

Each method fills ten years when divided by its own weight sum. Using 100 for the second sequence would only fill 8.6 years. Duration conservation alone cannot establish historical priority.

Across [108 rows](padas.csv) × 9 starting slots, 840 sign sequences differ and 786 weight totals differ. Each starting slot counts once, including repeated templates. These counts measure differences between algorithms. They provide no evidence for the age of either reading.

## Which finer readings can be shown?

| Level | Textual basis | Application |
| --- | --- | --- |
| Antardaśā | [BPHS 64.56–58](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par6170.html) extends the discussion to the reverse side and qualifies results by friendship and enmity. | Natural relationship from short ruler to long ruler is a convention. Identical or neutral rulers supply no additional verdict. The reverse provision alone does not map repeated slots uniquely. |
| Pratyantardaśā | BPHS 51.1–2 and 61.1 support a proportional subdivision and order. | The app repeats the nine positions starting with the parent occurrence. The sign mapping is inferred. |
| Sūkṣma | BPHS 62.1 uses a 120-year divisor in a planetary context. | Replacing 120 with the current row total is an extrapolation. |
| Prāṇa | BPHS 63.1 explicitly uses planetary years. | The same extrapolation gives a model interval only. |

[Chapters 61–65 in Sanskrit](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par6170.html) distinguish finer planetary results from the Kālachakra Antardaśā and navāṃśa material. Phaladīpikā 22.15 suggests reusing earlier results generally. It supplies no explicit mapping to these three nested sign levels. The app therefore gives no separate events or friendship judgments for them.

## Manuscript status

The [Penn manuscript record](https://samhitadev.iicdelhi.in/manuscripts/brhatparasarahorasastra-ms-coll-390item-1806) describes Ms. Coll. 390, item 1806, dated 1700–1850. Its [public viewer](https://samhitadev.iicdelhi.in/viewer/manuscripts/42fe0835-041f-44a2-b20a-618e492d0792) offered a first-folio preview. No corresponding folio for the disputed instructions was identified. Transcriptions, printed translations and modern commentary cannot establish a manuscript consensus. A stronger attribution requires an identifiable folio and independent witnesses for the actual instruction.

## Reproduce the comparison

Run from the repository root.

```sh
PYTHONPATH=src python tests/test_kala_boundaries.py
PYTHONPATH=src:src/chart python -m unittest discover -s tests
node tests/interpretations.cjs
```

The boundary suite checks all 108 transitions and 8,748 Antardaśā starts, including the first nested intervals. The browser display test checks the order for all 972 starting positions.
