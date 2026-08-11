import streamlit as st
import time

st.set_page_config(page_title="EduQuest Online", page_icon="🎮", layout="centered")
st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>🎮 EduQuest: Study RPG Portal</h1>", unsafe_allow_html=True)
st.write("Welcome Hero! Gain levels and spend study energy points to battle fantasy bosses.")
st.divider()

if "hero_level" not in st.session_state:
    st.session_state.hero_level = 1
if "hero_xp" not in st.session_state:
    st.session_state.hero_xp = 0
if "study_points" not in st.session_state:
    st.session_state.study_points = 0
if "boss_hp" not in st.session_state:
    st.session_state.boss_hp = 100

stat_col1, stat_col2, stat_col3 = st.columns(3)
with stat_col1:
    st.metric(label="⭐ Hero Level", value=f"Lv {st.session_state.hero_level}")
with stat_col2:
    st.metric(label="⚡ Study Energy", value=f"{st.session_state.study_points} SP")
with stat_col3:
    st.metric(label="✨ Experience Points", value=f"{st.session_state.hero_xp}/100")
st.progress(st.session_state.hero_xp / 100)
st.divider()

st.subheader("👾 Boss Battle Matrix: The Glitch King")
hp_percentage = max(0, st.session_state.boss_hp / 100)
st.progress(hp_percentage, text=f"Boss Health: {st.session_state.boss_hp}/100 HP")

col_atk, col_study = st.columns(2)
with col_atk:
    if st.button("💥 Attack Boss (-10 Energy)", use_container_width=True):
        if st.session_state.study_points >= 10:
            st.session_state.study_points -= 10
            st.session_state.boss_hp -= 25
            st.toast("🎯 Direct hit on the bug!")
            if st.session_state.boss_hp <= 0:
                st.balloons()
                st.success("🎉 You defeated the Glitch King! +50 XP!")
                st.session_state.hero_xp += 50
                st.session_state.boss_hp = 100
                if st.session_state.hero_xp >= 100:
                    st.session_state.hero_level += 1
                    st.session_state.hero_xp -= 100
            st.rerun()
        else:
            st.error("You need 10 Study Energy to attack! Go complete a session.")
            
with col_study:
    if st.button("📚 Complete a Study Session (+15 Energy)", use_container_width=True):
        st.session_state.study_points += 15
        st.success("✨ Study block complete! +15 Energy generated.")
        st.rerun()
              
