import re


class AgentAssigner:

    def __init__(self):

        self.rules = [

            (

                re.compile(

                    r"riset|research|riset|topik|informasi|informasi|data",

                    re.IGNORECASE

                ),

                "Research"

            ),

            (

                re.compile(

                    r"outline|tulis|write|artikel|konten|creative|draft|buat|rancang|rancangan|naskah",

                    re.IGNORECASE

                ),

                "Creative"

            ),

            (

                re.compile(

                    r"thumbnail|gambar|visual|cover|image",

                    re.IGNORECASE

                ),

                "Thumbnail"

            ),

            (

                re.compile(

                    r"caption|keterangan|deskripsi|teks",

                    re.IGNORECASE

                ),

                "Caption"

            ),

            (

                re.compile(

                    r"review|qa|final|periksa|cek|koreksi|evaluasi|approve|quality|revisi",

                    re.IGNORECASE

                ),

                "QA"

            )

        ]

    def assign(

        self,

        tasks

    ):

        for task in tasks:

            task.agent = self._match_agent(

                task.description

            )

        return tasks

    def _match_agent(

        self,

        description: str

    ) -> str | None:

        for pattern, agent in self.rules:

            if pattern.search(description):

                return agent

        return None

