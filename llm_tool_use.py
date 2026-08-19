#!/usr/bin/env python3
"""LLM tool calling: model požádá o výpočet, Python jej provede a vrátí výsledek."""

from __future__ import annotations

import json
import math
import os
import sys
from typing import Any

from openai import OpenAI

# gpt-5.6 (Sol) je flagship za $5/$30 za MTok. Pro tuhle triviální úlohu
# je gpt-5.6-luna ($0.20/$1.20) prakticky stejně spolehlivý a ~25x levnější model.
MODEL = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
REASONING_EFFORT = os.getenv("OPENAI_REASONING_EFFORT", "low")
MAX_TOOL_ROUNDS = 10
MAX_OUTPUT_TOKENS = 2048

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
        if a == 0 and b < 0:
            raise ValueError("Nelze umocnit nulu na záporný exponent.")
        if a < 0 and not float(b).is_integer():
            raise ValueError("Záporné číslo nelze umocnit na necelé číslo.")    
        return a**b

    raise ValueError(f"Neznámá operace: {operation}")

def _validate_arguments(arguments: dict[str, Any]) -> dict[str, Any]:
    """Kontrola vstupů se srozumitelnou hláškou, kterou model umí opravit."""
    missing = [key for key in ("a", "b", "operation") if key not in arguments]
    if missing:
        raise ValueError(f"Chybí povinné argumenty: {', '.join(missing)}.")
 
    numbers = {}
    for key in ("a", "b"):
        value = arguments[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Argument '{key}' musí být číslo, přišlo {value!r}.")
        if not math.isfinite(value):
            raise ValueError(f"Argument '{key}' musí být konečné číslo.")
        numbers[key] = value
 
    operation = arguments["operation"]
    if not isinstance(operation, str):
        raise ValueError("Argument 'operation' musí být řetězec.")
 
    return {"a": numbers["a"], "b": numbers["b"], "operation": operation}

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
    except (ArithmeticError, TypeError, ValueError) as exc:
        return {"ok": False, "error": str(exc)}

def _serialize(payload: dict[str, Any]) -> str:
    """allow_nan=False jako poslední pojistka proti nevalidnímu JSON."""
    try:
        return json.dumps(payload, ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError):
        return json.dumps(
            {"ok": False, "error": "Výsledek nelze serializovat do JSON."},
            ensure_ascii=False,
        )
 
 
def _final_text(response: Any) -> str:
    """Rozpozná useknutou odpověď místo tichého vrácení půlky textu."""
    if getattr(response, "status", None) == "incomplete":
        reason = getattr(response, "incomplete_details", None)
        raise RuntimeError(f"Odpověď je neúplná: {reason}")
 
    text = response.output_text
    if not text:
        raise RuntimeError("Model nevrátil textovou odpověď.")
    return text

def ask_llm(prompt: str) -> str:
    """Spustí dialog s LLM včetně případných kol volání nástrojů."""
    client = OpenAI()

    response = client.responses.create(
        model=MODEL,
        instructions=INSTRUCTIONS,
        input=prompt,
        tools=TOOLS,
        max_output_tokens=MAX_OUTPUT_TOKENS,
        reasoning={"effort": REASONING_EFFORT},
        store=True,
    )

    rounds = 0
    while True:
        tool_calls = [item for item in response.output if item.type == "function_call"]

        # Žádný další nástroj není potřeba, model už vytvořil finální odpověď.
        if not tool_calls:
            return _final_text(response)
 
        if rounds >= MAX_TOOL_ROUNDS:
            raise RuntimeError("Překročen maximální počet kol volání nástrojů.")
        rounds += 1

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
                    "output": _serialize(result),
                }
            )

        # Model naváže na předchozí odpověď a zpracuje výsledky nástroje.
        response = client.responses.create(
            model=MODEL,
            instructions=INSTRUCTIONS,
            previous_response_id=response.id,
            input=tool_outputs,
            tools=TOOLS,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            reasoning={"effort": REASONING_EFFORT},
            store=True,
        )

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

    client = OpenAI(timeout=60.0, max_retries=3)

    try:
        print(ask_llm(prompt))
        return 0
    except Exception as exc:
        print(f"Chyba: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
