#!/usr/bin/env python3
"""LLM tool calling: model požádá o výpočet, Python jej provede a vrátí výsledek."""

from __future__ import annotations

import json
import os
import sys
from typing import Any

from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.6")
MAX_TOOL_ROUNDS = 10

INSTRUCTIONS = """
Odpovídej česky.
Pro každý aritmetický výpočet použij nástroj calculate.
Výsledek nástroje vysvětli uživateli přirozeným jazykem.
""".strip()

TOOLS = [
    {
        "type": "function",
        "name": "calculate",
        "description": "Provede jednu základní aritmetickou operaci se dvěma čísly.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "number",
                    "description": "První číslo.",
                },
                "b": {
                    "type": "number",
                    "description": "Druhé číslo.",
                },
                "operation": {
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide", "power"],
                    "description": "Operace: sčítání, odčítání, násobení, dělení nebo mocnina.",
                },
            },
            "required": ["a", "b", "operation"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]


def calculate(a: float, b: float, operation: str) -> float:
    """Lokální nástroj, který ve skutečnosti provede výpočet."""
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        if b == 0:
            raise ValueError("Nelze dělit nulou.")
        return a / b
    if operation == "power":
        if abs(b) > 100:
            raise ValueError("Exponent je příliš velký.")
        return a**b

    raise ValueError(f"Neznámá operace: {operation}")


def execute_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Najde správnou Python funkci a zavolá ji."""
    if name != "calculate":
        return {"ok": False, "error": f"Neznámý nástroj: {name}"}

    try:
        result = calculate(
            a=arguments["a"],
            b=arguments["b"],
            operation=arguments["operation"],
        )
        return {"ok": True, "result": result}
    except (KeyError, TypeError, ValueError, OverflowError) as exc:
        return {"ok": False, "error": str(exc)}


def ask_llm(prompt: str) -> str:
    """Spustí dialog s LLM včetně případných kol volání nástrojů."""
    client = OpenAI()

    response = client.responses.create(
        model=MODEL,
        instructions=INSTRUCTIONS,
        input=prompt,
        tools=TOOLS,
        tool_choice="auto",
    )

    for _ in range(MAX_TOOL_ROUNDS):
        tool_calls = [item for item in response.output if item.type == "function_call"]

        # Žádný další nástroj není potřeba, model už vytvořil finální odpověď.
        if not tool_calls:
            if not response.output_text:
                raise RuntimeError("Model nevrátil textovou odpověď.")
            return response.output_text

        tool_outputs: list[dict[str, Any]] = []

        for tool_call in tool_calls:
            try:
                arguments = json.loads(tool_call.arguments)
                if not isinstance(arguments, dict):
                    raise ValueError("Argumenty nástroje musí být JSON objekt.")
                print(
                    f"[LLM → nástroj] {tool_call.name}({arguments})",
                    file=sys.stderr,
                )
                result = execute_tool(tool_call.name, arguments)
            except (json.JSONDecodeError, ValueError) as exc:
                result = {"ok": False, "error": f"Neplatné argumenty: {exc}"}

            print(f"[nástroj → LLM] {result}", file=sys.stderr)

            # Výsledek se vrátí modelu a musí obsahovat stejné call_id.
            tool_outputs.append(
                {
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": json.dumps(result, ensure_ascii=False),
                }
            )

        # Model naváže na předchozí odpověď a zpracuje výsledky nástroje.
        response = client.responses.create(
            model=MODEL,
            instructions=INSTRUCTIONS,
            previous_response_id=response.id,
            input=tool_outputs,
            tools=TOOLS,
            tool_choice="auto",
        )

    raise RuntimeError("Překročen maximální počet kol volání nástrojů.")


def main() -> int:
    if not os.getenv("OPENAI_API_KEY"):
        print("Chybí proměnná prostředí OPENAI_API_KEY.", file=sys.stderr)
        return 2

    prompt = " ".join(sys.argv[1:]).strip()
    if not prompt:
        prompt = input("Dotaz pro LLM: ").strip()

    if not prompt:
        print("Dotaz nesmí být prázdný.", file=sys.stderr)
        return 2

    try:
        print(ask_llm(prompt))
        return 0
    except Exception as exc:
        print(f"Chyba: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
