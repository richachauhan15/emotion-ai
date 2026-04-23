# import streamlit as st
# import pandas as pd
# import re
# import random
# from datetime import datetime

# from sklearn.model_selection import train_test_split
# from sklearn.feature_extraction.text import CountVectorizer
# from sklearn.naive_bayes import MultinomialNB

# # -----------------------------
# # Load Dataset
# # -----------------------------
# data = pd.read_csv("emotion_dataset.csv")

# # -----------------------------
# # Text Cleaning
# # -----------------------------
# def clean_text(text):
#     text = text.lower()

#     text = text.replace("not good", "bad")
#     text = text.replace("not happy", "sad")
#     text = text.replace("not okay", "sad")
#     text = text.replace("not fine", "sad")
#     text = text.replace("not in good mood", "sad")

#     text = re.sub(r'[^a-zA-Z ]','',text)

#     return text

# data["text"] = data["text"].apply(clean_text)

# # -----------------------------
# # Model Training
# # -----------------------------
# vectorizer = CountVectorizer(ngram_range=(1,3))

# X = vectorizer.fit_transform(data["text"])
# y = data["emotion"]

# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )

# model = MultinomialNB()
# model.fit(X_train, y_train)

# # -----------------------------
# # Emoji Mapping
# # -----------------------------
# emotion_emoji = {
#     "joy": "😊",
#     "sadness": "😢",
#     "anger": "😡",
#     "fear": "😨",
#     "love": "❤️",
#     "surprise": "😲"
# }

# # -----------------------------
# # Music Recommendation
# # -----------------------------
# music_recommendation = {
# "joy":[
# ("Gallan Goodiyan","https://www.youtube.com/watch?v=jCEdTq3j-0U"),
# ("Badtameez Dil","https://www.youtube.com/watch?v=II2EO3Nw4m0"),
# ("Kala Chashma","https://www.youtube.com/watch?v=k4yXQkG2s1E"),
# ("Nashe Si Chadh Gayi","https://www.youtube.com/watch?v=Wd2B8OAotU8"),
# ("London Thumakda","https://www.youtube.com/watch?v=udra3Mfw2oo"),
# ("Dil Dhadakne Do","https://www.youtube.com/watch?v=KzBa4ZKTVjE")
# ],

# "sadness":[
# ("Channa Mereya","https://www.youtube.com/watch?v=284Ov7ysmfA"),
# ("Tum Hi Ho","https://www.youtube.com/watch?v=IJq0yyWug1k"),
# ("Agar Tum Saath Ho","https://www.youtube.com/watch?v=sK7riqg2mr4"),
# ("Main Rahoon Ya Na Rahoon","https://www.youtube.com/watch?v=Dp6lbdoprZ0"),
# ("Phir Le Aya Dil","https://www.youtube.com/watch?v=JRfuAukYTKg"),
# ("Hamari Adhuri Kahani","https://www.youtube.com/watch?v=f3FFOBrMmdg")
# ],

# "anger":[
# ("Sadda Haq","https://www.youtube.com/watch?v=p9DQINKZxWE"),
# ("Zinda","https://www.youtube.com/watch?v=Ax0G_P2dSBw"),
# ("Chak De India","https://www.youtube.com/watch?v=0i8x0dW_4l0"),
# ("Lakshya","https://www.youtube.com/watch?v=8DMF0U6e3rQ"),
# ("Phir Se Ud Chala","https://www.youtube.com/watch?v=2tXh2v3p6X0")
# ],

# "fear":[
# ("O Re Piya","https://www.youtube.com/watch?v=iv7lcUkFVSc"),
# ("Iktara","https://www.youtube.com/watch?v=fSS_R91Nimw"),
# ("Aashiyan","https://www.youtube.com/watch?v=Q8s9t0tQpQg"),
# ("Kun Faya Kun","https://www.youtube.com/watch?v=T94PHkuydcw"),
# ("Tum Se Hi","https://www.youtube.com/watch?v=mt9xg0mmt28")
# ],

# "love":[
# ("Kesariya","https://www.youtube.com/watch?v=BddP6PYo2gs"),
# ("Raabta","https://www.youtube.com/watch?v=Q0CbN8sfihY"),
# ("Tera Ban Jaunga","https://www.youtube.com/watch?v=9iIX4PBplAY"),
# ("Janam Janam","https://www.youtube.com/watch?v=icZ-OlVSvb4"),
# ("Pehla Nasha","https://www.youtube.com/watch?v=5ZwVj1qU8uY"),
# ("Kaun Tujhe","https://www.youtube.com/watch?v=atVof3pjT-I")
# ],

# "surprise":[
# ("Malhari","https://www.youtube.com/watch?v=l_MyUGq7pgs"),
# ("Balam Pichkari","https://www.youtube.com/watch?v=0WtRNGubWGA"),
# ("Ghungroo","https://www.youtube.com/watch?v=qFkNATtc3mc"),
# ("Jai Jai Shivshankar","https://www.youtube.com/watch?v=Zo5ZQjXfYp0"),
# ("Zinda","https://www.youtube.com/watch?v=Ax0G_P2dSBw")
# ]
# }

# # -----------------------------
# # Session State
# # -----------------------------
# if "history" not in st.session_state:
#     st.session_state.history = []

# # -----------------------------
# # UI
# # -----------------------------
# st.title("🎭 Emotion Detection System with Analytics")

# user_input = st.text_area("Enter your text")

# if st.button("Detect Emotion"):

#     if user_input.strip() == "":
#         st.warning("Please enter text")
#     else:
#         cleaned = clean_text(user_input)

#         vector = vectorizer.transform([cleaned])
#         prediction = model.predict(vector)[0]

#         emoji = emotion_emoji.get(prediction, "")

#         # STORE HISTORY
#         st.session_state.history.append({
#             "emotion": prediction,
#             "time": datetime.now()
#         })

#         st.success(f"Detected Emotion: {prediction} {emoji}")

#         # -----------------------------
#         # 🎵 SONG LINKS (CLICKABLE)
#         # -----------------------------
#         st.subheader("🎵 Recommended Songs")

#         songs = random.sample(
#             music_recommendation[prediction],
#             min(6, len(music_recommendation[prediction]))
#         )

#         for song, link in songs:
#             st.markdown(
#                 f'<a href="{link}" target="_blank">▶ {song}</a>',
#                 unsafe_allow_html=True
#             )

#         # -----------------------------
#         # 🎬 OPTIONAL VIDEO EMBED
#         # -----------------------------
#         st.subheader("🎬 Watch One Song Here")

#         def convert_youtube(link):
#             return link.replace("watch?v=", "embed/")

#         random_song = random.choice(songs)
#         st.video(convert_youtube(random_song[1]))

# # -----------------------------
# # ANALYTICS
# # -----------------------------
# st.subheader("📊 Emotion Analytics")

# if st.session_state.history:
#     df = pd.DataFrame(st.session_state.history)
#     df["time"] = pd.to_datetime(df["time"])

#     # HOUR GRAPH
#     st.subheader("⏰ Mood by Hour")
#     df["hour"] = df["time"].dt.hour
#     hour_graph = df.groupby(["hour", "emotion"]).size().unstack().fillna(0)
#     st.line_chart(hour_graph)

#     # WEEKLY GRAPH
#     st.subheader("📅 Weekly Mood Distribution (%)")
#     df["day"] = df["time"].dt.day_name()

#     weekly = df.groupby(["day", "emotion"]).size().unstack().fillna(0)
#     weekly_percent = weekly.div(weekly.sum(axis=1), axis=0) * 100

#     st.bar_chart(weekly_percent)

#     # OVERALL %
#     st.subheader("📈 Overall Mood Percentage")
#     total = df["emotion"].value_counts()
#     percentage = (total / total.sum()) * 100

#     st.write(percentage)
#     st.bar_chart(percentage)

#     # DOMINANT MOOD
#     most_common = df["emotion"].mode()[0]
#     st.success(f"🧠 Your Dominant Mood: {most_common}")


import streamlit as st
import pandas as pd
import re
import random
from datetime import datetime

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG (UI UPGRADE)
# -----------------------------
st.set_page_config(page_title="Emotion AI", page_icon="🎭", layout="wide")

# -----------------------------
# LOAD DATA
# -----------------------------
try:
    data = pd.read_csv("emotion_dataset.csv")
except:
    st.error("Dataset not found!")
    st.stop()

# -----------------------------
# TEXT CLEANING
# -----------------------------
def clean_text(text):
    text = text.lower()

    replacements = {
        "not good": "bad",
        "not happy": "sad",
        "not okay": "sad",
        "not fine": "sad"
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    text = re.sub(r'[^a-zA-Z ]', '', text)
    return text

data["text"] = data["text"].astype(str).apply(clean_text)

# -----------------------------
# TRAIN MODEL (CACHED)
# -----------------------------
@st.cache_resource
def train():
    vectorizer = CountVectorizer(ngram_range=(1, 2))
    X = vectorizer.fit_transform(data["text"])
    y = data["emotion"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = MultinomialNB()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    return model, vectorizer, acc, cm

model, vectorizer, accuracy, cm = train()

# -----------------------------
# EMOJIS
# -----------------------------
emoji_map = {
    "joy": "😊",
    "sadness": "😢",
    "anger": "😡",
    "fear": "😨",
    "love": "❤️",
    "surprise": "😲"
}

# -----------------------------
# SESSION STATE
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# 🎨 UI HEADER
# -----------------------------
st.markdown("<h1 style='text-align:center;'>🎭 Emotion Detection AI</h1>", unsafe_allow_html=True)
st.markdown("---")

# -----------------------------
# INPUT SECTION
# -----------------------------
col1, col2 = st.columns([2, 1])

with col1:
    user_input = st.text_area("💬 Enter your text", height=150)

    if st.button("🔍 Analyze Emotion"):
        if user_input.strip() == "":
            st.warning("Enter some text!")
        else:
            cleaned = clean_text(user_input)
            vector = vectorizer.transform([cleaned])
            pred = model.predict(vector)[0]

            emoji = emoji_map.get(pred, "")
            st.success(f"Emotion: {pred} {emoji}")

            st.session_state.history.append({
                "emotion": pred,
                "time": datetime.now()
            })

with col2:
    st.metric("🎯 Model Accuracy", f"{accuracy*100:.2f}%")

# -----------------------------
# 📊 CONFUSION MATRIX
# -----------------------------
st.subheader("📊 Confusion Matrix")

fig, ax = plt.subplots()
ax.imshow(cm)

ax.set_xlabel("Predicted")
ax.set_ylabel("Actual")
ax.set_title("Confusion Matrix")

st.pyplot(fig)

# -----------------------------
# 📈 ANALYTICS
# -----------------------------
st.subheader("📈 User Mood Analytics")

if st.session_state.history:
    df = pd.DataFrame(st.session_state.history)

    mood_counts = df["emotion"].value_counts()
    st.bar_chart(mood_counts)

    dominant = df["emotion"].mode()[0]
    st.success(f"🧠 Dominant Mood: {dominant}")
else:
    st.info("No data yet")
