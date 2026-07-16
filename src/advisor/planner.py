from advisor.client import APIClient
from advisor.prompts import SYSTEM_PROMPT

class TripPlanner:
    def __init__(self):
        self.client = APIClient()
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    def send_message(self, user_input):
        self.conversation_history.append(
            {"role": "user", "content": user_input}
        )
        reply = self.client.get_response(self.conversation_history)
        self.conversation_history.append(
            {"role": "assistant", "content": reply}
        )
        return reply
    def get_final_itinerary(self):
        return self.client.get_structured_itinerary(self.conversation_history)
    
    def get_usage_summary(self):
        return self.client.get_usage_summary()