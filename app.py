import streamlit as st
from pipeline import run_research_pipeline
import time

st.set_page_config(page_title="Research Report Generator", layout="wide")

st.title("🔍 AI Research Report Generator")
st.markdown("Generate comprehensive research reports using AI agents")

# Sidebar
with st.sidebar:
    st.header("Settings")
    st.info("Uses Groq LLM + Tavily Search")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    topic = st.text_input(
        "Enter research topic:",
        placeholder="e.g., Climate Change Impact on Agriculture",
        label_visibility="collapsed"
    )

with col2:
    submit_button = st.button("🚀 Generate Report", use_container_width=True)

st.divider()

if submit_button:
    if not topic.strip():
        st.error("Please enter a research topic")
    else:
        with st.spinner("Initializing pipeline..."):
            try:
                # Create containers for each step
                step1 = st.container()
                step2 = st.container()
                step3 = st.container()
                step4 = st.container()
                
                # Run pipeline
                state = run_research_pipeline(topic)
                
                # Display results
                with step1:
                    st.subheader("📊 Step 1: Search Results")
                    with st.expander("View search results", expanded=False):
                        st.markdown(state['search_results'])
                
                with step2:
                    st.subheader("📄 Step 2: Scraped Content")
                    with st.expander("View scraped content", expanded=False):
                        st.markdown(state['scraped_result'])
                
                with step3:
                    st.subheader("📝 Step 3: Research Report")
                    st.markdown(state['report'])
                    st.download_button(
                        label="📥 Download Report",
                        data=state['report'],
                        file_name=f"report_{topic.replace(' ', '_')}.txt",
                        mime="text/plain"
                    )
                
                with step4:
                    st.subheader("✅ Step 4: Critic Feedback")
                    st.info(state['feedback'])
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")