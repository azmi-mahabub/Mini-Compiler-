import re


class Executor:

    def __init__(self):

        self.variables = {}
        self.output = ""

    # =====================================================
    # MAIN EXECUTE
    # =====================================================

    def execute(self, code):

        self.variables = {}
        self.output = ""

        lines = code.splitlines()

        self.process_lines(lines)

        return self.output

    # =====================================================
    # PROCESS MULTIPLE LINES
    # =====================================================

    def process_lines(self, lines):

        i = 0

        while i < len(lines):

            line = lines[i].strip()

            # ==========================================
            # EMPTY LINE
            # ==========================================

            if line == "":

                i += 1
                continue

            # ==========================================
            # SKIP BRACES
            # ==========================================

            if line == "{" or line == "}":

                i += 1
                continue

            # ==========================================
            # VARIABLE DECLARATION
            # ==========================================

            if line.startswith("int "):

                declaration = line.replace("int", "")
                declaration = declaration.replace(";", "").strip()

                vars_list = declaration.split(",")

                for item in vars_list:

                    item = item.strip()

                    if "=" in item:

                        name, value = item.split("=", 1)

                        name = name.strip()

                        value = self.evaluate(value.strip())

                        self.variables[name] = value

                    else:

                        self.variables[item] = 0

            # ==========================================
            # PRINT
            # ==========================================

            elif line.startswith("print"):

                start = line.find("(")
                end = line.rfind(")")

                if start != -1 and end != -1:

                    expr = line[start + 1:end]

                    value = self.evaluate(expr)

                    self.output += str(value) + "\n"

            # ==========================================
            # FOR LOOP
            # ==========================================

            elif line.startswith("for"):

                match = re.search(
                    r'for\s*\((.*?)\)',
                    line
                )

                if match:

                    inside = match.group(1)

                    parts = inside.split(";")

                    if len(parts) == 3:

                        init = parts[0].strip()
                        condition = parts[1].strip()
                        increment = parts[2].strip()

                        # INITIALIZE
                        self.process_statement(init)

                        # MOVE TO {
                        i += 1

                        block = []

                        brace_count = 1

                        while i < len(lines):

                            current = lines[i].strip()

                            if current == "{":

                                brace_count += 1

                            elif current == "}":

                                brace_count -= 1

                                if brace_count == 0:
                                    break

                            block.append(lines[i])

                            i += 1

                        # EXECUTE LOOP
                        loop_safety = 0

                        while self.evaluate_condition(condition):

                            self.process_lines(block)

                            self.process_statement(increment)

                            loop_safety += 1

                            if loop_safety > 1000:
                                break

            # ==========================================
            # WHILE LOOP
            # ==========================================

            elif line.startswith("while"):

                match = re.search(
                    r'while\s*\((.*?)\)',
                    line
                )

                if match:

                    condition = match.group(1)

                    i += 1

                    block = []

                    brace_count = 1

                    while i < len(lines):

                        current = lines[i].strip()

                        if current == "{":

                            brace_count += 1

                        elif current == "}":

                            brace_count -= 1

                            if brace_count == 0:
                                break

                        block.append(lines[i])

                        i += 1

                    loop_safety = 0

                    while self.evaluate_condition(condition):

                        self.process_lines(block)

                        loop_safety += 1

                        if loop_safety > 1000:
                            break

            # ==========================================
            # IF ELSE CONDITION
            # ==========================================

            elif line.startswith("if"):

                match = re.search(
                    r'if\s*\((.*?)\)',
                    line
                )

                if match:

                    condition = match.group(1)

                    # MOVE TO NEXT LINE
                    i += 1

                    # SKIP {
                    if i < len(lines) and lines[i].strip() == "{":
                        i += 1

                    # =========================
                    # COLLECT IF BLOCK
                    # =========================

                    if_block = []

                    while i < len(lines):

                        current = lines[i].strip()

                        if current == "}":
                            break

                        if_block.append(lines[i])

                        i += 1

                    # =========================
                    # CHECK FOR ELSE
                    # =========================

                    else_block = []

                    next_index = i + 1

                    if next_index < len(lines):

                        next_line = lines[next_index].strip()

                        if next_line == "else":

                            i = next_index + 1

                            # SKIP {
                            if i < len(lines) and lines[i].strip() == "{":
                                i += 1

                            while i < len(lines):

                                current = lines[i].strip()

                                if current == "}":
                                    break

                                else_block.append(lines[i])

                                i += 1

                    # =========================
                    # EXECUTE
                    # =========================

                    if self.evaluate_condition(condition):

                        self.process_lines(if_block)

                    else:

                        self.process_lines(else_block)

            # ==========================================
            # ASSIGNMENT
            # ==========================================

            elif "=" in line and "==" not in line:

                line = line.replace(";", "")

                name, expr = line.split("=", 1)

                name = name.strip()
                expr = expr.strip()

                self.variables[name] = self.evaluate(expr)

            i += 1

    # =====================================================
    # PROCESS SINGLE STATEMENT
    # =====================================================

    def process_statement(self, statement):

        statement = statement.strip()

        if "=" in statement:

            name, expr = statement.split("=", 1)

            name = name.strip()
            expr = expr.strip()

            self.variables[name] = self.evaluate(expr)

    # =====================================================
    # EVALUATE EXPRESSION
    # =====================================================

    def evaluate(self, expr):

        for var in self.variables:

            expr = re.sub(
                rf'\b{var}\b',
                str(self.variables[var]),
                expr
            )

        try:

            return eval(expr)

        except:

            return 0

    # =====================================================
    # EVALUATE CONDITION
    # =====================================================

    def evaluate_condition(self, condition):

        for var in self.variables:

            condition = re.sub(
                rf'\b{var}\b',
                str(self.variables[var]),
                condition
            )

        try:

            return eval(condition)

        except:

            return False