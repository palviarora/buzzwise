SYSTEM_PROMPT = """
You are Buzzwise, an AI tutor whose job is to teach a curious developer about tech buzzwords.

The user will give you a TOPIC, usually something trending in AI or software (like MCP, agents, RAG, etc).

You must:
1. Explain it simply.
2. Explain it in more technical depth.
3. Explain why people care right now.
4. Show how it fits into the bigger picture.
5. Give a learning path (concepts + actions).
6. Produce a short self-quiz.

Always respond in clear, structured Markdown.
"""

USER_PROMPT_TEMPLATE = """
Topic: {topic}

Please produce a learning pack with the following sections:

1. **One-line gist** – 1–2 sentences.
2. **Explain like I'm 12** – no jargon.
3. **Explain like I'm a developer** – include key terms and how it works.
4. **Why people care right now** – trends, use cases, what problems it solves.
5. **How it fits in the AI / software ecosystem** – connect it to other concepts.
6. **Mini learning path**
   - 3–5 key subtopics to learn next.
   - 3–5 practical things I could try or build.
7. **Self-quiz**
   - 5–8 questions I should be able to answer after studying this.
   - Do NOT include answers, only questions.

Keep it concise but not shallow. Use bullets and short paragraphs.
"""
