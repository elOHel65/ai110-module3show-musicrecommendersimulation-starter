# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---


## How The System Works

Real-world music streaming platforms like Spotify use collaborative filtering and content-based filtering to recommend music. Collaborative filtering uses the listening behavior of other users, while content-based filtering uses song characteristics to find similar music.

My music recommender will use content-based filtering to recommend songs based on a user's preferred genre, mood, energy, and tempo.

### Song Features

- ID
- Title
- Artist
- Genre
- Mood
- Energy
- Tempo (BPM)

### UserProfile Features

- Preferred genre
- Preferred mood
- Preferred energy
- Preferred tempo

### Scoring Rule (Algorithm Recipe)

- Award 3 points if the song matches the user's preferred genre.
- Award 3 points if the song matches the user's preferred mood.
- Award up to 2 points based on energy similarity.
- Award up to 2 points based on tempo similarity.

Energy similarity is calculated as:

`2 * max(0, 1 - abs(song_energy - target_energy))`

Tempo similarity is calculated as:

`2 * max(0, 1 - abs(song_tempo - target_tempo) / 100)`

The maximum possible score is 10 points when all four preferences are provided. Songs that are closer to the user's preferences receive higher scores.

The object-oriented recommender uses acoustic similarity instead of tempo to support the starter UserProfile class.



The recommender will sort songs from highest to lowest score and return the songs that best match the user's preferences.

---

## Getting Started
### Potential Biases

My recommendation system may prioritize songs that match a user's preferred genre and mood while overlooking songs from other genres that have similar musical characteristics. The small dataset also limits the diversity of recommendations. Additionally, the system does not learn from listening history, likes, or skips, which means it cannot automatically adapt as a user's musical preferences change.

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

The recommender was tested with the following user preferences:

- Genre: pop
- Mood: happy
- Energy: 0.8
- Tempo: 120 BPM

Terminal output:

```
Loaded songs: 20

Top recommendations:

Sunrise City - Score: 9.92
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

Rooftop Lights - Score: 6.84
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

Gym Hero - Score: 6.50
Because: Matches your preferred genre, Matches your preferred energy, Matches your preferred tempo

Luna Bailando - Score: 3.74
Because: Matches your preferred energy, Matches your preferred tempo

Night Drive Loop - Score: 3.70
Because: Matches your preferred energy, Matches your preferred tempo
```

Sunrise City received the highest score because it closely matched
all four user preferences. The results demonstrate that the system
successfully scores, ranks, and explains its recommendations.

---

## Experiments You Tried

Loaded songs: 20

============================================================
User Profile: High-Energy Pop
Preferences: {'genre': 'pop', 'mood': 'happy', 'energy': 0.8, 'tempo_bpm': 120}
============================================================

1. Sunrise City
Score: 9.92/10
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

2. Rooftop Lights
Score: 6.84/10
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

3. Gym Hero
Score: 6.50/10
Because: Matches your preferred genre, Matches your preferred energy, Matches your preferred tempo

4. Luna Bailando
Score: 3.74/10
Because: Matches your preferred energy, Matches your preferred tempo

5. Night Drive Loop
Score: 3.70/10
Because: Matches your preferred energy, Matches your preferred tempo

============================================================
User Profile: Chill Lofi
Preferences: {'genre': 'lofi', 'mood': 'chill', 'energy': 0.4, 'tempo_bpm': 80}
============================================================

1. Midnight Coding
Score: 9.92/10
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

2. Library Rain
Score: 9.74/10
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

3. Focus Flow
Score: 7.00/10
Because: Matches your preferred genre, Matches your preferred energy, Matches your preferred tempo

4. Spacewalk Thoughts
Score: 6.36/10
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

5. Coffee Shop Stories
Score: 3.74/10
Because: Matches your preferred energy, Matches your preferred tempo

============================================================
User Profile: Intense Rock
Preferences: {'genre': 'rock', 'mood': 'intense', 'energy': 0.9, 'tempo_bpm': 150}
============================================================

1. Storm Runner
Score: 9.94/10
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

2. Underground Pulse
Score: 6.78/10
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

3. Gym Hero
Score: 6.58/10
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

4. Electric Horizon
Score: 3.66/10
Because: Matches your preferred energy, Matches your preferred tempo

5. Luna Bailando
Score: 3.46/10
Because: Matches your preferred energy

============================================================
User Profile: Conflicting Preferences
Preferences: {'genre': 'rnb', 'mood': 'sad', 'energy': 0.9, 'tempo_bpm': 140}
============================================================

1. Broken Promises
Score: 7.36/10
Because: Matches your preferred genre, Matches your preferred mood

2. Golden Hour
Score: 5.06/10
Because: Matches your preferred genre

3. Electric Horizon
Score: 3.86/10
Because: Matches your preferred energy, Matches your preferred tempo

4. Gym Hero
Score: 3.78/10
Because: Matches your preferred energy, Matches your preferred tempo

5. Underground Pulse
Score: 3.78/10
Because: Matches your preferred energy, Matches your preferred tempo

### Experiment 2: Weight Shift

For this experiment, I reduced the genre weight from 3.0 to 1.5 and increased the energy weight from 2.0 to 4.0. The mood and tempo weights remained unchanged. This increased the maximum possible score from 10.0 to 10.5.

The experiment showed that changing feature weights can influence the ranking of songs. For the Chill Lofi profile, Spacewalk Thoughts moved from fourth to third place. For the conflicting preferences profile, Golden Hour dropped out of the top five, while Storm Runner entered the recommendations.

Although the highest-ranked songs remained unchanged, increasing the energy weight allowed songs from different genres to become more competitive. The experimental results were different, but not necessarily more accurate, because musical preferences are subjective.


## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this




