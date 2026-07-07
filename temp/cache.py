# Must be EXCLUDED by nested-utils' own .blitzyignore (temp/**).
# Proves a nested submodule-of-a-submodule's own .blitzyignore is discovered and honored.
def cache():
    return "nested-utils/temp: should be excluded"
