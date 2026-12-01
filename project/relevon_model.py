from jax import config
config.update("jax_enable_x64", True)

import jax.numpy as jnp

parameter_names = [
    "theta0",
    "theta1",
    "theta2"
]
n_params = len(parameter_names)

kwargs = dict(autodiff="jax")

def helper_function(theta, U):
    """You can define a helper function and use it in predict_record() if you like"""
    state = jnp.zeros((2, len(U[0, :])))
    for i in range(1, len(U[0, :])):
        state.at[i, 0].set(state[i-1, 0] + theta[0]*state[i-1, 1]*jnp.sin(U[0, i-1]) + theta[1]*U[1, i-1])
        state.at[i, 1].set(theta[2]*U[2, i-1])

    return state


def predict_record(params, record):
    """Return model prediction for a single record.

    Args:
        params: 1-D array of parameter values (length n_params).
        record: dict with the fields defined in your statistical configuration.

    Returns:
        Scalar or array prediction comparable to record["y_obs"].
    """

    # Unpack record, which can have all kinds of stuff
    # record is a dict with whatever independent variables there are:
    # a time array, or controls, or dosage, or initial state, whatever
 
    U = jnp.array([record["tilt_setting_deg"], record['taps_cum'], record['auger_rpm_cmd']])                 # A control array, if needed

    # Define your model

    # Maybe it's something pretty simple that you can apply to all t at once
    preds = helper_function(params, U)
    # return preds

    return preds[0, :]