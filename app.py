import streamlit as st
from agents.planner import planner_agent
from agents.scheduler import scheduler_agent
from agents.critic import critic_agent
from agents.improver import improver_agent

st.set_page_config(page_title="Study Planner", layout="wide", initial_sidebar_state="expanded")

# Custom styling
st.markdown("""
    <style>
    .main {
        padding-top: 1rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 16px;
        font-weight: bold;
    }
    .step-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        border-left: 4px solid #1f77b4;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📚 AI Study Planner")
st.markdown("Create personalized, optimized study plans powered by AI agents")

# Initialize session state
if "topic" not in st.session_state:
    st.session_state.topic = ""
if "subtopics" not in st.session_state:
    st.session_state.subtopics = ""
if "plan" not in st.session_state:
    st.session_state.plan = ""
if "critique" not in st.session_state:
    st.session_state.critique = ""
if "final_plan" not in st.session_state:
    st.session_state.final_plan = ""

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.markdown("Configure your study plan generation")
    
    api_choice = st.radio("Select API:", ["Ollama (Local)", "Gemini (Cloud)"])
    st.caption("Ollama runs locally, Gemini requires API key")

# Main content
tab1, tab2, tab3 = st.tabs(["🎯 Generate Plan", "📊 View Progress", "📥 Import/Export"])

with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Enter Your Study Topic")
        topic_input = st.text_input(
            "What would you like to study?",
            placeholder="e.g., Machine Learning, Python Basics, Web Development...",
            key="topic_input"
        )
    
    with col2:
        st.write("")
        st.write("")
        generate_btn = st.button("🚀 Generate Plan", use_container_width=True, type="primary")
    
    if generate_btn and topic_input:
        st.session_state.topic = topic_input
        
        # Step 1: Planning
        with st.container():
            st.markdown('<div class="step-box">', unsafe_allow_html=True)
            col1, col2 = st.columns([0.8, 0.2])
            with col1:
                st.subheader("🧠 Step 1: Planning")
                st.caption("Breaking down the topic into subtopics...")
            with col2:
                pass
            
            with st.spinner("Analyzing topic..."):
                st.session_state.subtopics = planner_agent(topic_input)
            
            st.write(st.session_state.subtopics)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Step 2: Scheduling
        with st.container():
            st.markdown('<div class="step-box">', unsafe_allow_html=True)
            col1, col2 = st.columns([0.8, 0.2])
            with col1:
                st.subheader("⏱️ Step 2: Scheduling")
                st.caption("Creating a 7-day study schedule...")
            with col2:
                pass
            
            with st.spinner("Creating schedule..."):
                st.session_state.plan = scheduler_agent(st.session_state.subtopics)
            
            st.write(st.session_state.plan)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Step 3: Critiquing
        with st.container():
            st.markdown('<div class="step-box">', unsafe_allow_html=True)
            col1, col2 = st.columns([0.8, 0.2])
            with col1:
                st.subheader("🔍 Step 3: Critiquing")
                st.caption("Analyzing for improvements...")
            with col2:
                pass
            
            with st.spinner("Analyzing plan..."):
                st.session_state.critique = critic_agent(st.session_state.plan)
            
            st.write(st.session_state.critique)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Step 4: Improving
        with st.container():
            st.markdown('<div class="step-box">', unsafe_allow_html=True)
            col1, col2 = st.columns([0.8, 0.2])
            with col1:
                st.subheader("🔁 Step 4: Improving")
                st.caption("Generating final optimized plan...")
            with col2:
                pass
            
            with st.spinner("Optimizing plan..."):
                st.session_state.final_plan = improver_agent(st.session_state.plan, st.session_state.critique)
            
            st.write(st.session_state.final_plan)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Success message
        st.success("✅ Study plan generated successfully!")

with tab2:
    st.subheader("📊 Plan Generation Progress")
    
    if not st.session_state.topic:
        st.info("📝 Generate a plan first to see progress here")
    else:
        # Progress tracker
        progress_items = [
            ("🧠 Planning", st.session_state.subtopics),
            ("⏱️ Scheduling", st.session_state.plan),
            ("🔍 Critiquing", st.session_state.critique),
            ("🔁 Improving", st.session_state.final_plan),
        ]
        
        completed = sum(1 for _, content in progress_items if content)
        st.progress(completed / 4, f"Progress: {completed}/4 steps")
        
        st.write("")
        for step_name, content in progress_items:
            if content:
                with st.expander(f"✅ {step_name}"):
                    st.write(content)
            else:
                st.warning(f"⏳ {step_name} - Pending")

with tab3:
    st.subheader("📥 Import / Export Plan")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**📤 Export Current Plan**")
        if st.session_state.final_plan:
            export_text = f"""
TOPIC: {st.session_state.topic}

SUBTOPICS:
{st.session_state.subtopics}

STUDY SCHEDULE:
{st.session_state.plan}

CRITIQUE:
{st.session_state.critique}

FINAL PLAN:
{st.session_state.final_plan}
"""
            st.download_button(
                label="📥 Download as TXT",
                data=export_text,
                file_name=f"study_plan_{st.session_state.topic.replace(' ', '_')}.txt",
                mime="text/plain"
            )
        else:
            st.info("Generate a plan first to export")
    
    with col2:
        st.write("**📝 Plan Details**")
        if st.session_state.topic:
            st.json({
                "topic": st.session_state.topic,
                "steps_completed": sum(1 for _, content in [
                    ("subtopics", st.session_state.subtopics),
                    ("plan", st.session_state.plan),
                    ("critique", st.session_state.critique),
                    ("final_plan", st.session_state.final_plan),
                ] if content)
            })
        else:
            st.info("No plan generated yet")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #888;'>
    <p>AI Study Planner v1.0 • Powered by Multi-Agent AI System</p>
    </div>
    """,
    unsafe_allow_html=True
)
