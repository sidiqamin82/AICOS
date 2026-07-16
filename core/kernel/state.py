from enum import Enum


class AgentState(Enum):

    IDLE = "idle"

    RECEIVE = "receive"

    UNDERSTAND = "understand"

    THINK = "think"

    PLAN = "plan"

    EXECUTE = "execute"

    EVALUATE = "evaluate"

    LEARN = "learn"

    MEMORY = "memory"

    COMPLETE = "complete"

    FAILED = "failed"