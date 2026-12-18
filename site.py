import streamlit as st

# streamlit run Мій сайт

st.set_page_config(page_title='Мій супер додаток',layout='wide')
st.title('Ласкаво просимо до мого додатку!')

tab1, tab2 = st.tabs(['Про мене',"Мій інструмент"])

with tab1:
    st.header('Знайомство з автором')

    col1, col2 = st.columns([1,2])

    with col1:
        st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQSOYgQup5EJ5XmrHXWcYAQQ_AYbePEkg4F8qM9NhFVeTzeWDXy3OCp4CM&s=10',
                 width=200)

    with col2:
        st.subheader("Привіт я майбутній Python Developer!")
        st.write("Я навчаюся в Малій Ком'ютерній Академії IT STEP. " 
        "Створюю крути веб-додатки та вивчаю штучній інтелект.")

        st.markdown("### Moї інтереси:")
        st.write("Розробка игор / Штучний інтелект / Веб-дизайн")

        with st.container():
            st.info("Контакти для зв'язку")
            st.markdown("- Github: [My profile](https://github.com/)")
            st.markdown("- Github: [My Profile](https://github.com/)")

with tab2:
    st.header('Calculator IMT')
    st.write('Дізнайтеся чи в нормі ваша вага') 

    col_input, col_results = st.columns(2) 

    with col_input:
        weight = st.number_input('Enter your weight: ',
                                 min_value=10.0,
                                 max_value=200.0,
                                 value=50.0,
                                 step=0.5)
        height = st.number_input('Enter your height: ',
                                 min_value=50.0,
                                 max_value=250.0,
                                 value=150.0,
                                 step=1.0)    

    with col_results:
        height_m = height/100
        bmi = weight / (height_m**2)

        st.subheader('Results:')
        st.metric(label="IMT", value=f'{bmi:1f}')

        if bmi<18.5:
            st.warning("Недостатня вага")
        elif 18.5 <= bmi <25.0:
            st.success("Нормальна вага")
        else:
            st.error("Надмірна вага")