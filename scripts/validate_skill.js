#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
