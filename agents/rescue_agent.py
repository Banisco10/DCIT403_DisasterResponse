import asyncio
from spade.agent import Agent
from spade.behaviour import FSMBehaviour, State, CyclicBehaviour
from spade.message import Message

class MonitorState(State):
    async def run(self):
        print("[RESCUE] Monitoring situation...")
        self.set_next_state("RESPOND")

class RespondState(State):
    async def run(self):
        print("[RESCUE] Responding to disaster event!")
        self.set_next_state("MONITOR")

class ReceiveBehaviour(CyclicBehaviour):
    async def run(self):
        msg = await self.receive(timeout=10)
        if msg:
            print(f"[RESCUE] Received: {msg.body}")
            if "HIGH" in msg.body:
                print("[RESCUE] Deploying emergency rescue team!")
            else:
                print("[RESCUE] Situation under control.")

class RescueFSM(FSMBehaviour):
    async def on_start(self):
        print("[RESCUE FSM] Starting FSM...")

class RescueAgent(Agent):
    async def setup(self):
      
        fsm = RescueFSM()
        fsm.add_state(name="MONITOR", state=MonitorState(), initial=True)
        fsm.add_state(name="RESPOND", state=RespondState())
        fsm.add_transition(source="MONITOR", dest="RESPOND")
        fsm.add_transition(source="RESPOND", dest="MONITOR")
        self.add_behaviour(fsm)

        
        self.add_behaviour(ReceiveBehaviour())

async def main():
    agent = RescueAgent(
        "agent_basic@xmpp.jp",
        "banisco10",
        verify_security=False
    )
    await agent.start(auto_register=False)
    await asyncio.sleep(30) 
    await agent.stop()

if __name__ == "__main__":
    asyncio.run(main())
