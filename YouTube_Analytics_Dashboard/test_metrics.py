import metrics_calculator as m

df = m.load_data()

df = m.calculate_engagement_rate(df)
df = m.calculate_content_score(df)
df = m.benchmark_videos(df)

print(df.head())