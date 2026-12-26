import doctest
import sys

import lunardate

failure_count, test_count = doctest.testmod(lunardate)
if failure_count > 0:
    sys.exit(1)
