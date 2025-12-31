import streamlit as st
import os
import sys
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# --- Initial Configuration ---
load_dotenv()
DEFAULT_MODEL = os.getenv("LLM", "llama3.1")

st.set_page_config(
    page_title="Doc LangChain AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Premium Custom CSS ---
st.markdown("""
    <style>
    /* Main background and font */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.8);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Chat message styling */
    .stChatMessage {
        background-color: rgba(30, 41, 59, 0.5) !important;
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 15px !important;
        margin-bottom: 1rem;
        backdrop-filter: blur(5px);
    }
    
    .stChatMessage[data-testid="stChatMessageUser"] {
        background-color: rgba(59, 130, 246, 0.1) !important;
        border: 1px solid rgba(59, 130, 246, 0.2);
    }

    /* Input area styling */
    .stChatInputContainer {
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        background-color: #0f172a;
    }

    /* Titles and labels */
    h1, h2, h3, .stMarkdown {
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }
    
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        background: linear-gradient(to right, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar: Configuration ---
with st.sidebar:
    st.markdown('<p class="sidebar-header">🤖 Control Center</p>', unsafe_allow_html=True)
    
    model_name = st.text_input("Model ID", value=DEFAULT_MODEL, help="Enter the Ollama model name (e.g., llama3.1)")
    
    st.markdown("---")
    
    # Persistent System Message
    system_message_content = st.text_area(
        "System Persona",
        value="You are a helpful and technical AI assistant specialized in coding and system design.",
        placeholder="Define how the AI should behave...",
        height=200,
        help="This persona will guide the AI's responses across the entire conversation."
    )
    
    st.markdown("---")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.info("The system persona is retained for every interaction unless you change it here.")

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Main Page Header ---
st.title("Assistant")
st.caption(f"Powered by Ollama • Running model: **{model_name}**")

# --- Display Conversation ---
for message in st.session_state.messages:
    # Logic to classify message group for the UI (Human vs AI)
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# --- Chat Input & AI Logic ---
if user_input := st.chat_input("How can I help you today?"):
    # Immediately show user message
    with st.chat_message("user"):
        st.write(user_input)
    
    # Store user message in history
    st.session_state.messages.append(HumanMessage(content=user_input))

    try:
        # Initialize LLM
        llm = ChatOllama(model=model_name, temperature=0)
        
        # Prepare the Prompt Template
        # We start with the current System Message defined in the sidebar
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_message_content),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{user_input}")
        ])

        # Build Chain
        chain = prompt | llm | StrOutputParser()

        # Execute and Stream Response
        with st.chat_message("assistant"):
            placeholder = st.empty()
            full_response = ""
            
            # Streaming implementation
            # Note: We pass the history excluding the last message (which is the current user input)
            # because the prompt template handles "{user_input}" separately.
            history_for_chain = st.session_state.messages[:-1]
            
            for chunk in chain.stream({
                "user_input": user_input,
                "history": history_for_chain
            }):
                full_response += chunk
                placeholder.markdown(full_response + "▌")
            
            placeholder.markdown(full_response)
        
        # Store AI response in history
        st.session_state.messages.append(AIMessage(content=full_response))

    except Exception as e:
        st.error(f"Error connecting to Ollama: {str(e)}")
        st.info("Please ensure Ollama is running (`ollama serve`) and the model is downloaded.")
