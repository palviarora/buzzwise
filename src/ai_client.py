import os, httpx
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv
from openai import OpenAI

from .prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

load_dotenv()


@dataclass
class AIConfig:
    api_key: str
    model: str = "gpt-4.1-mini"


class BuzzwiseAI:
    def __init__(self, config: Optional[AIConfig] = None):
        api_key = (config.api_key if config else os.getenv("OPENAI_API_KEY"))
        model = (config.model if config else os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))

        ca_cert_path = (
            config.ca_cert_path
            if config
            else os.getenv("CORP_CA_CERT_PATH")  # you can set this in .env
        )

        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is not set. Please add it to your .env file."
            )
        http_client = httpx.Client(verify=False)

        self.client = OpenAI(api_key=api_key, http_client=http_client)
        self.model = model

    def generate_learning_pack(self, topic: str) -> str:
        user_prompt = USER_PROMPT_TEMPLATE.format(topic=topic)

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.4,
        )

        return response.choices[0].message.content
