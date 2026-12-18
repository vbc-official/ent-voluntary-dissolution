#!/usr/bin/env python3
"""Python runner and input validator for ent-voluntary-dissolution."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "015",
  "slug": "ent-voluntary-dissolution",
  "title": "Giải thể doanh nghiệp tự nguyện và khóa mã số thuế",
  "description": "Hướng dẫn quy trình giải thể doanh nghiệp tự nguyện theo 2 bước liên thông giữa Cơ quan Đăng ký kinh doanh và Cơ quan Thuế, bao gồm thanh lý tài sản, chốt nợ thuế, hủy hóa đơn và trả con dấu.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Tình trạng pháp lý & Đơn vị phụ thuộc",
      "detail": "Mã số doanh nghiệp, danh sách Chi nhánh/VPĐD/Địa điểm kinh doanh cần chấm dứt trước."
    },
    {
      "field": "Tình trạng thuế & Hóa đơn",
      "detail": "Báo cáo tài chính đến thời điểm giải thể, tình hình sử dụng hóa đơn, nợ thuế và lịch sử quyết toán thuế."
    },
    {
      "field": "Danh sách chủ nợ & Người lao động",
      "detail": "Bảng kê các khoản nợ lương, BHXH, nợ đối tác và phương án thanh toán dứt điểm 100% công nợ."
    },
    {
      "field": "Thông tin Con dấu & Tài khoản",
      "detail": "Thông tin con dấu (công an cấp hay tự khắc) và số tài khoản ngân hàng cần tất toán."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chấm dứt đơn vị phụ thuộc và thông qua Nghị quyết giải thể",
      "actions": [
        "Thực hiện thủ tục chấm dứt hoạt động toàn bộ Chi nhánh, Văn phòng đại diện và Địa điểm kinh doanh trước khi giải thể công ty mẹ.",
        "Tổ chức họp Chủ sở hữu / HĐTV / ĐHĐCĐ thông qua Nghị quyết/Quyết định giải thể và phương án thanh lý tài sản, thanh toán nợ."
      ]
    },
    {
      "stepTitle": "Thông báo giải thể lần 1 tại Phòng ĐKKD và công bố công khai",
      "actions": [
        "Trong 07 ngày làm việc kể từ ngày thông qua quyết định giải thể, gửi Thông báo giải thể kèm Nghị quyết/Quyết định và Biên bản họp đến Phòng ĐKKD.",
        "Niêm yết công khai quyết định giải thể tại trụ sở chính, chi nhánh và thông báo cho các chủ nợ, người lao động (nếu có nợ chưa thanh toán, gửi phương án giải quyết nợ trong 7 ngày làm việc)."
      ]
    },
    {
      "stepTitle": "Thanh lý tài sản, chốt BHXH và khóa mã số thuế tại Cơ quan Thuế",
      "actions": [
        "Thanh toán hết các khoản nợ theo thứ tự ưu tiên luật định (lương/BHXH -> nợ thuế -> các khoản nợ khác).",
        "Nộp hồ sơ chấm dứt hiệu lực mã số thuế (Mẫu 24/ĐK-TCT), nộp báo cáo tài chính, quyết toán thuế giải thể, hủy hóa đơn chưa sử dụng và nhận Thông báo đóng mã số thuế."
      ]
    },
    {
      "stepTitle": "Trả con dấu (nếu thuộc diện công an cấp) và tất toán tài khoản",
      "actions": [
        "Nếu con dấu do Cơ quan Công an cấp (trước 01/07/2015), nộp trả con dấu và lấy Giấy chứng nhận đã thu hồi con dấu.",
        "Tất toán các tài khoản ngân hàng của doanh nghiệp (sau khi đã hoàn tất nộp thuế)."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ giải thể lần 2 để xóa tên doanh nghiệp",
      "actions": [
        "Trong 05 ngày làm việc kể từ ngày thanh toán hết các khoản nợ và có xác nhận đóng mã số thuế, nộp hồ sơ đăng ký giải thể (Báo cáo thanh lý tài sản, danh sách chủ nợ và số nợ đã thanh toán).",
        "Nhận Thông báo giải thể / xóa tên doanh nghiệp khỏi Cơ sở dữ liệu quốc gia về đăng ký doanh nghiệp."
      ]
    }
  ],
  "rules": [
    "Điều kiện tiên quyết để giải thể: Doanh nghiệp chỉ được giải thể khi bảo đảm thanh toán hết các khoản nợ, nghĩa vụ tài sản khác và không trong quá trình giải quyết tranh chấp tại Tòa án hoặc Trọng tài.",
    "Thứ tự ưu tiên thanh toán nợ (Điều 54/208 LDN): (1) Nợ lương, trợ cấp thôi việc, BHXH, BHYT, BHTN và quyền lợi khác của người lao động; (2) Nợ thuế; (3) Các khoản nợ khác.",
    "Quy tắc thời hạn tự động: Sau 180 ngày kể từ ngày nhận quyết định giải thể mà Phòng ĐKKD không nhận được hồ sơ giải thể hoặc phản đối của bên liên quan (và cơ quan thuế đã xác nhận hoàn thành nghĩa vụ thuế), cơ quan ĐKKD cập nhật tình trạng giải thể theo quy định."
  ],
  "pitfalls": [
    "Nộp hồ sơ giải thể công ty mẹ khi chưa làm thủ tục chấm dứt Chi nhánh/Địa điểm kinh doanh khiến hồ sơ bị treo.",
    "Chưa nộp báo cáo tình hình sử dụng hóa đơn và hủy hóa đơn điện tử trước khi xin khóa mã số thuế.",
    "Quên nộp báo cáo tài chính kỳ cuối (từ đầu năm đến ngày giải thể) và tờ khai quyết toán thuế TNDN/TNCN giải thể trong vòng 45 ngày kể từ ngày có quyết định giải thể."
  ],
  "checklist": [
    "Nghị quyết/Quyết định giải thể và Biên bản họp thông qua phương án thanh lý.",
    "Hồ sơ thông báo giải thể (Bước 1) và Hồ sơ đăng ký giải thể (Bước 2) nộp Phòng ĐKKD.",
    "Bộ hồ sơ khóa mã số thuế, quyết toán thuế giải thể và hủy hóa đơn nộp Cơ quan Thuế.",
    "Báo cáo thanh lý tài sản và Danh sách xác nhận đã thanh toán hết công nợ, lao động."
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
