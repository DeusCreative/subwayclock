# Subway Clock updates

Every Subway Clock by DEUS looks here for new versions. The patch notes page is `index.html`.

- `latest.json`: the newest version, its file, its size and SHA-256, and what's new
- `subwayclock-N.bin`: the update files (the last three)
- `releases.json`: the patch notes, newest first, in English and Korean

To ship a version, add its notes to the top of `releases.json`, run `python3 ship.py <update file>`, then commit and push to `main`. Clocks offer it the next time they check. Nothing installs until the owner taps the button in the app.
