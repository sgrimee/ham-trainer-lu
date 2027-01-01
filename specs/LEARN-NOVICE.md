# Plan — the NOVICE course

Companion to `LEARN.md`, `LEARN-2-3.md` and `LEARN-DE.md`. Extends the BASE
course to the NOVICE exam. Everything those plans settled still holds
(steps, concept graph, retry until correct, one idea per lesson, official /
near / wrong); this plan covers only what NOVICE changes.

Status: **plan agreed 2027-01-01** (§7); phase 1 (structure) is built;
no prose yet. §3's tables were checked by script
against `data/questions.jsonl` and the BASE curriculum: every question is
placed once, in its own part, and no concept is required before it is
introduced.

**Goal.** A learner who has finished BASE can answer the 158 questions that
NOVICE adds. With the 77 BASE questions, that is the whole NOVICE pool (235).

## 1. What the questions dictate

### 1.1 Size and kind

| Part | NOVICE only | MCQ | Open | Already in BASE |
|---|---|---|---|---|
| Techniques (1.x) | 120 | 120 | 0 | 44 |
| Réglementation (3.x) | 26 | 0 | 26 | 8 |
| Procédures (2.x) | 12 | 0 | 12 | 25 |
| Total | **158** | 120 | 38 | 77 |

`docs/exam-deltas/base-to-novice.md` says "about 110 / about 48"; the count
is 120 / 38. Two more points of that note should not reach a lesson: it
recommends an attenuator for overloaded receivers, which Q418 counts as the
measure that does *not* help, and it gives ECC/REC (05)06 and T/R 61-01 as
the certificates' standards, where Q491 expects ERC Report 32 and T/R 61-02.

### 1.2 What is different from BASE

1. **Calculation.** About a third of the technical questions are arithmetic,
   with square roots, reciprocals and mixed prefixes. BASE had a handful.
   The course needs a tools lesson first, and worked examples throughout.
2. **A formula sheet.** The catalogue's appendix (pp. 177–181) is titled for
   HAREC *and NOVICE*. It has the colour code, series and parallel formulas,
   λ = 300/f, √2 and bandwidths; it does **not** have P = U²/R or P = R·I²,
   which Q13 and 72–77 need. Lessons teach finding the formula on the sheet
   and learning by heart only what is missing. Both the sheet and a
   calculator are allowed in the exam room (project owner, 2027-01-01; the
   guide does not say).
3. **Components.** Capacitors, coils, diodes and transistors are all new.
4. **Long open answers**, none a spelling question, so the LLM grades all 38.

### 1.3 Where the catalogue, the guide and the truth disagree

`LEARN.md` §4.4 applies: the lesson gives both versions before the question,
and the step gets an answer note. A row marked *check* would rest on
general knowledge and need a source before the lesson is written; none is left.

| Q | Issue | Treatment |
|---|---|---|
| 493 | The guide contradicts itself: §2.1 gives NOVICE "toutes les bandes", but its table 5.1.4 gives NOVICE nothing on 2200, 40, 30, 20, 17 and 12 m. Règlement ILR/F24/1 art. 4 and the catalogue list 600, 160, 80, 15, 10 m and everything above 29.7 MHz. | Teach the règlement. One loose end: the table also gives NOVICE 5351.5–5366.5 kHz (60 m), which the règlement's list does not name; its "notamment" leaves room. Closes the open point of `LEARN-2-3.md` §10. |
| 465 | The reference lists only the *exclusive* primary bands (PEX). Table 5.1.4 also marks as primary 1810–1850, 3500–3800, 7100–7200, 14250–14350 and 18068–18168 kHz. | Teach the five of the catalogue; the grader must accept the others (`official_wordings.yaml`). |
| 503 | Catalogue: above 50 W. Guide §3.1: 50 W or more, at the antenna input. | Accept both. NOVICE's 100 W makes this rule real for the learner. |
| 504 | Expects three classes; the guide describes only 1 and 3. | Teach three, describe the two. |
| 457 | Expects /M and /P; guide §4.3 adds /MM and /AM, which BASE already teaches. | Accept them as additions, not errors. |
| 491, 501 | Certificate standards (T/R 61-02, ERC 32, ECC 089) against operating abroad (T/R 61-01, ECC/REC (05)06). The guide §2.1 links NOVICE to both (05)06 and ERC 32. | Two lessons, one contrast table. |
| 418 | "Atténuateur" is the measure that does not help the receiver. It can in fact relieve an overloaded one, but weakens the wanted signal too. | State both; exam answer named. |
| 283 | Expects a band-pass at the 80 m transmitter. The unwanted signals are harmonics, so a low-pass would also stop them, but it is not among the options. | Teach both; exam answer named. |
| 284 | Expects a high-pass at the FM receiver. That cures overload by the 6 m signal. But 100.7 MHz is twice 50.35 MHz: a second harmonic would pass the filter and must be stopped at the transmitter. | Teach the question "overload or harmonic?"; note on 284. |
| 141, 142 | Parallel diodes do not share current equally, nor series diodes voltage, without balancing resistors. The French "résistance au courant" means current rating. | Lesson says so; note. |
| 373 | Defines HF propagation as ionospheric reflection only; Q391 needs the ground wave. | Name both; exam answer named. |
| 384 | Gives phase differences as *the* cause of fading; absorption also causes it. | Simplify by omission, no false statement. |
| 95, 96 | The two drawings are nearly identical: AM at 100 % and two-tone SSB. | Dedicated lesson `deux-tons-en-ssb`. |
| 396 | "Mesureur de trempage de la grille" is a literal translation of *grid dip meter* (already met in 395). | Teach "dipmètre", name the exam's word. |
| 414 | Analogue cable TV, channel S6. | Teach as history; the idea (a leaking cable) still holds. |
| 437 | Expects 6 mm diameter copper. EN 62305-3:2006, table 6, asks for 8 mm (50 mm²) for solid round copper air-termination and down conductors; its note 7 allows 6 mm (28 mm²) only where mechanical strength does not matter ([text](https://www.ris.bka.gv.at/Dokumente/Bundesnormen/NOR40164799/I_71_OEVE_OENORM_EN_62305-3_2008-01-01.pdf), in German). Later editions not checked. | Exam answer named, 8 mm given as the standard's normal value; never presented as installation advice. |
| 59–61, 323 | Options are rounded (82.2 m, 7058 kHz, 20.30 m for a computed 20.28). | Lesson says to pick the nearest option. |

## 2. Where NOVICE goes

### 2.1 A second course on top of BASE, one concept graph

`data/course/novice/curriculum.yaml`, with `cert: novice` and
`extends: base`. Its lessons may require any BASE concept; nothing is
re-taught. Its coverage rule is: the practice steps of part *P* are exactly
the questions of section *P* tagged `novice` and not `base`.

Adding the modules to the BASE file was rejected: every finished BASE learner
would drop back to about a third done, and a 12-year-old aiming at BASE would
face diodes. Copying BASE into a standalone NOVICE course was rejected too:
two copies of 15 modules, in two languages, would drift.

Module slugs, lesson slugs and concepts stay unique **across both courses**,
because stored progress is keyed by them without a certificate
(`step_progress`, `award`). No migration, and existing progress is untouched.

### 2.2 Order and entry

Parts in BASE's order: Techniques, Réglementation, Procédures. Each course
has its own page, with its own progress, "Continue" and leaderboard, and the
two pages link to each other. NOVICE stays open to everyone, like every step,
and recommends finishing BASE first. Someone who already holds BASE can start
NOVICE directly; "Revoir" links reach back into BASE lessons.

### 2.3 Final training: all 235 questions

The lessons cover the 158 new questions, but the exam draws on all 235. The
NOVICE course therefore ends with a **final training** over the whole NOVICE
pool, the 77 BASE questions included (decided 2027-01-01).

- Its pool is every question tagged `novice`, computed from the catalogue
  and never listed by hand. A test checks that it equals the lessons' 158
  plus BASE's 77, so none can be left out.
- Parts are mixed, in rounds of about 20. Questions not yet answered
  correctly come first, then missed ones come back until they are right.
- It is complete once each of the 235 has been answered correctly **in the
  final training**. Having passed a question in a BASE or NOVICE lesson does
  not count: the point is to recall it later, out of context.
- It reuses the course's practice page, grader, answer notes and "Revoir"
  links, which lead to the BASE lesson for a BASE question.
- Progress is stored per learner and question in a new table, since
  `practice_result` already holds the lesson result for the same question.
- The `novice` badge needs all modules and the final training. The page then
  links to the trainer's NOVICE mock exam, which has the real format.

## 3. Modules

18 modules, 87 lessons, 158 practice steps, 18 learn-more pages, 98 new
concepts. (BASE: 15 modules, 77 questions.) Each module also ends with its
learn-more step, not shown.

### Techniques (120 questions)

**N1. Ohm, puissance et courant alternatif (`ohm-et-alternatif`)** — 13 questions. Resistance calculations and sine-wave values; everything numeric later leans on it.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `boite-a-outils` | `formula-tools` ← `ohms-law`, `power-formula`, `si-prefixes` | Rearranging a formula, √ and 1/x on a calculator, prefixes first; what the exam's formula sheet contains and what it lacks. |
| lesson `chute-de-tension` | `voltage-drop` ← `ohms-law` | The voltage across a resistor that carries current: normal and calculable, not a fault. |
| practice 7 | ← `voltage-drop` | |
| lesson `puissance-et-resistance` | `power-from-resistance` ← `formula-tools`, `power-formula` | P = U²/R and P = R·I², derived from U = R·I and P = U·I (neither is on the sheet); then solved for U and I. |
| lesson `puissance-maximale` | `power-rating` ← `power-from-resistance` | ¼ W, ½ W: what the rating means, and the largest U or I it allows. |
| practice 13, 77, 76 | ← `power-rating`, `power-from-resistance`, `si-prefixes` | |
| lesson `la-sinusoide` | `sine-wave-parts` ← `alternating-current`, `frequency` | Period, positive and negative alternation, amplitude, peak-to-peak. |
| practice 66 | ← `sine-wave-parts` | |
| lesson `valeur-efficace` | `rms-value`, `peak-value` ← `sine-wave-parts`, `power` | Same heat as DC; peak = √2 × RMS; why a DC range reads 0 on AC. |
| practice 64 | ← `rms-value`, `peak-value`, `formula-tools` | |
| practice 393 | ← `rms-value`, `ac-dc-setting` | |
| lesson `antenne-fictive` | `dummy-load` ← `power-from-resistance`, `rms-value`, `impedance` | A 50 Ω resistor in place of the antenna: test without radiating. |
| practice 407, 408 | ← `dummy-load` | |
| practice 72, 74, 73, 75 | ← `dummy-load`, `rms-value`, `power-from-resistance` | |

**N2. Circuits de résistances (`circuits-de-resistances`)** — 13 questions. Series, parallel, nodes, colour code.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `resistances-en-serie` | `series-resistors` ← `series-connection`, `voltage-drop` | One current; voltages shared in proportion; values add. |
| practice 12, 11, 21, 22 | ← `series-resistors`, `si-prefixes` | |
| lesson `resistance-chutrice` | `dropper-resistor` ← `series-resistors`, `power-formula` | Dropping a supply voltage for a lamp: find I, then the surplus U, then R. |
| practice 32 | ← `dropper-resistor` | |
| lesson `loi-des-noeuds` | `current-law` ← `current` | What flows in flows out. |
| practice 31, 14 | ← `current-law`, `si-prefixes` | |
| lesson `resistances-en-parallele` | `parallel-resistors` ← `parallel-connection`, `current-law`, `formula-tools` | One voltage; most current through the smallest; 1/R adds; result below the smallest. |
| practice 20, 23 | ← `parallel-resistors`, `si-prefixes` | |
| lesson `code-des-couleurs` | `resistor-colour-code` ← `resistance`, `si-prefixes` | Two digits, a multiplier, a tolerance. The table is on the exam sheet. |
| practice 27, 26, 28, 29 | ← `resistor-colour-code` | |

**N3. Matériaux et accus (`materiaux-et-accus`)** — 6 questions. What a wire, a semiconductor and an accumulator are made to do.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `section-et-resistivite` | `resistivity` ← `wire-resistance` | Resistance belongs to the wire, resistivity to the metal; copper vs aluminium. |
| practice 10, 24 | ← `resistivity`, `wire-resistance` | |
| lesson `semi-conducteurs` | `semiconductor` ← `conductor`, `insulator` | Silicon, germanium, selenium: between the two. |
| practice 9, 8 | ← `semiconductor` | |
| lesson `capacite-d-un-accu` | `amp-hour` ← `battery`, `series-connection`, `parallel-connection` | Ah; series adds volts, parallel adds Ah; 1.2 V vs 1.5 V cells. |
| practice 109, 110 | ← `amp-hour`, `battery` | |

**N4. Condensateurs et bobines (`condensateurs-et-bobines`)** — 12 questions. The two components every filter and tuned circuit is built from.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `condensateur` | `capacitor`, `capacitance` ← `charge`, `voltage`, `insulator` | Two plates and a dielectric; farad; the dielectric sets the value. |
| practice 30, 113 | ← `capacitance`, `capacitor` | |
| lesson `condensateurs-polarises` | `polarised-capacitor` ← `capacitor` | Electrolytic and tantalum: + and − matter. |
| practice 115 | ← `polarised-capacitor` | |
| lesson `associer-des-condensateurs` | `capacitor-networks` ← `capacitor`, `series-resistors`, `parallel-resistors` | The opposite of resistors: parallel adds C; series shares the voltage. |
| practice 19, 114, 18 | ← `capacitor-networks`, `si-prefixes` | |
| lesson `bobine` | `inductor`, `inductance` ← `current`, `magnetic-field` | A winding makes a magnetic field; henry; the core sets the value. |
| practice 120, 121 | ← `inductance`, `inductor` | |
| lesson `associer-des-bobines` | `inductor-networks` ← `inductor`, `series-resistors`, `parallel-resistors` | Like resistors, as long as the coils do not couple. |
| practice 122, 123, 119 | ← `inductor-networks`, `si-prefixes` | |
| lesson `boucle-bifilaire` | `bifilar-winding` ← `inductor`, `magnetic-field` | Go and return side by side: the fields cancel. |
| practice 52 | ← `bifilar-winding` | |

**N5. Diodes, transistors et filtres (`composants`)** — 9 questions. What each component is for (the exam gives the same four sentences four times).

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `transformateur` | `transformer` ← `inductor`, `alternating-current`, `voltage` | Changes AC voltage, passes signals, isolates from the mains. |
| practice 126 | ← `transformer` | |
| lesson `diode` | `diode`, `rectification` ← `semiconductor`, `alternating-current`, `direct-current` | A one-way valve: AC to DC. |
| practice 138 | ← `diode`, `rectification` | |
| lesson `led-et-zener` | `led`, `zener` ← `diode` | Forward and lit; reverse and steady. |
| practice 139, 140 | ← `led`, `zener` | |
| lesson `associer-des-diodes` | `diode-networks` ← `diode`, `series-connection`, `parallel-connection` | Series for voltage, parallel for current. |
| practice 142, 141 | ← `diode-networks` | |
| lesson `transistor` | `transistor`, `oscillator` ← `semiconductor`, `current` | A small current controls a large one: amplifier, oscillator. |
| practice 137 | ← `transistor`, `oscillator` | |
| lesson `filtre` | `filter`, `filter-types` ← `capacitor`, `inductor`, `frequency` | Low-pass, high-pass, band-pass: lets some frequencies through. |
| practice 136 | ← `filter` | |
| lesson `filtre-en-pi` | `pi-filter`, `t-filter` ← `filter-types` | Recognise Π and T by the shape of the drawing. |
| practice 293 | ← `pi-filter` | |

**N6. Signaux et harmoniques (`signaux`)** — 9 questions. Wavelength arithmetic, audio range, harmonics.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `calculer-lambda` | `wavelength-calculation` ← `wavelength-frequency-relation`, `formula-tools` | λ = 300/f and f = 300/λ with awkward numbers, kHz and cm; an order-of-magnitude check. |
| practice 59, 60, 61, 63 | ← `wavelength-calculation` | |
| lesson `champs-croises` | `crossed-fields` ← `electric-field`, `magnetic-field` | E and H at right angles, both across the direction of travel. |
| practice 57 | ← `crossed-fields` | |
| lesson `bf-et-hf` | `audio-range` ← `frequency` | 20 Hz to 20 kHz; BF against HF. |
| practice 62 | ← `audio-range` | |
| lesson `harmoniques` | `harmonics` ← `frequency`, `sine-wave-parts` | Whole multiples; the square wave as a fundamental plus odd harmonics. |
| practice 79, 78 | ← `harmonics` | |
| lesson `distorsion` | `distortion-factor` ← `harmonics`, `audio-range` | Harmonics that were not in the original sound. |
| practice 80 | ← `distortion-factor` | |

**N7. La modulation en chiffres (`modulation-en-chiffres`)** — 13 questions. Bandwidths, emission classes, oscilloscope pictures, drift.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `enveloppe-am` | `am-envelope` ← `amplitude-modulation`, `audio-range`, `sideband` | The envelope copies the audio; two sidebands. |
| practice 82, 91, 94 | ← `am-envelope`, `sideband` | |
| lesson `classes-d-emission` | `emission-classes`, `cw` ← `amplitude-modulation`, `frequency-modulation`, `single-sideband` | A1A, A3E, J3E, F3E; CW introduced as the carrier switched on and off. |
| lesson `taux-de-modulation` | `modulation-index` ← `am-envelope`, `emission-classes` | From 0 to 1, read off the envelope. |
| practice 95 | ← `modulation-index` | |
| lesson `deux-tons-en-ssb` | `two-tone-ssb` ← `single-sideband`, `emission-classes`, `modulation-index` | Two tones in SSB look almost like AM at 100 %: how to tell them apart. |
| practice 96 | ← `two-tone-ssb` | |
| lesson `largeur-de-bande-am-ssb` | `am-ssb-bandwidth` ← `bandwidth`, `sideband`, `audio-range`, `emission-classes` | AM = 2 × fmax; SSB = fmax − fmin. |
| practice 84, 297, 85, 296 | ← `am-ssb-bandwidth` | |
| practice 86 | ← `fm-bandwidth`, `am-ssb-bandwidth` | |
| practice 299 | ← `am-ssb-bandwidth`, `cw` | |
| lesson `derive-de-frequence` | `frequency-drift` ← `frequency-modulation`, `single-sideband`, `emission-classes` | In SSB the voice shifts with the drift; in FM a small drift goes unheard. |
| practice 304, 313 | ← `frequency-drift` | |

**N8. Dimensionner une antenne (`dimensionner-une-antenne`)** — 9 questions. Shapes and lengths.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `quart-d-onde` | `quarter-wave-antenna` ← `half-wave-dipole`, `polarization` | Half a dipole over a ground plane: λ/4, vertical. |
| practice 316, 330, 319 | ← `quarter-wave-antenna` | |
| lesson `facteur-de-raccourcissement` | `shortening-factor` ← `quarter-wave-antenna`, `wavelength-calculation` | λ, divided by 2 or 4, times the factor. |
| practice 322, 323 | ← `shortening-factor` | |
| lesson `yagi` | `yagi-antenna` ← `directional-antenna`, `half-wave-dipole`, `polarization` | Reflector longer, directors shorter; polarisation follows the mounting. |
| practice 318, 317 | ← `yagi-antenna` | |
| lesson `angle-d-ouverture` | `beamwidth` ← `antenna-gain`, `decibel`, `yagi-antenna` | Between the two −3 dB directions. |
| practice 348 | ← `beamwidth` | |
| lesson `resonance-sur-harmoniques` | `harmonic-resonance` ← `half-wave-dipole`, `harmonics`, `resonant-circuit` | An end-fed half-wave also resonates on 2f, 3f… |
| practice 333 | ← `harmonic-resonance` | |

**N9. Puissance rayonnée et adaptation (`puissance-et-adaptation`)** — 9 questions. References for radiated power, feeder, matching.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `erp-et-eirp` | `erp-eirp` ← `effective-radiated-power`, `antenna-gain`, `half-wave-dipole` | Dipole or isotropic reference: same station, EIRP is the larger number. |
| practice 326, 327, 324, 325 | ← `erp-eirp` | |
| lesson `ligne-bifilaire` | `twin-lead` ← `feedline`, `coaxial-cable`, `insulator` | Two parallel conductors, one insulator. |
| practice 369 | ← `twin-lead` | |
| lesson `ondes-stationnaires` | `swr` ← `impedance`, `feedline` | Mismatch sends power back; the SWR (TOS) meter shows it. |
| practice 397 | ← `swr` | |
| lesson `boite-d-accord` | `antenna-tuner` ← `swr`, `impedance` | Matches the antenna system to the transmitter; it does not tune the antenna itself. |
| practice 359 | ← `antenna-tuner` | |
| lesson `adapter-en-pi-ou-en-t` | `matching-networks` ← `antenna-tuner`, `pi-filter`, `t-filter` | The same Π and T shapes, used for matching. |
| practice 370 | ← `matching-networks` | |
| lesson `dipmetre` | `dip-meter` ← `resonant-circuit`, `capacitor`, `inductor` | Finds the frequency at which an LC circuit resonates; the exam's odd French name. |
| practice 396 | ← `dip-meter` | |

**N10. Les ondes courtes (`ondes-courtes`)** — 8 questions. What NOVICE's new bands (160 m, 80 m, 15 m) do.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `couches-e-et-f` | `ionospheric-layers` ← `ionosphere`, `skywave` | D absorbs by day, E and F send back; 1.8 to 30 MHz. |
| practice 380, 381, 373 | ← `ionospheric-layers` | |
| lesson `onze-ans` | `solar-cycle-length` ← `solar-cycle` | Eleven years from one maximum to the next. |
| practice 386 | ← `solar-cycle-length` | |
| lesson `mogel-dellinger` | `sudden-ionospheric-disturbance` ← `ionospheric-layers`, `solar-cycle` | A solar flare thickens the D layer: HF goes silent for a while. |
| practice 374 | ← `sudden-ionospheric-disturbance` | |
| lesson `onde-de-sol-et-fading` | `ground-wave`, `fading` ← `wave`, `skywave`, `ionospheric-layers` | Two paths, two phases: they add or cancel. |
| practice 384, 391 | ← `ground-wave`, `fading`, `ionospheric-layers` | |
| lesson `rayonnement-abrupt` | `nvis` ← `ionospheric-layers`, `hf-vhf-uhf` | Straight up and back down: 0 to 500 km on 3 to 10 MHz. |
| practice 409 | ← `nvis` | |

**N11. Récepteurs, filtres et brouillages (`recepteurs-et-filtres`)** — 12 questions. Which remedy goes where.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `deux-recepteurs` | `direct-conversion`, `superheterodyne` ← `oscillator`, `filter`, `audio-range` | Demodulate at the received frequency, or go through an intermediate one. |
| practice 245 | ← `direct-conversion`, `superheterodyne` | |
| lesson `preamplificateur` | `preamplifier` ← `receiver-sensitivity`, `coaxial-cable`, `transistor` | At the antenna, before the cable loses the signal. |
| practice 274 | ← `preamplifier` | |
| lesson `harmoniques-genantes` | `harmonic-interference` ← `harmonics`, `interference` | Multiply the transmit frequency and see where it lands. |
| practice 412 | ← `harmonic-interference`, `superheterodyne` | |
| lesson `filtre-a-l-emetteur` | `transmitter-filters` ← `filter-types`, `harmonic-interference` | Low-pass or band-pass at the transmitter: stop what should not leave. |
| practice 283, 424 | ← `transmitter-filters` | |
| lesson `saturation` | `receiver-overload` ← `interference`, `preamplifier`, `filter-types` | A strong nearby signal overloads a receiver, even on another frequency; high-pass before TV and FM inputs. |
| practice 416, 417, 284 | ← `receiver-overload`, `filter-types` | |
| lesson `filtre-secteur` | `mains-filter` ← `interference`, `mains-supply`, `filter-types` | Interference that comes in by the power cord or loudspeaker lead. |
| practice 420 | ← `mains-filter` | |
| lesson `choisir-le-remede` | `remedy-choice` ← `transmitter-filters`, `receiver-overload`, `mains-filter`, `interference-remedies`, `antenna-tuner` | Cause → place → remedy, in one table, including what does not help. |
| practice 418, 422 | ← `remedy-choice` | |
| lesson `television-par-cable` | `cable-tv-leakage` ← `interference`, `amateur-bands` | Sometimes you are the one receiving the interference. |
| practice 414 | ← `cable-tv-leakage` | |

**N12. Raccordement et protection (`raccordement-et-protection`)** — 7 questions. Fuse, plugs, conductors, lightning conductor.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `fusible` | `fuse` ← `electric-shock`, `current` | Cuts the circuit when the current is too high for too long. |
| practice 410 | ← `fuse` | |
| lesson `phase-neutre-terre` | `mains-conductors` ← `protective-earth`, `mains-supply` | Yellow-green to the metal case; never the neutral. |
| practice 430, 429, 431 | ← `mains-conductors` | |
| lesson `double-isolation` | `class-two` ← `mains-conductors`, `insulator` | The square in a square: a two-pin plug is enough. |
| practice 428 | ← `class-two` | |
| lesson `conducteur-de-foudre` | `lightning-conductor` ← `lightning-protection-system`, `conductor` | Minimum size in copper; other metals with the right section. |
| practice 437, 438 | ← `lightning-conductor` | |

### Réglementation (26 questions)

**R1. UIT, CEPT, IARU (`uit-cept-iaru`)** — 11 questions. Who does what, and the official definitions.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `uit-r` | `itu-r` ← `itu`, `spectrum-management` | The radio sector: fair and efficient use of the spectrum, studies, recommendations. |
| practice 478 | ← `itu-r` | |
| lesson `definitions-de-l-uit` | `amateur-service` ← `itu`, `licence` | Service (the activity) and station (the equipment); by satellite: the same aims through space stations. |
| practice 483, 485, 484, 486 | ← `amateur-service` | |
| lesson `la-cept` | `cept` ← `itu` | Europe's administrations: recommendations, decisions, reports. |
| practice 488, 487 | ← `cept` | |
| lesson `l-iaru` | `iaru` ← `itu` | The amateurs' own union: purpose, three regions, Region 1. |
| practice 482, 479, 480, 481 | ← `iaru` | |

**R2. Ce que permet chaque certificat (`le-certificat-novice`)** — 7 questions. Rights and limits, class by class.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `novice-droits-et-limites` | `novice-privileges` ← `certificate-classes`, `power-limits`, `amateur-bands` | 100 W PEP, the band list, no home-built or modified equipment. |
| practice 498, 493 | ← `novice-privileges` | |
| lesson `base-et-harec-compares` | `class-comparison` ← `novice-privileges` | 25 W; 100 then 1000 W; what HAREC adds; asking for more than 1000 W. |
| practice 494, 496, 492, 497 | ← `class-comparison` | |
| lesson `les-normes-de-la-cept` | `certificate-standards` ← `cept`, `certificate-classes` | Which CEPT text stands behind each exam. |
| practice 491 | ← `certificate-standards` | |

**R3. À l'étranger, en club, chez soi (`autorisations`)** — 8 questions. The other permissions.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `novice-a-l-etranger` | `cept-licence` ← `cept`, `base-abroad`, `certificate-standards` | T/R 61-01 and ECC/REC (05)06 are for operating abroad; prefix/callsign; the list is on cept.org. |
| practice 501, 502 | ← `cept-licence` | |
| lesson `environnement` | `environment-permit` ← `power`, `feedline`, `novice-privileges` | 50 W at the antenna input: NOVICE is the first class concerned. Three classes. |
| practice 503, 504 | ← `environment-permit` | |
| lesson `station-de-groupe-en-detail` | `group-station-rules` ← `group-licence`, `cept-licence` | Who may belong, who answers for it, how to apply, not abroad. |
| practice 506, 507, 508 | ← `group-station-rules` | |
| lesson `balises-et-relais` | `beacon-repeater` ← `iaru`, `licence` | HAREC holder, frequency coordinated through the IARU. |
| practice 509 | ← `beacon-repeater` | |

### Procédures (12 questions)

**P1. L'indicatif en détail (`indicatif-en-detail`)** — 4 questions. The whole LX callsign.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `anatomie-de-l-indicatif` | `callsign-structure` ← `callsign` | LX + digit + up to four letters; all ten digits. |
| practice 454, 455 | ← `callsign-structure` | |
| lesson `adjonctions-et-club` | `callsign-additions` ← `callsign-suffixes`, `group-licence` | /M and /P in Luxembourg, spoken and in Morse; the club's callsign at the club. |
| practice 457, 458 | ← `callsign-additions` | |

**P2. Partager les bandes (`partager-les-bandes`)** — 5 questions. Priority between services, and between amateurs.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `article-5` | `rr-article-5` ← `band-allocation` | Where the Radio Regulations allocate bands. |
| practice 463 | ← `rr-article-5` | |
| lesson `primaire-et-secondaire` | `primary-secondary` ← `band-allocation`, `interference` | Who has priority, who must give way; capitals in the table. |
| practice 475, 474 | ← `primary-secondary` | |
| lesson `bandes-primaires` | `primary-hf-bands` ← `primary-secondary`, `amateur-bands` | Five bands below 30 MHz reserved for amateurs; learn three. Two of them are open to NOVICE. |
| practice 465 | ← `primary-hf-bands` | |
| lesson `choisir-sa-frequence` | `dynamic-frequency` ← `interference`, `band-allocation` | No assigned frequency: listen first. |
| practice 473 | ← `dynamic-frequency` | |

**P3. Secret, journal, crise (`secret-journal-crise`)** — 3 questions. Duties on the air.

| Step | Introduces ← requires | Teaches |
|---|---|---|
| lesson `secret-des-telecommunications` | `secrecy` ← `amateur-to-amateur`, `prohibitions` | Heard by accident: do not repeat, use, or even mention. |
| practice 470 | ← `secrecy` | |
| lesson `journal-de-trafic` | `logbook` ← `callsign`, `emission-classes`, `frequency-band` | When, who, where, which band and mode. |
| practice 472 | ← `logbook` | |
| lesson `pouvoirs-de-l-etat` | `emergency-powers` ← `minister`, `distress-signals` | Article 4: in a crisis the minister may ban use, for a limited time, without compensation. |
| practice 453 | ← `emergency-powers` | |

## 4. Long open answers

Four NOVICE reference answers are longer than the 500 characters the app
first accepted: 455 (617 in French), 475 (675), 492 (575) and 493 (679), as
are two BASE ones, 469 and 471. A candidate could not type the official
answer, in the course or in the trainer. The limit is now 1000
(`MAX_ANSWER_CHARS`, `app/grader.py`; issue #80).

The retry loop of `LEARN-2-3.md` §4.4 is otherwise kept. It already leaves
the learner's text in the field after a miss and lists the missing elements,
so a long answer is completed, not retyped. Lessons prepare it by chunking:
475 as one right and three rules, 455 as a table of digits, 493 as bands,
equipment, power.

Golden cases: each of the 38 needs at least its reference (`correct`), a
short paraphrase in a learner's words, one incomplete answer and one classic
mistake; `official_wordings.yaml` gets the guide's wording for the rows of
§1.3. The 26 regulation questions have theirs (`NOVICE_REGULATION` in
`tests/grading_fixtures.py`, `mise run eval-grader --set novice-regulation`;
issue #81); of the 12 procedure questions only 465 has any (issue #82).
`mise run eval-grader` must pass before release. It costs a few
cents and needs the key.

Main risk: 485 and 486 ("Station du service d'amateur") and 470 are legal
definitions where a good paraphrase may be marked incomplete. The cases
decide whether the prompt needs notes. For 485 and 486 they did: without the
guide's definitions, the grader rejected a station described by its equipment
(485, in some runs) or by its use of satellites (486). 484 needed a note too.
All of it is per question, in `official_wordings.yaml`; the general prompt is
unchanged.

## 5. Application changes

- **`app/course.py`**: `CERT` and `COURSE_DIR` become properties of a course;
  `extends`; order check seeded with the parent's concepts; coverage minus
  the parent's questions; slugs and concepts unique across both;
  `review_lessons` resolves into the parent. `Step` carries its cert, so
  links go to the right course.
- **Routes** (`app/routes/learn.py`, `app/web.py`): `/learn/{cert}/…`
  replaces the constant `COURSE_PREFIX`. BASE URLs do not change.
- **Course pages**: `/learn/base` and `/learn/novice`, each with its own
  progress, "Continue", badges and leaderboard, linked to one another. The
  landing and progress pages show each course separately; BASE percentages
  do not change.
- **Final training** (§2.3): `/learn/novice/entrainement`, its table, the
  round selection, and the pool test.
- **Awards**: `novice-technique`, `novice-reglementation`,
  `novice-procedures`, `novice`. BASE refs keep their names.
- **Formula sheet**: a link to the existing appendix page from NOVICE
  practice steps, as the exam trainer offers.
- **Figures**: practice pages must show question images (52, 66, 95, 96) and
  image *options* (293, and the symbol inside 428's option c). BASE had
  none in the course: test these first.
- **Release gate**: `COURSE_NOVICE` (`off`, `on`), default `off`, so modules
  can be merged before the course is complete.
- **German**: `COURSE_DE` applies per course; NOVICE gets its own setting,
  `COURSE_NOVICE_DE`, or BASE's `on` would demand all NOVICE German at once.
- **`scripts/course_pdf.py`**, `course_tools.py`: a `--cert` option.
- **Skill** `course-module`: paths, the NOVICE reader, a reference file on
  calculation lessons.

## 6. Phases

1. **Structure.** `extends`, the validator, `curriculum.yaml` from §3, stub
   lessons with a `Plan :` line that carries the §1.3 cases, the answer
   limit. Settle the *check* row. Review before any prose. Until phase 2 the
   application validates NOVICE at startup but does not serve it (`SERVED` in
   `app/course.py`).
2. **Application.** The rest of §5, final training included, behind
   `COURSE_NOVICE=off`. Tests: BASE
   progress and badges unchanged, cross-course "Revoir" links, coverage and
   uniqueness failures, image questions.
3. **Grading.** Cases and wordings for the 38 open questions. Independent of
   the prose, and it also improves the trainer's NOVICE exam.
4. **Pilot: N1 `ohm-et-alternatif`**, then stop for the owner's read. It sets
   the style of every calculation lesson.
5. **Techniques**, each module reviewed by someone other than its writer:
   - wave 1: N2, N3, N6, N10, N12 (they need only BASE and N1)
   - wave 2: N4, N7, N8
   - wave 3: N5
   - wave 4: N9
   - wave 5: N11, which builds on N5, N6 and N9
6. **Réglementation and Procédures**: R1, R2, R3, then P1, P2, P3. These need
   little of the technical part (P3's log book uses N7's emission classes).
7. **Release in French** (`COURSE_NOVICE=on`), after a full walk-through.
8. **German**: audit of the 158 questions first, as `LEARN-DE.md` §3 did,
   then translation by module.

Releasing part by part is possible: phase 6 can go before phase 5 if
regulation is wanted first, moving only P3 after N7.

## 7. Decisions

Decided 2027-01-01 by the project owner:

- NOVICE is a second course extending BASE (§2.1).
- The formula sheet and a calculator are allowed in the exam. Lessons
  therefore practise finding a formula on the sheet and typing it correctly;
  only P = U²/R and P = R·I² are learned (or derived) by heart.
- The reader is 12–14, a year older than BASE's. Same voice as BASE; √ and
  1/x are explained as calculator keys, and rearranging a formula is shown
  step by step, not assumed.
- German waits until the French course is released (phase 8).

- Each course has its own page, linked to the other (§2.2).
- The final training covers every question of the NOVICE exam, BASE's
  included (§2.3).

## 8. Out of scope

HAREC (the same `extends` would serve it: `extends: novice`); generated
variants of calculation questions, useful for drill but a feature of its own;
Morse.
