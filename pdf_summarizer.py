from dotenv import load_dotenv
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from pypdf import PdfReader
import sys

# Load environment variables from .env.local (or .env as fallback)
load_dotenv('.env.local')

llm = ChatOpenAI(model='gpt-3.5-turbo', temperature=0.2)

prompt = PromptTemplate(
    input_variables=['text'],
    template='Summarize the key points from this document in a 3-5 bullet points:\n\n{text}'
)

chain = LLMChain(llm=llm, prompt=prompt)

def summarize_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    text = ''
    for page in reader.pages:
        text += page.extract_text() + '\n'
    summary = chain.run(text=text)
    return summary

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python pdf_summarizer.py <pdf_file>")
        sys.exit(1)
    pdf_path = sys.argv[1]
    print(summarize_pdf(pdf_path))
