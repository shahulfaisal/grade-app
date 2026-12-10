
import streamlit as st

st.title("Student Grade Manager")

def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

if "students" not in st.session_state:
    st.session_state.students = []

with st.form("add"):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100)

    if st.form_submit_button("Add"):
        if name.strip():
            st.session_state.students.append({
                "Name": name,
                "Mark": mark,
                "Grade": get_grade(mark)
            })
        else:
            st.warning("Please enter a student name.")

if st.session_state.students:
    st.table(st.session_state.students)

    marks = [student["Mark"] for student in st.session_state.students]

    col1, col2, col3 = st.columns(3)

    col1.metric("Average", round(sum(marks) / len(marks), 1))
    col2.metric("Highest", max(marks))
    col3.metric("Lowest", min(marks))
