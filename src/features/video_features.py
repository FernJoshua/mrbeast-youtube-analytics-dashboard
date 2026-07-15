from .engagement_features import build_engagement_features


def build_feature_table():
    return build_engagement_features()


if __name__ == "__main__":
    df = build_feature_table()
    print(df.head())
