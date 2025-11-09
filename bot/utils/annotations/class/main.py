
def pretty_str(cls, recursive=False):
    def format_for_str(self, name, type) -> str:
        one_line = [int, float, bool, list, dict, set]
        value = str(self[name])

        def format_singleline(value):
            return f'{name}: {value}'

        def format_multiline(value):
            return f'{name}:\n\t{value}'

        if type in one_line:
            return f"{name}: {value}"

        if type == str:
            if not '\n' in value:
                return format_singleline(value)
            else:
                return format_multiline(''.join(['\n\t' + x for x in value.split('\n')]))


        return format_singleline(value) if not recursive else new_str(self[name])

    def new_str(self):
        return '\n'.join([format_for_str(self, name, type) for name, type in self.__annotations__])


    def wrapper():
        setattr(cls, '__str__', new_str)

    return wrapper