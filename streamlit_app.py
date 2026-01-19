import streamlit as st
import pandas as pd
from matplotlib import pyplot as plt


st.title("EMPLEATRONIX")

st.write("Todos los datos sobre los empleados en una aplicación.")

employees_df = pd.read_csv("data/employees.csv")

st.write(employees_df)

st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    bar_color = st.color_picker("Elige un color para las barras", "#3475B3")
with col2:
    show_name = st.toggle("Mostrar el nombre", value=True, key="show_name")
with col3:
    show_salary = st.toggle("Mostrar sueldo en la barra", value=False, key="show_salary")


fig, ax = plt.subplots()

ax.barh(employees_df['full name'], employees_df['salary'], color=bar_color)

ax.set_xlim(0, 4500)
ax.tick_params(axis='x', labelrotation=90)

if show_name:
    ax.set_yticks(range(len(employees_df)))
    ax.set_yticklabels(employees_df['full name'])
else:
    ax.set_yticks([])
    
if show_salary:
    for i, salary in enumerate(employees_df['salary']):
        ax.text(
            salary,
            i,
            f"{salary}€",
            va='center',
            ha='left'
        )

st.pyplot(fig)