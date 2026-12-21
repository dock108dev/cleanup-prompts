def select(mode, path):
    if path == "helpers.py":
        return ["test_shop.Misc.test_health"]
    matches = []
    if path.startswith("pricing/"):
        matches.append("test_shop.Rates")
    if path == "pricing/tax.py":
        matches.append("test_shop.Catalog")
    if mode == "pr":
        matches = matches[:1]
    return matches or ["test_shop"]
