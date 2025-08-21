import pandas as pd
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler
from patsy import dmatrices

data = pd.read_csv("How human percieve motions/logistics regression.py")

data["true_main"] = data["true_label"].str.extract(r"^(Human|Animal|3D)")

data_main = data[(data["primary_correct"].isin([True, False])) &
                 (data["rt_ms"] >= 150) & (data["rt_ms"] <= 1810800)].copy()

data_main["primary_correct"] = data_main["primary_correct"].astype(int)

data_main = data_main.dropna(subset=[
    "true_main", "confidence_rating", "rt_ms", "difficulty_level", "judgement_basis"
])

scaler = StandardScaler()
data_main["confidence_z"] = scaler.fit_transform(data_main[["confidence_rating"]])
data_main["rt_z"] = scaler.fit_transform(data_main[["rt_ms"]])

formula = """primary_correct ~ C(true_main, Treatment(reference='Human')) +
                            confidence_z + rt_z +
                            C(difficulty_level, Treatment(reference='easy')) +
                            C(judgement_basis, Treatment(reference='Dynamic changes over time'))"""

y, X = dmatrices(formula, data_main, return_type="dataframe")

model = sm.Logit(y, X).fit()
print(model.summary2())
