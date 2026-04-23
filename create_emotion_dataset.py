import pandas as pd
import random

joy = [
"I feel happy today","I am very happy","This is a wonderful day","I feel amazing",
"I am smiling today","I feel joyful","Life is beautiful","I feel fantastic",
"Everything feels great","I feel cheerful"
]

sadness = [
"I feel sad today","I feel lonely","I feel depressed","I feel miserable",
"I feel terrible","I want to cry","I feel heartbroken","I feel empty",
"I feel unhappy","I feel hopeless"
]

anger = [
"I am very angry","This makes me furious","I hate this situation","I feel annoyed",
"I am extremely frustrated","This is irritating","I feel rage","I am losing my temper",
"This is unacceptable","I feel aggressive"
]

fear = [
"I feel scared","I am afraid","This situation frightens me","I feel nervous",
"I feel anxious","I feel worried","I feel unsafe","I am terrified",
"I feel panic","This is scary"
]

love = [
"I love my family","I adore you","You mean everything to me","I care about you",
"I feel love","You are special to me","I appreciate you","I feel affection",
"I cherish you","I value you"
]

surprise = [
"Wow this is amazing","I did not expect this","This is shocking",
"I am surprised","This is unbelievable","I am stunned",
"This is incredible","I am amazed","That was unexpected",
"This caught me off guard"
]

dataset = []

for i in range(333):  # 333 * 6 ≈ 2000 rows
    dataset.append([random.choice(joy),"joy"])
    dataset.append([random.choice(sadness),"sadness"])
    dataset.append([random.choice(anger),"anger"])
    dataset.append([random.choice(fear),"fear"])
    dataset.append([random.choice(love),"love"])
    dataset.append([random.choice(surprise),"surprise"])

df = pd.DataFrame(dataset, columns=["text","emotion"])

df.to_csv("emotion_dataset.csv", index=False)

print("emotion_dataset.csv created with ~2000 rows")