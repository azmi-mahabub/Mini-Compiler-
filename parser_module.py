import ply.yacc as yacc
from lexer_module import MiniLexer


class MiniParser:

    tokens = MiniLexer.tokens

    precedence = (
        ('left', 'PLUS', 'MINUS'),
        ('left', 'TIMES', 'DIVIDE', 'MOD'),
        ('nonassoc', 'LT', 'LE', 'GT', 'GE', 'EQ', 'NE'),
    )

    def __init__(self, symtab, ic):

        self.symtab = symtab

        self.ic = ic

        self.errors = []

    # =====================================================
    # PROGRAM
    # =====================================================

    def p_program(self, p):

        '''
        program : statement_list
        '''

    # =====================================================
    # STATEMENTS
    # =====================================================

    def p_statement_list_single(self, p):

        '''
        statement_list : statement
        '''

    def p_statement_list_multi(self, p):

        '''
        statement_list : statement_list statement
        '''

    # =====================================================
    # STATEMENT
    # =====================================================

    def p_statement(self, p):

        '''
        statement : declaration SEMICOLON
                  | assignment SEMICOLON
                  | print_stmt SEMICOLON
                  | while_stmt
                  | for_stmt
                  | block
        '''

    # =====================================================
    # BLOCK
    # =====================================================

    def p_block(self, p):

        '''
        block : LBRACE statement_list RBRACE
        '''

    # =====================================================
    # DECLARATION
    # =====================================================

    def p_declaration(self, p):

        '''
        declaration : INT ID
        '''

        self.symtab.add_symbol(
            p[2],
            p[1]
        )

    # =====================================================
    # ASSIGNMENT
    # =====================================================

    def p_assignment(self, p):

        '''
        assignment : ID ASSIGN expression
        '''

        self.ic.emit(
            '=',
            arg1=p[3],
            arg2=None,
            res=p[1]
        )

    # =====================================================
    # PRINT
    # =====================================================

    def p_print_stmt(self, p):

        '''
        print_stmt : PRINT LPAREN expression RPAREN
        '''

        self.ic.emit(
            'print',
            arg1=p[3],
            arg2=None,
            res=None
        )

    # =====================================================
    # WHILE
    # =====================================================

    def p_while_stmt(self, p):

        '''
        while_stmt : WHILE LPAREN expression RPAREN block
        '''

        start = self.ic.new_label()

        end = self.ic.new_label()

        self.ic.emit(
            'label',
            res=start
        )

        self.ic.emit(
            'if_false',
            arg1=p[3],
            res=end
        )

        self.ic.emit(
            'goto',
            res=start
        )

        self.ic.emit(
            'label',
            res=end
        )

    # =====================================================
    # FOR
    # =====================================================

    def p_for_stmt(self, p):

        '''
        for_stmt : FOR LPAREN assignment SEMICOLON expression SEMICOLON assignment RPAREN block
        '''

        start = self.ic.new_label()

        end = self.ic.new_label()

        self.ic.emit(
            'label',
            res=start
        )

        self.ic.emit(
            'if_false',
            arg1=p[5],
            res=end
        )

        self.ic.emit(
            'goto',
            res=start
        )

        self.ic.emit(
            'label',
            res=end
        )

    # =====================================================
    # EXPRESSIONS
    # =====================================================

    def p_expression_binop(self, p):

        '''
        expression : expression PLUS expression
                   | expression MINUS expression
                   | expression TIMES expression
                   | expression DIVIDE expression
                   | expression MOD expression
        '''

        temp = self.ic.new_temp()

        self.ic.emit(
            p[2],
            arg1=p[1],
            arg2=p[3],
            res=temp
        )

        p[0] = temp

    # =====================================================
    # RELATIONAL
    # =====================================================

    def p_expression_relop(self, p):

        '''
        expression : expression LT expression
                   | expression LE expression
                   | expression GT expression
                   | expression GE expression
                   | expression EQ expression
                   | expression NE expression
        '''

        temp = self.ic.new_temp()

        self.ic.emit(
            p[2],
            arg1=p[1],
            arg2=p[3],
            res=temp
        )

        p[0] = temp

    # =====================================================
    # GROUP
    # =====================================================

    def p_expression_group(self, p):

        '''
        expression : LPAREN expression RPAREN
        '''

        p[0] = p[2]

    # =====================================================
    # NUMBER
    # =====================================================

    def p_expression_number(self, p):

        '''
        expression : NUMBER
        '''

        p[0] = p[1]

    # =====================================================
    # IDENTIFIER
    # =====================================================

    def p_expression_id(self, p):

        '''
        expression : ID
        '''

        p[0] = p[1]

    # =====================================================
    # ERROR
    # =====================================================

    def p_error(self, p):

        if p:

            self.errors.append(
                f"Syntax error at '{p.value}'"
            )

        else:

            self.errors.append(
                "Syntax error at EOF"
            )

    # =====================================================
    # BUILD
    # =====================================================

    def build(self):

        self.parser = yacc.yacc(
            module=self
        )

    # =====================================================
    # PARSE
    # =====================================================

    def parse(self, data):

        self.errors = []

        result = self.parser.parse(data)

        return result, self.errors