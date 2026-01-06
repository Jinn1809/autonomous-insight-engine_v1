import streamlit as st
import requests
import json

st.set_page_config(page_title="Autonomous Insight Engine", page_icon="🧠", layout="wide")

st.title("🧠 Autonomous Insight Engine")
st.markdown("### AI-Powered Research Assistant")

# Sidebar for configuration or history
with st.sidebar:
    st.header("About")
    st.info("This system uses a multi-agent architecture to plan, research, write, and critique reports.")
    st.markdown("---")
    st.text("Powered by LangGraph & FastAPI")

# Main input area
query = st.text_input("Enter your research topic:", placeholder="e.g., The Future of Quantum Computing")

if st.button("Start Research"):
    if not query:
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Agents are working... (Planning -> Researching -> Writing -> Critiquing)"):
            try:
                # Call the Backend API
                response = requests.post(
                    "http://localhost:8000/analyze",
                    json={"query": query}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    
                    st.success("Research Completed!")
                    
                    # Display Results
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.subheader("📄 Final Report")
                        st.markdown(data["draft"])
                    
                    with col2:
                        st.subheader("📊 Stats")
                        st.metric("Revisions", data["revision_count"])
                        
                        if data.get("critique"):
                            with st.expander("See Last Critique"):
                                st.write(data["critique"])
                else:
                    st.error(f"Error: {response.status_code} - {response.text}")
            
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the backend API. Is it running?")
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

st.markdown("---")
st.caption("Autonomous Insight Engine v1.0")
