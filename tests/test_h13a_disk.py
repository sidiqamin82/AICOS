import bootstrap

from core.memory.storage.disk import DiskMemory


disk = DiskMemory(

    "memory_test.json"

)

disk.clear()

disk.append(

    {

        "role":"user",

        "content":"Halo"

    }

)

disk.append(

    {

        "role":"assistant",

        "content":"Hai"

    }

)

history = disk.load()

assert len(history) == 2

assert history[0]["content"] == "Halo"

print(history)

print("DiskMemory OK")