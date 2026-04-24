from __future__ import annotations

import json
import os

from agents.exceptions import JobGenerationError
from agents.schemas import JobGenerationResult

try:
    from langchain.prompts import ChatPromptTemplate
except ImportError:  # pragma: no cover - optional dependency
    ChatPromptTemplate = None

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
except ImportError:  # pragma: no cover - optional dependency
    ChatGoogleGenerativeAI = None


class JobGenerationAgent:
    """Strict Gemini generation agent that surfaces configuration and model errors."""

    def generate(self, request_text: str, title: str) -> JobGenerationResult:
        api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise JobGenerationError("GOOGLE_API_KEY is missing in .env.")
        if ChatPromptTemplate is None:
            raise JobGenerationError("LangChain is not installed correctly. Missing `langchain` package.")
        if ChatGoogleGenerativeAI is None:
            raise JobGenerationError("Missing `langchain-google-genai` package. Install requirements again.")

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You generate hiring content for multiple job boards. "
                    "Return valid JSON only with keys: job_description, linkedin_version, indeed_version.",
                ),
                (
                    "human",
                    "Create content for the role: {title}.\n"
                    "Hiring brief: {request_text}\n"
                    "Return concise, professional, platform-appropriate content in JSON only.",
                ),
            ]
        )
        llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            google_api_key=api_key,
            temperature=0.4,
        )

        try:
            chain = prompt | llm
            response = chain.invoke({"title": title, "request_text": request_text})
        except Exception as exc:  # pragma: no cover - network/API behavior
            raise JobGenerationError(f"Gemini generation failed: {exc}") from exc

        content = getattr(response, "content", response)
        if not isinstance(content, str):
            raise JobGenerationError("LLM response did not return text content.")

        content = self._strip_code_fences(content)

        try:
            payload = json.loads(content)
        except json.JSONDecodeError as exc:
            raise JobGenerationError(f"LLM returned invalid JSON: {exc.msg}") from exc

        missing_keys = [key for key in ("job_description", "linkedin_version", "indeed_version") if not payload.get(key)]
        if missing_keys:
            raise JobGenerationError(f"LLM response is missing required fields: {', '.join(missing_keys)}.")

        return JobGenerationResult(
            job_description=payload["job_description"],
            linkedin_version=payload["linkedin_version"],
            indeed_version=payload["indeed_version"],
        )

    def _strip_code_fences(self, content: str) -> str:
        cleaned = content.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        elif cleaned.startswith("```"):
            cleaned = cleaned[3:]

        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]

        return cleaned.strip()
