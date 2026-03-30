import numpy as np

def path_loss(distance, frequency):
    """3GPP 경로 손실 모델"""
    return 32.4 + 20 * np.log10(frequency / 1e9) + 30 * np.log10(distance)
