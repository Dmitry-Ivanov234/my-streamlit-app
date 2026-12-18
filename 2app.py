import streamlit as st
st.title("Мій навчальний додаток")
tab1, tab2, tab3 = st.tabs([
"🏠 Головна",
"🌡️ Конвертер температури",
"🔗 Корисні посилання"
])
# Перша вкладка
with tab1:
    st.header("Вітаю!")
    st.write("Це мій навчальний додаток на Streamlit.")
# Друга вкладка
with tab2:
    st.header("Конвертер температури")
    celsius = st.number_input(
    "Введіть температуру в градусах Цельсія:",
    value=0.0
)

if st.button("Конвертувати"):
    fahrenheit = (celsius * 9/5) + 32
    st.success(f"Результат: {fahrenheit:.2f} °F")
# Третя вкладка
with tab3:
    st.header("🔗 Корисні посилання")
    st.write("Мої улюблені навчальні сайти:")
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📚 Навчання")
    st.markdown("[🎓 Khan Academy](https://www.khanacademy.org/)")
    st.markdown("[🐍 Python](https://www.python.org/)")

with col2:
    st.markdown("### 💻 Програмування")
    st.markdown("[🎮 Scratch](https://scratch.mit.edu/)")
    st.markdown("[🚀 Streamlit](https://streamlit.io/)")