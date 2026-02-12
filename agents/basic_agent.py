import asyncio
from spade.agent import Agent
from spade.behaviour import OneShotBehaviour

class HelloBehaviour(OneShotBehaviour):
    async def run(self):
        print("Hello! I am a basic SPADE agent.")
        await self.agent.stop()

class BasicAgent(Agent):
    async def setup(self):
        print("Agent starting...")
        self.add_behaviour(HelloBehaviour())

async def main():
    agent = BasicAgent(
        "agent_basic@xmpp.jp",    # your XMPP account
        "banisco10",     # your XMPP password
        verify_security=False
    )
    await agent.start(auto_register=False)

if __name__ == "__main__":
    asyncio.run(main())
