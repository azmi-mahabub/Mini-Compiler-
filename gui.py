import tkinter as tk
from tkinter import ttk
import re

from lexer_module import MiniLexer
from parser_module import MiniParser
from executor import Executor
from symbol_table import SymbolTable
from intermediate_code import IntermediateCode
from lexical_analyzer import LexicalAnalyzer


class CompilerGUI:

    def __init__(self, root):

        self.root = root

        self.root.title("Mini Compiler IDE")

        self.root.geometry("1400x800")

        self.dark_mode = True

        # ============================================
        # COMPILER MODULES
        # ============================================

        self.lexer = MiniLexer()

        self.symtab = SymbolTable()

        self.ic = IntermediateCode()

        self.parser = MiniParser(
            self.symtab,
            self.ic
        )

        self.parser.build()

        self.executor = Executor()

        self.create_ui()

    # =====================================================
    # CREATE UI
    # =====================================================

    def create_ui(self):

        bg = "#111111"

        self.main_frame = tk.Frame(
            self.root,
            bg=bg
        )

        self.main_frame.pack(
            fill="both",
            expand=True
        )

        # =================================================
        # HEADER
        # =================================================

        self.header = tk.Frame(
            self.main_frame,
            bg=bg
        )

        self.header.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.title_label = tk.Label(
            self.header,
            text="Mini Compiler IDE",
            font=("Consolas", 28, "bold"),
            fg="#B57CFF",
            bg=bg
        )

        self.title_label.pack(
            side="left"
        )

        self.theme_button = tk.Button(
            self.header,
            text="Toggle Theme",
            font=("Consolas", 14, "bold"),
            bg="#444444",
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            command=self.toggle_theme
        )

        self.theme_button.pack(
            side="right"
        )

        # =================================================
        # CONTENT
        # =================================================

        self.content = tk.Frame(
            self.main_frame,
            bg=bg
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # =================================================
        # LEFT PANEL
        # =================================================

        self.left_panel = tk.Frame(
            self.content,
            bg=bg
        )

        self.left_panel.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.editor_label = tk.Label(
            self.left_panel,
            text="Source Code",
            font=("Consolas", 20, "bold"),
            fg="white",
            bg=bg
        )

        self.editor_label.pack(
            anchor="w",
            pady=(0, 10)
        )

        # =================================================
        # EDITOR FRAME
        # =================================================

        self.editor_frame = tk.Frame(
            self.left_panel,
            bg="#1E1E1E"
        )

        self.editor_frame.pack(
            fill="both",
            expand=True
        )

        # =================================================
        # LINE NUMBERS
        # =================================================

        self.line_numbers = tk.Text(
            self.editor_frame,
            width=4,
            bg="#2B2B2B",
            fg="#AAAAAA",
            font=("Consolas", 12),
            bd=0,
            state="disabled"
        )

        self.line_numbers.pack(
            side="left",
            fill="y"
        )

        # =================================================
        # CODE EDITOR
        # =================================================

        self.code_editor = tk.Text(
            self.editor_frame,
            bg="#1E1E1E",
            fg="white",
            insertbackground="white",
            font=("Consolas", 12),
            bd=0,
            undo=True
        )

        self.code_editor.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.code_editor.bind(
            "<KeyRelease>",
            self.highlight_syntax
        )

        # =================================================
        # BUTTON FRAME
        # =================================================

        self.button_frame = tk.Frame(
            self.left_panel,
            bg=bg
        )

        self.button_frame.pack(
            pady=15
        )

        # =================================================
        # COMPILE BUTTON
        # =================================================

        self.compile_button = tk.Button(
            self.button_frame,
            text="⚡ COMPILE",
            font=("Consolas", 14, "bold"),
            bg="#8E44AD",
            fg="white",
            relief="flat",
            padx=30,
            pady=10,
            command=self.compile_code
        )

        self.compile_button.grid(
            row=0,
            column=0,
            padx=10
        )

        # =================================================
        # RUN BUTTON
        # =================================================

        self.run_button = tk.Button(
            self.button_frame,
            text="▶ RUN",
            font=("Consolas", 14, "bold"),
            bg="#1ABC9C",
            fg="white",
            relief="flat",
            padx=30,
            pady=10,
            command=self.run_code
        )

        self.run_button.grid(
            row=0,
            column=1,
            padx=10
        )

        # =================================================
        # CLEAR BUTTON
        # =================================================

        self.clear_button = tk.Button(
            self.button_frame,
            text="🗑 CLEAR",
            font=("Consolas", 14, "bold"),
            bg="#E74C3C",
            fg="white",
            relief="flat",
            padx=30,
            pady=10,
            command=self.clear_all
        )

        self.clear_button.grid(
            row=0,
            column=2,
            padx=10
        )

        # =================================================
        # RIGHT PANEL
        # =================================================

        self.right_panel = tk.Frame(
            self.content,
            bg=bg,
            width=450
        )

        self.right_panel.pack(
            side="right",
            fill="both",
            padx=(20, 0)
        )

        self.output_label = tk.Label(
            self.right_panel,
            text="Compiler Output",
            font=("Consolas", 20, "bold"),
            fg="white",
            bg=bg
        )

        self.output_label.pack(
            anchor="w",
            pady=(0, 10)
        )

        # =================================================
        # NOTEBOOK
        # =================================================

        self.notebook = ttk.Notebook(
            self.right_panel
        )

        self.notebook.pack(
            fill="both",
            expand=True
        )

        # =================================================
        # TOKENS TAB
        # =================================================

        self.token_output = tk.Text(
            self.notebook,
            bg="#1E1E1E",
            fg="white",
            font=("Consolas", 11)
        )

        self.notebook.add(
            self.token_output,
            text="Tokens"
        )

        # =================================================
        # SYMBOL TABLE TAB
        # =================================================

        self.symbol_output = tk.Text(
            self.notebook,
            bg="#1E1E1E",
            fg="white",
            font=("Consolas", 11)
        )

        self.notebook.add(
            self.symbol_output,
            text="Symbol Table"
        )

        # =================================================
        # INTERMEDIATE TAB
        # =================================================

        self.intermediate_output = tk.Text(
            self.notebook,
            bg="#1E1E1E",
            fg="white",
            font=("Consolas", 11)
        )

        self.notebook.add(
            self.intermediate_output,
            text="Intermediate"
        )

        # =================================================
        # ASSEMBLY TAB
        # =================================================

        self.assembly_output = tk.Text(
            self.notebook,
            bg="#1E1E1E",
            fg="white",
            font=("Consolas", 11)
        )

        self.notebook.add(
            self.assembly_output,
            text="Assembly"
        )

        # =================================================
        # PROGRAM OUTPUT TAB
        # =================================================

        self.program_output = tk.Text(
            self.notebook,
            bg="#1E1E1E",
            fg="white",
            font=("Consolas", 11)
        )

        self.notebook.add(
            self.program_output,
            text="Program Output"
        )

        # =================================================
        # ERROR TAB
        # =================================================

        self.error_output = tk.Text(
            self.notebook,
            bg="#1E1E1E",
            fg="red",
            font=("Consolas", 11)
        )

        self.notebook.add(
            self.error_output,
            text="Errors"
        )

        self.update_line_numbers()

    # =====================================================
    # UPDATE LINE NUMBERS
    # =====================================================

    def update_line_numbers(self, event=None):

        lines = self.code_editor.get(
            "1.0",
            "end-1c"
        ).split("\n")

        numbers = "\n".join(
            str(i + 1)
            for i in range(len(lines))
        )

        self.line_numbers.config(
            state="normal"
        )

        self.line_numbers.delete(
            "1.0",
            "end"
        )

        self.line_numbers.insert(
            "1.0",
            numbers
        )

        self.line_numbers.config(
            state="disabled"
        )

    # =====================================================
    # SYNTAX HIGHLIGHTING
    # =====================================================

    def highlight_syntax(self, event=None):

        self.update_line_numbers()

        code = self.code_editor.get(
            "1.0",
            "end-1c"
        )

        # CLEAR OLD TAGS
        for tag in self.code_editor.tag_names():

            self.code_editor.tag_remove(
                tag,
                "1.0",
                "end"
            )

        # ============================================
        # TOKEN COLORS
        # ============================================

        self.code_editor.tag_config(
            "keyword",
            foreground="blue"
        )

        self.code_editor.tag_config(
            "identifier",
            foreground="green"
        )

        self.code_editor.tag_config(
            "constant",
            foreground="white"
        )

        self.code_editor.tag_config(
            "arithmetic",
            foreground="orange"
        )

        self.code_editor.tag_config(
            "logical",
            foreground="purple"
        )

        self.code_editor.tag_config(
            "punctuation",
            foreground="pink"
        )

        self.code_editor.tag_config(
            "parenthesis",
            foreground="yellow"
        )

        # ============================================
        # KEYWORDS
        # ============================================

        keywords = [
            "int",
            "float",
            "if",
            "else",
            "while",
            "for",
            "print"
        ]

        for keyword in keywords:

            start = "1.0"

            while True:

                pos = self.code_editor.search(
                    r'\m' + keyword + r'\M',
                    start,
                    stopindex="end",
                    regexp=True
                )

                if not pos:
                    break

                end = f"{pos}+{len(keyword)}c"

                self.code_editor.tag_add(
                    "keyword",
                    pos,
                    end
                )

                start = end

        # ============================================
        # IDENTIFIERS
        # ============================================

        for match in re.finditer(
            r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
            code
        ):

            word = match.group()

            if word not in keywords:

                start = f"1.0+{match.start()}c"
                end = f"1.0+{match.end()}c"

                self.code_editor.tag_add(
                    "identifier",
                    start,
                    end
                )

        # ============================================
        # CONSTANTS
        # ============================================

        for match in re.finditer(r'\b\d+\b', code):

            start = f"1.0+{match.start()}c"
            end = f"1.0+{match.end()}c"

            self.code_editor.tag_add(
                "constant",
                start,
                end
            )

        # ============================================
        # ARITHMETIC OPERATORS
        # ============================================

        arithmetic_ops = [
            "+",
            "-",
            "*",
            "/",
            "%",
            "="
        ]

        for op in arithmetic_ops:

            start = "1.0"

            while True:

                pos = self.code_editor.search(
                    re.escape(op),
                    start,
                    stopindex="end",
                    regexp=True
                )

                if not pos:
                    break

                end = f"{pos}+{len(op)}c"

                self.code_editor.tag_add(
                    "arithmetic",
                    pos,
                    end
                )

                start = end

        # ============================================
        # LOGICAL OPERATORS
        # ============================================

        logical_ops = [
            "==",
            "!=",
            ">=",
            "<=",
            ">",
            "<"
        ]

        for op in logical_ops:

            start = "1.0"

            while True:

                pos = self.code_editor.search(
                    re.escape(op),
                    start,
                    stopindex="end",
                    regexp=True
                )

                if not pos:
                    break

                end = f"{pos}+{len(op)}c"

                self.code_editor.tag_add(
                    "logical",
                    pos,
                    end
                )

                start = end

        # ============================================
        # PUNCTUATION
        # ============================================

        punctuation = [
            ";",
            ","
        ]

        for p in punctuation:

            start = "1.0"

            while True:

                pos = self.code_editor.search(
                    re.escape(p),
                    start,
                    stopindex="end",
                    regexp=True
                )

                if not pos:
                    break

                end = f"{pos}+1c"

                self.code_editor.tag_add(
                    "punctuation",
                    pos,
                    end
                )

                start = end

        # ============================================
        # PARENTHESIS
        # ============================================

        brackets = [
            "(",
            ")",
            "{",
            "}"
        ]

        for b in brackets:

            start = "1.0"

            while True:

                pos = self.code_editor.search(
                    re.escape(b),
                    start,
                    stopindex="end",
                    regexp=True
                )

                if not pos:
                    break

                end = f"{pos}+1c"

                self.code_editor.tag_add(
                    "parenthesis",
                    pos,
                    end
                )

                start = end

        # ============================================
        # LIVE ERROR CHECK
        # ============================================

        self.live_error_check()

    # =====================================================
    # LIVE ERROR CHECK
    # =====================================================

    def live_error_check(self):

        code = self.code_editor.get(
            "1.0",
            "end-1c"
        )

        self.error_output.delete(
            "1.0",
            "end"
        )

        self.code_editor.tag_remove(
            "error_line",
            "1.0",
            "end"
        )

        self.code_editor.tag_config(
            "error_line",
            background="#5A1E1E"
        )

        try:

            open_brace = code.count("{")
            close_brace = code.count("}")

            if open_brace != close_brace:

                self.error_output.insert(
                    "end",
                    "Syntax Error: Unmatched braces {}\n"
                )

            lines = code.splitlines()

            keywords = [
                "if",
                "else",
                "for",
                "while"
            ]

            for i, line in enumerate(lines):

                stripped = line.strip()

                if stripped == "":
                    continue

                if stripped.endswith("{") or stripped.endswith("}"):
                    continue

                ignore = False

                for key in keywords:

                    if stripped.startswith(key):

                        ignore = True
                        break

                if ignore:
                    continue

                if not stripped.endswith(";"):

                    self.error_output.insert(
                        "end",
                        f"Line {i+1}: Missing semicolon\n"
                    )

                    self.code_editor.tag_add(
                        "error_line",
                        f"{i+1}.0",
                        f"{i+1}.end"
                    )

            open_paren = code.count("(")
            close_paren = code.count(")")

            if open_paren != close_paren:

                self.error_output.insert(
                    "end",
                    "Syntax Error: Unmatched parentheses ()\n"
                )

        except Exception as e:

            self.error_output.insert(
                "end",
                str(e)
            )

    # =====================================================
    # COMPILE CODE
    # =====================================================

    def compile_code(self):

        code = self.code_editor.get(
            "1.0",
            "end-1c"
        )

        self.token_output.delete("1.0", "end")
        self.symbol_output.delete("1.0", "end")
        self.intermediate_output.delete("1.0", "end")
        self.assembly_output.delete("1.0", "end")
        self.error_output.delete("1.0", "end")

        try:

            self.lexer.build()

            tokens = self.lexer.tokenize(code)

            self.token_output.insert(
                "end",
                "TOKEN TYPE\t\tVALUE\n\n"
            )

            for tok in tokens:

                self.token_output.insert(
                    "end",
                    f"{tok.type:<20}{tok.value}\n"
                )

            identifiers = []

            for tok in tokens:

                if tok.type == "ID":

                    if tok.value not in identifiers:

                        identifiers.append(tok.value)

            self.symbol_output.insert(
                "end",
                "INDEX\tIDENTIFIER\n\n"
            )

            for i, var in enumerate(identifiers):

                self.symbol_output.insert(
                    "end",
                    f"{i+1}\t{var}\n"
                )

            lines = code.splitlines()

            temp_count = 1

            operators = [
                "+",
                "-",
                "*",
                "/",
                "%"
            ]

            for line in lines:

                line = line.strip()

                if "=" in line and ";" in line:

                    clean = line.replace(";", "")

                    left, right = clean.split("=")

                    left = left.strip()
                    right = right.strip()

                    generated = False

                    for op in operators:

                        if op in right:

                            arg1, arg2 = right.split(op)

                            arg1 = arg1.strip()
                            arg2 = arg2.strip()

                            temp = f"T{temp_count}"

                            self.intermediate_output.insert(
                                "end",
                                f"{temp} = {arg1} {op} {arg2}\n"
                            )

                            self.intermediate_output.insert(
                                "end",
                                f"{left} = {temp}\n\n"
                            )

                            temp_count += 1

                            generated = True

                            break

                    if not generated:

                        self.intermediate_output.insert(
                            "end",
                            f"{left} = {right}\n"
                        )

            for line in lines:

                line = line.strip()

                if "=" in line and ";" in line:

                    clean = line.replace(";", "")

                    left, right = clean.split("=")

                    left = left.strip()
                    right = right.strip()

                    generated = False

                    for op in operators:

                        if op in right:

                            arg1, arg2 = right.split(op)

                            arg1 = arg1.strip()
                            arg2 = arg2.strip()

                            self.assembly_output.insert(
                                "end",
                                f"MOV AX, {arg1}\n"
                            )

                            if op == "+":

                                self.assembly_output.insert(
                                    "end",
                                    f"ADD AX, {arg2}\n"
                                )

                            elif op == "-":

                                self.assembly_output.insert(
                                    "end",
                                    f"SUB AX, {arg2}\n"
                                )

                            elif op == "*":

                                self.assembly_output.insert(
                                    "end",
                                    f"MUL {arg2}\n"
                                )

                            elif op == "/":

                                self.assembly_output.insert(
                                    "end",
                                    f"DIV {arg2}\n"
                                )

                            elif op == "%":

                                self.assembly_output.insert(
                                    "end",
                                    f"MOD {arg2}\n"
                                )

                            self.assembly_output.insert(
                                "end",
                                f"MOV {left}, AX\n\n"
                            )

                            generated = True

                            break

                    if not generated:

                        self.assembly_output.insert(
                            "end",
                            f"MOV AX, {right}\n"
                        )

                        self.assembly_output.insert(
                            "end",
                            f"MOV {left}, AX\n\n"
                        )

        except Exception as e:

            self.error_output.insert(
                "end",
                str(e)
            )

    # =====================================================
    # RUN CODE
    # =====================================================

    def run_code(self):

        code = self.code_editor.get(
            "1.0",
            "end-1c"
        )

        self.program_output.delete(
            "1.0",
            "end"
        )

        self.error_output.delete(
            "1.0",
            "end"
        )

        try:

            output = self.executor.execute(code)

            self.program_output.insert(
                "end",
                str(output)
            )

        except Exception as e:

            self.error_output.insert(
                "end",
                str(e)
            )

    # =====================================================
    # CLEAR ALL
    # =====================================================

    def clear_all(self):

        self.code_editor.delete(
            "1.0",
            "end"
        )

        self.token_output.delete(
            "1.0",
            "end"
        )

        self.symbol_output.delete(
            "1.0",
            "end"
        )

        self.intermediate_output.delete(
            "1.0",
            "end"
        )

        self.assembly_output.delete(
            "1.0",
            "end"
        )

        self.program_output.delete(
            "1.0",
            "end"
        )

        self.error_output.delete(
            "1.0",
            "end"
        )

        self.update_line_numbers()

    # =====================================================
    # TOGGLE THEME
    # =====================================================

    def toggle_theme(self):

        if self.dark_mode:

            bg = "#F5F5F5"
            fg = "black"
            editor_bg = "white"

            self.dark_mode = False

        else:

            bg = "#111111"
            fg = "white"
            editor_bg = "#1E1E1E"

            self.dark_mode = True

        self.main_frame.config(bg=bg)

        self.header.config(bg=bg)

        self.content.config(bg=bg)

        self.left_panel.config(bg=bg)

        self.right_panel.config(bg=bg)

        self.title_label.config(bg=bg)

        self.editor_label.config(
            bg=bg,
            fg=fg
        )

        self.output_label.config(
            bg=bg,
            fg=fg
        )

        self.code_editor.config(
            bg=editor_bg,
            fg=fg,
            insertbackground=fg
        )