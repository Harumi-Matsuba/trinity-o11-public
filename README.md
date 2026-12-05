# Trinity College Cambridge MS O.1.1 の作り字の語

Trinity College, Cambridge、MS O.1.1。16〜17世紀のドイツ語・ラテン語の錬金術・薬の処方帳で、
目録は筆跡を Leonhard Thurneisser のものとする。処方の所々に、角ばった作り字で書かれた語がある。
その作り字のアルファベット（鍵）を割り出し、見つけた語を全部読んだ記録である。

English: [README.en.md](README.en.md)

**状態：全文の読み**（見つけた作り字の語について）。14ページ・46行・422記号・66語を書き起こし、読んだ。
全部が、薬・材料・操作の名である（Augen、Calaminaris、Tucia、Berberis、Laudanum、Terpentin、
Colofonium、Tartari crudi、Arseniko、Lingno Gaiako など）。

- 語として通る読みの中にある記号：411 / 422（**97.4%**）。残り11記号は推定・未確定（`docs/OPEN.md`）。
- 鍵をかき混ぜた1000通りの対照で、本物の鍵に並ぶものは **0 回**。
- 別の読み手による独立の書き起こしとの一致：OpenAI Codex **99.5%**（421/423）、Claude Sonnet **93.9%**（400/426）。
- f.48r に、暗号の上に平文の字の書き込み（TARTARI、TARTARI CRUDI）があり、鍵の読みと 19/19 で一致。
- **人は書き起こしを確かめていない。** AI どうしの一致は、人の確認の代わりにならない。
- 写本の全79コマを見たが、多くは低い解像度で、短い語を見落としているかもしれない（`docs/OPEN.md`）。

## 先行との関係
Trinity College の目録（Anke Timmermann の項目一覧）は、6葉について暗号があると記し、その所を
「[cipher]」と置き換えている。Daniel Bourdeau の未解決の暗号の目録は、これを項目 3770 として載せ、
2026年11月23日の時点で「公表された読みは見つからない」としている。
2026年12月6日に調べた先（`docs/PRIOR_CHECK.md`）では、読みも鍵も見当たらなかった。
調べられていない文献もあるので、「初めて読んだ」とは言わない。

ここで足したのは、鍵、目録が暗号と記す6葉の読み、目録に暗号と記されていない8ページ
（5r・16r・17v・35r・36r・48r・72r・73r）の発見と読み、確かめの数字、未解決の一覧である。

## 方式と鍵
一対一の換字。ラテン文字1字に作り字1つ。語の切れ目はそのまま。

| 字 | A | B | C | D | E | F | G | H | I | K |
|---|---|---|---|---|---|---|---|---|---|---|
| 作り字の形 | λ（背が高い） | 縦棒の付いたひし形 | ⊐ | 上に縦棒の付いた四角 | z | 裏返しの F | 斜線の通ったひし形 | 下に伸びる長い s | i | K |

| 字 | L | M | N | O | P | R | S | T | U・V | Z |
|---|---|---|---|---|---|---|---|---|---|---|
| 作り字の形 | 7 | m | π | 小さい四角 | q | 3 | b | x | 短い ∧ | 横棒の付いた z |

J・Q・W・X・Y は出てこない。各値の根拠は `data/key.tsv`。

## 鍵の裏づけ
- f.60r の目の処方：見出しの5記号の下に、平文で「das auge」「zun Augen」→ AUGEN。
  同じページの末尾に平文で「mit der Tutia」、別の「mit der」の後に5記号 → TUCIA。
- f.52r：作り字の語 KALTE の2行上に、平文で「eine kalte distilatz」。
- f.48r：作り字の TARTARI・TARTARI CRUDI の上に、別の墨で同じ語が平文の字で書き込まれている。
  この書き込みは、鍵を決めた後で見つけた。

## 読んだもの（例）
| 葉 | 作り字の読み | 前後の平文 |
|---|---|---|
| 60r | AUGEN（＋水の記号）／CALAMINARIS／TUCIA | 目の水の処方。「Erstlich di preparatio …」 |
| 56r | BERBERIS／EIERSHALE | 「Sucus …」「presse aus … das er wol saur wirt」 |
| 52r | PREPARCIO SPIRITUS VINI／BALNEO／SEGE SPENE／KALTE | 「℞ wein so fil du wilt」 |
| 16v | LAUDANUM | 「℞ den opium klein gestossen」 |
| 5r | POLIPODIUM／HIRSTZUNGE／FARREN KRAUT | シダの類3つ |
| 72r・73r | VOM ARSENIKO／FISATIO ARSENICI ALBI／SALIS PETRE | 砒素の章 |

全部の行は `docs/READING.md`。処方の本文は平文で、何の処方か・どの材料かという要の語だけが作り字で書かれている。

## 数字
| 項目 | 値 |
|---|---|
| 作り字の語があるページ | 14（目録が暗号と記す6葉＋見回りで見つけた8ページ） |
| 行・記号・語 | 46・422・66 |
| 語として通る読みの中にある記号 | 411 / 422（97.4%） |
| 対照（鍵のかき混ぜ1000回） | 本物 40/66語、かき混ぜ最大 17語・平均 7.03語、本物以上 0回 |
| 独立の書き起こしとの一致（OpenAI Codex） | 421/423＝99.5%（葉の組ごと 99.4・99.2・100.0%） |
| 独立の書き起こしとの一致（Claude Sonnet） | 400/426＝93.9%（葉の組ごと 95.0・90.8・95.6%） |
| 見直しより前の比較2回（独立には数えない） | 88.5%・92.0% |
| 平文の書き込みとの照合（f.48r） | 19/19 |
| 較正（当時の解読・刊本） | なし（f.48r の書き込みのほかに、答えの分かる箇所が無い） |

数え方と経緯は `docs/METHOD.md`。

## AI の使用
書き起こし・鍵・対照・見直し・文書は Anthropic の Claude が行った。独立の書き起こしは、行の画像と記号の形の
説明だけを受け取った OpenAI の Codex（gpt-6-astra）と Claude Sonnet による。迷う所の判定は Claude Sonnet と
Claude Haiku。人が行ったのは、題材の選択と公開の判断で、書き起こしは確かめていない。

## 構成
- `data/transcription.tsv`：記号名での書き起こし（46行）　`data/key.tsv`：鍵と根拠　`data/reading.tsv`：読み
- `docs/READING.md`：読みの表　`docs/METHOD.md`：方法と数字　`docs/OPEN.md`：未解決　`docs/PRIOR_CHECK.md`：先行の調べ
- `second/`：別の読み手の書き起こしと依頼文　`src/`・`tests/`：読み・一致率・対照のスクリプトとテスト
- `SOURCES.md`：資料と画像の場所。**画像はこのリポジトリに置いていない。**

```
python3 src/decode.py
python3 -m unittest discover -s tests
```

## ライセンス
コードは MIT、自作の文書とデータは CC BY 4.0（`LICENSE`）。写本の画像は Trinity College が CC BY-NC 4.0 で公開している。
