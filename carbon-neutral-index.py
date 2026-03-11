################################################
# ############탄소중립 평가지표 적용################
#################################################

import matplotlib.pyplot as plt

# Windows 기본 한글 폰트 설정 (Mac은 'AppleGothic' 사용)
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False





#### scatter plot 도출
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 📂 엑셀 파일 경로
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 📂 저장할 폴더 설정
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "scatter_plots.png")

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 🔢 분석할 변수
x_vars = ["DD", "LUM", "AC", "SA"]
y_vars = ["build_elec_e_pc", "transport_e_pc"]

# 🎯 강조할 지자체
red_regions = ["울산", "경기_광명시", "경기_군포시", "충남_당진시"]  # 🔴 붉은색 강조
blue_regions = ["충북_음성군", "충남_천안시", "경북_경주시"]  # 🔵 파란색 강조
highlight_regions = red_regions + blue_regions  # 전체 강조 지역

# 🎨 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📊 그래프 설정 (2행 4열)
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes = axes.flatten()

# 📈 그래프 생성
for i, y_var in enumerate(y_vars):
    for j, x_var in enumerate(x_vars):
        ax = axes[i * 4 + j]

        # ⚫ 일반 데이터 (속이 빈 검은색 원, 연하게 설정)
        ax.scatter(df[x_var], df[y_var], edgecolor="black", facecolor="none", s=50, linewidth=1, alpha=0.2,
                   label="Other Regions")

        # 🔵🔴 강조할 지자체
        highlighted = df[df["REGION"].isin(highlight_regions)]

        for _, row in highlighted.iterrows():
            x, y = row[x_var], row[y_var]
            label_color = "red" if row["REGION"] in red_regions else "blue"
            text_weight = "bold" if row["REGION"] in red_regions else "normal"
            line_width = 2 if row["REGION"] in red_regions else 1.5

            # 🔵🔴 강조된 지자체 (속이 빈 원, 화살표 포함)
            ax.scatter(x, y, edgecolor=label_color, facecolor="none", s=100, linewidth=line_width)

            # 🏹 화살표로 라벨을 따로 표기
            ax.annotate(
                row["REGION"], xy=(x, y),
                xytext=(x + np.random.uniform(-0.1, 0.1), y + np.random.uniform(-0.1, 0.1)),  # 랜덤 위치 조정
                fontsize=10, color=label_color, fontweight=text_weight,
                arrowprops=dict(arrowstyle="->", color=label_color, lw=1)
            )

        ax.set_xlabel(x_var)
        ax.set_ylabel(y_var)
        ax.set_title(f"{y_var} vs {x_var}")

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 산점도 그래프가 저장되었습니다: {save_path}")


#### box plot
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 📂 엑셀 파일 경로
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "box_plots_with_mean_fixed.png")

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 🔢 분석할 변수
x_vars = ["DD", "LUM", "AC", "SA"]
y_vars = ["build_elec_e_pc", "transport_e_pc"]

# 🎯 강조할 지자체
red_regions = ["울산", "경기_광명시", "경기_군포시", "충남_당진시"]  # 🔴 붉은색 강조
blue_regions = ["충북_음성군", "충남_천안시", "경북_경주시"]  # 🔵 파란색 강조
highlight_regions = red_regions + blue_regions  # 전체 강조 지역

# 🎨 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📊 그래프 설정 (2행 4열)
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes = axes.flatten()

# 📈 Box Plot 생성
for i, y_var in enumerate(y_vars):
    for j, x_var in enumerate(x_vars):
        ax = axes[i * 4 + j]

        # Box Plot 그리기 (전체 데이터에 대해)
        df.boxplot(column=y_var, ax=ax, grid=False, patch_artist=True, boxprops=dict(facecolor="lightgray"))

        # 📌 평균값 추가 (검은색 X 마커, 크기 키움)
        mean_value = df[y_var].mean()
        ax.scatter(1, mean_value, color="black", marker="X", s=200, label="Mean", zorder=3)

        # 📌 Mean 라벨 추가 (더 잘 보이게)
        ax.text(1.1, mean_value, "Mean", fontsize=12, color="black", fontweight="bold", verticalalignment="center")

        # 강조할 지자체 값 찾기
        highlighted = df[df["REGION"].isin(highlight_regions)]

        label_positions = []  # y값을 저장하여 중복되는 경우 자동으로 조정

        for _, row in highlighted.iterrows():
            x_pos = 1  # Box plot의 x 위치는 항상 1
            y_pos = row[y_var]  # 해당 지자체의 y 값

            label_color = "red" if row["REGION"] in red_regions else "blue"
            text_weight = "bold" if row["REGION"] in red_regions else "normal"

            # 📌 라벨 겹침 방지를 위해 위치 조정
            while any(abs(y_pos - pos) < 1 for pos in label_positions):
                y_pos += 0.5  # 값이 겹치면 위로 0.5 이동

            label_positions.append(y_pos)  # 현재 위치 저장

            # 🔴🔵 강조할 지자체 값을 박스플롯 위에 점으로 표시
            ax.scatter(x_pos, row[y_var], color=label_color, edgecolor="black", zorder=3, s=80)  # 강조된 지자체 점

            # 📌 좌/우로 자동 분배 (겹치는 경우 왼쪽)
            if len(label_positions) % 2 == 0:
                text_x_pos = x_pos - 0.05  # 왼쪽
                ha = "right"
            else:
                text_x_pos = x_pos + 0.05  # 오른쪽
                ha = "left"

            # 🏹 라벨과 포인트를 화살표로 연결
            ax.annotate(row["REGION"], xy=(x_pos, row[y_var]), xytext=(text_x_pos, y_pos),
                        fontsize=10, color=label_color, fontweight=text_weight,
                        horizontalalignment=ha, verticalalignment="center",
                        arrowprops=dict(arrowstyle="->", color=label_color, lw=1))

        ax.set_xlabel(x_var)
        ax.set_ylabel(y_var)
        ax.set_title(f"{y_var} vs {x_var}")

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 박스 플롯이 저장되었습니다: {save_path}")


##### 흡수량 포함
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 📂 엑셀 파일 경로
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "box_plots_with_absor_pc.png")

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 🔢 분석할 변수 (absor_pc 추가)
x_vars = ["DD", "LUM", "AC", "SA"]
y_vars = ["build_elec_e_pc", "transport_e_pc", "absor_pc"]  # ✅ absor_pc 추가

# 🎯 강조할 지자체
red_regions = ["울산", "경기_광명시", "경기_군포시", "충남_당진시"]  # 🔴 붉은색 강조
blue_regions = ["충북_음성군", "충남_천안시", "경북_경주시"]  # 🔵 파란색 강조
highlight_regions = red_regions + blue_regions  # 전체 강조 지역

# 🎨 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📊 그래프 설정 (3행 4열) → absor_pc 추가했으므로 3행 필요
fig, axes = plt.subplots(3, 4, figsize=(20, 15))
axes = axes.flatten()

# 📈 Box Plot 생성
for i, y_var in enumerate(y_vars):
    for j, x_var in enumerate(x_vars):
        ax = axes[i * 4 + j]

        # Box Plot 그리기 (전체 데이터에 대해)
        df.boxplot(column=y_var, ax=ax, grid=False, patch_artist=True, boxprops=dict(facecolor="lightgray"))

        # 📌 평균값 추가 (검은색 X 마커, 크기 키움)
        mean_value = df[y_var].mean()
        ax.scatter(1, mean_value, color="black", marker="X", s=200, label="Mean", zorder=3)

        # 📌 Mean 라벨 추가 (더 잘 보이게)
        ax.text(1.1, mean_value, "Mean", fontsize=12, color="black", fontweight="bold", verticalalignment="center")

        # 강조할 지자체 값 찾기
        highlighted = df[df["REGION"].isin(highlight_regions)]

        label_positions = []  # y값을 저장하여 중복되는 경우 자동으로 조정

        for _, row in highlighted.iterrows():
            x_pos = 1  # Box plot의 x 위치는 항상 1
            y_pos = row[y_var]  # 해당 지자체의 y 값

            label_color = "red" if row["REGION"] in red_regions else "blue"
            text_weight = "bold" if row["REGION"] in red_regions else "normal"

            # 📌 라벨 겹침 방지를 위해 위치 조정
            while any(abs(y_pos - pos) < 1 for pos in label_positions):
                y_pos += 0.5  # 값이 겹치면 위로 0.5 이동

            label_positions.append(y_pos)  # 현재 위치 저장

            # 🔴🔵 강조할 지자체 값을 박스플롯 위에 점으로 표시
            ax.scatter(x_pos, row[y_var], color=label_color, edgecolor="black", zorder=3, s=80)  # 강조된 지자체 점

            # 📌 좌/우로 자동 분배 (겹치는 경우 왼쪽)
            if len(label_positions) % 2 == 0:
                text_x_pos = x_pos - 0.05  # 왼쪽
                ha = "right"
            else:
                text_x_pos = x_pos + 0.05  # 오른쪽
                ha = "left"

            # 🏹 라벨과 포인트를 화살표로 연결
            ax.annotate(row["REGION"], xy=(x_pos, row[y_var]), xytext=(text_x_pos, y_pos),
                        fontsize=10, color=label_color, fontweight=text_weight,
                        horizontalalignment=ha, verticalalignment="center",
                        arrowprops=dict(arrowstyle="->", color=label_color, lw=1))

        ax.set_xlabel(x_var)
        ax.set_ylabel(y_var)
        ax.set_title(f"{y_var} vs {x_var}")

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 박스 플롯이 저장되었습니다: {save_path}")


#### 라벨 위치 조정
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 📂 엑셀 파일 경로
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "scatter_plots_fixed.png")

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 🔢 분석할 변수 (흡수원 제거, 건물 & 수송 부문만)
x_vars = ["DD", "LUM", "AC", "SA"]
y_vars = ["build_elec_e_pc", "transport_e_pc"]  # ✅ absor_pc 제거

# 🎯 강조할 지자체
red_regions = ["울산", "경기_광명시", "경기_군포시", "충남_당진시"]  # 🔴 붉은색 강조
blue_regions = ["충북_음성군", "충남_천안시", "경북_경주시"]  # 🔵 파란색 강조
highlight_regions = red_regions + blue_regions  # 전체 강조 지역

# 🎨 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📊 그래프 설정 (2행 4열) → 건물 & 수송 부문만
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes = axes.flatten()

# 📈 Scatter Plot 생성
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 📂 엑셀 파일 경로
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "scatter_plots_fixed.png")

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 🔢 분석할 변수 (흡수원 제거, 건물 & 수송 부문만)
x_vars = ["DD", "LUM", "AC", "SA"]
y_vars = ["build_elec_e_pc", "transport_e_pc"]  # ✅ absor_pc 제거

# 🎯 강조할 지자체
red_regions = ["울산", "경기_광명시", "경기_군포시", "충남_당진시"]  # 🔴 붉은색 강조
blue_regions = ["충북_음성군", "충남_천안시", "경북_경주시"]  # 🔵 파란색 강조
highlight_regions = red_regions + blue_regions  # 전체 강조 지역

# 🎨 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📊 그래프 설정 (2행 4열) → 건물 & 수송 부문만
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes = axes.flatten()

# 📈 Scatter Plot 생성
for i, y_var in enumerate(y_vars):
    for j, x_var in enumerate(x_vars):
        ax = axes[i * 4 + j]

        # ⚫ 일반 데이터 (검은색 점)
        ax.scatter(df[x_var], df[y_var], edgecolor="black", facecolor="none", s=50, linewidth=1, alpha=0.5)

        # 🔵🔴 강조할 지자체
        highlighted = df[df["REGION"].isin(highlight_regions)]

        label_positions = {}  # y값을 저장하여 중복되는 경우 자동으로 조정

        for _, row in highlighted.iterrows():
            x_pos = row[x_var]
            y_pos = row[y_var]

            label_color = "red" if row["REGION"] in red_regions else "blue"
            text_weight = "bold" if row["REGION"] in red_regions else "normal"

            # 📌 라벨이 겹치는 경우 자동 위치 조정 (위/아래로 이동)
            while any(abs(y_pos - pos) < 1 for pos in label_positions.values()):
                y_pos += np.random.uniform(-0.5, 0.5)  # 위/아래로 랜덤 이동

            label_positions[row["REGION"]] = y_pos  # 현재 위치 저장

            # 🔴🔵 강조할 지자체 값을 점으로 표시
            ax.scatter(x_pos, row[y_var], color=label_color, edgecolor="black", s=100, linewidth=2)

            # 🏹 라벨과 포인트를 화살표로 연결
            ax.annotate(row["REGION"], xy=(x_pos, row[y_var]), xytext=(x_pos + 0.05, y_pos),
                        fontsize=10, color=label_color, fontweight=text_weight,
                        horizontalalignment="left", verticalalignment="center",
                        arrowprops=dict(arrowstyle="->", color=label_color, lw=1))

        ax.set_xlabel(x_var)
        ax.set_ylabel(y_var)
        ax.set_title(f"{y_var} vs {x_var}")

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ Scatter Plot이 저장되었습니다: {save_path}")







###광역도시별 그래프###
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
import matplotlib.patches as patches

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"  # Windows
# plt.rcParams["font.family"] = "AppleGothic"  # Mac 사용 시
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📂 엑셀 파일 경로
file_path = r"E:\data\aesop2025\aesop2025_MLG.xlsx"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "population_vs_emissions_sorted_MLG_final.png")

# 📝 엑셀 데이터 불러오기 (새로운 지역 포함)
df = pd.read_excel(file_path, sheet_name=0, header=0)

# 🔹 컬럼명 확인 및 공백 제거
df.columns = df.columns.str.strip()
print("📌 불러온 컬럼명:", df.columns.tolist())  # 컬럼명 확인
print("📌 데이터 미리보기:\n", df.head())  # 데이터 확인

# 🔢 필요한 변수 선택
selected_columns = ["sid", "wide_gov", "pop", "build_elec_e_pc", "transport_e_pc"]
df = df[selected_columns]

# 🎨 그래프 설정
fig, axes = plt.subplots(1, 2, figsize=(18, 6))  # 1행 2열
titles = ["건물 전기 배출량 (1인당)", "수송 배출량 (1인당)"]
y_vars = ["build_elec_e_pc", "transport_e_pc"]
colors = ["lightblue", "lightcoral"]  # 직사각형 색상

for i, (ax, y_var, title, color) in enumerate(zip(axes, y_vars, titles, colors)):
    # 🔹 Y값(1인당 배출량) 기준 내림차순 정렬
    df_sorted = df.sort_values(by=y_var, ascending=False).reset_index(drop=True)

    # 🔹 X축을 누적 방식으로 변경 (내림차순 정렬된 데이터 기준)
    df_sorted["x_start"] = df_sorted["pop"].cumsum().shift(fill_value=0)  # 이전까지의 누적 합
    df_sorted["x_end"] = df_sorted["x_start"] + df_sorted["pop"]  # 시작점 + 인구 = 끝점

    # 📌 지역별 직사각형 추가 (X축 누적)
    text_positions = []  # 라벨 위치를 조정하기 위한 리스트

    for _, row in df_sorted.iterrows():
        width = row["pop"]  # 너비 = 인구(pop)
        height = row[y_var]  # 높이 = 1인당 배출량
        x_start = row["x_start"]  # 시작점 (누적)

        rect = patches.Rectangle(
            (x_start, 0),  # 좌측 하단 (x, y)
            width, height,  # 직사각형 크기
            linewidth=1, edgecolor="black", facecolor=color, alpha=0.6
        )
        ax.add_patch(rect)

        # 🔹 라벨 겹침 방지 (세종 & 강원처럼 겹치는 경우 위치 조정)
        label_x = x_start + width / 2
        label_y = height / 2
        for existing_x, existing_y in text_positions:
            if abs(existing_x - label_x) < width * 0.1 and abs(existing_y - label_y) < height * 0.1:
                label_y += height * 0.2  # 기존 라벨과 너무 가까우면 위로 올림

        text_positions.append((label_x, label_y))

        # 🔹 세종, 제주 화살표 표시 (건물 전기 배출량 그래프만 적용)
        if y_var == "build_elec_e_pc":
            if row["wide_gov"] == "세종":
                ax.annotate("세종", xy=(label_x, label_y), xytext=(label_x + width, label_y + height * 1.5),
                            fontsize=10, ha="center", va="center", color="black", fontweight="bold",
                            arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
                continue  # 라벨 따로 처리했으므로 기본 라벨 추가 안함

            if row["wide_gov"] == "제주":
                ax.annotate("제주", xy=(label_x, label_y), xytext=(label_x - width, label_y + height * 1.5),
                            fontsize=10, ha="center", va="center", color="black", fontweight="bold",
                            arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
                continue  # 라벨 따로 처리했으므로 기본 라벨 추가 안함

        # 기본 라벨 추가 (화살표로 처리한 세종 & 제주는 제외)
        ax.text(label_x, label_y, row["wide_gov"],
                fontsize=10, ha="center", va="center", color="black", fontweight="bold")

    # 🔹 그래프 설정
    ax.set_xlabel("누적 인구 (Cumulative Population)")
    ax.set_ylabel(y_var)
    ax.set_title(title)
    ax.set_xlim(0, df_sorted["x_end"].max() * 1.05)  # 전체 인구 범위 설정
    ax.set_ylim(0, df_sorted[y_var].max() * 1.1)  # 최대 배출량보다 조금 크게 설정
    ax.grid(True)

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 그래프가 저장되었습니다: {save_path}")




#### 광역지자체별 흡수량 그래프 ###
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np
import matplotlib.patches as patches

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"  # Windows
# plt.rcParams["font.family"] = "AppleGothic"  # Mac 사용 시
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📂 엑셀 파일 경로
file_path = r"E:\data\aesop2025\aesop2025_MLG.xlsx"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "population_vs_emissions_absorptions_sorted_MLG.png")

# 📝 엑셀 데이터 불러오기 (새로운 지역 포함)
df = pd.read_excel(file_path, sheet_name=0, header=0)

# 🔹 컬럼명 확인 및 공백 제거
df.columns = df.columns.str.strip()
print("📌 불러온 컬럼명:", df.columns.tolist())  # 컬럼명 확인
print("📌 데이터 미리보기:\n", df.head())  # 데이터 확인

# 🔢 필요한 변수 선택
selected_columns = ["sid", "wide_gov", "pop", "build_elec_e_pc", "transport_e_pc", "absor_pc"]
df = df[selected_columns]

# 🎨 그래프 설정 (3개 그래프 추가)
fig, axes = plt.subplots(1, 3, figsize=(27, 6))  # 1행 3열
titles = ["건물 전기 배출량 (1인당)", "수송 배출량 (1인당)", "흡수량 (1인당)"]
y_vars = ["build_elec_e_pc", "transport_e_pc", "absor_pc"]
colors = ["lightblue", "lightcoral", "lightgreen"]  # 직사각형 색상

for i, (ax, y_var, title, color) in enumerate(zip(axes, y_vars, titles, colors)):
    # 🔹 Y값(1인당 배출량 또는 흡수량) 기준 내림차순 정렬
    df_sorted = df.sort_values(by=y_var, ascending=False).reset_index(drop=True)

    # 🔹 X축을 누적 방식으로 변경 (내림차순 정렬된 데이터 기준)
    df_sorted["x_start"] = df_sorted["pop"].cumsum().shift(fill_value=0)  # 이전까지의 누적 합
    df_sorted["x_end"] = df_sorted["x_start"] + df_sorted["pop"]  # 시작점 + 인구 = 끝점

    # 📌 지역별 직사각형 추가 (X축 누적)
    text_positions = []  # 라벨 위치를 조정하기 위한 리스트

    for _, row in df_sorted.iterrows():
        width = row["pop"]  # 너비 = 인구(pop)
        height = row[y_var]  # 높이 = 1인당 배출량 또는 흡수량
        x_start = row["x_start"]  # 시작점 (누적)

        rect = patches.Rectangle(
            (x_start, 0),  # 좌측 하단 (x, y)
            width, height,  # 직사각형 크기
            linewidth=1, edgecolor="black", facecolor=color, alpha=0.6
        )
        ax.add_patch(rect)

        # 🔹 라벨 겹침 방지 (강원 & 대전처럼 겹치는 경우 위치 조정)
        label_x = x_start + width / 2
        label_y = height / 2
        for existing_x, existing_y in text_positions:
            if abs(existing_x - label_x) < width * 0.1 and abs(existing_y - label_y) < height * 0.1:
                label_y += height * 0.2  # 기존 라벨과 너무 가까우면 위로 올림

        text_positions.append((label_x, label_y))

        # 🔹 세종, 제주 화살표 표시 (건물 전기 배출량 그래프만 적용)
        if y_var == "build_elec_e_pc":
            if row["wide_gov"] == "세종":
                ax.annotate("세종", xy=(label_x, label_y), xytext=(label_x + width, label_y + height * 1.5),
                            fontsize=10, ha="center", va="center", color="black", fontweight="bold",
                            arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
                continue  # 라벨 따로 처리했으므로 기본 라벨 추가 안함

            if row["wide_gov"] == "제주":
                ax.annotate("제주", xy=(label_x, label_y), xytext=(label_x - width, label_y + height * 1.5),
                            fontsize=10, ha="center", va="center", color="black", fontweight="bold",
                            arrowprops=dict(arrowstyle="->", color="black", lw=1.5))
                continue  # 라벨 따로 처리했으므로 기본 라벨 추가 안함

        # 기본 라벨 추가 (화살표로 처리한 세종 & 제주는 제외)
        ax.text(label_x, label_y, row["wide_gov"],
                fontsize=10, ha="center", va="center", color="black", fontweight="bold")

    # 🔹 그래프 설정
    ax.set_xlabel("누적 인구 (Cumulative Population)")
    ax.set_ylabel(y_var)
    ax.set_title(title)
    ax.set_xlim(0, df_sorted["x_end"].max() * 1.05)  # 전체 인구 범위 설정
    ax.set_ylim(0, df_sorted[y_var].max() * 1.1)  # 최대 배출량보다 조금 크게 설정
    ax.grid(True)

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 그래프가 저장되었습니다: {save_path}")




################### GIR 기반 부문별 파이차트 ########################


### 서울시

import pandas as pd
import matplotlib.pyplot as plt
import os

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"  # Windows
# plt.rcParams["font.family"] = "AppleGothic"  # Mac 사용 시
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📂 엑셀 파일 경로
file_path = r"E:\data\2024년 지역 온실가스 통계(2010-2022) 산정결과_홈페이지게시\1. 2024 지역 온실가스 통계_서울.xlsx"
sheet_name = "서울_광역(vkt)"  # 분석할 시트명

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)

# ✅ **2022년 직접배출량 (P열) 데이터 추출**
direct_total = df.iloc[6, 15]  # 총배출량 (7행, P열)
direct_values = {
    "에너지산업": df.iloc[10, 15],
    "제조업 및 건설업": df.iloc[11, 15],
    "수송": df.iloc[12, 15],
    "기타": df.iloc[13, 15],
    "미분류": df.iloc[14, 15],
    "탈루": df.iloc[15, 15],
    "산업공정 및 제품생산": df.iloc[18, 15],
    "농업": df.iloc[26, 15],
    "폐기물": df.iloc[46, 15]
}

# ✅ **2022년 간접배출량 (AG열) 데이터 추출**
indirect_total = df.iloc[6, 32]  # 총배출량 (7행, AG열)
indirect_values = {
    "에너지산업": df.iloc[10, 32] + df.iloc[17, 32],
    "제조업 및 건설업": df.iloc[11, 32] + df.iloc[18, 32],
    "수송": df.iloc[12, 32] + df.iloc[19, 32],
    "기타": df.iloc[13, 32] + df.iloc[20, 32],
    "미분류": df.iloc[14, 32] + df.iloc[21, 32],
    "폐기물": df.iloc[22, 32]
}

# ✅ **비율 계산 (비중 내림차순 정렬)**
direct_ratios = {key: value / direct_total * 100 for key, value in direct_values.items()}
indirect_ratios = {key: value / indirect_total * 100 for key, value in indirect_values.items()}

direct_ratios = dict(sorted(direct_ratios.items(), key=lambda x: x[1], reverse=True))  # 직접배출 정렬
indirect_ratios = dict(sorted(indirect_ratios.items(), key=lambda x: x[1], reverse=True))  # 간접배출 정렬

# ✅ **색상 변경 적용 (직접 & 간접 동일한 색상 유지)**
colors = {
    "에너지산업": "#20B2AA",  # 청록색
    "제조업 및 건설업": "#8A2BE2",  # 보라색
    "수송": "#1E90FF",  # 푸른색
    "기타": "#DC143C",  # 붉은색
    "미분류": "#FF6347",  # 토마토색
    "폐기물": "#708090",  # 회색
    "탈루": "#D2691E",  # 초콜릿색
    "산업공정 및 제품생산": "#32CD32",  # 연두
    "농업": "#FFD700"  # 금색
}

direct_colors = [colors[key] for key in direct_ratios.keys()]
indirect_colors = [colors[key] for key in indirect_ratios.keys()]

# ✅ **파이차트 생성**
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# 🎨 직접배출량 파이차트 (도넛형)
wedges, texts, autotexts = axes[0].pie(
    direct_ratios.values(),
    labels=None,  # 라벨 직접 추가
    autopct="%.1f%%",
    startangle=140,
    colors=direct_colors,
    wedgeprops={"edgecolor": "black", "linewidth": 1},
    pctdistance=0.75
)

# ✅ **라벨 따로 배치 (범례 내림차순 정렬)**
direct_labels = [f"{key}: {value:.1f}%" for key, value in direct_ratios.items()]
axes[0].legend(wedges, direct_labels, loc="center left", bbox_to_anchor=(1, 0.5), fontsize=10)

# ✅ **도넛형 효과 적용**
center_circle = plt.Circle((0, 0), 0.60, fc="white")
axes[0].add_artist(center_circle)

axes[0].set_title("2022년 서울시 직접배출량 비중", fontsize=14, fontweight="bold")

# 🎨 간접배출량 파이차트 (도넛형)
wedges, texts, autotexts = axes[1].pie(
    indirect_ratios.values(),
    labels=None,  # 라벨 직접 추가
    autopct="%.1f%%",
    startangle=140,
    colors=indirect_colors,
    wedgeprops={"edgecolor": "black", "linewidth": 1},
    pctdistance=0.75
)

# ✅ **라벨 따로 배치 (범례 내림차순 정렬)**
indirect_labels = [f"{key}: {value:.1f}%" for key, value in indirect_ratios.items()]
axes[1].legend(wedges, indirect_labels, loc="center left", bbox_to_anchor=(1, 0.5), fontsize=10)

# ✅ **도넛형 효과 적용**
center_circle = plt.Circle((0, 0), 0.60, fc="white")
axes[1].add_artist(center_circle)

axes[1].set_title("2022년 서울시 간접배출량 비중", fontsize=14, fontweight="bold")

# 📁 저장
plt.tight_layout()
save_path = os.path.join(save_folder, "서울시_2022_온실가스_배출_비중_색상변경.png")
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 그래프가 저장되었습니다: {save_path}")




###### 나머지 지자체 ######

import pandas as pd
import matplotlib.pyplot as plt
import os
import glob
import numpy as np

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"  # Windows
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📂 분석할 폴더 경로
folder_path = r"E:\data\2024년 지역 온실가스 통계(2010-2022) 산정결과_홈페이지게시"

# 📂 분석할 파일 목록 (18번 파일과 서울 제외)
file_list = sorted(glob.glob(os.path.join(folder_path, "*.xlsx")))
file_list = [f for f in file_list if "18.2024지역온실가스통계_기타" not in f and "서울" not in f]  # 제외

# ✅ **색상 변경 적용 (직접 & 간접 동일한 색상 유지)**
colors = {
    "에너지산업": "#20B2AA",  # 청록색
    "제조업 및 건설업": "#8A2BE2",  # 보라색
    "수송": "#1E90FF",  # 푸른색
    "기타": "#DC143C",  # 붉은색
    "미분류": "#FF6347",  # 토마토색
    "폐기물": "#708090",  # 회색
    "탈루": "#D2691E",  # 초콜릿색
    "산업공정 및 제품생산": "#32CD32",  # 연두
    "농업": "#FFD700"  # 금색
}

# ✅ **파일별 반복 분석**
for file_path in file_list:
    file_name = os.path.basename(file_path)

    # 📌 지역명 추출 (예: "02.2024지역온실가스통계_부산.xlsx" → "부산")
    region_name = file_name.split("_")[1].replace(".xlsx", "")

    # 📂 저장할 폴더 설정
    save_folder = folder_path
    save_path = os.path.join(save_folder, f"{region_name}_2022_온실가스_배출_비중.png")

    # 📝 엑셀 데이터 불러오기 (2번째 시트 사용)
    df = pd.read_excel(file_path, sheet_name=1, header=None)

    # ✅ **2022년 직접배출량 (P열) 데이터 추출**
    direct_total = df.iloc[6, 15] if not pd.isna(df.iloc[6, 15]) else 0  # NaN 처리
    if direct_total == 0:
        print(f"⚠ {region_name}: 직접배출량 데이터가 없습니다. 분석을 건너뜁니다.")
        continue

    direct_values = {
        "에너지산업": df.iloc[10, 15],
        "제조업 및 건설업": df.iloc[11, 15],
        "수송": df.iloc[12, 15],
        "기타": df.iloc[13, 15],
        "미분류": df.iloc[14, 15],
        "탈루": df.iloc[15, 15],
        "산업공정 및 제품생산": df.iloc[18, 15],
        "농업": df.iloc[26, 15],
        "폐기물": df.iloc[46, 15]
    }

    # ✅ **2022년 간접배출량 (AG열) 데이터 추출**
    indirect_total = df.iloc[6, 32] if not pd.isna(df.iloc[6, 32]) else 0  # NaN 처리
    if indirect_total == 0:
        print(f"⚠ {region_name}: 간접배출량 데이터가 없습니다. 분석을 건너뜁니다.")
        continue

    indirect_values = {
        "에너지산업": df.iloc[10, 32] + df.iloc[17, 32],
        "제조업 및 건설업": df.iloc[11, 32] + df.iloc[18, 32],
        "수송": df.iloc[12, 32] + df.iloc[19, 32],
        "기타": df.iloc[13, 32] + df.iloc[20, 32],
        "미분류": df.iloc[14, 32] + df.iloc[21, 32],
        "폐기물": df.iloc[22, 32]
    }

    # ✅ **비율 계산 (비중 내림차순 정렬, NaN → 0 변환)**
    direct_ratios = {key: (value / direct_total * 100 if not pd.isna(value) else 0) for key, value in
                     direct_values.items()}
    indirect_ratios = {key: (value / indirect_total * 100 if not pd.isna(value) else 0) for key, value in
                       indirect_values.items()}

    direct_ratios = dict(sorted(direct_ratios.items(), key=lambda x: x[1], reverse=True))  # 직접배출 정렬
    indirect_ratios = dict(sorted(indirect_ratios.items(), key=lambda x: x[1], reverse=True))  # 간접배출 정렬

    direct_colors = [colors[key] for key in direct_ratios.keys()]
    indirect_colors = [colors[key] for key in indirect_ratios.keys()]

    # ✅ **파이차트 생성**
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # 🎨 직접배출량 파이차트 (도넛형)
    wedges, texts, autotexts = axes[0].pie(
        direct_ratios.values(),
        labels=None,  # 라벨 직접 추가
        autopct="%.1f%%",
        startangle=140,
        colors=direct_colors,
        wedgeprops={"edgecolor": "black", "linewidth": 1},
        pctdistance=0.75
    )

    direct_labels = [f"{key}: {value:.1f}%" for key, value in direct_ratios.items()]
    axes[0].legend(wedges, direct_labels, loc="center left", bbox_to_anchor=(1, 0.5), fontsize=10)

    center_circle = plt.Circle((0, 0), 0.60, fc="white")
    axes[0].add_artist(center_circle)

    axes[0].set_title(f"{region_name} 2022년 직접배출량 비중", fontsize=14, fontweight="bold")

    # 🎨 간접배출량 파이차트 (도넛형)
    wedges, texts, autotexts = axes[1].pie(
        indirect_ratios.values(),
        labels=None,  # 라벨 직접 추가
        autopct="%.1f%%",
        startangle=140,
        colors=indirect_colors,
        wedgeprops={"edgecolor": "black", "linewidth": 1},
        pctdistance=0.75
    )

    indirect_labels = [f"{key}: {value:.1f}%" for key, value in indirect_ratios.items()]
    axes[1].legend(wedges, indirect_labels, loc="center left", bbox_to_anchor=(1, 0.5), fontsize=10)

    center_circle = plt.Circle((0, 0), 0.60, fc="white")
    axes[1].add_artist(center_circle)

    axes[1].set_title(f"{region_name} 2022년 간접배출량 비중", fontsize=14, fontweight="bold")

    # 📁 저장
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close()

    print(f"✅ {region_name} 그래프 저장 완료: {save_path}")





##### 전체 지역 흡수량 ####

import pandas as pd
import matplotlib.pyplot as plt
import os
import glob
import numpy as np

# 📌 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"  # Windows
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📂 분석할 폴더 경로
folder_path = r"E:\data\2024년 지역 온실가스 통계(2010-2022) 산정결과_홈페이지게시"

# 📂 분석할 파일 목록 (18번 파일 제외, 서울 포함)
file_list = sorted(glob.glob(os.path.join(folder_path, "*.xlsx")))
file_list = [f for f in file_list if not f.endswith("18. 2024 지역 온실가스 통계_기타.xlsx")]  # '기타' 파일 제외

# ✅ **배출량 & 흡수량 저장용 리스트**
regions = []
total_emissions = []
lulucf_absorptions = []

# ✅ **파일별 반복 분석**
for file_path in file_list:
    file_name = os.path.basename(file_path)

    # 📌 지역명 추출 (예: "02.2024지역온실가스통계_부산.xlsx" → "부산")
    region_name = file_name.split("_")[1].replace(".xlsx", "")
    regions.append(region_name)

    # 📝 엑셀 데이터 불러오기 (2번째 시트 사용)
    df = pd.read_excel(file_path, sheet_name=1, header=None)

    # ✅ **2022년 총배출량 (7행) 및 흡수량 (38행) 데이터 추출**
    total_emission = df.iloc[6, 15] if not pd.isna(df.iloc[6, 15]) else 0  # 총배출량 (P열)
    lulucf_absorption = abs(df.iloc[37, 15]) if not pd.isna(df.iloc[37, 15]) else 0  # LULUCF (P열, 절댓값 변환)

    # 데이터 리스트 추가 (GgCO₂eq. 변환)
    total_emissions.append(total_emission)
    lulucf_absorptions.append(lulucf_absorption)

# ✅ **NaN 또는 0 값에 대한 오류 방지**
total_emissions = [val if not np.isnan(val) else 0 for val in total_emissions]
lulucf_absorptions = [val if not np.isnan(val) else 0 for val in lulucf_absorptions]

# ✅ **흡수량 기준으로 내림차순 정렬**
sorted_indices = np.argsort(lulucf_absorptions)[::-1]  # 흡수량이 높은 순으로 정렬

regions = [regions[i] for i in sorted_indices]
total_emissions = [total_emissions[i] for i in sorted_indices]
lulucf_absorptions = [lulucf_absorptions[i] for i in sorted_indices]

# ✅ **Bar Chart 생성**
fig, ax = plt.subplots(figsize=(14, 6))

x = np.arange(len(regions))  # X축 인덱스
bar_width = 0.4  # Bar 너비 설정

# 🎨 Bar Chart 그리기
bars1 = ax.bar(x - bar_width / 2, total_emissions, bar_width, label="총배출량", color="#FF6347")  # 빨간색
bars2 = ax.bar(x + bar_width / 2, lulucf_absorptions, bar_width, label="흡수량 (LULUCF)", color="#32CD32")  # 연두색

# 🎯 **각 Bar 위에 값 표시**
for bar in bars1:
    height = bar.get_height()
    if height > 0:
        ax.annotate(f'{height:,.0f}', xy=(bar.get_x() + bar.get_width() / 2, height), xytext=(0, 5),
                    textcoords="offset points", ha='center', fontsize=10)

for bar in bars2:
    height = bar.get_height()
    if height > 0:
        ax.annotate(f'{height:,.0f}', xy=(bar.get_x() + bar.get_width() / 2, height), xytext=(0, 5),
                    textcoords="offset points", ha='center', fontsize=10)

# ✅ **그래프 설정**
ax.set_xlabel("지역", fontsize=12)
ax.set_ylabel("배출량 및 흡수량 (GgCO₂eq.)", fontsize=12)
ax.set_title("2022년 총배출량 대비 흡수량", fontsize=14, fontweight="bold")
ax.set_xticks(x)
ax.set_xticklabels(regions, rotation=45, ha="right")  # 지역명을 X축에 표시 (기울여서 가독성 높임)
ax.legend(fontsize=10)  # 범례 추가
ax.grid(axis='y', linestyle='--', alpha=0.7)  # Y축 Grid 추가

# 📁 저장
save_path = os.path.join(folder_path, "2022년_총배출량_대비_흡수량.png")
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ 그래프가 저장되었습니다: {save_path}")















##### 경기 평택시, 화성시 작업 ###### 산포도
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# 📂 엑셀 파일 경로
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 📂 저장할 폴더 설정 (엑셀 파일이 있는 폴더에 저장)
save_folder = os.path.dirname(file_path)
save_path = os.path.join(save_folder, "scatter_plots_250327_화성.png")

# 📝 엑셀 데이터 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 🔢 분석할 변수 (흡수원 제거, 건물 & 수송 부문만)
x_vars = ["DD", "LUM", "AC", "SA"]
y_vars = ["build_elec_e_pc", "transport_e_pc"]  # ✅ absor_pc 제거

# 🎯 강조할 지자체
red_regions = ["경기_화성시"]  # 🔴 붉은색 강조
highlight_regions = red_regions

# 🎨 한글 폰트 설정 (Windows: 'Malgun Gothic', Mac: 'AppleGothic')
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

# 📊 그래프 설정 (2행 4열) → 건물 & 수송 부문만
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
axes = axes.flatten()

# 📈 Scatter Plot 생성
for i, y_var in enumerate(y_vars):
    for j, x_var in enumerate(x_vars):
        ax = axes[i * 4 + j]

        # ⚫ 일반 데이터 (검은색 점)
        ax.scatter(df[x_var], df[y_var], edgecolor="black", facecolor="none", s=50, linewidth=1, alpha=0.5)

        # 🔵🔴 강조할 지자체
        highlighted = df[df["REGION"].isin(highlight_regions)]

        label_positions = {}  # y값을 저장하여 중복되는 경우 자동으로 조정

        for _, row in highlighted.iterrows():
            x_pos = row[x_var]
            y_pos = row[y_var]

            label_color = "red" if row["REGION"] in red_regions else "blue"
            text_weight = "bold" if row["REGION"] in red_regions else "normal"

            # 📌 라벨이 겹치는 경우 자동 위치 조정 (위/아래로 이동)
            while any(abs(y_pos - pos) < 1 for pos in label_positions.values()):
                y_pos += np.random.uniform(-0.5, 0.5)  # 위/아래로 랜덤 이동

            label_positions[row["REGION"]] = y_pos  # 현재 위치 저장

            # 🔴🔵 강조할 지자체 값을 점으로 표시
            ax.scatter(x_pos, row[y_var], color=label_color, edgecolor="black", s=100, linewidth=2)

            # 🏹 라벨과 포인트를 화살표로 연결
            ax.annotate(row["REGION"], xy=(x_pos, row[y_var]), xytext=(x_pos + 0.05, y_pos),
                        fontsize=10, color=label_color, fontweight=text_weight,
                        horizontalalignment="left", verticalalignment="center",
                        arrowprops=dict(arrowstyle="->", color=label_color, lw=1))

        ax.set_xlabel(x_var)
        ax.set_ylabel(y_var)
        ax.set_title(f"{y_var} vs {x_var}")

# 📁 저장
plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()

print(f"✅ Scatter Plot이 저장되었습니다: {save_path}")



##### 경기 평택시, 화성시 작업 ###### 박스플롯
import pandas as pd
import matplotlib.pyplot as plt
import os

# 지정된 파일 경로 및 저장 위치
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"
save_path = os.path.join(os.path.dirname(file_path), "box_plots_250327_화성.png")

# 사용할 변수
variables = ["DD", "LUM", "AC", "SA", "build_elec_e_pc", "transport_e_pc"]
red_regions = ["경기_화성시"]
highlight_regions = red_regions

# 데이터 불러오기
df = pd.read_excel(r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx", sheet_name=sheet_name)

# 시각화 설정
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

# 2행 3열 박스플롯
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
axes = axes.flatten()

for i, var in enumerate(variables):
    ax = axes[i]
    df.boxplot(column=var, ax=ax, grid=False, patch_artist=True,
               boxprops=dict(facecolor="lightgray"))

    # 평균값
    mean_value = df[var].mean()
    ax.scatter(1, mean_value, color="black", marker="X", s=120, zorder=3)
    ax.text(1.1, mean_value, "Mean", fontsize=10, color="black", weight="bold", va="center")

    # 강조 지역 점과 라벨
    highlighted = df[df["REGION"].isin(highlight_regions)]
    label_positions = []
    for _, row in highlighted.iterrows():
        y_val = row[var]
        x_val = 1
        label_color = "red" if row["REGION"] in red_regions else "blue"
        text_weight = "bold" if row["REGION"] in red_regions else "normal"

        while any(abs(y_val - pos) < 1 for pos in label_positions):
            y_val += 0.5
        label_positions.append(y_val)

        ax.scatter(x_val, row[var], color=label_color, edgecolor="black", zorder=3, s=80)
        if len(label_positions) % 2 == 0:
            text_x = x_val - 0.05
            ha = "right"
        else:
            text_x = x_val + 0.05
            ha = "left"

        ax.annotate(row["REGION"], xy=(x_val, row[var]), xytext=(text_x, y_val),
                    fontsize=10, color=label_color, fontweight=text_weight,
                    ha=ha, va="center", arrowprops=dict(arrowstyle="->", color=label_color, lw=1))

    ax.set_title(var)
    ax.set_xlabel("")
    ax.set_ylabel("값")

plt.tight_layout()
plt.savefig(save_path, dpi=300)
plt.show()




############# 각 지자체별 변수별 순위####

import pandas as pd

# 파일 경로와 시트 이름
file_path = r"E:\b2.탄소공간지도기반계획지원기술개발사업\3차년도(2025)_자체평가및단계평가\탄소중립평가지표적용\carbonmap_a21.xlsx"
sheet_name = "시군정리"

# 분석 변수
variables = ["DD", "LUM", "AC", "SA", "build_elec_e_pc", "transport_e_pc"]
target_regions = ["경기_화성시", "경기_평택시"]

# 엑셀 불러오기
df = pd.read_excel(file_path, sheet_name=sheet_name)

# 결과 저장용 딕셔너리
ranking_result = {}

# 각 변수별 랭킹 계산
for var in variables:
    # 내림차순 정렬 (값이 클수록 높은 순위)
    df_sorted = df.sort_values(by=var, ascending=False).reset_index(drop=True)
    df_sorted["순위"] = df_sorted.index + 1  # 1부터 시작하는 순위

    for region in target_regions:
        if region in df_sorted["REGION"].values:
            rank = df_sorted[df_sorted["REGION"] == region]["순위"].values[0]
            total = len(df_sorted)
            ranking_result[(region, var)] = (rank, total)
        else:
            ranking_result[(region, var)] = ("(데이터 없음)", len(df_sorted))

# 결과 출력
print("📊 변수별 지자체 랭킹:")
for region in target_regions:
    print(f"\n▶ {region}:")
    for var in variables:
        rank, total = ranking_result[(region, var)]
        print(f"  - {var}: {rank}위 / {total}개 지자체")
