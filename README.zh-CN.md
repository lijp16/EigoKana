# EigoKana

[English](README.md) · **简体中文** · [日本語](README.ja.md)

输入 `icecream`，按一下 <kbd>空格</kbd>，就能选到 **アイスクリーム**。

EigoKana 是 **Windows 版 Google 日语输入法（Google 日本語入力）** 的离线用户词典。它支持 **11,558 种英文拼写**，把对应的片假名加到你平时用的候选列表里。

<p align="center">
  <img src="assets/eigokana.jpg" width="512" alt="车里的男子盯着屏幕吐槽，字幕写着「卧槽满屏幕片假名鬼看得懂啊」">
</p>

<p align="center">
  <strong>英語でいいカナ？</strong> &nbsp; 用英文打也行吗？<br>
  把「いいかな」里的「かな」写成片假名，就成了「カタカナ」里的「カナ」。
</p>

## 安装和试用

1. 安装并使用一次 Windows 版 Google 日本語入力。关闭「辞書ツール」和「単語登録」窗口。
2. 下载 [EigoKana-0.2.0-Windows.zip](https://github.com/lijp16/EigoKana/releases/download/v0.2.0/EigoKana-0.2.0-Windows.zip)，完整解压。也可以直接从项目源码根目录运行安装脚本。
3. 双击 **Install.cmd**。等「辞書ツール」打开，确认左侧出现 **EigoKana**，再关闭窗口，让输入法重新加载词典。
4. 切换到平假名 **あ** 和罗马字输入，用键盘打出小写的 `icecream`。这时屏幕上可能显示 `いせｃれあｍ`，直接按 <kbd>空格</kbd> 转换，再按 <kbd>Enter</kbd> 确认 **アイスクリーム**。

英文部分**一次转换一个词**。遇到 ice cream 这样的词，去掉空格连写成 `icecream`。请逐键输入，粘贴会跳过输入法的罗马字转换过程。

想打出 **アイスクリームを食べたい**，先输入 `icecream`，转换并确认，再照常输入 `wotabetai`，转换为 **を食べたい**。前半句也可以用熟悉的 `aisukuri-mu`。

## 英文和罗马字都能用

每行的两种输入方式都能得到同一个片假名候选。

| 英文拼写 | 罗马字 | 片假名候选 |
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

使用默认快捷键时，如果输入途中已出现目标词，可以按 <kbd>Tab</kbd> 选择。按 <kbd>F6</kbd> 可以保留平假名，按 <kbd>F10</kbd> 可以输出半角英文。

### 输入 `note` 时，怎么选「のて」或「ノート」？

在 **あ** 模式下，输入 `note` 会先显示 **のて**。按一次 <kbd>空格</kbd> 开始转换，再按一次 <kbd>空格</kbd> 展开候选列表，选中 **のて** 或 **ノート** 后按 <kbd>Enter</kbd> 确认。

| 键入 | 转换前 | 候选示例 |
| --- | --- | --- |
| `note` | のて | のて、ノート |
| `site` | して | して、サイト |
| `node` | ので | ので、ノード |
| `date` | だて | 伊達、デート、だて |
| `time` / `chime` | ちめ | 血眼、チャイム、タイム |

候选顺序会随上下文、个人输入历史和输入法版本变化。加入同读音的词条后，部分日语输入的首选也可能变化。自定义罗马字表可能产生不同的读音。测试环境为 Windows 10 和 Google 日本語入力 3.35.6350.0。

### 找不到候选时

先在 [EigoKana.txt](EigoKana.txt) 最后一列搜索英文拼写。如果词库里有这个词，检查是否处于 **あ** 模式并使用罗马字输入，再打开一次「辞書ツール」并关闭。如果安装时提示词典已锁定，请关闭「辞書ツール」和「単語登録」后重试。

## 更新和卸载

- **更新**时，解压新版本并再次运行 `Install.cmd`。内容相同时，脚本会跳过重复安装。
- **卸载**时，双击 `Uninstall.cmd`。脚本只移除它管理的 EigoKana 词典。输入法可能继续显示已经学会的候选。

更新或卸载后，关闭自动打开的「辞書ツール」，让更改生效。

个人词条请放在自己的词典里。首次创建数据库时，脚本会把空的「ユーザー辞書 1」放在第一位，方便日常登记。如果手动修改了 EigoKana，或另行导入了同名词典，脚本会停止操作。请先把个人词条复制到自己的词典，再手动移除旧版并重新安装。

<details>
<summary>手动导入和移除</summary>

打开「辞書ツール」，选择「管理 → 新規辞書にインポート」，以 UTF-8 编码导入 [EigoKana.txt](EigoKana.txt)，使用独立的词典名称，再关闭窗口。手动导入的词典也请通过「辞書ツール」移除。

</details>

<details>
<summary>本机文件、备份和恢复</summary>

脚本使用 Windows PowerShell 5.1 和 .NET，以当前用户权限离线运行。发布包内含 PowerShell 和 C# 源码。执行策略选项只作用于脚本启动的这一次 PowerShell 进程。安装后由输入法提供候选，无需额外的后台程序。

脚本按 Mozc 的文件锁规则锁定用户词典数据库，校验词条后用临时文件原子替换数据库。每次替换已有数据库时，都会保存一份完整备份。备份包含个人词条，请留在本机。卸载后仍可使用这些备份。

```text
%USERPROFILE%\AppData\LocalLow\Google\Google Japanese Input\
    user_dictionary.db
    EigoKana-backups\before-Install-*.db
    EigoKana-backups\before-Uninstall-*.db
```

需要恢复时，先关闭「辞書ツール」和「単語登録」，将当前的 `user_dictionary.db` 另存一份，再把选定的备份复制到上一级目录并命名为 `user_dictionary.db`。重新打开并关闭「辞書ツール」。这会把**所有用户词典**恢复到备份时的状态。

在 PowerShell 中运行 `.\Install.cmd -Preview` 或 `.\Uninstall.cmd -Preview` 可预览操作。使用 `-NoOpen` 时，请在操作后自行打开并关闭「辞書ツール」。

</details>

## 贡献词条

在项目源码的 `data/words.tsv` 里添加或修正词条。每行写一个由 2 至 48 个小写英文字母组成的拼写，接一个制表符，再写片假名候选。手工词表收录 2,169 个拼写，优先于 `data/unidic.tsv` 中的自动提取结果。后者额外提供 9,389 个拼写。0.2.0 版共收录 **11,558 个拼写、11,642 条转换记录**。

在源码根目录用 Python 3.10 或以上版本运行以下命令，依次生成词库、核对文件、运行测试，并在 `dist/` 中生成 Windows 发布包和 SHA-256 校验文件。Windows 安装和卸载测试使用独立的临时目录。

```powershell
py -3 tools/build.py
py -3 tools/build.py --check
py -3 -m unittest discover -s tests -v
py -3 tools/package.py
```

<details>
<summary>怎样把英文按键映射到片假名候选</summary>

生成器逐键模拟默认罗马字规则，把组字中保留的全角英文字母归一为半角。[EigoKana.txt](EigoKana.txt) 的四列依次为读音、候选、词性和英文拼写，字段之间用制表符分隔。

```text
いせcれあm	アイスクリーム	名詞	icecream
すぃっch	スイッチ	名詞	switch
のて	ノート	品詞なし	note
ぃせんせ	ライセンス	名詞	licence,license
```

为兼容不同版本，同一拼写可以生成多个读音。例如旧版输入法会把 `switch` 转成 `すぃtch`。同一读音可对应多个候选。读音和候选都相同时，生成器把英文拼写合并到最后一列。

纯假名读音默认使用「品詞なし」，利用 Mozc 对短读音的降权，减少对日常输入的干扰。其他读音默认使用「名詞」。实测出现分段或漏词时，可在 `data/words.tsv` 的第三列填入 `reviewed` 指定「名詞」。少数拼写如 `new` 使用 `shortcut` 指定「短縮よみ」。

</details>

<details>
<summary>重新提取 UniDic 补充词表</summary>

仓库已包含 `data/unidic.tsv`，日常构建可离线完成。要复现提取过程，请从下方链接下载 UniDic 3.1.0 压缩包，解压出 `unidic/sys.dic`，再下载指定版本的 `cmudict.dict`。运行以下命令后，重新运行 `py -3 tools/build.py`。

```powershell
py -3 tools/import_unidic.py .\unidic\sys.dic .\cmudict.dict
```

提取脚本会校验两份输入的 SHA-256。它选取 UniDic 标为外来语的普通名词和形状词，按 CMUdict 核对英文拼写，过滤片段和过短的缩略形式。同一拼写优先使用较完整的片假名写法。

</details>

## 许可证和来源

EigoKana 的原创代码和原创词条采用 [MIT 许可证](LICENSE)。第三方数据按各自的许可分发。再次分发生成的词库时，请一并附上源码与 Windows 发布包中提供的第三方许可文本。

- **UniDic 3.1.0** 由 The UniDic Consortium 提供，用于提取外来语原文和片假名。[数据包](https://cotonoha-dic.s3-ap-northeast-1.amazonaws.com/unidic-3.1.0.zip) · [BSD 许可证](data/licenses/UniDic.txt)
- **CMUdict** 由 Carnegie Mellon University 提供，用于核对英文拼写。[原始词表](https://raw.githubusercontent.com/cmusphinx/cmudict/74790861f652b15e4ac49015a90074ad62a27690/cmudict.dict) · [许可证](data/licenses/CMUdict.txt)
- **Mozc 3.35.6354** 提供默认罗马字转换规则。[罗马字表](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/data/preedit/romanji-hiragana.tsv) · [许可证](tools/mozc/LICENSE)

<details>
<summary>Mozc 实现参考</summary>

- [用户词典格式](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/protocol/user_dictionary_storage.proto)
- [输入模式切换](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/composer/mode_switching_handler.cc)
- [词典读写](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/client/user_dictionary/user_dictionary_storage.cc)
- [词典工具保存和重新加载](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/gui/dictionary_tool/dictionary_tool.cc)
- [用户词典候选排序](https://github.com/google/mozc/blob/0136c35782536cb43d710575c311cd4185982738/src/dictionary/user_dictionary.cc)

</details>
