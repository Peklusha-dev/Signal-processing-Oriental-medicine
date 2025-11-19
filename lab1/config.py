# Конфигурация программы
import os

# Параметры сигнала
SAMPLING_RATE = 100  # Частота дискретизации 100 Гц
SIGNAL_LENGTH = 10000  # Длина сигнала в отсчетах

# Пути к файлам
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_FILE = os.path.join(CURRENT_DIR, "АД Дудин.xls")

# Параметры анализа
FOURIER_MIN_FREQ = 0.5  # Минимальная частота для анализа (Гц)
FOURIER_MAX_FREQ = 5.0  # Максимальная частота для анализа (Гц)
SSA_WINDOW_SIZE = 100   # Размер окна для SSA