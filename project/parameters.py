import numpy as np
from relevon import Parameters

parameters = Parameters(
    values=np.array([
        1, 1, 1 # fill in numeric values matching parameter_names in full.py
    ]),
    model_id="relevon_model",
    metadata={
        "description": "Initial parameter guess",
        "source": "manual",
    },
)