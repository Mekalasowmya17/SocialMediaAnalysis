import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io

# ---------- Convert graph to image ----------
def fig_to_image(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", pad_inches=0)
    buf.seek(0)
    return buf


# ---------- Page settings ----------
st.set_page_config(page_title="Social Media Analytics", layout="wide")

# ---------- Load data ----------
data = pd.read_csv("data/users_data.csv")

# ---------- Navigation ----------
if "page" not in st.session_state:
    st.session_state.page = "dashboard"


# ================= DASHBOARD =================

if st.session_state.page == "dashboard":

    st.title("📊 Social Media Analytics Dashboard")

    platform = st.selectbox(
        "Select Platform",
        ["Instagram", "Twitter", "Facebook", "LinkedIn"]
    )

    users = data[data["Platform"] == platform]["User"]

    user = st.selectbox("Select User", users)

    if st.button("Open Profile"):
        st.session_state.user = user
        st.session_state.page = "profile"
        st.rerun()


# ================= PROFILE PAGE =================

elif st.session_state.page == "profile":

    user = st.session_state.user
    user_data = data[data["User"] == user]

    st.title(f"👤 {user} Profile")

    followers = int(user_data["Followers"].values[0])
    posts = int(user_data["Posts"].values[0])
    joined = int(user_data["Joined"].values[0])
    platform = user_data["Platform"].values[0]

    col1, col2, col3 = st.columns(3)

    col1.metric("Followers", followers)
    col2.metric("Posts", posts)
    col3.metric("Joined", joined)

    st.divider()

    st.write("### Activity Options")

    if st.button("📊 Time Spent"):

        today = float(user_data["TodayTime"].values[0])
        yesterday = float(user_data["YesterdayTime"].values[0])
        earlier = float(user_data["EarlierTime"].values[0])

        # ---------- Very small bar graph ----------
        fig, ax = plt.subplots(figsize=(1.2,0.8))

        ax.bar(
            ["E","Y","T"],
            [earlier,yesterday,today],
            color=["gray","green","blue"],
            width=0.4
        )

        ax.set_xticks([0,1,2])
        ax.set_xticklabels(["Earlier","Yesterday","Today"], fontsize=6)

        ax.set_yticks([])
        ax.set_frame_on(False)

        img = fig_to_image(fig)

        # show very small graph
        st.image(img, width=120)

    st.divider()

    st.write("### Platform Details")

    if platform == "Instagram":

        st.success("📸 Instagram")

        st.write("Content Type:", user_data["ContentType"].values[0])
        st.write("Followers:", followers)
        st.write("Posts:", posts)

    elif platform == "Twitter":

        st.info("🐦 Twitter")

        st.write("Tweets:", posts)
        st.write("Followers:", followers)

    elif platform == "Facebook":

        st.warning("📘 Facebook")

        st.write("Friends:", followers)
        st.write("Posts:", posts)

    elif platform == "LinkedIn":

        st.write("💼 LinkedIn")

        st.write("Connections:", int(user_data["Connections"].values[0]))
        st.write("Requests:", int(user_data["Requests"].values[0]))
        st.write("Invitations:", int(user_data["Invitations"].values[0]))

    st.divider()

    if st.button("⬅ Back"):
        st.session_state.page = "dashboard"
        st.rerun()