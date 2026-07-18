import bootstrap

from core.runtime.runtime import Runtime


runtime = Runtime()

runtime.ask("Nama saya Sidiq.")

runtime.ask("Saya tinggal di Bandung.")

runtime.ask("Saya suka Python.")

runtime.ask("Saya sedang membuat AICOS.")

runtime.ask("Tolong ingat semua informasi itu.")

print(runtime.memory.get_summary())