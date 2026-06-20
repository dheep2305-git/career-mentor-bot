import streamlit as st
import pdfplumber

st.title("AI Career Mentor 🚀")

# ---------------- USER INPUT ----------------
name = st.text_input("Enter your name")

role = st.selectbox(
    "Choose your target career",
    [
        "Data Scientist",
        "AI Engineer",
        "Data Analyst",
        "Software Engineer",
        "Cyber Security Analyst",
        "Ethical Hacker",
        "Full Stack Developer",
        "DevOps Engineer"
    ]
)

# ---------------- SKILLS MAP ----------------
skills_map = {
    "Data Scientist": ["Python", "SQL", "Machine Learning", "Statistics", "Pandas"],
    "AI Engineer": ["Python", "Deep Learning", "NLP", "Computer Vision"],
    "Data Analyst": ["Excel", "SQL", "Power BI", "Python"],
    "Software Engineer": ["DSA", "Python", "System Design"],
    "Cyber Security Analyst": ["Networking", "Linux", "Security Basics"],
    "Ethical Hacker": ["Networking", "Linux", "Penetration Testing"],
    "Full Stack Developer": ["HTML", "CSS", "JavaScript", "React"],
    "DevOps Engineer": ["Linux", "Docker", "AWS"]
}

# ---------------- LEARNING PLATFORMS ----------------
platforms_map = {
    "Python": {
        "HackerRank": "https://www.hackerrank.com/domains/python",
        "W3Schools": "https://www.w3schools.com/python/",
        "GeeksforGeeks": "https://www.geeksforgeeks.org/python-programming-language/"
    },
    "SQL": {
        "W3Schools": "https://www.w3schools.com/sql/",
        "HackerRank": "https://www.hackerrank.com/domains/sql",
        "Mode SQL Tutorial": "https://mode.com/sql-tutorial/"
    },
    "Machine Learning": {
        "Kaggle Learn": "https://www.kaggle.com/learn",
        "Coursera ML": "https://www.coursera.org/learn/machine-learning",
        "Google ML Crash Course": "https://developers.google.com/machine-learning/crash-course"
    },
    "Deep Learning": {
        "DeepLearning.AI": "https://www.deeplearning.ai/",
        "fast.ai": "https://www.fast.ai/",
        "Coursera Deep Learning": "https://www.coursera.org/specializations/deep-learning"
    },
    "NLP": {
        "Hugging Face Course": "https://huggingface.co/learn",
        "Kaggle NLP": "https://www.kaggle.com/learn/natural-language-processing"
    },
    "Excel": {
        "Microsoft Learn": "https://learn.microsoft.com/en-us/training/",
        "Excel Easy": "https://www.excel-easy.com/",
        "YouTube Excel": "https://www.youtube.com/results?search_query=excel+tutorial"
    },
    "Power BI": {
        "Microsoft Learn": "https://learn.microsoft.com/en-us/power-bi/",
        "YouTube Power BI": "https://www.youtube.com/results?search_query=power+bi+tutorial"
    },
    "Statistics": {
        "Khan Academy": "https://www.khanacademy.org/math/statistics-probability"
    },
    "DSA": {
        "GeeksforGeeks": "https://www.geeksforgeeks.org/data-structures/",
        "LeetCode": "https://leetcode.com/"
    },
    "Networking": {
        "Cisco NetAcad": "https://www.netacad.com/",
        "Cloudflare Learning": "https://www.cloudflare.com/learning/"
    },
    "Linux": {
        "Linux Journey": "https://linuxjourney.com/",
        "Ubuntu Tutorials": "https://ubuntu.com/tutorials"
    },
    "Security Basics": {
        "OWASP": "https://owasp.org/",
        "Cybrary": "https://www.cybrary.it/"
    },
    "Penetration Testing": {
        "TryHackMe": "https://tryhackme.com/",
        "Hack The Box": "https://www.hackthebox.com/"
    },
    "HTML": {
        "MDN HTML": "https://developer.mozilla.org/en-US/docs/Web/HTML",
        "W3Schools": "https://www.w3schools.com/html/"
    },
    "CSS": {
        "MDN CSS": "https://developer.mozilla.org/en-US/docs/Web/CSS",
        "W3Schools": "https://www.w3schools.com/css/"
    },
    "JavaScript": {
        "JavaScript Info": "https://javascript.info/",
        "MDN JS": "https://developer.mozilla.org/en-US/docs/Web/JavaScript"
    },
    "React": {
        "React Docs": "https://react.dev/",
        "FreeCodeCamp": "https://www.freecodecamp.org/news/learn-react-by-building-a-simple-app/"
    },
    "Docker": {
        "Docker Docs": "https://docs.docker.com/",
        "Play With Docker": "https://labs.play-with-docker.com/"
    },
    "AWS": {
        "AWS Training": "https://aws.amazon.com/training/",
        "AWS Skill Builder": "https://skillbuilder.aws/"
    }
}

# ---------------- RESUME UPLOAD ----------------
uploaded_file = st.file_uploader("Upload Resume PDF", type="pdf")

resume_text = ""

if uploaded_file is not None:
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                resume_text += text

    st.success("Resume uploaded successfully!")

    st.write("### 📄 Resume Preview")
    st.write(resume_text)

    # ---------------- ANALYSIS ----------------
    if st.button("Evaluate Resume"):

        required_skills = skills_map[role]

        found_skills = []
        for skill in required_skills:
            if skill.lower() in resume_text.lower():
                found_skills.append(skill)

        missing_skills = list(set(required_skills) - set(found_skills))

        score = int((len(found_skills) / len(required_skills)) * 100)

        # ---------------- GREETING ----------------
        if name:
            st.write(f"### 👋 Hello {name}, here is your report")

        # ---------------- SCORE ----------------
        st.subheader("📊 ATS Resume Score")
        st.metric("Score", f"{score}/100")

        # ---------------- SKILLS ----------------
        st.write("### ✔ Found Skills")
        st.write(found_skills)

        st.write("### ❌ Missing Skills")
        st.write(missing_skills)

        # ---------------- LEARNING SECTION ----------------
        st.subheader("🌐 Learn Missing Skills")

        for skill in missing_skills:
            st.write(f"## 🔹 {skill}")

            if skill in platforms_map:
                for site, link in platforms_map[skill].items():
                    st.markdown(f"👉 [{site}]({link})")
            else:
                st.markdown("👉 https://www.google.com")