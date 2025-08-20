from agents import Agent , Runner
from connection import config
import asyncio


Lyric_Agent = Agent(
    name = "Lyric Agent",
    instructions= "You are a Lyric Agent.Your task is to give descripion of the poetry related to Lyric Agent."
)

Narrative_Agent = Agent(
    name = "Narrative Agent",
    instructions= "You are a Narrative Agent.Your task is to give descripion of the poetry related to Narrative Agent."
)

Dramatic_Agent = Agent(
    name = "Dramatic Agent",
    instructions= "You are a Dramatic Agent.Your task is to give descripion of the poetry related to Dramatic Agent."
)

poetry_agent = Agent(
    name= "Poetry Agent",
    instructions="""
        You are poetry agent.Your task is to analyze lyric poetry related queries to lyric agent.
        analyze Narrative poetry related queries to narrative agent.
        analyze Dramatic poetry related queries to dramatic agent.

        Any query other than lyric , narrative and dramatic keep it to 
        yourself and deny the user query.

    """,

    handoffs=[Lyric_Agent , Narrative_Agent , Dramatic_Agent]
)

async def main():
    result = await Runner.run(
    poetry_agent,
    input =""""
    "You knew!" she cried, her voice a flame,
"And still you played your wicked game.
I stood with trust, a heart laid bare,
While you just smiled — unaware!"

He turned away, the silence loud,
His shadow long, his shoulders bowed.
"I never meant to bring you pain,
But love," he said, "was never sane."
""",
run_config= config
)
    
    print(result.final_output)
    print("Last Agent ==> ",result.last_agent.name)


if __name__ == "__main__":
     asyncio.run(main())
