
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="KBO 1군·2군 투수력 분석",
    page_icon="⚾",
    layout="wide"
)

st.title("⚾ KBO 구단 투수력 분석")
st.subheader("1군과 퓨처스리그의 ERA와 승수 상관관계 비교")

st.write(
    "2024~2026년 1군 기록과 2026년 퓨처스리그 기록을 활용하여 "
    "평균자책점(ERA)과 승수(W)의 관계를 비교합니다."
)

# ==========================================
# 1. 1군 데이터
# ==========================================

records = [
    # 2024
    [87, 2, 55, 4.40, "KIA", 2024],
    [78, 2, 64, 4.68, "삼성", 2024],
    [76, 2, 66, 4.63, "LG", 2024],
    [74, 2, 68, 4.82, "두산", 2024],
    [72, 2, 70, 5.11, "KT", 2024],
    [72, 2, 70, 5.25, "SSG", 2024],
    [66, 4, 74, 5.05, "롯데", 2024],
    [66, 2, 76, 4.98, "한화", 2024],
    [61, 2, 81, 5.00, "NC", 2024],
    [58, 0, 86, 5.16, "키움", 2024],

    # 2025
    [85, 3, 56, 3.79, "LG", 2025],
    [83, 4, 57, 3.55, "한화", 2025],
    [75, 4, 65, 3.63, "SSG", 2025],
    [74, 2, 68, 4.12, "삼성", 2025],
    [71, 6, 67, 4.82, "NC", 2025],
    [71, 5, 68, 4.09, "KT", 2025],
    [66, 6, 72, 4.75, "롯데", 2025],
    [65, 4, 75, 4.66, "KIA", 2025],
    [61, 6, 77, 4.30, "두산", 2025],
    [47, 4, 93, 5.39, "키움", 2025],

    # 2026
    [83, 3, 58, 4.31, "삼성", 2026],
    [90, 5, 49, 4.14, "KT", 2026],
    [79, 2, 63, 4.27, "KIA", 2026],
    [78, 1, 65, 4.81, "LG", 2026],
    [73, 5, 66, 3.86, "두산", 2026],
    [65, 5, 74, 5.16, "SSG", 2026],
    [64, 3, 77, 4.72, "롯데", 2026],
    [64, 2, 78, 4.79, "NC", 2026],
    [57, 4, 83, 5.26, "한화", 2026],
    [50, 4, 90, 5.30, "키움", 2026]
]

first_df = pd.DataFrame(
    records,
    columns=["승수", "무승부", "패수", "ERA", "팀명", "연도"]
)

first_df["구분"] = "1군"
first_df["표시명"] = first_df["팀명"] + "1"

# ==========================================
# 2. 퓨처스리그 데이터
# 사진에 나온 실제 승수와 ERA 사용
# ==========================================

futures_records = [
    ["울산웨일즈", 58, 3.81, "남부"],
    ["NC", 58, 3.98, "남부"],
    ["KT", 46, 4.70, "남부"],
    ["롯데", 54, 4.94, "남부"],
    ["KIA", 43, 5.23, "남부"],
    ["삼성", 42, 5.76, "남부"],

    ["상무", 62, 4.23, "북부"],
    ["한화", 55, 4.37, "북부"],
    ["LG", 50, 4.66, "북부"],
    ["두산", 45, 5.31, "북부"],
    ["SSG", 41, 5.48, "북부"],
    ["고양", 43, 5.57, "북부"]
]

second_df = pd.DataFrame(
    futures_records,
    columns=["팀명", "승수", "ERA", "리그"]
)

second_df["구분"] = "2군"
second_df["연도"] = 2026
second_df["표시명"] = second_df["팀명"] + "2"

# 울산 이름 강조를 위한 별도 구분
second_df["특별팀"] = np.where(
    second_df["팀명"] == "울산웨일즈",
    "울산웨일즈",
    "일반 구단"
)

# ==========================================
# 3. 사이드바
# ==========================================

st.sidebar.header("📊 분석 설정")

season = st.sidebar.selectbox(
    "1군 분석 시즌",
    ["전체 시즌", 2024, 2025, 2026]
)

if season == "전체 시즌":
    selected_first = first_df.copy()
else:
    selected_first = first_df[
        first_df["연도"] == season
    ].copy()

# ==========================================
# 4. 1군 기록 요약
# ==========================================

st.header("1. 1군 KBO 구단 기록")

c1, c2, c3 = st.columns(3)

c1.metric("분석 구단 기록", f"{len(selected_first)}개")
c2.metric("평균 ERA", f"{selected_first['ERA'].mean():.2f}")
c3.metric("평균 승수", f"{selected_first['승수'].mean():.1f}승")

st.dataframe(
    selected_first[
        ["표시명", "연도", "ERA", "승수", "무승부", "패수"]
    ],
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 그래프 공통 함수
# ==========================================

def correlation_graph(data, title, color_column=None):
    fig = go.Figure()

    if color_column:
        colors = {
            "2024": "#A6D9FF",
            "2025": "#3399FF",
            "2026": "#004C99"
        }

        for year in sorted(data["연도"].unique()):
            part = data[data["연도"] == year]

            fig.add_trace(go.Scatter(
                x=part["ERA"],
                y=part["승수"],
                mode="markers+text",
                name=str(year),
                text=part["표시명"],
                textposition="top center",
                marker=dict(
                    size=10,
                    color=colors.get(str(year), "#3399FF")
                ),
                hovertemplate=(
                    "%{text}<br>ERA: %{x:.2f}"
                    "<br>승수: %{y}승<extra></extra>"
                )
            ))
    else:
        fig.add_trace(go.Scatter(
            x=data["ERA"],
            y=data["승수"],
            mode="markers+text",
            name="2군 구단",
            text=data["표시명"],
            textposition="top center",
            marker=dict(
                size=11,
                color="#FF9933"
            ),
            hovertemplate=(
                "%{text}<br>ERA: %{x:.2f}"
                "<br>승수: %{y}승<extra></extra>"
            )
        ))

    # 상관관계 추세선
    if len(data) >= 2 and data["ERA"].nunique() > 1:
        slope, intercept = np.polyfit(
            data["ERA"], data["승수"], 1
        )

        line_x = np.linspace(
            data["ERA"].min(),
            data["ERA"].max(),
            100
        )

        line_y = slope * line_x + intercept

        fig.add_trace(go.Scatter(
            x=line_x,
            y=line_y,
            mode="lines",
            name="전체적인 경향",
            line=dict(
                color="#55B9FF",
                dash="dash",
                width=2
            )
        ))

    corr = data["ERA"].corr(data["승수"])

    fig.update_layout(
        title=title,
        xaxis_title="팀 평균자책점(ERA)",
        yaxis_title="승수(W)",
        height=540,
        hovermode="closest"
    )

    fig.update_xaxes(showgrid=True)
    fig.update_yaxes(showgrid=True)

    return fig, corr

# ==========================================
# 5. 1군 상관관계 그래프
# ==========================================

st.divider()
st.header("2. 1군 ERA와 승수의 상관관계")

st.write(
    "2024~2026년 1군 구단의 ERA와 승수 사이의 관계를 분석합니다."
)

fig1, corr1 = correlation_graph(
    selected_first,
    "1군 구단 ERA와 승수의 관계",
    color_column="연도"
)

st.plotly_chart(fig1, use_container_width=True)

st.metric("1군 상관계수", f"{corr1:.3f}")

if corr1 < 0:
    st.info("1군에서는 ERA가 낮을수록 승수가 높아지는 음의 상관관계가 나타납니다.")
else:
    st.info("1군에서는 ERA와 승수 사이에 양의 상관관계가 나타납니다.")

# ==========================================
# 6. 2군 상관관계 그래프
# ==========================================

st.divider()
st.header("3. 퓨처스리그 ERA와 승수의 상관관계")

st.write(
    "2026년 퓨처스리그 12개 구단의 기록을 별도로 분석합니다."
)

st.caption(
    "구단 이름 뒤의 2는 퓨처스리그 소속을 뜻합니다."
)

fig2 = go.Figure()

# 일반 퓨처스 구단
normal_second = second_df[
    second_df["팀명"] != "울산웨일즈"
]

fig2.add_trace(go.Scatter(
    x=normal_second["ERA"],
    y=normal_second["승수"],
    mode="markers+text",
    name="2군 구단",
    text=normal_second["표시명"],
    textposition="top center",
    marker=dict(
        size=12,
        color="#FF9933"
    ),
    hovertemplate=(
        "%{text}<br>ERA: %{x:.2f}"
        "<br>승수: %{y}승<extra></extra>"
    )
))

# 울산웨일즈 형광색 강조
ulsan = second_df[
    second_df["팀명"] == "울산웨일즈"
]

fig2.add_trace(go.Scatter(
    x=ulsan["ERA"],
    y=ulsan["승수"],
    mode="markers+text",
    name="울산웨일즈",
    text=["울산웨일즈2 ★"],
    textposition="top center",
    marker=dict(
        size=21,
        color="#39FF14",
        line=dict(color="#168000", width=2)
    ),
    hovertemplate=(
        "울산웨일즈2<br>ERA: %{x:.2f}"
        "<br>승수: %{y}승<extra></extra>"
    )
))

# 2군 추세선
slope2, intercept2 = np.polyfit(
    second_df["ERA"],
    second_df["승수"],
    1
)

line_x2 = np.linspace(
    second_df["ERA"].min(),
    second_df["ERA"].max(),
    100
)

fig2.add_trace(go.Scatter(
    x=line_x2,
    y=slope2 * line_x2 + intercept2,
    mode="lines",
    name="2군 전체적인 경향",
    line=dict(color="#FF9933", dash="dash")
))

corr2 = second_df["ERA"].corr(second_df["승수"])

fig2.update_layout(
    title="퓨처스리그 구단 ERA와 승수의 관계",
    xaxis_title="팀 평균자책점(ERA)",
    yaxis_title="승수(W)",
    height=540
)

st.plotly_chart(fig2, use_container_width=True)

st.metric("2군 상관계수", f"{corr2:.3f}")

if corr2 < 0:
    st.info("퓨처스리그에서도 ERA가 낮을수록 승수가 높아지는 경향이 나타납니다.")
else:
    st.info("퓨처스리그에서는 ERA와 승수 사이에 양의 상관관계가 나타납니다.")

# ==========================================
# 7. 1군과 2군 통합 비교 그래프
# ==========================================

st.divider()
st.header("4. 1군과 2군의 통합 비교")

st.write(
    "2026년 1군 10개 구단과 퓨처스리그 12개 구단을 "
    "같은 좌표평면에 표시하여 비교합니다."
)

st.caption(
    "한화1은 1군 한화, 한화2는 퓨처스리그 한화를 의미합니다. "
    "모든 구단에 같은 구분 방식을 적용했습니다."
)

first_2026 = first_df[
    first_df["연도"] == 2026
].copy()

fig3 = go.Figure()

# 2026년 1군
fig3.add_trace(go.Scatter(
    x=first_2026["ERA"],
    y=first_2026["승수"],
    mode="markers+text",
    name="1군",
    text=first_2026["표시명"],
    textposition="top center",
    marker=dict(
        size=12,
        color="#2878D0"
    ),
    hovertemplate=(
        "%{text}<br>ERA: %{x:.2f}"
        "<br>승수: %{y}승<extra></extra>"
    )
))

# 2군 일반 구단
fig3.add_trace(go.Scatter(
    x=normal_second["ERA"],
    y=normal_second["승수"],
    mode="markers+text",
    name="2군",
    text=normal_second["표시명"],
    textposition="bottom center",
    marker=dict(
        size=12,
        color="#FF9933"
    ),
    hovertemplate=(
        "%{text}<br>ERA: %{x:.2f}"
        "<br>승수: %{y}승<extra></extra>"
    )
))

# 울산웨일즈 형광색
fig3.add_trace(go.Scatter(
    x=ulsan["ERA"],
    y=ulsan["승수"],
    mode="markers+text",
    name="울산웨일즈",
    text=["울산웨일즈2 ★"],
    textposition="top center",
    marker=dict(
        size=23,
        color="#39FF14",
        line=dict(color="#168000", width=2)
    ),
    hovertemplate=(
        "울산웨일즈2<br>ERA: %{x:.2f}"
        "<br>승수: %{y}승<extra></extra>"
    )
))

fig3.update_layout(
    title="2026년 1군·2군 구단 ERA와 승수 비교",
    xaxis_title="팀 평균자책점(ERA)",
    yaxis_title="승수(W)",
    height=600,
    hovermode="closest"
)

st.plotly_chart(fig3, use_container_width=True)

# ==========================================
# 8. 울산웨일즈 특별 분석
# ==========================================

st.divider()
st.header("5. 특별 질문: 울산웨일즈는 1군에서도 생존할 수 있을까?")

question = st.text_input(
    "분석 질문을 입력하세요.",
    value="퓨처스리그 ERA 1위 울산웨일즈는 과연 1군에서도 생존할 수 있을까?"
)

st.subheader(question)

kbo_avg_era = first_2026["ERA"].mean()
kbo_min_era = first_2026["ERA"].min()
kbo_max_era = first_2026["ERA"].max()

ulsan_era = float(ulsan.iloc[0]["ERA"])
ulsan_wins = int(ulsan.iloc[0]["승수"])

rank = 1 + (
    first_2026["ERA"] < ulsan_era
).sum()

a, b, c = st.columns(3)

a.metric("울산웨일즈2 ERA", f"{ulsan_era:.2f}")
b.metric("2026년 1군 평균 ERA", f"{kbo_avg_era:.2f}")
c.metric("1군 ERA 기준 가상 순위", f"{rank}위 / 10개 구단")

st.write(
    f"울산웨일즈는 퓨처스리그에서 ERA {ulsan_era:.2f}, "
    f"{ulsan_wins}승을 기록했습니다."
)

if ulsan_era < kbo_min_era:
    st.success(
        "울산웨일즈의 ERA는 2026년 1군 10개 구단보다도 낮습니다. "
        "평균자책점만 비교하면 1군에서도 경쟁력을 기대할 수 있는 수치입니다."
    )
elif ulsan_era < kbo_avg_era:
    st.success(
        "울산웨일즈의 ERA는 1군 평균보다 낮습니다. "
        "ERA 측면에서는 긍정적인 경쟁력을 보입니다."
    )
else:
    st.warning(
        "울산웨일즈의 ERA는 1군 평균보다 높습니다. "
        "1군에서 경쟁력을 확보하기 위해 추가적인 투수력 향상이 필요할 수 있습니다."
    )

st.subheader("최종적으로 생각해 볼 점")

st.write("""
- 퓨처스리그 ERA 1위라는 성적은 울산웨일즈의 투수력이 우수하다는 점을 보여준다.
- 하지만 1군과 2군은 상대 타자의 수준과 경기 환경이 다르다.
- ERA가 낮더라도 타격과 수비가 뒷받침되지 않으면 승리를 많이 거두기 어려울 수 있다.
- 따라서 ERA와 승수의 관계뿐 아니라 실제 1군 타자들을 상대했을 때의 경쟁력도 확인해야 한다.
""")

# ==========================================
# 9. 퓨처스리그 전체 데이터
# ==========================================

st.divider()
st.header("6. 퓨처스리그 구단별 기록")

st.dataframe(
    second_df[
        ["표시명", "리그", "ERA", "승수"]
    ].sort_values("ERA"),
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 10. 분석의 한계
# ==========================================

st.divider()
st.header("7. 분석의 한계")

st.write("""
1. 1군은 2024~2026년 기록을 사용하지만 퓨처스리그는 2026년 기록만 사용한다.
2. 1군과 퓨처스리그는 경기 수준과 상대 타자의 수준이 다르다.
3. ERA와 승수만으로 구단의 전체적인 전력을 판단하기는 어렵다.
4. 울산웨일즈의 1군 기록은 실제 기록이 아닌 가정에 따른 비교 대상이다.
5. 이번 분석은 1군 성적을 예측하는 것이 아니라 두 리그의 기록을 비교하고 가능성을 살펴보는 것이다.
""")

st.caption(
    "자료: 제공된 2024~2026년 KBO 구단 기록 및 "
    "2026년 퓨처스리그 구단 기록"
)
