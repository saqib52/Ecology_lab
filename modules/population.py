import streamlit as st
import numpy as np
import pandas as pd
from scipy.integrate import odeint
import utils

def sim_growth():
    st.header("1. Population Growth Models")
    model_type = st.selectbox("Select Model", ["Exponential Growth", "Logistic Growth", "Allee Effect", "Time-Lag Logistic"])
    
    # Theory Section
    with st.expander("📖 Theory: How do Populations Grow?", expanded=True):
        if model_type == "Exponential Growth":
            st.markdown(r"""
            ### **The Concept**
            Imagine a few bacteria in a jar with unlimited food. They divide, and divide again. The population explodes! This is **Exponential Growth**.
            
            *   **Real World Example**: Bacteria, invasive species (like Cane Toads) when they first arrive in a new area.
            
            ### **The Math**
            $$ \frac{dN}{dt} = rN $$
            
            *   **$dN/dt$**: The speed of growth (Change in Number / Change in Time).
            *   **$N$**: Current Population Size.
            *   **$r$**: Growth Rate (Births - Deaths).
                *   If $r > 0$, the population grows forever.
            """)
        elif model_type == "Logistic Growth":
            st.markdown(r"""
            ### **The Concept**
            In reality, food and space run out. Populations cannot grow forever. They slow down as they get crowded.
            
            *   **Carrying Capacity ($K$)**: The maximum number of individuals the environment can support.
            *   **Real World Example**: Deer in a forest, yeast in a fermentation tank.
            
            ### **The Math**
            $$ \frac{dN}{dt} = rN \left(1 - \frac{N}{K}\right) $$
            
            *   **$(1 - N/K)$**: The "Braking Term". 
                *   When $N$ is small, this term is close to 1 (Growth is fast).
                *   When $N$ is close to $K$, this term is close to 0 (Growth stops).
            """)
        elif model_type == "Allee Effect":
            st.markdown(r"""
            ### **The Concept**
            Sometimes, being rare is dangerous! Some animals need a group to hunt, defend against predators, or find mates. If their numbers drop too low, the population might crash to extinction.
            
            *   **Critical Threshold ($A$)**: The minimum number needed to survive.
            *   **Real World Example**: Passenger Pigeons (went extinct because flocks got too small to breed effectively), African Wild Dogs (need pack for hunting).
            
            ### **The Math**
            $$ \frac{dN}{dt} = rN \left(1 - \frac{N}{K}\right) \left(\frac{N}{A} - 1\right) $$
            """)
        elif model_type == "Time-Lag Logistic":
            st.markdown(r"""
            ### **The Concept**
            Nature isn't instant. Animals eat food today, but might not give birth until next year. This delay can causes the population to "overshoot" the carrying capacity and then crash, creating cycles.
            
            *   **$\tau$ (Tau)**: The time delay.
            *   **Real World Example**: Daphnia (water fleas) often show these oscillations in a lab.
            """)

    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("🛠️ Parameters")
        t_max = st.slider("Time Duration (Years)", 10, 200, 100)
        N0 = st.number_input("Initial Population (N0)", value=10)
        r = st.slider("Growth Rate (r)", -0.5, 1.5, 0.5, 0.05, help="High r = Fast breeding (e.g. Insects)")
        
        K = 100
        a = 10
        tau = 1
        
        if model_type != "Exponential Growth":
            K = st.slider("Carrying Capacity (K)", 50, 1000, 500, help="Max sustainable population")
            
        if model_type == "Allee Effect":
            a = st.slider("Critical Threshold (A)", 0, 100, 20, help="If N drops below this, extinction occurs.")
            
        if model_type == "Time-Lag Logistic":
            tau = st.slider("Time Lag (tau)", 0.1, 5.0, 1.0, help="Delay in reaction to overcrowding")

    t = np.linspace(0, t_max, 200)

    if model_type == "Exponential Growth":
        N = N0 * np.exp(r * t)
        
    elif model_type == "Logistic Growth":
        def logistic(N, t): return r * N * (1 - N/K)
        N = odeint(logistic, N0, t).flatten()
        
    elif model_type == "Allee Effect":
        def allee(N, t): return r * N * (1 - N/K) * (N/a - 1)
        N = odeint(allee, N0, t).flatten()
        
    elif model_type == "Time-Lag Logistic":
        dt = 0.5
        steps = int(t_max / dt)
        years = np.linspace(0, t_max, steps)
        pop = np.zeros(steps)
        pop[0] = N0
        lag_steps = int(tau / dt)
        
        for i in range(steps-1):
            past_N = pop[i-lag_steps] if i >= lag_steps else N0
            dN = r * pop[i] * (1 - past_N/K) * dt
            pop[i+1] = max(0, pop[i] + dN)
        
        t = years
        N = pop

    with col2:
        utils.plot_line_chart(t, [N], ["Population"], f"{model_type} Simulation", "Time", "Population Size")
        
        # Dynamic Explanations
        st.markdown("---")
        st.subheader("💡 What is happening?")
        
        if model_type == "Exponential Growth":
            if r > 0:
                doubling_time = np.log(2)/r
                st.info(f"With a positive growth rate (r={r}), the population is exploding. It **doubles every {doubling_time:.1f} years**.")
            elif r < 0:
                halving_time = np.log(2)/abs(r)
                st.warning(f"With a negative growth rate (r={r}), the population is shrinking. It halves every {halving_time:.1f} years.")
            else:
                st.info("Growth rate is 0. The population is constant.")

        elif model_type == "Logistic Growth":
            st.info(f"The population naturally stabilizes at **K={K}**.")
            if N0 < K:
                st.write(f"Since we started with {N0} (below K), it grew rapidly at first, then slowed down.")
            else:
                st.write(f"Since we started with {N0} (above K), competition for resources forced the population to decline until it reached K.")

        elif model_type == "Allee Effect":
            if N[-1] < 1:
                st.error(f"**Extinction!** The population dropped below the critical threshold A={a} and collapsed.")
            else:
                st.success(f"**Survival!** The initial population was high enough (> {a}) to establish and reach Carrying Capacity.")

        elif model_type == "Time-Lag Logistic":
            if tau < 1/r if r!=0 else 0.2:
                st.info(f"Small Lag ({tau}). The population approaches K smoothly.")
            elif tau > 1.5:
                st.warning(f"**Large Lag ({tau})**! The population 'didn't realize' it hit K until too late, causing it to crash and rebound repeatedly (Oscillations).")

def sim_predator_prey():
    st.header("2. Predator-Prey Dynamics")
    
    with st.expander("📖 Theory: The Circle of Life", expanded=True):
        st.markdown(r"""
        ### **The Concept**
        Predators eat Prey. 
        1.  Prey numbers go **up** -> Predators have more food, so their numbers go **up**.
        2.  Predators eat too many Prey -> Prey numbers go **down**.
        3.  Predators starve -> Predator numbers go **down**.
        4.  Few predators -> Prey recover. **Repeat.**
        
        *   **Real World Example**: Canadian Lynx (Predator) and Snowshoe Hare (Prey). Their populations cycle every 10 years!
        """)

    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("🛠️ Parameters")
        prey_start = st.number_input("Initial Prey", value=40)
        pred_start = st.number_input("Initial Predators", value=9)
        alpha = st.slider("Prey Growth (alpha)", 0.0, 2.0, 1.1, help="Higher = Prey recover faster")
        beta = st.slider("Hunting Success (beta)", 0.0, 1.0, 0.4, help="Higher = Predators catch prey easily")
        delta = st.slider("Predator Efficiency (delta)", 0.0, 1.0, 0.1, help="Higher = Fewer prey needed to make baby predators")
        gamma = st.slider("Predator Starvation (gamma)", 0.0, 1.0, 0.4, help="Higher = Predators die faster without food")
        t_max = st.slider("Time Duration", 10, 200, 50)

    t = np.linspace(0, t_max, 500)
    
    def dPdt(P, t):
        N = P[0] # Prey
        P_ = P[1] # Predator
        dNdt = alpha*N - beta*N*P_
        dP_dt = delta*beta*N*P_ - gamma*P_
        return [dNdt, dP_dt]
    
    res = odeint(dPdt, [prey_start, pred_start], t)
    prey = res[:, 0]
    predators = res[:, 1]
    
    with col2:
        tab1, tab2 = st.tabs(["Time Series Graph", "Phase Plane (Cyclical View)"])
        with tab1:
            st.info("Notice that the Predator peak (Orange) always comes *after* the Prey peak (Blue).")
            utils.plot_line_chart(t, [prey, predators], ["Prey", "Predator"], "Predator-Prey Cycles", "Time", "Population")
        with tab2:
            st.info("This circle shows the continuous cycle. Following the line is like watching the populations dance forever.")
            utils.plot_phase_plane(prey, predators, "Prey Numbers", "Predator Numbers", "Phase Portrait")
        
        st.markdown("---")
        st.subheader("💡 Analysis")
        st.write(f"**Parameters:** Alpha={alpha}, Beta={beta}.")
        if alpha > 1.0:
            st.write("Because prey reproduce fast (High Alpha), the cycles are rapid.")
        if gamma > 0.5:
            st.write("Predators die quickly (High Gamma), so their population drops sharply as soon as prey become scarce.")

def sim_metapopulation():
    st.header("3. Metapopulation Dynamics")
    with st.expander("📖 Theory: A Network of Patches", expanded=True):
        st.markdown(r"""
        ### **The Concept**
        Imagine a butterfly that lives in meadows separated by forests.
        *   Some meadows (patches) are occupied, some are empty.
        *   Butterflies fly from one patch to another (**Colonization**).
        *   Sometimes, a storm kills everyone in one patch (**Extinction**).
        
        The species survives if **Colonization > Extinction**, even if individual patches die out!
        
        ### **The Math (Levins Model)**
        $$ \frac{dp}{dt} = c p (1-p) - e p $$
        """)
    
    col1, col2 = st.columns([1, 2])
    with col1:
        c = st.slider("Colonization Rate (c)", 0.0, 1.0, 0.5, help="Speed of spreading to empty patches")
        e = st.slider("Extinction Rate (e)", 0.0, 1.0, 0.2, help="Risk of a patch dying out")
        p0 = st.slider("Initial Occupancy (p0)", 0.0, 1.0, 0.1)
        dt_meta = st.slider("Time steps", 10, 100, 50)
        
    t = np.linspace(0, dt_meta, 100)
    def dphidt(p, t):
        return c * p * (1 - p) - e * p
    
    p_t = odeint(dphidt, p0, t).flatten()
    
    with col2:
        utils.plot_line_chart(t, [p_t], ["Patch Occupancy"], "Metapopulation Occupancy", "Time", "Fraction of Patches Occupied (p)")
        
        equilibrium = 1 - e/c
        st.markdown("---")
        st.subheader("💡 Outcome")
        if c > e:
            st.success(f"**Success!** The species persists.")
            st.markdown(f"""
            *   Colonization ({c}) > Extinction ({e}).
            *   It will settle at **{equilibrium*100:.1f}%** occupancy.
            *   Even though {e*100}% of patches die every year, they are recolonized fast enough.
            """)
        else:
            st.error("**Collapse!** The species goes extinct.")
            st.markdown(f"""
            *   Extinction ({e}) > Colonization ({c}).
            *   Patches die faster than they can be repopulated.
            """)

def sim_survivorship():
    st.header("4. Survivorship Curves (Demography)")
    
    with st.expander("📖 Theory: How long do they live?", expanded=True):
        st.markdown(r"""
        ### **The Three Types**
        We measure the % of a population that survives to a certain age.
        
        *   **Type I (Humans, Elephants)**: Most live to old age, then die quickly.
        *   **Type II (Birds, Squirrels)**: Constant risk of death at all ages.
        *   **Type III (Fish, Insects, Plants)**: Huge death rate for babies, but survivors live long.
        """)
        
    col1, col2 = st.columns([1, 2])
    with col1:
        st.write("Visualize the curves:")
        show_type1 = st.checkbox("Show Type I (Humans)", value=True)
        show_type2 = st.checkbox("Show Type II (Birds)", value=True)
        show_type3 = st.checkbox("Show Type III (Fish)", value=True)
        
    with col2:
        age_pct = np.linspace(0, 100, 100) # 0 to 100% of max lifespan
        
        # Mathematical approximations
        type1 = 100 * (1 - (age_pct/100)**5)
        type2 = 100 - age_pct
        type3 = 100 * np.exp(-0.05 * age_pct)
        
        fig = go.Figure()
        if show_type1:
            fig.add_trace(go.Scatter(x=age_pct, y=np.log10(type1+1), name="Type I (convex)", line=dict(color='red')))
        if show_type2:
            fig.add_trace(go.Scatter(x=age_pct, y=np.log10(type2+1), name="Type II (linear)", line=dict(color='black', dash='dash')))
        if show_type3:
            fig.add_trace(go.Scatter(x=age_pct, y=np.log10(type3+1), name="Type III (concave)", line=dict(color='blue')))
            
        fig.update_layout(
            title="Survivorship Curves (Log Scale)", 
            xaxis_title="% of Max Lifespan", 
            yaxis_title="Survivors (Log Scale)",
            yaxis=dict(tickvals=[np.log10(1), np.log10(10), np.log10(100)], ticktext=["1%", "10%", "100%"])
        )
        st.plotly_chart(fig)
        st.info("The Log scale helps us see rates clearly. A straight line (Type II) means constant probability of death.")

def render():
    st.title("Population Ecology")
    sim = st.selectbox("Choose Simulation", ["Population Growth", "Predator-Prey", "Metapopulations", "Survivorship Curves"])
    
    if sim == "Population Growth":
        sim_growth()
    elif sim == "Predator-Prey":
        sim_predator_prey()
    elif sim == "Metapopulations":
        sim_metapopulation()
    elif sim == "Survivorship Curves":
        sim_survivorship()
