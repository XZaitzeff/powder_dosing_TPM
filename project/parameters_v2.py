import numpy as np
from relevon import Parameters

parameters = Parameters(
    values=np.array([
        1, 1 # fill in numeric values matching parameter_names in full.py
    ]),
    model_id="model_v2",
    metadata={
        "description": "Initial parameter guess",
        "source": "manual",
    },
)