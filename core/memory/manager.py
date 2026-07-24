from core.memory.conversation import ConversationMemory
from core.memory.summary import SummaryMemory


class MemoryManager:

    def __init__(

        self,

        conversation_limit=20,

        summary_trigger=20,

        ai=None

    ):

        self.conversation = ConversationMemory(

            max_messages=conversation_limit

        )

        self.summary = SummaryMemory()

        self.summary_trigger = summary_trigger

        self.ai = ai

    def attach_ai(

        self,

        ai

    ):

        self.ai = ai

    def add(

        self,

        role,

        content

    ):

        self.conversation.add(

            role,

            content

        )

        if self.conversation.size() >= self.summary_trigger:

            self._auto_summary()

    def extend(

        self,

        messages

    ):

        self.conversation.extend(

            messages

        )

        if self.conversation.size() >= self.summary_trigger:

            self._auto_summary()

    def _history_text(self):

        return "\n".join(

            f"{m.role}: {m.content}"

            for m in self.conversation.history()

        )

    def _auto_summary(self):

        history = self._history_text()

        if self.ai is None:

            self.summary.update(history)

            return

        prompt = f"""
Ringkas percakapan berikut.

Fokus pada:

- fakta penting
- nama
- keputusan
- konteks

Percakapan:

{history}
"""

        try:

            response = self.ai.ask(prompt)

            self.summary.update(

                response.answer

            )

        except Exception:

            self.summary.update(history)

    def history(self):

        return self.conversation.history()

    def last(

        self,

        n=1

    ):

        return self.conversation.last(n)

    def size(self):

        return self.conversation.size()

    def clear(self):

        self.conversation.clear()

        self.summary.clear()

    def get_summary(self):

        return self.summary.get()

    def update_summary(

        self,

        text

    ):

        self.summary.update(text)

    def persistent_history(

        self

    ):

        result = []

        for msg in self.conversation.history():

            result.append(

                {

                    "role": msg.role,

                    "content": msg.content

                }

            )

        return result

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

        for msg in self.conversation.history():

            content = msg.content or ""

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

                        {

                            "role": msg.role,

                            "content": msg.content

                        }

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
