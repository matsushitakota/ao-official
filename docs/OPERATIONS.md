# AO 公式サイト運用

## 初回

正式版の更新日時と ao_hidden.history を確認し、原本を残して index.html にコピーする。画像やスクリプトにローカル参照がないか確認する。公開する全ファイル、履歴、画像の位置情報、コミットの氏名とメールを確認する。個人用メールは使わない。

GitHubで同名が存在したら停止する。新規の空の Public リポジトリ ao-official を作成し、そのURLを origin に登録する。検査後に main を push し、Settings → Pages → Deploy from a branch → main → / (root) → Save を選ぶ。表示されたURLをプライベートウインドウで開く。

## 編集と確認

- index.html をUTF-8で編集し、ブランド文と翻訳の対応を保つ。SNSは href と表示名を一緒に変更し、check.py の expected を更新する。
- アイコンの画像参照または埋め込みデータを正式素材に置き換える。縦横比、余白、代替テキストを確認する。別ファイルを追加する場合は .gitignore にそのパスのみ許可し、相対パスで参照する。
- 新規コンテンツは既存項目を複製して固有ID、日英の見出しと説明、リンク、画像を更新する。重複IDを避ける。
- python3 check.py を実行し、ブラウザで幅390pxと1440pxの表示、横スクロール、全リンク、言語の往復、ロゴ、アイコン、アニメーション、コンソールと通信エラーを確認する。簡易検査では画像内や動的に生成される内容を判定できない。

## 再公開

同期済みの main で、対象リポジトリと差分を確認して実行する。未確認の変更があれば止める。

```sh
git remote -v
git status -sb
python3 check.py && git add -- index.html && git diff --cached --stat
git diff --cached
```

意図した変更だけなら以下を実行する。ほかの必要ファイルは個別に追加して再確認する。

```sh
git -c user.name=AO -c user.email=ao@users.noreply.github.com commit -m "Update AO homepage" && git push origin main
```

Actions の Pages デプロイ完了後に公開URLで再検査し、結果を QA_REPORT.md に記録する。

## 復旧と費用

404の場合は公開元、index.html の大文字小文字、Pages の実行履歴を確認する。表示崩れは直前の正常版と比較し、作業ツリーが空の状態で git revert --no-commit 対象SHA を実行する。差分と動作を確認して上のコミットと push を行う。強制 push は使わない。秘密情報の露出時はまず認証情報を失効させる。取り消しだけでは履歴に残る。

GitHub Free の Public と標準ドメインを維持する。有料API、独自ドメイン、課金対象の実行環境を使わない。制限到達時は課金せず停止する。
