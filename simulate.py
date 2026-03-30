import numpy as np

def simulate_channel(n_tx=4, n_rx=4):
    """간단한 MIMO 채널 시뮬레이션"""
    H = np.random.randn(n_rx, n_tx) + 1j * np.random.randn(n_rx, n_tx)
    return H / np.sqrt(2)

if __name__ == "__main__":
    H = simulate_channel()
    print(f"Channel matrix shape: {H.shape}")
    print(f"Channel norm: {np.linalg.norm(H):.4f}")

def calculate_capacity(H, snr_db=10):
    """채널 용량 계산"""
    snr = 10 ** (snr_db / 10)
    n_tx = H.shape[1]
    identity = np.eye(H.shape[0])
    capacity = np.log2(np.linalg.det(identity + (snr / n_tx) * H @ H.conj().T).real)
    return capacity
