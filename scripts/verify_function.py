import json
import sys
import traceback

def verify_function(func_code, function_name, test_cases):
    """
    Executes a function against a set of test cases.
    
    :param func_code: The Python code defining the function.
    :param function_name: The name of the function to call.
    :param test_cases: A list of dicts with 'input' (tuple) and 'expected' keys.
    """
    namespace = {}
    try:
        exec(func_code, namespace)
        func = namespace.get(function_name)
        if not func:
            return {"error": f"Function '{function_name}' not found in provided code."}
        
        results = []
        for i, case in enumerate(test_cases):
            inputs = case.get('input', [])
            expected = case.get('expected')
            
            try:
                # Handle single vs multiple arguments
                if isinstance(inputs, list):
                    actual = func(*inputs)
                else:
                    actual = func(inputs)
                
                passed = (actual == expected)
                results.append({
                    "test_case": i + 1,
                    "input": inputs,
                    "expected": expected,
                    "actual": actual,
                    "passed": passed
                })
            except Exception as e:
                results.append({
                    "test_case": i + 1,
                    "input": inputs,
                    "expected": expected,
                    "error": str(e),
                    "passed": False
                })
        
        return {"results": results}
    except Exception as e:
        return {"error": f"Execution error: {str(e)}", "traceback": traceback.format_exc()}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_function.py <json_config_path>")
        sys.exit(1)
        
    config_path = sys.argv[1]
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
            
        res = verify_function(
            config.get('code', ''),
            config.get('function_name', ''),
            config.get('test_cases', [])
        )
        print(json.dumps(res, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}, indent=2))
