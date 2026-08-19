# LLM Tool Use (Python)

Tento projekt ukazuje jednoduchý vzor "LLM + nástroje":
model rozhodne, kdy zavolat funkci `calculate`, Python výpočet provede
a výsledek se vrátí zpět modelu pro finální odpověď.

Skript je v souboru `llm_tool_use.py`.

## Co skript dělá

- používá OpenAI Responses API přes knihovnu `openai`
- registruje jeden nástroj `calculate` s parametry `a`, `b`, `operation`
- podporuje operace:
	- `add`
	- `subtract`
	- `multiply`
	- `divide`
	- `power`
- běží v cyklu volání nástrojů (max 10 kol), dokud model nevrátí finální text

## Požadavky

- Python 3.10+
- OpenAI API klíč
- balíček `openai`

## Instalace

1. (Volitelné) vytvoř a aktivuj virtuální prostředí:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Nainstaluj závislost:

```bash
pip install openai
```

## Konfigurace

Nastav proměnnou prostředí s API klíčem:

```bash
export OPENAI_API_KEY="tvuj_api_klic"
```

Volitelně lze změnit model (výchozí je `gpt-5.6`):

```bash
export OPENAI_MODEL="gpt-5.6"
```

## Spuštění

### 1) Dotaz jako argument

```bash
python3 llm_tool_use.py "Kolik je 25 krát 4?"
```

### 2) Interaktivní zadání

```bash
python3 llm_tool_use.py
```

Pak se zobrazí výzva:

```text
Dotaz pro LLM:
```

## Ukázka chování

Při běhu skript loguje volání nástroje na `stderr`, například:

```text
[LLM → nástroj] calculate({'a': 25, 'b': 4, 'operation': 'multiply'})
[nástroj → LLM] {'ok': True, 'result': 100}
```

Finální odpověď modelu se tiskne na `stdout`.

## Chybové stavy

- chybí `OPENAI_API_KEY` -> skript skončí s kódem 2
- prázdný dotaz -> skript skončí s kódem 2
- dělení nulou nebo neplatné argumenty nástroje -> vrací se chyba do modelu
- překročení limitu kol nástroje -> runtime chyba

## Poznámky k implementaci

- funkce `calculate` je lokální Python implementace nástroje
- `execute_tool` mapuje názvy nástrojů na Python funkce
- `ask_llm` řídí celý cyklus mezi modelem a nástroji

