from core.runtime.runtime import Runtime


class Doctor:

    def run(self):

        runtime = Runtime()

        checks = [

            ("Runtime", runtime),

            ("Config", runtime.get("config")),

            ("Logger", runtime.get("logger")),

            ("Storage", runtime.get("storage")),

            ("Memory", runtime.get("memory")),

            ("AI Engine", runtime.get("ai")),

            ("Prompt Engine", runtime.get("prompt")),

            ("Kernel", runtime.get("kernel"))

        ]

        passed = 0

        print()

        print("=========================================")
        print("        AICOS HEALTH CHECK")
        print("=========================================")
        print()

        for name, service in checks:

            if service is None:

                print(f"[FAIL] {name}")

            else:

                print(f"[ OK ] {name}")

                passed += 1

        print()

        print(f"Health Score : {passed} / {len(checks)}")

        print()

        if passed == len(checks):

            print("System Ready")

        else:

            print("System Has Problems")

        print()