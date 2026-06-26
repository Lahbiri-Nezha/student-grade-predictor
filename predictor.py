import streamlit as st
import numpy as np

st.set_page_config(page_title="Grade Predictor", page_icon="📊")

st.title("Student Grade Predictor")
st.write("Move the sliders — see your predicted final grade instantly.")

study = st.slider("Study hours per day", 0, 12, 5)
sleep = st.slider("Hours of sleep per night", 4, 10, 7)
attend = st.slider("Attendance %", 0, 100, 80)

study_score  = (study / 12) * 100
sleep_score  = max(0, (1 - abs(sleep - 8) / 4)) * 100
attend_score = attend

grade = round(min(100, 30 + study_score * 0.35 + sleep_score * 0.15 + attend_score * 0.50))

st.markdown("---")
if grade >= 90:
    st.success(f"Predicted grade: **{grade}/100 — A**")
elif grade >= 80:
    st.success(f"Predicted grade: **{grade}/100 — B+**")
elif grade >= 70:
    st.info(f"Predicted grade: **{grade}/100 — B**")
elif grade >= 60:
    st.warning(f"Predicted grade: **{grade}/100 — C**")
else:
    st.error(f"Predicted grade: **{grade}/100 — D**")

st.markdown("### What's affecting your grade")
st.progress(int(study_score),  text=f"Study impact: {int(study_score)}%")
st.progress(int(sleep_score),  text=f"Sleep impact:  {int(sleep_score)}%")
st.progress(int(attend_score), text=f"Attendance impact: {int(attend_score)}%")

if attend < 70:
    st.warning("Attendance is very low — this hurts your grade the most.")
elif study < 3:
    st.info("Try adding 1-2 study hours per day for a big boost.")
elif sleep < 6 or sleep > 9:
    st.info("7-8 hours of sleep is ideal for memory and focus.")
else:
    st.success("Solid habits — stay consistent!")