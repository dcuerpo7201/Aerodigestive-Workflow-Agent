
import streamlit as st

# Initialize session state for tasks
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

# Title
st.title("Aerodigestive Clinical Workflow Helper")

# Task input
task_input = st.text_input("Enter a clinical task:")
if st.button("Submit Task"):
    if task_input:
        st.session_state.tasks.append(task_input)
        st.success("Task added successfully!")
    else:
        st.warning("Please enter a task before submitting.")

# Display tasks
st.subheader("Current Task List")
if st.session_state.tasks:
    for i, task in enumerate(st.session_state.tasks, start=1):
        st.write(f"{i}. {task}")
else:
    st.info("No tasks added yet.")
