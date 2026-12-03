"""Cotejo reproducible del XLSX oficial AFAC sin dependencias de terceros.

Ejecutar desde la raíz: python scripts/verificar_catalogo_afac.py
No modifica el documento oficial ni la aplicación.
"""
import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
with zipfile.ZipFile(ROOT / "docs/AFAC_SISTEMA_2025-03-14.xlsx") as archive:
    strings = ["".join(item.itertext()) for item in ET.fromstring(archive.read("xl/sharedStrings.xml"))]
    rows = []
    for row in ET.fromstring(archive.read("xl/worksheets/sheet1.xml")).findall(".//m:sheetData/m:row", NS):
        record = {"fila": int(row.get("r"))}
        for cell in row.findall("m:c", NS):
            value = cell.find("m:v", NS)
            if value is not None:
                record[re.sub(r"\d", "", cell.get("r"))] = strings[int(value.text)] if cell.get("t") == "s" else value.text
        if record.get("A", "").isdigit():
            rows.append(record)
airports = json.loads((ROOT / "assets/data/airports.js").read_text(encoding="utf8").split("AV.airports = ", 1)[1].rstrip(";\n"))
destinations = json.loads((ROOT / "assets/data/destinations.js").read_text(encoding="utf8").split("AV.destinations = ", 1)[1].rstrip(";\n"))
assert len(rows) == len(airports) == 80
assert len({item["filaFuente"] for item in airports}) == 80
official = {item["fila"]: item for item in rows}
for airport in airports:
    match = official[airport["filaFuente"]]
    assert airport["nombreOficialAFAC"] == match["D"].strip(), airport["id"]
    assert airport["operacionPermitida"] == match["K"], airport["id"]
    assert airport["codigoIataFuenteAFAC"] == match["B"], airport["id"]
    assert airport["pais"] == "México", airport["id"]
    assert len(airport["destinosTuristicos"]) == 2
    assert all(any(d["id"] == key and d["aeropuerto"] == airport["id"] for d in destinations) for key in airport["destinosTuristicos"])
assert len({item["id"] for item in destinations}) == 160
print(json.dumps({"resultado": "APROBADO", "filas_oficiales": len(rows), "nominal_cotejados": len(airports), "aeropuertos_columna_E": sum(bool(r.get("E")) for r in rows), "aerodromos_integrantes_SAM_columna_F": sum(bool(r.get("F")) for r in rows), "atractivos": len(destinations), "atractivos_cotejados": sum(bool(d.get("verificado")) for d in destinations), "servicio_pasajeros_documentado": sum(a["servicioComercial"] is True for a in airports), "regular_excluido_segun_permiso_2025": sum(a["servicioComercial"] is False for a in airports), "servicio_pendiente": sum(a["servicioComercial"] is None for a in airports)}, ensure_ascii=False, indent=2))
