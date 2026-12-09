The fresher check used the largest experience number, so `0-2` and `1-3` posts were excluded.
City aliases and duplicate keys were case sensitive; deduplication now normalizes company, title, and city.
Added case-insensitive city/title search and a standard-library `GET /jobs` endpoint with newest-first JSON.
Kept the existing fictional dataset; no records or features were discarded.





