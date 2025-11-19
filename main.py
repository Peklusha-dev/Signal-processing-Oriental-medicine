import numpy as np
from file_reader import read_all_data
from fourier_analysis import analyze_all_signals_fourier
from ssa_analysis import analyze_all_signals_ssa
from visualization import plot_comparison, print_statistics, plot_signal_example
import matplotlib.pyplot as plt
import os


def main():
	"""
    Главная функция лабораторной работы №1
    """
	print("Лабораторная работа №1: Преобразование Фурье и SSA анализ пульсового сигнала")
	print("=" * 70)

	# 1. Чтение всех данных из текущей директории
	print("1. Чтение данных...")
	signals_data = read_all_data()

	if not signals_data:
		print("Ошибка: не удалось загрузить данные")
		return

	print(f"Успешно загружено {len(signals_data)} сигналов")

	# Извлекаем только сигналы для анализа
	signals = [data['signal'] for data in signals_data]
	filenames = [data['filename'] for data in signals_data]
	measured_pulse_rates = [data['pulse_rate_measured'] for data in signals_data]

	# 2. Показываем пример сигнала
	print("\n2. Визуализация примеров сигналов...")
	if signals_data:
		plot_signal_example(signals_data[0])

	# 3. Анализ Фурье
	print("\n3. Анализ Фурье...")
	fourier_frequencies = analyze_all_signals_fourier(signals)
	fourier_pulse_rates = [freq * 60 for freq in fourier_frequencies]  # Переводим в уд/мин

	# 4. SSA анализ
	print("\n4. SSA анализ...")
	ssa_frequencies = analyze_all_signals_ssa(signals)
	ssa_pulse_rates = [freq * 60 for freq in ssa_frequencies]  # Переводим в уд/мин

	# 5. Вывод результатов
	print("\n5. Результаты анализа:")
	print_comparison_table(filenames, measured_pulse_rates, fourier_frequencies,
	                       fourier_pulse_rates, ssa_frequencies, ssa_pulse_rates)

	# 6. Визуализация
	print("\n6. Построение графиков...")
	plot_comparison(fourier_frequencies, ssa_frequencies, "results/comparison_plot.png")

	# 7. Статистика
	print_statistics(fourier_frequencies, ssa_frequencies)

	# 8. Сохранение результатов
	save_detailed_results(signals_data, fourier_frequencies, ssa_frequencies)

	print("\nАнализ завершен успешно!")


def print_comparison_table(filenames, measured_rates, fourier_freqs, fourier_rates, ssa_freqs, ssa_rates):
	"""
    Вывод таблицы сравнения результатов
    """
	print("\nСравнение методов анализа:")
	print("Файл\t\tИзмеренная ЧСС\tФурье (Гц)\tФурье (уд/мин)\tSSA (Гц)\tSSA (уд/мин)")
	print("-" * 90)

	for i, (fname, measured, f_freq, f_rate, s_freq, s_rate) in enumerate(
		zip(filenames, measured_rates, fourier_freqs, fourier_rates, ssa_freqs, ssa_rates)):
		measured_str = f"{measured:.1f}" if measured is not None else "N/A"
		print(f"{fname}\t{measured_str}\t\t{f_freq:.3f}\t\t{f_rate:.1f}\t\t{s_freq:.3f}\t\t{s_rate:.1f}")


def save_detailed_results(signals_data, fourier_freqs, ssa_freqs):
	"""
    Сохранение подробных результатов в файл
    """
	with open("results/detailed_results.txt", "w", encoding="utf-8") as f:
		f.write("Лабораторная работа №1: Анализ пульсовых сигналов\n")
		f.write("=" * 70 + "\n")
		f.write("Файл\t\tИзм.ЧСС\tСАД\tДАД\tФурье(Гц)\tФурье(уд/мин)\tSSA(Гц)\tSSA(уд/мин)\n")
		f.write("-" * 90 + "\n")

		for i, data in enumerate(signals_data):
			f_freq = fourier_freqs[i]
			s_freq = ssa_freqs[i]
			f_rate = f_freq * 60
			s_rate = s_freq * 60

			measured_str = f"{data['pulse_rate_measured']:.1f}" if data['pulse_rate_measured'] else "N/A"
			systolic_str = f"{data['systolic_bp']}" if data['systolic_bp'] else "N/A"
			diastolic_str = f"{data['diastolic_bp']}" if data['diastolic_bp'] else "N/A"

			f.write(f"{data['filename']}\t{measured_str}\t{systolic_str}\t{diastolic_str}\t"
			        f"{f_freq:.4f}\t\t{f_rate:.1f}\t\t{s_freq:.4f}\t\t{s_rate:.1f}\n")

	print("\nПодробные результаты сохранены в файл 'detailed_results.txt'")


if __name__ == "__main__":
	main()