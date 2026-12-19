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
| Pratyantardaśā | BPHS 51.1–2 and 61.1 support a proportional subdivision and order. | Jātaka Pārijāta 17.109 supports the ratio. The exact slot order is inferred. |
| Sūkṣma | BPHS 62.1 uses a 120-year divisor in a planetary context. | Jātaka Pārijāta 17.110 independently supports the Kālachakra divisor. The sign rotation remains inferred. |
| Prāṇa | BPHS 63.1 explicitly uses planetary years. | Jātaka Pārijāta 17.111 gives a general ratio. The named fifth level remains an extrapolation. |

[Chapters 61–65 in Sanskrit](https://sanskritdocuments.org/doc_z_misc_sociology_astrology/par6170.html) distinguish finer planetary results from the Kālachakra Antardaśā and navāṃśa material. Phaladīpikā 22.15 suggests reusing earlier results generally. It supplies no explicit mapping to these three nested sign levels. The app therefore gives no separate events or friendship judgments for them.

## Additional witnesses and worked controls

### Printed tables that distinguish the two subperiod rules

The [Subodhinī edition, chapter 49, scan 380](https://sa.wikisource.org/wiki/पृष्ठम्:श्रीमद्बृहत्पाराशरहोराशास्त्रम्_%28सुबोधिनीटीकासहितम्%29.pdf/३८०) gives a nine-term count at verse 15. Numbering differs from the Sanskrit Documents edition. For the numerical tables I inspected the images alongside the uncorrected OCR. The following normalized sign numbers use Aries = 1. The final major period makes the wrap visible immediately.

| Scan and table | Major period | Nine child signs in order | First two durations in years |
| --- | --- | --- | --- |
| [386, fourth table](https://sa.wikisource.org/wiki/पृष्ठम्:श्रीमद्बृहत्पाराशरहोराशास्त्रम्_%28सुबोधिनीटीकासहितम्%29.pdf/३८६) | Sagittarius, 10 years | 9 → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 | 1 and 0.7 |
| [416, last table](https://sa.wikisource.org/wiki/पृष्ठम्:श्रीमद्बृहत्पाराशरहोराशास्त्रम्_%28सुबोधिनीटीकासहितम्%29.pdf/४१६) | Aries, 7 years | 1 → 9 → 8 → 7 → 6 → 5 → 4 → 3 → 2 | 0.49 and 0.7 |

The durations are recomputed from sign weights over 100. The forward table gives Aries second, whereas moving to Aśvinī 2 would give Capricorn. The reverse table supplies an independent check of direction within the same edition. These examples establish a printed precedent for wrapping within the row. They do not prescribe where to start the next **major** row.

[Scan 426, chapter 49.74–76](https://sa.wikisource.org/wiki/पृष्ठम्:श्रीमद्बृहत्पाराशरहोराशास्त्रम्_%28सुबोधिनीटीकासहितम्%29.pdf/४२६) is especially relevant to the distinction. The reading around the end of the nine divisions is textually unclear in the OCR. The passage turns to Antardaśā results without specifying the next family. A traditional lifespan expression supplies no reliable individual lifespan prediction or computational instruction for a tenth sign.

### A worked reverse example that includes repeated signs

[Vaidyanātha, Jātaka Pārijāta XVII, notes following 105, printed pp. 1000–1002](https://astrofoxx.wordpress.com/wp-content/uploads/2018/11/jataka-parijata-vol-3.pdf#page=295) distinguishes two schools. One treats a nine-sign formula as major periods and reuses its members for subdivisions. The other moves major periods in pāda order and uses the formula for subdivisions of a single major period. The second changes the initial balance and the meaning of a row. It cannot be reproduced by changing just the switch at the end of nine signs. Compare [Phaladīpikā 22.10–14](https://sa.wikisource.org/wiki/फलदीपिका/द्वाविंशोऽध्यायः_%28कालचक्रदशा%29).

For the first school the commentary gives a Moon at 284°29′39″, or 17,069.65 arcminutes. Śravaṇa 2 starts at 17,000′. Its 83-year row has consumed 83 × 69.65 / 200 = 28.90475 years. Virgo, Libra and Scorpio together cover 32 years, leaving 3.09525 years in Scorpio.

The following Pisces period has child weights **10, 4, 4, 10, 7, 16, 9, 16, 7**. Each duration is its weight times 10/83 years. The last three weights return to Virgo, Libra and Scorpio. The two occurrences each of Libra and Scorpio must be retained. The commentary’s extracted sign names are inconsistent, so the test reconstructs names from its numerical sequence and checks the printed weights separately. This is a commentary example, not a diplomatic transcription.

### How much support exists for finer timing?

[Jātaka Pārijāta 17.107–111, printed pp. 1003–1004](https://astrofoxx.wordpress.com/wp-content/uploads/2018/11/jataka-parijata-vol-3.pdf#page=297) strengthens the earlier assessment based on BPHS alone. The following readings use the printed translation. The extracted Sanskrit is too damaged to certify individual words.

- **107–108** give proportional subperiods using the applicable maximum span. The adverse indication for difficult-house rulers at 108 is general. It supplies no unique house reference for a nested sign forecast.
- **109** divides the current bhukti by the corresponding lifespan scale after multiplication by the child weight. The edition uses *antara* and *vidaśā*. The application maps by nesting depth.
- **110** explicitly includes Kālachakra in the Sūkṣma calculation. Expressing the input in vighaṭikās changes units, leaving the ratio unchanged.
- **111** generalizes the proportional rule. The passage does not separately name a Kālachakra Prāṇa sequence or define events for it.

For example, in Aśvinī 1, Aries within Aries takes 0.49 years. Its Taurus subdivision takes 0.49 × 16/100 = 0.0784 years. Gemini inside that Taurus interval takes 0.0784 × 9/100 = 0.007056 years. These are calculated checks. The rotations at those depths remain assumptions.

### Additional manuscript search

I sampled Sanskrit palm leaves in Malayalam script from the British Library Endangered Archives Programme, Chinmaya International Foundation collection. Image numbers below are viewer positions, not manuscript folio numbers.

| File | Images sampled | Result |
| --- | --- | --- |
| [EAP729/1/1/240](https://eap.bl.uk/archive-file/EAP729-1-1-240) | 1 and 2 | A short fragment. No secure identification of the disputed rule. |
| [EAP729/1/1/196](https://eap.bl.uk/archive-file/EAP729-1-1-196) | 1, 12, 24 | No secure chapter 22 passage in the samples. |
| [EAP729/1/1/82](https://eap.bl.uk/archive-file/EAP729-1-1-82) | 95, 97, 99, 101, 103 | Sampled from 134 viewer images. The relevant lines could not be securely transcribed. |

The [New Catalogus Catalogorum IV, 16b–17a](https://vmlt.in/ncc/4?page=9) lists a commentary attributed to Pallava (IM 1101), a Kālachakradaśā attributed to Parameśvara (Travancore University 8325B), Kālachakradaśākramaphala (IM 1043), and Tanjore 11337. These are catalogue leads only. No claim here depends on their unread contents. A definitive attribution needs identifiable leaves with the actual passage and independent comparison.

## Earlier manuscript search

The [Penn manuscript record](https://samhitadev.iicdelhi.in/manuscripts/brhatparasarahorasastra-ms-coll-390item-1806) describes Ms. Coll. 390, item 1806, dated 1700–1850. Its [public viewer](https://samhitadev.iicdelhi.in/viewer/manuscripts/42fe0835-041f-44a2-b20a-618e492d0792) offered a first-folio preview. No corresponding folio for the disputed instructions was identified. Transcriptions, printed translations and modern commentary cannot establish a manuscript consensus. A stronger attribution requires an identifiable folio and independent witnesses for the actual instruction.

## Reproduce the comparison

Run from the repository root.

```sh
PYTHONPATH=src python tests/test_kala_boundaries.py
PYTHONPATH=src:src/chart python -m unittest discover -s tests
node tests/interpretations.cjs
```

[Printed example controls](../tests/test_kala_sources.py) check the two tables, the commentary example and unequal nested weights. The boundary suite checks all 108 transitions and 8,748 Antardaśā starts, including the first nested intervals. The browser display test checks the order for all 972 starting positions.
