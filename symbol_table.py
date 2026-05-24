class SymbolTable:

    def __init__(self):

        self.table = {}

    def insert(self, name, var_type, line):

        if name not in self.table:

            self.table[name] = {

                'type': var_type,

                'line': line,

                'size': 4,

                'address': hex(id(name))
            }

    def search(self, name):

        return self.table.get(name, None)

    def delete(self, name):

        if name in self.table:

            del self.table[name]

    def update(self, name, var_type):

        if name in self.table:

            self.table[name]['type'] = var_type

    def get_table(self):

        return self.table