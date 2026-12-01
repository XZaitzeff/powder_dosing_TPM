import numpy as np
import pandas as pd
from relevon import Dataset

data = pd.read_csv("stepped-tilt-trials/alsi10mg/trial_01_2026-11-19_224348Z.csv")
# A Dataset wraps observed values with provenance metadata.
# values should be a list of observations aligned with the records in your
# statistical configuration.
dataset = Dataset(
    values=[
        data["mass_g"].to_numpy() # np.array([...]),    # one entry per record
    ],
    statistical_configuration="nominal",
    metadata={
        "description": "",
        "source": "manual",
    },
)