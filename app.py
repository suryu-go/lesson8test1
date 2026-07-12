import os
from datetime import datetime, timezone

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, url_for
from sqlalchemy import DateTime, Integer, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

# .env を読み込む
load_dotenv()

app = Flask(__name__)

# DATABASE_URL を取得・変換
database_url = os.environ.get("DATABASE_URL", "sqlite:///recipe.db")  # デフォルト値としてSQLiteを設定

if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql+psycopg://", 1)
elif database_url.startswith("postgresql://"):
    database_url = database_url.replace("postgresql://", "postgresql+psycopg://", 1)

# DB接続
engine = create_engine(database_url, pool_pre_ping=True)

# ----------------------------------------
# SQLAlchemy モデル
# ----------------------------------------
class Base(DeclarativeBase):
    pass

class Recipe(Base):
    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    minutes: Mapped[int] = mapped_column(Integer, nullable=False)  # 分単位で保存
    ingredients: Mapped[str | None] = mapped_column(Text, nullable=True)  # 材料欄を追加
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

# ----------------------------------------
# テーブルの再作成（ここを変更）
# ----------------------------------------
# 削除またはコメントアウトする
# これだけに剃す
Base.metadata.create_all(engine)

# ----------------------------------------
# カスタムフィルター（分を〇時間〇分に変換）
# ----------------------------------------
@app.template_filter('format_time')
def format_time(total_minutes):
    if not total_minutes:
        return "0分"
    hours = total_minutes // 60
    mins = total_minutes % 60
    if hours > 0:
        return f"{hours}時間{mins}分" if mins > 0 else f"{hours}時間"
    return f"{mins}分"

# ----------------------------------------
# ルーティング
# ----------------------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    error = ""
    title = ""
    hours = ""       # 【68行目付近】変数を追加
    minutes = ""
    ingredients = ""
    description = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        hours = request.form.get("hours", "").strip()      # 【75行目付近】追加
        minutes = request.form.get("minutes", "").strip()  # 【76行目付近】変更
        ingredients = request.form.get("ingredients", "").strip()
        description = request.form.get("description", "").strip()

        try:
            if not title:
                raise ValueError("タイトルは必須です。")

            # 【84行目付近〜】時間と分の計算ロジックに差し替え
            try:
                hours_val = int(hours) if hours else 0
                minutes_val = int(minutes) if minutes else 0
            except Exception:
                raise ValueError("所要時間は整数で入力してください。")

            total_minutes = (hours_val * 60) + minutes_val

            if total_minutes < 1:
                raise ValueError("所要時間は1分以上で入力してください。")

            with Session(engine) as session:
                recipe = Recipe(
                    title=title,
                    minutes=total_minutes,  # 【100行目付近】計算した合計分を保存
                    ingredients=ingredients or None,
                    description=description or None,
                )
                session.add(recipe)
                session.commit()

            return redirect(url_for("index"))

        except Exception as e:
            error = str(e)

    with Session(engine) as session:
        recipes = session.query(Recipe).order_by(Recipe.created_at.desc()).all()

    return render_template(
        "index.html",
        recipes=recipes,
        error=error,
        title=title,
        hours=hours,        # 【123行目付近】追加
        minutes=minutes,
        ingredients=ingredients,
        description=description,
    )

# ----------------------------------------
# 編集機能（現在の設計に合わせて修正）
# ----------------------------------------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_recipe(id):
    with Session(engine) as session:
        # データベースから指定されたIDのレシピを取得
        recipe = session.get(Recipe, id)
        if not recipe:
            return "レシピが見つかりません", 404

        if request.method == 'POST':
            # フォームからの入力を反映
            recipe.title = request.form.get('title', '').strip()
            
            try:
                hours_val = int(request.form.get('hours') or 0)
                minutes_val = int(request.form.get('minutes') or 0)
                total_minutes = (hours_val * 60) + minutes_val
            except ValueError:
                total_minutes = 0

            recipe.minutes = total_minutes  # カラム名は minutes
            recipe.ingredients = request.form.get('ingredients', '').strip() or None
            recipe.description = request.form.get('description', '').strip() or None

            # 変更を確定して保存
            session.commit()
            return redirect(url_for('index'))

        # GETアクセスの場合は現在の時間を時間と分に逆算
        hours = recipe.minutes // 60
        minutes = recipe.minutes % 60
        
        # テンプレートにデータを渡す際、オブジェクトの属性がセッション終了後も
        # 保持されるようにそのままrender_templateに渡します
        return render_template('edit.html', recipe=recipe, hours=hours, minutes=minutes)


# ----------------------------------------
# 削除機能（現在の設計に合わせて修正）
# ----------------------------------------
@app.route('/delete/<int:id>', methods=['POST'])
def delete_recipe(id):
    with Session(engine) as session:
        # データベースから指定されたIDのレシピを取得
        recipe = session.get(Recipe, id)
        if recipe:
            session.delete(recipe)
            session.commit()
    return redirect(url_for('index'))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    debug = os.environ.get("DEBUG", "false").lower() in ("1", "true", "yes", "on")
    app.run(host="0.0.0.0", port=port, debug=debug)