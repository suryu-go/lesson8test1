# 🍳 レシピ投稿ミニアプリ

Flask + SQLAlchemy + Railway PostgreSQL を使用したレシピ投稿Webアプリです。

レシピの投稿・一覧表示ができるシンプルなCRUDアプリケーションです。

Udemyの教材からさらに「所要時間（時間・分入力）」「材料欄」の機能追加を行い、実用的なレシピ管理アプリとして作成しています。

---

# 使用技術

## Backend

- Python
- Flask
- SQLAlchemy

## Database

- PostgreSQL（Railway）

## Frontend

- HTML
- CSS
- Jinja2

## Deployment

- Railway
- GitHub連携による自動デプロイ

---

# 機能

## レシピ投稿

以下の情報を入力してレシピを登録できます。

- タイトル
- 所要時間
  - 例：1時間20分
  - 例：30分
- 材料
- 説明

## レシピ一覧表示

登録されたレシピを新しい順に表示します。

表示内容：

- レシピタイトル
- 所要時間
- 材料
- 説明
- 投稿日時

## データベース機能

- PostgreSQL利用
- SQLAlchemy ORM利用
- create_all()によるテーブル自動作成

---

# ファイル構成

```text
LESSON8TEST1/

├── static/
│   └── style.css

├── templates/
│   └── index.html

├── .env

├── .gitignore

├── app.py

├── README.md

└── requirements.txt
```

---

# ローカル環境での実行方法

## 1. リポジトリを取得

```bash
git clone リポジトリURL
```

## 2. 仮想環境作成

```bash
python -m venv venv
```

Windowsの場合：

```bash
venv\Scripts\activate
```

## 3. 必要ライブラリをインストール

```bash
pip install -r requirements.txt
```

## 4. 環境変数設定

`.env` ファイルを作成します。

例：

```env
DATABASE_URL=postgresql+psycopg://ユーザー名:パスワード@ホスト名:ポート番号/データベース名
```

## 5. アプリ起動

```bash
python app.py
```

ブラウザでアクセス：

```
http://127.0.0.1:8000
```

---

# Railwayへのデプロイ方法

## 1. GitHubへPush

作成したアプリをGitHubへアップロードします。

## 2. Railwayでプロジェクト作成

Railwayで以下を選択します。

```
New Project
↓
Deploy from GitHub Repo
```

## 3. PostgreSQL追加

Railwayのプロジェクト画面から

```
Add Service
↓
PostgreSQL
```

を追加します。

## 4. 環境変数設定

RailwayのVariablesへ設定します。

```env
DATABASE_URL=${{Postgres.DATABASE_URL}}
```

## 5. デプロイ

GitHubへ変更をPushするとRailwayが自動的にデプロイします。

---

# requirements.txt

使用ライブラリ：

```
Flask
SQLAlchemy
psycopg[binary]
python-dotenv
gunicorn
```

---

# データベース構成

recipesテーブル

| カラム | 内容 |
|---|---|
| id | ID |
| title | レシピタイトル |
| cook_time | 所要時間 |
| ingredients | 材料 |
| description | 説明 |
| created_at | 投稿日時 |

---

# 今後追加予定の機能

- レシピ編集機能
- レシピ削除機能
- 画像アップロード機能
- ユーザー登録機能
- ログイン機能
- レシピ検索機能

---

# 作成目的

FlaskによるWebアプリ開発、データベース連携、クラウド環境へのデプロイまでの一連の流れを学習するために作成しました。

PythonによるWebアプリ開発、SQLデータベース操作、クラウドサービスへの公開までを経験できるポートフォリオ作品です。