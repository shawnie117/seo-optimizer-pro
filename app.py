import gradio as gr
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def analyze_seo(content):
    if not content:
        return "Please paste your content to analyze."

    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    As a Senior SEO Specialist, analyze the following content and provide a comprehensive report:
    
    Content:
    {content}
    
    Analysis Report Format:
    1. **SEO Score:** (Out of 100)
    2. **Primary Keywords Found:** (List)
    3. **Suggested Missing Keywords:** (List)
    4. **Readability Analysis:** (Brief feedback)
    5. **Optimization Suggestions:** (Bullet points on how to rank better)
    6. **Recommended Meta Description:** (A concise, punchy meta description)
    """
    
    response = model.generate_content(prompt)
    return response.text

# Custom CSS
custom_css = """
footer {visibility: hidden}
.gradio-container {
    background-color: #f0fdf4;
}
#header h1 {
    color: #166534;
    text-align: center;
}
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Default(primary_hue="green")) as demo:
    with gr.Column(elem_id="header"):
        gr.Markdown("# 📈 SEO Optimizer Pro")
        gr.Markdown("Boost your search engine rankings with AI-powered content analysis.")
    
    with gr.Row():
        with gr.Column():
            content_input = gr.Textbox(label="Paste your Content / Article", placeholder="Paste your blog post, product description, or any text here...", lines=15)
            submit_btn = gr.Button("Analyze SEO", variant="primary")
        
        with gr.Column():
            output_display = gr.Markdown(label="SEO Analysis Report")

    submit_btn.click(fn=analyze_seo, inputs=content_input, outputs=output_display)

if __name__ == "__main__":
    demo.launch()
