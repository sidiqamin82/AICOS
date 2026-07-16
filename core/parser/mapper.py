class ObjectMapper:

    def map(

        self,

        data,

        schema

    ):

        return schema(

            **data

        )