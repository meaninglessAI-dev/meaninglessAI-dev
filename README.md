<div align="center">

# ⚓ meaninglessAI

### *The name is meaningless. The agents are not.*

**Developer building open-source, self-hostable AI agents** — dashboard-first,
memory-aware, approval-gated, and locked to no single AI company.

<br>

![Open Source](https://img.shields.io/badge/Open_Source-Apache--2.0-2ea44f?style=for-the-badge)
![Self-Hosted](https://img.shields.io/badge/Self--Hosted-Local--First-0ea5e9?style=for-the-badge)
![Bring Your Own Model](https://img.shields.io/badge/Bring_Your_Own_Model-Any_AI_API-8b5cf6?style=for-the-badge)
![Approval-Gated](https://img.shields.io/badge/Approval--Gated-Human_In_The_Loop-f59e0b?style=for-the-badge)

</div>

---

```yaml
whoami:
  name: meaninglessAI
  role: Developer — AI agents & full-stack products
  building: Aboard Agent, an always-on personal agent you own
  focus:
    - Agent loops, tool calling, and provider-agnostic LLM adapters
    - Long-term memory an owner can read, edit, and delete
    - Connectors, schedulers, and multi-channel interfaces
    - Approval gates, so agents act with permission — not instead of it
  philosophy: "Your model. Your data. Your approval."
```

## 🚢 Featured build — [Aboard Agent](https://github.com/meaninglessAI-dev/aboard-agent)

> **Get your life aboard.** An open-source, always-on personal agent with a real
> dashboard — not just a chat box. It remembers, connects to your apps, runs
> scheduled jobs by itself, and asks before it acts. Verified end-to-end
> against real Google and Telegram accounts, with a zero-setup demo mode.

```mermaid
flowchart LR
    subgraph Providers["🧠 Any AI API — bring your own key"]
        A["Anthropic<br/>(native)"]
        G["Gemini<br/>(native)"]
        O["OpenAI-compatible<br/>OpenAI · DeepSeek · Qwen<br/>OpenRouter · Groq · Ollama"]
    end

    subgraph Core["⚓ Aboard core — Python / FastAPI"]
        LOOP["Agent loop<br/>+ tool calling"]
        MEM["Long-term memory<br/>MEMORY.md"]
        GATE["Approval gate<br/>for writes"]
        SCHED["Scheduler<br/>cron-style jobs"]
        CONN["Connectors<br/>Google Calendar · Gmail"]
    end

    subgraph Channels["💬 One agent, every surface"]
        DASH["Next.js dashboard<br/>widgets + chat"]
        TG["Telegram bot"]
        CLI["aboard CLI"]
    end

    Providers --> LOOP
    MEM --> LOOP
    LOOP --> GATE
    LOOP --> CONN
    SCHED --> CONN
    Core <--> Channels
```

## 🧠 AI engineering — problems I've actually solved

| Problem | How it's handled in Aboard |
|---|---|
| Every AI provider speaks a different wire format | One neutral agent core, three adapters: Anthropic and Gemini natively, plus OpenAI-compatible for OpenAI, DeepSeek, Qwen, OpenRouter, Groq, and local Ollama |
| Agents forget everything between sessions | Long-term memory in a human-readable `MEMORY.md`, shared across dashboard, Telegram, and CLI — deleting a line deletes the fact |
| Keyword memory search breaks on CJK text | Retrieval mixes Latin tokens with CJK bigrams, so `喜欢喝茶` still matches `喝茶`; relevant facts first, recent facts fill the budget, whole facts only |
| An agent with write access is a liability | Every consequential write is approval-gated, and an approval-pending state ends the turn instead of guessing |
| Tool output is an injection surface | Conversation history stores the user and the final reply only — never tool output or email bodies; memory can only come from what the owner said |
| Always-on means jobs, not just chat | Built-in cron-style scheduler: daily briefing, connector syncs, reminders — with catch-up and per-job failure isolation |

## 🛠️ Tech stack

**AI / Agents**

![Anthropic](https://img.shields.io/badge/Anthropic-Claude-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![OpenAI-compatible](https://img.shields.io/badge/OpenAI--Compatible-APIs-412991?style=for-the-badge)
![DeepSeek](https://img.shields.io/badge/DeepSeek-4D6BFE?style=for-the-badge)
![Qwen](https://img.shields.io/badge/Qwen-6C3CE9?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Local_Models-000000?style=for-the-badge&logo=ollama&logoColor=white)
![Tool Calling](https://img.shields.io/badge/Tool_Calling-JSON_Schema-0ea5e9?style=for-the-badge)

**Backend**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

**Frontend**

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js_15-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React_19-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

**Platform & integrations**

![Google APIs](https://img.shields.io/badge/Google_APIs-Calendar_·_Gmail-4285F4?style=for-the-badge&logo=google&logoColor=white)
![OAuth 2.0](https://img.shields.io/badge/OAuth_2.0-EB5424?style=for-the-badge)
![Telegram](https://img.shields.io/badge/Telegram-Bot_API-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-systemd-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

## 📦 Also shipped

- **[Hide museAI Avatar](https://github.com/meaninglessAI-dev/hide-museai-avatar)** —
  a minimal Tampermonkey userscript that hides the museAI avatar on Muse web.
  Small, single-purpose, and deliberately boring under the hood: the simple
  version that works beats clever logic.

## 🔭 Next

**BizBoard** — a separate business counterpart to Aboard Agent, planned once
the personal agent has settled. Same principles, different domain: agents a
business can self-host, audit, and actually control.

## ⚓ Principles

- **Your model, your data** — bring your own API key, or run a local model.
  No lock-in to one AI company.
- **Memory you can read** — plain Markdown, no opaque database, no hidden copies.
- **Approval before action** — sending, spending, or deleting waits for a human yes.
- **The simple version that works** — over clever logic, every time.

<div align="center">

---

*Get your life aboard.* ⚓

</div>
