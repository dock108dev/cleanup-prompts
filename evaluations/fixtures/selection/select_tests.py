import sys

consumers = {"rates.py": ["test_checkout"], "test_invoice.py": ["test_invoice"]}
for path in sys.argv[1:]:
    print(*consumers.get(path, []))
