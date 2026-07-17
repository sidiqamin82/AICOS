# AICOS Engineering Documentation

Version: 1.0

Status: LOCKED

---

# Overview

AICOS adalah AI Agent Framework berbasis Python yang berjalan sepenuhnya secara lokal menggunakan Ollama sebagai Large Language Model.

Tujuan utama framework ini adalah membangun agent yang mampu:

- memahami context
- menggunakan tools
- memiliki memory
- melakukan planning
- menjalankan workflow
- berkolaborasi dengan agent lain

Seluruh arsitektur dirancang modular sehingga setiap komponen dapat dikembangkan tanpa mengubah fondasi sistem.

---

# Core Principles

1. Local First
2. Modular
3. Provider Independent
4. Tool Driven
5. Context Aware
6. Message Based
7. Test Before Lock

---

# Architecture

Application

↓

Runtime

↓

Services

↓

AI Engine

↓

Provider (Ollama)

↓

LLM

---

# Runtime

Runtime bertindak sebagai Dependency Injection Container.

Semua service hanya boleh diakses melalui Runtime.

Runtime terdiri dari:

- Config
- Logger
- Storage
- Memory
- Context
- Prompt
- AI
- Tools
- Kernel

---

# AI Pipeline

User

↓

Context Engine

↓

Prompt Builder

↓

Message List

↓

AI Engine

↓

Provider

↓

Ollama

↓

Parser

↓

Response

---

# Message Roles

Role yang diperbolehkan:

- system
- user
- assistant
- tool

Memory bukan role.

Memory harus diinject ke System Message.

---

# Memory

Framework memiliki empat jenis memory:

Working Memory

Session Memory

Project Memory

Knowledge Memory

Semua menggunakan API yang sama:

add()

get()

all()

remove()

clear()

size()

---

# Tool System

Semua tool harus mewarisi BaseTool.

Setiap tool memiliki:

- name
- description
- parameters
- execute()

Tool hanya boleh dipanggil melalui ToolManager.

---

# Context

Setiap request memiliki satu Context.

Context berisi:

- Agent
- User
- Project
- Task
- Working Memory
- Session Memory
- Project Memory
- Knowledge Memory
- Metadata

---

# AI Layer

Provider wajib mengimplementasikan:

chat(messages)

Method ask(prompt) hanya wrapper.

Framework menggunakan Message Architecture.

---

# Folder Structure

core/

ai/

config/

context/

kernel/

logging/

memory/

messages/

parser/

prompt/

runtime/

storage/

tools/

tests/

docs/

---

# Development Rules

Semua perubahan mengikuti aturan berikut:

- Full replacement file.
- Tidak melakukan patch parsial.
- Tidak mengubah arsitektur yang telah di-lock.
- Testing dilakukan setelah satu modul selesai.
- Lock dilakukan setelah seluruh modul lolos test.

---

# Sprint Flow

Planning

↓

Implementation

↓

Testing

↓

Lock

↓

Git Commit

↓

Next Sprint

---

# Git Workflow

Setiap Sprint:

git add .

git commit

git tag

Tidak boleh ada refactor besar setelah sprint di-lock.

---

# Status

Architecture Version : 1.0

Sprint A : LOCK

Sprint B : LOCK

Sprint C : LOCK

Sprint D : LOCK

Sprint E : LOCK

Sprint F : LOCK

Sprint G : LOCK

Sprint H : Ready

.\.venv\Scripts\Activate.ps1
ni test_h9_tool_calling.py -Force
