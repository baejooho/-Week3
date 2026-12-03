import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# VS Code(Windows)에서 그래프 한글이 깨지는 문제를 해결하기 위해 폰트 설정
plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False

# Colab 상에서 그래프에 한글 표기 방법
# plt.rc('font', family='NanumBarunGothic')

df = pd.read_excel(
    'shingu_2023.xlsx',
    sheet_name='shingu_dept',  # 0(첫번째), 1(두번째) sheet 지정 가능
    usecols='B,N,Q',           # B=모집단위, N=2023 정원내 경쟁률, Q=2022 정원내 경쟁률
    skiprows=5,                # 5줄까지 버리고, 6줄부터 사용
    skipfooter=5,              # 마지막 아래 5줄 Skip (총계/요약 제외)
)

df.rename(
    columns={
        df.columns[0]: '학과명',
        df.columns[1]: '2023 경쟁률',
        df.columns[2]: '2022 경쟁률',
    },
    inplace=True,
)

new_df = df.fillna(0)

# 3.12.3 관심 학과들 경쟁률 분석
# 엑셀 표기: VR게임콘텐츠과 (과제 문구의 VR콘텐츠게임과와 동일 학과)
focus_depts = [
    'IT소프트웨어과',
    'AI소프트웨어과',
    'VR게임콘텐츠과',
    '정보통신보안과',
]

focus_df = new_df[new_df['학과명'].isin(focus_depts)].copy()
focus_df['증감률'] = focus_df['2023 경쟁률'] - focus_df['2022 경쟁률']

# 과제에 적힌 순서대로 정렬
focus_df['학과명'] = pd.Categorical(focus_df['학과명'], categories=focus_depts, ordered=True)
focus_df = focus_df.sort_values('학과명').reset_index(drop=True)
print(focus_df[['학과명', '2023 경쟁률', '2022 경쟁률', '증감률']])

focus_df.plot(
    kind='bar',
    x='학과명',
    y=['2023 경쟁률', '증감률'],
    title='2023학년도 관심 학과 경쟁률 및 증감률 분석',
    color=['g', 'r'],
    figsize=(15, 8),
    fontsize=8,
)

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
