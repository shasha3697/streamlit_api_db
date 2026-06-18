import requests

def get_Movie_Info_By_id(movie_id):
    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    response =  requests.get(url)
    if response.status_code != 200:
        return "ERROR"
    else:
        response = response.json()
        movie_name = response['title']
        year = response['year']
        country = response['country']
        imdb_rate = response['imdb_rating']


        return (movie_name, year, country, imdb_rate)


# movie_id = input('enter movie id: ')
# result = get_Movie_Info_By_id(movie_id)
# print(result)