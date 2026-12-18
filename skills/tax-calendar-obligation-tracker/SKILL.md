---
name: tax-calendar-obligation-tracker
description: >-
  Kích hoạt khi: Đầu năm tài chính 2026 cần thiết lập lịch tuân thủ thuế toàn diện cho doanh nghiệp mới thành lập hoặc đang hoạt động. Lập lịch kê khai, nộp thuế và báo cáo kế toán năm 2026 theo chu kỳ tháng/quý/năm, cập nhật bỏ lệ phí môn bài từ 01/01/2026 theo Nghị quyết 198/2025/QH15 và Luật Quản lý thuế 108/2025/QH15. Đầu ra: Bảng lịch nghĩa vụ thuế năm 2026 đầy đủ 12 tháng theo loại hình doanh nghiệp.
---

# Lập lịch nghĩa vụ thuế năm 2026 (bỏ lệ phí môn bài NQ 198/2025)

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Repository:** `vbc-official/tax-calendar-obligation-tracker`

## 1. Khi nào kích hoạt
- Đầu năm tài chính 2026 cần thiết lập lịch tuân thủ thuế toàn diện cho doanh nghiệp mới thành lập hoặc đang hoạt động.
- Doanh nghiệp chuyển đổi kỳ kê khai GTGT/TNCN từ tháng sang quý hoặc ngược lại dựa trên doanh thu năm trước liền kề.
- Cần rà soát lại danh mục sắc thuế phải nộp sau khi Nghị quyết 198/2025/QH15 chính thức bãi bỏ lệ phí môn bài từ 2026.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Nghị quyết 198/2025/QH15 về cơ chế, chính sách đặc biệt phát triển kinh tế tư nhân (chấm dứt thu, nộp lệ phí môn bài từ 01/01/2026).
- Luật Quản lý thuế 108/2025/QH15 và các nghị định hướng dẫn về thời hạn nộp hồ sơ khai thuế tháng, quý, quyết toán năm.
- Nghị định 126/2020/NĐ-CP và quy định phân loại kỳ khai thuế theo ngưỡng doanh thu 50 tỷ đồng.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình & quy mô DN** | Doanh nghiệp siêu nhỏ, nhỏ, vừa hay lớn; năm thành lập và ngành nghề kinh doanh chính. |
| **Doanh thu năm 2025** | Tổng doanh thu bán hàng và cung cấp dịch vụ năm 2025 để xác định kỳ khai GTGT/TNCN tháng hay quý. |
| **Năm tài chính áp dụng** | Năm dương lịch (01/01 - 31/12) hoặc năm tài chính lệch (ví dụ 01/04 - 31/03). |
| **Danh sách sắc thuế phát sinh** | GTGT, TNDN, TNCN, Thuế nhà thầu (NTNN), Thuế BVMT, Tài nguyên, TTĐB (nếu có). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định kỳ kê khai áp dụng cho năm 2026
  - Kiểm tra tổng doanh thu năm 2025: nếu <= 50 tỷ đồng hoặc DN mới thành lập thì đủ điều kiện khai GTGT theo quý; nếu > 50 tỷ đồng phải khai theo tháng.
  - Đối chiếu số thuế TNCN khấu trừ hàng tháng để xác định kỳ khai TNCN đồng bộ theo quý hoặc theo tháng.

### Bước 2: Loại bỏ nghĩa vụ lệ phí môn bài từ 01/01/2026
  - Gỡ bỏ hạn nộp Tờ khai và tiền lệ phí môn bài ngày 30/01 hàng năm khỏi lịch tuân thủ 2026 theo NQ 198/2025/QH15.
  - Kiểm tra tồn đọng lệ phí môn bài các năm 2025 trở về trước (nếu có chậm nộp hoặc chưa kê khai bổ sung) để xử lý dứt điểm.

### Bước 3: Lập ma trận hạn chót theo tháng, quý và năm
  - Gắn mốc ngày 20 tháng sau cho tờ khai tháng và ngày cuối cùng của tháng đầu quý sau cho tờ khai quý.
  - Gắn mốc tạm nộp TNDN 4 quý (ngày 30 của tháng đầu quý sau) và mốc quyết toán năm (ngày cuối tháng thứ 3 kể từ ngày kết thúc năm tài chính).

### Bước 4: Tích hợp ngày nghỉ lễ và quy tắc dời hạn
  - Đối chiếu lịch nghỉ Tết Nguyên đán 2026, Giỗ Tổ Hùng Vương, 30/04 - 01/05 và 02/09.
  - Áp dụng quy tắc: nếu hạn chót trùng ngày nghỉ lễ hoặc cuối tuần thì dời sang ngày làm việc liền kề tiếp theo.

### Bước 5: Thiết lập nhắc việc trước hạn và phân công trách nhiệm
  - Đặt mốc cảnh báo nội bộ T-7 ngày (chốt số liệu), T-3 ngày (rà soát tờ khai) và T-1 ngày (nộp và kiểm tra biên lai điện tử).
  - Gán người lập, người soát xét và người ký số nộp thuế trên hệ thống eTax.

## 5. Công thức & Quy tắc kiểm soát
- Hạn nộp hồ sơ khai thuế theo tháng: chậm nhất ngày thứ 20 của tháng tiếp theo.
- Hạn nộp hồ sơ khai thuế theo quý: chậm nhất ngày cuối cùng của tháng đầu quý tiếp theo.
- Tiền chậm nộp thuế = Số tiền thuế chậm nộp x 0,03%/ngày x Số ngày chậm nộp (tính từ ngày tiếp theo ngày hết hạn).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Vẫn lập tờ khai và trích nộp lệ phí môn bài năm 2026 theo thói quen cũ dù NQ 198/2025/QH15 đã bãi bỏ.
- [!] Quên nộp thông báo chuyển đổi kỳ kê khai hoặc nhầm lẫn giữa kỳ khai GTGT (quý) và TNCN (tháng) khi số thuế TNCN vượt ngưỡng.
- [!] Nộp tiền thuế sát giờ chót ngày cuối cùng dẫn đến giao dịch ngân hàng treo qua ngày hôm sau và bị tính tiền chậm nộp.

### Checklist đầu ra bắt buộc
- [ ] Bảng lịch nghĩa vụ thuế năm 2026 đầy đủ 12 tháng theo loại hình doanh nghiệp.
- [ ] Xác nhận kỳ kê khai GTGT và TNCN áp dụng ổn định cho năm 2026.
- [ ] Danh sách các mốc tạm nộp TNDN 80% và hạn quyết toán BCTC/TNDN/TNCN.
- [ ] Cơ chế cảnh báo T-7, T-3, T-1 ngày và phân công nhân sự ký số.
