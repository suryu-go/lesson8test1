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
# 一時的にこの行を追加して、一度古いテーブルを完全に削除します
Base.metadata.drop_all(engine)

# 新しい構成（ingredients付き）でテーブルを再作成します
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
    minutes = ""
    ingredients = ""
    description = ""

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        minutes = request.form.get("minutes", "").strip()
        ingredients = request.form.get("ingredients", "").strip()
        description = request.form.get("description", "").strip()

        try:
            if not title:
                raise ValueError("タイトルは必須です。")

            try:
                minutes_value = int(minutes)
            except Exception:
                raise ValueError("所要時間は整数（分）で入力してください。")

            if minutes_value < 1:
                raise ValueError("所要時間は1分以上で入力してください。")

            with Session(engine) as session:
                recipe = Recipe(
                    title=title,
                    minutes=minutes_value,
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
        minutes=minutes,
        ingredients=ingredients,
        description=description,
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    debug = os.environ.get("DEBUG", "false").lower() in ("1", "true", "yes", "on")
    app.run(host="0.0.0.0", port=port, debug=debug)