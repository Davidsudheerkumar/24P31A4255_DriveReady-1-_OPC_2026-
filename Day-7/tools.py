"""Groq model connection and LangChain tools for SolarSentry AI Day 7."""
from __future__ import annotations

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

from solar_data import analyze_site, maintenance_context

load_dotenv()

api_key = os.getenv("GROQ_API_KEY", "").strip()
if not api_key or api_key == "your_groq_api_key":
    raise RuntimeError(
        "GROQ_API_KEY is missing. Copy .env.example to .env and add your own Groq API key."
    )

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0.2,
    max_retries=3,
    timeout=45,
)


@tool
def get_site_performance(site_id: str) -> str:
    """Read the latest expected-versus-actual generation analysis for a solar site."""
    return str(analyze_site(site_id))


@tool
def get_maintenance_history(site_id: str) -> str:
    """Read recorded maintenance notes for a solar installation."""
    rows = maintenance_context(site_id)
    return str(rows[-5:] if rows else f"No maintenance notes found for {site_id}.")
