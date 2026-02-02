# EcoSim: Interactive Ecology Simulation App 🌿

**EcoSim** is an interactive web application designed to help students and researchers explore ecological concepts through dynamic simulations. Built with Python and Streamlit, it provides a hands-on approach to learning about population dynamics, community interactions, ecosystem energy flows, and field measurement techniques.

## 🚀 Features

The application allows users to manipulate variables in real-time and visualize the outcomes of theoretical ecological models. It is divided into five core modules:

### 1. Population Ecology 🐇
Explore the fundamental drivers of population growth and decline.
*   **Logistic & Exponential Growth**: Visualize how populations grow with and without resource limits.
*   **Demography**: Analyze age-structured populations.
*   **Cycles**: Investigate oscillating populations (e.g., predator-prey dynamics).

### 2. Community Ecology 🌳
Simulate interactions between multiple species.
*   **Competition**: Model Lotka-Volterra competition between species.
*   **Diversity Indices**: Calculate estimates of biodiversity.
*   **Island Biogeography**: Understand species colonization and extinction rates on islands.

### 3. Ecosystem Ecology ☀️
Understand the flow of energy and matter.
*   **Energy Flow**: Trace energy transfer through trophic levels.
*   **Nutrient Cycles**: Simulate carbon or nitrogen cycles.
*   **Stability**: Test the resilience of ecosystems to disturbances.

### 4. Applied & Behavioral Ecology 🐝
Apply ecological principles to real-world scenarios.
*   **Conservation Strategies**: Model the impact of conservation efforts.
*   **Disease Dynamics**: Simulate the spread of diseases (SIR models) in wildlife populations.
*   **Foraging Behavior**:  Visualize optimal foraging theories.

### 5. Field Methods & Measurements 📏
Virtual tools for ecological field work.
*   **Sampling Techniques**: Simulate quadrat and transect sampling.
*   **Density Estimation**:  Practice Mark-Recapture calculations.

## 🛠️ Installation

Follow these steps to set up the project locally:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/ecologyAPP.git
    cd ecologyAPP
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv .venv
    # On Windows:
    .venv\Scripts\activate
    # On macOS/Linux:
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 🖥️ Usage

To launch the application, run the following command in your terminal:

```bash
streamlit run app.py
```

The app will open automatically in your default web browser (usually at `http://localhost:8501`). Use the sidebar navigation to switch between the specialized ecology modules.

## 📂 Project Structure

```
ecologyAPP/
├── app.py                  # Main entry point for the Streamlit application
├── requirements.txt        # List of Python dependencies
├── utils.py                # shared utility functions (plotting, formatting)
└── modules/                # Directory containing simulation interactions
    ├── population.py       # Logic for Population Ecology module
    ├── community.py        # Logic for Community Ecology module
    ├── ecosystem.py        # Logic for Ecosystem Ecology module
    ├── applied.py          # Logic for Applied & Behavioral Ecology
    └── measurements.py     # Logic for Field Methods & Measurements
```

## 📦 Dependencies

*   **Streamlit**: For the web interface.
*   **Pandas & NumPy**: For data manipulation and numerical calculations.
*   **SciPy**: For scientific computing (integrating differential equations).
*   **Plotly & Matplotlib**: For generating interactive and static graphs.

## 🤝 Contributing

Contributions are welcome! If you have ideas for new models or improvements to existing simulations, please feel free to fork the repository and submit a pull request.

## 📜 License

This project is open-source and available for educational use.
