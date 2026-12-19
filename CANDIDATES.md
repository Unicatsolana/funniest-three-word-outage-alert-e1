# Candidate pool and internal tournament

Judged one-liner, blind board. This tournament only picks which line to
submit. It predicts no rank, no gap, no paid place. Internal scores are
calibrated down hard: past judged entries landed far below what internal
tournaments felt like, so a tournament win here means "least weak of our
own pool", nothing more. No incumbent was chained: the pool was written
fresh for this bounty and bracketed in shuffled order.

## Pool (48, every one exactly three words before the parenthesis)

1. Staging Lied Again (prod found the bug tests mocked away)
2. Tests Passed Everything (production was not in the test plan)
3. Cache Ate Prod (invalidation was the second hard thing)
4. Rollback Also Broken (the escape hatch shipped on Friday)
5. Monitoring Says Green (the site is down, confidently)
6. Status Page Lying (all systems operational, allegedly)
7. Failover Failed Over (the backup had one job)
8. Backup Never Restored (we archived hope, not data)
9. Certificate Expired Silently (the calendar reminder expired too)
10. Cron Ate Midnight (UTC and local both claimed custody)
11. Daylight Saving Struck (2 a.m. happened twice, pager thrice)
12. Database Locked Itself (the deadlock brought a plus-one)
13. Migration Half Finished (the schema now speaks two dialects)
14. Feature Flag Flipped (half of prod got the experiment, all got the outage)
15. Canary Died First (we promoted it anyway)
16. Health Check Lying (200 OK, zero users served)
17. Retries Retried Retries (the outage DDoSed itself)
18. Works On Laptop (shipping the laptop was rejected)
19. LGTM Shipped It (nobody read past the title)
20. Force Push Friday (history was rewritten, so was prod)
21. Delete Without Where (one row was the plan)
22. Index Dropped Quietly (every query now walks to work)
23. Connection Pool Empty (everyone is holding, nobody is talking)
24. Logs Filled Disk (we logged the outage into existence)
25. Alert Fatigue Won (the real page wore camouflage)
26. Pager Woke Everyone (except the service owner)
27. Incident Channel Silent (everyone is typing, nobody is sending)
28. Root Cause Pending (blame already deployed to prod)
29. Postmortem Scheduled Early (the outage is still taking notes)
30. Vendor Blamed Us (their status page says operational)
31. Cloud Region Vanished (multi-region was a slide, not a setup)
32. Redundancy Was Decorative (both replicas shared one fate)
33. Single Point Failed (the diagram had it circled in red)
34. Config Typo Shipped (one comma, total silence)
35. Env Var Missing (prod kept the secret from itself)
36. Secret Rotated Everywhere (except the service using it)
37. Pod CrashLooping Again (restart count is our uptime metric)
38. Load Balancer Balanced (all traffic to the dead node)
39. Race Condition Won (second place also corrupted data)
40. Null Went Viral (one empty field, every page down)
41. Timezone Math Failed (midnight arrived at noon)
42. Merge Conflict Resolved (both versions lost)
43. Hotfix Needs Hotfix (the patch is now the incident)
44. Friday Deploy Shipped (weekend on-call just aged)
45. Release Notes Lied (minor fixes, major outage)
46. Changelog Said Minor (prod read it as a threat)
47. Queue Became Ocean (retries brought their own retries)
48. Uptime Report Perfect (downtime was reclassified as maintenance)

## Bracket notes (shuffled pairings, judge criteria in order)

Cut on sight for recycled meme or stale reference, which criterion 4
punishes: DNS jokes (not in pool), cache invalidation naming joke (3),
works-on-my-machine (18), Friday deploy alone (44), left-pad style
dependency jokes (not in pool). Cut for explaining instead of punching:
2, 14, 31. Cut for parenthetical repeating the alert: 6, 30, 48.

Semifinal four, round robin:
- 15 Canary Died First (we promoted it anyway)
- 8 Backup Never Restored (we archived hope, not data)
- 24 Logs Filled Disk (we logged the outage into existence)
- 39 Race Condition Won (second place also corrupted data)

15 beats 24: the parenthetical adds a decision, not just a loop.
15 beats 39: canary deploy is concrete on-call pain; race wordplay is
clever but colder.
8 beats 24: hope-not-data is the sharper second beat.
8 beats 39: backup/restore is universal; race needs a beat of thought.
24 beats 39: causal loop lands faster.
15 vs 8, final: both land. 15 wins on criterion 2 and 3 together: a
canary dying is the alert, promoting it anyway is the human failure
every on-call engineer recognizes, and the parenthesis makes it funnier
without explaining canary deploys. 8 is the runner-up; its aphorism
shape reads slightly more written than paged.

## Pick

Canary Died First (we promoted it anyway)

41 characters, 42 bytes with the newline. Form check: three words, brief parenthetical, well under the
140-character gate. Shorter also helps the exact-tie break, which goes
to fewer bytes.

Status: unproven. Blind board, no server number exists for this entry.
