<!-- Rendered by method/docs.py from passes-2-8.md.in. Do not edit; edit the template. -->
# The GitLab passes in play: `c08a472` against `main`

What the AI did in the harness before and after the third to eighth passes (`bf17674`, `d5fa0d1`),
for the agenda planner, the city governors, the military operations and turn time. The reading that
led here is `codemap/guides/passes-2-8-review.md`, section seven; the hypothesis is H10 and the
predictions P18 and P19 (`method/mission/register.json`).

## Setup

- Two harness DLLs (`toolchain/harness/build_dll.sh`): `c08a472` (before the second pass) and
  `ede81881b7de` (`main`), each with the XML of its own commit. On `main` that switches the passes on
  (`AI_CUNNING_FLAGS` and `AI_ECONOMY_FLAGS` as committed).
- The mod's Mediterranean scenario, Standard WorldBuilder map, from turn zero, all seats AI, Noble,
  Marathon (`med-standard.scn`, the same as P17).
- Seeds from `ledger.py seeds` for P18 and for P19: 20 runs of `c08a472` and
  20 of `main`, pooled below. Four runs at a time, the two commits of each seed side by side.
- The telemetry reads each AI player's agenda, financial trouble, its team's war plans, its active
  operations and its cities per governor type on every turn (`plans`, `ops`, `gov`, added for this).

## Description

**Completion.** 20 runs of `c08a472` and 20 of `main` reached their result line.

**Turn time.** Median seconds per run: `c08a472` 120.5, `main` 110.1.
P18, on its own runs: rank Welch test p 0.0041, A 0.86 (the probability that a run of
`c08a472` takes longer than one of `main`).

**War plans, financial trouble and operations,** per thousand player-turns
(70214 player-turns of `c08a472`, 70186 of `main`):

| measure | c08a472 | main |
|---|---|---|
| player-turns under a war plan | 303.7 | 533.3 |
| player-turns in financial trouble | 19.8 | 11.0 |
| active operations, summed over player-turns | 104.4 | 83.4 |

*per mille; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 1 to 350, Marathon; rows counted: 140400; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of player-turns (operations: per thousand player-turns). Every value counted (3).*

**Agenda,** per thousand player-turns:

| agenda | c08a472 | main |
|---|---|---|
| Survive | 43.1 | 106.3 |
| Recover | 3.1 | 2.4 |
| Expand land | 614.8 | 664.1 |
| Expand maritime | 180.0 | 58.1 |
| Consolidate | 40.1 | 25.9 |
| Power spike | 0.0 | 0.0 |
| Conquest | 89.1 | 127.6 |
| Science | 29.6 | 15.4 |
| Culture | 0.0 | 0.0 |

*per mille; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 1 to 350, Marathon; rows counted: 140000; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of player-turns with an agenda. Every value counted (9).*

**Governors,** per thousand city-turns with a governor:

| governor | c08a472 | main |
|---|---|---|
| Steward | 197.4 | 200.3 |
| Agriculturalist | 132.1 | 126.5 |
| Harbourmaster | 110.6 | 86.8 |
| Merchant | 43.8 | 47.5 |
| Industrialist | 324.8 | 315.9 |
| Scholar | 133.7 | 172.2 |
| Curator | 30.8 | 21.5 |
| Castellan | 3.2 | 9.2 |
| Colonial | 23.6 | 20.1 |

*per mille; who: every AI city with a governor; turn: turns 1 to 350, Marathon; rows counted: 439722; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of city-turns with a governor. Every value counted (9).*

## Outcomes of every game

No game had a winner at its last turn: 20 of `c08a472`'s games and 20 of `main`'s
end with none (the last turn is early in a Marathon game). All ten civilizations still hold a city in 19
games of `c08a472` and 19 of `main`. The outcome of a game here is therefore the state of its
civilizations at that turn. Each row below is one seed, played once under each commit from the same start.

**Cities.** On the same seed, `main` ends with fewer cities in 20 games and more in
0 (median 97.5 against 70.0):

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 106 | 85 |
| s1169990382 P18 | 97 | 71 |
| s1193677748 P18 | 104 | 76 |
| s1271051838 P19 | 97 | 70 |
| s132942555 P19 | 106 | 70 |
| s1734786699 P18 | 105 | 74 |
| s1906170794 P19 | 98 | 65 |
| s329039567 P18 | 95 | 69 |
| s337839419 P18 | 105 | 68 |
| s400171849 P19 | 95 | 75 |
| s411461467 P19 | 94 | 74 |
| s444753391 P19 | 86 | 72 |
| s552175416 P19 | 106 | 66 |
| s553719366 P19 | 106 | 74 |
| s602330348 P18 | 107 | 62 |
| s696162495 P18 | 102 | 67 |
| s795833243 P19 | 85 | 65 |
| s901500501 P18 | 94 | 70 |
| s938352262 P18 | 96 | 74 |
| s949787639 P19 | 88 | 60 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities. Every value counted (20).*

**Cities founded** over the game: fewer on `main` in 20 games, more in 0:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 107 | 86 |
| s1169990382 P18 | 99 | 72 |
| s1193677748 P18 | 105 | 76 |
| s1271051838 P19 | 100 | 73 |
| s132942555 P19 | 106 | 70 |
| s1734786699 P18 | 105 | 74 |
| s1906170794 P19 | 100 | 65 |
| s329039567 P18 | 98 | 69 |
| s337839419 P18 | 111 | 68 |
| s400171849 P19 | 96 | 75 |
| s411461467 P19 | 97 | 76 |
| s444753391 P19 | 87 | 73 |
| s552175416 P19 | 107 | 69 |
| s553719366 P19 | 106 | 76 |
| s602330348 P18 | 114 | 63 |
| s696162495 P18 | 107 | 67 |
| s795833243 P19 | 87 | 69 |
| s901500501 P18 | 95 | 72 |
| s938352262 P18 | 103 | 75 |
| s949787639 P19 | 90 | 62 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities founded. Every value counted (20).*

**Population:** lower on `main` in 20 games, higher in 0:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 614 | 472 |
| s1169990382 P18 | 639 | 458 |
| s1193677748 P18 | 619 | 473 |
| s1271051838 P19 | 612 | 445 |
| s132942555 P19 | 664 | 455 |
| s1734786699 P18 | 615 | 428 |
| s1906170794 P19 | 640 | 404 |
| s329039567 P18 | 553 | 462 |
| s337839419 P18 | 584 | 437 |
| s400171849 P19 | 586 | 473 |
| s411461467 P19 | 599 | 444 |
| s444753391 P19 | 544 | 481 |
| s552175416 P19 | 592 | 433 |
| s553719366 P19 | 646 | 449 |
| s602330348 P18 | 636 | 430 |
| s696162495 P18 | 581 | 484 |
| s795833243 P19 | 487 | 393 |
| s901500501 P18 | 572 | 446 |
| s938352262 P18 | 615 | 461 |
| s949787639 P19 | 551 | 379 |

*citizens; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: population. Every value counted (20).*

**Land:** smaller on `main` in 20 games, larger in 0:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 960 | 825 |
| s1169990382 P18 | 968 | 752 |
| s1193677748 P18 | 1015 | 765 |
| s1271051838 P19 | 968 | 740 |
| s132942555 P19 | 1044 | 770 |
| s1734786699 P18 | 984 | 798 |
| s1906170794 P19 | 982 | 688 |
| s329039567 P18 | 930 | 731 |
| s337839419 P18 | 1011 | 732 |
| s400171849 P19 | 943 | 752 |
| s411461467 P19 | 902 | 771 |
| s444753391 P19 | 857 | 762 |
| s552175416 P19 | 1003 | 734 |
| s553719366 P19 | 991 | 740 |
| s602330348 P18 | 1028 | 693 |
| s696162495 P18 | 953 | 784 |
| s795833243 P19 | 845 | 698 |
| s901500501 P18 | 915 | 733 |
| s938352262 P18 | 918 | 771 |
| s949787639 P19 | 919 | 662 |

*distinct plots; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: land plots. Every value counted (20).*

**Score,** summed over the civilizations: lower on `main` in 20 games, higher in 0:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 4851 | 4040 |
| s1169990382 P18 | 5082 | 3880 |
| s1193677748 P18 | 4991 | 3929 |
| s1271051838 P19 | 4903 | 3729 |
| s132942555 P19 | 5286 | 3839 |
| s1734786699 P18 | 4905 | 3636 |
| s1906170794 P19 | 5148 | 3426 |
| s329039567 P18 | 4512 | 3854 |
| s337839419 P18 | 4730 | 3662 |
| s400171849 P19 | 4828 | 3902 |
| s411461467 P19 | 4798 | 3808 |
| s444753391 P19 | 4480 | 4032 |
| s552175416 P19 | 4754 | 3642 |
| s553719366 P19 | 5105 | 3797 |
| s602330348 P18 | 5084 | 3622 |
| s696162495 P18 | 4712 | 3964 |
| s795833243 P19 | 3989 | 3401 |
| s901500501 P18 | 4612 | 3745 |
| s938352262 P18 | 4963 | 3866 |
| s949787639 P19 | 4548 | 3167 |

*game score; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: score. Every value counted (20).*

**Techs known,** summed: fewer on `main` in 16 games, more in 3:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 215 | 231 |
| s1169990382 P18 | 237 | 230 |
| s1193677748 P18 | 212 | 212 |
| s1271051838 P19 | 220 | 204 |
| s132942555 P19 | 212 | 201 |
| s1734786699 P18 | 217 | 199 |
| s1906170794 P19 | 233 | 189 |
| s329039567 P18 | 216 | 207 |
| s337839419 P18 | 221 | 200 |
| s400171849 P19 | 234 | 209 |
| s411461467 P19 | 241 | 216 |
| s444753391 P19 | 220 | 224 |
| s552175416 P19 | 203 | 200 |
| s553719366 P19 | 217 | 227 |
| s602330348 P18 | 219 | 204 |
| s696162495 P18 | 227 | 202 |
| s795833243 P19 | 213 | 202 |
| s901500501 P18 | 212 | 204 |
| s938352262 P18 | 294 | 215 |
| s949787639 P19 | 237 | 173 |

*techs; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: techs known. Every value counted (20).*

**War declarations:** fewer on `main` in 11 games, more in 3:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 5 | 4 |
| s1169990382 P18 | 3 | 6 |
| s1193677748 P18 | 3 | 5 |
| s1271051838 P19 | 3 | 3 |
| s132942555 P19 | 5 | 1 |
| s1734786699 P18 | 2 | 2 |
| s1906170794 P19 | 4 | 3 |
| s329039567 P18 | 3 | 3 |
| s337839419 P18 | 7 | 6 |
| s400171849 P19 | 8 | 4 |
| s411461467 P19 | 6 | 3 |
| s444753391 P19 | 3 | 5 |
| s552175416 P19 | 5 | 4 |
| s553719366 P19 | 4 | 4 |
| s602330348 P18 | 2 | 2 |
| s696162495 P18 | 6 | 3 |
| s795833243 P19 | 4 | 4 |
| s901500501 P18 | 5 | 4 |
| s938352262 P18 | 10 | 4 |
| s949787639 P19 | 7 | 6 |

*war declarations; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: war declarations. Every value counted (20).*

**Cities captured:** fewer on `main` in 10 games, more in 4:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 9 | 3 |
| s1169990382 P18 | 6 | 3 |
| s1193677748 P18 | 5 | 5 |
| s1271051838 P19 | 4 | 4 |
| s132942555 P19 | 3 | 1 |
| s1734786699 P18 | 3 | 2 |
| s1906170794 P19 | 4 | 4 |
| s329039567 P18 | 3 | 3 |
| s337839419 P18 | 7 | 3 |
| s400171849 P19 | 1 | 4 |
| s411461467 P19 | 8 | 3 |
| s444753391 P19 | 3 | 3 |
| s552175416 P19 | 0 | 2 |
| s553719366 P19 | 8 | 0 |
| s602330348 P18 | 0 | 0 |
| s696162495 P18 | 0 | 1 |
| s795833243 P19 | 4 | 1 |
| s901500501 P18 | 11 | 1 |
| s938352262 P18 | 14 | 3 |
| s949787639 P19 | 1 | 6 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities captured. Every value counted (20).*

**Cities razed:** fewer on `main` in 10 games, more in 4:

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | 1 | 1 |
| s1169990382 P18 | 2 | 1 |
| s1193677748 P18 | 1 | 0 |
| s1271051838 P19 | 3 | 3 |
| s132942555 P19 | 0 | 0 |
| s1734786699 P18 | 0 | 0 |
| s1906170794 P19 | 2 | 0 |
| s329039567 P18 | 3 | 0 |
| s337839419 P18 | 6 | 0 |
| s400171849 P19 | 1 | 0 |
| s411461467 P19 | 3 | 2 |
| s444753391 P19 | 1 | 1 |
| s552175416 P19 | 1 | 3 |
| s553719366 P19 | 0 | 2 |
| s602330348 P18 | 7 | 1 |
| s696162495 P18 | 5 | 0 |
| s795833243 P19 | 2 | 4 |
| s901500501 P18 | 1 | 2 |
| s938352262 P18 | 7 | 1 |
| s949787639 P19 | 2 | 2 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities razed. Every value counted (20).*

**The civilization with the highest score:**

| game (seed, prediction) | c08a472 | main |
|---|---|---|
| s1089266792 P18 | Rome | Greece |
| s1169990382 P18 | Rome | Greece |
| s1193677748 P18 | Spain | Rome |
| s1271051838 P19 | Greece | Rome |
| s132942555 P19 | Greece | Greece |
| s1734786699 P18 | Greece | Greece |
| s1906170794 P19 | Spain | Spain |
| s329039567 P18 | Spain | Rome |
| s337839419 P18 | Rome | Greece |
| s400171849 P19 | Greece | Greece |
| s411461467 P19 | Greece | Greece |
| s444753391 P19 | Hittites | Rome |
| s552175416 P19 | Rome | Greece |
| s553719366 P19 | Rome | Rome |
| s602330348 P18 | Rome | Rome |
| s696162495 P18 | Persia | Greece |
| s795833243 P19 | Egypt | Greece |
| s901500501 P18 | Persia | Greece |
| s938352262 P18 | Rome | Greece |
| s949787639 P19 | Greece | Persia |

*category; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: the civilization with the highest score at the last turn. Every value counted (20).*

**Per civilization,** the same civilization on the same seed under both commits:

| civilization | c08a472 (median) | main (median) | games main lower | games main higher | games |
|---|---|---|---|---|---|
| Carthage | 6.0 | 6.0 | 9 | 7 | 20 |
| Celt | 8.0 | 3.5 | 16 | 3 | 20 |
| Egypt | 8 | 5 | 16 | 2 | 19 |
| England | 6.0 | 4.5 | 13 | 3 | 20 |
| Germany | 7.0 | 5.0 | 14 | 4 | 20 |
| Greece | 12.0 | 11.5 | 13 | 6 | 20 |
| Hittites | 12.0 | 5.0 | 20 | 0 | 20 |
| Persia | 12.0 | 10.0 | 14 | 5 | 20 |
| Rome | 13.0 | 10.0 | 14 | 5 | 20 |
| Spain | 13.0 | 8.0 | 19 | 0 | 20 |

*cities; who: each civilization; turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities at the last turn; the last three columns count games. Every value counted (10).*

| civilization | c08a472 (median) | main (median) | games main lower | games main higher | games |
|---|---|---|---|---|---|
| Carthage | 309.0 | 309.5 | 10 | 10 | 20 |
| Celt | 461.0 | 291.5 | 16 | 4 | 20 |
| Egypt | 476 | 331 | 17 | 2 | 19 |
| England | 308.5 | 288.5 | 15 | 5 | 20 |
| Germany | 345.5 | 295.0 | 16 | 4 | 20 |
| Greece | 649.0 | 583.5 | 14 | 6 | 20 |
| Hittites | 539.5 | 278.5 | 20 | 0 | 20 |
| Persia | 516.0 | 435.5 | 15 | 5 | 20 |
| Rome | 606.5 | 545.0 | 13 | 7 | 20 |
| Spain | 559.5 | 412.0 | 18 | 2 | 20 |

*game score; who: each civilization; turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: score at the last turn; the last three columns count games. Every value counted (10).*

| civilization | c08a472 (median) | main (median) | games main lower | games main higher | games |
|---|---|---|---|---|---|
| Carthage | 34.5 | 34.5 | 12 | 8 | 20 |
| Celt | 56.0 | 33.0 | 15 | 4 | 20 |
| Egypt | 57 | 36 | 18 | 0 | 19 |
| England | 38.0 | 34.0 | 13 | 6 | 20 |
| Germany | 41.0 | 35.0 | 14 | 4 | 20 |
| Greece | 83.5 | 72.5 | 14 | 6 | 20 |
| Hittites | 64.0 | 27.0 | 20 | 0 | 20 |
| Persia | 64.5 | 52.5 | 15 | 5 | 20 |
| Rome | 83.0 | 73.0 | 14 | 6 | 20 |
| Spain | 70.0 | 48.0 | 19 | 1 | 20 |

*citizens; who: each civilization; turn: turn 350 (400 AD), Marathon; rows counted: 40; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: population at the last turn; the last three columns count games. Every value counted (10).*

## Which switch costs the cities

The changes of passes three to eight are behind switches in the mod's XML: bits of `AI_CUNNING_FLAGS`
(staged threat, coalition, tactical) and of `AI_ECONOMY_FLAGS` (building lines, civics, governor
specialisation, technology and corporations). Each arm below is `main`'s DLL with one setting changed in
its own copy of the mod, on P18's seeds, ten games each.

| arm | what it is | cities (median) | games below c08a472 |
|---|---|---|---|
| c08a472 | the commit before pass 2, its own XML | 103.0 | 0 |
| main | GitLab main, its own XML (cunning 1023, economy 15) | 70.5 | 10 |
| both | cunning 127, economy 0: every switch of passes 3 to 8 off | 105.0 | 4 |
| cun127 | cunning 127: bits 128, 256 and 512 off | 79.0 | 10 |
| eco0 | economy 0: bits 1, 2, 4 and 8 off | 92.5 | 7 |
| cun_no128 | cunning 895: bit 128 off (staged threat) | 74.0 | 10 |
| cun_no256 | cunning 767: bit 256 off (coalition) | 77.5 | 10 |
| cun_no512 | cunning 511: bit 512 off (tactical) | 72.0 | 10 |
| eco_no1 | economy 14: bit 1 off (building lines) | 73.0 | 10 |
| eco_no2 | economy 13: bit 2 off (civics) | 97.0 | 9 |
| eco_no4 | economy 11: bit 4 off (governor specialisation) | 76.5 | 10 |
| eco_no8 | economy 7: bit 8 off (technology and corporations) | 74.0 | 10 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 120; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities at the last turn, summed over the civilizations; P18 seeds, ten games per arm. Every value counted (12).*

| arm | what it is | score (median) | games below c08a472 |
|---|---|---|---|
| c08a472 | the commit before pass 2, its own XML | 4878.0 | 0 |
| main | GitLab main, its own XML (cunning 1023, economy 15) | 3860.0 | 10 |
| both | cunning 127, economy 0: every switch of passes 3 to 8 off | 5039.0 | 4 |
| cun127 | cunning 127: bits 128, 256 and 512 off | 4218.5 | 10 |
| eco0 | economy 0: bits 1, 2, 4 and 8 off | 4399.0 | 7 |
| cun_no128 | cunning 895: bit 128 off (staged threat) | 3928.5 | 10 |
| cun_no256 | cunning 767: bit 256 off (coalition) | 4083.0 | 10 |
| cun_no512 | cunning 511: bit 512 off (tactical) | 3836.0 | 10 |
| eco_no1 | economy 14: bit 1 off (building lines) | 3714.5 | 10 |
| eco_no2 | economy 13: bit 2 off (civics) | 4359.5 | 8 |
| eco_no4 | economy 11: bit 4 off (governor specialisation) | 3930.5 | 10 |
| eco_no8 | economy 7: bit 8 off (technology and corporations) | 3834.0 | 10 |

*game score; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 120; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: score at the last turn, summed over the civilizations; P18 seeds, ten games per arm. Every value counted (12).*

| arm | what it is | population (median) | games below c08a472 |
|---|---|---|---|
| c08a472 | the commit before pass 2, its own XML | 614.5 | 0 |
| main | GitLab main, its own XML (cunning 1023, economy 15) | 459.5 | 10 |
| both | cunning 127, economy 0: every switch of passes 3 to 8 off | 624.0 | 4 |
| cun127 | cunning 127: bits 128, 256 and 512 off | 516.0 | 10 |
| eco0 | economy 0: bits 1, 2, 4 and 8 off | 541.0 | 7 |
| cun_no128 | cunning 895: bit 128 off (staged threat) | 473.0 | 10 |
| cun_no256 | cunning 767: bit 256 off (coalition) | 485.5 | 10 |
| cun_no512 | cunning 511: bit 512 off (tactical) | 462.0 | 10 |
| eco_no1 | economy 14: bit 1 off (building lines) | 449.5 | 10 |
| eco_no2 | economy 13: bit 2 off (civics) | 522.5 | 9 |
| eco_no4 | economy 11: bit 4 off (governor specialisation) | 481.5 | 10 |
| eco_no8 | economy 7: bit 8 off (technology and corporations) | 455.5 | 10 |

*citizens; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 120; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: population at the last turn, summed over the civilizations; P18 seeds, ten games per arm. Every value counted (12).*

**War plans and operations** in the same arms. The game columns compare each game with `main` on the same seed:

| arm | what it is | player-turns under a war plan (per mille) | games with fewer war-plan turns than main | active operations (per thousand player-turns) | games with more operations than main |
|---|---|---|---|---|---|
| c08a472 | the commit before pass 2, its own XML | 295.3 | 10 | 101.8 | 7 |
| main | GitLab main, its own XML (cunning 1023, economy 15) | 560.7 | 0 | 76.6 | 0 |
| both | cunning 127, economy 0: every switch of passes 3 to 8 off | 316.1 | 10 | 105.2 | 7 |
| cun127 | cunning 127: bits 128, 256 and 512 off | 334.9 | 10 | 97.7 | 7 |
| eco0 | economy 0: bits 1, 2, 4 and 8 off | 519.3 | 7 | 91.7 | 7 |
| cun_no128 | cunning 895: bit 128 off (staged threat) | 536.6 | 7 | 78.0 | 6 |
| cun_no256 | cunning 767: bit 256 off (coalition) | 322.0 | 10 | 85.9 | 5 |
| cun_no512 | cunning 511: bit 512 off (tactical) | 556.2 | 8 | 70.8 | 5 |
| eco_no1 | economy 14: bit 1 off (building lines) | 555.6 | 6 | 103.9 | 7 |
| eco_no2 | economy 13: bit 2 off (civics) | 482.5 | 8 | 97.0 | 7 |
| eco_no4 | economy 11: bit 4 off (governor specialisation) | 542.0 | 7 | 101.1 | 7 |
| eco_no8 | economy 7: bit 8 off (technology and corporations) | 544.6 | 5 | 95.3 | 8 |

*per mille; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 1 to 350, Marathon; rows counted: 120; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of player-turns over the ten games of each arm; the game columns compare each game with main on the same seed (counts of games). Every value counted (12).*

## What the civic switch of economy bit `2` changes in play

P18's seeds were played again under `c08a472`, `main`, and `main` with economy bit `2` off, saving the game at
three turns and loading each save to read every civilization's civics. 30 replays end exactly as
the original games, so these are the same games.

**Civics held,** per thousand civilizations alive:

| civic | c08a472 | main | main, economy bit 2 off |
|---|---|---|---|
| CIVIC_SLAVERY | 760.0 | 20.0 | 727.3 |
| CIVIC_PEASANTRY | 240.0 | 980.0 | 272.7 |
| CIVIC_COASTAL | 400.0 | 690.0 | 393.9 |
| CIVIC_PASTORAL | 430.0 | 170.0 | 393.9 |
| CIVIC_AGRICULTURAL | 170.0 | 130.0 | 212.1 |

*per mille; who: every civilization alive; turn: turn 250, Marathon; rows counted: 299; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of civilizations holding the civic (save-mode state dump of the snapshot). Every value counted (5).*

| civic | c08a472 | main | main, economy bit 2 off |
|---|---|---|---|
| CIVIC_SLAVERY | 703.0 | 20.0 | 686.9 |
| CIVIC_PEASANTRY | 247.5 | 980.0 | 252.5 |
| CIVIC_COASTAL | 376.2 | 720.0 | 393.9 |
| CIVIC_PASTORAL | 524.8 | 240.0 | 454.5 |
| CIVIC_AGRICULTURAL | 89.1 | 10.0 | 151.5 |

*per mille; who: every civilization alive; turn: turn 349, Marathon; rows counted: 300; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of civilizations holding the civic (save-mode state dump of the snapshot). Every value counted (5).*

The civics counted, as their XML records set them:

| CivicInfo | Fields set (records.json) |
|---|---|
| CIVIC_AGRICULTURAL | `CivicOptionType` CIVICOPTION_ECONOMY; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_FARM","ImprovementYields":[0,0,1]},{"ImprovementType":"IMPROVEMENT_OLIVE_FARM","ImprovementYields":[0,0,1]},{"ImprovementType":"IMPROVEMENT_WINERY","ImprovementYields":[0,0,1]},{"ImprovementType":"IMPROVEMENT_APPLE_FARM","ImprovementYields":[0,0,1]}]; `TechPrereq` TECH_AGRICULTURE; `TradeYieldModifiers` [0,0,-30]; `Upkeep` UPKEEP_LOW; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0.5; `iAnarchyLength` 1; `iGreatPeopleRateModifier` -25; `iRevEnvironmentalProtection` -5; `iRevIdxDistanceModifier` 30; `iRevIdxLocal` 1; `iRevIdxSwitchTo` 20 |
| CIVIC_COASTAL | `CivicOptionType` CIVICOPTION_ECONOMY; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_FISHING_BOATS","ImprovementYields":[0,1,1]}]; `TechPrereq` TECH_FISHING; `TradeYieldModifiers` [0,0,-30]; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0; `iAnarchyLength` 1; `iRevEnvironmentalProtection` -2; `iRevIdxSwitchTo` 20 |
| CIVIC_PASTORAL | `CivicOptionType` CIVICOPTION_ECONOMY; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_PASTURE","ImprovementYields":[1,0,1]}]; `TechPrereq` TECH_ANIMAL_HUSBANDRY; `TradeYieldModifiers` [0,0,-30]; `Upkeep` UPKEEP_LOW; `bNoCorporations` True; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0; `iAnarchyLength` 1; `iRevEnvironmentalProtection` 5; `iRevIdxDistanceModifier` 50; `iRevIdxLocal` -3; `iRevIdxNational` 3; `iRevIdxSwitchTo` 20 |
| CIVIC_PEASANTRY | `BuildingHappinessChanges` [{"BuildingType":"BUILDINGCLASS_MANOR","iHappinessChange":3}]; `CivicOptionType` CIVICOPTION_EMPLOYMENT; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_COTTAGE","ImprovementYields":[1,1,-1]},{"ImprovementType":"IMPROVEMENT_HAMLET","ImprovementYields":[2,2,-1]},{"ImprovementType":"IMPROVEMENT_VILLAGE","ImprovementYields":[2,3,-2]},{"ImprovementType":"IMPROVEMENT_TOWN","ImprovementYields":[2,4,-2]}]; `TechPrereq` TECH_AGRICULTURE; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0.5; `iAnarchyLength` 1; `iImprovementUpgradeRateModifier` 50; `iRevIdxDistanceModifier` 30; `iRevIdxLocal` -3; `iRevIdxSwitchTo` 20 |
| CIVIC_SLAVERY | `CivicOptionType` CIVICOPTION_EMPLOYMENT; `CommerceModifiers` [25,0,0]; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_FARM","ImprovementYields":[1,0,0]},{"ImprovementType":"IMPROVEMENT_OLIVE_FARM","ImprovementYields":[1,0,1]},{"ImprovementType":"IMPROVEMENT_WINERY","ImprovementYields":[1,0,1]},{"ImprovementType":"IMPROVEMENT_APPLE_FARM","ImprovementYields":[1,0,1]},{"ImprovementType":"IMPROVEMENT_PLANTATION","ImprovementYields":[0,0,2]},{"ImprovementType":"IMPROVEMENT_LATIFUNDIUM1","ImprovementYields":[2,1,1]},{"ImprovementType":"IMPROVEMENT_LATIFUNDIUM2","ImprovementYields":[1,1,0]},{"ImprovementType":"IMPROVEMENT_LATIFUNDIUM3","ImprovementYields":[0,1,0]},{"ImprovementType":"IMPROVEMENT_MINE","ImprovementYields":[0,1,0]}]; `TechPrereq` TECH_SLAVERY; `Upkeep` UPKEEP_HIGH; `YieldModifiers` [0,10,0]; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 1; `iAnarchyLength` 1; `iDistanceMaintenanceModifier` 25; `iRevIdxDistanceModifier` 30; `iRevIdxLocal` 3; `iRevIdxNational` 3; `iRevIdxSwitchTo` 20; `iRevLaborFreedom` -5; `iWarWearinessModifier` 50 |

*Yield arrays are food, production, commerce; commerce arrays gold, research, culture, espionage.*

| CivicInfo | Fields set (records.json) |
|---|---|
| CIVIC_AGRICULTURAL | `CivicOptionType` CIVICOPTION_ECONOMY; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_FARM","ImprovementYields":[0,0,1]},{"ImprovementType":"IMPROVEMENT_OLIVE_FARM","ImprovementYields":[0,0,1]},{"ImprovementType":"IMPROVEMENT_WINERY","ImprovementYields":[0,0,1]},{"ImprovementType":"IMPROVEMENT_APPLE_FARM","ImprovementYields":[0,0,1]}]; `TechPrereq` TECH_AGRICULTURE; `TradeYieldModifiers` [0,0,-30]; `Upkeep` UPKEEP_LOW; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0.5; `iAnarchyLength` 1; `iGreatPeopleRateModifier` -25; `iRevEnvironmentalProtection` -5; `iRevIdxDistanceModifier` 30; `iRevIdxLocal` 1; `iRevIdxSwitchTo` 20 |
| CIVIC_COASTAL | `CivicOptionType` CIVICOPTION_ECONOMY; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_FISHING_BOATS","ImprovementYields":[0,1,1]}]; `TechPrereq` TECH_FISHING; `TradeYieldModifiers` [0,0,-30]; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0; `iAnarchyLength` 1; `iRevEnvironmentalProtection` -2; `iRevIdxSwitchTo` 20 |
| CIVIC_PASTORAL | `CivicOptionType` CIVICOPTION_ECONOMY; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_PASTURE","ImprovementYields":[1,0,1]}]; `TechPrereq` TECH_ANIMAL_HUSBANDRY; `TradeYieldModifiers` [0,0,-30]; `Upkeep` UPKEEP_LOW; `bNoCorporations` True; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0; `iAnarchyLength` 1; `iRevEnvironmentalProtection` 5; `iRevIdxDistanceModifier` 50; `iRevIdxLocal` -3; `iRevIdxNational` 3; `iRevIdxSwitchTo` 20 |
| CIVIC_PEASANTRY | `BuildingHappinessChanges` [{"BuildingType":"BUILDINGCLASS_MANOR","iHappinessChange":3}]; `CivicOptionType` CIVICOPTION_EMPLOYMENT; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_COTTAGE","ImprovementYields":[1,1,-1]},{"ImprovementType":"IMPROVEMENT_HAMLET","ImprovementYields":[2,2,-1]},{"ImprovementType":"IMPROVEMENT_VILLAGE","ImprovementYields":[2,3,-2]},{"ImprovementType":"IMPROVEMENT_TOWN","ImprovementYields":[2,4,-2]}]; `TechPrereq` TECH_AGRICULTURE; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 0.5; `iAnarchyLength` 1; `iImprovementUpgradeRateModifier` 50; `iRevIdxDistanceModifier` 30; `iRevIdxLocal` -3; `iRevIdxSwitchTo` 20 |
| CIVIC_SLAVERY | `CivicOptionType` CIVICOPTION_EMPLOYMENT; `CommerceModifiers` [25,0,0]; `ImprovementYieldChanges` [{"ImprovementType":"IMPROVEMENT_FARM","ImprovementYields":[1,0,0]},{"ImprovementType":"IMPROVEMENT_OLIVE_FARM","ImprovementYields":[1,0,1]},{"ImprovementType":"IMPROVEMENT_WINERY","ImprovementYields":[1,0,1]},{"ImprovementType":"IMPROVEMENT_APPLE_FARM","ImprovementYields":[1,0,1]},{"ImprovementType":"IMPROVEMENT_PLANTATION","ImprovementYields":[0,0,2]},{"ImprovementType":"IMPROVEMENT_LATIFUNDIUM1","ImprovementYields":[2,1,1]},{"ImprovementType":"IMPROVEMENT_LATIFUNDIUM2","ImprovementYields":[1,1,0]},{"ImprovementType":"IMPROVEMENT_LATIFUNDIUM3","ImprovementYields":[0,1,0]},{"ImprovementType":"IMPROVEMENT_MINE","ImprovementYields":[0,1,0]}]; `TechPrereq` TECH_SLAVERY; `Upkeep` UPKEEP_HIGH; `YieldModifiers` [0,10,0]; `fRevIdxBadReligionMod` 0; `fRevIdxGoodReligionMod` 0; `fRevIdxNationalityMod` 0; `fRevViolentMod` 1; `iAnarchyLength` 1; `iDistanceMaintenanceModifier` 25; `iRevIdxDistanceModifier` 30; `iRevIdxLocal` 3; `iRevIdxNational` 3; `iRevIdxSwitchTo` 20; `iRevLaborFreedom` -5; `iWarWearinessModifier` 50 |

*Yield arrays are food, production, commerce; commerce arrays gold, research, culture, espionage.*

**Economy,** summed over the civilizations, median over the games:

| turn | c08a472 | main | main, economy bit 2 off |
|---|---|---|---|
| turn 200 | 37.0 | 30.0 | 34.0 |
| turn 250 | 234.5 | 156.0 | 162.5 |
| turn 300 | 666.0 | 386.5 | 567.5 |
| turn 349 | 1203.0 | 832.0 | 1146.5 |

*yield per turn; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 200, 250, 300, 349; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: gold per turn summed over the civilizations, median over the games. Every value counted (4).*

| turn | c08a472 | main | main, economy bit 2 off |
|---|---|---|---|
| turn 200 | 213.5 | 192.5 | 196.5 |
| turn 250 | 450.0 | 436.0 | 438.5 |
| turn 300 | 1086.0 | 1059.5 | 1102.5 |
| turn 349 | 2104.5 | 1981.5 | 2306.0 |

*yield per turn; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 200, 250, 300, 349; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: production per turn summed over the civilizations, median over the games. Every value counted (4).*

| turn | c08a472 | main | main, economy bit 2 off |
|---|---|---|---|
| turn 200 | 240.5 | 219.0 | 259.5 |
| turn 250 | 335.0 | 333.0 | 346.5 |
| turn 300 | 671.0 | 653.5 | 628.5 |
| turn 349 | 1233.5 | 1160.0 | 1274.5 |

*yield per turn; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 200, 250, 300, 349; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: research per turn summed over the civilizations, median over the games. Every value counted (4).*

## The same games with the mod's Python running

The harness can now run the mod's Python as the game does, and it takes the scenario's options exactly as
listed, so Revolution is on (`toolchain/harness/README.md`; the harness change was judged by P20). P18's
seeds were played again under `c08a472`, `main`, and `main` with economy bit `2` off. Of 30
games, 30 reached their result line, with 0 failed Python calls in all their logs.
Totals now count every player alive at the end, including those revolutions created.

| arm | cities (median) | games below c08a472 |
|---|---|---|
| c08a472 | 99.5 | 0 |
| main | 73.0 | 10 |
| main, economy bit 2 off | 95.5 | 6 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds. Every value counted (3).*

| arm | score (median) | games below c08a472 |
|---|---|---|
| c08a472 | 4743.5 | 0 |
| main | 3627.0 | 10 |
| main, economy bit 2 off | 4311.5 | 9 |

*game score; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: score at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds. Every value counted (3).*

| arm | techs known (median) | games below c08a472 |
|---|---|---|
| c08a472 | 288.0 | 0 |
| main | 213.0 | 9 |
| main, economy bit 2 off | 265.0 | 7 |

*techs; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: techs known at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds. Every value counted (3).*

| arm | war declarations (median) | games below c08a472 |
|---|---|---|
| c08a472 | 16.0 | 0 |
| main | 7.0 | 9 |
| main, economy bit 2 off | 12.0 | 8 |

*war declarations; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: war declarations at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds. Every value counted (3).*

| arm | cities captured (median) | games below c08a472 |
|---|---|---|
| c08a472 | 13.0 | 0 |
| main | 3.0 | 9 |
| main, economy bit 2 off | 8.0 | 8 |

*cities; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities captured at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds. Every value counted (3).*

| arm | players holding a city (median) | games below c08a472 |
|---|---|---|
| c08a472 | 14.0 | 0 |
| main | 10.0 | 9 |
| main, economy bit 2 off | 13.0 | 6 |

*runs; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turn 350 (400 AD), Marathon; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: players holding a city at the last turn (revolutions can add players); P18 seeds. Every value counted (3).*

| turn | c08a472 | main | main, economy bit 2 off |
|---|---|---|---|
| turn 200 | 33.5 | 26.5 | 26.5 |
| turn 250 | 161.0 | 104.5 | 141.0 |
| turn 300 | 537.0 | 270.0 | 426.5 |
| turn 349 | 1077.0 | 673.0 | 1002.5 |

*yield per turn; who: every AI player of the Mediterranean scenario (10 players, all AI); turn: turns 200, 250, 300, 349; rows counted: 30; source: toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: gold per turn summed over the players, median over the games; mod's Python running. Every value counted (4).*

## Readings

**`main` founds far fewer cities, and its civilizations end smaller and with lower scores.**
- *With the mod's Python and Revolution on* (the tables just above): the same, in every game: fewer cities,
  lower score and less gold; in nine of ten fewer techs, wars, captures and players created by revolution.
- *Facts:* the outcome tables: every seed, the same direction.
- *Cause, by experiment:* with every switch off, `main` matches `c08a472`; pass two and the changes no
  switch covers are not the cause. Switching off economy bit `2` (civic evaluation) alone recovers most
  of the cities; each other single switch recovers little. The cunning bits matter only together.
- *Would contradict it:* the same loss with economy bit `2` off on other seeds or another map.

**Under bit `2`, nearly every AI runs Peasantry instead of Slavery, and earns much less gold.**
- *Facts:* the civics tables; the gold row. Bit `2` adds to `AI_civicValue` (`CvPlayerAI.cpp`, the block under
  `AI_ECONOMY_CIVIC_COEVAL`) a penalty of the civic's Revolution indices times the number of cities, a credit
  for potential cottage plots, and a credit for Peasantry among four civics that unlock buildings. Slavery
  has positive Revolution indices and gold and production modifiers; Peasantry has a negative local index
  and cottage-line yields.
- *Correction:* these games ran with `GAMEOPTION_NO_REVOLUTION` on. The harness kept RoM's XML default for
  every option the scenario does not list, and RoM's default for that option is on; the scenario, which lists
  every option that was on when it was saved, does not list it. So the Revolution term of bit `2`, which
  `AI_civicValue` applies only when that option is off, never applied here: Peasantry won on bit `2`'s other
  terms (the potential-cottage credit, the credit among the four building-unlocking civics, or the civic
  switch horizon in `AI_doCivics`). The harness now takes a scenario's options exactly as listed and can run
  the mod's Python, Revolution included (`toolchain/harness/README.md`). The games were played again that way
  (the section with the mod's Python), for their outcomes; the civics held under Revolution were not read.
- *Would contradict it as the cause of the lost cities:* Slavery held by most civilizations on `main` with
  the cities still lost.


**The passes do not slow the AI here; `main` is faster.**
- *Facts:* the turn-time line above. P18 predicted `c08a472` no slower than `main` and is not
  corroborated: the difference runs the other way.
- *What it contradicts:* reading three of the review (the passes make the AI spend more time per turn).
  Why `main` is faster was not measured: no profile of the turn was taken.
- *Would contradict this reading:* the same comparison on a later, larger map with the opposite result.

**War plans are set far more often, and the agenda follows them; the coalition switch accounts for it.**
- *Facts:* the war-plan row and the Survive and Conquest rows. With only cunning bit `256` (the anti-hegemon
  branch of `AI_doWar`) cleared, the war-plan share falls back near `c08a472`'s, below `main` in every game on the
  same seed; clearing any other single switch leaves it near `main`'s (the war plans and operations table).
- *What the switch covers:* bit `256` gates the anti-hegemon branch, the review's OP5 (an attacked area set to
  massing at two thirds of the enemy's power) and the items `AI_doPeace` offers in peace deals. Only the first sets
  war plans; that it is the cause is a reading of the code, the measurement is of the switch.
- *What was wrong in the review's premise:* AG1 said the branch had no random gate. It sits behind the handicap's
  declare-war roll, which at Noble, the level of these games, always passes (corrected in the review).
- *Would contradict it:* the same share with bit `256` cleared on other seeds or another map.

**Fewer operations, cause open.**
- *Facts:* the operations row, lower on `main` while war plans are more frequent, but not in every game
  (the war plans and operations table, last column).
- *What it contradicts:* the garrison explanation (OP1 to OP4 of the review). With the staged-threat scan off
  (cunning bit `128` cleared), operations stay at `main`'s level: the test named in the first version of this
  reading came out against it. No single switch restores them in every game.

**Castellans are rare in this scenario.**
- *Facts:* the Castellan row: more on `main`, but a small share of all governed cities. The governor
  churn of GV3 was not measured: the telemetry counts types, not replacements.
- *What it weakens:* reading five of the review, as far as governors go, for this map.

**Not measured here:** the economy-focus loss of GV1 (no building counts per governor type), governor
replacements, and whether peacetime danger fired (`AI_isDanger` fills caches; the telemetry does not
call it).

## Figures used

| Figure | Value | Unit | Who | Turn | n | Source |
|---|---|---|---|---|---|---|
| `runs_c08a472` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py |
| `runs_main` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py |
| `done_c08a472` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: runs whose run.log has the RESULT line |
| `done_main` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: runs whose run.log has the RESULT line |
| `secs_median_c08a472` | 120.5 | seconds | the harness run | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: sum of the turn records' ms, median over the runs |
| `secs_median_main` | 110.1 | seconds | the harness run | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: sum of the turn records' ms, median over the runs |
| `p18_p` | 0.0041 | share | the harness run | turns 1 to 350, Marathon | 20 | method/stats.py rank_welch on P18 arm a (c08a472) against arm b (main), seconds per run |
| `p18_A` | 0.86 | share | the harness run | turns 1 to 350, Marathon | 20 | Vargha-Delaney A of P18 arm a over arm b (probability that a run of c08a472 takes longer) |
| `pt_c08a472` | 70214 | turns | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: player-turn records with the new fields |
| `pt_main` | 70186 | turns | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: player-turn records with the new fields |
| `state` | table, 3 values | per mille | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon | 140400 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of player-turns (operations: per thousand player-turns) |
| `agenda` | table, 9 values | per mille | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon | 140000 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of player-turns with an agenda |
| `governor` | table, 9 values | per mille | every AI city with a governor | turns 1 to 350, Marathon | 439722 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of city-turns with a governor |
| `nowin_c08a472` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: games with no winner at their last turn (winner -1) |
| `nowin_main` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: games with no winner at their last turn (winner -1) |
| `allalive_c08a472` | 19 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: games in which all ten civilizations still hold a city |
| `allalive_main` | 19 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: games in which all ten civilizations still hold a city |
| `below_cities` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less cities than c08a472 on the same seed |
| `above_cities` | 0 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more cities than c08a472 on the same seed |
| `med_cities_c08a472` | 97.5 | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities, median over the games |
| `med_cities_main` | 70.0 | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities, median over the games |
| `game_cities` | table, 20 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities |
| `below_found` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less cities founded than c08a472 on the same seed |
| `above_found` | 0 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more cities founded than c08a472 on the same seed |
| `game_found` | table, 20 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities founded |
| `below_pop` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less population than c08a472 on the same seed |
| `above_pop` | 0 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more population than c08a472 on the same seed |
| `game_pop` | table, 20 values | citizens | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: population |
| `below_land` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less land plots than c08a472 on the same seed |
| `above_land` | 0 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more land plots than c08a472 on the same seed |
| `game_land` | table, 20 values | distinct plots | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: land plots |
| `below_score` | 20 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less score than c08a472 on the same seed |
| `above_score` | 0 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more score than c08a472 on the same seed |
| `game_score` | table, 20 values | game score | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: score |
| `below_techs` | 16 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less techs known than c08a472 on the same seed |
| `above_techs` | 3 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more techs known than c08a472 on the same seed |
| `game_techs` | table, 20 values | techs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: techs known |
| `below_war` | 11 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less war declarations than c08a472 on the same seed |
| `above_war` | 3 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more war declarations than c08a472 on the same seed |
| `game_war` | table, 20 values | war declarations | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: war declarations |
| `below_capture` | 10 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less cities captured than c08a472 on the same seed |
| `above_capture` | 4 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more cities captured than c08a472 on the same seed |
| `game_capture` | table, 20 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities captured |
| `below_razed` | 10 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has less cities razed than c08a472 on the same seed |
| `above_razed` | 4 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 20 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: games in which main has more cities razed than c08a472 on the same seed |
| `game_razed` | table, 20 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: last turn record, summed over the ten civilizations; events counted over the game: cities razed |
| `game_leader` | table, 20 values | category | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: the civilization with the highest score at the last turn |
| `civ_cities` | table, 10 values | cities | each civilization | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities at the last turn; the last three columns count games |
| `civ_score` | table, 10 values | game score | each civilization | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: score at the last turn; the last three columns count games |
| `civ_pop` | table, 10 values | citizens | each civilization | turn 350 (400 AD), Marathon | 40 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: population at the last turn; the last three columns count games |
| `var_cities` | table, 12 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 120 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities at the last turn, summed over the civilizations; P18 seeds, ten games per arm |
| `var_score` | table, 12 values | game score | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 120 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: score at the last turn, summed over the civilizations; P18 seeds, ten games per arm |
| `var_pop` | table, 12 values | citizens | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 120 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: population at the last turn, summed over the civilizations; P18 seeds, ten games per arm |
| `var_state` | table, 12 values | per mille | every AI player of the Mediterranean scenario (10 players, all AI) | turns 1 to 350, Marathon | 120 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of player-turns over the ten games of each arm; the game columns compare each game with main on the same seed (counts of games) |
| `replays_same` | 30 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: replays whose last turn matches the original game, every civilization's cities and score |
| `civics_250` | table, 5 values | per mille | every civilization alive | turn 250, Marathon | 299 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of civilizations holding the civic (save-mode state dump of the snapshot) |
| `civics_349` | table, 5 values | per mille | every civilization alive | turn 349, Marathon | 300 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: per mille of civilizations holding the civic (save-mode state dump of the snapshot) |
| `rate_gr` | table, 4 values | yield per turn | every AI player of the Mediterranean scenario (10 players, all AI) | turns 200, 250, 300, 349 | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: gold per turn summed over the civilizations, median over the games |
| `rate_prod` | table, 4 values | yield per turn | every AI player of the Mediterranean scenario (10 players, all AI) | turns 200, 250, 300, 349 | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: production per turn summed over the civilizations, median over the games |
| `rate_rr` | table, 4 values | yield per turn | every AI player of the Mediterranean scenario (10 players, all AI) | turns 200, 250, 300, 349 | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: research per turn summed over the civilizations, median over the games |
| `py_runs` | 30 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: games played with the mod's Python |
| `py_done` | 30 | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: of them, games that reached their result line |
| `py_errors` | 0 | runs | the harness run | turns 1 to 350, Marathon |  | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: "python error" lines in the python.log of every game (each is one failed call) |
| `py_cities` | table, 3 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds |
| `py_score` | table, 3 values | game score | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: score at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds |
| `py_techs` | table, 3 values | techs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: techs known at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds |
| `py_war` | table, 3 values | war declarations | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: war declarations at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds |
| `py_capture` | table, 3 values | cities | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: cities captured at the last turn, summed over the players; mod's Python running, Revolution on; P18 seeds |
| `py_alive` | table, 3 values | runs | every AI player of the Mediterranean scenario (10 players, all AI) | turn 350 (400 AD), Marathon | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: players holding a city at the last turn (revolutions can add players); P18 seeds |
| `py_gold` | table, 4 values | yield per turn | every AI player of the Mediterranean scenario (10 players, all AI) | turns 200, 250, 300, 349 | 30 | toolchain/harness telemetry (run.jsonl, run.log), research/passes-2-8/passes_runs.py: gold per turn summed over the players, median over the games; mod's Python running |
