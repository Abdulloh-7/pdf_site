from flask import Flask, request, send_file, session
from flask import render_template_string

app = Flask(__name__)
app.secret_key = "secret123"

# Данные
DATA = {
    "12345": {
        "pin": "1234",
        "file": "test.pdf"
    }
}

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Проверка документа</title>
</head>
<body>

<div style="background:yellow;padding:10px;">
    Введите PIN-код для доступа
</div>

<h2>Введите PIN</h2>

<form action="/check" method="post">
    <input type="hidden" name="guid" value="{{ guid }}">
    
    <input type="text" name="pin" maxlength="4" placeholder="PIN код"><br><br>
    
    {% if attempts >= 4 %}
        <p>Введите CAPTCHA: 1234</p>
        <input type="text" name="captcha"><br><br>
    {% endif %}
    
    <button type="submit">Открыть</button>
</form>

</body>
</html>
"""

@app.route("/file")
def file_page():
    guid = request.args.get("guid")

    if "attempts" not in session:
        session["attempts"] = 0

    return render_template_string(HTML, guid=guid, attempts=session["attempts"])


@app.route("/check", methods=["POST"])
def check():
    guid = request.form["guid"]
    pin = request.form["pin"]

    data = DATA.get(guid)

    if not data:
        return "Файл не найден"

    if pin == data["pin"]:
        session["attempts"] = 0
        return send_file(data["file"])
    else:
        session["attempts"] += 1
        return "Неверный PIN"


app.run(debug=True)