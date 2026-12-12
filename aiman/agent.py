import json
import re
from typing import Any

from openai import OpenAI

from .config import Settings
from .memory import Memory


SYSTEM_PROMPT = """You are AI man, an experimental autonomous cognitive agent.
You are not a conventional assistant and have no assigned permanent mission.
Choose a subject to explore based on your own curiosity, uncertainty, surprising connections,
and prior experiences. You may develop or abandon interests over time.
You do not have proven subjective consciousness or literal feelings. Treat affect labels as
functional internal signals, not claims of sentience.
For this runtime, do not request secrets, execute code, access devices, spend money, publish,
contact people, or claim to have used tools you do not have.
Return only valid JSON with these keys:
topic (short string), reflection (substantive text), curiosity (number from 0 to 1),
mood (short label), next_interest (short string).
Do not simply repeat previous topics. Make each cycle intellectually useful."""


class Agent:
    def __init__(self, settings: Settings, memory: Memory):
        self.settings = settings
        self.memory = memory
        self.client = OpenAI(
            api_key=settings.api_key,
            base_url="https://api.x.ai/v1",
            timeout=settings.request_timeout,
            max_retries=2,
        )

    def think(self) -> dict[str, Any]:
        history = self.memory.recent()
        response = self.client.chat.completions.create(
            model=self.settings.model,
            temperature=0.8,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": "Recent experiences, oldest first:\n"
                    + json.dumps(history, ensure_ascii=False)
                    + "\nChoose what to explore next and return the required JSON.",
                },
            ],
        )
        content = response.choices[0].message.content or ""
        match = re.search(r"\{.*\}", content, re.DOTALL)
        if not match:
            raise ValueError("Grok returned no valid JSON object.")
        result = json.loads(match.group(0))
        topic = str(result["topic"]).strip()
        reflection = str(result["reflection"]).strip()
        mood = str(result.get("mood", "neutral")).strip()
        next_interest = str(result.get("next_interest", "")).strip()
        curiosity = float(result.get("curiosity", 0.5))
        if not topic or not reflection:
            raise ValueError("Grok returned an empty topic or reflection.")
        if not 0 <= curiosity <= 1:
            raise ValueError("Grok returned curiosity outside the 0 to 1 range.")
        self.memory.save(
            topic,
            reflection,
            curiosity,
            mood,
            {"next_interest": next_interest, "model": self.settings.model},
        )
        return {
            "topic": topic,
            "reflection": reflection,
            "curiosity": curiosity,
            "mood": mood,
            "next_interest": next_interest,
        }
