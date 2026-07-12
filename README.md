# 🍳 レシピ投稿ミニアプリ

Flask + SQLAlchemy + Railway PostgreSQL を使用したレシピ投稿アプリです。

基本的なCRUD機能（作成・読み出し・更新・削除）を実装し、所要時間の分割入力や材料欄などの機能追加を行っています。

---

# 使用技術

## Backend

- Python
- Flask
- SQLAlchemy

## Database

- PostgreSQL（Railway 本番環境）
- SQLite（ローカル開発環境）

## Frontend

- HTML
- CSS
- Jinja2

## Deployment

- Railway
- GitHub連携による自動デプロイ

---

# 機能

## レシピ管理（CRUD）

- レシピ一覧表示
- レシピ詳細表示
- レシピ投稿（Create）
  - タイトル
  - 所要時間
  - 材料
  - 説明
- レシピ編集（Update）
- レシピ削除（Delete）

## その他

- Railway PostgreSQL利用
- SQLiteによるローカル開発対応
- SQLAlchemy ORM（最新スタイル）利用
- create_all()によるテーブル自動作成

---

# ファイル構成

```text
LESSON8TEST1/

├── static/
│   └── style.css

├── templates/
│   ├── index.html
│   └── edit.html

├── .env

├── .gitignore

├── app.py

├── test_app.py

├── README.md

├── recipe.db

└── requirements.txt
```

---

# ローカル環境での実行方法

## 1. 仮想環境の作成と起動

### Windows

```bash
python -m venv env

env\Scripts\activate
```

### Linux / Mac

```bash
python -m venv env

source env/bin/activate
```

---

## 2. ライブラリインストール

```bash
pip install -r requirements.txt
```

---

## 3. .envファイル作成

プロジェクトルート（LESSON8TEST1直下）に `.env` を作成します。

例：

```env
DATABASE_URL=sqlite:///recipe.db
DEBUG=true
```

---

## 4. アプリ起動

```bash
python app.py
```

ブラウザで以下へアクセスします。

```
http://localhost:8000
```

---

# Railwayへのデプロイ手順

## 1. GitHubへPush

変更内容を保存し、GitHubへアップロードします。

```bash
git add .

git commit -m "編集・削除機能の追加"

git push origin main
```

---

# 2. PostgreSQL作成

Railwayのダッシュボードから：

```
New
 ↓
Database
 ↓
Add PostgreSQL
```

を選択します。

作成後、PostgreSQLサービスのVariablesから

```
DATABASE_URL
```

の値をコピーします。

---

# 3. Web Service作成

Railwayで：

```
New
 ↓
GitHub Repo
```

から対象リポジトリを選択します。

---

## Settings設定

Start Command：

```bash
gunicorn app:app
```

---

## Variables設定

以下の環境変数を追加します。

### DATABASE_URL

PostgreSQL作成時にコピーした接続URLを設定します。

例：

```env
postgresql://ユーザー名:パスワード@ホスト名:ポート番号/データベース名
```

---

### PORT

```env
8000
```

---

# 4. デプロイ確認

自動ビルド完了後、発行されたURLへアクセスします。

例：

```
https://xxx.up.railway.app/
```

確認項目：

- レシピ一覧が表示される
- レシピ投稿ができる
- 投稿後、自動更新され一覧へ追加される
- 編集ボタンから内容変更できる
- 削除ボタンでレシピを削除できる

正常に動作すればデプロイ完了です。


---

# 自動テスト（品質管理）

本プロジェクトでは、アプリの信頼性と品質を担保するため、`pytest` を用いた自動テストを導入しています。特に独自に実装・カスタマイズした「時間変換処理」や「バリデーション（入力チェック）」を中心にテストを自動化しています。

## テストケースの概要

1. **画面遷移テスト (`test_index_page`)**
   - トップページ（一覧画面）がエラーを起こさずに正常に起動（ステータスコード 200）するかを検証。
2. **時間変換ロジックテスト (`test_time_format_filter`)**
   - データベースに保存された「合計分（数値）」が、ユーザー向けに「〇時間〇分」の形式へ正しく変換されているかを検証（90分 ➔ 1時間30分、45分 ➔ 45分など）。
3. **バリデーションテスト (`test_recipe_validation_error`)**
   - 必須項目である「タイトル」が空で投稿された際、データベースに不正保存されず、適切に「タイトルは必須です。」というエラーメッセージがユーザーに返るかを検証。

## テストの実行方法

ローカル環境のターミナルで以下のコマンドを実行します。

```bash
pytest



---

# 使い方

## 1. レシピ投稿

トップ画面のフォームへ入力します。

入力項目：

### タイトル

必須項目です。

---

### 所要時間

時間・分を入力します。

例：

```
1時間20分
```

```
30分
```

---

### 材料

複数入力可能です。

例：

```
玉ねぎ 1個
じゃがいも 2個
牛肉 200g
```

---

### 説明

作り方やメモを入力します。

---

# 2. レシピ編集・削除

投稿済みレシピのボタンから操作します。

## 編集

編集画面へ移動し、内容を変更して更新できます。

## 削除

確認後、データベースからレシピを削除します。

---

# エラー例と対処法

## "db" が定義されていません（Pylance）

### 原因

Flask-SQLAlchemy形式と通常のSQLAlchemy形式が混在している。

### 対策

本アプリでは通常のSQLAlchemy形式を使用しています。

データベース操作は：

```python
with Session(engine) as session:
```

を使用します。

`db.session` は使用しません。

---

---

# 🔧 トラブルシューティング（ナレッジ共有）

開発およびデプロイの過程で遭遇したエラーと、テスター・サポートの視点から分析した原因・解決策の記録です。

### 1. IndentationError（インデントエラー）
* **現象:** ローカル環境での起動時に構文エラーが発生。
* **原因:** コード追加時の全角スペースの混入や、行頭の半角スペースのズレ。
* **対策:** エラーログ（Traceback）に表示された行数を特定し、半角スペース4つに統一して修正。以降の再発防止のため、VS Codeにインデント可視化プラグインを導入。

### 2. Application failed to respond (Railway)
* **現象:** デプロイ完了後、Webサイトにアクセスすると502エラーが表示される。
* **原因:** Railway側がアクセスを流すポートと、Flaskアプリが待ち受けているポート（8000番）の不一致。
* **対策:** Railwayの環境変数（Variables）に `PORT=8000` を追加し、`app.py` 側で `os.environ.get("PORT", 8000)` を動的に受け取るようコードを修正。

---

# 今後の拡張予定

- ページネーション機能
- ユーザーログイン機能
- 自分専用レシピ帳機能
- Bootstrap等によるUI改善
- Blueprintによるファイル分割
- Flask-MigrateによるDB管理

---

# 作成目的

FlaskによるWebアプリ開発、データベース連携、CRUD処理、クラウド環境へのデプロイまでの流れを学習するために作成しました。

Python・SQLデータベース・Webフレームワーク・クラウドサービスを組み合わせたポートフォリオ作品です。