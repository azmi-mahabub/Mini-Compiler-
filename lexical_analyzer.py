import re


class LexicalAnalyzer:

    def __init__(self):

        self.keywords = []
        self.identifiers = []
        self.constants = []

        self.arithmetic = []
        self.logical = []

        self.punctuation = []
        self.parenthesis = []

    def analyze(self, code):

        # REMOVE COMMENTS
        code = re.sub(r'//.*', '', code)
        code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)

        tokens = re.findall(
            r'==|!=|>=|<=|[A-Za-z_][A-Za-z0-9_]*|\d+|[+\-*/=<>;,(){}[\]]',
            code
        )

        keywords = {
            'int',
            'float',
            'if',
            'else',
            'while',
            'for',
            'print',
            'void'
        }

        arithmetic_ops = {
            '+',
            '-',
            '*',
            '/',
            '='
        }

        logical_ops = {
            '>',
            '<',
            '>=',
            '<=',
            '==',
            '!='
        }

        punctuation = {
            ';',
            ','
        }

        parenthesis = {
            '(',
            ')',
            '{',
            '}',
            '[',
            ']'
        }

        for token in tokens:

            # KEYWORD
            if token in keywords:

                if token not in self.keywords:
                    self.keywords.append(token)

            # IDENTIFIER
            elif re.match(r'^[A-Za-z_][A-Za-z0-9_]*$', token):

                if token not in self.identifiers:
                    self.identifiers.append(token)

            # CONSTANT
            elif re.match(r'^\d+$', token):

                if token not in self.constants:
                    self.constants.append(token)

            # ARITHMETIC
            elif token in arithmetic_ops:

                if token not in self.arithmetic:
                    self.arithmetic.append(token)

            # LOGICAL
            elif token in logical_ops:

                if token not in self.logical:
                    self.logical.append(token)

            # PUNCTUATION
            elif token in punctuation:

                if token not in self.punctuation:
                    self.punctuation.append(token)

            # PARENTHESIS
            elif token in parenthesis:

                if token not in self.parenthesis:
                    self.parenthesis.append(token)

        result = ""

        result += f"Keyword ({len(self.keywords)}): "
        result += ", ".join(self.keywords) + "\n\n"

        result += f"Identifier ({len(self.identifiers)}): "
        result += ", ".join(self.identifiers) + "\n\n"

        result += f"Constant ({len(self.constants)}): "
        result += ", ".join(self.constants) + "\n\n"

        result += f"Arithmetic Operator ({len(self.arithmetic)}): "
        result += ", ".join(self.arithmetic) + "\n\n"

        result += f"Logical Operator ({len(self.logical)}): "
        result += ", ".join(self.logical) + "\n\n"

        result += f"Punctuation ({len(self.punctuation)}): "
        result += ", ".join(self.punctuation) + "\n\n"

        result += f"Parenthesis ({len(self.parenthesis)}): "
        result += ", ".join(self.parenthesis)

        return result