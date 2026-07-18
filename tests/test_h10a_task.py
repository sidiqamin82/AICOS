import bootstrap

from core.planner.task import Task


def test_task_lifecycle():
    task = Task(
        id=1,
        description="Cari waktu sekarang",
        tool="time",
    )

    assert task.to_dict()["status"] == "pending"

    task.start()
    assert task.status == "running"
    assert not task.finished

    task.complete({"datetime": "2026-07-17 08:30:00"})

    assert task.finished is True
    assert task.to_dict()["result"] == {"datetime": "2026-07-17 08:30:00"}

