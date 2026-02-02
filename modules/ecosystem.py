import streamlit as st
import numpy as np
import plotly.graph_objects as go
import utils

def sim_pyramids():
    st.header("1. Ecological Pyramids & Energy Flow")
    
    with st.expander("📖 Theory: The 10% Law", expanded=True):
        st.markdown(r"""
        ### **Where does the energy go?**
        Only ~10% is passed to the next level.
        $$ E_{n+1} = E_n \times \text{Efficiency} $$
        """)
    
    producers = st.number_input("Primary Producer Energy (Joules)", value=10000.0)
    efficiency = st.slider("Trophic Efficiency (%)", 1.0, 20.0, 10.0) / 100.0
    
    levels = 4
    energy = [producers * (efficiency**i) for i in range(levels)]
    names = ["Producers (Plants)", "Primary Cons. (Herbivores)", "Secondary Cons. (Carnivores)", "Tertiary Cons. (Top Predators)"]
    
    fig = go.Figure(go.Funnel(
        y = names,
        x = energy,
        textinfo = "value+percent initial"
    ))
    fig.update_layout(title="Energy Pyramid")
    st.plotly_chart(fig)
    
    st.markdown("---")
    st.subheader("💡 Analysis")
    st.info(f"Starting with {producers} J of plant energy, only **{energy[-1]:.2f} J** reaches the Top Predators.")
    if efficiency < 0.05:
        st.write("With such low efficiency, the food chain basically collapses after 3 levels. Top predators would starve.")

def sim_nutrient_cycle():
    st.header("2. Nutrient Cycling (Carbon Cycle)")
    
    with st.expander("📖 Theory: Atoms never die", expanded=True):
        st.markdown(r"""
        ### **The Great Recycle**
        Carbon cycles between Atmosphere, Bio (Living), and Soil.
        """)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.subheader("Stocks (Size)")
        atm = st.number_input("Atmosphere Carbon", 750)
        bio = st.number_input("Biomass (Plants/Animals)", 600)
        soil = st.number_input("Soil Carbon", 1500)
        
        st.subheader("Flows (Rates)")
        photo_rate = st.slider("Photosynthesis Rate", 0.0, 0.1, 0.05)
        resp_rate = st.slider("Respiration Rate", 0.0, 0.1, 0.03)
        decomp_rate = st.slider("Decomposition Rate", 0.0, 0.1, 0.02)
        burn_rate = st.slider("Combustion/Fire", 0.0, 0.1, 0.00)
    
    steps = 100
    store_atm, store_bio, store_soil = [atm], [bio], [soil]
    
    for _ in range(steps):
        # Fluxes
        f_photo = atm * photo_rate
        f_resp = bio * resp_rate
        f_litter = bio * 0.02 # death
        f_decomp = soil * decomp_rate
        f_burn = bio * burn_rate
        
        atm_next = atm - f_photo + f_resp + f_decomp + f_burn
        bio_next = bio + f_photo - f_resp - f_litter - f_burn
        soil_next = soil + f_litter - f_decomp
        
        # update
        atm, bio, soil = atm_next, bio_next, soil_next
        store_atm.append(atm)
        store_bio.append(bio)
        store_soil.append(soil)
        
    with col2:
        utils.plot_line_chart(list(range(steps+1)), [store_atm, store_bio, store_soil], 
                              ["Atmosphere", "Biomass", "Soil"], "Carbon Stocks Simulation", "Year", "Carbon Units")
        
        st.markdown("---")
        delta_atm = store_atm[-1] - store_atm[0]
        if delta_atm > 50:
            st.warning(f"**Atmospheric Carbon Increasing!** (+{int(delta_atm)} units). This simulates Global Warming.")
        elif delta_atm < -50:
            st.success(f"**Atmospheric Carbon Decreasing.** Plants/Soil are sequestering Carbon.")
        else:
            st.info("System is relatively balanced.")

def sim_stability():
    st.header("3. Ecosystem Stability (Hysteresis)")
    
    with st.expander("📖 Theory: Tipping Points", expanded=True):
        st.markdown(r"""
        ### **Hysteresis**
        Changing state is easy; changing back is hard.
        """)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        c = st.slider("Recycle Rate (r)", 0.5, 3.0, 1.0, help="High r = Hard to fix.")
    
    P_in = np.linspace(0, 5, 100)
    
    fig = go.Figure()
    
    states_fwd = []
    curr = 0.1
    for p in P_in:
        for _ in range(20):
            curr = p + c * (curr**2)/(1 + curr**2)
        states_fwd.append(curr)
        
    states_bwd = []
    curr = 5.0
    for p in reversed(P_in):
        for _ in range(20):
            curr = p + c * (curr**2)/(1 + curr**2)
        states_bwd.append(curr)
    
    with col2:
        fig.add_trace(go.Scatter(x=P_in, y=states_fwd, name="Polluting", line=dict(color='blue')))
        fig.add_trace(go.Scatter(x=list(reversed(P_in)), y=states_bwd, name="Cleaning", line=dict(dash='dash', color='red')))
        
        fig.update_layout(title="Hysteresis: Why recovery is hard", xaxis_title="Pollution Input", yaxis_title="Murkiness")
        st.plotly_chart(fig)
        
        st.markdown("---")
        st.subheader("💡 Interpretation")
        if c > 2.0:
            st.error("With high internal recycling (r>2), the **Tipping Point** gap is huge. You have to clean the lake almost to zero pollution before it recovers.")
        else:
            st.write("With lower recycling, the system is more reversible. Cleaning it up works faster.")

def render():
    st.title("Ecosystem Ecology")
    sim = st.selectbox("Choose Simulation", ["Pyramids", "Nutrient Cycles", "Alternative Stable States"])
    
    if sim == "Pyramids":
        sim_pyramids()
    elif sim == "Nutrient Cycles":
        sim_nutrient_cycle()
    elif sim == "Alternative Stable States":
        sim_stability()
