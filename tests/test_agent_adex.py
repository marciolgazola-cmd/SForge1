import unittest

from agent_adex import AgentADEX


class FakeLLMSimulator:
    def chat(self, messages, model, json_mode=True):  # pragma: no cover
        return {"content": "{}"}


class AgentADEXTests(unittest.TestCase):
    def test_detects_chatbot_type_with_pdf_and_redis(self):
        llm = FakeLLMSimulator()
        agent = AgentADEX(llm)  # type: ignore[arg-type]

        analysis = agent.analyze_requirements(
            project_name="Assistente de Contratos",
            client_name="Cliente X",
            code_description="Chat conversacional com upload de PDF e histórico em Redis via Ollama",
            proposal_context=None,
        )
        self.assertEqual(analysis["tipo_detectado"], "agente_conversacional")
        self.assertIn("redis", analysis["tecnologias"])
        self.assertIn("pymupdf", analysis["tecnologias"])

    def test_generate_code_returns_structured_multi_artifact_output(self):
        llm = FakeLLMSimulator()
        agent = AgentADEX(llm)  # type: ignore[arg-type]

        result = agent.generate_code(
            project_name="Painel Financeiro",
            client_name="Cliente BI",
            code_description="Dashboard BI com KPIs, filtros e exportação",
            preferred_language="Python",
            proposal_context={
                "title": "Dashboard Financeiro Executivo",
                "description": "Projeto de BI com foco em KPIs e relatórios exportáveis.",
                "scope": "Visualizações com filtros e export para equipe financeira",
                "technologies": "Streamlit, pandas, plotly",
            },
        )

        self.assertIn("structured_output", result)
        self.assertIn("structured_output_json", result)
        self.assertIn("structured_output_markdown", result)
        self.assertIn("artifacts", result)
        self.assertIn("requirements.txt", result["artifacts"])
        self.assertIn("run.py", result["artifacts"])
        self.assertIn("scripts/build_linux.sh", result["artifacts"])
        self.assertIn("scripts/build_windows.py", result["artifacts"])
        self.assertIn("scripts/build_windows.bat", result["artifacts"])
        self.assertIn("README_APP.md", result["artifacts"])
        self.assertIn("bi/power_query_template.pq", result["artifacts"])
        self.assertIn(result["entrypoint"], result["artifacts"])
        self.assertTrue(result["content"].strip())
        self.assertIn("validacao", result["structured_output"])
        self.assertTrue(result["structured_output"]["validacao"]["requirements"]["cobertura_completa"])
        self.assertIn(
            result["structured_output"]["validacao"]["teste_logico_requisitos"]["resposta"],
            {"SIM", "PARCIAL"},
        )


if __name__ == "__main__":
    unittest.main()
