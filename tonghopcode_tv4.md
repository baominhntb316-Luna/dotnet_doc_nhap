# TỔNG HỢP MÃ NGUỒN CHI TIẾT — THÀNH VIÊN 4 (DONET ACADEMY)

> **Phạm vi:** Toàn bộ 41+ file mã nguồn thuộc Thành viên 4 (Gia sư 1-1, Lịch rảnh, Đặt lịch & Ký quỹ Escrow, Phòng học Live 1-1, Chính sách hủy động & Hoàn tiền, Đánh giá, Cộng đồng & Kiểm duyệt Admin) cùng các điểm đấu nối chéo với Thành viên 1, Thành viên 5 và lõi Hệ thống.
> **Cấu trúc tài liệu:** Mỗi file là một phần riêng biệt ghi rõ đường dẫn hệ thống, tầng kiến trúc và khu vực chức năng; từng hàm bên trong đều phân tích **Nhiệm vụ — Input & Nguồn cấp Input (hàm/file/tầng) — Logic xử lý chi tiết — Output & Nơi nhận Output (hàm/file/tầng)**.

---

## MỤC LỤC THEO TẦNG KIẾN TRÚC

1. **Phần 1 — Tầng Core (Entities, DTO Contracts, Service Interfaces), EF Core Configuration & Background Job (7 file)**
   - DONET_Academy.Core\Entities\TutoringEntities.cs
   - DONET_Academy.Core\Entities\GamificationCommunityEntities.cs
   - DONET_Academy.Core\Contracts\Tv4Contracts.cs
   - DONET_Academy.Core\Interfaces\ITutoringService.cs
   - DONET_Academy.Core\Interfaces\ICommunityService.cs
   - DONET_Academy.Infrastructure\Configurations\Tv4TutoringCommunityConfiguration.cs
   - DONET_Academy.Backend\BackgroundJobs\SessionAutoCompletionService.cs
2. **Phần 2 — Tầng Infrastructure: TutoringService (Phân tích sâu 52 hàm / 2.533 dòng)**
   - DONET_Academy.Infrastructure\Services\TutoringService.cs
3. **Phần 3 — Tầng Infrastructure (Cancellation, Community) & 7 Backend API Controllers (9 file)**
   - DONET_Academy.Infrastructure\Services\CancellationService.cs
   - DONET_Academy.Infrastructure\Services\CommunityService.cs
   - DONET_Academy.Backend\Controllers\Tv4\TutoringScheduleController.cs
   - DONET_Academy.Backend\Controllers\Tv4\TutoringBookingsController.cs
   - DONET_Academy.Backend\Controllers\Tv4\TutoringSessionsController.cs
   - DONET_Academy.Backend\Controllers\Tv4\TutoringCancellationsController.cs
   - DONET_Academy.Backend\Controllers\Tv4\TutoringReviewsController.cs
   - DONET_Academy.Backend\Controllers\Tv4\CommunityController.cs
   - DONET_Academy.Backend\Controllers\Tv4\ModerationController.cs
4. **Phần 4 — Tầng Web BFF Controllers & Format Helpers (8 file + BackendApiClient)**
   - DONET_Academy.Web\Services\DisplayFormatHelper.cs
   - DONET_Academy.Web\Controllers\ClassroomController.cs
   - DONET_Academy.Web\Areas\Teacher\Controllers\ScheduleController.cs
   - DONET_Academy.Web\Areas\Teacher\Controllers\ClassroomsController.cs
   - DONET_Academy.Web\Areas\Student\Controllers\TutorsController.cs
   - DONET_Academy.Web\Areas\Student\Controllers\CommunityController.cs
   - DONET_Academy.Web\Areas\Admin\Controllers\TutoringController.cs
   - DONET_Academy.Web\Areas\Admin\Controllers\ModerationController.cs
5. **Phần 5 — Tầng Web Razor Views (14 file .cshtml)**
   - Views\Classroom\{Room,StudentRoom,TeacherRoom,AdminRoom}.cshtml
   - Areas\Teacher\Views\{Schedule,Classrooms}\Index.cshtml
   - Areas\Student\Views\Tutors\{Index,Book}.cshtml
   - Areas\Student\Views\Community\{Index,Details}.cshtml
   - Areas\Admin\Views\Tutoring\{Slots,Sessions,Reviews}.cshtml
   - Areas\Admin\Views\Moderation\Index.cshtml
6. **Phần 6 — Tầng Frontend Static JS (	v4-tutoring.js, 	v4-community.js, site.js, pi-helper.js) & Phụ lục Điểm Đấu Nối Chéo TV1/TV5/Auth**

---
# PHẦN 1 — TÀI LIỆU MÃ NGUỒN TV4: CORE ENTITIES, CONTRACTS, INTERFACES, EF CORE CONFIGURATION & BACKGROUND JOB

> Tài liệu đối chiếu trực tiếp từ mã nguồn dự án `DONET_Academy_Project` (.NET 10, ASP.NET Core MVC + Backend API tách biệt, EF Core Code First). Toàn bộ tên lớp, record, interface, enum, thuộc tính, dòng số và caller/consumer đều được trích xuất và xác minh trực tiếp trong repository.

---

## File 1: `DONET_Academy.Core\Entities\TutoringEntities.cs`

- **Đường dẫn:** `DONET_Academy.Core\Entities\TutoringEntities.cs` (160 dòng)
- **Tầng:** Core (`DONET_Academy.Core`) — Domain Entities
- **Khu vực chức năng:** Gia sư 1-1 (Lịch rảnh giáo viên, Đặt lịch, Phiên học 1-1, Chính sách hủy, Yêu cầu hủy buổi, Hoàn tiền, Đánh giá — 7/11 thực thể do TV4 phụ trách).
- **Enum liên quan** (khai báo tại `DONET_Academy.Core\Enums\SystemEnums.cs`):
  - `TrangThaiLichRanh` (dòng 3–10): `Trong = 0`, `DaDat = 1`, `DangHoc = 2`, `HoanThanh = 3`, `DaHuy = 4`.
  - `TrangThaiDatLich` (dòng 12–19): `ChoXacNhan = 0`, `DaDat = 1`, `DangDienRa = 2`, `HoanThanh = 3`, `DaHuy = 4`.
  - `TrangThaiPhienHoc` (dòng 61–67): `ChuaDienRa = 0`, `DangDienRa = 1`, `DaHoanThanh = 2`, `VangMat = 3`.
  - `TrangThaiYeuCauHuy` (dòng 69–74): `ChoDuyet = 0`, `DaDuyet = 1`, `TuChoi = 2`.

### 1.1. Class `LichRanhGiaoVien` (dòng 9–32)
- **Ánh xạ bảng:** `[Table("LichRanhGiaoVien")]`
- **Thuộc tính & Ràng buộc:**
  - `MaLichRanh` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaHoSoGiaoVien` (`int`): Khóa ngoại trỏ tới `HoSoGiaoVien`.
  - `MaMonHoc` (`int`): Khóa ngoại trỏ tới `MonHoc`.
  - `ThoiGianBatDau` (`DateTime`): Thời điểm bắt đầu ca rảnh (UTC).
  - `ThoiGianKetThuc` (`DateTime`): Thời điểm kết thúc ca rảnh (UTC).
  - `GiaTien` (`decimal`, `[Column(TypeName = "decimal(18,0)")]`, mặc định `150000`): Giá tiền buổi học (VNĐ).
  - `TrangThai` (`TrangThaiLichRanh`, mặc định `TrangThaiLichRanh.Trong`): Trạng thái khe giờ.
  - `RowVersion` (`byte[]?`, `[Timestamp]`): Concurrency token chống đặt lịch/cập nhật trùng khe giờ.
- **Navigation Properties:**
  - `HoSoGiaoVien` (`HoSoGiaoVien?`): Quan hệ N-1 tới `DONET_Academy.Core\Entities\IdentityEntities.cs` (`HoSoGiaoVien.LichRanhGiaoViens`, dòng 153).
  - `MonHoc` (`MonHoc?`): Quan hệ N-1 tới `DONET_Academy.Core\Entities\AcademicEntities.cs` (`MonHoc.LichRanhGiaoViens`, dòng 43).
  - `DatLichs` (`ICollection<DatLich>`, khởi tạo `new List<DatLich>()`): Quan hệ 1-N (ràng buộc Unique trên `DatLich.MaLichRanh` ép thực tế tối đa 1 lượt đặt lịch).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `TutoringService.CreateSlotAsync` (`DONET_Academy.Infrastructure\Services\TutoringService.cs`), `DevDemoDataSeeder.Seed` (`DONET_Academy.Infrastructure\Data\DevDemoDataSeeder.cs`, dòng 130–160).
  - **Cấu hình & DB:** `LichRanhGiaoVienConfiguration` (`DONET_Academy.Infrastructure\Configurations\Tv4TutoringCommunityConfiguration.cs`, dòng 11–25), `ApplicationDbContext.LichRanhGiaoViens` (`DONET_Academy.Infrastructure\Data\ApplicationDbContext.cs`, dòng 35, 155), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 924, 1973, 1978, 2328), test FK `tests\TV1.ForeignKeys\Program.cs` (dòng 33).
  - **Tiêu thụ / Cập nhật:**
    - TV4: `TutoringService` (quản lý lịch, đặt lịch, đồng bộ trạng thái phiên học, thống kê admin), `CancellationService` (`DONET_Academy.Infrastructure\Services\CancellationService.cs`), `CommunityService` (khóa giáo viên & hủy slot khi xử lý báo cáo vi phạm tại dòng 586–687).
    - TV1: `AdminIdentityController.CleanupTeacherSlotsAndRefundBookingsAsync` (`DONET_Academy.Backend\Controllers\AdminIdentityController.cs`, dòng 35–93) hủy slot khi khóa/từ chối giáo viên; `DashboardApiController.GetStudentDashboard` & `GetTeacherDashboard` (`DONET_Academy.Backend\Controllers\DashboardApiController.cs`, dòng 116–201) lấy thông tin môn, giảng viên, giờ học và đếm `openSlotCount`.
    - TV5: `Tv5FinanceController` (`DONET_Academy.Backend\Controllers\Tv5FinanceController.cs`, dòng 25, 52, 61–62), `WalletService` (`DONET_Academy.Infrastructure\Services\WalletService.cs`, dòng 457, 609), `RevenueReportService.GetTeacherRevenueSummaryAsync` (`DONET_Academy.Infrastructure\Services\RevenueReportService.cs`, dòng 38–41).
    - Demo & View: `DONET_Academy.Backend\Demo\Student\DashboardController.cs` (dòng 38–40), `StudentFeatureControllers.cs` (dòng 168), `TeacherControllers.cs` (dòng 75), `DONET_Academy.Web\Areas\Student\Views\Wallet\Index.cshtml` (dòng 54).

### 1.2. Class `ChinhSachHuy` (dòng 34–52)
- **Ánh xạ bảng:** `[Table("ChinhSachHuy")]`
- **Thuộc tính & Ràng buộc:**
  - `MaChinhSachHuy` (`int`, `[Key]`): Khóa chính tự tăng.
  - `TenChinhSach` (`string`, `[Required, MaxLength(100)]`, mặc định `"Hủy trước 48 giờ hoàn 100%"`): Tên phiên bản chính sách.
  - `SoGioTruocBuoiHoc` (`int`, mặc định `48`): Số giờ tối thiểu phải báo trước để được tính đúng hạn.
  - `TiLeHoanTien` (`double`, mặc định `1.0`): Tỷ lệ hoàn tiền khi hủy đúng hạn (`1.0` = 100%).
  - `MoTa` (`string?`, `[MaxLength(250)]`): Mô tả chính sách.
  - `HieuLucTu` (`DateTime`, mặc định `DateTime.UtcNow`): Mốc thời gian bắt đầu hiệu lực.
  - `TrangThai` (`bool`, mặc định `true`): Cờ đánh dấu phiên bản đang hoạt động (`true`) hay đã lưu trữ (`false`).
- **Navigation Properties:**
  - `DatLichs` (`ICollection<DatLich>`, mặc định `new List<DatLich>()`): Tập các lượt đặt lịch đã snapshot gắn với phiên bản chính sách này.
- **Phương thức:**
  - `public bool DuDieuKienHoan(DateTime thoiGianBatDauBuoiHoc, DateTime thoiDiemYeuCau)` (dòng 48–49)
    - **(a) Nhiệm vụ:** Kiểm tra một yêu cầu hủy buổi học có thỏa điều kiện "đúng hạn" theo ngưỡng `SoGioTruocBuoiHoc` của chính sách hay không.
    - **(b) Input & Nguồn cấp Input:**
      - `thoiGianBatDauBuoiHoc` (`DateTime`): Lấy từ `LichRanhGiaoVien.ThoiGianBatDau` thông qua `DatLich.LichRanhGiaoVien`.
      - `thoiDiemYeuCau` (`DateTime`): Thời điểm UTC hiện tại hoặc `YeuCauHuyBuoi.ThoiGianHuy` do `CancellationService` (`DONET_Academy.Infrastructure\Services\CancellationService.cs`, dòng 220) truyền vào.
    - **(c) Logic xử lý chi tiết:** Tính hiệu thời gian `(thoiGianBatDauBuoiHoc - thoiDiemYeuCau).TotalHours` và so sánh `>= SoGioTruocBuoiHoc`. Không thay đổi trạng thái DB.
    - **(d) Output & Nơi nhận Output:** Trả về `bool` (`true` nếu báo trước đủ số giờ quy định, ngược lại `false`). Kết quả được `CancellationService.RequestCancellationAsync` sử dụng để gán `YeuCauHuyBuoi.DungHan` và tính `SoTienDuocHoan`.
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `ReferenceDataSeeder.Seed` (`DONET_Academy.Infrastructure\Data\ReferenceDataSeeder.cs`, dòng 60 — seed bản ghi mặc định 48h hoàn 100%), `CancellationService.UpdatePolicyAsync` (tạo phiên bản mới và tắt phiên bản cũ).
  - **Cấu hình & DB:** `ChinhSachHuyConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 27–33), `ApplicationDbContext.ChinhSachHuys` (`ApplicationDbContext.cs`, dòng 36), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 115, 1783, 2322).
  - **Tiêu thụ:** `TutoringService` (dòng 210, 758, 874, 969 — gắn policy hiệu lực vào `DatLich` khi đặt lịch & đọc `SoGioTruocBuoiHoc`/`TiLeHoanTien`), `CancellationService` (dòng 41, 50, 54, 104, 146, 179, 215, 220, 344, 361, 385, 410, 417), `Moderation\Index.cshtml` (dòng 199).

### 1.3. Class `DatLich` (dòng 54–81)
- **Ánh xạ bảng:** `[Table("DatLich")]`
- **Thuộc tính & Ràng buộc:**
  - `MaDatLich` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaHoSoHocSinh` (`int`): Khóa ngoại trỏ tới `HoSoHocSinh`.
  - `MaLichRanh` (`int`): Khóa ngoại trỏ tới `LichRanhGiaoVien` (có Unique Index).
  - `MaChinhSachHuy` (`int?`): Khóa ngoại nullable trỏ tới `ChinhSachHuy` (snapshot chính sách tại thời điểm đặt).
  - `ThoiGianDat` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm đặt lịch (UTC).
  - `GiaTien` (`decimal`, `[Column(TypeName = "decimal(18,0)")]`): Giá tiền snapshot của lượt đặt.
  - `TrangThai` (`TrangThaiDatLich`, mặc định `TrangThaiDatLich.DaDat`): Trạng thái đặt lịch.
  - `NguoiHuy` (`int?`): Khóa ngoại nullable trỏ tới `NguoiDung.MaNguoiDung` (cấu hình trong `DatLichConfiguration`).
  - `RowVersion` (`byte[]?`, `[Timestamp]`): Concurrency token.
- **Navigation Properties:**
  - `HoSoHocSinh` (`HoSoHocSinh?`): Quan hệ N-1 tới `HoSoHocSinh`.
  - `LichRanhGiaoVien` (`LichRanhGiaoVien?`): Quan hệ N-1 (Unique FK) tới `LichRanhGiaoVien`.
  - `ChinhSachHuy` (`ChinhSachHuy?`): Quan hệ N-1 tới `ChinhSachHuy`.
  - `PhienHoc1V1` (`PhienHoc1V1?`): Quan hệ 1-1 tới phiên học tương ứng.
  - `KhoanTamGiu` (`KhoanTamGiu?`): Quan hệ 1-1 tới `DONET_Academy.Core\Entities\FinancialEntities.cs` (`KhoanTamGiu.DatLich`, dòng 83).
  - `YeuCauHuyBuoi` (`YeuCauHuyBuoi?`): Quan hệ 1-1 tới yêu cầu hủy (nếu có).
  - `DanhGia` (`DanhGia?`): Quan hệ 1-1 tới đánh giá sau buổi học (nếu có).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `TutoringService.BookSlotAsync`, `DevDemoDataSeeder.Seed` (dòng 162–171).
  - **Cấu hình & DB:** `DatLichConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 35–59), `ApplicationDbContext` (`ApplicationDbContext.cs`, dòng 37, 123–141), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 1290–1325, 1848–1864, 2313).
  - **Tiêu thụ đa module:**
    - TV4: `TutoringService`, `CancellationService`, `CommunityService` (khóa giáo viên trong `ResolveReportAsync`).
    - TV1: `DashboardApiController` (`DONET_Academy.Backend\Controllers\DashboardApiController.cs`, dòng 116–205), `AdminIdentityController` (dòng 34–98).
    - TV5: `WalletService` (dòng 332, 375–457, 503–691 — kiểm tra & đối soát escrow `[DatLich:#...]`), `RevenueReportService` (dòng 43–79), `Tv5FinanceController` (dòng 24–62), `FinanceDetailsController` (`DONET_Academy.Backend\Controllers\FinanceDetailsController.cs`, dòng 55, 67–68).
    - Demo & View: `Demo\Student\DashboardController.cs` (dòng 37–44), `Demo\Student\StudentFeatureControllers.cs` (dòng 167), `Demo\Teacher\TeacherControllers.cs` (dòng 71–74), `Wallet\Index.cshtml` (dòng 54).

### 1.4. Class `PhienHoc1V1` (dòng 83–103)
- **Ánh xạ bảng:** `[Table("PhienHoc1V1")]`
- **Thuộc tính & Ràng buộc:**
  - `MaPhienHoc` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaDatLich` (`int`): Khóa ngoại 1-1 trỏ tới `DatLich` (Unique Index).
  - `MaPhong` (`string`, `[MaxLength(100)]`, mặc định `string.Empty`): Mã phòng học định danh (có Index).
  - `LinkPhongHoc` (`string`, `[MaxLength(500)]`, mặc định `"https://meet.donet.academy/room-101"`): Đường dẫn phòng học (trong seed và runtime thường gán `/Classroom/Room/{MaPhienHoc}`).
  - `GioVaoHocSinh` (`DateTime?`): Mốc thời gian học sinh vào phòng lần đầu.
  - `GioVaoGiaoVien` (`DateTime?`): Mốc thời gian giáo viên vào phòng lần đầu.
  - `ThoiGianVaoThucTe` (`DateTime?`): Mốc cả 2 bên cùng hiện diện / bắt đầu học thực tế.
  - `KetThucThucTe` (`DateTime?`): Thời điểm kết thúc phiên học thực tế.
  - `TrangThai` (`TrangThaiPhienHoc`, mặc định `TrangThaiPhienHoc.ChuaDienRa`): Trạng thái phiên học.
  - `DaHoanThanhNghiemThu` (`bool`, mặc định `false`): Cờ khóa chống nghiệm thu/quyết toán trùng lặp.
  - `GhiChuBuoiHoc` (`string?`, `[MaxLength(500)]`): Ghi chú buổi học và lưu marker trạng thái hệ thống (ví dụ `_UNLOAD=`, `[SYS:STARTED_OK=1]`, `[SYS:GV_ROI=`, `[SYS:HS_ROI=`, `_ABSENT=1` được xử lý bởi `TutoringService`).
- **Navigation Properties:**
  - `DatLich` (`DatLich?`): Quan hệ 1-1 trỏ ngược về `DatLich`.
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `TutoringService.BookSlotAsync`, `DevDemoDataSeeder.Seed` (dòng 173–184).
  - **Cấu hình & DB:** `PhienHoc1V1Configuration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 61–68), `ApplicationDbContext` (`ApplicationDbContext.cs`, dòng 38, 123–126), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 1507, 2036, 2042, 2232).
  - **Tiêu thụ:** `TutoringService` (vào/rời phòng, keep-alive, nghiệm thu, auto-complete), `CancellationService` (cập nhật trạng thái khi hủy/duyệt hủy), `CommunityService` (dòng 588–690), `AdminIdentityController` (dòng 37–95), `DashboardApiController` (dòng 114–205), `Demo\Student\DashboardController.cs` (dòng 43), `Demo\Teacher\TeacherControllers.cs` (dòng 70).

### 1.5. Class `YeuCauHuyBuoi` (dòng 105–126)
- **Ánh xạ bảng:** `[Table("YeuCauHuyBuoi")]`
- **Thuộc tính & Ràng buộc:**
  - `MaYeuCauHuy` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaDatLich` (`int`): Khóa ngoại 1-1 trỏ tới `DatLich` (Unique Index).
  - `MaNguoiDungHuy` (`int`): Khóa ngoại trỏ tới `NguoiDung.MaNguoiDung` (người gửi yêu cầu hủy).
  - `ThoiGianHuy` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm gửi yêu cầu hủy.
  - `LyDoHuy` (`string?`, `[MaxLength(500)]`): Lý do hủy buổi.
  - `SoTienDuocHoan` (`decimal`, `[Column(TypeName = "decimal(18,0)")]`, mặc định `0`): Số tiền dự kiến/được duyệt hoàn.
  - `DungHan` (`bool`, mặc định `false`): Đánh dấu yêu cầu hủy có đúng hạn theo chính sách hay không.
  - `TrangThai` (`TrangThaiYeuCauHuy`, mặc định `TrangThaiYeuCauHuy.ChoDuyet`): Trạng thái xử lý yêu cầu hủy.
  - `NguoiDuyet` (`int?`): Khóa ngoại nullable trỏ tới `NguoiDung.MaNguoiDung` (Admin duyệt).
  - `DaDuyet` (`bool`, mặc định `false`): Cờ đánh dấu đã duyệt.
- **Navigation Properties:**
  - `DatLich` (`DatLich?`): Quan hệ 1-1 tới `DatLich`.
  - `HoanTien` (`HoanTien?`): Quan hệ 1-1 tới bản ghi hoàn tiền `HoanTien` (nếu có).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `CancellationService.RequestCancellationAsync`, `TutoringService` (tạo bản ghi hủy tự động khi vắng mặt/vi phạm), `CommunityService` (tạo yêu cầu hủy đã duyệt khi khóa giáo viên vi phạm), `AdminIdentityController` (dòng 56–82).
  - **Cấu hình & DB:** `YeuCauHuyBuoiConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 70–79), `ApplicationDbContext` (`ApplicationDbContext.cs`, dòng 39, 133–146), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 1535–1556, 2139–2155, 2271).
  - **Tiêu thụ:** `CancellationService`, `TutoringService`, `CommunityService`, `AdminIdentityController`, `FinanceDetailsController` (dòng 56, 69–70 — truy xuất thông tin hoàn tiền từ tag `[YeuCauHuy:#...]`).

### 1.6. Class `HoanTien` (dòng 128–143)
- **Ánh xạ bảng:** `[Table("HoanTien")]`
- **Thuộc tính & Ràng buộc:**
  - `MaHoanTien` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaYeuCauHuy` (`int`): Khóa ngoại 1-1 trỏ tới `YeuCauHuyBuoi` (Unique Index).
  - `MaGiaoDichVi` (`int?`): Khóa ngoại nullable trỏ tới `GiaoDichVi` (Filtered Unique Index `[MaGiaoDichVi] IS NOT NULL`).
  - `SoTienHoan` (`decimal`, `[Column(TypeName = "decimal(18,0)")]`): Số tiền thực tế đã hoàn.
  - `NgayHoanTien` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm hoàn tiền.
  - `TrangThai` (`bool`, mặc định `true`): Trạng thái hoàn tiền thành công.
- **Navigation Properties:**
  - `YeuCauHuyBuoi` (`YeuCauHuyBuoi?`): Quan hệ 1-1 trỏ về `YeuCauHuyBuoi`.
  - `GiaoDichVi` (`GiaoDichVi?`): Quan hệ tới `DONET_Academy.Core\Entities\FinancialEntities.cs` (`GiaoDichVi.HoanTiens`, dòng 55).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `WalletService.HoanTienHuyLichAsync` (`DONET_Academy.Infrastructure\Services\WalletService.cs`, dòng 429–437 và 522–530) — TV5 tạo bản ghi `HoanTien` gắn với `GiaoDichVi` khi giải phóng escrow hoàn về ví học sinh.
  - **Cấu hình & DB:** `HoanTienConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 81–95), `ApplicationDbContext` (`ApplicationDbContext.cs`, dòng 40, 143–146), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 1605–1628, 1890–1897, 2214).
  - **Tiêu thụ:** `CancellationService` (dòng 69–70, 340, 381, 463–466, 545 — ánh xạ `DaHoanTien` và `NgayHoanTien` vào `CancellationDto`).

### 1.7. Class `DanhGia` (dòng 145–158)
- **Ánh xạ bảng:** `[Table("DanhGia")]`
- **Thuộc tính & Ràng buộc:**
  - `MaDanhGia` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaDatLich` (`int`): Khóa ngoại 1-1 trỏ tới `DatLich` (Unique Index — mỗi buổi học chỉ được đánh giá tối đa 1 lần).
  - `SoSao` (`int`, `[Range(1, 5)]`, mặc định `5`): Điểm đánh giá từ 1 đến 5 sao.
  - `BinhLuan` (`string?`, `[MaxLength(1000)]`): Nội dung nhận xét.
  - `NgayDanhGia` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm đánh giá.
- **Navigation Properties:**
  - `DatLich` (`DatLich?`): Quan hệ 1-1 trỏ về `DatLich`.
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `TutoringService.CreateReviewAsync` (`TutoringService.cs`, dòng 2359–2385).
  - **Cấu hình & DB:** `DanhGiaConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 97–103), `ApplicationDbContext` (`ApplicationDbContext.cs`, dòng 41, 138–141), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 1462–1478, 1837, 2205).
  - **Tiêu thụ:** `TutoringService.GetTeacherReviewsAsync`, `TutoringService.GetAdminReviewsAsync`, `TutoringService.MapBooking`, `DashboardApiController.GetTeacherDashboard` (`DONET_Academy.Backend\Controllers\DashboardApiController.cs`, dòng 170–174 — đếm `reviewCount` của giáo viên).

---

## File 2: `DONET_Academy.Core\Entities\GamificationCommunityEntities.cs`

- **Đường dẫn:** `DONET_Academy.Core\Entities\GamificationCommunityEntities.cs` (256 dòng)
- **Tầng:** Core (`DONET_Academy.Core`) — Domain Entities
- **Khu vực chức năng:** Gamification, Hệ thống, Báo cáo doanh thu & Diễn đàn Cộng đồng / Kiểm duyệt Vi phạm.
- **Phân định sở hữu trong file:**
  - **4 thực thể do TV4 phụ trách (trọng tâm phân tích):** `BaiDang` (dòng 105–125), `BinhLuan` (dòng 127–142), `Vote` (dòng 144–154), `BaoCaoViPham` (dòng 185–204).
  - **Các thực thể còn lại trong file (thuộc TV1 / TV2 / TV3 / TV5):**
    - TV3 (Gamification / Nhiệm vụ / Cấp độ): `MauNhiemVu` (dòng 9–24), `NhiemVuNgay` (dòng 26–42), `TienDoNhiemVu` (dòng 44–58), `CapDo` (dòng 60–72).
    - TV2 (AI Quota): `QuotaAI` (dòng 74–86).
    - TV1 (Premium, Theo dõi, Thông báo, Cấu hình hệ thống): `GoiPremium` (dòng 88–103), `TheoDoi` (dòng 156–166), `ThongBao` (dòng 168–183), `CauHinhHeThong` (dòng 206–217).
    - TV5 (Báo cáo doanh thu): `BaoCaoDoanhThuAdmin` (dòng 219–237), `BaoCaoDoanhThuGiaoVien` (dòng 239–255).
- **Enum liên quan** (`DONET_Academy.Core\Enums\SystemEnums.cs`):
  - `TrangThaiBaoCao` (dòng 76–81): `ChoXuLy = 0`, `DaXuLy = 1`, `TuChoi = 2`.

### 2.1. Class `BaiDang` (dòng 105–125) — [TV4]
- **Ánh xạ bảng:** `[Table("BaiDang")]`
- **Thuộc tính & Ràng buộc:**
  - `MaBaiDang` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaNguoiDung` (`int`): Khóa ngoại trỏ tới `NguoiDung`.
  - `TieuDe` (`string`, `[Required, MaxLength(250)]`, mặc định `string.Empty`): Tiêu đề bài đăng.
  - `NoiDung` (`string`, `[Required]`, mặc định `string.Empty`): Nội dung bài viết.
  - `NgayDang` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm đăng bài.
  - `LuotXem` (`int`, mặc định `0`): Số lượt xem bài viết.
  - `DiemVote` (`int`, mặc định `0`): Tổng điểm vote (+1 / -1) được đồng bộ từ bảng `Vote`.
  - `DaXoaAn` (`bool`, mặc định `false`): Cờ xóa mềm / ẩn nội dung do tác giả xóa hoặc Admin kiểm duyệt.
  - `TrangThai` (`bool`, mặc định `true`): Trạng thái hiển thị bài đăng.
- **Navigation Properties:**
  - `NguoiDung` (`NguoiDung?`): Quan hệ N-1 tới `DONET_Academy.Core\Entities\IdentityEntities.cs` (`NguoiDung.BaiDangs`, dòng 90).
  - `BinhLuans` (`ICollection<BinhLuan>`, khởi tạo `new List<BinhLuan>()`): Quan hệ 1-N tới bình luận thuộc bài viết.
  - `Votes` (`ICollection<Vote>`, khởi tạo `new List<Vote>()`): Quan hệ 1-N tới phiếu vote của bài viết.
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `CommunityService.CreatePostAsync` (`DONET_Academy.Infrastructure\Services\CommunityService.cs`, dòng 188), `DevDemoDataSeeder.Seed` (`DevDemoDataSeeder.cs`, dòng 238–247).
  - **Cấu hình & DB:** `BaiDangConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 105–115), `ApplicationDbContext.BaiDangs` (`ApplicationDbContext.cs`, dòng 66), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 446, 1686, 1691, 2301).
  - **Tiêu thụ:** `CommunityService` (`GetPostsAsync`, `GetPostDetailAsync`, `UpdatePostAsync`, `SoftDeletePostAsync`, `ToggleVoteAsync`, `CreateReportAsync`, `GetReportsForAdminAsync`, `ResolveReportAsync`).

### 2.2. Class `BinhLuan` (dòng 127–142) — [TV4]
- **Ánh xạ bảng:** `[Table("BinhLuan")]`
- **Thuộc tính & Ràng buộc:**
  - `MaBinhLuan` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaBaiDang` (`int`): Khóa ngoại trỏ tới `BaiDang`.
  - `MaNguoiDung` (`int`): Khóa ngoại trỏ tới `NguoiDung`.
  - `NoiDung` (`string`, `[Required]`, mặc định `string.Empty`): Nội dung bình luận.
  - `NgayBinhLuan` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm bình luận.
  - `DaXoaAn` (`bool`, mặc định `false`): Cờ xóa mềm / ẩn bình luận.
- **Navigation Properties:**
  - `BaiDang` (`BaiDang?`): Quan hệ N-1 tới `BaiDang`.
  - `NguoiDung` (`NguoiDung?`): Quan hệ N-1 tới `IdentityEntities.cs` (`NguoiDung.BinhLuans`, dòng 91).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo dữ liệu:** `CommunityService.AddCommentAsync` (`CommunityService.cs`, dòng 265), `DevDemoDataSeeder.Seed` (dòng 249–254).
  - **Cấu hình & DB:** `BinhLuanConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 117–131), `ApplicationDbContext.BinhLuans` (`ApplicationDbContext.cs`, dòng 67), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 785, 802, 1762, 1767, 2190).
  - **Tiêu thụ:** `CommunityService` (`GetPostsAsync`, `GetPostDetailAsync`, `AddCommentAsync`, `SoftDeleteCommentAsync`, `CreateReportAsync`, `GetReportsForAdminAsync`, `ResolveReportAsync`).

### 2.3. Class `Vote` (dòng 144–154) — [TV4]
- **Ánh xạ bảng:** `[Table("Vote")]`
- **Thuộc tính & Ràng buộc:**
  - `MaBaiDang` (`int`): Thành phần 1 của khóa chính kép `(MaBaiDang, MaNguoiDung)` (cấu hình tại `ApplicationDbContext.cs`, dòng 94).
  - `MaNguoiDung` (`int`): Thành phần 2 của khóa chính kép `(MaBaiDang, MaNguoiDung)`.
  - `DiemVote` (`int`, mặc định `1`): Giá trị vote `+1` (upvote) hoặc `-1` (downvote).
- **Navigation Properties:**
  - `BaiDang` (`BaiDang?`): Quan hệ N-1 tới `BaiDang`.
  - `NguoiDung` (`NguoiDung?`): Quan hệ N-1 tới `IdentityEntities.cs` (`NguoiDung.Votes`, dòng 92).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo / Cập nhật / Xóa:** `CommunityService.ToggleVoteAsync` (`CommunityService.cs`, dòng 306–349), `DevDemoDataSeeder.Seed` (dòng 255).
  - **Cấu hình & DB:** `VoteConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 133–146), `ApplicationDbContext.Votes` & `HasKey(x => new { x.MaBaiDang, x.MaNguoiDung })` (`ApplicationDbContext.cs`, dòng 68, 94), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 814, 827, 2134, 2256).

### 2.4. Class `BaoCaoViPham` (dòng 185–204) — [TV4]
- **Ánh xạ bảng:** `[Table("BaoCaoViPham")]`
- **Thuộc tính & Ràng buộc:**
  - `MaBaoCao` (`int`, `[Key]`): Khóa chính tự tăng.
  - `MaNguoiDungBaoCao` (`int`): Khóa ngoại trỏ tới `NguoiDung` (người gửi báo cáo).
  - `LoaiDoiTuong` (`string`, `[Required, MaxLength(50)]`, mặc định `"BaiDang"`): Giá trị hợp lệ gồm `"BaiDang"`, `"BinhLuan"`, `"NguoiDung"`.
  - `MaDoiTuong` (`int`): ID bản ghi đối tượng bị báo cáo (polymorphic target).
  - `LyDo` (`string`, `[Required, MaxLength(500)]`, mặc định `string.Empty`): Lý do báo cáo.
  - `TrangThai` (`TrangThaiBaoCao`, mặc định `TrangThaiBaoCao.ChoXuLy`): Trạng thái xử lý báo cáo.
  - `AdminXuLy` (`int?`): Khóa ngoại nullable trỏ tới `NguoiDung.MaNguoiDung` (cấu hình trong `BaoCaoViPhamConfiguration`).
  - `GhiChuXuLy` (`string?`, `[MaxLength(500)]`): Ghi chú xử lý của Admin.
  - `DaXuLy` (`bool`, mặc định `false`): Cờ đánh dấu đã xử lý.
  - `NgayTao` (`DateTime`, mặc định `DateTime.UtcNow`): Thời điểm tạo báo cáo.
- **Navigation Properties:**
  - `NguoiDungBaoCao` (`NguoiDung?`): Quan hệ N-1 tới `IdentityEntities.cs` (`NguoiDung.BaoCaoViPhams`, dòng 94).
- **Nơi tạo & tiêu thụ trên toàn repo:**
  - **Tạo & Xử lý:** `CommunityService.CreateReportAsync` (dòng 357–436), `CommunityService.GetReportsForAdminAsync` (dòng 439–498), `CommunityService.ResolveReportAsync` (dòng 500–796).
  - **Cấu hình & DB:** `BaoCaoViPhamConfiguration` (`Tv4TutoringCommunityConfiguration.cs`, dòng 148–160), `ApplicationDbContext.BaoCaoViPhams` (`ApplicationDbContext.cs`, dòng 71), Migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 472, 1747–1757, 2187).

---

## File 3: `DONET_Academy.Core\Contracts\Tv4Contracts.cs`

- **Đường dẫn:** `DONET_Academy.Core\Contracts\Tv4Contracts.cs` (252 dòng)
- **Tầng:** Core (`DONET_Academy.Core`) — Contracts / DTOs
- **Khu vực chức năng:** Toàn bộ Request/Response DTO và wrapper kết quả chuẩn hóa `Tv4ServiceResult<T>` cho TV4 (Module 5, 6, 7, 8, 16).
- **Phụ thuộc kiểu dùng chung từ tầng Core:**
  - `LookupDto` (`DONET_Academy.Core\Contracts\Tv1Contracts.cs`, dòng 37: `public sealed record LookupDto(int Id, string Name);`) được sử dụng trong `TeacherSchedulePageDto`.
  - `PagedResult<T>` (`DONET_Academy.Core\Contracts\CommonContracts.cs`, dòng 6–15) được `ICommunityService.GetPostsAsync` trả về cùng với `PostListItemDto`.

### 3.1. Wrapper `Tv4ServiceResult<T>` (dòng 9–13)
- **Định nghĩa:** `public sealed record Tv4ServiceResult<T>(bool Success, T? Data, string Message, int StatusCode = 200)`
- **Thành phần dữ liệu:** `Success` (`bool`), `Data` (`T?`), `Message` (`string`), `StatusCode` (`int`, mặc định `200`).
- **Phương thức factory tĩnh:**
  1. `public static Tv4ServiceResult<T> Ok(T data, string message = "", int statusCode = 200)` (dòng 11)
     - **(a) Nhiệm vụ:** Tạo kết quả thành công chuẩn hóa mang theo payload `data`, thông điệp và HTTP status code.
     - **(b) Input & Nguồn cấp Input:** `data` (`T`), `message` (`string`, mặc định `""`), `statusCode` (`int`, mặc định `200`) từ các phương thức nghiệp vụ trong `TutoringService`, `CancellationService`, `CommunityService` (`DONET_Academy.Infrastructure\Services\`).
     - **(c) Logic xử lý chi tiết:** Khởi tạo instance `new Tv4ServiceResult<T>(true, data, message, statusCode)` thông qua expression-bodied method.
     - **(d) Output & Nơi nhận Output:** Trả về `Tv4ServiceResult<T>` cho tầng Backend API Controllers (`DONET_Academy.Backend\Controllers\Tv4\*.cs`) để ánh xạ thành `Ok(res.Data)` hoặc `StatusCode(res.StatusCode, res.Data)`.
  2. `public static Tv4ServiceResult<T> Fail(string message, int statusCode = 400)` (dòng 12)
     - **(a) Nhiệm vụ:** Tạo kết quả thất bại chuẩn hóa với thông báo lỗi và mã HTTP status code tương ứng (400/401/403/404/409/500...).
     - **(b) Input & Nguồn cấp Input:** `message` (`string`), `statusCode` (`int`, mặc định `400`) từ các nhánh kiểm tra hợp lệ/phân quyền/xung đột trong `TutoringService`, `CancellationService`, `CommunityService`.
     - **(c) Logic xử lý chi tiết:** Khởi tạo instance `new Tv4ServiceResult<T>(false, default, message, statusCode)`.
     - **(d) Output & Nơi nhận Output:** Trả về `Tv4ServiceResult<T>` cho `DONET_Academy.Backend\Controllers\Tv4\*.cs` để trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Nơi sử dụng:** `ITutoringService.cs`, `ICommunityService.cs`, `TutoringService.cs`, `CancellationService.cs`, `CommunityService.cs`.

### 3.2. Nhóm DTO Module 5 — Lịch rảnh & Đặt lịch (dòng 15–104)
1. `TutorSubjectRateDto` (dòng 16): `record(int MaMonHoc, string TenMonHoc, decimal GiaTienMoiGio, string? TrinhDo)`
   - Tạo tại: `TutoringService.cs` (dòng 385). Tiêu thụ trong `TutorListItemDto`.
2. `SlotDto` (dòng 18–29): `record(int MaLichRanh, int MaHoSoGiaoVien, string TenGiaoVien, int MaMonHoc, string TenMonHoc, DateTime ThoiGianBatDau, DateTime ThoiGianKetThuc, decimal GiaTien, string TrangThai, string? RowVersionBase64, string? TenHocSinhDat = null)`
   - Tạo tại: `TutoringService.cs` (dòng 194, 354, 429–548, 913).
   - Tiêu thụ tại: `TutorListItemDto`, `TeacherSchedulePageDto`, `BookingConfirmDto`, `ITutoringService`, `TutoringScheduleController`, `DONET_Academy.Web\Areas\Teacher\Controllers\ScheduleController.cs` (dòng 26, 38), `DONET_Academy.Web\Areas\Admin\Controllers\TutoringController.cs` (dòng 10, 79).
3. `TutorListItemDto` (dòng 31–40): `record(int MaHoSoGiaoVien, string HoTen, string? GioiThieu, string? BangCapChungChi, int SoNamKinhNghiem, double DanhGiaTB, int TongDanhGia, List<TutorSubjectRateDto> MonDays, List<SlotDto> LichRanhs)`
   - Tạo tại: `TutoringService.GetApprovedTutorsAsync` (dòng 297–377).
   - Tiêu thụ tại: `TutoringScheduleController.GetTutors`, `DONET_Academy.Web\Areas\Student\Controllers\TutorsController.cs` (dòng 23, 48), `DONET_Academy.Web\Areas\Student\Views\Tutors\Index.cshtml` (dòng 1).
4. `TeacherSchedulePageDto` (dòng 42–44): `record(List<SlotDto> Slots, List<LookupDto> ApprovedSubjects)`
   - Tạo tại: `TutoringService.GetTeacherScheduleAsync` (dòng 397–426).
   - Tiêu thụ tại: `TutoringScheduleController.GetMySchedule`, `DONET_Academy.Web\Areas\Teacher\Controllers\ScheduleController.cs` (dòng 16, 20), `DONET_Academy.Web\Areas\Teacher\Views\Schedule\Index.cshtml` (dòng 1).
5. `CreateSlotRequest` (dòng 46–50):
   - Thuộc tính & DataAnnotations: `MaMonHoc` (`int`, `[Required]`), `ThoiGianBatDau` (`DateTime`, `[Required]`), `ThoiGianKetThuc` (`DateTime`, `[Required]`), `GiaTien` (`decimal`, `[Range(50000, 100000000)]`).
   - Tạo từ Web: `ScheduleController.cs` (dòng 28) -> Backend `TutoringScheduleController.CreateSlot` (dòng 36) -> `TutoringService.CreateSlotAsync` (dòng 429).
6. `UpdateSlotRequest` (dòng 52–57):
   - Thuộc tính & DataAnnotations: `MaMonHoc` (`int`, `[Required]`), `ThoiGianBatDau` (`DateTime`, `[Required]`), `ThoiGianKetThuc` (`DateTime`, `[Required]`), `GiaTien` (`decimal`, `[Range(50000, 100000000)]`), `RowVersionBase64` (`string?`).
   - Tạo từ Web: `ScheduleController.cs` (dòng 40) -> Backend `TutoringScheduleController.UpdateSlot` (dòng 43) -> `TutoringService.UpdateSlotAsync` (dòng 476).
7. `CancelPolicyDto` (dòng 59–66): `record(int MaChinhSachHuy, string TenChinhSach, int SoGioTruocBuoiHoc, double TiLeHoanTien, string? MoTa, DateTime HieuLucTu, bool TrangThai)`
   - Tạo tại: `CancellationService.cs` (dòng 41–165).
   - Tiêu thụ tại: `BookingConfirmDto`, `TutoringService.cs` (dòng 612–613), `TutoringCancellationsController`, `Web\Areas\Admin\Controllers\ModerationController.cs` (dòng 11–110), `Web\Areas\Admin\Controllers\Tv1AdminControllers.cs` (dòng 111), `Web\Areas\Admin\Views\Settings\Index.cshtml` (dòng 5), `Web\Areas\Student\Controllers\TutorsController.cs` (dòng 27), `Web\Areas\Student\Views\Tutors\Index.cshtml` (dòng 8).
8. `UpdateCancelPolicyRequest` (dòng 68–72):
   - Thuộc tính & DataAnnotations: `TenChinhSach` (`string`, `[Required, StringLength(100)]`), `SoGioTruocBuoiHoc` (`int`, `[Range(1, 720)]`), `TiLeHoanTien` (`double`, `[Range(0.0, 1.0)]`), `MoTa` (`string?`, `[StringLength(250)]`).
   - Tạo từ Web: `Admin\Controllers\ModerationController.cs` (dòng 112) -> Backend `TutoringCancellationsController.UpdatePolicy` (dòng 45) -> `CancellationService.UpdatePolicyAsync` (dòng 127).
9. `BookingConfirmDto` (dòng 74–76): `record(SlotDto Slot, CancelPolicyDto Policy)`
   - Tạo tại: `TutoringService.GetSlotForBookingAsync` (dòng 592–615).
   - Tiêu thụ tại: `TutoringBookingsController.GetSlotForBooking`, `Student\Controllers\TutorsController.cs` (dòng 53), `Student\Views\Tutors\Book.cshtml` (dòng 1).
10. `CreateBookingRequest` (dòng 78–80): `record([Required] int MaLichRanh, string? RowVersionBase64)`
    - Tạo từ Web: `Student\Controllers\TutorsController.cs` (dòng 65) -> Backend `TutoringBookingsController.BookSlot` (dòng 41) -> `TutoringService.BookSlotAsync` (dòng 618).
11. `BookingDto` (dòng 82–104): `record(int MaDatLich, int MaLichRanh, int MaHoSoHocSinh, string TenHocSinh, int MaHoSoGiaoVien, string TenGiaoVien, string TenMonHoc, DateTime ThoiGianBatDau, DateTime ThoiGianKetThuc, decimal GiaTien, DateTime ThoiGianDat, string TrangThai, int? MaPhienHoc, string? MaPhong, string? LinkPhongHoc, string? TrangThaiPhien, bool DaHoanThanhNghiemThu, bool DaCoYeuCauHuy, string? TrangThaiYeuCauHuy, bool DaDanhGia, int SoGioBaoTruocHuy, double TiLeHoanDungHan)`
    - Tạo tại: `TutoringService.cs` (dòng 207–211, 618–956).
    - Tiêu thụ tại: `TutoringBookingsController`, `Student\Controllers\TutorsController.cs` (dòng 24, 37, 65), `Student\Views\Tutors\Index.cshtml` (dòng 5), `Admin\Controllers\TutoringController.cs` (dòng 11, 80).

### 3.3. Nhóm DTO Module 6 — Phiên học 1-1 (dòng 106–136)
12. `SessionDto` (dòng 107–134): `record(int MaPhienHoc, int MaDatLich, string MaPhong, string LinkPhongHoc, string TenMonHoc, string TenHocSinh, string TenGiaoVien, DateTime ThoiGianBatDau, DateTime ThoiGianKetThuc, decimal GiaTien, DateTime? GioVaoHocSinh, DateTime? GioVaoGiaoVien, DateTime? BatDauThucTe, DateTime? KetThucThucTe, string TrangThai, bool DaHoanThanhNghiemThu, string? GhiChuBuoiHoc, bool HocSinhDaRoiPhong = false, DateTime? ThoiGianRoiPhongHocSinh = null, bool GiaoVienDaRoiPhong = false, DateTime? ThoiGianRoiPhongGiaoVien = null, bool HocSinhTamMatKetNoi = false, bool GiaoVienTamMatKetNoi = false, bool DaCoYeuCauHuy = false, string? TrangThaiYeuCauHuy = null, double TiLeSanNhan = 0.20, string? TrangThaiDatLich = null)`
    - Tạo tại: `TutoringService.cs` (dòng 236–249, 891–1631).
    - Tiêu thụ tại: `TutoringSessionsController`, `Admin\Controllers\TutoringController.cs` (dòng 22, 149), `Teacher\Controllers\ClassroomsController.cs` (dòng 16, 18, 30), `Teacher\Views\Classrooms\Index.cshtml` (dòng 1), `DONET_Academy.Web\Controllers\ClassroomController.cs` (dòng 19–207), các View `AdminRoom.cshtml`, `Room.cshtml`, `StudentRoom.cshtml`, `TeacherRoom.cshtml` (dòng 1 mỗi file).
13. `CompleteSessionRequest` (dòng 136): `record([StringLength(500)] string? GhiChuBuoiHoc)`
    - Tạo tại: `ClassroomController.cs` (dòng 209), `Teacher\Controllers\ClassroomsController.cs` (dòng 30), `TutoringSessionsController.CompleteSession` (dòng 64–66), `TutoringService.cs` (nội bộ auto-complete dòng 1806, 1862, 1994).

### 3.4. Nhóm DTO Module 7 — Hủy buổi & Hoàn tiền 48h (dòng 138–164)
14. `CreateCancellationRequest` (dòng 139–141):
    - Thuộc tính & DataAnnotations: `MaDatLich` (`int`, `[Required]`), `LyDoHuy` (`string`, `[Required, StringLength(500, MinimumLength = 5)]`).
    - Tạo từ Web: `Student\Controllers\TutorsController.cs` (dòng 79), `Teacher\Controllers\ClassroomsController.cs` (dòng 39), `ClassroomController.cs` (dòng 224) -> Backend `TutoringCancellationsController.RequestCancellation` (dòng 27) -> `CancellationService.RequestCancellationAsync` (dòng 169).
15. `CancellationDto` (dòng 143–162): `record(int MaYeuCauHuy, int MaDatLich, string TenMonHoc, string TenHocSinh, string TenGiaoVien, string TenNguoiHuy, DateTime ThoiGianBatDauBuoiHoc, DateTime ThoiGianHuy, string? LyDoHuy, decimal GiaBuoiHoc, decimal SoTienDuocHoan, bool DungHan, string TrangThai, bool DaHoanTien, DateTime? NgayHoanTien, int SoGioTruocBuoiHoc = 48, double TiLeHoanChinhSach = 1.0, string? TenChinhSachHuy = null, int? MaPhienHoc = null)`
    - Tạo tại: `CancellationService.cs` (dòng 50–55, 169–571).
    - Tiêu thụ tại: `TutoringCancellationsController`, `Admin\Controllers\ModerationController.cs` (dòng 10, 29, 69), `Student\Controllers\TutorsController.cs` (dòng 79), `Teacher\Controllers\ClassroomsController.cs` (dòng 39), `ClassroomController.cs` (dòng 222).
16. `ReviewCancellationRequest` (dòng 164): `record(bool Approve, [StringLength(500)] string? GhiChu)`
    - Tạo từ Web: `Admin\Controllers\ModerationController.cs` (dòng 69) -> Backend `TutoringCancellationsController.ReviewCancellation` (dòng 38) -> `CancellationService.ReviewCancellationAsync` (dòng 378).

### 3.5. Nhóm DTO Module 8 — Đánh giá (dòng 166–183)
17. `CreateReviewRequest` (dòng 167–170):
    - Thuộc tính & DataAnnotations: `MaDatLich` (`int`, `[Required]`), `SoSao` (`int`, `[Range(1, 5)]`), `BinhLuan` (`string?`, `[StringLength(1000)]`).
    - Tạo từ Web: `Student\Controllers\TutorsController.cs` (dòng 93) -> Backend `TutoringReviewsController.CreateReview` (dòng 14) -> `TutoringService.CreateReviewAsync` (dòng 2352).
18. `ReviewDto` (dòng 172–183): `record(int MaDanhGia, int MaDatLich, string TenHocSinh, string TenMonHoc, int SoSao, string? BinhLuan, DateTime NgayDanhGia, int MaHoSoGiaoVien = 0, string TenGiaoVien = "", int MaHoSoHocSinh = 0, DateTime? ThoiGianBatDau = null)`
    - Tạo tại: `TutoringService.cs` (dòng 279–283, 2352–2501).
    - Tiêu thụ tại: `TutoringReviewsController`, `Admin\Controllers\TutoringController.cs` (dòng 29, 181), `Student\Controllers\TutorsController.cs` (dòng 93).

### 3.6. Nhóm DTO Module 16 — Cộng đồng & Kiểm duyệt Vi phạm (dòng 185–252)
19. `CommentDto` (dòng 186–193): `record(int MaBinhLuan, int MaBaiDang, int MaNguoiDung, string TenNguoiDung, string NoiDung, DateTime NgayBinhLuan, bool LaCuaToi)`
    - Tạo tại: `CommunityService.cs` (dòng 151, 284–285). Tiêu thụ trong `PostDetailDto`, `CommunityController` (Backend & Web dòng 78).
20. `PostListItemDto` (dòng 195–206): `record(int MaBaiDang, int MaNguoiDung, string TenTacGia, string TieuDe, string NoiDungTomTat, DateTime NgayDang, int LuotXem, int DiemVote, int SoBinhLuan, int UserVote, bool LaCuaToi)`
    - Tạo tại: `CommunityService.cs` (dòng 63–203). Tiêu thụ tại: `Backend\Controllers\Tv4\CommunityController.cs`, `Web\Areas\Student\Controllers\CommunityController.cs` (dòng 23, 30, 47), `Web\Areas\Student\Views\Community\Index.cshtml` (dòng 1).
21. `PostDetailDto` (dòng 208–219): `record(int MaBaiDang, int MaNguoiDung, string TenTacGia, string TieuDe, string NoiDung, DateTime NgayDang, int LuotXem, int DiemVote, int UserVote, bool LaCuaToi, List<CommentDto> BinhLuans)`
    - Tạo tại: `CommunityService.cs` (dòng 123–228). Tiêu thụ tại: `Backend\Controllers\Tv4\CommunityController.cs`, `Web\Areas\Student\Controllers\CommunityController.cs` (dòng 35, 60), `Web\Areas\Student\Views\Community\Details.cshtml` (dòng 1).
22. `CreatePostRequest` (dòng 221–223): `record([Required, StringLength(250, MinimumLength = 5)] string TieuDe, [Required, StringLength(5000, MinimumLength = 10)] string NoiDung)`
    - Tạo từ Web: `Student\Controllers\CommunityController.cs` (dòng 47) -> Backend `CommunityController.CreatePost` (dòng 36) -> `CommunityService.CreatePostAsync` (dòng 175).
23. `UpdatePostRequest` (dòng 225–227): `record([Required, StringLength(250, MinimumLength = 5)] string TieuDe, [Required, StringLength(5000, MinimumLength = 10)] string NoiDung)`
    - Tạo từ Web: `Student\Controllers\CommunityController.cs` (dòng 60) -> Backend `CommunityController.UpdatePost` (dòng 43) -> `CommunityService.UpdatePostAsync` (dòng 215).
24. `CreateCommentRequest` (dòng 229–230): `record([Required, StringLength(2000, MinimumLength = 2)] string NoiDung)`
    - Tạo từ Web: `Student\Controllers\CommunityController.cs` (dòng 78) -> Backend `CommunityController.AddComment` (dòng 57) -> `CommunityService.AddCommentAsync` (dòng 251).
25. `VoteRequest` (dòng 232): `record([Range(-1, 1)] int DiemVote)`
    - Tạo từ Web: `Student\Controllers\CommunityController.cs` (dòng 94) -> Backend `CommunityController.ToggleVote` (dòng 71) -> `CommunityService.ToggleVoteAsync` (dòng 303).
26. `VoteResultDto` (dòng 234): `record(int MaBaiDang, int DiemVote, int UserVote)`
    - Tạo tại: `CommunityService.ToggleVoteAsync` (dòng 303–349) -> Backend `CommunityController.ToggleVote` -> Web `Student\Controllers\CommunityController.cs` (dòng 96) -> `tv4-community.js`.
27. `CreateReportRequest` (dòng 236–239): `record([Required, StringLength(50)] string LoaiDoiTuong, [Required] int MaDoiTuong, [Required, StringLength(500, MinimumLength = 5)] string LyDo)`
    - Tạo từ Web: `Student\Controllers\CommunityController.cs` (dòng 105) -> Backend `CommunityController.CreateReport` (dòng 78) -> `CommunityService.CreateReportAsync` (dòng 357).
28. `ReportDto` (dòng 241–250): `record(int MaBaoCao, string TenNguoiBaoCao, string LoaiDoiTuong, int MaDoiTuong, string? NoiDungTrichDan, string LyDo, string TrangThai, string? GhiChuXuLy, DateTime NgayTao)`
    - Tạo tại: `CommunityService.cs` (dòng 357–793). Tiêu thụ tại: `ModerationController` (Backend & Web dòng 13, 32, 128), `Student\Controllers\CommunityController.cs` (dòng 105).
29. `ResolveReportRequest` (dòng 252): `record(bool HideContent, [StringLength(500)] string? GhiChuXuLy)`
    - Tạo từ Web: `Admin\Controllers\ModerationController.cs` (dòng 128) -> Backend `ModerationController.ResolveReport` (dòng 18) -> `CommunityService.ResolveReportAsync` (dòng 500).

---

## File 4: `DONET_Academy.Core\Interfaces\ITutoringService.cs`

- **Đường dẫn:** `DONET_Academy.Core\Interfaces\ITutoringService.cs` (51 dòng)
- **Tầng:** Core (`DONET_Academy.Core`) — Service Contracts
- **Khu vực chức năng:** Khai báo 2 interface cho cụm Gia sư 1-1:
  1. `ITutoringService` (dòng 8–41) — Triển khai tại `DONET_Academy.Infrastructure\Services\TutoringService.cs` (dòng 23), đăng ký DI Scoped tại `DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs` (dòng 62).
  2. `ICancellationService` (dòng 43–51) — Triển khai tại `DONET_Academy.Infrastructure\Services\CancellationService.cs` (dòng 19), đăng ký DI Scoped tại `DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs` (dòng 63).

### 4.1. Interface `ITutoringService` (dòng 8–41)

#### 1) `GetApprovedTutorsAsync` (dòng 11)
`Task<List<TutorListItemDto>> GetApprovedTutorsAsync(int? maMonHoc = null, string? search = null, decimal? maxPrice = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách gia sư đã được duyệt kèm môn dạy và các lịch rảnh khả dụng theo bộ lọc.
- **(b) Input & Nguồn cấp Input:** `maMonHoc`, `search`, `maxPrice`, `ct` từ `TutoringScheduleController.GetTutors` (`GET api/tutoring/tutors`, dòng 14–19).
- **(c) Logic xử lý chi tiết:** Hợp đồng bất đồng bộ truy vấn lọc `HoSoGiaoVien` đã duyệt (`TrangThaiDuyet.DaDuyet`), môn đã duyệt và slot `TrangThaiLichRanh.Trong` (triển khai trong `TutoringService.cs`).
- **(d) Output & Nơi nhận Output:** Trả về `Task<List<TutorListItemDto>>` cho `TutoringScheduleController.GetTutors` -> trả HTTP 200 JSON cho Web `Student\Controllers\TutorsController.cs`.

#### 2) `GetTeacherScheduleAsync` (dòng 12)
`Task<TeacherSchedulePageDto> GetTeacherScheduleAsync(int maHoSoGiaoVien, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy toàn bộ lịch rảnh và danh sách môn được phép dạy của một giáo viên.
- **(b) Input & Nguồn cấp Input:** `maHoSoGiaoVien` (từ `ICurrentUserService.GetCurrentTeacherId()`), `ct` tại `TutoringScheduleController.GetMySchedule` (`GET api/tutoring/schedule/my`, dòng 22–23).
- **(c) Logic xử lý chi tiết:** Truy vấn các `LichRanhGiaoVien` và các `GiaoVien_MonHoc` đã duyệt của `maHoSoGiaoVien`.
- **(d) Output & Nơi nhận Output:** `Task<TeacherSchedulePageDto>` trả về `TutoringScheduleController.GetMySchedule` -> Web `Teacher\Controllers\ScheduleController.cs`.

#### 3) `CreateSlotAsync` (dòng 13)
`Task<Tv4ServiceResult<SlotDto>> CreateSlotAsync(int maHoSoGiaoVien, CreateSlotRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Tạo mới một khe lịch rảnh cho giáo viên.
- **(b) Input & Nguồn cấp Input:** `maHoSoGiaoVien`, `CreateSlotRequest`, `ct` từ `TutoringScheduleController.CreateSlot` (`POST api/tutoring/schedule`, dòng 36–40).
- **(c) Logic xử lý chi tiết:** Kiểm tra quyền/trạng thái giáo viên & môn học, khung giờ hợp lệ, không trùng lịch rồi thêm `LichRanhGiaoVien`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SlotDto>>` trả về `TutoringScheduleController.CreateSlot` -> HTTP 201 hoặc lỗi 4xx.

#### 4) `UpdateSlotAsync` (dòng 14)
`Task<Tv4ServiceResult<SlotDto>> UpdateSlotAsync(int maHoSoGiaoVien, int maLichRanh, UpdateSlotRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Cập nhật thông tin khe lịch rảnh của giáo viên (kiểm tra RowVersion chống tranh chấp).
- **(b) Input & Nguồn cấp Input:** `maHoSoGiaoVien`, `maLichRanh`, `UpdateSlotRequest`, `ct` từ `TutoringScheduleController.UpdateSlot` (`PUT api/tutoring/schedule/{id}`, dòng 43–47).
- **(c) Logic xử lý chi tiết:** Xác thực sở hữu, trạng thái còn `Trong`, kiểm tra `RowVersionBase64`, kiểm tra trùng giờ và lưu DB.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SlotDto>>` trả về `TutoringScheduleController.UpdateSlot`.

#### 5) `DeleteSlotAsync` (dòng 15)
`Task<Tv4ServiceResult<bool>> DeleteSlotAsync(int maHoSoGiaoVien, int maLichRanh, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Xóa/hủy một khe lịch rảnh chưa được đặt.
- **(b) Input & Nguồn cấp Input:** `maHoSoGiaoVien`, `maLichRanh`, `ct` từ `TutoringScheduleController.DeleteSlot` (`DELETE api/tutoring/schedule/{id}`, dòng 50–54).
- **(c) Logic xử lý chi tiết:** Kiểm tra quyền sở hữu và trạng thái chưa có `DatLich`, sau đó xóa/đánh dấu hủy.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<bool>>` trả về `TutoringScheduleController.DeleteSlot`.

#### 6) `GetSlotForBookingAsync` (dòng 18)
`Task<Tv4ServiceResult<BookingConfirmDto>> GetSlotForBookingAsync(int maLichRanh, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy chi tiết khe lịch rảnh kèm chính sách hủy hiện hành để học sinh xác nhận trước khi thanh toán đặt lịch.
- **(b) Input & Nguồn cấp Input:** `maLichRanh`, `ct` từ `TutoringBookingsController.GetSlotForBooking` (`GET api/tutoring/bookings/slot/{slotId}`, dòng 34–38).
- **(c) Logic xử lý chi tiết:** Kiểm tra slot tồn tại và đang `Trong`, tải kèm `ChinhSachHuy` đang hiệu lực.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<BookingConfirmDto>>` trả về `TutoringBookingsController.GetSlotForBooking` -> Web `Student\Controllers\TutorsController.cs`.

#### 7) `BookSlotAsync` (dòng 19)
`Task<Tv4ServiceResult<BookingDto>> BookSlotAsync(int maHoSoHocSinh, CreateBookingRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Thực hiện đặt lịch học 1-1, khóa tiền tạm giữ (Escrow) qua `IWalletService`, tạo `DatLich` và `PhienHoc1V1`.
- **(b) Input & Nguồn cấp Input:** `maHoSoHocSinh` (từ `ICurrentUserService.GetCurrentStudentId()`), `CreateBookingRequest`, `ct` tại `TutoringBookingsController.BookSlot` (`POST api/tutoring/bookings`, dòng 41–45).
- **(c) Logic xử lý chi tiết:** Kiểm tra slot `Trong`, RowVersion, gọi `IWalletService` tạm giữ tiền từ ví học sinh, cập nhật slot -> `DaDat`, sinh `DatLich` + `PhienHoc1V1` trong transaction.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<BookingDto>>` trả về `TutoringBookingsController.BookSlot`.

#### 8) `GetMyBookingsAsync` (dòng 20)
`Task<List<BookingDto>> GetMyBookingsAsync(int maNguoiDung, string role, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách đặt lịch của người dùng hiện tại (theo vai trò Học sinh / Giáo viên / Admin).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role` (`CurrentRole`), `ct` từ `TutoringBookingsController.GetMyBookings` (`GET api/tutoring/bookings/my`, dòng 20–21).
- **(c) Logic xử lý chi tiết:** Lọc `DatLich` theo vai trò và map sang `BookingDto`.
- **(d) Output & Nơi nhận Output:** `Task<List<BookingDto>>` trả về `TutoringBookingsController.GetMyBookings`.

#### 9) `GetMySessionsAsync` (dòng 23)
`Task<List<SessionDto>> GetMySessionsAsync(int maNguoiDung, string role, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách các phiên học 1-1 liên quan tới người dùng hiện tại.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role`, `ct` từ `TutoringSessionsController.GetMySessions` (`GET api/tutoring/sessions/my`, dòng 20–21).
- **(c) Logic xử lý chi tiết:** Truy vấn `PhienHoc1V1` gắn với học sinh hoặc giáo viên tương ứng (hoặc toàn bộ nếu Admin).
- **(d) Output & Nơi nhận Output:** `Task<List<SessionDto>>` trả về `TutoringSessionsController.GetMySessions`.

#### 10) `GetSessionByIdAsync` (dòng 24)
`Task<Tv4ServiceResult<SessionDto>> GetSessionByIdAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy chi tiết một phiên học 1-1 theo ID (kèm kiểm tra quyền tham gia phòng).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role`, `maPhienHoc`, `ct` từ `TutoringSessionsController.GetSession` (`GET api/tutoring/sessions/{id}`, dòng 35–39).
- **(c) Logic xử lý chi tiết:** Tìm `PhienHoc1V1`, xác thực người dùng là học sinh/giáo viên của ca học hoặc Admin, xử lý kiểm tra quá hạn/rời phòng nếu cần, trả DTO.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SessionDto>>` trả về `TutoringSessionsController.GetSession`.

#### 11) `JoinSessionAsync` (dòng 25)
`Task<Tv4ServiceResult<SessionDto>> JoinSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Ghi nhận người dùng (học sinh hoặc giáo viên) vào phòng học 1-1 và cập nhật trạng thái phiên học.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role`, `maPhienHoc`, `ct` từ `TutoringSessionsController.JoinSession` (`POST api/tutoring/sessions/{id}/join`, dòng 42–46).
- **(c) Logic xử lý chi tiết:** Khóa phiên học, cập nhật `GioVaoHocSinh`/`GioVaoGiaoVien`, gỡ cờ rời phòng/unload nếu quay lại, cập nhật `ThoiGianVaoThucTe` và chuyển `TrangThai` sang `DangDienRa` khi đủ điều kiện.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SessionDto>>` trả về `TutoringSessionsController.JoinSession`.

#### 12) `LeaveSessionAsync` (dòng 26)
`Task<Tv4ServiceResult<SessionDto>> LeaveSessionAsync(int maNguoiDung, string role, int maPhienHoc, bool isExplicitExit = true, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Ghi nhận người dùng rời phòng học (rời chủ động hoặc đóng tab `unload`).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role`, `maPhienHoc`, `isExplicitExit` (từ query `mode != "unload"`), `ct` tại `TutoringSessionsController.LeaveSession` (`POST api/tutoring/sessions/{id}/leave`, dòng 49–54).
- **(c) Logic xử lý chi tiết:** Nếu `isExplicitExit == true` gắn mốc rời phòng (`[SYS:HS_ROI=...]` / `[SYS:GV_ROI=...]`), nếu `false` gắn marker `_UNLOAD=` để worker `SessionAutoCompletionService` theo dõi sau 10 phút.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SessionDto>>` trả về `TutoringSessionsController.LeaveSession`.

#### 13) `KeepAliveSessionAsync` (dòng 27)
`Task<Tv4ServiceResult<SessionDto>> KeepAliveSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Duy trì tín hiệu kết nối (heartbeat) của người dùng trong phòng học, xóa cờ tạm mất kết nối/unload.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role`, `maPhienHoc`, `ct` từ `TutoringSessionsController.KeepAliveSession` (`POST api/tutoring/sessions/{id}/keep-alive`, dòng 57–61).
- **(c) Logic xử lý chi tiết:** Xác thực quyền và cập nhật lại marker trạng thái trong `GhiChuBuoiHoc`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SessionDto>>` trả về `TutoringSessionsController.KeepAliveSession`.

#### 14) `HandleUserLoggedOutAsync` (dòng 28)
`Task<int> HandleUserLoggedOutAsync(int maNguoiDung, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Xử lý tự động các phiên học 1-1 đang mở mà người dùng vừa đăng xuất khỏi hệ thống.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung` (`person.MaNguoiDung`), `ct` từ `AuthController.Logout` (`DONET_Academy.Backend\Controllers\AuthController.cs`, dòng 94).
- **(c) Logic xử lý chi tiết:** Tìm các phiên học đang hoạt động của `maNguoiDung` và ghi nhận rời phòng/xử lý trạng thái phù hợp để không treo ca học.
- **(d) Output & Nơi nhận Output:** `Task<int>` (số phiên học đã xử lý) trả về `AuthController.Logout` (dòng 94 — bọc trong `try/catch` để không chặn thu hồi token).

#### 15) `CompleteSessionAsync` (dòng 29)
`Task<Tv4ServiceResult<SessionDto>> CompleteSessionAsync(int maNguoiDung, string role, int maPhienHoc, CompleteSessionRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Nghiệm thu hoàn thành buổi học 1-1 và kích hoạt quyết toán doanh thu từ `KhoanTamGiu` sang giáo viên & sàn.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role`, `maPhienHoc`, `CompleteSessionRequest`, `ct` từ `TutoringSessionsController.CompleteSession` (`POST api/tutoring/sessions/{id}/complete`, dòng 64–68).
- **(c) Logic xử lý chi tiết:** Kiểm tra quyền (học sinh/giáo viên/admin), khóa theo `maPhienHoc`, đánh dấu `DaHoanThanhNghiemThu = true`, gọi `IWalletService.QuyetToanBuoiHocAsync` trong transaction.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<SessionDto>>` trả về `TutoringSessionsController.CompleteSession`.

#### 16) `AutoCompleteOverdueSessionsAsync` (dòng 30)
`Task<int> AutoCompleteOverdueSessionsAsync(CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Quét định kỳ toàn bộ phiên học 1-1 chưa nghiệm thu để tự động xử lý đóng tab quá 10 phút, vắng mặt 15 phút đầu giờ, giáo viên rời >= 30 phút, học sinh rời >= 15 phút, và quá hạn >= 2 giờ sau giờ kết thúc.
- **(b) Input & Nguồn cấp Input:** `CancellationToken ct` do `SessionAutoCompletionService.ExecuteAsync` (`DONET_Academy.Backend\BackgroundJobs\SessionAutoCompletionService.cs`, dòng 24) truyền vào mỗi 15 giây.
- **(c) Logic xử lý chi tiết:** Chạy tuần tự 5 pass (Pass 0, Pass 1, Pass 1A, Pass 1B, Pass 2) trong `TutoringService.cs` (dòng 1635–1884) với per-session `SemaphoreSlim` lock.
- **(d) Output & Nơi nhận Output:** `Task<int>` (tổng số phiên học đã được xử lý tự động) trả về `SessionAutoCompletionService.ExecuteAsync` để ghi log.

#### 17) `CreateReviewAsync` (dòng 33)
`Task<Tv4ServiceResult<ReviewDto>> CreateReviewAsync(int maHoSoHocSinh, CreateReviewRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Cho phép học sinh gửi đánh giá (1–5 sao & bình luận) sau khi buổi học hoàn thành nghiệm thu.
- **(b) Input & Nguồn cấp Input:** `maHoSoHocSinh` (`currentUser.GetCurrentStudentId()`), `CreateReviewRequest`, `ct` từ `TutoringReviewsController.CreateReview` (`POST api/tutoring/reviews`, dòng 14–18).
- **(c) Logic xử lý chi tiết:** Kiểm tra buổi học thuộc học sinh, đã hoàn thành nghiệm thu, chưa có `DanhGia`, lưu `DanhGia`, cập nhật lại `HoSoGiaoVien.DanhGiaTB` và gửi thông báo cho giáo viên.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<ReviewDto>>` trả về `TutoringReviewsController.CreateReview` (HTTP 201 khi thành công).

#### 18) `GetTeacherReviewsAsync` (dòng 34)
`Task<List<ReviewDto>> GetTeacherReviewsAsync(int maHoSoGiaoVien, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách đánh giá công khai của một giáo viên.
- **(b) Input & Nguồn cấp Input:** `maHoSoGiaoVien` (`teacherId`), `ct` từ `TutoringReviewsController.GetTeacherReviews` (`GET api/tutoring/reviews/teacher/{teacherId}`, dòng 21–22).
- **(c) Logic xử lý chi tiết:** Truy vấn `DanhGia` join qua `DatLich` -> `LichRanhGiaoVien` theo `MaHoSoGiaoVien`, sắp xếp giảm dần theo `NgayDanhGia`.
- **(d) Output & Nơi nhận Output:** `Task<List<ReviewDto>>` trả về `TutoringReviewsController.GetTeacherReviews`.

#### 19) `GetAdminSlotsAsync` (dòng 37)
`Task<List<SlotDto>> GetAdminSlotsAsync(int? teacherId = null, int? subjectId = null, string? status = null, DateTime? fromUtc = null, DateTime? toUtc = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Tra cứu toàn bộ lịch rảnh giáo viên toàn hệ thống cho Admin theo nhiều tiêu chí lọc.
- **(b) Input & Nguồn cấp Input:** `teacherId`, `subjectId`, `status`, `fromUtc`, `toUtc`, `ct` từ `TutoringScheduleController.GetAdminSchedule` (`GET api/tutoring/schedule/admin`, dòng 26–33).
- **(c) Logic xử lý chi tiết:** Lọc `LichRanhGiaoVien` với `.AsNoTracking()`, trả danh sách `SlotDto`.
- **(d) Output & Nơi nhận Output:** `Task<List<SlotDto>>` trả về `TutoringScheduleController.GetAdminSchedule` -> Web `Admin\Controllers\TutoringController.cs`.

#### 20) `GetAdminBookingsAsync` (dòng 38)
`Task<List<BookingDto>> GetAdminBookingsAsync(int? teacherId = null, int? studentId = null, string? status = null, DateTime? fromUtc = null, DateTime? toUtc = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Tra cứu toàn bộ lượt đặt lịch 1-1 cho Admin.
- **(b) Input & Nguồn cấp Input:** `teacherId`, `studentId`, `status`, `fromUtc`, `toUtc`, `ct` từ `TutoringBookingsController.GetAdminBookings` (`GET api/tutoring/bookings/admin`, dòng 24–31).
- **(c) Logic xử lý chi tiết:** Lọc `DatLich` theo điều kiện truyền vào và map sang `BookingDto`.
- **(d) Output & Nơi nhận Output:** `Task<List<BookingDto>>` trả về `TutoringBookingsController.GetAdminBookings` -> Web `Admin\Controllers\TutoringController.cs`.

#### 21) `GetAdminSessionsAsync` (dòng 39)
`Task<List<SessionDto>> GetAdminSessionsAsync(int? maDatLich = null, int? teacherId = null, int? studentId = null, string? status = null, DateTime? fromUtc = null, DateTime? toUtc = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Tra cứu toàn bộ phiên học 1-1 trên hệ thống cho Admin.
- **(b) Input & Nguồn cấp Input:** `maDatLich`, `teacherId`, `studentId`, `status`, `fromUtc`, `toUtc`, `ct` từ `TutoringSessionsController.GetAdminSessions` (`GET api/tutoring/sessions/admin`, dòng 24–32).
- **(c) Logic xử lý chi tiết:** Lọc `PhienHoc1V1` theo tham số và map sang `SessionDto`.
- **(d) Output & Nơi nhận Output:** `Task<List<SessionDto>>` trả về `TutoringSessionsController.GetAdminSessions` -> Web `Admin\Controllers\TutoringController.cs`.

#### 22) `GetAdminReviewsAsync` (dòng 40)
`Task<List<ReviewDto>> GetAdminReviewsAsync(int? maDatLich = null, int? teacherId = null, int? studentId = null, int? minStars = null, int? maxStars = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Tra cứu toàn bộ đánh giá buổi học 1-1 trên hệ thống cho Admin.
- **(b) Input & Nguồn cấp Input:** `maDatLich`, `teacherId`, `studentId`, `minStars`, `maxStars`, `ct` từ `TutoringReviewsController.GetAdminReviews` (`GET api/tutoring/reviews/admin`, dòng 25–32).
- **(c) Logic xử lý chi tiết:** Lọc `DanhGia` theo mã đặt lịch, giáo viên, học sinh và khoảng sao, sắp xếp mới nhất trước.
- **(d) Output & Nơi nhận Output:** `Task<List<ReviewDto>>` trả về `TutoringReviewsController.GetAdminReviews` -> Web `Admin\Controllers\TutoringController.cs`.

---

### 4.2. Interface `ICancellationService` (dòng 43–51)

#### 1) `GetActivePolicyAsync` (dòng 45)
`Task<CancelPolicyDto> GetActivePolicyAsync(CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy chính sách hủy buổi đang có hiệu lực hiện tại.
- **(b) Input & Nguồn cấp Input:** `ct` từ `TutoringCancellationsController.GetActivePolicy` (`GET api/tutoring/cancellations/policy`, dòng 19–20).
- **(c) Logic xử lý chi tiết:** Truy vấn `ChinhSachHuys` có `TrangThai == true` mới nhất (fallback về mặc định 48h/100% nếu chưa có).
- **(d) Output & Nơi nhận Output:** `Task<CancelPolicyDto>` trả về `TutoringCancellationsController.GetActivePolicy`.

#### 2) `GetPolicyHistoryAsync` (dòng 46)
`Task<List<CancelPolicyDto>> GetPolicyHistoryAsync(CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy lịch sử tất cả các phiên bản chính sách hủy buổi.
- **(b) Input & Nguồn cấp Input:** `ct` từ `TutoringCancellationsController.GetPolicyHistory` (`GET api/tutoring/cancellations/admin/policies`, dòng 23–24).
- **(c) Logic xử lý chi tiết:** Truy vấn toàn bộ `ChinhSachHuys` sắp xếp theo thời gian/mã giảm dần.
- **(d) Output & Nơi nhận Output:** `Task<List<CancelPolicyDto>>` trả về `TutoringCancellationsController.GetPolicyHistory` -> Web `Admin\Controllers\ModerationController.cs`.

#### 3) `UpdatePolicyAsync` (dòng 47)
`Task<Tv4ServiceResult<CancelPolicyDto>> UpdatePolicyAsync(UpdateCancelPolicyRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Ban hành phiên bản chính sách hủy mới mà không ghi đè snapshot trên các `DatLich` đã đặt trước đó.
- **(b) Input & Nguồn cấp Input:** `UpdateCancelPolicyRequest`, `ct` từ `TutoringCancellationsController.UpdatePolicy` (`PUT api/tutoring/cancellations/admin/policy`, dòng 45–49).
- **(c) Logic xử lý chi tiết:** Kiểm tra hợp lệ tham số, vô hiệu hóa bản ghi đang active (`TrangThai = false`) và chèn bản ghi `ChinhSachHuy` mới với `TrangThai = true`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<CancelPolicyDto>>` trả về `TutoringCancellationsController.UpdatePolicy`.

#### 4) `RequestCancellationAsync` (dòng 48)
`Task<Tv4ServiceResult<CancellationDto>> RequestCancellationAsync(int maNguoiDung, string role, CreateCancellationRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Tạo yêu cầu hủy buổi học 1-1 cho học sinh hoặc giáo viên (tự động hoàn 100% nếu đúng hạn hoặc tạo yêu cầu chờ duyệt nếu trễ hạn).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `role` (`CurrentRole`), `CreateCancellationRequest`, `ct` từ `TutoringCancellationsController.RequestCancellation` (`POST api/tutoring/cancellations`, dòng 27–31).
- **(c) Logic xử lý chi tiết:** Kiểm tra đặt lịch hợp lệ, chưa nghiệm thu, chưa có yêu cầu hủy active; tính `DuDieuKienHoan` dựa trên snapshot `ChinhSachHuy` (hoặc giáo viên hủy), thực thi hoàn tiền ngay qua `IWalletService` nếu đủ điều kiện tự động hoặc lưu trạng thái `ChoDuyet`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<CancellationDto>>` trả về `TutoringCancellationsController.RequestCancellation`.

#### 5) `GetAllCancellationsAsync` (dòng 49)
`Task<List<CancellationDto>> GetAllCancellationsAsync(string? statusFilter = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách các yêu cầu hủy buổi cho Admin kiểm duyệt.
- **(b) Input & Nguồn cấp Input:** `statusFilter` (query `status`), `ct` từ `TutoringCancellationsController.GetAllForAdmin` (`GET api/tutoring/cancellations/admin`, dòng 34–35).
- **(c) Logic xử lý chi tiết:** Lọc `YeuCauHuyBuois` theo `TrangThaiYeuCauHuy` (nếu có) và map sang `CancellationDto`.
- **(d) Output & Nơi nhận Output:** `Task<List<CancellationDto>>` trả về `TutoringCancellationsController.GetAllForAdmin` -> Web `Admin\Controllers\ModerationController.cs`.

#### 6) `ReviewCancellationAsync` (dòng 50)
`Task<Tv4ServiceResult<CancellationDto>> ReviewCancellationAsync(int adminUserId, int maYeuCauHuy, ReviewCancellationRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Admin phê duyệt hoặc từ chối yêu cầu hủy buổi đang chờ duyệt.
- **(b) Input & Nguồn cấp Input:** `adminUserId`, `maYeuCauHuy`, `ReviewCancellationRequest`, `ct` từ `TutoringCancellationsController.ReviewCancellation` (`PUT api/tutoring/cancellations/admin/{id}/review`, dòng 38–42).
- **(c) Logic xử lý chi tiết:** Nếu `Approve == true`, cập nhật trạng thái đặt lịch/slot/phiên học và gọi `IWalletService.HoanTienHuyLichAsync` hoàn tiền từ escrow; nếu `false`, đặt `TuChoi` để buổi học tiếp tục hợp lệ.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<CancellationDto>>` trả về `TutoringCancellationsController.ReviewCancellation`.

---

## File 5: `DONET_Academy.Core\Interfaces\ICommunityService.cs`

- **Đường dẫn:** `DONET_Academy.Core\Interfaces\ICommunityService.cs` (24 dòng)
- **Tầng:** Core (`DONET_Academy.Core`) — Service Contracts
- **Khu vực chức năng:** Diễn đàn Cộng đồng, Bình luận, Vote 1 phiếu/người và Kiểm duyệt Vi phạm (Module 16 — TV4).
- **Lớp triển khai & DI:** Triển khai bởi `CommunityService` (`DONET_Academy.Infrastructure\Services\CommunityService.cs`, dòng 19), đăng ký Scoped tại `TeamModuleExtensions.AddTv4Module` (`DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs`, dòng 64).

### Interface `ICommunityService` (dòng 8–24)

#### 1) `GetPostsAsync` (dòng 10)
`Task<PagedResult<PostListItemDto>> GetPostsAsync(int? currentUserId, string? search = null, string sort = "newest", int page = 1, int pageSize = 10, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách bài đăng cộng đồng có phân trang, tìm kiếm, sắp xếp và gắn trạng thái vote/sở hữu của người dùng hiện tại.
- **(b) Input & Nguồn cấp Input:** `currentUserId` (`TryGetCurrentUserId()` — nullable vì `[AllowAnonymous]`), `search`, `sort`, `page`, `pageSize`, `ct` từ `CommunityController.GetPosts` (`GET api/community/posts`, dòng 19–26).
- **(c) Logic xử lý chi tiết:** Lọc các `BaiDang` chưa xóa ẩn (`!DaXoaAn && TrangThai`), tìm kiếm theo từ khóa, sắp xếp (`newest` / `top` / `views`...), phân trang về `PagedResult<PostListItemDto>`.
- **(d) Output & Nơi nhận Output:** `Task<PagedResult<PostListItemDto>>` trả về `CommunityController.GetPosts` -> Web `Student\Controllers\CommunityController.cs`.

#### 2) `GetPostDetailAsync` (dòng 11)
`Task<Tv4ServiceResult<PostDetailDto>> GetPostDetailAsync(int? currentUserId, int maBaiDang, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Xem chi tiết một bài đăng, tăng lượt xem và tải danh sách bình luận chưa bị ẩn.
- **(b) Input & Nguồn cấp Input:** `currentUserId` (nullable), `maBaiDang` (`id`), `ct` từ `CommunityController.GetPostDetail` (`GET api/community/posts/{id}`, dòng 28–33).
- **(c) Logic xử lý chi tiết:** Kiểm tra `BaiDang` tồn tại và chưa ẩn, tăng `LuotXem`, tải `BinhLuans` (`!DaXoaAn`) và trạng thái `Vote` của `currentUserId`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<PostDetailDto>>` trả về `CommunityController.GetPostDetail`.

#### 3) `CreatePostAsync` (dòng 12)
`Task<Tv4ServiceResult<PostListItemDto>> CreatePostAsync(int maNguoiDung, CreatePostRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Đăng một bài viết mới lên diễn đàn cộng đồng.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `CreatePostRequest`, `ct` từ `CommunityController.CreatePost` (`POST api/community/posts`, dòng 35–40).
- **(c) Logic xử lý chi tiết:** Validate dữ liệu, tạo entity `BaiDang`, lưu DB và trả về `PostListItemDto`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<PostListItemDto>>` trả về `CommunityController.CreatePost` (HTTP 201).

#### 4) `UpdatePostAsync` (dòng 13)
`Task<Tv4ServiceResult<PostDetailDto>> UpdatePostAsync(int maNguoiDung, bool isAdmin, int maBaiDang, UpdatePostRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Chỉnh sửa tiêu đề/nội dung bài đăng (chỉ chủ bài viết hoặc Admin).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `isAdmin`, `maBaiDang`, `UpdatePostRequest`, `ct` từ `CommunityController.UpdatePost` (`PUT api/community/posts/{id}`, dòng 42–47).
- **(c) Logic xử lý chi tiết:** Kiểm tra bài viết còn hoạt động, kiểm tra quyền tác giả hoặc `isAdmin`, cập nhật nội dung và lưu DB.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<PostDetailDto>>` trả về `CommunityController.UpdatePost`.

#### 5) `SoftDeletePostAsync` (dòng 14)
`Task<Tv4ServiceResult<bool>> SoftDeletePostAsync(int maNguoiDung, bool isAdmin, int maBaiDang, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Xóa mềm bài đăng (`DaXoaAn = true`).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `isAdmin`, `maBaiDang`, `ct` từ `CommunityController.SoftDeletePost` (`DELETE api/community/posts/{id}`, dòng 49–54).
- **(c) Logic xử lý chi tiết:** Kiểm tra tồn tại và quyền tác giả/Admin, cập nhật `DaXoaAn = true`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<bool>>` trả về `CommunityController.SoftDeletePost`.

#### 6) `AddCommentAsync` (dòng 16)
`Task<Tv4ServiceResult<CommentDto>> AddCommentAsync(int maNguoiDung, int maBaiDang, CreateCommentRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Thêm bình luận mới vào bài đăng.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `maBaiDang`, `CreateCommentRequest`, `ct` từ `CommunityController.AddComment` (`POST api/community/posts/{id}/comments`, dòng 56–61).
- **(c) Logic xử lý chi tiết:** Kiểm tra bài đăng còn hiệu lực, thêm `BinhLuan`, gửi thông báo cho tác giả bài viết (nếu khác người bình luận).
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<CommentDto>>` trả về `CommunityController.AddComment` (HTTP 201).

#### 7) `SoftDeleteCommentAsync` (dòng 17)
`Task<Tv4ServiceResult<bool>> SoftDeleteCommentAsync(int maNguoiDung, bool isAdmin, int maBinhLuan, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Xóa mềm bình luận (`DaXoaAn = true`).
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `isAdmin`, `maBinhLuan`, `ct` từ `CommunityController.SoftDeleteComment` (`DELETE api/community/comments/{id}`, dòng 63–68).
- **(c) Logic xử lý chi tiết:** Kiểm tra bình luận tồn tại, xác thực người viết hoặc Admin, cập nhật `DaXoaAn = true`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<bool>>` trả về `CommunityController.SoftDeleteComment`.

#### 8) `ToggleVoteAsync` (dòng 19)
`Task<Tv4ServiceResult<VoteResultDto>> ToggleVoteAsync(int maNguoiDung, int maBaiDang, VoteRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Thực hiện cơ chế vote 1 phiếu/người (thêm mới, đổi chiều hoặc bấm lại để hủy vote) và đồng bộ `BaiDang.DiemVote`.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `maBaiDang`, `VoteRequest` (`+1` / `-1` / `0`), `ct` từ `CommunityController.ToggleVote` (`POST api/community/posts/{id}/vote`, dòng 70–75).
- **(c) Logic xử lý chi tiết:** Dựa vào khóa chính kép `(MaBaiDang, MaNguoiDung)` của bảng `Vote` để thêm/cập nhật/xóa phiếu vote và tính lại tổng `DiemVote` trên `BaiDang`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<VoteResultDto>>` trả về `CommunityController.ToggleVote`.

#### 9) `CreateReportAsync` (dòng 21)
`Task<Tv4ServiceResult<ReportDto>> CreateReportAsync(int maNguoiDung, CreateReportRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Gửi báo cáo vi phạm đối với bài đăng, bình luận hoặc người dùng.
- **(b) Input & Nguồn cấp Input:** `maNguoiDung`, `CreateReportRequest`, `ct` từ `CommunityController.CreateReport` (`POST api/community/reports`, dòng 77–82).
- **(c) Logic xử lý chi tiết:** Kiểm tra `LoaiDoiTuong` (`BaiDang`/`BinhLuan`/`NguoiDung`), xác thực đối tượng tồn tại, chặn tự báo cáo chính mình, chặn báo cáo trùng lặp và lưu `BaoCaoViPham`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<ReportDto>>` trả về `CommunityController.CreateReport` (HTTP 201).

#### 10) `GetReportsForAdminAsync` (dòng 22)
`Task<List<ReportDto>> GetReportsForAdminAsync(string? statusFilter = null, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Lấy danh sách báo cáo vi phạm cho Admin kiểm duyệt.
- **(b) Input & Nguồn cấp Input:** `statusFilter` (`status`), `ct` từ `ModerationController.GetReports` (`GET api/moderation/reports`, dòng 13–15).
- **(c) Logic xử lý chi tiết:** Lọc `BaoCaoViPhams` theo trạng thái (nếu có) và trích xuất nội dung đối tượng bị báo cáo vào `ReportDto`.
- **(d) Output & Nơi nhận Output:** `Task<List<ReportDto>>` trả về `ModerationController.GetReports` -> Web `Admin\Controllers\ModerationController.cs`.

#### 11) `ResolveReportAsync` (dòng 23)
`Task<Tv4ServiceResult<ReportDto>> ResolveReportAsync(int adminUserId, int maBaoCao, ResolveReportRequest request, CancellationToken ct = default);`
- **(a) Nhiệm vụ:** Admin xử lý báo cáo vi phạm (bác bỏ hoặc xác nhận vi phạm để ẩn bài đăng/bình luận hoặc khóa tài khoản + hoàn tiền lịch học nếu đối tượng là giáo viên).
- **(b) Input & Nguồn cấp Input:** `adminUserId`, `maBaoCao`, `ResolveReportRequest`, `ct` từ `ModerationController.ResolveReport` (`PUT api/moderation/reports/{id}/resolve`, dòng 17–22).
- **(c) Logic xử lý chi tiết:** Kiểm tra báo cáo ở trạng thái `ChoXuLy`, thực thi ẩn nội dung hoặc khóa tài khoản trong transaction, cập nhật `TrangThai`, `AdminXuLy`, `GhiChuXuLy`, `DaXuLy`.
- **(d) Output & Nơi nhận Output:** `Task<Tv4ServiceResult<ReportDto>>` trả về `ModerationController.ResolveReport`.

---

## File 6: `DONET_Academy.Infrastructure\Configurations\Tv4TutoringCommunityConfiguration.cs`

- **Đường dẫn:** `DONET_Academy.Infrastructure\Configurations\Tv4TutoringCommunityConfiguration.cs` (160 dòng)
- **Tầng:** Infrastructure (`DONET_Academy.Infrastructure`) — EF Core Fluent API Configuration
- **Khu vực chức năng:** Cấu hình Fluent API (`IEntityTypeConfiguration<T>`) tách biệt cho toàn bộ 11 thực thể của TV4.
- **Đầu vào chung & Cơ chế nạp:**
  - Hàm `ApplicationDbContext.OnModelCreating(ModelBuilder builder)` (`DONET_Academy.Infrastructure\Data\ApplicationDbContext.cs`, dòng 76–80) gọi `builder.ApplyConfigurationsFromAssembly(typeof(ApplicationDbContext).Assembly);`.
  - EF Core tự động quét assembly `DONET_Academy.Infrastructure`, khởi tạo cả 11 class `*Configuration` và truyền `EntityTypeBuilder<T>` vào từng hàm `Configure(EntityTypeBuilder<T> builder)`.
  - **Lưu ý về CheckConstraint & RowVersion / Compound Keys:**
    - **CheckConstraint:** Trong file `Tv4TutoringCommunityConfiguration.cs` **không** khai báo `HasCheckConstraint(...)` nào ở cấp CSDL; các ràng buộc miền giá trị được kiểm soát qua DataAnnotations (`[Range(1, 5)]`, `[Range(-1, 1)]`, `[MaxLength]`, `[Required]`) và logic dịch vụ.
    - **Timestamp/RowVersion:** Thuộc tính `RowVersion` trên `LichRanhGiaoVien` (dòng 28–29) và `DatLich` (dòng 75) được đánh dấu `[Timestamp]` trong `TutoringEntities.cs`, đồng thời `ApplicationDbContext.OnModelCreating` (dòng 155) gọi bổ sung `builder.Entity<LichRanhGiaoVien>().Property(p => p.RowVersion).IsRowVersion();`.
    - **Quan hệ 1-1 & Khóa chính kép bổ sung tại `ApplicationDbContext.OnModelCreating`:** `Vote` được cấu hình khóa chính kép `HasKey(x => new { x.MaBaiDang, x.MaNguoiDung })` tại dòng 94; các quan hệ 1-1 (`DatLich` – `PhienHoc1V1` / `KhoanTamGiu` / `YeuCauHuyBuoi` / `DanhGia` và `YeuCauHuyBuoi` – `HoanTien`) được khai báo tường minh với `OnDelete(DeleteBehavior.Restrict)` tại dòng 123–146; độ chính xác tiền tệ `decimal(18, 0)` được áp dụng toàn cục tại dòng 158–164.
- **Đầu ra chung cho EF Core Schema/Migration:**
  - Được EF Core Design-time Tools biên dịch thành schema trong migration `DONET_Academy.Infrastructure\Migrations\20261205031512_InitialCreate_Full64Tables.cs` và snapshot `ApplicationDbContextModelSnapshot.cs` (cũng như kiểm chứng không có shadow FK trong `tests\TV1.ForeignKeys\Program.cs`).

### Phân tích từng class Configuration (11 bảng):

#### 1) `LichRanhGiaoVienConfiguration.Configure` (dòng 11–25)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<LichRanhGiaoVien> builder)` (dòng 13–24)
- **(a) Nhiệm vụ:** Cấu hình chỉ mục tìm kiếm lịch rảnh và các khóa ngoại của bảng `LichRanhGiaoVien`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<LichRanhGiaoVien>` do EF Core cung cấp khi chạy `ApplyConfigurationsFromAssembly` trong `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Composite Index `builder.HasIndex(x => new { x.MaHoSoGiaoVien, x.ThoiGianBatDau, x.TrangThai })` phục vụ tìm kiếm lịch rảnh theo giáo viên, thời gian và trạng thái.
  - Cấu hình FK `MaHoSoGiaoVien` -> `HoSoGiaoVien.LichRanhGiaoViens` với `DeleteBehavior.Restrict`.
  - Cấu hình FK `MaMonHoc` -> `MonHoc.LichRanhGiaoViens` với `DeleteBehavior.Restrict`.
  - *(CheckConstraint: không có; RowVersion: cấu hình via `[Timestamp]` + `ApplicationDbContext` dòng 155).*
- **(d) Output & Nơi nhận Output:** Cập nhật metadata model EF Core cho bảng `LichRanhGiaoVien`; sinh `IX_LichRanhGiaoVien_MaHoSoGiaoVien_ThoiGianBatDau_TrangThai`, `IX_LichRanhGiaoVien_MaMonHoc`, khóa ngoại Restrict và cột `rowversion` trong migration `20261205031512_InitialCreate_Full64Tables.cs` (dòng 924, 1973, 1978).

#### 2) `ChinhSachHuyConfiguration.Configure` (dòng 27–33)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<ChinhSachHuy> builder)` (dòng 29–32)
- **(a) Nhiệm vụ:** Cấu hình chỉ mục cho bảng `ChinhSachHuy`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<ChinhSachHuy>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Composite Index `builder.HasIndex(x => new { x.TrangThai, x.HieuLucTu })` để truy vấn nhanh phiên bản chính sách đang hiệu lực mới nhất.
  - *(Unique/FK/CheckConstraint/RowVersion: không cấu hình thêm trong lớp này).*
- **(d) Output & Nơi nhận Output:** Sinh index `IX_ChinhSachHuy_TrangThai_HieuLucTu` trên bảng `ChinhSachHuy` trong migration (dòng 115, 1783).

#### 3) `DatLichConfiguration.Configure` (dòng 35–59)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<DatLich> builder)` (dòng 37–58)
- **(a) Nhiệm vụ:** Cấu hình ràng buộc duy nhất 1 slot – tối đa 1 đặt lịch, chỉ mục lọc theo học sinh và toàn bộ khóa ngoại của `DatLich`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<DatLich>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Unique Index `builder.HasIndex(x => x.MaLichRanh).IsUnique()` (Phương án A chuẩn UML: chặn race condition đặt trùng 1 lịch rảnh ở tầng CSDL).
  - Cấu hình FK không navigation `NguoiHuy` -> `NguoiDung` với `DeleteBehavior.Restrict`.
  - Tạo Composite Index `builder.HasIndex(x => new { x.MaHoSoHocSinh, x.TrangThai })`.
  - Cấu hình FK `MaHoSoHocSinh` -> `HoSoHocSinh` (`WithMany()`, `Restrict`), `MaLichRanh` -> `LichRanhGiaoVien.DatLichs` (`Restrict`), `MaChinhSachHuy` -> `ChinhSachHuy.DatLichs` (`Restrict`).
  - *(CheckConstraint: không có; RowVersion: đánh dấu `[Timestamp]` trên `DatLich.RowVersion`).*
- **(d) Output & Nơi nhận Output:** Sinh `IX_DatLich_MaLichRanh` (`unique: true`), `IX_DatLich_MaHoSoHocSinh_TrangThai`, `IX_DatLich_MaChinhSachHuy`, `IX_DatLich_NguoiHuy` và 4 khóa ngoại `ReferentialAction.Restrict` trong migration (dòng 1290–1325, 1848–1864).

#### 4) `PhienHoc1V1Configuration.Configure` (dòng 61–68)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<PhienHoc1V1> builder)` (dòng 63–67)
- **(a) Nhiệm vụ:** Cấu hình chỉ mục duy nhất theo `MaDatLich` và chỉ mục tìm phòng cho `PhienHoc1V1`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<PhienHoc1V1>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Unique Index `builder.HasIndex(x => x.MaDatLich).IsUnique()` đảm bảo mỗi lượt đặt lịch chỉ có 1 phiên học 1-1.
  - Tạo Index `builder.HasIndex(x => x.MaPhong)`.
  - *(FK `MaDatLich` -> `DatLich` `Restrict` được cấu hình tại `ApplicationDbContext.cs` dòng 123–126; không có CheckConstraint/RowVersion).*
- **(d) Output & Nơi nhận Output:** Sinh `IX_PhienHoc1V1_MaDatLich` (`unique: true`), `IX_PhienHoc1V1_MaPhong` trong migration (dòng 1507, 2036, 2042).

#### 5) `YeuCauHuyBuoiConfiguration.Configure` (dòng 70–79)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<YeuCauHuyBuoi> builder)` (dòng 72–78)
- **(a) Nhiệm vụ:** Cấu hình chỉ mục và các khóa ngoại người hủy/người duyệt cho bảng `YeuCauHuyBuoi`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<YeuCauHuyBuoi>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Unique Index `builder.HasIndex(x => x.MaDatLich).IsUnique()` (mỗi đặt lịch chỉ có tối đa 1 bản ghi yêu cầu hủy).
  - Tạo Index `builder.HasIndex(x => x.TrangThai)` hỗ trợ Admin lọc yêu cầu chờ duyệt.
  - Cấu hình FK không navigation `MaNguoiDungHuy` -> `NguoiDung` (`Restrict`) và `NguoiDuyet` -> `NguoiDung` (`Restrict`).
  - *(FK 1-1 `MaDatLich` -> `DatLich` cấu hình thêm tại `ApplicationDbContext.cs` dòng 133–136; không có CheckConstraint/RowVersion).*
- **(d) Output & Nơi nhận Output:** Sinh `IX_YeuCauHuyBuoi_MaDatLich` (`unique: true`), `IX_YeuCauHuyBuoi_TrangThai`, `IX_YeuCauHuyBuoi_MaNguoiDungHuy`, `IX_YeuCauHuyBuoi_NguoiDuyet` và các FK `Restrict` trong migration (dòng 1535–1556, 2139–2155).

#### 6) `HoanTienConfiguration.Configure` (dòng 81–95)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<HoanTien> builder)` (dòng 83–94)
- **(a) Nhiệm vụ:** Đảm bảo tính duy nhất 1-1 giữa hoàn tiền với yêu cầu hủy và với giao dịch ví, tránh hoàn tiền trùng lặp.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<HoanTien>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Unique Index `builder.HasIndex(x => x.MaYeuCauHuy).IsUnique()`.
  - Tạo Filtered Unique Index `builder.HasIndex(x => x.MaGiaoDichVi).IsUnique().HasFilter("[MaGiaoDichVi] IS NOT NULL")` cho phép nhiều giá trị `NULL` nhưng không cho trùng ID giao dịch ví thực.
  - Cấu hình FK `MaGiaoDichVi` -> `GiaoDichVi.HoanTiens` với `DeleteBehavior.Restrict`.
  - *(FK 1-1 `MaYeuCauHuy` -> `YeuCauHuyBuoi` cấu hình tại `ApplicationDbContext.cs` dòng 143–146; không có CheckConstraint/RowVersion).*
- **(d) Output & Nơi nhận Output:** Sinh `IX_HoanTien_MaYeuCauHuy` (`unique: true`), `IX_HoanTien_MaGiaoDichVi` (`unique: true, filter: "[MaGiaoDichVi] IS NOT NULL"`) trong migration (dòng 1605, 1890, 1897).

#### 7) `DanhGiaConfiguration.Configure` (dòng 97–103)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<DanhGia> builder)` (dòng 99–102)
- **(a) Nhiệm vụ:** Ràng buộc mỗi lượt đặt lịch chỉ có tối đa một đánh giá.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<DanhGia>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Unique Index `builder.HasIndex(x => x.MaDatLich).IsUnique()`.
  - *(FK 1-1 `MaDatLich` -> `DatLich` cấu hình tại `ApplicationDbContext.cs` dòng 138–141; không có CheckConstraint/RowVersion).*
- **(d) Output & Nơi nhận Output:** Sinh `IX_DanhGia_MaDatLich` (`unique: true`) trong migration (dòng 1462, 1837).

#### 8) `BaiDangConfiguration.Configure` (dòng 105–115)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<BaiDang> builder)` (dòng 107–114)
- **(a) Nhiệm vụ:** Tối ưu truy vấn bảng tin diễn đàn theo cờ xóa ẩn & ngày đăng, đồng thời khóa xóa dây chuyền từ `NguoiDung`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<BaiDang>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Composite Index `builder.HasIndex(x => new { x.DaXoaAn, x.NgayDang })`.
  - Cấu hình FK `MaNguoiDung` -> `NguoiDung.BaiDangs` với `DeleteBehavior.Restrict`.
  - *(Không có Unique/CheckConstraint/RowVersion).*
- **(d) Output & Nơi nhận Output:** Sinh `IX_BaiDang_DaXoaAn_NgayDang`, `IX_BaiDang_MaNguoiDung` và FK `Restrict` trong migration (dòng 446, 1686, 1691).

#### 9) `BinhLuanConfiguration.Configure` (dòng 117–131)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<BinhLuan> builder)` (dòng 119–130)
- **(a) Nhiệm vụ:** Tối ưu tải bình luận hiển thị theo bài đăng và chặn cascade delete vòng lặp.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<BinhLuan>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Composite Index `builder.HasIndex(x => new { x.MaBaiDang, x.DaXoaAn })`.
  - Cấu hình FK `MaBaiDang` -> `BaiDang.BinhLuans` (`Restrict`).
  - Cấu hình FK `MaNguoiDung` -> `NguoiDung.BinhLuans` (`Restrict`).
- **(d) Output & Nơi nhận Output:** Sinh `IX_BinhLuan_MaBaiDang_DaXoaAn`, `IX_BinhLuan_MaNguoiDung` và 2 FK `Restrict` trong migration (dòng 785, 802, 1762, 1767).

#### 10) `VoteConfiguration.Configure` (dòng 133–146)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<Vote> builder)` (dòng 135–145)
- **(a) Nhiệm vụ:** Cấu hình 2 khóa ngoại từ `Vote` sang `BaiDang` và `NguoiDung` với hành vi `Restrict`.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<Vote>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Cấu hình FK `MaBaiDang` -> `BaiDang.Votes` (`Restrict`).
  - Cấu hình FK `MaNguoiDung` -> `NguoiDung.Votes` (`Restrict`).
  - *(Khóa chính kép `{ MaBaiDang, MaNguoiDung }` đảm bảo 1 phiếu/người/bài viết được cấu hình tại `ApplicationDbContext.cs` dòng 94).*
- **(d) Output & Nơi nhận Output:** Sinh bảng `Vote` với PK `(MaBaiDang, MaNguoiDung)`, `IX_Vote_MaNguoiDung` và 2 FK `Restrict` trong migration (dòng 814, 827, 2134).

#### 11) `BaoCaoViPhamConfiguration.Configure` (dòng 148–160)
- **Chữ ký:** `public void Configure(EntityTypeBuilder<BaoCaoViPham> builder)` (dòng 150–159)
- **(a) Nhiệm vụ:** Cấu hình chỉ mục hàng đợi kiểm duyệt, chỉ mục tra cứu báo cáo trùng và các khóa ngoại người báo cáo / admin xử lý.
- **(b) Input & Nguồn cấp Input:** `EntityTypeBuilder<BaoCaoViPham>` từ `ApplicationDbContext.OnModelCreating`.
- **(c) Logic xử lý chi tiết:**
  - Tạo Composite Index `builder.HasIndex(x => new { x.TrangThai, x.NgayTao })` cho màn hình Admin Moderation.
  - Tạo Composite Index `builder.HasIndex(x => new { x.MaNguoiDungBaoCao, x.LoaiDoiTuong, x.MaDoiTuong })` để phát hiện nhanh báo cáo trùng lặp.
  - Cấu hình FK không navigation `AdminXuLy` -> `NguoiDung` (`Restrict`).
  - Cấu hình FK `MaNguoiDungBaoCao` -> `NguoiDung.BaoCaoViPhams` (`Restrict`).
- **(d) Output & Nơi nhận Output:** Sinh `IX_BaoCaoViPham_TrangThai_NgayTao`, `IX_BaoCaoViPham_MaNguoiDungBaoCao_LoaiDoiTuong_MaDoiTuong`, `IX_BaoCaoViPham_AdminXuLy` và 2 FK `Restrict` trong migration (dòng 472, 1747–1757).

---

## File 7: `DONET_Academy.Backend\BackgroundJobs\SessionAutoCompletionService.cs`

- **Đường dẫn:** `DONET_Academy.Backend\BackgroundJobs\SessionAutoCompletionService.cs` (41 dòng)
- **Tầng:** Backend (`DONET_Academy.Backend`) — Hosted Background Worker (`BackgroundService`)
- **Khu vực chức năng:** Tiến trình chạy nền tự động quét và xử lý các phiên học 1-1 quá hạn/vắng mặt/đóng trình duyệt.
- **Đăng ký DI:** `services.AddHostedService<SessionAutoCompletionService>();` trong `TeamModuleExtensions.AddTv4Module` (`DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs`, dòng 66), được gọi từ `DONET_Academy.Backend\Program.cs` (dòng 56).
- **Primary Constructor (dòng 8–10):**
  `public sealed class SessionAutoCompletionService(IServiceScopeFactory scopeFactory, ILogger<SessionAutoCompletionService> logger) : BackgroundService`
  - Nhận `IServiceScopeFactory` (Singleton) để tạo DI scope mới cho mỗi chu kỳ quét nhằm phân giải `ITutoringService` (Scoped, gắn với `ApplicationDbContext` Scoped) một cách an toàn, tránh lỗi Captive Dependency.

### Phương thức `ExecuteAsync` (dòng 12–40)
- **Chữ ký đầy đủ:** `protected override async Task ExecuteAsync(CancellationToken stoppingToken)` (dòng 12–40)
- **(a) Nhiệm vụ:** Vòng lặp nền tự động kích hoạt cơ chế xử lý phiên học 1-1 theo chu kỳ cố định 15 giây trong suốt vòng đời host `DONET_Academy.Backend`.
- **(b) Input & Nguồn cấp Input:**
  - `stoppingToken` (`CancellationToken`): Host shutdown token do ASP.NET Core `BackgroundService` (`IHostedService.StopAsync`) cấp khi ứng dụng tắt.
  - `scopeFactory` (`IServiceScopeFactory`): Inject qua constructor từ DI container (`DONET_Academy.Backend\Program.cs`). Dùng để tạo `scope` và lấy `ITutoringService` (`TutoringService`).
  - `logger` (`ILogger<SessionAutoCompletionService>`): Inject qua constructor để ghi log thông tin và cảnh báo.
- **(c) Logic xử lý chi tiết:**
  1. **Trễ khởi động (dòng 15–16):** Đợi `TimeSpan.FromSeconds(10)` bằng `Task.Delay(..., stoppingToken)` để host/DB hoàn tất khởi tạo (`Tv1Seed.InitializeAsync`). Nếu bị hủy trong lúc đợi (`OperationCanceledException`), thoát hàm ngay (`return`).
  2. **Vòng lặp chu kỳ (dòng 18–39):** Lặp `while (!stoppingToken.IsCancellationRequested)`:
     - Trong khối `try` (dòng 20–27):
       - Tạo DI scope mới (`using var scope = scopeFactory.CreateScope();`).
       - Lấy dịch vụ `ITutoringService` (`scope.ServiceProvider.GetRequiredService<ITutoringService>()`).
       - Gọi `await tutoring.AutoCompleteOverdueSessionsAsync(stoppingToken);`.
       - Nếu số phiên được xử lý `completed > 0`, ghi log mức Information: `"Đã tự động xử lý {Count} phiên học 1-1."`.
     - **Xử lý dừng & ngoại lệ (dòng 28–35):**
       - `catch (OperationCanceledException)`: Thoát vòng lặp (`break`) êm đẹp khi ứng dụng shutdown.
       - `catch (Exception ex)`: Bắt mọi ngoại lệ runtime khác, ghi log mức Warning (`logger.LogWarning(ex, ...)`) nhưng **không** ném lỗi ra ngoài để worker không bị chết giữa chừng và vẫn chạy tiếp ở chu kỳ sau.
     - **Chu kỳ nghỉ (dòng 37–38):** Chờ `TimeSpan.FromSeconds(15)` với `stoppingToken`; nếu bị hủy (`OperationCanceledException`) thì `break` và kết thúc `ExecuteAsync`.
- **(d) Output & Nơi nhận Output:**
  - Trả về `Task` cho ASP.NET Core `BackgroundService` runtime quản lý vòng đời.
  - **Tác động đầu ra (Call Chain):** Mỗi chu kỳ 15 giây gọi trực tiếp vào `TutoringService.AutoCompleteOverdueSessionsAsync(stoppingToken)` (`DONET_Academy.Infrastructure\Services\TutoringService.cs`, dòng 1635–1884), thực thi lần lượt 5 lượt quét:
    - **Pass 0** (`TryPromoteExpiredUnloadAsync`, dòng 1886): Xử lý đóng tab quá 10 phút (`_UNLOAD=`).
    - **Pass 1** (`EvaluateInitial15MinNoShowForSessionAsync`, dòng 1954): Kiểm tra 3 kịch bản vắng mặt sau 15 phút đầu giờ.
    - **Pass 1A** (`AutoRefundTeacherLeaveViolationAsync`, dòng 2182): Xử lý giáo viên rời phòng >= 30 phút trước giờ kết thúc.
    - **Pass 1B** (`CompleteSessionInternalAsync`, dòng 1561): Tự động kết thúc & quyết toán nếu học sinh rời >= 15 phút trong khi giáo viên có mặt.
    - **Pass 2** (`CompleteSessionInternalAsync` hoặc `AutoRefundNoShowSessionAsync`, dòng 1860–1869): Xử lý các phiên quá hạn >= `ThoiGianKetThuc + 2 giờ`.
  - Qua các nhánh này, dữ liệu cập nhật xuống `ApplicationDbContext` (các bảng `PhienHoc1V1`, `DatLich`, `LichRanhGiaoVien`, `YeuCauHuyBuoi`), gọi sang TV5 `IWalletService` (`QuyetToanBuoiHocAsync` / `HoanTienHuyLichAsync`) và TV1 `INotificationService` / SignalR `NotificationHub`.


---

# PHẦN 2: PHÂN TÍCH CHI TIẾT `TutoringService.cs` (TẦNG INFRASTRUCTURE)

- **Đường dẫn tệp nguồn:** `D:\CODE programe\DOTNET Pj\DONET_Academy_Project\DONET_Academy.Infrastructure\Services\TutoringService.cs` (2.533 dòng)
- **Namespace:** `DONET_Academy.Infrastructure.Services`
- **Giao diện triển khai:** `DONET_Academy.Core.Interfaces.ITutoringService` (`DONET_Academy.Core/Interfaces/ITutoringService.cs`, L8–L41)
- **Đăng ký DI:** `services.AddScoped<ITutoringService, TutoringService>();` trong `TeamModuleExtensions.AddTv4Module` (`DONET_Academy.Backend/Extensions/TeamModuleExtensions.cs`, L62)
- **Tổng số hàm/phương thức phân tích:** **52 hàm** (1 Primary Constructor, 21 Public methods triển khai `ITutoringService`, 24 Private/Static helpers & mappers, 6 Private async business methods) + 1 cấu trúc record nội bộ `SessionSystemState`.

---

## 1. Tổng Quan Kiến Trúc, Phụ Thuộc & Cơ Chế Đồng Bộ

### 1.1. Các Dependency được Inject vào `TutoringService`
| Tham số / Trường | Interface / Lớp | Tệp khai báo / Cài đặt thực thi | Vai trò chính trong `TutoringService` |
|---|---|---|---|
| `db` | `ApplicationDbContext` | `DONET_Academy.Infrastructure/Data/ApplicationDbContext.cs` | Truy vấn/cập nhật EF Core (`HoSoGiaoViens`, `GiaoVien_MonHocs`, `MonHocs`, `LichRanhGiaoViens`, `DatLichs`, `PhienHoc1V1s`, `YeuCauHuyBuois`, `ChinhSachHuys`, `ChinhSachHoaHongs`, `DanhGias`, `HoSoHocSinhs`, `KhoanTamGius`, `ViTiens`, `GiaoDichVis`) và quản lý transaction quan hệ (`BeginTransactionAsync`). |
| `eligibilityService` | `ITeacherEligibilityService` | Interface: `DONET_Academy.Core/Interfaces/ITeacherEligibilityService.cs`<br>Impl: `DONET_Academy.Backend/Services/TeacherEligibilityService.cs` | Kiểm tra giáo viên có hồ sơ đã duyệt (`TrangThaiHoSoGiaoVien.DaDuyet`), môn học đã duyệt và tài khoản đang mở (`TrangThai == true`) thông qua `CanTeachAsync`. |
| `walletService` | `IWalletService` | Interface: `DONET_Academy.Core/Interfaces/IWalletService.cs`<br>Impl: `DONET_Academy.Infrastructure/Services/WalletService.cs` | Thực hiện ký quỹ (`TamGiuTienDatLichAsync`), quyết toán chia doanh thu (`QuyetToanBuoiHocAsync`) và hoàn tiền hủy/vi phạm (`HoanTienHuyLichAsync`). |
| `notificationService` | `INotificationService` | Interface: `DONET_Academy.Core/Interfaces/INotificationService.cs`<br>Impl: `DONET_Academy.Backend/Services/NotificationService.cs` | Ghi bảng `ThongBao` và đẩy realtime qua SignalR (`IHubContext<NotificationHub>` — group `NotificationHub.UserGroup(maNguoiDung)`, event `"NotificationReceived"`). |
| `logger` | `ILogger<TutoringService>` | `Microsoft.Extensions.Logging` | Ghi log cảnh báo/lỗi (xung đột concurrency, lỗi hoàn tiền, lỗi gửi thông báo, lỗi background pass). |

### 1.2. Các Nơi Gọi `ITutoringService` Trong Hệ Thống
| Tầng / Tệp gọi | Hàm gọi cụ thể | Hàm `TutoringService` được gọi |
|---|---|---|
| Backend API (`DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs`) | `GetTutors`, `GetMySchedule`, `GetAdminSchedule`, `CreateSlot`, `UpdateSlot`, `DeleteSlot` | `GetApprovedTutorsAsync`, `GetTeacherScheduleAsync`, `GetAdminSlotsAsync`, `CreateSlotAsync`, `UpdateSlotAsync`, `DeleteSlotAsync` |
| Backend API (`DONET_Academy.Backend/Controllers/Tv4/TutoringBookingsController.cs`) | `GetMyBookings`, `GetAdminBookings`, `GetSlotForBooking`, `BookSlot` | `GetMyBookingsAsync`, `GetAdminBookingsAsync`, `GetSlotForBookingAsync`, `BookSlotAsync` |
| Backend API (`DONET_Academy.Backend/Controllers/Tv4/TutoringSessionsController.cs`) | `GetMySessions`, `GetAdminSessions`, `GetSession`, `JoinSession`, `LeaveSession`, `KeepAliveSession`, `CompleteSession` | `GetMySessionsAsync`, `GetAdminSessionsAsync`, `GetSessionByIdAsync`, `JoinSessionAsync`, `LeaveSessionAsync`, `KeepAliveSessionAsync`, `CompleteSessionAsync` |
| Backend API (`DONET_Academy.Backend/Controllers/Tv4/TutoringReviewsController.cs`) | `CreateReview`, `GetTeacherReviews`, `GetAdminReviews` | `CreateReviewAsync`, `GetTeacherReviewsAsync`, `GetAdminReviewsAsync` |
| Backend Auth (`DONET_Academy.Backend/Controllers/AuthController.cs`) | `Logout` (`POST api/auth/logout`) | `HandleUserLoggedOutAsync` |
| Backend Worker (`DONET_Academy.Backend/BackgroundJobs/SessionAutoCompletionService.cs`) | `ExecuteAsync` (chạy định kỳ mỗi 15 giây) | `AutoCompleteOverdueSessionsAsync` |

### 1.3. Cơ Chế Khóa Tĩnh & System Tags Trong `GhiChuBuoiHoc`
- **Khóa đồng thời trong tiến trình (`static ConcurrentDictionary`):**
  - `_sessionLocks` (`L25`): `ConcurrentDictionary<int, SemaphoreSlim>` — khóa tuần tự theo `MaPhienHoc` cho mọi thao tác đọc/ghi trạng thái phiên học (`JoinSessionAsync`, `LeaveSessionAsync`, `KeepAliveSessionAsync`, `HandleUserLoggedOutAsync`, `CompleteSessionAsync`, các Pass của `AutoCompleteOverdueSessionsAsync`).
  - `_slotLocks` (`L26`): `ConcurrentDictionary<int, SemaphoreSlim>` — khóa tuần tự theo `MaLichRanh` cho thao tác sửa/xóa/đặt lịch (`UpdateSlotAsync`, `DeleteSlotAsync`, `BookSlotAsync`).
- **Biểu thức chính quy & Tag trạng thái nhúng trong `PhienHoc1V1.GhiChuBuoiHoc` (`L34–L41`):**
  - `[SYS:HS_ROI=yyyyMMdd'T'HHmmss'Z']` (`StudentLeaveTagRegex`): thời điểm học sinh chủ động rời phòng hoặc bị nâng cấp từ unload/logout.
  - `[SYS:GV_ROI=yyyyMMdd'T'HHmmss'Z']` (`TeacherLeaveTagRegex`): thời điểm giáo viên tạm rời phòng hoặc bị nâng cấp từ unload/logout.
  - `[SYS:HS_UNLOAD=yyyyMMdd'T'HHmmss'Z']` (`StudentUnloadTagRegex`): thời điểm học sinh đóng tab/mất kết nối (`pagehide` với `mode=unload`).
  - `[SYS:GV_UNLOAD=yyyyMMdd'T'HHmmss'Z']` (`TeacherUnloadTagRegex`): thời điểm giáo viên đóng tab/mất kết nối (`pagehide` với `mode=unload`).
  - `[SYS:HS_ABSENT=1]` (`StudentAbsentTagRegex`): đánh dấu học sinh vắng mặt (sau 10 phút đóng web chưa quay lại hoặc logout khi đang trong ca).
  - `[SYS:GV_ABSENT=1]` (`TeacherAbsentTagRegex`): đánh dấu giáo viên vắng mặt (sau 10 phút đóng web chưa quay lại hoặc logout khi đang trong ca).
  - `[SYS:STARTED_OK=1]` (`StartedOkTagRegex`): đánh dấu đã qua kiểm tra 15 phút đầu giờ thành công (cả 2 đều có mặt).
  - `AnyLeaveTagRegex` (`\s*\[SYS:[^\]]*\]\s*`): regex loại bỏ toàn bộ system tags để trả về ghi chú sạch cho người dùng.
- **Record nội bộ `SessionSystemState` (`L43–L50`):**
  ```csharp
  private sealed record SessionSystemState(
      DateTime? StudentLeaveUtc,
      DateTime? TeacherLeaveUtc,
      DateTime? StudentUnloadUtc,
      DateTime? TeacherUnloadUtc,
      bool StudentAbsent,
      bool TeacherAbsent,
      bool StartedOk);
  ```

---

## 2. Phân Tích Chi Tiết Từng Hàm (52 Hàm)

### Nhóm A: Constructor & Semaphore Lock Helpers (`L18–L32`)

#### Hàm 1: `TutoringService` (Primary Constructor)
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (`public sealed class TutoringService(...) : ITutoringService`)
   - Vị trí: `L18–L23`
   - Chữ ký:
     ```csharp
     public TutoringService(
         ApplicationDbContext db,
         ITeacherEligibilityService eligibilityService,
         IWalletService walletService,
         INotificationService notificationService,
         ILogger<TutoringService> logger)
     ```
2. **Nhiệm vụ:** Khởi tạo thể hiện `TutoringService` (Scoped lifetime) và tiêm các dependency cốt lõi phục vụ nghiệp vụ gia sư 1-1.
3. **Input & Nguồn cung cấp Input:**
   - `db`, `eligibilityService`, `walletService`, `notificationService`, `logger`: do ASP.NET Core DI Container tự động resolve theo cấu hình trong `TeamModuleExtensions.AddTv4Module` (`DONET_Academy.Backend/Extensions/TeamModuleExtensions.cs`, L62), `AddTv1Module` (L23–L24) và `AddTv5Module` (L72).
4. **Logic xử lý chi tiết:** Lưu giữ các tham chiếu primary constructor parameter trong phạm vi lớp để mọi phương thức thành viên sử dụng; không có logic xử lý thêm trong thân constructor.
5. **Output & Nơi nhận Output:**
   - Trả về instance `ITutoringService` cho `TutoringScheduleController`, `TutoringBookingsController`, `TutoringSessionsController`, `TutoringReviewsController`, `AuthController`, và `SessionAutoCompletionService` (qua `IServiceScopeFactory`).
   - Hàm bên ngoài được gọi: Không có.

---

#### Hàm 2: `GetSessionLock`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L28–L29`
   - Chữ ký: `private static SemaphoreSlim GetSessionLock(int maPhienHoc)`
2. **Nhiệm vụ:** Lấy hoặc khởi tạo `SemaphoreSlim(1, 1)` gắn với từng `MaPhienHoc` để tuần tự hóa các thao tác thay đổi trạng thái phiên học.
3. **Input & Nguồn cung cấp Input:**
   - `maPhienHoc` (`int`): truyền từ `JoinSessionAsync` (`L1076`), `LeaveSessionAsync` (`L1244`), `KeepAliveSessionAsync` (`L1354`), `HandleUserLoggedOutAsync` (`L1417`), `CompleteSessionAsync` (`L1502`), `AutoCompleteOverdueSessionsAsync` (`L1655`, `L1694`, `L1741`, `L1786`, `L1842`).
4. **Logic xử lý chi tiết:** Gọi `_sessionLocks.GetOrAdd(maPhienHoc, static _ => new SemaphoreSlim(1, 1))` đảm bảo mỗi phiên học chỉ có 1 luồng xử lý tại một thời điểm trong cùng process.
5. **Output & Nơi nhận Output:**
   - Trả về `SemaphoreSlim` cho các hàm gọi bên trong `TutoringService` thực hiện `WaitAsync(ct)` và `Release()`.
   - Hàm bên ngoài được gọi: `ConcurrentDictionary<int, SemaphoreSlim>.GetOrAdd`.

---

#### Hàm 3: `GetSlotLock`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L31–L32`
   - Chữ ký: `private static SemaphoreSlim GetSlotLock(int maLichRanh)`
2. **Nhiệm vụ:** Lấy hoặc khởi tạo `SemaphoreSlim(1, 1)` gắn với từng `MaLichRanh` để chống xung đột cập nhật/xóa/đặt lịch đồng thời.
3. **Input & Nguồn cung cấp Input:**
   - `maLichRanh` (`int`): truyền từ `UpdateSlotAsync` (`L478`), `DeleteSlotAsync` (`L558`), `BookSlotAsync` (`L620`).
4. **Logic xử lý chi tiết:** Gọi `_slotLocks.GetOrAdd(maLichRanh, static _ => new SemaphoreSlim(1, 1))`.
5. **Output & Nơi nhận Output:**
   - Trả về `SemaphoreSlim` cho `UpdateSlotAsync`, `DeleteSlotAsync`, `BookSlotAsync`.
   - Hàm bên ngoài được gọi: `ConcurrentDictionary<int, SemaphoreSlim>.GetOrAdd`.

---

### Nhóm B: Private Static Helpers, Timezone & System-Tag Parsers (`L52–L159`)

#### Hàm 4: `NextRowVersion`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L52`
   - Chữ ký: `private static byte[] NextRowVersion()`
2. **Nhiệm vụ:** Sinh giá trị `RowVersion` 8 byte giả lập cho chế độ không dùng DB quan hệ (ví dụ EF Core InMemoryDemo), vì InMemory provider không tự tăng cột `rowversion`/`timestamp` như SQL Server.
3. **Input & Nguồn cung cấp Input:** Không có tham số. Được gọi từ `CreateSlotAsync` (`L461`), `UpdateSlotAsync` (`L536`), `BookSlotAsync` (`L693`), `RollbackInMemoryBookingAsync` (`L856`), `JoinSessionAsync` (`L1208`), `CompleteSessionInternalAsync` (`L1600`), `AutoRefundNoShowSessionAsync` (`L2129`), `AutoRefundTeacherLeaveViolationAsync` (`L2314`), `CreateReviewAsync` (`L2406`).
4. **Logic xử lý chi tiết:** Tạo `Guid.NewGuid().ToByteArray()`, lấy 8 byte đầu bằng `.Take(8).ToArray()`.
5. **Output & Nơi nhận Output:**
   - Trả về `byte[]` dài 8 byte gán vào `LichRanhGiaoVien.RowVersion` hoặc `HoSoGiaoVien.RowVersion` khi `!db.Database.IsRelational()`.
   - Hàm bên ngoài được gọi: `Guid.NewGuid()`.

---

#### Hàm 5: `AsUtc(DateTime dt)`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L54–L55`
   - Chữ ký: `private static DateTime AsUtc(DateTime dt)`
2. **Nhiệm vụ:** Gắn nhãn `DateTimeKind.Utc` cho giá trị `DateTime` (giữ nguyên giá trị giờ, không cộng/trừ offset nếu đang là `Unspecified` khi đọc từ DB) để JSON serializer xuất hậu tố `Z` chuẩn ISO-8601.
3. **Input & Nguồn cung cấp Input:**
   - `dt` (`DateTime`): lấy từ các cột thời gian trong DB hoặc được gọi từ `AsUtc(DateTime?)` (`L58`), `MapSlot` (`L200–L201`), `MapBooking` (`L219–L222`), `MapSession` (`L257–L258`), `MapReview` (`L290`), `GetApprovedTutorsAsync` (`L360–L361`), `GetSlotForBookingAsync` (`L612`), `JoinSessionAsync` (`L1113`, `L1115`, `L1135`), `LeaveSessionAsync` (`L1276`, `L1314`), `HandleUserLoggedOutAsync` (`L1430`), `CompleteSessionAsync` (`L1529`), `AutoCompleteOverdueSessionsAsync` (`L1739`, `L1852`), `TryPromoteExpiredUnloadAsync` (`L1892`, `L1895–L1896`), `EvaluateInitial15MinNoShowForSessionAsync` (`L1966`), `AutoRefundTeacherLeaveViolationAsync` (`L2207`, `L2215–L2216`).
4. **Logic xử lý chi tiết:** Nếu `dt.Kind == DateTimeKind.Utc` thì trả về `dt`; ngược lại gọi `DateTime.SpecifyKind(dt, DateTimeKind.Utc)`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime` có `Kind == DateTimeKind.Utc` cho các phép so sánh thời gian UTC và các mapper DTO.
   - Hàm bên ngoài được gọi: `DateTime.SpecifyKind`.

---

#### Hàm 6: `AsUtc(DateTime? dt)`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L57–L58`
   - Chữ ký: `private static DateTime? AsUtc(DateTime? dt)`
2. **Nhiệm vụ:** Phiên bản nullable của `AsUtc(DateTime)`, giữ nguyên `null` nếu đầu vào là `null`.
3. **Input & Nguồn cung cấp Input:**
   - `dt` (`DateTime?`): gọi từ `MapSession` (`L260–L263` cho `GioVaoHocSinh`, `GioVaoGiaoVien`, `ThoiGianVaoThucTe`, `KetThucThucTe`) và `MapReview` (`L294` cho `slot?.ThoiGianBatDau`).
4. **Logic xử lý chi tiết:** Kiểm tra `dt.HasValue ? AsUtc(dt.Value) : null`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime?` có `Kind == DateTimeKind.Utc` hoặc `null` cho `SessionDto` và `ReviewDto`.
   - Hàm bên ngoài được gọi: `AsUtc(DateTime)` (nội bộ).

---

#### Hàm 7: `ParseLeaveTag`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L60–L73`
   - Chữ ký: `private static DateTime? ParseLeaveTag(string? note, Regex regex)`
2. **Nhiệm vụ:** Trích xuất và phân tích mốc thời gian UTC từ một system tag thời gian (như `HS_ROI`, `GV_ROI`, `HS_UNLOAD`, `GV_UNLOAD`) trong `PhienHoc1V1.GhiChuBuoiHoc`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): trường `PhienHoc1V1.GhiChuBuoiHoc`.
   - `regex` (`Regex`): một trong 4 regex tĩnh (`StudentLeaveTagRegex`, `TeacherLeaveTagRegex`, `StudentUnloadTagRegex`, `TeacherUnloadTagRegex`).
   - Nguồn gọi: `ParseStudentLeaveTime` (`L75`), `ParseTeacherLeaveTime` (`L77`), `ParseSystemState` (`L80–L83`).
4. **Logic xử lý chi tiết:**
   - Nếu `string.IsNullOrWhiteSpace(note)` trả về `null`.
   - Khớp `regex.Match(note)`; nếu `!match.Success` trả về `null`.
   - Parse `match.Groups[1].Value` theo format chính xác `"yyyyMMdd'T'HHmmss'Z'"` với `CultureInfo.InvariantCulture` và `DateTimeStyles.AssumeUniversal | DateTimeStyles.AdjustToUniversal`.
   - Thành công thì bọc `DateTime.SpecifyKind(dt, DateTimeKind.Utc)`, thất bại trả về `null`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime?` (UTC) cho `ParseStudentLeaveTime`, `ParseTeacherLeaveTime`, `ParseSystemState`.
   - Hàm bên ngoài được gọi: `Regex.Match`, `DateTime.TryParseExact`.

---

#### Hàm 8: `ParseStudentLeaveTime`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L75`
   - Chữ ký: `private static DateTime? ParseStudentLeaveTime(string? note)`
2. **Nhiệm vụ:** Lấy mốc thời gian UTC học sinh rời phòng từ tag `[SYS:HS_ROI=...]`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `AutoCompleteOverdueSessionsAsync` (`L1783` — Pass 1B).
4. **Logic xử lý chi tiết:** Ủy quyền `ParseLeaveTag(note, StudentLeaveTagRegex)`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime?` (UTC) cho nhánh kiểm tra quá 15 phút học sinh rời phòng trong `AutoCompleteOverdueSessionsAsync`.
   - Hàm bên ngoài được gọi: `ParseLeaveTag` (nội bộ).

---

#### Hàm 9: `ParseTeacherLeaveTime`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L77`
   - Chữ ký: `private static DateTime? ParseTeacherLeaveTime(string? note)`
2. **Nhiệm vụ:** Lấy mốc thời gian UTC giáo viên tạm rời phòng từ tag `[SYS:GV_ROI=...]`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `CompleteSessionAsync` (`L1537`), `AutoCompleteOverdueSessionsAsync` (`L1737` Pass 1A, `L1780` Pass 1B), `AutoRefundTeacherLeaveViolationAsync` (`L2195`).
4. **Logic xử lý chi tiết:** Ủy quyền `ParseLeaveTag(note, TeacherLeaveTagRegex)`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime?` (UTC) cho các hàm kiểm tra vi phạm/trạng thái rời phòng của giáo viên.
   - Hàm bên ngoài được gọi: `ParseLeaveTag` (nội bộ).

---

#### Hàm 10: `ParseSystemState`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L79–L86`
   - Chữ ký: `private static SessionSystemState ParseSystemState(string? note)`
2. **Nhiệm vụ:** Giải mã toàn bộ các system tags trong `PhienHoc1V1.GhiChuBuoiHoc` thành đối tượng `SessionSystemState`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `WithLeaveTags` (`L129`), `MapSession` (`L240`), `JoinSessionAsync` (`L1128`), `LeaveSessionAsync` (`L1266`), `KeepAliveSessionAsync` (`L1370`), `HandleUserLoggedOutAsync` (`L1439`), `AutoCompleteOverdueSessionsAsync` (`L1796`, `L1854`), `TryPromoteExpiredUnloadAsync` (`L1890`), `EvaluateInitial15MinNoShowForSessionAsync` (`L1969`), `AutoRefundNoShowSessionAsync` (`L2019`).
4. **Logic xử lý chi tiết:**
   - Parse 4 mốc thời gian bằng `ParseLeaveTag` cho `StudentLeaveTagRegex`, `TeacherLeaveTagRegex`, `StudentUnloadTagRegex`, `TeacherUnloadTagRegex`.
   - Kiểm tra sự tồn tại của `[SYS:HS_ABSENT=1]`, `[SYS:GV_ABSENT=1]`, `[SYS:STARTED_OK=1]` bằng `Regex.IsMatch` nếu `note` không rỗng/khoảng trắng.
5. **Output & Nơi nhận Output:**
   - Trả về `SessionSystemState` cho các luồng xử lý phòng học và mapper `MapSession`.
   - Hàm bên ngoài được gọi: `ParseLeaveTag` (nội bộ), `Regex.IsMatch`.

---

#### Hàm 11: `StripSystemTags`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L88–L93`
   - Chữ ký: `private static string? StripSystemTags(string? note)`
2. **Nhiệm vụ:** Loại bỏ toàn bộ tag `[SYS:...]` khỏi `GhiChuBuoiHoc` để lấy phần ghi chú thuần do người dùng/hệ thống hiển thị.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `WithSystemState` (`L97`), `MapSession` (`L248`), `GetSessionByIdAsync` (`L1063`), `JoinSessionAsync` (`L1086`), `CompleteSessionInternalAsync` (`L1594`), `AutoRefundNoShowSessionAsync` (`L2133`), `AutoRefundTeacherLeaveViolationAsync` (`L2317`).
4. **Logic xử lý chi tiết:**
   - Nếu `string.IsNullOrWhiteSpace(note)` trả về `null`.
   - Thay thế mọi chuỗi khớp `AnyLeaveTagRegex` bằng `" "` rồi `.Trim()`.
   - Nếu kết quả rỗng/khoảng trắng trả về `null`, ngược lại trả về chuỗi sạch.
5. **Output & Nơi nhận Output:**
   - Trả về `string?` (ghi chú không chứa tag nội bộ) để hiển thị ra `SessionDto.GhiChuBuoiHoc`, thông báo lỗi phòng bị hủy, hoặc lưu ghi chú cuối khi đóng ca.
   - Hàm bên ngoài được gọi: `Regex.Replace`.

---

#### Hàm 12: `WithSystemState`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L95–L125`
   - Chữ ký: `private static string? WithSystemState(string? note, SessionSystemState state)`
2. **Nhiệm vụ:** Tuần tự hóa lại `SessionSystemState` thành các tag `[SYS:...]` và ghép với phần ghi chú sạch hiện có, đảm bảo tổng độ dài không vượt quá giới hạn cột `500` ký tự của `PhienHoc1V1.GhiChuBuoiHoc`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): ghi chú hiện tại của phiên học.
   - `state` (`SessionSystemState`): trạng thái mới cần ghi.
   - Nguồn gọi: `WithLeaveTags` (`L130`), `JoinSessionAsync` (`L1157`, `L1192`), `LeaveSessionAsync` (`L1282`, `L1292`, `L1320`, `L1330`), `KeepAliveSessionAsync` (`L1379`), `HandleUserLoggedOutAsync` (`L1445`, `L1467`), `TryPromoteExpiredUnloadAsync` (`L1931`), `EvaluateInitial15MinNoShowForSessionAsync` (`L1977`).
4. **Logic xử lý chi tiết:**
   - Gọi `StripSystemTags(note)` để lấy `clean`.
   - Khởi tạo `List<string>(7)` và lần lượt thêm tag nếu có giá trị (chuyển các mốc thời gian sang UTC format `yyyyMMdd'T'HHmmss'Z'`): `HS_ROI`, `GV_ROI`, `HS_UNLOAD`, `GV_UNLOAD`, `HS_ABSENT=1`, `GV_ABSENT=1`, `STARTED_OK=1`.
   - Nếu `tags.Count == 0` trả về `clean`.
   - Nối `tagBlock = string.Join(" ", tags)`. Nếu `clean` rỗng trả về `tagBlock`.
   - Giới hạn `const int maxLen = 500;`: tính `maxCleanLen = maxLen - 1 - tagBlock.Length`. Nếu `clean.Length > maxCleanLen`, cắt bớt `clean` về tối đa `Math.Max(0, maxCleanLen)` ký tự và `.TrimEnd()`.
   - Trả về `tagBlock` nếu `clean` sau cắt bị rỗng, ngược lại trả về `"{clean} {tagBlock}"`.
5. **Output & Nơi nhận Output:**
   - Trả về `string?` (<= 500 ký tự) gán trực tiếp vào `session.GhiChuBuoiHoc` trước `db.SaveChangesAsync`.
   - Hàm bên ngoài được gọi: `StripSystemTags` (nội bộ).

---

#### Hàm 13: `WithLeaveTags`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L127–L135`
   - Chữ ký: `private static string? WithLeaveTags(string? note, DateTime? studentLeaveUtc, DateTime? teacherLeaveUtc)`
2. **Nhiệm vụ:** Helper cập nhật nhanh cặp tag rời phòng `StudentLeaveUtc` và `TeacherLeaveUtc` trong khi vẫn giữ nguyên các cờ/tag khác trong `SessionSystemState`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`), `studentLeaveUtc` (`DateTime?`), `teacherLeaveUtc` (`DateTime?`). (Helper nội bộ giữ tính tương thích; hiện các luồng trong class gọi trực tiếp `WithSystemState` với `ParseSystemState`).
4. **Logic xử lý chi tiết:** Đọc `current = ParseSystemState(note)`, tạo bản sao `with { StudentLeaveUtc = studentLeaveUtc, TeacherLeaveUtc = teacherLeaveUtc }` và gọi `WithSystemState(note, ...)`.
5. **Output & Nơi nhận Output:**
   - Trả về `string?` đã cập nhật tag.
   - Hàm bên ngoài được gọi: `ParseSystemState`, `WithSystemState` (đều nội bộ).

---

#### Hàm 14: `BuoiTrongNgay`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L137–L142`
   - Chữ ký: `private static string BuoiTrongNgay(DateTime vnTime)`
2. **Nhiệm vụ:** Phân loại buổi trong ngày theo giờ Việt Nam (`< 12` là `"Sáng"`, `< 18` là `"Chiều"`, còn lại là `"Tối"`) để hiển thị tự nhiên trong nội dung thông báo.
3. **Input & Nguồn cung cấp Input:**
   - `vnTime` (`DateTime`): truyền từ `BookSlotAsync` (`L742`, tính từ `slot.ThoiGianBatDau.AddHours(7)`).
4. **Logic xử lý chi tiết:** `switch` trên `vnTime.Hour`.
5. **Output & Nơi nhận Output:**
   - Trả về chuỗi `"Sáng"`, `"Chiều"`, hoặc `"Tối"` chèn vào thông báo gửi học sinh và giáo viên khi đặt lịch.
   - Hàm bên ngoài được gọi: Không có.

---

#### Hàm 15: `NormalizeToUtc`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L144–L149`
   - Chữ ký: `private static DateTime NormalizeToUtc(DateTime dt)`
2. **Nhiệm vụ:** Chuẩn hóa thời gian đầu vào khi giáo viên tạo/cập nhật khung giờ rảnh về UTC; nếu là `DateTimeKind.Unspecified` thì hiểu là giờ Việt Nam (`UTC+7`) và trừ 7 giờ.
3. **Input & Nguồn cung cấp Input:**
   - `dt` (`DateTime`): truyền từ `CreateSlotAsync` (`L434–L435`) và `UpdateSlotAsync` (`L513–L514`) với dữ liệu xuất phát từ `ScheduleController.Create` / `ScheduleController.Update` (`DONET_Academy.Web/Areas/Teacher/Controllers/ScheduleController.cs`, L28, L40 — cố ý gắn `DateTimeKind.Unspecified` từ `<input type="datetime-local">`).
4. **Logic xử lý chi tiết:**
   - `DateTimeKind.Utc` -> giữ nguyên `dt`.
   - `DateTimeKind.Local` -> `dt.ToUniversalTime()`.
   - Mặc định (`Unspecified`) -> `DateTime.SpecifyKind(dt.AddHours(-7), DateTimeKind.Utc)`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime` (UTC) để kiểm tra hợp lệ và lưu vào `LichRanhGiaoVien.ThoiGianBatDau` / `ThoiGianKetThuc`.
   - Hàm bên ngoài được gọi: `DateTime.SpecifyKind`.

---

#### Hàm 16: `ToUtcFilter`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L151–L156`
   - Chữ ký: `private static DateTime ToUtcFilter(DateTime dt)`
2. **Nhiệm vụ:** Chuẩn hóa tham số lọc thời gian (`fromUtc`, `toUtc`) cho các truy vấn Admin; nếu `Unspecified` thì gắn trực tiếp `DateTimeKind.Utc` (không trừ 7 giờ vì Web Admin đã quy đổi VN -> UTC trước khi gửi query string).
3. **Input & Nguồn cung cấp Input:**
   - `dt` (`DateTime`): truyền từ `GetAdminSlotsAsync` (`L936`, `L941`), `GetAdminBookingsAsync` (`L983`, `L988`), `GetAdminSessionsAsync` (`L1026`, `L1031`), xuất phát từ `TutoringController.ToVnDayStartUtc` / `ToVnDayEndUtc` (`DONET_Academy.Web/Areas/Admin/Controllers/TutoringController.cs`, L204–L212).
4. **Logic xử lý chi tiết:** `Utc` -> giữ nguyên; `Local` -> `.ToUniversalTime()`; `Unspecified` -> `DateTime.SpecifyKind(dt, DateTimeKind.Utc)`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime` (UTC) dùng cho điều kiện `>=` / `<=` trong LINQ query.
   - Hàm bên ngoài được gọi: `DateTime.SpecifyKind`.

---

#### Hàm 17: `EncodeRowVersion`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L158–L159`
   - Chữ ký: `private static string? EncodeRowVersion(byte[]? rowVersion)`
2. **Nhiệm vụ:** Chuyển mảng byte `RowVersion` sang chuỗi Base64 để truyền lên UI làm token Optimistic Concurrency.
3. **Input & Nguồn cung cấp Input:**
   - `rowVersion` (`byte[]?`): từ `LichRanhGiaoVien.RowVersion`, gọi từ `MapSlot` (`L204`) và `GetApprovedTutorsAsync` (`L364`).
4. **Logic xử lý chi tiết:** Nếu `rowVersion is { Length: > 0 }` trả về `Convert.ToBase64String(rowVersion)`, ngược lại trả về `null`.
5. **Output & Nơi nhận Output:**
   - Trả về `string?` gán vào `SlotDto.RowVersionBase64`.
   - Hàm bên ngoài được gọi: `Convert.ToBase64String`.

---

### Nhóm C: Private Async Helpers & DTO Mappers (`L161–L295`)

#### Hàm 18: `GetActiveCommissionRateAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L161–L172`
   - Chữ ký: `private async Task<double> GetActiveCommissionRateAsync(CancellationToken ct = default)`
2. **Nhiệm vụ:** Truy vấn tỉ lệ hoa hồng sàn (`TiLeSanNhan`) đang có hiệu lực từ bảng `ChinhSachHoaHongs` (mặc định `0.20` tức 20% nếu chưa có bản ghi cấu hình).
3. **Input & Nguồn cung cấp Input:**
   - `ct` (`CancellationToken`): truyền từ `GetMySessionsAsync` (`L909`), `GetAdminSessionsAsync` (`L1039`), `GetSessionByIdAsync` (`L1070`), `JoinSessionAsync` (`L1105`, `L1233`), `LeaveSessionAsync` (`L1267`), `KeepAliveSessionAsync` (`L1384`), `CompleteSessionInternalAsync` (`L1623`).
4. **Logic xử lý chi tiết:**
   - Lấy `now = DateTime.UtcNow`.
   - Truy vấn `db.ChinhSachHoaHongs.AsNoTracking()` lọc `HieuLuc && NgayApDung <= now && (HieuLucDen == null || HieuLucDen > now)`.
   - Sắp xếp giảm dần theo `NgayApDung`, sau đó giảm dần theo `MaChinhSachHoaHong`, lấy `FirstOrDefaultAsync(ct)`.
   - Trả về `policy?.TiLeSanNhan ?? 0.20`.
5. **Output & Nơi nhận Output:**
   - Trả về `double` (ví dụ `0.20`) truyền vào `MapSession` để gán `SessionDto.TiLeSanNhan` (UI phòng học dùng để tính % giáo viên thực nhận: `100 - TiLeSanNhan * 100`).
   - Hàm bên ngoài được gọi: EF Core `FirstOrDefaultAsync` trên `db.ChinhSachHoaHongs`.

---

#### Hàm 19: `LoadSessionForProcessingAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L174–L180`
   - Chữ ký: `private Task<PhienHoc1V1?> LoadSessionForProcessingAsync(int maPhienHoc, CancellationToken ct)`
2. **Nhiệm vụ:** Nạp `PhienHoc1V1` ở trạng thái tracked (có theo dõi thay đổi) cùng đầy đủ chuỗi navigation (`DatLich`, `HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `YeuCauHuyBuoi`) để xử lý nghiệp vụ cập nhật phiên học.
3. **Input & Nguồn cung cấp Input:**
   - `maPhienHoc` (`int`), `ct` (`CancellationToken`): truyền từ `JoinSessionAsync` (`L1080`), `LeaveSessionAsync` (`L1248`), `KeepAliveSessionAsync` (`L1358`), `HandleUserLoggedOutAsync` (`L1421`), `CompleteSessionAsync` (`L1506`), và các Pass 0, Pass 1, Pass 1B, Pass 2 trong `AutoCompleteOverdueSessionsAsync` (`L1659`, `L1698`, `L1790`, `L1846`).
4. **Logic xử lý chi tiết:** Thực hiện truy vấn `db.PhienHoc1V1s` với 4 chuỗi `.Include(...).ThenInclude(...)` và `FirstOrDefaultAsync(p => p.MaPhienHoc == maPhienHoc, ct)`.
5. **Output & Nơi nhận Output:**
   - Trả về `Task<PhienHoc1V1?>` (entity đang được EF Core ChangeTracker theo dõi) cho các hàm xử lý trạng thái phiên học.
   - Hàm bên ngoài được gọi: EF Core `FirstOrDefaultAsync` trên `db.PhienHoc1V1s`.

---

#### Hàm 20: `SafeNotifyAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L182–L192`
   - Chữ ký: `private async Task SafeNotifyAsync(int maNguoiDung, string tieuDe, string noiDung)`
2. **Nhiệm vụ:** Gửi thông báo qua `INotificationService` theo cơ chế fail-safe (bắt mọi `Exception` và ghi `LogWarning`) để lỗi thông báo/SignalR không làm hỏng hoặc rollback giao dịch nghiệp vụ chính.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung` (`int`), `tieuDe` (`string`), `noiDung` (`string`): truyền từ `BookSlotAsync` (`L743`, `L748`), `JoinSessionAsync` (`L1218`, `L1226`), `LeaveSessionAsync` (`L1298`, `L1336`), `HandleUserLoggedOutAsync` (`L1457`, `L1479`), `CompleteSessionInternalAsync` (`L1612`, `L1618`), `TryPromoteExpiredUnloadAsync` (`L1939`, `L1946`), `AutoRefundNoShowSessionAsync` (`L2144`, `L2150`, `L2159`, `L2165`), `AutoRefundTeacherLeaveViolationAsync` (`L2330`, `L2336`), `CreateReviewAsync` (`L2475`).
4. **Logic xử lý chi tiết:** Bọc `await notificationService.TaoThongBaoAsync(maNguoiDung, tieuDe, noiDung);` trong khối `try-catch(Exception ex)` và ghi `logger.LogWarning(...)` nếu xảy ra lỗi.
5. **Output & Nơi nhận Output:**
   - Trả về `Task` (void async).
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync` (`DONET_Academy.Backend/Services/NotificationService.cs`, L13–L29 — lưu `ThongBao` vào DB và đẩy SignalR event `"NotificationReceived"` qua `IHubContext<NotificationHub>`), `ILogger.LogWarning`.

---

#### Hàm 21: `MapSlot`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L194–L205`
   - Chữ ký: `private static SlotDto MapSlot(LichRanhGiaoVien slot, string? studentName = null)`
2. **Nhiệm vụ:** Ánh xạ entity `LichRanhGiaoVien` sang `SlotDto`.
3. **Input & Nguồn cung cấp Input:**
   - `slot` (`LichRanhGiaoVien`), `studentName` (`string?`): gọi từ `GetTeacherScheduleAsync` (`L423`), `CreateSlotAsync` (`L473`), `UpdateSlotAsync` (`L548`), `GetSlotForBookingAsync` (`L615`), `GetAdminSlotsAsync` (`L952`).
4. **Logic xử lý chi tiết:** Khởi tạo `SlotDto` với tên giáo viên fallback `"Giáo viên DONET"`, tên môn học fallback `"Môn học"`, chuẩn hóa `ThoiGianBatDau`/`ThoiGianKetThuc` qua `AsUtc`, trạng thái `.ToString()`, `EncodeRowVersion(slot.RowVersion)` và `studentName`.
5. **Output & Nơi nhận Output:**
   - Trả về `SlotDto` (`DONET_Academy.Core/Contracts/Tv4Contracts.cs`, L18–L29).
   - Hàm bên ngoài được gọi: `AsUtc`, `EncodeRowVersion` (nội bộ).

---

#### Hàm 22: `MapBooking`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L207–L234`
   - Chữ ký: `private static BookingDto MapBooking(DatLich d)`
2. **Nhiệm vụ:** Ánh xạ entity `DatLich` (cùng thông tin slot, học sinh, giáo viên, chính sách hủy, phiên học, yêu cầu hủy, đánh giá) sang `BookingDto`.
3. **Input & Nguồn cung cấp Input:**
   - `d` (`DatLich`): gọi từ `BookSlotAsync` (`L764`), `GetMyBookingsAsync` (`L888`), `GetAdminBookingsAsync` (`L996`).
4. **Logic xử lý chi tiết:** Trích xuất `slot = d.LichRanhGiaoVien`, `policy = d.ChinhSachHuy`; fallback thời gian bắt đầu/kết thúc về `d.ThoiGianDat` và `d.ThoiGianDat.AddMinutes(90)` nếu `slot` null; chuẩn hóa thời gian qua `AsUtc`; gán các cờ boolean `DaHoanThanhNghiemThu`, `DaCoYeuCauHuy` (`d.YeuCauHuyBuoi != null`), `DaDanhGia` (`d.DanhGia != null`), và thông tin chính sách hủy fallback (`48` giờ, `1.0`).
5. **Output & Nơi nhận Output:**
   - Trả về `BookingDto` (`DONET_Academy.Core/Contracts/Tv4Contracts.cs`, L82–L104).
   - Hàm bên ngoài được gọi: `AsUtc` (nội bộ).

---

#### Hàm 23: `MapSession`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L236–L277`
   - Chữ ký: `private static SessionDto MapSession(PhienHoc1V1 p, double activePlatformRate = 0.20)`
2. **Nhiệm vụ:** Ánh xạ entity `PhienHoc1V1` sang `SessionDto`, đồng thời tính toán trạng thái rời phòng, tạm mất kết nối (>= 6 giây kể từ `_UNLOAD`), ghi chú sạch và tỉ lệ sàn.
3. **Input & Nguồn cung cấp Input:**
   - `p` (`PhienHoc1V1`), `activePlatformRate` (`double`): gọi từ `GetMySessionsAsync` (`L910`), `GetAdminSessionsAsync` (`L1040`), `GetSessionByIdAsync` (`L1071`), `JoinSessionAsync` (`L1106`, `L1234`), `LeaveSessionAsync` (`L1277`, `L1286`, `L1305`, `L1315`, `L1324`, `L1343`), `KeepAliveSessionAsync` (`L1385`), `CompleteSessionInternalAsync` (`L1624`).
4. **Logic xử lý chi tiết:**
   - Giải mã `state = ParseSystemState(p.GhiChuBuoiHoc)`.
   - Lấy `now = DateTime.UtcNow`.
   - Tính `hsDisconnected = !state.StudentLeaveUtc.HasValue && state.StudentUnloadUtc.HasValue && (now - state.StudentUnloadUtc.Value).TotalSeconds >= 6;` (tạo khoảng đệm 6 giây khi F5/reload trang để không báo nhầm mất kết nối).
   - Tính `gvDisconnected` tương tự với `TeacherLeaveUtc` và `TeacherUnloadUtc`.
   - Làm sạch ghi chú bằng `StripSystemTags(p.GhiChuBuoiHoc)`.
   - Ánh xạ toàn bộ các trường vào `SessionDto`.
5. **Output & Nơi nhận Output:**
   - Trả về `SessionDto` (`DONET_Academy.Core/Contracts/Tv4Contracts.cs`, L107–L134).
   - Hàm bên ngoài được gọi: `ParseSystemState`, `StripSystemTags`, `AsUtc` (đều nội bộ).

---

#### Hàm 24: `MapReview`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L279–L295`
   - Chữ ký: `private static ReviewDto MapReview(DanhGia r)`
2. **Nhiệm vụ:** Ánh xạ entity `DanhGia` sang `ReviewDto`.
3. **Input & Nguồn cung cấp Input:**
   - `r` (`DanhGia`): gọi từ `CreateReviewAsync` (`L2482`), `GetTeacherReviewsAsync` (`L2498`), `GetAdminReviewsAsync` (`L2531`).
4. **Logic xử lý chi tiết:** Lấy `d = r.DatLich` và `slot = d?.LichRanhGiaoVien`, chuẩn hóa `NgayDanhGia` và `slot?.ThoiGianBatDau` qua `AsUtc`, fallback tên học sinh/môn học/giáo viên nếu null.
5. **Output & Nơi nhận Output:**
   - Trả về `ReviewDto` (`DONET_Academy.Core/Contracts/Tv4Contracts.cs`, L172–L183).
   - Hàm bên ngoài được gọi: `AsUtc` (nội bộ).

---
### Nhóm D: Module 5 — Tìm Gia Sư, Quản Lý Lịch Rảnh & Đặt Lịch Ký Quỹ (`L297–L865`)

#### Hàm 25: `GetApprovedTutorsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetApprovedTutorsAsync`)
   - Vị trí: `L297–L395`
   - Chữ ký:
     ```csharp
     public async Task<List<TutorListItemDto>> GetApprovedTutorsAsync(
         int? maMonHoc = null,
         string? search = null,
         decimal? maxPrice = null,
         CancellationToken ct = default)
     ```
2. **Nhiệm vụ:** Truy vấn danh sách gia sư đã được Admin duyệt, tài khoản đang mở, kèm các môn được phép dạy, số lượt đánh giá, điểm trung bình và các khung giờ rảnh khả dụng ở tương lai; hỗ trợ lọc theo môn, từ khóa tìm kiếm và mức giá tối đa.
3. **Input & Nguồn cung cấp Input:**
   - `maMonHoc` (`int?`), `search` (`string?`), `maxPrice` (`decimal?`), `ct` (`CancellationToken`): từ `TutoringScheduleController.GetTutors` (`GET api/tutoring/tutors`, `AllowAnonymous`, `DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs`, L14–L19), được gọi bởi BFF `Student/TutorsController.Index` (`DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs`, L23).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.HoSoGiaoViens.AsNoTracking()` lọc `TrangThaiDuyet == DaDuyet`, `NguoiDung != null`, `TaiKhoan != null && TaiKhoan.TrangThai == true`; Include `LichRanhGiaoViens` thỏa `TrangThai == Trong && ThoiGianBatDau > now` và `MonHoc`.
   - Tải bảng tra cứu `subjectMap` từ `db.MonHocs`, danh sách `GiaoVien_MonHocs` đã duyệt cho các `teacherIds`, và đếm số lượng `DanhGias` nhóm theo `MaHoSoGiaoVien` (`reviewCounts`).
   - Duyệt từng giáo viên:
     - Nếu lọc `maMonHoc` mà giáo viên không có môn đó được duyệt -> bỏ qua.
     - Nếu có `keyword` (`search?.Trim()`): kiểm tra khớp không phân biệt hoa thường trên `HoTen`, `GioiThieu`, hoặc tên môn đã duyệt -> không khớp thì bỏ qua.
     - Lọc `availableSlots` theo `TrangThai == Trong`, `ThoiGianBatDau > now`, `maMonHoc`, `maxPrice`, sắp xếp tăng dần theo `ThoiGianBatDau` và map thành `SlotDto`.
     - Nếu lọc `maxPrice`: nếu giáo viên không có `availableSlots` nào phù hợp VÀ cũng không có môn đã duyệt nào có `GiaTienMoiGio <= maxPrice` -> bỏ qua.
     - Tính `ratingAvg = reviewCount == 0 ? 0.0 : Math.Round(g.DanhGiaTB, 2);`.
   - Sắp xếp kết quả cuối cùng: ưu tiên có đánh giá (`TongDanhGia > 0 ? 1 : 0`), sau đó `DanhGiaTB` giảm dần, `TongDanhGia` giảm dần, `SoNamKinhNghiem` giảm dần.
5. **Output & Nơi nhận Output:**
   - Trả về `List<TutorListItemDto>` về `TutoringScheduleController.GetTutors` (HTTP 200 OK JSON) -> `Student/TutorsController.Index` render danh sách gia sư tại `Areas/Student/Views/Tutors/Index.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync`, `ToDictionaryAsync` trên `db.HoSoGiaoViens`, `db.MonHocs`, `db.GiaoVien_MonHocs`, `db.DanhGias`; các hàm nội bộ `AsUtc`, `EncodeRowVersion`.

---

#### Hàm 26: `GetTeacherScheduleAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetTeacherScheduleAsync`)
   - Vị trí: `L397–L427`
   - Chữ ký: `public async Task<TeacherSchedulePageDto> GetTeacherScheduleAsync(int maHoSoGiaoVien, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy toàn bộ lịch rảnh đã tạo của giáo viên (kèm tên học sinh nếu đã có người đặt) và danh sách môn học giáo viên đã được Admin duyệt để render màn hình quản lý lịch dạy.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `ct` (`CancellationToken`): lấy từ `currentUser.GetCurrentTeacherId()` trong `TutoringScheduleController.GetMySchedule` (`GET api/tutoring/schedule/my`, `[Authorize(Roles = Tv1Roles.Teacher)]`, L21–L23), do BFF `Teacher/ScheduleController.Index` (`DONET_Academy.Web/Areas/Teacher/Controllers/ScheduleController.cs`, L16) gọi.
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.LichRanhGiaoViens.AsNoTracking()` theo `MaHoSoGiaoVien`, Include `MonHoc`, `HoSoGiaoVien.NguoiDung`, `DatLichs.HoSoHocSinh.NguoiDung`, sắp xếp giảm dần theo `ThoiGianBatDau`.
   - Truy vấn `approvedSubjectIds` từ `db.GiaoVien_MonHocs` (`TrangThaiDuyet == DaDuyet`), rồi map sang `List<LookupDto>` từ `db.MonHocs`.
   - Map từng slot bằng `MapSlot(s, bookedStudent)` với `bookedStudent = s.DatLichs.FirstOrDefault()?.HoSoHocSinh?.NguoiDung?.HoTen`.
5. **Output & Nơi nhận Output:**
   - Trả về `TeacherSchedulePageDto(slotDtos, approvedSubjects)` về `TutoringScheduleController.GetMySchedule` -> `Teacher/ScheduleController.Index` -> `Areas/Teacher/Views/Schedule/Index.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.LichRanhGiaoViens`, `db.GiaoVien_MonHocs`, `db.MonHocs`; hàm nội bộ `MapSlot`.

---

#### Hàm 27: `CreateSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.CreateSlotAsync`)
   - Vị trí: `L429–L474`
   - Chữ ký: `public async Task<Tv4ServiceResult<SlotDto>> CreateSlotAsync(int maHoSoGiaoVien, CreateSlotRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Tạo mới một khung giờ rảnh dạy 1-1 cho giáo viên sau khi kiểm tra điều kiện giảng dạy, hợp lệ thời gian (múi giờ VN -> UTC) và chống trùng lịch.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `request` (`CreateSlotRequest`), `ct`: từ `TutoringScheduleController.CreateSlot` (`POST api/tutoring/schedule`, L35–L40), nguồn từ form `Teacher/ScheduleController.Create` (`DONET_Academy.Web/Areas/Teacher/Controllers/ScheduleController.cs`, L24–L33).
4. **Logic xử lý chi tiết:**
   - Gọi `eligibilityService.CanTeachAsync(maHoSoGiaoVien, request.MaMonHoc, ct)`; nếu `false` -> trả về `403`.
   - Chuẩn hóa `start = NormalizeToUtc(request.ThoiGianBatDau)` và `end = NormalizeToUtc(request.ThoiGianKetThuc)`.
   - Kiểm tra biên thời gian:
     - `start <= DateTime.UtcNow.AddMinutes(10)` -> `400` (phải sau hiện tại > 10 phút).
     - `end <= start.AddMinutes(29)` -> `400` (tối thiểu 30 phút).
     - `(end - start).TotalMinutes > 480` -> `400` (tối đa 8 giờ = 480 phút).
   - Kiểm tra trùng lịch trong `db.LichRanhGiaoViens`: `MaHoSoGiaoVien == maHoSoGiaoVien && TrangThai != DaHuy && ThoiGianBatDau < end && ThoiGianKetThuc > start`. Nếu trùng -> `409`.
   - Khởi tạo `LichRanhGiaoVien` với `TrangThai = TrangThaiLichRanh.Trong`, `RowVersion = db.Database.IsRelational() ? null : NextRowVersion()`.
   - Lưu DB (`SaveChangesAsync(ct)`), nạp lại `loaded` (`AsNoTracking` + `Include` `MonHoc`, `HoSoGiaoVien.NguoiDung`).
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SlotDto>` với StatusCode `201` (nếu thành công) hoặc `400`/`403`/`409` về `TutoringScheduleController.CreateSlot` -> `Teacher/ScheduleController.Create`.
   - Hàm bên ngoài được gọi: `ITeacherEligibilityService.CanTeachAsync` (`DONET_Academy.Backend/Services/TeacherEligibilityService.cs`, L10–L24), `db.LichRanhGiaoViens.AnyAsync/Add/FirstAsync`, `db.SaveChangesAsync`; nội bộ `NormalizeToUtc`, `NextRowVersion`, `MapSlot`.

---

#### Hàm 28: `UpdateSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.UpdateSlotAsync`)
   - Vị trí: `L476–L554`
   - Chữ ký: `public async Task<Tv4ServiceResult<SlotDto>> UpdateSlotAsync(int maHoSoGiaoVien, int maLichRanh, UpdateSlotRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Cập nhật thông tin khung giờ rảnh đang `Trong`, có bảo vệ đồng thời bằng `_slotLocks` và Optimistic Concurrency (`RowVersion`).
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `maLichRanh` (`int`), `request` (`UpdateSlotRequest`), `ct`: từ `TutoringScheduleController.UpdateSlot` (`PUT api/tutoring/schedule/{id}`, L42–L47), nguồn từ `Teacher/ScheduleController.Update` (`DONET_Academy.Web/Areas/Teacher/Controllers/ScheduleController.cs`, L36–L45).
4. **Logic xử lý chi tiết:**
   - Lấy `slotLock = GetSlotLock(maLichRanh)` và `await slotLock.WaitAsync(ct)` (đảm bảo `Release()` trong `finally`).
   - Tìm `slot` theo `maLichRanh` (Include `MonHoc`, `HoSoGiaoVien.NguoiDung`):
     - Không thấy -> `404`.
     - `slot.MaHoSoGiaoVien != maHoSoGiaoVien` -> `403`.
     - `slot.TrangThai != TrangThaiLichRanh.Trong` -> `409`.
   - Kiểm tra `eligibilityService.CanTeachAsync(maHoSoGiaoVien, request.MaMonHoc, ct)` -> `403` nếu false.
   - Kiểm tra Optimistic Concurrency (`RowVersion`):
     - Nếu `slot.RowVersion` có dữ liệu mà `request.RowVersionBase64` rỗng -> `400`.
     - Decode Base64 `request.RowVersionBase64` (catch lỗi format -> `400`).
     - So sánh `slot.RowVersion.SequenceEqual(providedVersion)`: khác -> `409`.
     - Nếu `db.Database.IsRelational()`: gán `db.Entry(slot).Property(x => x.RowVersion).OriginalValue = providedVersion;`.
   - Chuẩn hóa thời gian `NormalizeToUtc`, kiểm tra `> now + 10m`, `>= 30m`, `<= 480m`, và không trùng lịch với các slot khác (`MaLichRanh != maLichRanh && TrangThai != DaHuy`).
   - Cập nhật `MaMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien` (và `NextRowVersion()` nếu non-relational).
   - Gọi `db.SaveChangesAsync(ct)` trong `try-catch (DbUpdateConcurrencyException)` -> nếu đụng độ trả `409`.
   - Nạp lại `MonHoc` qua `db.Entry(slot).Reference(x => x.MonHoc).LoadAsync(ct)`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SlotDto>` (`200` hoặc `400/403/404/409`) về `TutoringScheduleController.UpdateSlot` -> `Teacher/ScheduleController.Update`.
   - Hàm bên ngoài được gọi: `ITeacherEligibilityService.CanTeachAsync`, `db.LichRanhGiaoViens.FirstOrDefaultAsync/AnyAsync`, `db.SaveChangesAsync`, `db.Entry(...).Reference(...).LoadAsync`; nội bộ `GetSlotLock`, `NormalizeToUtc`, `NextRowVersion`, `MapSlot`.

---

#### Hàm 29: `DeleteSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.DeleteSlotAsync`)
   - Vị trí: `L556–L590`
   - Chữ ký: `public async Task<Tv4ServiceResult<bool>> DeleteSlotAsync(int maHoSoGiaoVien, int maLichRanh, CancellationToken ct = default)`
2. **Nhiệm vụ:** Xóa khung giờ rảnh của giáo viên khi chưa có học sinh đặt và vẫn ở trạng thái `Trong`.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien`, `maLichRanh`, `ct`: từ `TutoringScheduleController.DeleteSlot` (`DELETE api/tutoring/schedule/{id}`, L49–L54), nguồn từ `Teacher/ScheduleController.Delete` (`DONET_Academy.Web/Areas/Teacher/Controllers/ScheduleController.cs`, L48–L54).
4. **Logic xử lý chi tiết:**
   - Khóa `slotLock = GetSlotLock(maLichRanh)`.
   - Tìm `slot` trong `db.LichRanhGiaoViens`: không thấy -> `404`; khác chủ -> `403`.
   - Kiểm tra `await db.DatLichs.AnyAsync(d => d.MaLichRanh == maLichRanh, ct)` -> nếu có trả `409`.
   - Kiểm tra `slot.TrangThai != TrangThaiLichRanh.Trong` -> trả `409`.
   - Gọi `db.LichRanhGiaoViens.Remove(slot)` và `await db.SaveChangesAsync(ct)`; bắt `DbUpdateConcurrencyException` và `DbUpdateException` -> đều trả `409`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<bool>` (`true` / `false`) về `TutoringScheduleController.DeleteSlot` -> `Teacher/ScheduleController.Delete`.
   - Hàm bên ngoài được gọi: `db.LichRanhGiaoViens.FirstOrDefaultAsync/Remove`, `db.DatLichs.AnyAsync`, `db.SaveChangesAsync`; nội bộ `GetSlotLock`.

---

#### Hàm 30: `GetSlotForBookingAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetSlotForBookingAsync`)
   - Vị trí: `L592–L616`
   - Chữ ký: `public async Task<Tv4ServiceResult<BookingConfirmDto>> GetSlotForBookingAsync(int maLichRanh, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy thông tin chi tiết khung giờ học cùng chính sách hủy buổi đang hiệu lực để học sinh xem trước tại màn hình xác nhận đặt lịch.
3. **Input & Nguồn cung cấp Input:**
   - `maLichRanh` (`int`), `ct`: từ `TutoringBookingsController.GetSlotForBooking` (`GET api/tutoring/bookings/slot/{slotId}`, `[Authorize(Roles = Tv1Roles.Student)]`, `DONET_Academy.Backend/Controllers/Tv4/TutoringBookingsController.cs`, L33–L38), nguồn từ `Student/TutorsController.Book` (`DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs`, L51–L60).
4. **Logic xử lý chi tiết:**
   - Nạp `slot` (`AsNoTracking`, Include `MonHoc`, `HoSoGiaoVien.NguoiDung`). Không thấy -> `404`; `slot.TrangThai != TrangThaiLichRanh.Trong` -> `409`.
   - Truy vấn `ChinhSachHuys` (`TrangThai == true`, sắp xếp giảm dần theo `HieuLucTu`); nếu không có bản ghi thì fallback chính sách mặc định (`"Hủy trước 48 giờ hoàn 100%"`, `48`, `1.0`).
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<BookingConfirmDto>` về `TutoringBookingsController.GetSlotForBooking` -> `Student/TutorsController.Book` -> `Areas/Student/Views/Tutors/Book.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `FirstOrDefaultAsync` trên `db.LichRanhGiaoViens`, `db.ChinhSachHuys`; nội bộ `AsUtc`, `MapSlot`.

---

#### Hàm 31: `BookSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.BookSlotAsync`)
   - Vị trí: `L618–L791`
   - Chữ ký: `public async Task<Tv4ServiceResult<BookingDto>> BookSlotAsync(int maHoSoHocSinh, CreateBookingRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Thực hiện đặt lịch học 1-1 nguyên tử (atomic): kiểm tra hợp lệ & chống trùng lịch, khóa slot bằng Optimistic Concurrency (`RowVersion`), tạo bản ghi `DatLich`, gọi `IWalletService` ký quỹ (escrow) học phí từ ví học sinh, sinh phòng học trực tuyến `PhienHoc1V1` và gửi thông báo cho cả hai phía.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoHocSinh` (`int`), `request` (`CreateBookingRequest`), `ct`: từ `TutoringBookingsController.BookSlot` (`POST api/tutoring/bookings`, L40–L45), nguồn từ `Student/TutorsController.ConfirmBook` (`DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs`, L63–L74).
4. **Logic xử lý chi tiết:**
   - Khóa `slotLock = GetSlotLock(request.MaLichRanh)`.
   - Kiểm tra tồn tại `student` (`HoSoHocSinhs` Include `NguoiDung`) -> `404`.
   - Nạp `slot` (`LichRanhGiaoViens` Include `MonHoc`, `HoSoGiaoVien.NguoiDung`) -> `404`.
   - Chống tự đặt: `slot.HoSoGiaoVien?.MaNguoiDung == student.MaNguoiDung` -> `400`.
   - Kiểm tra trạng thái & lịch sử đặt: `slot.TrangThai != Trong || db.DatLichs.AnyAsync(d => d.MaLichRanh == slot.MaLichRanh)` -> `409`.
   - Kiểm tra quá giờ: `slot.ThoiGianBatDau <= DateTime.UtcNow` -> `400`.
   - Kiểm tra trùng lịch của chính học sinh (`DatLichs` khác `DaHuy` giao thoa thời gian với `slot`) -> `409`.
   - Kiểm tra `eligibilityService.CanTeachAsync(slot.MaHoSoGiaoVien, slot.MaMonHoc, ct)` -> `400` nếu false.
   - Kiểm tra `RowVersion`: thiếu token -> `400`, decode lỗi -> `400`, mismatch -> `409`, gắn `OriginalValue` nếu relational.
   - Lấy `activePolicy` từ `db.ChinhSachHuys`.
   - Mở `tx = db.Database.IsRelational() ? await db.Database.BeginTransactionAsync(ct) : null;`.
   - Trong `try`:
     1. Chuyển `slot.TrangThai = TrangThaiLichRanh.DaDat` (cập nhật `NextRowVersion()` nếu non-relational).
     2. Tạo `datLich` (`TrangThai = TrangThaiDatLich.DaDat`, `GiaTien = slot.GiaTien`, `MaChinhSachHuy = activePolicy?.MaChinhSachHuy`), gọi `SaveChangesAsync(ct)` -> `bookingSaved = true`.
     3. Gọi `walletService.TamGiuTienDatLichAsync(maHoSoHocSinh, datLich.MaDatLich, slot.GiaTien, ct)`. Nếu `!escrowResult.Success`: rollback (`tx.RollbackAsync` hoặc `RollbackInMemoryBookingAsync`), trả `400` với `escrowResult.Message`. Nếu thành công -> `escrowCreated = true`.
     4. Sinh mã phòng `DONET-{MaDatLich}-{6 ký tự Guid}` và tạo `PhienHoc1V1` (`TrangThai = ChuaDienRa`, `DaHoanThanhNghiemThu = false`), `SaveChangesAsync(ct)` để lấy `session.MaPhienHoc`, rồi gán `session.LinkPhongHoc = $"/Classroom/Room/{session.MaPhienHoc}"` và `SaveChangesAsync(ct)`.
     5. `tx.CommitAsync(ct)` nếu có transaction.
     6. Quy đổi `vnStart = slot.ThoiGianBatDau.AddHours(7)`, tính `buoiStart = BuoiTrongNgay(vnStart)` và gọi `SafeNotifyAsync` gửi thông báo cho cả học sinh và giáo viên.
     7. Load lại `DatLich` (`AsNoTracking` + đủ Include) và trả `201`.
   - `catch`: bắt `DbUpdateConcurrencyException` (`409`), `DbUpdateException` (`409`), `Exception` (`500`) — mỗi nhánh đều rollback `tx` (hoặc gọi `RollbackInMemoryBookingAsync` nếu InMemory).
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<BookingDto>` (`201` hoặc `400/404/409/500`) về `TutoringBookingsController.BookSlot` -> `Student/TutorsController.ConfirmBook`.
   - Hàm bên ngoài được gọi: `ITeacherEligibilityService.CanTeachAsync`, `IWalletService.TamGiuTienDatLichAsync` (`DONET_Academy.Infrastructure/Services/WalletService.cs`, L282–L352), `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.Database.BeginTransactionAsync`, `db.SaveChangesAsync`; nội bộ `GetSlotLock`, `NextRowVersion`, `RollbackInMemoryBookingAsync`, `BuoiTrongNgay`, `SafeNotifyAsync`, `MapBooking`.

---

#### Hàm 32: `RollbackInMemoryBookingAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L793–L865`
   - Chữ ký:
     ```csharp
     private async Task RollbackInMemoryBookingAsync(
         LichRanhGiaoVien slot,
         DatLich datLich,
         PhienHoc1V1? session,
         bool bookingSaved,
         bool escrowCreated)
     ```
2. **Nhiệm vụ:** Bù trừ (compensating rollback) thủ công khi đặt lịch thất bại trong môi trường non-relational (`InMemoryDemo` không hỗ trợ DB Transaction thực), hoàn tác `PhienHoc1V1`, `KhoanTamGiu`, `ViTien`, `GiaoDichVi`, `DatLich` và trả `LichRanhGiaoVien` về trạng thái `Trong`.
3. **Input & Nguồn cung cấp Input:**
   - `slot`, `datLich`, `session`, `bookingSaved`, `escrowCreated`: truyền từ các nhánh lỗi/rollback của `BookSlotAsync` (`L715`, `L769`, `L775`, `L782`).
4. **Logic xử lý chi tiết:**
   - Nếu `session != null`: tách entity (`Detached`) nếu đang `Added`, hoặc `Remove` khỏi `db.PhienHoc1V1s`.
   - Nếu `escrowCreated`: tìm `KhoanTamGius` theo `MaDatLich` (`!DaGiaiPhong`); nếu tìm thấy thì tìm `ViTien` của học sinh, cộng trả `SoDuKhaDung += escrow.SoTien`, trừ `SoDuDongBang = Math.Max(0, SoDuDongBang - escrow.SoTien)`, xóa các bút toán `GiaoDichVis` có `LoaiGiaoDich == TamGiuDatLich` và `MoTa.Contains($"[DatLich:#{datLich.MaDatLich}]")`, rồi xóa `escrow`.
   - Nếu `bookingSaved`: xóa `datLich` khỏi `db.DatLichs` (hoặc `Detached` nếu chưa save).
   - Khôi phục `slot.TrangThai = TrangThaiLichRanh.Trong; slot.RowVersion = NextRowVersion();` và gọi `db.SaveChangesAsync()`.
   - Nếu quá trình rollback tự phát sinh lỗi -> ghi `logger.LogError` và gọi `db.ChangeTracker.Clear()`.
5. **Output & Nơi nhận Output:**
   - Trả về `Task` (void async).
   - Hàm bên ngoài được gọi: EF Core `FirstOrDefaultAsync`, `ToListAsync`, `Remove`, `RemoveRange`, `SaveChangesAsync`, `ChangeTracker.Clear()`, `ILogger.LogError`; nội bộ `NextRowVersion`.

---

### Nhóm E: Read Queries cho Học Sinh, Giáo Viên & Admin (`L867–L1072`)

#### Hàm 33: `GetMyBookingsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetMyBookingsAsync`)
   - Vị trí: `L867–L889`
   - Chữ ký: `public async Task<List<BookingDto>> GetMyBookingsAsync(int maNguoiDung, string role, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy danh sách các lượt đặt lịch 1-1 của người dùng hiện tại theo vai trò (`Student` hoặc `Teacher`).
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung` (`int`), `role` (`string`), `ct`: từ `TutoringBookingsController.GetMyBookings` (`GET api/tutoring/bookings/my`, L19–L21), được gọi bởi `Student/TutorsController.Index` (`L24`).
4. **Logic xử lý chi tiết:**
   - Tạo query `db.DatLichs.AsNoTracking()` kèm Include `HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `ChinhSachHuy`, `PhienHoc1V1`, `YeuCauHuyBuoi`, `DanhGia`.
   - Nếu `role == Tv1Roles.Student` lọc `HoSoHocSinh!.MaNguoiDung == maNguoiDung`; nếu `role == Tv1Roles.Teacher` lọc `LichRanhGiaoVien!.HoSoGiaoVien!.MaNguoiDung == maNguoiDung`; vai trò khác trả về danh sách rỗng `[]`.
   - Sắp xếp giảm dần theo `ThoiGianDat` và map qua `MapBooking`.
5. **Output & Nơi nhận Output:**
   - Trả về `List<BookingDto>` về `TutoringBookingsController.GetMyBookings` -> `Student/TutorsController.Index`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.DatLichs`; nội bộ `MapBooking`.

---

#### Hàm 34: `GetMySessionsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetMySessionsAsync`)
   - Vị trí: `L891–L911`
   - Chữ ký: `public async Task<List<SessionDto>> GetMySessionsAsync(int maNguoiDung, string role, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy danh sách các phiên học 1-1 (không bao gồm lịch `DaHuy`) của học sinh hoặc giáo viên, kèm tỉ lệ hoa hồng đang hiệu lực.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `ct`: từ `TutoringSessionsController.GetMySessions` (`GET api/tutoring/sessions/my`, `DONET_Academy.Backend/Controllers/Tv4/TutoringSessionsController.cs`, L19–L21), được gọi bởi `Teacher/ClassroomsController.Index` (`DONET_Academy.Web/Areas/Teacher/Controllers/ClassroomsController.cs`, L16).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.PhienHoc1V1s.AsNoTracking()` lọc `DatLich != null && DatLich.TrangThai != TrangThaiDatLich.DaHuy`, Include đầy đủ `DatLich` và các navigation liên quan.
   - Lọc theo `Tv1Roles.Student` hoặc `Tv1Roles.Teacher`; vai trò khác trả `[]`.
   - Sắp xếp giảm dần theo `DatLich!.LichRanhGiaoVien!.ThoiGianBatDau`, lấy `activeRate = await GetActiveCommissionRateAsync(ct)` và map qua `MapSession`.
5. **Output & Nơi nhận Output:**
   - Trả về `List<SessionDto>` về `TutoringSessionsController.GetMySessions` -> `Teacher/ClassroomsController.Index`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.PhienHoc1V1s`; nội bộ `GetActiveCommissionRateAsync`, `MapSession`.

---

#### Hàm 35: `GetAdminSlotsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetAdminSlotsAsync`)
   - Vị trí: `L913–L954`
   - Chữ ký:
     ```csharp
     public async Task<List<SlotDto>> GetAdminSlotsAsync(
         int? teacherId = null,
         int? subjectId = null,
         string? status = null,
         DateTime? fromUtc = null,
         DateTime? toUtc = null,
         CancellationToken ct = default)
     ```
2. **Nhiệm vụ:** Truy vấn toàn bộ khung giờ rảnh trên hệ thống cho Admin với bộ lọc giáo viên, môn học, trạng thái và khoảng thời gian.
3. **Input & Nguồn cung cấp Input:**
   - `teacherId`, `subjectId`, `status`, `fromUtc`, `toUtc`, `ct`: từ `TutoringScheduleController.GetAdminSchedule` (`GET api/tutoring/schedule/admin`, `[Authorize(Roles = Tv1Roles.Admin)]`, L25–L33), nguồn từ `Admin/TutoringController.Slots` (`DONET_Academy.Web/Areas/Admin/Controllers/TutoringController.cs`, L76–L79).
4. **Logic xử lý chi tiết:**
   - Xây dựng query `db.LichRanhGiaoViens.AsNoTracking()` với Include `MonHoc`, `HoSoGiaoVien.NguoiDung`, `DatLichs.HoSoHocSinh.NguoiDung`.
   - Áp dụng bộ lọc tùy chọn (`teacherId`, `subjectId`, parse `Enum.TryParse<TrangThaiLichRanh>`, `fromUtc`/`toUtc` chuẩn hóa qua `ToUtcFilter`).
   - Sắp xếp giảm dần theo `ThoiGianBatDau` và map qua `MapSlot` (kèm tên học sinh đặt đầu tiên nếu có).
5. **Output & Nơi nhận Output:**
   - Trả về `List<SlotDto>` về `TutoringScheduleController.GetAdminSchedule` -> `Admin/TutoringController.Slots` -> `Areas/Admin/Views/Tutoring/Slots.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.LichRanhGiaoViens`; nội bộ `ToUtcFilter`, `MapSlot`.

---

#### Hàm 36: `GetAdminBookingsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetAdminBookingsAsync`)
   - Vị trí: `L956–L997`
   - Chữ ký:
     ```csharp
     public async Task<List<BookingDto>> GetAdminBookingsAsync(
         int? teacherId = null,
         int? studentId = null,
         string? status = null,
         DateTime? fromUtc = null,
         DateTime? toUtc = null,
         CancellationToken ct = default)
     ```
2. **Nhiệm vụ:** Truy vấn toàn bộ lượt đặt lịch 1-1 trên hệ thống cho Admin với bộ lọc giáo viên, học sinh, trạng thái và khoảng thời gian.
3. **Input & Nguồn cung cấp Input:**
   - `teacherId`, `studentId`, `status`, `fromUtc`, `toUtc`, `ct`: từ `TutoringBookingsController.GetAdminBookings` (`GET api/tutoring/bookings/admin`, `[Authorize(Roles = Tv1Roles.Admin)]`, L23–L31), nguồn từ `Admin/TutoringController.Slots` (`L77–L80`).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.DatLichs.AsNoTracking()` Include đủ thông tin học sinh, giáo viên, môn, chính sách hủy, phiên học, yêu cầu hủy, đánh giá.
   - Lọc theo `teacherId`, `studentId`, `Enum.TryParse<TrangThaiDatLich>`, và `fromUtc`/`toUtc` (lọc theo `LichRanhGiaoVien.ThoiGianBatDau`, fallback `ThoiGianDat` nếu slot null).
   - Sắp xếp giảm dần theo `ThoiGianDat` và map qua `MapBooking`.
5. **Output & Nơi nhận Output:**
   - Trả về `List<BookingDto>` về `TutoringBookingsController.GetAdminBookings` -> `Admin/TutoringController.Slots`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.DatLichs`; nội bộ `ToUtcFilter`, `MapBooking`.

---

#### Hàm 37: `GetAdminSessionsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetAdminSessionsAsync`)
   - Vị trí: `L999–L1041`
   - Chữ ký:
     ```csharp
     public async Task<List<SessionDto>> GetAdminSessionsAsync(
         int? maDatLich = null,
         int? teacherId = null,
         int? studentId = null,
         string? status = null,
         DateTime? fromUtc = null,
         DateTime? toUtc = null,
         CancellationToken ct = default)
     ```
2. **Nhiệm vụ:** Truy vấn toàn bộ phiên học 1-1 trên hệ thống cho Admin giám sát (bao gồm cả phiên đã hủy/vắng mặt) với bộ lọc mã đặt lịch, giáo viên, học sinh, trạng thái phiên và khoảng thời gian.
3. **Input & Nguồn cung cấp Input:**
   - `maDatLich`, `teacherId`, `studentId`, `status`, `fromUtc`, `toUtc`, `ct`: từ `TutoringSessionsController.GetAdminSessions` (`GET api/tutoring/sessions/admin`, `[Authorize(Roles = Tv1Roles.Admin)]`, L23–L32), nguồn từ `Admin/TutoringController.Sessions` (`DONET_Academy.Web/Areas/Admin/Controllers/TutoringController.cs`, L148–L149).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.PhienHoc1V1s.AsNoTracking()` lọc `DatLich != null`, áp dụng các điều kiện lọc tùy chọn (`maDatLich`, `teacherId`, `studentId`, `Enum.TryParse<TrangThaiPhienHoc>`, `fromUtc`/`toUtc` qua `ToUtcFilter`).
   - Sắp xếp giảm dần theo `ThoiGianBatDau` (fallback `ThoiGianDat`), lấy `activeRate` qua `GetActiveCommissionRateAsync(ct)` và map qua `MapSession`.
5. **Output & Nơi nhận Output:**
   - Trả về `List<SessionDto>` về `TutoringSessionsController.GetAdminSessions` -> `Admin/TutoringController.Sessions` -> `Areas/Admin/Views/Tutoring/Sessions.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.PhienHoc1V1s`; nội bộ `ToUtcFilter`, `GetActiveCommissionRateAsync`, `MapSession`.

---

#### Hàm 38: `GetSessionByIdAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetSessionByIdAsync`)
   - Vị trí: `L1043–L1072`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> GetSessionByIdAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy chi tiết một phiên học 1-1 theo ID, kiểm tra quyền truy cập (học sinh/giáo viên của buổi đó hoặc Admin) và chặn xem phòng đã hủy đối với người dùng không phải Admin.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `ct`: từ `TutoringSessionsController.GetSession` (`GET api/tutoring/sessions/{id}`, L34–L39), được gọi bởi `ClassroomController.Room` (`L19`, `L58`, `L89`) và `ClassroomController.Status` polling endpoint (`L105`, `DONET_Academy.Web/Controllers/ClassroomController.cs`).
4. **Logic xử lý chi tiết:**
   - Nạp `session` (`AsNoTracking`) theo `maPhienHoc` kèm navigation -> không thấy hoặc `DatLich == null` trả `404`.
   - Kiểm tra quyền: `isStudent`, `isTeacher`, hoặc `role == Tv1Roles.Admin` -> nếu đều false trả `403`.
   - Nếu `session.DatLich.TrangThai == TrangThaiDatLich.DaHuy && role != Tv1Roles.Admin`: bóc lý do sạch bằng `StripSystemTags(session.GhiChuBuoiHoc)` (fallback thông báo mặc định) và trả `400`.
   - Lấy `activeRate = await GetActiveCommissionRateAsync(ct)` và trả `200` với `MapSession(session, activeRate)`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.GetSession` -> `ClassroomController.Room` / `ClassroomController.Status` (cập nhật badge điểm danh, banner mất kết nối và đồng bộ trạng thái JS `tv4-tutoring.js`).
   - Hàm bên ngoài được gọi: EF Core `FirstOrDefaultAsync` trên `db.PhienHoc1V1s`; nội bộ `StripSystemTags`, `GetActiveCommissionRateAsync`, `MapSession`.

---
### Nhóm F: Module 6 — Phòng Học Live 1-1, Điểm Danh, KeepAlive, Logout & Bộ Máy Tự Động Xử Lý (`L1074–L2350`)

#### Hàm 39: `JoinSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.JoinSessionAsync`)
   - Vị trí: `L1074–L1240`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> JoinSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default)`
2. **Nhiệm vụ:** Ghi nhận điểm danh vào phòng học trực tuyến 1-1 cho học sinh hoặc giáo viên (hoặc quay lại phòng sau khi tạm rời/mất kết nối/đóng web), đồng thời thực thi ngay các quy tắc phòng học (khung mở phòng -15p/+2h, hết hạn unload, vắng mặt 15 phút đầu giờ, quá hạn rời phòng 15p của HS hoặc 30p của GV).
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `ct`: từ `TutoringSessionsController.JoinSession` (`POST api/tutoring/sessions/{id}/join`, L41–L46), được gọi bởi `ClassroomController.Room` (`L47` cho HS, `L78` cho GV) và `ClassroomController.Rejoin` (`L193`, `DONET_Academy.Web/Controllers/ClassroomController.cs`).
4. **Logic xử lý chi tiết:**
   - Khóa `gate = GetSessionLock(maPhienHoc)`.
   - Gọi `LoadSessionForProcessingAsync(maPhienHoc, ct)`:
     - Null -> `404`.
     - `DatLich.TrangThai == DaHuy` -> `400` kèm lý do đã strip tags.
     - Kiểm tra quyền `isStudent`, `isTeacher`, `role == Admin`: không thuộc phòng -> `403`.
     - Nếu `role == Admin && !isStudent && !isTeacher` -> `403` (Admin chỉ giám sát, không điểm danh).
     - Nếu có `YeuCauHuyBuoi.TrangThai == ChoDuyet` -> `409`.
     - Nếu `session.DaHoanThanhNghiemThu` -> trả `200 Ok` kèm `MapSession`.
   - Kiểm tra khung thời gian phòng học (`slot != null`):
     - `now < AsUtc(slot.ThoiGianBatDau).AddMinutes(-15)` -> `400` (chỉ mở điểm danh trước 15 phút).
     - `now > AsUtc(slot.ThoiGianKetThuc).AddHours(2)` -> `400` (đã quá thời gian diễn ra).
   - Gọi `TryPromoteExpiredUnloadAsync(session, now, ct)` để nâng cấp nếu trước đó đóng web > 10 phút.
   - Nếu chưa có yêu cầu hủy hoặc yêu cầu hủy bị `TuChoi`: gọi `EvaluateInitial15MinNoShowForSessionAsync(session, now, ct)`; nếu `noShow.Handled == true` -> trả `409` kèm thông báo xử lý vắng mặt đầu giờ.
   - Đọc `state = ParseSystemState(session.GhiChuBuoiHoc)`:
     - **Nhánh Giáo viên (`isTeacher`):**
       - Nếu có `state.TeacherLeaveUtc`: kiểm tra `leftBeforeEnd = (slot == null || AsUtc(TeacherLeaveUtc) < AsUtc(ThoiGianKetThuc))`; nếu `leftBeforeEnd && (now - TeacherLeaveUtc).TotalMinutes >= 30` -> gọi `AutoRefundTeacherLeaveViolationAsync(session.MaPhienHoc, state.TeacherLeaveUtc.Value, ct)`. Nếu vi phạm đã xử lý -> trả `409`. Ngược lại đánh dấu `hadSignificantLeave = true`.
       - Hoặc nếu `TeacherAbsent` hoặc `(TeacherUnloadUtc có giá trị && elapsed >= 6 giây)` -> `hadSignificantLeave = true`.
       - Xóa các cờ rời phòng/unload/vắng mặt của giáo viên trong `state` và lưu vào `session.GhiChuBuoiHoc`.
     - **Nhánh Học sinh (`isStudent`):**
       - Nếu có `state.StudentLeaveUtc` và `(now - StudentLeaveUtc).TotalMinutes >= 15` VÀ giáo viên đã điểm danh mà chưa rời phòng (`session.GioVaoGiaoVien.HasValue && !state.TeacherLeaveUtc.HasValue`) -> gọi `CompleteSessionInternalAsync` để tự động kết thúc & quyết toán cho giáo viên, rồi trả `409` cho học sinh. Ngược lại `hadSignificantLeave = true`.
       - Hoặc nếu `StudentAbsent` hoặc `(StudentUnloadUtc có giá trị && elapsed >= 6 giây)` -> `hadSignificantLeave = true`.
       - Xóa các cờ rời phòng/unload/vắng mặt của học sinh trong `state` và lưu vào `session.GhiChuBuoiHoc`.
   - Ghi nhận giờ vào lần đầu: `GioVaoHocSinh ??= now` (nếu HS), `GioVaoGiaoVien ??= now` (nếu GV), `ThoiGianVaoThucTe ??= now`.
   - Chuyển trạng thái: `session.TrangThai = DangDienRa`, `DatLich.TrangThai = DangDienRa`, `slot.TrangThai = DangHoc` (kèm `NextRowVersion()` nếu non-relational), gọi `db.SaveChangesAsync(ct)`.
   - Gửi thông báo qua `SafeNotifyAsync` cho đối phương nếu là lần vào đầu tiên hoặc quay lại sau khi vắng/rời phòng đáng kể (`hadSignificantLeave`).
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` (`200` hoặc `400/403/404/409`) về `TutoringSessionsController.JoinSession` -> `ClassroomController.Room` / `Rejoin`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.SaveChangesAsync`; nội bộ `GetSessionLock`, `LoadSessionForProcessingAsync`, `StripSystemTags`, `GetActiveCommissionRateAsync`, `MapSession`, `AsUtc`, `TryPromoteExpiredUnloadAsync`, `EvaluateInitial15MinNoShowForSessionAsync`, `ParseSystemState`, `AutoRefundTeacherLeaveViolationAsync`, `CompleteSessionInternalAsync`, `WithSystemState`, `NextRowVersion`.

---

#### Hàm 40: `LeaveSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.LeaveSessionAsync`)
   - Vị trí: `L1242–L1350`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> LeaveSessionAsync(int maNguoiDung, string role, int maPhienHoc, bool isExplicitExit = true, CancellationToken ct = default)`
2. **Nhiệm vụ:** Ghi nhận người dùng rời phòng học ở 2 chế độ:
   - `isExplicitExit = true`: bấm nút "Rời khỏi phòng" hoặc chuyển hướng khỏi trang học -> gắn `[SYS:HS_ROI=...]` (HS, giới hạn 15 phút) hoặc `[SYS:GV_ROI=...]` (GV, giới hạn 30 phút) và gửi thông báo cho đối phương.
   - `isExplicitExit = false` (`mode=unload` từ `pagehide` beacon): đóng tab/reload -> gắn `[SYS:HS_UNLOAD=...]` hoặc `[SYS:GV_UNLOAD=...]` làm mốc theo dõi grace period (6 giây cho reload, 10 phút cho Rule 4 đóng web).
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `isExplicitExit`, `ct`: từ `TutoringSessionsController.LeaveSession` (`POST api/tutoring/sessions/{id}/leave?mode=...`, L48–L54), nguồn từ:
     - `ClassroomController.Leave` (`L154`, `mode=explicit`).
     - `ClassroomController.LeaveBeacon` (`L175`, `mode=unload` khi `pagehide` hoặc `mode=explicit` khi click link/submit form rời trang trong `tv4-tutoring.js` L247–L337).
4. **Logic xử lý chi tiết:**
   - Khóa `gate = GetSessionLock(maPhienHoc)`, nạp `session = await LoadSessionForProcessingAsync(maPhienHoc, ct)`.
   - Kiểm tra null -> `404`; nếu không phải HS hoặc GV (hoặc trùng cả 2) -> `403`; đã nghiệm thu -> `409`; đã hủy -> `400`.
   - **Nếu là Học sinh (`isStudent && !isTeacher`):**
     - Chưa điểm danh (`GioVaoHocSinh == null`) -> `400`.
     - Nếu `!isExplicitExit` (unload): nếu đã hết giờ học (`now >= AsUtc(slot.ThoiGianKetThuc)`) -> trả `200` mà không gắn tag unload; ngược lại nếu chưa có `StudentLeaveUtc` và `StudentUnloadUtc` thì gắn `StudentUnloadUtc = now`, `SaveChangesAsync(ct)` và trả `200`.
     - Nếu `isExplicitExit`: nếu chưa có `StudentLeaveUtc`, gắn `StudentLeaveUtc = now`, xóa `StudentUnloadUtc = null`, `SaveChangesAsync(ct)`, gửi thông báo cho giáo viên về quy định 15 phút.
   - **Nếu là Giáo viên:**
     - Chưa điểm danh (`GioVaoGiaoVien == null`) -> `400`.
     - Nếu `!isExplicitExit` (unload): nếu `now >= AsUtc(slot.ThoiGianKetThuc)` -> trả `200` không gắn tag; ngược lại gắn `TeacherUnloadUtc = now` và `SaveChangesAsync(ct)`.
     - Nếu `isExplicitExit`: nếu chưa có `TeacherLeaveUtc`, gắn `TeacherLeaveUtc = now`, xóa `TeacherUnloadUtc = null`, `SaveChangesAsync(ct)`, gửi thông báo cho học sinh về quy định bảo vệ 30 phút (hoàn 100% / 60%).
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.LeaveSession` -> `ClassroomController.Leave` / `LeaveBeacon`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.SaveChangesAsync`; nội bộ `GetSessionLock`, `LoadSessionForProcessingAsync`, `ParseSystemState`, `GetActiveCommissionRateAsync`, `AsUtc`, `WithSystemState`, `MapSession`.

---

#### Hàm 41: `KeepAliveSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.KeepAliveSessionAsync`)
   - Vị trí: `L1352–L1391`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> KeepAliveSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default)`
2. **Nhiệm vụ:** Nhận tín hiệu heartbeat định kỳ (mỗi 45 giây hoặc ngay khi `pageshow`/tải lại trang) từ trình duyệt đang mở phòng học để xóa tag `_UNLOAD` (phân biệt reload/F5 với đóng tab thật sự).
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `ct`: từ `TutoringSessionsController.KeepAliveSession` (`POST api/tutoring/sessions/{id}/keep-alive`, L56–L61), gọi từ `ClassroomController.KeepAlive` (`L184`), kích hoạt bởi `sendKeepAlive()` trong `tv4-tutoring.js` (`L224–L245`).
4. **Logic xử lý chi tiết:**
   - Khóa `gate = GetSessionLock(maPhienHoc)`, nạp `session = await LoadSessionForProcessingAsync(maPhienHoc, ct)`.
   - Null -> `404`; không thuộc phòng -> `403`.
   - Nếu buổi học chưa nghiệm thu và chưa hủy:
     - Đọc `state = ParseSystemState(session.GhiChuBuoiHoc)`.
     - Nếu là HS (không phải GV) có `StudentUnloadUtc` mà chưa `StudentLeaveUtc` và chưa `StudentAbsent` -> xóa `StudentUnloadUtc = null`.
     - Nếu là GV (không phải HS) có `TeacherUnloadUtc` mà chưa `TeacherLeaveUtc` và chưa `TeacherAbsent` -> xóa `TeacherUnloadUtc = null`.
     - Nếu `updated` khác `state` -> ghi lại `GhiChuBuoiHoc` qua `WithSystemState` và `SaveChangesAsync(ct)`.
   - Trả về `SessionDto` hiện tại.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.KeepAliveSession` -> `ClassroomController.KeepAlive` -> JSON `{ ok: true }` cho `tv4-tutoring.js`.
   - Hàm bên ngoài được gọi: `db.SaveChangesAsync`; nội bộ `GetSessionLock`, `LoadSessionForProcessingAsync`, `ParseSystemState`, `WithSystemState`, `GetActiveCommissionRateAsync`, `MapSession`.

---

#### Hàm 42: `HandleUserLoggedOutAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.HandleUserLoggedOutAsync`)
   - Vị trí: `L1393–L1498`
   - Chữ ký: `public async Task<int> HandleUserLoggedOutAsync(int maNguoiDung, CancellationToken ct = default)`
2. **Nhiệm vụ:** Thực thi quy tắc đăng xuất khi đang trong ca học: tìm các phiên học đang diễn ra (hoặc sắp diễn ra trong 15 phút tới nhưng chưa quá `ThoiGianKetThuc`) mà người dùng đã vào phòng hoặc đang ở trạng thái unload, đánh dấu vắng mặt (`_ABSENT=1`) và kích hoạt bộ đếm rời phòng (`_ROI`) ngay lập tức.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung` (`int`), `ct`: gọi từ `AuthController.Logout` (`POST api/auth/logout`, `DONET_Academy.Backend/Controllers/AuthController.cs`, L94) trước khi thu hồi token bằng `UpdateSecurityStampAsync`.
4. **Logic xử lý chi tiết:**
   - Nếu `maNguoiDung <= 0` trả `0`.
   - Truy vấn `candidateSessionIds` (`AsNoTracking`) thỏa: chưa nghiệm thu, `DatLich.TrangThai` là `DaDat` hoặc `DangDienRa`, `ThoiGianBatDau <= now + 15m`, `ThoiGianKetThuc > now`, và người dùng là HS hoặc GV của phiên đó.
   - Duyệt từng `sessionId`:
     - Khóa `gate = GetSessionLock(sessionId)`, nạp `session = await LoadSessionForProcessingAsync(sessionId, ct)`.
     - Tái kiểm tra điều kiện hợp lệ (chưa nghiệm thu, chưa hủy, `AsUtc(slot.ThoiGianKetThuc) > checkNow`, không phải vừa là HS vừa là GV).
     - Nếu là HS và (`GioVaoHocSinh.HasValue || state.StudentUnloadUtc.HasValue`): nếu chưa có `StudentAbsent` hoặc `StudentLeaveUtc`, cập nhật `StudentAbsent = true`, `StudentUnloadUtc = null`, `StudentLeaveUtc = state.StudentLeaveUtc ?? checkNow`, `SaveChangesAsync(ct)`, tăng `updatedCount`, và gửi `SafeNotifyAsync` báo giáo viên (kích hoạt bộ đếm 15 phút).
     - Nếu là GV và (`GioVaoGiaoVien.HasValue || state.TeacherUnloadUtc.HasValue`): cập nhật tương tự (`TeacherAbsent = true`, `TeacherUnloadUtc = null`, `TeacherLeaveUtc = state.TeacherLeaveUtc ?? checkNow`), `SaveChangesAsync(ct)`, tăng `updatedCount`, và gửi `SafeNotifyAsync` báo học sinh (quy định bảo vệ 30 phút).
     - Catch lỗi (trừ `OperationCanceledException`): log warning và `db.ChangeTracker.Clear()`.
5. **Output & Nơi nhận Output:**
   - Trả về `int` (số phiên học đã cập nhật) về `AuthController.Logout`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.SaveChangesAsync`, `db.ChangeTracker.Clear()`, `ILogger.LogWarning`; nội bộ `GetSessionLock`, `LoadSessionForProcessingAsync`, `AsUtc`, `ParseSystemState`, `WithSystemState`.

---

#### Hàm 43: `CompleteSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.CompleteSessionAsync`)
   - Vị trí: `L1500–L1559`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> CompleteSessionAsync(int maNguoiDung, string role, int maPhienHoc, CompleteSessionRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Kiểm tra phân quyền và toàn bộ điều kiện nghiệp vụ (không cho học sinh tự kết thúc, không cho kết thúc trước giờ bắt đầu, giáo viên phải đã điểm danh, không đang tạm rời phòng và phải đạt tối thiểu 96% thời lượng buổi học) trước khi ủy quyền cho `CompleteSessionInternalAsync` nghiệm thu và quyết toán.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `request` (`CompleteSessionRequest`), `ct`: từ `TutoringSessionsController.CompleteSession` (`POST api/tutoring/sessions/{id}/complete`, L63–L68), nguồn từ `ClassroomController.Complete` (`L208`) hoặc `Teacher/ClassroomsController.Complete` (`L30`).
4. **Logic xử lý chi tiết:**
   - Khóa `gate = GetSessionLock(maPhienHoc)`, nạp `session = await LoadSessionForProcessingAsync(maPhienHoc, ct)`.
   - Null -> `404`.
   - Kiểm tra quyền: không phải GV, không phải HS, không phải Admin -> `403`. Nếu là HS (mà không phải GV/Admin) -> `403`.
   - Kiểm tra trạng thái: `DatLich.TrangThai == DaHuy` -> `400`; `YeuCauHuyBuoi.TrangThai == ChoDuyet` -> `409`; `DaHoanThanhNghiemThu` -> `409`.
   - Chặn kết thúc sớm trước giờ (kể cả Admin): `DateTime.UtcNow < AsUtc(scheduledSlot.ThoiGianBatDau)` -> `400`.
   - Nếu là giáo viên (`isTeacher && role != Tv1Roles.Admin`):
     - Chưa điểm danh (`!session.GioVaoGiaoVien.HasValue`) -> `400`.
     - Đang tạm rời phòng (`ParseTeacherLeaveTime(session.GhiChuBuoiHoc) != null`) -> `400`.
     - Tính ngưỡng 96% thời lượng: `requiredAt = slot.ThoiGianBatDau + TimeSpan.FromTicks((long)Math.Ceiling(duration.Ticks * 0.96))`. Nếu `DateTime.UtcNow < requiredAt` -> `400`.
   - Gọi `return await CompleteSessionInternalAsync(session, request, ct);`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.CompleteSession` -> `ClassroomController.Complete` / `Teacher/ClassroomsController.Complete`.
   - Hàm bên ngoài được gọi: Không gọi trực tiếp DB ghi hay wallet ngoài `LoadSessionForProcessingAsync`; ủy quyền cho hàm nội bộ `CompleteSessionInternalAsync` (cùng `GetSessionLock`, `AsUtc`, `ParseTeacherLeaveTime`).

---

#### Hàm 44: `CompleteSessionInternalAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L1561–L1633`
   - Chữ ký: `private async Task<Tv4ServiceResult<SessionDto>> CompleteSessionInternalAsync(PhienHoc1V1 session, CompleteSessionRequest request, CancellationToken ct)`
2. **Nhiệm vụ:** Thực hiện lõi nghiệm thu phiên học: gọi `IWalletService.QuyetToanBuoiHocAsync` giải phóng ký quỹ và chia doanh thu (80% giáo viên / 20% sàn hoặc theo `ChinhSachHoaHong`), cập nhật `PhienHoc1V1`, `DatLich`, `LichRanhGiaoVien` sang `HoanThanh` trong Transaction, xóa system tags khỏi ghi chú và gửi thông báo cho hai bên.
3. **Input & Nguồn cung cấp Input:**
   - `session` (`PhienHoc1V1`), `request` (`CompleteSessionRequest`), `ct`: gọi từ `JoinSessionAsync` (`L1169`), `CompleteSessionAsync` (`L1553`), `AutoCompleteOverdueSessionsAsync` (`L1804` Pass 1B, `L1860` Pass 2), `EvaluateInitial15MinNoShowForSessionAsync` (`L1992`).
4. **Logic xử lý chi tiết:**
   - Kiểm tra bảo vệ lần cuối: `DatLich == null` (`404`), `DaHuy` (`400`), có yêu cầu hủy `ChoDuyet` (`409`), `DaHoanThanhNghiemThu` (`409`).
   - Mở `tx = db.Database.IsRelational() ? await db.Database.BeginTransactionAsync(ct) : null;`.
   - Gọi `settleResult = await walletService.QuyetToanBuoiHocAsync(session.MaDatLich, ct)` TRƯỚC khi ghi trạng thái hoàn thành; nếu thất bại thì `tx?.RollbackAsync` và trả `400`.
   - Cập nhật `ThoiGianVaoThucTe ??= now`, `KetThucThucTe = now`, `DaHoanThanhNghiemThu = true`, `TrangThai = TrangThaiPhienHoc.DaHoanThanh`, làm sạch `GhiChuBuoiHoc` bằng `StripSystemTags(...)`.
   - Cập nhật `DatLich.TrangThai = HoanThanh` và `LichRanhGiaoVien.TrangThai = HoanThanh` (cập nhật `NextRowVersion()` nếu non-relational).
   - `SaveChangesAsync(ct)` và `tx?.CommitAsync(ct)`.
   - Gửi thông báo qua `SafeNotifyAsync` cho học sinh (mời đánh giá) và giáo viên (đã nhận học phí).
   - Bắt `Exception`: rollback `tx`, `db.ChangeTracker.Clear()`, log error và trả `500`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` cho các hàm gọi nội bộ (`CompleteSessionAsync`, `JoinSessionAsync`, `AutoCompleteOverdueSessionsAsync`, `EvaluateInitial15MinNoShowForSessionAsync`).
   - Hàm bên ngoài được gọi: `IWalletService.QuyetToanBuoiHocAsync` (`DONET_Academy.Infrastructure/Services/WalletService.cs`, L595–L680+), `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.Database.BeginTransactionAsync`, `db.SaveChangesAsync`, `db.ChangeTracker.Clear()`, `ILogger.LogError`; nội bộ `StripSystemTags`, `NextRowVersion`, `GetActiveCommissionRateAsync`, `MapSession`.

---

#### Hàm 45: `AutoCompleteOverdueSessionsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.AutoCompleteOverdueSessionsAsync`)
   - Vị trí: `L1635–L1884`
   - Chữ ký: `public async Task<int> AutoCompleteOverdueSessionsAsync(CancellationToken ct = default)`
2. **Nhiệm vụ:** Bộ máy quét nền chạy mỗi 15 giây thực hiện 5 lượt (Pass) xử lý tự động các phiên học 1-1:
   - **Pass 0:** Đóng web (`_UNLOAD=`) quá 10 phút trước khi hết giờ -> nâng cấp thành vắng mặt (`_ABSENT=1` + `_ROI`), hoặc xóa `_UNLOAD` nếu đóng tab sau `ThoiGianKetThuc`.
   - **Pass 1:** Quá mốc +15 phút đầu giờ chưa có `[SYS:STARTED_OK=1]` -> kiểm tra 3 kịch bản vắng mặt đầu giờ (`EvaluateInitial15MinNoShowForSessionAsync`).
   - **Pass 1A:** Giáo viên tạm rời phòng (`[SYS:GV_ROI=...]`) >= 30 phút (và rời trước `ThoiGianKetThuc`) -> đóng ca vi phạm & hoàn 100%/60% (`AutoRefundTeacherLeaveViolationAsync`).
   - **Pass 1B:** Học sinh rời phòng (`[SYS:HS_ROI=...]`) >= 15 phút trong khi giáo viên có mặt -> tự động kết thúc & quyết toán cho giáo viên (`CompleteSessionInternalAsync`).
   - **Pass 2:** Phiên học quá hạn `>= ThoiGianKetThuc + 2 giờ` -> nếu giáo viên có mặt thì tự động hoàn thành & quyết toán, nếu giáo viên vắng thì tự động hoàn tiền (`AutoRefundNoShowSessionAsync`).
3. **Input & Nguồn cung cấp Input:**
   - `ct` (`CancellationToken`): gọi từ `SessionAutoCompletionService.ExecuteAsync` (`DONET_Academy.Backend/BackgroundJobs/SessionAutoCompletionService.cs`, L24) mỗi 15 giây.
4. **Logic xử lý chi tiết:**
   - Dùng `handledSessionIds = new HashSet<int>()` để tránh một phiên được xử lý trùng ở các Pass kế tiếp trong cùng chu kỳ quét.
   - Mỗi phiên ứng viên ở mỗi Pass đều được bảo vệ bởi `GetSessionLock(sessionId)` (`WaitAsync`/`Release`), nạp lại bản ghi tracked qua `LoadSessionForProcessingAsync` (trừ Pass 1A tự nạp bên trong `AutoRefundTeacherLeaveViolationAsync`), tái kiểm tra điều kiện chống race condition, và bọc `try-catch` (trừ `OperationCanceledException`) với `db.ChangeTracker.Clear()` khi có lỗi.
   - Đếm tổng số phiên đã xử lý thành công vào `count`.
5. **Output & Nơi nhận Output:**
   - Trả về `int` (`count`) về `SessionAutoCompletionService.ExecuteAsync` để ghi log `Information` nếu `count > 0`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.PhienHoc1V1s`, `db.ChangeTracker.Clear()`, `ILogger.LogWarning`; nội bộ `GetSessionLock`, `LoadSessionForProcessingAsync`, `TryPromoteExpiredUnloadAsync`, `EvaluateInitial15MinNoShowForSessionAsync`, `ParseTeacherLeaveTime`, `AsUtc`, `AutoRefundTeacherLeaveViolationAsync`, `ParseStudentLeaveTime`, `ParseSystemState`, `CompleteSessionInternalAsync`, `AutoRefundNoShowSessionAsync`.

---

#### Hàm 46: `TryPromoteExpiredUnloadAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L1886–L1952`
   - Chữ ký: `private async Task<bool> TryPromoteExpiredUnloadAsync(PhienHoc1V1 session, DateTime now, CancellationToken ct)`
2. **Nhiệm vụ:** Thực thi **Rule 4** (đóng trình duyệt quá 10 phút chưa quay lại): nếu đóng tab sau `ThoiGianKetThuc` thì chỉ xóa tag `_UNLOAD` (không phạt); nếu đóng tab trước `ThoiGianKetThuc` và đã quá 10 phút thì xóa `_UNLOAD`, gắn `_ABSENT=1` và gắn mốc `_ROI` (kế thừa từ thời điểm `_UNLOAD` nếu chưa có), đồng thời gửi thông báo cho đối phương.
3. **Input & Nguồn cung cấp Input:**
   - `session` (`PhienHoc1V1`), `now` (`DateTime`), `ct`: gọi từ `JoinSessionAsync` (`L1119`) và Pass 0 của `AutoCompleteOverdueSessionsAsync` (`L1664`).
4. **Logic xử lý chi tiết:**
   - Bỏ qua nếu `session.DatLich == null || session.DaHoanThanhNghiemThu`.
   - Tính `endUtc = slot != null ? AsUtc(slot.ThoiGianKetThuc) : (DateTime?)null;`.
   - Xác định `clearStudentUnloadAfterEnd` / `clearTeacherUnloadAfterEnd` (nếu `UnloadUtc >= endUtc`).
   - Xác định `promoteStudent` / `promoteTeacher` (không thuộc trường hợp after-end và `(now - UnloadUtc).TotalMinutes >= 10`).
   - Nếu không có thay đổi nào -> trả `false`.
   - Cập nhật `SessionSystemState`, lưu `GhiChuBuoiHoc` qua `WithSystemState`, gọi `db.SaveChangesAsync(ct)`.
   - Gửi `SafeNotifyAsync` nếu `promoteStudent` (báo giáo viên kích hoạt 15p) hoặc `promoteTeacher` (báo học sinh kích hoạt 30p).
   - Trả về `promoteStudent || promoteTeacher` (lưu ý: nếu chỉ clear after-end thì trả `false`).
5. **Output & Nơi nhận Output:**
   - Trả về `Task<bool>` (`true` nếu có nâng cấp thành vắng mặt/rời phòng).
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.SaveChangesAsync`; nội bộ `ParseSystemState`, `AsUtc`, `WithSystemState`.

---

#### Hàm 47: `EvaluateInitial15MinNoShowForSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L1954–L2005`
   - Chữ ký:
     ```csharp
     private async Task<(bool Handled, string? Message)> EvaluateInitial15MinNoShowForSessionAsync(
         PhienHoc1V1 session,
         DateTime now,
         CancellationToken ct)
     ```
2. **Nhiệm vụ:** Đánh giá 3 kịch bản vắng mặt sau 15 phút kể từ `ThoiGianBatDau`:
   - Cả 2 có mặt (`studentPresent && teacherPresent`) -> gắn `[SYS:STARTED_OK=1]`.
   - **TH1 (HS có mặt, GV vắng):** gọi `AutoRefundNoShowSessionAsync(..., bothAbsent: false)` hoàn 100% học phí.
   - **TH2 (GV có mặt, HS vắng):** gọi `CompleteSessionInternalAsync` kết thúc & chuyển học phí cho giáo viên.
   - **TH3 (Cả 2 cùng vắng):** gọi `AutoRefundNoShowSessionAsync(..., bothAbsent: true)` hủy ca & hoàn 100% học phí cho học sinh.
3. **Input & Nguồn cung cấp Input:**
   - `session` (`PhienHoc1V1`), `now` (`DateTime`), `ct`: gọi từ `JoinSessionAsync` (`L1123`) và Pass 1 của `AutoCompleteOverdueSessionsAsync` (`L1701`).
4. **Logic xử lý chi tiết:**
   - Kiểm tra hợp lệ: `DatLich != null`, chưa nghiệm thu, trạng thái `DaDat`/`DangDienRa`, không có yêu cầu hủy `ChoDuyet`/`DaDuyet`, và `now >= AsUtc(slot.ThoiGianBatDau).AddMinutes(15)`.
   - Nếu `state.StartedOk` đã bật -> trả `(false, null)`.
   - Tính `studentPresent = GioVaoHocSinh.HasValue && !state.StudentAbsent` và `teacherPresent = GioVaoGiaoVien.HasValue && !state.TeacherAbsent`.
   - Thực thi 1 trong 4 nhánh (cả 2 có mặt / TH1 / TH2 / TH3).
5. **Output & Nơi nhận Output:**
   - Trả về `(bool Handled, string? Message)` cho `JoinSessionAsync` (để chặn join với `409` nếu ca đã đóng) và `AutoCompleteOverdueSessionsAsync` (để tăng `count` và đánh dấu `handledSessionIds`).
   - Hàm bên ngoài được gọi: `db.SaveChangesAsync`; nội bộ `AsUtc`, `ParseSystemState`, `WithSystemState`, `AutoRefundNoShowSessionAsync`, `CompleteSessionInternalAsync`.

---

#### Hàm 48: `AutoRefundNoShowSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L2007–L2180`
   - Chữ ký: `private async Task<bool> AutoRefundNoShowSessionAsync(int sessionId, bool bothAbsent, CancellationToken ct)`
2. **Nhiệm vụ:** Tự động hủy buổi học và hoàn 100% học phí về ví học sinh khi giáo viên vắng mặt đầu giờ hoặc cả hai bên đều vắng mặt (hoặc quá hạn 2h mà giáo viên không có mặt).
3. **Input & Nguồn cung cấp Input:**
   - `sessionId` (`int`), `bothAbsent` (`bool`), `ct`: gọi từ Pass 2 của `AutoCompleteOverdueSessionsAsync` (`L1868`) và TH1/TH3 của `EvaluateInitial15MinNoShowForSessionAsync` (`L1984`, `L2001`).
4. **Logic xử lý chi tiết:**
   - Nạp lại `session` từ DB và tái kiểm tra điều kiện (`!DaHoanThanhNghiemThu`, `!teacherPresent`, `DatLich` ở trạng thái `DaDat`/`DangDienRa`, không có yêu cầu hủy chờ/đã duyệt).
   - Xác định `actorUserId`: nếu `bothAbsent` ưu tiên `studentUserId`, ngược lại ưu tiên `teacherUserId`.
   - Mở transaction `tx` (nếu relational) và sao lưu giá trị cũ của `existingCancel` (nếu trước đó từng có `YeuCauHuyBuoi` bị `TuChoi`) để phục hồi thủ công nếu InMemory hoàn tiền thất bại.
   - Tạo mới hoặc cập nhật `YeuCauHuyBuoi` (`TrangThai = DaDuyet`, `DaDuyet = true`, `SoTienDuocHoan = booking.GiaTien`, `DungHan = true`), `SaveChangesAsync(ct)`.
   - Gọi `walletService.HoanTienHuyLichAsync(yc.MaYeuCauHuy, booking.MaDatLich, booking.GiaTien, ct, lyDoMoTa: noShowDesc)`. Nếu thất bại: rollback transaction (hoặc khôi phục `YeuCauHuyBuoi` trong InMemory), log warning, trả `false`.
   - Cập nhật `booking.TrangThai = DaHuy`, `slot.TrangThai = DaHuy`, `session.TrangThai = TrangThaiPhienHoc.VangMat`, làm sạch `GhiChuBuoiHoc`, `SaveChangesAsync(ct)` và `tx?.CommitAsync(ct)`.
   - Gửi thông báo qua `SafeNotifyAsync` tới cả học sinh và giáo viên theo từng kịch bản (`bothAbsent` hoặc GV vắng).
5. **Output & Nơi nhận Output:**
   - Trả về `Task<bool>` (`true` nếu hoàn tiền và hủy thành công).
   - Hàm bên ngoài được gọi: `IWalletService.HoanTienHuyLichAsync` (`DONET_Academy.Infrastructure/Services/WalletService.cs`, L354+), `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.Database.BeginTransactionAsync`, `db.SaveChangesAsync`, `db.ChangeTracker.Clear()`, `ILogger.LogWarning/LogError`; nội bộ `ParseSystemState`, `NextRowVersion`, `StripSystemTags`.

---

#### Hàm 49: `AutoRefundTeacherLeaveViolationAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L2182–L2350`
   - Chữ ký: `private async Task<bool> AutoRefundTeacherLeaveViolationAsync(int sessionId, DateTime gvLeftAtUtc, CancellationToken ct)`
2. **Nhiệm vụ:** Xử lý vi phạm khi giáo viên đã điểm danh vào phòng nhưng tạm rời phòng >= 30 phút (và rời trước `ThoiGianKetThuc`): đóng ca, ghi nhận vi phạm và hoàn tiền bảo vệ học sinh (100% nếu rời trước mốc 50% thời lượng buổi học, 60% nếu rời từ mốc 50% thời lượng trở đi).
3. **Input & Nguồn cung cấp Input:**
   - `sessionId` (`int`), `gvLeftAtUtc` (`DateTime`), `ct`: gọi từ `JoinSessionAsync` (`L1138`) và Pass 1A của `AutoCompleteOverdueSessionsAsync` (`L1745`).
4. **Logic xử lý chi tiết:**
   - Nạp lại `session` từ DB; kiểm tra `!DaHoanThanhNghiemThu`, `GioVaoGiaoVien != null`.
   - **Chống race condition với Rejoin:** đọc lại `latestGvLeft = ParseTeacherLeaveTime(session.GhiChuBuoiHoc)`; nếu không còn tag hoặc `< 30` phút -> trả `false`.
   - Kiểm tra `booking` (`DaDat`/`DangDienRa`), yêu cầu hủy (null hoặc `TuChoi`), `slot != null` và `AsUtc(latestGvLeft.Value) < AsUtc(slot.ThoiGianKetThuc)`.
   - Tính mốc 50% thời lượng:
     `halfTime = AsUtc(slot.ThoiGianBatDau) + TimeSpan.FromTicks((slot.ThoiGianKetThuc - slot.ThoiGianBatDau).Ticks / 2);`
     - `isBeforeHalf = AsUtc(latestGvLeft.Value) < halfTime;`
     - `refundAmount = isBeforeHalf ? booking.GiaTien : Math.Round(booking.GiaTien * 0.60m, 0, MidpointRounding.AwayFromZero);`
     - `refundPercent = isBeforeHalf ? 100 : 60;`
   - Mở transaction `tx` (nếu relational), tạo/cập nhật `YeuCauHuyBuoi` (`DaDuyet = true`, `DungHan = isBeforeHalf`, `SoTienDuocHoan = refundAmount`), `SaveChangesAsync(ct)`.
   - Gọi `walletService.HoanTienHuyLichAsync(yc.MaYeuCauHuy, booking.MaDatLich, refundAmount, ct, lyDoMoTa: ...)`. (Lưu ý: nếu `refundAmount < escrow.SoTien`, bên trong `WalletService.HoanTienHuyLichAsync` sẽ hoàn 60% cho HS và tất toán phần còn lại). Thất bại -> rollback/khôi phục InMemory, trả `false`.
   - Chuyển `booking.TrangThai = DaHuy`, `slot.TrangThai = DaHuy`, `session.TrangThai = VangMat`, ghép ghi chú vi phạm (cắt tối đa 500 ký tự), `SaveChangesAsync(ct)` và `tx?.CommitAsync(ct)`.
   - Gửi `SafeNotifyAsync` cho học sinh và giáo viên.
5. **Output & Nơi nhận Output:**
   - Trả về `Task<bool>` (`true` nếu xử lý vi phạm & hoàn tiền thành công).
   - Hàm bên ngoài được gọi: `IWalletService.HoanTienHuyLichAsync`, `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.Database.BeginTransactionAsync`, `db.SaveChangesAsync`, `db.ChangeTracker.Clear()`, `ILogger.LogWarning/LogError`; nội bộ `ParseTeacherLeaveTime`, `AsUtc`, `NextRowVersion`, `StripSystemTags`.

---

### Nhóm G: Module 8 — Đánh Giá Buổi Học (`L2352–L2532`)

#### Hàm 50: `CreateReviewAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.CreateReviewAsync`)
   - Vị trí: `L2352–L2485`
   - Chữ ký: `public async Task<Tv4ServiceResult<ReviewDto>> CreateReviewAsync(int maHoSoHocSinh, CreateReviewRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Cho phép học sinh gửi đánh giá sao (1–5) và bình luận cho một buổi học đã hoàn thành mà cả giáo viên và học sinh đều đã điểm danh tham gia; đồng thời tính lại `DanhGiaTB` trên `HoSoGiaoVien` (có cơ chế retry Optimistic Concurrency tối đa 3 lần) và gửi thông báo cho giáo viên.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoHocSinh` (`int`), `request` (`CreateReviewRequest`), `ct`: từ `TutoringReviewsController.CreateReview` (`POST api/tutoring/reviews`, `[Authorize(Roles = Tv1Roles.Student)]`, `DONET_Academy.Backend/Controllers/Tv4/TutoringReviewsController.cs`, L13–L18), nguồn từ `Student/TutorsController.SubmitReview` (`DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs`, L91–L100).
4. **Logic xử lý chi tiết:**
   - Nạp `booking` theo `request.MaDatLich` kèm `HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `PhienHoc1V1`, `DanhGia`.
   - Kiểm tra điều kiện:
     - `booking == null` -> `404`.
     - `booking.MaHoSoHocSinh != maHoSoHocSinh` -> `403`.
     - `booking.TrangThai != TrangThaiDatLich.HoanThanh` -> `400`.
     - `PhienHoc1V1 == null || GioVaoGiaoVien == null` -> `400` (GV chưa dạy không được đánh giá).
     - `PhienHoc1V1.GioVaoHocSinh == null` -> `400` (HS chưa điểm danh không được đánh giá).
     - `booking.DanhGia != null` -> `409` (chỉ đánh giá 1 lần).
   - Mở `tx` (nếu relational):
     - Thêm `DanhGia` mới (`SoSao`, `BinhLuan?.Trim()`, `NgayDanhGia = DateTime.UtcNow`) và `SaveChangesAsync(ct)` (`reviewSaved = true`).
     - Nếu `teacher != null`: vòng lặp tối đa `maxAttempts = 3` tính `avg = await db.DanhGias.Where(...).AverageAsync(r => (double)r.SoSao, ct)`, gán `teacher.DanhGiaTB = Math.Round(avg, 2)` (và `NextRowVersion()` nếu non-relational), `SaveChangesAsync(ct)`. Nếu gặp `DbUpdateConcurrencyException` khi `attempt < 3` thì `ReloadAsync(ct)` và tính lại.
     - `tx?.CommitAsync(ct)`.
   - Catch `DbUpdateConcurrencyException` (`409`), `DbUpdateException` (`409`), `Exception` (`500`) — rollback transaction hoặc hoàn tác thủ công `DanhGia` & trạng thái `teacher` trong InMemory.
   - Gọi `SafeNotifyAsync` thông báo tới `teacher.MaNguoiDung`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<ReviewDto>` (`201` hoặc `400/403/404/409/500`) về `TutoringReviewsController.CreateReview` -> `Student/TutorsController.SubmitReview`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync` (qua `SafeNotifyAsync`), `db.Database.BeginTransactionAsync`, `db.DanhGias.AverageAsync/Add/Remove`, `db.Entry(...).ReloadAsync`, `db.SaveChangesAsync`, `ILogger.LogWarning/LogError`; nội bộ `NextRowVersion`, `MapReview`.

---

#### Hàm 51: `GetTeacherReviewsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetTeacherReviewsAsync`)
   - Vị trí: `L2487–L2499`
   - Chữ ký: `public async Task<List<ReviewDto>> GetTeacherReviewsAsync(int maHoSoGiaoVien, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy toàn bộ danh sách đánh giá của một giáo viên cụ thể theo thứ tự mới nhất trước.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `ct`: từ `TutoringReviewsController.GetTeacherReviews` (`GET api/tutoring/reviews/teacher/{teacherId}`, `AllowAnonymous`, `DONET_Academy.Backend/Controllers/Tv4/TutoringReviewsController.cs`, L20–L22).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.DanhGias.AsNoTracking()` Include `DatLich.HoSoHocSinh.NguoiDung`, `DatLich.LichRanhGiaoVien.MonHoc`, `DatLich.LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`.
   - Lọc `r.DatLich != null && r.DatLich.LichRanhGiaoVien != null && r.DatLich.LichRanhGiaoVien.MaHoSoGiaoVien == maHoSoGiaoVien`.
   - Sắp xếp giảm dần theo `NgayDanhGia` và map qua `MapReview`.
5. **Output & Nơi nhận Output:**
   - Trả về `List<ReviewDto>` về `TutoringReviewsController.GetTeacherReviews` (HTTP 200 OK JSON).
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.DanhGias`; nội bộ `MapReview`.

---

#### Hàm 52: `GetAdminReviewsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetAdminReviewsAsync`)
   - Vị trí: `L2501–L2532`
   - Chữ ký:
     ```csharp
     public async Task<List<ReviewDto>> GetAdminReviewsAsync(
         int? maDatLich = null,
         int? teacherId = null,
         int? studentId = null,
         int? minStars = null,
         int? maxStars = null,
         CancellationToken ct = default)
     ```
2. **Nhiệm vụ:** Truy vấn toàn bộ đánh giá buổi học 1-1 trên hệ thống cho Admin tra cứu với bộ lọc mã đặt lịch, giáo viên, học sinh và khoảng số sao (`minStars`–`maxStars`).
3. **Input & Nguồn cung cấp Input:**
   - `maDatLich`, `teacherId`, `studentId`, `minStars`, `maxStars`, `ct`: từ `TutoringReviewsController.GetAdminReviews` (`GET api/tutoring/reviews/admin`, `[Authorize(Roles = Tv1Roles.Admin)]`, `DONET_Academy.Backend/Controllers/Tv4/TutoringReviewsController.cs`, L24–L32), nguồn từ `Admin/TutoringController.Reviews` (`DONET_Academy.Web/Areas/Admin/Controllers/TutoringController.cs`, L179–L181).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.DanhGias.AsNoTracking()` kèm Include thông tin học sinh, môn học, giáo viên.
   - Lọc lần lượt theo `maDatLich`, `teacherId`, `studentId`, `SoSao >= minStars`, `SoSao <= maxStars`.
   - Sắp xếp giảm dần theo `NgayDanhGia` và map qua `MapReview`.
5. **Output & Nơi nhận Output:**
   - Trả về `List<ReviewDto>` về `TutoringReviewsController.GetAdminReviews` -> `Admin/TutoringController.Reviews` -> `Areas/Admin/Views/Tutoring/Reviews.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.DanhGias`; nội bộ `MapReview`.


---

# Phần 3: Tầng Infrastructure Services (Hủy buổi & Cộng đồng) & Backend API Controllers (TV4)

Tài liệu này phân tích chi tiết 100% mã nguồn của 2 dịch vụ cốt lõi còn lại tại tầng `DONET_Academy.Infrastructure` (`CancellationService.cs`, `CommunityService.cs`) và toàn bộ 7 Backend API Controllers thuộc khu vực TV4 tại `DONET_Academy.Backend\Controllers\Tv4\` (cùng các liên kết chéo với Web BFF Controllers, JavaScript, dịch vụ TV1/TV5 và cơ sở dữ liệu).

---

## Mục 1. `DONET_Academy.Infrastructure\Services\CancellationService.cs`

- **Đường dẫn:** `DONET_Academy.Infrastructure\Services\CancellationService.cs`
- **Tầng kiến trúc:** `Infrastructure` (Service nghiệp vụ triển khai `ICancellationService`, đăng ký Scoped trong `TeamModuleExtensions.AddTv4Module`, dòng 63).
- **Khu vực nghiệp vụ:** Module 7 (TV4) — Chính sách hủy buổi học động (`ChinhSachHuy`), Yêu cầu hủy buổi 1-1 theo Phương án A (luôn qua Admin phê duyệt theo UML 3.7 & 5.3), Hoàn tiền / Quyết toán qua `IWalletService` (TV5) và Thông báo qua `INotificationService` (TV1).

### 1.1. Primary Constructor `CancellationService(...)`
- **Chữ ký & Vị trí:**
  `public sealed class CancellationService(ApplicationDbContext db, IWalletService walletService, INotificationService notificationService, ILogger<CancellationService> logger) : ICancellationService` (Dòng 15–19)
- **Nhiệm vụ chính:** Khởi tạo dịch vụ hủy buổi với các phụ thuộc được DI container của `DONET_Academy.Backend` tiêm vào.
- **Input & Nguồn cấp Input:**
  - `db` (`ApplicationDbContext`): Từ EF Core DI (`DONET_Academy.Infrastructure.Data`), kết nối SQL Server hoặc InMemoryDemo.
  - `walletService` (`IWalletService`): Đăng ký bởi `AddTv5Module` (`WalletService`), xử lý hoàn tiền hoặc quyết toán khi hủy buổi.
  - `notificationService` (`INotificationService`): Đăng ký bởi `AddTv1Module` (`NotificationService`), lưu bảng `ThongBao` và đẩy realtime qua `NotificationHub`.
  - `logger` (`ILogger<CancellationService>`): Logger hệ thống của ASP.NET Core.
- **Logic xử lý chi tiết:** Sử dụng cú pháp Primary Constructor của C# lưu các dependency vào scope của class; không thực hiện truy vấn DB hay side-effect lúc khởi tạo.
- **Output & Nơi nhận Output:** Instance `CancellationService` implement `ICancellationService`, được inject vào `TutoringCancellationsController` (`DONET_Academy.Backend\Controllers\Tv4\TutoringCancellationsController.cs`).

### 1.2. `NextRowVersion()` (private helper)
- **Chữ ký & Vị trí:** `private static byte[] NextRowVersion()` (Dòng 21)
- **Nhiệm vụ chính:** Sinh mảng 8 byte ngẫu nhiên làm token `RowVersion` mới khi cập nhật `LichRanhGiaoVien` trên môi trường non-relational (`InMemoryDemo`).
- **Input & Nguồn cấp Input:** Không có tham số; dùng `Guid.NewGuid().ToByteArray().Take(8).ToArray()`.
- **Logic xử lý chi tiết:** Vì EF Core InMemory provider không tự sinh cột `[Timestamp] RowVersion` như SQL Server, helper tạo 8 byte từ `Guid` mới để đảm bảo concurrency token thay đổi sau mỗi lần cập nhật trạng thái slot.
- **Output & Nơi nhận Output:** Trả về `byte[]` (8 bytes), dùng trong `ReviewCancellationAsync` (dòng 487) khi `!db.Database.IsRelational()`.

### 1.3. `SafeNotifyAsync(...)` (private helper)
- **Chữ ký & Vị trí:** `private async Task SafeNotifyAsync(int maNguoiDung, string tieuDe, string noiDung)` (Dòng 23–33)
- **Nhiệm vụ chính:** Gửi thông báo tới người dùng một cách an toàn, đảm bảo lỗi gửi thông báo không làm gián đoạn hoặc fail luồng nghiệp vụ hủy/duyệt hủy.
- **Input & Nguồn cấp Input:** `maNguoiDung`, `tieuDe`, `noiDung` truyền từ `RequestCancellationAsync` (dòng 269, 275, 285, 322) và `ReviewCancellationAsync` (dòng 519, 542, 558).
- **Logic xử lý chi tiết:**
  - Gọi `await notificationService.TaoThongBaoAsync(maNguoiDung, tieuDe, noiDung)`.
  - Bắt mọi `Exception` (ví dụ `KeyNotFoundException`, `ArgumentException` hoặc lỗi SignalR/DB) và ghi cảnh báo qua `logger.LogWarning(...)` mà không ném lại ngoại lệ.
- **Output & Nơi nhận Output:** `Task`; ghi bản ghi vào bảng `ThongBao` và đẩy sự kiện `"NotificationReceived"` tới group `NotificationHub.UserGroup(maNguoiDung)` (qua `NotificationService.cs`, dòng 22–27).

### 1.4. `AsUtc(DateTime dt)` và `AsUtc(DateTime? dt)` (private helpers)
- **Chữ ký & Vị trí:**
  - `private static DateTime AsUtc(DateTime dt)` (Dòng 35–36)
  - `private static DateTime? AsUtc(DateTime? dt)` (Dòng 38–39)
- **Nhiệm vụ chính:** Chuẩn hóa `DateTime.Kind` thành `DateTimeKind.Utc` trước khi serialize ra DTO trả về API.
- **Input & Nguồn cấp Input:** Giá trị `DateTime` / `DateTime?` đọc từ các entity `ChinhSachHuy`, `LichRanhGiaoVien`, `DatLich`, `YeuCauHuyBuoi`, `HoanTien` (thường đọc từ DB với `Kind = Unspecified`).
- **Logic xử lý chi tiết:**
  - Nếu `dt.Kind == DateTimeKind.Utc`, giữ nguyên; ngược lại gọi `DateTime.SpecifyKind(dt, DateTimeKind.Utc)` (không dịch múi giờ, chỉ gắn nhãn UTC để JSON serialize có hậu tố `Z`).
  - Overload nullable kiểm tra `dt.HasValue ? AsUtc(dt.Value) : null`.
- **Output & Nơi nhận Output:** `DateTime` / `DateTime?` có `Kind = Utc`, dùng trong `MapPolicy` và `MapCancellation`.

### 1.5. `MapPolicy(ChinhSachHuy p)` (private helper)
- **Chữ ký & Vị trí:** `private static CancelPolicyDto MapPolicy(ChinhSachHuy p)` (Dòng 41–48)
- **Nhiệm vụ chính:** Ánh xạ entity `ChinhSachHuy` sang contract `CancelPolicyDto`.
- **Input & Nguồn cấp Input:** Entity `ChinhSachHuy` từ `GetActivePolicyAsync`, `GetPolicyHistoryAsync`, `UpdatePolicyAsync`.
- **Logic xử lý chi tiết:** Tạo `CancelPolicyDto` gồm `MaChinhSachHuy`, `TenChinhSach`, `SoGioTruocBuoiHoc`, `TiLeHoanTien`, `MoTa`, `AsUtc(p.HieuLucTu)`, `TrangThai`.
- **Output & Nơi nhận Output:** `CancelPolicyDto`, trả ra qua các phương thức đọc/cập nhật chính sách.

### 1.6. `MapCancellation(...)` (private helper)
- **Chữ ký & Vị trí:** `private static CancellationDto MapCancellation(YeuCauHuyBuoi y, string requesterName, ChinhSachHuy? fallbackPolicy = null)` (Dòng 50–75)
- **Nhiệm vụ chính:** Ánh xạ entity `YeuCauHuyBuoi` (cùng navigation `DatLich`, `LichRanhGiaoVien`, `MonHoc`, `HoSoHocSinh`, `HoSoGiaoVien`, `ChinhSachHuy`, `HoanTien`, `PhienHoc1V1`) sang `CancellationDto`.
- **Input & Nguồn cấp Input:** `YeuCauHuyBuoi` đã load navigation từ DB, `requesterName` từ `GetRequesterNameAsync` hoặc dictionary `requesterNames`, và `fallbackPolicy` nếu `DatLich.ChinhSachHuy` là `null`.
- **Logic xử lý chi tiết:**
  - Lấy `policy = d.ChinhSachHuy ?? fallbackPolicy`.
  - Thời gian buổi học lấy `AsUtc(slot?.ThoiGianBatDau ?? d.ThoiGianDat)`, thời gian hủy lấy `AsUtc(y.ThoiGianHuy)`.
  - `DaHoanTien = y.HoanTien != null && y.HoanTien.TrangThai`, `NgayHoanTien = AsUtc(y.HoanTien?.NgayHoanTien)`.
  - Fallback nếu thiếu policy: `SoGioTruocBuoiHoc = policy?.SoGioTruocBuoiHoc ?? 48`, `TiLeHoanChinhSach = policy?.TiLeHoanTien ?? 1.0`, `TenChinhSachHuy = policy?.TenChinhSach`.
  - Gắn `MaPhienHoc = d.PhienHoc1V1?.MaPhienHoc`.
- **Output & Nơi nhận Output:** `CancellationDto`, trả về từ `RequestCancellationAsync`, `GetAllCancellationsAsync`, `ReviewCancellationAsync`.

### 1.7. `GetRequesterNameAsync(...)` (private helper)
- **Chữ ký & Vị trí:** `private async Task<string> GetRequesterNameAsync(YeuCauHuyBuoi y, CancellationToken ct)` (Dòng 77–90)
- **Nhiệm vụ chính:** Lấy họ tên (`HoTen`) của người gửi yêu cầu hủy (`y.MaNguoiDungHuy`).
- **Input & Nguồn cấp Input:** `YeuCauHuyBuoi y` từ `RequestCancellationAsync` hoặc `ReviewCancellationAsync`.
- **Logic xử lý chi tiết:**
  1. Kiểm tra nhanh trong bộ nhớ nếu `y.MaNguoiDungHuy` trùng học sinh hoặc giáo viên của `DatLich` và đã có sẵn `NguoiDung.HoTen` thì trả về ngay không cần query DB.
  2. Nếu không khớp (ví dụ Admin hủy hộ hoặc navigation thiếu), truy vấn `db.NguoiDungs.AsNoTracking().Where(n => n.MaNguoiDung == y.MaNguoiDungHuy).Select(n => n.HoTen).FirstOrDefaultAsync(ct) ?? "Người dùng"`.
- **Output & Nơi nhận Output:** `Task<string>` truyền vào `MapCancellation`.

### 1.8. `GetActivePolicyAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<CancelPolicyDto> GetActivePolicyAsync(CancellationToken ct = default)` (Dòng 92–113)
- **Nhiệm vụ chính:** Lấy phiên bản Chính sách hủy đang có hiệu lực (`TrangThai == true`) mới nhất.
- **Input & Nguồn cấp Input:** `CancellationToken ct` từ `TutoringCancellationsController.GetActivePolicy`.
- **Logic xử lý chi tiết:**
  - Truy vấn `db.ChinhSachHuys.AsNoTracking().Where(x => x.TrangThai).OrderByDescending(x => x.HieuLucTu).ThenByDescending(x => x.MaChinhSachHuy).FirstOrDefaultAsync(ct)`.
  - Nếu tìm thấy, gọi `MapPolicy(policy)`.
  - Nếu DB chưa có bản ghi nào active, khởi tạo đối tượng `new ChinhSachHuy()` mặc định (`MaChinhSachHuy = 0`, `TenChinhSach = "Hủy trước 48 giờ hoàn 100%"`, `SoGioTruocBuoiHoc = 48`, `TiLeHoanTien = 1.0`, `HieuLucTu = DateTime.UtcNow`, `TrangThai = true`).
- **Output & Nơi nhận Output:** `CancelPolicyDto` -> trả về qua `GET api/tutoring/cancellations/policy` tới `TutorsController.Index`, `Admin/ModerationController.Index`, và `Admin/SettingsController.Index`.

### 1.9. `GetPolicyHistoryAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<List<CancelPolicyDto>> GetPolicyHistoryAsync(CancellationToken ct = default)` (Dòng 115–125)
- **Nhiệm vụ chính:** Lấy toàn bộ lịch sử các phiên bản chính sách hủy đã từng ban hành (kể cả bản cũ đã tắt).
- **Input & Nguồn cấp Input:** `CancellationToken ct` từ `TutoringCancellationsController.GetPolicyHistory`.
- **Logic xử lý chi tiết:** Truy vấn `db.ChinhSachHuys.AsNoTracking()` sắp xếp theo `TrangThai` giảm dần (bản đang hiệu lực lên đầu), rồi `HieuLucTu` giảm dần, rồi `MaChinhSachHuy` giảm dần; map từng phần tử bằng `MapPolicy`.
- **Output & Nơi nhận Output:** `List<CancelPolicyDto>` -> trả về qua `GET api/tutoring/cancellations/admin/policies` tới `Admin/ModerationController.Index`.

### 1.10. `UpdatePolicyAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<CancelPolicyDto>> UpdatePolicyAsync(UpdateCancelPolicyRequest request, CancellationToken ct = default)` (Dòng 127–167)
- **Nhiệm vụ chính:** Ban hành phiên bản chính sách hủy mới (theo mô hình append-only versioning: vô hiệu hóa bản cũ, tạo bản mới để các `DatLich` cũ vẫn giữ nguyên tham chiếu `MaChinhSachHuy` lúc đặt).
- **Input & Nguồn cấp Input:** `UpdateCancelPolicyRequest(TenChinhSach, SoGioTruocBuoiHoc, TiLeHoanTien, MoTa)` từ `TutoringCancellationsController.UpdatePolicy` (nguồn Web: `Admin/ModerationController.UpdatePolicy`).
- **Logic xử lý chi tiết:**
  1. Validate dữ liệu:
     - `tenChinhSach = (request.TenChinhSach ?? string.Empty).Trim()`. Nếu `Length < 3` -> Fail `400`.
     - `request.SoGioTruocBuoiHoc` ngoài `[1, 720]` -> Fail `400`.
     - `request.TiLeHoanTien` là `NaN`, `Infinity`, `< 0.0` hoặc `> 1.0` -> Fail `400`.
  2. Mở transaction nếu `db.Database.IsRelational()`.
  3. Tìm tất cả `ChinhSachHuys` đang `TrangThai == true` và set `TrangThai = false`.
  4. Tạo `new ChinhSachHuy` mới với `HieuLucTu = DateTime.UtcNow`, `TrangThai = true`, `MoTa` đã trim (hoặc `null`), thêm vào `db.ChinhSachHuys`, `SaveChangesAsync`, commit transaction.
  5. Bắt exception -> rollback (nếu có tx), log error và Fail `500`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<CancelPolicyDto>` với status `201` khi thành công (`Ok(MapPolicy(newPolicy), ..., 201)`), hoặc `400`/`500` khi lỗi -> trả về `TutoringCancellationsController.UpdatePolicy`.

### 1.11. `RequestCancellationAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<CancellationDto>> RequestCancellationAsync(int maNguoiDung, string role, CreateCancellationRequest request, CancellationToken ct = default)` (Dòng 169–334)
- **Nhiệm vụ chính:** Tiếp nhận yêu cầu hủy buổi học 1-1 từ Học sinh, Giáo viên hoặc Admin; kiểm tra điều kiện hợp lệ, tính `DungHan` và `SoTienDuocHoan`, lưu `YeuCauHuyBuoi` ở trạng thái `ChoDuyet` (Phương án A: luôn chờ Admin duyệt, chưa đụng ví) và gửi thông báo cho đối tác + tất cả Admin.
- **Input & Nguồn cấp Input:** `maNguoiDung` (claim `donet:user`), `role` (`CurrentRole` từ `TutoringCancellationsController.RequestCancellation`), `CreateCancellationRequest(MaDatLich, LyDoHuy)` (nguồn Web: `Student/TutorsController.RequestCancel`, `Teacher/ClassroomsController.RequestCancel`, `ClassroomController.CancelByTeacher`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `lyDoHuy = (request.LyDoHuy ?? string.Empty).Trim()` phải `>= 5` ký tự, ngược lại Fail `400`.
  2. Tải `DatLich` kèm `HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `ChinhSachHuy`, `YeuCauHuyBuoi`, `PhienHoc1V1`. Nếu không có -> Fail `404`.
  3. Kiểm tra quyền: `isStudent = booking.HoSoHocSinh?.MaNguoiDung == maNguoiDung`; `isTeacher = booking.LichRanhGiaoVien?.HoSoGiaoVien?.MaNguoiDung == maNguoiDung`. Nếu `!isStudent && !isTeacher && role != Tv1Roles.Admin` -> Fail `403`.
  4. Kiểm tra trạng thái lịch: nếu `booking.TrangThai` là `HoanThanh` hoặc `DaHuy`, hoặc `booking.PhienHoc1V1?.DaHoanThanhNghiemThu == true` -> Fail `400`.
  5. Kiểm tra trùng yêu cầu: nếu `booking.YeuCauHuyBuoi != null` và `TrangThai` là `ChoDuyet` hoặc `DaDuyet` -> Fail `409`. (Nếu trước đó bị `TuChoi` thì cho phép gửi lại bằng cách tái sử dụng bản ghi).
  6. Kiểm tra mốc thời gian theo vai trò (`now = DateTime.UtcNow`, `slotStart`, `slotEnd` mặc định `slotStart.AddMinutes(90)`):
     - Học sinh (không phải GV/Admin): cấm hủy nếu `booking.TrangThai == TrangThaiDatLich.DangDienRa || slotStart <= now` -> Fail `400`.
     - Giáo viên (không phải Admin): cấm hủy nếu `slotEnd <= now` -> Fail `400`.
  7. Xác định chính sách áp dụng `policy`: ưu tiên `booking.ChinhSachHuy` (snapshot gắn lúc đặt lịch); nếu null mới fallback sang `ChinhSachHuys` active mới nhất hoặc `new ChinhSachHuy()`.
  8. Tính công thức hoàn tiền:
     - `isTeacherOrAdmin = isTeacher || role == Tv1Roles.Admin`
     - `dungHan = isTeacherOrAdmin || policy.DuDieuKienHoan(slotStart, now)` (trong `ChinhSachHuy.cs`, dòng 48–49: `(thoiGianBatDauBuoiHoc - thoiDiemYeuCau).TotalHours >= SoGioTruocBuoiHoc`)
     - `tiLeHoan = isTeacherOrAdmin ? 1.0 : (dungHan ? policy.TiLeHoanTien : 0.0)`
     - `refundAmount = Math.Round(booking.GiaTien * (decimal)tiLeHoan, 0, MidpointRounding.AwayFromZero)`
  9. Tạo mới hoặc tái sử dụng `YeuCauHuyBuoi` với `TrangThai = TrangThaiYeuCauHuy.ChoDuyet`, `DaDuyet = false`, `NguoiDuyet = null`, `ThoiGianHuy = now`, `SoTienDuocHoan = refundAmount`, `DungHan = dungHan`; gọi `db.SaveChangesAsync(ct)`.
  10. Gửi thông báo qua `SafeNotifyAsync`:
      - Nếu Admin hủy hộ (`!isStudent && !isTeacher`): báo cho cả `studentUserId` và `teacherUserId` (nếu khác `maNguoiDung`).
      - Nếu Học sinh hoặc Giáo viên hủy: báo cho bên đối tác (`counterpartyId`).
      - Truy vấn danh sách `adminUserIds` qua `VaiTros` (`TenVaiTro == Tv1Roles.Admin`) -> `TaiKhoan_VaiTros` -> `NguoiDungs` và gửi thông báo tóm tắt (`adminSummary`) cho từng Admin.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<CancellationDto>` với status `201` (`Ok(dto, msg, 201)`), trả về `TutoringCancellationsController.RequestCancellation` (rồi trả JSON cho Web BFF Controller).

### 1.12. `GetAllCancellationsAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<List<CancellationDto>> GetAllCancellationsAsync(string? statusFilter = null, CancellationToken ct = default)` (Dòng 336–376)
- **Nhiệm vụ chính:** Lấy danh sách toàn bộ yêu cầu hủy buổi học cho màn hình Kiểm duyệt Admin, có hỗ trợ lọc theo trạng thái.
- **Input & Nguồn cấp Input:** `statusFilter` (`string?`, ví dụ `"ChoDuyet"`, `"DaDuyet"`, `"TuChoi"`) từ `TutoringCancellationsController.GetAllForAdmin`.
- **Logic xử lý chi tiết:**
  1. Query `db.YeuCauHuyBuois.AsNoTracking()` kèm `HoanTien` và toàn bộ graph `DatLich` (`HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `ChinhSachHuy`, `PhienHoc1V1`).
  2. Nếu `statusFilter` parse được thành `TrangThaiYeuCauHuy`, lọc `Where(y => y.TrangThai == statusEnum)`.
  3. Sắp xếp giảm dần theo `ThoiGianHuy`. Nếu rỗng trả `[]`.
  4. Batch-load họ tên người yêu cầu hủy vào dictionary `requesterNames` (tránh N+1 query).
  5. Nếu có bản ghi thiếu `DatLich.ChinhSachHuy`, query 1 lần `fallbackPolicy` đang active.
  6. Map sang `List<CancellationDto>` bằng `MapCancellation`.
- **Output & Nơi nhận Output:** `List<CancellationDto>`, trả về `TutoringCancellationsController.GetAllForAdmin` -> `Admin/ModerationController.Index`.

### 1.13. `ReviewCancellationAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<CancellationDto>> ReviewCancellationAsync(int adminUserId, int maYeuCauHuy, ReviewCancellationRequest request, CancellationToken ct = default)` (Dòng 378–573)
- **Nhiệm vụ chính:** Admin phê duyệt (`Approve = true`) hoặc từ chối (`Approve = false`) một yêu cầu hủy buổi học; thực hiện hoàn tiền/quyết toán ví thông qua `IWalletService`, cập nhật trạng thái `YeuCauHuyBuoi`, `DatLich`, `LichRanhGiaoVien`, `PhienHoc1V1` và thông báo cho các bên liên quan.
- **Input & Nguồn cấp Input:** `adminUserId` (claim `donet:user`), `maYeuCauHuy` (route `{id}`), `ReviewCancellationRequest(Approve, GhiChu)` từ `TutoringCancellationsController.ReviewCancellation` (nguồn Web: `Admin/ModerationController.ReviewCancellation`).
- **Logic xử lý chi tiết:**
  1. Load `YeuCauHuyBuoi` kèm `HoanTien`, `DatLich`, `HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `ChinhSachHuy`, `PhienHoc1V1`.
  2. Kiểm tra điều kiện:
     - `yc?.DatLich == null` -> Fail `404`.
     - `yc.TrangThai != TrangThaiYeuCauHuy.ChoDuyet` -> Fail `409`.
     - `yc.DatLich.TrangThai` là `HoanThanh` / `DaHuy`, hoặc `PhienHoc1V1?.DaHoanThanhNghiemThu == true` -> Fail `409`.
     - Nếu `request.Approve == true` và người gửi hủy là chính học sinh (`yc.MaNguoiDungHuy == studentUserIdCheck`) trong khi cả học sinh và giáo viên đều đã điểm danh (`GioVaoHocSinh != null && GioVaoGiaoVien != null`) -> Fail `409` ("Hai bên đã điểm danh tham gia buổi học này, không thể duyệt hủy hoàn tiền cho học sinh.").
  3. Lấy `effectivePolicy` và `policyHours` để soạn nội dung thông báo.
  4. Mở transaction nếu `db.Database.IsRelational()`.
  5. **Nhánh `request.Approve == true` (Phê duyệt hủy):**
     - **Xử lý dòng tiền TRƯỚC khi đổi trạng thái DB** (chú thích dòng 433–434 nhằm an toàn cho chế độ In-Memory không hỗ trợ rollback transaction):
       - Nếu `yc.SoTienDuocHoan > 0`: xây dựng `lyDoMoTa` phù hợp (GV hủy / Admin hủy / hoàn một phần / hoàn theo chính sách) và gọi `walletService.HoanTienHuyLichAsync(yc.MaYeuCauHuy, booking.MaDatLich, yc.SoTienDuocHoan, ct, lyDoMoTa)`. (Lưu ý bên trong `WalletService`: nếu hoàn 100% sẽ giải phóng `KhoanTamGiu`, trừ `SoDuDongBang`, cộng `SoDuKhaDung` ví HS, tạo `GiaoDichVi` + `HoanTien`; nếu hoàn một phần sẽ hoàn phần đó cho HS và chia phần còn lại cho GV & sàn qua `PhanChiaDoanhThu`).
       - Nếu `yc.SoTienDuocHoan == 0`: gọi `walletService.QuyetToanBuoiHocAsync(booking.MaDatLich, ct)` để giải phóng tiền tạm giữ và quyết toán cho giáo viên + sàn theo chính sách hoa hồng.
     - Nếu `!walletRes.Success`: rollback tx (nếu có) và trả Fail `400`.
     - Nếu `yc.SoTienDuocHoan == 0` và chưa có bản ghi `HoanTien` cho `yc.MaYeuCauHuy`, tạo thêm bản ghi `HoanTien` (`SoTienHoan = 0`, `MaGiaoDichVi = null`, `TrangThai = true`) để ghi nhận đã tất toán quy trình hoàn/hủy.
     - Cập nhật trạng thái entity:
       - `yc.TrangThai = TrangThaiYeuCauHuy.DaDuyet`, `yc.DaDuyet = true`, `yc.NguoiDuyet = adminUserId`.
       - `booking.TrangThai = TrangThaiDatLich.DaHuy`, `booking.NguoiHuy = yc.MaNguoiDungHuy`.
       - `slot.TrangThai = TrangThaiLichRanh.DaHuy` (kèm cập nhật `slot.RowVersion = NextRowVersion()` nếu non-relational). *(Theo comment dòng 483: Phương án A chuẩn UML `DatLich.MaLichRanh [UQ]`: đánh dấu slot là `DaHuy` thay vì mở lại `Trong`).*
       - Nếu `booking.PhienHoc1V1 != null`: set `TrangThai = TrangThaiPhienHoc.VangMat`.
     - `SaveChangesAsync`, commit transaction.
     - Gửi thông báo qua `SafeNotifyAsync` tới `studentUserId` (phân biệt hoàn 100% / hoàn một phần / đúng hạn 0% / hủy muộn 0đ) và `teacherUserId`.
     - Reload reference `yc.HoanTien` (`db.Entry(yc).Reference(x => x.HoanTien).LoadAsync(ct)`) và trả `Ok(MapCancellation(...))`.
  6. **Nhánh `request.Approve == false` (Từ chối hủy):**
     - Set `yc.TrangThai = TrangThaiYeuCauHuy.TuChoi`, `yc.DaDuyet = false`, `yc.NguoiDuyet = adminUserId`.
     - `SaveChangesAsync`, commit transaction.
     - Gửi `SafeNotifyAsync` cho `yc.MaNguoiDungHuy` báo buổi học vẫn diễn ra bình thường (kèm `request.GhiChu` nếu có).
     - Trả `Ok(MapCancellation(...), "Đã từ chối yêu cầu hủy buổi học.")`.
  7. Bắt `Exception`: rollback tx, log error, trả Fail `500`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<CancellationDto>` (`200`, `400`, `404`, `409`, `500`), trả về `TutoringCancellationsController.ReviewCancellation` -> `Admin/ModerationController.ReviewCancellation`.

---

## Mục 2. `DONET_Academy.Infrastructure\Services\CommunityService.cs`

- **Đường dẫn:** `DONET_Academy.Infrastructure\Services\CommunityService.cs`
- **Tầng kiến trúc:** `Infrastructure` (Service nghiệp vụ triển khai `ICommunityService`, đăng ký Scoped trong `TeamModuleExtensions.AddTv4Module`, dòng 64).
- **Khu vực nghiệp vụ:** Module 16 (TV4) — Diễn đàn Cộng đồng (`BaiDang`), Bình luận (`BinhLuan`), Vote 1 phiếu/người (`Vote`), Báo cáo vi phạm (`BaoCaoViPham`) & Kiểm duyệt Admin (bao gồm khóa tài khoản giáo viên vi phạm và tự động hoàn tiền 100% các buổi học đang hoạt động của giáo viên đó).

### 2.1. Primary Constructor & Static Lock Field `CommunityService(...)`
- **Chữ ký & Vị trí:**
  - `public sealed class CommunityService(ApplicationDbContext db, IWalletService walletService, INotificationService notificationService, ILogger<CommunityService> logger) : ICommunityService` (Dòng 15–19)
  - `private static readonly ConcurrentDictionary<int, SemaphoreSlim> _postVoteLocks = new();` (Dòng 21)
- **Nhiệm vụ chính:** Khởi tạo dịch vụ Cộng đồng & Kiểm duyệt với DbContext, Ví, Thông báo, Logger và từ điển khóa đồng bộ theo từng bài viết (`MaBaiDang`) để chống race condition khi nhiều người vote cùng lúc.
- **Input & Nguồn cấp Input:** `db`, `walletService`, `notificationService`, `logger` từ DI container (`AddTv1Module`, `AddTv4Module`, `AddTv5Module`).
- **Logic xử lý chi tiết:** `_postVoteLocks` là static dictionary giữ một `SemaphoreSlim(1, 1)` cho mỗi `maBaiDang` khi thực hiện `ToggleVoteAsync`.
- **Output & Nơi nhận Output:** Instance `CommunityService` được inject vào `CommunityController` và `ModerationController` (`DONET_Academy.Backend\Controllers\Tv4\`).

### 2.2. `SafeNotifyAsync(...)` (private helper)
- **Chữ ký & Vị trí:** `private async Task SafeNotifyAsync(int maNguoiDung, string tieuDe, string noiDung, string? linkLienKet = null)` (Dòng 23–33)
- **Nhiệm vụ chính:** Gửi thông báo (kèm `linkLienKet`) tới người dùng một cách an toàn.
- **Input & Nguồn cấp Input:** Được gọi từ `AddCommentAsync` (dòng 278) và `ResolveReportAsync` (dòng 758, 774, 777, 786).
- **Logic xử lý chi tiết:** Bọc `await notificationService.TaoThongBaoAsync(maNguoiDung, tieuDe, noiDung, linkLienKet)` trong `try/catch`; nếu lỗi thì ghi `logger.LogWarning`, không ném ngoại lệ ra luồng chính.
- **Output & Nơi nhận Output:** Ghi bảng `ThongBao` và đẩy realtime qua `NotificationHub`.

### 2.3. `EnsureUtc(DateTime dt)` (private helper)
- **Chữ ký & Vị trí:** `private static DateTime EnsureUtc(DateTime dt)` (Dòng 35–36)
- **Nhiệm vụ chính:** Đảm bảo `DateTime` có `DateTimeKind.Utc`.
- **Input & Nguồn cấp Input:** `NgayDang`, `NgayBinhLuan`, `NgayTao` từ các entity `BaiDang`, `BinhLuan`, `BaoCaoViPham`.
- **Logic xử lý chi tiết:** Nếu `dt.Kind == DateTimeKind.Utc` trả về nguyên bản, ngược lại `DateTime.SpecifyKind(dt, DateTimeKind.Utc)`.
- **Output & Nơi nhận Output:** `DateTime` chuẩn UTC gắn vào `PostListItemDto`, `PostDetailDto`, `CommentDto`, `ReportDto`.

### 2.4. `IsAdminUserAsync(...)` (private helper)
- **Chữ ký & Vị trí:** `private async Task<bool> IsAdminUserAsync(int maNguoiDung, int? maTaiKhoan, CancellationToken ct)` (Dòng 38–55)
- **Nhiệm vụ chính:** Kiểm tra một người dùng đích có vai trò `Admin` hay không (dùng để chặn tự/bị báo cáo hoặc khóa tài khoản Admin).
- **Input & Nguồn cấp Input:** `maNguoiDung`, `maTaiKhoan` từ `CreateReportAsync` (dòng 393) và `ResolveReportAsync` (dòng 550).
- **Logic xử lý chi tiết:**
  1. Nếu `maTaiKhoan.HasValue`: kiểm tra tồn tại bản ghi trong `db.TaiKhoan_VaiTros` join `db.VaiTros` với `TenVaiTro == Tv1Roles.Admin`. Nếu có trả `true`.
  2. Kiểm tra dự phòng qua ASP.NET Identity: join `db.Users` (`u.MaNguoiDung == maNguoiDung`), `db.UserRoles`, `db.Roles` (`role.Name == Tv1Roles.Admin`).
- **Output & Nơi nhận Output:** `Task<bool>`.

### 2.5. `Truncate(...)` (private helper)
- **Chữ ký & Vị trí:** `private static string Truncate(string text, int maxLen = 220)` (Dòng 57–61)
- **Nhiệm vụ chính:** Cắt ngắn nội dung dài kèm dấu `"..."` để làm tóm tắt bài viết, đoạn trích báo cáo hoặc tiêu đề thông báo.
- **Input & Nguồn cấp Input:** Chuỗi `text` và độ dài tối đa `maxLen` (mặc định 220; truyền 80 trong `AddCommentAsync`, 120 trong `CreateReportAsync`, 100 trong `GetReportsForAdminAsync`/`ResolveReportAsync`).
- **Logic xử lý chi tiết:** Nếu chuỗi rỗng hoặc `Length <= maxLen` giữ nguyên; ngược lại lấy `text[..maxLen].TrimEnd() + "..."`.
- **Output & Nơi nhận Output:** `string`.

### 2.6. `GetPostsAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<PagedResult<PostListItemDto>> GetPostsAsync(int? currentUserId, string? search = null, string sort = "newest", int page = 1, int pageSize = 10, CancellationToken ct = default)` (Dòng 63–121)
- **Nhiệm vụ chính:** Lấy danh sách bài đăng cộng đồng có tìm kiếm, sắp xếp và phân trang.
- **Input & Nguồn cấp Input:** `currentUserId` (nullable từ claim `donet:user` hoặc `null` khi anonymous), `search`, `sort` (`"newest"` | `"votes"` | `"views"`), `page`, `pageSize` từ `CommunityController.GetPosts` (nguồn Web: `Student/CommunityController.Index`).
- **Logic xử lý chi tiết:**
  1. Chuẩn hóa `page = Math.Max(1, page)` và `pageSize = Math.Clamp(pageSize, 1, 50)`.
  2. Lọc `db.BaiDangs.AsNoTracking().Where(b => !b.DaXoaAn && b.TrangThai)` (ẩn bài viết đã xóa mềm hoặc bị kiểm duyệt).
  3. Nếu `search` không rỗng: lọc `b.TieuDe.Contains(kw) || b.NoiDung.Contains(kw)`.
  4. Đếm `total = await baseQuery.CountAsync(ct)`.
  5. Sắp xếp theo `sort`: `"votes"` theo tổng `Votes.Sum(v => (int?)v.DiemVote) ?? 0` giảm dần rồi `NgayDang`; `"views"` theo `LuotXem` giảm dần rồi `NgayDang`; mặc định theo `NgayDang` giảm dần.
  6. Phân trang `.Skip((page - 1) * pageSize).Take(pageSize)` và project trực tiếp: `DiemVote` tính từ bảng `Votes`, `SoBinhLuan = b.BinhLuans.Count(c => !c.DaXoaAn)`, `UserVote` của `currentUserId` (hoặc `0`), `LaCuaToi = currentUserId.HasValue && p.MaNguoiDung == currentUserId.Value`, `NoiDungTomTat = Truncate(p.NoiDung)`.
- **Output & Nơi nhận Output:** `PagedResult<PostListItemDto>` -> trả về `CommunityController.GetPosts` -> `Student/CommunityController.Index` -> `Areas/Student/Views/Community/Index.cshtml`.

### 2.7. `GetPostDetailAsync(...)` và `GetPostDetailInternalAsync(...)`
- **Chữ ký & Vị trí:**
  - `public Task<Tv4ServiceResult<PostDetailDto>> GetPostDetailAsync(int? currentUserId, int maBaiDang, CancellationToken ct = default)` (Dòng 123–124)
  - `private async Task<Tv4ServiceResult<PostDetailDto>> GetPostDetailInternalAsync(int? currentUserId, int maBaiDang, bool incrementViews, CancellationToken ct)` (Dòng 126–173)
- **Nhiệm vụ chính:** Lấy chi tiết bài viết cộng đồng kèm danh sách bình luận chưa bị xóa ẩn; tăng lượt xem (`LuotXem`) khi người dùng mở trang chi tiết, hoặc không tăng khi vừa cập nhật bài viết (`UpdatePostAsync`).
- **Input & Nguồn cấp Input:** `currentUserId` (nullable), `maBaiDang` từ `CommunityController.GetPostDetail` (với `incrementViews: true`) hoặc từ `UpdatePostAsync` (với `incrementViews: false`).
- **Logic xử lý chi tiết:**
  1. Truy vấn `db.BaiDangs` kèm `NguoiDung`, `Votes`, `BinhLuans.NguoiDung` với điều kiện `b.MaBaiDang == maBaiDang && !b.DaXoaAn && b.TrangThai`.
  2. Nếu `post == null` -> Fail `404`.
  3. Nếu `incrementViews == true`: tăng `post.LuotXem += 1` và `await db.SaveChangesAsync(ct)`.
  4. Tính `userVote` (phiếu của `currentUserId` hoặc `0`) và `voteSum = post.Votes.Sum(v => v.DiemVote)`.
  5. Lọc `post.BinhLuans.Where(c => !c.DaXoaAn).OrderBy(c => c.NgayBinhLuan)` và map sang `CommentDto` (có cờ `LaCuaToi`).
- **Output & Nơi nhận Output:** `Tv4ServiceResult<PostDetailDto>` (`200` hoặc `404`) -> trả về `CommunityController.GetPostDetail` (hoặc `UpdatePost`) -> `Student/CommunityController.Details` -> `Areas/Student/Views/Community/Details.cshtml`.

### 2.8. `CreatePostAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<PostListItemDto>> CreatePostAsync(int maNguoiDung, CreatePostRequest request, CancellationToken ct = default)` (Dòng 175–213)
- **Nhiệm vụ chính:** Tạo bài đăng thảo luận mới trên diễn đàn cộng đồng.
- **Input & Nguồn cấp Input:** `maNguoiDung` (claim `donet:user`), `CreatePostRequest(TieuDe, NoiDung)` từ `CommunityController.CreatePost` (nguồn Web: `Student/CommunityController.Create`).
- **Logic xử lý chi tiết:**
  1. Trim `TieuDe` và `NoiDung`. Kiểm tra `tieuDe.Length >= 5` và `noiDung.Length >= 10`; không đạt -> Fail `400`.
  2. Kiểm tra tồn tại `author` trong `db.NguoiDungs.AsNoTracking()`; không có -> Fail `404`.
  3. Khởi tạo `BaiDang` mới (`NgayDang = DateTime.UtcNow`, `LuotXem = 0`, `DiemVote = 0`, `DaXoaAn = false`, `TrangThai = true`), thêm vào DB và `SaveChangesAsync`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<PostListItemDto>` với status `201` -> trả về `CommunityController.CreatePost` -> `Student/CommunityController.Create` (redirect sang `Details`).

### 2.9. `UpdatePostAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<PostDetailDto>> UpdatePostAsync(int maNguoiDung, bool isAdmin, int maBaiDang, UpdatePostRequest request, CancellationToken ct = default)` (Dòng 215–235)
- **Nhiệm vụ chính:** Chỉnh sửa tiêu đề và nội dung bài đăng (chỉ chủ bài viết hoặc Admin).
- **Input & Nguồn cấp Input:** `maNguoiDung` (claim `donet:user`), `isAdmin` (`User.IsInRole(Tv1Roles.Admin)`), `maBaiDang`, `UpdatePostRequest(TieuDe, NoiDung)` từ `CommunityController.UpdatePost` (nguồn Web: `Student/CommunityController.Edit`).
- **Logic xử lý chi tiết:**
  1. Validate `tieuDe.Length >= 5` và `noiDung.Length >= 10` (sau trim) -> nếu sai Fail `400`.
  2. Tìm `BaiDang` theo `maBaiDang && !b.DaXoaAn && b.TrangThai`; không thấy -> Fail `404`.
  3. Kiểm tra quyền: `post.MaNguoiDung != maNguoiDung && !isAdmin` -> Fail `403`.
  4. Cập nhật `post.TieuDe`, `post.NoiDung` và `SaveChangesAsync`.
  5. Gọi `GetPostDetailInternalAsync(maNguoiDung, maBaiDang, incrementViews: false, ct)` để trả về DTO mới nhất mà không tăng `LuotXem`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<PostDetailDto>` (`200`, `400`, `403`, `404`) -> trả về `CommunityController.UpdatePost`.

### 2.10. `SoftDeletePostAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<bool>> SoftDeletePostAsync(int maNguoiDung, bool isAdmin, int maBaiDang, CancellationToken ct = default)` (Dòng 237–249)
- **Nhiệm vụ chính:** Xóa ẩn (soft delete) bài viết khỏi diễn đàn.
- **Input & Nguồn cấp Input:** `maNguoiDung`, `isAdmin`, `maBaiDang` từ `CommunityController.SoftDeletePost` (nguồn Web: `Student/CommunityController.Delete`).
- **Logic xử lý chi tiết:**
  1. Tìm `BaiDang` đang hiển thị (`!b.DaXoaAn && b.TrangThai`); không thấy -> Fail `404`.
  2. Kiểm tra quyền (`post.MaNguoiDung != maNguoiDung && !isAdmin`) -> Fail `403`.
  3. Đặt `post.DaXoaAn = true; post.TrangThai = false;` và `SaveChangesAsync`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<bool>` (`200`, `403`, `404`) -> `CommunityController.SoftDeletePost` trả `ApiMessageDto`.

### 2.11. `AddCommentAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<CommentDto>> AddCommentAsync(int maNguoiDung, int maBaiDang, CreateCommentRequest request, CancellationToken ct = default)` (Dòng 251–288)
- **Nhiệm vụ chính:** Thêm bình luận vào một bài viết đang hiển thị và thông báo cho tác giả bài viết (nếu người bình luận không phải tác giả).
- **Input & Nguồn cấp Input:** `maNguoiDung`, `maBaiDang`, `CreateCommentRequest(NoiDung)` từ `CommunityController.AddComment` (nguồn Web: `Student/CommunityController.AddComment`).
- **Logic xử lý chi tiết:**
  1. Trim `request.NoiDung`; nếu `Length < 2` -> Fail `400`.
  2. Tìm `BaiDang` (`!b.DaXoaAn && b.TrangThai`); không thấy -> Fail `404`.
  3. Kiểm tra `author` trong `db.NguoiDungs.AsNoTracking()`; không thấy -> Fail `404`.
  4. Tạo `BinhLuan` (`NgayBinhLuan = DateTime.UtcNow`, `DaXoaAn = false`), lưu DB.
  5. Nếu `post.MaNguoiDung != maNguoiDung`: gọi `SafeNotifyAsync` gửi thông báo kèm link `/Student/Community/Details/{maBaiDang}` cho tác giả bài viết.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<CommentDto>` với status `201` -> trả về `CommunityController.AddComment`.

### 2.12. `SoftDeleteCommentAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<bool>> SoftDeleteCommentAsync(int maNguoiDung, bool isAdmin, int maBinhLuan, CancellationToken ct = default)` (Dòng 290–301)
- **Nhiệm vụ chính:** Xóa ẩn bình luận (chỉ chủ bình luận hoặc Admin).
- **Input & Nguồn cấp Input:** `maNguoiDung`, `isAdmin`, `maBinhLuan` từ `CommunityController.SoftDeleteComment` (nguồn Web: `Student/CommunityController.DeleteComment`).
- **Logic xử lý chi tiết:**
  1. Tìm `BinhLuan` chưa xóa ẩn (`!c.DaXoaAn`); không thấy -> Fail `404`.
  2. Kiểm tra quyền (`comment.MaNguoiDung != maNguoiDung && !isAdmin`) -> Fail `403`.
  3. Set `comment.DaXoaAn = true` và `SaveChangesAsync`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<bool>` (`200`, `403`, `404`) -> `CommunityController.SoftDeleteComment` trả `ApiMessageDto`.

### 2.13. `ToggleVoteAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<VoteResultDto>> ToggleVoteAsync(int maNguoiDung, int maBaiDang, VoteRequest request, CancellationToken ct = default)` (Dòng 303–355)
- **Nhiệm vụ chính:** Thực thi quy tắc **Vote 1 phiếu/người** (`+1` Upvote hoặc `-1` Downvote), hỗ trợ toggle hủy vote (bấm lại nút cũ -> `0`) hoặc đổi chiều (`+1 <-> -1`), đồng bộ tổng điểm `BaiDang.DiemVote` an toàn dưới khóa đồng thời và transaction.
- **Input & Nguồn cấp Input:** `maNguoiDung`, `maBaiDang`, `VoteRequest(DiemVote)` từ `CommunityController.ToggleVote` (nguồn Web: `tv4-community.js` gọi AJAX `POST /Student/Community/Vote/{postId}` -> `Student/CommunityController.Vote`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `request.DiemVote` phải là `1` hoặc `-1`, ngược lại Fail `400`.
  2. Lấy `SemaphoreSlim` theo `maBaiDang` từ `_postVoteLocks.GetOrAdd(maBaiDang, _ => new SemaphoreSlim(1, 1))` và `await postLock.WaitAsync(ct)`.
  3. Trong khối `try ... finally { postLock.Release(); }`:
     - Mở transaction nếu `db.Database.IsRelational()`.
     - Kiểm tra `BaiDang` tồn tại và đang hiển thị (`!b.DaXoaAn && b.TrangThai`); nếu không -> Fail `404`.
     - Tìm phiếu hiện tại bằng khóa phức hợp `await db.Votes.FindAsync([maBaiDang, maNguoiDung], ct)`:
       - Chưa có phiếu (`existing == null`): thêm `Vote` mới với `DiemVote = request.DiemVote`, `finalUserVote = request.DiemVote`.
       - Đã vote đúng giá trị đó (`existing.DiemVote == request.DiemVote`): xóa `existing` (hủy vote), `finalUserVote = 0`.
       - Vote ngược chiều: cập nhật `existing.DiemVote = request.DiemVote`, `finalUserVote = request.DiemVote`.
     - `SaveChangesAsync`.
     - Tính lại `post.DiemVote = await db.Votes.Where(v => v.MaBaiDang == maBaiDang).SumAsync(v => v.DiemVote, ct)` và `SaveChangesAsync`.
     - Commit transaction (nếu có).
- **Output & Nơi nhận Output:** `Tv4ServiceResult<VoteResultDto>` (`VoteResultDto(MaBaiDang, DiemVote, UserVote)`) -> `CommunityController.ToggleVote` -> `Student/CommunityController.Vote` -> `tv4-community.js` cập nhật số điểm `[data-vote-score]` và trạng thái active của nút Up/Down trên DOM.

### 2.14. `CreateReportAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<ReportDto>> CreateReportAsync(int maNguoiDung, CreateReportRequest request, CancellationToken ct = default)` (Dòng 357–437)
- **Nhiệm vụ chính:** Tiếp nhận báo cáo vi phạm cho 3 loại đối tượng (`BaiDang`, `BinhLuan`, `NguoiDung`), chống tự báo cáo, chống báo cáo Admin và chống báo cáo trùng lặp.
- **Input & Nguồn cấp Input:** `maNguoiDung`, `CreateReportRequest(LoaiDoiTuong, MaDoiTuong, LyDo)` từ `CommunityController.CreateReport` (nguồn Web: modal `#reportViolationModal` trong `tv4-community.js` -> `Student/CommunityController.Report`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `loai` phải thuộc `{"BaiDang", "BinhLuan", "NguoiDung"}` (ngược lại Fail `400`) và `lyDo.Trim().Length >= 5` (ngược lại Fail `400`).
  2. Tùy `loai`, kiểm tra đối tượng đích tồn tại và lấy `excerpt` + `targetOwnerId`:
     - `"BaiDang"`: phải tồn tại và `!DaXoaAn && TrangThai` (Fail `404`), `excerpt = post.TieuDe`.
     - `"BinhLuan"`: phải tồn tại và `!DaXoaAn` (Fail `404`), `excerpt = Truncate(comment.NoiDung, 120)`.
     - `"NguoiDung"`: phải tồn tại (Fail `404`); nếu khác người gửi và `IsAdminUserAsync(...) == true` -> Fail `400` ("Không thể báo cáo tài khoản Quản trị viên.").
  3. Nếu `targetOwnerId == maNguoiDung` -> Fail `400` (cấm tự báo cáo chính mình/nội dung của mình).
  4. Kiểm tra `BaoCaoViPhams` cùng `MaNguoiDungBaoCao`, `LoaiDoiTuong`, `MaDoiTuong`:
     - Nếu đang có bản ghi `ChoXuLy` -> Fail `409`.
     - Nếu đã có bản ghi `DaXuLy` -> Fail `409`.
  5. Tạo `BaoCaoViPham` với `TrangThai = TrangThaiBaoCao.ChoXuLy`, `DaXuLy = false`, `NgayTao = DateTime.UtcNow`, lưu DB.
  6. Truy vấn tên `reporterName` từ `db.NguoiDungs` và trả `ReportDto`.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<ReportDto>` với status `201` -> `CommunityController.CreateReport` -> `Student/CommunityController.Report`.

### 2.15. `GetReportsForAdminAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<List<ReportDto>> GetReportsForAdminAsync(string? statusFilter = null, CancellationToken ct = default)` (Dòng 439–498)
- **Nhiệm vụ chính:** Lấy danh sách báo cáo vi phạm cho trang Kiểm duyệt Admin kèm đoạn trích nội dung đối tượng bị báo cáo và cờ `[Đã ẩn]` / `[Đã khóa]`.
- **Input & Nguồn cấp Input:** `statusFilter` (`string?`) từ `ModerationController.GetReports` (nguồn Web: `Admin/ModerationController.Index`).
- **Logic xử lý chi tiết:**
  1. Query `db.BaoCaoViPhams.AsNoTracking().Include(r => r.NguoiDungBaoCao)`.
  2. Nếu `statusFilter` parse được thành `TrangThaiBaoCao`, lọc `Where(r => r.TrangThai == statusEnum)`.
  3. Sắp xếp giảm dần theo `NgayTao`.
  4. Gom 3 nhóm ID (`postIds`, `commentIds`, `userIds`) để batch-query tiêu đề bài đăng (kèm `" [Đã ẩn]"` nếu `DaXoaAn`), nội dung bình luận cắt 100 ký tự (kèm `" [Đã ẩn]"`), và họ tên người dùng (kèm `" [Đã khóa]"` nếu `TaiKhoan != null && !TaiKhoan.TrangThai`), tránh N+1 query.
  5. Ghép thành `List<ReportDto>`.
- **Output & Nơi nhận Output:** `List<ReportDto>` -> `ModerationController.GetReports` -> `Admin/ModerationController.Index`.

### 2.16. `ResolveReportAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<ReportDto>> ResolveReportAsync(int adminUserId, int maBaoCao, ResolveReportRequest request, CancellationToken ct = default)` (Dòng 500–806)
- **Nhiệm vụ chính:** Admin xử lý báo cáo vi phạm: bỏ qua (`HideContent = false`) hoặc xác nhận vi phạm (`HideContent = true`) để ẩn bài đăng/bình luận hoặc khóa tài khoản người dùng; nếu khóa tài khoản Giáo viên thì tự động hủy toàn bộ lịch dạy đang hoạt động, hoàn tiền 100% cho học sinh qua `IWalletService`, hủy các slot trống, đồng bộ các báo cáo `ChoXuLy` trùng đối tượng và gửi thông báo tới mọi bên liên quan.
- **Input & Nguồn cấp Input:** `adminUserId` (claim `donet:user`), `maBaoCao` (route `{id}`), `ResolveReportRequest(HideContent, GhiChuXuLy)` từ `ModerationController.ResolveReport` (nguồn Web: `Admin/ModerationController.ResolveReport`).
- **Logic xử lý chi tiết:**
  1. Load `BaoCaoViPham` kèm `NguoiDungBaoCao`:
     - Không thấy -> Fail `404`.
     - `report.TrangThai != TrangThaiBaoCao.ChoXuLy` -> Fail `409`.
     - `LoaiDoiTuong` không thuộc `{"BaiDang", "BinhLuan", "NguoiDung"}` -> Fail `400`.
  2. Tải đối tượng đích tùy theo `LoaiDoiTuong`:
     - `"BaiDang"`: lấy `BaiDang` (không thấy -> Fail `404`).
     - `"BinhLuan"`: lấy `BinhLuan` (không thấy -> Fail `404`).
     - `"NguoiDung"`: lấy `NguoiDung` kèm `TaiKhoan` và `HoSoGiaoVien` (không thấy -> Fail `404`). Nếu `request.HideContent && await IsAdminUserAsync(...)` -> Fail `400` ("Không thể khóa tài khoản quản trị.").
  3. Mở transaction nếu `db.Database.IsRelational()`.
  4. **Nếu `request.HideContent == true`:**
     - **Với `targetPost`:** set `DaXoaAn = true; TrangThai = false`.
     - **Với `targetComment`:** set `DaXoaAn = true`.
     - **Với `targetUser`:**
       - Tạo `lockReason = note ?? $"Vi phạm cộng đồng: {report.LyDo}"` (cắt tối đa 500 ký tự).
       - **Nếu người dùng có `HoSoGiaoVien`:**
         - Tìm tất cả `DatLich` của giáo viên có trạng thái `DaDat` hoặc `DangDienRa` và chưa nghiệm thu (`PhienHoc1V1 == null || !PhienHoc1V1.DaHoanThanhNghiemThu`).
         - Với mỗi `booking`:
           - Tạo mới hoặc cập nhật `YeuCauHuyBuoi` ở trạng thái `DaDuyet`, `DaDuyet = true`, `DungHan = true`, `SoTienDuocHoan = booking.GiaTien`, `NguoiDuyet = adminUserId`; `SaveChangesAsync`.
           - Nếu `booking.KhoanTamGiu?.DaGiaiPhong != true`: gọi `walletService.HoanTienHuyLichAsync(yc.MaYeuCauHuy, booking.MaDatLich, booking.GiaTien, ct, $"Hoàn tiền 100% do giáo viên bị khóa tài khoản (#{booking.MaDatLich})")`. Nếu thất bại: rollback tx (hoặc hoàn tác thủ công `YeuCauHuyBuoi` trên non-relational InMemory để đảm bảo nhất quán) và trả Fail `409`.
           - Cập nhật `booking.TrangThai = TrangThaiDatLich.DaHuy`, `booking.NguoiHuy = adminUserId`, `booking.LichRanhGiaoVien.TrangThai = TrangThaiLichRanh.DaHuy` (kèm `RowVersion` mới nếu non-relational), và nếu có `PhienHoc1V1` thì set `TrangThai = TrangThaiPhienHoc.VangMat`.
           - Ghi nhận `(StudentUserId, MaDatLich, GiaTien)` vào `affectedStudentRefunds`.
         - Hủy toàn bộ `LichRanhGiaoVien` còn `TrangThai == TrangThaiLichRanh.Trong` của giáo viên sang `TrangThaiLichRanh.DaHuy`.
       - Khóa tài khoản `targetUser.TaiKhoan`: `TrangThai = false`, `LyDoKhoa = truncatedLockReason`.
       - Tìm bản ghi Identity `db.Users` theo `MaNguoiDung` và xoay `SecurityStamp = Guid.NewGuid().ToString()` để vô hiệu hóa cookie/phiên đăng nhập hiện hành.
     - **Đồng bộ các báo cáo đang chờ trùng đối tượng (`relatedPendingReports`):** tìm các `BaoCaoViPham` khác có cùng `LoaiDoiTuong`, `MaDoiTuong` và `TrangThai == ChoXuLy`; đánh dấu `TrangThai = DaXuLy`, `DaXuLy = true`, `AdminXuLy = adminUserId`, `GhiChuXuLy = $"Đã xử lý đồng bộ theo báo cáo #{report.MaBaoCao}"`.
  5. Cập nhật `report` chính: `TrangThai = request.HideContent ? TrangThaiBaoCao.DaXuLy : TrangThaiBaoCao.TuChoi`, `DaXuLy = true`, `AdminXuLy = adminUserId`, `GhiChuXuLy = note`.
  6. `SaveChangesAsync`, commit transaction. (Bắt `Exception` -> rollback, log error, Fail `500`).
  7. Gửi hàng loạt thông báo qua `SafeNotifyAsync` (sau khi DB commit thành công):
     - Cho từng học sinh trong `affectedStudentRefunds` (link `/Student/Tutors?tab=bookings`).
     - Cho `targetAuthorId` nếu `request.HideContent == true` (thông báo bị khóa tài khoản hoặc bị ẩn nội dung).
     - Cho người gửi báo cáo chính (`report.MaNguoiDungBaoCao`) về kết quả xác nhận hoặc từ chối.
     - Cho từng người gửi trong `relatedPendingReports` đã được xử lý đồng bộ.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<ReportDto>` (`200`, `400`, `404`, `409`, `500`) -> `ModerationController.ResolveReport` -> `Admin/ModerationController.ResolveReport`.

---

## Mục 3. `DONET_Academy.Backend\Controllers\Tv4\TutoringScheduleController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\TutoringScheduleController.cs`
- **Tầng kiến trúc:** `Backend API` (ASP.NET Core Web API Controller).
- **Khu vực & Base Route:** `[ApiController, Route("api/tutoring")]` (Dòng 8). *(Lưu ý: Trong mã nguồn thực tế, route gốc là `api/tutoring`, không phải `api/tv4/schedule`).*

### 3.1. Primary Constructor `TutoringScheduleController(...)`
- **Chữ ký & Vị trí:** `public sealed class TutoringScheduleController(ITutoringService tutoringService, ICurrentUserService currentUser) : ControllerBase` (Dòng 9–11)
- **Nhiệm vụ chính:** Tiêm dịch vụ gia sư (`ITutoringService`) và dịch vụ đọc claim JWT hiện tại (`ICurrentUserService`).
- **Input & Nguồn cấp Input:** DI container (`TutoringService` từ `AddTv4Module`, `CurrentUserService` từ `AddTv1Module`).
- **Logic xử lý chi tiết:** Lưu tham chiếu `tutoringService` và `currentUser` dùng chung cho 6 endpoint.
- **Output & Nơi nhận Output:** Controller instance xử lý HTTP request khớp route `api/tutoring/*`.

### 3.2. `GetTutors(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("tutors"), AllowAnonymous] public async Task<IActionResult> GetTutors([FromQuery] int? maMonHoc, [FromQuery] string? search, [FromQuery] decimal? maxPrice, CancellationToken ct)` — Route: `GET /api/tutoring/tutors` (Dòng 13–19)
- **Nhiệm vụ chính:** Tìm kiếm danh sách gia sư đã được duyệt kèm các khung giờ rảnh còn trống.
- **Input & Nguồn cấp Input:** Query params `maMonHoc`, `search`, `maxPrice` từ `DONET_Academy.Web\Areas\Student\Controllers\TutorsController.Index` (gọi `api.GetAsync<List<TutorListItemDto>>("api/tutoring/tutors...")`).
- **Logic xử lý chi tiết:** Ủy quyền trực tiếp cho `tutoringService.GetApprovedTutorsAsync(maMonHoc, search, maxPrice, ct)`. Endpoint cho phép truy cập ẩn danh (`[AllowAnonymous]`).
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<TutorListItemDto>` trả về cho `Student/TutorsController.Index` -> `Areas/Student/Views/Tutors/Index.cshtml`.

### 3.3. `GetMySchedule(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("schedule/my"), Authorize(Roles = Tv1Roles.Teacher)] public async Task<IActionResult> GetMySchedule(CancellationToken ct)` — Route: `GET /api/tutoring/schedule/my` (Dòng 21–23)
- **Nhiệm vụ chính:** Lấy toàn bộ lịch rảnh và danh sách môn dạy đã được duyệt của giáo viên đang đăng nhập.
- **Input & Nguồn cấp Input:** JWT Bearer Token với role `GiaoVien` và claim `donet:teacher` (đọc qua `currentUser.GetCurrentTeacherId()`). Gọi từ `DONET_Academy.Web\Areas\Teacher\Controllers\ScheduleController.Index`.
- **Logic xử lý chi tiết:** `[Authorize(Roles = Tv1Roles.Teacher)]` bảo vệ role; `currentUser.GetCurrentTeacherId()` đọc claim `"donet:teacher"` (ném `UnauthorizedAccessException` nếu thiếu/không hợp lệ); gọi `tutoringService.GetTeacherScheduleAsync(..., ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `TeacherSchedulePageDto` trả về `Teacher/ScheduleController.Index` -> `Areas/Teacher/Views/Schedule/Index.cshtml`.

### 3.4. `GetAdminSchedule(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("schedule/admin"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> GetAdminSchedule([FromQuery] int? teacherId, [FromQuery] int? subjectId, [FromQuery] string? status, [FromQuery] DateTime? fromUtc, [FromQuery] DateTime? toUtc, CancellationToken ct)` — Route: `GET /api/tutoring/schedule/admin` (Dòng 25–33)
- **Nhiệm vụ chính:** Tra cứu toàn bộ khung giờ rảnh của tất cả giáo viên cho trang quản trị Admin.
- **Input & Nguồn cấp Input:** Query filters (`teacherId`, `subjectId`, `status`, `fromUtc`, `toUtc`) + JWT role `Admin` từ `DONET_Academy.Web\Areas\Admin\Controllers\TutoringController.Slots`.
- **Logic xử lý chi tiết:** Ủy quyền `tutoringService.GetAdminSlotsAsync(teacherId, subjectId, status, fromUtc, toUtc, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<SlotDto>` trả về `Admin/TutoringController.Slots` -> `Areas/Admin/Views/Tutoring/Slots.cshtml`.

### 3.5. `CreateSlot(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("schedule"), Authorize(Roles = Tv1Roles.Teacher)] public async Task<IActionResult> CreateSlot([FromBody] CreateSlotRequest request, CancellationToken ct)` — Route: `POST /api/tutoring/schedule` (Dòng 35–40)
- **Nhiệm vụ chính:** Giáo viên mở khung giờ rảnh dạy 1-1 mới.
- **Input & Nguồn cấp Input:** Claim `donet:teacher` + body `CreateSlotRequest(MaMonHoc, ThoiGianBatDau, ThoiGianKetThuc, GiaTien)` từ `Teacher/ScheduleController.Create`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.CreateSlotAsync(currentUser.GetCurrentTeacherId(), request, ct)`. Nếu `res.Success` trả `StatusCode(res.StatusCode, res.Data)` (thường `201`), ngược lại `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `201 Created` với `SlotDto`, hoặc `400`/`403`/`409` với `ApiErrorDto` -> `Teacher/ScheduleController.Create`.

### 3.6. `UpdateSlot(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPut("schedule/{id:int}"), Authorize(Roles = Tv1Roles.Teacher)] public async Task<IActionResult> UpdateSlot(int id, [FromBody] UpdateSlotRequest request, CancellationToken ct)` — Route: `PUT /api/tutoring/schedule/{id}` (Dòng 42–47)
- **Nhiệm vụ chính:** Giáo viên chỉnh sửa thông tin khung giờ rảnh còn trống (kèm optimistic concurrency `RowVersionBase64`).
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:teacher`, body `UpdateSlotRequest` từ `Teacher/ScheduleController.Update`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.UpdateSlotAsync(currentUser.GetCurrentTeacherId(), id, request, ct)`. Thành công trả `Ok(res.Data)`, lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `SlotDto`, hoặc lỗi `ApiErrorDto` (`400`/`403`/`404`/`409`) -> `Teacher/ScheduleController.Update`.

### 3.7. `DeleteSlot(...)`
- **Chữ ký & Route & Vị trí:** `[HttpDelete("schedule/{id:int}"), Authorize(Roles = Tv1Roles.Teacher)] public async Task<IActionResult> DeleteSlot(int id, CancellationToken ct)` — Route: `DELETE /api/tutoring/schedule/{id}` (Dòng 49–54)
- **Nhiệm vụ chính:** Giáo viên xóa khung giờ rảnh chưa có người đặt.
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:teacher` từ `Teacher/ScheduleController.Delete`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.DeleteSlotAsync(currentUser.GetCurrentTeacherId(), id, ct)`. Thành công trả `Ok(new ApiMessageDto(res.Message))`, lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `ApiMessageDto` hoặc lỗi `ApiErrorDto` -> `Teacher/ScheduleController.Delete`.

---

## Mục 4. `DONET_Academy.Backend\Controllers\Tv4\TutoringBookingsController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\TutoringBookingsController.cs`
- **Tầng kiến trúc:** `Backend API`
- **Khu vực & Base Route:** `[ApiController, Route("api/tutoring/bookings"), Authorize]` (Dòng 9). Mọi endpoint trong controller đều yêu cầu xác thực JWT.

### 4.1. Primary Constructor & Property `CurrentRole`
- **Chữ ký & Vị trí:**
  - `public sealed class TutoringBookingsController(ITutoringService tutoringService, ICurrentUserService currentUser) : ControllerBase` (Dòng 10–12)
  - `private string CurrentRole => User.IsInRole(Tv1Roles.Admin) ? Tv1Roles.Admin : User.IsInRole(Tv1Roles.Teacher) ? Tv1Roles.Teacher : Tv1Roles.Student;` (Dòng 14–17)
- **Nhiệm vụ chính:** Inject `ITutoringService`, `ICurrentUserService` và chuẩn hóa vai trò cao nhất của caller theo thứ tự ưu tiên `Admin` -> `Teacher` -> `Student`.
- **Input & Nguồn cấp Input:** DI container và `ClaimsPrincipal User` từ JWT Bearer Token.
- **Logic xử lý chi tiết:** `CurrentRole` kiểm tra `User.IsInRole(...)` với các hằng số `Tv1Roles.Admin` (`"Admin"`), `Tv1Roles.Teacher` (`"GiaoVien"`), mặc định `Tv1Roles.Student` (`"HocSinh"`).
- **Output & Nơi nhận Output:** `string` role truyền vào `tutoringService.GetMyBookingsAsync`.

### 4.2. `GetMyBookings(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("my")] public async Task<IActionResult> GetMyBookings(CancellationToken ct)` — Route: `GET /api/tutoring/bookings/my` (Dòng 19–21)
- **Nhiệm vụ chính:** Lấy danh sách lịch đã đặt (`DatLich`) của người dùng hiện tại (theo vai trò Học sinh, Giáo viên hoặc Admin).
- **Input & Nguồn cấp Input:** Claim `donet:user` (`currentUser.GetCurrentUserId()`) và `CurrentRole`. Gọi từ `Student/TutorsController.Index`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.GetMyBookingsAsync(currentUser.GetCurrentUserId(), CurrentRole, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<BookingDto>` -> `Student/TutorsController.Index` (lưu vào `ViewBag.MyBookings`).

### 4.3. `GetAdminBookings(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("admin"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> GetAdminBookings([FromQuery] int? teacherId, [FromQuery] int? studentId, [FromQuery] string? status, [FromQuery] DateTime? fromUtc, [FromQuery] DateTime? toUtc, CancellationToken ct)` — Route: `GET /api/tutoring/bookings/admin` (Dòng 23–31)
- **Nhiệm vụ chính:** Tra cứu danh sách đặt lịch 1-1 toàn hệ thống cho Admin.
- **Input & Nguồn cấp Input:** Query filters (`teacherId`, `studentId`, `status`, `fromUtc`, `toUtc`) + JWT role `Admin` từ `Admin/TutoringController.Slots`.
- **Logic xử lý chi tiết:** Ủy quyền `tutoringService.GetAdminBookingsAsync(teacherId, studentId, status, fromUtc, toUtc, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<BookingDto>` -> `Admin/TutoringController.Slots` -> `Areas/Admin/Views/Tutoring/Slots.cshtml` (tab `bookings`).

### 4.4. `GetSlotForBooking(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("slot/{slotId:int}"), Authorize(Roles = Tv1Roles.Student)] public async Task<IActionResult> GetSlotForBooking(int slotId, CancellationToken ct)` — Route: `GET /api/tutoring/bookings/slot/{slotId}` (Dòng 33–38)
- **Nhiệm vụ chính:** Lấy thông tin xác nhận đặt lịch (chi tiết slot + chính sách hủy hiện hành) trước khi học sinh bấm thanh toán tạm giữ.
- **Input & Nguồn cấp Input:** Route `slotId`, JWT role `HocSinh`. Gọi từ `Student/TutorsController.Book`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.GetSlotForBookingAsync(slotId, ct)`. Thành công trả `Ok(res.Data)`, lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `BookingConfirmDto` (hoặc `404`/`409` `ApiErrorDto`) -> `Student/TutorsController.Book` -> `Areas/Student/Views/Tutors/Book.cshtml`.

### 4.5. `BookSlot(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost, Authorize(Roles = Tv1Roles.Student)] public async Task<IActionResult> BookSlot([FromBody] CreateBookingRequest request, CancellationToken ct)` — Route: `POST /api/tutoring/bookings` (Dòng 40–45)
- **Nhiệm vụ chính:** Thực hiện đặt lịch 1-1 cho học sinh kèm tạm giữ học phí (Escrow) qua `IWalletService` bên trong `TutoringService`.
- **Input & Nguồn cấp Input:** Claim `donet:student` (`currentUser.GetCurrentStudentId()`) + body `CreateBookingRequest(MaLichRanh, RowVersionBase64)` từ `Student/TutorsController.ConfirmBook`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.BookSlotAsync(currentUser.GetCurrentStudentId(), request, ct)`. Thành công trả `StatusCode(res.StatusCode, res.Data)` (thường `201`), lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `201 Created` với `BookingDto`, hoặc `400`/`404`/`409`/`500` `ApiErrorDto` -> `Student/TutorsController.ConfirmBook`.

---

## Mục 5. `DONET_Academy.Backend\Controllers\Tv4\TutoringSessionsController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\TutoringSessionsController.cs`
- **Tầng kiến trúc:** `Backend API`
- **Khu vực & Base Route:** `[ApiController, Route("api/tutoring/sessions"), Authorize]` (Dòng 9). Mọi endpoint yêu cầu JWT hợp lệ.

### 5.1. Primary Constructor & Property `CurrentRole`
- **Chữ ký & Vị trí:**
  - `public sealed class TutoringSessionsController(ITutoringService tutoringService, ICurrentUserService currentUser) : ControllerBase` (Dòng 10–12)
  - `private string CurrentRole => User.IsInRole(Tv1Roles.Admin) ? Tv1Roles.Admin : User.IsInRole(Tv1Roles.Teacher) ? Tv1Roles.Teacher : Tv1Roles.Student;` (Dòng 14–17)
- **Nhiệm vụ chính:** Tiêm `ITutoringService`, `ICurrentUserService` và xác định vai trò caller (`Admin` / `GiaoVien` / `HocSinh`).
- **Input & Nguồn cấp Input:** DI container và JWT claims của `HttpContext.User`.
- **Logic xử lý chi tiết:** Chuẩn hóa `CurrentRole` để truyền xuống `TutoringService` phân quyền tham gia, rời phòng, giữ kết nối và nghiệm thu.
- **Output & Nơi nhận Output:** Cung cấp `CurrentRole` cho 6 action bên dưới.

### 5.2. `GetMySessions(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("my")] public async Task<IActionResult> GetMySessions(CancellationToken ct)` — Route: `GET /api/tutoring/sessions/my` (Dòng 19–21)
- **Nhiệm vụ chính:** Lấy danh sách các phiên học 1-1 (`PhienHoc1V1`) của giáo viên/học sinh đang đăng nhập.
- **Input & Nguồn cấp Input:** Claim `donet:user` và `CurrentRole`. Gọi từ `DONET_Academy.Web\Areas\Teacher\Controllers\ClassroomsController.Index`.
- **Logic xử lý chi tiết:** Ủy quyền `tutoringService.GetMySessionsAsync(currentUser.GetCurrentUserId(), CurrentRole, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<SessionDto>` -> `Teacher/ClassroomsController.Index` -> `Areas/Teacher/Views/Classrooms/Index.cshtml`.

### 5.3. `GetAdminSessions(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("admin"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> GetAdminSessions([FromQuery] int? maDatLich, [FromQuery] int? teacherId, [FromQuery] int? studentId, [FromQuery] string? status, [FromQuery] DateTime? fromUtc, [FromQuery] DateTime? toUtc, CancellationToken ct)` — Route: `GET /api/tutoring/sessions/admin` (Dòng 23–32)
- **Nhiệm vụ chính:** Tra cứu danh sách phiên học 1-1 toàn hệ thống cho Admin.
- **Input & Nguồn cấp Input:** Query filters (`maDatLich`, `teacherId`, `studentId`, `status`, `fromUtc`, `toUtc`) + JWT role `Admin` từ `Admin/TutoringController.Sessions`.
- **Logic xử lý chi tiết:** Ủy quyền `tutoringService.GetAdminSessionsAsync(maDatLich, teacherId, studentId, status, fromUtc, toUtc, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<SessionDto>` -> `Admin/TutoringController.Sessions` -> `Areas/Admin/Views/Tutoring/Sessions.cshtml`.

### 5.4. `GetSession(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("{id:int}")] public async Task<IActionResult> GetSession(int id, CancellationToken ct)` — Route: `GET /api/tutoring/sessions/{id}` (Dòng 34–39)
- **Nhiệm vụ chính:** Lấy chi tiết một phiên học 1-1 (có kiểm tra quyền sở hữu: đúng học sinh, đúng giáo viên hoặc Admin).
- **Input & Nguồn cấp Input:** Route `id` (`MaPhienHoc`), claim `donet:user`, `CurrentRole`. Gọi từ `DONET_Academy.Web\Controllers\ClassroomController.Room` và `ClassroomController.Status` (polling trạng thái phòng học).
- **Logic xử lý chi tiết:** Gọi `tutoringService.GetSessionByIdAsync(currentUser.GetCurrentUserId(), CurrentRole, id, ct)`. Thành công trả `Ok(res.Data)`, lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `SessionDto` (hoặc `403`/`404` `ApiErrorDto`) -> `ClassroomController.Room` / `Status`.

### 5.5. `JoinSession(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("{id:int}/join")] public async Task<IActionResult> JoinSession(int id, CancellationToken ct)` — Route: `POST /api/tutoring/sessions/{id}/join` (Dòng 41–46)
- **Nhiệm vụ chính:** Điểm danh vào phòng học 1-1 (hoặc vào lại phòng sau khi rời/mất kết nối), ghi nhận `GioVaoHocSinh` / `GioVaoGiaoVien` và chuyển trạng thái `DangDienRa` khi đủ điều kiện.
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:user`, `CurrentRole`. Gọi từ `ClassroomController.Room` (khi trong khung `ThoiGianBatDau - 15 phút`, Admin giám sát không gọi) và `ClassroomController.Rejoin`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.JoinSessionAsync(currentUser.GetCurrentUserId(), CurrentRole, id, ct)`. Thành công trả `Ok(res.Data)`, thất bại trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `SessionDto`, hoặc `400`/`403`/`404`/`409` `ApiErrorDto` -> `ClassroomController.Room` / `Rejoin`.

### 5.6. `LeaveSession(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("{id:int}/leave")] public async Task<IActionResult> LeaveSession(int id, [FromQuery] string? mode, CancellationToken ct)` — Route: `POST /api/tutoring/sessions/{id}/leave` (Dòng 48–54)
- **Nhiệm vụ chính:** Ghi nhận học sinh hoặc giáo viên rời phòng học (phân biệt rời chủ động `"explicit"` và đóng tab/mất kết nối `"unload"`).
- **Input & Nguồn cấp Input:** Route `id`, query `mode` (`"unload"` hoặc `"explicit"`), claim `donet:user`, `CurrentRole`. Gọi từ `ClassroomController.Leave` (`?mode=explicit`) và `ClassroomController.LeaveBeacon` (`?mode=unload` hoặc `explicit`).
- **Logic xử lý chi tiết:**
  - Tính `isExplicitExit = !string.Equals(mode, "unload", StringComparison.OrdinalIgnoreCase)` (mọi giá trị khác `"unload"` hoặc null đều xem là rời phòng chủ động).
  - Gọi `tutoringService.LeaveSessionAsync(currentUser.GetCurrentUserId(), CurrentRole, id, isExplicitExit, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `SessionDto` (hoặc lỗi `ApiErrorDto`) -> `ClassroomController.Leave` / `LeaveBeacon`.

### 5.7. `KeepAliveSession(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("{id:int}/keep-alive")] public async Task<IActionResult> KeepAliveSession(int id, CancellationToken ct)` — Route: `POST /api/tutoring/sessions/{id}/keep-alive` (Dòng 56–61)
- **Nhiệm vụ chính:** Heartbeat giữ kết nối phòng học để xóa cờ tạm mất kết nối của học sinh/giáo viên.
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:user`, `CurrentRole`. Gọi từ `ClassroomController.KeepAlive` (từ JS phòng học gửi định kỳ).
- **Logic xử lý chi tiết:** Gọi `tutoringService.KeepAliveSessionAsync(currentUser.GetCurrentUserId(), CurrentRole, id, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `SessionDto` (hoặc lỗi `ApiErrorDto`) -> `ClassroomController.KeepAlive` (trả `{ ok = true }` cho trình duyệt).

### 5.8. `CompleteSession(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("{id:int}/complete")] public async Task<IActionResult> CompleteSession(int id, [FromBody] CompleteSessionRequest? request, CancellationToken ct)` — Route: `POST /api/tutoring/sessions/{id}/complete` (Dòng 63–68)
- **Nhiệm vụ chính:** Xác nhận hoàn thành (nghiệm thu) buổi học 1-1 và kích hoạt quyết toán học phí 80/20 vào ví giáo viên & doanh thu sàn.
- **Input & Nguồn cấp Input:** Route `id`, body tùy chọn `CompleteSessionRequest(GhiChuBuoiHoc)` (nullable, fallback `new CompleteSessionRequest(null)`), claim `donet:user`, `CurrentRole`. Gọi từ `Teacher/ClassroomsController.Complete` và `ClassroomController.Complete`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.CompleteSessionAsync(currentUser.GetCurrentUserId(), CurrentRole, id, request ?? new CompleteSessionRequest(null), ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `SessionDto` (hoặc `400`/`403`/`404`/`409` `ApiErrorDto`) -> `Teacher/ClassroomsController.Complete` / `ClassroomController.Complete`.

---

## Mục 6. `DONET_Academy.Backend\Controllers\Tv4\TutoringCancellationsController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\TutoringCancellationsController.cs`
- **Tầng kiến trúc:** `Backend API`
- **Khu vực & Base Route:** `[ApiController, Route("api/tutoring/cancellations")]` (Dòng 8).

### 6.1. Primary Constructor & Property `CurrentRole`
- **Chữ ký & Vị trí:**
  - `public sealed class TutoringCancellationsController(ICancellationService cancellationService, ICurrentUserService currentUser) : ControllerBase` (Dòng 9–11)
  - `private string CurrentRole => User.IsInRole(Tv1Roles.Admin) ? Tv1Roles.Admin : User.IsInRole(Tv1Roles.Teacher) ? Tv1Roles.Teacher : Tv1Roles.Student;` (Dòng 13–16)
- **Nhiệm vụ chính:** Inject `ICancellationService`, `ICurrentUserService` và chuẩn hóa vai trò caller (`Admin` / `GiaoVien` / `HocSinh`).
- **Input & Nguồn cấp Input:** DI container (`CancellationService` từ `AddTv4Module`, `CurrentUserService` từ `AddTv1Module`).
- **Logic xử lý chi tiết:** Chuẩn hóa `CurrentRole` phục vụ `RequestCancellation`.
- **Output & Nơi nhận Output:** Cung cấp dịch vụ hủy buổi cho 6 endpoint.

### 6.2. `GetActivePolicy(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("policy"), AllowAnonymous] public async Task<IActionResult> GetActivePolicy(CancellationToken ct)` — Route: `GET /api/tutoring/cancellations/policy` (Dòng 18–20)
- **Nhiệm vụ chính:** Trả về chính sách hủy buổi học đang hiệu lực cho người dùng xem trước khi đặt/hủy lịch hoặc cấu hình Admin.
- **Input & Nguồn cấp Input:** Không yêu cầu đăng nhập (`[AllowAnonymous]`). Gọi từ `Student/TutorsController.Index`, `Admin/ModerationController.Index`, và `Admin/SettingsController.Index` (`DONET_Academy.Web\Areas\Admin\Controllers\Tv1AdminControllers.cs`, dòng 111).
- **Logic xử lý chi tiết:** Gọi `cancellationService.GetActivePolicyAsync(ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `CancelPolicyDto`.

### 6.3. `GetPolicyHistory(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("admin/policies"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> GetPolicyHistory(CancellationToken ct)` — Route: `GET /api/tutoring/cancellations/admin/policies` (Dòng 22–24)
- **Nhiệm vụ chính:** Lấy lịch sử tất cả các phiên bản chính sách hủy đã từng ban hành.
- **Input & Nguồn cấp Input:** JWT role `Admin`. Gọi từ `Admin/ModerationController.Index`.
- **Logic xử lý chi tiết:** Gọi `cancellationService.GetPolicyHistoryAsync(ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<CancelPolicyDto>` -> `Admin/ModerationController.Index` (`ViewBag.PolicyHistory` và `AdminModerationVm.PolicyHistory`).

### 6.4. `RequestCancellation(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost, Authorize] public async Task<IActionResult> RequestCancellation([FromBody] CreateCancellationRequest request, CancellationToken ct)` — Route: `POST /api/tutoring/cancellations` (Dòng 26–31)
- **Nhiệm vụ chính:** Tạo yêu cầu hủy buổi học 1-1 chờ Admin duyệt.
- **Input & Nguồn cấp Input:** Claim `donet:user`, `CurrentRole`, body `CreateCancellationRequest(MaDatLich, LyDoHuy)`. Gọi từ `Student/TutorsController.RequestCancel`, `Teacher/ClassroomsController.RequestCancel`, `ClassroomController.CancelByTeacher`.
- **Logic xử lý chi tiết:** Gọi `cancellationService.RequestCancellationAsync(currentUser.GetCurrentUserId(), CurrentRole, request, ct)`. Thành công trả `StatusCode(res.StatusCode, res.Data)` (`201`), lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `201 Created` với `CancellationDto`, hoặc `400`/`403`/`404`/`409` `ApiErrorDto`.

### 6.5. `GetAllForAdmin(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("admin"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> GetAllForAdmin([FromQuery] string? status, CancellationToken ct)` — Route: `GET /api/tutoring/cancellations/admin` (Dòng 33–35)
- **Nhiệm vụ chính:** Lấy danh sách các yêu cầu hủy buổi học để Admin xét duyệt.
- **Input & Nguồn cấp Input:** Query `status` (optional), JWT role `Admin`. Gọi từ `Admin/ModerationController.Index`.
- **Logic xử lý chi tiết:** Gọi `cancellationService.GetAllCancellationsAsync(status, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<CancellationDto>` -> `Admin/ModerationController.Index` -> `Areas/Admin/Views/Moderation/Index.cshtml`.

### 6.6. `ReviewCancellation(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPut("admin/{id:int}/review"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> ReviewCancellation(int id, [FromBody] ReviewCancellationRequest request, CancellationToken ct)` — Route: `PUT /api/tutoring/cancellations/admin/{id}/review` (Dòng 37–42)
- **Nhiệm vụ chính:** Admin phê duyệt hoặc từ chối yêu cầu hủy buổi học.
- **Input & Nguồn cấp Input:** Route `id` (`MaYeuCauHuy`), claim `donet:user` (`adminUserId`), body `ReviewCancellationRequest(Approve, GhiChu)`. Gọi từ `Admin/ModerationController.ReviewCancellation`.
- **Logic xử lý chi tiết:** Gọi `cancellationService.ReviewCancellationAsync(currentUser.GetCurrentUserId(), id, request, ct)`. Thành công trả `Ok(res.Data)`, lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `CancellationDto` hoặc `400`/`404`/`409`/`500` `ApiErrorDto`.

### 6.7. `UpdatePolicy(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPut("admin/policy"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> UpdatePolicy([FromBody] UpdateCancelPolicyRequest request, CancellationToken ct)` — Route: `PUT /api/tutoring/cancellations/admin/policy` (Dòng 44–49)
- **Nhiệm vụ chính:** Admin ban hành phiên bản Chính sách hủy mới.
- **Input & Nguồn cấp Input:** JWT role `Admin` + body `UpdateCancelPolicyRequest`. Gọi từ `Admin/ModerationController.UpdatePolicy`.
- **Logic xử lý chi tiết:** Gọi `cancellationService.UpdatePolicyAsync(request, ct)`. Thành công trả `StatusCode(res.StatusCode, res.Data)` (`201`), lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `201 Created` với `CancelPolicyDto` hoặc `400`/`500` `ApiErrorDto`.

---

## Mục 7. `DONET_Academy.Backend\Controllers\Tv4\TutoringReviewsController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\TutoringReviewsController.cs`
- **Tầng kiến trúc:** `Backend API`
- **Khu vực & Base Route:** `[ApiController, Route("api/tutoring/reviews")]` (Dòng 8).

### 7.1. Primary Constructor `TutoringReviewsController(...)`
- **Chữ ký & Vị trí:** `public sealed class TutoringReviewsController(ITutoringService tutoringService, ICurrentUserService currentUser) : ControllerBase` (Dòng 9–11)
- **Nhiệm vụ chính:** Tiêm `ITutoringService` và `ICurrentUserService` cho các API đánh giá buổi học 1-1.
- **Input & Nguồn cấp Input:** DI container.
- **Logic xử lý chi tiết:** Lưu 2 dependency dùng cho 3 endpoint.
- **Output & Nơi nhận Output:** Controller instance.

### 7.2. `CreateReview(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost, Authorize(Roles = Tv1Roles.Student)] public async Task<IActionResult> CreateReview([FromBody] CreateReviewRequest request, CancellationToken ct)` — Route: `POST /api/tutoring/reviews` (Dòng 13–18)
- **Nhiệm vụ chính:** Học sinh gửi đánh giá (1–5 sao và bình luận) cho một buổi học đã hoàn thành.
- **Input & Nguồn cấp Input:** Claim `donet:student` (`currentUser.GetCurrentStudentId()`) + body `CreateReviewRequest(MaDatLich, SoSao, BinhLuan)`. Gọi từ `Student/TutorsController.SubmitReview`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.CreateReviewAsync(currentUser.GetCurrentStudentId(), request, ct)`. Thành công trả `StatusCode(res.StatusCode, res.Data)` (`201`), lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `201 Created` với `ReviewDto` hoặc `400`/`403`/`404`/`409` `ApiErrorDto` -> `Student/TutorsController.SubmitReview`.

### 7.3. `GetTeacherReviews(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("teacher/{teacherId:int}"), AllowAnonymous] public async Task<IActionResult> GetTeacherReviews(int teacherId, CancellationToken ct)` — Route: `GET /api/tutoring/reviews/teacher/{teacherId}` (Dòng 20–22)
- **Nhiệm vụ chính:** Lấy danh sách đánh giá công khai của một giáo viên.
- **Input & Nguồn cấp Input:** Route `teacherId` (`MaHoSoGiaoVien`). Endpoint `[AllowAnonymous]`. *(Chú ý: trong codebase Web BFF hiện tại chưa có `BackendApiClient` nào gọi trực tiếp route này, có thể dùng cho HTTP client/mở rộng hồ sơ giáo viên).*
- **Logic xử lý chi tiết:** Gọi `tutoringService.GetTeacherReviewsAsync(teacherId, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<ReviewDto>`.

### 7.4. `GetAdminReviews(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("admin"), Authorize(Roles = Tv1Roles.Admin)] public async Task<IActionResult> GetAdminReviews([FromQuery] int? maDatLich, [FromQuery] int? teacherId, [FromQuery] int? studentId, [FromQuery] int? minStars, [FromQuery] int? maxStars, CancellationToken ct)` — Route: `GET /api/tutoring/reviews/admin` (Dòng 24–32)
- **Nhiệm vụ chính:** Admin tra cứu đánh giá buổi học toàn hệ thống theo đặt lịch, giáo viên, học sinh và khoảng số sao.
- **Input & Nguồn cấp Input:** Query params (`maDatLich`, `teacherId`, `studentId`, `minStars`, `maxStars`) + JWT role `Admin`. Gọi từ `Admin/TutoringController.Reviews`.
- **Logic xử lý chi tiết:** Gọi `tutoringService.GetAdminReviewsAsync(maDatLich, teacherId, studentId, minStars, maxStars, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<ReviewDto>` -> `Admin/TutoringController.Reviews` -> `Areas/Admin/Views/Tutoring/Reviews.cshtml`.

---

## Mục 8. `DONET_Academy.Backend\Controllers\Tv4\CommunityController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\CommunityController.cs`
- **Tầng kiến trúc:** `Backend API`
- **Khu vực & Base Route:** `[ApiController, Route("api/community")]` (Dòng 8).

### 8.1. Primary Constructor & `TryGetCurrentUserId()`
- **Chữ ký & Vị trí:**
  - `public sealed class CommunityController(ICommunityService communityService, ICurrentUserService currentUser) : ControllerBase` (Dòng 9–11)
  - `private int? TryGetCurrentUserId()` (Dòng 13–17)
- **Nhiệm vụ chính:** Tiêm `ICommunityService`, `ICurrentUserService` và cung cấp helper đọc claim `"donet:user"` không ném lỗi cho các endpoint `[AllowAnonymous]`.
- **Input & Nguồn cấp Input:** Claim `"donet:user"` từ `ControllerBase.User`.
- **Logic xử lý chi tiết:** `TryGetCurrentUserId()` đọc `User.FindFirst("donet:user")?.Value`; nếu parse thành `int id > 0` thì trả `id`, ngược lại trả `null` (khác với `currentUser.GetCurrentUserId()` vốn ném `UnauthorizedAccessException` nếu chưa đăng nhập).
- **Output & Nơi nhận Output:** `int?` truyền vào `GetPostsAsync` và `GetPostDetailAsync` để tính cờ `UserVote` và `LaCuaToi`.

### 8.2. `GetPosts(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("posts"), AllowAnonymous] public async Task<IActionResult> GetPosts([FromQuery] string? search, [FromQuery] string sort = "newest", [FromQuery] int page = 1, [FromQuery] int pageSize = 10, CancellationToken ct = default)` — Route: `GET /api/community/posts` (Dòng 19–26)
- **Nhiệm vụ chính:** Lấy danh sách bài đăng cộng đồng phân trang.
- **Input & Nguồn cấp Input:** `TryGetCurrentUserId()`, query `search`, `sort`, `page`, `pageSize`. Gọi từ `Student/CommunityController.Index`.
- **Logic xử lý chi tiết:** Gọi `communityService.GetPostsAsync(TryGetCurrentUserId(), search, sort, page, pageSize, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `PagedResult<PostListItemDto>` -> `Student/CommunityController.Index`.

### 8.3. `GetPostDetail(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("posts/{id:int}"), AllowAnonymous] public async Task<IActionResult> GetPostDetail(int id, CancellationToken ct)` — Route: `GET /api/community/posts/{id}` (Dòng 28–33)
- **Nhiệm vụ chính:** Xem chi tiết bài đăng cộng đồng (tăng `LuotXem`) và các bình luận.
- **Input & Nguồn cấp Input:** Route `id`, `TryGetCurrentUserId()`. Gọi từ `Student/CommunityController.Details`.
- **Logic xử lý chi tiết:** Gọi `communityService.GetPostDetailAsync(TryGetCurrentUserId(), id, ct)`. Thành công trả `Ok(res.Data)`, không tìm thấy trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `PostDetailDto` hoặc `404` `ApiErrorDto` -> `Student/CommunityController.Details`.

### 8.4. `CreatePost(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("posts"), Authorize] public async Task<IActionResult> CreatePost([FromBody] CreatePostRequest request, CancellationToken ct)` — Route: `POST /api/community/posts` (Dòng 35–40)
- **Nhiệm vụ chính:** Đăng bài viết cộng đồng mới (mọi role đã đăng nhập đều có thể đăng).
- **Input & Nguồn cấp Input:** Claim `donet:user`, body `CreatePostRequest`. Gọi từ `Student/CommunityController.Create`.
- **Logic xử lý chi tiết:** Gọi `communityService.CreatePostAsync(currentUser.GetCurrentUserId(), request, ct)`.
- **Output & Nơi nhận Output:** `201 Created` với `PostListItemDto` hoặc `400`/`404` `ApiErrorDto`.

### 8.5. `UpdatePost(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPut("posts/{id:int}"), Authorize] public async Task<IActionResult> UpdatePost(int id, [FromBody] UpdatePostRequest request, CancellationToken ct)` — Route: `PUT /api/community/posts/{id}` (Dòng 42–47)
- **Nhiệm vụ chính:** Cập nhật bài viết cộng đồng (tác giả hoặc Admin).
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:user`, `User.IsInRole(Tv1Roles.Admin)`, body `UpdatePostRequest`. Gọi từ `Student/CommunityController.Edit`.
- **Logic xử lý chi tiết:** Gọi `communityService.UpdatePostAsync(currentUser.GetCurrentUserId(), User.IsInRole(Tv1Roles.Admin), id, request, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `PostDetailDto` hoặc `400`/`403`/`404` `ApiErrorDto`.

### 8.6. `SoftDeletePost(...)`
- **Chữ ký & Route & Vị trí:** `[HttpDelete("posts/{id:int}"), Authorize] public async Task<IActionResult> SoftDeletePost(int id, CancellationToken ct)` — Route: `DELETE /api/community/posts/{id}` (Dòng 49–54)
- **Nhiệm vụ chính:** Xóa ẩn bài viết cộng đồng (tác giả hoặc Admin).
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:user`, `User.IsInRole(Tv1Roles.Admin)`. Gọi từ `Student/CommunityController.Delete`.
- **Logic xử lý chi tiết:** Gọi `communityService.SoftDeletePostAsync(currentUser.GetCurrentUserId(), User.IsInRole(Tv1Roles.Admin), id, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `ApiMessageDto` hoặc `403`/`404` `ApiErrorDto`.

### 8.7. `AddComment(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("posts/{id:int}/comments"), Authorize] public async Task<IActionResult> AddComment(int id, [FromBody] CreateCommentRequest request, CancellationToken ct)` — Route: `POST /api/community/posts/{id}/comments` (Dòng 56–61)
- **Nhiệm vụ chính:** Gửi bình luận vào bài viết cộng đồng.
- **Input & Nguồn cấp Input:** Route `id` (`MaBaiDang`), claim `donet:user`, body `CreateCommentRequest`. Gọi từ `Student/CommunityController.AddComment`.
- **Logic xử lý chi tiết:** Gọi `communityService.AddCommentAsync(currentUser.GetCurrentUserId(), id, request, ct)`.
- **Output & Nơi nhận Output:** `201 Created` với `CommentDto` hoặc `400`/`404` `ApiErrorDto`.

### 8.8. `SoftDeleteComment(...)`
- **Chữ ký & Route & Vị trí:** `[HttpDelete("comments/{id:int}"), Authorize] public async Task<IActionResult> SoftDeleteComment(int id, CancellationToken ct)` — Route: `DELETE /api/community/comments/{id}` (Dòng 63–68)
- **Nhiệm vụ chính:** Xóa ẩn bình luận (chủ bình luận hoặc Admin).
- **Input & Nguồn cấp Input:** Route `id` (`MaBinhLuan`), claim `donet:user`, `User.IsInRole(Tv1Roles.Admin)`. Gọi từ `Student/CommunityController.DeleteComment`.
- **Logic xử lý chi tiết:** Gọi `communityService.SoftDeleteCommentAsync(currentUser.GetCurrentUserId(), User.IsInRole(Tv1Roles.Admin), id, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `ApiMessageDto` hoặc `403`/`404` `ApiErrorDto`.

### 8.9. `ToggleVote(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("posts/{id:int}/vote"), Authorize] public async Task<IActionResult> ToggleVote(int id, [FromBody] VoteRequest request, CancellationToken ct)` — Route: `POST /api/community/posts/{id}/vote` (Dòng 70–75)
- **Nhiệm vụ chính:** Thực hiện vote `+1`/`-1` hoặc hủy vote cho bài viết (1 phiếu/người).
- **Input & Nguồn cấp Input:** Route `id`, claim `donet:user`, body `VoteRequest`. Gọi từ `Student/CommunityController.Vote` (AJAX từ `tv4-community.js`).
- **Logic xử lý chi tiết:** Gọi `communityService.ToggleVoteAsync(currentUser.GetCurrentUserId(), id, request, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với `VoteResultDto` hoặc `400`/`404` `ApiErrorDto`.

### 8.10. `CreateReport(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPost("reports"), Authorize] public async Task<IActionResult> CreateReport([FromBody] CreateReportRequest request, CancellationToken ct)` — Route: `POST /api/community/reports` (Dòng 77–82)
- **Nhiệm vụ chính:** Gửi báo cáo vi phạm đối với `BaiDang`, `BinhLuan` hoặc `NguoiDung`.
- **Input & Nguồn cấp Input:** Claim `donet:user`, body `CreateReportRequest`. Gọi từ `Student/CommunityController.Report`.
- **Logic xử lý chi tiết:** Gọi `communityService.CreateReportAsync(currentUser.GetCurrentUserId(), request, ct)`.
- **Output & Nơi nhận Output:** `201 Created` với `ReportDto` hoặc `400`/`404`/`409` `ApiErrorDto`.

---

## Mục 9. `DONET_Academy.Backend\Controllers\Tv4\ModerationController.cs`

- **Đường dẫn:** `DONET_Academy.Backend\Controllers\Tv4\ModerationController.cs`
- **Tầng kiến trúc:** `Backend API`
- **Khu vực & Base Route:** `[ApiController, Route("api/moderation"), Authorize(Roles = Tv1Roles.Admin)]` (Dòng 8). Toàn bộ controller chỉ cho phép role `Admin`.

### 9.1. Primary Constructor `ModerationController(...)`
- **Chữ ký & Vị trí:** `public sealed class ModerationController(ICommunityService communityService, ICurrentUserService currentUser) : ControllerBase` (Dòng 9–11)
- **Nhiệm vụ chính:** Tiêm `ICommunityService` và `ICurrentUserService` cho nghiệp vụ kiểm duyệt báo cáo vi phạm của Admin.
- **Input & Nguồn cấp Input:** DI container.
- **Logic xử lý chi tiết:** Lưu 2 dependency dùng cho 2 endpoint kiểm duyệt.
- **Output & Nơi nhận Output:** Controller instance.

### 9.2. `GetReports(...)`
- **Chữ ký & Route & Vị trí:** `[HttpGet("reports")] public async Task<IActionResult> GetReports([FromQuery] string? status, CancellationToken ct)` — Route: `GET /api/moderation/reports` (Dòng 13–15)
- **Nhiệm vụ chính:** Lấy danh sách báo cáo vi phạm phục vụ bảng điều phối kiểm duyệt của Admin.
- **Input & Nguồn cấp Input:** Query `status` (optional) + JWT role `Admin`. Gọi từ `DONET_Academy.Web\Areas\Admin\Controllers\ModerationController.Index`.
- **Logic xử lý chi tiết:** Gọi `communityService.GetReportsForAdminAsync(status, ct)`.
- **Output & Nơi nhận Output:** `200 OK` với JSON `List<ReportDto>` -> `Admin/ModerationController.Index` -> `Areas/Admin/Views/Moderation/Index.cshtml`.

### 9.3. `ResolveReport(...)`
- **Chữ ký & Route & Vị trí:** `[HttpPut("reports/{id:int}/resolve")] public async Task<IActionResult> ResolveReport(int id, [FromBody] ResolveReportRequest request, CancellationToken ct)` — Route: `PUT /api/moderation/reports/{id}/resolve` (Dòng 17–22)
- **Nhiệm vụ chính:** Admin ra quyết định xử lý báo cáo vi phạm (bỏ qua hoặc ẩn nội dung / khóa tài khoản giáo viên kèm hoàn tiền 100% lịch học).
- **Input & Nguồn cấp Input:** Route `id` (`MaBaoCao`), claim `donet:user` (`adminUserId` từ `currentUser.GetCurrentUserId()`), body `ResolveReportRequest(HideContent, GhiChuXuLy)`. Gọi từ `Admin/ModerationController.ResolveReport`.
- **Logic xử lý chi tiết:** Gọi `communityService.ResolveReportAsync(currentUser.GetCurrentUserId(), id, request, ct)`. Thành công trả `Ok(res.Data)`, lỗi trả `StatusCode(res.StatusCode, new ApiErrorDto(res.Message))`.
- **Output & Nơi nhận Output:** `200 OK` với `ReportDto` hoặc `400`/`404`/`409`/`500` `ApiErrorDto` -> `Admin/ModerationController.ResolveReport`.


---

# Phần 4: Tầng Web BFF Controllers & Helpers (`DONET_Academy.Web`)

Tài liệu phân tích chi tiết 100% mã nguồn của **8 file** thuộc tầng Web BFF (`DONET_Academy.Web`) phụ trách khối Gia sư 1-1, Phòng học trực tuyến, Diễn đàn Cộng đồng, Kiểm duyệt & Định dạng hiển thị, kèm đối chiếu cơ chế gọi HTTP Client từ `DONET_Academy.Web/Services/BackendApiClient.cs`.

---

## 0. Cơ chế BFF & `BackendApiClient` (`DONET_Academy.Web/Services/BackendApiClient.cs`)

Toàn bộ các Web Controller trong Phần 4 không truy cập trực tiếp `DbContext` mà giao tiếp với `DONET_Academy.Backend` thông qua service scoped `BackendApiClient` (`L18–L172`, đăng ký DI tại `DONET_Academy.Web/Program.cs` `L15` với `IHttpClientFactory` tên `"Backend"` trỏ `Backend:BaseUrl`, timeout `20s`).

### Các phương thức của `BackendApiClient` được các Controller gọi tới

| Phương thức | Chữ ký (`L20–L70`) | Hành vi chi tiết | Kiểu trả về |
|---|---|---|---|
| `GetAsync<T>` | `public Task<ApiResult<T>> GetAsync<T>(string path, bool anonymous = false)` (`L20–L21`) | Gọi `SendAsync<T>(HttpMethod.Get, path, null, null, anonymous)`. | `Task<ApiResult<T>>` |
| `PostAsync<T>` | `public Task<ApiResult<T>> PostAsync<T>(string path, object? body = null, bool anonymous = false)` (`L23–L24`) | Gọi `SendAsync<T>(HttpMethod.Post, path, body, null, anonymous)`. | `Task<ApiResult<T>>` |
| `PutAsync<T>` | `public Task<ApiResult<T>> PutAsync<T>(string path, object? body = null, bool anonymous = false)` (`L26–L27`) | Gọi `SendAsync<T>(HttpMethod.Put, path, body, null, anonymous)`. | `Task<ApiResult<T>>` |
| `DeleteAsync` | `public Task<ApiResult<object>> DeleteAsync(string path, bool anonymous = false)` (`L29–L30`) | Gọi `SendAsync<object>(HttpMethod.Delete, path, null, null, anonymous)`. | `Task<ApiResult<object>>` |
| `SendAsync<T>` | `public async Task<ApiResult<T>> SendAsync<T>(HttpMethod method, string path, object? body = null, string? token = null, bool anonymous = false)` (`L32–L70`) | Nếu `!anonymous && token == null`: lấy `access_token` từ Cookie (`accessor.HttpContext.GetTokenAsync("access_token")`) gắn vào `Authorization: Bearer`. Nếu `body != null`: serialize JSON qua `JsonContent.Create(body)`. Nếu `!response.IsSuccessStatusCode`: gọi `TryExtractSafeErrorMessageAsync(response)` (`L99–L171`, ưu tiên đọc trường `errors`, `message`, `Message`, `detail`, `title` có độ dài `<= 260` từ JSON hoặc trả fallback tiếng Việt theo HTTP status) và trả `ApiResult<T>(false, default, safeMessage, response.StatusCode)`. Nếu thành công và `typeof(T) != typeof(object)` và không phải `204 NoContent` / `ContentLength == 0`: deserialize JSON thành `T`. Nếu gặp `HttpRequestException`, `TaskCanceledException`, `JsonException`: trả lỗi `503 ServiceUnavailable` với thông điệp `"Không kết nối được máy chủ Backend API hoặc dữ liệu phản hồi không hợp lệ."`. | `Task<ApiResult<T>>` với `ApiResult<T>(bool Success, T? Value, string Error, HttpStatusCode Status)` (`L12`) |

### Quy ước Routing, Auth Cookie & Hiển thị thông báo toàn cục (`Program.cs`, `_Layout.cshtml`, `_AdminLayout.cshtml`, `_ErrorBanner.cshtml`)

- **Routing MVC (`DONET_Academy.Web/Program.cs` `L110–L112`):**
  - `admin_root`: `/Admin` -> `Admin/Account/Login`
  - `areas`: `{area:exists}/{controller=Dashboard}/{action=Index}/{id?}`
  - `default`: `{controller=Home}/{action=Index}/{id?}`
  - Các route có attribute `[HttpGet("/...")]` / `[HttpPost("/...")]` (như `ClassroomController`) sử dụng attribute routing trực tiếp.
- **Xác thực & AJAX 401/403 (`Program.cs` `L42–L81`):**
  - `IsAjaxOrApiRequest` nhận diện các request có header `X-Requested-With: XMLHttpRequest`, `Accept: application/json` / `text/event-stream`, hoặc đường dẫn bắt đầu bằng `/Classroom/Status`, `/Classroom/KeepAlive`, `/Classroom/LeaveBeacon`, `/Student/Community/Vote` (và các endpoint Account SSE). Khi chưa đăng nhập hoặc bị từ chối quyền trên các endpoint này, middleware trả JSON `401` / `403` thay vì redirect HTML về trang Login.
- **Hiển thị `TempData` / `ViewData`:**
  - `DONET_Academy.Web/Views/Shared/_Layout.cshtml` (`L285–L303`) và `DONET_Academy.Web/Areas/Admin/Views/Shared/_AdminLayout.cshtml` (`L216–L222`) tự động render banner cho `TempData["Success"]`, `TempData["Error"]` và `ViewData["Error"]` (đồng thời đánh dấu `ViewData["_LayoutErrorRendered"] = true` để `DONET_Academy.Web/Views/Shared/_ErrorBanner.cshtml` `L3–L5` không hiển thị trùng lặp nếu layout đã render).
- **Hằng số vai trò (`DONET_Academy.Core/Contracts/Tv1Contracts.cs` `L5–L10`):**
  - `Tv1Roles.Student = "HocSinh"`, `Tv1Roles.Teacher = "GiaoVien"`, `Tv1Roles.Admin = "Admin"`.

---

## 1. `DONET_Academy.Web/Services/DisplayFormatHelper.cs`

- **Namespace:** `DONET_Academy.Web.Services` (`L3`)
- **Khai báo lớp:** `public static class DisplayFormatHelper` (`L9–L178`)
- **Mục đích chung:** Chuẩn hóa chuyển đổi mốc thời gian UTC sang múi giờ Việt Nam (UTC+7), định dạng thời gian kèm buổi trong ngày (`Sáng` / `Chiều` / `Tối`), và ánh xạ các mã enum/chuỗi trạng thái hệ thống sang nhãn tiếng Việt có dấu thống nhất trên toàn bộ Razor Views và `ClassroomController`.

### 1.1. `ToVnTime` (`L11–L14`)
- **Chữ ký:** `public static DateTime ToVnTime(DateTime dt)` (`L11–L14`) | Không gắn HTTP Route / `[Authorize]` (helper tĩnh thuần).
- **Nhiệm vụ:** Chuyển đổi `DateTime` từ UTC sang giờ Việt Nam (UTC+7).
- **Input & Nguồn cấp Input:**
  - `DateTime dt`: Nhận nội bộ từ các hàm khác trong `DisplayFormatHelper` (`BuoiTrongNgay` không gọi trực tiếp mà nhận kết quả từ `ToVnTime`; các hàm `FormatVnTimePeriod`, `FormatVnTimePeriodSeconds`, `FormatVnDateTime`, `FormatVnTimeSecondsDate`, `FormatVnDate`, `FormatSessionRange` đều gọi `ToVnTime`).
- **Logic xử lý chi tiết:**
  - Kiểm tra `dt.Kind == DateTimeKind.Utc`: nếu đúng thì cộng trực tiếp `dt.AddHours(7)`.
  - Nếu khác (`Unspecified` hoặc `Local`), ép `DateTime.SpecifyKind(dt, DateTimeKind.Utc)` trước rồi mới `.AddHours(7)` để tránh lệch giờ khi dữ liệu deserialize từ JSON không giữ `Kind = Utc`.
- **Output & Nơi nhận Output:**
  - Trả về `DateTime` (giờ UTC+7) cho các hàm định dạng chuỗi ngày giờ trong `DisplayFormatHelper`.

### 1.2. `BuoiTrongNgay` (`L16–L21`)
- **Chữ ký:** `public static string BuoiTrongNgay(DateTime vnTime)` (`L16–L21`)
- **Nhiệm vụ:** Xác định nhãn buổi trong ngày bằng tiếng Việt theo giờ địa phương (UTC+7).
- **Input & Nguồn cấp Input:**
  - `DateTime vnTime`: Thời gian đã quy đổi sang UTC+7 từ `ToVnTime(...)` do `FormatVnTimePeriod`, `FormatVnTimePeriodSeconds`, `FormatVnDateTime`, `FormatVnTimeSecondsDate`, `FormatSessionRange` truyền vào.
- **Logic xử lý chi tiết:**
  - Switch expression trên `vnTime.Hour`: `< 12 => "Sáng"`, `< 18 => "Chiều"`, `_ => "Tối"`.
- **Output & Nơi nhận Output:**
  - Trả về `"Sáng"`, `"Chiều"` hoặc `"Tối"` cho các hàm ghép chuỗi hiển thị thời gian trong `DisplayFormatHelper`.

### 1.3. `FormatVnTimePeriod` (`L26–L30`)
- **Chữ ký:** `public static string FormatVnTimePeriod(DateTime utcTime)` (`L26–L30`)
- **Nhiệm vụ:** Định dạng mốc giờ kèm buổi trong ngày dạng ngắn (`HH:mm`), không kèm ngày và giây (ví dụ: `"Sáng 08:30"`, `"Tối 20:00"`).
- **Input & Nguồn cấp Input:**
  - `DateTime utcTime`: Truyền từ Razor Views:
    - `Areas/Teacher/Views/Schedule/Index.cshtml` (`L67`): hiển thị giờ kết thúc cùng ngày của slot (`s.ThoiGianKetThuc`).
    - `Views/Classroom/TeacherRoom.cshtml` (`L297`): hiển thị thời điểm mở khóa nút kết thúc ca `unlockUtc` (96% thời lượng).
- **Logic xử lý chi tiết:**
  - Gọi `var vn = ToVnTime(utcTime);` và trả về `$"{BuoiTrongNgay(vn)} {vn:HH:mm}"`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị trực tiếp lên HTML trong `Schedule/Index.cshtml` và `TeacherRoom.cshtml`.

### 1.4. `FormatVnTimePeriodSeconds` (`L35–L39`)
- **Chữ ký:** `public static string FormatVnTimePeriodSeconds(DateTime utcTime)` (`L35–L39`)
- **Nhiệm vụ:** Định dạng mốc giờ kèm buổi trong ngày đến từng giây (`HH:mm:ss`), ví dụ `"Sáng 08:30:15"`.
- **Input & Nguồn cấp Input:**
  - `DateTime utcTime`: Truyền từ:
    - `Controllers/ClassroomController.cs` `Status` (`L138–L139`): `s.GioVaoHocSinh.Value`, `s.GioVaoGiaoVien.Value`.
    - `Views/Classroom/StudentRoom.cshtml` (`L111, L115, L278, L297`), `TeacherRoom.cshtml` (`L193, L212`), `AdminRoom.cshtml` (`L128, L153`).
    - `Areas/Teacher/Views/Classrooms/Index.cshtml` (`L57–L58`): điểm danh GV/HS.
- **Logic xử lý chi tiết:**
  - Gọi `var vn = ToVnTime(utcTime);` và trả về `$"{BuoiTrongNgay(vn)} {vn:HH:mm:ss}"`.
- **Output & Nơi nhận Output:**
  - `string` dùng trong JSON response `gioVaoHocSinhText` / `gioVaoGiaoVienText` của `ClassroomController.Status` (được `tv4-tutoring.js` cập nhật vào badge `#teacherAttendanceBadge` / `#studentAttendanceBadge`) và render SSR trong các Razor View phòng học.

### 1.5. `FormatVnDateTime` (`L44–L49`)
- **Chữ ký:** `public static string FormatVnDateTime(DateTime utcTime, bool includeYear = true)` (`L44–L49`)
- **Nhiệm vụ:** Định dạng đầy đủ ngày và giờ kèm buổi (`"dd/MM/yyyy · Buổi HH:mm"` hoặc `"dd/MM · Buổi HH:mm"` nếu `includeYear == false`).
- **Input & Nguồn cấp Input:**
  - `DateTime utcTime`, `bool includeYear = true`: Truyền từ:
    - `Controllers/ClassroomController.cs` `Status` (`L146–L147`): `s.BatDauThucTe`, `s.KetThucThucTe`.
    - Các Razor Views: `Views/Classroom/StudentRoom.cshtml` (`L181`), `TeacherRoom.cshtml` (`L129`), `AdminRoom.cshtml` (`L167, L189, L211, L215`), `Areas/Teacher/Views/Schedule/Index.cshtml` (`L66–L67`), `Areas/Teacher/Views/Classrooms/Index.cshtml` (`L116`), `Areas/Student/Views/Tutors/Index.cshtml` (`L261`), `Areas/Student/Views/Community/Index.cshtml` (`L82`), `Areas/Student/Views/Community/Details.cshtml` (`L38, L100`), `Areas/Admin/Views/Tutoring/Slots.cshtml` (`L244`), `Sessions.cshtml` (`L114–L117`), `Reviews.cshtml` (`L121, L124`), `Areas/Admin/Views/Moderation/Index.cshtml` (`L134, L141, L287`), cùng các view khác của TV1/TV2/TV5 (`Finance/*`, `Payouts/Index.cshtml`, `TeacherVerifications/Index.cshtml`, `Student/Dashboard`, `Student/Wallet`, `Teacher/Wallet`, `Account/Notifications`, `Account/Profile`, `Shared/FinanceTransaction.cshtml`).
- **Logic xử lý chi tiết:**
  - Gọi `var vn = ToVnTime(utcTime);`.
  - Chọn format ngày `includeYear ? vn.ToString("dd/MM/yyyy") : vn.ToString("dd/MM")`.
  - Trả về `$"{dateStr} · {BuoiTrongNgay(vn)} {vn:HH:mm}"`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị lên UI hoặc gán vào trường `batDauThucTeText` / `ketThucThucTeText` của JSON `ClassroomController.Status`.

### 1.6. `FormatVnTimeSecondsDate` (`L54–L58`)
- **Chữ ký:** `public static string FormatVnTimeSecondsDate(DateTime utcTime)` (`L54–L58`)
- **Nhiệm vụ:** Định dạng giờ kèm buổi đến từng giây đứng trước ngày (`"Sáng 02:00:10 · 09/12/2026"`).
- **Input & Nguồn cấp Input:**
  - `DateTime utcTime`: Truyền từ `Views/Classroom/StudentRoom.cshtml` (`L144`, `Model.ThoiGianRoiPhongHocSinh.Value`) và `Views/Classroom/TeacherRoom.cshtml` (`L109`, `Model.ThoiGianRoiPhongGiaoVien.Value`).
- **Logic xử lý chi tiết:**
  - Gọi `var vn = ToVnTime(utcTime);` và trả về `$"{BuoiTrongNgay(vn)} {vn:HH:mm:ss} · {vn:dd/MM/yyyy}"`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị thời điểm rời phòng chính xác tới giây trên màn hình chờ vào lại phòng học.

### 1.7. `FormatVnDate` (`L63`)
- **Chữ ký:** `public static string FormatVnDate(DateTime utcTime)` (`L63`)
- **Nhiệm vụ:** Định dạng chỉ ngày tháng năm theo giờ Việt Nam (`"dd/MM/yyyy"`).
- **Input & Nguồn cấp Input:**
  - `DateTime utcTime`: Truyền từ các view TV1/TV2/TV5 (`Areas/Admin/Views/Finance/Commission.cshtml`, `Users/Details.cshtml`, `Areas/Teacher/Views/Wallet/Index.cshtml`, `Views/Account/Profile.cshtml`, `Views/Home/Pricing.cshtml`).
- **Logic xử lý chi tiết:**
  - Expression-bodied: `ToVnTime(utcTime).ToString("dd/MM/yyyy")`.
- **Output & Nơi nhận Output:**
  - `string` định dạng `dd/MM/yyyy` render ra HTML.

### 1.8. `FormatSessionRange` (`L71–L86`)
- **Chữ ký:** `public static string FormatSessionRange(DateTime startUtc, DateTime endUtc)` (`L71–L86`)
- **Nhiệm vụ:** Định dạng khoảng thời gian bắt đầu – kết thúc của một ca học/slot rảnh rõ Sáng/Chiều/Tối, tự động gộp ngày hoặc gộp buổi khi trùng nhau.
- **Input & Nguồn cấp Input:**
  - `DateTime startUtc`, `DateTime endUtc`: Truyền từ Razor Views (`StudentRoom.cshtml` `L103, L166, L195, L224, L238`, `TeacherRoom.cshtml` `L152`, `AdminRoom.cshtml` `L78`, `Teacher/Classrooms/Index.cshtml` `L47`, `Teacher/Dashboard/Index.cshtml`, `Student/Tutors/Index.cshtml` `L171, L232`, `Student/Tutors/Book.cshtml` `L33`, `Student/Dashboard/Index.cshtml`, `Admin/Tutoring/Slots.cshtml` `L178, L242`, `Admin/Tutoring/Sessions.cshtml` `L113`).
- **Logic xử lý chi tiết:**
  - Quy đổi `s = ToVnTime(startUtc)`, `e = ToVnTime(endUtc)`, lấy `pStart = BuoiTrongNgay(s)`, `pEnd = BuoiTrongNgay(e)`.
  - Nếu `s.Date == e.Date`:
    - Nếu `pStart == pEnd`: `$"{s:dd/MM/yyyy} · {pStart} {s:HH:mm} – {e:HH:mm}"`.
    - Nếu khác buổi: `$"{s:dd/MM/yyyy} · {pStart} {s:HH:mm} – {pEnd} {e:HH:mm}"`.
  - Nếu khác ngày: `$"{s:dd/MM/yyyy} · {pStart} {s:HH:mm} – {e:dd/MM/yyyy} · {pEnd} {e:HH:mm}"`.
- **Output & Nơi nhận Output:**
  - `string` khoảng thời gian học render trực tiếp lên UI.

### 1.9. `StatusText` (`L91–L116`)
- **Chữ ký:** `public static string StatusText(string? code)` (`L91–L116`)
- **Nhiệm vụ:** Chuyển mã trạng thái không dấu từ Backend/Enum sang nhãn tiếng Việt có dấu, dễ đọc.
- **Input & Nguồn cấp Input:**
  - `string? code`: Nhận từ `ClassroomController.Status` (`L118, L120, L121, L134`) và rất nhiều Razor Views (`StudentRoom.cshtml`, `TeacherRoom.cshtml`, `AdminRoom.cshtml`, `Teacher/Schedule/Index.cshtml`, `Teacher/Classrooms/Index.cshtml`, `Student/Tutors/Index.cshtml`, `Admin/Tutoring/Slots.cshtml`, `Admin/Tutoring/Sessions.cshtml`, `Admin/Moderation/Index.cshtml`, `Finance/*`, `Payouts/Index.cshtml`, `TeacherVerifications/Index.cshtml`, `Wallet/Index.cshtml`, `Account/Profile.cshtml`, `Shared/FinanceTransaction.cshtml`).
- **Logic xử lý chi tiết:**
  - Gọi `code?.Trim()` và switch:
    - `null` hoặc `""` $\to$ `"—"`
    - `"Trong"` $\to$ `"Còn trống"`
    - `"DaDat"` $\to$ `"Đã đặt"`
    - `"DangHoc"` $\to$ `"Đang học"`
    - `"DangDienRa"` $\to$ `"Đang diễn ra"`
    - `"ChuaDienRa"` $\to$ `"Chưa diễn ra"`
    - `"HoanThanh"` $\to$ `"Hoàn thành"`
    - `"DaHoanThanh"` $\to$ `"Đã hoàn thành"`
    - `"DaHuy"` $\to$ `"Đã hủy"`
    - `"VangMat"` $\to$ `"Vắng mặt"`
    - `"ChoXacNhan"` $\to$ `"Chờ xác nhận"`
    - `"ChoDuyet"` $\to$ `"Chờ duyệt"`
    - `"DaDuyet"` $\to$ `"Đã duyệt"`
    - `"TuChoi"` $\to$ `"Từ chối"`
    - `"ChoXuLy"` $\to$ `"Chờ xử lý"`
    - `"DaXuLy"` $\to$ `"Đã xử lý"`
    - `"DaChuyenTien"` $\to$ `"Đã chuyển tiền"`
    - `"DangXuLy"` $\to$ `"Đang xử lý"`
    - `"ThanhCong"` $\to$ `"Thành công"`
    - `"ThatBai"` $\to$ `"Thất bại"`
    - `"BiKhoa"` $\to$ `"Bị khóa"`
    - `"HoatDong"` $\to$ `"Hoạt động"`
    - `_` $\to$ trả nguyên `code`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị vào badge trạng thái trên Razor Views hoặc trả qua JSON `trangThaiText` / `trangThaiDatLichText` trong `ClassroomController.Status`.

### 1.10. `TargetTypeText` (`L121–L128`)
- **Chữ ký:** `public static string TargetTypeText(string? code)` (`L121–L128`)
- **Nhiệm vụ:** Chuyển mã loại đối tượng báo cáo vi phạm sang tiếng Việt có dấu.
- **Input & Nguồn cấp Input:**
  - `string? code`: Nhận từ `Areas/Admin/Views/Moderation/Index.cshtml` (`L354`, truyền `r.LoaiDoiTuong` của `ReportDto`).
- **Logic xử lý chi tiết:**
  - Switch trên `code?.Trim()`: `null` hoặc `""` $\to$ `"—"`, `"BaiDang"` $\to$ `"Bài đăng"`, `"BinhLuan"` $\to$ `"Bình luận"`, `"NguoiDung"` $\to$ `"Người dùng"`, `_` $\to$ `code`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị trong badge cột ĐỐI TƯỢNG trên bảng Báo cáo vi phạm (`Moderation/Index.cshtml`).

### 1.11. `RoleText` (`L133–L140`)
- **Chữ ký:** `public static string RoleText(string? role)` (`L133–L140`)
- **Nhiệm vụ:** Chuyển tên vai trò hệ thống sang tiếng Việt có dấu.
- **Input & Nguồn cấp Input:**
  - `string? role`: Truyền từ các view của TV1 (`Admin/Users/Index.cshtml`, `Admin/Users/Details.cshtml`, `Admin/Users/Roles.cshtml`, `Views/Account/Profile.cshtml`).
- **Logic xử lý chi tiết:**
  - Switch trên `role?.Trim()`: `null` hoặc `""` $\to$ `"—"`, `"Admin"` $\to$ `"Quản trị"`, `"GiaoVien"` $\to$ `"Giáo viên"`, `"HocSinh"` $\to$ `"Học sinh"`, `_` $\to$ `role`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị tên vai trò tiếng Việt trên trang quản trị người dùng và hồ sơ cá nhân.

### 1.12. `TransactionTypeText(LoaiGiaoDichVi type)` (`L145–L155`)
- **Chữ ký:** `public static string TransactionTypeText(LoaiGiaoDichVi type)` (`L145–L155`)
- **Nhiệm vụ:** Chuyển enum `LoaiGiaoDichVi` (từ `DONET_Academy.Core.Enums`) sang mô tả tiếng Việt thân thiện cho người dùng ví.
- **Input & Nguồn cấp Input:**
  - `LoaiGiaoDichVi type`: Nhận từ overload `TransactionTypeText(string? type)` (`L164`) hoặc trực tiếp từ các view tài chính (`Student/Wallet/Index.cshtml`, `Admin/Finance/Wallet.cshtml`, `Shared/FinanceTransaction.cshtml`).
- **Logic xử lý chi tiết:**
  - Switch trên `type`:
    - `NapTien` $\to$ `"Nạp tiền vào ví"`
    - `ThanhToanKhoaHoc` $\to$ `"Thanh toán khóa học"`
    - `TamGiuDatLich` $\to$ `"Tạm giữ đặt lịch"`
    - `QuyetToanDoanhThu` $\to$ `"Chi trả doanh thu giảng dạy"`
    - `RutTien` $\to$ `"Rút tiền về ngân hàng"`
    - `HoanTienHuyLich` $\to$ `"Hoàn tiền hủy lịch"`
    - `ThanhToanPremium` $\to$ `"Thanh toán gói Premium"`
    - `_` $\to$ `type.ToString()`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị loại giao dịch ví trên UI tài chính.

### 1.13. `TransactionTypeText(string? type)` (`L160–L166`)
- **Chữ ký:** `public static string TransactionTypeText(string? type)` (`L160–L166`)
- **Nhiệm vụ:** Overload nhận chuỗi tên enum `LoaiGiaoDichVi` và chuyển thành nhãn tiếng Việt.
- **Input & Nguồn cấp Input:**
  - `string? type`: Chuỗi loại giao dịch ví từ các DTO trang tài chính/ví (`Student/Wallet/Index.cshtml`, `Admin/Finance/Wallet.cshtml`, `Shared/FinanceTransaction.cshtml`).
- **Logic xử lý chi tiết:**
  - Nếu `string.IsNullOrWhiteSpace(type)` trả `"—"`.
  - Thử `Enum.TryParse<LoaiGiaoDichVi>(type.Trim(), out var parsed)`: thành công thì gọi `TransactionTypeText(parsed)`, thất bại trả nguyên `type`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị lên bảng lịch sử giao dịch ví.

### 1.14. `PaymentMethodText` (`L171–L177`)
- **Chữ ký:** `public static string PaymentMethodText(string? method)` (`L171–L177`)
- **Nhiệm vụ:** Chuyển mã phương thức thanh toán sang nhãn tiếng Việt dễ hiểu.
- **Input & Nguồn cấp Input:**
  - `string? method`: Nhận từ `Areas/Admin/Views/Finance/Payments.cshtml` và `Views/Shared/FinanceTransaction.cshtml`.
- **Logic xử lý chi tiết:**
  - Switch trên `method?.Trim()`: `null` hoặc `""` $\to$ `"—"`; `"VietQR-Demo"` $\to$ `"VietQR mô phỏng"`; `"ViNoiBo"` $\to$ `"Ví nội bộ"`; `_` $\to$ `method`.
- **Output & Nơi nhận Output:**
  - `string` hiển thị phương thức thanh toán trên UI.

---

## 2. `DONET_Academy.Web/Controllers/ClassroomController.cs`

- **Namespace:** `DONET_Academy.Web.Controllers` (`L7`)
- **Khai báo lớp:** `[Authorize] public sealed class ClassroomController(BackendApiClient api) : Controller` (`L13–L242`)
- **Chú ý kiến trúc:** Controller sử dụng **Attribute Routing** tuyệt đối (`/Classroom/...`), phân tách rõ 3 vai trò trong cùng một phòng học 1-1: **Học sinh** (`StudentRoom`), **Giáo viên** (`TeacherRoom`) và **Admin giám sát chỉ đọc** (`AdminRoom`, không bao giờ gọi `/join`).

### 2.1. `Room` (`L16–L100`)
- **Chữ ký:** `public async Task<IActionResult> Room(int id)` (`L17–L100`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpGet("/Classroom/Room/{id:int}")]` | Kế thừa `[Authorize]` cấp lớp (cho phép mọi user đã đăng nhập có liên quan phiên học: Học sinh, Giáo viên, Admin).
- **Nhiệm vụ:** Tải thông tin phiên học 1-1, tự động điểm danh `/join` cho Học sinh/Giáo viên khi đã vào cửa sổ 15 phút trước giờ học (nếu chưa hoàn thành và chưa ở trạng thái tạm rời phòng), và điều phối đúng View theo vai trò.
- **Input & Nguồn cấp Input:**
  - `int id`: `MaPhienHoc` từ URL route `/Classroom/Room/{id}` — được gọi từ:
    - Link/Redirect ở `Areas/Student/Views/Tutors/Index.cshtml` (`L241, L250`), `Areas/Teacher/Views/Classrooms/Index.cshtml` (`L51, L75`) hoặc action `Join` (`ClassroomsController.Join`), `JoinSession` (`TutorsController.JoinSession`), `Areas/Admin/Views/Tutoring/Slots.cshtml` (`L266`), `Sessions.cshtml` (`L134`), `Areas/Admin/Views/Moderation/Index.cshtml` (`L186`).
    - JS auto-reload khi trạng thái phòng thay đổi hoặc đến giờ mở lớp trong `wwwroot/js/modules/tv4-tutoring.js` (`navigateSelfRefresh()`, `L365`: `window.location.replace('/Classroom/Room/' + sessionId)`).
    - Redirect sau các POST action `Leave`, `Rejoin`, `Complete`, `CancelByTeacher` (khi lỗi).
- **Logic xử lý chi tiết:**
  1. Gọi `api.GetAsync<SessionDto>($"api/tutoring/sessions/{id}")` (tới `TutoringSessionsController.GetSession`).
     - Nếu `!getRes.Success || getRes.Value == null`: gán `TempData["Error"] = getRes.Error` và trả `RedirectByRole()` (`L20–L24`).
  2. Lấy `session = getRes.Value` và kiểm tra vai trò: `isStudent = User.IsInRole(Tv1Roles.Student)`, `isTeacher = User.IsInRole(Tv1Roles.Teacher)`, `isAdmin = User.IsInRole(Tv1Roles.Admin)` (`L26–L29`).
  3. **Nhánh Admin (`L32–L35`):** Nếu `isAdmin && !isTeacher && !isStudent`: trả ngay `View("AdminRoom", session)` — tuyệt đối **không** gọi API `/join`.
  4. **Nhánh Học sinh (`L38–L66`):**
     - Nếu `session.DaHoanThanhNghiemThu || session.HocSinhDaRoiPhong`: trả `View("StudentRoom", session)` ngay (không auto-rejoin khi đang ở màn hình tạm rời phòng).
     - Ngược lại, nếu `DateTime.UtcNow >= session.ThoiGianBatDau.AddMinutes(-15)`: gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/join")` (tới `TutoringSessionsController.JoinSession`).
       - Nếu thành công và có `Value`: cập nhật `session = joinRes.Value`.
       - Nếu thất bại: gán `ViewData["Error"] = joinRes.Error`, `ViewData["JoinFailed"] = true`. Riêng khi `joinRes.Status == HttpStatusCode.Conflict` (`409`), gọi lại `api.GetAsync<SessionDto>($"api/tutoring/sessions/{id}")` để refresh DTO mới nhất trước khi render.
     - Trả `View("StudentRoom", session)`.
  5. **Nhánh Giáo viên (`L69–L97`):**
     - Tương tự Học sinh, kiểm tra `session.DaHoanThanhNghiemThu || session.GiaoVienDaRoiPhong` để không tự rejoin khi GV đang tạm rời phòng; nếu đã qua mốc `-15` phút và đang hợp lệ thì gọi `POST api/tutoring/sessions/{id}/join`, xử lý lỗi / `409 Conflict` refresh tương tự, rồi trả `View("TeacherRoom", session)`.
  6. **Fallback (`L99`):** Trả `View("AdminRoom", session)`.
- **Output & Nơi nhận Output:**
  - Thành công: Render `Views/Classroom/StudentRoom.cshtml`, `Views/Classroom/TeacherRoom.cshtml`, hoặc `Views/Classroom/AdminRoom.cshtml` với model `SessionDto` (`ViewData["Error"]` hiển thị ở `_Layout.cshtml` / `_ErrorBanner.cshtml`, `ViewData["JoinFailed"]` chuyển giao diện sang card báo lỗi không thể vào phòng).
  - Lỗi tải phiên học: `TempData["Error"]` (hiển thị tại `_Layout.cshtml` / `_AdminLayout.cshtml`) + Redirect theo `RedirectByRole()`.

### 2.2. `Status` (`L102–L149`)
- **Chữ ký:** `public async Task<IActionResult> Status(int id)` (`L103–L149`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpGet("/Classroom/Status/{id:int}"), ResponseCache(NoStore = true, Location = ResponseCacheLocation.None)]` | Kế thừa `[Authorize]` cấp lớp. (Ngoài ra `Program.cs` `L74` nhận diện `/Classroom/Status` là API/AJAX request để trả JSON `401` nếu hết phiên).
- **Nhiệm vụ:** Endpoint polling thời gian thực trả về trạng thái hiện tại của phiên học, điểm danh, tạm rời phòng và tạm mất kết nối dưới dạng JSON đã chuẩn hóa nhãn tiếng Việt.
- **Input & Nguồn cấp Input:**
  - `int id`: `MaPhienHoc` từ URL `/Classroom/Status/{id}` — được `tv4-tutoring.js` (`initClassroomRealtimeSync`, `syncStatus()` `L549`) gọi `fetch(statusUrl, { cache: 'no-store' })` mỗi `4000ms` (và sau `800ms` khi load trang, hoặc khi nhận event `donet:notification-refresh` từ SSE / `donet:room-force-sync`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.GetAsync<SessionDto>($"api/tutoring/sessions/{id}")` (tới `TutoringSessionsController.GetSession`).
  2. Nếu `!getRes.Success || getRes.Value == null`: trả `StatusCode((int)getRes.Status, new { ok = false, error = getRes.Error })` (`L106–L107`).
  3. Từ `s = getRes.Value`, tính toán CSS badge `trangThaiBadgeClass` (`L110–L116`) và text tiếng Việt `trangThaiText` (`L117–L121`, dùng `DisplayFormatHelper.StatusText(...)`, ưu tiên `DaHoanThanhNghiemThu` $\to$ `"DaHoanThanh"`, nếu đặt lịch `"DaHuy"` và phiên khác `"VangMat"` $\to$ `"DaHuy"`, ngược lại dùng `s.TrangThai`).
  4. Format các mốc thời gian qua `DisplayFormatHelper.FormatVnTimePeriodSeconds` (`gioVaoHocSinhText`, `gioVaoGiaoVienText`) và `DisplayFormatHelper.FormatVnDateTime` (`batDauThucTeText`, `ketThucThucTeText`), và `DisplayFormatHelper.StatusText(s.TrangThaiDatLich)`.
- **Output & Nơi nhận Output:**
  - Trả `Json(new { ok = true, maPhienHoc, trangThai, trangThaiText, trangThaiBadgeClass, daHoanThanhNghiemThu, daCoYeuCauHuy, trangThaiYeuCauHuy, trangThaiDatLich, trangThaiDatLichText, ghiChuBuoiHoc, gioVaoHocSinh, gioVaoGiaoVien, gioVaoHocSinhText, gioVaoGiaoVienText, hocSinhDaRoiPhong, thoiGianRoiPhongHocSinh, giaoVienDaRoiPhong, thoiGianRoiPhongGiaoVien, hocSinhTamMatKetNoi, giaoVienTamMatKetNoi, batDauThucTeText, ketThucThucTeText })` (hoặc HTTP lỗi kèm `{ ok = false, error }`) cho `tv4-tutoring.js` `syncStatus()` để cập nhật DOM badge, banner đếm ngược đối tác, hoặc reload phòng học khi trạng thái nghiệm thu / tự rời phòng thay đổi.

### 2.3. `Leave` (`L151–L169`)
- **Chữ ký:** `public async Task<IActionResult> Leave(int id)` (`L152–L169`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/Leave"), ValidateAntiForgeryToken, Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher}")]` (`L151`)
- **Nhiệm vụ:** Xử lý hành động người dùng bấm nút "Rời khỏi phòng học" / "Tạm rời phòng dạy" chủ động trên form.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`) qua form POST `/Classroom/Leave` kèm `__RequestVerificationToken`:
    - Form `#studentLeaveForm` trong `Views/Classroom/StudentRoom.cshtml` (`L339–L345`).
    - Form `#teacherLeaveForm` trong `Views/Classroom/TeacherRoom.cshtml` (`L348–L354`).
    - Cả hai form gắn `data-bypass-leave-guard="true"` để `tv4-tutoring.js` không gửi trùng `LeaveBeacon`.
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/leave?mode=explicit")` (tới `TutoringSessionsController.LeaveSession`).
  2. Nếu `!res.Success`: gán `TempData["Error"] = res.Error`.
  3. Nếu thành công và `User.IsInRole(Tv1Roles.Teacher)`: gán `TempData["Success"]` nhắc GV vào lại trong vòng **30 phút** (quá hạn tự đóng ca & hoàn tiền cho HS: 100% nếu chưa qua 50% thời lượng, 60% nếu đã qua/đủ 50%).
  4. Nếu thành công và là Học sinh: gán `TempData["Success"]` nhắc HS vào lại trong vòng **15 phút**.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Room), new { id })` (tải lại `/Classroom/Room/{id}` hiển thị giao diện chờ Rejoin + đồng hồ đếm ngược, kèm `TempData["Success"]`/`TempData["Error"]` trên `_Layout.cshtml`).

### 2.4. `LeaveBeacon` (`L171–L179`)
- **Chữ ký:** `public async Task<IActionResult> LeaveBeacon(int id, [FromQuery] string? mode)` (`L172–L179`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/LeaveBeacon/{id:int}"), ValidateAntiForgeryToken, Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher}")]` (`L171`)
- **Nhiệm vụ:** Tiếp nhận tín hiệu rời phòng tự động từ trình duyệt khi người dùng click chuyển trang nội bộ (`mode=explicit` qua `fetch(..., { keepalive: true })`) hoặc đóng tab/điều hướng thoát trang (`mode=unload` qua `navigator.sendBeacon`).
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc` từ route & `FormData`), `[FromQuery] string? mode` (`"explicit"` hoặc `"unload"`), và `__RequestVerificationToken` trong `FormData`:
    - Gửi bởi `tv4-tutoring.js` hàm `initActiveClassroomLeaveGuard` (`sendLeaveFetch` `L247–L261` khi bấm link `<a>` hoặc submit `<form>` không có `data-bypass-leave-guard`, và sự kiện `pagehide` `L329–L337` gọi `navigator.sendBeacon`).
- **Logic xử lý chi tiết:**
  1. Chuẩn hóa `normalizedMode`: chỉ chấp nhận `"unload"` (không phân biệt hoa thường), mọi giá trị khác ép thành `"explicit"` (`L174`).
  2. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/leave?mode={normalizedMode}")` (tới `TutoringSessionsController.LeaveSession`).
- **Output & Nơi nhận Output:**
  - Thành công: `Ok(new { ok = true })` (`200 OK`).
  - Thất bại: `StatusCode((int)res.Status, new { ok = false, error = res.Error })`.
  - Trả về cho `fetch` / `sendBeacon` trong `tv4-tutoring.js` (không redirect, không ghi `TempData`).

### 2.5. `KeepAlive` (`L181–L188`)
- **Chữ ký:** `public async Task<IActionResult> KeepAlive(int id)` (`L182–L188`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/KeepAlive/{id:int}"), ValidateAntiForgeryToken, Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher}")]` (`L181`)
- **Nhiệm vụ:** Nhận nhịp heartbeat định kỳ từ client đang mở phòng học để Backend duy trì trạng thái đang kết nối (xóa cờ tạm mất kết nối nếu có).
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc` từ route) và `__RequestVerificationToken` trong `FormData`:
    - Gửi bởi `tv4-tutoring.js` hàm `sendKeepAlive()` (`L224–L237`), chạy ngay khi mở phòng đang active, mỗi `45000ms` (`45s`), và khi trình duyệt khôi phục từ bfcache (`pageshow` `event.persisted`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/keep-alive")` (tới `TutoringSessionsController.KeepAliveSession`).
- **Output & Nơi nhận Output:**
  - Thành công: `Ok(new { ok = true })`.
  - Thất bại: `StatusCode((int)res.Status, new { ok = false, error = res.Error })`.
  - Trả về cho `fetch` của `tv4-tutoring.js`.

### 2.6. `Rejoin` (`L190–L202`)
- **Chữ ký:** `public async Task<IActionResult> Rejoin(int id)` (`L191–L202`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/Rejoin"), ValidateAntiForgeryToken, Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher}")]` (`L190`)
- **Nhiệm vụ:** Cho phép Học sinh hoặc Giáo viên đang ở trạng thái tạm rời phòng bấm nút quay lại phòng học.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`) từ form POST `/Classroom/Rejoin`:
    - Form `#studentRejoinForm` (`Views/Classroom/StudentRoom.cshtml` `L149–L155`).
    - Form `#teacherRejoinForm` (`Views/Classroom/TeacherRoom.cshtml` `L114–L120`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/join")` (tới `TutoringSessionsController.JoinSession`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"]` theo vai trò (`"Đã vào lại phòng dạy 1-1 thành công."` cho GV, `"Đã vào lại phòng học 1-1 thành công."` cho HS).
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Room), new { id })` (tải lại `/Classroom/Room/{id}` để mở lại iframe Jitsi nếu vào lại kịp hạn; thông báo hiển thị qua `_Layout.cshtml`).

### 2.7. `Complete` (`L204–L217`)
- **Chữ ký:** `public async Task<IActionResult> Complete(int id, string? ghiChuBuoiHoc)` (`L205–L217`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/Complete"), ValidateAntiForgeryToken, Authorize(Roles = $"{Tv1Roles.Teacher},{Tv1Roles.Admin}")]` (`L204`)
- **Nhiệm vụ:** Xác nhận hoàn thành buổi học và giải ngân học phí vào ví giáo viên ngay từ giao diện phòng dạy.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`), `string? ghiChuBuoiHoc`:
    - Từ form `#teacherCompleteForm` trong `Views/Classroom/TeacherRoom.cshtml` (`L316–L326`, gắn `data-donet-submit-once="true"` và `data-bypass-leave-guard="true"`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/complete", new CompleteSessionRequest(ghiChuBuoiHoc))` (tới `TutoringSessionsController.CompleteSession`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã xác nhận hoàn thành buổi học và cộng học phí vào ví thành công!"`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Room), new { id })` (tải lại `/Classroom/Room/{id}` hiển thị trạng thái đã hoàn thành + thông báo qua `_Layout.cshtml`).

### 2.8. `CancelByTeacher` (`L219–L234`)
- **Chữ ký:** `public async Task<IActionResult> CancelByTeacher(int id, int maDatLich, string lyDoHuy)` (`L220–L234`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/CancelByTeacher"), ValidateAntiForgeryToken, Authorize(Roles = Tv1Roles.Teacher)]` (`L219`)
- **Nhiệm vụ:** Cho phép Giáo viên gửi yêu cầu hủy buổi học ngay trong phòng dạy (hoàn 100% học phí cho học sinh, chờ Admin phê duyệt).
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`), `int maDatLich`, `string lyDoHuy`:
    - Từ form `#cancelTeacherRoomForm` trong modal `#cancelTeacherRoomModal` của `Views/Classroom/TeacherRoom.cshtml` (`L374–L386`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<CancellationDto>("api/tutoring/cancellations", new CreateCancellationRequest(maDatLich, lyDoHuy))` (tới `TutoringCancellationsController.RequestCancellation`).
  2. Nếu `!res.Success`: gán `TempData["Error"] = res.Error` và trả `RedirectToAction(nameof(Room), new { id })` (quay lại phòng dạy).
  3. Nếu thành công: gán `TempData["Success"] = "Đã gửi yêu cầu hủy buổi học (hoàn 100% học phí cho học sinh) chờ Quản trị viên duyệt."`.
- **Output & Nơi nhận Output:**
  - Thành công: `Redirect("/Teacher/Classrooms")` (chuyển về `Teacher/ClassroomsController.Index` kèm banner `TempData["Success"]`).
  - Thất bại: `RedirectToAction(nameof(Room), new { id })` kèm `TempData["Error"]`.

### 2.9. `RedirectByRole` (`L236–L241`)
- **Chữ ký:** `private IActionResult RedirectByRole()` (`L236–L241`)
- **Nhiệm vụ:** Helper điều hướng người dùng về trang danh sách lớp/quản trị phù hợp vai trò khi không tải được phiên học trong `Room`.
- **Input & Nguồn cấp Input:**
  - Đọc `ControllerBase.User` (`ClaimsPrincipal`), được gọi tại `Room` (`L23`).
- **Logic xử lý chi tiết:**
  - `User.IsInRole(Tv1Roles.Teacher)` $\to$ `Redirect("/Teacher/Classrooms")`.
  - `User.IsInRole(Tv1Roles.Admin)` $\to$ `Redirect("/Admin/Moderation")`.
  - Mặc định (Học sinh hoặc vai trò khác) $\to$ `Redirect("/Student/Tutors?tab=bookings")`.
- **Output & Nơi nhận Output:**
  - `RedirectResult` trả về cho action `Room`.

---

## 3. `DONET_Academy.Web/Areas/Teacher/Controllers/ScheduleController.cs`

- **Namespace:** `DONET_Academy.Web.Areas.Teacher.Controllers` (`L6`)
- **Khai báo lớp:** `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)] public sealed class ScheduleController(BackendApiClient api) : Controller` (`L11–L55`)
- **Route nền:** `/Teacher/Schedule/{action=Index}/{id?}` (theo convention area route `Program.cs` `L111`).

### 3.1. `Index` (`L14–L21`)
- **Chữ ký:** `public async Task<IActionResult> Index()` (`L14–L21`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Teacher/Schedule` hoặc `/Teacher/Schedule/Index` | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Tải danh sách lịch rảnh hiện tại của Giáo viên và danh sách các môn học đã được Admin phê duyệt để mở ca dạy mới.
- **Input & Nguồn cấp Input:**
  - Không có tham số đầu vào; điều hướng từ menu `"Lịch Dạy"` trong `_Layout.cshtml` (`L182`), nút `"Quản lý lịch rảnh"` ở `Teacher/Classrooms/Index.cshtml` (`L12`), hoặc sau các action `Create`/`Update`/`Delete`.
- **Logic xử lý chi tiết:**
  1. Gọi `api.GetAsync<TeacherSchedulePageDto>("api/tutoring/schedule/my")` (tới `TutoringScheduleController.GetMySchedule`).
  2. Nếu `!res.Success`: gán `ViewData["Error"] = res.Error`.
  3. Nếu thành công và `res.Value != null` thì truyền `res.Value` vào View, ngược lại truyền fallback `new TeacherSchedulePageDto([], [])`.
- **Output & Nơi nhận Output:**
  - Trả `View(TeacherSchedulePageDto)` render `Areas/Teacher/Views/Schedule/Index.cshtml` (`ViewData["Error"]` hiển thị ở `_Layout.cshtml` / `_ErrorBanner.cshtml`).

### 3.2. `Create` (`L23–L33`)
- **Chữ ký:** `public async Task<IActionResult> Create(int maMonHoc, DateTime thoiGianBatDau, DateTime thoiGianKetThuc, decimal giaTien)` (`L24–L33`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Teacher/Schedule/Create`) | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Tạo mới một khung giờ rảnh dạy 1-1 cho giáo viên.
- **Input & Nguồn cấp Input:**
  - `maMonHoc`, `thoiGianBatDau`, `thoiGianKetThuc`, `giaTien` từ form POST `/Teacher/Schedule/Create` trong modal `#addSlotModal` của `Areas/Teacher/Views/Schedule/Index.cshtml` (`L124–L155`; có đồng bộ giờ kết thúc qua `tv4-tutoring.js` `initScheduleSlotTimeSync`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SlotDto>("api/tutoring/schedule", new CreateSlotRequest(maMonHoc, DateTime.SpecifyKind(thoiGianBatDau, DateTimeKind.Unspecified), DateTime.SpecifyKind(thoiGianKetThuc, DateTimeKind.Unspecified), giaTien))` (tới `TutoringScheduleController.CreateSlot`). Việc gắn `DateTimeKind.Unspecified` giữ nguyên giá trị giờ địa phương VN mà người dùng nhập từ `<input type="datetime-local">` để Backend tự quy đổi nhất quán.
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã mở khung giờ rảnh dạy 1-1 thành công!"`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về `/Teacher/Schedule` (kèm thông báo qua `TempData` ở `_Layout.cshtml`).

### 3.3. `Update` (`L35–L45`)
- **Chữ ký:** `public async Task<IActionResult> Update(int id, int maMonHoc, DateTime thoiGianBatDau, DateTime thoiGianKetThuc, decimal giaTien, string? rowVersionBase64)` (`L36–L45`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Teacher/Schedule/Update`) | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Cập nhật thông tin khung giờ rảnh còn trống, có kèm `rowVersionBase64` chống xung đột đồng thời (concurrency).
- **Input & Nguồn cấp Input:**
  - `id` (`MaLichRanh`), `maMonHoc`, `thoiGianBatDau`, `thoiGianKetThuc`, `giaTien`, `rowVersionBase64` từ form POST `/Teacher/Schedule/Update` trong modal `#editSlotModal` của `Areas/Teacher/Views/Schedule/Index.cshtml` (`L168–L200`), được `tv4-tutoring.js` `initEditSlotModal` (`L128–L145`) đổ dữ liệu từ `data-*` của nút "Sửa".
- **Logic xử lý chi tiết:**
  1. Gọi `api.PutAsync<SlotDto>($"api/tutoring/schedule/{id}", new UpdateSlotRequest(maMonHoc, DateTime.SpecifyKind(thoiGianBatDau, DateTimeKind.Unspecified), DateTime.SpecifyKind(thoiGianKetThuc, DateTimeKind.Unspecified), giaTien, rowVersionBase64))` (tới `TutoringScheduleController.UpdateSlot`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã cập nhật khung giờ rảnh."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về `/Teacher/Schedule` (kèm `TempData`).

### 3.4. `Delete` (`L47–L54`)
- **Chữ ký:** `public async Task<IActionResult> Delete(int id)` (`L48–L54`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Teacher/Schedule/Delete`) | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Xóa một khung giờ rảnh chưa có người đặt.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaLichRanh`) từ form POST inline trong bảng ở `Areas/Teacher/Views/Schedule/Index.cshtml` (`L87–L91`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.DeleteAsync($"api/tutoring/schedule/{id}")` (tới `TutoringScheduleController.DeleteSlot`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã xóa khung giờ rảnh."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về `/Teacher/Schedule` (kèm `TempData`).

---

## 4. `DONET_Academy.Web/Areas/Teacher/Controllers/ClassroomsController.cs`

- **Namespace:** `DONET_Academy.Web.Areas.Teacher.Controllers` (`L6`)
- **Khai báo lớp:** `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)] public sealed class ClassroomsController(BackendApiClient api) : Controller` (`L11–L44`)
- **Route nền:** `/Teacher/Classrooms/{action=Index}/{id?}`

### 4.1. `Index` (`L14–L19`)
- **Chữ ký:** `public async Task<IActionResult> Index()` (`L14–L19`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Teacher/Classrooms` hoặc `/Teacher/Classrooms/Index` | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Lấy danh sách các phiên học 1-1 của Giáo viên hiện tại để hiển thị trạng thái phòng, điểm danh, hoàn thành buổi dạy hoặc gửi yêu cầu hủy.
- **Input & Nguồn cấp Input:**
  - Không có tham số; truy cập từ menu `"Lớp 1-1"` trong `_Layout.cshtml` (`L186`), link ở `Schedule/Index.cshtml` (`L96`), `TeacherRoom.cshtml` (`L59`), hoặc sau các redirect từ `ClassroomController`, `Complete`, `RequestCancel`.
- **Logic xử lý chi tiết:**
  1. Gọi `api.GetAsync<List<SessionDto>>("api/tutoring/sessions/my")` (tới `TutoringSessionsController.GetMySessions`).
  2. Nếu `!res.Success`: gán `ViewData["Error"] = res.Error`.
  3. Trả View kèm `res.Value ?? []` nếu thành công, ngược lại `new List<SessionDto>()`.
- **Output & Nơi nhận Output:**
  - Trả `View(List<SessionDto>)` render `Areas/Teacher/Views/Classrooms/Index.cshtml` (`ViewData["Error"]` hiển thị ở `_Layout.cshtml` / `_ErrorBanner.cshtml`).

### 4.2. `Join` (`L21–L25`)
- **Chữ ký:** `public IActionResult Join(int id)` (`L22–L25`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Teacher/Classrooms/Join`) | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Endpoint POST chuyển hướng Giáo viên vào phòng học 1-1 trực tuyến (hiện tại trên View dùng link trực tiếp `/Classroom/Room/@p.MaPhienHoc`, action POST vẫn được giữ lại để điều hướng thống nhất).
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`) từ route/form POST `/Teacher/Classrooms/Join`.
- **Logic xử lý chi tiết:**
  1. Không gọi API Backend trực tiếp; chuyển hướng sang `ClassroomController.Room` để thực hiện kiểm tra giờ mở lớp và gọi `/join` tập trung tại một chỗ.
- **Output & Nơi nhận Output:**
  - `Redirect($"/Classroom/Room/{id}")` (gọi `ClassroomController.Room`).

### 4.3. `Complete` (`L27–L34`)
- **Chữ ký:** `public async Task<IActionResult> Complete(int id, string? ghiChuBuoiHoc)` (`L28–L34`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Teacher/Classrooms/Complete`) | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Xác nhận hoàn thành buổi dạy từ danh sách lớp 1-1 của Giáo viên để đóng ca và nhận học phí vào ví.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`), `string? ghiChuBuoiHoc` từ form POST `/Teacher/Classrooms/Complete` trong modal `#completeSessionModal` của `Areas/Teacher/Views/Classrooms/Index.cshtml` (`L143–L154`), nạp `id` & tiêu đề qua `tv4-tutoring.js` `initCompleteSessionModal` (`L147–L160`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/complete", new CompleteSessionRequest(ghiChuBuoiHoc))` (tới `TutoringSessionsController.CompleteSession`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã xác nhận hoàn thành buổi dạy và nhận học phí vào ví!"`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về `/Teacher/Classrooms` (kèm `TempData`).

### 4.4. `RequestCancel` (`L36–L43`)
- **Chữ ký:** `public async Task<IActionResult> RequestCancel(int maDatLich, string lyDoHuy)` (`L37–L43`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Teacher/Classrooms/RequestCancel`) | `[Area("Teacher"), Authorize(Roles = Tv1Roles.Teacher)]`.
- **Nhiệm vụ:** Giáo viên gửi yêu cầu hủy ca dạy từ màn hình danh sách Lớp 1-1 (học sinh sẽ được hoàn 100% học phí khi Admin duyệt).
- **Input & Nguồn cấp Input:**
  - `int maDatLich`, `string lyDoHuy` từ form POST `/Teacher/Classrooms/RequestCancel` trong modal `#cancelTeacherModal` của `Areas/Teacher/Views/Classrooms/Index.cshtml` (`L171–L182`), được `tv4-tutoring.js` `initTeacherCancelModal` (`L162–L178`) điền sẵn từ `data-*` của nút "Hủy buổi dạy".
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<CancellationDto>("api/tutoring/cancellations", new CreateCancellationRequest(maDatLich, lyDoHuy))` (tới `TutoringCancellationsController.RequestCancellation`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã gửi yêu cầu hủy ca dạy (học sinh sẽ được hoàn 100%) chờ Admin duyệt."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về `/Teacher/Classrooms` (kèm `TempData`).

---

## 5. `DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs`

- **Namespace:** `DONET_Academy.Web.Areas.Student.Controllers` (`L7`)
- **Khai báo lớp:** `[Area("Student"), Authorize(Roles = Tv1Roles.Student)] public sealed class TutorsController(BackendApiClient api) : Controller` (`L12–L122`)
- **Route nền:** `/Student/Tutors/{action=Index}/{id?}`

### 5.1. `Index` (`L15–L49`)
- **Chữ ký:** `public async Task<IActionResult> Index(int? maMonHoc, string? search, decimal? maxPrice, string? tab)` (`L15–L49`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Student/Tutors` hoặc `/Student/Tutors/Index` | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Hiển thị trang 2 tab cho Học sinh: (1) Tìm gia sư 1-1 theo bộ lọc môn học/từ khóa/học phí tối đa kèm nút theo dõi giáo viên (liên kết module TV1), và (2) Lịch học 1-1 của tôi kèm chính sách hủy hiện hành.
- **Input & Nguồn cấp Input:**
  - Query string `maMonHoc`, `search`, `maxPrice`, `tab`:
    - Từ form lọc GET `/Student/Tutors` trong `Areas/Student/Views/Tutors/Index.cshtml` (`L69–L94`), link menu `"Gia Sư 1-1"` (`_Layout.cshtml` `L144`), link quay lại `/Student/Tutors?tab=bookings` (`ClassroomController.RedirectByRole`, `StudentRoom.cshtml`), hoặc redirect sau `ConfirmBook`, `RequestCancel`, `SubmitReview`, `ToggleFollow`.
- **Logic xử lý chi tiết:**
  1. Xây dựng query string qua `HttpUtility.ParseQueryString(string.Empty)` (`L17–L21`): gắn `maMonHoc`, `search` (`.Trim()`), `maxPrice` nếu có giá trị.
  2. Gọi song song 5 API Backend bằng `Task.WhenAll` (`L23–L28`):
     - `api.GetAsync<List<TutorListItemDto>>($"api/tutoring/tutors{query}")` $\to$ `TutoringScheduleController.GetTutors`
     - `api.GetAsync<List<BookingDto>>("api/tutoring/bookings/my")` $\to$ `TutoringBookingsController.GetMyBookings`
     - `api.GetAsync<RegistrationOptionsDto>("api/profiles/options", anonymous: true)` $\to$ `ProfilesController.Options` (TV1 - lấy danh sách môn học)
     - `api.GetAsync<List<LookupDto>>("api/profiles/following")` $\to$ `ProfilesController.Following` (TV1 - lấy danh sách ID giáo viên HS đang theo dõi)
     - `api.GetAsync<CancelPolicyDto>("api/tutoring/cancellations/policy")` $\to$ `TutoringCancellationsController.GetActivePolicy`
  3. Kiểm tra lỗi ưu tiên theo thứ tự: nếu `!tutorsRes.Success` thì gán `ViewData["Error"] = tutorsRes.Error`; ngược lại nếu `!bookingsRes.Success` thì gán `ViewData["Error"] = bookingsRes.Error` (`L30–L35`).
  4. Nạp dữ liệu vào `ViewBag`:
     - `ViewBag.MyBookings`: `bookingsRes.Value ?? []`
     - `ViewBag.Subjects`: `optionsTask.Result.Value?.Subjects ?? []`
     - `ViewBag.FollowedTeacherIds`: `HashSet<int>` các ID giáo viên đang theo dõi (`L39–L41`)
     - `ViewBag.CancelPolicy`: `CancelPolicyDto` hoặc `null`
     - `ViewBag.FilterMonHoc`, `ViewBag.FilterSearch`, `ViewBag.FilterMaxPrice`
     - `ViewBag.ActiveTab`: `"bookings"` nếu `tab` bằng `"bookings"` (không phân biệt hoa thường), ngược lại `"tutors"` (`L46`).
- **Output & Nơi nhận Output:**
  - Trả `View(List<TutorListItemDto>)` render `Areas/Student/Views/Tutors/Index.cshtml` (dữ liệu phụ truyền qua `ViewBag`, lỗi tải truyền qua `ViewData["Error"]` hiển thị ở `_Layout.cshtml` / `_ErrorBanner.cshtml`).

### 5.2. `Book` (`L51–L60`)
- **Chữ ký:** `public async Task<IActionResult> Book(int id)` (`L51–L60`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Student/Tutors/Book/{id}` | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Tải thông tin chi tiết ca rảnh và chính sách hủy hiện hành để Học sinh xác nhận trước khi đặt lịch và tạm giữ học phí (Escrow).
- **Input & Nguồn cấp Input:**
  - `int id` (`MaLichRanh`) từ link `"Đặt ca này"` (`/Student/Tutors/Book/@s.MaLichRanh`) trong `Areas/Student/Views/Tutors/Index.cshtml` (`L174`) hoặc khi redirect lỗi từ `ConfirmBook`.
- **Logic xử lý chi tiết:**
  1. Gọi `api.GetAsync<BookingConfirmDto>($"api/tutoring/bookings/slot/{id}")` (tới `TutoringBookingsController.GetSlotForBooking`).
  2. Nếu `!res.Success || res.Value == null`: gán `TempData["Error"] = res.Error` và trả `RedirectToAction(nameof(Index))`.
  3. Nếu thành công: trả `View(res.Value)`.
- **Output & Nơi nhận Output:**
  - Thành công: Render `Areas/Student/Views/Tutors/Book.cshtml` với model `BookingConfirmDto`.
  - Thất bại: `RedirectToAction(nameof(Index))` về `/Student/Tutors` kèm `TempData["Error"]`.

### 5.3. `ConfirmBook` (`L62–L74`)
- **Chữ ký:** `public async Task<IActionResult> ConfirmBook(int maLichRanh, string? rowVersionBase64)` (`L63–L74`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Tutors/ConfirmBook`) | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Xác nhận đặt lịch học 1-1 trên khung giờ rảnh và kích hoạt giữ hộ học phí từ ví Học sinh.
- **Input & Nguồn cấp Input:**
  - `int maLichRanh`, `string? rowVersionBase64` (chống đặt trùng đồng thời) từ form POST `/Student/Tutors/ConfirmBook` trong `Areas/Student/Views/Tutors/Book.cshtml` (`L52–L62`, gắn `data-donet-submit-once="true"` của `tv4-tutoring.js`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<BookingDto>("api/tutoring/bookings", new CreateBookingRequest(maLichRanh, rowVersionBase64))` (tới `TutoringBookingsController.BookSlot`).
  2. Nếu `!res.Success`: gán `TempData["Error"] = res.Error` và trả `RedirectToAction(nameof(Book), new { id = maLichRanh })`.
  3. Nếu thành công: gán `TempData["Success"] = $"Đặt lịch 1-1 thành công! Mã phòng học: {res.Value?.MaPhong}. Học phí đang được tạm giữ an toàn."`.
- **Output & Nơi nhận Output:**
  - Thành công: `RedirectToAction(nameof(Index), new { tab = "bookings" })` về tab `"Lịch Học 1-1 Của Tôi"` kèm `TempData["Success"]`.
  - Lỗi: `RedirectToAction(nameof(Book), new { id = maLichRanh })` kèm `TempData["Error"]`.

### 5.4. `RequestCancel` (`L76–L88`)
- **Chữ ký:** `public async Task<IActionResult> RequestCancel(int maDatLich, string lyDoHuy)` (`L77–L88`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Tutors/RequestCancel`) | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Học sinh gửi yêu cầu hủy buổi học đã đặt và nhận thông báo dự kiến hoàn tiền theo chính sách hiện hành (chờ Admin duyệt).
- **Input & Nguồn cấp Input:**
  - `int maDatLich`, `string lyDoHuy` từ form POST `/Student/Tutors/RequestCancel` trong modal `#cancelBookingModal` của `Areas/Student/Views/Tutors/Index.cshtml` (`L306–L317`), được `tv4-tutoring.js` `initCancelModal` (`L41–L82`) điền `maDatLich` và hiển thị gợi ý hoàn tiền.
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<CancellationDto>("api/tutoring/cancellations", new CreateCancellationRequest(maDatLich, lyDoHuy))` (tới `TutoringCancellationsController.RequestCancellation`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: kiểm tra `res.Value?.DungHan == true`:
     - Đúng hạn: `TempData["Success"] = $"Đã gửi yêu cầu hủy đúng hạn (dự kiến hoàn {res.Value.SoTienDuocHoan:N0}đ) chờ Admin phê duyệt."`
     - Sát giờ: `TempData["Success"] = "Đã gửi yêu cầu hủy sát giờ (hoàn 0đ theo chính sách) chờ Admin phê duyệt."`
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index), new { tab = "bookings" })` về tab lịch học của tôi kèm `TempData`.

### 5.5. `SubmitReview` (`L90–L100`)
- **Chữ ký:** `public async Task<IActionResult> SubmitReview(int maDatLich, int soSao, string? binhLuan)` (`L91–L100`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Tutors/SubmitReview`) | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Học sinh gửi đánh giá 1–5 sao và nhận xét cho buổi học đã hoàn thành.
- **Input & Nguồn cấp Input:**
  - `int maDatLich`, `int soSao`, `string? binhLuan` từ form POST `/Student/Tutors/SubmitReview` trong modal `#reviewBookingModal` của `Areas/Student/Views/Tutors/Index.cshtml` (`L331–L353`), được `tv4-tutoring.js` `initReviewModal` (`L84–L126`) quản lý chọn sao.
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<ReviewDto>("api/tutoring/reviews", new CreateReviewRequest(maDatLich, soSao, binhLuan))` (tới `TutoringReviewsController.CreateReview`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Cảm ơn bạn đã gửi đánh giá chất lượng buổi học!"`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index), new { tab = "bookings" })` kèm `TempData`.

### 5.6. `ToggleFollow` (`L102–L115`)
- **Chữ ký:** `public async Task<IActionResult> ToggleFollow(int teacherId, bool currentlyFollowing)` (`L103–L115`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Tutors/ToggleFollow`) | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Bật/tắt theo dõi giáo viên (kết nối API hồ sơ TV1).
- **Input & Nguồn cấp Input:**
  - `int teacherId` (`MaHoSoGiaoVien`), `bool currentlyFollowing` từ form POST inline trên mỗi thẻ gia sư ở `Areas/Student/Views/Tutors/Index.cshtml` (`L124–L131`).
- **Logic xử lý chi tiết:**
  1. Nếu `currentlyFollowing == true`: gọi `api.DeleteAsync($"api/profiles/following/{teacherId}")` (tới `ProfilesController.Unfollow`).
  2. Ngược lại: gọi `api.PutAsync<object>($"api/profiles/following/{teacherId}")` (tới `ProfilesController.Follow`).
  3. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  4. Nếu thành công: `TempData["Success"] = currentlyFollowing ? "Đã bỏ theo dõi giáo viên." : "Đã theo dõi giáo viên thành công!"`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về `/Student/Tutors` kèm `TempData`.

### 5.7. `JoinSession` (`L117–L121`)
- **Chữ ký:** `public IActionResult JoinSession(int maPhienHoc)` (`L118–L121`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Tutors/JoinSession`) | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Endpoint POST chuyển hướng Học sinh vào phòng học trực tuyến 1-1 (hiện tại trên View dùng thẻ `<a>` tới `/Classroom/Room/@b.MaPhienHoc.Value`, action POST giữ làm cổng điều hướng dự phòng).
- **Input & Nguồn cấp Input:**
  - `int maPhienHoc` qua POST form `/Student/Tutors/JoinSession`.
- **Logic xử lý chi tiết:**
  1. Trả `Redirect($"/Classroom/Room/{maPhienHoc}")`.
- **Output & Nơi nhận Output:**
  - `RedirectResult` sang `ClassroomController.Room`.

---

## 6. `DONET_Academy.Web/Areas/Student/Controllers/CommunityController.cs`

- **Namespace:** `DONET_Academy.Web.Areas.Student.Controllers` (`L7`)
- **Khai báo lớp:** `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")] public sealed class CommunityController(BackendApiClient api) : Controller` (`L12–L113`)
- **Lưu ý phân quyền:** Tuy đặt trong Area `Student` (`/Student/Community/...`), controller mở quyền truy cập cho cả 3 vai trò (`HocSinh`, `GiaoVien`, `Admin`); phía View kiểm tra vai trò `Admin` để dùng `_AdminLayout.cshtml` (`Community/Index.cshtml` `L4`, `Community/Details.cshtml` `L5`).

### 6.1. `Index` (`L15–L31`)
- **Chữ ký:** `public async Task<IActionResult> Index(string? search, string sort = "newest", int page = 1)` (`L15–L31`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Student/Community` hoặc `/Student/Community/Index` | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Hiển thị danh sách bài viết thảo luận cộng đồng có tìm kiếm, sắp xếp và phân trang (cố định `pageSize = 10`).
- **Input & Nguồn cấp Input:**
  - Query params `search`, `sort` (`newest` / `votes` / `views`), `page`: từ form lọc GET và thanh phân trang trong `Areas/Student/Views/Community/Index.cshtml` (`L24–L42, L120–L133`), menu `"Cộng Đồng"` trong `_Layout.cshtml` (`L152, L198`), hoặc redirect từ `Details`, `Create`, `Delete`, `Report`.
- **Logic xử lý chi tiết:**
  1. Tạo query string qua `HttpUtility.ParseQueryString(string.Empty)` (`L17–L21`): thêm `search` (nếu có, `.Trim()`), `sort` (mặc định `"newest"` nếu rỗng), `page = Math.Max(1, page)`, `pageSize = "10"`.
  2. Gọi `api.GetAsync<PagedResult<PostListItemDto>>($"api/community/posts?{qs}")` (tới `CommunityController.GetPosts`).
  3. Nếu `!res.Success`: `ViewData["Error"] = res.Error`.
  4. Gán `ViewBag.FilterSearch = search`, `ViewBag.FilterSort = sort`.
  5. Trả View với `res.Value` hoặc fallback `new PagedResult<PostListItemDto>([], 0, 1, 10)`.
- **Output & Nơi nhận Output:**
  - Trả `View(PagedResult<PostListItemDto>)` render `Areas/Student/Views/Community/Index.cshtml` (`ViewData["Error"]` hiển thị qua `_Layout.cshtml` / `_AdminLayout.cshtml` / `_ErrorBanner.cshtml`).

### 6.2. `Details` (`L33–L42`)
- **Chữ ký:** `public async Task<IActionResult> Details(int id)` (`L33–L42`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Student/Community/Details/{id}` | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Xem chi tiết một bài viết cộng đồng kèm toàn bộ bình luận và trạng thái vote của người dùng hiện tại.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaBaiDang`) từ link tiêu đề / nút `"Xem & Thảo luận"` trong `Areas/Student/Views/Community/Index.cshtml` (`L79, L99`) hoặc redirect sau `Create`, `Edit`, `AddComment`, `DeleteComment`, `Report`.
- **Logic xử lý chi tiết:**
  1. Gọi `api.GetAsync<PostDetailDto>($"api/community/posts/{id}")` (tới `CommunityController.GetPostDetail`).
  2. Nếu `!res.Success || res.Value == null`: gán `TempData["Error"] = res.Error` và trả `RedirectToAction(nameof(Index))`.
  3. Nếu thành công: trả `View(res.Value)`.
- **Output & Nơi nhận Output:**
  - Thành công: Render `Areas/Student/Views/Community/Details.cshtml` với model `PostDetailDto`.
  - Lỗi / không tồn tại: `RedirectToAction(nameof(Index))` kèm `TempData["Error"]`.

### 6.3. `Create` (`L44–L55`)
- **Chữ ký:** `public async Task<IActionResult> Create(string tieuDe, string noiDung)` (`L45–L55`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Create`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Tạo mới một bài đăng thảo luận cộng đồng.
- **Input & Nguồn cấp Input:**
  - `string tieuDe`, `string noiDung` từ form POST `/Student/Community/Create` trong modal `#createPostModal` của `Areas/Student/Views/Community/Index.cshtml` (`L148–L162`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<PostListItemDto>("api/community/posts", new CreatePostRequest(tieuDe, noiDung))` (tới `CommunityController.CreatePost`).
  2. Nếu `!res.Success`: gán `TempData["Error"] = res.Error` và trả `RedirectToAction(nameof(Index))`.
  3. Nếu thành công: gán `TempData["Success"] = "Đăng bài thảo luận cộng đồng thành công!"` và chuyển thẳng tới trang chi tiết bài viết vừa tạo.
- **Output & Nơi nhận Output:**
  - Thành công: `RedirectToAction(nameof(Details), new { id = res.Value!.MaBaiDang })` kèm `TempData["Success"]`.
  - Lỗi: `RedirectToAction(nameof(Index))` kèm `TempData["Error"]`.

### 6.4. `Edit` (`L57–L64`)
- **Chữ ký:** `public async Task<IActionResult> Edit(int id, string tieuDe, string noiDung)` (`L58–L64`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Edit`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Cập nhật tiêu đề và nội dung bài đăng (dành cho tác giả hoặc Admin theo phân quyền Backend).
- **Input & Nguồn cấp Input:**
  - `int id` (`MaBaiDang`), `string tieuDe`, `string noiDung` từ form POST `/Student/Community/Edit` trong modal `#editPostModal` của `Areas/Student/Views/Community/Details.cshtml` (`L143–L158`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PutAsync<PostDetailDto>($"api/community/posts/{id}", new UpdatePostRequest(tieuDe, noiDung))` (tới `CommunityController.UpdatePost`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã cập nhật bài viết thành công."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Details), new { id })` kèm `TempData`.

### 6.5. `Delete` (`L66–L73`)
- **Chữ ký:** `public async Task<IActionResult> Delete(int id)` (`L67–L73`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Delete`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Xóa mềm (ẩn) bài đăng cộng đồng.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaBaiDang`) từ form POST `/Student/Community/Delete` trong `Areas/Student/Views/Community/Details.cshtml` (`L50–L54`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.DeleteAsync($"api/community/posts/{id}")` (tới `CommunityController.SoftDeletePost`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã xóa ẩn bài viết thành công."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index))` về danh sách bài viết kèm `TempData`.

### 6.6. `AddComment` (`L75–L82`)
- **Chữ ký:** `public async Task<IActionResult> AddComment(int id, string noiDung)` (`L76–L82`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/AddComment`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Gửi bình luận mới vào bài viết.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaBaiDang`), `string noiDung` từ form POST `/Student/Community/AddComment` trong `Areas/Student/Views/Community/Details.cshtml` (`L77–L86`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<CommentDto>($"api/community/posts/{id}/comments", new CreateCommentRequest(noiDung))` (tới `CommunityController.AddComment`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã gửi bình luận của bạn."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Details), new { id })` kèm `TempData`.

### 6.7. `DeleteComment` (`L84–L91`)
- **Chữ ký:** `public async Task<IActionResult> DeleteComment(int commentId, int postId)` (`L85–L91`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/DeleteComment`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Xóa mềm một bình luận trên bài viết.
- **Input & Nguồn cấp Input:**
  - `int commentId` (`MaBinhLuan`), `int postId` (`MaBaiDang` dùng để redirect lại trang chi tiết) từ form POST `/Student/Community/DeleteComment` trên từng bình luận ở `Areas/Student/Views/Community/Details.cshtml` (`L106–L111`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.DeleteAsync($"api/community/comments/{commentId}")` (tới `CommunityController.SoftDeleteComment`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã xóa bình luận."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Details), new { id = postId })` kèm `TempData`.

### 6.8. `Vote` (`L93–L100`)
- **Chữ ký:** `public async Task<IActionResult> Vote(int id, [FromBody] VoteRequest request)` (`L94–L100`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Vote/{id}`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`. (`Program.cs` `L80` nhận diện `/Student/Community/Vote` là request AJAX trả `401`/`403` JSON nếu chưa xác thực).
- **Nhiệm vụ:** Xử lý AJAX bình chọn (`+1` / `-1`, cơ chế 1 phiếu/người) cho bài đăng mà không cần tải lại trang.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaBaiDang` trên URL), `[FromBody] VoteRequest request` (`{ diemVote: 1 | -1 }`), và header `RequestVerificationToken` (lấy từ `#communityAntiforgeryForm`):
    - Gửi bởi `wwwroot/js/modules/tv4-community.js` (`initVoteButtons`, `L32`: `window.DonetApi.post('/Student/Community/Vote/' + postId, { diemVote: value }, { toastOnError: false })`, sử dụng `api-helper.js`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<VoteResultDto>($"api/community/posts/{id}/vote", request)` (tới `CommunityController.ToggleVote`).
  2. Nếu `!res.Success`: trả `StatusCode((int)res.Status, new { error = res.Error })`.
  3. Nếu thành công: trả `Ok(res.Value)` (`VoteResultDto` chứa `diemVote`, `userVote`).
- **Output & Nơi nhận Output:**
  - JSON `200 OK` (`VoteResultDto`) hoặc JSON lỗi (`StatusCode`) cho `tv4-community.js` (`L42–L68`) để cập nhật `[data-vote-score]` (kèm hiệu ứng `pulseScore`), bật/tắt class nút `+1`/`-1`, hoặc gọi `window.showToast(...)` khi lỗi.

### 6.9. `Report` (`L102–L112`)
- **Chữ ký:** `public async Task<IActionResult> Report(string loaiDoiTuong, int maDoiTuong, string lyDo, int? returnPostId)` (`L103–L112`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Report`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Gửi báo cáo vi phạm đối với bài đăng hoặc bình luận tới Tổ kiểm duyệt Admin.
- **Input & Nguồn cấp Input:**
  - `string loaiDoiTuong` (`"BaiDang"` / `"BinhLuan"`), `int maDoiTuong`, `string lyDo`, `int? returnPostId`:
    - Từ form POST `/Student/Community/Report` trong modal `#reportViolationModal` ở `Areas/Student/Views/Community/Index.cshtml` (`L176–L188`, không có `returnPostId`) hoặc `Community/Details.cshtml` (`L173–L186`, có hidden `returnPostId = @Model.MaBaiDang`), được `tv4-community.js` `initReportModal` (`L77–L92`) gán động `loaiDoiTuong` và `maDoiTuong`.
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<ReportDto>("api/community/reports", new CreateReportRequest(loaiDoiTuong, maDoiTuong, lyDo))` (tới `CommunityController.CreateReport`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"] = "Đã gửi báo cáo vi phạm tới Tổ kiểm duyệt DONET."`.
  4. Điều hướng về trang gốc: nếu `returnPostId.HasValue && returnPostId.Value > 0` thì về `Details`, ngược lại về `Index`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Details), new { id = returnPostId.Value })` hoặc `RedirectToAction(nameof(Index))` kèm `TempData`.

---

## 7. `DONET_Academy.Web/Areas/Admin/Controllers/TutoringController.cs`

- **Namespace:** `DONET_Academy.Web.Areas.Admin.Controllers` (`L7`)
- **Các ViewModel Record đi kèm trong file (`L9–L34`):**
  - `AdminTutoringSlotsVm(List<SlotDto> Slots, List<BookingDto> Bookings, List<LookupDto> Subjects, List<LookupDto> Teachers, string ActiveTab, int? TeacherId, int? SubjectId, string? Status, DateTime? FromDate, DateTime? ToDate)` (`L9–L19`)
  - `AdminTutoringSessionsVm(List<SessionDto> Sessions, int? MaDatLich, string? Status, DateTime? FromDate, DateTime? ToDate)` (`L21–L26`)
  - `AdminTutoringReviewsVm(List<ReviewDto> Reviews, List<LookupDto> Teachers, int? MaDatLich, int? TeacherId, int? MinStars, int? MaxStars)` (`L28–L34`)
- **Khai báo lớp:** `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)] public sealed class TutoringController(BackendApiClient api) : Controller` (`L39–L242`)
- **Route nền:** `/Admin/Tutoring/{action}/{id?}`

### 7.1. `Slots` (`L42–L126`)
- **Chữ ký:** `public async Task<IActionResult> Slots(int? teacherId, int? subjectId, string? status, DateTime? fromDate, DateTime? toDate, string tab = "slots")` (`L42–L126`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Admin/Tutoring/Slots` | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Cung cấp trung tâm tra cứu toàn bộ Lịch rảnh của giáo viên (tab `slots`) và Lịch đã đặt 1-1 (tab `bookings`) cho Admin, hỗ trợ lọc theo giáo viên, môn học, trạng thái và khoảng ngày theo giờ Việt Nam (UTC+7).
- **Input & Nguồn cấp Input:**
  - Query params `teacherId`, `subjectId`, `status`, `fromDate`, `toDate`, `tab`:
    - Từ form lọc GET `/Admin/Tutoring/Slots` trong `Areas/Admin/Views/Tutoring/Slots.cshtml` (`L48–L101`) hoặc menu dropdown `"Gia sư 1-1 -> Lịch rảnh & Đặt lịch"` trong `_AdminLayout.cshtml` (`L125`).
- **Logic xử lý chi tiết:**
  1. Chuẩn hóa `activeTab`: `"bookings"` nếu `tab` bằng `"bookings"` (case-insensitive), ngược lại `"slots"` (`L50–L52`).
  2. Validate khoảng ngày: nếu `fromDate.HasValue && toDate.HasValue && fromDate.Value.Date > toDate.Value.Date` thì gán `ViewData["Error"] = "Ngày bắt đầu không được lớn hơn ngày kết thúc."` (`L54–L55`).
  3. Chuẩn hóa `trimmedStatus` và chuyển `fromDate` / `toDate` sang UTC qua `ToVnDayStartUtc(fromDate)` và `ToVnDayEndUtc(toDate)` (`L57–L59`).
  4. Xây dựng query riêng cho 2 endpoint vì enum trạng thái khác nhau (`L61–L77`):
     - `slotParams`: thêm `teacherId`, `subjectId`, `status` (chỉ khi `Enum.TryParse<TrangThaiLichRanh>(trimmedStatus, true, out _)` hợp lệ), `fromUtc`, `toUtc` (format ISO `"O"`).
     - `bookingParams`: thêm `teacherId`, `status` (chỉ khi `Enum.TryParse<TrangThaiDatLich>(trimmedStatus, true, out _)` hợp lệ), `fromUtc`, `toUtc`.
  5. Gọi song song 4 API bằng `Task.WhenAll` (`L79–L83`):
     - `api.GetAsync<List<SlotDto>>("api/tutoring/schedule/admin...")` $\to$ `TutoringScheduleController.GetAdminSchedule`
     - `api.GetAsync<List<BookingDto>>("api/tutoring/bookings/admin...")` $\to$ `TutoringBookingsController.GetAdminBookings`
     - `api.GetAsync<RegistrationOptionsDto>("api/profiles/options", anonymous: true)` $\to$ `ProfilesController.Options` (TV1 - lấy danh sách môn học)
     - `api.GetAsync<List<LookupDto>>("api/profiles/teachers", anonymous: true)` $\to$ `ProfilesController.Teachers` (TV1 - lấy danh sách giáo viên)
  6. Kiểm tra lỗi nếu `ViewData["Error"] == null`: ưu tiên lỗi từ `slotsTask`, sau đó `bookingsTask` (`L85–L89`).
  7. Vì API `api/tutoring/bookings/admin` không nhận `subjectId`, controller lọc bổ sung trên bộ nhớ cho `bookings` khi `subjectId.HasValue`: tìm tên môn từ `subjects` và lọc `b.TenMonHoc` khớp không phân biệt hoa thường (`L97–L106`).
  8. Hợp nhất danh sách giáo viên cho dropdown filter bằng `MergeTeacherLookups` từ `teachersTask`, `slots`, và `bookings` (`L108–L111`).
  9. Đóng gói `AdminTutoringSlotsVm` (`L113–L123`).
- **Output & Nơi nhận Output:**
  - Trả `View(AdminTutoringSlotsVm)` render `Areas/Admin/Views/Tutoring/Slots.cshtml` (`ViewData["Error"]` hiển thị ở `_AdminLayout.cshtml` / `_ErrorBanner.cshtml`).

### 7.2. `Sessions` (`L128–L162`)
- **Chữ ký:** `public async Task<IActionResult> Sessions(int? maDatLich, string? status, DateTime? fromDate, DateTime? toDate)` (`L128–L162`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Admin/Tutoring/Sessions` | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Tra cứu và giám sát toàn bộ Phiên học 1-1 (bao gồm giờ vào lớp của HS/GV, bắt đầu/kết thúc thực tế, cả các ca đã hủy hoặc vắng mặt).
- **Input & Nguồn cấp Input:**
  - Query params `maDatLich`, `status`, `fromDate`, `toDate`:
    - Từ form lọc GET `/Admin/Tutoring/Sessions` trong `Areas/Admin/Views/Tutoring/Sessions.cshtml` (`L22–L49`), menu `_AdminLayout.cshtml` (`L130`), link `"Xem phiên #..."` ở `Slots.cshtml` (`L269`), hoặc link mã buổi đặt ở `Reviews.cshtml` (`L108`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `fromDate.Value.Date > toDate.Value.Date`: nếu sai gán `ViewData["Error"] = "Ngày bắt đầu không được lớn hơn ngày kết thúc."` (`L134–L135`).
  2. Chuyển đổi `fromUtc = ToVnDayStartUtc(fromDate)`, `toUtc = ToVnDayEndUtc(toDate)` (`L138–L139`).
  3. Tạo query string cho `api/tutoring/sessions/admin` (`L141–L148`): gắn `maDatLich`, `status` (chỉ khi `Enum.TryParse<TrangThaiPhienHoc>(trimmedStatus, true, out _)` hợp lệ), `fromUtc`, `toUtc`.
  4. Gọi `api.GetAsync<List<SessionDto>>(url)` (tới `TutoringSessionsController.GetAdminSessions`).
  5. Nếu `ViewData["Error"] == null && !res.Success`: gán `ViewData["Error"] = res.Error`.
  6. Đóng gói `AdminTutoringSessionsVm` (`L154–L159`).
- **Output & Nơi nhận Output:**
  - Trả `View(AdminTutoringSessionsVm)` render `Areas/Admin/Views/Tutoring/Sessions.cshtml`.

### 7.3. `Reviews` (`L164–L202`)
- **Chữ ký:** `public async Task<IActionResult> Reviews(int? maDatLich, int? teacherId, int? minStars, int? maxStars)` (`L164–L202`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Admin/Tutoring/Reviews` | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Tra cứu toàn bộ đánh giá chất lượng buổi học 1-1 theo mã đặt lịch, giáo viên và khoảng điểm sao.
- **Input & Nguồn cấp Input:**
  - Query params `maDatLich`, `teacherId`, `minStars`, `maxStars`:
    - Từ form lọc GET `/Admin/Tutoring/Reviews` trong `Areas/Admin/Views/Tutoring/Reviews.cshtml` (`L22–L61`) hoặc menu `_AdminLayout.cshtml` (`L135`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `minStars.HasValue && maxStars.HasValue && minStars.Value > maxStars.Value`: nếu sai gán `ViewData["Error"] = "Số sao tối thiểu không được lớn hơn số sao tối đa."` (`L170–L171`).
  2. Tạo query string cho `api/tutoring/reviews/admin` (`L173–L179`): gắn `maDatLich`, `teacherId`, `minStars` (nếu thuộc `1..5`), `maxStars` (nếu thuộc `1..5`).
  3. Gọi song song `api.GetAsync<List<ReviewDto>>(reviewsUrl)` (`TutoringReviewsController.GetAdminReviews`) và `api.GetAsync<List<LookupDto>>("api/profiles/teachers", anonymous: true)` (`ProfilesController.Teachers`) qua `Task.WhenAll` (`L181–L183`).
  4. Nếu `ViewData["Error"] == null && !reviewsTask.Result.Success`: gán `ViewData["Error"] = reviewsTask.Result.Error`.
  5. Gọi `MergeTeacherLookups` bổ sung thêm giáo viên xuất hiện trong `reviews` (`r.MaHoSoGiaoVien > 0`) vào danh sách dropdown (`L189–L191`).
  6. Đóng gói `AdminTutoringReviewsVm` (`L193–L199`).
- **Output & Nơi nhận Output:**
  - Trả `View(AdminTutoringReviewsVm)` render `Areas/Admin/Views/Tutoring/Reviews.cshtml`.

### 7.4. `ToVnDayStartUtc` (`L204–L207`)
- **Chữ ký:** `private static DateTime? ToVnDayStartUtc(DateTime? vnDate)` (`L204–L207`)
- **Nhiệm vụ:** Quy đổi một ngày địa phương Việt Nam (`00:00:00.0000000` UTC+7) sang mốc UTC tương ứng (tức `17:00:00` ngày hôm trước theo UTC).
- **Input & Nguồn cấp Input:**
  - `DateTime? vnDate`: Truyền từ `Slots` (`L58`) và `Sessions` (`L138`) từ input `<input type="date" name="fromDate">`.
- **Logic xử lý chi tiết:**
  - Nếu `vnDate.HasValue`: `DateTime.SpecifyKind(vnDate.Value.Date, DateTimeKind.Utc).AddHours(-7)`, ngược lại `null`.
- **Output & Nơi nhận Output:**
  - `DateTime?` (UTC) gắn vào tham số query `fromUtc` gửi Backend API.

### 7.5. `ToVnDayEndUtc` (`L209–L212`)
- **Chữ ký:** `private static DateTime? ToVnDayEndUtc(DateTime? vnDate)` (`L209–L212`)
- **Nhiệm vụ:** Quy đổi cuối ngày địa phương Việt Nam (`23:59:59.9999999` UTC+7) sang mốc UTC tương ứng.
- **Input & Nguồn cấp Input:**
  - `DateTime? vnDate`: Truyền từ `Slots` (`L59`) và `Sessions` (`L139`) từ input `<input type="date" name="toDate">`.
- **Logic xử lý chi tiết:**
  - Nếu `vnDate.HasValue`: `DateTime.SpecifyKind(vnDate.Value.Date.AddDays(1).AddTicks(-1), DateTimeKind.Utc).AddHours(-7)`, ngược lại `null`.
- **Output & Nơi nhận Output:**
  - `DateTime?` (UTC) gắn vào tham số query `toUtc` gửi Backend API.

### 7.6. `MergeTeacherLookups` (`L214–L241`)
- **Chữ ký:** `private static List<LookupDto> MergeTeacherLookups(List<LookupDto>? baseTeachers, params IEnumerable<(int Id, string Name)>[] extraSources)` (`L214–L241`)
- **Nhiệm vụ:** Hợp nhất danh sách giáo viên từ API `api/profiles/teachers` với các giáo viên xuất hiện trong dữ liệu lịch rảnh / đặt lịch / đánh giá (tránh sót giáo viên chưa hoặc vừa đổi trạng thái) và sắp xếp theo tên.
- **Input & Nguồn cấp Input:**
  - `baseTeachers` và mảng `extraSources`: Truyền từ `Slots` (`L108–L111`) và `Reviews` (`L189–L191`).
- **Logic xử lý chi tiết:**
  1. Tạo `Dictionary<int, string> map`.
  2. Nạp trước toàn bộ phần tử hợp lệ (`t.Id > 0 && !string.IsNullOrWhiteSpace(t.Name)`) từ `baseTeachers` (`L219–L226`).
  3. Duyệt từng `extraSources`: nếu `id > 0 && !string.IsNullOrWhiteSpace(name) && !map.ContainsKey(id)` thì bổ sung vào `map` (`L228–L235`).
  4. Sắp xếp theo `Value` (`StringComparer.CurrentCultureIgnoreCase`), map thành `List<LookupDto>` (`L237–L240`).
- **Output & Nơi nhận Output:**
  - `List<LookupDto>` gán vào `AdminTutoringSlotsVm.Teachers` và `AdminTutoringReviewsVm.Teachers` để render thẻ `<select>` lọc giáo viên.

---

## 8. `DONET_Academy.Web/Areas/Admin/Controllers/ModerationController.cs`

- **Namespace:** `DONET_Academy.Web.Areas.Admin.Controllers` (`L7`)
- **ViewModel Record đi kèm trong file (`L9–L16`):**
  - `AdminModerationVm(List<CancellationDto> Cancellations, CancelPolicyDto ActivePolicy, List<CancelPolicyDto> PolicyHistory, List<ReportDto> Reports, string ActiveTab, string? CancelStatus, string? ReportStatus)`
- **Khai báo lớp:** `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)] public sealed class ModerationController(BackendApiClient api) : Controller` (`L21–L136`)
- **Route nền:** `/Admin/Moderation/{action=Index}/{id?}`

### 8.1. `Index` (`L24–L59`)
- **Chữ ký:** `public async Task<IActionResult> Index(string? cancelStatus, string? reportStatus, string tab = "cancellations")` (`L24–L59`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Admin/Moderation` hoặc `/Admin/Moderation/Index` | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Tải tập trung dữ liệu cho Trung tâm Kiểm duyệt Admin gồm 2 tab: (1) Yêu cầu hủy buổi học & Chính sách hủy + Lịch sử phiên bản chính sách hủy, và (2) Báo cáo vi phạm cộng đồng.
- **Input & Nguồn cấp Input:**
  - Query params `cancelStatus`, `reportStatus`, `tab` (`"cancellations"` hoặc `"reports"`):
    - Từ menu `_AdminLayout.cshtml` (`L141`), các nút lọc trạng thái ở `Areas/Admin/Views/Moderation/Index.cshtml` (`L9–L23, L96–L99, L315–L318`), hoặc redirect bảo toàn filter sau `ReviewCancellation`, `UpdatePolicy`, `ResolveReport`.
- **Logic xử lý chi tiết:**
  1. Tạo query string `cQuery` (`?status=...` nếu có `cancelStatus`) và `rQuery` (`?status=...` nếu có `reportStatus`) (`L26–L27`).
  2. Gọi song song 4 API bằng `Task.WhenAll` (`L29–L33`):
     - `api.GetAsync<List<CancellationDto>>($"api/tutoring/cancellations/admin{cQuery}")` $\to$ `TutoringCancellationsController.GetAllForAdmin`
     - `api.GetAsync<CancelPolicyDto>("api/tutoring/cancellations/policy")` $\to$ `TutoringCancellationsController.GetActivePolicy`
     - `api.GetAsync<List<CancelPolicyDto>>("api/tutoring/cancellations/admin/policies")` $\to$ `TutoringCancellationsController.GetPolicyHistory`
     - `api.GetAsync<List<ReportDto>>($"api/moderation/reports{rQuery}")` $\to$ `ModerationController.GetReports`
  3. Kiểm tra lỗi theo thứ tự: `cancelsTask` $\to$ `reportsTask` $\to$ `policyHistoryTask` và gán vào `ViewData["Error"]` (`L35–L37`).
  4. Nếu `policyTask` lỗi hoặc null: dùng chính sách mặc định fallback `new CancelPolicyDto(0, "Chính sách hủy buổi học mặc định", 48, 1.0, null, DateTime.UtcNow, true)` (`L39–L41`).
  5. Nạp `policyHistory` vào cả `ViewBag.PolicyHistory` (`L47`) và `AdminModerationVm.PolicyHistory` (`L52`).
  6. Xác định `ActiveTab`: `"reports"` nếu `tab` bằng `"reports"` (case-insensitive), ngược lại `"cancellations"` (`L54`), đóng gói `AdminModerationVm`.
- **Output & Nơi nhận Output:**
  - Trả `View(AdminModerationVm)` render `Areas/Admin/Views/Moderation/Index.cshtml` (`ViewData["Error"]` hiển thị tại `_AdminLayout.cshtml` / `_ErrorBanner.cshtml`).

### 8.2. `ReviewCancellation` (`L61–L73`)
- **Chữ ký:** `public async Task<IActionResult> ReviewCancellation(int id, bool approve, string? ghiChu, string? cancelStatus, string? reportStatus)` (`L62–L73`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Admin/Moderation/ReviewCancellation`) | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Admin phê duyệt hoặc từ chối một yêu cầu hủy buổi học 1-1 (khi duyệt sẽ kích hoạt xử lý hoàn tiền / đối soát dòng tiền ở Backend).
- **Input & Nguồn cấp Input:**
  - `id` (`MaYeuCauHuy`), `approve` (`true`/`false`), `ghiChu`, `cancelStatus`, `reportStatus` (giữ trạng thái lọc) từ 2 form POST `/Admin/Moderation/ReviewCancellation` (nút "Duyệt & Hoàn..." và nút "Từ chối" kèm `ghiChu="Chưa đủ căn cứ chấp thuận hủy."`) trong `Areas/Admin/Views/Moderation/Index.cshtml` (`L164–L182`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PutAsync<CancellationDto>($"api/tutoring/cancellations/admin/{id}/review", new ReviewCancellationRequest(approve, ghiChu))` (tới `TutoringCancellationsController.ReviewCancellation`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công: `TempData["Success"]` theo `approve`: `"Đã phê duyệt yêu cầu hủy và xử lý dòng tiền thành công."` hoặc `"Đã từ chối yêu cầu hủy buổi học."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index), new { tab = "cancellations", cancelStatus, reportStatus })` (giữ nguyên tab `cancellations` và các bộ lọc, hiển thị `TempData` ở `_AdminLayout.cshtml`).

### 8.3. `UpdatePolicy` (`L75–L117`)
- **Chữ ký:** `public async Task<IActionResult> UpdatePolicy(string tenChinhSach, int soGioTruocBuoiHoc, string tiLeHoanTien, string? moTa, bool isPercent = false, string? cancelStatus = null, string? reportStatus = null)` (`L76–L117`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Admin/Moderation/UpdatePolicy`) | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Validate dữ liệu đầu vào (số giờ báo trước `1..720`, tỷ lệ hoàn tiền dạng phần trăm hoặc thập phân `0..1`) và ban hành phiên bản Chính sách hủy buổi học mới (không ghi đè lịch đã đặt trước đó).
- **Input & Nguồn cấp Input:**
  - `tenChinhSach`, `soGioTruocBuoiHoc`, `tiLeHoanTien`, `moTa`, `isPercent` (View truyền `value="true"` kèm các nút preset `100%`, `70%`, `50%`, `0%`), `cancelStatus`, `reportStatus`:
    - Từ form POST `/Admin/Moderation/UpdatePolicy` ở `Areas/Admin/Views/Moderation/Index.cshtml` (`L205–L246`, có script chọn nhanh `[data-rate-preset]` ở `L417–L426`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `soGioTruocBuoiHoc is < 1 or > 720`: nếu vi phạm, gán `TempData["Error"] = "Số giờ báo trước tối thiểu phải nằm trong khoảng từ 1 đến 720 giờ."` và redirect sớm về `Index` (`L85–L89`).
  2. Chuẩn hóa chuỗi `tiLeHoanTien`: `.Trim()`, bỏ dấu `"%"`, đổi `','` thành `'.'`, parse với `NumberStyles.Float`, `CultureInfo.InvariantCulture`; chặn `NaN` và `Infinity`. Nếu lỗi parse, gán `TempData["Error"] = "Tỷ lệ hoàn tiền không hợp lệ."` và redirect sớm (`L91–L98`).
  3. Quy đổi sang hệ số `rate` (`0.0..1.0`):
     - Nếu `isPercent == true`: `Math.Round(parsedRate / 100.0, 4)`.
     - Nếu `isPercent == false`: nếu `parsedRate > 1.0` cũng tự chia 100 (`Math.Round(parsedRate / 100.0, 4)`), ngược lại giữ nguyên `parsedRate` (`L100–L102`).
  4. Kiểm tra `rate < 0.0 || rate > 1.0`: nếu ngoài `[0, 1]`, gán `TempData["Error"] = "Tỷ lệ hoàn tiền phải nằm trong khoảng từ 0% đến 100%."` và redirect sớm (`L104–L108`).
  5. Gọi `api.PutAsync<CancelPolicyDto>("api/tutoring/cancellations/admin/policy", new UpdateCancelPolicyRequest(tenChinhSach, soGioTruocBuoiHoc, rate, moTa))` (tới `TutoringCancellationsController.UpdatePolicy`).
  6. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  7. Nếu thành công: `TempData["Success"] = "Đã cập nhật phiên bản Chính sách hủy buổi học mới."`.
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index), new { tab = "cancellations", cancelStatus, reportStatus })` kèm `TempData` hiển thị ở `_AdminLayout.cshtml`.

### 8.4. `ResolveReport` (`L119–L135`)
- **Chữ ký:** `public async Task<IActionResult> ResolveReport(int id, bool hideContent, string? ghiChuXuLy, string? loaiDoiTuong = null, string? cancelStatus = null, string? reportStatus = null)` (`L120–L135`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Admin/Moderation/ResolveReport`) | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Xử lý báo cáo vi phạm cộng đồng/người dùng (ẩn nội dung / khóa tài khoản vi phạm hoặc bỏ qua báo cáo).
- **Input & Nguồn cấp Input:**
  - `id` (`MaBaoCao`), `hideContent` (`true` để ẩn nội dung/khóa tài khoản, `false` để bỏ qua), `ghiChuXuLy`, `loaiDoiTuong` (`"BaiDang"`, `"BinhLuan"`, hoặc `"NguoiDung"`), `cancelStatus`, `reportStatus`:
    - Từ 2 form POST `/Admin/Moderation/ResolveReport` trên mỗi dòng bảng Báo cáo ở `Areas/Admin/Views/Moderation/Index.cshtml` (`L365–L395`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PutAsync<ReportDto>($"api/moderation/reports/{id}/resolve", new ResolveReportRequest(hideContent, ghiChuXuLy))` (tới `ModerationController.ResolveReport`).
  2. Nếu `!res.Success`: `TempData["Error"] = res.Error`.
  3. Nếu thành công và `hideContent && string.Equals(loaiDoiTuong, "NguoiDung", StringComparison.OrdinalIgnoreCase)`: gán `TempData["Success"] = "Đã khóa tài khoản vi phạm và hoàn tiền các lịch học liên quan (nếu có)."` (`L130–L131`).
  4. Ngược lại nếu thành công: `TempData["Success"]` là `"Đã ẩn nội dung vi phạm và hoàn tất báo cáo."` (khi `hideContent == true`) hoặc `"Đã bỏ qua báo cáo vi phạm."` (khi `hideContent == false`).
- **Output & Nơi nhận Output:**
  - `RedirectToAction(nameof(Index), new { tab = "reports", cancelStatus, reportStatus })` (giữ nguyên tab `reports` và bộ lọc, hiển thị `TempData` ở `_AdminLayout.cshtml`).


---

# PHẦN 5: PHÂN TÍCH CHI TIẾT 14 RAZOR VIEWS (`.cshtml`) THUỘC PHẠM VI TV4

Tài liệu này mô tả chi tiết 100% cấu trúc, khối Razor (`@{ ... }`), điều kiện render, form, nút bấm, modal, tab, thuộc tính `data-*`, partial view, helper (`DisplayFormatHelper`), và `<script>` inline / module JS liên kết của 14 Razor Views thuộc phạm vi TV4 trong `DONET_Academy.Web`.

---

## Tổng quan liên kết tầng View ↔ Web Controller ↔ JS Module

- **Helper dùng chung:** `DONET_Academy.Web.Services.DisplayFormatHelper` (`ToVnTime`, `BuoiTrongNgay`, `FormatVnTimePeriod`, `FormatVnTimePeriodSeconds`, `FormatVnDateTime`, `FormatVnTimeSecondsDate`, `FormatVnDate`, `FormatSessionRange`, `StatusText`, `TargetTypeText`).
- **Partial Views dùng chung:**
  - `Views/Shared/_ErrorBanner.cshtml`: Đọc `ViewData["_LayoutErrorRendered"]`, `ViewData["ErrorMessage"]`, `ViewData["Error"]`; hiển thị alert lỗi kèm nút `Thử lại` (`onclick="window.location.reload()"`).
  - `Views/Shared/_EmptyState.cshtml`: Đọc `ViewData["EmptyTitle"]`, `ViewData["EmptyDescription"]`, `ViewData["EmptyActionText"]`, `ViewData["EmptyActionUrl"]` để render trạng thái rỗng.
- **JS Modules:**
  - `wwwroot/js/modules/tv4-tutoring.js`: Khởi tạo các guard/handler (`initDoubleSubmitGuards`, `initCancelModal`, `initReviewModal`, `initEditSlotModal`, `initCompleteSessionModal`, `initTeacherCancelModal`, `initActiveClassroomLeaveGuard`, `initClassroomRealtimeSync`, `initScheduleSlotTimeSync`).
  - `wwwroot/js/modules/tv4-community.js`: Khởi tạo `initVoteButtons` (gọi `window.DonetApi.post` từ `wwwroot/js/modules/api-helper.js`), `initReportModal`, `initSubmitOnce`.
  - `wwwroot/js/site.js`: Tự động chuyển mọi Bootstrap 5 Modal lên trực tiếp dưới `<body>` khi có sự kiện `show.bs.modal`, dọn backdrop khi `hidden.bs.modal`, và cung cấp `window.showToast`.

---

## 1. `DONET_Academy.Web\Views\Classroom\Room.cshtml` (14 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto` (kết hợp `@using DONET_Academy.Core.Contracts`).
  - **Controller/Action liên quan:** `ClassroomController.Room(int id)` (`[HttpGet("/Classroom/Room/{id:int}")]`). Lưu ý trong thực tế `ClassroomController.Room` đã gọi `return View("AdminRoom", session)` / `View("TeacherRoom", session)` / `View("StudentRoom", session)` trực tiếp, nên `Room.cshtml` đóng vai trò view điều phối dự phòng (fallback router view) theo vai trò `User`.

### 1.1. Khối điều phối Partial View theo vai trò (`Room.cshtml`, dòng 3–14)
- **Nhiệm vụ:** Chọn và render partial view phòng học phù hợp với vai trò người dùng hiện tại (`Admin`, `Teacher`, hoặc `Student`).
- **Input & Nguồn cấp Input:**
  - `Model` (`SessionDto`) từ Controller.
  - `User.IsInRole(Tv1Roles.Admin)`, `User.IsInRole(Tv1Roles.Teacher)`, `User.IsInRole(Tv1Roles.Student)` từ `ClaimsPrincipal` của ASP.NET Core Identity.
- **Cách xử lý:**
  - Nếu `User.IsInRole(Tv1Roles.Admin) && !User.IsInRole(Tv1Roles.Teacher) && !User.IsInRole(Tv1Roles.Student)`: gọi `@await Html.PartialAsync("AdminRoom", Model)`.
  - Ngược lại, nếu `User.IsInRole(Tv1Roles.Teacher)`: gọi `@await Html.PartialAsync("TeacherRoom", Model)`.
  - Các trường hợp còn lại (mặc định Học sinh): gọi `@await Html.PartialAsync("StudentRoom", Model)`.
- **Output & Nơi nhận Output:** HTML của `AdminRoom.cshtml`, `TeacherRoom.cshtml`, hoặc `StudentRoom.cshtml` được render ra response trả về trình duyệt.

---

## 2. `DONET_Academy.Web\Views\Classroom\StudentRoom.cshtml` (392 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto`.
  - **Controller/Action truyền xuống:** `ClassroomController.Room(int id)` trả về `View("StudentRoom", session)` (khi `isStudent == true`). Có thể kèm `ViewData["Error"]` và `ViewData["JoinFailed"] = true` nếu bước gọi API `POST api/tutoring/sessions/{id}/join` thất bại (dòng 54–55 của `ClassroomController.cs`), hoặc `TempData["Error"]` / `TempData["Success"]` sau khi redirect từ `Leave` / `Rejoin`.

### 2.1. Khối Razor tính toán trạng thái phòng & URL Jitsi (`StudentRoom.cshtml`, dòng 2–30)
- **Nhiệm vụ:** Tính toán các cờ trạng thái hiển thị (chưa tới giờ mở lớp, đang hoạt động trong phòng, tạm rời phòng, đã hoàn thành, lỗi vào phòng), URL nhúng Jitsi Meet và nhãn/badge trạng thái.
- **Input & Nguồn cấp Input:**
  - `Model` (`SessionDto`: `MaPhong`, `MaPhienHoc`, `ThoiGianBatDau`, `DaHoanThanhNghiemThu`, `HocSinhDaRoiPhong`, `TrangThai`, `ThoiGianRoiPhongHocSinh`).
  - `ViewData["JoinFailed"]` từ `ClassroomController.Room`.
  - `User.Identity?.Name` từ phiên đăng nhập.
- **Cách xử lý:**
  - `openJoinUtc = DateTime.SpecifyKind(Model.ThoiGianBatDau, DateTimeKind.Utc).AddMinutes(-15)`: mở phòng điểm danh trước 15 phút.
  - `isBeforeOpenWindow = DateTime.UtcNow < openJoinUtc`.
  - `joinFailed = ViewData["JoinFailed"] as bool? == true`.
  - `isActiveInRoom = !joinFailed && !Model.DaHoanThanhNghiemThu && !Model.HocSinhDaRoiPhong && !isBeforeOpenWindow`.
  - Tạo `displayName = Uri.EscapeDataString(User.Identity?.Name ?? "Học sinh DONET")`, chuẩn hóa `safeRoomSlug` (chỉ giữ `[a-zA-Z0-9\-]`), dựng `jitsiBaseUrl = https://meet.jit.si/DONET-Academy-{safeRoomSlug}` và `jitsiEmbedUrl` tắt prejoinPage, tắt mic ban đầu (`startWithAudioMuted=true`), tắt deep linking và gắn `userInfo.displayName`.
  - Xác định `statusLabel` và `statusBadge` theo thứ tự ưu tiên: `DaHoanThanhNghiemThu` → `HocSinhDaRoiPhong` (`"Tạm rời phòng (chờ vào lại)"`) → `DisplayFormatHelper.StatusText(Model.TrangThai)`.
  - Tính `leaveDeadlineUtc`: cộng thêm 15 phút vào `Model.ThoiGianRoiPhongHocSinh` (UTC) nếu có giá trị.
- **Output & Nơi nhận Output:** Các biến Razor cục bộ dùng để render thuộc tính `data-*` ở container gốc, header, và 5 nhánh giao diện bên dưới.

### 2.2. Container gốc & Header phòng học (`StudentRoom.cshtml`, dòng 32–66)
- **Nhiệm vụ:** Khai báo cấu hình đồng bộ realtime/beacon qua `data-*`, render `_ErrorBanner`, tiêu đề phòng học, nút quay lại (khi không active trong phòng) và nút mở tab Jitsi toàn màn hình (khi active).
- **Input & Nguồn cấp Input:** Các biến Razor ở mục 2.1, `Model.MaPhienHoc`, `Model.TenMonHoc`, `Model.MaPhong`.
- **Cách xử lý:**
  - Gắn `data-classroom-room="true"`, `data-room-role="student"`, `data-session-id="@Model.MaPhienHoc"`, `data-status-url="/Classroom/Status/@Model.MaPhienHoc"`, `data-keepalive-url="/Classroom/KeepAlive/@Model.MaPhienHoc"`, `data-self-left`, `data-is-completed`, `data-before-open`, `data-open-join-utc`.
  - Chỉ gắn `data-classroom-active="true"` và `data-leave-beacon-url="/Classroom/LeaveBeacon/@Model.MaPhienHoc"` khi `isActiveInRoom == true`.
  - **Ẩn/hiện điều kiện:** Link `&larr; Quay lại lịch học 1-1` (`/Student/Tutors?tab=bookings`) chỉ hiển thị khi `!isActiveInRoom` (tránh học sinh bấm thoát trực tiếp khi đang trong ca; nếu active thì mọi click `<a>` nội bộ bị `initActiveClassroomLeaveGuard` chặn lại để bắn beacon rời phòng trước). Nút `Mở tab Jitsi toàn màn hình` (`target="_blank"`) chỉ hiển thị khi `isActiveInRoom == true`.
- **Output & Nơi nhận Output:**
  - `tv4-tutoring.js` (`initClassroomRealtimeSync`) đọc `data-classroom-room`, `data-status-url` để polling `/Classroom/Status/{id}` mỗi 4 giây (cập nhật `#sessionHeaderStatusBadge`, `#teacherAttendanceBadge`, `#studentAttendanceBadge`, `#partnerLiveStatusBanner`, hoặc reload trang khi `daHoanThanhNghiemThu` / `hocSinhDaRoiPhong` đổi).
  - `tv4-tutoring.js` (`initActiveClassroomLeaveGuard`) đọc `data-classroom-active="true"`, `data-keepalive-url`, `data-leave-beacon-url` để gửi `POST /Classroom/KeepAlive/{id}` mỗi 45 giây và `POST /Classroom/LeaveBeacon/{id}?mode=...` khi rời trang/click link/đóng tab.

### 2.3. Nhánh 1: Buổi học đã hoàn thành (`Model.DaHoanThanhNghiemThu == true`, dòng 68–121)
- **Nhiệm vụ:** Hiển thị thông báo hoàn thành buổi học, nút điều hướng đánh giá giáo viên, ghi chú của giáo viên, tóm tắt buổi học và thời điểm điểm danh cuối cùng.
- **Input & Nguồn cấp Input:** `Model.TenMonHoc`, `Model.TenGiaoVien`, `Model.GhiChuBuoiHoc`, `Model.MaDatLich`, `Model.ThoiGianBatDau`, `Model.ThoiGianKetThuc`, `Model.GiaTien`, `Model.GioVaoGiaoVien`, `Model.GioVaoHocSinh`.
- **Cách xử lý:**
  - Render thẻ chúc mừng với nút `Đánh giá giáo viên ngay` trỏ tới `/Student/Tutors?tab=bookings`.
  - Hiển thị `Model.GhiChuBuoiHoc` (với `white-space: pre-wrap`) hoặc trạng thái rỗng `"Giáo viên chưa để lại ghi chú cho buổi học này."`.
  - Cột phải dùng `DisplayFormatHelper.FormatSessionRange` và `DisplayFormatHelper.FormatVnTimePeriodSeconds` hiển thị giờ học và giờ vào của GV/HS.
- **Output & Nơi nhận Output:** Điều hướng về `TutorsController.Index(tab: "bookings")` để học sinh mở modal đánh giá.

### 2.4. Nhánh 2: Học sinh đang tạm rời phòng (`Model.HocSinhDaRoiPhong == true`, dòng 122–172)
- **Nhiệm vụ:** Cảnh báo quy tắc tối đa 15 phút rời phòng, hiển thị đồng hồ đếm ngược `#studentLeaveCountdown` và cung cấp form vào lại phòng.
- **Input & Nguồn cấp Input:** `leaveDeadlineUtc`, `Model.ThoiGianRoiPhongHocSinh`, `Model.MaPhienHoc`, `Model.MaDatLich`, `Model.TenMonHoc`, `Model.TenGiaoVien`, `Model.GiaTien`.
- **Cách xử lý:**
  - Gắn `data-deadline-utc="@(leaveDeadlineUtc?.ToString("O") ?? "")"` lên `#studentLeaveCountdown` (mặc định text `"15:00"`).
  - Form `#studentRejoinForm` (`method="post"`, `action="/Classroom/Rejoin"`, `data-donet-submit-once="true"`, `data-bypass-leave-guard="true"`) chứa `@Html.AntiForgeryToken()` và `<input type="hidden" name="id" value="@Model.MaPhienHoc" />`.
- **Output & Nơi nhận Output:** Submit form gọi `ClassroomController.Rejoin(int id)` (`POST /Classroom/Rejoin`), đồng thời chịu kiểm soát chống double-submit trong `tv4-tutoring.js` (`initDoubleSubmitGuards`).

### 2.5. Nhánh 3: Chưa đến giờ mở lớp (`isBeforeOpenWindow == true`, dòng 173–201)
- **Nhiệm vụ:** Thông báo phòng học sẽ mở điểm danh 15 phút trước giờ bắt đầu và hiển thị thông tin buổi học.
- **Input & Nguồn cấp Input:** `openJoinUtc`, `DisplayFormatHelper.FormatVnDateTime(openJoinUtc)`, `Model`.
- **Cách xử lý:** Render card thông báo và nút quay lại `/Student/Tutors?tab=bookings`. Ngoài ra `initClassroomRealtimeSync` trong `tv4-tutoring.js` sẽ đọc `data-before-open="true"` và `data-open-join-utc` để tự động refresh trang (`window.location.replace('/Classroom/Room/' + sessionId)`) khi chạm mốc mở phòng (tối đa 2 lần thử trong `sessionStorage`).
- **Output & Nơi nhận Output:** Tự reload vào `ClassroomController.Room(id)` khi tới giờ mở phòng hoặc user bấm quay lại `/Student/Tutors?tab=bookings`.

### 2.6. Nhánh 4: Vào phòng thất bại (`joinFailed == true`, dòng 202–230)
- **Nhiệm vụ:** Hiển thị thông báo lỗi khi gọi API `/join` không thành công (quá hạn, đã hủy, đang có yêu cầu hủy chờ duyệt...).
- **Input & Nguồn cấp Input:** `ViewData["Error"]` (từ `ClassroomController.Room`), `Model`.
- **Cách xử lý:** Render card cảnh báo đỏ hiển thị `ViewData["Error"]` (hoặc thông báo fallback) và nút quay lại `/Student/Tutors?tab=bookings`.
- **Output & Nơi nhận Output:** Điều hướng về `TutorsController.Index(tab: "bookings")`.

### 2.7. Nhánh 5: Đang học trực tuyến trong phòng (`else` / `isActiveInRoom == true`, dòng 231–349)
- **Nhiệm vụ:** Nhúng phòng họp video Jitsi Meet, hiển thị thông tin buổi học, trạng thái điểm danh realtime của GV & HS, banner cảnh báo đối tác rời phòng/mất kết nối, ghi chú giáo viên và form tạm rời phòng.
- **Input & Nguồn cấp Input:** `jitsiEmbedUrl`, `Model.MaPhong`, `Model.ThoiGianBatDau`, `Model.ThoiGianKetThuc`, `Model.GioVaoGiaoVien`, `Model.GioVaoHocSinh`, `Model.GiaoVienDaRoiPhong`, `Model.GiaoVienTamMatKetNoi`, `Model.HocSinhDaRoiPhong`, `Model.HocSinhTamMatKetNoi`, `Model.ThoiGianRoiPhongGiaoVien`, `Model.GhiChuBuoiHoc`.
- **Cách xử lý:**
  - Render `<iframe id="donetJitsiFrame" src="@jitsiEmbedUrl" allow="camera; microphone; fullscreen; display-capture; autoplay; clipboard-write" allowfullscreen>` chiều cao `640px`.
  - Render `#teacherAttendanceBadge` và `#studentAttendanceBadge` theo 4 mức: `DaRoiPhong` → `TamMatKetNoi` → `GioVao*.HasValue` → `"Chưa điểm danh"`.
  - Render `#partnerLiveStatusBanner` (ẩn bằng `d-none` nếu giáo viên bình thường), mang `data-partner-left` và `data-partner-leave-utc` để `tv4-tutoring.js` (`initPartnerBannerFromSsr` & `renderPartnerBanner`) đếm ngược 30 phút nếu giáo viên tạm rời phòng.
  - Nếu `Model.GhiChuBuoiHoc` khác rỗng, hiển thị card `Ghi Chú Của Giáo Viên`.
  - Render form `#studentLeaveForm` (`method="post"`, `action="/Classroom/Leave"`, `data-donet-submit-once="true"`, `data-bypass-leave-guard="true"`) với hidden `id=@Model.MaPhienHoc`.
- **Output & Nơi nhận Output:** Submit `#studentLeaveForm` gọi `ClassroomController.Leave(int id)` (`POST /Classroom/Leave`). Flag `data-bypass-leave-guard="true"` báo cho `initActiveClassroomLeaveGuard` trong `tv4-tutoring.js` đặt `window.__donetBypassLeaveGuard = true` để không bắn thêm `LeaveBeacon` trùng lặp.

### 2.8. Section Scripts & Đồng hồ đếm ngược 15 phút (`StudentRoom.cshtml`, dòng 352–392)
- **Nhiệm vụ:** Nạp `~/js/modules/tv4-tutoring.js` và (khi `Model.HocSinhDaRoiPhong == true`) chạy IIFE đếm ngược thời gian còn lại để học sinh vào lại phòng.
- **Input & Nguồn cấp Input:** Phần tử DOM `#studentLeaveCountdown` và attribute `data-deadline-utc`.
- **Cách xử lý:**
  - Parse `deadlineIso` bằng `Date.parse`. Nếu hợp lệ, hàm `tick()` chạy mỗi `1000ms` tính `diffSec = Math.max(0, Math.floor((deadlineMs - Date.now()) / 1000))`, format `MM:SS`.
  - Khi `diffSec <= 0`: đổi text thành `'00:00 (Hết hạn 15 phút)'`, `clearInterval`, và sau `1500ms` phát sự kiện `window.dispatchEvent(new CustomEvent('donet:room-force-sync'))`.
- **Output & Nơi nhận Output:** Sự kiện `donet:room-force-sync` được `initClassroomRealtimeSync` trong `tv4-tutoring.js` lắng nghe để gọi ngay `syncStatus()` (`GET /Classroom/Status/{id}`) và tự reload trang khi backend đã tự đóng ca.

---

## 3. `DONET_Academy.Web\Views\Classroom\TeacherRoom.cshtml` (462 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto`.
  - **Controller/Action truyền xuống:** `ClassroomController.Room(int id)` trả về `View("TeacherRoom", session)` (khi `isTeacher == true`). Có thể kèm `ViewData["Error"]`, `ViewData["JoinFailed"]`, `TempData["Error"]`, `TempData["Success"]`.

### 3.1. Khối Razor tính toán quyền kết thúc ca (96% thời lượng) & trạng thái phòng (`TeacherRoom.cshtml`, dòng 2–39)
- **Nhiệm vụ:** Tính toán các biến trạng thái mở phòng, kiểm tra yêu cầu hủy chờ duyệt, ngưỡng 96% thời lượng mở khóa nút nghiệm thu, tỷ lệ phần trăm học phí giáo viên nhận, URL Jitsi và mốc hết hạn rời phòng 30 phút.
- **Input & Nguồn cấp Input:** `Model` (`SessionDto`: `ThoiGianBatDau`, `ThoiGianKetThuc`, `DaCoYeuCauHuy`, `TrangThaiYeuCauHuy`, `DaHoanThanhNghiemThu`, `GiaoVienDaRoiPhong`, `GioVaoGiaoVien`, `TiLeSanNhan`, `MaPhong`, `MaPhienHoc`, `ThoiGianRoiPhongGiaoVien`), `ViewData["JoinFailed"]`, `User.Identity?.Name`.
- **Cách xử lý:**
  - `openJoinUtc = startUtc.AddMinutes(-15)`; `isBeforeOpenWindow = DateTime.UtcNow < openJoinUtc`.
  - `hasPendingCancel = Model.DaCoYeuCauHuy && Model.TrangThaiYeuCauHuy == "ChoDuyet"`.
  - `isActiveInRoom = !joinFailed && !Model.DaHoanThanhNghiemThu && !Model.GiaoVienDaRoiPhong && !isBeforeOpenWindow`.
  - `duration = endUtc - startUtc`; `unlockUtc = startUtc + TimeSpan.FromTicks((long)Math.Ceiling(duration.Ticks * 0.96))`.
  - `canCompleteByTime = DateTime.UtcNow >= unlockUtc && Model.GioVaoGiaoVien.HasValue && !Model.GiaoVienDaRoiPhong && !hasPendingCancel`.
  - `isTooEarly = DateTime.UtcNow < startUtc`.
  - `teacherSharePct = Math.Round((1.0 - Model.TiLeSanNhan) * 100.0, 2).ToString("0.##")`.
  - `leaveDeadlineUtc`: `Model.ThoiGianRoiPhongGiaoVien` + 30 phút (UTC).
- **Output & Nơi nhận Output:** Các biến Razor điều khiển giao diện chính, card thao tác bên phải, modal hủy và các `<script>` inline.

### 3.2. Container gốc, Header & 5 nhánh nội dung cột trái (`TeacherRoom.cshtml`, dòng 41–164)
- **Nhiệm vụ:** Gắn metadata `data-*` cho `tv4-tutoring.js`, hiển thị header và nội dung chính theo 5 trạng thái phòng dạy.
- **Input & Nguồn cấp Input:** Các biến Razor ở mục 3.1.
- **Cách xử lý:**
  - Container gốc gắn `data-classroom-room="true"`, `data-room-role="teacher"`, `data-session-id`, `data-status-url="/Classroom/Status/@Model.MaPhienHoc"`, `data-keepalive-url="/Classroom/KeepAlive/@Model.MaPhienHoc"`, `data-self-left="@Model.GiaoVienDaRoiPhong..."`, `data-is-completed`, `data-before-open`, `data-open-join-utc`, và chỉ gắn `data-classroom-active="true"` + `data-leave-beacon-url` khi `isActiveInRoom == true`.
  - Link `&larr; Quay lại danh sách lớp dạy` (`/Teacher/Classrooms`) ẩn khi `isActiveInRoom == true`. Nút `Mở tab Jitsi toàn màn hình` hiện khi `isActiveInRoom == true`.
  - Cột trái (`col-lg-8 col-xl-9`) rẽ 5 nhánh:
    1. `Model.DaHoanThanhNghiemThu`: Card xanh lá thông báo hoàn thành và đã chuyển học phí vào ví.
    2. `Model.GiaoVienDaRoiPhong`: Card vàng cảnh báo quy định vi phạm rời quá 30 phút (chưa qua 50% thời lượng hoàn 100%, đã qua/đủ 50% hoàn 60% cho HS), đồng hồ `#teacherLeaveCountdown` (`data-deadline-utc`), và form `#teacherRejoinForm` (`POST /Classroom/Rejoin`).
    3. `isBeforeOpenWindow`: Card thông báo phòng dạy mở 15 phút trước giờ bắt đầu (`openJoinUtc`).
    4. `joinFailed`: Card đỏ hiển thị lỗi từ `ViewData["Error"]` và nút về `/Teacher/Classrooms`.
    5. Đang dạy trực tuyến: Render `<iframe id="donetJitsiFrame" src="@jitsiEmbedUrl">`.
- **Output & Nơi nhận Output:** Form `#teacherRejoinForm` submit tới `ClassroomController.Rejoin(int id)`. `tv4-tutoring.js` chạy realtime sync và leave guard tương tự StudentRoom.

### 3.3. Cột phải: Thông tin buổi dạy, Điểm danh & Thao tác kết thúc / hủy / rời phòng (`TeacherRoom.cshtml`, dòng 166–357)
- **Nhiệm vụ:** Hiển thị thông tin buổi dạy, badge điểm danh GV/HS, banner học sinh tạm rời phòng (`#partnerLiveStatusBanner`), khối `Kết Thúc & Thao Tác Ca Dạy`, và form `Tạm rời phòng dạy`.
- **Input & Nguồn cấp Input:** `Model`, `hasPendingCancel`, `canCompleteByTime`, `isTooEarly`, `unlockUtc`, `teacherSharePct`, `isActiveInRoom`.
- **Cách xử lý:**
  - **Khối điểm danh & đối tác (dòng 179–236):** Render `#teacherAttendanceBadge`, `#studentAttendanceBadge` và `#partnerLiveStatusBanner` (`data-partner-left="@Model.HocSinhDaRoiPhong..."`, `data-partner-leave-utc`) để `tv4-tutoring.js` đếm ngược 15 phút nếu HS tạm rời phòng.
  - **Khối Kết thúc & Thao tác ca dạy (dòng 239–338):**
    - Nếu `Model.DaHoanThanhNghiemThu`: hiện alert thành công với `teacherSharePct%`.
    - Nếu `hasPendingCancel`: khóa nút hoàn thành và nút hủy mới, hiện cảnh báo đang chờ Admin duyệt.
    - Nếu `Model.GiaoVienDaRoiPhong`: nhắc vào lại trước 30 phút hoặc bấm nút mở modal `#cancelTeacherRoomModal`.
    - Ngược lại (`else`):
      + Nếu `!canCompleteByTime`: hiện `#teacherEarlyNotice` nêu rõ lý do (`Chưa điểm danh` / `Chưa tới giờ bắt đầu` / `Chưa đạt 96% thời lượng buổi dạy`, mốc mở khóa `DisplayFormatHelper.FormatVnTimePeriod(unlockUtc)`) kèm nút `Hủy buổi học — Hoàn 100% học phí cho học sinh` mở `#cancelTeacherRoomModal`.
      + Luôn render `#teacherCompleteBox` (ẩn bằng `d-none` nếu `!canCompleteByTime`), gắn `data-unlock-utc="@unlockUtc.ToString("O")"` và `data-teacher-joined`. Bên trong là form `#teacherCompleteForm` (`method="post"`, `action="/Classroom/Complete"`, `data-donet-submit-once="true"`, `data-bypass-leave-guard="true"`) gồm `id`, `textarea[name="ghiChuBuoiHoc"]` (`maxlength="500"`), và nút hủy phụ mở `#cancelTeacherRoomModal`.
  - **Khối Tạm rời phòng dạy (dòng 340–356):** Chỉ hiện khi `isActiveInRoom == true`; chứa form `#teacherLeaveForm` (`method="post"`, `action="/Classroom/Leave"`, `data-donet-submit-once="true"`, `data-bypass-leave-guard="true"`).
- **Output & Nơi nhận Output:**
  - `#teacherCompleteForm` → `ClassroomController.Complete(int id, string? ghiChuBuoiHoc)`.
  - `#teacherLeaveForm` → `ClassroomController.Leave(int id)`.

### 3.4. Modal Hủy Buổi Học (`#cancelTeacherRoomModal`, dòng 361–390)
- **Nhiệm vụ:** Cho phép giáo viên hủy buổi dạy ngay tại phòng (tạo yêu cầu hủy hoàn 100% cho học sinh).
- **Input & Nguồn cấp Input:** Hiển thị khi `!Model.DaHoanThanhNghiemThu && !hasPendingCancel`. Mở bằng `data-bs-toggle="modal" data-bs-target="#cancelTeacherRoomModal"`.
- **Cách xử lý:**
  - `initTeacherCancelModal()` trong `tv4-tutoring.js` xóa trắng `textarea[name="lyDoHuy"]` khi sự kiện `show.bs.modal` xảy ra.
  - Validate client: `textarea[name="lyDoHuy"]` có `minlength="5"`, `maxlength="500"`, `required`.
  - Form `#cancelTeacherRoomForm` (`method="post"`, `action="/Classroom/CancelByTeacher"`, `data-donet-submit-once="true"`, `data-bypass-leave-guard="true"`) gửi `id` (`MaPhienHoc`), `maDatLich`, `lyDoHuy`.
- **Output & Nơi nhận Output:** Submit POST tới `ClassroomController.CancelByTeacher(int id, int maDatLich, string lyDoHuy)`.

### 3.5. Section Scripts & 2 script inline (`TeacherRoom.cshtml`, dòng 392–462)
- **Nhiệm vụ:** Nạp `~/js/modules/tv4-tutoring.js`, chạy đồng hồ đếm ngược 30 phút rời phòng (khi `Model.GiaoVienDaRoiPhong && !Model.DaHoanThanhNghiemThu`), và tự động mở khóa `#teacherCompleteBox` khi đạt mốc 96% thời lượng (khi `!Model.DaHoanThanhNghiemThu && !Model.GiaoVienDaRoiPhong && !hasPendingCancel && Model.GioVaoGiaoVien.HasValue && !canCompleteByTime`).
- **Input & Nguồn cấp Input:**
  - Script 1 (dòng 396–430): `#teacherLeaveCountdown` và `data-deadline-utc`.
  - Script 2 (dòng 434–460): `#teacherCompleteBox` (`data-unlock-utc`, `data-teacher-joined`) và `#teacherEarlyNotice`.
- **Cách xử lý:**
  - Script 1: Mỗi `1000ms` cập nhật `MM:SS`; về `0` hiển thị `'00:00 (Hết hạn 30 phút)'`, dừng timer và sau `1500ms` dispatch `donet:room-force-sync`.
  - Script 2: Hàm `checkUnlock()` kiểm tra `data-teacher-joined === 'true'` và `Date.now() >= unlockMs`. Nếu đạt, gỡ `d-none` khỏi `#teacherCompleteBox`, thêm `d-none` vào `#teacherEarlyNotice` và xóa interval. Nếu chưa đạt, lặp kiểm tra mỗi `5000ms`.
- **Output & Nơi nhận Output:** Cập nhật DOM nút kết thúc buổi dạy realtime không cần F5, hoặc kích hoạt `donet:room-force-sync` trong `tv4-tutoring.js`.

---

## 4. `DONET_Academy.Web\Views\Classroom\AdminRoom.cshtml` (227 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto`.
  - **Controller/Action truyền xuống:** `ClassroomController.Room(int id)` trả về `View("AdminRoom", session)` khi Admin (không kiêm Teacher/Student) truy cập `/Classroom/Room/{id}`.

### 4.1. Khối Razor cấu hình Layout & trạng thái giám sát (`AdminRoom.cshtml`, dòng 1–25)
- **Nhiệm vụ:** Gán Admin Layout và tính toán badge/nhãn trạng thái tổng hợp của phiên học dành cho màn hình giám sát chỉ đọc.
- **Input & Nguồn cấp Input:** `Model` (`SessionDto`: `MaPhong`, `DaHoanThanhNghiemThu`, `TrangThaiDatLich`, `TrangThai`, `HocSinhDaRoiPhong`, `GiaoVienDaRoiPhong`, `HocSinhTamMatKetNoi`, `GiaoVienTamMatKetNoi`).
- **Cách xử lý:**
  - Đặt `Layout = "~/Areas/Admin/Views/Shared/_AdminLayout.cshtml"`.
  - Xác định `statusBadge` và `statusLabel`: ưu tiên `DaHoanThanhNghiemThu` → `TrangThaiDatLich == "DaHuy"` → trạng thái tạm rời phòng của cả GV & HS / GV / HS → `DisplayFormatHelper.StatusText(Model.TrangThai)`.
- **Output & Nơi nhận Output:** Biến dùng cho header và container gốc.

### 4.2. Container giám sát realtime & 2 cột thông tin chỉ đọc (`AdminRoom.cshtml`, dòng 27–223)
- **Nhiệm vụ:** Hiển thị toàn bộ thông số buổi học, học phí, ghi chú, nhật ký điểm danh, trạng thái kết nối GV/HS và thời gian thực tế theo chế độ chỉ đọc; đồng bộ tự động qua AJAX polling.
- **Input & Nguồn cấp Input:** `Model` (`MaPhienHoc`, `MaDatLich`, `MaPhong`, `TenMonHoc`, `TenGiaoVien`, `TenHocSinh`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien`, `TrangThaiDatLich`, `DaHoanThanhNghiemThu`, `GhiChuBuoiHoc`, `GioVaoGiaoVien`, `GioVaoHocSinh`, `GiaoVienDaRoiPhong`, `GiaoVienTamMatKetNoi`, `ThoiGianRoiPhongGiaoVien`, `HocSinhDaRoiPhong`, `HocSinhTamMatKetNoi`, `ThoiGianRoiPhongHocSinh`, `BatDauThucTe`, `KetThucThucTe`).
- **Cách xử lý:**
  - Container gốc gắn `data-classroom-room="true"`, `data-room-role="admin"`, `data-session-id="@Model.MaPhienHoc"`, `data-status-url="/Classroom/Status/@Model.MaPhienHoc"`, `data-is-completed="@Model.DaHoanThanhNghiemThu.ToString().ToLowerInvariant()"`. Không gắn `data-classroom-active` hay `data-keepalive-url`.
  - Header có link quay lại `/Admin/Tutoring/Sessions` và badge `"Chế độ chỉ đọc (Giám sát Admin)"`.
  - Gắn các ID DOM chuẩn cho polling JS cập nhật: `#sessionHeaderStatusBadge`, `#adminBookingStatusText`, `#adminCompletedText`, `#teacherAttendanceBadge`, `#studentAttendanceBadge`, `#adminTeacherLeaveBadge`, `#adminStudentLeaveBadge`.
  - Nếu `Model.BatDauThucTe.HasValue || Model.KetThucThucTe.HasValue` mới render block thời gian bắt đầu/kết thúc thực tế.
- **Output & Nơi nhận Output:** `@section Scripts` nạp `~/js/modules/tv4-tutoring.js`. Hàm `initClassroomRealtimeSync` (với `role === 'admin'`) gọi `GET /Classroom/Status/{id}` mỗi 4 giây để cập nhật các badge/text nói trên và tự dừng interval khi `data.daHoanThanhNghiemThu == true`.

---

## 5. `DONET_Academy.Web\Areas\Teacher\Views\Schedule\Index.cshtml` (207 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.TeacherSchedulePageDto` (gồm `Slots` và `ApprovedSubjects`).
  - **Controller/Action truyền xuống:** `Areas/Teacher/Controllers/ScheduleController.Index()`. Có thể kèm `ViewData["Error"]` nếu `GET api/tutoring/schedule/my` lỗi, hoặc `TempData["Error"]` / `TempData["Success"]` từ `Create`, `Update`, `Delete`.

### 5.1. Khối Razor khởi tạo thời gian mặc định & Header mở ca (`Schedule/Index.cshtml`, dòng 1–27)
- **Nhiệm vụ:** Tính thời điểm mặc định cho modal mở ca (theo giờ Việt Nam UTC+7: bắt đầu `+30 phút`, kết thúc `+120 phút`) và hiển thị nút mở ca nếu giáo viên đã có môn học được duyệt.
- **Input & Nguồn cấp Input:** `DateTime.UtcNow`, `Model.ApprovedSubjects.Count`.
- **Cách xử lý:**
  - `vnNow = DateTime.UtcNow.AddHours(7)`, format `yyyy-MM-ddTHH:mm` cho `defaultStart` và `defaultEnd`.
  - Nếu `Model.ApprovedSubjects.Count > 0`: hiển thị nút `+ Mở Ca Dạy Mới` mở `#addSlotModal`. Ngược lại: hiển thị badge `"Hồ sơ hoặc môn dạy của bạn đang chờ Admin phê duyệt"`.
  - Render `_ErrorBanner`.
- **Output & Nơi nhận Output:** Giá trị mặc định cho input `datetime-local` trong `#addSlotModal`.

### 5.2. Bảng danh sách khung giờ rảnh & trạng thái rỗng (`Schedule/Index.cshtml`, dòng 29–110)
- **Nhiệm vụ:** Hiển thị danh sách ca rảnh đã mở của giáo viên hoặc trạng thái rỗng `_EmptyState`.
- **Input & Nguồn cấp Input:** `Model.Slots` (`SlotDto`: `MaLichRanh`, `MaMonHoc`, `TenMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien`, `TrangThai`, `TenHocSinhDat`, `RowVersionBase64`).
- **Cách xử lý:**
  - Nếu `Model.Slots.Count == 0`: thiết lập `EmptyTitle`, `EmptyDescription` và render `_EmptyState`.
  - Nếu có dữ liệu: lặp `Model.Slots`, chọn màu badge theo `TrangThai` (`Trong`, `DaDat`, `DangHoc`, `HoanThanh`, khác), hiển thị giờ kết thúc rút gọn nếu cùng ngày VN (`DisplayFormatHelper.FormatVnTimePeriod`) hoặc đầy đủ ngày giờ nếu khác ngày.
  - Cột `THAO TÁC`:
    + Nếu `s.TrangThai == "Trong"`:
      * Nút `Sửa` (`data-bs-toggle="modal"`, `data-bs-target="#editSlotModal"`) gắn các `data-*`: `data-slot-id`, `data-subject-id`, `data-start-iso` (UTC+7 `yyyy-MM-ddTHH:mm`), `data-end-iso`, `data-price`, `data-rowversion`.
      * Form xóa inline (`method="post"`, `action="/Teacher/Schedule/Delete"`, `onsubmit="return confirm('Xác nhận xóa khung giờ trống #LR-@s.MaLichRanh?');"`), gửi `id=@s.MaLichRanh` + AntiForgeryToken.
    + Nếu `s.TrangThai == "DaDat" || s.TrangThai == "DangHoc"`: link `Vào phòng dạy` (`/Teacher/Classrooms`).
    + Các trạng thái khác: text `"Đã đóng"`.
- **Output & Nơi nhận Output:**
  - Nút `Sửa` kích hoạt `initEditSlotModal()` và `initScheduleSlotTimeSync()` trong `tv4-tutoring.js`.
  - Form xóa gọi `ScheduleController.Delete(int id)` (`POST /Teacher/Schedule/Delete`).

### 5.3. Modal Mở Ca Dạy Mới (`#addSlotModal`, dòng 113–158)
- **Nhiệm vụ:** Cho phép giáo viên tạo khung giờ rảnh mới cho môn học đã được Admin duyệt.
- **Input & Nguồn cấp Input:** `Model.ApprovedSubjects`, `defaultStart`, `defaultEnd`, thao tác nhập từ người dùng.
- **Cách xử lý:**
  - Form `method="post"`, `action="/Teacher/Schedule/Create"`, `data-donet-submit-once="true"`.
  - Trường: `select[name="maMonHoc"]` (`required`), `input[type="datetime-local"][name="thoiGianBatDau"]` (`step="60"`, `data-auto-default-start="true"`, `required`), `input[type="datetime-local"][name="thoiGianKetThuc"]` (`step="60"`, `required`), vùng xem trước `[data-slot-sync-preview]`, và `input[type="number"][name="giaTien"]` (`value="180000"`, `min="50000"`, `step="10000"`, `required`).
  - `initScheduleSlotTimeSync()` trong `tv4-tutoring.js` tự tính lại giờ mặc định theo UTC+7 khi mở modal (`show.bs.modal`), tự giữ khoảng thời lượng (mặc định 90 phút) khi đổi giờ bắt đầu và hiển thị preview tiếng Việt (`Khung giờ: dd/MM/yyyy · Buổi HH:mm – HH:mm`) vào `[data-slot-sync-preview]`.
- **Output & Nơi nhận Output:** Submit POST tới `ScheduleController.Create(int maMonHoc, DateTime thoiGianBatDau, DateTime thoiGianKetThuc, decimal giaTien)`.

### 5.4. Modal Chỉnh Sửa Ca Rảnh (`#editSlotModal`, dòng 161–203) & Scripts (dòng 205–207)
- **Nhiệm vụ:** Cho phép giáo viên cập nhật khung giờ còn trống kèm kiểm soát xung đột đồng thời (`RowVersionBase64`).
- **Input & Nguồn cấp Input:** Các `data-*` từ nút `Sửa` trên dòng bảng, `Model.ApprovedSubjects`.
- **Cách xử lý:**
  - Khi mở modal, `initEditSlotModal()` trong `tv4-tutoring.js` điền `id`, `maMonHoc`, `thoiGianBatDau`, `thoiGianKetThuc`, `giaTien`, `rowVersionBase64` vào form (`action="/Teacher/Schedule/Update"`, `data-donet-submit-once="true"`).
  - `initScheduleSlotTimeSync()` cập nhật `durationMs` theo chênh lệch giờ hiện tại của ca và cập nhật `[data-slot-sync-preview]`.
- **Output & Nơi nhận Output:** Submit POST tới `ScheduleController.Update(...)`.

---

## 6. `DONET_Academy.Web\Areas\Teacher\Views\Classrooms\Index.cshtml` (189 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model List<DONET_Academy.Core.Contracts.SessionDto>`.
  - **Controller/Action truyền xuống:** `Areas/Teacher/Controllers/ClassroomsController.Index()`. Có thể kèm `ViewData["Error"]` (lỗi `GET api/tutoring/sessions/my`) hoặc `TempData["Error"]` / `TempData["Success"]` từ `Complete` và `RequestCancel`.

### 6.1. Header & Danh sách thẻ phiên học 1-1 (`Classrooms/Index.cshtml`, dòng 6–132)
- **Nhiệm vụ:** Hiển thị tất cả phiên học 1-1 của giáo viên, trạng thái điểm danh, ghi chú và các nút thao tác tương ứng trạng thái ca dạy.
- **Input & Nguồn cấp Input:** `Model` (`List<SessionDto>`).
- **Cách xử lý:**
  - Nếu `Model.Count == 0`: render `_EmptyState` kèm nút hành động `"Mở thêm lịch rảnh"` (`/Teacher/Schedule`).
  - Với mỗi `SessionDto p`:
    + Tính `unlockUtc` (mốc 96% thời lượng buổi học theo UTC), `hasPendingCancel = p.DaCoYeuCauHuy && p.TrangThaiYeuCauHuy == "ChoDuyet"`, `canComplete = DateTime.UtcNow >= unlockUtc && p.GioVaoGiaoVien.HasValue && !p.GiaoVienDaRoiPhong && !hasPendingCancel`.
    + Hiển thị link vào `/Classroom/Room/@p.MaPhienHoc` (cả ở link phòng trực tuyến lẫn nút `Mở phòng học 1-1`).
    + Nếu `!p.DaHoanThanhNghiemThu`:
      * Nếu `hasPendingCancel`: hiển thị badge `"Đang chờ duyệt hủy"`, ẩn nút hủy và nút hoàn thành.
      * Ngược lại: hiển thị nút `Hủy buổi dạy (Hoàn 100%)` mở `#cancelTeacherModal` (mang `data-booking-id`, `data-subject`, `data-student`). Tiếp theo kiểm tra: nếu `canComplete` → hiện nút `Hoàn thành & Nhận tiền` mở `#completeSessionModal` (mang `data-session-id`, `data-subject`, `data-student`); nếu `p.GiaoVienDaRoiPhong` → hiện badge `"Đang tạm rời phòng"`; ngược lại → hiện badge `"Mở khóa kết thúc ca sau 96% thời lượng"` kèm `title` chứa giờ mở khóa.
    + Nếu `p.DaHoanThanhNghiemThu`: hiển thị `"Đã chuyển học phí vào ví thành công"`.
- **Output & Nơi nhận Output:** Điều hướng tới `ClassroomController.Room(id)`, hoặc mở `#completeSessionModal` / `#cancelTeacherModal`.

### 6.2. Modal Hoàn thành buổi dạy (`#completeSessionModal`, dòng 135–157)
- **Nhiệm vụ:** Xác nhận kết thúc ca dạy và nhập ghi chú kết quả buổi học từ trang danh sách lớp dạy.
- **Input & Nguồn cấp Input:** `data-session-id`, `data-subject`, `data-student` từ nút bấm (được `initCompleteSessionModal()` trong `tv4-tutoring.js` đổ vào `[data-complete-summary]` và `input[name="id"]`).
- **Cách xử lý:** Form `method="post"`, `action="/Teacher/Classrooms/Complete"`, `data-donet-submit-once="true"`, gồm `id`, `textarea[name="ghiChuBuoiHoc"]` (`maxlength="500"`).
- **Output & Nơi nhận Output:** Submit POST tới `ClassroomsController.Complete(int id, string? ghiChuBuoiHoc)`.

### 6.3. Modal Giáo viên hủy buổi dạy (`#cancelTeacherModal`, dòng 160–185) & Scripts (dòng 187–189)
- **Nhiệm vụ:** Gửi yêu cầu hủy buổi dạy kèm lý do (hoàn 100% học phí cho học sinh).
- **Input & Nguồn cấp Input:** `data-booking-id`, `data-subject`, `data-student` (được `initTeacherCancelModal()` trong `tv4-tutoring.js` điền vào `[data-teacher-cancel-summary]` và `input[name="maDatLich"]`).
- **Cách xử lý:** Form `method="post"`, `action="/Teacher/Classrooms/RequestCancel"`, `data-donet-submit-once="true"`, validate `textarea[name="lyDoHuy"]` (`minlength="5"`, `maxlength="500"`, `required`). Nạp `~/js/modules/tv4-tutoring.js`.
- **Output & Nơi nhận Output:** Submit POST tới `ClassroomsController.RequestCancel(int maDatLich, string lyDoHuy)`.

---

## 7. `DONET_Academy.Web\Areas\Student\Views\Tutors\Index.cshtml` (360 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model List<DONET_Academy.Core.Contracts.TutorListItemDto>`.
  - **Controller/Action truyền xuống:** `Areas/Student/Controllers/TutorsController.Index(int? maMonHoc, string? search, decimal? maxPrice, string? tab)`.
  - **`ViewBag` truyền xuống:**
    + `ViewBag.MyBookings` (`List<BookingDto>`)
    + `ViewBag.Subjects` (`List<LookupDto>`)
    + `ViewBag.FollowedTeacherIds` (`HashSet<int>`)
    + `ViewBag.CancelPolicy` (`CancelPolicyDto?`)
    + `ViewBag.FilterMonHoc` (`int?`), `ViewBag.FilterSearch` (`string?`), `ViewBag.FilterMaxPrice` (`decimal?`), `ViewBag.ActiveTab` (`"bookings"` hoặc `"tutors"`).

### 7.1. Khối Razor đọc ViewBag, CSS nội bộ & Thanh Tab điều hướng (`Tutors/Index.cshtml`, dòng 1–65)
- **Nhiệm vụ:** Đọc dữ liệu phụ trợ từ `ViewBag`, tính thông số chính sách hủy (`policyHours`, `policyPct`), định nghĩa style cho `#tutorTabs`, hiển thị `_ErrorBanner` và 2 nút tab (`Tìm Gia Sư`, `Lịch Học 1-1 Của Tôi`).
- **Input & Nguồn cấp Input:** `ViewBag.*`, `Model.Count`.
- **Cách xử lý:** Fallback `policyHours = cancelPolicy?.SoGioTruocBuoiHoc ?? 48`, `policyPct = (int)Math.Round((cancelPolicy?.TiLeHoanTien ?? 1.0) * 100)`. Gắn class `active` cho tab khớp `activeTab`.
- **Output & Nơi nhận Output:** Chuyển đổi Bootstrap 5 tab (`#tab-tutors` ↔ `#tab-bookings`).

### 7.2. Tab 1: Bộ lọc & Danh sách Gia sư + Ca rảnh (`#tab-tutors`, dòng 68–192)
- **Nhiệm vụ:** Cho phép học sinh lọc gia sư theo từ khóa, môn học, học phí tối đa; theo dõi/bỏ theo dõi giáo viên; và chọn ca rảnh để đặt lịch.
- **Input & Nguồn cấp Input:** `Model` (`List<TutorListItemDto>`), `subjects`, `followedIds`, `filterSearch`, `filterMonHoc`, `filterMaxPrice`.
- **Cách xử lý:**
  - **Form lọc (`GET /Student/Tutors`, dòng 69–94):** Gửi `search`, `maMonHoc`, `maxPrice` (`min="50000"`, `step="10000"`). Nút `Xóa` trỏ về `/Student/Tutors`.
  - **Trạng thái rỗng (dòng 96–103):** Render `_EmptyState` nếu `Model.Count == 0`.
  - **Card từng gia sư (dòng 107–190):**
    + Tạo avatar chữ cái đầu `initials` từ 2 từ cuối của `gv.HoTen`.
    + Form Theo dõi (`POST /Student/Tutors/ToggleFollow`, `data-donet-submit-once="true"`): gửi `teacherId` và `currentlyFollowing` (`"true"`/`"false"`).
    + Hiển thị điểm đánh giá (`gv.TongDanhGia == 0` → `"Chưa có đánh giá"`), số năm kinh nghiệm, bằng cấp, giới thiệu, danh sách môn dạy & giá.
    + Hiển thị tối đa 4 ca rảnh sắp tới (`gv.LichRanhs.Take(4)`), mỗi ca có nút `Đặt ca này` trỏ tới `/Student/Tutors/Book/@s.MaLichRanh`.
- **Output & Nơi nhận Output:**
  - Form lọc → `TutorsController.Index(...)`.
  - Form theo dõi → `TutorsController.ToggleFollow(int teacherId, bool currentlyFollowing)`.
  - Link `Đặt ca này` → `TutorsController.Book(int id)`.

### 7.3. Tab 2: Danh sách Lịch Học 1-1 Của Tôi (`#tab-bookings`, dòng 195–292)
- **Nhiệm vụ:** Hiển thị tất cả booking của học sinh kèm nút vào phòng học, nút yêu cầu hủy và nút đánh giá buổi học theo điều kiện trạng thái/thời gian.
- **Input & Nguồn cấp Input:** `myBookings` (`List<BookingDto>`).
- **Cách xử lý:**
  - Nếu `myBookings.Count == 0`: render `_EmptyState`.
  - Với mỗi `BookingDto b`:
    + Tính `startUtc` và `hoursLeft = (startUtc - DateTime.UtcNow).TotalHours`.
    + Nếu `b.MaPhienHoc.HasValue && (b.TrangThai == "DaDat" || b.TrangThai == "DangDienRa")`: hiển thị nút `Vào phòng học` (`/Classroom/Room/@b.MaPhienHoc.Value`).
    + Nếu `(b.TrangThai == "DaDat" || b.TrangThai == "ChoXacNhan" || b.TrangThai == "DangDienRa") && (!b.DaCoYeuCauHuy || b.TrangThaiYeuCauHuy == "TuChoi") && hoursLeft > 0`: hiển thị nút `Yêu cầu hủy` mở `#cancelBookingModal`, gắn đầy đủ `data-booking-id`, `data-subject`, `data-start`, `data-start-utc`, `data-hours-left`, `data-policy-hours` (`b.SoGioBaoTruocHuy`), `data-policy-rate` (`b.TiLeHoanDungHan * 100`).
    + Nếu `b.TrangThai == "HoanThanh" && !b.DaDanhGia`: hiển thị nút `Đánh giá buổi học` mở `#reviewBookingModal` (`data-booking-id`, `data-teacher`, `data-subject`). Nếu `b.DaDanhGia`: hiện badge `"Đã đánh giá"`.
- **Output & Nơi nhận Output:** Điều hướng tới `ClassroomController.Room`, hoặc mở `#cancelBookingModal` / `#reviewBookingModal`.

### 7.4. Modal Yêu cầu hủy buổi học (`#cancelBookingModal`, dòng 297–320)
- **Nhiệm vụ:** Hiển thị thông tin buổi học, tính toán thông báo chính sách hoàn tiền theo thời điểm mở modal và gửi yêu cầu hủy.
- **Input & Nguồn cấp Input:** Các `data-*` từ nút `Yêu cầu hủy` (xử lý bởi `initCancelModal()` trong `tv4-tutoring.js`).
- **Cách xử lý:**
  - `initCancelModal()` tính lại `hoursLeft` theo `Date.parse(startUtc) - Date.now()` và đối chiếu `policyHours` & `policyRate` để đổi màu/nội dung `[data-cancel-policy-hint]` (xanh nếu đủ hạn và `policyRate > 0`, vàng nếu sát giờ hoặc `policyRate <= 0`).
  - Form `method="post"`, `action="/Student/Tutors/RequestCancel"`, `data-donet-submit-once="true"`, validate `textarea[name="lyDoHuy"]` (`minlength="5"`, `maxlength="500"`, `required`).
- **Output & Nơi nhận Output:** Submit POST tới `TutorsController.RequestCancel(int maDatLich, string lyDoHuy)`.

### 7.5. Modal Đánh giá buổi học 1-5 sao (`#reviewBookingModal`, dòng 323–356) & Scripts (dòng 358–360)
- **Nhiệm vụ:** Cho phép học sinh chọn số sao (1–5) và nhập nhận xét cho buổi học đã hoàn thành.
- **Input & Nguồn cấp Input:** `data-booking-id`, `data-teacher`, `data-subject` từ nút mở modal; các nút `[data-star-value="1..5"]`.
- **Cách xử lý:**
  - `initReviewModal()` trong `tv4-tutoring.js` reset mặc định 5 sao khi mở modal, lắng nghe click các nút `[data-star-value]` để cập nhật `input[name="soSao"]`, đổi màu nút (`btn-warning text-dark` vs `btn-outline-secondary`) và cập nhật text mô tả vào `[data-star-label]`.
  - Form `method="post"`, `action="/Student/Tutors/SubmitReview"`, `data-donet-submit-once="true"`, `textarea[name="binhLuan"]` (`maxlength="1000"`). Nạp `~/js/modules/tv4-tutoring.js`.
- **Output & Nơi nhận Output:** Submit POST tới `TutorsController.SubmitReview(int maDatLich, int soSao, string? binhLuan)`.

---

## 8. `DONET_Academy.Web\Areas\Student\Views\Tutors\Book.cshtml` (70 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.BookingConfirmDto` (chứa `Slot` kiểu `SlotDto` và `Policy` kiểu `CancelPolicyDto`).
  - **Controller/Action truyền xuống:** `Areas/Student/Controllers/TutorsController.Book(int id)`. Nếu có lỗi đặt lịch trước đó (ví dụ xung đột đồng thời hoặc không đủ số dư), `ConfirmBook` redirect lại `Book(id)` kèm `TempData["Error"]`.

### 8.1. Khối thông tin ca học & Chính sách tạm giữ/hủy (`Book.cshtml`, dòng 1–50)
- **Nhiệm vụ:** Hiển thị tóm tắt thông tin ca dạy (giáo viên, môn học, khung giờ, học phí tạm giữ) và chính sách hủy hiện hành để học sinh kiểm tra trước khi xác nhận thanh toán tạm giữ.
- **Input & Nguồn cấp Input:** `Model.Slot` (`TenGiaoVien`, `TenMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien`, `MaLichRanh`, `RowVersionBase64`), `Model.Policy` (`TenChinhSach`, `SoGioTruocBuoiHoc`, `TiLeHoanTien`).
- **Cách xử lý:**
  - Render `_ErrorBanner`.
  - Format khung giờ bằng `DisplayFormatHelper.FormatSessionRange(slot.ThoiGianBatDau, slot.ThoiGianKetThuc)`.
  - Tính phần trăm hoàn tiền `(policy.TiLeHoanTien * 100).ToString("0")` và hiển thị điều kiện hủy trước `policy.SoGioTruocBuoiHoc` giờ.
- **Output & Nơi nhận Output:** Hiển thị thông tin xác nhận trên DOM; nút `Quay lại` điều hướng về `/Student/Tutors`.

### 8.2. Form xác nhận đặt lịch & Tạm giữ học phí (`Book.cshtml`, dòng 52–70)
- **Nhiệm vụ:** Gửi yêu cầu đặt lịch kèm `RowVersionBase64` chống double-booking và chống double-submit.
- **Input & Nguồn cấp Input:** `slot.MaLichRanh`, `slot.RowVersionBase64`, `slot.GiaTien`.
- **Cách xử lý:**
  - Form `method="post"`, `action="/Student/Tutors/ConfirmBook"`, `data-donet-submit-once="true"`, chứa `@Html.AntiForgeryToken()`, `maLichRanh`, `rowVersionBase64`.
  - Nạp `~/js/modules/tv4-tutoring.js` để `initDoubleSubmitGuards()` khóa nút submit và đổi text thành `"Đang đặt lịch..."` khi gửi.
- **Output & Nơi nhận Output:** Submit POST tới `TutorsController.ConfirmBook(int maLichRanh, string? rowVersionBase64)` (gọi `POST api/tutoring/bookings`).

---

## 9. `DONET_Academy.Web\Areas\Student\Views\Community\Index.cshtml` (195 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.PagedResult<DONET_Academy.Core.Contracts.PostListItemDto>`.
  - **Controller/Action truyền xuống:** `Areas/Student/Controllers/CommunityController.Index(string? search, string sort = "newest", int page = 1)` (cho phép `Student`, `Teacher`, `Admin`).
  - **`ViewBag` truyền xuống:** `ViewBag.FilterSearch` (`string?`), `ViewBag.FilterSort` (`string`, mặc định `"newest"`).

### 9.1. Khối Razor phân Layout, Header, AntiForgery ẩn & Bộ lọc tìm kiếm (`Community/Index.cshtml`, dòng 1–42)
- **Nhiệm vụ:** Chuyển sang Admin Layout nếu người dùng là Admin, render nút mở modal đăng bài, form ẩn giữ AntiForgery token cho AJAX Vote, và form lọc/sắp xếp bài viết.
- **Input & Nguồn cấp Input:** `User.IsInRole(Tv1Roles.Admin)`, `ViewBag.FilterSearch`, `ViewBag.FilterSort`.
- **Cách xử lý:**
  - Nếu `User.IsInRole(Tv1Roles.Admin)` đặt `Layout = "~/Areas/Admin/Views/Shared/_AdminLayout.cshtml"`.
  - Render `#communityAntiforgeryForm` (`class="d-none"`) chứa `@Html.AntiForgeryToken()` để `api-helper.js` (`window.DonetApi.post`) tự động lấy token khi vote.
  - Form lọc (`method="get"`, `action="/Student/Community"`) cho phép nhập `search` và chọn `sort` (`newest`, `votes`, `views`).
- **Output & Nơi nhận Output:**
  - Form lọc gửi GET tới `CommunityController.Index(search, sort, page)`.
  - Nút `+ Đăng Bài Thảo Luận` mở `#createPostModal`.

### 9.2. Danh sách bài viết, Vote AJAX (+1 / -1) & Phân trang (`Community/Index.cshtml`, dòng 44–134)
- **Nhiệm vụ:** Hiển thị danh sách bài đăng cộng đồng kèm hộp vote AJAX 1 phiếu/người, nút báo cáo vi phạm và thanh phân trang.
- **Input & Nguồn cấp Input:** `Model.Items` (`List<PostListItemDto>`), `Model.TotalPages`, `Model.Page`, `search`, `sort`.
- **Cách xử lý:**
  - Nếu `Model.Items.Count == 0`: render `_EmptyState`.
  - Với mỗi bài `p`:
    + Hộp `[data-vote-box]`: render nút `+1` (`data-vote-post-id="@p.MaBaiDang"`, `data-vote-value="1"`), điểm `[data-vote-score]` (`@p.DiemVote`), nút `-1` (`data-vote-post-id="@p.MaBaiDang"`, `data-vote-value="-1"`). Làm nổi bật nút đã chọn theo `p.UserVote` (`1` → `btn-warning text-dark`, `-1` → `btn-danger text-white`).
    + Hiển thị badge `"Bài của bạn"` nếu `p.LaCuaToi == true`.
    + Nút `Báo cáo` chỉ hiện khi `!p.LaCuaToi`, mở `#reportViolationModal` kèm `data-target-type="BaiDang"`, `data-target-id="@p.MaBaiDang"`, `data-target-label="Bài đăng: @p.TieuDe"`.
  - Nếu `Model.TotalPages > 1`: render pagination link `/Student/Community?search=...&sort=...&page=@i`.
- **Output & Nơi nhận Output:**
  - Click `+1` / `-1` được `initVoteButtons()` trong `tv4-community.js` bắt sự kiện: khóa 2 nút trong `[data-vote-box]`, gọi `window.DonetApi.post('/Student/Community/Vote/' + postId, { diemVote: value })` → `CommunityController.Vote(int id, VoteRequest request)` → cập nhật `[data-vote-score]`, hiệu ứng `pulseScore`, đổi class 2 nút theo `res.data.userVote`.
  - Click tiêu đề hoặc `Xem & Thảo luận` điều hướng tới `CommunityController.Details(int id)`.

### 9.3. Modal Đăng Bài Mới (`#createPostModal`), Modal Báo Cáo (`#reportViolationModal`) & Scripts (`Community/Index.cshtml`, dòng 137–195)
- **Nhiệm vụ:** Tạo bài thảo luận mới hoặc gửi báo cáo vi phạm cho bài đăng.
- **Input & Nguồn cấp Input:** Nhập liệu từ người dùng; `data-target-type`, `data-target-id`, `data-target-label` cho modal báo cáo.
- **Cách xử lý:**
  - `#createPostModal`: form `POST /Student/Community/Create`, `data-donet-submit-once="true"`, validate `tieuDe` (`minlength="5"`, `maxlength="250"`, `required`) và `noiDung` (`minlength="10"`, `maxlength="5000"`, `required`).
  - `#reportViolationModal`: `initReportModal()` trong `tv4-community.js` đổ `loaiDoiTuong`, `maDoiTuong`, `[data-report-target-label]` khi mở modal và reset `lyDo`; form `POST /Student/Community/Report`, `data-donet-submit-once="true"`, validate `lyDo` (`minlength="5"`, `maxlength="500"`, `required`).
  - Nạp `~/js/modules/tv4-community.js`.
- **Output & Nơi nhận Output:**
  - `Create` → `CommunityController.Create(string tieuDe, string noiDung)`.
  - `Report` → `CommunityController.Report(string loaiDoiTuong, int maDoiTuong, string lyDo, int? returnPostId)`.

---

## 10. `DONET_Academy.Web\Areas\Student\Views\Community\Details.cshtml` (193 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.PostDetailDto`.
  - **Controller/Action truyền xuống:** `Areas/Student/Controllers/CommunityController.Details(int id)`.

### 10.1. Chi tiết bài đăng, Vote AJAX & Thao tác Sửa / Xóa / Báo cáo (`Details.cshtml`, dòng 1–71)
- **Nhiệm vụ:** Hiển thị toàn bộ nội dung bài đăng, số lượt xem, hộp vote AJAX, nút sửa/xóa (cho tác giả hoặc Admin) và nút báo cáo (cho người khác).
- **Input & Nguồn cấp Input:** `Model` (`PostDetailDto`), `User.IsInRole(Tv1Roles.Admin)`.
- **Cách xử lý:**
  - Nếu `isAdmin` gán `Layout = "~/Areas/Admin/Views/Shared/_AdminLayout.cshtml"`.
  - Render `_ErrorBanner` và `#communityAntiforgeryForm` (ẩn) chứa AntiForgeryToken.
  - Hộp vote `[data-vote-box]` gắn `data-vote-post-id="@Model.MaBaiDang"` giống trang Index.
  - Nếu `Model.LaCuaToi || isAdmin`: hiện nút `Chỉnh sửa` (mở `#editPostModal`) và form `Xóa bài` (`POST /Student/Community/Delete`, `data-donet-submit-once="true"`, `onsubmit="return confirm('Xác nhận xóa ẩn bài viết này?');"`).
  - Nếu `!Model.LaCuaToi`: hiện nút `Báo cáo vi phạm` mở `#reportViolationModal` (`data-target-type="BaiDang"`, `data-target-id="@Model.MaBaiDang"`).
- **Output & Nơi nhận Output:**
  - Vote → `CommunityController.Vote` qua `tv4-community.js`.
  - Xóa bài → `CommunityController.Delete(int id)`.

### 10.2. Khu vực Bình luận & Thao tác trên từng bình luận (`Details.cshtml`, dòng 74–130)
- **Nhiệm vụ:** Cho phép gửi bình luận mới, xem danh sách bình luận, xóa bình luận (tác giả/Admin) hoặc báo cáo bình luận.
- **Input & Nguồn cấp Input:** `Model.MaBaiDang`, `Model.BinhLuans` (`List<CommentDto>`), `isAdmin`.
- **Cách xử lý:**
  - Form thêm bình luận (`POST /Student/Community/AddComment`, `data-donet-submit-once="true"`): validate `textarea[name="noiDung"]` (`minlength="2"`, `maxlength="2000"`, `required`), gửi kèm hidden `id=@Model.MaBaiDang`.
  - Nếu `Model.BinhLuans.Count == 0`: hiển thị thông báo rỗng.
  - Với mỗi bình luận `c`:
    + Nếu `c.LaCuaToi || isAdmin`: form `POST /Student/Community/DeleteComment` (`onsubmit="return confirm('Xóa bình luận này?');"`), gửi `commentId=@c.MaBinhLuan` và `postId=@Model.MaBaiDang`.
    + Nếu `!c.LaCuaToi`: nút `Báo cáo` mở `#reportViolationModal` với `data-target-type="BinhLuan"`, `data-target-id="@c.MaBinhLuan"`, `data-target-label="Bình luận #@c.MaBinhLuan của @c.TenNguoiDung"`.
- **Output & Nơi nhận Output:**
  - Thêm bình luận → `CommunityController.AddComment(int id, string noiDung)`.
  - Xóa bình luận → `CommunityController.DeleteComment(int commentId, int postId)`.

### 10.3. Modal Sửa Bài Viết (`#editPostModal`), Modal Báo Cáo (`#reportViolationModal`) & Scripts (`Details.cshtml`, dòng 133–193)
- **Nhiệm vụ:** Cho phép tác giả/Admin sửa bài viết và người dùng báo cáo bài viết/bình luận.
- **Input & Nguồn cấp Input:** Giá trị sẵn có `@Model.TieuDe`, `@Model.NoiDung`, `@Model.MaBaiDang` cho modal sửa; `data-target-*` cho modal báo cáo.
- **Cách xử lý:**
  - `#editPostModal` chỉ được render khi `Model.LaCuaToi || isAdmin`; form `POST /Student/Community/Edit`, `data-donet-submit-once="true"`, validate `tieuDe` (`minlength="5"`, `maxlength="250"`) và `noiDung` (`minlength="10"`, `maxlength="5000"`).
  - `#reportViolationModal`: form `POST /Student/Community/Report` có thêm `<input type="hidden" name="returnPostId" value="@Model.MaBaiDang" />` để controller redirect lại đúng trang chi tiết sau khi báo cáo.
  - Nạp `~/js/modules/tv4-community.js`.
- **Output & Nơi nhận Output:**
  - `Edit` → `CommunityController.Edit(int id, string tieuDe, string noiDung)`.
  - `Report` → `CommunityController.Report(..., returnPostId)`.

---

## 11. `DONET_Academy.Web\Areas\Admin\Views\Tutoring\Slots.cshtml` (304 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Web.Areas.Admin.Controllers.AdminTutoringSlotsVm` (gồm `Slots`, `Bookings`, `Subjects`, `Teachers`, `ActiveTab`, `TeacherId`, `SubjectId`, `Status`, `FromDate`, `ToDate`).
  - **Controller/Action truyền xuống:** `Areas/Admin/Controllers/TutoringController.Slots(...)`.

### 11.1. CSS nội bộ, Header & Form bộ lọc chung (`Tutoring/Slots.cshtml`, dòng 1–102)
- **Nhiệm vụ:** Định nghĩa style tab `.donet-nav-pills`, liên kết điều hướng nhanh sang `Sessions`, `Reviews`, `Moderation`, hiển thị `_ErrorBanner` và form lọc chung cho cả 2 tab.
- **Input & Nguồn cấp Input:** `Model.ActiveTab`, `Model.Teachers`, `Model.Subjects`, `Model.TeacherId`, `Model.SubjectId`, `Model.Status`, `Model.FromDate`, `Model.ToDate`.
- **Cách xử lý:**
  - Form `GET /Admin/Tutoring/Slots` giữ trạng thái tab đang mở qua `<input type="hidden" name="tab" id="tutoringSlotsTabInput" value="@Model.ActiveTab" />`.
  - Select `#filterStatus` chia 3 `<optgroup>`: `Chung` (`DaDat`, `HoanThanh`, `DaHuy`), `Lịch rảnh giáo viên` (`Trong`, `DangHoc`), `Lịch đã đặt` (`ChoXacNhan`, `DangDienRa`), nhãn qua `DisplayFormatHelper.StatusText`.
  - Link `#tutoringSlotsResetLink` trỏ về `/Admin/Tutoring/Slots?tab=@Model.ActiveTab`.
- **Output & Nơi nhận Output:** Gửi GET query tới `TutoringController.Slots(...)`.

### 11.2. Thanh Tab & Tab 1: Bảng Lịch Rảnh Giáo Viên (`#pane-slots`, dòng 104–190)
- **Nhiệm vụ:** Hiển thị danh sách khung giờ rảnh của toàn bộ giáo viên (chỉ đọc) hoặc `_EmptyState`.
- **Input & Nguồn cấp Input:** `Model.Slots` (`List<SlotDto>`), `Model.ActiveTab`.
- **Cách xử lý:**
  - Render 2 nút tab `#tab-slots-btn` (`data-tab-value="slots"`) và `#tab-bookings-btn` (`data-tab-value="bookings"`).
  - Nếu `Model.Slots.Count == 0`: render `_EmptyState` kèm link `"Xem tất cả lịch rảnh"` (`/Admin/Tutoring/Slots?tab=slots`).
  - Nếu có dữ liệu: hiển thị mã lịch, môn học, tên GV + mã hồ sơ GV, khung giờ (`FormatSessionRange`), học phí, tên học sinh đặt (hoặc `"—"`), badge trạng thái.
- **Output & Nơi nhận Output:** Hiển thị dữ liệu giám sát cho Admin.

### 11.3. Tab 2: Bảng Lịch Đã Đặt 1-1 (`#pane-bookings`, dòng 192–288) & Script inline đồng bộ tab (dòng 290–304)
- **Nhiệm vụ:** Hiển thị danh sách booking 1-1 kèm trạng thái hủy/hoàn tất và link mở phòng học hoặc tra cứu phiên học; giữ đúng tab đang chọn khi bấm `Lọc` hoặc `Đặt lại`.
- **Input & Nguồn cấp Input:** `Model.Bookings` (`List<BookingDto>`), sự kiện `shown.bs.tab` trên `#tutoringSlotsTabs`.
- **Cách xử lý:**
  - Nếu `Model.Bookings.Count == 0`: render `_EmptyState` trỏ `/Admin/Tutoring/Slots?tab=bookings`.
  - Với mỗi booking `b`: hiển thị trạng thái chính, badge `Yêu cầu hủy` (nếu `b.DaCoYeuCauHuy`), badge `"Đã hoàn tất buổi học"` (nếu `b.DaHoanThanhNghiemThu`). Nếu `b.MaPhienHoc.HasValue` hiện 2 link: `Mở phòng học` (`/Classroom/Room/@b.MaPhienHoc.Value`) và `Xem phiên #@b.MaPhienHoc.Value` (`/Admin/Tutoring/Sessions?maDatLich=@b.MaDatLich`); ngược lại hiện `"Chưa tạo phòng"`.
  - **Script inline (dòng 291–303):** Lắng nghe `shown.bs.tab` trên `#tutoringSlotsTabs button[data-bs-toggle="pill"]`, cập nhật `tutoringSlotsTabInput.value` và `tutoringSlotsResetLink.href` theo `data-tab-value`.
- **Output & Nơi nhận Output:** Điều hướng tới `ClassroomController.Room(id)` hoặc `TutoringController.Sessions(maDatLich: ...)`, và giữ ngữ cảnh tab khi submit form lọc.

---

## 12. `DONET_Academy.Web\Areas\Admin\Views\Tutoring\Sessions.cshtml` (145 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Web.Areas.Admin.Controllers.AdminTutoringSessionsVm` (gồm `Sessions`, `MaDatLich`, `Status`, `FromDate`, `ToDate`).
  - **Controller/Action truyền xuống:** `Areas/Admin/Controllers/TutoringController.Sessions(int? maDatLich, string? status, DateTime? fromDate, DateTime? toDate)`.

### 12.1. Header & Form bộ lọc phiên học (`Tutoring/Sessions.cshtml`, dòng 1–50)
- **Nhiệm vụ:** Cung cấp điều hướng chéo giữa các trang quản trị TV4, hiển thị `_ErrorBanner` và form lọc phiên học theo mã lịch đặt, trạng thái phiên và khoảng ngày.
- **Input & Nguồn cấp Input:** `Model.MaDatLich`, `Model.Status`, `Model.FromDate`, `Model.ToDate`.
- **Cách xử lý:** Form `GET /Admin/Tutoring/Sessions` gồm `maDatLich` (`min="1"`), select `status` duyệt mảng `["ChuaDienRa", "DangDienRa", "DaHoanThanh", "VangMat"]` qua `DisplayFormatHelper.StatusText`, `fromDate`, `toDate`, và nút `Đặt lại`.
- **Output & Nơi nhận Output:** Gửi GET request tới `TutoringController.Sessions(...)`.

### 12.2. Bảng danh sách phiên học & Link giám sát phòng (`Tutoring/Sessions.cshtml`, dòng 52–145)
- **Nhiệm vụ:** Hiển thị nhật ký điểm danh (giờ vào HS, giờ vào GV), thời gian thực tế, trạng thái phiên/lịch/hủy và nút mở màn hình giám sát chỉ đọc.
- **Input & Nguồn cấp Input:** `Model.Sessions` (`List<SessionDto>`).
- **Cách xử lý:**
  - Nếu `Model.Sessions.Count == 0`: render `_EmptyState` trỏ `/Admin/Tutoring/Sessions`.
  - Với mỗi `SessionDto s`: render badge phân biệt màu theo `s.TrangThai` và `s.TrangThaiDatLich`, kèm badge hủy nếu `s.DaCoYeuCauHuy`. Các cột thời gian dùng `DisplayFormatHelper.FormatSessionRange` và `DisplayFormatHelper.FormatVnDateTime` (hiển thị `"—"` nếu null).
  - Cột `GIÁM SÁT` render link `Giám sát phòng` tới `/Classroom/Room/@s.MaPhienHoc`.
- **Output & Nơi nhận Output:** Click `Giám sát phòng` gọi `ClassroomController.Room(id)` → mở `AdminRoom.cshtml`.

---

## 13. `DONET_Academy.Web\Areas\Admin\Views\Tutoring\Reviews.cshtml` (132 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Web.Areas.Admin.Controllers.AdminTutoringReviewsVm` (gồm `Reviews`, `Teachers`, `MaDatLich`, `TeacherId`, `MinStars`, `MaxStars`).
  - **Controller/Action truyền xuống:** `Areas/Admin/Controllers/TutoringController.Reviews(int? maDatLich, int? teacherId, int? minStars, int? maxStars)`.

### 13.1. Header & Form bộ lọc đánh giá (`Tutoring/Reviews.cshtml`, dòng 1–62)
- **Nhiệm vụ:** Cho phép Admin tra cứu đánh giá buổi học theo mã buổi đặt, giáo viên và khoảng số sao (1–5).
- **Input & Nguồn cấp Input:** `Model.MaDatLich`, `Model.Teachers`, `Model.TeacherId`, `Model.MinStars`, `Model.MaxStars`.
- **Cách xử lý:** Form `GET /Admin/Tutoring/Reviews` render input `maDatLich`, select `teacherId`, 2 select `minStars` / `maxStars` (1..5), nút `Lọc` và link `Đặt lại` (`/Admin/Tutoring/Reviews`).
- **Output & Nơi nhận Output:** Gửi GET request tới `TutoringController.Reviews(...)`.

### 13.2. Bảng danh sách đánh giá & Điểm trung bình theo bộ lọc (`Tutoring/Reviews.cshtml`, dòng 64–132)
- **Nhiệm vụ:** Hiển thị danh sách đánh giá của học sinh và tính điểm sao trung bình trên tập kết quả đang lọc.
- **Input & Nguồn cấp Input:** `Model.Reviews` (`List<ReviewDto>`).
- **Cách xử lý:**
  - Nếu `Model.Reviews.Count == 0`: render `_EmptyState` trỏ `/Admin/Tutoring/Reviews`.
  - Nếu có dữ liệu: tính `@Model.Reviews.Average(x => x.SoSao).ToString("0.0") / 5` ngay trên Razor.
  - Mỗi dòng hiển thị `#@r.MaDanhGia`, link `#@r.MaDatLich` trỏ tới `/Admin/Tutoring/Sessions?maDatLich=@r.MaDatLich`, môn học, giáo viên (+ `Mã GV` nếu `MaHoSoGiaoVien > 0`), học sinh, thời gian buổi học, badge điểm sao (`>=4` xanh, `==3` vàng, `<3` đỏ), bình luận và ngày đánh giá.
- **Output & Nơi nhận Output:** Click mã buổi đặt điều hướng sang `TutoringController.Sessions(maDatLich: r.MaDatLich)`.

---

## 14. `DONET_Academy.Web\Areas\Admin\Views\Moderation\Index.cshtml` (428 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Web.Areas.Admin.Controllers.AdminModerationVm` (gồm `Cancellations`, `ActivePolicy`, `PolicyHistory`, `Reports`, `ActiveTab`, `CancelStatus`, `ReportStatus`).
  - **Controller/Action truyền xuống:** `Areas/Admin/Controllers/ModerationController.Index(string? cancelStatus, string? reportStatus, string tab = "cancellations")`.

### 14.1. Khối Razor Local Helpers (`CancelFilterHref`, `ReportFilterHref`), Badge đếm & Tab điều hướng (`Moderation/Index.cshtml`, dòng 1–85)
- **Nhiệm vụ:** Tính số lượng chờ duyệt hủy (`ChoDuyet`) và báo cáo chờ xử lý (`ChoXuLy`), tạo local helper xây URL giữ chéo trạng thái lọc giữa 2 tab, định nghĩa CSS `.moderation-tabs` và render 2 tab chính.
- **Input & Nguồn cấp Input:** `Model.Cancellations`, `Model.Reports`, `Model.ActivePolicy`, `Model.CancelStatus`, `Model.ReportStatus`, `Model.ActiveTab`.
- **Cách xử lý:**
  - `pendingCancels = Model.Cancellations.Count(x => x.TrangThai == "ChoDuyet")`, `pendingReports = Model.Reports.Count(x => x.TrangThai == "ChoXuLy")`.
  - `policyPctStr = Math.Round(Model.ActivePolicy.TiLeHoanTien * 100, 1).ToString("0.##", CultureInfo.InvariantCulture)`.
  - `CancelFilterHref(status)` và `ReportFilterHref(status)` giữ nguyên filter của tab còn lại qua query string.
- **Output & Nơi nhận Output:** Điều hướng lọc theo trạng thái và chuyển đổi tab `#pane-cancellations` ↔ `#pane-reports`.

### 14.2. Tab 1 (Cột trái): Danh sách & Duyệt Yêu Cầu Hủy Buổi Học (`Moderation/Index.cshtml`, dòng 89–197)
- **Nhiệm vụ:** Lọc yêu cầu hủy theo trạng thái (`Tất cả`, `ChoDuyet`, `DaDuyet`, `TuChoi`) và cho phép Admin phê duyệt (kèm hoàn tiền theo chính sách) hoặc từ chối.
- **Input & Nguồn cấp Input:** `Model.Cancellations` (`List<CancellationDto>`), `Model.CancelStatus`, `Model.ReportStatus`.
- **Cách xử lý:**
  - Nếu `Model.Cancellations.Count == 0`: render `_EmptyState`.
  - Với mỗi yêu cầu `c`: hiển thị nhãn `Đúng hạn hoàn tiền` / `Hủy sát giờ (quá hạn)`, chính sách snapshot áp dụng (`TenChinhSachHuy`, `SoGioTruocBuoiHoc`, `TiLeHoanChinhSach`), học phí, số tiền dự kiến hoàn (`SoTienDuocHoan`) và cờ `Đã tạo chứng từ hoàn tiền` (`c.DaHoanTien`).
  - Nhãn nút duyệt `approveButtonLabel`: nếu `SoTienDuocHoan > 0` → `"Duyệt & Hoàn {SoTienDuocHoan:N0}đ"`, ngược lại phân biệt đúng hạn/muộn `(Hoàn 0đ)`.
  - Nếu `c.TrangThai == "ChoDuyet"`: render 2 form `POST /Admin/Moderation/ReviewCancellation` (`data-donet-submit-once="true"`):
    + Form Duyệt: `approve="true"`.
    + Form Từ chối: `approve="false"`, `ghiChu="Chưa đủ căn cứ chấp thuận hủy."`.
  - Nếu `c.MaPhienHoc.HasValue`: render link `Xem phòng học` (`/Classroom/Room/@c.MaPhienHoc.Value`).
- **Output & Nơi nhận Output:** Submit POST tới `ModerationController.ReviewCancellation(int id, bool approve, string? ghiChu, string? cancelStatus, string? reportStatus)`.

### 14.3. Tab 1 (Cột phải): Cấu hình Chính sách hủy & Lịch sử phiên bản (`Moderation/Index.cshtml`, dòng 200–305)
- **Nhiệm vụ:** Cho phép Admin ban hành phiên bản Chính sách hủy mới (theo tỷ lệ %) và xem lịch sử các phiên bản chính sách đã ban hành.
- **Input & Nguồn cấp Input:** `Model.ActivePolicy`, `policyPctStr`, `Model.PolicyHistory`, `Model.CancelStatus`, `Model.ReportStatus`.
- **Cách xử lý:**
  - Form `POST /Admin/Moderation/UpdatePolicy` (`data-donet-submit-once="true"`), gửi `isPercent="true"`, giữ `cancelStatus` & `reportStatus`, cho nhập `tenChinhSach` (`maxlength="100"`, `required`), `soGioTruocBuoiHoc` (`min="1"`, `max="720"`, `required`), `#tiLeHoanTienInput` (`name="tiLeHoanTien"`, `min="0"`, `max="100"`, `step="any"`, `required`), `moTa` (`maxlength="250"`).
  - Hiển thị 4 nút gợi ý nhanh `[data-rate-preset]` (`100%`, `70%`, `50%`, `0%`).
  - Card bên dưới lặp `Model.PolicyHistory` hiển thị mã, tên, mô tả, số giờ báo trước / tỷ lệ hoàn, thời điểm `HieuLucTu` và trạng thái (`Đang áp dụng` / `Đã thay thế`).
- **Output & Nơi nhận Output:** Submit POST tới `ModerationController.UpdatePolicy(...)` (controller tự validate 1..720 giờ, 0..100% và quy đổi tỷ lệ về `0.0..1.0`).

### 14.4. Tab 2: Danh sách & Xử lý Báo Cáo Vi Phạm Cộng Đồng (`#pane-reports`, dòng 310–410)
- **Nhiệm vụ:** Lọc báo cáo theo trạng thái (`Tất cả`, `ChoXuLy`, `DaXuLy`, `TuChoi`) và xử lý báo cáo bài đăng / bình luận / người dùng.
- **Input & Nguồn cấp Input:** `Model.Reports` (`List<ReportDto>`), `Model.CancelStatus`, `Model.ReportStatus`.
- **Cách xử lý:**
  - Nếu `Model.Reports.Count == 0`: render `_EmptyState`.
  - Với mỗi báo cáo `r`:
    + Xác định `isUserReport = string.Equals(r.LoaiDoiTuong, "NguoiDung", StringComparison.OrdinalIgnoreCase)`.
    + Hiển thị đối tượng qua `DisplayFormatHelper.TargetTypeText(r.LoaiDoiTuong)`, trích dẫn nội dung, người báo cáo & lý do.
    + Nếu `r.TrangThai == "ChoXuLy"`: render 2 form `POST /Admin/Moderation/ResolveReport` (`data-donet-submit-once="true"`):
      * Form xử lý vi phạm (`hideContent="true"`): nếu `isUserReport == true` thì nút là `Khóa tài khoản` kèm `onclick="return confirm('Khóa tài khoản vi phạm này? Nếu là giáo viên, các lịch học sắp tới sẽ được hủy và hoàn 100% học phí cho học sinh.');"` và `ghiChuXuLy` khóa tài khoản; ngược lại nút là `Ẩn nội dung`.
      * Form bỏ qua (`hideContent="false"`): nút `Bỏ qua` với `ghiChuXuLy="Không phát hiện vi phạm."`.
    + Nếu đã xử lý: hiển thị `r.GhiChuXuLy ?? "Đã hoàn tất"`.
- **Output & Nơi nhận Output:** Submit POST tới `ModerationController.ResolveReport(int id, bool hideContent, string? ghiChuXuLy, string? loaiDoiTuong, string? cancelStatus, string? reportStatus)`.

### 14.5. Section Scripts & Preset tỷ lệ hoàn tiền (`Moderation/Index.cshtml`, dòng 414–428)
- **Nhiệm vụ:** Nạp `~/js/modules/tv4-tutoring.js` (kích hoạt `initDoubleSubmitGuards` cho các form có `data-donet-submit-once="true"`) và chạy script inline gán nhanh giá trị phần trăm hoàn tiền.
- **Input & Nguồn cấp Input:** Click vào các nút `[data-rate-preset]`, phần tử `#tiLeHoanTienInput`.
- **Cách xử lý:** Script inline lắng nghe sự kiện `click` trên `document.querySelectorAll('[data-rate-preset]')`, gán `rateInput.value = btn.getAttribute('data-rate-preset') || '100'` và gọi `rateInput.focus()`.
- **Output & Nơi nhận Output:** Cập nhật trực tiếp giá trị input `#tiLeHoanTienInput` trên DOM trước khi Admin nhấn lưu phiên bản chính sách mới.


---

# PHẦN 6: PHÂN TÍCH MÃ NGUỒN FRONTEND JAVASCRIPT & CÁC ĐIỂM ĐẤU NỐI CHÉO (TV4)

Tài liệu này phân tích chi tiết 100% các tệp JavaScript phục vụ phân hệ **TV4 (Gia sư 1-1, Phòng học trực tuyến, Cộng đồng & Kiểm duyệt)** cùng các tệp JavaScript lõi dùng chung toàn hệ thống (`site.js`, `api-helper.js`), các đoạn script nội tuyến phối hợp trực tiếp trong Layout/Room Views, và **Phụ lục điểm đấu nối chéo** giữa TV4 với TV1, TV5 và hệ thống nền tảng.

---

## 1. TỔNG QUAN KIẾN TRÚC FRONTEND JS TRONG TV4

Toàn bộ tầng Frontend của DONET Academy vận hành theo mô hình **Frontend BFF (ASP.NET Core MVC Razor Views + Modular JS)**:
- Trình duyệt **không** giữ và **không** gửi trực tiếp Bearer Token tới Backend API (`DONET_Academy.Backend`).
- Mọi request từ JS đều đi qua cookie xác thực `Donet.Frontend.Auth` + Anti-Forgery Token (`__RequestVerificationToken`) vào các **Web Controller** của `DONET_Academy.Web` (hoặc submit form MVC chuẩn với `data-donet-submit-once="true"`).
- Thứ tự nạp script toàn cục tại `_Layout.cshtml` (dòng 374–393) và `_AdminLayout.cshtml` (dòng 237–241):
  1. `~/lib/jquery/dist/jquery.min.js`
  2. `~/lib/bootstrap/dist/js/bootstrap.bundle.min.js`
  3. `~/js/site.js` (UI dùng chung toàn site cho TV1–TV5)
  4. `~/js/modules/api-helper.js` (BFF AJAX helper `window.DonetApi` dùng chung cho TV1–TV5)
  5. `@RenderSectionAsync("Scripts", required: false)` — từng Razor View nạp module chuyên biệt (`tv4-tutoring.js` hoặc `tv4-community.js`).

### Bản đồ các Razor Views nạp JS của TV4
| Tệp JS | Các View nạp trực tiếp (`@section Scripts`) | Phạm vi chức năng |
|---|---|---|
| `wwwroot/js/modules/tv4-tutoring.js` | `Areas/Student/Views/Tutors/Index.cshtml` (dòng 359)<br>`Areas/Student/Views/Tutors/Book.cshtml` (dòng 69)<br>`Areas/Teacher/Views/Schedule/Index.cshtml` (dòng 206)<br>`Areas/Teacher/Views/Classrooms/Index.cshtml` (dòng 188)<br>`Areas/Admin/Views/Moderation/Index.cshtml` (dòng 415)<br>`Views/Classroom/StudentRoom.cshtml` (dòng 353)<br>`Views/Classroom/TeacherRoom.cshtml` (dòng 393)<br>`Views/Classroom/AdminRoom.cshtml` (dòng 226) | Chống double-submit, modal hủy 48h, đánh giá sao, sửa lịch rảnh, nghiệm thu buổi dạy, giáo viên hủy buổi, Leave Guard phòng học 1-1, đồng bộ real-time phòng học, đồng bộ thời gian mở/sửa ca dạy |
| `wwwroot/js/modules/tv4-community.js` | `Areas/Student/Views/Community/Index.cshtml` (dòng 194)<br>`Areas/Student/Views/Community/Details.cshtml` (dòng 192) | Vote AJAX 1 phiếu/người (`window.DonetApi.post`), modal báo cáo vi phạm, chống double-submit form cộng đồng |
| `wwwroot/js/site.js` | Mọi View dùng `_Layout.cshtml` (dòng 376) hoặc `_AdminLayout.cshtml` (dòng 239) | `openModal`, `closeModal`, z-index modal fix, `showToast`, Auth Modal lazy-load & tab switcher, Bé Chim Mascot SVG Rigging |
| `wwwroot/js/modules/api-helper.js` | Mọi View dùng `_Layout.cshtml` (dòng 377) hoặc `_AdminLayout.cshtml` (dòng 240) | `window.DonetApi` (`get`, `post`, `put`, `del`, `getAntiForgeryToken`) |

---

## 2. PHÂN TÍCH CHI TIẾT `DONET_Academy.Web\wwwroot\js\modules\tv4-tutoring.js`

Tổng số dòng: **848 dòng**. Toàn bộ module được bọc trong IIFE `(function () { ... })()` (dòng 5–848) để tránh ô nhiễm global scope, ngoại trừ cờ điều phối toàn cục `window.__donetBypassLeaveGuard`.

### 2.1. `initDoubleSubmitGuards()` (dòng 6–39)
- **Nhiệm vụ chính:** Chống người dùng bấm gửi nhiều lần (double-submit) trên các form TV4 có gắn thuộc tính `data-donet-submit-once="true"`, đồng thời khôi phục trạng thái nút submit khi trình duyệt phục hồi trang từ bfcache (`pageshow`).
- **Hàm con bên trong — `resetSubmittedForms()` (dòng 7–17):**
  - **Input & Nguồn:** Quét DOM tất cả `form[data-donet-submit-once="true"]`.
  - **Logic xử lý:** Xóa `form.dataset.donetSubmitting`; duyệt mọi `button[type="submit"], input[type="submit"]` trong form để gán `btn.disabled = false` và nếu có `btn.dataset.originalText !== undefined` thì khôi phục `btn.textContent = btn.dataset.originalText`.
  - **Output:** Khôi phục DOM form/nút về trạng thái sẵn sàng gửi lại.
- **Event listener `submit` trên `form[data-donet-submit-once="true"]` (dòng 19–34):**
  - **Input & Nguồn:** Sự kiện `submit` từ các form trong `Tutors/Index.cshtml` (hủy lịch, đánh giá, theo dõi), `Tutors/Book.cshtml` (`ConfirmBook`), `Schedule/Index.cshtml` (tạo/sửa ca), `Classrooms/Index.cshtml` (hoàn thành/hủy), `Moderation/Index.cshtml` (duyệt hủy/xử lý báo cáo), `StudentRoom.cshtml` & `TeacherRoom.cshtml` (rời phòng, vào lại phòng, hoàn thành, hủy buổi).
  - **Logic xử lý:**
    1. Nếu `e.defaultPrevented` thì thoát ngay.
    2. Nếu `form.dataset.donetSubmitting === 'true'`, gọi `e.preventDefault()` để chặn lần submit thứ 2 và thoát.
    3. Đặt `form.dataset.donetSubmitting = 'true'`.
    4. Tìm `button[type="submit"]` đầu tiên: nếu nút chưa disabled thì lưu `btn.dataset.originalText = btn.textContent || ''`, khóa `btn.disabled = true`, và đổi nhãn sang `btn.dataset.loadingText || 'Đang xử lý...'`.
  - **Output:** Cập nhật trạng thái nút/form trên DOM và cho phép trình duyệt thực hiện POST MVC chuẩn tới Action đích của form (hoặc phối hợp với Leave Guard nếu ở trong phòng học).
- **Event listener `window.addEventListener('pageshow', ...)` (dòng 36–38):**
  - **Input & Nguồn:** Sự kiện `pageshow` của trình duyệt (kể cả khi Back/Forward từ bfcache).
  - **Logic xử lý & Output:** Gọi `resetSubmittedForms()` để mở khóa lại nút submit.

---

### 2.2. `initCancelModal()` (dòng 41–82)
- **Nhiệm vụ chính:** Nạp thông tin buổi học và tính toán gợi ý chính sách hoàn tiền (mặc định 48 giờ) vào `#cancelBookingModal` khi học sinh nhấn nút "Yêu cầu hủy".
- **Input & Nguồn cung cấp Input:**
  - DOM `#cancelBookingModal` tại `Areas/Student/Views/Tutors/Index.cshtml` (dòng 297–320).
  - Sự kiện Bootstrap 5 `show.bs.modal` (`event.relatedTarget` là nút mở modal tại `Tutors/Index.cshtml` dòng 255–267) mang các `data-*` attributes được render từ `BookingDto` & `CancelPolicyDto` (do `Student/TutorsController.Index` lấy từ `GET api/tutoring/bookings/my` và `GET api/tutoring/cancellations/policy`):
    - `data-booking-id` (`@b.MaDatLich`)
    - `data-subject` (`@b.TenMonHoc`)
    - `data-start` (chuỗi giờ VN đã format)
    - `data-start-utc` (`@startUtc.ToString("O")`)
    - `data-hours-left` (số giờ còn lại tính sẵn từ server, fallback nếu parse UTC lỗi)
    - `data-policy-hours` (`@b.SoGioBaoTruocHuy`, mặc định `'48'`)
    - `data-policy-rate` (`@(b.TiLeHoanDungHan * 100)`, mặc định `'100'`)
- **Logic xử lý chi tiết:**
  1. Thoát sớm nếu không tìm thấy `#cancelBookingModal` hoặc `event.relatedTarget`.
  2. Tính `startMs = Date.parse(startUtc)`. Nếu hợp lệ, tính `hoursLeft = (startMs - Date.now()) / 3600000`; ngược lại dùng `parseFloat(data-hours-left || '0')`.
  3. Parse `policyHours` (số nguyên, mặc định 48) và `policyRate` (số thực, mặc định 100), định dạng `policyRateLabel` bỏ số 0 thập phân thừa.
  4. Gán `bookingId` vào `input[name="maDatLich"]`, xóa trắng `textarea[name="lyDoHuy"]`, gán text tóm tắt vào `[data-cancel-summary]`.
  5. Cập nhật `[data-cancel-policy-hint]`:
     - `hoursLeft >= policyHours && policyRate > 0`: `alert-success`, thông báo đủ điều kiện hoàn `policyRateLabel%` học phí sau khi Admin duyệt.
     - `hoursLeft >= policyHours && policyRate <= 0`: `alert-warning`, thông báo chính sách áp dụng hoàn 0%.
     - Ngược lại (`hoursLeft < policyHours`): `alert-warning`, thông báo hủy sát giờ dưới `policyHours` giờ sẽ hoàn 0đ (chờ Admin xác nhận).
- **Output & Nơi nhận Output:**
  - Cập nhật DOM trong `#cancelBookingModal`.
  - Khi học sinh bấm submit form trong modal, trình duyệt gửi `POST /Student/Tutors/RequestCancel` (kèm `__RequestVerificationToken`, `maDatLich`, `lyDoHuy`) tới `Student/TutorsController.RequestCancel` (dòng 76–88).

---

### 2.3. `initReviewModal()` (dòng 84–126)
- **Nhiệm vụ chính:** Điều khiển giao diện chọn 1–5 sao và nạp thông tin giáo viên/buổi học vào `#reviewBookingModal`.
- **Input & Nguồn cung cấp Input:**
  - DOM `#reviewBookingModal` tại `Areas/Student/Views/Tutors/Index.cshtml` (dòng 323–356).
  - Dữ liệu từ `event.relatedTarget` (`Tutors/Index.cshtml` dòng 272–280): `data-booking-id`, `data-teacher`, `data-subject`.
  - Sự kiện `click` trên các nút `[data-star-value]` (1..5).
- **Hàm con bên trong — `paintStars(val)` (dòng 98–107):**
  - Cập nhật `input[name="soSao"].value = String(val)`.
  - Tô màu từng nút sao (`v <= val` $\to$ `btn-warning text-dark`, `v > val` $\to$ `btn-outline-secondary`).
  - Hiển thị mô tả tương ứng từ map `labels` (`1` đến `5`) vào `[data-star-label]`.
- **Logic xử lý chi tiết:**
  - Gắn listener `click` cho từng nút `[data-star-value]` (dòng 109–113) gọi `paintStars(...)`.
  - Khi modal mở (`show.bs.modal`, dòng 115–125): điền `maDatLich`, xóa trắng `textarea[name="binhLuan"]`, cập nhật `[data-review-title]`, và mặc định `paintStars(5)`.
- **Output & Nơi nhận Output:**
  - Cập nhật DOM sao/nhãn/input ẩn trong `#reviewBookingModal`.
  - Khi submit form, gửi `POST /Student/Tutors/SubmitReview` (`maDatLich`, `soSao`, `binhLuan`) tới `Student/TutorsController.SubmitReview` (dòng 90–100).

---

### 2.4. `initEditSlotModal()` (dòng 128–145)
- **Nhiệm vụ chính:** Nạp dữ liệu ca rảnh hiện tại (bao gồm `RowVersionBase64` chống ghi đè đồng thời) vào `#editSlotModal` khi giáo viên bấm "Sửa".
- **Hàm con bên trong — `setVal(sel, val)` (dòng 134–137):** Tìm `modal.querySelector(sel)` và gán `el.value = val || ''`.
- **Input & Nguồn cung cấp Input:**
  - DOM `#editSlotModal` tại `Areas/Teacher/Views/Schedule/Index.cshtml` (dòng 161–203).
  - Nút mở modal (`Schedule/Index.cshtml` dòng 75–86) mang: `data-slot-id`, `data-subject-id`, `data-start-iso`, `data-end-iso`, `data-price`, `data-rowversion` (nguồn từ `SlotDto` qua `Teacher/ScheduleController.Index`).
- **Logic xử lý chi tiết:** Khi `show.bs.modal` kích hoạt, gán lần lượt 6 trường: `input[name="id"]`, `select[name="maMonHoc"]`, `input[name="thoiGianBatDau"]`, `input[name="thoiGianKetThuc"]`, `input[name="giaTien"]`, `input[name="rowVersionBase64"]`.
- **Output & Nơi nhận Output:** Điền giá trị vào form trong `#editSlotModal`; khi submit sẽ gửi `POST /Teacher/Schedule/Update` tới `Teacher/ScheduleController.Update` (dòng 35–45). *(Lưu ý: `initScheduleSlotTimeSync()` ở mục 2.9 cũng lắng nghe `show.bs.modal` trên `#editSlotModal` để cập nhật `durationMs` và preview khung giờ).*

---

### 2.5. `initCompleteSessionModal()` (dòng 147–160)
- **Nhiệm vụ chính:** Nạp mã phiên học và tóm tắt môn học/học sinh vào `#completeSessionModal` trên trang danh sách lớp 1-1 của giáo viên.
- **Input & Nguồn cung cấp Input:**
  - DOM `#completeSessionModal` tại `Areas/Teacher/Views/Classrooms/Index.cshtml` (dòng 135–157).
  - Nút mở modal (`Classrooms/Index.cshtml` dòng 97–105): `data-session-id`, `data-subject`, `data-student` (từ `SessionDto`).
- **Logic xử lý chi tiết:** Khi `show.bs.modal` kích hoạt, điền `input[name="id"]`, xóa trắng `textarea[name="ghiChuBuoiHoc"]`, cập nhật `[data-complete-summary]`.
- **Output & Nơi nhận Output:** Cập nhật DOM modal; khi submit gửi `POST /Teacher/Classrooms/Complete` (`id`, `ghiChuBuoiHoc`) tới `Teacher/ClassroomsController.Complete` (dòng 27–34).

---

### 2.6. `initTeacherCancelModal()` (dòng 162–187)
- **Nhiệm vụ chính:** Xử lý 2 modal hủy buổi dạy của giáo viên (hoàn 100% học phí cho học sinh): một ở danh sách lớp (`#cancelTeacherModal`) và một ngay trong phòng dạy (`#cancelTeacherRoomModal`).
- **Input & Nguồn cung cấp Input:**
  - `#cancelTeacherModal` tại `Areas/Teacher/Views/Classrooms/Index.cshtml` (dòng 160–185), nút mở (dòng 85–93) truyền `data-booking-id`, `data-subject`, `data-student`.
  - `#cancelTeacherRoomModal` tại `Views/Classroom/TeacherRoom.cshtml` (dòng 363–389).
- **Logic xử lý chi tiết:**
  - Trên `#cancelTeacherModal`: lắng nghe `show.bs.modal`, điền `input[name="maDatLich"]`, xóa trắng `textarea[name="lyDoHuy"]`, gán tóm tắt vào `[data-teacher-cancel-summary]`.
  - Trên `#cancelTeacherRoomModal`: lắng nghe `show.bs.modal`, xóa trắng `textarea[name="lyDoHuy"]` (do `id` và `maDatLich` đã được render cố định bằng Razor).
- **Output & Nơi nhận Output:**
  - `#cancelTeacherModal` submit $\to$ `POST /Teacher/Classrooms/RequestCancel` (`Teacher/ClassroomsController.RequestCancel`, dòng 36–43).
  - `#cancelTeacherRoomModal` submit $\to$ `POST /Classroom/CancelByTeacher` (`ClassroomController.CancelByTeacher`, dòng 219–234, form có `data-bypass-leave-guard="true"`).

---

### 2.7. `initActiveClassroomLeaveGuard()` (dòng 189–338)
- **Nhiệm vụ chính:** Bảo vệ trạng thái hiện diện khi học sinh hoặc giáo viên đang **active trong phòng học 1-1**:
  1. Gửi nhịp tim `keep-alive` định kỳ 45 giây để báo cho server biết người dùng vẫn mở phòng.
  2. Chặn việc vô tình rời trang qua link/form thông thường để gửi `LeaveBeacon` (`mode=explicit`) trước khi chuyển trang.
  3. Gửi `navigator.sendBeacon` (`mode=unload`) khi đóng tab/tải lại/rời trang bất ngờ (`pagehide`).
  4. Cho phép các hành động chủ ý trong phòng (nút Tạm rời phòng, Kết thúc ca, Hủy buổi, Đăng xuất ở Navbar) bỏ qua guard nhờ `data-bypass-leave-guard="true"`.
- **Input & Nguồn cung cấp Input:**
  - Phần tử `[data-classroom-active="true"]` được render trong `Views/Classroom/StudentRoom.cshtml` (dòng 42–43) và `Views/Classroom/TeacherRoom.cshtml` (dòng 51–52) chỉ khi `!joinFailed && !DaHoanThanhNghiemThu && !SelfDaRoiPhong && !isBeforeOpenWindow`.
  - Attributes: `data-session-id` (`@Model.MaPhienHoc`), `data-leave-beacon-url` (`/Classroom/LeaveBeacon/{id}`), `data-keepalive-url` (`/Classroom/KeepAlive/{id}`).
  - Biến cờ toàn cục `window.__donetBypassLeaveGuard` (khởi tạo `false` ở dòng 198).
- **Chi tiết từng hàm con & event listener:**
  1. **`isBypassed()` (dòng 201–203):** Trả về `Boolean(window.__donetBypassLeaveGuard)`.
  2. **`setBypassed()` (dòng 205–207):** Đặt `window.__donetBypassLeaveGuard = true`.
  3. **`getToken()` (dòng 209–214):** Tìm AntiForgeryToken theo thứ tự ưu tiên selector: `#studentLeaveForm`, `#teacherLeaveForm`, `#classroomAutoLeaveForm`, `form[data-bypass-leave-guard="true"]`, hoặc bất kỳ `input[name="__RequestVerificationToken"]` đầu tiên trong DOM.
  4. **`buildBeaconFormData()` (dòng 216–222):** Tạo `FormData` chứa `__RequestVerificationToken` và `id` (`sessionId`).
  5. **`sendKeepAlive()` (dòng 224–232) & Timer (dòng 234–237):**
     - Nếu thiếu `keepAliveUrl` hoặc `isBypassed()` thì bỏ qua.
     - Gửi `fetch(keepAliveUrl, { method: 'POST', body: buildBeaconFormData(), keepalive: true, credentials: 'same-origin' })` tới `ClassroomController.KeepAlive(id)` (`POST /Classroom/KeepAlive/{id}`).
     - Gọi ngay lần đầu khi vào phòng (dòng 234) và lặp lại mỗi **45.000 ms (45 giây)** qua `window.setInterval(sendKeepAlive, 45000)` (dòng 236).
  6. **`window.addEventListener('pageshow', ...)` (dòng 239–245):** Nếu `event.persisted === true` (quay lại từ bfcache), reset `window.__donetBypassLeaveGuard = false`, `leaveRequestInFlight = false` và gọi ngay `sendKeepAlive()`.
  7. **`sendLeaveFetch(mode)` (dòng 247–261):**
     - Tạo URL `leaveBeaconUrl + ('?' hoặc '&') + 'mode=' + encodeURIComponent(mode || 'explicit')`.
     - Chạy `Promise.race` giữa `fetch(targetUrl, { method: 'POST', body: buildBeaconFormData(), keepalive: true, credentials: 'same-origin' })` tới `ClassroomController.LeaveBeacon` (`POST /Classroom/LeaveBeacon/{id}?mode=explicit`) và timeout `500ms` để tránh treo điều hướng nếu mạng chậm.
  8. **`form[data-bypass-leave-guard="true"]` submit listener (dòng 263–267):** Gọi `setBypassed()` để các form như `/Account/Logout` (`_Layout.cshtml` dòng 260), `#studentLeaveForm`, `#studentRejoinForm`, `#teacherLeaveForm`, `#teacherRejoinForm`, `#teacherCompleteForm`, `#cancelTeacherRoomForm` không bị Leave Guard gửi thêm beacon `unload`.
  9. **`document.addEventListener('click', ...)` (dòng 269–307):**
     - Bỏ qua nếu `isBypassed()`, `e.defaultPrevented`, không phải chuột trái (`e.button !== 0`) hoặc giữ phím bổ trợ (`ctrlKey/metaKey/shiftKey/altKey`).
     - Tìm `anchor = e.target.closest('a')`; bỏ qua link rỗng, `#`, `javascript:`, `target="_blank"` (ví dụ link mở Jitsi tab mới), hoặc `data-bs-toggle`.
     - Parse URL; nếu cùng origin, cùng pathname và cùng search (chỉ đổi hash hoặc tải lại chính nó không hash thì đặt `setBypassed()` và cho qua).
     - Với mọi link rời sang trang khác: `e.preventDefault()`, chống lặp bằng `leaveRequestInFlight`, gọi `setBypassed()`, gọi `sendLeaveFetch('explicit')` rồi trong `.finally(...)` mới chuyển `window.location.href = anchor.href`.
  10. **`document.addEventListener('submit', ...)` (dòng 309–327):**
      - Bỏ qua nếu không phải `<form>`, hoặc form có `data-bypass-leave-guard` (đặt `setBypassed()`), hoặc đã bypass, hoặc `target="_blank"`.
      - Chặn submit mặc định (`e.preventDefault()`), gọi `sendLeaveFetch('explicit')`, rồi trong `.finally(...)` gọi `HTMLFormElement.prototype.submit.call(form)`.
  11. **`window.addEventListener('pagehide', ...)` (dòng 329–337):**
      - Nếu chưa bypass (`!isBypassed()`), đặt `setBypassed()` và gọi `navigator.sendBeacon(leaveBeaconUrl + '?mode=unload', buildBeaconFormData())` tới `POST /Classroom/LeaveBeacon/{id}?mode=unload`.
- **Output & Nơi nhận Output:**
  - `POST /Classroom/KeepAlive/{id}` $\to$ `ClassroomController.KeepAlive` $\to$ `POST api/tutoring/sessions/{id}/keep-alive` (`TutoringService.KeepAliveSessionAsync`).
  - `POST /Classroom/LeaveBeacon/{id}?mode=explicit|unload` $\to$ `ClassroomController.LeaveBeacon` $\to$ `POST api/tutoring/sessions/{id}/leave?mode=...` (`TutoringService.LeaveSessionAsync`).

---

### 2.8. `initClassroomRealtimeSync()` (dòng 340–660)
- **Nhiệm vụ chính:** Đồng bộ trạng thái phòng học 1-1 theo thời gian thực cho cả 3 vai trò (`student`, `teacher`, `admin`), tự động mở phòng khi tới khung giờ `-15 phút`, cập nhật badge điểm danh, hiển thị banner & đồng hồ đếm ngược khi đối tác tạm rời phòng (30 phút đối với GV, 15 phút đối với HS) hoặc tạm mất kết nối, và tự reload trang khi chuyển pha trạng thái.
- **Input & Nguồn cung cấp Input:**
  - Container `[data-classroom-room="true"]` trong `StudentRoom.cshtml` (dòng 33–43), `TeacherRoom.cshtml` (dòng 42–52), `AdminRoom.cshtml` (dòng 28–32):
    - `data-session-id`, `data-room-role` (`'student'|'teacher'|'admin'`), `data-status-url` (`/Classroom/Status/{id}`), `data-self-left`, `data-is-completed`, `data-before-open`, `data-open-join-utc`.
  - Dữ liệu SSR ban đầu trong `#partnerLiveStatusBanner` (`data-partner-left`, `data-partner-leave-utc`).
  - Dữ liệu JSON trả về từ `GET /Classroom/Status/{id}` (`ClassroomController.Status`, dòng 102–149).
  - Custom Events: `donet:notification-refresh` (từ `_Layout.cshtml` SSE) và `donet:room-force-sync` (từ script đếm ngược của chính `StudentRoom.cshtml` / `TeacherRoom.cshtml`).
- **Thoát sớm (dòng 351):** Nếu thiếu `sessionId`, thiếu `statusUrl`, hoặc `initialCompleted === true` (`data-is-completed="true"`) thì không chạy polling.
- **Chi tiết các hàm con & luồng xử lý:**
  1. **`navigateSelfRefresh()` (dòng 361–366):** Nếu chưa reloading thì đặt `reloading = true`, `window.__donetBypassLeaveGuard = true` (để không bắn beacon rời phòng khi tự refresh), và gọi `window.location.replace('/Classroom/Room/' + sessionId)`.
  2. **Tự động mở phòng trước giờ học (`isBeforeOpen && openJoinIso`, dòng 368–395):**
     - Dùng `window.sessionStorage` key `'donet:open-reload:' + sessionId` đếm số lần reload tự động (tối đa `attempts < 2` để tránh vòng lặp vô hạn nếu đồng hồ client lệch với server).
     - Tính `targetMs = Math.max(openMs + 2000, attempts > 0 ? Date.now() + 3000 : 0)`.
     - Lập `setInterval` mỗi 1000ms: khi `Date.now() >= targetMs` thì dừng timer, tăng counter trong `sessionStorage` và gọi `navigateSelfRefresh()`.
     - Khi đã vào khung mở phòng (`!isBeforeOpen`), xóa key `sessionStorage` (dòng 391–395).
  3. **`applyBadgeState(el, isLeft, isDisconnected, joinedText)` (dòng 397–412):** Cập nhật `#teacherAttendanceBadge` và `#studentAttendanceBadge` theo 4 trạng thái: `Tạm rời phòng` (vàng), `Tạm mất kết nối` (vàng), `joinedText` (xanh lá nếu khác `'Chưa điểm danh'`), hoặc `Chưa điểm danh` (xám).
  4. **`applyAdminLeaveBadge(el, isLeft, isDisconnected)` (dòng 414–426):** Cập nhật `#adminTeacherLeaveBadge` và `#adminStudentLeaveBadge` trên `AdminRoom.cshtml`: `Đang tạm rời phòng`, `Tạm mất kết nối`, hoặc `Bình thường`.
  5. **`stopPartnerCountdown()` (dòng 428–433), `updatePartnerCountdownText()` (dòng 435–448), `startPartnerCountdown()` (dòng 450–459):**
     - Tính `diffSec = Math.max(0, Math.floor((partnerDeadlineMs - Date.now()) / 1000))`, định dạng `MM:SS` và gán vào `partnerDetailEl.textContent = partnerMsgPrefix + ' Thời gian còn lại: ' + mins + ':' + secs`.
     - Khi `diffSec <= 0`: dừng timer, và nếu chưa gửi sync mốc 0 (`!partnerZeroSyncSent`), đặt cờ `partnerZeroSyncSent = true` và gọi `window.setTimeout(syncStatus, 1000)` để đồng bộ trạng thái đóng ca tự động từ server.
  6. **`initPartnerBannerFromSsr()` (dòng 461–478):**
     - Bỏ qua nếu `role === 'admin'`.
     - Đọc `#partnerLiveStatusBanner` (`data-partner-left`, `data-partner-leave-utc`). Nếu đối tác đang tạm rời phòng ngay từ SSR, tính `partnerDeadlineMs = parsedLeft + limitMins * 60 * 1000` (`limitMins = 30` cho `student` chờ GV; `15` cho `teacher` chờ HS) và gọi `startPartnerCountdown()`.
  7. **`renderPartnerBanner(data)` (dòng 480–544):**
     - Đọc `giaoVienDaRoiPhong` / `hocSinhDaRoiPhong`, `giaoVienTamMatKetNoi` / `hocSinhTamMatKetNoi`, `thoiGianRoiPhongGiaoVien` / `thoiGianRoiPhongHocSinh` tùy theo `role`.
     - Xóa sạch node con cũ của `#partnerLiveStatusBanner` (`while (banner.firstChild) banner.removeChild(banner.firstChild)`).
     - Nếu đối tác không rời phòng và không mất kết nối: ẩn banner (`d-none`), dừng countdown, reset trạng thái.
     - Nếu `partnerLeft`: hiển thị tiêu đề tương ứng, tính lại `partnerDeadlineMs`, reset `partnerZeroSyncSent = false` nếu deadline đổi, tạo DOM `div` an toàn bằng `createElement` + `textContent` và chạy `startPartnerCountdown()`.
     - Nếu chỉ `partnerDisconnected`: dừng countdown, hiển thị thông báo tạm mất kết nối và đang chờ mở lại phòng.
  8. **`async syncStatus()` (dòng 546–653):**
     - Gọi `fetch(statusUrl, { cache: 'no-store', credentials: 'same-origin', headers: { 'Accept': 'application/json' } })` tới `ClassroomController.Status`.
     - Nếu HTTP `401` hoặc `res.redirected` về `/Account/Login`: dừng `statusPollTimer` và countdown, đặt `reloading = true`, bật `window.__donetBypassLeaveGuard = true`, gọi `window.showToast(...)` (nếu có), sau 1200ms chuyển hướng về `/Admin/Account/Login` (nếu admin) hoặc `/Account/Login`.
     - Nếu HTTP `400`, `404`, `409`: nếu không phải `admin`, gọi `navigateSelfRefresh()`.
     - Kiểm tra `res.ok`, `content-type` là `application/json`, `data && data.ok`.
     - **Kiểm tra chuyển pha trạng thái (dòng 588–591):** Nếu `role !== 'admin'` và (`Boolean(data.daHoanThanhNghiemThu) !== initialCompleted || selfLeftNow !== initialSelfLeft`) $\to$ gọi `navigateSelfRefresh()` để server render lại toàn bộ view (ví dụ chuyển sang màn hình Tạm rời phòng hoặc Đã hoàn thành).
     - Cập nhật `#teacherAttendanceBadge`, `#studentAttendanceBadge`, `#sessionHeaderStatusBadge` (nếu `admin` thì ưu tiên hiển thị trạng thái tạm rời của GV/HS).
     - Nếu `role === 'admin'` (dòng 625–649): cập nhật `#adminTeacherLeaveBadge`, `#adminStudentLeaveBadge`, `#adminBookingStatusText`, `#adminCompletedText`; nếu `data.daHoanThanhNghiemThu` thì dừng `statusPollTimer`.
     - Nếu không phải `admin`: gọi `renderPartnerBanner(data)`.
  9. **Kích hoạt & lắng nghe sự kiện (dòng 655–659):**
     - Gọi `initPartnerBannerFromSsr()`.
     - `window.addEventListener('donet:notification-refresh', syncStatus)`
     - `window.addEventListener('donet:room-force-sync', syncStatus)`
     - `statusPollTimer = window.setInterval(syncStatus, 4000)` (poll mỗi 4 giây) và `window.setTimeout(syncStatus, 800)` (sync sớm sau khi vào phòng 0.8 giây).
- **Output & Nơi nhận Output:**
  - `GET /Classroom/Status/{id}` $\to$ `ClassroomController.Status` $\to$ `GET api/tutoring/sessions/{id}`.
  - Cập nhật trực tiếp các badge, text, banner cảnh báo & bộ đếm ngược trên DOM phòng học, hoặc điều hướng `window.location.replace('/Classroom/Room/' + sessionId)` / trang Login.

---

### 2.9. `initScheduleSlotTimeSync()` (dòng 662–835)
- **Nhiệm vụ chính:** Tự động đồng bộ thời gian kết thúc theo thời lượng khi giáo viên thay đổi thời gian bắt đầu trong modal Mở ca (`#addSlotModal`) và Sửa ca (`#editSlotModal`), đồng thời hiển thị chuỗi preview khung giờ chuẩn 24h tiếng Việt (Sáng/Chiều/Tối) và tự điền giờ mặc định theo múi giờ Việt Nam (UTC+7).
- **Các hàm helper nội bộ (dòng 663–730):**
  - `pad2(num)` (dòng 663–665): đệm `'0'` cho đủ 2 chữ số.
  - `parseLocalDateTime(value)` (dòng 667–679): parse chuỗi `YYYY-MM-DDTHH:mm(:ss)?` từ `<input type="datetime-local">` thành đối tượng `Date` local.
  - `formatIsoLocal(dt)` (dòng 681–689): format `Date` thành `YYYY-MM-DDTHH:mm` để gán lại vào `<input type="datetime-local">`.
  - `getDayPeriod(dt)` (dòng 691–696): `< 12` $\to$ `'Sáng'`, `< 18` $\to$ `'Chiều'`, ngược lại `'Tối'`.
  - `formatVn24h(dt)` (dòng 698–707): format `dd/MM/yyyy · {Buổi} HH:mm`.
  - `formatSessionRangePreview(startDt, endDt)` (dòng 709–730): nếu cùng ngày thì gộp gọn ngày (`dd/MM/yyyy · Sáng 09:00 – 10:30` hoặc `Sáng 11:00 – Chiều 12:30`), nếu khác ngày thì ghép `formatVn24h(startDt) – formatVn24h(endDt)`.
- **Vòng lặp khởi tạo cho `['addSlotModal', 'editSlotModal']` (dòng 732–834):**
  - **Input & Nguồn:** `#addSlotModal` (`Schedule/Index.cshtml` dòng 113–158) và `#editSlotModal` (dòng 161–203), các input `thoiGianBatDau`, `thoiGianKetThuc`, phần tử `[data-slot-sync-preview]` hoặc `[data-schedule-preview]` (tự tạo `div.form-text` nếu chưa có). Hằng số `DEFAULT_DURATION_MS = 90 * 60 * 1000` (90 phút).
  - **Các hàm xử lý bên trong từng modal:**
    - `updateDurationFromInputs()` (dòng 754–762): cập nhật `durationMs = endDt - startDt` nếu hợp lệ; riêng `#addSlotModal` fallback về 90 phút nếu không hợp lệ.
    - `updatePreview()` (dòng 764–773): ghi `'Khung giờ: ' + formatSessionRangePreview(startDt, endDt)` vào `previewEl`.
    - `syncEndTimeFromStart(force)` (dòng 775–790): khi `startInput` đổi giá trị (hoặc `force = true`), tính `endDt = startDt + effectiveDuration`, gán `endInput.value = formatIsoLocal(endDt)` và gọi `updatePreview()`.
  - **Event listeners:**
    - `input` và `change` trên `startInput` (dòng 792–795): gọi `syncEndTimeFromStart(false)`.
    - `input` và `change` trên `endInput` (dòng 796–799): gọi `updateDurationFromInputs()` và `updatePreview()`.
    - `show.bs.modal` trên `#addSlotModal` (dòng 802–817): đặt `durationMs = 90 phút`; nếu `startInput` có `data-auto-default-start="true"`, tính giờ hiện tại theo múi giờ Việt Nam `vnOffsetMs = (420 + new Date().getTimezoneOffset()) * 60 * 1000`, cộng thêm 30 phút (`freshStart`), làm tròn giây/ms về 0, gán `freshEnd = freshStart + 90 phút`, cập nhật 2 input và gọi `updatePreview()`. Ngược lại gọi `syncEndTimeFromStart(true)`.
    - `show.bs.modal` trên `#editSlotModal` (dòng 818–831): đọc `data-start-iso` và `data-end-iso` từ nút bấm `event.relatedTarget` (phòng trường hợp listener này chạy trước/sau `initEditSlotModal`), cập nhật `lastStartValue`, gọi `updateDurationFromInputs()` và `updatePreview()`.
- **Output & Nơi nhận Output:** Cập nhật trực tiếp giá trị `<input name="thoiGianBatDau">`, `<input name="thoiGianKetThuc">` và nhãn preview trên DOM; khi giáo viên submit form sẽ gửi tới `POST /Teacher/Schedule/Create` hoặc `POST /Teacher/Schedule/Update`.

---

### 2.10. Điểm khởi chạy `DOMContentLoaded` của `tv4-tutoring.js` (dòng 837–847)
- Khi cây DOM tải xong, lần lượt gọi tất cả 9 hàm khởi tạo theo thứ tự:
  `initDoubleSubmitGuards()`, `initCancelModal()`, `initReviewModal()`, `initEditSlotModal()`, `initCompleteSessionModal()`, `initTeacherCancelModal()`, `initActiveClassroomLeaveGuard()`, `initClassroomRealtimeSync()`, `initScheduleSlotTimeSync()`.

---

## 3. PHÂN TÍCH CHI TIẾT `DONET_Academy.Web\wwwroot\js\modules\tv4-community.js`

Tổng số dòng: **134 dòng**. Bọc trong IIFE `(function () { ... })()` (dòng 5–134). Đọc cờ `prefersReducedMotion` từ `window.matchMedia('(prefers-reduced-motion: reduce)').matches` (dòng 6).

### 3.1. `pulseScore(el)` (dòng 8–15)
- **Nhiệm vụ chính:** Tạo hiệu ứng phóng nhẹ (`scale(1.16)` trong 160ms với easing `cubic-bezier(0.16, 1, 0.3, 1)`) cho số điểm vote sau khi cập nhật thành công.
- **Input:** `el` (phần tử `[data-vote-score]` trong khối `[data-vote-box]`).
- **Logic xử lý:** Nếu `!el || prefersReducedMotion` thì thoát ngay (tuân thủ `prefers-reduced-motion`). Ngược lại gán CSS `transition` + `transform = 'scale(1.16)'`, sau 160ms (`window.setTimeout`) trả về `scale(1)`.
- **Output:** Cập nhật inline style animation trên DOM `el`.

---

### 3.2. `initVoteButtons()` (dòng 17–75)
- **Nhiệm vụ chính:** Xử lý AJAX bình chọn bài viết (+1 / -1, mỗi người 1 phiếu, bấm lại cùng nút để bỏ phiếu hoặc đổi chiều phiếu) không cần tải lại trang.
- **Input & Nguồn cung cấp Input:**
  - Mọi button có `[data-vote-post-id]` tại `Areas/Student/Views/Community/Index.cshtml` (dòng 59–73) và `Details.cshtml` (dòng 20–32).
  - Attributes: `data-vote-post-id` (`@p.MaBaiDang` / `@Model.MaBaiDang`), `data-vote-value` (`"1"` hoặc `"-1"`).
  - Yêu cầu `window.DonetApi` (từ `api-helper.js`) và AntiForgeryToken trong DOM (được cung cấp qua `<form class="d-none" id="communityAntiforgeryForm">@Html.AntiForgeryToken()</form>` ở `Index.cshtml` dòng 21 và `Details.cshtml` dòng 14).
- **Logic xử lý chi tiết:**
  1. Gắn `click` listener async cho từng nút `[data-vote-post-id]`.
  2. Kiểm tra `window.DonetApi`, lấy `postId`, `value` (`parseInt(..., 10)`), tìm khung cha `box = btn.closest('[data-vote-box]')`.
  3. Chống bấm liên tiếp: nếu `box.dataset.voting === 'true'` thì thoát; ngược lại đặt `box.dataset.voting = 'true'` và disable toàn bộ `button` trong `box`.
  4. Gọi `await window.DonetApi.post('/Student/Community/Vote/' + postId, { diemVote: value }, { toastOnError: false })`.
  5. Nếu `res.status === 401`: hiển thị thông báo hết phiên đăng nhập bằng `window.showToast(..., 'error')` (fallback `window.alert`).
  6. Nếu `!res.ok || !res.data`: hiển thị lỗi qua `window.showToast(errMsg, 'error')`.
  7. Khi thành công (`res.data` là `VoteResultDto` gồm `diemVote`, `userVote`):
     - Cập nhật `[data-vote-score].textContent = String(res.data.diemVote)` và gọi `pulseScore(scoreEl)`.
     - Cập nhật class cho nút `+1` (`[data-vote-value="1"]` $\to$ `btn-warning text-dark` nếu `userVote === 1`, ngược lại `btn-outline-secondary`) và nút `-1` (`[data-vote-value="-1"]` $\to$ `btn-danger text-white` nếu `userVote === -1`, ngược lại `btn-outline-secondary`).
  8. Trong `finally`: xóa `box.dataset.voting` và mở khóa tất cả button trong `box`.
- **Output & Nơi nhận Output:**
  - Gửi `POST /Student/Community/Vote/{id}` với body JSON `{ diemVote }` + header `RequestVerificationToken` tới `Student/CommunityController.Vote` (dòng 93–100) $\to$ chuyển tiếp `POST api/community/posts/{id}/vote` ở Backend.
  - Cập nhật DOM điểm số và trạng thái nút `+1/-1` hoặc hiển thị Toast lỗi.

---

### 3.3. `initReportModal()` (dòng 77–92)
- **Nhiệm vụ chính:** Nạp loại đối tượng (`BaiDang` hoặc `BinhLuan`), mã đối tượng và nhãn hiển thị vào modal `#reportViolationModal`.
- **Input & Nguồn cung cấp Input:**
  - DOM `#reportViolationModal` tại `Community/Index.cshtml` (dòng 168–191) và `Community/Details.cshtml` (dòng 165–189).
  - Nút mở modal mang: `data-target-type` (`BaiDang` hoặc `BinhLuan`), `data-target-id`, `data-target-label`.
- **Logic xử lý chi tiết:** Khi sự kiện `show.bs.modal` xảy ra, lấy `event.relatedTarget` để điền vào `input[name="loaiDoiTuong"]` (mặc định `'BaiDang'`), `input[name="maDoiTuong"]`, xóa trắng `textarea[name="lyDo"]`, và gán text vào `[data-report-target-label]` (mặc định `'Nội dung cộng đồng'`).
- **Output & Nơi nhận Output:** Cập nhật DOM modal; khi submit sẽ gửi `POST /Student/Community/Report` (`loaiDoiTuong`, `maDoiTuong`, `lyDo`, và optional `returnPostId`) tới `Student/CommunityController.Report` (dòng 102–112).

---

### 3.4. `initSubmitOnce()` (dòng 94–127)
- **Nhiệm vụ chính:** Chống double-submit cho các form trên trang Cộng đồng (tạo bài, sửa bài, xóa bài, thêm bình luận, xóa bình luận, gửi báo cáo).
- **Hàm con bên trong — `resetSubmittedForms()` (dòng 95–105):** Tương tự `tv4-tutoring.js`, xóa `form.dataset.donetSubmitting`, bật lại các nút submit và khôi phục `btn.dataset.originalText`.
- **Logic xử lý:**
  - Gắn `submit` listener cho mọi `form[data-donet-submit-once="true"]` (dòng 107–122): nếu đã đang submit thì `e.preventDefault()`, ngược lại khóa nút đầu tiên và đổi text sang `btn.getAttribute('data-loading-text') || 'Đang xử lý...'`.
  - Lắng nghe `window.addEventListener('pageshow', ...)` (dòng 124–126) để gọi `resetSubmittedForms()`.
- **Output & Nơi nhận Output:** Cập nhật DOM nút/form và điều phối POST tới các Action trong `Student/CommunityController` (`Create`, `Edit`, `Delete`, `AddComment`, `DeleteComment`, `Report`).

---

### 3.5. Điểm khởi chạy `DOMContentLoaded` của `tv4-community.js` (dòng 129–133)
- Gọi lần lượt `initVoteButtons()`, `initReportModal()`, `initSubmitOnce()`.

---

## 4. PHÂN TÍCH CHI TIẾT `DONET_Academy.Web\wwwroot\js\site.js` & CÁC SCRIPT HỆ THỐNG BỔ TRỢ

Tổng số dòng của `site.js`: **340 dòng**. Toàn bộ file được bao bọc trong `document.addEventListener('DOMContentLoaded', function () { ... })` (dòng 6–340). Tệp này được nạp trên **tất cả các trang** của hệ thống thông qua `_Layout.cshtml` và `_AdminLayout.cshtml`.

### Bảng phân loại phạm vi dùng chung trong `site.js`
| Hàm / Khối xử lý | Dòng | Phạm vi sử dụng |
|---|---|---|
| `window.openModal(modalId)` | 10–27 | **Dùng chung toàn site (TV1–TV5)** — đặc biệt dùng tại `Admin/Users`, `Admin/TeacherVerifications`, `Admin/Payouts`, `Student/Wallet`, `Teacher/Wallet`, `Home/Pricing`, Auth Modal |
| `window.closeModal(modalId)` | 29–46 | **Dùng chung toàn site (TV1–TV5)** |
| `document.addEventListener('show.bs.modal', ...)` | 50–55 | **Dùng chung toàn site (TV1–TV5)** — trực tiếp bảo vệ mọi modal TV4 (`#cancelBookingModal`, `#reviewBookingModal`, `#addSlotModal`, `#editSlotModal`, `#completeSessionModal`, `#cancelTeacherModal`, `#cancelTeacherRoomModal`, `#createPostModal`, `#editPostModal`, `#reportViolationModal`) khỏi lỗi bị che sau `.modal-backdrop` |
| `document.addEventListener('hidden.bs.modal', ...)` | 58–65 | **Dùng chung toàn site (TV1–TV5)** |
| `window.showToast(message, type)` | 68–109 | **Dùng chung toàn site (TV1–TV5)** — được gọi bởi `api-helper.js`, `tv4-tutoring.js`, `tv4-community.js`, `tv2-courses.js`, `tv2-ai-tutor.js`, `tv3-study.js`, và các View TV1/TV5 |
| `fillSelectOptions`, `loadAuthRegistrationOptions`, `openAuthModal`, `closeAuthModal`, `switchAuthMode`, `switchAuthRole` | 115–227 | **TV1** (Auth Modal `_AuthModal.cshtml` & trang `Home/Index`, `Home/Pricing`) |
| Khối Bé Chim Header Capsule (`authMascotCapsule`) | 231–289 | **Dùng chung toàn site** qua `_Layout.cshtml` |
| Khối Hoạt ảnh 2D SVG Rigging (`.oriole-rig-container`) | 291–324 | **Dùng chung toàn site** (Header Capsule & Hero Banner) |
| Khối Click Bé Chim Hero (`.oriole-rig-hero`) | 327–339 | **TV2** (từ `Home/Index.cshtml` điều hướng tới `/Student/AiTutor`) |

### Phân tích từng hàm trong `site.js`

#### 4.1. `window.openModal(modalId)` (dòng 10–27) — *Dùng chung TV1–TV5*
- **Nhiệm vụ chính:** Mở modal theo `id`, đảm bảo modal luôn là con trực tiếp của `document.body` để không bị kẹt stacking context dưới `.modal-backdrop`.
- **Input:** `modalId` (string, ví dụ `'donetAuthModal'`, `'topupModal'`, v.v.).
- **Logic xử lý:** Tìm `document.getElementById(modalId)`. Nếu `modal.parentElement !== document.body`, di chuyển `document.body.appendChild(modal)`. Nếu có `bootstrap.Modal`, gọi `bootstrap.Modal.getOrCreateInstance(modal).show()`; nếu không có Bootstrap JS, fallback thêm class `show`, `display: block`, `body.style.overflow = 'hidden'`.
- **Output:** Hiển thị modal trên DOM.

#### 4.2. `window.closeModal(modalId)` (dòng 29–46) — *Dùng chung TV1–TV5*
- **Nhiệm vụ chính:** Đóng modal theo `id`.
- **Input:** `modalId` (string).
- **Logic xử lý:** Nếu có `bootstrap.Modal`, lấy `bootstrap.Modal.getInstance(modal)` và gọi `.hide()`, ngược lại ẩn qua class/style; nếu không có Bootstrap thì khôi phục `body.style.overflow = 'auto'`.
- **Output:** Ẩn modal trên DOM.

#### 4.3. Global Bootstrap Modal Listeners: `show.bs.modal` (dòng 50–55) & `hidden.bs.modal` (dòng 58–65) — *Dùng chung TV1–TV5*
- **Nhiệm vụ chính:**
  - `show.bs.modal` (dòng 50–55): Tự động đưa mọi Bootstrap 5 Modal (kể cả mở bằng thuộc tính `data-bs-toggle="modal"` như toàn bộ các modal của TV4) lên trực tiếp dưới `document.body`, tránh lỗi kẹt `z-index` sau `.modal-backdrop` (1050).
  - `hidden.bs.modal` (dòng 58–65): Khi không còn `.modal.show` nào đang mở, xóa hết `.modal-backdrop`, bỏ class `modal-open`, reset `body.style.overflow = ''` và `paddingRight = ''`.
- **Input & Output:** Lắng nghe sự kiện Bootstrap 5 trên `document`, thao tác trực tiếp DOM `document.body`.

#### 4.4. `window.showToast(message, type = 'success')` (dòng 68–109) — *Dùng chung TV1–TV5*
- **Nhiệm vụ chính:** Hiển thị thông báo nổi (toast) ở góc dưới bên phải màn hình với animation mượt (trượt lên + scale từ `0.96` $\to$ `1`).
- **Input:** `message` (string), `type` (`'success' | 'error' | 'danger' | 'info'/khác`).
- **Logic xử lý:**
  1. Tìm hoặc tạo `#donet-toast-container` gắn vào `document.body` (`z-index: 99999`).
  2. Tạo phần tử `div`, chọn màu viền trái: `#10B981` (`success`), `#EF4444` (`error`/`danger`), `#FA7E0A` (các loại khác).
  3. Gán nội dung bằng `span.textContent = message` (an toàn XSS).
  4. Dùng `requestAnimationFrame` chuyển `transform: translateY(0) scale(1)` và `opacity: 1`.
  5. Sau `3800ms` chạy animation ẩn xuống rồi `toast.remove()` sau `300ms`.
- **Output:** Tạo/hủy toast DOM trong `#donet-toast-container`. Được `tv4-tutoring.js` (dòng 562–564), `tv4-community.js` (dòng 35–46), `api-helper.js` (dòng 38–63) gọi trực tiếp.

#### 4.5. Nhóm hàm Auth Modal (TV1, dòng 111–227)
- `fillSelectOptions(selectId, items, placeholder)` (dòng 115–129): Xóa và nạp `<option>` từ mảng `{ id/Id, name/Name }` vào thẻ `<select>`.
- `window.loadAuthRegistrationOptions()` (dòng 131–149): Dùng biến cờ `authOptionsLoaded` và `authOptionsLoading` để lazy-load duy nhất 1 lần từ `GET /Account/RegistrationOptions` (`AccountController.RegistrationOptions`, có `IMemoryCache` 5 phút), điền 3 dropdown `#regStudentGrade`, `#regStudentCombination`, `#regTeacherSubject`.
- `window.openAuthModal(mode = 'login')` (dòng 151–157): Gọi `switchAuthMode(mode)`, nếu `mode === 'register'` gọi `loadAuthRegistrationOptions()`, rồi gọi `openModal('donetAuthModal')`.
- `window.closeAuthModal()` (dòng 159–161): Gọi `closeModal('donetAuthModal')`.
- `window.switchAuthMode(mode)` (dòng 163–197): Chuyển tab Đăng nhập / Đăng ký trên `.auth-mode-segmented`, hiện `#authLoginForm` hoặc `#authRegisterStudentForm` / `#authRegisterTeacherForm` tùy theo tab role đang active (`#roleTabTeacher`).
- `window.switchAuthRole(role)` (dòng 199–227): Đổi placeholder `#loginUsername` và chuyển đổi giữa form đăng ký Học sinh / Giáo viên nếu đang ở chế độ Đăng ký.

#### 4.6. Khối Bé Chim Header Capsule (dòng 231–289) — *Dùng chung toàn site via `_Layout.cshtml`*
- **Input & DOM:** `#authMascotCapsule`, `#mascotHeaderAvatar`, `#mascotBubble`, `sessionStorage` keys `'mascot_interacted'` và `'mascot_user_logged'`.
- **Logic xử lý:**
  - Nếu chưa tương tác và chưa đăng nhập, chạy `setInterval` mỗi `5500ms` luân phiên 3 câu thoại trong `#mascotBubble` (fade opacity 250ms).
  - `mouseenter` trên `authCapsule`: ẩn `#mascotBubble` (`bubble-hidden`).
  - `click` trên `mascotTrigger`: dừng propagation, lưu `sessionStorage.setItem('mascot_interacted', 'true')`, ẩn bong bóng, toggle class `is-docked` trên `authCapsule`.
  - `document click`: nếu click ngoài `authCapsule` thì gỡ class `is-docked`.

#### 4.7. Khối Hoạt ảnh 2D SVG Rigging `.oriole-rig-container` & Hero Click (dòng 291–339)
- **`.oriole-rig-container` (dòng 292–324, dùng chung toàn site):** Thêm `oriole-body-bounce`, lặp mỗi `6000ms` bật/tắt nhún nhảy ngẫu nhiên khi không hover/click; `mouseenter` chọn ngẫu nhiên `mascot-waving` hoặc `mascot-shy`; `mouseleave` khôi phục `oriole-body-bounce`.
- **`.oriole-hero-wrapper .oriole-rig-hero` click (dòng 327–339, Trang chủ):** Gắn `oriole-fly-zoom`, gọi `showToast(..., 'info')`, sau `700ms` chuyển hướng `window.location.href = '/Student/AiTutor'` (TV2).

---

### 4.8. Các Script nội tuyến liên quan trực tiếp TV4 (trong `_Layout.cshtml` & Room Views)

Lưu ý kiến trúc: Các cơ chế **Notification SSE**, **Refresh Wallet**, **Logout Bypass**, và **Leave Countdown / 96% Unlock** không nằm trong `site.js` mà được nhúng trực tiếp bằng Razor `<script>` trong `_Layout.cshtml`, `StudentRoom.cshtml` và `TeacherRoom.cshtml` để phối hợp với `tv4-tutoring.js`:

1. **Notification SSE + Refresh Badge + Refresh Wallet (`Views/Shared/_Layout.cshtml`, dòng 312–355 — chỉ render khi `isAuthenticatedUser`):**
   - `async function refreshTv1Count()` (dòng 315–328): `fetch('/Account/NotificationCount', { cache: 'no-store' })` $\to$ cập nhật `#tv1Unread` và toggle class `d-none`.
   - `async function refreshDonetWallet()` (dòng 329–341): `fetch('/Account/WalletBalance', { cache: 'no-store' })` $\to$ nếu `d.ok && typeof d.soDuKhaDung === 'number'` thì cập nhật `#donetNavWallet.textContent = 'Ví: ' + Math.round(d.soDuKhaDung).toLocaleString('vi-VN') + ' đ'`. (Giúp số dư ví trên Navbar tự cập nhật ngay khi đặt lịch, hủy hoàn tiền hoặc quyết toán buổi học!).
   - Polling dự phòng: `setInterval(refreshTv1Count, 30000)` (dòng 344).
   - **SSE Stream (dòng 345–353):** Mở `new EventSource('/Account/NotificationStream')` tới `NotificationStreamController.Get()`. Mỗi khi có message từ SSE (`stream.onmessage`):
     - Gọi `refreshTv1Count()`
     - Gọi `refreshDonetWallet()`
     - Phát sự kiện toàn cục `window.dispatchEvent(new CustomEvent('donet:notification-refresh'))` — sự kiện này được `tv4-tutoring.js` dòng 656 lắng nghe để kích hoạt ngay `syncStatus()` trong phòng học 1-1!
   - Đóng kết nối SSE khi rời trang: `window.addEventListener('pagehide', () => stream.close(), { once: true })` (dòng 352).

2. **Logout Bypass Leave Guard (`Views/Shared/_Layout.cshtml`, dòng 260–264):**
   - Form đăng xuất `action="/Account/Logout"` gắn thuộc tính `data-bypass-leave-guard="true"`. Nhờ vậy, khi người dùng bấm "Đăng Xuất" trong lúc đang mở phòng học 1-1, `tv4-tutoring.js` (dòng 263–267 & 312–315) sẽ bật `window.__donetBypassLeaveGuard = true` để không gửi nhầm `LeaveBeacon?mode=unload`, nhường Backend `AuthController.Logout` gọi trực tiếp `ITutoringService.HandleUserLoggedOutAsync`.

3. **Đồng hồ đếm ngược tự rời phòng 15 phút / 30 phút & phát `donet:room-force-sync`:**
   - `Views/Classroom/StudentRoom.cshtml` (dòng 356–390): Đọc `data-deadline-utc` từ `#studentLeaveCountdown`, chạy `tick()` mỗi 1000ms hiển thị `MM:SS`. Khi `diffSec <= 0`, hiển thị `'00:00 (Hết hạn 15 phút)'` và sau 1500ms phát `window.dispatchEvent(new CustomEvent('donet:room-force-sync'))` để `tv4-tutoring.js` dòng 657 gọi `syncStatus()`.
   - `Views/Classroom/TeacherRoom.cshtml` (dòng 396–430): Cơ chế tương tự trên `#teacherLeaveCountdown` với hạn 30 phút (`'00:00 (Hết hạn 30 phút)'`).

4. **Tự động mở khóa nút Kết thúc ca sau 96% thời lượng (`Views/Classroom/TeacherRoom.cshtml`, dòng 434–460):**
   - Hàm `checkUnlock()` (dòng 444–454) kiểm tra mỗi `5000ms`: khi `data-teacher-joined="true"` và `Date.now() >= unlockMs` (lấy từ `data-unlock-utc` của `#teacherCompleteBox`), gỡ `d-none` khỏi `#teacherCompleteBox` và ẩn `#teacherEarlyNotice`.

---

## 5. PHÂN TÍCH CHI TIẾT `DONET_Academy.Web\wwwroot\js\modules\api-helper.js`

Tổng số dòng: **75 dòng**. Định nghĩa `window.DonetApi` theo mẫu IIFE (dòng 6–75), **dùng chung cho toàn bộ TV1–TV5** (được gọi trực tiếp bởi `tv4-community.js`, `tv2-courses.js`, `tv2-ai-tutor.js`, `tv3-study.js`) để gọi AJAX vào các Frontend MVC Actions.

### 5.1. `getAntiForgeryToken(root = document)` (dòng 7–10)
- **Nhiệm vụ chính:** Trích xuất giá trị Anti-Forgery Token đầu tiên trong phạm vi `root` (mặc định là `document`).
- **Input:** `root` (DOM Node, mặc định `document`).
- **Logic xử lý:** Truy vấn `root.querySelector('input[name="__RequestVerificationToken"]')`.
- **Output:** Chuỗi token nếu tìm thấy, hoặc chuỗi rỗng `''`.

### 5.2. `async request(method, url, payload = null, options = {})` (dòng 12–66)
- **Nhiệm vụ chính:** Thực thi `fetch` tới Frontend BFF endpoint kèm Anti-Forgery Token, xử lý thống nhất JSON, lỗi 401/redirect Login, lỗi HTTP và lỗi mạng, đồng thời tự bật Toast báo lỗi (nếu không tắt).
- **Input & Nguồn cung cấp Input:**
  - `method`: `'GET' | 'POST' | 'PUT' | 'DELETE'`
  - `url`: Đường dẫn tương đối tới Web Controller (ví dụ `/Student/Community/Vote/{postId}` từ `tv4-community.js`).
  - `payload`: Object dữ liệu JSON (mặc định `null`).
  - `options`: `{ headers, token, toastOnError }` (`toastOnError` mặc định khác `false` sẽ tự gọi `window.showToast`).
- **Logic xử lý chi tiết:**
  1. Khởi tạo `headers = { 'Accept': 'application/json', ...(options.headers || {}) }`.
  2. Lấy `token = options.token || getAntiForgeryToken()`; nếu có token và `method !== 'GET'`, gắn `headers['RequestVerificationToken'] = token`.
  3. Tạo `fetchOpts = { method, headers, credentials: 'same-origin' }`. Nếu `payload !== null && method !== 'GET'`, thêm `'Content-Type': 'application/json'` và `body: JSON.stringify(payload)`.
  4. Thực hiện `await fetch(url, fetchOpts)`:
     - **Hết phiên đăng nhập (dòng 36–42):** Nếu `response.status === 401` hoặc `(response.redirected && (response.url || '').includes('/Account/Login'))`, hiện toast lỗi (nếu `options.toastOnError !== false`) và trả về `{ ok: false, status: 401, data: null, message: expiredMsg, error: expiredMsg }`.
     - **Parse JSON (dòng 44–48):** Chỉ gọi `await response.json()` khi header `content-type` chứa `'application/json'`.
     - **Lỗi HTTP `!response.ok` (dòng 50–56):** Trích xuất `data.error || data.message` hoặc thông báo mặc định, gọi `window.showToast(msg, 'error')` nếu `toastOnError !== false`, trả về `{ ok: false, status: response.status, data, error: msg, message: msg }`.
     - **Thành công (dòng 58):** Trả về `{ ok: true, status: response.status, data, error: '' }`.
  5. **Lỗi mạng `catch` (dòng 59–65):** Hiện toast mất kết nối và trả về `{ ok: false, status: 0, data: null, error: msg }`.
- **Output & Nơi nhận Output:** Trả về `Promise<{ ok, status, data, error, message? }>` cho hàm gọi (`tv4-community.js` dòng 32 nhận và xử lý kết quả vote).

### 5.3. API công khai của `window.DonetApi` (dòng 68–74)
- `get(url, opts)` $\to$ `request('GET', url, null, opts)`
- `post(url, body, opts)` $\to$ `request('POST', url, body, opts)` *(được `tv4-community.js` dòng 32 sử dụng)*
- `put(url, body, opts)` $\to$ `request('PUT', url, body, opts)`
- `del(url, opts)` $\to$ `request('DELETE', url, null, opts)`
- `getAntiForgeryToken` (export hàm nội bộ ở mục 5.1)

---

## 6. PHỤ LỤC: ĐIỂM ĐẤU NỐI CHÉO GIỮA TV4 VÀ CÁC THÀNH VIÊN KHÁC (TV1 / TV5 / HỆ THỐNG)

### 6.1. TV1 Auth `Logout` gọi TV4 (`AuthController.cs` $\to$ `ITutoringService.HandleUserLoggedOutAsync`)
- **Điểm gọi phía TV1:** `DONET_Academy.Backend\Controllers\AuthController.cs`
  - Constructor inject `ITutoringService tutoring` (dòng 14).
  - Action `[HttpPost("logout"), Authorize] Logout(CancellationToken ct)` (dòng 84–103):
    1. Lấy `user` và `person = await accounts.LoadPersonAsync(user)`.
    2. Nếu `person != null`, gọi `await tutoring.HandleUserLoggedOutAsync(person.MaNguoiDung, ct);` (dòng 94) bên trong khối `try/catch` để lỗi xử lý phiên học không làm kẹt thao tác đăng xuất và thu hồi token (`UpdateSecurityStampAsync` ở dòng 101).
- **Hàm TV4 được gọi:** `TutoringService.HandleUserLoggedOutAsync(int maNguoiDung, CancellationToken ct = default)` (`DONET_Academy.Infrastructure\Services\TutoringService.cs`, dòng 1393–1498):
  - Tìm các phiên `PhienHoc1V1` chưa nghiệm thu, `TrangThai` đặt lịch là `DaDat`/`DangDienRa`, nằm trong cửa sổ `ThoiGianBatDau <= now + 15 phút` và `ThoiGianKetThuc > now` mà user là học sinh hoặc giáo viên.
  - Lock từng phiên bằng `GetSessionLock(sessionId)`.
  - Nếu người dùng đã từng vào phòng (`GioVaoHocSinh`/`GioVaoGiaoVien != null`) hoặc đã có trạng thái unload (`StudentUnloadUtc`/`TeacherUnloadUtc != null`), ghi nhận trạng thái tạm rời phòng chủ động (`StudentAbsent = true` / `TeacherAbsent = true`, xóa `UnloadUtc`, gán `LeaveUtc = checkNow`), lưu DB và gửi thông báo TV1 (`SafeNotifyAsync`) cho đối phương về việc kích hoạt bộ đếm 15 phút (HS) hoặc 30 phút (GV).
- **Phối hợp phía Frontend:** Form Logout ở `DONET_Academy.Web\Views\Shared\_Layout.cshtml` (dòng 260) gắn `data-bypass-leave-guard="true"` để `tv4-tutoring.js` không gửi beacon rời phòng trùng lặp khi người dùng đăng xuất.

---

### 6.2. Điều hướng TV4 trong Layout Chung & Admin Layout
1. **Menu người dùng (`DONET_Academy.Web\Views\Shared\_Layout.cshtml`):**
   - **Vai trò Học Sinh (`isStudent`, dòng 132–177):**
     - `Gia Sư 1-1` $\to$ `/Student/Tutors` (dòng 142–145, active khi `currentController == "Tutors"`)
     - `Cộng Đồng` $\to$ `/Student/Community` (dòng 150–153, active khi `currentController == "Community"`)
   - **Vai trò Giáo Viên (`isTeacher`, dòng 178–207):**
     - `Lịch Dạy` $\to$ `/Teacher/Schedule` (dòng 180–183, active khi `currentController == "Schedule"`)
     - `Lớp 1-1` $\to$ `/Teacher/Classrooms` (dòng 184–187, active khi `currentController == "Classrooms"`)
     - `Cộng Đồng` $\to$ `/Student/Community` (dòng 196–199, active khi `currentController == "Community"` — dùng chung route diện rộng cho cả HS/GV/Admin)
2. **Menu Quản trị (`DONET_Academy.Web\Areas\Admin\Views\Shared\_AdminLayout.cshtml`):**
   - **Dropdown `Gia sư 1-1` (`id="adminTutoringDropdown"`, dòng 114–146, active khi `currentController is "Tutoring" or "Moderation"`):**
     - `Lịch rảnh & Đặt lịch` $\to$ `/Admin/Tutoring/Slots` (dòng 125–128)
     - `Phiên học 1-1` $\to$ `/Admin/Tutoring/Sessions` (dòng 130–133)
     - `Đánh giá buổi học` $\to$ `/Admin/Tutoring/Reviews` (dòng 135–138)
     - `Kiểm duyệt & Hủy buổi` $\to$ `/Admin/Moderation` (dòng 141–144)

---

### 6.3. TV4 gọi TV5: Ví tiền, Tạm giữ Escrow, Hoàn tiền & Quyết toán (`IWalletService` / `WalletService`)
Hợp đồng giao tiếp được định nghĩa tại `DONET_Academy.Core\Interfaces\IWalletService.cs` (dòng 35–42) và cài đặt tại `DONET_Academy.Infrastructure\Services\WalletService.cs`:

| Hàm TV5 (`IWalletService`) | Vị trí định nghĩa | Điểm TV4 gọi | Nghiệp vụ thực thi trong `WalletService` |
|---|---|---|---|
| `TamGiuTienDatLichAsync(int maHocSinh, int maDatLich, decimal soTien, CancellationToken ct = default)` | `IWalletService.cs` (dòng 39)<br>`WalletService.cs` (dòng 282–352) | `TutoringService.CreateBookingAsync` (`TutoringService.cs` dòng 709) | Khóa ví học sinh (`GetLock(wallet.MaViTien)`), kiểm tra chưa có `KhoanTamGiu` cho `maDatLich`, kiểm tra `SoDuKhaDung >= soTien`, trừ `SoDuKhaDung`, cộng `SoDuDongBang`, tạo bản ghi `KhoanTamGiu` (`DaGiaiPhong = false`) và bút toán `GiaoDichVi` loại `TamGiuDatLich`. Trả về `WalletOperationResult`. |
| `HoanTienHuyLichAsync(int maYeuCauHuy, int maDatLich, decimal soTienHoan, CancellationToken ct = default, string? lyDoMoTa = null)` | `IWalletService.cs` (dòng 40)<br>`WalletService.cs` (dòng 354–593) | 1. `CancellationService.ReviewCancellationAsync` (`CancellationService.cs` dòng 448)<br>2. `TutoringService.AutoRefundAbsentSessionAsync` (`TutoringService.cs` dòng 2093)<br>3. `TutoringService.AutoRefundTeacherLeaveViolationAsync` (`TutoringService.cs` dòng 2275)<br>4. `CommunityService.ResolveReportAsync` khi khóa tài khoản GV (`CommunityService.cs` dòng 642) | - Nếu `soTienHoan == 0`: chuyển sang `QuyetToanBuoiHocAsync`.<br>- Nếu `soTienHoan == escrow.SoTien` (100%): khóa ví học sinh, giải phóng `KhoanTamGiu`, trừ `SoDuDongBang`, cộng `SoDuKhaDung`, ghi `GiaoDichVi` (`HoanTienHuyLich`) và `HoanTien`.<br>- Nếu `0 < soTienHoan < escrow.SoTien` (hoàn một phần, ví dụ 60% khi GV rời phòng quá 30 phút sau 50% thời lượng): khóa cả ví HS và ví GV theo thứ tự `MaViTien` tăng dần chống deadlock, hoàn `soTienHoan` về ví HS và tất toán phần còn lại (`escrow.SoTien - soTienHoan`) vào `PhanChiaDoanhThu` + cộng ví GV theo `ChinhSachHoaHong` (mặc định sàn 20%). |
| `QuyetToanBuoiHocAsync(int maDatLich, CancellationToken ct = default)` | `IWalletService.cs` (dòng 41)<br>`WalletService.cs` (dòng 595–717) | 1. `TutoringService.CompleteSessionInternalAsync` (`TutoringService.cs` dòng 1579 — cả khi GV/Admin kết thúc tay lẫn auto-complete)<br>2. `CancellationService.ReviewCancellationAsync` khi duyệt yêu cầu hủy hoàn 0đ (`CancellationService.cs` dòng 453)<br>3. `WalletService.HoanTienHuyLichAsync` khi `soTienHoan == 0` (dòng 373) | Khóa ví HS và ví GV theo thứ tự `MaViTien` tăng dần, giải phóng `KhoanTamGiu`, lấy `ChinhSachHoaHong` hiệu lực (mặc định `TiLeSanNhan = 0.20`), tính `tienSan` (làm tròn `MidpointRounding.AwayFromZero`) và `tienGiaoVien = escrow.SoTien - tienSan`, tạo `PhanChiaDoanhThu`, cộng `SoDuKhaDung` ví GV và ghi `GiaoDichVi` (`QuyetToanDoanhThu`). |

---

### 6.4. TV4 gọi TV1: Đẩy thông báo bền vững & Real-time (`INotificationService` $\to$ `NotificationHub` $\to$ `NotificationStreamController` $\to$ JS)
Luồng thông báo xuyên suốt từ Backend TV4 đến trình duyệt người dùng:
1. **Hợp đồng & Cài đặt phía TV1:**
   - `DONET_Academy.Core\Interfaces\INotificationService.cs` (dòng 6–9): `Task TaoThongBaoAsync(int maNguoiDung, string tieuDe, string noiDung, string? linkLienKet = null);`
   - `DONET_Academy.Backend\Services\NotificationService.cs` (dòng 11–30): Kiểm tra độ dài `tieuDe <= 200`, `noiDung <= 4000`, `linkLienKet <= 250`, tồn tại `NguoiDung`, lưu bản ghi `ThongBao` vào DB (`db.SaveChangesAsync()`), sau đó gọi `hub.Clients.Group(NotificationHub.UserGroup(maNguoiDung)).SendAsync("NotificationReceived", new NotificationDto(...))` trong khối `try/catch` để lỗi SignalR không làm mất thông báo đã lưu DB.
   - `DONET_Academy.Backend\Hubs\NotificationHub.cs` (dòng 8–16): Hub `[Authorize]`, `UserGroup(id) => $"user:{id}"`, khi kết nối (`OnConnectedAsync`) gán connection vào group của `current.GetCurrentUserId()`. Hub được map tại `DONET_Academy.Backend\Program.cs` (dòng 120): `app.MapHub<NotificationHub>("/hubs/notifications", o => o.CloseOnAuthenticationExpiration = true).RequireAuthorization();`.
2. **Các điểm TV4 gọi `TaoThongBaoAsync` (qua helper `SafeNotifyAsync`):**
   - `TutoringService.SafeNotifyAsync` (`TutoringService.cs` dòng 182–192) — dùng khi đặt lịch mới, học sinh/giáo viên vào/rời/đăng xuất phòng học, tự động hoàn tiền vắng mặt/vi phạm 30 phút, hoàn thành buổi học, tự động đóng ca.
   - `CancellationService.SafeNotifyAsync` (`CancellationService.cs` dòng 23–33) — dùng khi gửi yêu cầu hủy và khi Admin duyệt/từ chối yêu cầu hủy.
   - `CommunityService.SafeNotifyAsync` (`CommunityService.cs` dòng 23–33) — dùng khi tương tác/kiểm duyệt báo cáo vi phạm cộng đồng.
3. **Cầu nối SSE & JS phía Frontend (`DONET_Academy.Web`):**
   - `DONET_Academy.Web\Controllers\NotificationStreamController.cs` (dòng 11–46): Route `[Authorize, Route("Account/NotificationStream")]`, đọc `access_token` từ cookie server-side, mở `HubConnection` tới `{Backend:BaseUrl}/hubs/notifications`, lắng nghe `"NotificationReceived"` và đẩy `"data: refresh\n\n"` qua `text/event-stream` (kết nối tự đóng sau mỗi 2 phút để buộc reconnect xác thực lại).
   - `_Layout.cshtml` (dòng 345–353) nhận SSE $\to$ cập nhật `#tv1Unread`, `#donetNavWallet` và phát `donet:notification-refresh` $\to$ `tv4-tutoring.js` (`syncStatus()`, dòng 656) đồng bộ tức thì giao diện phòng học 1-1.

---

### 6.5. TV4 gọi TV1: Kiểm tra điều kiện giảng dạy của giáo viên (`ITeacherEligibilityService`)
- **Hợp đồng & Cài đặt phía TV1:**
  - `DONET_Academy.Core\Interfaces\ITeacherEligibilityService.cs` (dòng 7–10): `Task<bool> CanTeachAsync(int maHoSoGiaoVien, int maMonHoc, CancellationToken ct = default);`
  - `DONET_Academy.Backend\Services\TeacherEligibilityService.cs` (dòng 8–25): Kiểm tra đồng thời 2 điều kiện:
    1. Bảng `GiaoVien_MonHocs` có bản ghi khớp `(MaHoSoGiaoVien, MaMonHoc)` với `TrangThaiDuyet == TrangThaiHoSoGiaoVien.DaDuyet`.
    2. Bảng `HoSoGiaoViens` có hồ sơ khớp `MaHoSoGiaoVien` với `TrangThaiDuyet == TrangThaiHoSoGiaoVien.DaDuyet`, kèm `NguoiDung != null`, `TaiKhoan != null` và `TaiKhoan.TrangThai == true`.
- **Các điểm TV4 gọi `CanTeachAsync`:**
  1. `TutoringService.CreateSlotAsync` (`TutoringService.cs` dòng 431) — chặn mở ca dạy mới nếu hồ sơ/môn chưa được duyệt (trả 403).
  2. `TutoringService.UpdateSlotAsync` (`TutoringService.cs` dòng 494) — chặn sửa môn học sang môn chưa được duyệt (trả 403).
  3. `TutoringService.CreateBookingAsync` (`TutoringService.cs` dòng 656) — kiểm tra lại ngay tại thời điểm học sinh đặt lịch phòng trường hợp giáo viên vừa bị khóa hoặc thu hồi quyền dạy (trả 400).

---

### 6.6. Đăng ký DI Module TV4 (`DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs`)
- Hàm `AddTv4Module(this IServiceCollection services)` (dòng 59–68):
  - `services.AddScoped<ITutoringService, TutoringService>();` (dòng 62)
  - `services.AddScoped<ICancellationService, CancellationService>();` (dòng 63)
  - `services.AddScoped<ICommunityService, CommunityService>();` (dòng 64)
  - `services.AddHostedService<SessionAutoCompletionService>();` (dòng 66 — chạy nền mỗi 15 giây tại `DONET_Academy.Backend\BackgroundJobs\SessionAutoCompletionService.cs` để gọi `ITutoringService.AutoCompleteOverdueSessionsAsync`)
  - Phụ thuộc chéo qua DI container (được gọi trong `DONET_Academy.Backend\Program.cs` dòng 53–57):
    - `IWalletService` được đăng ký bởi `AddTv5Module()` (dòng 72).
    - `INotificationService` và `ITeacherEligibilityService` được đăng ký bởi `AddTv1Module()` (dòng 23–24).


---

