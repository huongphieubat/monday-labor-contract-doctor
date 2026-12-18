#!/usr/bin/env python3
"""Cong cu thong ke kiem dinh thuc dia Pha 2 (Buoc A/B/C) cho MONDAY Web Legal Doctor.

Thuan thu vien chuan Python 3 (khong dung numpy/scipy):
- Can duoi khoang tin cay Clopper-Pearson mot phia 95% (alpha = 0.05) dung math.lgamma + chia doi.
- Kiem tra chong nhiem du lieu giua tap Pilot Buoc A va tap Kiem dinh Buoc B (PILOT_DATA_CONTAMINATION).
- Danh gia dieu kien mo khoa nhan Do GA cho quy tac Do tu dong (khoa tran Vang LOCK_YELLOW_CEILING neu thieu dieu kien).
- Tinh Recall, FPR tren tap Buoc C gan nhan mu (co mau toi thieu 30 website, xu ly mau so bang 0 an toan).
- Tinh he so dong thuan Cohen's kappa giua 02 chuyen gia phap ly (>= 20% mau gan nhan kep, nguong >= 0.60).
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple
from urllib.parse import urlsplit


ALPHA_ONE_SIDED_95 = 0.05
MIN_PRECISION_LOWER_BOUND = 0.90
MIN_STEP_C_WEBSITES = 30
MIN_DOUBLE_LABEL_RATIO = 0.20
MIN_COHEN_KAPPA = 0.60
BISECTION_ITERATIONS = 100


@dataclass
class ContaminationReport:
    contaminated: bool
    code: Optional[str]
    pilotDomainCount: int
    validationDomainCount: int
    overlappingDomains: List[str] = field(default_factory=list)


@dataclass
class KappaRuleResult:
    ruleId: str
    observationCount: int
    observedAgreement: Optional[float]
    expectedAgreement: Optional[float]
    kappa: Optional[float]
    threshold: float
    doubleLabelRatio: Optional[float]
    minDoubleLabelRatio: float
    eligibleForAuto: bool
    excludedFromAuto: bool
    flags: List[str] = field(default_factory=list)
    reasons: List[str] = field(default_factory=list)
    boundaryNote: Optional[str] = None


@dataclass
class RecallFprRuleResult:
    ruleId: str
    tp: int
    fp: int
    fn: int
    tn: int
    recall: Optional[float]
    fpr: Optional[float]
    precision: Optional[float]
    totalEvaluated: int


@dataclass
class RedGaRuleResult:
    ruleId: str
    k: int
    n: int
    pointPrecision: Optional[float]
    clopperPearsonLower95: float
    precisionLowerThreshold: float
    precisionPassed: bool
    verifiedByStatus: str
    verifiedByValid: bool
    verifiedBySource: str
    pilotContaminated: bool
    overlappingDomains: List[str]
    kappaValue: Optional[float]
    kappaExcluded: bool
    gaRedUnlocked: bool
    maxDisplayLevel: str
    flags: List[str] = field(default_factory=list)
    reasons: List[str] = field(default_factory=list)


def _log_binom_pmf(i: int, n: int, p: float) -> float:
    """Tinh log(C(n, i) * p^i * (1 - p)^(n - i)) bang math.lgamma de tranh tran so."""
    if p <= 0.0:
        return 0.0 if i == 0 else -math.inf
    if p >= 1.0:
        return 0.0 if i == n else -math.inf
    log_comb = math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
    return log_comb + i * math.log(p) + (n - i) * math.log1p(-p)


def binomial_upper_tail(k: int, n: int, p: float) -> float:
    """Tinh chinh xac P(X >= k | X ~ Binomial(n, p)) dung log-sum-exp."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0

    log_terms = [_log_binom_pmf(i, n, p) for i in range(k, n + 1)]
    max_log = max(log_terms)
    if math.isinf(max_log) and max_log < 0:
        return 0.0
    total = sum(math.exp(lt - max_log) for lt in log_terms)
    val = math.exp(max_log) * total
    if val < 0.0:
        return 0.0
    if val > 1.0:
        return 1.0
    return val


def clopper_pearson_lower_bound(
    k: int,
    n: int,
    alpha: float = ALPHA_ONE_SIDED_95,
    iterations: int = BISECTION_ITERATIONS,
) -> float:
    """Tinh can duoi khoang tin cay Clopper-Pearson mot phia (1 - alpha) cho k/n.

    - Neu n <= 0 hoac k <= 0: tra ve 0.0.
    - Neu k == n: tra ve alpha ** (1 / n).
    - Neu 0 < k < n: giai P(X >= k | n, p) = alpha bang chia doi (mac dinh 100 vong lap, sai so < 1e-12).
    """
    if not isinstance(k, int) or isinstance(k, bool) or not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("k va n phai la so nguyen")
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha phai nam trong khoang (0, 1)")
    if n <= 0 or k <= 0:
        return 0.0
    if k > n:
        raise ValueError(f"k ({k}) khong duoc lon hon n ({n})")
    if k == n:
        return float(alpha ** (1.0 / n))

    lo = 0.0
    hi = 1.0
    loops = max(80, int(iterations))
    for _ in range(loops):
        mid = 0.5 * (lo + hi)
        if binomial_upper_tail(k, n, mid) < alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def normalize_domain(raw: str) -> str:
    """Chuan hoa URL hoac ten mien ve hostname chu thuong khong co 'www.' va khong co cong/duong dan."""
    if not isinstance(raw, str):
        return ""
    text = raw.strip().lower()
    if not text:
        return ""
    if "://" not in text:
        parsed = urlsplit(f"https://{text}")
    else:
        parsed = urlsplit(text)
    host = (parsed.hostname or "").strip().lower().rstrip(".")
    if host.startswith("www.") and len(host) > 4:
        host = host[4:]
    return host


def extract_domains_from_items(items: Iterable[Any]) -> List[str]:
    """Trich xuat va chuan hoa danh sach domain tu mang chuoi hoac doi tuong chua domain/url."""
    domains: set[str] = set()
    for item in items:
        if isinstance(item, str):
            norm = normalize_domain(item)
            if norm:
                domains.add(norm)
        elif isinstance(item, Mapping):
            for key in ("domain", "url", "host", "hostname", "website"):
                val = item.get(key)
                if isinstance(val, str) and val.strip():
                    norm = normalize_domain(val)
                    if norm:
                        domains.add(norm)
                    break
    return sorted(domains)


def extract_pilot_domains(pilot_data: Optional[Mapping[str, Any]]) -> List[str]:
    """Trich xuat toan bo domain tu tap Pilot Buoc A."""
    if not isinstance(pilot_data, Mapping):
        return []
    raw_items: List[Any] = []
    for key in ("domains", "pilotDomains", "websites", "samples"):
        val = pilot_data.get(key)
        if isinstance(val, list):
            raw_items.extend(val)
    strata = pilot_data.get("strata")
    if isinstance(strata, list):
        for stratum in strata:
            if isinstance(stratum, Mapping):
                for key in ("domains", "websites", "samples"):
                    val = stratum.get(key)
                    if isinstance(val, list):
                        raw_items.extend(val)
    return extract_domains_from_items(raw_items)


def check_pilot_contamination(
    pilot_domains: Iterable[str],
    validation_domains: Iterable[str],
) -> ContaminationReport:
    """Kiem tra trung lap domain/URL giua tap Pilot Buoc A va tap Kiem dinh Buoc B."""
    pilot_set = set(extract_domains_from_items(pilot_domains))
    val_set = set(extract_domains_from_items(validation_domains))
    overlap = sorted(pilot_set.intersection(val_set))
    contaminated = len(overlap) > 0
    return ContaminationReport(
        contaminated=contaminated,
        code="PILOT_DATA_CONTAMINATION" if contaminated else None,
        pilotDomainCount=len(pilot_set),
        validationDomainCount=len(val_set),
        overlappingDomains=overlap,
    )


def is_valid_verified_by(verified_by: Any) -> Tuple[bool, str]:
    """Kiem tra chu ky xac thuc phap ly verifiedBy (bat buoc status == 'verified')."""
    if not isinstance(verified_by, Mapping):
        return False, "missing"
    status = str(verified_by.get("status") or "").strip()
    if status.lower() != "verified":
        return False, status or "missing"
    if "reviewer" in verified_by:
        reviewer = str(verified_by.get("reviewer") or "").strip()
        if not reviewer:
            return False, "verified-missing-reviewer"
    if "reviewedDate" in verified_by:
        reviewed_date = str(verified_by.get("reviewedDate") or "").strip()
        if not reviewed_date:
            return False, "verified-missing-date"
    return True, status


def compute_recall_fpr(tp: int, fp: int, fn: int, tn: int) -> Tuple[Optional[float], Optional[float], Optional[float]]:
    """Tinh Recall = TP / (TP + FN), FPR = FP / (FP + TN), Precision = TP / (TP + FP).

    Xu ly an toan mau so bang 0 bang cach tra ve None (null trong JSON).
    """
    for name, val in (("tp", tp), ("fp", fp), ("fn", fn), ("tn", tn)):
        if not isinstance(val, int) or isinstance(val, bool) or val < 0:
            raise ValueError(f"{name} phai la so nguyen khong am")
    recall = (tp / (tp + fn)) if (tp + fn) > 0 else None
    fpr = (fp / (fp + tn)) if (fp + tn) > 0 else None
    precision = (tp / (tp + fp)) if (tp + fp) > 0 else None
    return recall, fpr, precision


def _build_contingency_matrix_from_pairs(pairs: Sequence[Tuple[Any, Any]]) -> List[List[int]]:
    labels: List[Any] = []
    seen = set()
    for a, b in pairs:
        if a not in seen:
            seen.add(a)
            labels.append(a)
        if b not in seen:
            seen.add(b)
            labels.append(b)
    idx = {lbl: i for i, lbl in enumerate(labels)}
    size = len(labels)
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    for a, b in pairs:
        matrix[idx[a]][idx[b]] += 1
    return matrix


def compute_cohens_kappa(
    *,
    pairs: Optional[Sequence[Sequence[Any]]] = None,
    rater_a: Optional[Sequence[Any]] = None,
    rater_b: Optional[Sequence[Any]] = None,
    matrix: Optional[Sequence[Sequence[int]]] = None,
    confusion: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """Tinh he so dong thuan Cohen's kappa giua 02 chuyen gia.

    Ho tro dau vao dang cap nhan (pairs), hai danh sach (rater_a, rater_b),
    ma tran nham lan vuong (matrix), hoac doi tuong 2x2 (confusion).
    Xu ly chuan bien p_e == 1.0:
      - neu p_o == 1.0 -> kappa = 1.0 kem ghi chu SINGLE_LABEL_PERFECT_AGREEMENT
      - nguoc lai -> kappa = 0.0 kem ghi chu ZERO_VARIANCE_EXPECTED_AGREEMENT
    """
    mat: List[List[int]]
    if matrix is not None:
        mat = [[int(cell) for cell in row] for row in matrix]
        if not mat or any(len(row) != len(mat) for row in mat):
            raise ValueError("matrix phai la ma tran vuong khac rong")
        if any(cell < 0 for row in mat for cell in row):
            raise ValueError("phan tu trong matrix khong duoc am")
    elif confusion is not None:
        a = int(confusion.get("agreePositive", confusion.get("tp", 0)))
        b = int(confusion.get("raterAOnly", confusion.get("fp", 0)))
        c = int(confusion.get("raterBOnly", confusion.get("fn", 0)))
        d = int(confusion.get("agreeNegative", confusion.get("tn", 0)))
        if min(a, b, c, d) < 0:
            raise ValueError("cac o trong confusion khong duoc am")
        mat = [[a, b], [c, d]]
    elif pairs is not None:
        norm_pairs: List[Tuple[Any, Any]] = []
        for entry in pairs:
            if not isinstance(entry, (list, tuple)) or len(entry) != 2:
                raise ValueError("moi phan tu trong pairs phai gom dung 2 nhan [raterA, raterB]")
            norm_pairs.append((entry[0], entry[1]))
        mat = _build_contingency_matrix_from_pairs(norm_pairs) if norm_pairs else []
    elif rater_a is not None and rater_b is not None:
        if len(rater_a) != len(rater_b):
            raise ValueError("rater_a va rater_b phai co cung do dai")
        norm_pairs = list(zip(rater_a, rater_b))
        mat = _build_contingency_matrix_from_pairs(norm_pairs) if norm_pairs else []
    else:
        mat = []

    total = sum(sum(row) for row in mat)
    if total == 0:
        return {
            "observationCount": 0,
            "observedAgreement": None,
            "expectedAgreement": None,
            "kappa": None,
            "boundaryNote": "NO_OBSERVATIONS",
        }

    k_dim = len(mat)
    diag = sum(mat[i][i] for i in range(k_dim))
    p_o = diag / total
    row_totals = [sum(mat[i]) for i in range(k_dim)]
    col_totals = [sum(mat[i][j] for i in range(k_dim)) for j in range(k_dim)]
    p_e = sum((row_totals[i] / total) * (col_totals[i] / total) for i in range(k_dim))

    if abs(1.0 - p_e) < 1e-15:
        if abs(1.0 - p_o) < 1e-15:
            return {
                "observationCount": total,
                "observedAgreement": 1.0,
                "expectedAgreement": 1.0,
                "kappa": 1.0,
                "boundaryNote": "SINGLE_LABEL_PERFECT_AGREEMENT",
            }
        return {
            "observationCount": total,
            "observedAgreement": p_o,
            "expectedAgreement": 1.0,
            "kappa": 0.0,
            "boundaryNote": "ZERO_VARIANCE_EXPECTED_AGREEMENT",
        }

    kappa = (p_o - p_e) / (1.0 - p_e)
    return {
        "observationCount": total,
        "observedAgreement": p_o,
        "expectedAgreement": p_e,
        "kappa": kappa,
        "boundaryNote": None,
    }


def evaluate_kappa_rule(
    rule_id: str,
    entry: Mapping[str, Any],
    double_label_ratio: Optional[float],
    min_kappa: float = MIN_COHEN_KAPPA,
    min_double_label_ratio: float = MIN_DOUBLE_LABEL_RATIO,
) -> KappaRuleResult:
    """Danh gia Cohen's kappa cho mot quy tac va gan co EXCLUDE_FROM_AUTO neu khong dat."""
    stats = compute_cohens_kappa(
        pairs=entry.get("pairs"),
        rater_a=entry.get("raterA"),
        rater_b=entry.get("raterB"),
        matrix=entry.get("matrix"),
        confusion=entry.get("confusion"),
    )
    kappa = stats["kappa"]
    flags: List[str] = []
    reasons: List[str] = []

    if double_label_ratio is None or double_label_ratio < min_double_label_ratio:
        flags.append("INSUFFICIENT_DOUBLE_LABEL_RATIO")
        ratio_txt = "null" if double_label_ratio is None else f"{double_label_ratio:.2%}"
        reasons.append(
            f"Ty le mau gan nhan kep ({ratio_txt}) thap hon nguong toi thieu {min_double_label_ratio:.0%}."
        )

    if kappa is None:
        flags.append("NO_KAPPA_DATA")
        reasons.append("Chua co du lieu gan nhan kep cua 02 chuyen gia de tinh Cohen's kappa.")
    elif kappa < min_kappa:
        flags.append("KAPPA_BELOW_THRESHOLD")
        reasons.append(
            f"Cohen's kappa = {kappa:.4f} thap hon nguong {min_kappa:.2f}; loai khoi che do phan dinh tu dong (auto)."
        )

    excluded = len(flags) > 0
    if excluded:
        flags.insert(0, "EXCLUDE_FROM_AUTO")

    return KappaRuleResult(
        ruleId=rule_id,
        observationCount=stats["observationCount"],
        observedAgreement=stats["observedAgreement"],
        expectedAgreement=stats["expectedAgreement"],
        kappa=kappa,
        threshold=min_kappa,
        doubleLabelRatio=double_label_ratio,
        minDoubleLabelRatio=min_double_label_ratio,
        eligibleForAuto=not excluded,
        excludedFromAuto=excluded,
        flags=flags,
        reasons=reasons,
        boundaryNote=stats["boundaryNote"],
    )


def evaluate_red_ga_rule(
    *,
    rule_id: str,
    k: int,
    n: int,
    verified_by: Any,
    verified_by_source: str,
    pilot_contamination: ContaminationReport,
    kappa_result: Optional[KappaRuleResult] = None,
    alpha: float = ALPHA_ONE_SIDED_95,
    precision_threshold: float = MIN_PRECISION_LOWER_BOUND,
) -> RedGaRuleResult:
    """Danh gia day du 04 dieu kien dong thoi de mo khoa nhan Do GA cho quy tac Do tu dong."""
    lower95 = clopper_pearson_lower_bound(k, n, alpha=alpha)
    point_prec = (k / n) if n > 0 else None
    precision_passed = lower95 >= precision_threshold

    vb_valid, vb_status = is_valid_verified_by(verified_by)
    kappa_excluded = bool(kappa_result.excludedFromAuto) if kappa_result is not None else False
    kappa_val = kappa_result.kappa if kappa_result is not None else None

    flags: List[str] = []
    reasons: List[str] = []

    if not vb_valid:
        flags.append("MISSING_LEGAL_VERIFIED_BY")
        reasons.append(
            f"Chua co chu ky phap ly verifiedBy hop le (trang thai hien tai: {vb_status}, nguon: {verified_by_source})."
        )

    if pilot_contamination.contaminated:
        flags.append("PILOT_DATA_CONTAMINATION")
        reasons.append(
            "Phat hien nhiem du lieu giua tap Pilot Buoc A va tap Kiem dinh Buoc B "
            f"({', '.join(pilot_contamination.overlappingDomains)})."
        )

    if not precision_passed:
        flags.append("PRECISION_LOWER_BOUND_BELOW_90")
        reasons.append(
            f"Can duoi Clopper-Pearson mot phia 95% dat {lower95:.5f} ({k}/{n}), "
            f"thap hon nguong mo khoa {precision_threshold:.2f} (toi thieu 29/29 hoac 46/47)."
        )

    if kappa_excluded:
        flags.append("EXCLUDED_BY_LOW_KAPPA")
        if kappa_result is not None and kappa_result.reasons:
            reasons.extend(kappa_result.reasons)
        else:
            reasons.append("Quy tac bi loai khoi che do auto do Cohen's kappa khong dat nguong.")

    ga_unlocked = len(flags) == 0
    if not ga_unlocked:
        flags.insert(0, "LOCK_YELLOW_CEILING")
        max_display = "YELLOW"
    else:
        max_display = "RED"

    return RedGaRuleResult(
        ruleId=rule_id,
        k=k,
        n=n,
        pointPrecision=point_prec,
        clopperPearsonLower95=lower95,
        precisionLowerThreshold=precision_threshold,
        precisionPassed=precision_passed,
        verifiedByStatus=vb_status,
        verifiedByValid=vb_valid,
        verifiedBySource=verified_by_source,
        pilotContaminated=pilot_contamination.contaminated,
        overlappingDomains=list(pilot_contamination.overlappingDomains),
        kappaValue=kappa_val,
        kappaExcluded=kappa_excluded,
        gaRedUnlocked=ga_unlocked,
        maxDisplayLevel=max_display,
        flags=flags,
        reasons=reasons,
    )


def _index_cards_verified_by(cards_data: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
    index: Dict[str, Any] = {}
    if not isinstance(cards_data, Mapping):
        return index
    cards = cards_data.get("cards")
    if isinstance(cards, list):
        for card in cards:
            if isinstance(card, Mapping) and card.get("ruleId"):
                index[str(card["ruleId"])] = card.get("verifiedBy")
    return index


def analyze_validation_dataset(
    data: Mapping[str, Any],
    *,
    cards_data: Optional[Mapping[str, Any]] = None,
    pilot_data: Optional[Mapping[str, Any]] = None,
) -> Dict[str, Any]:
    """Phan tich toan bo du lieu kiem dinh Buoc A/B/C va xuat bao cao cau truc."""
    metadata = data.get("metadata") if isinstance(data.get("metadata"), Mapping) else {}
    cards_vb_index = _index_cards_verified_by(cards_data)

    # 1. Pilot governance & domain extraction
    pilot_warnings: List[str] = []
    pilot_domains_list: List[str] = []
    if pilot_data is not None:
        pilot_domains_list.extend(extract_pilot_domains(pilot_data))
        if pilot_data.get("allowPrecisionPublication") is not False:
            pilot_warnings.append(
                "Tep Pilot Buoc A thieu co khoa cung allowPrecisionPublication=false."
            )
    inline_pilot = data.get("pilotStepA")
    if isinstance(inline_pilot, Mapping):
        pilot_domains_list.extend(extract_pilot_domains(inline_pilot))
        if inline_pilot.get("allowPrecisionPublication") is not False:
            pilot_warnings.append(
                "Muc pilotStepA trong tep dau vao thieu co khoa cung allowPrecisionPublication=false."
            )
    pilot_domains = sorted(set(pilot_domains_list))

    # 2. Step C: Blind Recall & FPR
    step_c_rf = data.get("stepC_blind_recall_fpr")
    if not isinstance(step_c_rf, Mapping):
        step_c_rf = {}
    total_step_c_sites = int(step_c_rf.get("totalWebsites") or 0)
    if total_step_c_sites == 0 and isinstance(step_c_rf.get("websites"), list):
        total_step_c_sites = len(step_c_rf["websites"])
    blind_labeled = bool(step_c_rf.get("blindLabeled", False))
    step_c_flags: List[str] = []
    if total_step_c_sites < MIN_STEP_C_WEBSITES:
        step_c_flags.append("INSUFFICIENT_STEP_C_SAMPLE")
    if not blind_labeled:
        step_c_flags.append("STEP_C_NOT_BLIND_LABELED")

    rf_results: List[RecallFprRuleResult] = []
    sum_tp = sum_fp = sum_fn = sum_tn = 0
    for entry in step_c_rf.get("rules") or []:
        if not isinstance(entry, Mapping):
            continue
        rule_id = str(entry.get("ruleId") or "").strip()
        tp = int(entry.get("tp", 0))
        fp = int(entry.get("fp", 0))
        fn = int(entry.get("fn", 0))
        tn = int(entry.get("tn", 0))
        recall, fpr, precision = compute_recall_fpr(tp, fp, fn, tn)
        sum_tp += tp
        sum_fp += fp
        sum_fn += fn
        sum_tn += tn
        rf_results.append(
            RecallFprRuleResult(
                ruleId=rule_id,
                tp=tp,
                fp=fp,
                fn=fn,
                tn=tn,
                recall=recall,
                fpr=fpr,
                precision=precision,
                totalEvaluated=tp + fp + fn + tn,
            )
        )
    micro_recall, micro_fpr, micro_prec = compute_recall_fpr(sum_tp, sum_fp, sum_fn, sum_tn)

    # 3. Step C: Inter-rater reliability (Cohen's kappa)
    step_c_kappa = data.get("stepC_inter_rater_kappa")
    if not isinstance(step_c_kappa, Mapping):
        step_c_kappa = {}
    kappa_total_sites = int(step_c_kappa.get("totalStepCWebsites") or total_step_c_sites or 0)
    double_labeled_sites = int(step_c_kappa.get("doubleLabeledWebsites") or 0)
    double_label_ratio = (
        (double_labeled_sites / kappa_total_sites) if kappa_total_sites > 0 else None
    )

    kappa_results: List[KappaRuleResult] = []
    kappa_by_rule: Dict[str, KappaRuleResult] = {}
    for entry in step_c_kappa.get("rules") or []:
        if not isinstance(entry, Mapping):
            continue
        rule_id = str(entry.get("ruleId") or "").strip()
        kres = evaluate_kappa_rule(rule_id, entry, double_label_ratio=double_label_ratio)
        kappa_results.append(kres)
        kappa_by_rule[rule_id] = kres

    # 4. Step B: Precision & Red GA unlock gate
    step_b = data.get("stepB_precision")
    if not isinstance(step_b, Mapping):
        step_b = {}
    global_val_domains: List[str] = []
    for key in ("validationDomains", "domains", "websites", "samples"):
        val = step_b.get(key)
        if isinstance(val, list):
            global_val_domains.extend(extract_domains_from_items(val))

    step_b_rules_raw = step_b.get("rules") or []
    all_val_domains = set(global_val_domains)
    for entry in step_b_rules_raw:
        if isinstance(entry, Mapping):
            for key in ("domains", "websites", "samples"):
                val = entry.get(key)
                if isinstance(val, list):
                    all_val_domains.update(extract_domains_from_items(val))

    global_contamination = check_pilot_contamination(pilot_domains, sorted(all_val_domains))

    red_ga_results: List[RedGaRuleResult] = []
    for entry in step_b_rules_raw:
        if not isinstance(entry, Mapping):
            continue
        rule_id = str(entry.get("ruleId") or "").strip()
        k = int(entry.get("truePositives", entry.get("k", 0)))
        n = int(entry.get("totalAlerts", entry.get("n", 0)))

        # Resolve verifiedBy: cards file is authoritative when provided and rule exists
        if cards_data is not None and rule_id in cards_vb_index:
            vb_obj = cards_vb_index[rule_id]
            vb_source = "legal_rule_cards"
        else:
            vb_obj = entry.get("verifiedBy")
            vb_source = "input"

        # Rule-level contamination inherits global dataset contamination and checks rule-local domains
        rule_local_domains: List[str] = list(global_val_domains)
        for key in ("domains", "websites", "samples"):
            val = entry.get(key)
            if isinstance(val, list):
                rule_local_domains.extend(extract_domains_from_items(val))
        rule_contam = check_pilot_contamination(pilot_domains, rule_local_domains)
        if global_contamination.contaminated and not rule_contam.contaminated:
            rule_contam = global_contamination

        res = evaluate_red_ga_rule(
            rule_id=rule_id,
            k=k,
            n=n,
            verified_by=vb_obj,
            verified_by_source=vb_source,
            pilot_contamination=rule_contam,
            kappa_result=kappa_by_rule.get(rule_id),
        )
        red_ga_results.append(res)

    unlocked_count = sum(1 for r in red_ga_results if r.gaRedUnlocked)
    locked_yellow_count = sum(1 for r in red_ga_results if not r.gaRedUnlocked)
    excluded_auto_count = sum(1 for r in kappa_results if r.excludedFromAuto)

    return {
        "schemaVersion": "1.0.0",
        "metadata": {
            "buildSha256": metadata.get("buildSha256"),
            "rulepackVersion": metadata.get("rulepackVersion"),
            "packId": metadata.get("packId"),
            "evaluationDate": metadata.get("evaluationDate"),
            "status": metadata.get("status"),
        },
        "thresholds": {
            "alphaOneSided": ALPHA_ONE_SIDED_95,
            "precisionLowerBoundMin": MIN_PRECISION_LOWER_BOUND,
            "stepCMinWebsites": MIN_STEP_C_WEBSITES,
            "doubleLabelRatioMin": MIN_DOUBLE_LABEL_RATIO,
            "cohensKappaMin": MIN_COHEN_KAPPA,
        },
        "pilotGovernance": {
            "pilotDomainCount": len(pilot_domains),
            "warnings": pilot_warnings,
            "contamination": asdict(global_contamination),
        },
        "stepB_precision": {
            "evaluatedRuleCount": len(red_ga_results),
            "gaRedUnlockedCount": unlocked_count,
            "lockedYellowCeilingCount": locked_yellow_count,
            "rules": [asdict(r) for r in red_ga_results],
        },
        "stepC_blind_recall_fpr": {
            "totalWebsites": total_step_c_sites,
            "minRequiredWebsites": MIN_STEP_C_WEBSITES,
            "sampleSizePassed": total_step_c_sites >= MIN_STEP_C_WEBSITES,
            "blindLabeled": blind_labeled,
            "flags": step_c_flags,
            "microTotals": {
                "tp": sum_tp,
                "fp": sum_fp,
                "fn": sum_fn,
                "tn": sum_tn,
                "recall": micro_recall,
                "fpr": micro_fpr,
                "precision": micro_prec,
            },
            "rules": [asdict(r) for r in rf_results],
        },
        "stepC_inter_rater_kappa": {
            "totalStepCWebsites": kappa_total_sites,
            "doubleLabeledWebsites": double_labeled_sites,
            "doubleLabelRatio": double_label_ratio,
            "minDoubleLabelRatio": MIN_DOUBLE_LABEL_RATIO,
            "doubleLabelRatioPassed": (
                double_label_ratio is not None and double_label_ratio >= MIN_DOUBLE_LABEL_RATIO
            ),
            "excludedFromAutoCount": excluded_auto_count,
            "rules": [asdict(r) for r in kappa_results],
        },
        "summary": {
            "pilotContaminated": global_contamination.contaminated,
            "allRedRulesUnlocked": (
                len(red_ga_results) > 0
                and locked_yellow_count == 0
                and not global_contamination.contaminated
            ),
            "gaRedUnlockedRules": [r.ruleId for r in red_ga_results if r.gaRedUnlocked],
            "lockedYellowRules": [r.ruleId for r in red_ga_results if not r.gaRedUnlocked],
            "excludedFromAutoRules": [r.ruleId for r in kappa_results if r.excludedFromAuto],
        },
    }


def format_human_report(report: Mapping[str, Any]) -> str:
    """Dinh dang bao cao thong ke kiem dinh de doc tren terminal."""
    lines: List[str] = []
    meta = report.get("metadata", {})
    lines.append("=== BAO CAO THONG KE KIEM DINH THUC DIA PHA 2 (BUOC A/B/C) ===")
    lines.append(
        f"Rulepack: {meta.get('packId')} v{meta.get('rulepackVersion')} | "
        f"Build SHA-256: {meta.get('buildSha256')}"
    )

    contam = report["pilotGovernance"]["contamination"]
    contam_status = "NHIEM DU LIEU (FAIL)" if contam["contaminated"] else "SACH (PASS)"
    lines.append(
        f"[Buoc A vs B] Chong nhiem du lieu Pilot: {contam_status} "
        f"(Pilot={contam['pilotDomainCount']}, Validation={contam['validationDomainCount']}, "
        f"Overlap={len(contam['overlappingDomains'])})"
    )
    for w in report["pilotGovernance"]["warnings"]:
        lines.append(f"  CANH BAO: {w}")

    sb = report["stepB_precision"]
    lines.append(
        f"[Buoc B] Mo khoa nhan Do GA: {sb['gaRedUnlockedCount']}/{sb['evaluatedRuleCount']} dat | "
        f"Khoa tran Vang: {sb['lockedYellowCeilingCount']}"
    )
    for r in sb["rules"]:
        pt = "null" if r["pointPrecision"] is None else f"{r['pointPrecision']:.4f}"
        lines.append(
            f"  - {r['ruleId']}: {r['k']}/{r['n']} (point={pt}, CP95_L={r['clopperPearsonLower95']:.5f}, "
            f"verifiedBy={r['verifiedByStatus']}, maxDisplay={r['maxDisplayLevel']}, "
            f"flags={r['flags']})"
        )

    sc_rf = report["stepC_blind_recall_fpr"]
    mt = sc_rf["microTotals"]
    r_txt = "null" if mt["recall"] is None else f"{mt['recall']:.4f}"
    f_txt = "null" if mt["fpr"] is None else f"{mt['fpr']:.4f}"
    lines.append(
        f"[Buoc C - Recall/FPR] Tong website mu: {sc_rf['totalWebsites']} "
        f"(toi thieu {sc_rf['minRequiredWebsites']}, flags={sc_rf['flags']}) | "
        f"Micro Recall={r_txt}, Micro FPR={f_txt}"
    )

    sc_k = report["stepC_inter_rater_kappa"]
    ratio_txt = "null" if sc_k["doubleLabelRatio"] is None else f"{sc_k['doubleLabelRatio']:.2%}"
    lines.append(
        f"[Buoc C - Cohen's kappa] Gan nhan kep: {sc_k['doubleLabeledWebsites']}/{sc_k['totalStepCWebsites']} "
        f"({ratio_txt}, toi thieu 20%) | Loai khoi auto: {sc_k['excludedFromAutoCount']}"
    )
    for krule in sc_k["rules"]:
        k_txt = "null" if krule["kappa"] is None else f"{krule['kappa']:.4f}"
        lines.append(
            f"  - {krule['ruleId']}: N={krule['observationCount']}, kappa={k_txt}, "
            f"eligibleForAuto={krule['eligibleForAuto']}, flags={krule['flags']}"
        )
    return "\n".join(lines)


def run_self_test(as_json: bool = False) -> int:
    """Tu kiem thu toan bo ham toan hoc va quy tac nghiep vu voi bo case bien bat buoc."""
    checks: List[Dict[str, Any]] = []

    def record(name: str, passed: bool, detail: str) -> None:
        checks.append({"case": name, "passed": bool(passed), "detail": detail})

    valid_vb = {
        "status": "verified",
        "reviewer": "Chuyen gia Phap ly SHTT",
        "reviewedDate": "2026-12-10",
        "requiredBeforeGA": True,
    }
    pending_vb = {
        "status": "pending-legal-review",
        "reviewer": None,
        "reviewedDate": None,
        "requiredBeforeGA": True,
    }
    clean_contam = check_pilot_contamination(
        ["https://www.pilot-a.example.vn", "pilot-b.example.vn"],
        ["https://val-01.example.vn", "val-02.example.vn"],
    )
    kappa_ok = evaluate_kappa_rule(
        "RULE-KAPPA-OK",
        {"confusion": {"agreePositive": 18, "raterAOnly": 2, "raterBOnly": 2, "agreeNegative": 18}},
        double_label_ratio=0.30,
    )

    # Case 1: 29/29 -> CP95_L ~= 0.90186 >= 0.90 -> RED unlocked
    cp_29_29 = clopper_pearson_lower_bound(29, 29)
    r_29_29 = evaluate_red_ga_rule(
        rule_id="WEB-01",
        k=29,
        n=29,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=clean_contam,
        kappa_result=kappa_ok,
    )
    record(
        "cp_29_29_pass_red",
        abs(cp_29_29 - (0.05 ** (1.0 / 29.0))) < 1e-12
        and cp_29_29 >= 0.90
        and r_29_29.gaRedUnlocked
        and r_29_29.maxDisplayLevel == "RED",
        f"CP95_L={cp_29_29:.6f}, maxDisplay={r_29_29.maxDisplayLevel}",
    )

    # Case 2: 46/47 -> CP95_L ~= 0.902999 >= 0.90 -> RED unlocked
    cp_46_47 = clopper_pearson_lower_bound(46, 47)
    tail_46_47 = binomial_upper_tail(46, 47, cp_46_47)
    r_46_47 = evaluate_red_ga_rule(
        rule_id="ECOM-01",
        k=46,
        n=47,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=clean_contam,
        kappa_result=kappa_ok,
    )
    record(
        "cp_46_47_pass_red",
        abs(tail_46_47 - 0.05) < 1e-12
        and abs(cp_46_47 - 0.9029990141) < 1e-6
        and cp_46_47 >= 0.90
        and r_46_47.gaRedUnlocked
        and r_46_47.maxDisplayLevel == "RED",
        f"CP95_L={cp_46_47:.6f}, tail={tail_46_47:.12f}, maxDisplay={r_46_47.maxDisplayLevel}",
    )

    # Case 3: 28/28 -> CP95_L ~= 0.898534 < 0.90 -> LOCK_YELLOW_CEILING
    cp_28_28 = clopper_pearson_lower_bound(28, 28)
    r_28_28 = evaluate_red_ga_rule(
        rule_id="WEB-03",
        k=28,
        n=28,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=clean_contam,
        kappa_result=kappa_ok,
    )
    record(
        "cp_28_28_fail_lock_yellow",
        abs(cp_28_28 - (0.05 ** (1.0 / 28.0))) < 1e-12
        and cp_28_28 < 0.90
        and (not r_28_28.gaRedUnlocked)
        and r_28_28.maxDisplayLevel == "YELLOW"
        and "LOCK_YELLOW_CEILING" in r_28_28.flags
        and "PRECISION_LOWER_BOUND_BELOW_90" in r_28_28.flags,
        f"CP95_L={cp_28_28:.6f}, flags={r_28_28.flags}",
    )

    # Case 4: 28/29 -> CP95_L ~= 0.846608 < 0.90 -> LOCK_YELLOW_CEILING
    cp_28_29 = clopper_pearson_lower_bound(28, 29)
    tail_28_29 = binomial_upper_tail(28, 29, cp_28_29)
    r_28_29 = evaluate_red_ga_rule(
        rule_id="ECOM-02",
        k=28,
        n=29,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=clean_contam,
        kappa_result=kappa_ok,
    )
    record(
        "cp_28_29_fail_lock_yellow",
        abs(tail_28_29 - 0.05) < 1e-12
        and abs(cp_28_29 - 0.8466079755) < 1e-6
        and cp_28_29 < 0.90
        and r_28_29.maxDisplayLevel == "YELLOW"
        and "LOCK_YELLOW_CEILING" in r_28_29.flags,
        f"CP95_L={cp_28_29:.6f}, flags={r_28_29.flags}",
    )

    # Case 5: 45/47 -> CP95_L ~= 0.872039 < 0.90 -> LOCK_YELLOW_CEILING
    cp_45_47 = clopper_pearson_lower_bound(45, 47)
    tail_45_47 = binomial_upper_tail(45, 47, cp_45_47)
    r_45_47 = evaluate_red_ga_rule(
        rule_id="PDPL-02",
        k=45,
        n=47,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=clean_contam,
        kappa_result=kappa_ok,
    )
    record(
        "cp_45_47_fail_lock_yellow",
        abs(tail_45_47 - 0.05) < 1e-12
        and abs(cp_45_47 - 0.8720394605) < 1e-6
        and cp_45_47 < 0.90
        and r_45_47.maxDisplayLevel == "YELLOW"
        and "LOCK_YELLOW_CEILING" in r_45_47.flags,
        f"CP95_L={cp_45_47:.6f}, flags={r_45_47.flags}",
    )

    # Case 6: 29/29 missing verifiedBy -> LOCK_YELLOW_CEILING
    r_no_vb = evaluate_red_ga_rule(
        rule_id="ADS-01",
        k=29,
        n=29,
        verified_by=pending_vb,
        verified_by_source="legal_rule_cards",
        pilot_contamination=clean_contam,
        kappa_result=kappa_ok,
    )
    record(
        "cp_29_29_missing_verifiedBy_lock_yellow",
        (not r_no_vb.gaRedUnlocked)
        and r_no_vb.maxDisplayLevel == "YELLOW"
        and "LOCK_YELLOW_CEILING" in r_no_vb.flags
        and "MISSING_LEGAL_VERIFIED_BY" in r_no_vb.flags,
        f"verifiedBy={r_no_vb.verifiedByStatus}, flags={r_no_vb.flags}",
    )

    # Case 7: Pilot / Validation domain overlap -> PILOT_DATA_CONTAMINATION + LOCK_YELLOW_CEILING
    dirty_contam = check_pilot_contamination(
        ["https://www.Shop-Mau.example.vn/gio-hang?utm=1", "pilot-b.example.vn"],
        ["http://shop-mau.example.vn:443/trang-chu", "val-09.example.vn"],
    )
    r_dirty = evaluate_red_ga_rule(
        rule_id="AI-01",
        k=30,
        n=30,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=dirty_contam,
        kappa_result=kappa_ok,
    )
    record(
        "pilot_validation_contamination_lock_yellow",
        dirty_contam.contaminated
        and dirty_contam.code == "PILOT_DATA_CONTAMINATION"
        and dirty_contam.overlappingDomains == ["shop-mau.example.vn"]
        and (not r_dirty.gaRedUnlocked)
        and r_dirty.maxDisplayLevel == "YELLOW"
        and "PILOT_DATA_CONTAMINATION" in r_dirty.flags
        and "LOCK_YELLOW_CEILING" in r_dirty.flags,
        f"overlap={dirty_contam.overlappingDomains}, flags={r_dirty.flags}",
    )

    # Case 8: Cohen's kappa = 0.55 (< 0.60) -> EXCLUDE_FROM_AUTO and blocks Red GA
    # Matrix [[15, 5], [4, 16]]: N=40, p_o=31/40=0.775, p_e=0.5*0.475+0.5*0.525=0.50 -> kappa=0.55 exact
    kappa_low = evaluate_kappa_rule(
        "ECOM-04",
        {"confusion": {"agreePositive": 15, "raterAOnly": 5, "raterBOnly": 4, "agreeNegative": 16}},
        double_label_ratio=0.25,
    )
    r_low_kappa = evaluate_red_ga_rule(
        rule_id="ECOM-04",
        k=30,
        n=30,
        verified_by=valid_vb,
        verified_by_source="test",
        pilot_contamination=clean_contam,
        kappa_result=kappa_low,
    )
    record(
        "kappa_0_55_exclude_from_auto",
        kappa_low.kappa is not None
        and abs(kappa_low.kappa - 0.55) < 1e-12
        and kappa_low.excludedFromAuto
        and "EXCLUDE_FROM_AUTO" in kappa_low.flags
        and (not r_low_kappa.gaRedUnlocked)
        and r_low_kappa.maxDisplayLevel == "YELLOW"
        and "EXCLUDED_BY_LOW_KAPPA" in r_low_kappa.flags,
        f"kappa={kappa_low.kappa:.6f}, kappa_flags={kappa_low.flags}, ga_flags={r_low_kappa.flags}",
    )

    # Case 9: Cohen's kappa >= 0.60 (0.80) with doubleLabelRatio >= 20% -> pass
    record(
        "kappa_0_80_pass_auto",
        kappa_ok.kappa is not None
        and abs(kappa_ok.kappa - 0.80) < 1e-12
        and kappa_ok.eligibleForAuto
        and (not kappa_ok.excludedFromAuto),
        f"kappa={kappa_ok.kappa:.6f}, eligibleForAuto={kappa_ok.eligibleForAuto}",
    )

    # Case 10: Boundary p_e == 1.0 & p_o == 1.0 -> kappa == 1.0; double-label ratio < 20% -> EXCLUDE_FROM_AUTO
    kappa_single = evaluate_kappa_rule(
        "WEB-06",
        {"pairs": [["COMPLIANT", "COMPLIANT"]] * 6},
        double_label_ratio=0.20,
    )
    kappa_low_ratio = evaluate_kappa_rule(
        "PDPL-03",
        {"confusion": {"agreePositive": 18, "raterAOnly": 2, "raterBOnly": 2, "agreeNegative": 18}},
        double_label_ratio=0.15,
    )
    record(
        "kappa_boundary_and_ratio_guard",
        kappa_single.kappa == 1.0
        and kappa_single.boundaryNote == "SINGLE_LABEL_PERFECT_AGREEMENT"
        and kappa_single.eligibleForAuto
        and kappa_low_ratio.excludedFromAuto
        and "INSUFFICIENT_DOUBLE_LABEL_RATIO" in kappa_low_ratio.flags,
        f"single_kappa={kappa_single.kappa} ({kappa_single.boundaryNote}), low_ratio_flags={kappa_low_ratio.flags}",
    )

    # Case 11: Recall & FPR on 30 simulated blind websites + zero-denominator safety
    # 30 sites: TP=12, FN=3, FP=2, TN=13 -> Recall=12/15=0.80, FPR=2/15=0.133333...
    recall_30, fpr_30, prec_30 = compute_recall_fpr(12, 2, 3, 13)
    recall_zero, fpr_zero, prec_zero = compute_recall_fpr(0, 0, 0, 30)
    record(
        "step_c_30_sites_recall_fpr_and_zero_div",
        recall_30 is not None
        and abs(recall_30 - 0.8) < 1e-12
        and fpr_30 is not None
        and abs(fpr_30 - (2.0 / 15.0)) < 1e-12
        and prec_30 is not None
        and abs(prec_30 - (12.0 / 14.0)) < 1e-12
        and recall_zero is None
        and fpr_zero == 0.0
        and prec_zero is None,
        f"30_sites=(Recall={recall_30:.4f}, FPR={fpr_30:.4f}), zero_pos=(Recall={recall_zero}, FPR={fpr_zero})",
    )

    # Case 12: Edge cases n=0 or k=0 -> 0.0
    cp_0_0 = clopper_pearson_lower_bound(0, 0)
    cp_0_30 = clopper_pearson_lower_bound(0, 30)
    record(
        "cp_zero_edge_cases",
        cp_0_0 == 0.0 and cp_0_30 == 0.0,
        f"CP(0/0)={cp_0_0}, CP(0/30)={cp_0_30}",
    )

    failed = [c for c in checks if not c["passed"]]
    summary = {
        "status": "PASS" if not failed else "FAIL",
        "totalCases": len(checks),
        "passedCases": len(checks) - len(failed),
        "failedCases": len(failed),
        "checks": checks,
    }

    if as_json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(
            f"[SELF-TEST] {summary['status']}: "
            f"{summary['passedCases']}/{summary['totalCases']} cases passed."
        )
        for c in checks:
            mark = "PASS" if c["passed"] else "FAIL"
            print(f"  [{mark}] {c['case']}: {c['detail']}")

    return 0 if not failed else 1


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def main(argv: Optional[Sequence[str]] = None) -> int:
    raw_args = list(sys.argv[1:] if argv is None else argv)
    subcommand_self_test = False
    if raw_args and raw_args[0] == "tu-kiem":
        subcommand_self_test = True
        raw_args = raw_args[1:]

    parser = argparse.ArgumentParser(
        description=(
            "Cong cu tinh thong ke kiem dinh thuc dia Pha 2 "
            "(Clopper-Pearson 95%, chong nhiem Pilot, Recall/FPR, Cohen's kappa)."
        )
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Chay bo tu kiem thu toan bo cong thuc va quy tac nghiep vu.",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Duong dan tep JSON du lieu kiem dinh Buoc B va Buoc C.",
    )
    parser.add_argument(
        "--cards",
        type=Path,
        default=None,
        help="Tuy chon: duong dan legal_rule_cards_v2.json de doi chieu chu ky verifiedBy.",
    )
    parser.add_argument(
        "--pilot",
        type=Path,
        default=None,
        help="Tuy chon: duong dan tep JSON danh sach Pilot Buoc A de kiem tra chong nhiem du lieu.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="In ket qua duoi dang JSON chuan.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Ghi bao cao JSON ra tep dich.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Tra ve ma loi khac 0 neu phat hien nhiem du lieu hoac co quy tac chua mo khoa Do GA.",
    )

    args = parser.parse_args(raw_args)

    if subcommand_self_test or args.self_test:
        return run_self_test(as_json=args.json)

    if args.input is None:
        parser.error("Can cung cap --input <tep.json> hoac --self-test / tu-kiem.")

    input_data = _load_json(args.input)
    cards_data = _load_json(args.cards) if args.cards is not None else None
    pilot_data = _load_json(args.pilot) if args.pilot is not None else None

    report = analyze_validation_dataset(
        input_data,
        cards_data=cards_data,
        pilot_data=pilot_data,
    )

    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_human_report(report))

    if args.strict:
        if report["summary"]["pilotContaminated"] or not report["summary"]["allRedRulesUnlocked"]:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
