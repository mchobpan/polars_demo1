
(titanic.rename({"Pclass": "Cabin category"})
        .with_columns(Sex=polars.col("Sex").str.to_titlecase())
        .pivot(values='Survived',
               index='Cabin category',
               on='Sex',
               aggregate_function='mean')
        .sort("Cabin category")
        # Formats columns that finish with "ale" as percentages:
        .select(polars.col("Cabin category"), polars.col("^.*ale$").map_elements("{:.0%}".format))
)
