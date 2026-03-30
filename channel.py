import numpy as np

def path_loss(distance, frequency):
    """경로 손실 계산"""
    return 20 * np.log10(distance) + 20 * np.log10(frequency) - 147.55
