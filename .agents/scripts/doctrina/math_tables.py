"""Verificación aritmética determinista sobre SUMMARY.md y tablas consolidadas de memorias."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .common import _chk_close, _iter_md_tables, _parse_num


def check_md_capex_and_summaries(
    root: Path,
    f_yaml: dict[str, Any] | None,
    errors: list[str],
    warnings: list[str],
    fired: dict[str, int],
) -> None:
    capex_key_map = {
        "subsidios_electricos": "electricos_capex",
        "subsidios_combustibles": "combustibles_capex",
        "reforma_fiscal_tributaria": "fiscal_capex",
    }
    for sp in sorted((root / "proyectos_ley").glob("*/SUMMARY.md")):
        sub = sp.parent.name
        rel_s = sp.relative_to(root).as_posix()
        s_lines = sp.read_text(encoding="utf-8").splitlines()
        ckey = capex_key_map.get(sub)

        for tbl in _iter_md_tables(s_lines):
            capex_col = next((i for i, c in enumerate(tbl[0][1]) if "capex" in c.lower()), None)
            if capex_col is None:
                continue
            tot_idx = next(
                (r_i for r_i, (_, c) in enumerate(tbl[1:], start=1) if "total" in c[0].lower() and "capex" in c[0].lower()),
                None,
            )
            if tot_idx is not None and capex_col < len(tbl[tot_idx][1]):
                declared_tot = _parse_num(tbl[tot_idx][1][capex_col])
                phase_vals = [_parse_num(c[capex_col]) for _, c in tbl[1:tot_idx] if capex_col < len(c)]
                if declared_tot is not None and phase_vals and all(v is not None for v in phase_vals):
                    if ckey:
                        fired[ckey] += 1
                    _chk_close(errors, "ERROR [M2-Math-CAPEX]", f"{rel_s}:{tbl[tot_idx][0]}", "suma tabla TOTAL CAPEX", sum(v for v in phase_vals if v is not None), declared_tot, 0.05)

        for ln, line in enumerate(s_lines, 1):
            if line.strip().startswith("|") or "TOTAL CAPEX" not in line.upper() or "|" not in line:
                continue
            segs = line.split("|")
            tot_pos = next((i for i, sg in enumerate(segs) if "TOTAL CAPEX" in sg.upper()), None)
            if tot_pos is None:
                continue
            m_tot = re.search(r":[\s*`]*([+-]?\d[\d,]*(?:\.\d+)?)\s*M\b", segs[tot_pos])
            if not m_tot:
                continue
            phase_nums = [
                float(m.group(1).replace(",", ""))
                for sg in segs[:tot_pos]
                if (m := re.search(r":[\s*`]*([+-]?\d[\d,]*(?:\.\d+)?)\s*M\b", sg))
            ]
            if len(phase_nums) >= 2:
                if ckey:
                    fired[ckey] += 1
                _chk_close(errors, "ERROR [M2-Math-CAPEX]", f"{rel_s}:{ln}", "suma fases inline TOTAL CAPEX", sum(phase_nums), float(m_tot.group(1).replace(",", "")), 0.05)

    se_sum = root / "proyectos_ley/subsidios_electricos/SUMMARY.md"
    if se_sum.is_file():
        se_rel = se_sum.relative_to(root).as_posix()
        for ln, line in enumerate(se_sum.read_text(encoding="utf-8").splitlines(), 1):
            if "Cobertura Déficit PGE" in line:
                for yr, pct_s, num_s, den_s in re.findall(r"(\d{4})\s+`?([\d,.]+)%`?\s*\(`?([\d,.]+)\s*M`?\s*de\s*`?([\d,.]+)\s*M\s*USD`?\)", line):
                    fired["electricos_pge"] += 1
                    _chk_close(errors, "ERROR [M2-Math-Summary]", f"{se_rel}:{ln}", f"Cobertura PGE {yr}", float(num_s.replace(",", "")) / float(den_s.replace(",", "")) * 100.0, float(pct_s.replace(",", "")), 0.15)
            elif "Ingresos / Ahorros" in line and "Total" in line and "→" in line:
                left, right = line.split("→", 1)
                comps = re.findall(r"\+([\d,.]+)(?:[–-]([\d,.]+))?\s*M\b", left)
                m_tot = re.search(r"Total\s+`?([\d,.]+)[–-]([\d,.]+)\s*M\s*USD", right)
                if comps and m_tot:
                    fired["electricos_ahorros"] += 1
                    s_min = sum(float(a.replace(",", "")) for a, _ in comps)
                    s_max = sum(float((b or a).replace(",", "")) for a, b in comps)
                    d_min, d_max = float(m_tot.group(1).replace(",", "")), float(m_tot.group(2).replace(",", ""))
                    _chk_close(errors, "ERROR [M2-Math-Summary]", f"{se_rel}:{ln}", "ahorro anual mínimo", s_min, d_min, 0.1)
                    if abs(s_max - d_max) > 0.1:
                        warnings.append(
                            f"WARN [M2-Math-Drift] {se_rel}:{ln}: suma techo de rubros ({s_max:.2f} M USD, por LOPAM/LOD +45–75 M) supera en {s_max - d_max:+.2f} M USD al Total declarado ({d_max:.2f} M USD heredado de Memoria_Tecnica_Economica.md:349)"
                        )

    sc_sum = root / "proyectos_ley/subsidios_combustibles/SUMMARY.md"
    if sc_sum.is_file():
        sc_rel = sc_sum.relative_to(root).as_posix()
        capex_cam: float | None = None
        for ln, line in enumerate(sc_sum.read_text(encoding="utf-8").splitlines(), 1):
            m_cr = re.search(r"Payback Crudo.*?`?([\d,.]+)\s*USD`?\s*CAPEX.*?`?([\d,.]+)\s*USD/año`?\s*ahorro bruto.*?`?([\d,.]+)%`?\s*fiscal\s*=\s*`?([\d,.]+)\s*USD/año.*?`?([\d,.]+)\s*años", line)
            if m_cr:
                fired["combustibles_payback_crudo"] += 1
                capex_cam, bruto, tasa, neto, pb_cr = (float(m_cr.group(i).replace(",", "")) for i in range(1, 6))
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{sc_rel}:{ln}", "flujo neto tras tasa 36.25%", bruto * (1.0 - tasa / 100.0), neto, 0.5)
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{sc_rel}:{ln}", "Payback Crudo camaronera", capex_cam / neto, pb_cr, 0.02)
            m_ac = re.search(r"Payback Acelerado.*?=\s*`?([\d,.]+)\s*USD/año.*?`?([\d,.]+)\s*años", line)
            if m_ac and capex_cam is not None:
                fired["combustibles_payback_acel"] += 1
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{sc_rel}:{ln}", "Payback Acelerado camaronera", capex_cam / float(m_ac.group(1).replace(",", "")), float(m_ac.group(2).replace(",", "")), 0.02)

    rf_sum = root / "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md"
    if rf_sum.is_file():
        rf_rel = rf_sum.relative_to(root).as_posix()
        for ln, line in enumerate(rf_sum.read_text(encoding="utf-8").splitlines(), 1):
            m_tr = re.search(r"Trayectoria Fiscal.*?`?([\d,.]+)%`?.*?\(`?(-?[\d,.]+)`?\s*→.*?`?(-?[\d,.]+)\s*M\s*USD", line)
            if m_tr:
                fired["fiscal_trayectoria"] += 1
                pct_d, base_d, y1_d = float(m_tr.group(1).replace(",", "")), abs(float(m_tr.group(2).replace(",", ""))), abs(float(m_tr.group(3).replace(",", "")))
                _chk_close(errors, "ERROR [M2-Math-Summary]", f"{rf_rel}:{ln}", "reducción déficit Año 1", (base_d - y1_d) / base_d * 100.0, pct_d, 0.15)
            m_pb = re.search(r"Payback Crudo.*?Flujo neto Año 1 de\s*`?([\d,.]+)\s*M\s*USD`?\s*frente a\s*`?([\d,.]+)\s*M\s*USD`?\s*CAPEX.*?`?([\d,.]+)\s*años", line)
            if m_pb:
                fired["fiscal_payback"] += 1
                flujo, capex, pb_yr = (float(m_pb.group(i).replace(",", "")) for i in range(1, 4))
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{rf_rel}:{ln}", "Payback Crudo fiscal", capex / flujo, pb_yr, 0.001)
            if f_yaml and re.search(r"\b140\s*M\s*Y3\b", line):
                if f_yaml.get("cnt_sociedad_anonima", {}).get("impacto_financiero", {}).get("ano_3_dividendos_netos_usd") == 150000000:
                    warnings.append(
                        f"WARN [M2-Math-Drift] {rf_rel}:{ln}: cita '140 M Y3 CNT' vs 150.0 M USD en config/reformas/reforma_fiscal_tributaria.yaml y Memoria_Tecnica_Economica.md:264"
                    )


def check_memorias_tables(
    root: Path, errors: list[str], fired: dict[str, int]
) -> None:
    rf_mem = root / "proyectos_ley/reforma_fiscal_tributaria/Memoria_Tecnica_Economica.md"
    if rf_mem.is_file():
        rf_mrel = rf_mem.relative_to(root).as_posix()
        for tbl in _iter_md_tables(rf_mem.read_text(encoding="utf-8").splitlines()):
            tot_idx = next((i for i, (_, c) in enumerate(tbl) if "TOTAL MEDIDAS COMPENSATORIAS" in c[0].upper()), None)
            bal_idx = next((i for i, (_, c) in enumerate(tbl) if "BALANCE FISCAL NETO" in c[0].upper()), None)
            if tot_idx is None or bal_idx is None:
                continue
            fired["fiscal_memoria_tabla"] += 1
            def_idx = next((i for i, (_, c) in enumerate(tbl[:tot_idx]) if "DÉFICIT FISCAL BASE" in c[0].upper()), None)
            iva_idx = next((i for i, (_, c) in enumerate(tbl[:tot_idx]) if "PÉRDIDA BRUTA REDUCCIÓN IVA" in c[0].upper()), None)
            start_m = (iva_idx + 1) if iva_idx is not None else 1
            for col_idx, col_lbl in ((1, "Año 1"), (2, "Año 3")):
                m_sum = sum(_parse_num(tbl[r][1][col_idx]) or 0.0 for r in range(start_m, tot_idx))
                tot_decl, bal_decl = _parse_num(tbl[tot_idx][1][col_idx]), _parse_num(tbl[bal_idx][1][col_idx])
                if tot_decl is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{rf_mrel}:{tbl[tot_idx][0]}", f"TOTAL MEDIDAS {col_lbl}", m_sum, tot_decl, 0.1)
                if None not in (def_idx, iva_idx, tot_decl, bal_decl):
                    assert def_idx is not None and iva_idx is not None and tot_decl is not None and bal_decl is not None
                    d_v, i_v = _parse_num(tbl[def_idx][1][col_idx]), _parse_num(tbl[iva_idx][1][col_idx])
                    if d_v is not None and i_v is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{rf_mrel}:{tbl[bal_idx][0]}", f"BALANCE FISCAL {col_lbl}", d_v + i_v + tot_decl, bal_decl, 0.1)

    cb_bal = root / "proyectos_ley/subsidios_combustibles/Balance_Subsidios_Dinamicos_Hoy.md"
    if cb_bal.is_file():
        cb_brel = cb_bal.relative_to(root).as_posix()
        for tbl in _iter_md_tables(cb_bal.read_text(encoding="utf-8").splitlines()):
            t1_tot = next((i for i, (_, c) in enumerate(tbl) if "TOTAL SUBSIDIOS DIRECTOS" in c[0].upper()), None)
            if t1_tot is not None:
                fired["combustibles_balance_t1"] += 1
                sums = [0.0, 0.0, 0.0]
                for ln, c in tbl[1:t1_tot]:
                    v1, v2, v3, v4 = (_parse_num(c[k]) for k in (1, 2, 3, 4))
                    if None not in (v1, v2, v3):
                        assert v1 is not None and v2 is not None and v3 is not None
                        sums[0] += v1; sums[1] += v2; sums[2] += v3
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{ln}", f"fila '{c[0][:30]}' Base+Ahorro=Remanente", v1 + v2, v3, 0.05)
                        if v4 is not None and abs(v1) > 0:
                            _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{ln}", f"fila '{c[0][:30]}' variación %", v2 / v1 * 100.0, v4, 0.05)
                tot_ln, tot_c = tbl[t1_tot]
                for idx_c, nm in ((1, "Base Previo"), (2, "Ahorro HOY"), (3, "Remanente")):
                    if (dv := _parse_num(tot_c[idx_c])) is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tot_ln}", f"TOTAL {nm}", sums[idx_c - 1], dv, 0.05)

            t2_sub = next((i for i, (_, c) in enumerate(tbl) if "SUBTOTAL AHORRO DIRECTO" in c[0].upper()), None)
            t2_tot = next((i for i, (_, c) in enumerate(tbl) if "ALIVIO FISCAL TOTAL CONSOLIDADO" in c[0].upper()), None)
            if t2_sub is not None and t2_tot is not None:
                fired["combustibles_balance_t2"] += 1
                tot_val, sub_decl = _parse_num(tbl[t2_tot][1][2]), _parse_num(tbl[t2_sub][1][2])
                sub_calc = sum(_parse_num(c[2]) or 0.0 for _, c in tbl[1:t2_sub])
                if sub_decl is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tbl[t2_sub][0]}", "SUBTOTAL AHORRO DIRECTO", sub_calc, sub_decl, 0.05)
                extra_rows = sum(_parse_num(c[2]) or 0.0 for _, c in tbl[t2_sub + 1 : t2_tot])
                if sub_decl is not None and tot_val is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tbl[t2_tot][0]}", "ALIVIO FISCAL TOTAL", sub_decl + extra_rows, tot_val, 0.05)
                    pct_sum = 0.0
                    for r_i, (ln, c) in enumerate(tbl[1:t2_tot], start=1):
                        if r_i == t2_sub:
                            continue
                        mv, pv = _parse_num(c[2]), _parse_num(c[3])
                        if mv is not None and pv is not None:
                            pct_sum += pv
                            _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{ln}", f"% sobre Total '{c[0][:25]}'", mv / tot_val * 100.0, pv, 0.05)
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tbl[t2_tot][0]}", "suma % componentes", pct_sum, 100.0, 0.1)

    cb_mem = root / "proyectos_ley/subsidios_combustibles/Memoria_Tecnica_Economica_Combustibles.md"
    if cb_mem.is_file():
        cb_mrel = cb_mem.relative_to(root).as_posix()
        for tbl in _iter_md_tables(cb_mem.read_text(encoding="utf-8").splitlines()):
            s1 = next((i for i, (_, c) in enumerate(tbl) if "SUBTOTAL AHORRO SUBSIDIOS" in c[0].upper()), None)
            s2 = next((i for i, (_, c) in enumerate(tbl) if "SUBTOTAL AHORRO DIRECTO" in c[0].upper()), None)
            st_tot = next((i for i, (_, c) in enumerate(tbl) if "TOTAL ALIVIO FISCAL CONSOLIDADO" in c[0].upper()), None)
            if None not in (s1, s2, st_tot):
                assert s1 is not None and s2 is not None and st_tot is not None
                fired["combustibles_memoria_7col"] += 1
                for col in range(1, len(tbl[st_tot][1])):
                    col_name = tbl[0][1][col] if col < len(tbl[0][1]) else f"col{col}"
                    base_calc = sum(_parse_num(tbl[r][1][col]) or 0.0 for r in range(1, s1))
                    base_decl, dir_decl, tot_decl = (_parse_num(tbl[idx][1][col]) for idx in (s1, s2, st_tot))
                    if base_decl is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_mrel}:{tbl[s1][0]}", f"{col_name} SUBTOTAL BASE", base_calc, base_decl, 0.05)
                    if base_decl is not None and dir_decl is not None:
                        tp_val = sum(_parse_num(tbl[r][1][col]) or 0.0 for r in range(s1 + 1, s2))
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_mrel}:{tbl[s2][0]}", f"{col_name} SUBTOTAL DIRECTO", base_decl + tp_val, dir_decl, 0.05)
                    if dir_decl is not None and tot_decl is not None:
                        iva_val = sum(_parse_num(tbl[r][1][col]) or 0.0 for r in range(s2 + 1, st_tot))
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_mrel}:{tbl[st_tot][0]}", f"{col_name} TOTAL CONSOLIDADO", dir_decl + iva_val, tot_decl, 0.05)

    se_bom = root / "proyectos_ley/subsidios_electricos/Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md"
    if se_bom.is_file():
        bom_rel = se_bom.relative_to(root).as_posix()
        for tbl in _iter_md_tables(se_bom.read_text(encoding="utf-8").splitlines()):
            fob_idx = next((i for i, (_, c) in enumerate(tbl) if "COSTO TOTAL INDUSTRIAL FOB" in c[0].upper()), None)
            pvp_idx = next((i for i, (_, c) in enumerate(tbl) if "PVP FINAL" in c[0].upper()), None)
            if fob_idx is not None:
                fired["placa_220v_bom"] += 1
                fob_calc = sum(_parse_num(tbl[r][1][2]) or 0.0 for r in range(1, fob_idx))
                fob_decl = _parse_num(tbl[fob_idx][1][2])
                if fob_decl is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{bom_rel}:{tbl[fob_idx][0]}", "BOM Placa 220V FOB", fob_calc, fob_decl, 0.05)
                if pvp_idx is not None and fob_decl is not None:
                    pvp_calc = fob_decl + sum(_parse_num(tbl[r][1][2]) or 0.0 for r in range(fob_idx + 1, pvp_idx))
                    if (pvp_decl := _parse_num(tbl[pvp_idx][1][2])) is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{bom_rel}:{tbl[pvp_idx][0]}", "BOM Placa 220V PVP", pvp_calc, pvp_decl, 0.05)
