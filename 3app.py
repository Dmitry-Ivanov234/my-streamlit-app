import streamlit as st
st.set_page_config(
page_title="Мій персональний вебдодаток",
page_icon="🎮",
layout="wide"
)
st.title("🌟 Мій персональний вебдодаток")
st.write("Вітаю у моєму персональному вебдодатку!")
tab1, tab2, tab3 = st.tabs([
"🌡️ Конвертер температури",
"🔗 Корисні посилання",
"🎮 Мої улюблені ігри"
])
#Вкладка 1
with tab1:
 st.header("🌡️ Конвертер температури")
 st.write("Перетворюй температуру з градусів Цельсія у Фаренгейти.")
 temperature = st.number_input(
     "Введи температуру в °C:",
     value=0.0
 )

if st.button("Конвертувати"):
    fahrenheit = temperature * 9 / 5 + 32
    st.success(f"Результат: {fahrenheit:.1f} °F")
#Вкладка 2
with tab2:
    st.header("🔗 Корисні посилання")
    st.write("Тут зібрані корисні сайти для навчання та роботи.")
col1, col2 = st.columns(2)

with col1:
    st.subheader("🌐 Навчання")
    st.markdown("[Google](https://www.google.com)")
    st.markdown("[Вікіпедія](https://www.wikipedia.org)")

with col2:
    st.subheader("💻 Технології")
    st.markdown("[GitHub](https://github.com)")
    st.markdown("[Streamlit](https://streamlit.io)")
#Вкладка 3
with tab3:
    st.header("🎮 Мої улюблені ігри")
    st.write(
"У цьому розділі представлені мої улюблені відеоігри. "
"Кожна з них цікава по-своєму!"
)
col1, col2 = st.columns(2)

with col1:
    st.subheader("⛏️ Minecraft")
    st.image(
        "https://images.unsplash.com/photo-1607513746994-51f730a44832?w=600",
        caption="Minecraft"
    )
    st.write(
        "Гра з відкритим світом, у якій можна будувати, "
        "досліджувати та виживати."
    )

with col2:
    st.subheader("🏚️ Secret Neighbor")
    st.image(
        "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/859570/header.jpg",
        caption="Secret Neighbor"
    )
    st.write(
        "Багатокористувацька гра у всесвіті Hello Neighbor, "
        "у якій гравці намагаються потрапити до підвалу сусіда."
    )

st.divider()

st.subheader("⭐ Brawl Stars")
st.write(
    "Динамічна гра, у якій можна грати за різних персонажів "
    "та брати участь у захопливих боях."
)

st.info("Дякую за перегляд мого вебдодатку! 🚀")