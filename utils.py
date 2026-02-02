import streamlit as st
import plotly.graph_objects as go
import numpy as np

def make_space(lines=1):
    for _ in range(lines):
        st.write("")

def plot_line_chart(x, ys, labels, title, x_label, y_label, colors=None):
    """
    Generic function to plot multiple lines using Plotly.
    ys: list of lists/arrays (y-values)
    labels: list of strings (names for legend)
    """
    fig = go.Figure()
    if colors is None:
        colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
        
    for i, y in enumerate(ys):
        color = colors[i % len(colors)]
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=labels[i], line=dict(color=color, width=2)))

    fig.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template="plotly_white",
        hovermode="x unified",
        margin=dict(l=40, r=40, t=40, b=40)
    )
    st.plotly_chart(fig, use_container_width=True)

def plot_phase_plane(x, y, x_label, y_label, title):
    """
    Generic function for phase plane plots (e.g., Predator vs Prey).
    """
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Phase Portrait', line=dict(color='purple', width=2)))
    # Add arrowheads or markers to show direction if needed (simplified here)
    fig.add_trace(go.Scatter(x=[x[0]], y=[y[0]], mode='markers', name='Start', marker=dict(color='green', size=10)))
    fig.add_trace(go.Scatter(x=[x[-1]], y=[y[-1]], mode='markers', name='End', marker=dict(color='red', size=10)))

    fig.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template="plotly_white",
        width=500, height=500
    )
    st.plotly_chart(fig, use_container_width=True)

def show_math(latex_str):
    st.latex(latex_str)
