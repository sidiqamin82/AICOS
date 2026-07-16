from dataclasses import fields, is_dataclass


class SchemaBuilder:

    def build(self, schema):

        if not is_dataclass(schema):
            raise TypeError(
                "Schema harus berupa dataclass."
            )

        lines = []

        for field in fields(schema):

            lines.append(
                f'- "{field.name}": {field.type.__name__}'
            )

        return "\n".join(lines)