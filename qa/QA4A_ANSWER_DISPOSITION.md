# QA4A bilingual numeric-answer screen / 双语答案数值筛查
All 433 answer IDs compared; the initial literal screen produced 23 flags. Direct inspection of these flagged pairs (not of every answer) yielded:
- Q02-03, Q05-04, Q12-02, Q17-05, Q20-04/05, Q33-03, Q35-02/03, Q49-03, Q52-02, Q66-01/05, Q68-05, Q69-03, Q70-05, Q72-04, Q73-01: numbers represented as words or equivalent expressions (including noon = 12:00); no change.
- Q28-04: date format difference and multi-paragraph timeline. July 2, 2022 and August 4, 2022 match the Chinese history. Preserve G1 chapter.
- Q69-04: English answer now explicitly repeats 116 minutes and its fixed-effort premise; no changed result.
- Q72-02: both versions now require inspection of all 50 local order records and actual matching results; local existence does not establish a provider match. Corrects premature assumption in Chinese and clarifies English.
- Q73-02: English answer now explicitly includes 200,000 tasks and $16,000 fixed outflow. Chinese 20万 = 200,000, remaining literal flag is not a value disagreement.
- Q74-06: English answer now specifies two migrations lacking recovery plans, preserving the Chinese scope; 6/10/4 are written as English words.
After repair, 21 literal flags remain, all above explained; this is neither unit/formula equivalence for every question nor a complete translation review. The TSV contains the post-repair screen. All 433 answer IDs/locale were regenerated from chapter source.
