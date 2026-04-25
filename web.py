import streamlit as st
import Modules.functions as functions

todos = functions.get_todos("Ptodos.txt")

def add_todo ():
    todo = st.session_state["new_todo"] + "\n"
    print(todo)
    todos.append(todo)
    functions.write_todos("Ptodos.txt", todos)







st.title("My Todo-App")
st.subheader("This is my todo app")
st.write("This app is to help you increase productivity")


for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo.title().strip(),key = todo)

    # Integrates completing todo functionality

    if checkbox:
        todos.pop(index)
        functions.write_todos("Ptodos.txt", todos)
        del st.session_state[todo]
        st.rerun()


st.text_input(label= "Enter a Todo",
              placeholder = "add new todo...",
              on_change = add_todo,
              key = "new_todo"
              )

st.session_state