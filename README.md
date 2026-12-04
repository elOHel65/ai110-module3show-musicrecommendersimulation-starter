# Music Recommender Simulation — VibeFinder 1.0

## Project Summary

VibeFinder is a Python-based music recommendation system that uses content-based filtering to recommend songs based on a user's musical preferences.

The system loads a catalog of 20 songs, calculates weighted similarity scores, ranks songs, and explains why each song was recommended.

This project demonstrates how recommendation systems use data and mathematical rules to generate personalized suggestions.

---

## How The System Works

Real-world recommendation systems use collaborative filtering and content-based filtering. Collaborative filtering uses patterns in user behavior, while content-based filtering uses song characteristics.

My recommender focuses on content-based filtering.

### Song Features

- ID
- Title
- Artist
- Genre
- Mood
- Energy
- Tempo (BPM)
- Valence
- Danceability
- Acousticness

### User Preferences

- Preferred genre
- Preferred mood
- Preferred energy
- Preferred tempo

The object-oriented UserProfile also supports acoustic preferences instead of tempo.

### Scoring Rule (Algorithm Recipe)

| Feature | Maximum Points |
|---|---:|
| Genre match | 3 |
| Mood match | 3 |
| Energy similarity | 2 |
| Tempo similarity | 2 |
| Total | 10 |

Energy similarity:

`2 * max(0, 1 - abs(song_energy - target_energy))`

Tempo similarity:

`2 * max(0, 1 - abs(song_tempo - target_tempo) / 100)`

Songs receive higher scores when their characteristics are closer to the user's preferences.

### Ranking Rule

The system scores every song, sorts the songs from highest to lowest score, and returns the top five recommendations with explanations.

### Data Flow

User Preferences -> Load CSV -> Score Songs -> Rank Songs -> Top 5 Recommendations

### Potential Biases

Genre and mood account for 60% of the original scoring algorithm. This may cause the system to overlook songs that match a user's energy and tempo preferences but belong to different genres.

---

## Getting Started

### Setup

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m src.main
```

### Running Tests

```bash
python -m pytest -v
```

Both starter tests passed during development.

---

## Sample Recommendation Output

The High-Energy Pop profile uses pop, happy, 0.8 energy, and 120 BPM as its preferences.

```text
Sunrise City - Score: 9.92/10
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

Rooftop Lights - Score: 6.84/10
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

Gym Hero - Score: 6.50/10
Because: Matches your preferred genre, Matches your preferred energy, Matches your preferred tempo

Luna Bailando - Score: 3.74/10
Because: Matches your preferred energy, Matches your preferred tempo

Night Drive Loop - Score: 3.70/10
Because: Matches your preferred energy, Matches your preferred tempo
```

Sunrise City ranked first because it closely matched all four user preferences.

---

## Experiments You Tried

### Experiment 1: Baseline User Profiles

I tested four profiles: High-Energy Pop, Chill Lofi, Intense Rock, and Conflicting Preferences.

```text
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
```

### Experiment 2: Weight Shift

I reduced the genre weight from 3.0 to 1.5 and increased the energy weight from 2.0 to 4.0. The mood and tempo weights remained unchanged.

The maximum possible score temporarily increased from 10.0 to 10.5.

```text
Loaded songs: 20

============================================================
User Profile: High-Energy Pop
Preferences: {'genre': 'pop', 'mood': 'happy', 'energy': 0.8, 'tempo_bpm': 120}
============================================================

1. Sunrise City
Score: 10.38/10.5
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

2. Rooftop Lights
Score: 8.76/10.5
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

3. Gym Hero
Score: 6.74/10.5
Because: Matches your preferred genre, Matches your preferred energy, Matches your preferred tempo

4. Night Drive Loop
Score: 5.60/10.5
Because: Matches your preferred energy, Matches your preferred tempo

5. Luna Bailando
Score: 5.58/10.5
Because: Matches your preferred energy, Matches your preferred tempo

============================================================
User Profile: Chill Lofi
Preferences: {'genre': 'lofi', 'mood': 'chill', 'energy': 0.4, 'tempo_bpm': 80}
============================================================

1. Midnight Coding
Score: 10.38/10.5
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

2. Library Rain
Score: 10.14/10.5
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

3. Spacewalk Thoughts
Score: 8.12/10.5
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

4. Focus Flow
Score: 7.50/10.5
Because: Matches your preferred genre, Matches your preferred energy, Matches your preferred tempo

5. Coffee Shop Stories
Score: 5.68/10.5
Because: Matches your preferred energy, Matches your preferred tempo

============================================================
User Profile: Intense Rock
Preferences: {'genre': 'rock', 'mood': 'intense', 'energy': 0.9, 'tempo_bpm': 150}
============================================================

1. Storm Runner
Score: 10.42/10.5
Because: Matches your preferred genre, Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

2. Underground Pulse
Score: 8.66/10.5
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

3. Gym Hero
Score: 8.52/10.5
Because: Matches your preferred mood, Matches your preferred energy, Matches your preferred tempo

4. Electric Horizon
Score: 5.52/10.5
Because: Matches your preferred energy, Matches your preferred tempo

5. Luna Bailando
Score: 5.42/10.5
Because: Matches your preferred energy

============================================================
User Profile: Conflicting Preferences
Preferences: {'genre': 'rnb', 'mood': 'sad', 'energy': 0.9, 'tempo_bpm': 140}
============================================================

1. Broken Promises
Score: 6.66/10.5
Because: Matches your preferred genre, Matches your preferred mood

2. Electric Horizon
Score: 5.72/10.5
Because: Matches your preferred energy, Matches your preferred tempo

3. Storm Runner
Score: 5.72/10.5
Because: Matches your preferred energy, Matches your preferred tempo

4. Gym Hero
Score: 5.72/10.5
Because: Matches your preferred energy, Matches your preferred tempo

5. Underground Pulse
Score: 5.66/10.5
Because: Matches your preferred energy, Matches your preferred tempo
```

### Experiment Findings

The top-ranked song remained unchanged for all four profiles, but several lower-ranked recommendations changed.

For Chill Lofi, Spacewalk Thoughts moved from fourth to third place. For Conflicting Preferences, Golden Hour dropped out of the top five and Storm Runner entered the recommendations.

Increasing the energy weight made songs from different genres more competitive. However, the results were not necessarily more accurate because musical preferences are subjective.

After the experiment, I restored the original scoring weights and verified that both starter tests passed.

---

## Limitations and Risks

- The dataset contains only 20 fictional songs.
- The system does not analyze actual audio or lyrics.
- Genre and mood may receive too much importance.
- The recommender does not learn from listening history.
- Some musical genres are underrepresented.
- The system may create filter bubbles by favoring similar songs.

---

## Reflection

This project helped me understand how recommendation systems use song characteristics and user preferences to generate personalized results. I learned how weighted scoring and ranking algorithms can produce recommendations without training a machine learning model.

Using AI helped me generate data, implement functions, troubleshoot Python errors, and evaluate the scoring logic. Running tests and examining the terminal output helped me verify the generated code.

The weight-shift experiment demonstrated that changing the importance of individual features can influence recommendations. In the future, I would expand the dataset, support more user preferences, and explore collaborative filtering.

For additional evaluation details, limitations, and personal reflection, see the [Model Card](model_card.md).
