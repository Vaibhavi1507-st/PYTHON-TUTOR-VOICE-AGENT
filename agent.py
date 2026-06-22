import os
import uuid

from transcript_store import save_message
from dotenv import load_dotenv
from livekit.plugins import openai,cartesia, deepgram
from livekit.agents import(
    Agent,
    AgentSession,
    JobContext,
    WorkerOptions,
    cli,
)
load_dotenv()
class PythonTutor(Agent):
    def __init__(self):
        super().__init__(
            instructions="""
            You are a friendly Python tutor.
            Explain concepts simply.
            Help students learn Python.
            """
        )


async def entrypoint(ctx: JobContext):
      session_id = str(uuid.uuid4())

      print("Session ID:", session_id)
      
      session = AgentSession(
        stt=deepgram.STT(),
        llm=openai.LLM(
            model="openai/gpt-4o-mini",
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY")       
        ),
            tts=cartesia.TTS()

    )
      @session.on("conversation_item_added")
      def on_conversation_item(event):

        item = event.item

        if hasattr(item, "role") and hasattr(item, "content"):

           role = item.role

           text = " ".join(item.content)

           save_message(
               session_id,
               role,
               text
    )

           print(f"Saved: {role} -> {text}")
    
      await session.start(
        room=ctx.room,
        agent=PythonTutor()
    )
    

      await session.generate_reply(
        instructions="Introduce yourself as a Python tutor."
    )


if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint
        )
    )