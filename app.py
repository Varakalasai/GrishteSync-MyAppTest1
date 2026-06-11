# Created with GrishteSync
# https://suryasticsai.github.io/GrishteSync
# Suryasticsai | suryasticsai@gmail.com
import gradio as gr
import requests
from bs4 import BeautifulSoup

def search_anime(query):
    url = f'https://api.jikan.moe/v4/anime?q={query}'
    response = requests.get(url)
    data = response.json()
    results = []
    for anime in data['data']:
        results.append({
            'title': anime['title'],
            'url': anime['url'],
            'image': anime['images']['jpg']['image_url'],
            'score': anime['score'],
            'synopsis': anime['synopsis']
        })
    return results

demo = gr.Interface(
    search_anime,
    gr.Textbox(label='Search Anime'),
    gr.HTML(label='Results'),
    title='FindYourAnime App',
    description='Search for anime and get results like Google',
    article='Made with GrishteSync | Suryasticsai | suryasticsai@gmail.com'
)
demo.launch(server_name='0.0.0.0', server_port=7860)