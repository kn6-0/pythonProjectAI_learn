print('для работы этой программы требуется модуль pandas\n')
import pandas as pd
import numpy as np
import sys

print('='*40)
print('редактор .csv файла')
print('='*40)

filepath = 'data.csv'
data = pd.read_csv(filepath, delimiter=';')

funcs = f"редактор .csv файла. выберите действие:\n"+f"1 - просмотр датасета\n"+f"2 - изменить ячейку\n"+f"3 - удалить ячейку (заменится на None)\n"+f"4 - добавить ячейку\n"+f"5 - сохранить изменения\n"+f"6 - посчитать среднее арифметическое столбца\n"+f"7 - посчитать медиану столбца\n"+f"8 - посчитать дисперсию столбца\n"+f"0 - выход\n"+f">>> "

def action():
    global data
    inp = input(funcs)
    if inp == '1':
        print(data)
        print(f'файл: {filepath}')
    elif inp == '2':
        print('введите строку (первая это 0)')
        row_num = int(input('>>> '))
        print('введите столбец (первый это 0)')
        col_num = int(input('>>> '))
        print(f'введите значение, которое должно быть в этой ячейке ({row_num}, {col_num})')
        val = input('>>> ')
        data.iloc[row_num, col_num] = val
        print(f'ячейка [{row_num}, {col_num}] изменена на "{val}"')
    elif inp == '3':
        print('введите строку (первая это 0)')
        row_num = int(input('>>> '))
        print('введите столбец (первый это 0)')
        col_num = int(input('>>> '))
        data.iloc[row_num, col_num] = None
        print(f'ячейка [{row_num}, {col_num}] удалена (заменена на None)')
    elif inp == '4':
        print('введите номер строки (первая это 0)')
        row_num = int(input('>>> '))
        print('введите номер столбца (первый это 0)')
        col_num = int(input('>>> '))
        print(f'введите значение, которое должно быть в этой ячейке ({row_num}, {col_num})')
        val = input('>>> ')

        print(f"Текущий размер: {data.shape[0]} строк × {data.shape[1]} столбцов")

        if row_num >= data.shape[0]:
            rows_to_add = row_num - data.shape[0] + 1
            for _ in range(rows_to_add):
                new_row = {col: None for col in data.columns}
                data = pd.concat([data, pd.DataFrame([new_row])], ignore_index=True)
        if col_num >= data.shape[1]:
            cols_to_add = col_num - data.shape[1] + 1
            for i in range(cols_to_add):
                data[f'column_{data.shape[1]}'] = None
        print(f"Новый размер: {data.shape[0]} строк × {data.shape[1]} столбцов")
        data.iloc[row_num, col_num] = val
        print(f'ячейка [{row_num}, {col_num}] обновлена со значением "{val}"')
    elif inp == '5':
        data.to_csv(filepath, index=False, encoding='utf-8')
        print(f'изменения сохранены в {filepath}')
    elif inp == '6':
        print('введите название столбца')
        col_name = input('>>> ')
        lst = data[col_name].tolist()
        mean = np.mean(lst)
        print(f'среднее арифметическое столбца {col_name}:\n{mean}')
    elif inp == '7':
        print('введите название столбца')
        col_name = input('>>> ')
        lst = data[col_name].tolist()
        median = np.median(lst)
        print(f'медиана столбца {col_name}:\n{median}')
    elif inp == '8':
        print('введите название столбца')
        col_name = input('>>> ')
        lst = data[col_name].tolist()
        var = np.mean(lst)
        print(f'дисперсия столбца {col_name}:\n{var}')
    elif inp == '0':
        print('до свидания!')
        sys.exit()
    elif inp == '':
        pass
    else:
        print('! неизвестная команда !')

while True:
    try:
        action()
    except Exception as e:
        print(f'ошибка: {e}')
