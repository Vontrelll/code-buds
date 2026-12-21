# Phase 1 Day 4: Weekly Repeating Events (Sat Dec 19, 2026)

Read `day4-teach.md` first.

About 3 hours. You write every line. No AI.

## The big picture
Your family app pulls every kid's schedule into one weekly view. TeamSnap, GameChanger, and school calendars export those schedules as `.ics` files. `ics-import` reads those files and turns them into clean events.

## Today's piece
Turn each weekly repeating event into one event for each week it happens, skip the cancelled weeks, and return every event and occurrence sorted by when it happens.

## New words
- **`RRULE`**: a line that says how an event repeats.
- **occurrence**: one single time a repeating event happens.
- **`COUNT`**: the total number of occurrences, including the first.
- **`UNTIL`**: the last allowed start of a repeating event.
- **`INTERVAL`**: how many weeks apart the occurrences are. Missing means 1.
- **`EXDATE`**: a line that lists cancelled starts.
- **`dataclasses.replace`**: makes a copy of a dataclass object with some fields changed.

## 1. Set up
1. In `~/Desktop/code-buds`, run `git switch main`, then `git pull`.
2. Create and switch to the branch: `git switch -c phase1-day4`.
3. Check you're on it: `git branch`.
4. Make the folder `phase1/day4/`.
5. Copy your Day 3 code and tests: `cp phase1/day3/ics_import.py phase1/day4/` and `cp phase1/day3/test_ics_import.py phase1/day4/`.
6. Copy the Day 3 samples: `cp phase1/day3/sample.ics phase1/day3/real.ics phase1/day3/empty.ics phase1/day3/zones.ics phase1/day4/`.
7. Save the new sample below as `phase1/day4/repeats.ics`.
8. Edit only the files in `phase1/day4/`.
9. Run Python with `./.venv/bin/python3` from the repo root (or `python3` while the venv is active).

New sample file `repeats.ics`:
```text
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//OneFit//Family Calendar//EN
BEGIN:VEVENT
UID:practice-1
SUMMARY:Maya soccer practice
DTSTART;TZID=America/Chicago:20261215T160000
DTEND;TZID=America/Chicago:20261215T171500
RRULE:FREQ=WEEKLY;COUNT=4
EXDATE;TZID=America/Chicago:20261222T160000
END:VEVENT
BEGIN:VEVENT
UID:piano-2
SUMMARY:Leo piano lesson
DTSTART:20261216T153000
DTEND:20261216T161500
END:VEVENT
BEGIN:VEVENT
UID:break-3
SUMMARY:Winter break
DTSTART;VALUE=DATE:20261221
DTEND;VALUE=DATE:20261222
RRULE:FREQ=WEEKLY;COUNT=2
END:VEVENT
BEGIN:VEVENT
UID:library-8
SUMMARY:Leo library visit
DTSTART;TZID=America/Chicago:20270104T150000
DTEND;TZID=America/Chicago:20270104T160000
RRULE:FREQ=WEEKLY
END:VEVENT
BEGIN:VEVENT
UID:call-6
SUMMARY:Grandma video call
DTSTART;TZID=America/Chicago:20270109T100000
DTEND;TZID=America/Chicago:20270109T103000
RRULE:FREQ=WEEKLY;INTERVAL=2;COUNT=3
EXDATE;TZID=America/Chicago:20270123T100000
END:VEVENT
BEGIN:VEVENT
UID:swim-4
SUMMARY:Ava swim team
DTSTART;TZID=America/Chicago:20270302T180000
DTEND;TZID=America/Chicago:20270302T190000
RRULE:FREQ=WEEKLY;UNTIL=20270323T230000Z
END:VEVENT
END:VCALENDAR
```

What the sample contains:
1. Maya soccer practice repeats weekly, 4 times, and Dec 22 is cancelled.
2. Leo piano lesson does not repeat.
3. Winter break is an all-day event that repeats weekly, 2 times.
4. Leo library visit repeats weekly with no end.
5. Grandma video call repeats every 2 weeks, 3 times, and Jan 23 is cancelled.
6. Ava swim team repeats weekly until March 23, 2027, 11:00 PM UTC, which is exactly its March 23 start. It crosses the March 14 clock change.

## 2. Build

### Step 1: Read the RRULE and EXDATE lines
1. While reading each event, keep its `RRULE` value, if it has one.
2. Keep every cancelled start from its `EXDATE` lines, if it has any. One `EXDATE` line can list several starts separated by commas.
3. An event with no `RRULE` still works exactly as on Day 3.
4. Split the `RRULE` value into its settings: `FREQ`, `COUNT`, `UNTIL`, and `INTERVAL`.
5. Today's files only use `FREQ=WEEKLY`. You do not need to handle `BYDAY` or other frequencies.

*Purpose: before you can expand a repeat, your reader has to keep the rule and the cancelled dates for each event.*

### Step 2: Expand weekly repeats that end with COUNT
1. An event with `RRULE` and `COUNT=n` becomes `n` occurrences, and the first occurrence counts.
2. Each occurrence is its own `Event`, with the same summary, `all_day`, and `tzid`, and with its own start and end.
3. Occurrence number `k` (starting at 0) starts `k` times `INTERVAL` weeks after the first start. Move the end by the same amount.
4. A missing `INTERVAL` means 1.
5. Keep the same clock time in the event's own zone.
6. Sample: Maya soccer practice, `COUNT=4`, gives starts on Tue Dec 15, Tue Dec 22, Tue Dec 29, and Tue Jan 5, all at 4:00 PM Chicago, before cancelled dates are removed.
7. Sample: Winter break, all-day, `COUNT=2`, gives starts on the dates Mon Dec 21 and Mon Dec 28.

*Purpose: the weekly view needs each week's practice as its own event.*

### Step 3: Expand weekly repeats that end with UNTIL
1. An event with `UNTIL` repeats until an occurrence would start after `UNTIL`.
2. An occurrence that starts at exactly `UNTIL` is kept.
3. `UNTIL` ending in `Z` is in UTC. Turn it into an aware datetime and compare moments.
4. Sample: Ava swim team gives starts on Tue Mar 2, Tue Mar 9, Tue Mar 16, and Tue Mar 23, 2027, all at 6:00 PM Chicago.

*Purpose: some repeats end on a date instead of after a number of times.*

### Step 4: Limit weekly repeats with no end
1. A weekly `RRULE` with no `COUNT` and no `UNTIL` becomes exactly 8 occurrences, including the first.
2. Sample: Leo library visit gives starts on Mon Jan 4, Jan 11, Jan 18, Jan 25, Feb 1, Feb 8, Feb 15, and Feb 22, 2027, all at 3:00 PM Chicago.

*Purpose: a repeat with no end would never stop, so the reader needs a fixed limit.*

### Step 5: Remove cancelled occurrences
1. Turn each `EXDATE` start into the same kind of object as the event's start: an aware datetime for a timed event, or a date for an all-day event.
2. Use the `EXDATE` line's own `TZID`, `Z`, or date-only form, the same way you read `DTSTART` on Day 3.
3. Leave out any occurrence whose start matches a cancelled start.
4. A cancelled occurrence still counts toward `COUNT` or `UNTIL`. Do not add an extra occurrence to replace it.
5. Sample: Maya's Dec 22 occurrence is removed, so Maya has 3 occurrences.
6. Sample: Grandma's Jan 23 occurrence is removed, so Grandma has 2 occurrences.

*Purpose: the family should not see a practice that was cancelled.*

### Step 6: Return everything in time order
1. `read_ics` returns one-time events and every kept occurrence in one list.
2. The list is sorted from earliest start to latest start, with the same sorting rule as Day 3.
3. Events that start at the same moment keep the order they were added.
4. Update `main` so it reads `repeats.ics` and prints one line per event, as on Day 3.
5. Importing the file still prints nothing.

*Purpose: occurrences of different events fall between each other, so the full list must be sorted again.*

### Step 7: Expected results
1. Sample input: `repeats.ics`
2. Expected output: a list of 20 Events in this order. Each line is summary, start, end.
   - `"Maya soccer practice"`, Tue Dec 15 2026 4:00 PM Chicago, 5:15 PM
   - `"Leo piano lesson"`, Wed Dec 16 2026 3:30 PM Chicago, 4:15 PM
   - `"Winter break"`, date Mon Dec 21 2026, date Tue Dec 22 2026
   - `"Winter break"`, date Mon Dec 28 2026, date Tue Dec 29 2026
   - `"Maya soccer practice"`, Tue Dec 29 2026 4:00 PM Chicago, 5:15 PM
   - `"Leo library visit"`, Mon Jan 4 2027 3:00 PM Chicago, 4:00 PM
   - `"Maya soccer practice"`, Tue Jan 5 2027 4:00 PM Chicago, 5:15 PM
   - `"Grandma video call"`, Sat Jan 9 2027 10:00 AM Chicago, 10:30 AM
   - `"Leo library visit"`, Mon Jan 11 2027 3:00 PM Chicago, 4:00 PM
   - `"Leo library visit"`, Mon Jan 18 2027 3:00 PM Chicago, 4:00 PM
   - `"Leo library visit"`, Mon Jan 25 2027 3:00 PM Chicago, 4:00 PM
   - `"Leo library visit"`, Mon Feb 1 2027 3:00 PM Chicago, 4:00 PM
   - `"Grandma video call"`, Sat Feb 6 2027 10:00 AM Chicago, 10:30 AM
   - `"Leo library visit"`, Mon Feb 8 2027 3:00 PM Chicago, 4:00 PM
   - `"Leo library visit"`, Mon Feb 15 2027 3:00 PM Chicago, 4:00 PM
   - `"Leo library visit"`, Mon Feb 22 2027 3:00 PM Chicago, 4:00 PM
   - `"Ava swim team"`, Tue Mar 2 2027 6:00 PM Chicago, 7:00 PM
   - `"Ava swim team"`, Tue Mar 9 2027 6:00 PM Chicago, 7:00 PM
   - `"Ava swim team"`, Tue Mar 16 2027 6:00 PM Chicago, 7:00 PM
   - `"Ava swim team"`, Tue Mar 23 2027 6:00 PM Chicago, 7:00 PM
3. `zones.ics` still returns the same 6 events as Day 3, in the same order.
4. `real.ics` still returns the same 4 events, and `sample.ics` still returns the same 3 events.
5. Edge cases that still work: a missing file returns `[]`, and an empty file returns `[]`.

*Purpose: this is the check that repeating events expand correctly and did not break Days 1 to 3.*

### Step 8: Tests
1. In `phase1/day4/test_ics_import.py`, keep the 12 Day 3 tests.
2. Add a fixture that reads `repeats.ics` and returns the list of Events.
3. Add at least 5 new tests that use the fixture:
   - `repeats.ics` returns 20 events.
   - The summaries come back in the order in Step 7 item 2.
   - Maya soccer practice appears 3 times, and none of them starts on Dec 22, 2026.
   - Ava swim team's Mar 16, 2027 occurrence starts at 6:00 PM Chicago time.
   - Both Winter break starts are `date` objects, not `datetime` objects.
4. Use paths that work when pytest runs from the repo root or from `phase1/day4`.

*Purpose: the tests prove the repeats, the cancelled dates, and the clock change, and they catch it if a later change breaks them.*

## 3. Check it passes
1. `./.venv/bin/python3 phase1/day4/ics_import.py` prints 20 events in the Step 7 order.
2. `PYTHONPATH=phase1/day4 ./.venv/bin/python3 -c "import ics_import"` prints nothing.
3. From the repo root, `./.venv/bin/python3 -m pytest phase1/day4` shows at least `17 passed`.
4. `cd phase1/day4`, then `../../.venv/bin/python3 -m pytest` also shows at least `17 passed`. Then `cd ../..`.
5. From the repo root, `./.venv/bin/python3 -m pytest phase1/day3` still shows `12 passed`.
6. Rename `repeats.ics` for a moment and run your reader on it: it returns `[]` without crashing. Rename it back.

## 4. Commit, push, and open the PR
1. `git status` to see your changed files.
2. `git add phase1/day4`
3. `git status` again. Only `phase1/day4` files should be under "to be committed".
4. `git commit -m "Phase 1 Day 4: weekly RRULE expansion, UNTIL, INTERVAL, EXDATE"`
5. `git push -u origin phase1-day4`
6. On GitHub, open a pull request from `phase1-day4` into `main`.
7. Merge the pull request on GitHub.
8. Back on your Mac: `git switch main`, then `git pull`.

## 5. How to submit
1. Tell me the PR is merged and give me the PR number or link.
2. Paste the output of `./.venv/bin/python3 -m pytest phase1/day4`.
3. Paste the output of `./.venv/bin/python3 phase1/day4/ics_import.py`.
4. Send "stop" when you finish so I can log your time.

## If you get stuck
Struggle for 10 minutes first, then ask. You'll get hints and questions, never finished code. Formatting doesn't count toward grades.
