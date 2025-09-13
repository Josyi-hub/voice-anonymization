import librosa
import soundfile as sf
import numpy as np
import os

def anonymize_voice_pitch(input_path, output_path, pitch_steps):
    try:
        print(f"Loading file: {input_path}")

        y, sr = librosa.load(input_path, sr=None)


        print(f"Changing pitch by {pitch_steps} semitones...")
        y_shifted = librosa.effects.pitch_shift(y=y, sr=sr, n_steps=pitch_steps)

        print(f"Saving anonymized file: {output_path}")
        sf.write(output_path, y_shifted, sr)

        print("Anonymization completed successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    
    input_audio = "audio/audio_1.wav"
    output_folder = "audio_anonymized"

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)


    output_audio_grave = os.path.join(output_folder, "voix_grave.wav")
    anonymize_voice_pitch(input_audio, output_audio_grave, pitch_steps=-4.0)

    output_audio_aigue = os.path.join(output_folder, "voix_aigue.wav")
    anonymize_voice_pitch(input_audio, output_audio_aigue, pitch_steps=8.0)