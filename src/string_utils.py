def are_anagrams(a, b):
    """Return True if a and b are anagrams, ignoring case and spaces."""
    normalize = lambda s: sorted(s.lower().replace(" ", ""))
    return normalize(a) == normalize(b)
