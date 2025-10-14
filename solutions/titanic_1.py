
# Check the names of the ports in the dataset.
titanic["Embarked"].unique()

# Replace the abbreviation of the ports by the full name.
titanic = titanic.select(polars.col("Embarked")
                               .replace({"C": "Cherbourg",
                                         "S": "Shouthampton",
                                         "Q": "Queenstown"}))

# Compute the number of passangers that embarked in each port.
titanic["Embarked"].value_counts()

# Compute the proportion of passangers that embarked in each port.
titanic["Embarked"].value_counts(normalize=True)

# Plot the number of passangers that embarked in each port as a pie.
titanic.plot.arc(theta="count()", color="Embarked").properties(title="Titanic passengers point of embarkation")
