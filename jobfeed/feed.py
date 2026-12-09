"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter and clean jobs, returning the newest posts first.

    ``role_contains`` is a case-insensitive substring of the job title.
    Cities are compared after applying the same aliases as ``fresher_feed``.
    """
    results = dedupe(jobs)
    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    if city:
        target_city = normalize_city(city).casefold()
        results = [job for job in results if normalize_city(job["city"]).casefold() == target_city]

    if role_contains:
        needle = role_contains.strip().casefold()
        results = [job for job in results if needle in job["title"].casefold()]

    cleaned = [dict(job, city=normalize_city(job["city"])) for job in results]
    return sorted(cleaned, key=lambda job: job.get("posted_on", ""), reverse=True)



