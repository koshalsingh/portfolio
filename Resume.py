import streamlit as st
from PIL import Image

# Page Configuration
st.set_page_config(page_title="Koshal Kumar - Data Scientist", page_icon="🧑‍💻", layout="wide")

# Header Section
st.title("Koshal Kumar")
st.subheader("Data Scientist @ Kraft Heinz | GenAI, Forecasting & Price Optimization")

col1, col2 = st.columns([2, 1])
with col1:
    st.write("📍 Ahmedabad, India")
    st.write("📧 koshalini0921@gmail.com")
    st.write("📞 +91 8210004520")
    st.write("[LinkedIn](https://www.linkedin.com/in/koshalsingh/) | [GitHub](https://github.com/koshalsingh)")

with col2:
    profile_img = Image.open("assets/profile-pic.jpeg")
    st.image(profile_img, width=150)

st.markdown("---")

# Summary Section
st.header("Summary")
st.write(
    "Data Scientist with ~5 years of experience in GenAI, automation, data modelling, Machine Learning, and Deep Learning."
    " Skilled in delivering repeatable decision engines using Python, Data Structures, Inferential Statistics, and various data science packages."
    " Worked on projects across Insurance, CPG, and Retail across automation, demand forecasting, price optimization, and ML model package development."
)

st.markdown("---")

# Experience Section
st.header("Professional Experience")
st.subheader("Data Scientist @ Kraft Heinz India GCC")
st.write("📆 May 2025 – Present | Ahmedabad, India")

with st.expander("Global Demand Forecasting (Snowflake, Nixtla, Azure Databricks/ML, o9, GenAI)"):
    st.write("• Developed a repeatable forecasting and decision-support product for 200+ CPCs across 3 regions, managing the full lifecycle end-to-end.")
    st.write("• Engineered Snowflake pipelines connected to downstream APIs to automate supply chain decisions, unlocking $38.5M in working capital.")
    st.write("• Built and deployed ML models (AutoARIMA, LightGBM, XGBoost via Nixtla) with automated model tournamenting, improving forecast accuracy (WMAPE) by 15–20% and reducing bias by 8%.")
    st.write("• Productionized batch pipelines on Azure Databricks/ML with automated scheduling, versioning, and continuous monitoring.")
    st.write("• Integrated model outputs into o9 dashboards with GenAI driver explanation and variance summarization, saving 30 hours/week of manual planner analysis.")
    st.write("• Established human-in-the-loop feedback loops with Demand Planners to drive adoption and continuously improve model exceptions.")

st.subheader("Data Scientist @ Tiger Analytics")
st.write("📆 July 2024 – May 2025")

with st.expander("Price Optimization & Algorithm Development (Python, PySpark, ML, Optimization)"):
    st.write("• Implemented a retail price optimization project maximizing profit and sales across competition, customer behavior, and market trends.")
    st.write("• Developed an algorithm leveraging price elasticity of demand for revenue forecasting.")
    st.write("• Deployed loss minimization and optimization techniques, resolving infeasible solutions and constrained pricing outcomes.")
    st.write("• Built a granular store- and item-level pricing engine optimizing net sales and net margin.")
    st.write("• Created an executive simulation tool to evaluate pricing impact on KPIs, enhancing model efficiency by 8x–10x.")

st.subheader("Senior Analyst @ Tiger Analytics")
st.write("📆 March 2022 – June 2024")

with st.expander("Dashboard Data & ETL Pipelines (Databricks, PySpark, SQL)"):
    st.write("• Developed data cleaning pipelines for multiple retailers' datasets using Databricks, ensuring consistency and accuracy.")
    st.write("• Implemented quality control measures at each stage of the pipeline to validate data integrity and completeness.")
    st.write("• Standardized disparate retailer formats by mapping to a common column (EAN) and orchestrated transfer to SQL Pipelines.")

st.subheader("Associate Data Scientist @ Alunoz Technologies")
st.write("📆 Nov 2021 – Feb 2022")
st.write("• Developed a facial recognition system using FaceNet within OpenCV and DeepFace, achieving 93% accuracy.")

st.markdown("---")

# Education Section
st.header("Education")
st.write("**Master in Data Science & Big Data** - Central University of Rajasthan (2019–2021)")
st.write("**Bachelor of Science in Information Technology** - Magadh University (2016–2019)")

st.markdown("---")

# Skills Section
st.header("Key Skills")
st.write("Python | SQL | Snowflake | Azure | Databricks | PySpark | Docker | MLflow")
st.write("Time-Series Forecasting (Nixtla, AutoARIMA, LightGBM, XGBoost) | Regression | Classification | Deep Learning | NLP | Statistics")
st.write("GenAI | LLM | RAG | Agentic AI | LangChain | FastAPI | Streamlit | Flask | Django | Pricing & Forecasting")

st.markdown("---")

# Projects Section
st.header("Key Data Science Projects")
with st.expander("Global Demand Forecasting & GenAI Decision Engine (Snowflake, Nixtla, Azure ML, o9, GenAI)"):
    st.write("• Delivered repeatable forecasting across 200+ CPCs and 3 regions, unlocking $38.5M in working capital.")
    st.write("• Improved WMAPE by 15–20%, reduced bias by 8%, and saved 30 hours/week for Demand Planners.")

with st.expander("Intelligent Document Retrieval & RAG Pipeline (Python, LangChain, FAISS, Hugging Face, NLP)"):
    st.write("• Developed a Retrieval-Augmented Generation (RAG) pipeline to enhance LLMs with real-time document retrieval.")
    st.write("• Built a vector search system using FAISS and Hugging Face Embeddings for semantic search.")
    st.write("• Integrated Ollama LLM for AI-driven insights, improving response accuracy and reducing hallucinations.")

with st.expander("Duplicate Question Detection - Quora (Python, NLP)"):
    st.write("• Built a model to identify duplicate questions on Quora, improving answer efficiency.")
    st.write("• Used TF-IDF, Word2Vec, Cosine similarity, and Jaccard similarity for feature engineering.")
    st.write("• Achieved 98% accuracy, reducing redundancy in Quora’s question database.")

st.markdown("---")

# Certifications Section
st.header("Certifications")
st.write("• **Insurance Domain Certification** - Tiger Analytics (Oct 2023)")
st.write("• **CPG Domain Certification** - Tiger Analytics (Jan 2023)")
st.write("• **Applied NLP** - NPTEL (Dec 2020)")
st.write("• **Deep Learning** - NPTEL (2020)")
st.write("• **Neural Networks and Deep Learning** - DeepLearning.AI / Coursera (Mar 2020)")
st.write("• **Improving Deep Neural Networks: Hyperparameter Tuning, Regularization & Optimization** - DeepLearning.AI / Coursera (May 2020)")
st.write("• **Convolutional Neural Networks in TensorFlow** - DeepLearning.AI / Coursera (May 2020)")
st.write("• **Introduction to TensorFlow for AI, ML & Deep Learning** - DeepLearning.AI / Coursera (Mar 2020)")
st.write("• **Natural Language Processing in TensorFlow** - DeepLearning.AI / Coursera (Jun 2020)")
st.write("• **Applied Machine Learning in Python** - University of Michigan / Coursera (Mar 2020)")
st.write("• **Introduction to Data Science in Python** - University of Michigan / Coursera (Mar 2020)")
st.write("• **Machine Learning with Python: Build Real-World ML Models** - IBM / Coursera (Feb 2020)")
st.write("• **Data Visualization with Python: Hands-On Projects** - IBM / Coursera (Feb 2020)")
st.write("• **Data Structure Certification** - CDAC (Sep 2017)")

st.markdown("---")
