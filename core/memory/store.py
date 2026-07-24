from core.memory.conversation import ConversationMemory
from core.memory.summary import SummaryMemory
from core.memory.storage.disk import DiskMemory


class MemoryStore:

    def __init__(

        self,

        path="memory.json",

        conversation_limit=20

    ):

        self.conversation = ConversationMemory(

            max_messages=conversation_limit

        )

        self.summary = SummaryMemory()

        self.disk = DiskMemory(

            path

        )

    def add(

        self,

        role,

        content

    ):

        self.conversation.add(

            role,

            content

        )

        self.disk.append(

            {

                "role": role,

                "content": content

            }

        )

    def history(self):

        return self.conversation.history()

    def persistent_history(self):

        return self.disk.load()

    def search(

        self,

        query,

        limit=5

    ):

        words = {

            w.lower()

            for w in query.split()

        }

        scored = []

        for item in self.disk.load():

            content = item.get(

                "content",

                ""

            )

            tokens = {

                w.lower()

                for w in content.split()

            }

            score = len(

                words & tokens

            )

            if score:

                scored.append(

                    (

                        score,

                        item

                    )

                )

        scored.sort(

            key=lambda x: x[0],

            reverse=True

        )

        return [

            item

            for _, item in scored[:limit]

        ]

    def clear(self):

        self.conversation.clear()

        self.summary.clear()

        self.disk.clear()

    def update_summary(

        self,

        text

    ):

        self.summary.update(

            text

        )

    def get_summary(self):

        return self.summary.get()
