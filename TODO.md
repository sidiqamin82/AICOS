# TODO - H11C Integrasi Memory ke Runtime

## Step 1

- Pahami struktur saat ini:
  - Baca `core/runtime/runtime.py`
  - Baca `core/ai/engine.py`
  - Baca `core/memory/manager.py`

## Step 2 (Edit)

- FULL REPLACEMENT `core/runtime/runtime.py`
  - Pastikan import `MemoryManager`
  - Tambahkan `self.memory = MemoryManager()` di `__init__`
  - Injek ke `AIEngine` lewat `memory=self.memory`

## Step 3 (Edit)

- FULL REPLACEMENT `core/ai/engine.py`
  - Ubah constructor jadi `__init__(self, config, tools=None, memory=None)`
  - Simpan `self.memory`

## Step 4 (Edit)

- FULL REPLACEMENT method `ask()` pada `core/ai/engine.py`
  - Jika `self.memory` tidak None:
    - `self.memory.add('user', prompt)`
    - `messages = self.memory.history()`
    - panggil `self.chat(messages, schema)`
    - setelah response: `self.memory.add('assistant', response.answer)`
  - else: gunakan `MessageBuilder` seperti sebelumnya

## Step 5 (Tests)

- Buat `tests/test_h11c_memory_runtime.py`
  - Buat runtime
  - `runtime.ask()` 2x
  - `response = runtime.ask('Siapa nama saya?')`
  - print `response.answer`
  - print `runtime.memory.size()`

## Step 6 (Run)

- Jalankan:
  - `python tests\test_h11c_memory_runtime.py`
