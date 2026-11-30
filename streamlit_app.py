import pandas as pd
import streamlit as st
from app.data_loader import load_grades
from app.exceptions import InvalidGradeError
from app.services import calculate_average, find_best

st.set_page_config(page_title='Оцінки учнів', page_icon='📚')
st.title('Оцінки учнів')
st.caption('Оберіть учнів і діапазон оцінок у бічній панелі, щоб переглянути результати за 12-бальною шкалою.')
strict = st.sidebar.checkbox('Сувора перевірка даних', help='Зупинити завантаження при першому некоректному записі.')
warnings = []
try:
    students = load_grades(on_warning=warnings.append, strict=strict)
except FileNotFoundError:
    st.error('Файл data/grades.csv не знайдено.')
    st.stop()
except InvalidGradeError as error:
    st.error(f'Некоректна оцінка: {error}.')
    st.stop()
except UnicodeError:
    st.error('Файл має бути в кодуванні UTF-8.')
    st.stop()
except (ValueError, TypeError):
    st.error('Некоректне число у файлі оцінок.')
    st.stop()
except KeyError as error:
    st.error(f'Відсутнє потрібне поле: {error}.')
    st.stop()
except OSError as error:
    st.error(f'Не вдалося прочитати файл: {error}.')
    st.stop()

if warnings:
    with st.expander(f'Пропущено некоректних записів: {len(warnings)}'):
        for warning in warnings:
            st.warning(warning)

st.sidebar.header('Фільтри')
names = sorted({name for name, grade in students})
selected = st.sidebar.multiselect('Учні', names, default=names)
low, high = st.sidebar.slider('Діапазон оцінок', 1, 12, (1, 12))
filtered = [(name, grade) for name, grade in students if name in selected and low <= grade <= high]
if not filtered:
    st.warning('За вибраними фільтрами немає оцінок. Змініть фільтри.')
    st.stop()

try:
    average = calculate_average(filtered)
    best = find_best(filtered)
except (ValueError, ZeroDivisionError) as error:
    st.error(f'Не вдалося розрахувати показники: {error}.')
    st.stop()

first, second, third = st.columns(3)
first.metric('Кількість записів', len(filtered))
second.metric('Середня оцінка', f'{average:.2f}')
third.metric('Найвища оцінка', best)
frame = pd.DataFrame(filtered, columns=['Учень', 'Оцінка'])
st.subheader('Таблиця оцінок')
st.dataframe(frame, hide_index=True)
st.subheader('Оцінки за учнями')
st.bar_chart(frame, x='Учень', y='Оцінка')
