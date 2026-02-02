import streamlit as st
import numpy as np
import plotly.graph_objects as go
import utils
from scipy.integrate import odeint

def sim_competition():
    st.header("1. Interspecific Competition")
    
    with st.expander("📖 Theory: The Battle for Resources", expanded=True):
        st.markdown(r"""
        ### **The Concept**
        Two species want the same food or space.
        *   If Species A is stronger, it might push Species B to extinction (**Competitive Exclusion**).
        *   If they use slightly different resources, they might learn to share (**Coexistence**).
        
        ### **The Math**
        The equations add a "penalty" $\alpha$ representing how much one species bothers the other.
        """)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.subheader("🛠️ Parameters")
        st.markdown("**Species 1**")
        r1 = st.number_input("Growth Rate r1", 0.5)
        K1 = st.number_input("Capacity K1", 100)
        N1_0 = st.number_input("Start N1", 10)
        alpha12 = st.slider("Penalty from Sp2 (alpha12)", 0.0, 2.0, 0.5, help="How much Sp2 hurts Sp1. If > 1, Sp2 hurts Sp1 MORE than Sp1 hurts itself.")
        
        st.markdown("**Species 2**")
        r2 = st.number_input("Growth Rate r2", 0.5)
        K2 = st.number_input("Capacity K2", 100)
        N2_0 = st.number_input("Start N2", 10)
        alpha21 = st.slider("Penalty from Sp1 (alpha21)", 0.0, 2.0, 0.5, help="How much Sp1 hurts Sp2")
        
        t_max_comp = st.slider("Time", 50, 500, 100)

    t = np.linspace(0, t_max_comp, 200)
    
    def comp_deriv(stat, t):
        n1, n2 = stat
        dn1 = r1 * n1 * (1 - (n1 + alpha12 * n2) / K1)
        dn2 = r2 * n2 * (1 - (n2 + alpha21 * n1) / K2)
        return [dn1, dn2]
    
    res = odeint(comp_deriv, [N1_0, N2_0], t)
    final_n1 = res[-1, 0]
    final_n2 = res[-1, 1]
    
    with col2:
        tab1, tab2 = st.tabs(["Time Graph", "Competition Map (Isoclines)"])
        
        with tab1:
            utils.plot_line_chart(t, [res[:, 0], res[:, 1]], ["Species 1", "Species 2"], "Competition Dynamics", "Time", "Population")
            
        with tab2:
            st.info("The crossing point of the lines determines if they coexist or if one wins.")
            fig = go.Figure()
            # Simulation Trajectory
            fig.add_trace(go.Scatter(x=res[:, 0], y=res[:, 1], mode='lines+markers', name='Simulation Path'))
            
            # Isoclines
            x_iso = np.linspace(0, max(K1, K2/alpha21 if alpha21!=0 else K2)*1.2, 50)
            
            # Iso 1
            if alpha12 > 0:
                y_iso1 = (K1 - x_iso) / alpha12
                y_iso1 = [y if y>=0 else None for y in y_iso1]
                fig.add_trace(go.Scatter(x=x_iso, y=y_iso1, mode='lines', name='Sp1 Zero Growth', line=dict(dash='dash', color='blue')))
            else:
                fig.add_vline(x=K1, line_dash="dash", line_color="blue", annotation_text="K1")

            # Iso 2
            y_iso2 = K2 - alpha21 * x_iso
            y_iso2 = [y if y>=0 else None for y in y_iso2]
            fig.add_trace(go.Scatter(x=x_iso, y=y_iso2, mode='lines', name='Sp2 Zero Growth', line=dict(dash='dash', color='red')))
            
            fig.update_layout(title="State Space & Isoclines", xaxis_title="N1 (Species 1)", yaxis_title="N2 (Species 2)")
            st.plotly_chart(fig)
            
        st.markdown("---")
        st.subheader("💡 Analysis")
        
        # Determining outcome mathematically
        # Stable Coexistence: K1 < K2/a21 AND K2 < K1/a12
        # Sp 1 Wins: K1 > K2/a21 AND K2 < K1/a12 (Isocline 1 is above Isocline 2)
        
        threshold1 = K2/alpha21 if alpha21 > 0 else 99999
        threshold2 = K1/alpha12 if alpha12 > 0 else 99999
        
        if K1 < threshold1 and K2 < threshold2:
            st.success("Outcome: **Stable Coexistence!** Both species hurt themselves more than they hurt each other. They split the resources.")
        elif K1 > threshold1 and K2 > threshold2:
            st.warning("Outcome: **Unstable Equilibrium.** Who wins depends on who started with more numbers. One will eventually drive the other out.")
        elif K1 > threshold1 and K2 < threshold2:
            st.write("Outcome: **Species 1 Wins**. It is the stronger competitor.")
        elif K1 < threshold1 and K2 > threshold2:
            st.write("Outcome: **Species 2 Wins**. It is the stronger competitor.")
        
        st.write(f"Final Count: Sp1 ≈ {int(final_n1)}, Sp2 ≈ {int(final_n2)}")


def sim_biodiversity():
    st.header("2. Biodiversity Indices")
    
    with st.expander("📖 Theory: Measuring Nature's Variety", expanded=True):
        st.markdown(r"""
        ### **Concept: Richness vs Evenness**
        *   **Richness**: How *many* different species are there?
        *   **Evenness**: Are they balanced?
        
        **Shannon Index ($H'$)**:
        *   Combines Richness and Evenness.
        *   Higher number = Healthier, more diverse ecosystem.
        """)
        
    st.write("Enter counts for different species (comma separated):")
    st.caption("Try '50, 50, 50' (Even) vs '140, 5, 5' (Dominated). Same total, different diversity behavior.")
    data_str = st.text_input("Species Counts", "10, 20, 5, 2, 50")
    
    try:
        counts = np.array([float(x) for x in data_str.split(',')])
        total = np.sum(counts)
        props = counts / total
        
        # Shannon
        shannon = -np.sum(props * np.log(props))
        
        # Simpson
        simpson = 1 - np.sum(props**2) 
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Species Richness (S)", len(counts), help="Total number of unique species types")
            st.metric("Shannon Index (H')", f"{shannon:.4f}", help="Higher is better diversity")
            st.metric("Simpson's Index (1-D)", f"{simpson:.4f}", help="Probability that two random samples are different species")
        
        with col2:
            fig = go.Figure(data=[go.Pie(labels=[f"Species {i+1}" for i in range(len(counts))], values=counts)])
            fig.update_layout(title="Community Composition")
            st.plotly_chart(fig)
        
        st.markdown("---")
        st.subheader("💡 Interpretation")
        if shannon < 1.5:
            st.warning("Low Diversity (H' < 1.5). This community is dominated by 1 or 2 species.")
        elif shannon > 2.5:
            st.success("High Diversity (H' > 2.5). This community is rich and evenly balanced!")
        else:
            st.info("Moderate Diversity.")
        
    except:
        st.error("Invalid input. Please enter numbers separated by commas.")

def sim_island_bio():
    st.header("3. Island Biogeography")
    
    with st.expander("📖 Theory: Islands as Laboratories", expanded=True):
        st.markdown(r"""
        ### **The Concept**
        The number of species ($S$) on an island is a balance between **Immigration ($I$)** and **Extinction ($E$)**.
        
        *   **Near, Large Islands**: High S (Easy to get to, ample room).
        *   **Far, Small Islands**: Low S (Hard to get to, crowded).
        """)
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🛠️ Island Properties")
        dist = st.slider("Distance from Mainland", 1, 10, 5, help="High Distance = Low Immigration")
        area = st.slider("Island Area/Size", 1, 10, 5, help="Small Area = High Extinction")
        
    with col2:
        total_pool_P = 100
        S = np.linspace(0, total_pool_P, 100)
        
        I_max = 1.0 / dist
        E_slope = 0.01 / area
        
        Immigration = I_max * (1 - S/total_pool_P)
        Extinction = E_slope * S
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=S, y=Immigration, name="Immigration (In)", line=dict(color='green')))
        fig.add_trace(go.Scatter(x=S, y=Extinction, name="Extinction (Out)", line=dict(color='red')))
        
        # Equilibrium
        try:
            Seq = I_max / (E_slope + I_max/total_pool_P)
            fig.add_vline(x=Seq, line_dash="drive", annotation_text=f"S*")
            fig.add_trace(go.Scatter(x=[Seq], y=[E_slope*Seq], mode='markers', name='Equilibrium', marker=dict(size=12, color='black')))
        except:
            pass
            
        fig.update_layout(xaxis_title="Number of Species on Island (S)", yaxis_title="Rate")
        st.plotly_chart(fig)
        
        st.markdown("---")
        st.subheader("💡 Outcome")
        st.write(f"The equilibrium number of species is **{int(Seq)}**.")
        
        if dist > 7 and area < 3:
            st.write("This is a **Remote, Small Island**. Very few species make it here, and they die out easily.")
        elif dist < 3 and area > 7:
            st.write("This is a **Near, Large Island**. It has high biodiversity, almost like the mainland.")

def render():
    st.title("Community Ecology")
    sim = st.selectbox("Choose Simulation", ["Interspecific Competition", "Biodiversity Calculator", "Island Biogeography"])
    
    if sim == "Interspecific Competition":
        sim_competition()
    elif sim == "Biodiversity Calculator":
        sim_biodiversity()
    elif sim == "Island Biogeography":
        sim_island_bio()
