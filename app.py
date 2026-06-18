import streamlit as st
import app_db
import app_api

st.set_page_config(page_title='STREAMLIT APP', layout='centered')
st.title('DATABASE/API PROJECT')

menu = st.sidebar.selectbox('Choose Your option', 
                            ('CALL API', 'SELECT ALL', 'SELECT BY ID', 'INSERT RECORD',
                             'DELETE BY ID', 'UPDATE BY ID', 'DELETE BY NAME', 'UPDATE BY NAME', 'SELECT BY NAME'))

if menu ==  'SELECT ALL':
    result = app_db.select_all_records()
    for item in result:
        st.write(item)

elif menu == 'SELECT BY ID':
    movie_id = st.number_input('enter movie id :', step=1)
    result = app_db.select_record_byID(movie_id)
    if st.button('Show Record'):
        if result !=None:
            st.write(result)
        else:
            st.error('Your ID Not Found')
elif menu == 'CALL API':
    movie_id_api = st.number_input('Enter ID For API: ', step=1)
    result = app_api.get_Movie_Info_By_id(movie_id_api)
    if result != 'ERROR':
        st.write(result)
    else:
        st.error('Your ID Not Found In API')
    if st.button('ADD TO DB'):
        app_db.insert_record(result[0], result[2], result[1], result[-1])
        st.success('Insert Data Done successfully From API')

elif menu == 'INSERT RECORD':
    
    movie_name = st.text_input('enter movie name')
    country = st.text_input('enter Movie Country: ')
    year =st.number_input('enter year: ', min_value=1975 )
    imdb_rate = st.number_input('enter imdb rate: ')
    
    if st.button('Insert Record'):
        app_db.insert_record(movie_name, country, year, imdb_rate)
        st.success('Insert Data Done successfully By USER')

elif menu == 'DELETE BY ID':
    delete_id = st.number_input('Enter ID For DELETE: ', step=1)
    result = app_db.select_record_byID(delete_id)
    if st.button('DELETE RECORD'):
        if result != None:
            app_db.delete_record_by_id(delete_id)
            st.success('DELETE RECORD DONE')
        else:
            st.error('YOUR ID NOT FOUND')

elif menu == 'UPDATE BY ID':
    update_id = st.number_input('Enter ID For UPDATE: ', step=1)
    imdb_rate = st.number_input('Enetr imdb rate: ')
    result = app_db.select_record_byID(update_id)
    if st.button('UPDATE RECORD'):
        if result != None:
            app_db.update_record_by_id(update_id, imdb_rate)
            st.success('UPDATE RECORD DONE')
        else:
            st.error('YOUR ID NOT FOUND')
elif menu == 'DELETE BY NAME':
    delete_name = st.text_input('Enter Name For DELETE: ')
    result = app_db.select_record_by_MovieName(delete_name)
    if st.button('DELETE RECORD'):
        if result != None:
            app_db.delete_record_by_MovieName(delete_name)
            st.success('DELETE RECORD DONE')
        else:
            st.error('YOUR NAME NOT FOUND')

elif menu == 'UPDATE BY NAME':
    update_name = st.text_input('Enter Name For UPDATE: ')
    imdb_rate = st.number_input('Enetr imdb rate: ')
    result = app_db.select_record_by_MovieName(update_name)
    if st.button('UPDATE RECORD'):
        if result != None:
            app_db.update_record_by_Movie_Name(update_name, imdb_rate)
            st.success('UPDATE RECORD DONE')
        else:
            st.error('YOUR NAME NOT FOUND')

elif menu == 'SELECT BY NAME':
    movie_name = st.text_input('enter movie name :')
    result = app_db.select_record_by_MovieName(movie_name)
    if st.button('Show Record'):
        if result !=None:
            st.write(result)
        else:
            st.error('Your NAME Not Found')