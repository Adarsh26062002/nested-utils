# Lives under build/ inside nested-utils.
# Must be INCLUDED: Vision_CENTRAL's own build/** rule must not leak into this
# nested submodule (each .blitzyignore is scoped to the directory that declares it).
def generated():
    return "nested-utils/build: included (proves no cross-submodule leak)"
