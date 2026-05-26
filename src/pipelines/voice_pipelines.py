from resemblyzer import VoiceEncoder, preprocess_wav
import numpy as np
import io
import librosa
import streamlit as st

@st.cache_resource
def load_voice_encoder():
    return VoiceEncoder()

def get_voice_embedding(audio_bytes):
    try:
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=160000)
        wav = preprocess_wav(audio)
        embedding = encoder.embed_utterance(wav)
        return embedding.tolist()
    except Exception as e:
        st.error('voice recog error')
        return None
    
def identity_speaker(new_embedding, candidate_dict, threshold=0.65):
    if new_embedding is None or not candidate_dict:
        return None, 0.0
    
    best_sid = None
    best_score = -1.0

    for sid, stored_embedding in candidate_dict.items():
        if stored_embedding:
            similarity = np.dot(new_embedding, stored_embedding)
            if similarity> best_score:
                best_score= similarity
                best_id = id
    
    if best_score >= threshold:
        return best_sid, best_score
    
    return None, best_score


def process_bulk_audio(audio_bytes, candidate_dict, threshold=0.65):

    try:
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        segements = librosa.effects.split(audio, top_db=30) # top_db is for noise, voice sensitivity 

        
        identity_results = {}

        for start, end in segements:
            if (end-start) < sr * 0.5:
                continue
            segement_audio = audio[start:end]
            wav = preprocess_wav(segement_audio)
            embedding = encoder.embed_utterance(wav)

            sid, score = identity_speaker(embedding, candidate_dict, threshold)

            if sid:
                if sid not in identity_speaker or score > identity_results[sid]:
                    identity_results[sid] =score

        return identity_results
    except Exception as e:
        st.error('Bulk process error')
        return {}

