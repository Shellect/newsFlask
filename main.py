from flask import Flask, render_template, request, session,redirect, url_for

app = Flask(__name__)

# TODO: replace with secure key
app.secret_key = "supersecretkey123"

# TODO: replace with database
USERS = {
    "admin": 'admin123',
    "user": 'pass456'
}

NEWS = [
    {
        "title": "Ученые обнаружили новый вид глубоководной рыбы у берегов Австралии",
        "text": "Международная группа биологов в ходе экспедиции у побережья Тасмании обнаружила ранее неизвестный науке вид рыбы, обитающий на глубине более 3 километров. Вид получил временное название «призрачная нерка» из-за полупрозрачного тела и крупных светящихся глаз.",
        "author": "Анна Петрова",
        "date": "2025-03-17"
    },
    {
        "title": "В Москве стартует фестиваль современного искусства «Арт-Созвездие»",
        "text": "С 20 по 28 марта в столичных выставочных залах пройдет ежегодный фестиваль современного искусства, где свои работы представят более 50 художников из России и стран СНГ. В программе — инсталляции, перформансы и лекции о цифровом искусстве.",
        "author": "Илья Смирнов",
        "date": "2025-03-19"
    },
    {
        "title": "Центробанк сохранил ключевую ставку на уровне 16% годовых",
        "text": "Совет директоров Банка России принял решение оставить ключевую ставку на текущем уровне, отметив замедление инфляции и стабилизацию курса рубля. Аналитики ожидают возможное снижение ставки во втором полугодии.",
        "author": "Максим Орлов",
        "date": "2025-03-15"
    },
    {
        "title": "NASA объявило о новой миссии по поиску жизни на спутниках Юпитера",
        "text": "Аэрокосмическое агентство представило план отправки зонда к Европе и Ганимеду в 2031 году. Аппарат будет оснащен приборами для анализа подледного океана в поисках органических соединений.",
        "author": "Джеймс Картер",
        "date": "2025-03-14"
    },
    {
        "title": "Пожар в торговом центре в Ростове-на-Дону ликвидирован, пострадавших нет",
        "text": "Возгорание произошло на складе хозяйственного магазина, огонь быстро распространился на площади 500 квадратных метров. Спасатели эвакуировали 200 человек, жертв и пострадавших удалось избежать благодаря сработавшей системе оповещения.",
        "author": "Елена Ковальчук",
        "date": "2025-03-18"
    }
]

@app.route("/")
def main_page():
    login = session.get('session_data')
    if login is None:
        login = "Гость"
    return render_template('index.html', template_username=login)

@app.get("/login")
def login_page():
    if session.get('session_data') is not None:
        return redirect(url_for('main_page'))
    return render_template('login.html')

@app.post("/login")
def auth_user():
    username = request.form.get('login')
    password = request.form.get('password')
    # TODO: add validation 
    if username in USERS and USERS[username] == password:
        session['session_data'] = username
    return redirect(url_for('main_page'))

@app.get("/registration")
def registration():
    if session.get('session_data') is not None:
        return redirect(url_for('main_page'))
    return render_template('registration.html')

@app.post("/registration")
def reg_user():
    email = request.form.get("email")
    login = request.form.get("login")
    password = request.form.get("password")
    confirm_password = request.form.get("confirm_password")

    if login in USERS:
        return {"status": "error", "message": "User already exists"}
    
    if password != confirm_password:
        return {"status": "error", "message": "Passwords don't match"}
    # TODO: complete validation logic

    USERS[login] = password
    session['session_data'] = login
    return {
        "status": "success",
        "message": "User sucsessfully created",
        "location": url_for('main_page')
    }

@app.get("/logout")
def logout():
    session.pop('session_data', None)
    return redirect(url_for('main_page'))

@app.route("/forgot")
def forgot_pass():
    return render_template('forgot.html')

@app.get("/api/v1/news")
def get_news():
    return NEWS