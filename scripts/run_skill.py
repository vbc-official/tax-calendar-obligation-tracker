#!/usr/bin/env python3
"""Python runner and input validator for tax-calendar-obligation-tracker."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "026",
  "slug": "tax-calendar-obligation-tracker",
  "title": "Lập lịch nghĩa vụ thuế năm 2026 (bỏ lệ phí môn bài NQ 198/2025)",
  "description": "Lập lịch kê khai, nộp thuế và báo cáo kế toán năm 2026 theo chu kỳ tháng/quý/năm, cập nhật bỏ lệ phí môn bài từ 01/01/2026 theo Nghị quyết 198/2025/QH15 và Luật Quản lý thuế 108/2025/QH15.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại hình & quy mô DN",
      "detail": "Doanh nghiệp siêu nhỏ, nhỏ, vừa hay lớn; năm thành lập và ngành nghề kinh doanh chính."
    },
    {
      "field": "Doanh thu năm 2025",
      "detail": "Tổng doanh thu bán hàng và cung cấp dịch vụ năm 2025 để xác định kỳ khai GTGT/TNCN tháng hay quý."
    },
    {
      "field": "Năm tài chính áp dụng",
      "detail": "Năm dương lịch (01/01 - 31/12) hoặc năm tài chính lệch (ví dụ 01/04 - 31/03)."
    },
    {
      "field": "Danh sách sắc thuế phát sinh",
      "detail": "GTGT, TNDN, TNCN, Thuế nhà thầu (NTNN), Thuế BVMT, Tài nguyên, TTĐB (nếu có)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định kỳ kê khai áp dụng cho năm 2026",
      "actions": [
        "Kiểm tra tổng doanh thu năm 2025: nếu <= 50 tỷ đồng hoặc DN mới thành lập thì đủ điều kiện khai GTGT theo quý; nếu > 50 tỷ đồng phải khai theo tháng.",
        "Đối chiếu số thuế TNCN khấu trừ hàng tháng để xác định kỳ khai TNCN đồng bộ theo quý hoặc theo tháng."
      ]
    },
    {
      "stepTitle": "Loại bỏ nghĩa vụ lệ phí môn bài từ 01/01/2026",
      "actions": [
        "Gỡ bỏ hạn nộp Tờ khai và tiền lệ phí môn bài ngày 30/01 hàng năm khỏi lịch tuân thủ 2026 theo NQ 198/2025/QH15.",
        "Kiểm tra tồn đọng lệ phí môn bài các năm 2025 trở về trước (nếu có chậm nộp hoặc chưa kê khai bổ sung) để xử lý dứt điểm."
      ]
    },
    {
      "stepTitle": "Lập ma trận hạn chót theo tháng, quý và năm",
      "actions": [
        "Gắn mốc ngày 20 tháng sau cho tờ khai tháng và ngày cuối cùng của tháng đầu quý sau cho tờ khai quý.",
        "Gắn mốc tạm nộp TNDN 4 quý (ngày 30 của tháng đầu quý sau) và mốc quyết toán năm (ngày cuối tháng thứ 3 kể từ ngày kết thúc năm tài chính)."
      ]
    },
    {
      "stepTitle": "Tích hợp ngày nghỉ lễ và quy tắc dời hạn",
      "actions": [
        "Đối chiếu lịch nghỉ Tết Nguyên đán 2026, Giỗ Tổ Hùng Vương, 30/04 - 01/05 và 02/09.",
        "Áp dụng quy tắc: nếu hạn chót trùng ngày nghỉ lễ hoặc cuối tuần thì dời sang ngày làm việc liền kề tiếp theo."
      ]
    },
    {
      "stepTitle": "Thiết lập nhắc việc trước hạn và phân công trách nhiệm",
      "actions": [
        "Đặt mốc cảnh báo nội bộ T-7 ngày (chốt số liệu), T-3 ngày (rà soát tờ khai) và T-1 ngày (nộp và kiểm tra biên lai điện tử).",
        "Gán người lập, người soát xét và người ký số nộp thuế trên hệ thống eTax."
      ]
    }
  ],
  "rules": [
    "Hạn nộp hồ sơ khai thuế theo tháng: chậm nhất ngày thứ 20 của tháng tiếp theo.",
    "Hạn nộp hồ sơ khai thuế theo quý: chậm nhất ngày cuối cùng của tháng đầu quý tiếp theo.",
    "Tiền chậm nộp thuế = Số tiền thuế chậm nộp x 0,03%/ngày x Số ngày chậm nộp (tính từ ngày tiếp theo ngày hết hạn)."
  ],
  "pitfalls": [
    "Vẫn lập tờ khai và trích nộp lệ phí môn bài năm 2026 theo thói quen cũ dù NQ 198/2025/QH15 đã bãi bỏ.",
    "Quên nộp thông báo chuyển đổi kỳ kê khai hoặc nhầm lẫn giữa kỳ khai GTGT (quý) và TNCN (tháng) khi số thuế TNCN vượt ngưỡng.",
    "Nộp tiền thuế sát giờ chót ngày cuối cùng dẫn đến giao dịch ngân hàng treo qua ngày hôm sau và bị tính tiền chậm nộp."
  ],
  "checklist": [
    "Bảng lịch nghĩa vụ thuế năm 2026 đầy đủ 12 tháng theo loại hình doanh nghiệp.",
    "Xác nhận kỳ kê khai GTGT và TNCN áp dụng ổn định cho năm 2026.",
    "Danh sách các mốc tạm nộp TNDN 80% và hạn quyết toán BCTC/TNDN/TNCN.",
    "Cơ chế cảnh báo T-7, T-3, T-1 ngày và phân công nhân sự ký số."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
