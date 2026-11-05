VERIFY: RESOLVED
Verifier: lane 7 code A, 2026-11-05T07:01Z. STATE gated_ok (fb-l7a-a1-0638), snapshot fc1fc6c232 (commit fc1fc6c). Tree R6/work/figshare_24123303/bids; config enumerate_nirx (convert.py add_census_gaps: NIRx .wl1 listing pass, copies dropped only by md5).
P1-1 RESOLVED conversion_report n_selected 141, n_ok 141 (131 census + added_from_listing 10, listing_copies 0); README "10 nirx files missing from the census inventory ... were found in the archive listing and converted"; the interim known_gaps line removed; sub-04 now 8 runs. Gate events 5816 = 5816, 18 subjects. (The census measure itself still dedupes by name+size; that is census code, not changed here.)
P1-2 RESOLVED unchanged (run = source block number).

--- previous ---
VERIFY: UNRESOLVED
P1-1 UNRESOLVED still 131 recordings (conv/conversion_report.json 131 nirx recordings, conv/nirx 131 dirs; bids/README "Recordings converted: 131 of 131 selected"); the 10 blocks dropped by the census name+size dedupe (subject3 b7-8, subject4 b3, subject5 b3, subject7 b7-8, subject8 b5, subject9 b7, subject14 b8, subject17 b6) are still missing, only documented in README "## Known gaps" (config known_gaps). Fix (code, review NEEDS_CODE 1): census dedupe on content hash (or fp + n_events) instead of (basename.lower(), size), re-measure this cid (expect 141 `NIRS.wl1`), re-convert; add a gate check of selected recordings vs raw `*.wl1/.nirs/.snirf` count in the inventory. Then drop the interim known_gaps line.
P1-2 RESOLVED run = source block number via config run_regex `fNIRS/block(\d+)(?:-\d+)?/`: sub-04 runs 1,2,4,5,6,7,8 (no block3); sub-09 runs 1-6,8; sub-01 runs 1,5,6,7,8 (run-1 = block1-4, stated in known_gaps); not_converted_note says "run-N is the source block number".

Context / checks
- STATE last line: gated_ok (2026-11-05T03:36:08Z); snapshot converter_commit 9e7e522ee7 (contains the NIRx header-parser fix).
- NIRx check (all 131 runs, conv/nirx/*/rec.hdr -> source stage files): S-D-Mask 24 pairs x 2 wavelengths = 48 = n_channels in every run; hdr Events rows = .evt rows = events_tsv per run (121 x 40, 7 x 41, 1 x 42, 1 x 47, 1 x 200). 0 mismatches.
- No new P0 noticed.
