# AI Travel Advisor

## Overview
The AI Travel Advisor is a Python-based chatbot application designed to assist users in planning their travel itineraries. By leveraging an external API, the chatbot can provide personalized travel recommendations based on user preferences.

## Project Structure
```
ai-travel-advisor
├── src
│   ├── main.py               # Entry point of the application
│   ├── advisor
│   │   ├── __init__.py       # Package initialization
│   │   ├── client.py          # API client for external interactions
│   │   ├── prompts.py         # User prompt templates
│   │   └── planner.py         # Trip planning logic
│   └── config
│       ├── __init__.py       # Configuration package initialization
│       └── settings.py        # Loads environment variables and settings
├── tests
│   └── test_planner.py       # Unit tests for the TripPlanner class
├── .env.example               # Template for environment variables
├── .gitignore                 # Files to ignore in version control
├── requirements.txt           # Required Python packages
├── pyproject.toml            # Project metadata and dependency management
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd ai-travel-advisor
   ```

2. **Create a Virtual Environment**
   It is recommended to create a virtual environment to manage dependencies.
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Required Packages**
   Install the necessary packages listed in `requirements.txt`.
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Environment Variables**
   - Rename `.env.example` to `.env`.
   - Fill in your API key and any other required environment variables in the `.env` file.

5. **Run the Application**
   Start the chatbot by running the main script.
   ```bash
   python src/main.py
   ```

## Usage
Once the application is running, you can interact with the chatbot to receive travel recommendations and plan your itinerary. Follow the prompts provided by the chatbot to input your travel preferences.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.