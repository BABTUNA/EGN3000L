import gradio as gr


def classify(image):
    if image is None:
        return {}
    return {"sample class": 0.82, "other class": 0.18}


demo = gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil"),
    outputs=gr.Label(num_top_classes=3),
    title="Image classification demo",
)

if __name__ == "__main__":
    demo.launch()
