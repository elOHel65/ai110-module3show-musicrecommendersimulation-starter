from src.recommender import load_songs, recommend_songs


def main() -> None:
    """Evaluate music recommendations using different user profiles."""

    songs = load_songs("data/songs.csv")
    print(f"Loaded songs: {len(songs)}")

    profiles = {
        "High-Energy Pop": {
            "genre": "pop",
            "mood": "happy",
            "energy": 0.8,
            "tempo_bpm": 120
        },
        "Chill Lofi": {
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.4,
            "tempo_bpm": 80
        },
        "Intense Rock": {
            "genre": "rock",
            "mood": "intense",
            "energy": 0.9,
            "tempo_bpm": 150
        },
        "Conflicting Preferences": {
            "genre": "rnb",
            "mood": "sad",
            "energy": 0.9,
            "tempo_bpm": 140
        }
    }

    for profile_name, user_prefs in profiles.items():

        print("\n" + "=" * 60)
        print(f"User Profile: {profile_name}")
        print(f"Preferences: {user_prefs}")
        print("=" * 60)

        recommendations = recommend_songs(
            user_prefs, songs, k=5
        )

        for rank, (song, score, explanation) in enumerate(
            recommendations, start=1
        ):
            print(f"\n{rank}. {song['title']}")
            print(f"Score: {score:.2f}/10")
            print(f"Because: {explanation}")


if __name__ == "__main__":
    main()
