import requests
from bs4 import BeautifulSoup

# определяем список ключевых слов
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# URL страницы с новыми статьями
url = 'https://habr.com/ru/all/'

# Отправляем запрос и получаем HTML
response = requests.get(url)
response.raise_for_status()  # Проверяем успешность запроса

# Парсим HTML
soup = BeautifulSoup(response.text, 'html.parser')

# Находим все статьи на странице
articles = soup.find_all('article')

# Функция для проверки наличия ключевых слов в тексте
def contains_keywords(text, keywords):
    text_lower = text.lower()
    return any(keyword.lower() in text_lower for keyword in keywords)

# Проходим по всем статьям
for article in articles:
    # Получаем preview-информацию (заголовок и текст превью)
    title_element = article.find('h2', class_='tm-title')
    if not title_element:
        continue
        
    title = title_element.text.strip()
    preview_element = article.find('div', class_='article-formatted-body')
    preview_text = preview_element.text.strip() if preview_element else ''
    
    # Проверяем наличие ключевых слов в заголовке или preview-тексте
    if contains_keywords(title, KEYWORDS) or contains_keywords(preview_text, KEYWORDS):
        # Получаем дату публикации
        time_element = article.find('time')
        date = time_element['title'] if time_element and time_element.has_attr('title') else 'Дата не указана'
        
        # Получаем ссылку на статью
        link_element = title_element.find('a')
        link = 'https://habr.com' + link_element['href'] if link_element and link_element.has_attr('href') else '#'
        
        # Выводим результат в требуемом формате
        print(f"{date} - {title} - {link}")










