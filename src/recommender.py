import csv
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, asdict

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def score(self, user: UserProfile, song: Song) -> Tuple[float, List[str]]:
        user_prefs = {
            "genre": user.favorite_genre,
            "mood": user.favorite_mood,
            "energy": user.target_energy,
        }

        score, reasons = score_song(user_prefs, asdict(song))

        # Acoustic preference
        target = 1.0 if user.likes_acoustic else 0.0
        difference = abs(song.acousticness - target)

        score += 2 * max(0, 1 - difference)

        if difference <= 0.3:
            reasons.append("Matches your acoustic preference")

        return score, reasons

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        ranked_songs = sorted(
            self.songs,
            key=lambda song: self.score(user, song)[0],
            reverse=True
        )

        return ranked_songs[:max(0, k)]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        score, reasons = self.score(user, song)

        if not reasons:
            return "Limited match to your preferences"

        return ", ".join(reasons)

def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from a CSV file and convert numerical attributes."""
    songs = []

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["id"] = int(row["id"])
            row["energy"] = float(row["energy"])
            row["tempo_bpm"] = float(row["tempo_bpm"])
            row["valence"] = float(row["valence"])
            row["danceability"] = float(row["danceability"])
            row["acousticness"] = float(row["acousticness"])

            songs.append(row)

    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Calculate a song's weighted score and provide matching reasons."""
    score = 0.0
    reasons = []

    # Genre matching
    if song["genre"] == user_prefs.get("genre"):
        score += 3
        reasons.append("Matches your preferred genre")

    # Mood matching
    if song["mood"] == user_prefs.get("mood"):
        score += 3
        reasons.append("Matches your preferred mood")

    # Energy similarity
    if "energy" in user_prefs:
        difference = abs(song["energy"] - user_prefs["energy"])
        score += 2 * max(0, 1 - difference)

        if difference <= 0.2:
            reasons.append("Matches your preferred energy")

    # Tempo similarity
    if "tempo_bpm" in user_prefs:
        difference = abs(song["tempo_bpm"] - user_prefs["tempo_bpm"])
        score += 2 * max(0, 1 - difference / 100)

        if difference <= 20:
            reasons.append("Matches your preferred tempo")

    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Rank songs by score and return the top k recommendations."""
    recommendations = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)

        explanation = ", ".join(reasons)

        if not explanation:
            explanation = "Limited match to your preferences"

        recommendations.append((song, score, explanation))

    recommendations.sort(key=lambda item: item[1], reverse=True)

    return recommendations[:max(0, k)]