import sys
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import Agent, Runner, WebSearchTool, handoff

load_dotenv()

MODEL_SMALL = "gpt-4o-mini"
MODEL_BIG = "gpt-4o"


researcher = Agent(
    name="Researcher",
    model=MODEL_SMALL,
    instructions=(
        "You research a topic using web_search. Find 5-8 solid facts with sources. "
        "Output a bullet list of facts, each ending with the source URL in brackets."
    ),
    tools=[WebSearchTool()],
)

writer = Agent(
    name="Writer",
    model=MODEL_BIG,
    instructions=(
        "You take research notes and turn them into a clean, well-structured short article. "
        "Format: H1 title, 2-3 H2 sections, ~400 words total. Reference sources inline as [1], [2] "
        "and list them at the end."
    ),
)

triage = Agent(
    name="Triage",
    model=MODEL_SMALL,
    instructions=(
        "You receive a user request. If it needs facts you don't have, hand off to Researcher first. "
        "Once research is done, hand off to Writer to produce the final article. "
        "If the request is trivial (chitchat) answer directly."
    ),
    handoffs=[handoff(researcher), handoff(writer)],
)


async def run(prompt):
    print(f">>> {prompt}\n")
    result = await Runner.run(triage, prompt)
    print("=== FINAL ===\n")
    print(result.final_output)

    out = Path("article.md")
    out.write_text(result.final_output)
    print(f"\nsaved to {out}")


def main():
    if len(sys.argv) < 2:
        print('usage: python team.py "your request"')
        sys.exit(1)
    asyncio.run(run(" ".join(sys.argv[1:])))


if __name__ == "__main__":
    main()
