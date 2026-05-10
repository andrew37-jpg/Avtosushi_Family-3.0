from flask import Flask, render_template

app = Flask(__name__)

menu = {
    "Сеты и роллы": [
        {"name": "Фантазия", "price": "580₽"},
        {"name": "Черная жемчужина", "price": "580₽"},
        {"name": "Белая жемчужина", "price": "480₽"},
        {"name": "Под водочку", "price": "380₽"},
    ],
    "Пицца": [
        {"name": "Пепперони", "price": "415₽"},
        {"name": "Маргарита классик", "price": "395₽"},
        {"name": "Карбонара", "price": "425₽"},
        {"name": "Мясная", "price": "475₽"},
    ],
    "Бургеры": [
        {"name": "Классика", "price": "320₽"},
        {"name": "Чикенбургер", "price": "320₽"},
        {"name": "Чизбургер", "price": "320₽"},
    ],
    "Напитки": [
        {"name": "Манго-Маракуйя", "price": "275₽"},
        {"name": "Киви", "price": "275₽"},
        {"name": "Ягодный с базиликом", "price": "275₽"},
    ]
}

@app.route("/")
def home():
    return render_template("index.html", menu=menu)

if __name__ == "__main__":
    app.run(debug=True)