# EigoKana

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語**

`icecream` と打って <kbd>スペース</kbd> キーを押すと、変換候補に **アイスクリーム** が出てきます。

EigoKana は **Windows 版 Google 日本語入力** で使えるオフラインのユーザー辞書です。**11,558 通りの英語のつづり**を、いつもの操作でカタカナに変換できます。

<p align="center">
  <img src="assets/eigokana.jpg" width="512" alt="車の中で画面を見つめ、困惑する男性"><br>
  <em>「画面がカタカナだらけじゃん！ こんなの誰が読めるんだよ！」</em>
</p>

<p align="center">
  <strong>英語でいいカナ？</strong><br>
  「スイッチ」って <code>suicchi</code> だっけ？ そんなときは <code>switch</code> でどうぞ。
</p>

## インストールと使い方

1. Windows 版 Google 日本語入力をインストールし、一度使っておきます。「辞書ツール」と「単語登録」のウィンドウを閉じます。
2. [EigoKana-0.2.0-Windows.zip](https://github.com/lijp16/EigoKana/releases/download/v0.2.0/EigoKana-0.2.0-Windows.zip) をダウンロードし、すべて展開します。ソースコードのルートディレクトリからもインストールできます。
3. **Install.cmd** をダブルクリックします。「辞書ツール」が開いたら、左側に **EigoKana** があることを確認し、ウィンドウを閉じて辞書を再読み込みします。
4. **あ（ひらがな）** モードでローマ字入力に設定し、`icecream` と小文字で打ちます。`いせｃれあｍ` と表示されても、そのまま <kbd>スペース</kbd> キーを押して変換し、**アイスクリーム** を選んで <kbd>Enter</kbd> キーで確定します。

英語の部分は **1 語ずつ** 変換します。ice cream のように途中に空白が入る語は、`icecream` と続けて打ちます。貼り付けるとローマ字変換を経由しないため、キーボードから入力してください。

**アイスクリームを食べたい** と入力するには、まず `icecream` を変換して確定します。続けて、いつもどおり `wotabetai` を **を食べたい** に変換します。前半は `aisukuri-mu` と打つこともできます。

## 英語でもローマ字でも

英語のつづりとローマ字、どちらで入力しても同じ候補を選べます。

| 英語 | ローマ字 | 変換候補 |
| --- | --- | --- |
| `icecream` | `aisukuri-mu` | アイスクリーム |
| `switch` | `suicchi` | スイッチ |
| `coffee` | `ko-hi-` | コーヒー |
| `chocolate` | `chokore-to` | チョコレート |
| `computer` | `konpyu-ta-` | コンピューター |
| `keyboard` | `ki-bo-do` | キーボード |
| `password` | `pasuwa-do` | パスワード |
| `restaurant` | `resutoran` | レストラン |
| `app` | `apuri` | アプリ |
| `mouse` | `mausu` | マウス |
| `cake` | `ke-ki` | ケーキ |
| `ice` | `aisu` | アイス |

初期設定では、入力中に候補が表示されたら <kbd>Tab</kbd> キーで選べます。ひらがなにするには <kbd>F6</kbd>、半角英数にするには <kbd>F10</kbd> を押します。

### `note` と打ったら「のて」と「ノート」のどちらになる？

**あ** モードで `note` と打つと、まず **のて** と表示されます。<kbd>スペース</kbd> キーで変換を始め、もう一度押すと候補一覧が開きます。**のて** と **ノート** から使いたい方を選び、<kbd>Enter</kbd> キーで確定します。

| キー入力 | 変換前 | 変換候補の例 |
| --- | --- | --- |
| `note` | のて | のて、ノート |
| `site` | して | して、サイト |
| `node` | ので | ので、ノード |
| `date` | だて | 伊達、デート、だて |
| `time` / `chime` | ちめ | 血眼、チャイム、タイム |

候補の順序は文脈や入力履歴、IME のバージョンによって変わります。同じ読みの単語が加わると、普段の日本語入力で第 1 候補が変わることもあります。ローマ字テーブルをカスタマイズしている場合は、読みが異なることがあります。動作確認には Windows 10 と Google 日本語入力 3.35.6350.0 を使用しました。

### 候補が見つからないとき

[EigoKana.txt](EigoKana.txt) の最後の列で英語のつづりを検索してください。収録されている場合は、ひらがなモードとローマ字入力の設定を確認し、「辞書ツール」を一度開いて閉じます。インストール時に辞書のロックに関するエラーが出たら、「辞書ツール」と「単語登録」を閉じてから再試行してください。

## 更新とアンインストール

- **更新**するには、新しい ZIP を展開し、もう一度 `Install.cmd` を実行します。辞書の内容が同じ場合は処理をスキップします。
- **アンインストール**するには、`Uninstall.cmd` を実行します。スクリプトが管理する EigoKana 辞書だけを削除します。Google 日本語入力が学習した単語は、引き続き候補に出ることがあります。

更新またはアンインストールの後に「辞書ツール」が開いたら、ウィンドウを閉じて変更を反映します。

個人用の単語は別の辞書に登録してください。データベースを新規作成するときは、個人用に空の「ユーザー辞書 1」を先頭に作成します。EigoKana を直接編集した場合や、同名の辞書を別途インポートした場合は、スクリプトが処理を中止します。必要な単語を個人用の辞書にコピーしてから、古い EigoKana を手動で削除し、再インストールしてください。

<details>
<summary>手動でインポート・削除するには</summary>

「辞書ツール」で「管理 → 新規辞書にインポート」を選び、UTF-8 の [EigoKana.txt](EigoKana.txt) を別の辞書名で取り込んでからウィンドウを閉じます。手動でインポートした辞書は、削除するときも「辞書ツール」を使ってください。

</details>

<details>
<summary>ファイルの保存場所、バックアップ、復元方法</summary>

スクリプトは Windows PowerShell 5.1 と .NET を使い、現在のユーザー権限でオフラインで動作します。ZIP には PowerShell と C# のソースコードを同梱しています。実行ポリシーの指定はスクリプトが起動した PowerShell プロセスだけに適用されます。インストール後の変換は Google 日本語入力が行うため、常駐プログラムは不要です。

スクリプトは Mozc と同じ方式でデータベースをロックし、登録内容を検証してから一時ファイルでデータベースを一括置換します。既存のデータベースを置き換えるたびに、置換前の内容を丸ごとバックアップします。個人の登録単語も含まれるので、バックアップはお使いの PC で保管してください。アンインストール後もバックアップは残ります。

```text
%USERPROFILE%\AppData\LocalLow\Google\Google Japanese Input\
    user_dictionary.db
    EigoKana-backups\before-Install-*.db
    EigoKana-backups\before-Uninstall-*.db
```

復元するには、「辞書ツール」と「単語登録」を閉じ、現在の `user_dictionary.db` を別の場所に保存します。選んだバックアップを 1 つ上のフォルダーに `user_dictionary.db` という名前でコピーし、「辞書ツール」を開いて閉じます。**すべてのユーザー辞書** がバックアップ時点の状態に戻ります。

PowerShell で `.\Install.cmd -Preview` または `.\Uninstall.cmd -Preview` を実行すると、変更内容を事前に確認できます。`-NoOpen` を指定した場合は、操作後に手動で「辞書ツール」を開いて閉じてください。

</details>

## 単語の追加・修正

ソースツリーの `data/words.tsv` を編集します。1 行に 1 件、英語のつづり（半角英小文字 2～48 文字）とカタカナの候補をタブで区切って記入します。手作業で整備した 2,169 件を優先し、`data/unidic.tsv` からさらに 9,389 件を補っています。バージョン 0.2.0 には **11,558 通りのつづりと 11,642 件の変換エントリ** が収録されています。

ソースツリーのルートで Python 3.10 以降を使い、以下のコマンドを順に実行します。辞書の生成、生成結果の確認、テストの実行を経て、`dist/` に Windows 用 ZIP と SHA-256 チェックサムファイルを作成します。Windows のインストール・アンインストールテストでは一時ディレクトリを使います。

```powershell
py -3 tools/build.py
py -3 tools/build.py --check
py -3 -m unittest discover -s tests -v
py -3 tools/package.py
```

<details>
<summary>英語のつづりから変換候補を生成する仕組み</summary>

生成スクリプトは標準のローマ字テーブルに従ってキー入力を 1 打ずつ再現し、変換後に残った全角英字を半角に統一します。[EigoKana.txt](EigoKana.txt) はタブ区切りで、左から順に読み、候補、品詞、英語のつづりを記録しています。

```text
いせcれあm	アイスクリーム	名詞	icecream
すぃっch	スイッチ	名詞	switch
のて	ノート	品詞なし	note
ぃせんせ	ライセンス	名詞	licence,license
```

バージョン間の互換性を保つため、1 つのつづりに複数の読みを登録することがあります。たとえば、旧バージョンでは `switch` の読みが `すぃtch` になります。同じ読みに複数の候補を登録できます。読みと候補が両方とも一致する場合は、最後の列に英語のつづりをまとめます。

読みがかなだけの場合は、短い読みの優先度を下げる Mozc の仕組みを利用するため、既定の品詞を「品詞なし」にしています。それ以外は「名詞」です。意図しない位置で区切られたり候補が出なかったりする場合は、`data/words.tsv` の 3 列目に `reviewed` と書いて「名詞」を指定できます。`new` など一部の単語には `shortcut` を使い、「短縮よみ」を指定しています。

</details>

<details>
<summary>UniDic から補足語彙を再抽出するには</summary>

リポジトリに `data/unidic.tsv` が含まれているため、通常のビルドはオフラインで行えます。再抽出する場合は、下記の UniDic 3.1.0 のアーカイブから `unidic/sys.dic` を取り出し、指定のバージョンの `cmudict.dict` をダウンロードします。以下のコマンドを実行した後、もう一度 `py -3 tools/build.py` を実行してください。

```powershell
py -3 tools/import_unidic.py .\unidic\sys.dic .\cmudict.dict
```

抽出スクリプトは 2 つの入力ファイルの SHA-256 を照合します。UniDic で外来語に分類された普通名詞と形状詞を対象に、英語のつづりを CMUdict と照合し、語の断片や極端に短い略語を除きます。つづりが同じ場合は、より長いカタカナ表記を優先します。

</details>

## ライセンスと出典

EigoKana 独自のコードと登録語には [MIT ライセンス](LICENSE) を適用します。生成した辞書を再配布する際は、ソースコードと Windows 用 ZIP に同梱した第三者のライセンス文書も添付してください。

- **UniDic 3.1.0**（The UniDic Consortium）から外来語の原語とカタカナ表記を抽出しています。[アーカイブ](https://cotonoha-dic.s3-ap-northeast-1.amazonaws.com/unidic-3.1.0.zip) · [BSD ライセンス](data/licenses/UniDic.txt)
- **CMUdict**（Carnegie Mellon University）で英語のつづりを照合しています。[単語リスト](https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/cmudict.dict) · [ライセンス](data/licenses/CMUdict.txt)
- **Mozc 3.35.6354** の標準ローマ字テーブルを使用しています。[ローマ字テーブル](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/data/preedit/romanji-hiragana.tsv) · [ライセンス](tools/mozc/LICENSE)

<details>
<summary>参考にした Mozc の実装</summary>

- [ユーザー辞書の形式](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/protocol/user_dictionary_storage.proto)
- [入力モードの切り替え](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/composer/mode_switching_handler.cc)
- [辞書の読み書き](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/client/user_dictionary/user_dictionary_storage.cc)
- [辞書ツールでの保存と再読み込み](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/gui/dictionary_tool/dictionary_tool.cc)
- [ユーザー辞書の候補の順位付け](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/dictionary/user_dictionary.cc)

</details>
