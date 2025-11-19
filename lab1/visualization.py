import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def plot_signal_example(signal_data):
    """
    Визуализация примера сигнала с медицинской информацией
    """
    signal = signal_data['signal']
    filename = signal_data['filename']
    pulse_rate = signal_data['pulse_rate_measured']

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

    # Первые 5 секунд сигнала
    sampling_rate = 100
    t_short = np.arange(500) / sampling_rate
    ax1.plot(t_short, signal[:500])
    ax1.set_title(f'Сигнал {filename} (первые 5 секунд)')
    ax1.set_xlabel('Время, с')
    ax1.set_ylabel('Амплитуда')
    ax1.grid(True)

    # Полный сигнал (усредненный для визуализации)
    # Усредняем каждые 100 отсчетов для лучшей визуализации
    downsampled = signal[::100]
    t_full = np.arange(len(downsampled)) * (len(signal) / len(downsampled)) / sampling_rate
    ax2.plot(t_full, downsampled)
    ax2.set_title(f'Сигнал {filename} (полный, усредненный)')
    ax2.set_xlabel('Время, с')
    ax2.set_ylabel('Амплитуда')
    ax2.grid(True)

    # Добавляем медицинскую информацию
    info_text = f"Файл: {filename}"
    if pulse_rate:
        info_text += f"\nИзмеренная ЧСС: {pulse_rate} уд/мин"
    if signal_data['systolic_bp']:
        info_text += f"\nАД: {signal_data['systolic_bp']}/{signal_data['diastolic_bp']}"

    plt.figtext(0.02, 0.02, info_text, fontsize=10, bbox=dict(boxstyle="round", facecolor='wheat'))

    plt.tight_layout()
    plt.show()


def plot_comparison(fourier_freqs, ssa_freqs, save_path=None):
    """
    Построение графика сравнения частот Фурье и SSA
    """
    plt.figure(figsize=(10, 8))

    # Переводим в уд/мин для лучшей интерпретации
    fourier_bpm = [f * 60 for f in fourier_freqs]
    ssa_bpm = [s * 60 for s in ssa_freqs]

    # Точечный график
    plt.scatter(fourier_bpm, ssa_bpm, alpha=0.6, s=50, label='Сигналы')

    # Линейный тренд
    slope, intercept, r_value, p_value, std_err = stats.linregress(fourier_bpm, ssa_bpm)
    x_trend = np.array([min(fourier_bpm), max(fourier_bpm)])
    y_trend = slope * x_trend + intercept
    plt.plot(x_trend, y_trend, 'r-', linewidth=2,
             label=f'Линейный тренд (R² = {r_value ** 2:.3f})')

    # Биссектриса
    bisector = np.array([min(fourier_bpm), max(fourier_bpm)])
    plt.plot(bisector, bisector, 'g--', linewidth=1.5, alpha=0.7, label='Биссектриса')

    plt.xlabel('Частота по Фурье, уд/мин')
    plt.ylabel('Частота по SSA, уд/мин')
    plt.title('Сравнение основных частот пульса: Фурье vs SSA')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Добавляем информацию о корреляции
    correlation = np.corrcoef(fourier_bpm, ssa_bpm)[0, 1]
    plt.text(0.05, 0.95, f'Корреляция: {correlation:.3f}',
             transform=plt.gca().transAxes, bbox=dict(boxstyle="round", facecolor='wheat'))

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')

    plt.show()


def print_statistics(fourier_freqs, ssa_freqs):
    """
    Вывод статистики по частотам
    """
    fourier_bpm = [f * 60 for f in fourier_freqs]
    ssa_bpm = [s * 60 for s in ssa_freqs]

    print("\n" + "=" * 50)
    print("СТАТИСТИКА АНАЛИЗА ПУЛЬСА")
    print("=" * 50)
    print(f"Количество сигналов: {len(fourier_freqs)}")

    print(f"\nФурье анализ (уд/мин):")
    print(f"  Среднее: {np.mean(fourier_bpm):.1f} ± {np.std(fourier_bpm):.1f} уд/мин")
    print(f"  Медиана: {np.median(fourier_bpm):.1f} уд/мин")
    print(f"  Диапазон: [{np.min(fourier_bpm):.1f}, {np.max(fourier_bpm):.1f}] уд/мин")

    print(f"\nSSA анализ (уд/мин):")
    print(f"  Среднее: {np.mean(ssa_bpm):.1f} ± {np.std(ssa_bpm):.1f} уд/мин")
    print(f"  Медиана: {np.median(ssa_bpm):.1f} уд/мин")
    print(f"  Диапазон: [{np.min(ssa_bpm):.1f}, {np.max(ssa_bpm):.1f}] уд/мин")

    correlation = np.corrcoef(fourier_bpm, ssa_bpm)[0, 1]
    print(f"\nКорреляция Фурье-SSA: {correlation:.3f}")

    differences = np.abs(np.array(fourier_bpm) - np.array(ssa_bpm))
    print(f"Средняя разность частот: {np.mean(differences):.1f} уд/мин")
    print(f"Максимальная разность: {np.max(differences):.1f} уд/мин")