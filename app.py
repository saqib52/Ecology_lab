import streamlit as st

# Configure page settings
st.set_page_config(
    page_title="EcoSim: Interactive Ecology",
    page_icon="🌿",
    layout="wide",
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
        font-weight: bold;
    }
    .sub-text {
        text-align: center;
        color: #555;
        font-size: 1.2rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("🌿 EcoSim Navigation")
category = st.sidebar.radio(
    "Select Ecology Unit:",
    ["Home", "1. Population Ecology", "2. Community Ecology", "3. Ecosystem Ecology", "4. Applied & Behavioral", "5. Field Methods & Measurements"]
)

# Import Modules Lazy Loading
if category == "Home":
    st.markdown('<div class="main-header">Welcome to EcoSim 🌿</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-text">Interactive Ecology for Students & Researchers</div>', unsafe_allow_html=True)
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        st.info("### 🎓 For Students")
        st.write("""
        **Learn by Doing!**
        *   Don't just read about Ecology—**simulate it**.
        *   Open the **"📖 Theory"** tabs in each section to learn the concepts.
        *   Slide the sliders to see what happens if a predator gets too efficient or a forest gets too small.
        """)
    with col2:
        st.success("### 🔬 Modules Available")
        st.write("""
        1.  **Population**: Growth, Cycles, Demography.
        2.  **Community**: Competition, Diversity, Islands.
        3.  **Ecosystem**: Energy, Cycles, Stability.
        4.  **Applied**: Strategies, Disease.
        5.  **Methods**: Sampling, Field density estimates.
        """)
        
    st.write("👈 **Select a module from the sidebar to start your experiment!**")

elif category == "1. Population Ecology":
    from modules import population
    population.render()

elif category == "2. Community Ecology":
    from modules import community
    community.render()

elif category == "3. Ecosystem Ecology":
    from modules import ecosystem
    ecosystem.render()

elif category == "4. Applied & Behavioral":
    from modules import applied
    applied.render()

elif category == "5. Field Methods & Measurements":
    from modules import measurements
    measurements.render()
