# EigoKana

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Type `icecream`, press <kbd>Space</kbd>, and choose **アイスクリーム**.

EigoKana adds katakana candidates to **Google Japanese Input on Windows**. Its offline user dictionary recognizes **11,558 English spellings**.

<p align="center">
  <img src="assets/eigokana.jpg" width="512" alt="A man in a car staring at a screen in disbelief"><br>
  <em>“A whole screen of katakana?! Who can read that?”</em>
</p>

<p align="center">
  <strong>英語でいいカナ？</strong> &nbsp; Can I just type it in English?<br>
  The かな in いいかな (“would that be OK?”) doubles as the カナ in カタカナ.
</p>

## Quick start

1. Use Google Japanese Input on Windows at least once. Close the Dictionary Tool (辞書ツール) and Word Register (単語登録) windows.
2. Download [EigoKana-0.2.0-Windows.zip](https://github.com/lijp16/EigoKana/releases/download/v0.2.0/EigoKana-0.2.0-Windows.zip) and extract the entire ZIP. You can also run the installer from the root of the source tree.
3. Double-click **Install.cmd**. When the Dictionary Tool opens, look for **EigoKana** on the left. Close the window to reload the dictionary.
4. Switch to **あ** (Hiragana) with romaji input. Type `icecream` in lowercase. You may see `いせｃれあｍ` at first. Press <kbd>Space</kbd> to convert, then <kbd>Enter</kbd> to confirm **アイスクリーム**.

Convert **one English word at a time**. For a term like “ice cream,” leave out the space and type `icecream`. Pasting skips the IME’s romaji conversion, so use the keyboard.

To write **アイスクリームを食べたい**, convert and confirm `icecream` first. Then type `wotabetai` and convert it to **を食べたい** as usual. You can also type `aisukuri-mu` for the first part.

## English or romaji

Both spellings in each row lead to the same katakana candidate.

| English | Romaji | Candidate |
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

With the default shortcuts, press <kbd>Tab</kbd> to select a suggestion while typing, <kbd>F6</kbd> for hiragana, or <kbd>F10</kbd> for half-width English text.

### What happens when I type `note`?

In **あ** mode, `note` first appears as **のて**. Press <kbd>Space</kbd> to start conversion and <kbd>Space</kbd> again to open the list. Choose **のて** or **ノート**, then press <kbd>Enter</kbd>.

| Keys | Before conversion | Example candidates |
| --- | --- | --- |
| `note` | のて | のて、ノート |
| `site` | して | して、サイト |
| `node` | ので | ので、ノード |
| `date` | だて | 伊達、デート、だて |
| `time` / `chime` | ちめ | 血眼、チャイム、タイム |

Candidate order depends on context, your typing history, and the IME version. A shared reading can change the first choice for Japanese input. A custom romaji table can also change the reading. We tested on Windows 10 with Google Japanese Input 3.35.6350.0.

### If a word is missing

Look for the English spelling in the last column of [EigoKana.txt](EigoKana.txt). If it’s listed, check that **あ** and romaji input are active, then open and close the Dictionary Tool. If the installer reports a lock, close the Dictionary Tool and Word Register before trying again.

## Updating and uninstalling

- **Update** by extracting the new release and running `Install.cmd` again. The installer skips identical copies.
- **Uninstall** by running `Uninstall.cmd`. It removes the copy managed by the installer. Google Japanese Input may still suggest words it has learned.

After an update or removal, close the Dictionary Tool when it opens to apply the change.

Keep personal entries in a separate dictionary. When creating a new database, the installer puts an empty **ユーザー辞書 1** first for this purpose. If you edit EigoKana directly or import another dictionary with the same name, the scripts stop. Copy any personal entries to your own dictionary, then remove the old EigoKana copy manually before reinstalling.

<details>
<summary>Manual installation and removal</summary>

In the Dictionary Tool, choose **管理 → 新規辞書にインポート**. Import [EigoKana.txt](EigoKana.txt) as UTF-8 under a distinct name, then close the window. Use the Dictionary Tool to remove that copy as well.

</details>

<details>
<summary>Local files, backups, and recovery</summary>

The scripts run offline under your Windows account using Windows PowerShell 5.1 and .NET. The ZIP includes the PowerShell and C# source. The execution policy option applies only to the PowerShell process launched by the script. Once installed, Google Japanese Input handles conversion on its own.

The scripts lock the database using Mozc’s locking convention, validate the entries, and atomically replace the file. Each replacement of an existing database saves a complete backup, including your personal entries. Keep these backups local. They remain available after uninstalling.

```text
%USERPROFILE%\AppData\LocalLow\Google\Google Japanese Input\
    user_dictionary.db
    EigoKana-backups\before-Install-*.db
    EigoKana-backups\before-Uninstall-*.db
```

To restore a backup, close the Dictionary Tool and Word Register. Save a separate copy of the current `user_dictionary.db`. Copy the selected backup into the parent directory as `user_dictionary.db`, then open and close the Dictionary Tool. This restores **all user dictionaries** to the state they were in at the time of the backup.

In PowerShell, run `.\Install.cmd -Preview` or `.\Uninstall.cmd -Preview` to preview the operation. With `-NoOpen`, open and close the Dictionary Tool yourself after the change.

</details>

## Contributing words

Add or correct an entry in `data/words.tsv` in the source tree. Put one spelling per line, followed by a tab and the katakana candidate. Use 2–48 lowercase English letters. The 2,169 curated spellings take precedence over `data/unidic.tsv`, which adds 9,389 more. Version 0.2.0 contains **11,558 spellings and 11,642 conversion entries**.

From the source root, use Python 3.10 or later to build the dictionary, check the result, run the tests, and create the Windows ZIP and SHA-256 file in `dist/`. The installer tests use temporary profiles on Windows.

```powershell
py -3 tools/build.py
py -3 tools/build.py --check
py -3 -m unittest discover -s tests -v
py -3 tools/package.py
```

<details>
<summary>How the generator maps keystrokes to candidates</summary>

The generator simulates the default romaji rules one keystroke at a time and normalizes any remaining Latin letters to half-width. The four tab-separated columns in [EigoKana.txt](EigoKana.txt) are the reading, candidate, part of speech, and English spelling.

```text
いせcれあm	アイスクリーム	名詞	icecream
すぃっch	スイッチ	名詞	switch
のて	ノート	品詞なし	note
ぃせんせ	ライセンス	名詞	licence,license
```

A spelling may need multiple readings for compatibility. For example, older versions also produce `すぃtch` for `switch`. A reading can have several candidates. When two spellings share both a reading and a candidate, the generator combines them in the last column.

Pure kana readings default to `品詞なし` so Mozc gives short readings a lower priority. Other readings default to `名詞`. If testing shows an unwanted split or a missing candidate, use `reviewed` in the third column of `data/words.tsv` to select `名詞`. A few entries such as `new` use `shortcut` for `短縮よみ`.

</details>

<details>
<summary>Rebuilding the UniDic supplement</summary>

The repository includes `data/unidic.tsv`, so regular builds work offline. To reproduce it, extract `unidic/sys.dic` from the UniDic 3.1.0 archive and download the pinned `cmudict.dict` linked below. Run the import command, then run `py -3 tools/build.py` again.

```powershell
py -3 tools/import_unidic.py .\unidic\sys.dic .\cmudict.dict
```

The importer checks the SHA-256 digest of both inputs. It takes common nouns and adjectival nouns marked as loanwords in UniDic, checks the spellings against CMUdict, filters out fragments and overly short abbreviations, and favors fuller katakana forms.

</details>

## License and sources

EigoKana’s original code and original entries use the [MIT License](LICENSE). When redistributing the generated dictionary, include the third-party licenses bundled with the source and Windows ZIP.

- **UniDic 3.1.0** from The UniDic Consortium provides the source spellings and katakana forms of loanwords. [Archive](https://cotonoha-dic.s3-ap-northeast-1.amazonaws.com/unidic-3.1.0.zip) · [BSD license](data/licenses/UniDic.txt)
- **CMUdict** from Carnegie Mellon University supplies the English spellings used for cross-checking. [Word list](https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/cmudict.dict) · [License](data/licenses/CMUdict.txt)
- **Mozc 3.35.6354** supplies the default romaji rules. [Romaji table](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/data/preedit/romanji-hiragana.tsv) · [License](tools/mozc/LICENSE)

<details>
<summary>Mozc implementation references</summary>

- [User dictionary format](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/protocol/user_dictionary_storage.proto)
- [Input mode switching](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/composer/mode_switching_handler.cc)
- [Reading and writing dictionaries](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/client/user_dictionary/user_dictionary_storage.cc)
- [Saving and reloading in the Dictionary Tool](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/gui/dictionary_tool/dictionary_tool.cc)
- [Ranking user dictionary candidates](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/dictionary/user_dictionary.cc)

</details>
