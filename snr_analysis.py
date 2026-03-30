import numpy as np

def analyze_snr(channel_matrix, noise_power=1.0):
    """SNR 분석"""
    signal_power = np.linalg.norm(channel_matrix) ** 2
    snr = signal_power / noise_power
    snr_db = 10 * np.log10(snr)
    return {"snr_linear": snr, "snr_db": snr_db}

if __name__ == "__main__":
    H = np.random.randn(4, 4) + 1j * np.random.randn(4, 4)
    result = analyze_snr(H)
    print(f"SNR: {result[\"snr_db\"]:.1f} dB")
