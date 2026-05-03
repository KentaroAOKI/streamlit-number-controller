import streamlit as st

from streamlit_number_controller import number_controller


st.set_page_config(page_title="Number Stepper", page_icon="➕")

st.title("Number Controller Demo")

quantity = number_controller(
    title="Quantity",
    min_value=0,
    max_value=10,
    default_value=0,
    key="quantity",
    minus_color="#ef4444",
    plus_color="#2563eb",
    minus_button_color="#fee2e2",
    plus_button_color="#dbeafe",
)

st.write("Returned value:", quantity)

second_quantity = number_controller(
    title="😊Please specify the number of columns to create.",
    min_value=1,
    max_value=3,
    default_value=1,
    key="second_quantity",
    step=1,
    minus_color="#f97316",
    plus_color="#16a34a",
    minus_button_color="#ffedd5",
    plus_button_color="#dcfce7",
)
columns = st.columns(second_quantity)
for i in range(second_quantity):
    with columns[i]:
        with st.container(border=1):
            st.write(f"Column {i + 1}")
