from collections import defaultdict

from core.messaging.mailbox import Mailbox
from core.messaging.message import AgentMessage


class MessageBroker:

    def __init__(self):

        self.mailboxes = defaultdict(

            Mailbox

        )

    def send(

        self,

        sender,

        receiver,

        content

    ):

        message = AgentMessage(

            sender,

            receiver,

            content

        )

        self.mailboxes[receiver].send(

            message

        )

    def receive(

        self,

        receiver

    ):

        return self.mailboxes[receiver].receive()
