# BÁO CÁO RÀ SOÁT & TỔNG HỢP LỖI CÒN TỒN TẠI (TV4 + ADMIN + TIỀN BẠC / CHÍNH SÁCH / DOANH THU)

**Ngày rà soát:** 2026-12-06  
**Phạm vi kiểm toán:** Toàn bộ luồng nghiệp vụ, Use Case, Backend Services/Controllers, Background Job, Database/Concurrency, Frontend Views và JS Event Listeners của **Thành viên 4** (Module 5, 6, 7, 8, 16) cùng toàn bộ phần **Admin, Chính sách Hủy, Chính sách Hoa hồng, Ví & Thống kê Doanh thu** giao thoa với TV4.  
**Mục đích:** Tài liệu tổng hợp lỗi thực tế (chưa sửa code) để hai bên đọc, đối chiếu và hội ý chốt kế hoạch sửa lỗi.

---

## 0. TRẠNG THÁI NHÁNH `origin/integration-review-20261205`

- **Có cập nhật mới so với bản vừa pull (`2537345`):** Phát hiện **PR #17** (`f07110e` / commit `8d67e1c fix: logic payment` — TV5), gồm **7 file**:
  - **5 file sạch (không xung đột):**
    1. `DONET_Academy.Infrastructure/Services/RevenueReportService.cs` (trừ tổng lệnh rút `ChoDuyet` ra khỏi `SoDuCoTheRut`)
    2. `DONET_Academy.Web/Areas/Student/Controllers/WalletController.cs` (thêm action `TopupQr` sinh ảnh QR)
    3. `DONET_Academy.Web/Areas/Teacher/Controllers/WalletController.cs` (truyền `ViewBag.PendingPayoutTotal`)
    4. `DONET_Academy.Web/DONET_Academy.Web.csproj` (thêm package `QRCoder 1.6.0`)
    5. `tests/TV5.Finance/Program.cs` (thêm test pending/rejected/approved payout balance)
  - **2 file GIAO NHAU với bản UI đã chuẩn hóa trên máy:**
    6. `DONET_Academy.Web/Areas/Student/Views/Wallet/Index.cshtml` (thêm nút chọn nhanh mệnh giá & hiển thị ảnh QR nạp tiền)
    7. `DONET_Academy.Web/Areas/Teacher/Views/Wallet/Index.cshtml` (trừ `PendingPayoutTotal` khi hiển thị số dư khả dụng để rút)
- **Trạng thái xử lý:** Do có 2 file giao nhau và đang ở bước rà soát lập kế hoạch (`/plan`), tôi **chưa pull/ghi đè** PR #17 vào `DONET_Academy_Project`. Có thể gộp 3-chiều PR #17 ngay ở bước đầu sau khi bạn duyệt plan.

---

## 1. ĐỐI CHIẾU TRỰC TIẾP 5 VẤN ĐỀ TRONG BẢNG KIỂM CỦA BẠN (TV4)

| # | Hạng mục bảng kiểm | Hiện trạng xác minh trong code | Vị trí file & dòng | Ghi chú / Nguyên nhân gốc |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Quản trị · Lịch rảnh và đặt lịch** | **THIẾU HOÀN TOÀN** | `TutoringScheduleController.cs:13-23`, `TutoringBookingsController.cs:16-18`, `TutoringService.cs:694-699`, `Admin/Controllers/*` | Không có API & màn hình Admin xem danh sách `LichRanhGiaoVien` và `DatLich` của toàn bộ giáo viên. Hàm `GetMyBookingsAsync` trả về `[]` khi `role == Admin`. |
| **2** | **Quản trị · Phiên học 1–1** | **THIẾU DANH SÁCH + CHẶN XEM CA HỦY** | `TutoringSessionsController.cs:16-25`, `TutoringService.cs:712,718-719,756-763`, `Views/Classroom/AdminRoom.cshtml` | `GetMySessionsAsync` trả `[]` cho Admin; `AdminRoom.cshtml` đã tạo sẵn nhưng **mồ côi** (không có trang danh sách hay link nào dẫn vào). Hơn nữa `GetSessionByIdAsync` trả `400` khi `DatLich == DaHuy` kể cả với Admin → Admin không xem được giờ vào/ra thực tế của ca bị hủy/vắng mặt để xử lý khiếu nại! |
| **3** | **Quản trị · Đánh giá buổi học** | **THIẾU HOÀN TOÀN** | `TutoringReviewsController.cs:8-23`, `ITutoringService.cs:32-35`, `Tv4Contracts.cs:164-171` | Chỉ có `GET api/tutoring/reviews/teacher/{teacherId}` theo từng GV; thiếu API & màn hình Admin tra cứu đánh giá theo từng buổi học (`MaDatLich`), theo HS/GV/số sao. `ReviewDto` thiếu `MaHoSoGiaoVien`, `TenGiaoVien`, `ThoiGianBatDau`. |
| **4** | **Quản trị · Chính sách hủy buổi (Hoàn một phần)** | **BỊ KHÓA CỨNG 0% / 100%** | `CancellationService.cs:96-99`, `Admin/Controllers/ModerationController.cs:64-69`, `Admin/Views/Moderation/Index.cshtml:142-145`, `WalletService.cs:431-550` | Cả Backend lẫn Web chặn cứng `TiLeHoanTien` chỉ được là `0.0` hoặc `1.0` do comment cũ. Thực tế `WalletService.HoanTienHuyLichAsync` **đã hỗ trợ hoàn 1 phần** (`0 < soTienHoan < escrow.SoTien`), nhưng đang còn 2 lỗi cần vá khi mở: (i) `WalletService.cs:478` hardcode mô tả `"do giáo viên vi phạm"`, (ii) `CancellationService.cs:372-383` viết thông báo sai khi hoàn 1 phần hoặc khi hoàn 0% nhưng hủy đúng hạn. |
| **5** | **Hủy buổi · Thông báo và màn hình duyệt vẫn hiện mốc 48 giờ** | **CÒN HARDCODE Ở CẢ BACKEND LẪN WEB** | `CancellationService.cs:255,261,287-293,374,381`, `Admin/Views/Moderation/Index.cshtml:3,11,26,105`, `Admin/Views/Settings/Index.cshtml:75,79,81`, `Home/About.cshtml:20` | Khi Admin đổi `SoGioTruocBuoiHoc` (VD 48h → 24h), thông báo gửi Admin/HS/GV, tiêu đề & tab trang Kiểm duyệt, card ở `Admin/Settings` và `Home/About` vẫn hiển thị cố định `"48 giờ"` / `"48h"`. `ReviewCancellationAsync` còn quên `.Include(d => d!.ChinhSachHuy)`. |

---

## 2. CÁC LỖI MỨC NGHIÊM TRỌNG (CRITICAL) — TIỀN BẠC, CHÍNH SÁCH & PHÒNG HỌC

### CRIT-1. Chính sách Hoa hồng (`ChinhSachHoaHong`) thêm mới cho HÔM NAY bị VÔ HIỆU HOÀN TOÀN + không đóng chính sách cũ + mất trọn ngày kết thúc
- **Vị trí:** `Tv5FinanceController.cs:104-118`, `ReferenceDataSeeder.cs:62`, `WalletService.cs:497-500, 598-601`, `RevenueReportService.cs:69-72`, `Admin/Views/Finance/Commission.cshtml:29`
- **Nguyên nhân:**
  1. `AddCommission` chỉ `Add(policy)` mới mà **không** tắt/đóng `HieuLucDen` của chính sách cũ đang `HieuLuc = true`, không kiểm tra chồng chéo khoảng ngày và không có endpoint bật/tắt/ngừng chính sách cũ.
  2. **Lỗi lệch giờ VN/UTC cùng ngày:** Chính sách seed tạo với `NgayApDung = DateTime.UtcNow` (VD `06/12 06:30 UTC`). Khi Admin chọn áp dụng từ **hôm nay `06/12`** (`<input type="date">`), `Tv5FinanceController.cs:112` tính `r.Start.AddHours(-7)` = `05/12 17:00 UTC` — **nhỏ hơn** `NgayApDung` của chính sách cũ! Mọi nơi đều query `.OrderByDescending(c => c.NgayApDung).FirstOrDefaultAsync()` (và thiếu tie-breaker `.ThenByDescending(c => c.MaChinhSachHoaHong)`) → **chính sách mới tạo bị bỏ qua 100%**, hệ thống vẫn trừ theo chính sách cũ!
  3. **Mất trọn ngày `End`:** `HieuLucDen` lưu `r.End.Value.AddHours(-7)` (`00:00 VN` của ngày `End`) trong khi query lọc `HieuLucDen > DateTime.UtcNow` → chính sách hết hiệu lực ngay từ đầu sáng ngày cuối thay vì cuối ngày `23:59:59 VN`.

### CRIT-2. `Teacher/Dashboard` đọc `ChinhSachHoaHong` SAI HOÀN TOÀN → Mâu thuẫn tỷ lệ hoa hồng giữa 2 trang của cùng 1 giáo viên
- **Vị trí:** `DONET_Academy.Backend/Controllers/DashboardApiController.cs:168-173, 228`
- **Nguyên nhân:** Dòng 168 đã lấy `revenue.TiLeSanHienTai` (đúng mốc `NgayApDung` & `HieuLucDen`), nhưng dòng 169-173 lại query lại `.Where(c => c.HieuLuc).OrderByDescending(c => c.MaChinhSachHoaHong)` — **bỏ qua cả ngày bắt đầu lẫn ngày kết thúc**!
- **Tác động:** Chính sách tương lai chưa áp dụng hoặc chính sách đã hết hạn vẫn hiện lên `Teacher/Dashboard`. Nếu kết hợp CRIT-1, `Teacher/Dashboard` hiện `85% GV / 15% Sàn` trong khi `Teacher/Wallet` và `WalletService` vẫn hiện và tính tiền theo `80% GV / 20% Sàn`!

### CRIT-3. `TongChiTraGiaoVien` trên `Admin/Dashboard` & `RevenueReportService` tính SAI BẢN CHẤT (lấy tiền Rút ngân hàng thay vì Thu nhập chia cho GV)
- **Vị trí:** `RevenueReportService.cs:148, 158` và `Admin/Views/Dashboard/Index.cshtml:90-93`
- **Nguyên nhân:** `RevenueReportService` cộng `ledgersInMonth.Where(g => g.LoaiGiaoDich == LoaiGiaoDichVi.RutTien)` (tiền GV rút về ngân hàng), trong khi `Admin/Dashboard` gắn nhãn là **`Chi trả giáo viên (80%)`** đặt cạnh `Tổng doanh thu` và `Phí nền tảng DONET`.
- **Tác động:**
  - Nếu có buổi dạy 200.000đ hoàn thành nhưng GV chưa rút tiền → `Tổng doanh thu = 200.000đ`, `Phí nền tảng = 40.000đ`, **`Chi trả giáo viên (80%) = 0đ`**.
  - Nếu GV rút 5.000.000đ từ số dư cũ → `Tổng doanh thu = 0đ`, **`Chi trả giáo viên (80%) = 5.000.000đ`**. Phương trình kế toán sai hoàn toàn.

### CRIT-4. Lỗ hổng "đốt tiền" trong `WalletService.HoanTienHuyLichAsync` khi `soTienHoan == 0` + Hardcode lý do hoàn 1 phần
- **Vị trí:** `WalletService.cs:357-429` và `WalletService.cs:478`
- **Nguyên nhân:**
  1. Ở nhánh `if (soTienHoan == escrow.SoTien || soTienHoan == 0)`: nếu `soTienHoan == 0`, code set `escrow.DaGiaiPhong = true` và trừ `studentWallet.SoDuDongBang -= escrow.SoTien` nhưng **không cộng cho GV và không tạo `PhanChiaDoanhThu`** → tiền biến mất khỏi sổ cái! (Hiện `CancellationService` tránh nhờ rẽ sang `QuyetToanBuoiHocAsync`, nhưng hàm `HoanTienHuyLichAsync` vẫn có lỗi tiềm ẩn rất nguy hiểm).
  2. Dòng 478 hardcode `"Hoàn một phần ({soTienHoan:N0}đ) do giáo viên vi phạm..."` → khi mở chính sách hủy hoàn 50%/70%, bút toán hoàn tiền cho HS hủy đúng hạn sẽ bị ghi oan là "giáo viên vi phạm".

### CRIT-5. Giáo viên dạy XONG ca học, quên bấm "Kết thúc" rồi đóng tab hoặc đăng xuất → Bị PHẠT OAN vi phạm rời phòng 30 phút (mất 60%–100% học phí)!
- **Vị trí:** `TutoringService.cs:1061-1133` (`HandleUserLoggedOutAsync`), `1270-1285` (Pass 0), `1314-1338` (Pass 1A), `1400-1418` (Pass 2), `1424-1455` (`TryPromoteExpiredUnloadAsync`)
- **Nguyên nhân:**
  - `HandleUserLoggedOutAsync` quét `ThoiGianKetThuc >= now.AddHours(-2)` (quét cả các buổi **đã kết thúc giờ học**!) rồi gắn `TeacherAbsent = true, TeacherLeaveUtc = now`.
  - Pass 0 (`TryPromoteExpiredUnloadAsync`) và Pass 1A không kiểm tra `now < slot.ThoiGianKetThuc`.
  - Pass 2 kiểm tra `teacherPresent = HasTeacherJoined && !TeacherAbsent` → GV dạy đủ 100% buổi rồi đóng tab/đăng xuất sau giờ học bị phạt mất 60% (Pass 1A) hoặc mất trắng 100% (Pass 2)!

### CRIT-6. Buổi học đang có Yêu cầu hủy `ChoDuyet` vẫn cho vào học bình thường nhưng chặn Hoàn thành → HS học xong cả buổi rồi vẫn được duyệt hoàn 100% tiền!
- **Vị trí:** `CancellationService.cs:299-302` (`ReviewCancellationAsync`), `TutoringService.cs:768-922` (`JoinSessionAsync`), `1161` (`CompleteSessionAsync`), `1297, 1384` (`AutoCompleteOverdueSessionsAsync`)
- **Nguyên nhân:**
  - `JoinSessionAsync` không chặn khi đang có `YeuCauHuyBuoi.TrangThai == ChoDuyet`.
  - Ngược lại, `CompleteSessionAsync` và `AutoCompleteOverdueSessionsAsync` đều chặn/bỏ qua khi có `YeuCauHuyBuoi == ChoDuyet`.
  - `ReviewCancellationAsync` không kiểm tra `DatLich.TrangThai == DangDienRa`, không kiểm tra `GioVaoGiaoVien`/`GioVaoHocSinh` và không kiểm tra `ThoiGianBatDau <= now`.
- **Tác động:** HS gửi hủy trước giờ nhưng Admin chưa duyệt → đến giờ cả 2 vào học bình thường → GV không bấm hoàn thành được → Admin duyệt hủy sau buổi học → HS học xong vẫn nhận lại 100% tiền! Ngoài ra nếu Admin quên duyệt yêu cầu hủy thì tiền tạm giữ bị treo vĩnh viễn.

---

## 3. CÁC LỖI MỨC CAO (HIGH) — ĐỒNG BỘ CHÍNH SÁCH, NGHIỆP VỤ TV4, CONCURRENCY & JS LISTENERS

### HIGH-1. Hardcode `80% / 20%` hoa hồng & `48 giờ` hủy buổi ở nhiều màn hình và thông báo
- **Hardcode Hoa hồng `80% / 20%`:**
  - `Admin/Views/Dashboard/Index.cshtml:48, 49, 91` (`80 / 20`, `80% Giáo viên • 20% Nền tảng`, `Chi trả giáo viên (80%)`).
  - `Admin/Views/Settings/Index.cshtml:90` (`80% Giáo viên / 20% Nền tảng`).
  - `Views/Classroom/TeacherRoom.cshtml:231, 259` (`nhận 80% học phí vào ví`).
  - `Teacher/Views/Dashboard/Index.cshtml:4`, `Teacher/Views/Wallet/Index.cshtml:11`, `WalletService.cs:638`: làm tròn số nguyên, nếu đặt tỷ lệ lẻ (VD `12.5%` / `87.5%`) sẽ hiển thị sai.
- **Hardcode Hủy buổi `48 giờ` / `48h` & Thiếu lịch sử phiên bản `ChinhSachHuy`:**
  - `CancellationService.cs:255, 261, 374, 381` (thông báo Admin/HS/GV; đồng thời khi GV hủy sát giờ `dungHan = true` lại ghi `"Đúng hạn >= 48h"`).
  - `Admin/Views/Settings/Index.cshtml:75, 79, 81` (`SettingsController` không load `ChinhSachHuy` & `ChinhSachHoaHong`).
  - `Admin/Views/Moderation/Index.cshtml:3, 11, 26, 105`.
  - `Views/Home/About.cshtml:20`.
  - Không có API/bảng xem lịch sử các phiên bản `ChinhSachHuy` đã ban hành; `CancellationDto` thiếu thông tin chính sách gắn với đơn đặt lịch.

### HIGH-2. Lệch & mâu thuẫn thống kê doanh thu (`RevenueReportService`, `Admin/Dashboard`, `Admin/Finance/Revenue`, `Teacher/Wallet`)
- **`SoBuoiDayThang` đếm sai (`RevenueReportService.cs:74-75`):** Đếm toàn bộ `PhanChiaDoanhThu`, nên buổi **HS hủy muộn (không dạy)** và buổi **GV vi phạm rời phòng 30p (hoàn 60%)** vẫn bị tính là *"Số buổi dạy hoàn thành"* trên `Teacher/Dashboard` & `Teacher/Wallet`.
- **Fallback bảng seed gây tụt doanh thu (`RevenueReportService.cs:77-83, 129-164`):** `GetTeacherRevenueSummaryAsync` fallback sang `BaoCaoDoanhThuGiaoVien` chỉ khi `liveMonthIncome == 0` (có 1 buổi live mới lập tức rơi từ 18.5 triệu xuống còn 144k), trong khi `GetAdminRevenueSummaryAsync` không fallback `BaoCaoDoanhThuAdmin` → số liệu 2 bên lệch nhau ở tháng seed.
- **`Admin/Finance/Revenue.cshtml` thiếu đối chiếu:** Không hiện 6 KPI tổng tháng, thiếu cột `TongDoanhThuQuyetToan`, thiếu dòng tổng cộng cuối bảng. Nhãn trên `Admin/Dashboard:79` ghi `"Tổng doanh thu khóa học & buổi dạy 1-1"` nhưng số thực tế có cộng cả gói **Premium**.

### HIGH-3. Lỗi logic nghiệp vụ trong Phòng học 1-1 & Đánh giá (`TutoringService.cs`)
- **Mốc +15 phút đầu giờ không kiểm tra `TeacherLeaveUtc` (`TutoringService.cs:1495-1496`):** GV vào sớm lúc `-10p` rồi bấm rời phòng ngay lúc `-9p` (chỉ có `GV_ROI`, chưa có `GV_ABSENT`). Nếu HS không vào trước `+15p`, hệ thống vẫn coi `teacherPresent == true` và chia tiền cho GV dù GV đã bỏ phòng từ trước giờ học!
- **Học sinh vắng mặt 100% (TH2) vẫn được đánh giá 1 sao phá uy tín GV (`TutoringService.cs:1872-1875`):** `CreateReviewAsync` chỉ kiểm tra `booking.TrangThai == HoanThanh && GioVaoGiaoVien != null`, **thiếu kiểm tra `GioVaoHocSinh != null`**.
- **Sai mốc thời gian khi promote đóng web >10 phút (`TutoringService.cs:1440, 1450`):** `TryPromoteExpiredUnloadAsync` gán `LeaveUtc = now` thay vì `UnloadUtc` → tổng thời gian chờ thực tế kéo dài thành 25p/40p và làm lệch mốc 50% phạt GV (GV đóng tab lúc 45% thời lượng bị tính thành 55%, chỉ hoàn 60% thay vì 100%).

### HIGH-4. Lỗi Concurrency, Race Condition & Deadlock tiềm ẩn
- **Rò rỉ Semaphore gây Deadlock vĩnh viễn (`WalletService.cs:443-445, 585-586`):** `firstGate.WaitAsync(ct)` nằm ngoài `try/finally` trong khi `secondGate.WaitAsync(ct)` ở ngay sau → nếu request bị hủy giữa chừng, `firstGate` không bao giờ được `Release()`.
- **Race condition `AutoRefundTeacherLeaveViolationAsync` vs Rejoin (`TutoringService.cs:1701-1718`):** Không tái kiểm tra `ParseTeacherLeaveTime(session.GhiChuBuoiHoc)` sau khi tải lại `session` từ DB → GV vừa Rejoin đúng lúc Pass 1A chạy vẫn bị hủy ca & phạt tiền.
- **HTTP `GET /api/tutoring/sessions/{id}` gây side-effect ghi DB + ví (`TutoringService.cs:742-754`):** Polling 4 giây từ cả HS lẫn GV cùng Background Job 15 giây tạo cuộc đua 3 chiều vào mốc +15 phút / +10 phút (dễ gây `DbUpdateException` trên Unique Index `YeuCauHuyBuoi.MaDatLich`).
- **Lost Update trên cột `PhienHoc1V1.GhiChuBuoiHoc` (`TutoringEntities.cs:84-103`):** Nhồi chung tag `[SYS:...]` của cả HS và GV vào 1 cột text mà không có `RowVersion` / khóa đồng thời → 2 bên thao tác cùng lúc có thể ghi đè mất tag rời phòng của nhau.
- **`BookSlotAsync` ở chế độ InMemory (`TutoringService.cs:543-678`):** Thiếu rollback khi tạo `PhienHoc1V1` lỗi, thiếu lock theo `MaLichRanh` nên 2 HS đặt song song trên InMemory có thể cùng thành công.

### HIGH-5. Khóa tài khoản GV qua báo cáo vi phạm (`CommunityService.cs`) KHÔNG hủy lịch & KHÔNG hoàn tiền cho HS
- **Vị trí:** `CommunityService.cs:530-558` vs `AdminIdentityController.cs:23-102`; `Admin/Views/Moderation/Index.cshtml:217`; `Admin/Controllers/ModerationController.cs:85`
- **Nguyên nhân:** Khi Admin xử lý báo cáo `LoaiDoiTuong == "NguoiDung"`, code có khóa tài khoản (`TrangThai = false`, đổi `SecurityStamp`) nhưng **quên hoàn toàn** bước hủy `LichRanhGiaoVien` và hoàn 100% tiền các buổi học 1-1 đã đặt (như `AdminIdentityController` làm). Đồng thời nút trên UI vẫn ghi là **`"Ẩn nội dung"`** (gây hiểu nhầm nghiêm trọng vì thực chất bấm vào là khóa vĩnh viễn tài khoản!).

### HIGH-6. Bug phân quyền Đa vai trò (Multi-Role) trong 3 Controller TV4
- **Vị trí:** `TutoringBookingsController.cs:14`, `TutoringSessionsController.cs:14`, `TutoringCancellationsController.cs:14`
- **Nguyên nhân:** Dùng `User.FindFirstValue(ClaimTypes.Role)` chỉ lấy claim Role đầu tiên → tài khoản có nhiều vai trò (VD `HocSinh` + `Admin` do TV1 mới hỗ trợ gán đa vai trò) sẽ bị nhận sai quyền Admin/Teacher.

### HIGH-7. Các lỗi JavaScript & Event Listener quan trọng ở Frontend Phòng học, Lịch dạy & Cộng đồng
1. **TDZ `ReferenceError` làm crash 3 script đếm ngược & mở khóa 96% (`StudentRoom.cshtml:330-341`, `TeacherRoom.cshtml:349-360, 375-383`):** Gọi `tick()` / `checkUnlock()` trước dòng `const timer = setInterval(...)`, trong khi hàm gọi `clearInterval(timer)`. Ngoài ra khi chạm `00:00` ở màn hình Vàng không chủ động gọi `syncStatus()` / reload.
2. **`initScheduleSlotTimeSync` (`tv4-tutoring.js:539-560`):** Gắn `syncEndTime` vào `blur` & `keyup` → chỉ cần click vào ô `thoiGianBatDau` rồi click ra ngoài (không sửa gì) cũng âm thầm ghi đè `thoiGianKetThuc` thành `+90 phút`, phá hỏng giờ kết thúc của các ca 60p/120p ở cả `#editSlotModal` lẫn `#addSlotModal`.
3. **`partnerLiveStatusBanner` (`tv4-tutoring.js:300, 338-393`):** Không có timer 1 giây riêng nên đồng hồ đối phương nhảy 4 giây/lần theo vòng poll, và thiếu bộ đếm lúc SSR.
4. **Xung đột form `Logout` & rò rỉ `UNLOAD` trong `initActiveClassroomLeaveGuard`:**
   - `_Layout.cshtml:260-264` thiếu `data-bypass-leave-guard="true"` trên form `/Account/Logout` → bấm Đăng xuất khi đang trong phòng học gửi **2 thông báo trùng** (`LeaveBeacon` + `HandleUserLoggedOutAsync`) và dễ đụng độ ghi đè `GhiChuBuoiHoc`.
   - `KeepAlive` (`tv4-tutoring.js:187-194`) chỉ chạy 1 lần khi `navigation.type === 'reload'`. Nếu quay lại bằng thanh URL, Back/Forward, click anchor cùng URL, hoặc khôi phục từ BFCache (`pageshow`), `[SYS:*_UNLOAD]` không bị xóa → 6s sau hiện mất kết nối, 10p sau bị đánh vắng mặt oan ngay khi đang ngồi trong phòng!
   - `ClassroomController.cs:45-94` + `StudentRoom`/`TeacherRoom`: nếu API `/join` trả lỗi `400` (VD quá hạn +2h), trang vẫn render `isActiveInRoom = true`, vẫn mở Jitsi iframe và gắn LeaveGuard!
5. **Nuốt lỗi `401` khi hết phiên đăng nhập (`Program.cs:42-46`, `api-helper.js:35-50`, `tv4-community.js:27-29`, `tv4-tutoring.js:398-405`):** Cookie auth redirect `302` sang trang Login HTML (status `200`) cho cả request AJAX → bấm Vote im lặng hoàn toàn, `syncStatus()` nuốt `SyntaxError` lặng lẽ, SSE `EventSource` lặp lỗi MIME liên tục.
6. **`TeacherRoom.cshtml:12, 228-282` & `Teacher/Classrooms/Index.cshtml:72`:** Không kiểm tra `!Model.GiaoVienDaRoiPhong` khi mở khóa nút Hoàn thành 96% (GV đang ở màn hình Tạm rời phòng vẫn hiện nút Hoàn thành, bấm vào lỗi 400). Ngoài ra `tv4-tutoring.js:309-319` có thể gây vòng lặp reload mỗi 1 giây nếu đồng hồ client chạy nhanh hơn server vài giây quanh mốc `openJoinUtc`.

---

## 4. CÁC LỖI MỨC TRUNG BÌNH & NHẸ (MEDIUM & LOW)

### Nhóm Backend & Dữ liệu
- **MED-1 (`AutoCompleteOverdueSessionsAsync`, `TutoringService.cs:1263-1422`):** Dùng chung 1 `DbContext` trong vòng `foreach` nhiều phiên học (nếu 1 phiên lỗi không `ChangeTracker.Clear()` có thể ô nhiễm phiên sau).
- **MED-2 (`TutoringService.cs:1555, 1606, 1724, 1780`):** Các luồng tự động hủy/hoàn tiền gán `NguoiDuyet = actorUserId` (ID của GV/HS) thay vì `null` → sai lệch audit log duyệt hủy.
- **MED-3 (`TutoringService.cs:1167-1186`):** Admin gọi `CompleteSessionAsync` không bị chặn khi buổi học ở tương lai chưa diễn ra. `JoinSessionAsync` (`L881-921`) khi buổi đã hoàn thành vẫn trả `200 OK` với message điểm danh.
- **MED-4 (`TutoringService.cs:1907-1930`):** Trong `CreateReviewAsync`, nếu retry `HoSoGiaoVien.RowVersion` lần 2 vẫn fail sẽ bị bắt nhầm vào `DbUpdateException` và báo sai `"Bạn đã đánh giá buổi học này trước đó rồi."`.
- **MED-5 (`TutoringService.cs:249` & `DashboardApiController.cs:222`):** `HoSoGiaoVien.DanhGiaTB` mặc định `5.0` dù có `0` đánh giá, đẩy GV mới lên trên GV kỳ cựu 4.9 sao và hiển thị sai `5.0` trên Dashboard GV chưa có đánh giá.
- **MED-6 (`AuthController.cs:89-93`):** `HandleUserLoggedOutAsync` trong `Logout` chưa bọc `try/catch` → lỗi DB tutoring có thể làm kẹt đăng xuất.
- **MED-7 (`CancellationService.cs:152-155, 280-281, 91-118`):** Cho phép GV gửi hủy sau khi đã quá `ThoiGianKetThuc`, cho phép HS gửi hủy sau khi đã vào phòng sớm (`-15p`); `GetAllCancellationsAsync` bị N+1 query `NguoiDungs`; `UpdatePolicyAsync` thiếu transaction & thiếu validate biên trong service.
- **MED-8 (`TutoringService.cs:482-496`, `ApplicationDbContext.cs:154-155`):** `DeleteSlotAsync` chưa bắt `DbUpdateException` khi HS vừa đặt đồng thời (trả 500 thay vì 409); `DatLich` chưa bắt `DbUpdateConcurrencyException`.
- **MED-9 (`CommunityService.cs:70-96, 128-132, 215, 230, 402-403, 505-582`):** `UpdatePostAsync`/`SoftDeletePostAsync` không lọc `b.TrangThai`; `GetPostDetailAsync` đếm `LuotXem` bị Lost Update & tăng ảo khi F5; `GetPostsAsync` load toàn bộ `BinhLuans` & `Votes` vào RAM; báo cáo trùng chỉ thông báo cho người báo cáo đầu tiên; không cho báo cáo lại đối tượng từng bị `TuChoi`.
- **MED-10 (`WalletService.cs:44-66, 503-534`, `PremiumWalletService.cs:45`, `FinanceDetailsController.cs:51-71`):** `GetOrCreateWalletByUserIdAsync` load toàn bộ lịch sử giao dịch vào RAM khi quyết toán; `PremiumWalletService` ghi `SoTien` âm trái dấu với `WalletService` và chưa parse mô tả `PREMIUM:{guid}:{id}`; bút toán ví GV có thể ghi `SoTien = 0` khi `tiLeSan == 1.0`.

### Nhóm Frontend & UI/UX
- **MED-11 (Tab Bootstrap 5 hỏng màu):** `Student/Tutors/Index.cshtml:33,39` và `Admin/Moderation/Index.cshtml:24,30` gắn cứng `bg-warning`/`bg-white` làm đổi tab nhưng màu nút không đổi.
- **MED-12 (`initCancelModal`, `Tutors/Index.cshtml:189,241`, `tv4-tutoring.js:19-47`):** Làm tròn `47.96h -> 48.0h` báo sai điều kiện hoàn tiền; `hoursLeft` bị cũ nếu mở trang lâu; khi `policyRate == 0` vẫn hiện khung xanh `alert-success`.
- **MED-13 (Hiển thị & điều hướng):**
  - `Student/Tutors/Index.cshtml:218-221`: vẫn hiện link *"Mở phòng học 1-1 trực tiếp"* cho lịch đã hủy (`DaHuy`).
  - `Teacher/Wallet/Index.cshtml:9`: đã có `ViewBag.Splits` nhưng không render lịch sử phân chia doanh thu từng buổi cho GV.
  - `Admin/Views/Finance/Commission.cshtml:62-82`: không đánh dấu rõ dòng chính sách nào đang thực sự áp dụng hiện tại & chưa có nút tắt/ngừng.
  - `Admin/Views/Dashboard/Index.cshtml:66` & `Admin/Views/Settings/Index.cshtml:84-93`: thiếu link sang `/Admin/Finance/Commission` và `/Admin/Finance/Revenue`; `_AdminLayout.cshtml:70-110` có 11 mục top-level quá chật (nên gom nhóm dropdown Tài chính & Gia sư 1-1).
  - Các modal dùng chung (`tv4-tutoring.js`, `tv4-community.js`) không reset `<textarea>` khi mở cho bản ghi khác.
  - `tv4-community.js:26-28`: race condition khi bấm nhanh `+1` và `-1`.
  - `tv4-tutoring.js:426-429`: `sessionHeaderStatusBadge` chỉ đổi chữ không đổi màu class badge.
  - `_Layout.cshtml:346-350`: SSE `onmessage` chưa gọi `refreshDonetWallet()` nên số dư ví navbar không tự cập nhật ngay sau khi hoàn thành/hoàn tiền buổi học.
  - `ClassroomController.cs:212`: thông báo GV hủy thiếu cụm `"chờ Admin duyệt"`.
- **LOW-1 (Dead code & hoàn thiện nhỏ):**
  - Dead code: `Views/Classroom/Room.cshtml` (14 dòng), `Student/TutorsController.JoinSession`, `Teacher/ClassroomsController.Join`.
  - Thiếu `data-donet-submit-once` trên các form POST của `Admin/Moderation/Index.cshtml`, `Community/Details.cshtml`, `Community/Index.cshtml`, `Tutors/Index.cshtml` (`ToggleFollow`); `Admin/Moderation` chưa có bộ lọc `TuChoi` và chưa giữ filter sau khi POST.
  - `AdminRoom.cshtml`: chưa có polling realtime và chưa hiện trạng thái `TamMatKetNoi`.
  - `Teacher/Schedule/Index.cshtml:4-6`: `defaultStart` tính lúc SSR (+30p), mở trang >20p bị lỗi validate khi mở modal.
  - `SessionDto` chưa có cờ `DaCoYeuCauHuy` nên `TeacherRoom`/`Teacher/Classrooms` vẫn hiện nút Hủy/Hoàn thành khi đang có yêu cầu hủy `ChoDuyet`.
  - `Admin/Finance/Revenue.cshtml` & `Teacher/Wallet/Index.cshtml`: ô lọc Tháng/Năm bỏ trống lúc mới vào thay vì điền tháng/năm hiện tại.
  - `Admin/Payouts/Index.cshtml:69-74`: vẫn hiện nút duyệt mô phỏng khi `DemoEnabled == false`.

---

## 5. GỢI Ý NHÓM HỘI Ý ĐỂ LÊN PLAN FIX (CẦN BẠN CHỐT PHẠM VI)

Để chúng ta sửa bài bản, không gây lỗi chéo sang module của các thành viên khác, tôi đề xuất chia thành **4 gói hội ý**:

1. **Gói A — Pull & Gộp PR #17 (TV5 `8d67e1c`) + Sửa lỗi Chính sách & Tiền bạc (CRIT-1, CRIT-2, CRIT-3, CRIT-4, HIGH-1, HIGH-2):**
   - Gộp 7 file của PR #17 (`QRCoder` + trừ `PendingPayoutTotal`).
   - Sửa đồng bộ `ChinhSachHoaHong` (đóng chính sách cũ khi tạo mới, sửa mốc ngày VN/UTC cho cùng ngày & hết ngày `End`, thêm nút tắt chính sách, sửa `DashboardApiController` dùng `revenue.TiLeSanHienTai`, xóa mọi hardcode `80%/20%`).
   - Mở tỷ lệ hoàn tiền một phần `0%..100%` cho `ChinhSachHuy` (sửa `CancellationService`, `ModerationController`, `Moderation/Index.cshtml`, vá `WalletService.HoanTienHuyLichAsync` nhánh `0` & mô tả hoàn 1 phần), xóa toàn bộ hardcode `48h`/`48 giờ`, bổ sung bảng lịch sử phiên bản `ChinhSachHuy`.
   - Sửa thống kê doanh thu: tách rõ **Thu nhập GV quyết toán** (`TienGiaoVienNhan`) vs **Đã rút về ngân hàng** (`RutTien`), sửa `SoBuoiDayThang` chỉ đếm buổi thực sự hoàn thành, bổ sung KPI & bảng tổng hợp trên `Admin/Finance/Revenue` và lịch sử `Splits` trên `Teacher/Wallet`.
   - *(Lưu ý: Các file TV5 như `Tv5FinanceController`, `WalletService`, `RevenueReportService`, `Admin/Finance/*` là vùng giao thoa TV5 — cần bạn xác nhận có muốn mình sửa trực tiếp luôn các lỗi CRIT-1..4 ở TV5 hay chỉ báo nhóm TV5).*

2. **Gói B — Hoàn thiện 3 màn hình Quản trị Admin TV4 còn thiếu trong bảng kiểm (Mục 1, 2, 3 trong ảnh + HIGH-5, HIGH-6):**
   - Bổ sung API + UI Admin cho:
     1. **Lịch rảnh & Đặt lịch 1-1** toàn hệ thống (lọc theo GV, HS, môn học, trạng thái, ngày).
     2. **Giám sát Phiên học 1-1** (tìm theo mã đặt lịch, theo dõi `GioVaoHocSinh`, `GioVaoGiaoVien`, `BatDauThucTe`, `KetThucThucTe`, link thẳng vào `AdminRoom.cshtml` và cho phép Admin xem cả ca đã hủy/vắng mặt!).
     3. **Tra cứu Đánh giá buổi học** theo từng buổi / GV / HS / số sao.
   - Gom gọn `_AdminLayout.cshtml` thành dropdown gọn gàng (`Gia sư 1-1` & `Tài chính`).
   - Sửa phân quyền đa vai trò (`CurrentRole`) ở 3 controller TV4.
   - Sửa `CommunityService.ResolveReportAsync` (khi khóa GV qua báo cáo vi phạm thì tự hủy lịch rảnh & hoàn tiền buổi đã đặt + đổi chữ nút trên UI sang `"Khóa tài khoản"`).

3. **Gói C — Vá toàn bộ lỗi Nghiêm trọng & Cao trong Logic Phòng học 1-1 & Hủy buổi (CRIT-5, CRIT-6, HIGH-3, HIGH-4):**
   - Chặn phạt oan GV sau giờ kết thúc (`now >= slot.ThoiGianKetThuc` không ghi `ABSENT`/`ROI` khi đóng tab/đăng xuất).
   - Chặn vào phòng khi đang có `YeuCauHuyBuoi == ChoDuyet` (và chặn duyệt hủy hoàn 100% sau khi 2 bên đã học).
   - Bổ sung check `TeacherLeaveUtc` ở mốc +15 phút đầu giờ; chặn HS vắng 100% (TH2) đánh giá 1 sao; dùng `UnloadUtc` làm mốc rời phòng khi promote >10 phút; re-check `TeacherLeaveUtc` trong `AutoRefundTeacherLeaveViolationAsync`; tách side-effect ghi DB ra khỏi HTTP `GET` hoặc đồng bộ khóa chặt chống race condition + sửa rò rỉ Semaphore trong `WalletService`.

4. **Gói D — Vá lỗi JS Event Listeners, UX & Dead Code (HIGH-7, MED-11..13, LOW-1):**
   - Sửa TDZ `ReferenceError` ở 3 script đếm ngược/mở khóa; thêm timer 1s cho `partnerLiveStatusBanner`; bỏ `blur`/`keyup` ghi đè giờ kết thúc trong `initScheduleSlotTimeSync`; gắn `data-bypass-leave-guard` cho form `Logout`; thêm heartbeat `KeepAlive` + xử lý BFCache; trả `401` chuẩn cho AJAX thay vì redirect HTML `302`; sửa tab Bootstrap 5 đổi màu; sửa làm tròn `initCancelModal`; reset textarea các modal; khóa 2 nút vote khi đang gửi; dọn dead code `Room.cshtml` và gọi `refreshDonetWallet()` trên SSE.
