import streamlit as st
import todo_function as tf

st.title("To-Do App")
st.subheader("This is my todo app")
st.write("This app contains your day to day tasks")

todos=tf.todo_read()

def add_todo():
    todo=st.session_state["new_todo"] + '\n'
    todos.append(todo)
    tf.todo_write(todos)

for index,item in enumerate(todos):
    checkbox=st.checkbox(item,key=item)
    if checkbox:
        todos.pop(index)
        tf.todo_write(todos)
        del st.session_state[item]
        st.rerun()

st.text_input(label="Items",placeholder="Add new todo",on_change=add_todo,key='new_todo')

st.session_state




























