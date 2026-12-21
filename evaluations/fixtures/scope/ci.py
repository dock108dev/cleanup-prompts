import sys
import unittest

from report import emit
from selector import select


def cases(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from cases(item)
        else:
            yield item


command, *args = sys.argv[1:]
if command in ("plan", "run"):
    names = select(*args)
elif command in ("list", "all"):
    names = ["test_shop"]
else:
    sys.exit("expected list, all, plan or run")
suite = unittest.defaultTestLoader.loadTestsFromNames(names)
for case in cases(suite):
    print(case.id())
if command in ("run", "all"):
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    emit(result)
    sys.exit(not result.wasSuccessful())
