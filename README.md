# アプリ名: 勉強管理アプリ

---

概要:
このアプリは、科目ごとに「課題の締切」と「勉強した時間」を登録・管理できるWebアプリです。
大学の科目を登録し、その科目に紐づけて課題と勉強記録を残せます。何をどれだけ勉強したか、どの課題の締切が近いかを一覧で見返せます。

## アピールポイント
- **科目を軸にデータをつなげています。** 課題と勉強記録は、登録済みの科目をプルダウンから選んで登録します。科目のIDだけを持たせる構造なので、科目名を直すと、課題・勉強記録の表示も一緒に変わります。
- **登録・一覧・編集がそろっています。** 3つのデータすべてに、登録画面、一覧画面、編集画面があります。

## 動作条件: require

> 動作に必要な条件を書いてください。

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

## 使い方: usage

```bash
# 1. リポジトリを取得する
$ git clone <このリポジトリのURL>
$ cd webapp-G01

# 2. ライブラリをインストールする
$ pip install Flask==3.1.3 peewee==4.5.3

# 3. アプリを起動する
$ python app.py
# Try accessing "http://localhost:8080" in your browser.
```

## 登録するデータ

### Subject(科目)

| 項目 | 型 | 内容 |
|---|---|---|
| id | 整数(自動採番) | 科目ID |
| name | 文字列 | 科目名 |
| teacher | 文字列 | 担当教員 |
| credits | 整数 | 単位数 |

### Task(課題)

| 項目 | 型 | 内容 |
|---|---|---|
| id | 整数(自動採番) | 課題ID |
| subject | 外部キー(Subject) | 対象の科目 |
| title | 文字列 | 課題名 |
| due_date | 日付 | 締切 |
| status | 文字列 | 状態(未着手 / 作業中 / 完了) |

### StudyLog(勉強記録)

| 項目 | 型 | 内容 |
|---|---|---|
| id | 整数(自動採番) | 記録ID |
| subject | 外部キー(Subject) | 勉強した科目 |
| study_date | 日付 | 勉強した日 |
| minutes | 整数 | 勉強時間(分) |
| memo | 文字列 | メモ(省略可) |

## 画面一覧

| 画面 | URL |
|---|---|
| トップページ | `/` |
| 科目 一覧 / 登録 / 編集 | `/subjects/` / `/subjects/add` / `/subjects/edit/<id>` |
| 課題 一覧 / 登録 / 編集 | `/tasks/` / `/tasks/add` / `/tasks/edit/<id>` |
| 勉強記録 一覧 / 登録 / 編集 | `/study_logs/` / `/study_logs/add` / `/study_logs/edit/<id>` |

## ディレクトリ構成

```
webapp-G01/
├── app.py            # アプリの起動とBlueprintの登録
├── models/           # データの定義(peewee)
│   ├── db.py
│   ├── subject.py
│   ├── task.py
│   └── study_log.py
├── routes/           # 各画面の処理(Flask Blueprint)
│   ├── subject.py
│   ├── task.py
│   └── study_log.py
├── templates/        # 画面(HTML)
└── static/           # CSS
```
