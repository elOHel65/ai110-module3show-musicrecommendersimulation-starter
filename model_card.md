# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

**VibeFinder 1.0**

---

## 2. Intended Use

VibeFinder is a content-based music recommendation system designed to recommend songs based on a user's musical preferences. It considers the user's preferred genre, mood, energy, and tempo. This system is intended for classroom exploration and demonstrates how recommendation algorithms use data to make personalized suggestions.
### Non-Intended Use

This system is not intended for commercial music streaming platforms or production environments. It uses a small fictional dataset and manually defined scoring rules rather than real listening history or a trained machine learning model. Its recommendations should not be treated as guaranteed predictions of what a user will enjoy.

---

## 3. How the Model Works

The system loads songs from a CSV file and compares each song against the user's preferences. Each song receives a weighted score based on the following rules:

- Genre match: 3 points.
- Mood match: 3 points.
- Energy similarity: up to 2 points.
- Tempo similarity: up to 2 points.

The maximum possible score is 10 points for a complete command-line profile. Songs are ranked from highest to lowest score, and the five highest-scoring songs are recommended. Each recommendation includes an explanation of why the song was selected.

The object-oriented implementation also supports acoustic preferences instead of tempo.

---

## 4. Data

The original dataset contained 10 fictional songs. I expanded the dataset by adding 10 AI-generated fictional songs, bringing the total to 20.

The dataset includes genres such as pop, lofi, rock, jazz, ambient, R&B, hip-hop, EDM, country, classical, reggae, techno, Latin, and folk.

Each song contains information about its title, artist, genre, mood, energy, tempo, valence, danceability, and acousticness.

Although the dataset represents several musical styles, it remains small and does not capture the full diversity of real-world music.

---

## 5. Strengths

The recommender performs well when users provide consistent musical preferences. For example, the Chill Lofi profile received relaxing songs with lower energy and slower tempos, while the Intense Rock profile received faster and more energetic songs.

The system also provides explanations for its recommendations, making it easier for users to understand why certain songs ranked higher than others.

Another strength is that the system can recommend songs from different genres when their other musical characteristics match the user's preferences.

---

## 6. Limitations and Bias

The system may over-prioritize genre and mood because together they account for 60% of the original scoring algorithm. During the conflicting preferences test, Broken Promises ranked first despite having much lower energy and a slower tempo than the user's preferences. This demonstrates that categorical matches can outweigh significant numerical differences. The small dataset and preference-based scoring may also create filter bubbles by repeatedly recommending similar music. Additionally, the system does not learn from listening history, likes, or skips.

---

## 7. Evaluation

I evaluated the recommender using four different user profiles:

| Profile | Genre | Mood | Energy | Tempo | Top Recommendation | Score |
|---|---|---|---|---|---|---|
| High-Energy Pop | Pop | Happy | 0.8 | 120 | Sunrise City | 9.92 |
| Chill Lofi | Lofi | Chill | 0.4 | 80 | Midnight Coding | 9.92 |
| Intense Rock | Rock | Intense | 0.9 | 150 | Storm Runner | 9.94 |
| Conflicting Preferences | R&B | Sad | 0.9 | 140 | Broken Promises | 7.36 |

### Profile Comparisons

**High-Energy Pop vs. Chill Lofi:** The pop profile recommended happier and more energetic songs, while the lofi profile recommended slower and more relaxing music.

**High-Energy Pop vs. Intense Rock:** Both profiles preferred energetic music, but their different genres and moods caused different songs to rank first. Gym Hero appeared in both recommendation lists because of its high energy.

**High-Energy Pop vs. Conflicting Preferences:** The pop profile produced a strong overall match, while the conflicting profile prioritized R&B and sad music despite differences in energy and tempo.

**Chill Lofi vs. Intense Rock:** These profiles produced very different recommendations because their preferred energy levels, tempos, genres, and moods were different.

**Chill Lofi vs. Conflicting Preferences:** Both profiles included slower songs among their recommendations, but for different reasons. Chill Lofi specifically requested lower energy, while the conflicting profile received a slower song because of its matching genre and mood.

**Intense Rock vs. Conflicting Preferences:** Both profiles requested high energy and fast tempos. However, their genre and mood preferences caused different songs to rank first.

### Weight-Shift Experiment

I reduced the genre weight from 3.0 to 1.5 and increased the energy weight from 2.0 to 4.0. The maximum possible score temporarily increased from 10.0 to 10.5.

The highest-ranked song remained unchanged for all four profiles. However, several lower-ranked recommendations changed.

For the Chill Lofi profile, Spacewalk Thoughts moved from fourth to third place. For the conflicting preferences profile, Golden Hour dropped out of the top five and Storm Runner entered the recommendations.

This experiment demonstrated that feature weights directly influence recommendation rankings. Increasing the importance of energy allowed songs from other genres to become more competitive. However, the results were not necessarily more accurate because musical preferences are subjective.

After completing the experiment, I restored the original weights and verified that both starter tests passed.

---

## 8. Future Work

Future improvements could include:

- Expanding the dataset with more songs and artists.
- Supporting multiple favorite genres and moods.
- Allowing users to customize feature weights.
- Incorporating valence, danceability, and acousticness into the command-line scoring algorithm.
- Learning from listening history, likes, and skips.
- Improving recommendation diversity to reduce filter bubbles.
- Collecting real user feedback to evaluate recommendation accuracy.

---


## 9. Personal Reflection

My biggest learning moment during this project was understanding how a recommendation system can turn musical preferences into numerical scores. Before this project, I did not realize how much the importance of individual features could influence the final recommendations.

Using AI helped me understand recommendation systems, expand my dataset, implement Python functions, and troubleshoot errors. However, I still needed to double-check the generated code by running tests and examining the actual output. For example, I encountered an import error and indentation errors that needed to be corrected before the program could run successfully.

What surprised me most was that a simple weighted scoring algorithm could produce recommendations that felt personalized without training a machine learning model. During my weight-shift experiment, I discovered that increasing the importance of energy changed the rankings and allowed songs from different genres to become more competitive.

If I continued developing this project, I would expand the music catalog, create a more interactive user interface, and incorporate listening history, likes, and skips. I would also explore combining content-based filtering with collaborative filtering to create a more personalized recommendation system.