import gradio as gr

def run_inference(prompt):
    # ここをOpenMythosの推論関数に差し替えてください
    # 例: from openmythos import generate
    return f"OpenMythos generated text for: {prompt}"

with gr.Blocks() as demo:
    gr.Markdown("# OpenMythos Webデモ")
    gr.Markdown("OpenMythosをダウンロード不要でブラウザから使えます")
    
    inp = gr.Textbox(label="入力プロンプト", placeholder="ここにテキストを入力...")
    out = gr.Textbox(label="出力（生成結果）")
    btn = gr.Button("実行", variant="primary")
    
    btn.click(fn=run_inference, inputs=inp, outputs=out)

if __name__ == "__main__":
    demo.launch()