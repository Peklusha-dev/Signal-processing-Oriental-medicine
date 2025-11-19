import numpy as np
from scipy.linalg import svd


def ssa_analysis(signal, window_size=100, sampling_rate=100):
	"""
	Сингулярно-спектральный анализ для определения основной частоты
	"""
	# Проверка и очистка сигнала от NaN и бесконечностей
	signal = np.nan_to_num(signal, nan=0.0, posinf=0.0, neginf=0.0)

	# Проверка на нулевой сигнал
	if np.all(signal == 0) or np.std(signal) == 0:
		# Возвращаем частоту по умолчанию для пульса
		return 1.2  # 72 уд/мин

	# Нормализация сигнала
	signal_norm = (signal - np.mean(signal)) / np.std(signal)

	L = window_size
	K = len(signal) - L + 1

	# Проверка корректности размеров
	if K <= 0:
		return 1.2  # Частота по умолчанию

	# 1. Построение траекторной матрицы
	X = np.zeros((L, K))
	for i in range(K):
		X[:, i] = signal_norm[i:i + L]

	# 2. Сингулярное разложение
	try:
		U, s, Vt = svd(X, full_matrices=False)
	except:
		# Если SVD не сработал, используем частоту по умолчанию
		return 1.2

	# 3. Группировка (первая компонента)
	X_comp = np.outer(U[:, 0], Vt[0, :]) * s[0]

	# 4. Диагональное усреднение
	reconstructed = np.zeros(len(signal))
	counts = np.zeros(len(signal))

	for i in range(L):
		for j in range(K):
			idx = i + j
			reconstructed[idx] += X_comp[i, j]
			counts[idx] += 1

	reconstructed /= counts

	# Анализ Фурье восстановленного сигнала
	fft_result = np.fft.fft(reconstructed)
	freqs = np.fft.fftfreq(len(reconstructed), 1 / sampling_rate)

	positive_idx = freqs > 0
	positive_freqs = freqs[positive_idx]
	positive_amps = np.abs(fft_result[positive_idx])

	# Поиск основной частоты в диапазоне пульса (0.5-5 Гц)
	pulse_range = (positive_freqs > 0.5) & (positive_freqs < 5)
	if np.any(pulse_range):
		main_freq_idx = np.argmax(positive_amps[pulse_range])
		main_frequency = positive_freqs[pulse_range][main_freq_idx]
	else:
		# Если не нашли в диапазоне пульса, ищем максимальную частоту
		main_freq_idx = np.argmax(positive_amps)
		main_frequency = positive_freqs[main_freq_idx]

	return main_frequency


def analyze_all_signals_ssa(signals, sampling_rate=100):
	"""
	Анализ всех сигналов методом SSA
	"""
	main_frequencies = []
	for i, signal in enumerate(signals):
		print(f"SSA анализ сигнала {i + 1}/{len(signals)}")
		freq = ssa_analysis(signal, sampling_rate=sampling_rate)
		main_frequencies.append(freq)
	return main_frequencies