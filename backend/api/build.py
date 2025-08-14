from fastapi import APIRouter, HTTPException
from backend.storage.storeBuild import store_equation_data, get_stored_data
from backend.core.setup import arrangeVars, computeSolution
from backend.core.errorHandling import checkEquations, checkCostFunction
from backend.schemas import BuildData
from typing import Tuple

router = APIRouter()


@router.post("/store_build_data/{user_id}")
async def store_build_data(user_id: str, data: BuildData):

    # Validate equations
    if not checkEquations(data.equations, data.variables):
        raise HTTPException(status_code=400, detail="Invalid equations provided.")
    
    store_equation_data(user_id, data)
    eq_data = get_stored_data(user_id)
    return {"message": "Build data received and stored successfully.", 
            "data": eq_data}


@router.get("/get_build_data/{user_id}")
async def get_build_data(user_id: str):
    eq_data = get_stored_data(user_id)
    if eq_data:
        return {"message": "Build data retrieved successfully.", "data": eq_data}
    else:
        return {"message": "No data found for the given user ID."}
    

@router.post("/set_cost_function/{user_id}")
async def set_cost_function(user_id: str, cost_function: Tuple[int, ...]):
    eq_data = get_stored_data(user_id)
    if eq_data:
        if (len(eq_data['variables']) != len(cost_function)):
            raise HTTPException(status_code=400, 
                                detail="Cost function length does not match number of variables.")
            # return {"message": "Cost function length does not match number of variables."}
        eq_data['variables'] = arrangeVars(eq_data['variables'], cost_function)
        store_equation_data(user_id, BuildData(**eq_data))
        return {"message": "Cost function set and variables arranged successfully.", "data": eq_data}
    else:
        return {"message": "No data found for the given user ID."}
    

@router.post("/compute_solution/{user_id}")
async def compute_solution(user_id: str):
    eq_data = get_stored_data(user_id)
    if eq_data:
        var_names = eq_data['variables']
        polynomials = eq_data['equations']
        num_eqs = eq_data['num_eqs']
        
        solution = computeSolution(var_names, polynomials, num_eqs)
        return {"message": "Solution computed successfully.", "solution": solution}
    else:
        return {"message": "No data found for the given user ID."}

