import streamlit as st
from analyzer import analyze, to_markdown

st.set_page_config(page_title="Skill Gap Analyzer", page_icon="🎯", layout="wide")
st.title("🎯 Skill Gap Analyzer")
st.caption("Compare your resume with a job description and get a learning roadmap.")


def read_upload(f):
    if f is None:
        return ""
    if f.name.lower().endswith(".pdf"):
        from pypdf import PdfReader
        return "\n".join(p.extract_text() or "" for p in PdfReader(f).pages)
    return f.read().decode("utf-8", errors="ignore")


c1, c2 = st.columns(2)
with c1:
    st.subheader("Your resume")
    up = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
    resume = st.text_area("...or paste text", height=250)
with c2:
    st.subheader("Job description")
    jd = st.text_area("Paste the job post", height=340)

if st.button("Analyze", type="primary"):
    resume_text = read_upload(up) or resume
    if not resume_text.strip() or not jd.strip():
        st.warning("Please provide both your resume and the job description.")
        st.stop()
    r = analyze(resume_text, jd)
    st.metric("Match score", f"{r['score']}%")
    st.progress(r["score"] / 100)

    a, b = st.columns(2)
    with a:
        st.subheader("✅ Matched")
        for (cat, s), _ in r["matched"]:
            st.write(f"**{s}** · {cat}")
        if not r["matched"]:
            st.write("No overlap found.")
    with b:
        st.subheader("❌ Missing")
        for x in r["roadmap"]:
            st.write(f"**{x['skill']}** · {x['category']} · {x['priority']} priority")
        if not r["roadmap"]:
            st.write("No gaps found 🎉")

    if r["roadmap"]:
        st.subheader("📚 Learning roadmap")
        for x in r["roadmap"]:
            with st.expander(f"{x['skill']} ({x['priority']})"):
                st.write(f"**Learn:** {x['learn']}")
                st.write(f"**Practice project:** {x['project']}")
    if r["extra"]:
        st.subheader("➕ Extra skills you have")
        st.write(", ".join(s for _, s in r["extra"]))
    st.download_button("Download report (.md)", to_markdown(r), "skill_gap_report.md")
