# Project-wide SPPR run, 19 November 2026

Last recorded at 2026-11-19T22:54:53.735095+02:00 (Israel time).

Calculator SHA-256 `4a2a49a5fb34df55ba3f8766487570f91b1ab4af5ec1f8d105a3bc9f6713e414`. Model-local execution evidence records the realized constructor, solver options, Monte Carlo draws and archived engine identities.

The run replays each audited initialization, then applies GE 0.03 before testing for EE below 0.10. Eligible groups receive EE 0.10 on the post-GE state. The engine preserves the separate TE zero-EE method option.

Warm Pool applications may share a food-web solve from this run when canonical model bytes, audited flags, engine identity, and method settings independently match. Each application uses its own catch and mapping for regional results.

Seabird M0 is removed from all detritus routing after the floors. The exported mortality is accounted for once, and egestion keeps its audited pool routing. Each group is keyed to its source sequence and exact name. Mixed groups without a separately identifiable seabird component are listed as exceptions.

Catch and PPR use the existing weights and include mammals. Map and trends include previously excluded mammals by default. The signed exclusions remain historical evidence and keep their original wording.

## Mammal groups restored to the default selections

- `HS_077` / `077HS_1_Eastern_tropical_Pacific_(1993-1997)` — Mesopelagic dolphins, Spotted dolphin, Toothed whales
- `LME_003` / `CAL-2016_California_Current_2000-2014` — Dolphins, Gray whale, Blue whale, Fur seals, Sea Lions, Harbor seals, Sperm whale, Fin whale, Minke whale, Humpback whale, Porpoises, Resident Orcas, Transient Orcas
- `LME_013` / `Chiaverano2018_detailed_Northern_Humboldt_1995_1998` — Pinnipeds
- `LME_022` / `22_20251990_East_Coast_of_Scotland_(1991-1995)` — Cetaceans, Seals
- `LME_022` / `ICES_WGSAM2015_North_Sea_1991` — Seals, ToothedWhales, BaleenWhales
- `LME_032` / `32_1_Arabian_Sea_off_Karnataka_(2000)` — Marine Mammals
- `LME_035` / `35_412_Gulf_of_Thailande_(1963)` — M. mammals
- `LME_036` / `36_1_South_China_Sea_SCS-2007_Northern_South_China_Sea_(2000s)` — Other mammals, Pinnipeds
- `LME_038` / `38_38003_Java_Sea_normalized_BA_completed_(mid1970s)` — Marine mammals
- `LME_047` / `47_2_East_China_Sea_(2018)` — Marine mammals
- `LME_049` / `49_2019201301_Watari_Detritus_Pooled_Experiment_(2013)` — Toothed whales (all)

## Coverage

91 of 91 applications recorded. Outcomes by application are {'blocked': 58, 'integrated': 33}.

2002 method outcomes recorded. Outcomes by status are {'not_run': 1276, 'timeout': 12, 'ok': 688, 'failed': 26}.

Canonical methods in exporter order

1. `SPPR_1986`
2. `SPPR_1995_TE0.1`
3. `SPPR_1995_TEmean`
4. `SPPR_1995_TEmean_catch`
5. `Ulanowicz_globalTEmean`
6. `Ulanowicz_globalTEmean_catch`
7. `Ulanowicz_TE`
8. `EwE_TE_noEE`
9. `EwE_TE_EE`
10. `SPPR_2015`
11. `new_TE_noEEfix`
12. `new_TE_EEfix`
13. `new_GE`
14. `new_WithEgestion`
15. `sym_TE_asPP`
16. `sym_TE_asDC`
17. `sym_GE_asPP`
18. `sym_GE_asDC`
19. `sym_WithEgestion_asPP`
20. `sym_WithEgestion_asDC`
21. `MC_new_GE`
22. `MC_new_TE_EEfix`

## Application outcomes

### EEZ_090 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_090/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_090/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_096 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_096/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_096/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_157 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_157/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_157/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_316 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_316/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_316/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_361 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_361/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_361/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_461 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_461/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_461/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_463 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_463/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_463/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_520 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_520/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_520/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_583 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_583/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_583/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_584 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_584/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_584/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_585 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_585/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_585/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_598 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_598/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition

### EEZ_598 / 941_20190101_Warm_Pool_Detritus_Pooled_Experiment_(2005)

Candidate, blocked. [Canonical model](<EEZ/EEZ_598/papers/Griffiths-2019/models/941_20190101_Warm_Pool_Detritus_Pooled_Experiment_(2005)/model.json>).
Seabird IDs and names 1 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_598 / 941_201901_Warm_Pool_(2005)

Candidate, blocked. [Canonical model](<EEZ/EEZ_598/papers/Griffiths-2019/models/941_201901_Warm_Pool_(2005)/model.json>).
Seabird IDs and names 1 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_608 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_608/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_608/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_626 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_626/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_626/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_704 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_704/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_704/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_798 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_798/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_798/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok · Identical same-run food-web solve from EEZ_361
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported; Identical same-run food-web solve from EEZ_361
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN · Identical same-run food-web solve from EEZ_361

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### EEZ_939 / Corrales_2017_ICS_1990_1994

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_1990_1994/model.json>).
Seabird IDs and names 36 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_1990_1994_derived_fate

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_1990_1994_derived_fate/model.json>).
Seabird IDs and names 36 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_1990_1994_gray_fit

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_1990_1994_gray_fit/model.json>).
Seabird IDs and names 36 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_1990_1994_gray_fit_F_removals

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_1990_1994_gray_fit_F_removals/model.json>).
Seabird IDs and names 36 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_2008_2012

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_2008_2012/model.json>).
Seabird IDs and names 38 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_2008_2012_derived_fate

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_2008_2012_derived_fate/model.json>).
Seabird IDs and names 38 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_2008_2012_gray_fit

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_2008_2012_gray_fit/model.json>).
Seabird IDs and names 38 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_939 / Corrales_2017_ICS_2008_2012_gray_fit_F_removals

Candidate, blocked. [Canonical model](<EEZ/EEZ_939/papers/Corrales-2010/models/Corrales_2017_ICS_2008_2012_gray_fit_F_removals/model.json>).
Seabird IDs and names 38 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_941 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<EEZ/EEZ_941/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<EEZ/EEZ_941/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition

### EEZ_941 / 941_200701_WCPO_Warm_Pool_Final_(mixed_periods)

Candidate, blocked. [Canonical model](<EEZ/EEZ_941/papers/WCP-2007/models/941_200701_WCPO_Warm_Pool_Final_(mixed_periods)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_941 / 941_200702_WCPO_Warm_Pool_Initial_(mixed_periods)

Candidate, blocked. [Canonical model](<EEZ/EEZ_941/papers/WCP-2007/models/941_200702_WCPO_Warm_Pool_Initial_(mixed_periods)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_941 / 941_20190101_Warm_Pool_Detritus_Pooled_Experiment_(2005)

Candidate, blocked. [Canonical model](<EEZ/EEZ_941/papers/Griffiths-2019/models/941_20190101_Warm_Pool_Detritus_Pooled_Experiment_(2005)/model.json>).
Seabird IDs and names 1 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### EEZ_941 / 941_201901_Warm_Pool_(2005)

Candidate, blocked. [Canonical model](<EEZ/EEZ_941/papers/Griffiths-2019/models/941_201901_Warm_Pool_(2005)/model.json>).
Seabird IDs and names 1 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### HS_071 / 941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)

Selected, integrated. [Canonical model](<HS/HS_071/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/model.json>).
[Result manifest](<HS/HS_071/papers/WCP-2007/models/941_20070101_WCPO_Warm_Pool_Option1_(mixed_periods)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition

### HS_071 / 941_20190101_Warm_Pool_Detritus_Pooled_Experiment_(2005)

Candidate, blocked. [Canonical model](<HS/HS_071/papers/Griffiths-2019/models/941_20190101_Warm_Pool_Detritus_Pooled_Experiment_(2005)/model.json>).
Seabird IDs and names 1 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### HS_071 / 941_201901_Warm_Pool_(2005)

Candidate, blocked. [Canonical model](<HS/HS_071/papers/Griffiths-2019/models/941_201901_Warm_Pool_(2005)/model.json>).
Seabird IDs and names 1 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### HS_077 / 077HS_1_Eastern_tropical_Pacific_(1993-1997)

Selected, integrated. [Canonical model](<HS/HS_077/papers/ETP-2003/models/077HS_1_Eastern_tropical_Pacific_(1993-1997)/model.json>).
Seabird IDs and names 1 `Pursuit birds`, 2 `Grazing birds`.
[Result manifest](<HS/HS_077/papers/ETP-2003/models/077HS_1_Eastern_tropical_Pacific_(1993-1997)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK
- `sym_GE_asDC`, `sym_WithEgestion_asDC` — ok · FAIL: negative SPPR in a source-model group

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — FAIL: configuration diagnostic · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: diagnostic WARN; strict SPPR balance check failed · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: diagnostic WARN · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: diagnostic WARN · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — DIVERGED: negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — DIVERGED: negative source-group SPPR · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_002 / Aydin2007_Gulf_of_Alaska_1990-1994

Candidate, blocked. [Canonical model](<LME/LME_002/papers/GOA-2007/models/Aydin2007_Gulf_of_Alaska_1990-1994/model.json>).
Seabird IDs and names 19 `Shearwater`, 20 `Murres`, 21 `Kittiwakes`, 22 `Auklets`, 23 `Puffins`, 24 `Fulmars`, 25 `Storm Petrels`, 26 `Cormorants`, 27 `Gulls`, 28 `Albatross Jaeger`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_002 / Whitehouse2020_Gulf_of_Alaska_1990-1994_Rpath49

Candidate, blocked. [Canonical model](<LME/LME_002/papers/GOA-2020/models/Whitehouse2020_Gulf_of_Alaska_1990-1994_Rpath49/model.json>).
Seabird IDs and names 5 `Procellarids`, 6 `Alcids piscivorous`, 7 `Larids`, 8 `Alcids planktivorous`, 9 `Other seabirds`, 10 `Cormorants`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_002 / Whitehouse2020_Gulf_of_Alaska_1990-1994_Rpath49_native_balance

Candidate, blocked. [Canonical model](<LME/LME_002/papers/GOA-2020/models/Whitehouse2020_Gulf_of_Alaska_1990-1994_Rpath49_native_balance/model.json>).
Seabird IDs and names 5 `Procellarids`, 6 `Alcids piscivorous`, 7 `Larids`, 8 `Alcids planktivorous`, 9 `Other seabirds`, 10 `Cormorants`.
No compatible regional calculation workbook. ValueError: No recorded audited configuration constructor kwargs

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No recorded audited configuration constructor kwargs

### LME_003 / CAL-2016_California_Current_2000-2014

Selected, integrated. [Canonical model](<LME/LME_003/papers/CAL-2016/models/CAL-2016_California_Current_2000-2014/model.json>).
Seabird IDs and names 60 `Common murre`, 61 `Cassin's auklet`, 62 `Rhino. auklet`, 63 `Tufted Puffin`, 64 `Cali. gull`, 65 `Western Gull`, 66 `Kittiwake`, 67 `Albatross`, 68 `Fulmar`, 69 `Shearwater`, 70 `Leach's S. Petrel`, 86 `Brandt's corm.`, 87 `Double corm.`, 88 `Pelagic cormorant`, 89 `Murrelet`, 90 `Pigeon Guillemot`, 91 `Caspian tern`, 92 `Brown Pelican`.
[Result manifest](<LME/LME_003/papers/CAL-2016/models/CAL-2016_California_Current_2000-2014/results/result_manifest.json>).

- `EwE_TE_EE`, `MC_new_GE`, `MC_new_TE_EEfix` — timeout · Method exceeded 600 seconds
- `EwE_TE_noEE`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asPP`, `sym_TE_asPP`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK
- `sym_GE_asDC`, `sym_TE_asDC`, `sym_WithEgestion_asDC` — ok · FAIL: negative SPPR in a source-model group

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 600 seconds
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: retained direct WARN; reviewed analogue/composition and source-stage assumptions; retained EE-floor ON 0.1 direct diagnosis: WARN · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: retained direct WARN; reviewed analogue/composition and source-stage assumptions; refreshed diagnosis: provisional: retained direct WARN; reviewed analogue/composition and source-stage assumptions; retained EE-floor ON 0.1 direct diagnosis: WARN · provisional: retained direct WARN; reviewed analogue/composition and source-stage assumptions; retained EE-floor ON 0.1 direct diagnosis: WARN · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — DIVERGED: negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — DIVERGED: negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — DIVERGED: negative source-group SPPR · FAIL: negative SPPR in a source-model group; refreshed diagnosis: DIVERGED: negative source-group SPPR · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 600 seconds
- `MC_new_TE_EEfix` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 600 seconds

### LME_003 / CAL-2016_California_Current_2000-2014__source

Candidate, blocked. [Canonical model](<LME/LME_003/papers/CAL-2016/models/CAL-2016_California_Current_2000-2014__source/model.json>).
Seabird IDs and names 60 `Common murre`, 61 `Cassin's auklet`, 62 `Rhino. auklet`, 63 `Tufted Puffin`, 64 `Cali. gull`, 65 `Western Gull`, 66 `Kittiwake`, 67 `Albatross`, 68 `Fulmar`, 69 `Shearwater`, 70 `Leach's S. Petrel`, 86 `Brandt's corm.`, 87 `Double corm.`, 88 `Pelagic cormorant`, 89 `Murrelet`, 90 `Pigeon Guillemot`, 91 `Caspian tern`, 92 `Brown Pelican`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_013 / 13_1_Chilean_Patagonia_(1980)

Candidate, blocked. [Canonical model](<LME/LME_013/papers/HUM-2026/models/13_1_Chilean_Patagonia_(1980)/model.json>).
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_013 / 13_2_Northern_Humboldt_Current_(1995-1998)

Candidate, blocked. [Canonical model](<LME/LME_013/papers/HUM-2018/models/13_2_Northern_Humboldt_Current_(1995-1998)/model.json>).
Seabird IDs and names 31 `Seabirds`.
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_013 / 13_Humboldt_Current_13_3_Northern_Humboldt_Current_(1995-1998)

Candidate, blocked. [Canonical model](<LME/LME_013/papers/HUM-2018/models/13_Humboldt_Current_13_3_Northern_Humboldt_Current_(1995-1998)/model.json>).
Seabird IDs and names 18 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_013 / Chiaverano2018_detailed_Northern_Humboldt_1995_1998

Selected, integrated. [Canonical model](<LME/LME_013/papers/HUM-2018/models/Chiaverano2018_detailed_Northern_Humboldt_1995_1998/model.json>).
Seabird IDs and names 31 `Seabirds`.
[Result manifest](<LME/LME_013/papers/HUM-2018/models/Chiaverano2018_detailed_Northern_Humboldt_1995_1998/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asPP`, `sym_TE_asPP`, `sym_WithEgestion_asPP` — ok
- `MC_new_GE` — ok · unavailable: MC acceptance 2/100 below 80%
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_WithEgestion` — ok · FAIL · FAIL: configuration diagnostic
- `new_TE_EEfix`, `new_TE_noEEfix` — ok · WARN
- `sym_GE_asDC` — ok · FAIL: negative SPPR in a source-model group
- `sym_TE_asDC` — failed · Method execution or evidence reconciliation failed: TypeError: Cannot convert expression to float; Cannot convert expression to float
- `sym_WithEgestion_asDC` — failed · Method execution or evidence reconciliation failed: ValueError: Detritus collapse has unrepresented nonzero recipient weights: [40]; Detritus collapse has unrepresented nonzero recipient weights: [40]

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — DIVERGED: negative source-group SPPR · ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — FAIL: configuration diagnostic · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: DIRECT TE overall FAIL; balanced model; det_collapse_mode=always; pending researcher review; production-ineligible · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: DIRECT GE overall FAIL; balanced model; det_collapse_mode=always; pending researcher review; production-ineligible; refreshed diagnosis: FAIL: configuration diagnostic · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: DIRECT With Egestion overall FAIL; balanced model; det_collapse_mode=always; pending researcher review; production-ineligible; refreshed diagnosis: FAIL: configuration diagnostic · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: ValueError: pooled-detritus fallback also diverges (b=5.4380 >= 1). Detrital cycling is too strong for SPPR_new. · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — DIVERGED: negative source-group SPPR · ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — FAIL: negative SPPR in a source-model group · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: ValueError: Detritus collapse has unrepresented nonzero recipient weights: [40] · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: MC acceptance 3/100 below 80%; refreshed diagnosis: unavailable: MC acceptance 3/100 below 80%; refreshed diagnosis: unavailable: no finite coefficients; refreshed diagnosis: unavailable: MC acceptance 3/100 below 80%; refreshed diagnosis: unavailable: MC acceptance 3/100 below 80%; refreshed diagnosis: unavailable: no finite coefficients; refreshed diagnosis: unavailable: MC acceptance 2/100 below 80% · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_013 / Chiaverano2018_detailed_Northern_Humboldt_1995_1998__source

Candidate, blocked. [Canonical model](<LME/LME_013/papers/HUM-2018/models/Chiaverano2018_detailed_Northern_Humboldt_1995_1998__source/model.json>).
Seabird IDs and names 31 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_014 / OcampoReinaldo2016_SanMatiasGulf_1970

Candidate, blocked. [Canonical model](<LME/LME_014/papers/LME014-OcampoReinaldo-2016/models/OcampoReinaldo2016_SanMatiasGulf_1970/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_014 / PAT2024_FalklandShelf_2020_native

Selected, integrated. [Canonical model](<LME/LME_014/papers/PAT-2023/models/PAT2024_FalklandShelf_2020_native/model.json>).
Seabird IDs and names 21 `Penguins`, 25 `Seabirds`.
[Result manifest](<LME/LME_014/papers/PAT-2023/models/PAT2024_FalklandShelf_2020_native/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE does not support source-backed discard returns; use SPPR_new; SPPR_EwE does not support source-backed discard returns; use SPPR_new
- `MC_new_GE`, `MC_new_TE_EEfix` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `SPPR_2015` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_2015 does not support source-backed discard returns; use SPPR_new; SPPR_2015 does not support source-backed discard returns; use SPPR_new
- `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new; SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN
- `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new; SPPR_symbolic does not support source-backed discard returns; use SPPR_new

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `SPPR_2015` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_2015 does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: assumed size/stage allocations; see allocation ledger; GE/TE WARN: separate Discards35 residual -0.20750363203745528; approved source returns once to Detritus36; EE floor ON 0.1 · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: assumed size/stage allocations; see allocation ledger; GE/TE WARN: separate Discards35 residual -0.20750363203745528; approved source returns once to Detritus36; EE floor ON 0.1 · provisional: assumed size/stage allocations; see allocation ledger; refreshed diagnosis: provisional: assumed size/stage allocations; see allocation ledger; GE/TE WARN: separate Discards35 residual -0.20750363203745528; approved source returns once to Detritus36; EE floor ON 0.1 · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_014 / PAT2024_FalklandShelf_2020_native__source

Candidate, blocked. [Canonical model](<LME/LME_014/papers/PAT-2023/models/PAT2024_FalklandShelf_2020_native__source/model.json>).
Seabird IDs and names 21 `Penguins`, 25 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_014 / PAT2024_FalklandShelf_2020_published_tables

Candidate, blocked. [Canonical model](<LME/LME_014/papers/PAT-2023/models/PAT2024_FalklandShelf_2020_published_tables/model.json>).
Seabird IDs and names 21 `Penguins`, 25 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_022 / 22_20071991_North_Sea_report_Table_3.3_(1991)

Candidate, blocked. [Canonical model](<LME/LME_022/papers/LME022-Mackinson-2007/models/22_20071991_North_Sea_report_Table_3.3_(1991)/model.json>).
Seabird IDs and names 4 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_022 / 22_20251890_East_Coast_of_Scotland_(1890-1895)

Candidate, blocked. [Canonical model](<LME/LME_022/papers/NS-2025/models/22_20251890_East_Coast_of_Scotland_(1890-1895)/model.json>).
Seabird IDs and names 22 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_022 / 22_20251990_East_Coast_of_Scotland_(1991-1995)

Candidate, integrated. [Canonical model](<LME/LME_022/papers/NS-2025/models/22_20251990_East_Coast_of_Scotland_(1991-1995)/model.json>).
Seabird IDs and names 22 `Seabirds`.
[Result manifest](<LME/LME_022/papers/NS-2025/models/22_20251990_East_Coast_of_Scotland_(1991-1995)/results/result_manifest.json>).

- `EwE_TE_EE` — timeout · Method exceeded 180 seconds
- `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 180 seconds
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: TE WARN; near-zero TE in Seabirds, Seals and Cetaceans; Scotland spatial transfer and partial mapping · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: GE OK; Scotland spatial transfer and partial mapping · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: With Egestion OK; Scotland spatial transfer and partial mapping · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_022 / 457_457_North_Sea_(1991)

Candidate, blocked. [Canonical model](<LME/LME_022/papers/LME022-Mackinson-2007/models/457_457_North_Sea_(1991)/model.json>).
Seabird IDs and names 4 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_022 / ICES_WGSAM2015_North_Sea_1991

Selected, integrated. [Canonical model](<LME/LME_022/papers/ICES-WGSAM-2015/models/ICES_WGSAM2015_North_Sea_1991/model.json>).
Seabird IDs and names 4 `SurfaceFeedingSeabirds`, 65 `DivingSeabirds`.
[Result manifest](<LME/LME_022/papers/ICES-WGSAM-2015/models/ICES_WGSAM2015_North_Sea_1991/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE does not support source-backed discard returns; use SPPR_new; SPPR_EwE does not support source-backed discard returns; use SPPR_new
- `MC_new_GE`, `MC_new_TE_EEfix` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `SPPR_2015` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_2015 does not support source-backed discard returns; use SPPR_new; SPPR_2015 does not support source-backed discard returns; use SPPR_new
- `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new; SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN
- `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — failed · Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new; SPPR_symbolic does not support source-backed discard returns; use SPPR_new

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE_Ulanowicz does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_EwE does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `SPPR_2015` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_2015 does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — unavailable: failed; Method execution or evidence reconciliation failed: NotImplementedError: SPPR_symbolic does not support source-backed discard returns; use SPPR_new · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_023 / ICES_WGSAM2016_Baltic_Proper_2004

Selected, blocked. [Canonical model](<LME/LME_023/papers/ICES-WGSAM-2016/models/ICES_WGSAM2016_Baltic_Proper_2004/model.json>).
Seabird IDs and names 2 `FishFeedingBirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_024 / Hernvann_2020_Celtic_Sea_1985

Selected, blocked. [Canonical model](<LME/LME_024/papers/LME024-Hernvann-2020/models/Hernvann_2020_Celtic_Sea_1985/model.json>).
Seabird IDs and names 1 `Seabirds - Divers`, 2 `Seabirds - Surface feeders`.
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_024 / ICES_WGSAM2019_Irish_Sea_1973

Candidate, blocked. [Canonical model](<LME/LME_024/papers/ICES-WGSAM-2019-Irish-Sea/models/ICES_WGSAM2019_Irish_Sea_1973/model.json>).
Seabird IDs and names 4 `Seabirds (high discard diet)`, 5 `Seabirds (low discard diet)`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_026 / Piroddi_2022_Mediterranean_1995

Selected, blocked. [Canonical model](<LME/LME_026/papers/MED-2022/models/Piroddi_2022_Mediterranean_1995/model.json>).
Seabird IDs and names 8 `Pelagic Seabird`, 9 `Gull&Cormorant`, 10 `Tern`.
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_026 / Piroddi_2022_Mediterranean_1995_Pooled_Detritus_20261114

Candidate, blocked. [Canonical model](<LME/LME_026/papers/MED-2022/models/Piroddi_2022_Mediterranean_1995_Pooled_Detritus_20261114/model.json>).
Seabird IDs and names 8 `Pelagic Seabird`, 9 `Gull&Cormorant`, 10 `Tern`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / 27_118_Northwest_Africa_(1987)

Selected, blocked. [Canonical model](<LME/LME_027/papers/CAN-2009/models/27_118_Northwest_Africa_(1987)/model.json>).
Seabird IDs and names 11 `Seabirds`.
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_027 / 27_Morissette2009_Northwest_Africa_Table17

Candidate, blocked. [Canonical model](<LME/LME_027/papers/CAN-2009/models/27_Morissette2009_Northwest_Africa_Table17/model.json>).
Seabird IDs and names 11 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / 27_Villanueva2004_SineSaloum

Candidate, blocked. [Canonical model](<LME/LME_027/papers/LME027-Villanueva-2004-Thesis/models/27_Villanueva2004_SineSaloum/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / EcoBase689_native_1991

Candidate, blocked. [Canonical model](<LME/LME_027/papers/CAN-2014/models/EcoBase689_native_1991/model.json>).
Unresolved mixed groups 2 `Coastal birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / Guenette2014_BancArguin_Base_1991

Candidate, blocked. [Canonical model](<LME/LME_027/papers/CAN-2014/models/Guenette2014_BancArguin_Base_1991/model.json>).
Unresolved mixed groups 2 `Coastal birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / Guenette2014_BancArguin_Base_1991__approximation

Candidate, blocked. [Canonical model](<LME/LME_027/papers/CAN-2014/models/Guenette2014_BancArguin_Base_1991__approximation/model.json>).
Unresolved mixed groups 2 `Coastal birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / Guenette2014_BancArguin_M30_1991

Candidate, blocked. [Canonical model](<LME/LME_027/papers/CAN-2014/models/Guenette2014_BancArguin_M30_1991/model.json>).
Unresolved mixed groups 2 `Coastal birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_027 / Guenette2014_BancArguin_P30_1991

Candidate, blocked. [Canonical model](<LME/LME_027/papers/CAN-2014/models/Guenette2014_BancArguin_P30_1991/model.json>).
Unresolved mixed groups 2 `Coastal birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_028 / 28_646_Guinea_(1998)

Selected, integrated. [Canonical model](<LME/LME_028/papers/GUI-2004/models/28_646_Guinea_(1998)/model.json>).
[Result manifest](<LME/LME_028/papers/GUI-2004/models/28_646_Guinea_(1998)/results/result_manifest.json>).

- `EwE_TE_EE`, `MC_new_GE`, `MC_new_TE_EEfix` — timeout · Method exceeded 180 seconds
- `EwE_TE_noEE`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asPP`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK
- `sym_TE_asDC`, `sym_WithEgestion_asDC` — ok · FAIL: negative SPPR in a source-model group

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `SPPR_1995_TE0.1` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean_catch` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 180 seconds
- `SPPR_2015` — IMPLAUSIBLE - up to 29x the trophic-chain estimate; the solve is near-singular for this model · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — IMPLAUSIBLE - up to 29x the trophic-chain estimate; the solve is near-singular for this model · ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — IMPLAUSIBLE - up to 29x the trophic-chain estimate; the solve is near-singular for this model · ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — IMPLAUSIBLE - up to 29x the trophic-chain estimate; the solve is near-singular for this model · ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — DIVERGED: negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — DIVERGED: negative source-group SPPR · FAIL: negative SPPR in a source-model group · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 180 seconds
- `MC_new_TE_EEfix` — IMPLAUSIBLE - up to 28x the trophic-chain estimate; the solve is near-singular for this model; refreshed diagnosis: IMPLAUSIBLE - up to 28x the trophic-chain estimate; the solve is near-singular for this model; refreshed diagnosis: unavailable: timeout · IMPLAUSIBLE - up to 34x the trophic-chain estimate; the solve is near-singular for this model; refreshed diagnosis: IMPLAUSIBLE - up to 34x the trophic-chain estimate; the solve is near-singular for this model; refreshed diagnosis: unavailable: timeout · unavailable: simple reference has no source decomposition

### LME_028 / 28_726_Guinea_(1985)

Candidate, blocked. [Canonical model](<LME/LME_028/papers/LME028-Gascuel-2009/models/28_726_Guinea_(1985)/model.json>).
Seabird IDs and names 4 `Sea birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_029 / BEN2020_Southern_Benguela_1978

Selected, blocked. [Canonical model](<LME/LME_029/papers/BEN-2020/models/BEN2020_Southern_Benguela_1978/model.json>).
Seabird IDs and names 40 `African Penguin`, 41 `Cape Gannet`, 42 `Cape Cormorant`, 43 `Other seabirds`.
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_032 / 32_1_Arabian_Sea_off_Karnataka_(2000)

Selected, integrated. [Canonical model](<LME/LME_032/papers/ARAB-2005/models/32_1_Arabian_Sea_off_Karnataka_(2000)/model.json>).
[Result manifest](<LME/LME_032/papers/ARAB-2005/models/32_1_Arabian_Sea_off_Karnataka_(2000)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable; refreshed diagnosis: unavailable; refreshed diagnosis: unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable; refreshed diagnosis: unavailable; refreshed diagnosis: unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable; refreshed diagnosis: unavailable; refreshed diagnosis: unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable; refreshed diagnosis: unavailable; refreshed diagnosis: unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_034 / 34_1_Bay_of_Bengal_(1978)

Selected, integrated. [Canonical model](<LME/LME_034/papers/LME034-Guenette-2013/models/34_1_Bay_of_Bengal_(1978)/model.json>).
[Result manifest](<LME/LME_034/papers/LME034-Guenette-2013/models/34_1_Bay_of_Bengal_(1978)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asPP`, `sym_WithEgestion_asPP` — ok
- `MC_new_GE`, `MC_new_TE_EEfix` — timeout · Method exceeded 600 seconds
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK
- `sym_TE_asDC`, `sym_WithEgestion_asDC` — ok · FAIL: negative SPPR in a source-model group

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: source scope unsupported · unavailable: simple reference has no source decomposition
- `SPPR_1995_TE0.1` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: source scope unsupported · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: source scope unsupported · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean_catch` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: fresh source-diet refresh ok; refreshed diagnosis: unavailable: source scope unsupported · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; diagnostic OK · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; diagnostic OK · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; diagnostic OK · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; negative source-group SPPR; refreshed diagnosis: FAIL: negative SPPR in a source-model group · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified · provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; negative source-group SPPR; refreshed diagnosis: FAIL: negative SPPR in a source-model group · unavailable: simple reference has no source decomposition
- `MC_new_GE` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; refreshed diagnosis: unavailable: timeout; Method exceeded 600 seconds · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — provisional: printed input plus researcher Detritus completions; separate runtime normalization; derived biomass accumulation; source fidelity unverified; refreshed diagnosis: unavailable: timeout; Method exceeded 600 seconds · unavailable: simple reference has no source decomposition

### LME_035 / 35_412_Gulf_of_Thailande_(1963)

Selected, integrated. [Canonical model](<LME/LME_035/papers/Christensen-1998/models/35_412_Gulf_of_Thailande_(1963)/model.json>).
[Result manifest](<LME/LME_035/papers/Christensen-1998/models/35_412_Gulf_of_Thailande_(1963)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_1995_TE0.1` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean_catch` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_2015` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition

### LME_035 / 35_Gulf_of_Thailand_35_1_Gulf_of_Thailand_(1973)

Candidate, blocked. [Canonical model](<LME/LME_035/papers/GOT-2003/models/35_Gulf_of_Thailand_35_1_Gulf_of_Thailand_(1973)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_036 / 36_1_South_China_Sea_SCS-2007_Northern_South_China_Sea_(2000s)

Selected, integrated. [Canonical model](<LME/LME_036/papers/SCS-2007/models/36_1_South_China_Sea_SCS-2007_Northern_South_China_Sea_(2000s)/model.json>).
Seabird IDs and names 34 `Seabirds`.
[Result manifest](<LME/LME_036/papers/SCS-2007/models/36_1_South_China_Sea_SCS-2007_Northern_South_China_Sea_(2000s)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE` — timeout · Method exceeded 180 seconds
- `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_1995_TE0.1` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean_catch` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — provisional: assumed size/stage allocations; see allocation ledger; refreshed diagnosis: unavailable: timeout; Method exceeded 180 seconds · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — provisional: assumed size/stage allocations; see allocation ledger; refreshed diagnosis: unavailable: timeout; Method exceeded 180 seconds · unavailable: simple reference has no source decomposition
- `SPPR_2015` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — provisional: assumed size/stage allocations; see allocation ledger · provisional: assumed size/stage allocations; see allocation ledger; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — provisional: assumed size/stage allocations; see allocation ledger · provisional: assumed size/stage allocations; see allocation ledger; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — provisional: assumed size/stage allocations; see allocation ledger · provisional: assumed size/stage allocations; see allocation ledger; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — provisional: assumed size/stage allocations; see allocation ledger · provisional: assumed size/stage allocations; see allocation ledger; negative source-group SPPR · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — DIVERGED: negative source-group SPPR · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — DIVERGED: negative source-group SPPR · provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `MC_new_GE` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — provisional: assumed size/stage allocations; see allocation ledger · unavailable: simple reference has no source decomposition

### LME_036 / 36_2_South_China_Sea_SCS-2007_Northern_South_China_Sea_(1970s)

Candidate, blocked. [Canonical model](<LME/LME_036/ecobase/36_2_South_China_Sea_SCS-2007_Northern_South_China_Sea_(1970s)/model.json>).
Seabird IDs and names 34 `Seabirds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_037 / Bacalso2026_Visayan_Sea_1997_baseline

Selected, integrated. [Canonical model](<LME/LME_037/papers/LME037-Bacalso-2026/models/Bacalso2026_Visayan_Sea_1997_baseline/model.json>).
Seabird IDs and names 1 `Seabirds`.
[Result manifest](<LME/LME_037/papers/LME037-Bacalso-2026/models/Bacalso2026_Visayan_Sea_1997_baseline/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_038 / 38_38001_Java_Sea_(mid1970s)

Candidate, blocked. [Canonical model](<LME/LME_038/papers/INDO-1999/models/38_38001_Java_Sea_(mid1970s)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_038 / 38_38002_North_Coast_Central_Java_(1979)

Candidate, blocked. [Canonical model](<LME/LME_038/papers/LME038-Nurhakim-2003/models/38_38002_North_Coast_Central_Java_(1979)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_038 / 38_38003_Java_Sea_normalized_BA_completed_(mid1970s)

Selected, integrated. [Canonical model](<LME/LME_038/papers/INDO-1999/models/38_38003_Java_Sea_normalized_BA_completed_(mid1970s)/model.json>).
[Result manifest](<LME/LME_038/papers/INDO-1999/models/38_38003_Java_Sea_normalized_BA_completed_(mid1970s)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — unavailable: NOT_RUN; Constructor unavailable: configuration_unavailable: Audited engine scientific methods differ from the canonical supported algorithms · unavailable: simple reference has no source decomposition

### LME_047 / 47_1_East_China_Sea_(1997)

Candidate, blocked. [Canonical model](<LME/LME_047/ecobase/47_1_East_China_Sea_(1997)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_047 / 47_2_East_China_Sea_(2018)

Selected, integrated. [Canonical model](<LME/LME_047/papers/ECS-2022/models/47_2_East_China_Sea_(2018)/model.json>).
[Result manifest](<LME/LME_047/papers/ECS-2022/models/47_2_East_China_Sea_(2018)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_GE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · WARN

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · returned zero for every mapped group - check the method upstream · unavailable: simple reference has no source decomposition
- `SPPR_1995_TE0.1` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `SPPR_1995_TEmean_catch` — did not resolve for any mapped group; refreshed diagnosis: did not resolve for any mapped group; refreshed diagnosis: unavailable: source scope unsupported · ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition
- `new_GE` — ok · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — DIVERGED: negative source-group SPPR · ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — DIVERGED: negative source-group SPPR · ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — ok · unavailable: simple reference has no source decomposition
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_049 / 49_2019201301_Watari_Detritus_Pooled_Experiment_(2013)

Selected, integrated. [Canonical model](<LME/LME_049/papers/KUR-2019/models/49_2019201301_Watari_Detritus_Pooled_Experiment_(2013)/model.json>).
Seabird IDs and names 3 `Seabirds (all)`.
[Result manifest](<LME/LME_049/papers/KUR-2019/models/49_2019201301_Watari_Detritus_Pooled_Experiment_(2013)/results/result_manifest.json>).

- `EwE_TE_EE`, `EwE_TE_noEE`, `MC_new_TE_EEfix`, `SPPR_2015`, `Ulanowicz_TE`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `sym_GE_asDC`, `sym_GE_asPP`, `sym_TE_asDC`, `sym_TE_asPP`, `sym_WithEgestion_asDC`, `sym_WithEgestion_asPP` — ok
- `MC_new_GE` — timeout · Method exceeded 180 seconds
- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch` — ok · unavailable: source scope unsupported
- `new_GE`, `new_TE_EEfix`, `new_TE_noEEfix`, `new_WithEgestion` — ok · OK

Regional PPR statuses excluding universally available scopes

- `SPPR_1986` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TE0.1` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `SPPR_1995_TEmean_catch` — ok · unavailable: simple reference has no source decomposition · unavailable: source scope unsupported
- `Ulanowicz_globalTEmean` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_globalTEmean_catch` — ok · unavailable: simple reference has no source decomposition
- `Ulanowicz_TE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_noEE` — ok · unavailable: simple reference has no source decomposition
- `EwE_TE_EE` — ok · unavailable: simple reference has no source decomposition
- `SPPR_2015` — ok · unavailable: simple reference has no source decomposition
- `new_TE_noEEfix` — ok · unavailable: simple reference has no source decomposition
- `new_TE_EEfix` — provisional: retained model, regional mapping and source-geography transfer assumptions; researcher validated 2026-11-14; current TE diagnostic WARN for near-zero toothed-whale TE; strict input and SPPR balance pass; no negative source contributions; toothed whales excluded from displayed calculations only · unavailable: simple reference has no source decomposition
- `new_GE` — provisional: retained model, regional mapping and source-geography transfer assumptions; researcher validated 2026-11-14; current GE diagnostic OK; strict input and SPPR balance pass; no negative source contributions · unavailable: simple reference has no source decomposition
- `new_WithEgestion` — provisional: retained model, regional mapping and source-geography transfer assumptions; researcher validated 2026-11-14; current With Egestion diagnostic OK; strict input and SPPR balance pass; no negative source contributions · unavailable: simple reference has no source decomposition
- `sym_TE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_TE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_GE_asDC` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asPP` — ok · unavailable: simple reference has no source decomposition
- `sym_WithEgestion_asDC` — ok · unavailable: simple reference has no source decomposition
- `MC_new_GE` — unavailable: simple reference has no source decomposition · unavailable: timeout; Method exceeded 180 seconds
- `MC_new_TE_EEfix` — ok · unavailable: simple reference has no source decomposition

### LME_049 / 49_20192013_Western_North_Pacific_Watari_(2013)

Candidate, blocked. [Canonical model](<LME/LME_049/papers/KUR-2019/models/49_20192013_Western_North_Pacific_Watari_(2013)/model.json>).
Seabird IDs and names 3 `Seabirds (all)`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_049 / 49_20252023_Kuroshio_Oyashio_Extension_Chen_(2023)

Candidate, blocked. [Canonical model](<LME/LME_049/papers/KUR-2025/models/49_20252023_Kuroshio_Oyashio_Extension_Chen_(2023)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_050 / 50_501985_Coastal_Kyoto_Inoue_(1985)

Candidate, blocked. [Canonical model](<LME/LME_050/papers/SOJ-2023/models/50_501985_Coastal_Kyoto_Inoue_(1985)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_050 / 50_502013_Coastal_Kyoto_Inoue_(2013)

Selected, blocked. [Canonical model](<LME/LME_050/papers/SOJ-2023/models/50_502013_Coastal_Kyoto_Inoue_(2013)/model.json>).
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_052 / 52_1_Sea_of_Okhotsk_NE_(1980)

Candidate, blocked. [Canonical model](<LME/LME_052/papers/OKH-2004/models/52_1_Sea_of_Okhotsk_NE_(1980)/model.json>).
Seabird IDs and names 5 `Seabirds`.
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

### LME_052 / 52_2_Sea_of_Okhotsk_SD_(1980)

Candidate, blocked. [Canonical model](<LME/LME_052/ecobase/52_2_Sea_of_Okhotsk_SD_(1980)/model.json>).
Unresolved mixed groups 8 `Mammals and birds`.
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_052 / 52_GM2019_Fig9_Pelagic_(2000-2014)

Candidate, blocked. [Canonical model](<LME/LME_052/papers/OKH-GM2019/models/52_GM2019_Fig9_Pelagic_(2000-2014)/model.json>).
No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · No compatible regional calculation workbook. ValueError: No model-matching audited configuration evidence is available

### LME_052 / 52_GM2019_Fig9_Pelagic_balanced_(2000-2014)

Selected, blocked. [Canonical model](<LME/LME_052/papers/OKH-GM2019/models/52_GM2019_Fig9_Pelagic_balanced_(2000-2014)/model.json>).
ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

- `SPPR_1986`, `SPPR_1995_TE0.1`, `SPPR_1995_TEmean`, `SPPR_1995_TEmean_catch`, `Ulanowicz_globalTEmean`, `Ulanowicz_globalTEmean_catch`, `Ulanowicz_TE`, `EwE_TE_noEE`, `EwE_TE_EE`, `SPPR_2015`, `new_TE_noEEfix`, `new_TE_EEfix`, `new_GE`, `new_WithEgestion`, `sym_TE_asPP`, `sym_TE_asDC`, `sym_GE_asPP`, `sym_GE_asDC`, `sym_WithEgestion_asPP`, `sym_WithEgestion_asDC`, `MC_new_GE`, `MC_new_TE_EEfix` — not_run · ValueError: EE-floor migration requires audited settings: No model-matching audited configuration evidence is available

## Shared outputs

- [Project.xlsx](../Project.xlsx), SHA-256 `76d69b7c1b1c302ce3b3038ace58ea6532063cfa77de836c72e7aca172b26655`.
- [Map](../interactive_map/index.html), [trends](../interactive_map/trends.html), and [sources](../interactive_map/sources.html).

The map and trends point to the current workbook and the designated selected model for all 18 Warm Pool applications and the North Sea.

Raw all-source GE workbook and trend reconciliation before browser group filtering.

- `EEZ_096` — 2019 raw regional GE PPR 16041799.41481302, catch 16692.4609859602, covered catch 6700.9560798265 t. Status `ok`.
- `EEZ_090` — 2019 raw regional GE PPR 1788317314.292641, catch 142760.9815038889, covered catch 126126.0379499469 t. Status `ok`.
- `EEZ_157` — 2019 raw regional GE PPR 290928290.363871, catch 974842.5837373973, covered catch 464182.5366138578 t. Status `ok`.
- `EEZ_316` — 2019 raw regional GE PPR 12638724.71133624, catch 1385.0534596171, covered catch 1290.7915080377 t. Status `ok`.
- `EEZ_361` — 2019 raw regional GE PPR 752498022.0791599, catch 3382553.534088444, covered catch 1516887.122558586 t. Status `ok`.
- `EEZ_461` — 2019 raw regional GE PPR 834455167.7662452, catch 490558.9572648807, covered catch 213539.6088473237 t. Status `ok`.
- `EEZ_463` — 2019 raw regional GE PPR 213570554.9476157, catch 172418.003123827, covered catch 71456.0455004916 t. Status `ok`.
- `EEZ_520` — 2019 raw regional GE PPR 703434406.681288, catch 81729.3484479404, covered catch 80266.1985439275 t. Status `ok`.
- `EEZ_583` — 2019 raw regional GE PPR 2353406857.323314, catch 227502.489463831, covered catch 227502.489463831 t. Status `ok`.
- `EEZ_584` — 2019 raw regional GE PPR 726894664.4683932, catch 56340.9448327468, covered catch 55451.8666895755 t. Status `ok`.
- `EEZ_585` — 2019 raw regional GE PPR 126576620.0223302, catch 10527.1220736951, covered catch 8099.69758285 t. Status `ok`.
- `EEZ_598` — 2019 raw regional GE PPR 5731187655.071624, catch 536763.5433324721, covered catch 535096.6941639011 t. Status `provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger`.
- `EEZ_608` — 2019 raw regional GE PPR 1581158965.835891, catch 2152202.041827381, covered catch 1149183.593679383 t. Status `ok`.
- `EEZ_626` — 2019 raw regional GE PPR 6259288.919014338, catch 6740.4405352821, covered catch 4551.816209953 t. Status `ok`.
- `EEZ_704` — 2019 raw regional GE PPR 806231268.2813516, catch 5148305.136990099, covered catch 1803874.890698221 t. Status `ok`.
- `EEZ_798` — 2019 raw regional GE PPR 1280194274.950151, catch 145109.2872791087, covered catch 144913.2540526177 t. Status `ok`.
- `EEZ_941` — 2019 raw regional GE PPR 4817375434.115748, catch 599962.7992743407, covered catch 599962.7992743407 t. Status `provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger`.
- `HS_071` — 2019 raw regional GE PPR 6050899757.2425785, catch 571817.786555246, covered catch 571817.786555246 t. Status `provisional: direct WARN; experimental surrogate; strict mass balance false; validation pending; assumed size/stage allocations; see allocation ledger`.
- `LME_022` — 2019 raw regional GE PPR 677821052.3599837, catch 2717260.698205171, covered catch 2717260.698205171 t. Status `ok`.

## Verification of published values

Both views carry the final workbook fingerprint and contain the same 366 regions. The workbook and trends agree on all available annual all-source GE PPR, catch and covered catch for the 19 handoff selections.

The 2019 values rendered by the map and trends agree for both the catch and landings bases across all 19 selections. The figures below are the displayed catch-basis values, with PPR in tonnes of carbon.

| Region | GE PPR (t C) | Catch (t) | Covered catch (t) |
| --- | ---: | ---: | ---: |
| `EEZ_361` | 83,610,891.34 | 3,382,553.53 | 1,516,887.12 |
| `LME_022` | 75,313,450.26 | 2,717,260.7 | 2,717,260.7 |

The two views include the same 29 restored mammal group entries across 11 model–region applications. The signed validation tracker has the same SHA-256 as at handoff. The displayed GE results for `EEZ_598`, `EEZ_941` and `HS_071` retain their provisional labels.

The archived runtime evidence preserves physical-balance status in all 33 adopted applications. Fourteen were physically balanced before and after. Nine of the 33 had documented seabird groups, with positive M0 redirected from detritus in eight.

The generated-page checks also passed for 372 method, scope and catch-basis cases in the Arabian Sea and South China Sea, along with manual group selections and signed review annotations.
