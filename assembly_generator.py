import re


class AssemblyGenerator:

    def __init__(self):

        self.code = []

    # =========================================
    # GENERATE ASSEMBLY
    # =========================================

    def generate(self, source_code):

        self.code = []

        lines = source_code.splitlines()

        for line in lines:

            line = line.strip()

            if not line:
                continue

            # a = b + c;
            match = re.match(
                r'(\w+)\s*=\s*(\w+)\s*([\+\-\*/])\s*(\w+)\s*;',
                line
            )

            if match:

                result = match.group(1)
                arg1 = match.group(2)
                op = match.group(3)
                arg2 = match.group(4)

                self.code.append(f"MOV AX, {arg1}")

                if op == "+":
                    self.code.append(f"ADD AX, {arg2}")

                elif op == "-":
                    self.code.append(f"SUB AX, {arg2}")

                elif op == "*":
                    self.code.append(f"MUL {arg2}")

                elif op == "/":
                    self.code.append(f"DIV {arg2}")

                self.code.append(f"MOV {result}, AX")

                continue

            # Simple assignment
            match2 = re.match(
                r'(\w+)\s*=\s*(\w+)\s*;',
                line
            )

            if match2:

                left = match2.group(1)
                right = match2.group(2)

                self.code.append(f"MOV AX, {right}")
                self.code.append(f"MOV {left}, AX")

        return self.code