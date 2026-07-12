# レシピ投稿ミニアプリ

Flask + SQLAlchemy + Render PostgreSQL を使用した最小構成のレシピ投稿アプリです。

機能

- レシピ一覧表示
- レシピ投稿
- Render PostgreSQL利用
- SQLAlchemy ORM利用
- create_all()によるテーブル自動作成

---

## ファイル構成

```text
app.py
requirements.txt
.gitignore
README.md
```

---

# ローカル実行

## 1. 仮想環境

Linux / Mac

```bash
python -m venv env
source env/bin/activate
```

Windows

```bat
python -m venv env
env\Scripts\activate
```

---

## 2. ライブラリインストール

```bash
pip install -r requirements.txt
```

---

## 3. .env を作成

例

```
DATABASE_URL=postgresql+psycopg2://ユーザー:パスワード@ホスト:5432/DB名
DEBUG=true
```

RenderのExternal Database URLを使う場合は末尾に

```
?sslmode=require
```

を付けることを推奨します。

---

## 4. 起動

```bash
python app.py
```

アクセス

```
http://localhost:8000
```

---

# Render セットアップ

## 1. GitHubへPush

アップロードするファイル

```
app.py
requirements.txt
.gitignore
README.md
```

---

## 2. PostgreSQL作成

Render

```
New
↓
PostgreSQL
```

Freeプランで作成します。

作成後

```
Dashboard
↓
Database
↓
Internal Database URL
```

をコピーします。

---

## 3. Web Service作成

```
New
↓
Web Service
```

GitHubリポジトリを選択します。

設定

Runtime

```
Python
```

Build Command

```
pip install -r requirements.txt
```

Start Command

```
python app.py
```

---

Environment Variables

```
DATABASE_URL
```

値

```
Internal Database URL
```

RenderのURLが

```
postgres://
```

ならアプリ側で

```
postgresql+psycopg2://
```

へ自動変換しています。

DEBUG

```
false
```

Auto Deploy

```
ON
```

推奨です。

---

## 4. デプロイ確認

公開URLへアクセスします。

- 一覧表示
- 投稿
- 投稿後リロード
- 一覧先頭へ表示

これらが動けば成功です。

---

# 使い方

フォームへ

- タイトル
- 所要分数
- 説明

を入力して投稿します。

投稿後は一覧の先頭へ表示されます。

所要分数は整数のみ入力できます。

---

# エラー例

## sqlalchemy.exc.NoSuchModuleError

```
Can't load plugin:
sqlalchemy.dialects:postgres
```

原因

```
postgres://
```

を

```
postgresql+psycopg2://
```

へ変換していない。

このサンプルでは自動変換しています。

---

## ModuleNotFoundError

原因

```
requirements.txt
```

への書き忘れやコミット漏れです。

```
pip install -r requirements.txt
```

を再実行してください。

---

## ページが開かない

確認事項

```
host="0.0.0.0"
```

になっているか。

```
PORT
```

環境変数に対応しているか。

---

## DB接続エラー

確認事項

- Internal Database URLを利用しているか
- DATABASE_URLの設定ミスがないか
- External URL利用時は

```
?sslmode=require
```

を付与しているか

---

# 今後の拡張

- 編集
- 削除
- ページネーション
- ログイン機能
- Bootstrap対応
- テンプレート分割
- Blueprint化
- Flask-Migrate導入