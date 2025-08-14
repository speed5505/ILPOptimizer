import React, { useState } from 'react';
import axios from 'axios';
import { BlockMath } from 'react-katex';
import 'katex/dist/katex.min.css';
import '../App.css'; 

const InputForm = () => {
  const [numEqs, setNumEqs] = useState(0);
  const [variables, setVariables] = useState('');
  const [equations, setEquations] = useState([]);
  const [costFunction, setCostFunction] = useState('');
  const [showInputs, setShowInputs] = useState(false);
  const [solution, setSolution] = useState(null);
  const [userId] = useState(() => crypto.randomUUID());
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleStart = () => {
    if (!numEqs || numEqs <= 0) {
      setError("Please enter a valid number of equations");
      return;
    }
    if (!variables.trim()) {
      setError("Please enter at least one variable");
      return;
    }
    
    setError(null);
    setEquations(Array(Number(numEqs)).fill(''));
    setShowInputs(true);
  };

  const handleEquationChange = (i, value) => {
    const updated = [...equations];
    updated[i] = value;
    setEquations(updated);
  };

  const handleSubmit = async () => {
  // Validate inputs
  if (equations.some(eq => !eq.trim())) {
    setError("Please fill in all equations");
    return;
  }
  if (!costFunction.trim()) {
    setError("Please enter a cost function");
    return;
  }

  setError(null);
  setIsLoading(true);

  try {
    const variableList = variables.split(',').map(v => v.trim());
    const costList = costFunction.split(',').map(n => n.trim());

    // Step 1: Store build data
    try {
      await axios.post(`http://localhost:8000/store_build_data/${userId}`, {
        num_eqs: numEqs,
        variables: variableList,
        equations: equations,
      });
    } catch (err) {
      console.error("store_build_data failed:", err);
      setError(err.response?.data?.message || "Error please check the validity of the equations");
      return;
    }

    // Step 2: Set cost function
    try {
      const costListInts = [];
      for (let i = 0; i < costList.length; i++) {
        const num = parseInt(costList[i], 10);
        if (isNaN(num)) {
          setError(`Invalid cost function: "${costList[i]}" is not an integer.`);
          return;
        }
        costListInts.push(num);
      }
      await axios.post(`http://localhost:8000/set_cost_function/${userId}`, costListInts);
    } catch (err) {
      console.error("set_cost_function failed:", err);
      setError(err.response?.data?.message || "Cost function length does not match number of variables.");
      return;
    }

    // Step 3: Compute solution
    try {
      const response = await axios.post(`http://localhost:8000/compute_solution/${userId}`);
      setSolution(response.data.solution);
    } catch (err) {
      console.error("compute_solution failed:", err);
      setError(err.response?.data?.message || "Error computing solution");
    }

  } finally {
    setIsLoading(false);
  }
};

  const handleReset = () => {
    setNumEqs(0);
    setVariables('');
    setEquations([]);
    setCostFunction('');
    setShowInputs(false);
    setSolution(null);
    setError(null);
  };

  return (
    <div className="max-w-2xl mx-auto bg-white rounded-lg shadow-lg p-6">
      <h2 className="text-2xl font-bold mb-6 text-center text-gray-800 border-b pb-3">
        Linear Programming Solver
      </h2>
      
      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      {!showInputs ? (
        <div className="space-y-4">
          <div>
            <label className="block text-gray-700 font-medium mb-2">
              Number of Equations:
            </label>
            <input 
              type="number" 
              className="border border-gray-300 rounded p-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500"
              value={numEqs} 
              onChange={e => setNumEqs(e.target.value)} 
            />
          </div>
          
          <div>
            <label className="block text-gray-700 font-medium mb-2">
              Variables (comma separated):
            </label>
            <input 
              type="text" 
              className="border border-gray-300 rounded p-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500"
              value={variables} 
              onChange={e => setVariables(e.target.value)} 
              placeholder="x, y, z"
            />
          </div>
          
          <button 
            onClick={handleStart} 
            className="bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded transition duration-200 w-full"
          >
            Continue
          </button>
        </div>
      ) : (
        <div className="space-y-6">
          <div>
            <h3 className="text-lg font-semibold mb-3 text-gray-700">Enter Equations</h3>
            <div className="space-y-4">
              {equations.map((eq, i) => (
                <div key={i} className="border rounded-lg p-4 bg-gray-50">
                  <label className="block text-gray-700 mb-2">
                    Equation {i + 1}:
                  </label>
                  <input
                    type="text"
                    className="border border-gray-300 rounded p-2 w-full mb-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                    value={eq}
                    onChange={(e) => handleEquationChange(i, e.target.value)}
                    placeholder="2x + 3y \leq 10"
                  />
                  {eq && (
                    <div className="p-2 bg-white rounded border">
                      <BlockMath math={eq} />
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
          
          <div>
            <label className="block text-gray-700 font-medium mb-2">
              Cost Function (comma separated integers):
            </label>
            <input
              type="text"
              className="border border-gray-300 rounded p-2 w-full mb-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              value={costFunction}
              onChange={(e) => setCostFunction(e.target.value)}
              placeholder="2, 3, 1"
            />
          </div>
          
          <div className="p-4 bg-blue-50 rounded-lg border border-blue-100">
            <h4 className="font-medium text-blue-800 mb-2">Preview:</h4>
            <div className="space-y-2">
              <div className="flex">
                <span className="font-medium mr-2">Variables:</span>
                <BlockMath math={variables} />
              </div>
              {costFunction && (
                <div className="flex">
                  <span className="font-medium mr-2">Cost Function:</span>
                  <BlockMath math={costFunction} />
                </div>
              )}
            </div>
          </div>
          
          <div className="flex space-x-3">
            <button 
              onClick={handleSubmit} 
              disabled={isLoading}
              className={`flex-1 bg-green-600 hover:bg-green-700 text-white font-medium py-2 px-4 rounded transition duration-200 ${isLoading ? 'opacity-70 cursor-not-allowed' : ''}`}
            >
              {isLoading ? 'Computing...' : 'Compute Solution'}
            </button>
            <button 
              onClick={handleReset} 
              disabled={isLoading}
              className="flex-1 bg-red-500 hover:bg-red-600 text-white font-medium py-2 px-4 rounded transition duration-200"
            >
              Reset
            </button>
          </div>
          
          {solution && (
            <div className="mt-6 p-5 border rounded-lg bg-gray-50">
              <h3 className="font-semibold text-lg mb-3 text-gray-800">Solution:</h3>
              <div className="bg-white p-4 rounded border overflow-x-auto">
                {typeof solution === 'object' ? (
                  <div>
                    {Object.entries(solution).map(([key, value], index) => (
                      <div key={index} className="mb-2">
                        <span className="font-medium">{key}: </span>
                        <span>{JSON.stringify(value)}</span>
                      </div>
                    ))}
                  </div>
                ) : (
                  <pre className="whitespace-pre-wrap">{JSON.stringify(solution, null, 2)}</pre>
                )}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default InputForm;