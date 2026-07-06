import streamlit as st
from groq import Groq

# Set up page configuration with a custom title and wide layout
st.set_page_config(page_title="CraftBot | AI Blog Writer", page_icon="✍️", layout="wide")

# --- INJECT ADVANCED UI DESIGN (CSS) ---
st.markdown("""
    <style>
        /* Main application background and typography */
        .stApp {
            background-color: #0f111a;
            color: #f0f2f6;
        }
        
        /* Premium custom styling for the primary action button */
        div.stButton > button:first-child {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 16px;
            letter-spacing: 0.5px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(118, 75, 162, 0.3);
        }
        
        div.stButton > button:first-child:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(118, 75, 162, 0.5);
            background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
            color: white;
        }

        /* Subtle borders around input text areas */
        .stTextArea textarea {
            border: 1px solid #2e3440 !important;
        }
        
        /* Highlight container cards */
        div[data-testid="stExpander"] {
            border: 1px solid #232733;
            background-color: #161925;
            border-radius: 8px;
        }
    </style>
""", unsafe_allow_html=True)

# --- SIDEBAR: SETTINGS ---
with st.sidebar:
    st.markdown("### ⚙️ Engine Configuration")
    st.caption("Fine-tune your writing parameters below.")
    st.markdown("---")
    
    groq_api_key = st.text_input("Groq API Key", type="password", help="Securely input your API key.")
    
    model_options = ["llama-3.3-70b-versatile", "llama3-8b-8192"]
    selected_model = st.selectbox("LLM Model Architecture", options=model_options, index=0)
    
    st.markdown("---")
    st.markdown("### 🎯 Content Dial")
    
    audience_options = ["General", "Tech Enthusiasts", "Professionals", "Students", "Beginners"]
    target_audience = st.selectbox("Target Audience Focus", options=audience_options, index=0)
    
    word_count = st.slider("Target Length (Words)", min_value=300, max_value=1500, value=800, step=100)
    creativity = st.slider("Creativity (Temperature)", min_value=0.0, max_value=1.0, value=0.7, step=0.05)

# --- MAIN HERO HEADER ---
# Using a clean split layout to display a beautiful introduction hero banner
hero_col1, hero_col2 = st.columns([2, 1])

with hero_col1:
    st.title("🚀 CraftBot AI")
    st.subheader("Transform brief ideas into high-ranking, production-ready SEO blog content items instantly.")
    st.markdown("Powered by ultra-fast inference clusters for instant draft generation.")

with hero_col2:
    # Interactive metric widgets showing off engine telemetry features
    metric_col1, metric_col2 = st.columns(2)
    with metric_col1:
        st.metric(label="Active Pipeline", value=selected_model.split("-")[0].upper(), delta="Active")
    with metric_col2:
        st.metric(label="Target Engine Headroom", value=f"~{word_count} wrds")

st.markdown("---")

# --- WRITING STUDIO CONTROLS ---
st.markdown("### 📝 Interactive Writing Studio")

# Placing inputs inside organized tabs prevents page layout clutter
input_tab, workflow_tab = st.tabs(["✨ Configuration Input", "📊 Content Strategy Guidelines"])

with input_tab:
    col1, col2 = st.columns([2, 1])
    with col1:
        blog_topic = st.text_area(
            "Core Topic Narrative & Context Prompt", 
            placeholder="Describe your vision (e.g., The core shifts in modern web engineering frameworks using Streamlit ecosystem, noting rapid UI creation features...)",
            height=140
        )
    with col2:
        keywords = st.text_input(
            "Target SEO Keywords", 
            placeholder="Streamlit, AI APIs, Rapid Prototyping"
        )
        blog_tone = st.selectbox(
            "Brand Voice Tone", 
            options=["Informative", "Professional", "Conversational", "Witty", "Inspirational"],
            index=0
        )

with workflow_tab:
    st.markdown("""
    When creating blogs via this pipeline, ensure your inputs follow these optimal formats for best performance:
    * **Specific Anchors:** Provide 2-3 target concepts instead of generic industry topics.
    * **Keywords:** Keep comma-separated key phrases under 5 distinct tokens.
    * **Creative Settings:** Choose higher temperatures (0.8+) for inspirational essays, lower (0.3) for documentation.
    """)

# --- GENERATION PIPELINE EXECUTIVE EXECUTION ---
st.markdown("<br>", unsafe_allow_html=True) # Adds elegant structural breathing space
if st.button("🚀 Execute Content Generation Pipeline", use_container_width=True):
    if not groq_api_key:
        st.error("Authentication Missing: Please insert a valid Groq Engine API key inside the settings panel configuration block.")
    elif not blog_topic.strip():
        st.warning("Prompt Input Required: Please populate the narrative input space to pass context variables down to the LLM instance.")
    else:
        # Utilizing status block contexts for smooth step tracking UI indicators
        with st.status("Initializing AI Generation Engine Framework...", expanded=True) as status:
            try:
                st.write("🔧 Instantiating secure Groq API execution client hook...")
                client = Groq(api_key=groq_api_key)
                
                system_prompt = (
                    "You are an expert SEO blog writer. Your job is to write a comprehensive, engaging, "
                    "and well-structured blog post based on the user's prompt. Use clean Markdown styling "
                    "with clear headings (H2, H3), bullet points, and bold text for readability."
                )
                
                user_prompt = f"""
                Write a blog post based on the following details:
                - **Topic/Description**: {blog_topic}
                - **Target Audience**: {target_audience}
                - **Keywords to Include**: {keywords if keywords else 'None specified'}
                - **Tone**: {blog_tone}
                - **Target Length**: Around {word_count} words
                
                Ensure the blog has a catchy title, an engaging introduction, structured body paragraphs with clear headings, and a concluding section with a Call to Action (CTA).
                """
                
                st.write("🧠 Querying target model token space weights...")
                chat_completion = client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    model=selected_model,
                    temperature=creativity,
                    max_tokens=max(2048, word_count * 2)
                )
                
                st.write("🎉 Parsing text payload metadata...")
                blog_result = chat_completion.choices[0].message.content
                status.update(label="Draft Generation Engine Succeeded!", state="complete", expanded=False)
                
                # --- RENDER RESULTS WORKSPACE DISPLAY ---
                st.markdown("### 🏆 Generated Copy Workspace Output")
                
                # Using an expandable containment area keeps long blog files compact to manage easily
                with st.expander("📄 View Generated Article Markdown Shell Document", expanded=True):
                    st.markdown(blog_result)
                
                st.markdown("---")
                st.download_button(
                    label="📥 Export Draft Document Bundle (.md)",
                    data=blog_result,
                    file_name="generated_blog.md",
                    mime="text/markdown",
                    use_container_width=True
                )
                
            except Exception as e:
                status.update(label="Pipeline Execution Errored out", state="error")
                st.error(f"Critical execution block runtime exception captured: {str(e)}")

                # --- FOOTER SECTION ---
st.markdown("---") 

st.markdown("""
    <style>
        .custom-footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: #0f111a; 
            color: #64748b;            
            text-align: center;
            padding: 10px 0;
            font-size: 14px;
            font-family: sans-serif;
            border-top: 1px solid #1e293b;
            z-index: 999;
        }
        
        .main .block-container {
            padding-bottom: 60px !important;
        }
    </style>
    
    <div class="custom-footer">
        <p>© 2026 CraftBot AI. All rights reserved. A project with using Streamlit.</p>
    </div>
""", unsafe_allow_html=True)