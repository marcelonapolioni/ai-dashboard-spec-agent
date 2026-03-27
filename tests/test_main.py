import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from src.dashboard_spec_agent.cli import run
from src.dashboard_spec_agent.generator import DashboardSpecGenerator


class DashboardSpecGeneratorTests(unittest.TestCase):
	def test_generate_infers_kpis_and_filters(self) -> None:
		need = "Acompanhar vendas mensais por regiao e categoria com foco em margem"
		spec = DashboardSpecGenerator().generate(need)

		self.assertIn("Receita total", spec.kpis)
		self.assertIn("Margem", spec.kpis)
		self.assertIn("Regiao", spec.filters)
		self.assertIn("Categoria", spec.filters)
		self.assertIn("Mes", spec.filters)


class CliTests(unittest.TestCase):
	def test_run_with_argument_outputs_json(self) -> None:
		output = StringIO()
		with redirect_stdout(output):
			code = run(["Quero acompanhar custo e lucro por periodo"])

		self.assertEqual(code, 0)
		payload = json.loads(output.getvalue())
		self.assertEqual(payload["title"], "Dashboard de Performance de Negocio")
		self.assertIn("Custo", payload["kpis"])
		self.assertIn("Lucro", payload["kpis"])

	def test_run_with_input_file(self) -> None:
		with tempfile.TemporaryDirectory() as tmp_dir:
			input_path = Path(tmp_dir) / "input.json"
			input_path.write_text(
				json.dumps({"business_need": "Acompanhar vendas por regiao"}),
				encoding="utf-8",
			)

			output = StringIO()
			with redirect_stdout(output):
				code = run(["--input-file", str(input_path)])

		self.assertEqual(code, 0)
		payload = json.loads(output.getvalue())
		self.assertIn("Regiao", payload["filters"])


if __name__ == "__main__":
	unittest.main()

