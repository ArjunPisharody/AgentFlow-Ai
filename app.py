import streamlit as st
from graph_workflow import graph

st.set_page_config(
    page_title="AgentFlow AI",
    page_icon="🤖"
)

st.title("AgentFlow AI")
st.subheader(
    "Autonomous Multi-Agent Research Assistant"
)

topic = st.text_input(
    "Enter a research topic"
)

if st.button("Generate Report"):

    with st.spinner(
        "Agents are working..."
    ):

        result = graph.invoke(
            {
                "topic": topic
            }
        )

        st.markdown(
            result["final_report"]
        )