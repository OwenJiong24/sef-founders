# External review intake / 外审接收登记

- doc_id: SEF-EXT-REVIEW-20261217
- Reviewer identity as reported: workbuddy:Tencent Hunyuan Hy; single independent model, not a human professional or five independent reviewers.
- Report timestamp: 2026-12-17T10:14:08Z.
- Claimed baseline v0.70-QA4D5C, ZIP SHA-256 `d28e98430d0137d1ab6ed3eb1280b886a9a04cbb386ad02693534028126b1c30`; confirmed by editor against the original ZIP. Publication v0.66-QA4D3 and answer books v0.62.
- Receipt: user pasted report in chat. No original review return ZIP, EPUBCheck logs, origin screenshots/log, evidence TSV, coverage TSV, patch log or reviewer signature supplied. This file is an editorial transcription/summary of the received report, not the original independent logs.

## Reported independent findings
- EPUBCheck 5.2.1, EPUB 3.3, both languages: 0 fatal/error/warning. Referenced logs EPUBCHECK_ZH.log and EPUBCHECK_EN.log not received.
- Real HTTP origin, persistent Chromium profile, process fully restarted, language mode and reading state reportedly preserved. ORIGIN_CROSSSESSION.log not received. Physical devices and assistive technology not tested.
- Reported two package integrity checks (1775/1761/7/150); static and cross-format checks passed; 21 key numerical assertions recalculated; GitLab 2017 outage and 2026 GA primary sources checked (EV-013/014); evidence files not received.
- Report lists C23/C26/C44/C52/C68/C75 bilingual high-risk sample and five executable specimens; table separately says five high-risk chapters. Coverage not reconciled without original COVERAGE.tsv. No reported S0/S1 in sampled scope; not a whole-book approval.
- Windows 96/104 labs passed, seven file-lock and one newline-related failures. Full Windows logs not received; exact seven ID mapping not asserted.
- F-001 S2: historical PDF synchronization builder could overwrite canonical artifacts and used Linux /tmp. F-002 S3: L58-02 computes digest on UTF-8 LF but write_text changes bytes on Windows; expected business_mismatch becomes digest_mismatch. F-003 S2: lab runner overwrites historical frozen JSONL. Reviewer reported restoring the original frozen tree and re-verifying twice.
- All 75 chapter acceptance rows remain pending; five-track P6, legal clearance, full visual/semantic review, actual device tests, and author final acceptance remain open. The reviewer did not sign for any of these.

## Evidence requested
Original return ZIP, or at minimum REPORT.md, COVERAGE.tsv, EVIDENCE.tsv, FINDINGS.tsv, TESTS.tsv, CHAPTER_SCORES.tsv, REMAINING_GATES.md, EPUBCHECK_ZH/EN.log, ORIGIN_CROSSSESSION.log, all eight failing lab logs and F002_PATCH_VERIFY.log. Bind all to exact reviewed artifact hashes. Until received, distinguish externally reported PASS from logged/verified PASS. Do not repeat these publication checks simply because this editor's environment previously blocked them.
