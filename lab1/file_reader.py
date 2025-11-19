import numpy as np
from struct import unpack
import os
import pandas as pd
import glob


def read_pulse_signal(filename):
	"""
	Чтение пульсового сигнала из файла (2-байтовое кодирование)
	"""
	try:
		with open(filename, 'rb') as F:
			# Читаем весь файл (20000 байт = 10000 значений по 2 байта)
			file_size = os.path.getsize(filename)
			num_values = file_size // 2
			signal = np.array(unpack(f'{num_values}H', F.read()))
		return signal
	except Exception as e:
		print(f"Ошибка чтения файла {filename}: {e}")
		return None


def load_medical_data(excel_file=None):
	"""
	Загрузка медицинских данных из Excel или создание из имен файлов
	"""
	medical_data = {}

	if excel_file and os.path.exists(excel_file):
		# Если есть Excel файл с медицинскими данными
		try:
			df = pd.read_excel(excel_file)
			for _, row in df.iterrows():
				filename = str(row['Имя файла']).strip()
				medical_data[filename] = {
					'systolic_bp': row.get('Адс', None),
					'diastolic_bp': row.get('Адд', None),
					'pulse_rate_measured': row.get('Чсс', None),
					'temperature': row.get('Температура тела', None),
					'ph': row.get('pH мочи', None)
				}
			print(f"Загружены медицинские данные для {len(medical_data)} файлов")
		except Exception as e:
			print(f"Ошибка загрузки Excel: {e}")

	return medical_data


def read_all_data(data_folder="АД Дудин"):
	"""
	Основная функция загрузки всех данных из указанной папки
	"""
	print(f"Поиск файлов с сигналами в папке: {data_folder}")

	# Проверяем существование папки
	if not os.path.exists(data_folder):
		print(f"Ошибка: папка '{data_folder}' не найдена!")
		print("Доступные папки в текущей директории:")
		for item in os.listdir('..'):
			if os.path.isdir(item):
				print(f"  - {item}")
		return []

	# Ищем все файлы начинающиеся с 'd' и содержащие цифры
	signal_files = []
	for file in os.listdir(data_folder):
		if file.startswith('d') and file[1:].lstrip('0').isdigit():
			signal_files.append(file)

	# Если не нашли файлы, попробуем более широкий поиск
	if not signal_files:
		print("Расширенный поиск файлов...")
		for file in os.listdir(data_folder):
			if file.startswith('d'):
				signal_files.append(file)
				print(f"Найден файл: {file}")

	# Сортируем файлы по числовой части
	def extract_number(filename):
		# Извлекаем числа из имени файла
		num_str = ''.join(filter(str.isdigit, filename))
		return int(num_str) if num_str else 0

	signal_files.sort(key=extract_number)

	print(f"Найдено {len(signal_files)} сигнальных файлов")

	# Загружаем медицинские данные
	medical_data = load_medical_data()

	signals_data = []
	for filename in signal_files:
		full_path = os.path.join(data_folder, filename)
		signal = read_pulse_signal(full_path)
		if signal is not None:
			# Получаем медицинские данные для этого файла
			file_key = filename
			med_info = medical_data.get(file_key, {})

			signals_data.append({
				'filename': filename,
				'signal': signal,
				'pulse_rate_measured': med_info.get('pulse_rate_measured', None),
				'systolic_bp': med_info.get('systolic_bp', None),
				'diastolic_bp': med_info.get('diastolic_bp', None),
				'temperature': med_info.get('temperature', None),
				'ph': med_info.get('ph', None)
			})
			print(f"Загружен {filename} ({len(signal)} отсчетов)")

	if not signals_data:
		print("Файлы не найдены! Содержимое папки:")
		for item in os.listdir(data_folder):
			print(f"  - {item}")

	return signals_data