import streamlit as st
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="شبیه‌سازی حرکت قاره‌ها", layout="wide")
st.title("🌍 شبیه‌سازی حرکت قاره‌ها (نظریه زمین‌ساخت ورقه‌ای)")
st.markdown("""
این برنامه یک شبیه‌سازی ساده از جدا شدن قاره‌ها از یک خشکی بزرگ (پانگه‌آ) تا موقعیت امروزی آن‌ها است.
برای مشاهده تغییرات، اسلایدر زمان را در سمت چپ حرکت دهید.
""")

continents_data = {
    "آمریکای شمالی": {"current": (-100, 45), "pangaea": (-20, 10), "size": 15, "color": "rgba(255, 99, 71, 0.7)"},
    "آمریکای جنوبی": {"current": (-60, -15), "pangaea": (-10, -15), "size": 12, "color": "rgba(60, 179, 113, 0.7)"},
    "آفریقا": {"current": (20, 5), "pangaea": (10, 0), "size": 15, "color": "rgba(255, 215, 0, 0.7)"},
    "اروپا و آسیا": {"current": (80, 45), "pangaea": (20, 25), "size": 25, "color": "rgba(70, 130, 180, 0.7)"},
    "استرالیا": {"current": (135, -25), "pangaea": (30, -30), "size": 10, "color": "rgba(218, 112, 214, 0.7)"},
    "جنوبگان": {"current": (0, -80), "pangaea": (-10, -40), "size": 10, "color": "rgba(176, 196, 222, 0.7)"}
}

st.sidebar.header("تنظیمات زمان")
years_ago = st.sidebar.slider(
    "میلیون سال پیش", 
    min_value=0, max_value=200, value=200, step=1,
    help="عدد ۲۰۰ نشان‌دهنده پانگه‌آ و ۰ نشان‌دهنده زمان حال است."
)

progress = 1 - (years_ago / 200)
fig = go.Figure()

for name, data in continents_data.items():
    start_x, start_y = data["pangaea"]
    end_x, end_y = data["current"]
    size = data["size"]
    color = data["color"]

    current_x = start_x + (end_x - start_x) * progress
    current_y = start_y + (end_y - start_y) * progress

    theta = np.linspace(0, 2*np.pi, 30)
    x_circle = current_x + size * np.cos(theta)
    y_circle = current_y + size * np.sin(theta)

    fig.add_trace(go.Scatter(
        x=x_circle, y=y_circle, fill="toself", name=name,
        fillcolor=color, line=dict(color='white', width=1), hoverinfo="name"
    ))

fig.update_layout(
    title=f"موقعیت قاره‌ها حدود {years_ago} میلیون سال پیش",
    xaxis=dict(range=[-180, 180], showgrid=True, zeroline=True, title="طول جغرافیایی"),
    yaxis=dict(range=[-90, 90], showgrid=True, zeroline=True, title="عرض جغرافیایی"),
    showlegend=True, plot_bgcolor='rgba(173, 216, 230, 0.2)', hovermode="closest"
)

st.plotly_chart(fig, use_container_width=True)
