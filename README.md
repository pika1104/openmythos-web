# OpenMythos Webデモ

このリポジトリは[kyegomez/OpenMythos](https://github.com/kyegomez/OpenMythos)をWebブラウザから使えるようにしたデモサンプルです。

**ダウンロード不要・ブラウザだけで使えます！**

---

## 🚀 ブラウザから使う（推奨）

### Hugging Face Spacesで公開

このリポジトリをHugging Face Spacesにアップロードすれば、誰でもブラウザから無料で使用できます。

**Spaces作成手順：**
1. [Hugging Face Spaces](https://huggingface.co/spaces) にアクセス
2. 「Create new Space」をクリック
3. このGitHubリポジトリをリンク
4. 自動で起動 → URLを共有すれば誰でも利用可能

---

## 💻 ローカル実行方法

```bash
git clone https://github.com/pika1104/openmythos-web.git
cd openmythos-web
pip install -r requirements.txt
python app.py
```

その後、ブラウザで `http://localhost:7860` を開いてください。

---

## 📝 使い方

1. テキストボックスにプロンプトを入力
2. 「実行」ボタンをクリック
3. 生成結果が表示されます

---

## ⚙️ カスタマイズ

### OpenMythosの実装に接続する

`app.py` の `run_inference` 関数をOpenMythosの生成APIに差し替えてください：

```python
from openmythos import generate  # または使いたいモデルのimport

def run_inference(prompt):
    result = generate(prompt)  # OpenMythosの推論を呼び出す
    return result
```

---

## 📦 必要なもの

- Python 3.8+
- PyTorch
- Transformers
- Gradio

---

## 🔗 参考リンク

- [kyegomez/OpenMythos](https://github.com/kyegomez/OpenMythos)
- [Gradio公式ドキュメント](https://gradio.app/)
- [Hugging Face Spaces](https://huggingface.co/spaces)

---

## 📄 ライセンス

OpenMythosのライセンスに従ってください。
