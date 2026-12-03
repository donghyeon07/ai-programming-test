import pandas as pd


def 정제(df):
    result = df.copy()

    # 점수가 비어 있는 행을 삭제한다.
    result = result.dropna(subset=["점수"])
    print(f"점수 결측 행 삭제 후: {len(result)}행")

    # 모든 열의 값이 같은 중복 행을 삭제한다.
    result = result.drop_duplicates()
    print(f"중복 행 삭제 후: {len(result)}행")

    # 반과 과목 값의 앞뒤 공백을 제거한다.
    result["반"] = result["반"].str.strip()
    result["과목"] = result["과목"].str.strip()
    print(f"공백 제거 후: {len(result)}행")

    # 점수를 정수로 바꾸고 0~100 범위를 벗어난 행을 삭제한다.
    result["점수"] = result["점수"].astype(int)
    result = result[result["점수"].between(0, 100)]
    print(f"점수 범위 적용 후: {len(result)}행")

    return result


def 반별평균(df):
    statistics = df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)
    print(statistics)
    return statistics["mean"]


if __name__ == "__main__":
    source_df = pd.read_csv("scores_2026.csv", encoding="utf-8")
    cleaned_df = 정제(source_df)

    # 과목이 수학인 행만 남긴다.
    math_df = cleaned_df[cleaned_df["과목"] == "수학"]
    print(f"수학 행 수: {len(math_df)}")

    # 1반이면서 90점 이상인 행만 남긴다.
    top_class_df = cleaned_df[
        (cleaned_df["반"] == "1반") & (cleaned_df["점수"] >= 90)
    ]
    print(top_class_df)

    # 반을 기준으로 점수 평균을 계산한다.
    class_averages = cleaned_df.groupby("반")["점수"].mean()
    print(class_averages)

    # 과목과 반을 기준으로 점수 평균을 계산한다.
    subject_class_averages = cleaned_df.groupby(["과목", "반"])["점수"].mean()
    print(subject_class_averages)

    # 반별 점수 통계를 출력하고 평균값을 반환한다.
    반별평균(cleaned_df)
