# AI Travel Advisor Chat Bot

An AI-powered conversational travel advisor built with the OpenAI API. It gathers your destination, trip duration, interests, and budget through natural conversation, then generates a complete, personalized travel itinerary.

## Features

- *Conversational trip planning* — ask follow-up questions naturally until it has enough information (destination, duration, interests, and optional constraints like budget)
- *Structured itinerary export* — type finalize to get the trip plan as clean JSON (trip title, summary, day-by-day itinerary, practical tips, estimated budget)
- *Token usage tracking* — type usage to see prompt/completion token counts and estimated API cost for the session

## Project Structure


ai-travel-advisor/
├── src/
│   ├── main.py              # Entry point — runs the chat loop
│   └── advisor/
│       ├── __init__.py
│       ├── client.py        # OpenAI API client, response handling, usage tracking
│       ├── prompts.py       # System prompt defining the advisor's behavior
│       └── planner.py       # Conversation state and itinerary generation
├── .env.example              # Template for required environment variables
├── .gitignore
├── requirements.txt
└── README.md


## Setup

1. *Clone the repository*
   
   git clone https://github.com/kerondavid-debug/Project-AI-Travel-Advisor-Chat-bot.git
   cd Project-AI-Travel-Advisor-Chat-bot
   

2. *Create a virtual environment*
   
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # macOS/Linux
   

3. *Install dependencies*
   
   pip install -r requirements.txt
   

4. *Set up your API key*
   - Copy .env.example to .env
   - Add your OpenAI API key:
     
     OPENAI_API_KEY=your_key_here
     

## Usage

Run the chatbot:

python src/main.py


Chat naturally about your trip. Special commands:

| Command | Description |
|---|---|
| finalize | Generate the final itinerary as structured JSON |
| usage | Show token usage and estimated cost so far |
| quit / exit | End the session |

### Example


You: I want to plan a one week trip to Rwanda
Advisor: That sounds amazing! To help you plan, could you share your interests and budget?
You: wildlife, culture, and food. Budget around 2000 euros
Advisor: Got it! I'll now create your travel plan...
You: finalize
--- Final Itinerary (JSON) ---
{
  "trip_title": "...",
  "trip_summary": "...",
  "day_by_day": [...],
  "practical_tips": [...],
  "estimated_budget": "..."
}


## Notes

- Model used: gpt-4o-mini
- Conversation history is maintained in memory for the duration of each session
- Estimated costs are approximate, based on OpenAI's published per-token pricing
