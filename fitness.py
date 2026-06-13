import os
import streamlit as st
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools

# Load environment variables from .env file
load_dotenv()

# Initialize session state for API key
if "api_key" not in st.session_state:
    st.session_state.api_key = os.getenv("GOOGLE_API_KEY")

# Get API key - prioritize user input over environment variable
GOOGLE_API_KEY = st.session_state.api_key or os.getenv("GOOGLE_API_KEY")

# Dietary Planner Agent
dietary_planner = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="Creates personalized dietary plans based on user input.",
    instructions=[
        "Generate a diet plan with breakfast, lunch, dinner, and snacks.",
        "Consider dietary preferences like Keto, Vegetarian, or Low Carb.",
        "Ensure proper hydration and electrolyte balance.",
        "Provide nutritional breakdown including macronutrients and vitamins.",
        "Suggest meal preparation tips for easy implementation.",
        "If necessary, search the web using DuckDuckGo for additional information.",
    ],
    tools=[DuckDuckGoTools()],
    markdown=True
)

# Function to get a personalized meal plan
def get_meal_plan(age, weight, height, activity_level, dietary_preference, fitness_goal):
    prompt = (f"Create a personalized meal plan for a {age}-year-old person, weighing {weight}kg, "
              f"{height}cm tall, with an activity level of '{activity_level}', following a "
              f"'{dietary_preference}' diet, aiming to achieve '{fitness_goal}'.")
    return dietary_planner.run(prompt)

# Fitness Trainer Agent
fitness_trainer = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="Generates customized workout routines based on fitness goals.",
    instructions=[
        "Create a workout plan including warm-ups, main exercises, and cool-downs.",
        "Adjust workouts based on fitness level: Beginner, Intermediate, Advanced.",
        "Consider weight loss, muscle gain, endurance, or flexibility goals.",
        "Provide safety tips and injury prevention advice.",
        "Suggest progress tracking methods for motivation.",
        "If necessary, search the web using DuckDuckGo for additional information.",
    ],
    tools=[DuckDuckGoTools()],
    markdown=True
)

# Function to get a personalized fitness plan
def get_fitness_plan(age, weight, height, activity_level, fitness_goal):
    prompt = (f"Generate a workout plan for a {age}-year-old person, weighing {weight}kg, "
              f"{height}cm tall, with an activity level of '{activity_level}', "
              f"aiming to achieve '{fitness_goal}'. Include warm-ups, exercises, and cool-downs.")
    return fitness_trainer.run(prompt)

# Team Lead Agent (combines both meal and fitness plans)
team_lead = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    description="Combines diet and workout plans into a holistic health strategy.",
    instructions=[
        "Merge personalized diet and fitness plans for a comprehensive approach, Use Tables if possible.",
        "Ensure alignment between diet and exercise for optimal results.",
        "Suggest lifestyle tips for motivation and consistency.",
        "Provide guidance on tracking progress and adjusting plans over time."
    ],
    markdown=True
)

# Function to get a full health plan
def get_full_health_plan(name, age, weight, height, activity_level, dietary_preference, fitness_goal):
    meal_plan = get_meal_plan(age, weight, height, activity_level, dietary_preference, fitness_goal)
    fitness_plan = get_fitness_plan(age, weight, height, activity_level, fitness_goal)
    
    return team_lead.run(
        f"Greet the customer,{name}\n\n"
        f"User Information: {age} years old, {weight}kg, {height}cm, activity level: {activity_level}.\n\n"
        f"Fitness Goal: {fitness_goal}\n\n"
        f"Meal Plan:\n{meal_plan}\n\n"
        f"Workout Plan:\n{fitness_plan}\n\n"
        f"Provide a holistic health strategy integrating both plans."
    )


# Set up Streamlit UI with a fitness theme
st.set_page_config(page_title="AI Health & Fitness Plan", page_icon="🏋️‍♂️", layout="wide", initial_sidebar_state="expanded")

# Custom Styles for a Fitness and Health Theme
st.markdown("""
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        .main {
            background-color: #f8f9fa;
        }
        
        .title {
            text-align: center;
            font-size: 56px;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 10px;
            letter-spacing: -1px;
        }
        
        .subtitle {
            text-align: center;
            font-size: 20px;
            color: #555;
            font-weight: 500;
            margin-bottom: 30px;
        }
        
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
            text-align: center;
            margin: 10px 0;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(102, 126, 234, 0.3);
        }
        
        .metric-label {
            font-size: 12px;
            opacity: 0.9;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 600;
        }
        
        .metric-value {
            font-size: 28px;
            font-weight: 800;
            margin-top: 8px;
        }
        
        .input-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            margin-bottom: 20px;
            border-left: 5px solid #667eea;
        }
        
        .input-section h3 {
            color: #667eea;
            font-size: 22px;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .goal-card {
            background: white;
            padding: 25px;
            margin: 15px 0;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            border-left: 5px solid #764ba2;
            transition: all 0.3s ease;
        }
        
        .goal-card:hover {
            transform: translateX(5px);
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
        }
        
        .goal-card h4 {
            color: #667eea;
            font-size: 20px;
            margin-bottom: 12px;
        }
        
        .goal-card p {
            color: #666;
            line-height: 1.6;
            font-size: 15px;
        }
        
        .generate-btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 40px;
            border: none;
            border-radius: 10px;
            font-weight: 700;
            font-size: 16px;
            cursor: pointer;
            width: 100%;
            margin-top: 20px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .generate-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4);
        }
        
        .result-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
            border-top: 5px solid #667eea;
            margin-top: 30px;
        }
        
        .result-section h2 {
            color: #667eea;
            margin-bottom: 20px;
            font-size: 28px;
        }
        
        .success-badge {
            display: inline-block;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 8px 16px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 700;
            margin-bottom: 15px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .divider {
            height: 2px;
            background: linear-gradient(90deg, #667eea, #764ba2, #667eea);
            margin: 40px 0;
            border: none;
        }
        
        .sidebar .stRadio > label {
            font-weight: 600;
            color: #667eea;
        }
        
        .sidebar .stNumberInput > label {
            font-weight: 600;
            color: #667eea;
        }
        
        .sidebar .stSelectbox > label {
            font-weight: 600;
            color: #667eea;
        }
    </style>
""", unsafe_allow_html=True)

# Title and Subtitle
st.markdown('<h1 class="title">AI Health & Fitness Plan Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Transform Your Health with AI-Powered Personalization</p>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Sidebar styling
st.sidebar.header("Your Profile")

# API Key Configuration Section
st.sidebar.markdown("---")
st.sidebar.subheader("API Configuration")
api_key_input = st.sidebar.text_input(
    "Gemini API Key",
    value=st.session_state.api_key or "",
    type="password",
    placeholder="Paste your Google Gemini API key here"
)

if api_key_input:
    st.session_state.api_key = api_key_input
    os.environ["GOOGLE_API_KEY"] = api_key_input
    st.sidebar.success("API key configured!")
elif not st.session_state.api_key:
    st.sidebar.warning("No API key found. Please provide one to use the app.")

st.sidebar.markdown("---")

# Create organized sections in sidebar
with st.sidebar:
    st.subheader("Personal Information")
    age = st.number_input("Age (years)", min_value=10, max_value=100, value=25, step=1)
    weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70, step=1)
    height = st.number_input("Height (cm)", min_value=100, max_value=250, value=170, step=1)
    
    st.divider()
    
    st.subheader("Fitness Preferences")
    activity_level = st.selectbox("Activity Level", ["Low", "Moderate", "High"])
    dietary_preference = st.selectbox("Dietary Preference", ["Keto", "Vegetarian", "Low Carb", "Balanced"])
    fitness_goal = st.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "Endurance", "Flexibility"])

# Main content area
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Age</div>
            <div class="metric-value">{age}</div>
            <div class="metric-label">years</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Weight</div>
            <div class="metric-value">{weight}</div>
            <div class="metric-label">kg</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Height</div>
            <div class="metric-value">{height}</div>
            <div class="metric-label">cm</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Personal information input section
st.markdown('<div class="input-section">', unsafe_allow_html=True)
st.markdown('<h3>Tell Us Your Name</h3>', unsafe_allow_html=True)
name = st.text_input("Your name", "John Doe", placeholder="Enter your first name")
st.markdown('</div>', unsafe_allow_html=True)

# Generate button in sidebar
st.sidebar.markdown('<div class="divider"></div>', unsafe_allow_html=True)
generate_clicked = st.sidebar.button("Generate Health Plan", key="generate_btn", use_container_width=True)

# Main section
if generate_clicked:
    if not st.session_state.api_key:
        st.error("Please add your Gemini API key in the sidebar first!")
    elif not age or not weight or not height or not name:
        st.error("Please fill in all required fields in the sidebar.")
    else:
        # Progress indicator
        progress_placeholder = st.empty()
        status_placeholder = st.empty()
        
        with progress_placeholder.container():
            progress_bar = st.progress(0)
            status_placeholder.info("Analyzing your profile...")
        
        try:
            # Update progress
            progress_bar.progress(25)
            status_placeholder.info("Creating personalized meal plan...")
            
            meal_plan = get_meal_plan(age, weight, height, activity_level, dietary_preference, fitness_goal)
            progress_bar.progress(50)
            
            status_placeholder.info("Generating workout routine...")
            fitness_plan = get_fitness_plan(age, weight, height, activity_level, fitness_goal)
            progress_bar.progress(75)
            
            status_placeholder.info("Synthesizing comprehensive health strategy...")
            full_health_plan = get_full_health_plan(name, age, weight, height, activity_level, dietary_preference, fitness_goal)
            progress_bar.progress(100)
            
            # Clear progress indicators
            progress_placeholder.empty()
            status_placeholder.empty()
            
            # Display results
            st.markdown('<div class="result-section">', unsafe_allow_html=True)
            st.markdown(f'<div class="success-badge">Plan Generated Successfully</div>', unsafe_allow_html=True)
            st.markdown(f'<h2>Your Personalized Health Plan, {name}!</h2>', unsafe_allow_html=True)
            st.markdown(full_health_plan.content)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
            
            # Motivational section
            st.markdown("""
                <div class="goal-card">
                    <h4>Your Fitness Journey Starts Now!</h4>
                    <p>
                    Consistency is the key to success! Follow your personalized plan, stay committed to your goals, 
                    and remember that every small step counts. You have the power to transform your life. 
                    Let's get started!
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
else:
    # Show guidance when not generated
    st.markdown("""
        <div class="goal-card">
            <h4>Getting Started</h4>
            <p>
            Fill in your personal information and preferences in the sidebar, then click 
            <strong>"Generate Health Plan"</strong> to receive your personalized fitness and nutrition strategy 
            powered by AI.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
        <div class="goal-card">
            <h4>How to Get a Gemini API Key</h4>
            <p>
            <strong>Step 1:</strong> Visit <a href="https://aistudio.google.com" target="_blank">Google AI Studio</a><br>
            <strong>Step 2:</strong> Click "Get API Key" in the left sidebar<br>
            <strong>Step 3:</strong> Create a new project or select existing one<br>
            <strong>Step 4:</strong> Copy your API key<br>
            <strong>Step 5:</strong> Paste it in the "Gemini API Key" field in the sidebar
            </p>
        </div>
    """, unsafe_allow_html=True)