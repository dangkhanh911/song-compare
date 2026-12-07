from app import Song, songs
from app.audio_files import audio_file_path
import librosa
import numpy as np

def analyze_song(song: Song):
    audio_path = audio_file_path(song.youtubeId)
    
    # Load the audio file
    y, sr = librosa.load(audio_path, sr=None)

    # Analyze key
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    key_estimate = np.argmax(np.sum(chroma, axis=1))
    key_mapping = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    key_estimate = key_mapping[key_estimate]

    # Analyze tempo (BPM)
    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, _ = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr)

    # Analyze mood (simple energy-based estimate)
    energy = np.mean(librosa.feature.rms(y=y))

    result = {
        "title": song.title,
        "artist": song.artist,
        "duration_seconds": librosa.get_duration(y=y, sr=sr),
        "analysis": {
            "key": key_estimate,
            "bpm": float(tempo) if isinstance(tempo, np.float32) else (float(tempo[0]) if isinstance(tempo, np.ndarray) else tempo),
            "energy": float(energy) if isinstance(energy, np.float32) else (energy[0] if isinstance(energy, np.ndarray) else energy)
        }
    }

    return result