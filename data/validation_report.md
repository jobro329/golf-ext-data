# DP World / LIV pull validation

File: `output/rounds_ext.csv`, 151,730 rows

## Checks
- PASS **schema**: columns match the model schema
- PASS **tour values**: ['eur', 'liv', 'ntw']
- PASS **scores are real strokes**: 0 rows with missing/non-integer/out-of-range scores
- PASS **par present**: 26 rows with missing/odd par
- WARN **playoff rows**: 4 rows with round > 4 in 2 events: ESPN logs playoffs as an extra period. Not real 18-hole rounds; the model's field-size filter keeps them out of ratings.
- PASS **no placeholder rounds**: 0 event-rounds with no real spread of scores
- PASS **scoring averages plausible**: 0 event-rounds averaging outside -6/+8 vs par
- PASS **field sizes**: 0 events whose largest round field is under 30 (DP World) / 40 (LIV)
- WARN **partial rounds**: 1658 rows whose par differs from the event-round par (partial rounds). The model drops these automatically.
- WARN **Dunhill Links R1-3**: 2859 rows from the three-course rotation. The model drops these automatically.
- PASS **no duplicate player-rounds**: 0 repeated tournament_id + round + player_id rows
- PASS **one tour and name per event id**: 0 ids on two tours, 0 ids with two names
- PASS **no duplicate tournaments**: 0 event ids sharing a name and start date
- PASS **no overlap with PGA Tour feed**: 0 events already in the PGA data
- PASS **player ids match the model**: 2704 of 2704 ids already in our crosswalk carry the same player (0.00% mismatch)
- WARN **new player ids**: 277 ids not yet in the crosswalk (new names; the model adds them). e.g. ['Jack Dyer', 'Louis Dobbelar', 'Steve Lewton', 'Damien McGrane', 'JR Galbraith', 'Greg Dalziel', 'Coby Carruthers', 'Matt Jager']
- WARN **ids with two spellings**: 1 ids appear under different spellings
- PASS **leaderboards consistent**: lowest total holds 1st in 100.0% of events; median Spearman(position, total) 0.997
- PASS **baseline rows still present**: 100.00% of 106,744 previously validated rows found
- PASS **baseline scores unchanged**: 100.00% identical
- PASS **row count not shrinking**: 151,730 rows now vs 106,744 before

## New since last copy
44,986 rows beyond the baseline, 103 new events:
- 2023-10-05 ntw Korn Ferry Tour Championship (401497080)
- 2023-09-21 ntw Nationwide Children's Hospital Championship (401497081)
- 2023-09-14 ntw Simmons Bank Open for the Snedeker Foundation (401497082)
- 2023-08-24 ntw Albertsons Boise Open pres. by Chevron (401497083)
- 2023-08-17 ntw Magnit Championship (401497084)
- 2023-08-10 ntw Pinnacle Bank Championship pres. by Aetna (401497085)
- 2023-08-03 ntw Utah Championship pres. by Zions Bank (401497086)
- 2023-07-27 ntw NV5 Invitational pres. by Old National Bank (401497087)
- 2023-07-20 ntw Price Cutter Charity Championship (401497088)
- 2023-07-13 ntw The Ascendant pres. by Blue (401497089)
- 2023-01-15 ntw Bahamas Great Exuma Classic at Sandals Emerald Bay (401497104)
- 2023-01-22 ntw The Bahamas Great Abaco Classic (401497105)
- 2023-02-02 ntw Panama Championship (401497106)
- 2023-02-09 ntw Astara Golf Championship (401497107)
- 2023-03-23 ntw Club Car Championship at The Landings Club (401497108)
- 2023-03-30 ntw Astara Chile Classic (401497109)
- 2023-04-13 ntw Veritex Bank Championship (401497110)
- 2023-04-20 ntw LECOM Suncoast Classic (401497111)
- 2023-04-27 ntw HomeTown Lenders Championship (401497112)
- 2023-05-18 ntw AdventHealth Championship (401497113)
- 2023-05-25 ntw Visit Knoxville Open (401497114)
- 2023-06-29 ntw Memorial Health Championship pres. by LRS (401497130)
- 2023-06-22 ntw Compliance Solutions Championship (401497131)
- 2023-06-15 ntw Blue Cross and Blue Shield of Kansas Wichita Open (401497132)
- 2023-06-08 ntw BMW Charity Pro-Am pres. by TD SYNNEX (401497133)
- 2023-06-01 ntw UNC Health Championship pres. by STITCH (401497134)
- 2024-01-14 ntw Bahamas Great Exuma Classic at Sandals Emerald Bay (401609438)
- 2024-10-03 ntw Korn Ferry Tour Championship (401609607)
- 2024-09-19 ntw Nationwide Children's Hospital Championship (401609608)
- 2024-09-12 ntw Simmons Bank Open for the Snedeker Foundation (401609609)
- 2024-08-22 ntw Albertsons Boise Open pres. by Chevron (401609610)
- 2024-08-15 ntw Magnit Championship (401609611)
- 2024-08-08 ntw Pinnacle Bank Championship pres. by Woodhouse (401609612)
- 2024-08-01 ntw Utah Championship (401609613)
- 2024-07-25 ntw NV5 Invitational pres. by Old National Bank (401609614)
- 2024-07-18 ntw Price Cutter Charity Champ pres. by Dr Pepper (401609615)
- 2024-07-11 ntw The Ascendant pres. by Blue (401609616)
- 2024-01-21 ntw Bahamas Great Abaco Classic at The Abaco Club (401609619)
- 2024-02-01 ntw The Panama Championship (401609620)
- 2024-02-08 ntw Astara Golf Championship (401609621)
- 2024-02-29 ntw 117 Visa Argentina Open pres. by Macro (401609622)
- 2024-03-07 ntw Astara Chile Classic pres. by Scotiabank (401609623)
- 2024-06-27 ntw Memorial Health Championship pres. by LRS (401609639)
- 2024-06-20 ntw Compliance Solutions Championship (401609640)
- 2024-06-13 ntw Blue Cross and Blue Shield of Kansas Wichita Open (401609641)
- 2024-06-06 ntw BMW Charity Pro-Am pres. by TD SYNNEX (401609642)
- 2024-05-30 ntw UNC Health Championship pres. by STITCH (401609754)
- 2024-05-23 ntw Visit Knoxville Open (401609755)
- 2024-04-04 ntw Club Car Championship at The Landings (401609759)
- 2024-04-18 ntw LECOM Suncoast Classic (401609760)
- 2024-04-25 ntw Veritex Bank Championship (401609761)
- 2024-05-16 ntw AdventHealth Championship (401609762)
- 2025-01-12 ntw The Bahamas Golf Classic at Atlantis (401730528)
- 2025-01-19 ntw The Bahamas Great Abaco Classic at The Abaco Club (401730529)
- 2025-01-30 ntw The Panama Championship (401730530)
- 2025-02-06 ntw Astara Golf Championship pres. by Mastercard (401730531)
- 2025-02-27 ntw 118 Visa Argentina Open pres. by Macro (401730532)
- 2025-03-06 ntw Astara Chile Classic pres. by Scotiabank (401730534)
- 2025-04-03 ntw Club Car Championship at The Landings (401730535)
- 2025-04-16 ntw LECOM Suncoast Classic (401730536)
- 2025-04-24 ntw Veritex Bank Championship (401730537)
- 2025-05-01 ntw Tulum Championship at PGA Riviera Maya (401730538)
- 2025-05-15 ntw AdventHealth Championship (401730539)
- 2025-05-22 ntw Visit Knoxville Open (401730540)
- 2025-05-29 ntw UNC Health Championship pres. by STITCH (401730541)
- 2025-06-05 ntw BMW Charity Pro-Am pres. by TD SYNNEX (401730542)
- 2025-06-19 ntw Blue Cross and Blue Shield of Kansas Wichita Open (401730543)
- 2025-06-26 ntw Memorial Health Championship pres. by LRS (401730544)
- 2025-07-10 ntw The Ascendant pres. by Blue (401730545)
- 2025-07-17 ntw Price Cutter Charity Champ pres. by Hiland Dairy (401730546)
- 2025-07-24 ntw NV5 Invitational (401730547)
- 2025-07-31 ntw Utah Championship (401730548)
- 2025-08-07 ntw Pinnacle Bank Championship pres. by Woodhouse (401730549)
- 2025-08-14 ntw Albertsons Boise Open pres. by Chevron (401730550)
- 2025-09-11 ntw Simmons Bank Open for the Snedeker Foundation (401730551)
- 2025-09-18 ntw Nationwide Children's Hospital Championship (401730552)
- 2025-10-02 ntw Compliance Solutions Championship (401730553)
- 2025-10-09 ntw Korn Ferry Tour Championship (401730554)
- 2026-01-11 ntw The Bahamas Golf Classic at Atlantis (401837427)
- 2026-01-18 ntw The Bahamas Great Abaco Classic at The Abaco Club (401837428)
- 2026-01-29 ntw The Panama Championship (401837429)
- 2026-02-05 ntw Astara Golf Championship pres. by Mastercard (401837430)
- 2026-02-26 ntw 119 Visa Argentina Open pres. by Macro (401837431)
- 2026-03-05 ntw Astara Chile Classic pres. by Scotiabank (401837432)
- 2026-03-26 ntw Club Car Championship at The Landings (401837433)
- 2026-04-02 ntw LECOM Suncoast Classic (401837434)
- 2026-04-16 ntw Tulum Championship at PGA Riviera Maya (401837435)
- 2026-05-14 ntw Colonial Life Charity Classic (401837436)
- 2026-05-21 ntw Visit Knoxville Open (401837437)
- 2026-05-28 ntw UNC Health Championship (401837438)
- 2026-06-04 ntw BMW Charity Pro-Am pres. by TD SYNNEX (401837439)
- 2026-06-11 ntw OccuNet Classic pres. by Amarillo National Bank (401837440)
- 2026-06-25 ntw Memorial Health Championship pres. by LRS (401837441)
- 2026-07-09 ntw The Blue Championship (401837442)
- 2026-07-23 ntw Evans Scholars Invitational (401837443)
- 2026-07-30 ntw Utah Championship (401837444)
- 2026-08-06 ntw Pinnacle Bank Championship pres. by Woodhouse (401837445)
- 2026-08-13 ntw Albertsons Boise Open pres. by Chevron (401837446)
- 2026-08-20 ntw AdventHealth Championship (401837447)
- 2026-09-10 ntw Simmons Bank Open for the Snedeker Foundation (401837448)
- 2026-09-17 ntw Nationwide Children's Hospital Championship (401837449)
- 2026-10-01 ntw Compliance Solutions Championship (401837450)
- 2026-10-08 ntw Korn Ferry Tour Championship (401837451)

## Coverage
```
           events  rounds
tour year                
eur  2018      13    5701
     2020       7    2515
     2021      34   13812
     2022      39   15857
     2023      37   15451
     2024      36   14881
     2025      35   14601
     2026      30   12519
     2027       4    1615
liv  2022       7    1003
     2023      13    1862
     2024      13    2096
     2025      13    2099
     2026      12    2732
ntw  2023      26   11316
     2024      26   11435
     2025      26   11409
     2026      25   10826
```

## Result: PASSED (0 failures, 5 warnings)

Generated 2026-12-28T03:14:39Z (GitHub run 18)
<!-- run-status: {"generated_utc": "2026-12-28T03:14:39Z", "passed": true, "run_number": "18", "run_id": "52215053965", "rows": 151730} -->
