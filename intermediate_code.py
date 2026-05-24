class IntermediateCode:

    def __init__(self):

        self.code = []

    def add_code(self, instruction):

        self.code.append(instruction)

    def get_code(self):

        return self.code

    def clear(self):

        self.code = []