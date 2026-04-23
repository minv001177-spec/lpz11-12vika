from flask import Flask, render_template

app = Flask(__name__)

# Данные статей
articles = [
    {
        'id': 1,
        'title': 'Как я начала изучать Python',
        'date': '1 апреля 2026',
        'excerpt': 'Рассказываю, с чего началось моё знакомство с Python...',
        'content': 'Всё началось с курса на Stepik. Python стал моим любимым языком.'
    },
    {
        'id': 2,
        'title': 'Flask vs Django: что выбрать новичку',
        'date': '5 апреля 2026',
        'excerpt': 'Сравниваю два популярных фреймворка...',
        'content': 'Flask — микрофреймворк, простой и гибкий.'
    },
    {
        'id': 3,
        'title': 'Мои любимые ресурсы для изучения IT',
        'date': '10 апреля 2026',
        'excerpt': 'Список бесплатных и платных курсов...',
        'content': 'Stepik, YouTube, Хабр, Codecademy.'
    }
]

@app.route('/')
def index():
    """Главная страница"""
    return render_template('index.html', articles=articles)

@app.route('/article/<int:article_id>')
def show_article(article_id):
    """Страница одной статьи"""
    article = None
    for a in articles:
        if a['id'] == article_id:
            article = a
            break
    
    if article is None:
        return "Статья не найдена", 404
    
    return render_template('article.html', article=article)

@app.route('/about')
def about():
    """Страница 'О сайте'"""
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, port=5001)