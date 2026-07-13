"""
tests/run_tests.py
"""

import unittest

loader = unittest.TestLoader()

suite = unittest.TestSuite()

modules = [

    "tests.terstArthematic",
    "tests.testScientific",
    "tests.testalgebra",
    "tests.matrixTest",
    "tests.statTest",
    "tests.graphTest",
    "tests.financeTest",
    "tests.converterTest",
    "tests.numberTheoryTest",
    "tests.advMathTest",
    "tests.testHistory",
    "tests.testDashboard",
    "tests.testsexporter"

]

for module in modules:

    try:

        suite.addTests(

            loader.loadTestsFromName(module)

        )

    except Exception as e:

        print(f"Unable to load {module}: {e}")

runner = unittest.TextTestRunner(

    verbosity=2

)

result = runner.run(suite)

print("\n")

print("=" * 60)

print(" Scientific Calculator Test Report ")

print("=" * 60)

print(f"Tests Run : {result.testsRun}")
print(f"Failures  : {len(result.failures)}")
print(f"Errors    : {len(result.errors)}")
print(f"Skipped   : {len(result.skipped)}")

if result.wasSuccessful():

    print("\n🎉 ALL TESTS PASSED")

else:

    print("\n❌ SOME TESTS FAILED")

print("=" * 60)