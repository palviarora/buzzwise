# Buzzwise 🧠📚

**Learn what everyone is talking about in AI and dev — fast.**

Give Buzzwise a topic like **"MCP"**, **"AI agents"**, or **"RAG"** and it will generate a
structured mini-learning pack for you:

- ✅ One-line gist
- ✅ Simple explanation (no jargon)
- ✅ Technical explanation (for devs)
- ✅ Why people care right now
- ✅ How it fits into the bigger AI ecosystem
- ✅ A mini learning path
- ✅ A self-quiz (questions only) so you can test yourself

---

## Why this is useful

- You keep hearing buzzwords in meetings / Twitter / GitHub but don't have time
  to dig through 10 blog posts and docs.
- Buzzwise gives you a **single, structured overview** in less than a minute.
- You can save the markdown outputs and build your own personal knowledge base.

---

## Quick start

```bash
git clone https://github.com/your-username/buzzwise.git
cd buzzwise

python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

pip install -r requirements.txt
cp .env.example .env
# edit .env and add your OpenAI API key

python -m src.main
