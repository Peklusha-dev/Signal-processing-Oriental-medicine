import numpy as np


def fourier_analysis(signal, sampling_rate=100):
	"""
	Анализ Фурье для определения основной частоты сигнала
	"""
	# Применение оконной функции
	windowed_signal = signal * np.hanning(len(signal))

	# Быстрое преобразование Фурье
	fft_result = np.fft.fft(windowed_signal)
	frequencies = np.fft.fftfreq(len(signal), 1 / sampling_rate)

	# Анализ положительных частот
	positive_idx = frequencies > 0
	positive_freqs = frequencies[positive_idx]
	positive_amps = np.abs(fft_result[positive_idx])

	# Поиск основной частоты в диапазоне пульса (0.5-5 Гц)
	pulse_range = (positive_freqs > 0.5) & (positive_freqs < 5)
	if np.any(pulse_range):
		main_freq_idx = np.argmax(positive_amps[pulse_range])
		main_frequency = positive_freqs[pulse_range][main_freq_idx]
	else:
		main_freq_idx = np.argmax(positive_amps)
		main_frequency = positive_freqs[main_freq_idx]

	return main_frequency


def analyze_all_signals_fourier(signals, sampling_rate=100):
	"""
	Анализ всех сигналов методом Фурье
	"""
	main_frequencies = []
	for signal in signals:
		freq = fourier_analysis(signal, sampling_rate)
		main_frequencies.append(freq)
	return main_frequencies