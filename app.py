from google import genai
from google.genai import types
import gradio as gr
import os
GEMINI_API_KEY=os.getenv('GEMINI_API_KEY')
client = genai.Client(api_key=GEMINI_API_KEY)
PERSONALITY_PROMPTS = {
    "friendly": "Act as a friendly study partner. Explain concepts simply, use relatable examples, encourage me, and make learning enjoyable.",

    "academic": "Act as a university professor. Provide structured, in-depth, accurate explanations with proper terminology, examples, and academic rigor."
}
def study_assisent(user_prompt, personality):

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=PERSONALITY_PROMPTS[personality],
            temperature = 1.5,
            max_output_tokens = 1024
        )
    )

    return response.text
demo = gr.Interface(
    fn=study_assisent,
    inputs=[
        gr.Textbox(
            lines=4,
            placeholder="Ask a question",
            label="Question"
        ),
        gr.Radio(
            choices=list(PERSONALITY_PROMPTS.keys()),
            value="friendly",
            label="Personalities"
        )
    ],
    outputs=gr.Textbox(
        lines=10,
        label="Answer"
    ),
    title="Study Assistant",
    description="Ask a question and you can clarify your doubts"
)

demo.launch(server_name = '0.0.0.0',server_port=int(os.environ.get("PORT",7860)))
