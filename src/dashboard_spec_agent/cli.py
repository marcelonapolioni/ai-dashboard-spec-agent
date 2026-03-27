from __future__ import annotations

import argparse
import json
from pathlib import Path

from .generator import DashboardSpecGenerator


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Converte necessidade de negocio em especificacao de dashboard."
    )
    parser.add_argument(
        "business_need",
        nargs="?",
        help="Texto com a necessidade de negocio.",
    )
    parser.add_argument(
        "--input-file",
        type=Path,
        help="Arquivo JSON com chave 'business_need'.",
    )
    return parser


def _load_business_need(input_file: Path | None, business_need_arg: str | None) -> str:
    if input_file is not None:
        data = json.loads(input_file.read_text(encoding="utf-8"))
        need = data.get("business_need", "")
    else:
        need = business_need_arg or ""
    need = need.strip()
    if not need:
        raise ValueError("Informe business_need via argumento ou --input-file")
    return need


def run(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    need = _load_business_need(args.input_file, args.business_need)
    spec = DashboardSpecGenerator().generate(need)
    print(json.dumps(spec.to_dict(), ensure_ascii=False, indent=2))
    return 0
