import streamlit as st
from dotenv import load_dotenv

import llm
import matcher

load_dotenv()
st.title("AI Resume–Job Match Analyzer")
file = st.file_uploader("Resume (PDF)", type="pdf")
job = st.text_area("Job description", height=200)

if file and job.strip():
    resume = matcher.read_pdf(file)
    if not resume.strip():
        st.error("No text found. Scanned PDFs are not supported.")
        st.stop()
    st.metric("Similarity score", f"{matcher.match_score(resume, job)}/100")
    st.caption("A rough guide, not a hiring decision.")
    have, need = matcher.find_skills(resume), matcher.find_skills(job)
    st.write("**Matched skills:**", ", ".join(sorted(have & need)) or "none found")
    st.write("**Missing skills:**", ", ".join(sorted(need - have)) or "none found")

    question = st.text_input("Ask about the resume")
    if question:
        sources = matcher.retrieve(matcher.build_index(resume), question, k=20)
        try:
            st.write(llm.answer(question, sources))
        except KeyError as e:
            st.warning(f"Add {e} to your .env file to enable answers.")
        except Exception as e:
            st.error(f"LLM request failed: {e}")
        with st.expander("Resume lines used"):
            for i, s in enumerate(sources, 1):
                st.write(f"[{i}] {s}")
