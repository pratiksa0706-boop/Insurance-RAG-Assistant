import os, tempfile
import streamlit as st
from dotenv import load_dotenv
from src.rag_pipeline import extract_pdf_pages, build_index, answer_question

load_dotenv()
st.set_page_config(page_title="InsureQuery", page_icon="📄", layout="wide")
st.markdown("""<style>
.stApp{background:#f4f7fb}.block-container{max-width:1100px;padding-top:2rem}
.hero{background:linear-gradient(120deg,#10233f,#176078);padding:1.5rem 2rem;border-radius:18px;color:white}
.hero h1{color:white}.hero p{color:#dceaf2}
</style><div class="hero"><h1>InsureQuery</h1><p>Ask questions about your insurance policy, with answers grounded in your PDF.</p></div>""", unsafe_allow_html=True)

if "data" not in st.session_state: st.session_state.data=None
if "chat" not in st.session_state: st.session_state.chat=[]

with st.sidebar:
    st.header("Your policy")
    pdf=st.file_uploader("Upload insurance policy PDF", type=["pdf"])
    key=st.text_input("Gemini API key", value=os.getenv("GEMINI_API_KEY",""), type="password",
                      help="Never commit or share your API key.")
    if st.button("Process PDF", type="primary", use_container_width=True):
        if not pdf: st.error("Upload a PDF first.")
        else:
            with st.spinner("Extracting text and building FAISS index..."):
                path=None
                try:
                    with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as f:
                        f.write(pdf.getvalue()); path=f.name
                    pages=extract_pdf_pages(path)
                    if not pages: st.error("No selectable text found. Scanned PDFs need OCR, which this version does not include.")
                    else:
                        st.session_state.data=build_index(pages); st.session_state.chat=[]
                        st.success(f"Processed {len(pages)} text pages.")
                except Exception as e: st.error(f"PDF processing failed: {e}")
                finally:
                    if path and os.path.exists(path): os.remove(path)
    st.divider()
    st.caption("PDF → text extraction → chunking → embeddings → FAISS → retrieval → Gemini")

c1,c2=st.columns([1.6,1])
with c1:
    st.subheader("Ask your policy")
    if st.session_state.data is None:
        st.info("Upload a text-based insurance PDF in the sidebar and click Process PDF.")
    else:
        for m in st.session_state.chat:
            with st.chat_message(m["role"]):
                st.markdown(m["answer"])
                if m.get("sources"):
                    with st.expander("View retrieved document text"):
                        for s in m["sources"]:
                            st.markdown(f"**Page {s['page']} · Similarity {s['score']:.2f}**")
                            st.write(s["text"])
        q=st.chat_input("Ask about coverage, exclusions, waiting periods or claims...")
        if q:
            st.session_state.chat.append({"role":"user","answer":q})
            with st.chat_message("user"): st.markdown(q)
            with st.chat_message("assistant"):
                if not key: answer="Enter your Gemini API key in the sidebar first."; sources=[]
                else:
                    with st.spinner("Searching the policy..."):
                        try: answer,sources=answer_question(st.session_state.data,q,key)
                        except Exception as e: answer=f"Could not generate an answer: {e}"; sources=[]
                st.markdown(answer)
                if sources:
                    with st.expander("View retrieved document text"):
                        for s in sources:
                            st.markdown(f"**Page {s['page']} · Similarity {s['score']:.2f}**")
                            st.write(s["text"])
            st.session_state.chat.append({"role":"assistant","answer":answer,"sources":sources})
with c2:
    st.subheader("How to use")
    st.markdown("1. Upload a policy PDF.\n2. Process the PDF.\n3. Enter your Gemini API key.\n4. Ask at least three questions answered in the policy.\n5. Expand retrieved text to show evidence.\n6. Ask one question absent from the policy.")
    st.warning("Educational prototype only. Verify important decisions against the original policy and insurer.")
