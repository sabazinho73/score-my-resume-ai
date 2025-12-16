import gradio as gr
import read_pdf
from llm_response import get_llm_response


def result(resume):
    # show loading state
    yield "Analyzing your resume... Please wait."

    # get resume text
    resume_text = read_pdf.get_pdf_text(resume)

    # call LLM with resume text
    llm_response_text = get_llm_response(resume_text)

    if not llm_response_text:
        llm_response_text = "No response received from the AI."

    yield llm_response_text


with gr.Blocks() as demo:
    gr.Markdown("<br>")
    gr.Markdown("# <center>AI Resume Reviewer</center>")
    gr.Markdown("<br>")

    file_input = gr.File(label="Upload a PDF", file_types=[".pdf"])
    output = gr.Markdown()

    file_input.change(fn=result, inputs=file_input, outputs=output)

demo.launch()
