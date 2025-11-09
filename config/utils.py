
from os import environ

def format_for_str(d: dict, force_endl: bool = False) -> str:
    return '\n'.join([f"{k}:{format_value(v, force_endl)}" for k, v in d.items()])

def format_value(value, force_endl: bool) -> str:
    string = str(value)

    if not '\n' in string and not force_endl:
        return ' ' + string

    return ''.join(['\n\t' + x for x in string.split('\n')])

def get_mandatory(name: str):
    value = environ.get(name)

    if not value:
        raise ValueError(f'"{name}" is a mandatory parameter and must be specified!')

    return value

def get_enum(name, enum, mandatory=False):
    value = environ.get(name)

    enum_key = None

    try:
        enum_key = enum[value]
    except KeyError:
        if mandatory:
            quoted = "\"{}\""
            raise KeyError(
                f'Wrong "{name}"! '
                f'Supported: {", ".join([quoted.format(x) for x in enum._member_names_])}! '
                f'Got: "{value}"')

    return enum_key
