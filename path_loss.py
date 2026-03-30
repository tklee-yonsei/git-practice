import numpy as np

def free_space_path_loss(distance_m, frequency_hz):
    """자유 공간 경로 손실 계산 (Friis)"""
    c = 3e8
    wavelength = c / frequency_hz
    fspl = (4 * np.pi * distance_m / wavelength) ** 2
    return 10 * np.log10(fspl)

if __name__ == "__main__":
    distances = [100, 500, 1000, 5000]
    freq = 3.5e9  # 3.5 GHz (5G NR)
    for d in distances:
        pl = free_space_path_loss(d, freq)
        print(f"Distance: {d:>5}m → Path Loss: {pl:.1f} dB")
