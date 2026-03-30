import numpy as np

def simulate_channel(n_tx=4, n_rx=4):
    """간단한 MIMO 채널 시뮬레이션"""
    H = np.random.randn(n_rx, n_tx) + 1j * np.random.randn(n_rx, n_tx)
    return H / np.sqrt(2)

if __name__ == "__main__":
    H = simulate_channel()
    print(f"Channel matrix shape: {H.shape}")
    print(f"Channel norm: {np.linalg.norm(H):.4f}")
