import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class APIClient:
    def __init__(self, model="gpt-4o-mini"):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in .env")
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.total_prompt_tokens = 0
        self.total_completion_tokens = 0

    def get_response(self, conversation_history):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=conversation_history
        )
        self.total_prompt_tokens += response.usage.prompt_tokens
        self.total_completion_tokens += response.usage.completion_tokens
        return response.choices[0].message.content
        
        
    
    def get_structured_itinerary(self, conversation_history):
        structured_prompt = conversation_history + [
            {"role": "user", "content": (
                "Based on everything discussed, generate the final travel itinerary "
                "as a JSON object with exactly these keys: "
                "trip_title (string), trip_summary (string), "
                "day_by_day (a list of objects, each with 'day' as int and 'activities' as string), "
                "practical_tips (a list of strings), "
                "estimated_budget (a string). "
                "Return ONLY valid JSON, nothing else."
            )}
        ]
        response = self.client.chat.completions.create(
            model=self.model,
            messages=structured_prompt,
            response_format={"type": "json_object"}
        )
        self.total_prompt_tokens += response.usage.prompt_tokens
        self.total_completion_tokens += response.usage.completion_tokens
        return response.choices[0].message.content
    
    def get_usage_summary(self):
        # gpt-4o-mini pricing (per 1M tokens): $0.15 input, $0.60 output
        input_cost = (self.total_prompt_tokens / 1_000_000) * 0.15
        output_cost = (self.total_completion_tokens / 1_000_000) * 0.60
        total_cost = input_cost + output_cost
        return (
            f"Prompt tokens: {self.total_prompt_tokens}\n"
            f"Completion tokens: {self.total_completion_tokens}\n"
            f"Estimated cost: ${total_cost:.6f}")






















