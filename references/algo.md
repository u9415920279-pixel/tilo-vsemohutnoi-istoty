# YouTube Shorts and long-video system facts (2025-26)

Read when: reading analytics of a Short or a long video, or deciding what to judge it by (views vs engaged views, stayed to watch, decay, cadence, end screen, Test & Compare).
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 4 of 18 confirmed as written, 11 corrected - the corrected wording is used here - 3 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".

STUDIED + checked against primary sources (2026-12-09):
- Views now count every play AND replay of a Short (since 2025-03-31; all formats since 2026-08-24) plus TV co-view estimates (since Nov 2026). Engaged views exclude loops and co-views. Never compute stay rate as engaged/views (loops push it down); read Studio's own "Stayed to watch" [YT Help 12220281, 9314355; YT blog 2026-08-19] (our own TESTED stay and retention numbers, with this caveat on them, are in references/shorts.md 1 and 1b)
- No official Stayed-to-watch benchmark exists: judge a Short against the median of our last 10 Shorts [YT Help 12220281]
- The first hundreds to thousands of views of a Short are a seed test, like impressions, judged by viewed vs swiped away. A stalled Short "may blow up another day". Never delete and re-upload; make a better version. Alarm at <300 engaged views after 72 h (to test) [Rene's Top Five 2024-03-04; Sherman via TechCrunch 2023]
- A drop after a viral spike is normal decay, not a penalty. Fit the half-life to the EXCESS over the pre-hit floor F: t1/2 = T ln2 / ln((peak-F)/(now-F)). Fitting total views overstates it (1.85 d vs ~1.1-1.4 d in our case) [YT Help 141805, 16558238; own arithmetic]
- Publish time does not affect long-term reach (it helps only early views); news needs speed [YT Help 141805]
- No upload quota, and growth is not correlated with time between uploads. But uploading less often than usual is an official cause of lower Home/Suggested traffic: skip a weak Short, don't let the cadence drift for weeks [YT Help 141805]
- Notifications: max 3 per channel per viewer in 24 h; >3 videos in a short period may pause them for 24 h; sending takes 10-20 min; never flip a just-published video to Private [YT Help 7389684]
- The Shorts feed leans toward recent uploads, but old Shorts can resurface, and a new Short in the same series sends viewers back to the hit [YT Help 16559651, 141805]
- New formats do not "confuse the algorithm"; a pivot takes months, not weeks. First look at ~8 weeks, verdict at ~3 months, judged by new subscribers and new/casual/regular viewers as well as views [YT Help 16559651, 16541080]
- Timing beats volume for outliers: content during high demand and low supply gets more views per video. Put the date in frame 0 for dated events (total solar eclipse 2 Aug 2027, totality up to 6 min 23 s) [YT Help 16558238; NASA GSFC]
- Separate recommendation systems per format; no evidence Shorts hurt long form; cross-format watching is uncommon. Build the bridge yourself [YT Help 16559651; YT blog 2025-05-06]
- Related video on a Short can target a video, a Short or a live stream; needs advanced features; target must be public or unlisted, so link the long video only once it is public. Expect few clicks: measure our own yield (long video's "Shorts" traffic / linked Shorts' views) (to test) [YT Help 14075157; YT blog 2026-07-14]
- Long-video end screen: last 5-20 s, video >= 25 s, up to 4 elements at 16:9, not on made-for-kids; judge by "End screen element click rate" [YT Help 6388789] (these numbers are what YouTube allows; what we use is 2 elements, one video + subscribe, over a calm picture, and the click rate read WITH the retention at the outro: references/long-video.md 5)
- Test & Compare: up to 3 titles and/or thumbnails, winner by watch-time share, up to 2 weeks, desktop Studio; a Premiere becomes eligible after it ends [YT Help 13861714]
- Changing a title or thumbnail is advised when CTR is low and impressions are below usual; never change what is working [YT Help 16559651, 141805]
- Before the first long video, read Audience > "Formats your viewers watch on YouTube" (last 28 days) [YT Help 9314416]

## Also found by the sceptic (not in the first note)
- Shorts views have counted every play and replay since 2025-03-31, and since Nov 2026 views include TV co-view estimates (Studio shows a 'Co-view rate'). Every stay rate computed as engaged/views is therefore biased low for loop-heavy Shorts. The 80k hit's 'only 37.5% stay' may be an artifact: re-read Studio's own Stayed to watch figure.
- The note's checklist line 'never retitle an underperformer' contradicts YouTube Help 16559651/141805. Those pages advise changing the title or thumbnail when CTR is low and impressions are below usual, and say only 'don't change what's working'.
- Help 141805 lists 'Uploading less frequently than usual' as a common cause of lower Home/Suggested traffic, and says audiences need to 'warm up' after a break. This bears directly on the 1 Short/day vs render-cadence plan.
- Test & Compare now tests up to 3 titles and/or thumbnails, picks the winner by watch-time share, runs up to 2 weeks and is set up in desktop Studio only. Premieres become eligible after they end; made-for-kids, mature and private videos are excluded. The skill file still says 'thumbnails' and 'not for Premieres'. (history: references/long-video.md 5 now says "titles and/or thumbnails" and "Premieres qualify after they end")
- Help 16559651: one weak video does not penalise the channel, but if the same viewers repeatedly stop watching your videos, long-term channel performance can fall. For audience size use 'Unique viewers', not subscribers.

## Exercises (pass or fail from one picture)
- E1 Decay chart: Curve within +-15% of >=80% of post-peak days; floor shown as a labelled number; half-life printed in days
- E2 Niche scatter: Every value matches the note's table; our dot highlighted; template channels visibly above the varied ones
- E3 Checklist with numbers: No item ticked without a number
