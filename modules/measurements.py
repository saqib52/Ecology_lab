import streamlit as st
import numpy as np
import plotly.graph_objects as go
import utils
import random

def sim_mark_recapture():
    st.header("1. Estimating Population Size (Mark-Recapture)")
    st.info("Field Method: How do we count fish in a lake or birds in a forest without seeing them all?")
    
    with st.expander("📖 Theory: Lincoln-Petersen Index", expanded=True):
        st.markdown(r"""
        ### **The Math**
        We use the **Lincoln-Petersen Index**:
        $$ N = \frac{M \times C}{R} $$
        
        *   **$N$**: Estimated Total Population (The Unknown).
        *   **$M$**: Number of animals captured and **Marked** in the first visit.
        *   **$C$**: Total number of animals **Captured** in the second visit.
        *   **$R$**: Number of animals in the second visit that had **Recapture** marks.
        
        **Assumptions**:
        1.  Population is closed (no births/deaths/migration between visits).
        2.  Marks don't fall off.
        3.  Marked animals are just as likely to be caught as unmarked ones (no trap shyness).
        """)
        
    col1, col2 = st.columns([1, 2])
    with col1:
        st.subheader("🔒 Secret Reality")
        true_N = st.slider("True Population Size (Hidden)", 50, 500, 200, help="This is the real number you are trying to guess!")
        
        st.subheader("🕵️ Field Work")
        M = st.slider("Step 1: Animals Caught & Marked (M)", 10, min(100, true_N), 40)
        C = st.slider("Step 2: Second Catch Size (C)", 10, min(100, true_N), 50)
        
        # Simulate Recaptures (R) based on hypergometric distribution or simple probability
        # Probability of catching a marked individual = M / True_N
        # We catch C individuals.
        # Expected R = C * (M / True_N)
        # We can simulate variability!
        
        if st.button("Run Experiment (Catch Samples)"):
            # Simulation of randomness
            # We have true_N individuals. M are marked.
            population_sim = [1]*M + [0]*(true_N - M) # 1=Marked, 0=Unmarked
            random.shuffle(population_sim)
            
            # Sample C individuals
            sample = random.sample(population_sim, C)
            R_sim = sum(sample)
            
            st.session_state['R_sim'] = R_sim
            st.session_state['run_mr'] = True
            
    with col2:
        if 'run_mr' in st.session_state and st.session_state['run_mr']:
            R = st.session_state['R_sim']
            
            st.metric("Recaptured with Marks (R)", f"{R}")
            
            if R > 0:
                N_est = (M * C) / R
                err = abs(N_est - true_N) / true_N * 100
                st.subheader(f"Estimated Population: **{int(N_est)}**")
                
                if err < 10:
                    st.success(f"Great Estimate! Only {err:.1f}% error.")
                else:
                    st.warning(f"Estimate is off by {err:.1f}%. Try catching more animals (Sample Size matters!)")
            else:
                st.error("You caught 0 marked animals! Estimate is undefined (divide by zero). Catch more!")
                N_est = 0
            
            # Visualization
            labels = ["Marked in Field", "Unmarked in Field"]
            values = [M, true_N - M]
            
            fig = go.Figure()
            fig.add_trace(go.Bar(x=["Actual Population", "Estimated Population"], y=[true_N, N_est], marker_color=['gray', 'orange']))
            fig.update_layout(title="Accuracy of Estimate")
            st.plotly_chart(fig)
            
        else:
            st.info("👈 Set your trap sizes and click 'Run Experiment'!")

def sim_quadrat():
    st.header("2. Spatial Sampling (Quadrat Method)")
    st.info("Field Method: Estimating density of plants or slow animals (like starfish).")
    
    with st.expander("📖 Theory: Sampling Error", expanded=True):
        st.markdown("""
        ### **How it works**
        Instead of counting every flower in a huge field, we count what's inside a few small squares (**Quadrats**).
        
        $$ \text{Total Estimate} = \text{Average per Quadrat} \times \text{Total Area} $$
        
        **Distribution Patterns matter:**
        *   **Random**: Scattered unpredictably (e.g., Dandelion seeds).
        *   **Clumped**: Grouped together (e.g., Elephants, Mushrooms). Harder to sample accurately!
        *   **Uniform**: Evenly spaced (e.g., Penguins nesting).
        """)
        
    col1, col2 = st.columns([1, 2])
    with col1:
        dist_type = st.selectbox("Distribution Pattern", ["Random", "Clumped", "Uniform"])
        num_quadrats = st.slider("Number of Quadrats to Count", 1, 20, 5)
        
    # Generate Field
    field_size = 100
    num_plants = 200
    points_x = []
    points_y = []
    
    if dist_type == "Random":
        points_x = np.random.uniform(0, 100, num_plants)
        points_y = np.random.uniform(0, 100, num_plants)
        
    elif dist_type == "Clumped":
        # Create centers
        centers = 5
        for _ in range(centers):
            cx, cy = np.random.uniform(20, 80), np.random.uniform(20, 80)
            n_clump = int(num_plants / centers)
            points_x.extend(np.random.normal(cx, 10, n_clump))
            points_y.extend(np.random.normal(cy, 10, n_clump))
        points_x = np.clip(points_x, 0, 100)
        points_y = np.clip(points_y, 0, 100)
        
    elif dist_type == "Uniform":
        grid = int(np.sqrt(num_plants))
        x = np.linspace(5, 95, grid)
        y = np.linspace(5, 95, grid)
        xv, yv = np.meshgrid(x, y)
        points_x = xv.flatten() + np.random.uniform(-1, 1, len(xv.flatten())) # slight jitter
        points_y = yv.flatten() + np.random.uniform(-1, 1, len(yv.flatten()))
        num_plants = len(points_x) # Correct to exact grid size

    with col2:
        fig = go.Figure()
        
        # Plot Plants
        fig.add_trace(go.Scatter(x=points_x, y=points_y, mode='markers', marker=dict(size=5, color='green'), name='Plants'))
        
        # Plot Quadrats (Randomly placed)
        quadrat_counts = []
        q_size = 10 # 10x10 area (1% of total 100x100)
        
        for i in range(num_quadrats):
            qx = random.uniform(0, 100 - q_size)
            qy = random.uniform(0, 100 - q_size)
            
            # Count points in this square
            count = 0
            for px, py in zip(points_x, points_y):
                if qx <= px <= qx+q_size and qy <= py <= qy+q_size:
                    count += 1
            quadrat_counts.append(count)
            
            # Draw Square
            fig.add_shape(type="rect", x0=qx, y0=qy, x1=qx+q_size, y1=qy+q_size, line=dict(color="red"), name=f"Q{i+1}")
            
        fig.update_layout(title=f"Field View (True N={num_plants})", xaxis_range=[0,100], yaxis_range=[0,100], width=500, height=500)
        st.plotly_chart(fig)
        
        # Calculations
        avg_count = np.mean(quadrat_counts)
        # Total Area = 100x100 = 10000. Quadrat Area = 10x10 = 100. Ratio = 100.
        est_N = avg_count * (10000 / (q_size*q_size))
        
        st.write("---")
        st.write(f"**Sampling Results:** Checked {num_quadrats} quadrats.")
        st.write(f"Average count per quadrat: {avg_count:.1f}")
        
        col_res1, col_res2 = st.columns(2)
        col_res1.metric("Estimated Population", f"{int(est_N)}")
        col_res2.metric("True Population", f"{num_plants}")
        
        err = abs(est_N - num_plants) / num_plants * 100
        if err < 10:
            st.success(f"Excellent Estimate! Error: {err:.1f}%")
        elif err < 30:
            st.warning(f"Decent Estimate. Error: {err:.1f}%")
        else:
            st.error(f"Poor Estimate. Error: {err:.1f}%. (Clumped distributions are hard!)")

def render():
    st.title("Field Methods & Measurements")
    sim = st.selectbox("Choose Experiment", ["Mark-Recapture (Population Size)", "Quadrat Sampling (Density)"])
    if sim == "Mark-Recapture (Population Size)":
        sim_mark_recapture()
    elif sim == "Quadrat Sampling (Density)":
        sim_quadrat()
