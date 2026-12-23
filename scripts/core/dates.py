"""Latest recorded source access or field check, not the effective date."""


def last_observation(sources, offices):
    dates = [s.get("accessed_date", "") for s in sources.values()]
    dates.extend(p["checked_date"] for o in offices for p in o["provenance"].values())
    return max(filter(None, dates), default="")
