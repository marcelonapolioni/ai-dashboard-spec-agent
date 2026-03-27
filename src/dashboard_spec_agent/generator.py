from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .models import DashboardSpec


@dataclass
class DashboardSpecGenerator:
    """Simple rule-based generator for initial project scaffolding.

    This class can be replaced later by an LLM-backed implementation.
    """

    default_audience: str = "Gestores de negocio"

    def generate(self, business_need: str) -> DashboardSpec:
        text = business_need.strip()
        if not text:
            raise ValueError("business_need must not be empty")

        lowered = text.lower()
        kpis = self._extract_kpis(lowered)
        filters = self._extract_filters(lowered)
        visualizations = self._suggest_visualizations(lowered)

        title = "Dashboard de Performance de Negocio"
        objective = f"Traduzir a necessidade em monitoramento acionavel: {text}"
        notes = [
            "Especificacao inicial gerada automaticamente.",
            "Validar definicoes de KPI e granularidade com stakeholders.",
        ]

        return DashboardSpec(
            title=title,
            objective=objective,
            audience=self.default_audience,
            kpis=kpis,
            filters=filters,
            visualizations=visualizations,
            notes=notes,
        )

    def _extract_kpis(self, lowered_need: str) -> list[str]:
        candidates = [
            ("venda", "Receita total"),
            ("fatur", "Receita total"),
            ("margem", "Margem"),
            ("ticket", "Ticket medio"),
            ("churn", "Churn"),
            ("convers", "Taxa de conversao"),
            ("custo", "Custo"),
            ("lucro", "Lucro"),
        ]
        kpis = self._collect_by_keyword(lowered_need, candidates)
        if not kpis:
            kpis = ["Volume", "Tendencia", "Variacao percentual"]
        return kpis

    def _extract_filters(self, lowered_need: str) -> list[str]:
        candidates = [
            ("regiao", "Regiao"),
            ("categoria", "Categoria"),
            ("produto", "Produto"),
            ("canal", "Canal"),
            ("cliente", "Segmento de cliente"),
            ("mens", "Mes"),
            ("ano", "Ano"),
            ("period", "Periodo"),
        ]
        filters = self._collect_by_keyword(lowered_need, candidates)
        if "Mes" not in filters and "Ano" not in filters and "Periodo" not in filters:
            filters.insert(0, "Periodo")
        return filters

    def _suggest_visualizations(self, lowered_need: str) -> list[str]:
        charts = ["Cards de KPI", "Linha temporal", "Tabela detalhada"]
        if "regiao" in lowered_need:
            charts.append("Mapa por regiao")
        if "categoria" in lowered_need or "produto" in lowered_need:
            charts.append("Barras por categoria")
        return charts

    @staticmethod
    def _collect_by_keyword(lowered_need: str, pairs: Iterable[tuple[str, str]]) -> list[str]:
        found: list[str] = []
        for keyword, label in pairs:
            if keyword in lowered_need and label not in found:
                found.append(label)
        return found
