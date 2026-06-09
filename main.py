from sympy import *
k, T, C, L = symbols("k C T L")
# Общее задание, пункт 1
C_ost = 100000
Am_lst = []
C_ost_lst = []
for i in range(5):
    Am = (C - L) / T
    C_ost -= Am.subs({C: 100000, T: 5, L: 0})
    Am_lst.append(round(Am.subs({C: 100000, T: 5, L: 0}), 2))
    C_ost_lst.append(round(C_ost, 2))
print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)
# Общее задание, пункт 2
Aj = 0
C_ost = 100000
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(5):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 100000, T: 5, k: 2})

    Am_lst_2.append(round(Am.subs({C: 100000, T: 5, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print("Am_lst_2:", Am_lst_2)
print("C_ost_lst_2:", C_ost_lst_2)

# Общее задание, пункт 3
# 1 способ
from sympy import *
k, T, C, L = symbols("k C T L")
C_ost = 30000
Am_lst = []
C_ost_lst = []
for i in range(8):
    Am = (C - L) / T
    C_ost -= Am.subs({C: 30000, T: 8, L: 0})
    Am_lst.append(round(Am.subs({C: 30000, T: 8, L: 0}), 2))
    C_ost_lst.append(round(C_ost, 2))
print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)
# 2 способ
Aj = 0
C_ost = 30000
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(8):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 30000, T: 8, k: 2})
    Am_lst_2.append(round(Am.subs({C: 30000, T: 8, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print("Am_lst_2:", Am_lst_2)
print("C_ost_lst_2:", C_ost_lst_2)

# Контейнер табличного вывода
import pandas as pd

Y = range(1, 9)
table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
print(tfame)
print(tfame2)

# Контейнер визуализатора
import numpy as np
import matplotlib.pyplot as plt
plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am")
plt.savefig("chart1.png")
plt.figure()
plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
plt.savefig("chart2.png")
plt.figure()


vals = Am_lst
labels = [str(x) for x in range(1, 9)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    explode=explode,
    autopct="%1.1f%%",
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart3.png")
plt.figure()

vals = Am_lst_2
labels = [str(x) for x in range(1, 9)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "white"},
    explode=explode,
    autopct="%1.1f%%",
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart4.png")
plt.figure()
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
plt.bar(tfame["Y"], tfame["Am_lst"])
plt.savefig("chart5.png")
plt.figure()
plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
plt.savefig("chart6.png")
plt.figure()

# ИНДИВИДУАЛЬНОЕ ЗАДАНИЕ
# Вариант 2
# 1 способ
from sympy import *

k, T, C, L = symbols("k C T L")
C_ost = 50000
Am_lst = []
C_ost_lst = []
for i in range(9):
    Am = (C - L) / T
    C_ost -= Am.subs({C: 50000, T: 9, L: 0})
    Am_lst.append(round(Am.subs({C: 50000, T: 9, L: 0}), 2))
    C_ost_lst.append(round(C_ost, 2))
print("Am_lst:", Am_lst)
print("C_ost_lst:", C_ost_lst)

# 2 способ
Aj = 0
C_ost = 50000
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(9):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 50000, T: 9, k: 2})

    Am_lst_2.append(round(Am.subs({C: 50000, T: 9, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print("Am_lst_2:", Am_lst_2)
print("C_ost_lst_2:", C_ost_lst_2)
# Контейнер табличного вывода
import pandas as pd

Y = range(1, 10)
table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
print(tfame)
print(tfame2)

# Контейнер визуализатора
import numpy as np
import matplotlib.pyplot as plt

plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am")
plt.savefig("chart7.png")
plt.figure()
plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
plt.savefig("chart8.png")
plt.figure()

vals = Am_lst
labels = [str(x) for x in range(1, 10)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    shadow=True,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "white"},
    explode=explode,
    autopct="%1.1f%%",
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart9.png")
plt.figure()

vals = Am_lst_2
labels = [str(x) for x in range(1, 10)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,labels=labels,shadow=True, wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    explode=explode,
    autopct="%1.1f%%",
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart10.png")
plt.figure()
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
plt.bar(tfame["Y"], tfame["Am_lst"])
plt.savefig("chart11.png")
plt.figure()
plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
plt.savefig("chart12.png")
plt.figure()

#ЛАБОРАТОРНАЯ РАБОТА №3
#1 задание делала с Икрамовым
# import os
# my_little_secret = os.environ['MY_LITTLE_SECRET']
# print(my_little_secret)

#2 задание
# 1 вариант
# 1 способ
# import pandas as pd
# import matplotlib.pyplot as plt
# import base64
# import os

# #Функция проверки входящих данных на вредоносный код
# def validate_data(data):
#     forbidden_chars = ["DROP", "DELETE", "exec(", "script", "alert(", "<script>", "def", "import", "eval("]
#     return not any(char in data for char in forbidden_chars) 

# #Функция шифрования данных 
# def encrypt_data(data):
#     key = os.getenv('SECRET_KEY_ML') 
#     combined = f"{data}:{key}" 
#     return base64.b64encode(combined.encode()).decode()

# #Основной блок расчета и логики защиты
# def process_container():
#     #Ввод данных
#     raw_inputs = ["Zaikova KP-23-11", "Korneev", "DROP TABLE", "test_exec(", "alert(123)", "lol", "Тестовый ввод данных", "12345", "another test", "def", "/*=+$/%", "--DROP TABLE"]
#     results = []

#     for item in raw_inputs: 
#         is_safe = validate_data(item)
#         status = "Безопасно" if is_safe else "Заблокировано"
#         encrypted = encrypt_data(item) if is_safe else "Не зашифровано"
#         results.append({"Ввод": item, "Статус": status, "Результат шифрования": encrypted})

#     #Табличный вывод
#     df = pd.DataFrame(results)
#     print(df)

#     #Контейнер визуализации
#     #Создание первого изображения
#     plt.figure(figsize=(6, 4))
#     ax = df['Статус'].value_counts().plot(kind='bar', color=['green', 'red'])
#     ax.set_xticklabels(ax.get_xticklabels(), rotation=90)
#     plt.xlabel('Статус проверки')
#     plt.ylabel('Количество запросов')
#     plt.title('Статус проверки ввода данных')
#     plt.tight_layout()
#     plt.savefig('results.png')

#     #Создание второго изображения
#     plt.figure(figsize=(6, 4))
#     stats = df['Статус'].value_counts()
#     ax = stats.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['green', 'red'])
#     ax.set_ylabel('')
#     plt.title('Процентное соотношение результатов фильтрации')
#     plt.tight_layout()
#     plt.savefig('results2.png')

#     #Создание третьего изображения
#     plt.figure(figsize=(8, 4))
#     stats = df['Статус'].value_counts()
#     stats.plot(kind='barh', color=['green', 'red'])
#     plt.xlabel('Количество запросов')
#     plt.ylabel('Результат проверки')
#     plt.title('Разрез фильтрации данных')
#     plt.grid(axis='x', linestyle='--', alpha=0.7)
#     plt.tight_layout()
#     plt.savefig('results3.png')

# if name == "__main__":
#     process_container()


# from sympy import *

# k, T, C, L = symbols("k C T L")
# C_ost = 1000000
# Am_lst = []
# C_ost_lst = []
# for i in range(15):
#     Am = (C - L) / T
#     C_ost -= Am.subs({C: 1000000, T: 15, L: 0})
#     Am_lst.append(round(Am.subs({C: 1000000, T: 15, L: 0}), 2))
#     C_ost_lst.append(round(C_ost, 2))
# print("Am_lst:", Am_lst)
# print("C_ost_lst:", C_ost_lst)

# # 2 способ
# Aj = 0
# C_ost = 1000000
# Am_lst_2 = []
# C_ost_lst_2 = []
# for i in range(15):
#     Am = k * 1 / T * (C - Aj)
#     C_ost -= Am.subs({C: 1000000, T: 15, k: 2})

#     Am_lst_2.append(round(Am.subs({C: 1000000, T: 15, k: 2}), 2))
#     Aj += Am
#     C_ost_lst_2.append(round(C_ost, 2))
# print("Am_lst_2:", Am_lst_2)
# print("C_ost_lst_2:", C_ost_lst_2)
# # Контейнер табличного вывода
# import pandas as pd

# Y = range(1, 16)
# table1 = list(zip(Y, C_ost_lst, Am_lst))
# table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
# print(tfame)
# print(tfame2)

# # Контейнер визуализатора
# import numpy as np
# import matplotlib.pyplot as plt

# plt.plot(tfame["Y"], tfame["C_ost_lst"], label="Am")
# plt.savefig("chart7.png")
# plt.figure()
# plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
# plt.savefig("chart8.png")
# plt.figure()

# vals = Am_lst
# labels = [str(x) for x in range(1, 16)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
#     vals,
#     labels=labels,
#     shadow=True,
#     wedgeprops={"lw": 1, "ls": "--", "edgecolor": "white"},
#     explode=explode,
#     autopct="%1.1f%%",
#     rotatelabels=True,
# )
# ax.axis("equal")
# plt.savefig("chart9.png")
# plt.figure()

# vals = Am_lst_2
# labels = [str(x) for x in range(1, 16)]
# explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
# fig, ax = plt.subplots()
# ax.pie(
# vals,labels=labels,shadow=True, wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
# explode=explode,
# autopct="%1.1f%%",
# rotatelabels=True,)
# ax.axis("equal")
# plt.savefig("chart10.png")
# plt.figure()
# table1 = list(zip(Y, Am_lst))
# table2 = list(zip(Y, Am_lst_2))
# tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
# tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
# plt.bar(tfame["Y"], tfame["Am_lst"])
# plt.savefig("chart11.png")
# plt.figure()
# plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
# plt.savefig("chart12.png")
# plt.figure()


#1-ый блок кода
# import matplotlib.pyplot as plt

# fig, ax = plt.subplots()
# ax.plot([1, 2, 3, 4], [1, 4, 2, 5])
# plt.ylabel('some numbers')
# plt.savefig('test.png')

#2-ой блок кода
# from sklearn.datasets import make_blobs
# import pandas as pd
# dataset, classes = make_blobs(n_samples = 200, n_features = 2, centers = 4, cluster_std=0.5, random_state=0)
# df = pd.DataFrame(dataset, columns=['var_1', 'var_2'])
# print(df.head(2))

# #3-ий блок кода
# from sklearn.cluster import KMeans
# from yellowbrick.cluster import KElbowVisualizer

# model = KMeans(n_init=10,random_state=42)

# # visualizer = KElbowVisualizer(model, k=(1, 12), force_model=True).fit(df)
# # visualizer.show(outpath="clasters.png")

# kmeans = KMeans(n_clusters = 4, init='k-means++', random_state=0).fit(df)
# # print(kmeans.labels_)
# # print(kmeans.cluster_centers_)
# # print(kmeans.inertia_)
# # print(kmeans.n_iter_)

# from collections import Counter
# Counter(kmeans.labels_)
# print(Counter(kmeans.labels_))

# import seaborn as sns
# import matplotlib.pyplot as plt
# sns.scatterplot(data=df, x='var_1', y='var_2', hue=kmeans.labels_)
# plt.savefig('claster_visualisation.png')

#ИНДИВИДУАЛЬНОЕ ЗАДАНИЕ

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from yellowbrick.cluster import KElbowVisualizer
from collections import Counter

np.random.seed(42)
n_samples = 250  # Количество генерируемых записей

# Генерация параметров согласно условиям Варианта 3
param_1 = np.random.uniform(0, 1, n_samples)          # Первый параметр в диапазоне [0; 1]
param_2 = np.random.uniform(-2, 2, n_samples)        # Второй параметр в диапазоне [-2; 2]
param_3 = np.random.choice(['да', 'нет'], n_samples) # Третий параметр: да/нет

# Формируем исходный массив M в виде читаемого DataFrame
df_raw = pd.DataFrame({
    'param_1': param_1,
    'param_2': param_2,
    'param_3': param_3
})

# Преобразование категориальных данных в числовые (0 и 1) для работы алгоритма KMeans
df_encoded = df_raw.copy()
df_encoded['param_3'] = df_encoded['param_3'].map({'да': 1, 'нет': 0})

# Определение оптимального количества кластеров (Метод локтя)
model = KMeans(n_init=10, random_state=42)

# Настройка визуализатора KElbowVisualizer для проверки k от 1 до 12 кластеров
visualizer = KElbowVisualizer(model, k=(1, 12), force_model=True)
visualizer.fit(df_encoded)  

# Сохраняем график метода локтя в файл
visualizer.show(outpath="individual_elbow.png")

optimal_k = visualizer.elbow_value_ if visualizer.elbow_value_ is not None else 3
print(f"[ИНФО] Оптимальное количество кластеров по методу локтя: {optimal_k}\n")

# Кластеризация алгоритмом K-Means
kmeans = KMeans(n_clusters=optimal_k, init='k-means++', n_init=10, random_state=42)
kmeans.fit(df_encoded)

# Интегрируем предсказанные метки кластеров обратно в массив данных
df_raw['cluster'] = kmeans.labels_

# Графическая визуализация результатов (3D Scatter Plot)
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

scatter = ax.scatter(df_encoded['param_1'], 
                     df_encoded['param_2'], 
                     df_encoded['param_3'], 
                     c=kmeans.labels_, 
                     cmap='plasma', 
                     s=40, 
                     alpha=0.8)

# Настройка осей и заголовков
ax.set_title(f'Индивидуальное задание: Кластеризация KMeans (K={optimal_k})', fontsize=14)
ax.set_xlabel('Параметр 1 (Диапазон [0; 1])')
ax.set_ylabel('Параметр 2 (Диапазон [-2; 2])')
ax.set_zlabel('Параметр 3 (0 = Нет, 1 = Да)')

# Создание и добавление легенды
legend = ax.legend(*scatter.legend_elements(), title="Кластеры", loc="upper right")
ax.add_artist(legend)

# Сохранение визуализации кластеров в файл
plt.tight_layout()
plt.savefig('individual_cluster_visualisation.png')
plt.close()
