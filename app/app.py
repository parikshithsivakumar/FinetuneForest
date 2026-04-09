import sys
import os
import random
import pandas as pd
import plotly.express as px
import pydeck as pdk

# Define the absolute path to the 'models' directory
models_path = r'C:\DriveE\nlp\models'

# Add the 'models' directory to the Python path
sys.path.append(models_path)

import streamlit as st
from model_inference import predict_sentiment  # Import sentiment analysis function

# Title of the app
st.title("Deforestation Community Engagement Platform")

# Load the external CSS file for styling using an absolute path
def load_css():
    # Absolute path to style.css
    css_path = r'C:\DriveE\nlp\app\style.css'  # Update the path to the absolute location of style.css
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Call the load_css function to apply styles
load_css()

# Sidebar for navigation
st.sidebar.title("Navigation")
option = st.sidebar.radio("Select a section",
                          ["Home", "Sentiment Analysis", "News Feed", "Community Chat", "Environmental Challenges"])

# ----------------------- Home Section -----------------------
if option == "Home":
    st.header("Welcome to the Deforestation Platform!")

    # Define city data with coordinates and counts using a dictionary
    city_data = {
        "kenya": {"lat": 1.2921, "lon": 36.8219, "count": 23},
        "Chogul": {"lat": 19.2583, "lon": 77.1535, "count": 23},
        "Ghaziabad": {"lat": 28.6139, "lon": 77.2090, "count": 27},
        "Europes": {"lat": 48.8566, "lon": 2.3522, "count": 27},
        "RT": {"lat": 19.0760, "lon": 72.8777, "count": 28},
        "Delhi": {"lat": 28.6139, "lon": 77.2090, "count": 29},
        "Kolkata": {"lat": 22.5726, "lon": 88.3639, "count": 29},
        "Surat": {"lat": 21.1702, "lon": 72.8311, "count": 29},
        "Patna": {"lat": 25.5941, "lon": 85.1376, "count": 29},
        "Ahmedabad": {"lat": 23.0225, "lon": 72.5714, "count": 29},
        "Chennai": {"lat": 13.0827, "lon": 80.2707, "count": 30},
        "Nagpur": {"lat": 21.1458, "lon": 79.0882, "count": 31},
        "Kanpur": {"lat": 26.4499, "lon": 80.3319, "count": 31},
        "Agra": {"lat": 27.1767, "lon": 78.0081, "count": 31},
        "Ludhiana": {"lat": 30.9009, "lon": 75.8573, "count": 32},
        "Jaipur": {"lat": 26.9124, "lon": 75.7873, "count": 34},
        "Indore": {"lat": 22.7196, "lon": 75.8577, "count": 34},
        "Madurai": {"lat": 9.9250, "lon": 78.1193, "count": 36},
        "Pune": {"lat": 18.5204, "lon": 73.8567, "count": 37},
        "Vadodara": {"lat": 22.3072, "lon": 73.1812, "count": 38},
        "Lucknow": {"lat": 26.8467, "lon": 80.9462, "count": 39},
        "Bangalore": {"lat": 12.9716, "lon": 77.5946, "count": 39},
        "Mumbai": {"lat": 19.0760, "lon": 72.8777, "count": 39},
        "Hyderabad": {"lat": 17.3850, "lon": 78.4867, "count": 41}
    }

    # Convert the dictionary into a list for pydeck
    locations = [
        {
            "city": city,
            "lat": data["lat"],
            "lon": data["lon"],
            "count": data["count"]
        }
        for city, data in city_data.items()
    ]

    # Create a pydeck Deck with a 3D globe view
    view = pdk.ViewState(latitude=20.5937, longitude=78.9629, zoom=4, pitch=40, bearing=0)

    # Create a scatterplot layer to represent the cities and their counts
    scatterplot_layer = pdk.Layer(
        "ScatterplotLayer",
        data=locations,
        get_position=["lon", "lat"],
        get_radius=50000,  # Size of the points
        get_color=["count * 10", "count * 5", "count * 2", 140],  # Color based on count
        pickable=True,
        auto_highlight=True,
        opacity=0.7
    )

    # Render the map in Streamlit
    deck = pdk.Deck(
        initial_view_state=view,
        layers=[scatterplot_layer],
        tooltip={"text": "{city}\nCount: {count}"}
    )

    # Display the 3D globe in Streamlit
    st.pydeck_chart(deck)
# -------------------- Sentiment Analysis Section --------------------
elif option == "Sentiment Analysis":
    st.header("Deforestation Sentiment Analysis")

    # Input for user comment
    user_input = st.text_input("Enter your comment about deforestation:")

    # If the user enters a comment, analyze sentiment
    if user_input:
        sentiment = predict_sentiment(user_input)
        st.write(f"Sentiment: {sentiment[0]['label']}")
        st.write(f"Confidence: {sentiment[0]['score']:.2f}")
        st.write("\nThis sentiment analysis helps in understanding public opinion about environmental issues.")

# -------------------- News Feed Section -------------------------
elif option == "News Feed":

    # Assuming you have a dataset with the column 'cleaned_text'
    df = pd.read_csv('deforestation_tweets_with_filled_user_activity_updated_new_final.csv')

    st.markdown("""
        <style>
        .news-container {
            background-color: #333;  /* Dark gray background for better contrast */
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        .news-container:hover {
            transform: translateY(-5px);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.3);
        }
        .news-header {
            font-size: 18px;
            font-weight: bold;
            color: #fff;  /* White text for header */
        }
        .news-date {
            font-size: 14px;
            color: #bbb;  /* Light gray for date */
            margin-top: 5px;
        }
        .news-summary {
            font-size: 16px;
            color: #fff;  /* White text for summary */
            margin-top: 10px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Display the header
    st.header("Real-time News Feed")
    st.write("""
        Stay updated with the latest news related to deforestation, and climate change.
        You can participate in discussions, share opinions, and see real-time sentiment analysis.
    """)

    # Check if 'cleaned_text' column exists in dataset
    if 'cleaned_text' not in df.columns:
        st.error("Dataset is missing the 'cleaned_text' column.")
    else:
        # Randomly select 4 rows from the 'cleaned_text' column
        selected_news = df['cleaned_text'].sample(n=4, random_state=42)  # Adjust random_state for reproducibility

        # Loop through each selected news entry and display it
        for i, news_item in enumerate(selected_news):
            # Display the cleaned text
            st.markdown(f"""
                <div class="news-container">
                    <p>{news_item}</p>
                </div>
            """, unsafe_allow_html=True)

            # Buttons for like, comment, and share
            col1, col2, col3 = st.columns(3)

            with col1:
                if st.button(f"Like {i + 1}"):
                    st.write(f"You liked news item {i + 1}!")

            with col2:
                if st.button(f"Comment {i + 1}"):
                    st.text_input(f"Comment on news item {i + 1}:")

            with col3:
                if st.button(f"Share {i + 1}"):
                    st.write(f"You shared news item {i + 1}!")


# -------------------- Community Chat Section -------------------
elif option == "Community Chat":
    st.header("Community Chat")
    st.write("""
        This section allows you to see what people are saying about deforestation,and the environment.
        You can comment and see sentiment analysis of other people's comments.
    """)

    # Input for community comments
    community_input = st.text_area("Share your thoughts about deforestation:")

    # If the user enters a comment, analyze sentiment and display it
    if community_input:
        sentiment = predict_sentiment(community_input)
        st.write(f"Sentiment: {sentiment[0]['label']}")
        st.write(f"Confidence: {sentiment[0]['score']:.2f}")
        st.write("\nThis sentiment analysis helps you understand how your opinion aligns with the community's views.")

# -------------------- Environmental Challenges Section ------------
elif option == "Environmental Challenges":
    # Header and intro message
    st.header("Participate in Environmental Challenges")

    st.write("""
           Participate in environmental challenges like tree planting, reducing plastic use, and more. You can earn points 
           and rewards for your efforts. Keep track of your progress and engage with others in the community.
    """)

    # Initialize session state variables for progress tracking if not already set
    if 'tree_progress' not in st.session_state:
        st.session_state.tree_progress = 0  # Default to 0 trees planted
    if 'plastic_progress' not in st.session_state:
        st.session_state.plastic_progress = 0  # Default to 0 bottles recycled
    if 'water_progress' not in st.session_state:
        st.session_state.water_progress = 0  # Default to 0 liters conserved

    # Challenge 1: Tree Planting Challenge
    st.subheader("🌳 Tree Planting Challenge")
    challenge_1_image = "https://www.ox.ac.uk/sites/files/oxford/styles/ow_medium_feature/s3/field/field_image_main/Conservation%20tree%20planting.jpg?itok=9l_X4__U"  # Image URL
    st.image(challenge_1_image)

    # Button to start the Tree Planting challenge
    challenge_1_button = st.button("Start Tree Planting Challenge")

    # When the button is clicked, show a random progress in the progress tracker for Challenge 1
    if challenge_1_button:
        random_progress_1 = random.randint(0, 100)  # Generate random progress
        st.session_state.tree_progress = random_progress_1  # Update progress in session state

        # Display the progress bar for Challenge 1
        st.write(f"Your current progress: {random_progress_1}%")
        st.progress(random_progress_1)

    # Challenge 2: Plastic Waste Reduction
    st.subheader("🚯 Plastic Waste Reduction")
    challenge_2_image = "https://www.cleanlink.com/resources/editorial/2022/28711-bottles-sstock-1987882304.jpg"  # Image URL
    st.image(challenge_2_image)

    # Button to start the Plastic Waste Reduction challenge
    challenge_2_button = st.button("Start Plastic Waste Reduction")

    # When the button is clicked, show a random progress in the progress tracker for Challenge 2
    if challenge_2_button:
        random_progress_2 = random.randint(0, 100)  # Generate random progress
        st.session_state.plastic_progress = random_progress_2  # Update progress in session state

        # Display the progress bar for Challenge 2
        st.write(f"Your current progress: {random_progress_2}%")
        st.progress(random_progress_2)

    # Challenge 3: Water Conservation
    st.subheader("💧 Water Conservation")
    challenge_3_image = "https://img.freepik.com/premium-photo/protecting-our-planet-global-conservation-effort-generative-ai_804788-83903.jpg"  # Image URL
    st.image(challenge_3_image)

    # Button to start the Water Conservation challenge
    challenge_3_button = st.button("Start Water Conservation")

    # When the button is clicked, show a random progress in the progress tracker for Challenge 3
    if challenge_3_button:
        random_progress_3 = random.randint(0, 100)  # Generate random progress
        st.session_state.water_progress = random_progress_3  # Update progress in session state

        # Display the progress bar for Challenge 3
        st.write(f"Your current progress: {random_progress_3}%")
        st.progress(random_progress_3)
