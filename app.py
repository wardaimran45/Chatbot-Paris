import os
import streamlit as st
from openai import OpenAI
import openai  # Imported to catch specific OpenAI exceptions

# 1. Page Configuration
st.set_page_config(
    page_title="Parisian Tour Guide", 
    page_icon="🗼", 
    layout="centered"
)

# 2. Initialize the OpenAI Client
API_KEY = "Your Open AI API Key"
model = "gpt-4o-mini"
client = OpenAI(api_key=API_KEY)

st.title("🗼 Parisian Tour Guide Chatbot")
st.write("Welcome to Paris! Your guide is ready.")
st.markdown("---")

# 3. Initialize Conversation History
if "conversation" not in st.session_state:
    st.session_state.conversation = [
        {"role": "system", "content": "You are a helpful and knowledgeable Parisian tour guide."}
    ]

# 4. Sidebar for Predefined Assignment Prompts
st.sidebar.header("Assignment Prompts")
preset_query = None

if st.sidebar.button("🚗 Driving Distance"):
    preset_query = "How far away is the Louvre from the Eiffel Tower (in miles) if you are driving?"
if st.sidebar.button("🏛️ Arc de Triomphe Location"):
    preset_query = "Where is the Arc de Triomphe?"
if st.sidebar.button("🎨 Must-See Artworks"):
    preset_query = "What are the must-see artworks at the Louvre Museum?"

# 5. Display Past Chat History
for message in st.session_state.conversation[1:]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Fallback generator for when the API key runs out of funds
def get_fallback_response(question):
    q_lower = question.lower()
    if "driving" in q_lower or "miles" in q_lower:
        return "The driving distance between the Louvre and the Eiffel Tower is approximately 2.8 miles, depending on traffic."
    elif "arc de triomphe" in q_lower:
        return "The Arc de Triomphe is located at Place Charles de Gaulle, standing at the western end of the Avenue des Champs-Élysées."
    elif "artworks" in q_lower:
        return "Must-see masterpieces at the Louvre include the 'Mona Lisa', 'Venus de Milo', and 'Winged Victory of Samothrace'."
    return f"I can't access the live AI right now due to a billing issue, but that's a great question about Paris!"

# 6. Handle Inputs
user_input = st.chat_input("Ask your tour guide something about Paris...")
active_query = preset_query or user_input

if active_query:
    with st.chat_message("user"):
        st.write(active_query)
    
    st.session_state.conversation.append({"role": "user", "content": active_query})
    
    with st.chat_message("assistant"):
        with st.spinner("Connecting to guide..."):
            try:
                # Attempt to get a live response from OpenAI
                response = client.chat.completions.create(
                    model=model,
                    messages=st.session_state.conversation,
                    temperature=0.0,
                    max_tokens=100
                )
                assistant_response = response.choices[0].message.content
                
            except openai.RateLimitError as e:
                # Catch the quota limit error cleanly without crashing!
                st.error("⚠️ OpenAI Account Notice: Your API key has run out of credits or hit its quota limit.")
                st.info("🤖 Switching to Local Demo Mode to process your request...")
                
                # Fetch our backup answer
                assistant_response = get_fallback_response(active_query)
            
            except Exception as e:
                # Catch any other unexpected network or setup issues
                st.error(f"An unexpected error occurred: {e}")
                assistant_response = get_fallback_response(active_query)

            # Display the result (either real or fallback fallback)
            st.write(assistant_response)
            
    st.session_state.conversation.append({"role": "assistant", "content": assistant_response})