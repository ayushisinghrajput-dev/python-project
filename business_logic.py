
def business_insights(data):

    if data.empty:
        print("No valid movie records available.")
        return

    print("\n===== BUSINESS INTELLIGENCE REPORT =====")

    # Genre-wise Data Analytics
    report = data.groupby("Genre").agg(
        Total_Movies=("Movie", "count"),
        Average_Rating=("Rating", "mean")
    )

    report["Average_Rating"] = report["Average_Rating"].round(2)

    # Business Performance Classification
    def classify(rating):
        if rating >= 8:
            return "High Performance"
        elif rating >= 7:
            return "Moderate Performance"
        return "Low Performance"

    report["Performance"] = report["Average_Rating"].apply(classify)

    print("\n===== GENRE PERFORMANCE ANALYSIS =====")
    print(report.to_string())

    # Genre Popularity
    print("\n===== GENRE POPULARITY ANALYSIS =====")
    for genre, count in report["Total_Movies"].items():
        print(f"{genre}: {count} Movies")

    print("Most Featured Genre:", report["Total_Movies"].idxmax())

    # Business Recommendations
    best = report["Average_Rating"].idxmax()
    lowest = report["Average_Rating"].idxmin()

    print("\n===== BUSINESS RECOMMENDATIONS =====")
    print("Best Performing Genre:", best)
    print("Lowest Performing Genre:", lowest)

    if best == lowest:
        print("Recommendation: Collect more genre data for comparison.")
    else:
        print(f"Recommendation: Consider {best} for future content planning.")

        if report.loc[lowest, "Average_Rating"] < 7:
            print(f"Recommendation: Improve {lowest} movie quality.")
        else:
            print(f"Recommendation: Monitor {lowest} genre performance.")

    # Performance Summary
    print("\n===== PERFORMANCE SUMMARY =====")
    counts = report["Performance"].value_counts()

    for category in ["High Performance", "Moderate Performance", "Low Performance"]:
        print(f"{category} Genres: {counts.get(category, 0)}")

    # Overall Business Summary
    print("\n===== OVERALL BUSINESS SUMMARY =====")
    print("Total Movies:", len(data))
    print("Total Genres:", len(report))
    print("Overall Average Rating:", round(data["Rating"].mean(), 2))

    print("\nBusiness analysis completed successfully.")