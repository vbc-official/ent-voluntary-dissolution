# Giải thể doanh nghiệp tự nguyện và khóa mã số thuế

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-voluntary-dissolution` | **Giấy phép:** MIT

Hướng dẫn quy trình giải thể doanh nghiệp tự nguyện theo 2 bước liên thông giữa Cơ quan Đăng ký kinh doanh và Cơ quan Thuế, bao gồm thanh lý tài sản, chốt nợ thuế, hủy hóa đơn và trả con dấu.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Giải thể doanh nghiệp tự nguyện và khóa mã số thuế** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp không còn nhu cầu hoạt động và các thành viên/cổ đông thống nhất giải thể tự nguyện.
- Doanh nghiệp cần thực hiện quy trình khóa mã số thuế, quyết toán thuế giải thể và thanh lý toàn bộ công nợ trước khi xóa tên khỏi hệ thống quốc gia.
- Cần kiểm tra trình tự xử lý đơn vị phụ thuộc (Chi nhánh, VPĐD, Địa điểm kinh doanh) trước khi giải thể công ty mẹ.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-voluntary-dissolution` để thực hiện: Giải thể doanh nghiệp tự nguyện và khóa mã số thuế."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Giải thể doanh nghiệp tự nguyện và khóa mã số thuế."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Giải thể doanh nghiệp tự nguyện và khóa mã số thuế."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 (Điều 207, 208, 210 về Giải thể doanh nghiệp).
- Luật Quản lý thuế số 38/2019/QH14 và Thông tư 86/2024/TT-BTC (hoặc thông tư đăng ký thuế hiện hành) về chấm dứt hiệu lực mã số thuế.
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành.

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


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tình trạng pháp lý & Đơn vị phụ thuộc** | Mã số doanh nghiệp, danh sách Chi nhánh/VPĐD/Địa điểm kinh doanh cần chấm dứt trước. |
| **Tình trạng thuế & Hóa đơn** | Báo cáo tài chính đến thời điểm giải thể, tình hình sử dụng hóa đơn, nợ thuế và lịch sử quyết toán thuế. |
| **Danh sách chủ nợ & Người lao động** | Bảng kê các khoản nợ lương, BHXH, nợ đối tác và phương án thanh toán dứt điểm 100% công nợ. |
| **Thông tin Con dấu & Tài khoản** | Thông tin con dấu (công an cấp hay tự khắc) và số tài khoản ngân hàng cần tất toán. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Tình trạng pháp lý & Đơn vị phụ thuộc": "<Mã số doanh nghiệp, danh sách Chi nhánh/VPĐD/Địa>",
  "Tình trạng thuế & Hóa đơn": "<Báo cáo tài chính đến thời điểm giải thể, tình h>",
  "Danh sách chủ nợ & Người lao động": "<Bảng kê các khoản nợ lương, BHXH, nợ đối tác và >",
  "Thông tin Con dấu & Tài khoản": "<Thông tin con dấu (công an cấp hay tự khắc) và s>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chấm dứt đơn vị phụ thuộc và thông qua Nghị quyết giải thể
  - Thực hiện thủ tục chấm dứt hoạt động toàn bộ Chi nhánh, Văn phòng đại diện và Địa điểm kinh doanh trước khi giải thể công ty mẹ.
  - Tổ chức họp Chủ sở hữu / HĐTV / ĐHĐCĐ thông qua Nghị quyết/Quyết định giải thể và phương án thanh lý tài sản, thanh toán nợ.

### Bước 2: Thông báo giải thể lần 1 tại Phòng ĐKKD và công bố công khai
  - Trong 07 ngày làm việc kể từ ngày thông qua quyết định giải thể, gửi Thông báo giải thể kèm Nghị quyết/Quyết định và Biên bản họp đến Phòng ĐKKD.
  - Niêm yết công khai quyết định giải thể tại trụ sở chính, chi nhánh và thông báo cho các chủ nợ, người lao động (nếu có nợ chưa thanh toán, gửi phương án giải quyết nợ trong 7 ngày làm việc).

### Bước 3: Thanh lý tài sản, chốt BHXH và khóa mã số thuế tại Cơ quan Thuế
  - Thanh toán hết các khoản nợ theo thứ tự ưu tiên luật định (lương/BHXH -> nợ thuế -> các khoản nợ khác).
  - Nộp hồ sơ chấm dứt hiệu lực mã số thuế (Mẫu 24/ĐK-TCT), nộp báo cáo tài chính, quyết toán thuế giải thể, hủy hóa đơn chưa sử dụng và nhận Thông báo đóng mã số thuế.

### Bước 4: Trả con dấu (nếu thuộc diện công an cấp) và tất toán tài khoản
  - Nếu con dấu do Cơ quan Công an cấp (trước 01/07/2015), nộp trả con dấu và lấy Giấy chứng nhận đã thu hồi con dấu.
  - Tất toán các tài khoản ngân hàng của doanh nghiệp (sau khi đã hoàn tất nộp thuế).

### Bước 5: Nộp hồ sơ giải thể lần 2 để xóa tên doanh nghiệp
  - Trong 05 ngày làm việc kể từ ngày thanh toán hết các khoản nợ và có xác nhận đóng mã số thuế, nộp hồ sơ đăng ký giải thể (Báo cáo thanh lý tài sản, danh sách chủ nợ và số nợ đã thanh toán).
  - Nhận Thông báo giải thể / xóa tên doanh nghiệp khỏi Cơ sở dữ liệu quốc gia về đăng ký doanh nghiệp.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điều kiện tiên quyết để giải thể: Doanh nghiệp chỉ được giải thể khi bảo đảm thanh toán hết các khoản nợ, nghĩa vụ tài sản khác và không trong quá trình giải quyết tranh chấp tại Tòa án hoặc Trọng tài.
- Thứ tự ưu tiên thanh toán nợ (Điều 54/208 LDN): (1) Nợ lương, trợ cấp thôi việc, BHXH, BHYT, BHTN và quyền lợi khác của người lao động; (2) Nợ thuế; (3) Các khoản nợ khác.
- Quy tắc thời hạn tự động: Sau 180 ngày kể từ ngày nhận quyết định giải thể mà Phòng ĐKKD không nhận được hồ sơ giải thể hoặc phản đối của bên liên quan (và cơ quan thuế đã xác nhận hoàn thành nghĩa vụ thuế), cơ quan ĐKKD cập nhật tình trạng giải thể theo quy định.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nộp hồ sơ giải thể công ty mẹ khi chưa làm thủ tục chấm dứt Chi nhánh/Địa điểm kinh doanh khiến hồ sơ bị treo.
- [!] Chưa nộp báo cáo tình hình sử dụng hóa đơn và hủy hóa đơn điện tử trước khi xin khóa mã số thuế.
- [!] Quên nộp báo cáo tài chính kỳ cuối (từ đầu năm đến ngày giải thể) và tờ khai quyết toán thuế TNDN/TNCN giải thể trong vòng 45 ngày kể từ ngày có quyết định giải thể.

### Checklist đầu ra bắt buộc
- [ ] Nghị quyết/Quyết định giải thể và Biên bản họp thông qua phương án thanh lý.
- [ ] Hồ sơ thông báo giải thể (Bước 1) và Hồ sơ đăng ký giải thể (Bước 2) nộp Phòng ĐKKD.
- [ ] Bộ hồ sơ khóa mã số thuế, quyết toán thuế giải thể và hủy hóa đơn nộp Cơ quan Thuế.
- [ ] Báo cáo thanh lý tài sản và Danh sách xác nhận đã thanh toán hết công nợ, lao động.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-voluntary-dissolution.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-voluntary-dissolution` (Windows) hoặc `~/.gemini/config/plugins/ent-voluntary-dissolution` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-voluntary-dissolution/` vào `.agents/skills/ent-voluntary-dissolution` hoặc `.claude/skills/ent-voluntary-dissolution`.

### Cấu trúc tệp trong Repository
```text
ent-voluntary-dissolution/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-voluntary-dissolution/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
