import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_json('events.json')

print("=== АНАЛИЗ ДАННЫХ ===")
print(f"Общее количество событий: {len(df)}")
print(f"\nПервые 5 событий (исходный формат):")
print(df.head())


df_expanded = pd.json_normalize(df['events'])

print(f"\nРазвёрнутый DataFrame (первые 5 строк):")
print(df_expanded.head())


if 'signature' in df_expanded.columns:
    signature_counts = df_expanded['signature'].value_counts()
    signature_percentages = df_expanded['signature'].value_counts(normalize=True) * 100

    print(f"\nРаспределение событий по типам (signature):")
    for signature, count in signature_counts.items():
        percentage = signature_percentages[signature]
        print(f"{signature}: {count} событий ({percentage:.1f}%)")
else:
    print("\nПоле 'signature' не найдено в данных!")
    print("Доступные колонки:", df_expanded.columns.tolist())
    exit()


if 'severity' in df_expanded.columns:
    print(f"\nСтатистика по уровню серьёзности (severity):")
    print(df_expanded['severity'].describe())


sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Анализ событий информационной безопасности', fontsize=16)

# График 1: Столбчатая диаграмма типов событий
sns.countplot(data=df_expanded, x='signature', ax=axes[0, 0], palette='viridis')
axes[0, 0].set_title('Распределение по типам событий (signature)')
axes[0, 0].tick_params(axis='x', rotation=45)

# Добавляем значения на столбцы
for p in axes[0, 0].patches:
    axes[0, 0].annotate(f'{int(p.get_height())}',
                        (p.get_x() + p.get_width() / 2., p.get_height()),
                        ha='center', va='bottom', fontsize=9)

# График 2: Круговая диаграмма
axes[0, 1].pie(signature_percentages, labels=signature_percentages.index,
               autopct='%1.1f%%', startangle=90)
axes[0, 1].set_title('Процентное распределение по типам')

# График 3: Гистограмма серьёзности (если поле есть)
if 'severity' in df_expanded.columns:
    sns.histplot(data=df_expanded, x='severity', bins=5, kde=True, ax=axes[1, 0])
    axes[1, 0].set_title('Распределение серьёзности событий (severity)')
    axes[1, 0].set_xlabel('Уровень серьёзности (1–5)')
else:
    axes[1, 0].text(0.5, 0.5, 'Поле "severity" отсутствует',
               ha='center', va='center', transform=axes[1, 0].transAxes)
    axes[1, 0].set_title('Гистограмма серьёзности')

# Убираем четвёртый график
axes[1, 1].axis('off')  

plt.tight_layout()
plt.show()