class SecurityTestFramework:

    def __init__(self):
        self.tests = []

    def register(self, name, status):

        result = {
            "test": name,
            "status": status
        }

        self.tests.append(result)

        return {
            "status": "security_test_registered",
            "result": result
        }


    def summary(self):

        passed = len(
            [
                test for test in self.tests
                if test["status"] == "PASS"
            ]
        )

        return {
            "status": "security_testing_ready",
            "total_tests": len(self.tests),
            "passed": passed
        }
