
from transcript_store import save_message, get_transcript

room_id = "test-room"

save_message(room_id, "User", "What is Python?")
save_message(room_id, "Agent", "Python is a programming language.")

messages = get_transcript(room_id)

for msg in messages:
    print(msg)