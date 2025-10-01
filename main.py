import requests
import bs4

KEYWORDS = ['дизайн', 'фото', 'web', 'python', 'Золотая'] # слова для поиска
response = requests.get('https://habr.com/ru/articles/') # запрос на свежие новости в Хабре
soup = bs4.BeautifulSoup(response.text, features='lxml') # Применяем парсер lxml


all_articles = soup.find_all('div', class_='tm-articles-list')
for article in all_articles:
    for teg in KEYWORDS:
        if teg in article.text:
            date_article = article.find('time')['title'].split(', ')[0]
            link = 'https://habr.com' + article.find('a', class_='tm-title__link')['href']
            span = article.find('h2', class_='tm-title tm-title_h2').text

            print(f'{date_article} – {span} – {link}')
            break