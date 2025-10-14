
# Obtain a Series with the titles (e.g. Miss, Mr...) from the names of the passengers, and how many of each exist in the data.
# Identify which title corresponds to the captain: "Capt"
(titanic['Name'].str.split(", ")
                .list.reverse()
                .list.join(" ")
                .str.split(".")
                .list.get(0)
                .value_counts()
                .sort("count", descending=True))

# Filter the original dataset to return only the row with the captain.
# Display the captain name, age, and in which class he was travelling.
(titanic.filter(polars.col("Name").str.contains(", Capt."))
        .select("Name", "Age", "Pclass")
)
