import numpy as np

def path_loss(distance, frequency, model="3gpp"):
    """경로 손실 계산 (모델 선택 가능)"""
    freq_ghz = frequency / 1e9
    if model == "3gpp":
        return 32.4 + 20 * np.log10(freq_ghz) + 30 * np.log10(distance)
    elif model == "umi":
        return 28.0 + 22 * np.log10(distance) + 20 * np.log10(freq_ghz)
    else:
        raise ValueError(f"Unknown model: {model}")
