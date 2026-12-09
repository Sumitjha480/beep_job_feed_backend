# job-feed-starter (practice repo for a hiring task)


A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `python -m pip install pytest && python -m pytest -q`. See `ISSUE.md` for the assignment details.


Run the backend: from this directory, use `python -m jobfeed.server`. It listens on
`http://127.0.0.1:8000/jobs`. Optional query parameters are `city`, `q` (a title
substring), and `fresher_only=false` to include all experience levels. Results are
deduplicated and sorted by `posted_on`, newest first.



