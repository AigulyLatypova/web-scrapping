import requests
from bs4 import BeautifulSoup
import time

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
url = 'https://habr.com/ru/all/'

response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')
articles = soup.find_all('article')

def contains_keywords(text, keywords):
    text_lower = text.lower()
    return any(keyword.lower() in text_lower for keyword in keywords)

for article in articles:
    title_element = article.find('h2', class_='tm-title')
    if not title_element:
        continue
        
    title = title_element.text.strip()
    preview_element = article.find('div', class_='article-formatted-body')
    preview_text = preview_element.text.strip() if preview_element else ''
    
    # Проверяем сначала в preview
    preview_match = contains_keywords(title, KEYWORDS) or contains_keywords(preview_text, KEYWORDS)
    
    # Если не нашли в preview, проверяем полный текст статьи
    if not preview_match:
        link_element = title_element.find('a')
        if link_element and link_element.has_attr('href'):
            article_url = 'https://habr.com' + link_element['href']
            
            try:
                # Делаем запрос к полной статье
                article_response = requests.get(article_url)
                article_response.raise_for_status()
                
                article_soup = BeautifulSoup(article_response.text, 'html.parser')
                full_text_element = article_soup.find('div', class_='article-formatted-body')
                
                if full_text_element:
                    full_text = full_text_element.text.strip()
                    full_text_match = contains_keywords(full_text, KEYWORDS)
                else:
                    full_text_match = False
                    
                # Добавляем небольшую задержку чтобы не нагружать сервер
                time.sleep(0.5)
                
            except requests.RequestException:
                full_text_match = False
        else:
            full_text_match = False
    else:
        full_text_match = False
    
    # Если нашли совпадение в preview или в полном тексте
    if preview_match or full_text_match:
        time_element = article.find('time')
        date = time_element['title'] if time_element and time_element.has_attr('title') else 'Дата не указана'
        
        link_element = title_element.find('a')
        link = 'https://habr.com' + link_element['href'] if link_element and link_element.has_attr('href') else '#'
        
        source = "preview" if preview_match else "full text"
        print(f"{date} - {title} - {link} (найдено в {source})")
