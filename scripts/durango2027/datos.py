"""Genera static/2027/data.json a partir de los datos de la web de Durango en Números 2027.

Uso:
    python scripts/durango2027/datos.py RUTA/durango-en-numeros/web/static/datos

La página /2027/ no calcula nada: dibuja sus gráficas con este archivo. Las cifras del texto salen de los mismos
JSON (repositorio durango-en-numeros, `make web-datos`), que son una edición congelada.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

DESTINO = Path(__file__).resolve().parents[2] / "static" / "2027" / "data.json"



def leer(base: Path, nombre: str) -> dict:
    return json.loads((base / nombre).read_text(encoding="utf-8"))


def main(base: Path) -> None:
    des = leer(base, "estado/desempeno.json")
    op = leer(base, "estado/oportunidades.json")
    pre = leer(base, "estado/precios.json")
    datos = {
        "fuente": "Durango en Números 2027 (web/static/datos), edición congelada",
        "aportaciones": {
            "anio": des["anio"],
            "total": des["total"],
            # Solo las actividades que sumaron o restaron al menos 0.1 puntos en Durango.
            "grupos": [
                {"nombre": g["grupo"], "v": g["durango"], "pais": g["pais"]}
                for g in des["grupos"]
                if abs(g["durango"]) >= 0.1
            ],
        },
        "ciudades": {
            "periodo": pre["mensual"]["periodo"],
            "pais": pre["mensual"]["pais"],
            "valores": [{"nombre": c["ciudad"], "v": c["v"]} for c in pre["ciudades"]],
        },
        "componentes": {
            "periodo": pre["mensual"]["periodo"],
            "general": pre["mensual"]["pais"],
            "valores": [{"nombre": c["nombre"], "v": c["v"]} for c in pre["componentes"]],
        },
        "matriz": {
            "corte": op["corte"],
            "conteo": op["conteo"],
            "puntos": [
                {"codigo": p["codigo"], "nombre": p["actividad"], "cl": p["cl"],
                 "v": p["ventaja_pp"], "empleo": p["empleo"], "cuadrante": p["cuadrante"]}
                for p in op["puntos"]
            ],
        },
        "salarios_municipio": {
            "mes": pre["salarios"]["mes"],
            "estado": pre["salarios"]["imss"]["real"],
            "valores": [
                {"nombre": m["municipio"], "v": m["real"], "vigilar": m["vigilar"]} for m in pre["municipios"]
            ],
        },
    }
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    DESTINO.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[2027] {DESTINO}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
