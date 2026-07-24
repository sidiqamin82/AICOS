from dataclasses import dataclass, field


@dataclass
class SubTask:

    id: int

    description: str

    agent: str | None = None

    depends: list[int] | None = field(

        default_factory=list

    )


class GoalDecomposer:

    def decompose(
        self,
        goal: str
    ):

        return [

            SubTask(
                1,
                goal
            )

        ]

