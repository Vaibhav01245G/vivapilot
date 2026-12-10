import ast
from typing import List, Dict, Any
from .models import ASTMetrics, Hotspot

class ASTAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.complexity = 1
        self.max_depth = 0
        self.current_depth = 0
        self.functions: List[str] = []
        self.hotspots: List[Hotspot] = []
        self.has_recursion = False

    def _enter_control(self, node):
        self.complexity += 1
        self.current_depth += 1
        self.max_depth = max(self.max_depth, self.current_depth)
        self.generic_visit(node)
        self.current_depth -= 1

    def visit_If(self, node): self._enter_control(node)
    def visit_While(self, node): self._enter_control(node)
    def visit_For(self, node): self._enter_control(node)
    def visit_Try(self, node): self._enter_control(node)

    def visit_BoolOp(self, node):
        self.complexity += len(node.values) - 1
        self.generic_visit(node)

    def visit_FunctionDef(self, node):
        self.functions.append(node.name)
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name) and child.func.id == node.name:
                    self.has_recursion = True
        for child in node.body:
            if isinstance(child, ast.If):
                test = ast.unparse(child.test)
                self.hotspots.append(Hotspot(line=child.lineno, type="base_case", snippet=f"if {test}:"))
        self.generic_visit(node)

    def visit_Return(self, node):
        if node.value:
            src = ast.unparse(node.value)
            if any(op in src for op in ["==", "<=", ">=", "<", ">"]):
                self.hotspots.append(Hotspot(line=node.lineno, type="guard_clause", snippet=f"return {src}"))
        self.generic_visit(node)

def analyze(code: str, language: str = "python") -> Dict[str, Any]:
    if language != "python":
        lines = len(code.splitlines())
        return {
            "cyclomatic_complexity": max(1, lines // 5),
            "max_loop_depth": 1,
            "has_recursion": "return" in code,
            "function_names": ["solve"],
            "hotspots": [{"line": 1, "type": "main", "snippet": "Code Start"}],
            "line_count": lines
        }
    
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        raise ValueError(f"Python Syntax error: {e}")

    analyzer = ASTAnalyzer()
    analyzer.visit(tree)

    metrics = ASTMetrics(
        cyclomatic_complexity=analyzer.complexity,
        max_loop_depth=analyzer.max_depth,
        has_recursion=analyzer.has_recursion,
        function_names=analyzer.functions,
        hotspots=analyzer.hotspots,
        line_count=len(code.splitlines())
    )
    return metrics.model_dump()