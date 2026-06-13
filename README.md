# AI Health & Fitness Plan Generator

A personalized health and fitness planning app powered by Google Gemini AI.

## Features

- Personalized meal plans based on dietary preferences
- Customized workout routines for your fitness goals
- Integrated health strategy combining diet and exercise
- Beautiful, intuitive UI for easy navigation

## Setup

1. Clone the repository:
```bash
git clone https://github.com/Siddharth-Dangi/fitness_ai.git
cd fitness_ai
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure your API key:
   - Create a `.env` file in the root directory
   - Add your Google Gemini API key:
     ```
     GOOGLE_API_KEY=your_actual_api_key_here
     ```

5. Run the app:
```bash
streamlit run fitness.py
```

## Getting Your API Key

1. Visit [Google AI Studio](https://aistudio.google.com)
2. Click "Get API Key" in the left sidebar
3. Create a new project or select existing one
4. Copy your API key and add it to `.env`

## Deployment

Deploy on Streamlit Cloud:
1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select this repository and click "Deploy"
5. Add your `GOOGLE_API_KEY` in the Secrets section

## Usage

1. Enter your personal information (age, weight, height)
2. Select your activity level and dietary preference
3. Choose your fitness goal
4. Click "Generate Health Plan"
5. Get your personalized meal plan, workout routine, and integrated health strategy

## License

MIT License
