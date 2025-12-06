import random
from flask import Flask

app = Flask(__name__)
facts_list = "В среднем человеку необходимо 7 минут, чтобы заснуть.", "Общий вес бактерий, живущих в организме человека, — 2 килограмма.", "Обыкновенный карандаш способен нарисовать линию длиной около 56 километров. Это возможно благодаря графитовому стержню внутри, который, несмотря на свою хрупкость, обладает прочностью.", " 1111111 x 1111111 = 1234567654321.", "Бегемот, зевая, может разглядывать свою спину.", " Скорость тьмы равна скорости света."
@app.route("/")
def hello_world():
    return '<h1>Привет мир!</h1> <a href="/random_fact">Посмотреть случайный факт!</a>'

@app.route("/random_fact")
def random_fact():
    return f'<p>{random.choice(facts_list)}</p> <a href="/">Вернутся обратно.</a> <a href="/random_fact">Обновить страницу.</a>'

@app.route("/secret")
def secret():
    return '<h1>Ты нашёл тайную страницу! Молодец!</h1> <a href="https://iimg.su/i/ZVKFGQ"><img src="https://s3.iimg.su/s/06/gZVKFGQxwDC9bUFGaByzV5DvMci1XjBQzW3zEEpj.png"></a>'


app.run(debug=True)
