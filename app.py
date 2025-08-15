from dotenv import load_dotenv
import streamlit as st
from streamlit_extras import add_vertical_space as avs
import google.generativeai as genai
import os
import PyPDF2
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel('gemini-2.0-flash-001')

def get_gemini_response(input):
    response = model.generate_content(input)
    return response.text


# The corrected function
def input_pdf_text(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ''
    for page in reader.pages:
        extracted_text = page.extract_text()
        if extracted_text:
            # Clean the text to handle potential encoding errors
            clean_text = extracted_text.encode('utf-8', 'replace').decode('utf-8')
            text += clean_text
    return text


input_prompt="""
As an experienced ATS (Applicant Tracking System), proficient in the technical domain encompassing
Software Engineering, Data Science, Data Analysis, Big Data Engineering, Web Developer, Mobile App
Developer, Devops Engineer, Machine Learning Engineer, cybersecurity Analyst, Cloud Solutions Architect,Database Administrator, Network Engineer, AI Engineer, systems Analyst, Full Stack Developer, UI/Ux Designer, IT Project Manager, and additional specialized areas, your objective is to meticulously assess resumes against provided job descriptions. In a fiercely competitive job market, your expertise is crucial in offering top-notch guidance for resume enhancement. Assign precise matching percentages based on the J0(Job Description) and meticulously identify any missing keywords with utmost accuracy.
resume:{text}
description:{jd}

I want the response in the following structure:
The first line indicates the percentage match with the job description (JD).
The second line presents a list of missing keywords.
The third section provides a profile summary.

Mention the title for all the three sections.
while generating the response put some space to separate all the three sections.
"""

## streamlit UI
st.set_page_config(page_title="Resume ATS Tracker",layout="wide")

avs.add_vertical_space(4)

col1, col2 = st.columns([3,2])
with col1:
    st.title("Careercraft")
    st.header("Navigate the Job Market with Confidence!")
    st.markdown("""<p style='text-align: justify;'>
Introducing Careercraft, an AIs-Optimized Resume Analyzer E your ultimate solution for optimizg job applications and accelerating career growth. Our innovative platform leverages advaiced A1s technology to provide job seekers with valuable insights into their resumes' compatibility with job descriptions. From resume optimization and skill enhancement to career progression guidance,Careercraft empowers users to stand out in today's competitive job market. Streamline your job application process, enhance your skills, and navigate your career path with confidence. Join Careercraft today and unlock new opportunities for professional success!
</p>""", unsafe_allow_html=True)
    

with col2:
    st.image("https://cdn.dribbble.com/userupload/12500996/file/original-b458fe398a6d7f4e9999ce66ec856ff9.gif", use_container_width=True)

avs.add_vertical_space(10)
    
col1, col2 = st.columns([3,2])
with col2:
    st.header("Wide Range of offerings")
    st.write('ATS-Optimized Resume Analysis')
    st.write('Resume Optimization')
    st.write('Skill Enhancement')
    st.write('Career Progression Guidance')
    st.write('Tailored Profile Summaries')
    st.write('Streamlined Application Process')
    st.write('Personalized Recommendations')
    st.write('Efficient Career Navigation')

with col1:
    img1 = Image.open("image2.png")
    st.image(img1, use_container_width=True)


avs.add_vertical_space(10)
            
coll, col2 = st.columns([3, 2])
with col1:
    st.markdown("<h1 style='text-align: center;'>Embark on Your Career Adventure</h1>", unsafe_allow_html=True) 
    jd=st.text_area("Paste the Job Description")
    uploaded_file=st.file_uploader("Upload Your Resume", type="pdf", help="Please uplaod the pdf")

    submit = st.button("Submit")

# --- THIS IS THE CORRECTED BLOCK ---
if submit:
    # Check if both the file is uploaded and the job description is provided
    if uploaded_file is not None and jd:
        # Get text from the uploaded PDF
        text = input_pdf_text(uploaded_file)
        
        # Format the prompt with the actual resume text and job description
        formatted_prompt = input_prompt.format(text=text, jd=jd)
        
        # Send the correctly formatted prompt to the model
        response = get_gemini_response(formatted_prompt)
        
        # Display the response
        st.subheader("Analysis Result:")
        st.write(response)
    else:
        # Show an error if inputs are missing
        st.error("Please upload a resume and paste the job description.")

with col2:
    img2= Image.open("image3.png")
    st.image(img2, use_container_width=True)

avs.add_vertical_space(10)

col1, col2 = st.columns([2, 3])
with col2:
    st.markdown("<h1 style='text-align: center;'>FAQ</h1>", unsafe_allow_html=True)
    st.write("Question: How does CareerCraft analyze resumes and job descriptions?")
    st.write("""Answer: CareerCraft uses advanced algorithms to analyze resumes and job descriptions, identifying key keywords and assessing compatibility between the two.""")
    avs.add_vertical_space(3)
    st.write("Question: Can CareerCraft suggest improvements for my resume?")
    st.write("""Answer: Yes, CareerCraft provides personalized recommendations to optimize your resume
    for specific job openings, including suggestions for missing keywords and alignment with desired job roles.""")
    avs.add_vertical_space(3) 
    st.write("Question: Is CareerCraft suitable for both entry-level and experienced professionals?") 
    st.write("""Answer: Absolutely! CareerCraft caters to job seekers at all career stages, offering  tailored insights and guidance to enhance their resumes and advance their careers.""")

with col1:
    img3 = Image.open("image4.png")
    st.image(img3, use_container_width=True)


