import numpy as np

def path_loss(distance, frequency):
    """UMi NLOS 경로 손실 모델"""
    return 28.0 + 22 * np.log10(distance) + 20 * np.log10(frequency / 1e9)
