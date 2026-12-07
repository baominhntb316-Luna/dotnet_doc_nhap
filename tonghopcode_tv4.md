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
2. **Phần 2 — Tầng Infrastructure: TutoringService (Phân tích sâu 55 hàm / 3.034 dòng)**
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
6. **Phần 6 — Tầng Frontend Static JS (`tv4-tutoring.js`, `tv4-community.js`, `site.js`, `api-helper.js`) & Phụ lục Điểm Đấu Nối Chéo TV1/TV2/TV3/TV5/Auth**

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
  - **Tác động đầu ra (Call Chain):** Mỗi chu kỳ 15 giây gọi trực tiếp vào `TutoringService.AutoCompleteOverdueSessionsAsync(stoppingToken)` (`DONET_Academy.Infrastructure\Services\TutoringService.cs`, dòng 1975–2255), thực thi lần lượt 5 lượt quét (mỗi ca được khóa bằng `TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`):
    - **Pass 0** (`TryPromoteExpiredUnloadAsync`, dòng 2257): Xử lý đóng tab quá 10 phút (`_UNLOAD=`), thu hồi điểm danh nếu unload trước `startUtc`, hoặc miễn phạt nếu sau `endUtc` / GV đạt `>= 96%`.
    - **Pass 1** (`EvaluateInitial15MinNoShowForSessionAsync`, dòng 2407): Kiểm tra 3 kịch bản vắng mặt sau 15 phút đầu giờ (dùng `AutoRefundNoShowSessionInternalAsync` hoặc `CompleteSessionInternalAsync`).
    - **Pass 1A** (`AutoRefundTeacherLeaveViolationInternalAsync`, dòng 2658): Xử lý giáo viên rời phòng >= 30 phút (rời trước mốc **96% thời lượng** và học sinh không rời trước).
    - **Pass 1B** (`CompleteSessionInternalAsync(..., markStudentDropped: true)`, dòng 1883): Tự động kết thúc & quyết toán nếu học sinh rời >= 15 phút (tính từ `Max(hsLeftAt, startUtc)` sau mốc `startUtc + 15p`) trong khi giáo viên có mặt.
    - **Pass 2** (`CompleteSessionInternalAsync` hoặc `AutoRefundNoShowSessionInternalAsync`, dòng 2236–2240): Xử lý các phiên quá hạn >= `ThoiGianKetThuc + 2 giờ`.
  - Qua các nhánh này, dữ liệu cập nhật xuống `ApplicationDbContext` (các bảng `PhienHoc1V1`, `DatLich`, `LichRanhGiaoVien`, `YeuCauHuyBuoi`), gọi sang TV5 `IWalletService` (`QuyetToanBuoiHocAsync` / `HoanTienHuyLichAsync`) và TV1 `INotificationService` / SignalR `NotificationHub`.


---

# PHẦN 2: PHÂN TÍCH CHI TIẾT `TutoringService.cs` (TẦNG INFRASTRUCTURE)

- **Đường dẫn tệp nguồn:** `D:\CODE programe\DOTNET Pj\DONET_Academy_Project\DONET_Academy.Infrastructure\Services\TutoringService.cs` (3.034 dòng)
- **Namespace:** `DONET_Academy.Infrastructure.Services`
- **Giao diện triển khai:** `DONET_Academy.Core.Interfaces.ITutoringService` (`DONET_Academy.Core/Interfaces/ITutoringService.cs`, L8–L41)
- **Đăng ký DI:** `services.AddScoped<ITutoringService, TutoringService>();` trong `TeamModuleExtensions.AddTv4Module` (`DONET_Academy.Backend/Extensions/TeamModuleExtensions.cs`, L67)
- **Tổng số hàm/phương thức phân tích:** **55 hàm** (3 helper tĩnh trong `TutoringConcurrencyLocks` + 1 Primary Constructor + 21 Public methods triển khai `ITutoringService` + 25 Private/Static helpers & mappers + 5 Private async business methods) + 1 cấu trúc record nội bộ `SessionSystemState`.

---

## 1. Tổng Quan Kiến Trúc, Phụ Thuộc & Cơ Chế Đồng Bộ

### 1.1. Các Dependency được Inject vào `TutoringService`
| Tham số / Trường | Interface / Lớp | Tệp khai báo / Cài đặt thực thi | Vai trò chính trong `TutoringService` |
|---|---|---|---|
| `db` | `ApplicationDbContext` | `DONET_Academy.Infrastructure/Data/ApplicationDbContext.cs` | Truy vấn/cập nhật EF Core (`HoSoGiaoViens`, `GiaoVien_MonHocs`, `MonHocs`, `LichRanhGiaoViens`, `DatLichs`, `PhienHoc1V1s`, `YeuCauHuyBuois`, `ChinhSachHuys`, `ChinhSachHoaHongs`, `DanhGias`, `HoSoHocSinhs`, `KhoanTamGius`, `ViTiens`, `GiaoDichVis`) và quản lý transaction quan hệ (`BeginTransactionAsync`). |
| `eligibilityService` | `ITeacherEligibilityService` | Interface: `DONET_Academy.Core/Interfaces/ITeacherEligibilityService.cs`<br>Impl: `DONET_Academy.Backend/Services/TeacherEligibilityService.cs` | Kiểm tra giáo viên có hồ sơ đã duyệt (`TrangThaiHoSoGiaoVien.DaDuyet`), môn học đã duyệt, môn đang bật hiển thị (`MonHoc.TrangThai == true`) và tài khoản đang mở (`TaiKhoan.TrangThai == true`) thông qua `CanTeachAsync`. |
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

### 1.3. Cơ Chế Khóa Tĩnh `TutoringConcurrencyLocks` & System Tags Trong `GhiChuBuoiHoc`
- **Khóa đồng thời trong tiến trình (`internal static class TutoringConcurrencyLocks`, `L14–L23` + `_slotLocks` `L37–L40`):**
  - `BookingLocks` (`L16`, truy cập qua `GetBookingLock(int maDatLich)` `L20`): `ConcurrentDictionary<int, SemaphoreSlim>` — **thay thế `_sessionLocks` cũ**, khóa thống nhất theo `MaDatLich` xuyên suốt cả `TutoringService`, `CancellationService` và `CommunityService` (`ResolveReportAsync` khóa tăng dần theo `SortedSet<int>` để chống deadlock) nhằm loại bỏ race condition giữa thao tác phòng học 1-1 và duyệt hủy/khóa tài khoản.
  - `TeacherLocks` (`L17`, truy cập qua `GetTeacherLock(int maHoSoGiaoVien)` `L21`): khóa tuần tự theo giáo viên khi `CreateSlotAsync` và `UpdateSlotAsync`.
  - `StudentLocks` (`L18`, truy cập qua `GetStudentLock(int maHoSoHocSinh)` `L22`): khóa tuần tự theo học sinh khi `BookSlotAsync` (khóa `StudentLock -> _slotLocks` theo thứ tự cố định).
  - `_slotLocks` (`L37`, truy cập qua `GetSlotLock(int maLichRanh)` `L39–L40`): `ConcurrentDictionary<int, SemaphoreSlim>` — khóa tuần tự theo `MaLichRanh` cho `UpdateSlotAsync`, `DeleteSlotAsync`, `BookSlotAsync`.
  - Hằng số `UnloadGraceSeconds = 6.0` (`L36`): thời gian đệm 6 giây trước khi hiển thị cảnh báo mất kết nối từ `_UNLOAD` trong `MapSession` và `JoinSessionAsync`.
- **Biểu thức chính quy & Tag trạng thái nhúng trong `PhienHoc1V1.GhiChuBuoiHoc` (`L42–L52`):**
  - `[SYS:HS_ROI=yyyyMMdd'T'HHmmss'Z']` (`StudentLeaveTagRegex`): thời điểm học sinh chủ động rời phòng hoặc bị nâng cấp từ unload/logout.
  - `[SYS:GV_ROI=yyyyMMdd'T'HHmmss'Z']` (`TeacherLeaveTagRegex`): thời điểm giáo viên tạm rời phòng, bị nâng cấp từ unload/logout, hoặc bị Admin từ chối yêu cầu hủy trong lúc ca đang diễn ra (`CancellationService.ReviewCancellationAsync`).
  - `[SYS:HS_UNLOAD=yyyyMMdd'T'HHmmss'Z']` (`StudentUnloadTagRegex`): thời điểm học sinh đóng tab/mất kết nối (`pagehide` với `mode=unload`).
  - `[SYS:GV_UNLOAD=yyyyMMdd'T'HHmmss'Z']` (`TeacherUnloadTagRegex`): thời điểm giáo viên đóng tab/mất kết nối (`pagehide` với `mode=unload`).
  - `[SYS:HS_ALIVE=yyyyMMdd'T'HHmmss'Z']` (`StudentAliveTagRegex`): dấu vết heartbeat/join mới nhất của học sinh; giúp `LeaveSessionAsync` (`!isExplicitExit`) bỏ qua beacon `unload` cũ phát đi trước hoặc sát nhịp sống `<= 2.5 giây`.
  - `[SYS:GV_ALIVE=yyyyMMdd'T'HHmmss'Z']` (`TeacherAliveTagRegex`): dấu vết heartbeat/join mới nhất của giáo viên (`<= 2.5 giây` bỏ qua unload cũ).
  - `[SYS:HS_ABSENT=1]` (`StudentAbsentTagRegex`): đánh dấu học sinh vắng mặt (sau 10 phút đóng web chưa quay lại hoặc logout khi đang trong ca; được giữ lại qua `CompleteSessionInternalAsync` để chặn đánh giá).
  - `[SYS:GV_ABSENT=1]` (`TeacherAbsentTagRegex`): đánh dấu giáo viên vắng mặt (sau 10 phút đóng web chưa quay lại hoặc logout khi đang trong ca).
  - `[SYS:HS_DROPPED=1]` (`StudentDroppedTagRegex`): đánh dấu học sinh đã rời phòng bỏ dở quá 15 phút và bị Pass 1B / Rejoin tự động kết thúc buổi học; tồn tại bền vững sau `CompleteSessionInternalAsync` để `CreateReviewAsync` chặn học sinh đánh giá sao giáo viên.
  - `[SYS:STARTED_OK=1]` (`StartedOkTagRegex`): đánh dấu đã qua kiểm tra 15 phút đầu giờ thành công (cả 2 đều có mặt).
  - `AnyLeaveTagRegex` (`\s*\[SYS:[^\]]*\]\s*`): regex loại bỏ toàn bộ system tags để trả về ghi chú sạch cho người dùng.
- **Record nội bộ `SessionSystemState` (`L54–L64`):**
  ```csharp
  private sealed record SessionSystemState(
      DateTime? StudentLeaveUtc,
      DateTime? TeacherLeaveUtc,
      DateTime? StudentUnloadUtc,
      DateTime? TeacherUnloadUtc,
      DateTime? StudentAliveUtc,
      DateTime? TeacherAliveUtc,
      bool StudentAbsent,
      bool TeacherAbsent,
      bool StudentDropped,
      bool StartedOk);
  ```

---

## 2. Phân Tích Chi Tiết Từng Hàm (55 Hàm)

### Nhóm A: Lock Coordinator `TutoringConcurrencyLocks`, Constructor & Slot Lock (`L14–L40`)

#### Hàm 1: `TutoringService` (Primary Constructor)
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (`public sealed class TutoringService(...) : ITutoringService`)
   - Vị trí: `L29–L34`
   - Chữ ký:
     ```csharp
     public sealed class TutoringService(
         ApplicationDbContext db,
         ITeacherEligibilityService eligibilityService,
         IWalletService walletService,
         INotificationService notificationService,
         ILogger<TutoringService> logger) : ITutoringService
     ```
2. **Nhiệm vụ:** Khởi tạo thể hiện `TutoringService` (Scoped lifetime) và tiêm các dependency cốt lõi phục vụ nghiệp vụ gia sư 1-1.
3. **Input & Nguồn cung cấp Input:**
   - `db`, `eligibilityService`, `walletService`, `notificationService`, `logger`: do ASP.NET Core DI Container tự động resolve theo cấu hình trong `TeamModuleExtensions.AddTv4Module` (`DONET_Academy.Backend/Extensions/TeamModuleExtensions.cs`, L67), `AddTv1Module` và `AddTv5Module`.
4. **Logic xử lý chi tiết:** Lưu giữ các tham chiếu primary constructor parameter trong phạm vi lớp để mọi phương thức thành viên sử dụng; không có logic xử lý thêm trong thân constructor.
5. **Output & Nơi nhận Output:**
   - Trả về instance `ITutoringService` cho `TutoringScheduleController`, `TutoringBookingsController`, `TutoringSessionsController`, `TutoringReviewsController`, `AuthController`, và `SessionAutoCompletionService` (qua `IServiceScopeFactory`).
   - Hàm bên ngoài được gọi: Không có.

---

#### Hàm 2: `TutoringConcurrencyLocks.GetBookingLock` / `GetTeacherLock` / `GetStudentLock`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Lớp chứa: `internal static class TutoringConcurrencyLocks` (`L14–L23`)
   - Mức truy cập: `public static` (trong internal class, dùng chung giữa các service trong `DONET_Academy.Infrastructure`)
   - Vị trí & Chữ ký:
     - `GetBookingLock`: `public static SemaphoreSlim GetBookingLock(int maDatLich)` (`L20`)
     - `GetTeacherLock`: `public static SemaphoreSlim GetTeacherLock(int maHoSoGiaoVien)` (`L21`)
     - `GetStudentLock`: `public static SemaphoreSlim GetStudentLock(int maHoSoHocSinh)` (`L22`)
2. **Nhiệm vụ:** Cung cấp các khóa đồng thời `SemaphoreSlim(1, 1)` cấp toàn bộ tiến trình theo thực thể nghiệp vụ (`MaDatLich`, `MaHoSoGiaoVien`, `MaHoSoHocSinh`) để thay thế `_sessionLocks` cũ và tránh xung đột chéo giữa nhiều service.
3. **Input & Nguồn cung cấp Input:**
   - `maDatLich` (`int`): từ `TutoringService` (`JoinSessionAsync`, `LeaveSessionAsync`, `KeepAliveSessionAsync`, `HandleUserLoggedOutAsync`, `CompleteSessionAsync`, `AutoCompleteOverdueSessionsAsync`), `CancellationService` (`RequestCancellationAsync`, `ReviewCancellationAsync`), `CommunityService` (`ResolveReportAsync` khóa nhiều booking theo thứ tự `SortedSet<int>` tăng dần).
   - `maHoSoGiaoVien` (`int`): từ `CreateSlotAsync`, `UpdateSlotAsync`.
   - `maHoSoHocSinh` (`int`): từ `BookSlotAsync`.
4. **Logic xử lý chi tiết:** Truy xuất hoặc tạo mới `new SemaphoreSlim(1, 1)` qua `ConcurrentDictionary<int, SemaphoreSlim>.GetOrAdd`.
5. **Output & Nơi nhận Output:**
   - Trả về `SemaphoreSlim` để caller thực hiện `WaitAsync(ct)` / `Release()` trong khối `try ... finally`.
   - Hàm bên ngoài được gọi: `ConcurrentDictionary<int, SemaphoreSlim>.GetOrAdd`.

---

#### Hàm 3: `GetSlotLock`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L39–L40`
   - Chữ ký: `private static SemaphoreSlim GetSlotLock(int maLichRanh)`
2. **Nhiệm vụ:** Lấy hoặc khởi tạo `SemaphoreSlim(1, 1)` gắn với từng `MaLichRanh` để chống xung đột cập nhật/xóa/đặt lịch đồng thời.
3. **Input & Nguồn cung cấp Input:**
   - `maLichRanh` (`int`): truyền từ `UpdateSlotAsync` (`L550`, nằm bên trong `TeacherLock`), `DeleteSlotAsync` (`L622`), `BookSlotAsync` (`L694`, nằm bên trong `StudentLock`).
4. **Logic xử lý chi tiết:** Gọi `_slotLocks.GetOrAdd(maLichRanh, static _ => new SemaphoreSlim(1, 1))`.
5. **Output & Nơi nhận Output:**
   - Trả về `SemaphoreSlim` cho `UpdateSlotAsync`, `DeleteSlotAsync`, `BookSlotAsync`.
   - Hàm bên ngoài được gọi: `ConcurrentDictionary<int, SemaphoreSlim>.GetOrAdd`.

---

### Nhóm B: Private Static Helpers, Timezone & System-Tag Parsers (`L66–L196`)

#### Hàm 4: `NextRowVersion`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L66`
   - Chữ ký: `private static byte[] NextRowVersion()`
2. **Nhiệm vụ:** Sinh giá trị `RowVersion` 8 byte giả lập cho chế độ không dùng DB quan hệ (ví dụ EF Core InMemoryDemo), vì InMemory provider không tự tăng cột `rowversion`/`timestamp` như SQL Server.
3. **Input & Nguồn cung cấp Input:** Không có tham số. Được gọi từ `CreateSlotAsync` (`L508`), `UpdateSlotAsync` (`L595`), `BookSlotAsync` (`L770`), `RollbackInMemoryBookingAsync` (`L938`), `JoinSessionAsync` (`L1322`), `LeaveSessionAsync` (`L1436`, `L1519`), `HandleUserLoggedOutAsync` (`L1702`, `L1732`), `CompleteSessionInternalAsync` (`L1940`), `TryPromoteExpiredUnloadAsync` (`L2355`), `AutoRefundNoShowSessionInternalAsync` (`L2604`), `AutoRefundTeacherLeaveViolationInternalAsync` (`L2807`), `CreateReviewAsync` (`L2907`).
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
   - `dt` (`DateTime`): lấy từ các cột thời gian trong DB hoặc được gọi từ `AsUtc(DateTime?)` (`L71–L72`), `Overlaps` (`L76–L77`), `MapSlot` (`L237–L238`), `MapBooking` (`L256–L259`), `MapSession` (`L294–L300`), `MapReview` (`L327`, `L331`), `GetApprovedTutorsAsync` (`L400–L401`), `GetSlotForBookingAsync` (`L668`, `L682`), `BookSlotAsync` (`L718`), `JoinSessionAsync` (`L1213–L1272`), `LeaveSessionAsync` (`L1384–L1483`), `HandleUserLoggedOutAsync` (`L1671`, `L1680`), `CompleteSessionAsync` (`L1852`), `AutoCompleteOverdueSessionsAsync` (`L2087–L2223`), `TryPromoteExpiredUnloadAsync` (`L2263–L2270`), `EvaluateInitial15MinNoShowForSessionAsync` (`L2420–L2434`), `AutoRefundTeacherLeaveViolationInternalAsync` (`L2684`, `L2701`, `L2709`).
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

#### Hàm 6B: `GetRequiredCompletionUtc`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L74–L79`
   - Chữ ký: `private static DateTime GetRequiredCompletionUtc(DateTime startUtc, DateTime endUtc)`
2. **Nhiệm vụ:** Tính mốc thời gian đạt tối thiểu **96% thời lượng** buổi học (`start + Math.Ceiling((end - start).Ticks * 0.96)`), dùng thống nhất cho điều kiện cho phép kết thúc buổi dạy và ngưỡng miễn phạt 30 phút rời phòng của giáo viên (`CRITICAL-1`).
3. **Input & Nguồn cung cấp Input:** `startUtc`, `endUtc` (`DateTime`) từ `JoinSessionAsync`, `LeaveSessionAsync`, `HandleUserLoggedOutAsync`, `CompleteSessionAsync`, `TryPromoteExpiredUnloadAsync`, `AutoRefundTeacherLeaveViolationInternalAsync`.
4. **Logic xử lý chi tiết:** Chuẩn hóa qua `AsUtc(startUtc)` và `AsUtc(endUtc)`, cộng `TimeSpan.FromTicks((long)Math.Ceiling((end - start).Ticks * 0.96))`.
5. **Output & Nơi nhận Output:** `DateTime` (UTC).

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
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `CompleteSessionAsync` (`L1860`) và `AutoCompleteOverdueSessionsAsync` Pass 1A (`L2084`). (Hàm `AutoRefundTeacherLeaveViolationInternalAsync` đã chuyển sang đọc `ParseSystemState` từ `L100` để kiểm tra đồng thời cả `TeacherLeaveUtc` lẫn `StudentLeaveUtc`).
4. **Logic xử lý chi tiết:** Ủy quyền `ParseLeaveTag(note, TeacherLeaveTagRegex)`.
5. **Output & Nơi nhận Output:**
   - Trả về `DateTime?` (UTC) cho các hàm kiểm tra vi phạm/trạng thái rời phòng của giáo viên.
   - Hàm bên ngoài được gọi: `ParseLeaveTag` (nội bộ).

---

#### Hàm 10: `ParseSystemState`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L100–L110`
   - Chữ ký: `private static SessionSystemState ParseSystemState(string? note)`
2. **Nhiệm vụ:** Giải mã toàn bộ 10 trường system tags trong `PhienHoc1V1.GhiChuBuoiHoc` thành đối tượng `SessionSystemState`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `WithLeaveTags`, `MapSession`, `JoinSessionAsync`, `LeaveSessionAsync`, `KeepAliveSessionAsync`, `HandleUserLoggedOutAsync`, `CompleteSessionInternalAsync`, `AutoCompleteOverdueSessionsAsync`, `TryPromoteExpiredUnloadAsync`, `EvaluateInitial15MinNoShowForSessionAsync`, `AutoRefundNoShowSessionInternalAsync`, `AutoRefundTeacherLeaveViolationInternalAsync`, `CreateReviewAsync`.
4. **Logic xử lý chi tiết:**
   - Parse 6 mốc thời gian bằng `ParseLeaveTag` cho `StudentLeaveTagRegex`, `TeacherLeaveTagRegex`, `StudentUnloadTagRegex`, `TeacherUnloadTagRegex`, `StudentAliveTagRegex`, `TeacherAliveTagRegex`.
   - Kiểm tra sự tồn tại của `[SYS:HS_ABSENT=1]`, `[SYS:GV_ABSENT=1]`, `[SYS:HS_DROPPED=1]`, `[SYS:STARTED_OK=1]` bằng `Regex.IsMatch` nếu `note` không rỗng/khoảng trắng.
5. **Output & Nơi nhận Output:**
   - Trả về `SessionSystemState` cho các luồng xử lý phòng học, kiểm tra quyền đánh giá và mapper `MapSession`.
   - Hàm bên ngoài được gọi: `ParseLeaveTag` (nội bộ), `Regex.IsMatch`.

---

#### Hàm 11: `StripSystemTags`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private static`
   - Vị trí: `L88–L93`
   - Chữ ký: `private static string? StripSystemTags(string? note)`
2. **Nhiệm vụ:** Loại bỏ toàn bộ tag `[SYS:...]` khỏi `GhiChuBuoiHoc` để lấy phần ghi chú thuần do người dùng/hệ thống hiển thị.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`): `PhienHoc1V1.GhiChuBuoiHoc`, gọi từ `WithSystemState` (`L121`), `MapSession` (`L285`), `GetSessionByIdAsync` (`L1145`), `JoinSessionAsync` (`L1172`), `CompleteSessionInternalAsync` (`L1921`), `AutoRefundNoShowSessionInternalAsync` (`L2608`), `AutoRefundTeacherLeaveViolationInternalAsync` (`L2810`).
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
   - Vị trí: `L119–L155`
   - Chữ ký: `private static string? WithSystemState(string? note, SessionSystemState state)`
2. **Nhiệm vụ:** Tuần tự hóa lại `SessionSystemState` thành các tag `[SYS:...]` và ghép với phần ghi chú sạch hiện có, đảm bảo tổng độ dài không vượt quá giới hạn cột `500` ký tự của `PhienHoc1V1.GhiChuBuoiHoc`.
3. **Input & Nguồn cung cấp Input:**
   - `note` (`string?`), `state` (`SessionSystemState`), gọi từ `WithLeaveTags`, `JoinSessionAsync`, `LeaveSessionAsync`, `KeepAliveSessionAsync`, `HandleUserLoggedOutAsync`, `CompleteSessionInternalAsync`, `TryPromoteExpiredUnloadAsync`, `EvaluateInitial15MinNoShowForSessionAsync`, `AutoRefundTeacherLeaveViolationInternalAsync`.
4. **Logic xử lý chi tiết:**
   - Gọi `StripSystemTags(note)` để lấy `clean`.
   - Khởi tạo `List<string>(10)` và lần lượt thêm tag nếu có giá trị (chuyển các mốc thời gian sang UTC format `yyyyMMdd'T'HHmmss'Z'`): `HS_ROI`, `GV_ROI`, `HS_UNLOAD`, `GV_UNLOAD`, `HS_ALIVE`, `GV_ALIVE`, `HS_ABSENT=1`, `GV_ABSENT=1`, `HS_DROPPED=1`, `STARTED_OK=1`.
   - Nếu `tags.Count == 0` trả về `clean`; ngược lại ghép với `clean` trong giới hạn `500` ký tự.
5. **Output & Nơi nhận Output:**
   - Trả về `string?` (<= 500 ký tự) gán trực tiếp vào `session.GhiChuBuoiHoc` trước `db.SaveChangesAsync`.
   - Hàm bên ngoài được gọi: `StripSystemTags` (nội bộ).

---

#### Hàm 12B: `GetBookingIdBySessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L157–L162`
   - Chữ ký: `private Task<int?> GetBookingIdBySessionAsync(int maPhienHoc, CancellationToken ct)`
2. **Nhiệm vụ:** Tra cứu nhanh `MaDatLich` tương ứng của một `MaPhienHoc` (`AsNoTracking`) để lấy khóa `TutoringConcurrencyLocks.GetBookingLock(maDatLich)` trước khi thao tác trạng thái phiên học.
3. **Input & Nguồn cung cấp Input:** `maPhienHoc` (`int`), `ct` từ `JoinSessionAsync` (`L1158`), `LeaveSessionAsync` (`L1358`), `KeepAliveSessionAsync` (`L1582`), `CompleteSessionAsync` (`L1821`).
4. **Logic xử lý chi tiết:** `db.PhienHoc1V1s.AsNoTracking().Where(p => p.MaPhienHoc == maPhienHoc).Select(p => (int?)p.MaDatLich).FirstOrDefaultAsync(ct)`.
5. **Output & Nơi nhận Output:** `Task<int?>` (`null` -> các hàm gọi trả `404`).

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

### Nhóm C: Private Async Helpers & DTO Mappers (`L198–L332`)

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
   - `maNguoiDung` (`int`), `tieuDe` (`string`), `noiDung` (`string`): truyền từ `BookSlotAsync` (`L820`, `L825`), `JoinSessionAsync` (`L1332`, `L1340`), `LeaveSessionAsync` (`L1445`, `L1467`, `L1528`, `L1564`), `HandleUserLoggedOutAsync` (`L1711`, `L1741`, `L1766`, `L1798`), `CompleteSessionInternalAsync` (`L1952`, `L1958`), `TryPromoteExpiredUnloadAsync` (`L2366`, `L2373`, `L2386`, `L2399`), `AutoRefundNoShowSessionInternalAsync` (`L2619`, `L2625`, `L2634`, `L2640`), `AutoRefundTeacherLeaveViolationInternalAsync` (`L2823`, `L2829`), `CreateReviewAsync` (`L2976`).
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
   - Vị trí: `L273–L314`
   - Chữ ký: `private static SessionDto MapSession(PhienHoc1V1 p, double activePlatformRate = 0.20)`
2. **Nhiệm vụ:** Ánh xạ entity `PhienHoc1V1` sang `SessionDto`, đồng thời tính toán trạng thái rời phòng, tạm mất kết nối (>= `UnloadGraceSeconds` = `6.0` giây kể từ `_UNLOAD`), ghi chú sạch và tỉ lệ sàn.
3. **Input & Nguồn cung cấp Input:**
   - `p` (`PhienHoc1V1`), `activePlatformRate` (`double`): gọi từ `GetMySessionsAsync`, `GetAdminSessionsAsync`, `GetSessionByIdAsync`, `JoinSessionAsync`, `LeaveSessionAsync`, `KeepAliveSessionAsync`, `CompleteSessionInternalAsync`.
4. **Logic xử lý chi tiết:**
   - Giải mã `state = ParseSystemState(p.GhiChuBuoiHoc)`.
   - Lấy `now = DateTime.UtcNow`.
   - Tính `hsDisconnected = !state.StudentLeaveUtc.HasValue && state.StudentUnloadUtc.HasValue && (now - state.StudentUnloadUtc.Value).TotalSeconds >= UnloadGraceSeconds;` (hằng số `6.0` giây tránh báo nhầm mất kết nối khi F5/reload).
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
### Nhóm D: Module 5 — Tìm Gia Sư, Quản Lý Lịch Rảnh & Đặt Lịch Ký Quỹ (`L334–L947`)

#### Hàm 25: `GetApprovedTutorsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetApprovedTutorsAsync`)
   - Vị trí: `L334–L435`
   - Chữ ký:
     ```csharp
     public async Task<List<TutorListItemDto>> GetApprovedTutorsAsync(
         int? maMonHoc = null,
         string? search = null,
         decimal? maxPrice = null,
         CancellationToken ct = default)
     ```
2. **Nhiệm vụ:** Truy vấn danh sách gia sư đã được Admin duyệt, tài khoản đang mở, kèm các môn được phép dạy (còn đang mở hiển thị `MonHoc.TrangThai == true`), số lượt đánh giá, điểm trung bình và các khung giờ rảnh khả dụng ở tương lai; hỗ trợ lọc theo môn, từ khóa tìm kiếm và mức giá tối đa.
3. **Input & Nguồn cung cấp Input:**
   - `maMonHoc` (`int?`), `search` (`string?`), `maxPrice` (`decimal?`), `ct` (`CancellationToken`): từ `TutoringScheduleController.GetTutors` (`GET api/tutoring/tutors`, `AllowAnonymous`, `DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs`, L14–L19), được gọi bởi BFF `Student/TutorsController.Index` (`DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs`, L26).
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.HoSoGiaoViens.AsNoTracking()` lọc `TrangThaiDuyet == DaDuyet`, `NguoiDung != null`, `TaiKhoan != null && TaiKhoan.TrangThai == true`; Include `LichRanhGiaoViens` thỏa `TrangThai == Trong && ThoiGianBatDau > now && MonHoc != null && MonHoc.TrangThai` và `MonHoc`.
   - Tải bảng tra cứu `subjectMap` từ `db.MonHocs`, danh sách `GiaoVien_MonHocs` đã duyệt **và có môn đang bật (`gm.MonHoc != null && gm.MonHoc.TrangThai`)**, cùng số lượng `DanhGias` nhóm theo `MaHoSoGiaoVien` (`reviewCounts`).
   - Duyệt từng giáo viên: lọc `maMonHoc`, `keyword`, và lọc `availableSlots` theo `TrangThai == Trong`, `ThoiGianBatDau > now`, `MonHoc != null && MonHoc.TrangThai`, `maMonHoc`, `maxPrice`. Nếu lọc `maxPrice` mà không có slot lẫn môn nào `<= maxPrice` thì bỏ qua. Tính `ratingAvg = reviewCount == 0 ? 0.0 : Math.Round(g.DanhGiaTB, 2);`.
   - Sắp xếp kết quả: ưu tiên có đánh giá (`TongDanhGia > 0`), `DanhGiaTB` giảm dần, `TongDanhGia` giảm dần, `SoNamKinhNghiem` giảm dần.
5. **Output & Nơi nhận Output:**
   - Trả về `List<TutorListItemDto>` về `TutoringScheduleController.GetTutors` -> `Student/TutorsController.Index` -> `Areas/Student/Views/Tutors/Index.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync`, `ToDictionaryAsync` trên `db.HoSoGiaoViens`, `db.MonHocs`, `db.GiaoVien_MonHocs`, `db.DanhGias`; các hàm nội bộ `AsUtc`, `EncodeRowVersion`.

---

#### Hàm 26: `GetTeacherScheduleAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetTeacherScheduleAsync`)
   - Vị trí: `L437–L467`
   - Chữ ký: `public async Task<TeacherSchedulePageDto> GetTeacherScheduleAsync(int maHoSoGiaoVien, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy toàn bộ lịch rảnh đã tạo của giáo viên (kèm tên học sinh nếu đã có người đặt) và danh sách môn học giáo viên đã được Admin duyệt **(chỉ lấy môn đang bật `m.TrangThai == true`)** để render màn hình quản lý lịch dạy.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `ct`: lấy từ `currentUser.GetCurrentTeacherId()` trong `TutoringScheduleController.GetMySchedule` (`GET api/tutoring/schedule/my`), do BFF `Teacher/ScheduleController.Index` gọi.
4. **Logic xử lý chi tiết:**
   - Truy vấn `db.LichRanhGiaoViens.AsNoTracking()` theo `MaHoSoGiaoVien` (kèm `DatLichs.HoSoHocSinh.NguoiDung`), sắp xếp giảm dần theo `ThoiGianBatDau`.
   - Truy vấn `approvedSubjectIds` từ `db.GiaoVien_MonHocs` (`TrangThaiDuyet == DaDuyet`), rồi lọc `db.MonHocs` với `approvedSubjectIds.Contains(m.MaMonHoc) && m.TrangThai`.
   - Map từng slot bằng `MapSlot(s, bookedStudent)`.
5. **Output & Nơi nhận Output:**
   - Trả về `TeacherSchedulePageDto(slotDtos, approvedSubjects)` về `TutoringScheduleController.GetMySchedule` -> `Teacher/ScheduleController.Index` -> `Areas/Teacher/Views/Schedule/Index.cshtml`.
   - Hàm bên ngoài được gọi: EF Core `ToListAsync` trên `db.LichRanhGiaoViens`, `db.GiaoVien_MonHocs`, `db.MonHocs`; hàm nội bộ `MapSlot`.

---

#### Hàm 27: `CreateSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.CreateSlotAsync`)
   - Vị trí: `L469–L526`
   - Chữ ký: `public async Task<Tv4ServiceResult<SlotDto>> CreateSlotAsync(int maHoSoGiaoVien, CreateSlotRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Tạo mới một khung giờ rảnh dạy 1-1 cho giáo viên sau khi kiểm tra học phí nguyên `[50.000đ..100.000.000đ]`, thời gian hợp lệ và chống trùng lịch dưới khóa `TeacherLock`.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `request` (`CreateSlotRequest`), `ct`: từ `TutoringScheduleController.CreateSlot` (`POST api/tutoring/schedule`), nguồn từ form `Teacher/ScheduleController.Create`.
4. **Logic xử lý chi tiết:**
   - Kiểm tra `request.GiaTien`: phải là số nguyên trong `[50000m, 100000000m]` (`request.GiaTien == decimal.Truncate(request.GiaTien)`), sai -> `400`.
   - Chuẩn hóa `start = NormalizeToUtc(request.ThoiGianBatDau)` và `end = NormalizeToUtc(request.ThoiGianKetThuc)`.
   - Kiểm tra biên thời gian:
     - `start <= DateTime.UtcNow.AddMinutes(10)` -> `400`.
     - `(end - start).TotalMinutes < 30` -> `400` (tối thiểu 30 phút chính xác theo hiệu thời gian).
     - `(end - start).TotalMinutes > 480` -> `400` (tối đa 480 phút).
   - Lấy khóa `teacherLock = TutoringConcurrencyLocks.GetTeacherLock(maHoSoGiaoVien)` (`WaitAsync`/`Release`):
     - Kiểm tra `eligibilityService.CanTeachAsync(maHoSoGiaoVien, request.MaMonHoc, ct)` (bao gồm cả `MonHoc.TrangThai == true`); nếu `false` -> `403`.
     - Kiểm tra trùng lịch trong `db.LichRanhGiaoViens` (`MaHoSoGiaoVien`, `TrangThai != DaHuy`, giao thoa `[start, end]`); trùng -> `409`.
     - Khởi tạo `LichRanhGiaoVien` (`TrangThai = Trong`, `RowVersion`), `SaveChangesAsync(ct)` và trả `201`.
5. **Output & Nơi nhận Output:**
   - `Tv4ServiceResult<SlotDto>` (`201` hoặc `400`/`403`/`409`) về `TutoringScheduleController.CreateSlot` -> `Teacher/ScheduleController.Create`.
   - Hàm bên ngoài được gọi: `ITeacherEligibilityService.CanTeachAsync`, `db.LichRanhGiaoViens`, `db.SaveChangesAsync`; nội bộ `TutoringConcurrencyLocks.GetTeacherLock`, `NormalizeToUtc`, `NextRowVersion`, `MapSlot`.

---

#### Hàm 28: `UpdateSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.UpdateSlotAsync`)
   - Vị trí: `L528–L618`
   - Chữ ký: `public async Task<Tv4ServiceResult<SlotDto>> UpdateSlotAsync(int maHoSoGiaoVien, int maLichRanh, UpdateSlotRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Cập nhật thông tin khung giờ rảnh đang `Trong`, bảo vệ đồng thời bằng thứ tự khóa `TeacherLock -> _slotLocks` và Optimistic Concurrency (`RowVersion`).
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien` (`int`), `maLichRanh` (`int`), `request` (`UpdateSlotRequest`), `ct`: từ `TutoringScheduleController.UpdateSlot`, nguồn từ `Teacher/ScheduleController.Update`.
4. **Logic xử lý chi tiết:**
   - Kiểm tra sớm `GiaTien` nguyên `[50.000..100.000.000]`, `start > now + 10m`, `(end - start).TotalMinutes` trong `[30, 480]` -> sai trả `400`.
   - Khóa `teacherLock = TutoringConcurrencyLocks.GetTeacherLock(maHoSoGiaoVien)`, bên trong khóa tiếp `slotLock = GetSlotLock(maLichRanh)` (release theo thứ tự ngược trong `finally`):
     - Tìm `slot` theo `maLichRanh`: không thấy (`404`), khác giáo viên (`403`), khác `Trong` (`409`).
     - Kiểm tra `eligibilityService.CanTeachAsync(maHoSoGiaoVien, request.MaMonHoc, ct)` -> `403` nếu false (chặn đổi sang môn đã ẩn).
     - Kiểm tra `RowVersionBase64`, kiểm tra trùng lịch với slot khác (`409`), cập nhật `MaMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien`, `SaveChangesAsync` (bắt `DbUpdateConcurrencyException` -> `409`).
5. **Output & Nơi nhận Output:**
   - `Tv4ServiceResult<SlotDto>` (`200` hoặc `400/403/404/409`) về `TutoringScheduleController.UpdateSlot` -> `Teacher/ScheduleController.Update`.
   - Hàm bên ngoài được gọi: `ITeacherEligibilityService.CanTeachAsync`, `db.LichRanhGiaoViens`, `db.SaveChangesAsync`; nội bộ `TutoringConcurrencyLocks.GetTeacherLock`, `GetSlotLock`, `NormalizeToUtc`, `NextRowVersion`, `MapSlot`.

---

#### Hàm 29: `DeleteSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.DeleteSlotAsync`)
   - Vị trí: `L620–L654`
   - Chữ ký: `public async Task<Tv4ServiceResult<bool>> DeleteSlotAsync(int maHoSoGiaoVien, int maLichRanh, CancellationToken ct = default)`
2. **Nhiệm vụ:** Xóa khung giờ rảnh của giáo viên khi chưa có học sinh đặt và vẫn ở trạng thái `Trong`.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoGiaoVien`, `maLichRanh`, `ct`: từ `TutoringScheduleController.DeleteSlot` -> `Teacher/ScheduleController.Delete`.
4. **Logic xử lý chi tiết:** Giữ nguyên cơ chế khóa `GetSlotLock(maLichRanh)`, kiểm tra `404`/`403`, kiểm tra `DatLichs.AnyAsync` và `TrangThai != Trong` (`409`), `Remove` và `SaveChangesAsync`.
5. **Output & Nơi nhận Output:** `Tv4ServiceResult<bool>` về `TutoringScheduleController.DeleteSlot`.

---

#### Hàm 30: `GetSlotForBookingAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetSlotForBookingAsync`)
   - Vị trí: `L656–L686`
   - Chữ ký: `public async Task<Tv4ServiceResult<BookingConfirmDto>> GetSlotForBookingAsync(int maLichRanh, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy thông tin chi tiết khung giờ học cùng chính sách hủy buổi đang hiệu lực cho màn hình xác nhận đặt lịch, đồng thời chặn ngay nếu slot đã quá giờ bắt đầu, môn bị Admin tạm ngưng hoặc giáo viên hết điều kiện dạy.
3. **Input & Nguồn cung cấp Input:**
   - `maLichRanh` (`int`), `ct`: từ `TutoringBookingsController.GetSlotForBooking` -> `Student/TutorsController.Book`.
4. **Logic xử lý chi tiết:**
   - Nạp `slot` (`AsNoTracking`, Include `MonHoc`, `HoSoGiaoVien.NguoiDung`). Không thấy -> `404`; `slot.TrangThai != Trong` -> `409`.
   - Kiểm tra bổ sung: `AsUtc(slot.ThoiGianBatDau) <= DateTime.UtcNow` -> `400`; `slot.MonHoc == null || !slot.MonHoc.TrangThai` -> `400`; `!await eligibilityService.CanTeachAsync(slot.MaHoSoGiaoVien, slot.MaMonHoc, ct)` -> `400`.
   - Lấy `ChinhSachHuys` đang hiệu lực (fallback chính sách mặc định 48h/100%).
5. **Output & Nơi nhận Output:** `Tv4ServiceResult<BookingConfirmDto>` về `TutoringBookingsController.GetSlotForBooking` -> `Student/TutorsController.Book` -> `Book.cshtml`.

---

#### Hàm 31: `BookSlotAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.BookSlotAsync`)
   - Vị trí: `L688–L873`
   - Chữ ký: `public async Task<Tv4ServiceResult<BookingDto>> BookSlotAsync(int maHoSoHocSinh, CreateBookingRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Thực hiện đặt lịch học 1-1 nguyên tử (atomic) dưới chuỗi khóa `StudentLock -> _slotLocks` để vừa chống 2 học sinh đặt cùng một slot, vừa chống 1 học sinh gửi 2 request song song gây đặt lịch trùng giờ hoặc rút ví vượt số dư.
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoHocSinh` (`int`), `request` (`CreateBookingRequest`), `ct`: từ `TutoringBookingsController.BookSlot` -> `Student/TutorsController.ConfirmBook`.
4. **Logic xử lý chi tiết:**
   - Khóa `studentLock = TutoringConcurrencyLocks.GetStudentLock(maHoSoHocSinh)`, bên trong khóa tiếp `slotLock = GetSlotLock(request.MaLichRanh)`:
     - Kiểm tra `student` (`404`), `slot` (`404`), chống tự đặt (`400`), `slot.TrangThai != Trong || DatLichs.AnyAsync` (`409`), `AsUtc(slot.ThoiGianBatDau) <= DateTime.UtcNow` (`400`), **`slot.MonHoc == null || !slot.MonHoc.TrangThai`** (`400`), trùng lịch học sinh (`409`), `eligibilityService.CanTeachAsync` (`400`), `RowVersion` (`400`/`409`).
     - Mở transaction `tx`, chuyển `slot.TrangThai = DaDat`, tạo `DatLich`, gọi `walletService.TamGiuTienDatLichAsync`, tạo `PhienHoc1V1`, commit, gửi thông báo tới HS/GV và trả `201`. (Lỗi -> rollback transaction hoặc `RollbackInMemoryBookingAsync`).
5. **Output & Nơi nhận Output:**
   - `Tv4ServiceResult<BookingDto>` (`201` hoặc `400/404/409/500`) về `TutoringBookingsController.BookSlot` -> `Student/TutorsController.ConfirmBook`.
   - Hàm bên ngoài được gọi: `ITeacherEligibilityService.CanTeachAsync`, `IWalletService.TamGiuTienDatLichAsync`, `INotificationService.TaoThongBaoAsync`, `db.Database.BeginTransactionAsync`, `db.SaveChangesAsync`; nội bộ `TutoringConcurrencyLocks.GetStudentLock`, `GetSlotLock`, `RollbackInMemoryBookingAsync`, `MapBooking`.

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
### Nhóm F: Module 6 — Phòng Học Live 1-1, Điểm Danh, KeepAlive, Logout & Bộ Máy Tự Động Xử Lý (`L1156–L2843`)

#### Hàm 39: `JoinSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.JoinSessionAsync`)
   - Vị trí: `L1156–L1354`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> JoinSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default)`
2. **Nhiệm vụ:** Ghi nhận điểm danh vào phòng học/phòng chờ 1-1 cho học sinh hoặc giáo viên (hoặc quay lại phòng), thực thi ngay các quy tắc phòng học: khóa theo `MaDatLich`, chống học sinh trục lợi yêu cầu hủy sát giờ (`CRITICAL-3`), bảo vệ 96% & khi HS rời trước cho giáo viên (`CRITICAL-1`/`HIGH-2`), đánh dấu `HS_DROPPED=1` nếu HS rời bỏ dở (`CRITICAL-2`/`UX-LOGIC-3`), và cập nhật dấu vết heartbeat `AliveUtc = now`.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `ct`: từ `TutoringSessionsController.JoinSession` (`POST api/tutoring/sessions/{id}/join`), được gọi bởi `ClassroomController.Room` và `ClassroomController.Rejoin`.
4. **Logic xử lý chi tiết:**
   - Gọi `GetBookingIdBySessionAsync(maPhienHoc, ct)` -> null trả `404`; khóa `gate = TutoringConcurrencyLocks.GetBookingLock(maDatLich.Value)`.
   - Gọi `LoadSessionForProcessingAsync(maPhienHoc, ct)`: kiểm tra `404`, `DaHuy` (`400`), quyền (`403`), Admin chỉ xem (`403`).
   - **Yêu cầu hủy `ChoDuyet` (`CRITICAL-3`):** Nếu `YeuCauHuyBuoi.TrangThai == ChoDuyet`:
     - Chặn `409` đối với Học sinh hoặc Admin, **NGOẠI TRỪ** trường hợp `isTeacher && !isStudent && YeuCauHuyBuoi.MaNguoiDungHuy == studentUserIdCheck` (`allowTeacherJoinDespiteStudentCancel`) — cho phép Giáo viên vẫn vào phòng dạy để tránh bị học sinh gửi hủy sát giờ làm kẹt điểm danh và trục lợi hoàn 100%.
   - Nếu `session.DaHoanThanhNghiemThu` -> trả `200 Ok` kèm `MapSession`.
   - Kiểm tra khung thời gian phòng học (`slot != null`): `now < start - 15p` (`400`), `now > end + 2h` (`400`).
   - Gọi `TryPromoteExpiredUnloadAsync(session, now, ct)` và `EvaluateInitial15MinNoShowForSessionAsync(session, now, ct)` (`handled` -> `409`).
   - Đọc `state = ParseSystemState(session.GhiChuBuoiHoc)`:
     - **Nhánh Giáo viên (`isTeacher`):**
       - Nếu có `TeacherLeaveUtc`: tính `requiredAt = GetRequiredCompletionUtc(...)`, `leftBeforeRequired = !requiredAt.HasValue || gvLeftUtc < requiredAt.Value`, `studentLeftEarlier = state.StudentLeaveUtc.HasValue && AsUtc(StudentLeaveUtc) <= gvLeftUtc`. Chỉ khi `leftBeforeRequired && !studentLeftEarlier && (now - gvLeftUtc).TotalMinutes >= 30` mới gọi `AutoRefundTeacherLeaveViolationInternalAsync` (vi phạm -> `409`). Ngược lại -> `hadSignificantLeave = true`.
       - Hoặc nếu `TeacherAbsent` hoặc `(TeacherUnloadUtc && elapsed >= UnloadGraceSeconds)` -> `hadSignificantLeave = true`.
       - Xóa `TeacherLeaveUtc`, `TeacherUnloadUtc`, `TeacherAbsent` và gắn **`TeacherAliveUtc = now`**.
     - **Nhánh Học sinh (`isStudent`):**
       - Nếu có `StudentLeaveUtc`: tính `effectiveLeaveStart = hsLeftUtc < startUtc ? startUtc : hsLeftUtc`; nếu `(now >= startUtc + 15p) && (now - effectiveLeaveStart).TotalMinutes >= 15` VÀ giáo viên đang có mặt (`GioVaoGiaoVien.HasValue && !state.TeacherLeaveUtc.HasValue && !state.TeacherAbsent`) -> gọi `CompleteSessionInternalAsync(session, ..., ct, markStudentDropped: true)` (gắn `HS_DROPPED=1` và trả `409`). Ngược lại -> `hadSignificantLeave = true`.
       - Hoặc nếu `StudentAbsent` hoặc `(StudentUnloadUtc && elapsed >= UnloadGraceSeconds)` -> `hadSignificantLeave = true`.
       - Xóa `StudentLeaveUtc`, `StudentUnloadUtc`, `StudentAbsent` và gắn **`StudentAliveUtc = now`**.
   - Ghi nhận giờ vào lần đầu: `GioVaoHocSinh ??= now`, `GioVaoGiaoVien ??= now`, `ThoiGianVaoThucTe ??= now`; chuyển trạng thái `DangDienRa`/`DangHoc` và `SaveChangesAsync(ct)`; gửi thông báo qua `SafeNotifyAsync`.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` (`200` hoặc `400/403/404/409`) về `TutoringSessionsController.JoinSession` -> `ClassroomController.Room` / `Rejoin`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync`, `db.SaveChangesAsync`; nội bộ `GetBookingIdBySessionAsync`, `TutoringConcurrencyLocks.GetBookingLock`, `LoadSessionForProcessingAsync`, `GetRequiredCompletionUtc`, `TryPromoteExpiredUnloadAsync`, `EvaluateInitial15MinNoShowForSessionAsync`, `AutoRefundTeacherLeaveViolationInternalAsync`, `CompleteSessionInternalAsync`, `WithSystemState`, `MapSession`.

---

#### Hàm 40: `LeaveSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.LeaveSessionAsync`)
   - Vị trí: `L1356–L1578`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> LeaveSessionAsync(int maNguoiDung, string role, int maPhienHoc, bool isExplicitExit = true, CancellationToken ct = default)`
2. **Nhiệm vụ:** Ghi nhận người dùng rời phòng học ở 2 chế độ với đầy đủ rào chắn theo **Quyết định #2 (phòng chờ trước giờ bắt đầu)**, **UX-LOGIC-1 (miễn sau giờ kết thúc)** và **CRITICAL-1 (miễn GV sau 96% thời lượng)**:
   - `isExplicitExit = true`: nhấn "Rời khỏi phòng" hoặc chuyển hướng khỏi phòng học.
   - `isExplicitExit = false` (`mode=unload` từ `pagehide`): đóng tab/reload.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `isExplicitExit`, `ct`: từ `TutoringSessionsController.LeaveSession` (`POST api/tutoring/sessions/{id}/leave?mode=...`), nguồn từ `ClassroomController.Leave` và `ClassroomController.LeaveBeacon`.
4. **Logic xử lý chi tiết:**
   - Gọi `GetBookingIdBySessionAsync(maPhienHoc, ct)` -> null `404`; khóa `gate = TutoringConcurrencyLocks.GetBookingLock(maDatLich.Value)`.
   - Kiểm tra null (`404`), phân quyền (`403`), đã nghiệm thu (`409`), đã hủy (`400`). Tính `startUtc`, `endUtc`, `requiredAt = GetRequiredCompletionUtc(startUtc, endUtc)`.
   - **Nếu là Học sinh (`isStudent && !isTeacher`):**
     - Chưa điểm danh (`GioVaoHocSinh == null`) -> `400`.
     - Nếu `!isExplicitExit` (unload):
       - Nếu `StudentAliveUtc` vừa cập nhật trong `<= 2.5 giây` -> bỏ qua beacon cũ (`200`).
       - Nếu `now >= endUtc` -> trả `200` không gắn tag unload.
       - Ngược lại gắn `StudentUnloadUtc = now`, `SaveChangesAsync`.
     - Nếu `isExplicitExit`:
       - **Phòng chờ `< startUtc` (Quyết định #2):** Thu hồi điểm danh: set `session.GioVaoHocSinh = null`, xóa toàn bộ `StudentLeaveUtc`, `StudentUnloadUtc`, `StudentAbsent`, `StudentAliveUtc = null`; nếu cả HS và GV đều `GioVao == null` và `DatLich.TrangThai == DangDienRa` thì hoàn trả `PhienHoc1V1 = ChuaDienRa`, `ThoiGianVaoThucTe = null`, `DatLich = DaDat`, `LichRanh = DaDat`; gửi thông báo tới Giáo viên về việc HS rời phòng chờ trước giờ và trả `200`.
       - **Sau giờ kết thúc `>= endUtc` (`UX-LOGIC-1`):** Trả `200` mà không gắn `HS_ROI` hay thông báo phạt.
       - **Trong ca học `[startUtc, endUtc)`:** Gắn `StudentLeaveUtc = now`, xóa `StudentUnloadUtc`, gửi thông báo cho giáo viên về quy định 15 phút.
   - **Nếu là Giáo viên:**
     - Chưa điểm danh (`GioVaoGiaoVien == null`) -> `400`.
     - Nếu `!isExplicitExit` (unload): bỏ qua nếu `TeacherAliveUtc <= 2.5 giây`, hoặc nếu `now >= endUtc` hay `now >= requiredAt`; ngược lại gắn `TeacherUnloadUtc = now`.
     - Nếu `isExplicitExit`:
       - **Phòng chờ `< startUtc` (Quyết định #2):** Thu hồi điểm danh (`GioVaoGiaoVien = null`, xóa flag GV, hoàn trả `ChuaDienRa`/`DaDat` nếu cả 2 null), gửi thông báo tới Học sinh và trả `200`.
       - **Sau `endUtc` (`UX-LOGIC-1`):** Trả `200` không phạt.
       - **Đạt ngưỡng `>= requiredAt` (96% thời lượng — `CRITICAL-1`):** Xóa `TeacherUnloadUtc` (nếu có) và trả `200` không gắn `GV_ROI` hay phạt 30 phút.
       - **Trước 96% trong ca học:** Gắn `TeacherLeaveUtc = now`, xóa `TeacherUnloadUtc`, gửi thông báo quy định 30 phút cho học sinh.
5. **Output & Nơi nhận Output:**
   - Trả về `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.LeaveSession` -> `ClassroomController.Leave` (redirect ra khỏi phòng kèm thông báo phù hợp nếu `< startUtc`) / `LeaveBeacon`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync`, `db.SaveChangesAsync`; nội bộ `GetBookingIdBySessionAsync`, `TutoringConcurrencyLocks.GetBookingLock`, `LoadSessionForProcessingAsync`, `GetRequiredCompletionUtc`, `WithSystemState`, `MapSession`.

---

#### Hàm 41: `KeepAliveSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.KeepAliveSessionAsync`)
   - Vị trí: `L1580–L1632`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> KeepAliveSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct = default)`
2. **Nhiệm vụ:** Nhận nhịp heartbeat định kỳ (`2.5s` dự phòng lúc mới mở + mỗi `45s` + `pageshow`) từ trình duyệt đang mở phòng học để cập nhật dấu mốc sống `StudentAliveUtc`/`TeacherAliveUtc = now` và xóa tag `_UNLOAD` khi người dùng F5/reload.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `ct`: từ `TutoringSessionsController.KeepAliveSession` (`POST api/tutoring/sessions/{id}/keep-alive`) -> `ClassroomController.KeepAlive` <- `sendKeepAlive()` trong `tv4-tutoring.js`.
4. **Logic xử lý chi tiết:**
   - Gọi `GetBookingIdBySessionAsync(maPhienHoc, ct)` -> null `404`; khóa `gate = TutoringConcurrencyLocks.GetBookingLock(maDatLich.Value)`.
   - Nếu buổi học chưa nghiệm thu và chưa hủy: cập nhật `StudentAliveUtc = now` (với HS) hoặc `TeacherAliveUtc = now` (với GV), đồng thời xóa `StudentUnloadUtc`/`TeacherUnloadUtc = null` nếu chưa có `_ROI` và chưa `_ABSENT`. Nếu `updated != state` thì `SaveChangesAsync`.
5. **Output & Nơi nhận Output:**
   - `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.KeepAliveSession` -> `ClassroomController.KeepAlive`.
   - Hàm bên ngoài được gọi: `db.SaveChangesAsync`; nội bộ `GetBookingIdBySessionAsync`, `TutoringConcurrencyLocks.GetBookingLock`, `LoadSessionForProcessingAsync`, `ParseSystemState`, `WithSystemState`, `MapSession`.

---

#### Hàm 42: `HandleUserLoggedOutAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.HandleUserLoggedOutAsync`)
   - Vị trí: `L1634–L1817`
   - Chữ ký: `public async Task<int> HandleUserLoggedOutAsync(int maNguoiDung, CancellationToken ct = default)`
2. **Nhiệm vụ:** Thực thi quy tắc đăng xuất liên quan các phiên học chưa hết giờ:
   - Nếu `checkNow < startUtc` (**Quyết định #2**): hủy điểm danh phòng chờ (`GioVao = null`, xóa flag, hoàn trả `ChuaDienRa`/`DaDat` nếu cả 2 null) và thông báo đối phương thay vì phạt vắng mặt.
   - Nếu `checkNow >= startUtc`: miễn phạt nếu GV đã đạt `>= requiredAt` (96%); ngược lại đánh dấu `_ABSENT=1` và kích hoạt `_ROI`.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung` (`int`), `ct`: gọi từ `AuthController.Logout` (`POST api/auth/logout`).
4. **Logic xử lý chi tiết:**
   - Truy vấn `candidateSessions` (`MaPhienHoc`, `MaDatLich`) thỏa chưa nghiệm thu, `DaDat`/`DangDienRa`, `ThoiGianBatDau <= now + 15m`, `ThoiGianKetThuc > now`.
   - Với mỗi item, khóa `gate = TutoringConcurrencyLocks.GetBookingLock(item.MaDatLich)`:
     - Tính `startUtc`, `requiredAt = GetRequiredCompletionUtc(startUtc, slot.ThoiGianKetThuc)`.
     - Nếu `checkNow < startUtc`: reset `GioVaoHocSinh`/`GioVaoGiaoVien = null`, xóa flags `ROI/UNLOAD/ALIVE/ABSENT`, hoàn trả `ChuaDienRa`/`DaDat` nếu cả 2 null, `SaveChangesAsync`, gửi `SafeNotifyAsync` báo đối phương đã đăng xuất khỏi phòng chờ.
     - Nếu `checkNow >= startUtc`: với GV đã đạt `checkNow >= requiredAt` và chưa `_ABSENT`, chỉ xóa `TeacherUnloadUtc` (nếu có) rồi `continue` không phạt (`CRITICAL-1`); các trường hợp còn lại gắn `_ABSENT=1`, `_ROI = state.LeaveUtc ?? checkNow`, xóa `_UNLOAD`, gửi thông báo kích hoạt 15p/30p.
5. **Output & Nơi nhận Output:**
   - Trả về `int` (`updatedCount`) về `AuthController.Logout`.
   - Hàm bên ngoài được gọi: `INotificationService.TaoThongBaoAsync`, `db.SaveChangesAsync`, `db.ChangeTracker.Clear()`, `ILogger.LogWarning`; nội bộ `TutoringConcurrencyLocks.GetBookingLock`, `LoadSessionForProcessingAsync`, `GetRequiredCompletionUtc`, `WithSystemState`.

---

#### Hàm 43: `CompleteSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.CompleteSessionAsync`)
   - Vị trí: `L1819–L1881`
   - Chữ ký: `public async Task<Tv4ServiceResult<SessionDto>> CompleteSessionAsync(int maNguoiDung, string role, int maPhienHoc, CompleteSessionRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Kiểm tra phân quyền và điều kiện nghiệp vụ trước khi ủy quyền cho `CompleteSessionInternalAsync`.
3. **Input & Nguồn cung cấp Input:**
   - `maNguoiDung`, `role`, `maPhienHoc`, `request`, `ct`: từ `TutoringSessionsController.CompleteSession` -> `ClassroomController.Complete` / `Teacher/ClassroomsController.Complete`.
4. **Logic xử lý chi tiết:**
   - Gọi `GetBookingIdBySessionAsync(maPhienHoc, ct)` -> `404`; khóa `gate = TutoringConcurrencyLocks.GetBookingLock(maDatLich.Value)`.
   - Kiểm tra quyền/trạng thái, kiểm tra `DateTime.UtcNow < AsUtc(scheduledSlot.ThoiGianBatDau)` (`400`), kiểm tra GV đã điểm danh & không tạm rời phòng, tính ngưỡng 96% thống nhất bằng `requiredAt = GetRequiredCompletionUtc(slot.ThoiGianBatDau, slot.ThoiGianKetThuc)`, nếu chưa đạt trả `400`. Gọi `CompleteSessionInternalAsync(session, request, ct)`.
5. **Output & Nơi nhận Output:** `Tv4ServiceResult<SessionDto>` về `TutoringSessionsController.CompleteSession`.

---

#### Hàm 44: `CompleteSessionInternalAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L1883–L1973`
   - Chữ ký:
     ```csharp
     private async Task<Tv4ServiceResult<SessionDto>> CompleteSessionInternalAsync(
         PhienHoc1V1 session,
         CompleteSessionRequest request,
         CancellationToken ct,
         bool markStudentDropped = false)
     ```
2. **Nhiệm vụ:** Thực hiện lõi nghiệm thu phiên học & quyết toán chia doanh thu (`QuyetToanBuoiHocAsync`), làm sạch các tag tạm đồng thời **bảo toàn `StudentAbsent` và gắn `StudentDropped` (`[SYS:HS_DROPPED=1]`) nếu `markStudentDropped == true`** để chặn đánh giá sai quy định (`UX-LOGIC-3`).
3. **Input & Nguồn cung cấp Input:**
   - `session`, `request`, `ct`, `markStudentDropped`: gọi từ `JoinSessionAsync` (`markStudentDropped: true` khi HS bỏ dở >= 15p), `CompleteSessionAsync`, `AutoCompleteOverdueSessionsAsync` (Pass 1B truyền `markStudentDropped: true`, Pass 2 giữ default `false`), `EvaluateInitial15MinNoShowForSessionAsync`.
4. **Logic xử lý chi tiết:**
   - Kiểm tra bảo vệ lần cuối (`404`/`400`/`409`), mở transaction `tx`, gọi `walletService.QuyetToanBuoiHocAsync(session.MaDatLich, ct)` trước khi đổi trạng thái DB.
   - Đọc `currentState = ParseSystemState(session.GhiChuBuoiHoc)`, strip tag trên `rawNote`, rồi ghi lại bằng `WithSystemState(cleanNote, new SessionSystemState(..., StudentAbsent: currentState.StudentAbsent, TeacherAbsent: false, StudentDropped: currentState.StudentDropped || markStudentDropped, StartedOk: false))`.
   - Cập nhật `PhienHoc1V1` (`DaHoanThanh`), `DatLich` (`HoanThanh`), `LichRanhGiaoVien` (`HoanThanh`), `SaveChangesAsync`, commit transaction và gửi thông báo tới hai bên.
5. **Output & Nơi nhận Output:** `Tv4ServiceResult<SessionDto>`.

---

#### Hàm 45: `AutoCompleteOverdueSessionsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.AutoCompleteOverdueSessionsAsync`)
   - Vị trí: `L1975–L2255`
   - Chữ ký: `public async Task<int> AutoCompleteOverdueSessionsAsync(CancellationToken ct = default)`
2. **Nhiệm vụ:** Bộ máy quét nền chạy mỗi 15 giây thực hiện 5 Pass xử lý tự động các phiên học 1-1, khóa đồng bộ từng ca bằng **`TutoringConcurrencyLocks.GetBookingLock(item.MaDatLich)`**:
   - **Pass 0:** Gọi `TryPromoteExpiredUnloadAsync` cho các phiên chứa `_UNLOAD=`.
   - **Pass 1:** Quá `ThoiGianBatDau + 15 phút` chưa có `STARTED_OK=1` -> gọi `EvaluateInitial15MinNoShowForSessionAsync`.
   - **Pass 1A:** Giáo viên `[SYS:GV_ROI=...]` >= 30 phút (chỉ khi HS chưa rời trước: `!(hsLeftAt <= gvLeftUtc)` — `HIGH-2`) -> khóa `BookingLock` và gọi `AutoRefundTeacherLeaveViolationInternalAsync` (kiểm tra thêm ngưỡng `< 96%` ở bên trong).
   - **Pass 1B:** Học sinh `[SYS:HS_ROI=...]` và đã qua mốc `startUtc + 15p` với `(now - Max(hsLeftUtc, startUtc)).TotalMinutes >= 15` (`CRITICAL-2`), giáo viên vẫn có mặt (`!TeacherLeaveUtc && !TeacherAbsent`) -> gọi `CompleteSessionInternalAsync(..., markStudentDropped: true)`.
   - **Pass 2:** Phiên học quá hạn `>= ThoiGianKetThuc + 2 giờ` -> hoàn thành hoặc hoàn tiền qua `AutoRefundNoShowSessionInternalAsync`.
3. **Input & Nguồn cung cấp Input:** `ct` từ `SessionAutoCompletionService.ExecuteAsync`.
4. **Logic xử lý chi tiết:** Dùng `handledSessionIds`, lock `GetBookingLock(item.MaDatLich)`, nạp `LoadSessionForProcessingAsync` (trừ Pass 1A tự reload trong lock), kiểm tra kép chống race condition, bọc `try-catch` với `ChangeTracker.Clear()`.
5. **Output & Nơi nhận Output:** `int` (`count`) về `SessionAutoCompletionService.ExecuteAsync`.

---

#### Hàm 46: `TryPromoteExpiredUnloadAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L2257–L2405`
   - Chữ ký: `private async Task<bool> TryPromoteExpiredUnloadAsync(PhienHoc1V1 session, DateTime now, CancellationToken ct)`
2. **Nhiệm vụ:** Thực thi xử lý trạng thái `_UNLOAD` khi đóng tab/mất kết nối:
   - **Trước giờ bắt đầu (`UnloadUtc < startUtc`, Quyết định #2):** Nếu vẫn chưa tới `startUtc` và đã quá 10 phút unload, HOẶC đã sang mốc `>= startUtc + 6 giây` (`UnloadGraceSeconds`), tự động hủy điểm danh (`GioVao = null`), xóa tag `UNLOAD/ALIVE/ROI/ABSENT`, hoàn trả `ChuaDienRa`/`DaDat` nếu cả 2 null và thông báo cho đối phương (tuyệt đối không nâng cấp thành `_ABSENT`/`_ROI` phạt vắng mặt trong giờ học).
   - **Sau giờ kết thúc (`>= endUtc`) hoặc GV đã đạt `>= requiredAt` (96% — `CRITICAL-1`):** Chỉ xóa tag `_UNLOAD`, không phạt.
   - **Trong giờ học và quá 10 phút:** Nâng cấp thành `_ABSENT=1` + `_ROI`, đồng thời tính số phút đếm ngược thực tế còn lại (`hsRemainMinutes` / `gvRemainMinutes` — `UX-LOGIC-2`) đưa vào nội dung thông báo gửi đối phương.
3. **Input & Nguồn cung cấp Input:** `session`, `now`, `ct` từ `JoinSessionAsync` và Pass 0 `AutoCompleteOverdueSessionsAsync`.
4. **Logic xử lý chi tiết:** Tính `startUtc`, `endUtc`, `requiredAt`; đánh giá `resetStudentWaiting`/`resetTeacherWaiting`, `clearStudentUnloadAfterEnd`/`clearTeacherUnloadAfterEndOrRequired`, `promoteStudent`/`promoteTeacher`; lưu DB và `SafeNotifyAsync`.
5. **Output & Nơi nhận Output:** `Task<bool>` (`resetStudentWaiting || resetTeacherWaiting || promoteStudent || promoteTeacher`).

---

#### Hàm 47: `EvaluateInitial15MinNoShowForSessionAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L2407–L2480`
   - Chữ ký:
     ```csharp
     private async Task<(bool Handled, string? Message)> EvaluateInitial15MinNoShowForSessionAsync(
         PhienHoc1V1 session,
         DateTime now,
         CancellationToken ct)
     ```
2. **Nhiệm vụ:** Đánh giá 3 kịch bản vắng mặt sau 15 phút đầu giờ (`now >= startUtc.AddMinutes(15)`), đồng thời trước khi kiểm tra TH1/TH2/TH3 sẽ quét nốt trường hợp `_UNLOAD < startUtc` còn sót lại để reset `GioVao = null` (**Quyết định #2**: vào phòng chờ sớm nhưng thoát tab trước giờ bắt đầu và không quay lại trước `startUtc` thì không được tính điểm danh).
3. **Input & Nguồn cung cấp Input:** `session`, `now`, `ct` từ `JoinSessionAsync` và Pass 1 `AutoCompleteOverdueSessionsAsync`.
4. **Logic xử lý chi tiết:**
   - Kiểm tra `state.StudentUnloadUtc < startUtc` / `state.TeacherUnloadUtc < startUtc` -> xóa `GioVao` + `UnloadUtc` + `AliveUtc` và `SaveChangesAsync`.
   - Tính `studentPresent = GioVaoHocSinh.HasValue && !state.StudentAbsent` và `teacherPresent = GioVaoGiaoVien.HasValue && !state.TeacherAbsent`.
   - Thực thi: Cả 2 có mặt (`STARTED_OK=1`), TH1 (`AutoRefundNoShowSessionInternalAsync(..., bothAbsent: false)`), TH2 (`CompleteSessionInternalAsync`), TH3 (`AutoRefundNoShowSessionInternalAsync(..., bothAbsent: true)`).
5. **Output & Nơi nhận Output:** `(bool Handled, string? Message)`.

---

#### Hàm 48: `AutoRefundNoShowSessionInternalAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L2482–L2656`
   - Chữ ký: `private async Task<bool> AutoRefundNoShowSessionInternalAsync(int sessionId, bool bothAbsent, CancellationToken ct)`
2. **Nhiệm vụ:** Tự động hủy buổi học và hoàn 100% học phí về ví học sinh khi GV hoặc cả hai vắng mặt (hàm caller bắt buộc giữ `TutoringConcurrencyLocks.GetBookingLock(maDatLich)`). Ghi chú giao dịch hoàn tiền luôn chứa cả `[DatLich:#{booking.MaDatLich}] [YeuCauHuy:#{yc.MaYeuCauHuy}]` để truy vết chuẩn hóa.
3. **Input & Nguồn cung cấp Input:** `sessionId`, `bothAbsent`, `ct` từ Pass 2 và `EvaluateInitial15MinNoShowForSessionAsync`.
4. **Logic xử lý chi tiết:** Nạp lại từ DB, tạo/cập nhật `YeuCauHuyBuoi`, gọi `walletService.HoanTienHuyLichAsync`, cập nhật `DaHuy`/`VangMat`, gửi `SafeNotifyAsync` tới HS và GV.
5. **Output & Nơi nhận Output:** `Task<bool>`.

---

#### Hàm 49: `AutoRefundTeacherLeaveViolationInternalAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `private`
   - Vị trí: `L2658–L2843`
   - Chữ ký: `private async Task<bool> AutoRefundTeacherLeaveViolationInternalAsync(int sessionId, DateTime gvLeftAtUtc, CancellationToken ct)`
2. **Nhiệm vụ:** Xử lý vi phạm khi giáo viên tạm rời phòng `>= 30 phút` (caller phải giữ `BookingLock`), kèm 2 lớp bảo vệ mới:
   - **`CRITICAL-1` (Ngưỡng 96%):** Nếu `gvLeftUtc >= GetRequiredCompletionUtc(start, end)` -> xóa `TeacherLeaveUtc`/`TeacherUnloadUtc`/`TeacherAbsent`, `SaveChangesAsync` và trả `false` (không phạt).
   - **`HIGH-2` (HS rời trước):** Nếu `StudentLeaveUtc <= gvLeftUtc` -> trả `false` (không phạt giáo viên vì học sinh đã rời bỏ trước).
3. **Input & Nguồn cung cấp Input:** `sessionId`, `gvLeftAtUtc`, `ct` từ `JoinSessionAsync` và Pass 1A `AutoCompleteOverdueSessionsAsync`.
4. **Logic xử lý chi tiết:** Kiểm tra tái xác nhận `latestState.TeacherLeaveUtc` >= 30 phút, kiểm tra `< requiredAt` và `!studentLeftEarlier`, tính hoàn 100% (`< 50%`) hoặc 60% (`>= 50%`), gọi `walletService.HoanTienHuyLichAsync` với mô tả chứa `[DatLich:#...] [YeuCauHuy:#...]`, cập nhật trạng thái `DaHuy`/`VangMat`, gửi `SafeNotifyAsync`.
5. **Output & Nơi nhận Output:** `Task<bool>`.

---

### Nhóm G: Module 8 — Đánh Giá Buổi Học (`L2845–L3034`)

#### Hàm 50: `CreateReviewAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.CreateReviewAsync`)
   - Vị trí: `L2845–L2986`
   - Chữ ký: `public async Task<Tv4ServiceResult<ReviewDto>> CreateReviewAsync(int maHoSoHocSinh, CreateReviewRequest request, CancellationToken ct = default)`
2. **Nhiệm vụ:** Cho phép học sinh gửi đánh giá sao (1–5) và bình luận cho buổi học đã hoàn thành, kiểm tra `SoSao` hợp lệ và chặn học sinh vắng mặt hoặc rời bỏ giữa chừng (`UX-LOGIC-3`).
3. **Input & Nguồn cung cấp Input:**
   - `maHoSoHocSinh` (`int`), `request` (`CreateReviewRequest`), `ct`: từ `TutoringReviewsController.CreateReview` -> `Student/TutorsController.SubmitReview`.
4. **Logic xử lý chi tiết:**
   - Kiểm tra `request.SoSao is < 1 or > 5` -> `400`.
   - Nạp `booking`, kiểm tra `404`/`403`/`HoanThanh`/`GioVaoGiaoVien != null`/`GioVaoHocSinh != null`.
   - Giải mã `sessionState = ParseSystemState(booking.PhienHoc1V1.GhiChuBuoiHoc)`: nếu `sessionState.StudentAbsent || sessionState.StudentDropped` -> trả `400` ("Bạn không thể đánh giá buổi học đã vắng mặt hoặc rời phòng bỏ dở quá quy định.").
   - Chống đánh giá trùng (`409`), lưu `DanhGia`, tính lại `HoSoGiaoVien.DanhGiaTB` trong vòng lặp retry `maxAttempts = 3` chống `DbUpdateConcurrencyException`, commit và `SafeNotifyAsync` tới giáo viên.
5. **Output & Nơi nhận Output:** `Tv4ServiceResult<ReviewDto>` (`201` hoặc `400/403/404/409/500`).

---

#### Hàm 51: `GetTeacherReviewsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetTeacherReviewsAsync`)
   - Vị trí: `L2988–L3000`
   - Chữ ký: `public async Task<List<ReviewDto>> GetTeacherReviewsAsync(int maHoSoGiaoVien, CancellationToken ct = default)`
2. **Nhiệm vụ:** Lấy toàn bộ danh sách đánh giá của một giáo viên cụ thể theo thứ tự mới nhất trước.
3. **Input & Nguồn cung cấp Input:** `maHoSoGiaoVien`, `ct` từ `TutoringReviewsController.GetTeacherReviews`.
4. **Logic xử lý chi tiết:** Truy vấn `db.DanhGias.AsNoTracking()` lọc theo `MaHoSoGiaoVien`, sắp xếp giảm dần theo `NgayDanhGia`, map qua `MapReview`.
5. **Output & Nơi nhận Output:** `List<ReviewDto>`.

---

#### Hàm 52: `GetAdminReviewsAsync`
1. **Tên hàm, mức truy cập, vị trí dòng, chữ ký đầy đủ:**
   - Mức truy cập: `public` (triển khai `ITutoringService.GetAdminReviewsAsync`)
   - Vị trí: `L3002–L3034`
   - Chữ ký: `public async Task<List<ReviewDto>> GetAdminReviewsAsync(int? maDatLich = null, int? teacherId = null, int? studentId = null, int? minStars = null, int? maxStars = null, CancellationToken ct = default)`
2. **Nhiệm vụ:** Truy vấn toàn bộ đánh giá buổi học 1-1 cho Admin tra cứu với bộ lọc mã đặt lịch, giáo viên, học sinh và khoảng số sao (`minStars`–`maxStars`).
3. **Input & Nguồn cung cấp Input:** từ `TutoringReviewsController.GetAdminReviews` -> `Admin/TutoringController.Reviews`.
4. **Logic xử lý chi tiết:** Lọc tuần tự trên `db.DanhGias.AsNoTracking()`, sắp xếp giảm dần theo `NgayDanhGia`, map qua `MapReview`.
5. **Output & Nơi nhận Output:** `List<ReviewDto>`.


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
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<CancellationDto>> RequestCancellationAsync(int maNguoiDung, string role, CreateCancellationRequest request, CancellationToken ct = default)` (Dòng 169–377)
- **Nhiệm vụ chính:** Tiếp nhận yêu cầu hủy buổi học 1-1 từ Học sinh, Giáo viên hoặc Admin dưới khóa đồng thời `TutoringConcurrencyLocks.GetBookingLock(request.MaDatLich)`; kiểm tra điều kiện hợp lệ (bao gồm chặn spam gửi lại khi yêu cầu trước bị `TuChoi` đã vào cửa sổ `-15 phút`), tính `DungHan` và `SoTienDuocHoan`, lưu `YeuCauHuyBuoi` ở trạng thái `ChoDuyet` (Phương án A: luôn chờ Admin duyệt, chưa đụng ví) và gửi thông báo cho đối tác + tất cả Admin (cả legacy `TaiKhoan_VaiTros` lẫn ASP.NET Identity `UserRoles`).
- **Input & Nguồn cấp Input:** `maNguoiDung` (claim `donet:user`), `role` (`CurrentRole` từ `TutoringCancellationsController.RequestCancellation`), `CreateCancellationRequest(MaDatLich, LyDoHuy)` (nguồn Web: `Student/TutorsController.RequestCancel`, `Teacher/ClassroomsController.RequestCancel`, `ClassroomController.CancelByTeacher`).
- **Logic xử lý chi tiết:**
  1. Kiểm tra `lyDoHuy = (request.LyDoHuy ?? string.Empty).Trim()` phải `>= 5` ký tự -> Fail `400`.
  2. Lấy khóa `bookingLock = TutoringConcurrencyLocks.GetBookingLock(request.MaDatLich)` (`WaitAsync`/`Release`):
     - Tải `DatLich` kèm `HoSoHocSinh.NguoiDung`, `LichRanhGiaoVien.MonHoc`, `LichRanhGiaoVien.HoSoGiaoVien.NguoiDung`, `ChinhSachHuy`, `YeuCauHuyBuoi`, `PhienHoc1V1` (null -> `404`).
     - Kiểm tra quyền (`403` nếu không phải HS, GV hoặc Admin).
     - Kiểm tra trạng thái lịch (`HoanThanh`, `DaHuy`, hoặc `DaHoanThanhNghiemThu == true` -> `400`).
     - Kiểm tra trùng yêu cầu: `existingCancel.TrangThai is ChoDuyet or DaDuyet` -> `409`.
     - **Chống spam gửi lại (`L280–287`):** Nếu `existingCancel != null && existingCancel.TrangThai == TrangThaiYeuCauHuy.TuChoi && now >= slotStart.AddMinutes(-15)` -> trả **`409 Conflict`** ("Yêu cầu hủy của bạn đã bị quản trị viên từ chối trước đó, không thể gửi lại khi sắp đến giờ học.").
     - Kiểm tra mốc thời gian theo vai trò: HS cấm hủy nếu `DangDienRa || slotStart <= now` (`400`); GV cấm hủy nếu `slotEnd <= now` (`400`).
     - Xác định chính sách `policy` (`booking.ChinhSachHuy` snapshot hoặc bản active mới nhất), tính `isTeacherOrAdmin`, `dungHan`, `tiLeHoan`, `refundAmount`.
     - Tạo mới hoặc tái sử dụng `YeuCauHuyBuoi` ở `ChoDuyet`, `SaveChangesAsync(ct)`, map `CancellationDto` và câu thông báo `msg`.
  3. Ngoài khóa `bookingLock`: gửi thông báo cho đối phương (hoặc cả 2 bên nếu Admin hủy hộ), gộp danh sách `adminUserIds` từ **cả** bảng legacy (`TaiKhoan_VaiTros`) và ASP.NET Identity (`Users`/`UserRoles`/`Roles`) và gửi `SafeNotifyAsync` tới từng Admin.
- **Output & Nơi nhận Output:** `Tv4ServiceResult<CancellationDto>` với status `201` (hoặc `400/403/404/409`), trả về `TutoringCancellationsController.RequestCancellation` (rồi trả JSON cho Web BFF Controller).

### 1.12. `GetAllCancellationsAsync(...)`
- **Chữ ký & Vị trí:** `public async Task<List<CancellationDto>> GetAllCancellationsAsync(string? statusFilter = null, CancellationToken ct = default)` (Dòng 379–419)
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
- **Chữ ký & Vị trí:** `public async Task<Tv4ServiceResult<CancellationDto>> ReviewCancellationAsync(int adminUserId, int maYeuCauHuy, ReviewCancellationRequest request, CancellationToken ct = default)` (Dòng 421–702)
- **Nhiệm vụ chính:** Admin phê duyệt (`Approve = true`) hoặc từ chối (`Approve = false`) một yêu cầu hủy buổi học 1-1 dưới khóa đồng thời `TutoringConcurrencyLocks.GetBookingLock(maDatLich)`; đảm bảo chỉ chặn `HoanThanh`/`DaHuy` khi `Approve == true` (để vẫn đóng được các yêu cầu `ChoDuyet` mồ côi), gắn mốc `[SYS:GV_ROI=...]` nếu từ chối yêu cầu hủy giữa ca của giáo viên (`CRITICAL-3`), thực hiện hoàn tiền/quyết toán ví và thông báo ngoài khóa.
- **Input & Nguồn cấp Input:** `adminUserId` (claim `donet:user`), `maYeuCauHuy` (route `{id}`), `ReviewCancellationRequest(Approve, GhiChu)` từ `TutoringCancellationsController.ReviewCancellation` (nguồn Web: `Admin/ModerationController.ReviewCancellation`).
- **Logic xử lý chi tiết:**
  1. Tra cứu nhanh `maDatLich` (`AsNoTracking`) theo `maYeuCauHuy`; không thấy -> Fail `404`.
  2. Lấy khóa `bookingLock = TutoringConcurrencyLocks.GetBookingLock(maDatLich.Value)` (`WaitAsync`/`Release`):
     - Load `YeuCauHuyBuoi` cùng `DatLich` và các navigation, sau đó `ReloadAsync(ct)` cho `yc`, `DatLich`, `LichRanhGiaoVien`, `PhienHoc1V1` để chống stale entity từ ChangeTracker.
     - Kiểm tra `yc.TrangThai != ChoDuyet` -> `409`.
     - Chỉ khi `request.Approve == true` mới chặn `HoanThanh` / `DaHuy` / `DaHoanThanhNghiemThu == true` (`409`), giúp Admin vẫn từ chối được yêu cầu `ChoDuyet` còn treo sau khi ca đã tự đóng.
     - Nếu `request.Approve == true` và HS gửi hủy nhưng cả hai bên đã điểm danh (`GioVaoHocSinh != null && GioVaoGiaoVien != null`) -> Fail `409`.
  3. Mở transaction `tx` (nếu relational):
     - **Nhánh `Approve == true`:** Xử lý dòng tiền ví (`HoanTienHuyLichAsync` hoặc `QuyetToanBuoiHocAsync`) trước khi chuyển `DaDuyet` / `DaHuy` / `VangMat`, commit và chuẩn bị thông báo (`notifyStudentMsg` khi hoàn một phần ghi rõ `"Phần còn lại ({remainingAmount:N0} đ trước phí nền tảng) đã được quyết toán vào ví..."`).
     - **Nhánh `Approve == false`:**
       - Set `yc.TrangThai = TuChoi`, `yc.DaDuyet = false`, `yc.NguoiDuyet = adminUserId`.
       - **Xử lý GV hủy giữa ca (`CRITICAL-3`):** Nếu `booking.TrangThai == DangDienRa`, người gửi hủy là `teacherUserId`, `session != null && !DaHoanThanhNghiemThu && GioVaoGiaoVien.HasValue && now < endUtc` và ghi chú chưa có `[SYS:GV_ROI=`: chèn thêm `[SYS:GV_ROI={now:yyyyMMdd'T'HHmmss'Z'}]` vào `session.GhiChuBuoiHoc` (tối đa `500` ký tự) để buộc giáo viên phải quay lại phòng dạy hoặc chịu luật 30 phút.
       - Commit và soạn `notifyRejectMsg` tự thích ứng theo `booking.TrangThai` (`HoanThanh`, `DaHuy`, hoặc `"Buổi học vẫn diễn ra bình thường."`).
  4. Sau khi `bookingLock.Release()`: gửi `SafeNotifyAsync` tới `notifyStudentUserId`, `notifyTeacherUserId`, `notifyRejectUserId`.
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

### 2.16. `ResolveReportAsync(...)` & `CancelAndRefundBookingForBanAsync(...)`
- **Chữ ký & Vị trí:**
  - `public async Task<Tv4ServiceResult<ReportDto>> ResolveReportAsync(int adminUserId, int maBaoCao, ResolveReportRequest request, CancellationToken ct = default)` (Dòng 501–846)
  - `private async Task<(bool Success, bool Refunded, Tv4ServiceResult<ReportDto>? ErrorResult)> CancelAndRefundBookingForBanAsync(...)` (Dòng 848–967)
- **Nhiệm vụ chính:** Admin xử lý báo cáo vi phạm (`HideContent = false` bỏ qua, hoặc `HideContent = true` để ẩn nội dung / khóa tài khoản):
  - Khóa danh sách `MaDatLich` liên quan theo **thứ tự tăng dần (`SortedSet<int>`)** qua `TutoringConcurrencyLocks.GetBookingLock` để chống deadlock với background job và phòng học 1-1.
  - Khi khóa tài khoản **Giáo viên**: hủy & hoàn tiền 100% các booking `DaDat`/`DangDienRa` chưa nghiệm thu (**bỏ qua** các ca `DangDienRa` đã dạy xong qua `ThoiGianKetThuc` mà cả 2 đã điểm danh), đồng thời hủy các slot `Trong`.
  - Khi khóa tài khoản **Học sinh**: hủy & hoàn tiền các booking `DaDat` sắp tới (`ThoiGianBatDau > now`), đặt slot về `DaHuy` và thông báo cho giáo viên bị ảnh hưởng qua `affectedTeacherCancellations`.
  - Đồng bộ chỉ khi `request.HideContent == true` (`relatedPendingReports`).
- **Input & Nguồn cấp Input:** `adminUserId`, `maBaoCao`, `ResolveReportRequest(HideContent, GhiChuXuLy)` từ `ModerationController.ResolveReport` -> `Admin/ModerationController.ResolveReport`.
- **Logic xử lý chi tiết:**
  1. Load `BaoCaoViPham` (`404`/`409`/`400`), tải đối tượng đích (`"NguoiDung"` include cả `TaiKhoan`, `HoSoGiaoVien` và **`HoSoHocSinh`**; cấm khóa Admin `400`).
  2. Nếu `request.HideContent && targetUser != null`: thu thập trước toàn bộ `bookingIdsToLock` (của cả hồ sơ GV lẫn hồ sơ HS nếu có) vào `SortedSet<int>` rồi lần lượt `WaitAsync` trước khi mở transaction `tx` (giải phóng theo thứ tự ngược trong `finally`).
  3. **Nếu `request.HideContent == true`:**
     - `targetPost` -> `DaXoaAn = true; TrangThai = false`. `targetComment` -> `DaXoaAn = true`.
     - `targetUser`:
       - Nhánh `HoSoGiaoVien`: duyệt `activeBookings`, bỏ qua ca `DangDienRa` đã qua `ThoiGianKetThuc` có đủ 2 bên điểm danh; còn lại gọi helper `CancelAndRefundBookingForBanAsync` (tạo/cập nhật `YeuCauHuyBuoi` `DaDuyet`, gọi `walletService.HoanTienHuyLichAsync` với mô tả chứa `[DatLich:#...][YeuCauHuy:#...]`, đảm bảo bản ghi `HoanTien`, đặt `DatLich=DaHuy`, `LichRanh=DaHuy`, `PhienHoc=VangMat`) và thêm vào `affectedStudentRefunds`; hủy toàn bộ slot `Trong`.
       - Nhánh `HoSoHocSinh`: duyệt `studentBookings` (`DaDat && ThoiGianBatDau > now`), gọi `CancelAndRefundBookingForBanAsync` và thêm vào `affectedTeacherCancellations`.
       - Khóa `targetUser.TaiKhoan` (`TrangThai = false`, `LyDoKhoa`), xoay `identityUser.SecurityStamp` để đá khỏi phiên đăng nhập hiện tại.
     - Tìm `relatedPendingReports` cùng đối tượng đang `ChoXuLy` để đồng bộ sang `DaXuLy` (chỉ chạy trong khối `if (request.HideContent)` để tránh "Từ chối" 1 báo cáo làm đóng hàng loạt báo cáo khác).
  4. Cập nhật `report` chính (`DaXuLy` hoặc `TuChoi`), `SaveChangesAsync`, commit transaction.
  5. **Gửi thông báo ngoài lock (`SafeNotifyAsync`):**
     - Báo cho từng học sinh (`affectedStudentRefunds`), báo cho từng giáo viên có học sinh bị khóa (`affectedTeacherCancellations` với link `/Teacher/Schedule`), báo cho tác giả/người bị khóa, báo cho người gửi báo cáo (nếu `BaiDang` bị ẩn thì đặt `targetLink = "/Student/Community"`, chỉ khi `!HideContent` mới link tới `/Student/Community/Details/{id}`), và báo cho các người gửi `relatedPendingReports`.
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
- **Nhiệm vụ:** Chuyển đổi `DateTime` sang giờ Việt Nam (UTC+7), xử lý đúng cả trường hợp `DateTimeKind.Local` (nhờ gọi `.ToUniversalTime()`) lẫn `Utc`/`Unspecified`.
- **Input & Nguồn cấp Input:**
  - `DateTime dt`: Nhận nội bộ từ các hàm khác trong `DisplayFormatHelper`.
- **Logic xử lý chi tiết:**
  - Nếu `dt.Kind == DateTimeKind.Local`: gọi `dt.ToUniversalTime().AddHours(7)`.
  - Nếu khác (`Utc` hoặc `Unspecified`): ép `DateTime.SpecifyKind(dt, DateTimeKind.Utc).AddHours(7)`.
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
  4. Format các mốc thời gian qua `DisplayFormatHelper.FormatVnTimePeriodSeconds` (`gioVaoHocSinhText`, `gioVaoGiaoVienText`), `DisplayFormatHelper.FormatVnTimePeriod` (`thoiGianRoiPhongHocSinhText`, `thoiGianRoiPhongGiaoVienText`), và `DisplayFormatHelper.FormatVnDateTime` (`batDauThucTeText`, `ketThucThucTeText`).
- **Output & Nơi nhận Output:**
  - Trả `Json(new { ok = true, ..., thoiGianRoiPhongHocSinh, thoiGianRoiPhongHocSinhText, giaoVienDaRoiPhong, thoiGianRoiPhongGiaoVien, thoiGianRoiPhongGiaoVienText, hocSinhTamMatKetNoi, giaoVienTamMatKetNoi, batDauThucTeText, ketThucThucTeText })` (được `tv4-tutoring.js` `syncStatus()` đọc để cập nhật `#adminTeacherLeaveTime`, `#adminStudentLeaveTime`, `#adminActualStart`, `#adminActualEnd`, `#adminSessionNotes`, hoặc reload phòng học khi thay đổi `hasCancel` / `cancelStatus`).

### 2.3. `Leave` (`L154–L182`)
- **Chữ ký:** `public async Task<IActionResult> Leave(int id)` (`L154–L182`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost("/Classroom/Leave"), ValidateAntiForgeryToken, Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher}")]` (`L153`)
- **Nhiệm vụ:** Xử lý hành động người dùng bấm nút "Rời khỏi phòng học" / "Tạm rời phòng dạy" chủ động trên form.
- **Input & Nguồn cấp Input:**
  - `int id` (`MaPhienHoc`) từ form `#studentLeaveForm` (`StudentRoom.cshtml`) và `#teacherLeaveForm` (`TeacherRoom.cshtml`).
- **Logic xử lý chi tiết:**
  1. Gọi `api.PostAsync<SessionDto>($"api/tutoring/sessions/{id}/leave?mode=explicit")`.
  2. Nếu `!res.Success`: gán `TempData["Error"] = res.Error` và trả `RedirectToAction(nameof(Room), new { id })`.
  3. **Rời phòng chờ trước giờ bắt đầu (Quyết định #2):** Nếu `(User.IsInRole(Student) && !res.Value.GioVaoHocSinh.HasValue) || (User.IsInRole(Teacher) && !res.Value.GioVaoGiaoVien.HasValue)`: gán `TempData["Success"] = "Bạn đã rời phòng chờ trước giờ bắt đầu. Hãy vào lại trước giờ học để điểm danh."` và gọi `RedirectByRole()` để đưa ra khỏi phòng thay vì hiển thị màn hình tạm rời phòng.
  4. Ngược lại (rời trong giờ học): gán `TempData["Success"]` nhắc GV 30 phút / HS 15 phút và trả `RedirectToAction(nameof(Room), new { id })`.
- **Output & Nơi nhận Output:**
  - `RedirectByRole()` (khi rời phòng chờ trước giờ bắt đầu) hoặc `RedirectToAction(nameof(Room), new { id })`.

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

### 5.1. `Index` (`L16–L51`)
- **Chữ ký:** `public async Task<IActionResult> Index(int? maMonHoc, string? search, decimal? maxPrice, string? tab, int? subjectId = null)` (`L16–L51`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Student/Tutors` hoặc `/Student/Tutors/Index` | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Hiển thị trang 2 tab cho Học sinh (tìm gia sư 1-1 kèm theo dõi, và Lịch học 1-1 của tôi); hỗ trợ cả `maMonHoc` lẫn alias `subjectId` và chuẩn hóa `maxPrice` bằng `CultureInfo.InvariantCulture`.
- **Input & Nguồn cấp Input:**
  - Query string `maMonHoc`, `search`, `maxPrice`, `tab`, `subjectId`: từ form lọc hoặc redirect giữ filter từ `ToggleFollow`.
- **Logic xử lý chi tiết:**
  1. Gán `maMonHoc ??= subjectId;` và build query với `maxPrice.Value.ToString(CultureInfo.InvariantCulture)` (tránh lỗi dấu phẩy `,` theo locale VN khi gửi sang Backend API).
  2. Gọi song song 5 API Backend bằng `Task.WhenAll` và nạp `ViewBag`.
- **Output & Nơi nhận Output:** Trả `View(List<TutorListItemDto>)` render `Areas/Student/Views/Tutors/Index.cshtml`.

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

### 5.6. `ToggleFollow` (`L105–L125`)
- **Chữ ký:** `public async Task<IActionResult> ToggleFollow(int teacherId, bool currentlyFollowing, int? subjectId = null, string? search = null, decimal? maxPrice = null, int? maMonHoc = null)` (`L105–L125`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Tutors/ToggleFollow`) | `[Area("Student"), Authorize(Roles = Tv1Roles.Student)]`.
- **Nhiệm vụ:** Bật/tắt theo dõi giáo viên và giữ nguyên bộ lọc tìm kiếm hiện tại sau khi redirect.
- **Input & Nguồn cấp Input:** `teacherId`, `currentlyFollowing`, cùng các hidden filter `subjectId`/`maMonHoc`/`search`/`maxPrice` từ form trên thẻ gia sư trong `Tutors/Index.cshtml`.
- **Logic xử lý chi tiết:** Gọi `DELETE` hoặc `PUT api/profiles/following/{teacherId}`, gán `TempData["Error"]`/`TempData["Success"]`, rồi `RedirectToAction(nameof(Index), new { maMonHoc = maMonHoc ?? subjectId, search, maxPrice })`.
- **Output & Nơi nhận Output:** `RedirectToAction(nameof(Index), ...)` bảo toàn filter.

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

### 6.3. `Create` (`L45–L58`)
- **Chữ ký:** `public async Task<IActionResult> Create(string tieuDe, string noiDung)` (`L45–L58`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Create`).
- **Nhiệm vụ:** Tạo mới một bài đăng thảo luận cộng đồng (kiểm tra an toàn `res.Value == null` trước khi redirect).
- **Input & Nguồn cấp Input:** `tieuDe`, `noiDung` từ modal `#createPostModal`.
- **Logic xử lý chi tiết:** Nếu `!res.Success || res.Value == null` gán `TempData["Error"]` (có fallback `"Không thể tạo bài viết lúc này. Vui lòng thử lại."`) và về `Index`; thành công chuyển thẳng sang `Details`.
- **Output & Nơi nhận Output:** `RedirectToAction(nameof(Details), new { id = res.Value.MaBaiDang })` hoặc `Index`.

### 6.4. `Edit` (`L60–L67`)
- **Chữ ký:** `public async Task<IActionResult> Edit(int id, string tieuDe, string noiDung)` (`L60–L67`)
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

### 6.5. `Delete` (`L69–L76`)
- **Chữ ký:** `public async Task<IActionResult> Delete(int id)` (`L69–L76`)
- **HTTP Route / Method & `[Authorize]`:** `[HttpPost, ValidateAntiForgeryToken]` (`/Student/Community/Delete`) | `[Area("Student"), Authorize(Roles = $"{Tv1Roles.Student},{Tv1Roles.Teacher},{Tv1Roles.Admin}")]`.
- **Nhiệm vụ:** Xóa bài đăng cộng đồng (soft delete ở Backend).
- **Input & Nguồn cấp Input:** `int id` (`MaBaiDang`) từ form POST `/Student/Community/Delete`.
- **Logic xử lý chi tiết:** Gọi `api.DeleteAsync($"api/community/posts/{id}")`; thành công gán `TempData["Success"] = "Đã xóa bài viết thành công."`.
- **Output & Nơi nhận Output:** `RedirectToAction(nameof(Index))` kèm `TempData`.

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

### 7.1. `Slots` (`L42–L176`)
- **Chữ ký:** `public async Task<IActionResult> Slots(int? teacherId, int? subjectId, string? status, DateTime? fromDate, DateTime? toDate, string tab = "slots")` (`L42–L176`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Admin/Tutoring/Slots` | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Trung tâm tra cứu Lịch rảnh (`slots`) và Lịch đã đặt (`bookings`) cho Admin; tách riêng `effectiveSlotStatus`/`effectiveBookingStatus` theo tab đang chọn và tự resolve tên môn học kể cả khi môn đã bị ẩn (`MonHoc.TrangThai = false`).
- **Input & Nguồn cấp Input:** Query params `teacherId`, `subjectId`, `status`, `fromDate`, `toDate`, `tab`.
- **Logic xử lý chi tiết:**
  1. Parse `trimmedStatus`: chỉ chấp nhận `TrangThaiLichRanh` nếu `activeTab == "slots"` (`effectiveSlotStatus`) hoặc `TrangThaiDatLich` nếu `activeTab == "bookings"` (`effectiveBookingStatus`), ngược lại reset `trimmedStatus = null`.
  2. Gọi song song `schedule/admin`, `bookings/admin`, `profiles/options`, `profiles/teachers`.
  3. Khi lọc `subjectId.HasValue`: tìm tên môn từ `options.Subjects`, fallback qua `slots`, và nếu vẫn rỗng (môn bị Admin ẩn khỏi `profiles/options`) thì gọi bổ sung `GET api/admin/academic/subjects` (`AdminAcademicController`) để resolve tên môn và bổ sung vào dropdown `subjects`; nếu vẫn không giải mã được tên môn thì lọc `bookings = []` thay vì hiển thị nhầm toàn bộ.
  4. Hợp nhất giáo viên bằng `MergeTeacherLookups` và đóng gói `AdminTutoringSlotsVm`.
- **Output & Nơi nhận Output:** `View(AdminTutoringSlotsVm)` render `Areas/Admin/Views/Tutoring/Slots.cshtml`.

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
- **ViewModel Record đi kèm trong file (`L9–L18`):**
  - `AdminModerationVm(List<CancellationDto> Cancellations, CancelPolicyDto ActivePolicy, List<CancelPolicyDto> PolicyHistory, List<ReportDto> Reports, string ActiveTab, string? CancelStatus, string? ReportStatus, int PendingCancelCount = 0, int PendingReportCount = 0)`
- **Khai báo lớp:** `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)] public sealed class ModerationController(BackendApiClient api) : Controller` (`L23–L174`)
- **Route nền:** `/Admin/Moderation/{action=Index}/{id?}`

### 8.1. `Index` (`L26–L98`)
- **Chữ ký:** `public async Task<IActionResult> Index(string? cancelStatus, string? reportStatus, string tab = "cancellations")` (`L26–L98`)
- **HTTP Route / Method & `[Authorize]`:** GET `/Admin/Moderation` hoặc `/Admin/Moderation/Index` | `[Area("Admin"), Authorize(Roles = Tv1Roles.Admin)]`.
- **Nhiệm vụ:** Tải tập trung dữ liệu cho Trung tâm Kiểm duyệt Admin gồm 2 tab và 2 bộ đếm tồn đọng chính xác (`PendingCancelCount`, `PendingReportCount`) ngay cả khi Admin đang bật bộ lọc trạng thái khác (`DaDuyet`/`TuChoi`...).
- **Input & Nguồn cấp Input:** Query params `cancelStatus`, `reportStatus`, `tab` (`"cancellations"` hoặc `"reports"`).
- **Logic xử lý chi tiết:**
  1. Trim `cancelStatus`/`reportStatus`; xác định `needPendingCancelCall` / `needPendingReportCall` khi đang lọc khác `"ChoDuyet"` / `"ChoXuLy"`.
  2. Gọi song song qua `Task.WhenAll` 4 API chính (`cancellations/admin`, `cancellations/policy`, `cancellations/admin/policies`, `moderation/reports`) cùng các call đếm bổ sung `?status=ChoDuyet` / `?status=ChoXuLy` nếu cần.
  3. Kiểm tra lỗi tuần tự cả `policyTask.Result.Success`.
  4. Tính chính xác `pendingCancelCount` và `pendingReportCount`, truyền vào `AdminModerationVm`.
- **Output & Nơi nhận Output:** `View(AdminModerationVm)` render `Areas/Admin/Views/Moderation/Index.cshtml`.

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

## 2. `DONET_Academy.Web\Views\Classroom\StudentRoom.cshtml` (443 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto`.
  - **Controller/Action truyền xuống:** `ClassroomController.Room(int id)` trả về `View("StudentRoom", session)`.

### 2.1. Khối Razor tính toán trạng thái phòng & URL phòng họp (`StudentRoom.cshtml`, dòng 2–39)
- **Nhiệm vụ:** Tính toán các cờ trạng thái hiển thị (chưa tới giờ mở lớp, chưa tới giờ bắt đầu, đã hủy/vắng mặt, đang hoạt động trong phòng, tạm rời phòng, đã hoàn thành, lỗi vào phòng), URL nhúng phòng học và nhãn/badge trạng thái.
- **Input & Nguồn cấp Input:** `Model` (`SessionDto`), `ViewData["JoinFailed"]`, `ViewData["Error"]`, `ViewData["_LayoutErrorRendered"]`, `User.Identity?.Name`.
- **Cách xử lý:**
  - `startUtc = DateTime.SpecifyKind(Model.ThoiGianBatDau, DateTimeKind.Utc)`, `openJoinUtc = startUtc.AddMinutes(-15)`.
  - `isBeforeStart = DateTime.UtcNow < startUtc`, `isBeforeOpenWindow = DateTime.UtcNow < openJoinUtc`.
  - `isCancelledOrAbsent = Model.TrangThaiDatLich == "DaHuy" || Model.TrangThai == "VangMat"` (ngăn nhúng phòng học nếu ca đã bị hủy hoặc vắng mặt).
  - `isActiveInRoom = !joinFailed && !Model.DaHoanThanhNghiemThu && !isCancelledOrAbsent && !Model.HocSinhDaRoiPhong && !isBeforeOpenWindow`.
  - `hasBannerError = ViewData["_LayoutErrorRendered"] is true || !string.IsNullOrWhiteSpace(ViewData["Error"] as string)` (tránh lặp thông báo lỗi ở card `joinFailed`).
  - Xác định `statusLabel` và `statusBadge`: ưu tiên `DaHoanThanhNghiemThu` → `TrangThaiDatLich == "DaHuy" && TrangThai != "VangMat"` (`DaHuy`) → `VangMat` → `HocSinhDaRoiPhong` → `DisplayFormatHelper.StatusText(Model.TrangThai)`.
  - Tính `leaveDeadlineUtc`: cộng thêm 15 phút vào `Model.ThoiGianRoiPhongHocSinh`.
- **Output & Nơi nhận Output:** Các biến Razor cục bộ điều khiển 6 nhánh giao diện và thuộc tính `data-*` của container gốc.

### 2.2. Container gốc & Header phòng học (`StudentRoom.cshtml`, dòng 41–79)
- **Nhiệm vụ:** Khai báo cấu hình đồng bộ realtime/beacon qua `data-*`, render `_ErrorBanner`, tiêu đề phòng học, link quay lại (khi `!isActiveInRoom`) và nút `"Mở phòng học toàn màn hình"` (khi `isActiveInRoom == true`, không còn chữ `"Jitsi"`).
- **Cách xử lý:**
  - Gắn `data-classroom-room="true"`, `data-room-role="student"`, `data-session-id`, `data-status-url`, `data-keepalive-url`, `data-self-left`, `data-is-completed`, **`data-has-cancel="@Model.DaCoYeuCauHuy..."`**, **`data-cancel-status="@(Model.TrangThaiYeuCauHuy ?? "")"`**, `data-before-open`, `data-open-join-utc`.
  - Chỉ gắn `data-classroom-active="true"` và `data-leave-beacon-url` khi `isActiveInRoom == true`.

### 2.3. Nhánh 1: Buổi học đã hoàn thành (`Model.DaHoanThanhNghiemThu == true`) — Nhánh 2: Tạm rời phòng (`Model.HocSinhDaRoiPhong == true`) — Nhánh 3: Đã hủy/Vắng mặt (`isCancelledOrAbsent == true`) — Nhánh 4: Chưa mở lớp (`isBeforeOpenWindow`) — Nhánh 5: Vào phòng thất bại (`joinFailed`) — Nhánh 6: Đang học trực tuyến (`isActiveInRoom`) (`StudentRoom.cshtml`, dòng 81–401)
- **Nhánh 3 mới (`isCancelledOrAbsent`, dòng 202–233):** Khi lịch `DaHuy` hoặc phiên `VangMat`, hiển thị card xám `"Lịch học 1-1 này đã được hủy"` / `"Phiên học đã đóng do vắng mặt"` kèm nút quay lại `/Student/Tutors?tab=bookings` (không hiện iframe phòng học).
- **Nhánh 5 (`joinFailed`):** Nếu `hasBannerError == true`, nhắc học sinh kiểm tra thông báo lỗi ở đầu trang thay vì lặp lại text lỗi thô.
- **Nhánh 6 (`else` / `isActiveInRoom`):**
  - Thanh tiêu đề card iframe hiển thị `"Phòng học trực tuyến 1-1 DONET"`; khung iframe responsive `height: clamp(420px, 68vh, 640px)`.
  - Nếu `isBeforeStart == true` (đang ở phòng chờ trước giờ bắt đầu — Quyết định #2): card rời phòng hiển thị thêm nhắc nhở `"Trước giờ bắt đầu ca học, nếu bạn rời khỏi phòng thì trạng thái điểm danh sẽ bị hủy tạm thời — hãy vào lại trước giờ học để giữ điểm danh."`.
- **Output & Nơi nhận Output:** `initClassroomRealtimeSync` đọc `data-has-cancel` & `data-cancel-status` để tự reload ngay khi có thay đổi hủy buổi; `#studentLeaveForm` gọi `ClassroomController.Leave` (và nếu `isBeforeStart` thì controller điều hướng ra `/Student/Tutors?tab=bookings`).

### 2.8. Section Scripts & Đồng hồ đếm ngược 15 phút (`StudentRoom.cshtml`, dòng 352–392)
- **Nhiệm vụ:** Nạp `~/js/modules/tv4-tutoring.js` và (khi `Model.HocSinhDaRoiPhong == true`) chạy IIFE đếm ngược thời gian còn lại để học sinh vào lại phòng.
- **Input & Nguồn cấp Input:** Phần tử DOM `#studentLeaveCountdown` và attribute `data-deadline-utc`.
- **Cách xử lý:**
  - Parse `deadlineIso` bằng `Date.parse`. Nếu hợp lệ, hàm `tick()` chạy mỗi `1000ms` tính `diffSec = Math.max(0, Math.floor((deadlineMs - Date.now()) / 1000))`, format `MM:SS`.
  - Khi `diffSec <= 0`: đổi text thành `'00:00 (Hết hạn 15 phút)'`, `clearInterval`, và sau `1500ms` phát sự kiện `window.dispatchEvent(new CustomEvent('donet:room-force-sync'))`.
- **Output & Nơi nhận Output:** Sự kiện `donet:room-force-sync` được `initClassroomRealtimeSync` trong `tv4-tutoring.js` lắng nghe để gọi ngay `syncStatus()` (`GET /Classroom/Status/{id}`) và tự reload trang khi backend đã tự đóng ca.

---

## 3. `DONET_Academy.Web\Views\Classroom\TeacherRoom.cshtml` (509 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto`.
  - **Controller/Action truyền xuống:** `ClassroomController.Room(int id)` trả về `View("TeacherRoom", session)` (khi `isTeacher == true`). Có thể kèm `ViewData["Error"]`, `ViewData["JoinFailed"]`, `TempData["Error"]`, `TempData["Success"]`.

### 3.1. Khối Razor tính toán quyền kết thúc ca (96% thời lượng) & trạng thái phòng (`TeacherRoom.cshtml`, dòng 2–48)
- **Nhiệm vụ:** Tính toán các biến trạng thái mở phòng, đã hủy/vắng mặt, kiểm tra yêu cầu hủy chờ duyệt, quyền ẩn/hiện hộp thao tác kết thúc ca (`canShowActionCard`) & quyền hủy ca (`canTeacherCancel`), ngưỡng 96% thời lượng mở khóa nút nghiệm thu, tỷ lệ phần trăm học phí giáo viên nhận, URL phòng họp và mốc hết hạn rời phòng 30 phút.
- **Input & Nguồn cấp Input:** `Model` (`SessionDto`), `ViewData["JoinFailed"]`, `ViewData["Error"]`, `ViewData["_LayoutErrorRendered"]`, `User.Identity?.Name`.
- **Cách xử lý:**
  - `openJoinUtc = startUtc.AddMinutes(-15)`; `isBeforeOpenWindow = DateTime.UtcNow < openJoinUtc`.
  - `hasPendingCancel = Model.DaCoYeuCauHuy && Model.TrangThaiYeuCauHuy == "ChoDuyet"`.
  - `isCancelledOrAbsent = Model.TrangThaiDatLich == "DaHuy" || Model.TrangThai == "VangMat"`.
  - `isActiveInRoom = !joinFailed && !Model.DaHoanThanhNghiemThu && !isCancelledOrAbsent && !Model.GiaoVienDaRoiPhong && !isBeforeOpenWindow`.
  - `hasBannerError = ViewData["_LayoutErrorRendered"] is true || !string.IsNullOrWhiteSpace(ViewData["Error"] as string)`.
  - **`canShowActionCard = !joinFailed && Model.TrangThaiDatLich != "DaHuy" && Model.TrangThai != "VangMat"`** (ẩn khối thao tác kết thúc/hủy buổi dạy khi vào phòng lỗi hoặc ca đã hủy/vắng mặt).
  - **`canTeacherCancel = DateTime.UtcNow < endUtc`** (ẩn nút hủy khi đã qua giờ kết thúc ca).
  - `duration = endUtc - startUtc`; `unlockUtc = startUtc + TimeSpan.FromTicks((long)Math.Ceiling(duration.Ticks * 0.96))`.
  - `canCompleteByTime = DateTime.UtcNow >= unlockUtc && Model.GioVaoGiaoVien.HasValue && !Model.GiaoVienDaRoiPhong && !hasPendingCancel`.
  - `isTooEarly = DateTime.UtcNow < startUtc`.
  - `teacherSharePct = Math.Round((1.0 - Model.TiLeSanNhan) * 100.0, 2).ToString("0.##")`.
  - `leaveDeadlineUtc`: `Model.ThoiGianRoiPhongGiaoVien` + 30 phút (UTC).
- **Output & Nơi nhận Output:** Các biến Razor điều khiển giao diện chính, card thao tác bên phải, modal hủy và các `<script>` inline.

### 3.2. Container gốc, Header & 6 nhánh nội dung cột trái (`TeacherRoom.cshtml`, dòng 50–194)
- **Nhiệm vụ:** Gắn metadata `data-*` cho `tv4-tutoring.js`, hiển thị header và nội dung chính theo 6 trạng thái phòng dạy.
- **Cách xử lý:**
  - Container gốc gắn thêm **`data-has-cancel="@Model.DaCoYeuCauHuy..."`**, **`data-cancel-status="@(Model.TrangThaiYeuCauHuy ?? "")"`** và các `data-*` như cũ; nút mở toàn màn hình đổi tên thành `"Mở phòng học toàn màn hình"`.
  - Cột trái (`col-lg-8 col-xl-9`) rẽ 6 nhánh:
    1. `Model.DaHoanThanhNghiemThu`: Card xanh lá thông báo hoàn thành.
    2. `Model.GiaoVienDaRoiPhong`: Card vàng đếm ngược 30 phút & form `#teacherRejoinForm`.
    3. **`isCancelledOrAbsent` (Nhánh mới):** Card xám thông báo `"Lịch dạy 1-1 này đã được hủy"` / `"Phiên dạy đã đóng do vắng mặt"` + link về `/Teacher/Classrooms`.
    4. `isBeforeOpenWindow`: Card thông báo mở trước 15 phút.
    5. `joinFailed`: Card đỏ; nếu `hasBannerError == true` thì hướng dẫn kiểm tra banner đầu trang.
    6. Đang dạy trực tuyến: Render khung `"Phòng dạy trực tuyến 1-1 DONET"` + `<iframe id="donetJitsiFrame">` với chiều cao `clamp(420px, 68vh, 640px)`.

### 3.3. Cột phải: Thông tin buổi dạy, Điểm danh & Thao tác kết thúc / hủy / rời phòng (`TeacherRoom.cshtml`, dòng 196–403)
- **Nhiệm vụ:** Hiển thị thông tin buổi dạy, badge điểm danh GV/HS, banner đối tác (`#partnerLiveStatusBanner`), khối `Kết Thúc & Thao Tác Ca Dạy` (chỉ render khi `canShowActionCard`), và form `Tạm rời phòng dạy`.
- **Cách xử lý:**
  - Khối `Kết Thúc & Thao Tác Ca Dạy` bọc trong **`@if (canShowActionCard)`**; mọi nút mở `#cancelTeacherRoomModal` chỉ render khi **`canTeacherCancel == true`** (`DateTime.UtcNow < endUtc`).
  - Khối `Tạm rời phòng dạy`: nếu `isTooEarly == true` (trước giờ bắt đầu) hiển thị thêm ghi chú nhắc nhở điểm danh phòng chờ sẽ bị hủy tạm thời nếu giáo viên rời khỏi phòng trước giờ học (**Quyết định #2**).

### 3.4. Modal Hủy Buổi Học (`#cancelTeacherRoomModal`, dòng 407–436)
- **Nhiệm vụ:** Cho phép giáo viên hủy buổi dạy ngay tại phòng (hoàn 100% cho HS); chỉ render DOM modal khi **`canShowActionCard && !Model.DaHoanThanhNghiemThu && !hasPendingCancel && canTeacherCancel`**.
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

## 4. `DONET_Academy.Web\Views\Classroom\AdminRoom.cshtml` (216 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.SessionDto`.
  - **Controller/Action truyền xuống:** `ClassroomController.Room(int id)` trả về `View("AdminRoom", session)` khi Admin (không kiêm Teacher/Student) truy cập `/Classroom/Room/{id}`.

### 4.1. Khối Razor cấu hình Layout & trạng thái giám sát (`AdminRoom.cshtml`, dòng 1–25)
- **Nhiệm vụ:** Gán Admin Layout và tính toán badge/nhãn trạng thái tổng hợp của phiên học dành cho màn hình giám sát chỉ đọc.
- **Input & Nguồn cấp Input:** `Model` (`SessionDto`).
- **Cách xử lý:** Đặt `Layout = "~/Areas/Admin/Views/Shared/_AdminLayout.cshtml"`; xác định `statusBadge` và `statusLabel`.

### 4.2. Container giám sát realtime & 2 cột thông tin chỉ đọc (`AdminRoom.cshtml`, dòng 27–212)
- **Nhiệm vụ:** Hiển thị toàn bộ thông số buổi học, học phí, ghi chú, nhật ký điểm danh, trạng thái kết nối GV/HS và thời gian thực tế theo chế độ chỉ đọc; đồng bộ tự động qua AJAX polling và dừng polling khi vào trạng thái terminal.
- **Cách xử lý:**
  - Container gốc gắn thêm `data-has-cancel="@Model.DaCoYeuCauHuy..."`, `data-cancel-status="@(Model.TrangThaiYeuCauHuy ?? "")"` và **`data-is-terminal="@((Model.DaHoanThanhNghiemThu || Model.TrangThai == "VangMat" || Model.TrangThaiDatLich == "DaHuy").ToString().ToLowerInvariant())"`**.
  - Gắn đủ 12 ID DOM chuẩn cho JS polling cập nhật: `#sessionHeaderStatusBadge`, `#adminBookingStatusText`, `#adminCompletedText`, **`#adminSessionNotes`**, `#teacherAttendanceBadge`, `#studentAttendanceBadge`, `#adminTeacherLeaveBadge`, **`#adminTeacherLeaveTime`**, `#adminStudentLeaveBadge`, **`#adminStudentLeaveTime`**, **`#adminActualStart`**, **`#adminActualEnd`** (luôn render sẵn các thẻ này trong DOM thay vì ẩn `if` ở server để JS cập nhật realtime ngay khi dữ liệu thay đổi).
- **Output & Nơi nhận Output:** `initClassroomRealtimeSync` (với `role === 'admin'`) cập nhật cả 12 phần tử DOM này và gọi `stopAllTimers()` ngay khi `data-is-terminal === 'true'` / `isTerminalNow == true` / HTTP `403|400|404|409`.

---

## 5. `DONET_Academy.Web\Areas\Teacher\Views\Schedule\Index.cshtml` (214 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model DONET_Academy.Core.Contracts.TeacherSchedulePageDto` (gồm `Slots` và `ApprovedSubjects`).
  - **Controller/Action truyền xuống:** `Areas/Teacher/Controllers/ScheduleController.Index()`. Có thể kèm `ViewData["Error"]` nếu `GET api/tutoring/schedule/my` lỗi, hoặc `TempData["Error"]` / `TempData["Success"]` từ `Create`, `Update`, `Delete`.

### 5.1. Khối Razor khởi tạo thời gian mặc định & Header mở ca (`Schedule/Index.cshtml`, dòng 1–27)
- **Nhiệm vụ:** Tính thời điểm mặc định cho modal mở ca (theo giờ Việt Nam UTC+7: bắt đầu `+30 phút`, kết thúc `+120 phút`) và hiển thị nút mở ca nếu giáo viên đã có môn học được duyệt.
- **Cách xử lý:** Dùng thống nhất thuật ngữ tiếng Việt `"Quản trị viên"` (thay `"Admin"`) trên các thông báo chờ phê duyệt.

### 5.2. Bảng danh sách khung giờ rảnh & trạng thái rỗng (`Schedule/Index.cshtml`, dòng 29–117)
- **Nhiệm vụ:** Hiển thị danh sách ca rảnh đã mở của giáo viên hoặc trạng thái rỗng `_EmptyState`.
- **Cách xử lý:**
  - Với mỗi slot `s`: tính **`isExpiredEmpty = s.TrangThai == "Trong" && DateTime.SpecifyKind(s.ThoiGianBatDau, DateTimeKind.Utc) <= DateTime.UtcNow`**.
  - Nếu `isExpiredEmpty == true`: đổi badge thành màu xám (`bg-secondary-subtle text-secondary`) với text `"Đã quá giờ"` và **ẩn nút `Sửa`** (chỉ giữ nút `Xóa` để tránh giáo viên bấm Sửa ca trống đã quá giờ).
  - Các slot còn hạn ở `Trong`: giữ nguyên nút `Sửa` (nạp modal `#editSlotModal`) và form xóa inline.
- **Output & Nơi nhận Output:** Nút `Sửa` → `initEditSlotModal()`/`initScheduleSlotTimeSync()`; Form xóa → `ScheduleController.Delete`.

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

## 6. `DONET_Academy.Web\Areas\Teacher\Views\Classrooms\Index.cshtml` (214 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model List<DONET_Academy.Core.Contracts.SessionDto>`.
  - **Controller/Action truyền xuống:** `Areas/Teacher/Controllers/ClassroomsController.Index()`.

### 6.1. Header & Danh sách thẻ phiên học 1-1 (`Classrooms/Index.cshtml`, dòng 6–157)
- **Nhiệm vụ:** Hiển thị tất cả phiên học 1-1 của giáo viên, trạng thái điểm danh, ghi chú và các nút thao tác tương ứng trạng thái ca dạy (chống link phòng trùng lặp và ẩn hủy khi hết giờ).
- **Cách xử lý:**
  - Với mỗi `SessionDto p`: tính `startUtc`, `endUtc`, `isBeforeOpen = DateTime.UtcNow < startUtc.AddMinutes(-15)`, **`canTeacherCancel = DateTime.UtcNow < endUtc`**, **`isClosedAbsent = !p.DaHoanThanhNghiemThu && p.TrangThai == "VangMat"`**.
  - Mục `Phòng trực tuyến`:
    + Nếu `p.DaHoanThanhNghiemThu`: hiện link `"Xem tóm tắt buổi dạy (@p.MaPhong)"` tới `/Classroom/Room/@p.MaPhienHoc`.
    + Ngược lại: chỉ hiển thị text `"Phòng 1-1 DONET (@p.MaPhong)"` (tránh trùng link với nút footer; nếu `!isClosedAbsent && isBeforeOpen` thì thêm `"· Mở phòng trước 15 phút"`).
  - Footer hành động:
    + `p.DaHoanThanhNghiemThu`: hiện text đã chuyển học phí vào ví.
    + `isClosedAbsent`: hiện nút `"Xem chi tiết phiên"` tới `/Classroom/Room/@p.MaPhienHoc`.
    + Đang active: nút `"Hủy buổi dạy (Hoàn 100%)"` chỉ hiển thị khi **`canTeacherCancel == true`** (`DateTime.UtcNow < endUtc`).

---

## 7. `DONET_Academy.Web\Areas\Student\Views\Tutors\Index.cshtml` (388 dòng)

- **`@model` & Nguồn truyền dữ liệu:**
  - `@model List<DONET_Academy.Core.Contracts.TutorListItemDto>`.
  - **Controller/Action truyền xuống:** `Areas/Student/Controllers/TutorsController.Index(...)`.

### 7.2. Tab 1: Bộ lọc & Danh sách Gia sư + Ca rảnh (`#tab-tutors`, dòng 68–215)
- **Cách xử lý:**
  - **Form lọc (`GET /Student/Tutors`):** Layout responsive `col-lg-4/3/2/3`, nút `Lọc` và `Xóa` wrap linh hoạt.
  - **Form Theo dõi (`POST /Student/Tutors/ToggleFollow`):** Gửi kèm 3 hidden input bảo toàn bộ lọc (`subjectId`, `search`, `maxPrice`).
  - **Danh sách ca rảnh:** Hiển thị 4 ca đầu tiên (`gv.LichRanhs.Take(4)`); nếu `gv.LichRanhs.Count > 4`, render thêm thẻ **`<details>`** (`"Xem thêm @(gv.LichRanhs.Count - 4) khung giờ rảnh khác"`) chứa phần `Skip(4)` giúp học sinh xem hết lịch rảnh của gia sư.

### 7.3. Tab 2: Danh sách Lịch Học 1-1 Của Tôi (`#tab-bookings`, dòng 220–320)
- **Cách xử lý:**
  - Tính thêm `isBeforeOpen = DateTime.UtcNow < startUtc.AddMinutes(-15)`.
  - Dòng `Mã phòng`: nếu `b.TrangThai == "HoanThanh"` hiện link `"Xem tóm tắt buổi học"`; nếu `(DaDat || DangDienRa) && isBeforeOpen` hiện thông báo `"Mở phòng trước giờ học 15 phút"` (bỏ link trùng lặp khi đã có nút `"Vào phòng học"`).
  - Nút `"Yêu cầu hủy"`: chỉ hiển thị khi **`b.TrangThai == "DaDat"`** (đã loại bỏ `DangDienRa`/`ChoXacNhan` để đồng nhất với `CancellationService`) và `(!b.DaCoYeuCauHuy || b.TrangThaiYeuCauHuy == "TuChoi") && hoursLeft > 0`.

---

## 8. `DONET_Academy.Web\Areas\Student\Views\Tutors\Book.cshtml` (70 dòng)

- Không thay đổi cấu trúc chính; header dùng `flex-wrap` và cập nhật nhãn tiếng Việt `"sau khi Quản trị viên duyệt"`.

---

## 9. `DONET_Academy.Web\Areas\Student\Views\Community\Index.cshtml` (211 dòng)

- **Controller/Action:** `Student/CommunityController.Index(...)` (hỗ trợ `Student`, `Teacher`, `Admin`).
- **Cập nhật UI & Quyền Admin:**
  - Định nghĩa biến `isAdmin = User.IsInRole(Tv1Roles.Admin)` và `hasFilter = !string.IsNullOrWhiteSpace(search) || sort != "newest"`.
  - Thanh bộ lọc bổ sung nút **`"Đặt lại"`** (`/Student/Community`) khi `hasFilter == true`; đồng thời `_EmptyState` phân biệt khi đang lọc (`"Không tìm thấy bài viết phù hợp"` + nút `"Đặt lại"`).
  - Ẩn hoàn toàn nút `Báo cáo` trên từng bài viết và không render DOM modal `#reportViolationModal` khi **`isAdmin == true`**.

---

## 10. `DONET_Academy.Web\Areas\Student\Views\Community\Details.cshtml` (196 dòng)

- **Cập nhật UI & Quyền Admin:**
  - Form xóa bài dùng thông báo xác nhận `"Xác nhận xóa bài viết này?"` (bỏ từ `"xóa ẩn"`).
  - Ẩn nút `Báo cáo vi phạm` trên bài viết, ẩn nút `Báo cáo` trên từng bình luận và không render modal `#reportViolationModal` khi **`isAdmin == true`**.

---

## 11. `DONET_Academy.Web\Areas\Admin\Views\Tutoring\Slots.cshtml` (330 dòng)

- **Cập nhật bộ lọc & JS đồng bộ theo tab:**
  - Khai báo `slotStatuses = ["Trong", "DaDat", "DangHoc", "HoanThanh", "DaHuy"]` và `bookingStatuses = ["ChoXacNhan", "DaDat", "DangDienRa", "HoanThanh", "DaHuy"]` để `#filterStatus` chỉ hiển thị đúng enum trạng thái của tab đang active.
  - Link mở phòng trên tab `Bookings` đổi nhãn từ `"Mở phòng học"` thành `"Giám sát phòng"`.
  - Script inline (dòng 285–329): bổ sung hàm `rebuildStatusOptions(tabKey)` để mỗi lần Admin chuyển tab `Lịch rảnh <-> Lịch đã đặt`, dropdown `#filterStatus` tự rebuild danh sách `<option>` tương ứng mà không còn optgroup trộn lẫn.

---

## 12. `DONET_Academy.Web\Areas\Admin\Views\Tutoring\Sessions.cshtml` (145 dòng) & `13. Reviews.cshtml` (132 dòng)

- Điều chỉnh responsive Bootstrap grid cột filter (`col-lg-* col-md-*`, nút wrap) để hiển thị gọn gàng trên màn hình hẹp.

---

## 14. `DONET_Academy.Web\Areas\Admin\Views\Moderation\Index.cshtml` (430 dòng)

- **Cập nhật đếm tồn đọng & Bảng báo cáo:**
  - Sử dụng trực tiếp **`Model.PendingCancelCount`** và **`Model.PendingReportCount`** do `Admin/ModerationController.Index` tính từ server (thay vì đếm trên danh sách đã lọc ở view), giúp badge số lượng chờ duyệt trên 2 tab luôn chính xác kể cả khi Admin đang chọn filter `Đã duyệt` / `Từ chối`.
  - Bảng Báo cáo vi phạm bổ sung thêm cột **`THỜI GIAN TẠO`** hiển thị `DisplayFormatHelper.FormatVnDateTime(r.NgayTao)`.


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

Tổng số dòng: **901 dòng**. Toàn bộ module được bọc trong IIFE `(function () { ... })()` (dòng 5–901) để tránh ô nhiễm global scope, ngoại trừ cờ điều phối toàn cục `window.__donetBypassLeaveGuard`.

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
  5. **`sendKeepAlive()` (dòng 224–237):**
     - Nếu thiếu `keepAliveUrl` hoặc `isBypassed()` thì bỏ qua; ngược lại gửi `POST /Classroom/KeepAlive/{id}` tới `ClassroomController.KeepAlive`.
     - Gọi ngay lần đầu khi vào phòng, gọi lại một nhịp **dự phòng sau `2500ms` (2.5 giây)** nếu `!window.__donetBypassLeaveGuard` (chống đua beacon `unload` cũ khi mở phòng / F5), và lặp định kỳ mỗi **45.000 ms (45 giây)**.
  6. **`window.addEventListener('pageshow', ...)`:** Nếu `event.persisted === true` (quay lại từ bfcache), reset cờ bypass/inFlight và gọi ngay `sendKeepAlive()`.
  7. **`sendLeaveFetch(mode)`:** Chạy `Promise.race` gửi `POST /Classroom/LeaveBeacon/{id}?mode=...` kèm timeout `500ms`.
  8. **`form[data-bypass-leave-guard="true"]` submit listener:** Bật `setBypassed()` cho form Logout / Tạm rời phòng / Kết thúc / Hủy buổi.
  9. **`document.addEventListener('click', ...)`:** Chặn click link rời trang để bắn `sendLeaveFetch('explicit')` trước khi chuyển trang.
  10. **`document.addEventListener('submit', ...)`:** Kiểm tra sớm `if (e.defaultPrevented) return;` trước khi xử lý, rồi bắn `sendLeaveFetch('explicit')` cho form ngoài phòng học không có `data-bypass-leave-guard`.
  11. **`window.addEventListener('pagehide', ...)`:** Gửi `navigator.sendBeacon` (`mode=unload`) nếu `!isBypassed()`.
- **Output & Nơi nhận Output:**
  - `POST /Classroom/KeepAlive/{id}` $\to$ `ClassroomController.KeepAlive` $\to$ `POST api/tutoring/sessions/{id}/keep-alive` (`TutoringService.KeepAliveSessionAsync`).
  - `POST /Classroom/LeaveBeacon/{id}?mode=explicit|unload` $\to$ `ClassroomController.LeaveBeacon` $\to$ `POST api/tutoring/sessions/{id}/leave?mode=...` (`TutoringService.LeaveSessionAsync`).

---

### 2.8. `initClassroomRealtimeSync()`
- **Nhiệm vụ chính:** Đồng bộ trạng thái phòng học 1-1 theo thời gian thực cho cả 3 vai trò (`student`, `teacher`, `admin`), tự động mở phòng khi tới khung giờ `-15 phút`, cập nhật badge điểm danh, banner đối tác (`15p`/`30p`), đồng bộ trạng thái yêu cầu hủy (`hasCancel`/`cancelStatus`), cập nhật toàn bộ thông số màn hình `AdminRoom`, và tự dừng polling ở các trạng thái terminal.
- **Input & Nguồn cung cấp Input:** Container `[data-classroom-room="true"]` mang `data-session-id`, `data-room-role`, `data-status-url`, `data-self-left`, `data-is-completed`, **`data-is-terminal`**, **`data-has-cancel`**, **`data-cancel-status`**, `data-before-open`, `data-open-join-utc`.
- **Thoát sớm:** Dừng khởi tạo nếu thiếu `sessionId`/`statusUrl`, hoặc `initialCompleted === true`, hoặc **`role === 'admin' && initialTerminal === true`** (`daHoanThanhNghiemThu || TrangThai == 'VangMat' || TrangThaiDatLich == 'DaHuy'`).
- **Chi tiết hàm con & luồng `syncStatus()`:**
  1. **`stopAllTimers()`:** Dọn sạch `statusPollTimer` và gọi `stopPartnerCountdown()`. Được gọi ngay trong `navigateSelfRefresh()`, khi nhận HTTP `401`, `403`, hoặc khi `role === 'admin'` nhận `400`/`404`/`409`.
  2. **`navigateSelfRefresh()`:** Gọi `stopAllTimers()`, bật `window.__donetBypassLeaveGuard = true` và `window.location.replace('/Classroom/Room/' + sessionId)`.
  3. **Tự động dừng polling khi terminal (`isTerminalNow`):** Khi `Boolean(data.daHoanThanhNghiemThu) || data.trangThai === 'VangMat' || data.trangThaiDatLich === 'DaHuy'`, dừng `statusPollTimer`.
  4. **Kiểm tra chuyển pha cho `student` & `teacher`:** Reload ngay khi đổi `daHoanThanhNghiemThu`, `selfLeftNow`, **`Boolean(data.daCoYeuCauHuy) !== initialHasCancel`**, hoặc **`(data.trangThaiYeuCauHuy || '') !== initialCancelStatus`**.
  5. **Nhánh `role === 'admin'`:** Ngoài 4 phần tử cũ (`#adminTeacherLeaveBadge`, `#adminStudentLeaveBadge`, `#adminBookingStatusText`, `#adminCompletedText`), JS cập nhật thêm realtime 5 phần tử mới trên `AdminRoom.cshtml`: **`#adminActualStart`**, **`#adminActualEnd`**, **`#adminSessionNotes`** (fallback `'Chưa có ghi chú buổi học.'`), **`#adminTeacherLeaveTime`** (`d-none` nếu rỗng), **`#adminStudentLeaveTime`** (`d-none` nếu rỗng).

---

### 2.9. `initScheduleSlotTimeSync()`
- **Nhiệm vụ chính:** Tự đồng bộ thời gian kết thúc theo thời lượng khi đổi giờ bắt đầu trong `#addSlotModal` / `#editSlotModal` và hiển thị preview tiếng Việt 24h.
- **Cải tiến an toàn `parseLocalDateTime`:** Bổ sung chặn `if (year < 1000) return null;` để tránh sinh mốc thời gian sai khi người dùng đang gõ dở năm trên input `datetime-local`.

---

### 2.10. Điểm khởi chạy `DOMContentLoaded` của `tv4-tutoring.js` (cuối file)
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

Tổng số dòng của `site.js`: **351 dòng**. Toàn bộ file được bao bọc trong `document.addEventListener('DOMContentLoaded', function () { ... })`. Tệp này được nạp trên **tất cả các trang** của hệ thống thông qua `_Layout.cshtml` (447 dòng) và `_AdminLayout.cshtml` (297 dòng). Các thao tác đọc/ghi `sessionStorage` (`mascot_interacted`, `mascot_user_logged`) trong khối Mascot (`site.js`) đều được bọc `try/catch` an toàn khi trình duyệt chặn storage.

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
   - **SSE Stream (`_Layout.cshtml`, dòng 393–403):** Mở `new EventSource('/Account/NotificationStream')` tới `NotificationStreamController.Get()`. Chỉ khi nhận `e?.data === 'refresh'` mới kích hoạt `refreshTv1Count()`, `refreshDonetWallet()`, và phát sự kiện toàn cục `window.dispatchEvent(new CustomEvent('donet:notification-refresh'))` — sự kiện này được `tv4-tutoring.js` lắng nghe để kích hoạt ngay `syncStatus()` trong phòng học 1-1!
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

### 6.2. Điều hướng TV4 & Bảo vệ Layout Chung (`_Layout.cshtml` 447 dòng & `_AdminLayout.cshtml` 297 dòng)
1. **Menu người dùng (`DONET_Academy.Web\Views\Shared\_Layout.cshtml`):**
   - Responsive breakpoint `@media (min-width: 1200px) and (max-width: 1399.98px)` co giãn gọn logo, font và kích thước mascot trên laptop vừa.
   - Bổ sung kiểm tra `isAdminUser`: khi Admin truy cập trang public qua cổng người dùng sẽ hiển thị capsule `"Hồ Sơ"` / `"Quản Trị"` và nút `"Quay lại Quản Trị"`.
   - Bong bóng thoại mascot kiểm tra `User.Identity?.IsAuthenticated == true` để ẩn ngay cho cả Admin lẫn người dùng thường đã đăng nhập; các mục active dropdown Học sinh (`Combinations`, `Assignments`, `Missions`) dùng `color: #B45309` tương phản cao.
   - **Vai trò Học Sinh (`isStudent`):** `Gia Sư 1-1` $\to$ `/Student/Tutors`, `Cộng Đồng` $\to$ `/Student/Community`.
   - **Vai trò Giáo Viên (`isTeacher`):** `Lịch Dạy` $\to$ `/Teacher/Schedule`, `Lớp 1-1` $\to$ `/Teacher/Classrooms`, `Cộng Đồng` $\to$ `/Student/Community`.
2. **Menu Quản trị (`DONET_Academy.Web\Areas\Admin\Views\Shared\_AdminLayout.cshtml`):**
   - Navbar gắn `navbar-dark` + `data-bs-theme="dark"` để chữ menu luôn rõ nét trên nền tối, các menu dropdown gắn `background-color: #FFFFFF` + `data-bs-theme="light"`, và có responsive breakpoint `1200px–1399.98px`.
   - **Dropdown `Đào tạo` (TV2/TV3):** `Khối lớp & Môn học` (`/Admin/AcademicCatalog`), `Tổ hợp môn` (`/Admin/Combinations`), `Khóa học & Học viên` (`/Admin/Courses`), `Ngân hàng câu hỏi` (`/Admin/QuestionBank`), `Chứng chỉ & Đề thi` (`/Admin/Exams`).
   - **Dropdown `Gia sư 1-1` (TV4):** `Lịch rảnh & Đặt lịch` (`/Admin/Tutoring/Slots`), `Phiên học 1-1` (`/Admin/Tutoring/Sessions`), `Đánh giá buổi học` (`/Admin/Tutoring/Reviews`), `Kiểm duyệt & Hủy buổi` (`/Admin/Moderation`).

---

### 6.3. TV4 gọi TV5: Ví tiền, Tạm giữ Escrow, Hoàn tiền & Quyết toán (`IWalletService` / `WalletService`)
Hợp đồng giao tiếp được định nghĩa tại `DONET_Academy.Core\Interfaces\IWalletService.cs` (dòng 35–42) và cài đặt tại `DONET_Academy.Infrastructure\Services\WalletService.cs`:

| Hàm TV5 (`IWalletService`) | Vị trí định nghĩa | Điểm TV4 gọi | Nghiệp vụ thực thi trong `WalletService` |
|---|---|---|---|
| `TamGiuTienDatLichAsync(int maHocSinh, int maDatLich, decimal soTien, CancellationToken ct = default)` | `IWalletService.cs` (dòng 39)<br>`WalletService.cs` (dòng 282–352) | `TutoringService.CreateBookingAsync` (`TutoringService.cs` dòng 709) | Khóa ví học sinh (`GetLock(wallet.MaViTien)`), kiểm tra chưa có `KhoanTamGiu` cho `maDatLich`, kiểm tra `SoDuKhaDung >= soTien`, trừ `SoDuKhaDung`, cộng `SoDuDongBang`, tạo bản ghi `KhoanTamGiu` (`DaGiaiPhong = false`) và bút toán `GiaoDichVi` loại `TamGiuDatLich`. Trả về `WalletOperationResult`. |
| `HoanTienHuyLichAsync(int maYeuCauHuy, int maDatLich, decimal soTienHoan, CancellationToken ct = default, string? lyDoMoTa = null)` | `IWalletService.cs` (dòng 40)<br>`WalletService.cs` (`FormatRefundDescription` L23–39, hàm chính L371+) | 1. `CancellationService.ReviewCancellationAsync`<br>2. `TutoringService.AutoRefundNoShowSessionInternalAsync`<br>3. `TutoringService.AutoRefundTeacherLeaveViolationInternalAsync`<br>4. `CommunityService.CancelAndRefundBookingForBanAsync` (qua `ResolveReportAsync`) | - Helper nội bộ **`FormatRefundDescription`** đảm bảo mọi mô tả giao dịch hoàn tiền luôn gắn đủ cả tag `[DatLich:#{maDatLich}]` lẫn `[YeuCauHuy:#{maYeuCauHuy}]` (ngay cả khi chuỗi truyền vào đã có sẵn `[DatLich:#...]`).<br>- Hoàn 0đ chuyển sang `QuyetToanBuoiHocAsync`; hoàn 100% giải phóng ký quỹ về ví HS; hoàn một phần (ví dụ 60%) khóa cả ví HS và ví GV tăng dần chống deadlock rồi chia phần còn lại cho GV + sàn. |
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
  - `DONET_Academy.Backend\Services\TeacherEligibilityService.cs` (dòng 10–24): Kiểm tra đồng thời cả **3 điều kiện**:
    1. Bảng `GiaoVien_MonHocs` có bản ghi khớp `(MaHoSoGiaoVien, MaMonHoc)` với `TrangThaiDuyet == TrangThaiHoSoGiaoVien.DaDuyet` **và môn học chưa bị Admin ẩn (`x.MonHoc != null && x.MonHoc.TrangThai == true`)**.
    2. Bảng `HoSoGiaoViens` có hồ sơ khớp `MaHoSoGiaoVien` với `TrangThaiDuyet == TrangThaiHoSoGiaoVien.DaDuyet`, kèm `NguoiDung != null`, `TaiKhoan != null` và `TaiKhoan.TrangThai == true`.
- **Các điểm TV4 gọi `CanTeachAsync`:**
  1. `TutoringService.CreateSlotAsync` — chặn mở ca dạy mới nếu hồ sơ/môn chưa duyệt hoặc môn đã ẩn (trả `403`).
  2. `TutoringService.UpdateSlotAsync` — chặn sửa môn học sang môn chưa duyệt hoặc đã ẩn (trả `403`).
  3. `TutoringService.GetSlotForBookingAsync` & `TutoringService.BookSlotAsync` — kiểm tra lại ở bước xem trước xác nhận đặt lịch và thời điểm đặt lịch thực tế (trả `400`).

---

### 6.6. Đăng ký DI Module (`DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs`) & Điểm chạm chéo TV1/TV2/TV3 bổ sung
- **`TeamModuleExtensions` (`DONET_Academy.Backend\Extensions\TeamModuleExtensions.cs`, L1–82):**
  - `AddTv2Module` (L28–50): bổ sung `IAdminAcademicService -> AdminAcademicService` (L34) và `services.Configure<Tv2CourseOptions>(...)` (L44–47).
  - `AddTv3Module` (L52–63): bổ sung `IExamActivityService -> ExamActivityService` (L57).
  - `AddTv4Module` (L65–74): đăng ký `ITutoringService`, `ICancellationService`, `ICommunityService`, và `SessionAutoCompletionService` (`AddHostedService`).
- **`PublicCatalogController.Home` (`DONET_Academy.Backend\Controllers\PublicCatalogController.cs`, L20–62):**
  - Thay vì đọc thẳng `HoSoGiaoVien.DanhGiaTB` (có thể lệch khi chưa có đánh giá), trang chủ tổng hợp `ratingStats` trực tiếp từ `db.DanhGias` (`Average` + `Count`, mặc định `0.0` khi 0 đánh giá), đồng bộ hoàn toàn với `GetApprovedTutorsAsync`.
- **Tinh chỉnh UI liên thông (`Account/Profile.cshtml`, `Home/Index.cshtml`):**
  - `Account/Profile.cshtml` (L44): bổ sung class `mb-2` cho `<select name="MaMonHoc">` để tách rõ dropdown chọn môn dạy với ô nhập "Trình độ".
  - `Home/Index.cshtml` (L59–68): cập nhật câu chào thân thiện của mascot Chim Hoàng Anh.


---

