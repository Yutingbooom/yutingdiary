from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# 設定資料庫（SQLite）
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 建立資料模型
class Diary(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    mood = db.Column(db.String(20))
    content = db.Column(db.Text, nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"<Diary {self.title}>"

# 首頁：顯示所有日記
@app.route('/')
def index():
    diaries = Diary.query.order_by(Diary.date_created.desc()).all()
    return render_template('index.html', diaries=diaries)

# 新增日記
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        mood = request.form['mood']
        content = request.form['content']

        new_diary = Diary(title=title, mood=mood, content=content)
        db.session.add(new_diary)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('add.html')

# 刪除日記（可選功能）
@app.route('/delete/<int:id>')
def delete(id):
    diary_to_delete = Diary.query.get_or_404(id)
    db.session.delete(diary_to_delete)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # 第一次執行時建立資料庫
    with app.app_context():
        db.create_all()
    app.run(debug=True)
