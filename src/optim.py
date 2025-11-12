import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

def objective_fn(sol):
        print("in obj_fn!")
        print(f"biomass: {sol.y[2,-1]}")
        biomass_final = sol.y[2, -1] #assuming index 2 for biomass and y being time evo
        return biomass_final

<<<<<<< HEAD
def optimize_vman(model, hybrid_ode, z0, t_span, N, t_eval_points, bounds, x_scaler, y_scaler, log_trajectories=False):
    
    print("this statement is new")
=======
def optimize_vman(
          model, 
          hybrid_ode, 
          z0, 
          t_span, 
          N, 
          t_eval_points, 
          bounds, 
          x_scaler, 
          y_scaler, 
          log_trajectories=False,
          n_starts=20,
          eps=1e-1,
          maxiter=50
          ):
    

>>>>>>> optim

    """
    Optimize the vman control trajectory to maximize biomass.
    Optionally logs every candidate trajectory and its biomass evolution.

    Parameters
    ----------
    model_nn : torch model
    hybrid_ode : callable
    z0 : list
        Initial state [glucose, ethanol, biomass]
    t_span : tuple
        Time interval (t0, tf)
    N : int
        Number of control intervals
    t_eval_points : array
        Time points for solver output
    bounds : list of tuples
        Bounds for vman values
    x_scaler, y_scaler : sklearn scalers
    log_trajectories : bool
        If True, stores each evaluated control trajectory and biomass evolution

    Returns
    -------
    result : OptimizeResult
        Output of scipy.optimize.minimize
    logs : list of dict (if log_trajectories=True)
        Each dict has keys:
            'vman_values' → np.array of control nodes
            't'           → time vector
            'biomass'     → biomass trajectory
            'final_biomass' → final biomass value
    """



    control_times = np.linspace(t_span[0], t_span[1], N+1) #split up the timespan into N+1 blocks
    logs=[]
<<<<<<< HEAD

    def simulate(vman_values):
        def vman_t(t):
            idx = np.searchsorted(control_times, t, side='right') - 1
            idx = np.clip(idx, 0 , N - 1)
            return vman_values[idx]
=======
    best_result = None
    best_value = -np.inf



    def simulate(vman_values):
        def vman_t(t):
            print(f"control_times: {control_times}, vman_values: {vman_values}")
            interpol = np.interp(t, control_times[1:], vman_values)
            print(f"interpol: {interpol}")
            return interpol
>>>>>>> optim
        

        def rhs(t, z):
            return hybrid_ode(t, z, vman_t, model, x_scaler, y_scaler)
            
        
        sol = solve_ivp(rhs, t_span, z0, t_eval=t_eval_points, method='RK45')
        
        if log_trajectories and sol.success:
             logs.append({
                  "vman_values": np.copy(vman_values),
                  "t": sol.t,
                  "biomass": sol.y[2,:],
                  "final_biomass": sol.y[2,-1],
             })

        return sol
    
    
    def cost(vman_values):
        sol = simulate(vman_values)
        print("in cost, should enter obj_fn now")
        if sol is None or not sol.success:
             return np.inf #penalizing integration failures
        return -objective_fn(sol)
    
<<<<<<< HEAD
    result = minimize(
        cost, 
        x0=np.ones(N)*5,
        bounds=bounds,
        method='L-BFGS-B',
    )
    
    if log_trajectories:
         return result, logs
    else:
        return result
=======
    # Multi-start loop
    for i in range(n_starts):
        x0 = np.random.uniform(
            low=[b[0] for b in bounds],
            high=[b[1] for b in bounds],
        )
        print(f"\n=== Starting optimization run {i+1}/{n_starts} ===")
        print(f"Initial vman mean: {np.mean(x0):.3f}")

        result = minimize(
            cost,
            x0=x0,
            bounds=bounds,
            method="L-BFGS-B",
            options={"eps": eps, "maxiter": maxiter},
        )

        final_value = -result.fun
        print(f"Run {i+1} done, final biomass = {final_value:.4f}")

        if final_value > best_value:
            best_value = final_value
            best_result = result

    print(f"\n✅ Best biomass = {best_value:.4f}")
    return best_result, logs
>>>>>>> optim
