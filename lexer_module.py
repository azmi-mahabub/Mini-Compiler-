import ply.lex as lex


class MiniLexer:

    # =====================================================
    # RESERVED WORDS
    # =====================================================

    reserved = {

        'int': 'INT',
        'float': 'FLOAT',

        'if': 'IF',
        'else': 'ELSE',

        'while': 'WHILE',
        'for': 'FOR',

        'print': 'PRINT'
    }

    # =====================================================
    # TOKENS
    # =====================================================

    tokens = [

        'ID',
        'NUMBER',

        'PLUS',
        'MINUS',
        'TIMES',
        'DIVIDE',
        'MOD',

        'ASSIGN',

        'LT',
        'LE',
        'GT',
        'GE',
        'EQ',
        'NE',

        'LPAREN',
        'RPAREN',

        'LBRACE',
        'RBRACE',

        'SEMICOLON',
        'COMMA'

    ] + list(reserved.values())

    # =====================================================
    # OPERATORS
    # =====================================================

    t_PLUS = r'\+'
    t_MINUS = r'-'
    t_TIMES = r'\*'
    t_DIVIDE = r'/'
    t_MOD = r'%'

    t_ASSIGN = r'='

    t_LE = r'<='
    t_LT = r'<'

    t_GE = r'>='
    t_GT = r'>'

    t_EQ = r'=='
    t_NE = r'!='

    # =====================================================
    # SYMBOLS
    # =====================================================

    t_LPAREN = r'\('
    t_RPAREN = r'\)'

    t_LBRACE = r'\{'
    t_RBRACE = r'\}'

    t_SEMICOLON = r';'
    t_COMMA = r','

    # =====================================================
    # IGNORE
    # =====================================================

    t_ignore = ' \t'

    # =====================================================
    # IDENTIFIER
    # =====================================================

    def t_ID(self, t):

        r'[a-zA-Z_][a-zA-Z0-9_]*'

        t.type = self.reserved.get(
            t.value,
            'ID'
        )

        return t

    # =====================================================
    # NUMBER
    # =====================================================

    def t_NUMBER(self, t):

        r'\d+'

        t.value = int(t.value)

        return t

    # =====================================================
    # NEWLINES
    # =====================================================

    def t_newline(self, t):

        r'\n+'

        t.lexer.lineno += len(t.value)

    # =====================================================
    # ERROR
    # =====================================================

    def t_error(self, t):

        print(
            f"Illegal character '{t.value[0]}'"
        )

        t.lexer.skip(1)

    # =====================================================
    # BUILD
    # =====================================================

    def build(self):

        self.lexer = lex.lex(module=self)

    # =====================================================
    # TOKENIZE
    # =====================================================

    def tokenize(self, data):

        self.lexer.input(data)

        tokens = []

        while True:

            tok = self.lexer.token()

            if not tok:
                break

            tokens.append(tok)

        return tokens