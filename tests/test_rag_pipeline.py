from src.indexing.tools import calculate_expression

def test_calculator_tool():
    assert calculate_expression.invoke("15 * 4 + 10") == "70"
    assert "Error" in calculate_expression.invoke("__import__('os').system('ls')")