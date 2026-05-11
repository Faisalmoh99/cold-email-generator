import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
from chain import chain
from portfolio import portfolio
from utils import clean_text

def create_streamlit_app(llm, portfolio, clean_text):
    st.title("cold mail generatot")
    url_input = st.text_input("Enter a url:", value="https://jobs.nike.com/job/R-31388?from=job%20search%20funnel")
    submit_button = st.button("submet")

    if submit_button:
        try:
            loader = WebBaseLoader([url_input])
            data = clean_text(loader.load().pop().page_content)
            portfolio.load_portfolio()
            jobs = llm.extract_jobs(data)
            for job in jobs:
                skills = job.get('skills', [])
                links = portfolio.query_links(skills)
                email = llm.write_Email(job, links)
                st.code(email, language='markdown')
        except Exception as e:
            st.error(f"An Error Occurred: {e}")


if __name__ == "__main__":
    chain = chain()
    portfolio = portfolio()
    st.set_page_config(layout="wide", page_title="Cold Email Generator", page_icon="robot")
    create_streamlit_app(chain, portfolio, clean_text)