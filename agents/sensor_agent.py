import asyncio
import random
from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour
from spade.message import Message

class SensorBehaviour(PeriodicBehaviour):
    async def run(self):
        # Simulated disaster event
        event = {
            "severity": random.choice(["LOW", "MEDIUM", "HIGH"]),
            "location": random.choice(["Zone A", "Zone B", "Zone C"])
        }
        print(f"[SENSOR] Detected disaster at {event['location']} with severity {event['severity']}")

        # Send message to RescueAgent
        msg = Message(to="rescue@xmpp.jp")  # RescueAgent XMPP
        msg.set_metadata("performative", "inform")
        msg.body = f"{event['severity']} at {event['location']}"
        await self.send(msg)

class SensorAgent(Agent):
    async def setup(self):
        self.add_behaviour(SensorBehaviour(period=5))

async def main():
    agent = SensorAgent(
        "agent_basic@xmpp.jp",  # your XMPP account
        "banisco10",
        verify_security=False
    )
    await agent.start(auto_register=False)
    await asyncio.sleep(30)  # run for 30 seconds
    await agent.stop()

if __name__ == "__main__":
    asyncio.run(main())
