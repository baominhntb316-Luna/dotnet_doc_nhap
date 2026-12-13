# TỔNG HỢP FLOW HỆ THỐNG & ĐẶC TẢ USE CASE THÀNH VIÊN 4 (TV4) — DONET ACADEMY

> **Tài liệu ôn tập / vấn đáp & đối chiếu mã nguồn thực tế**  
> **Workspace đối chiếu:** `D:\CODE programe\DOTNET Pj\DONET_Academy_Project` (.NET 10, ASP.NET Core MVC BFF + Backend API tách biệt, EF Core Code First, SQL Server / InMemoryDemo).  
> **Phạm vi:** Flow 0 khởi động toàn hệ thống + Toàn bộ Flow chi tiết các tầng thuộc **Thành viên 4** (Module 5, 6, 7, 8, 16 + Quản trị Admin TV4) + Đặc tả Use Case chuẩn hóa theo form `dacta2` cập nhật 100% theo code hiện hành.

---

# PHẦN I — TỔNG HỢP & GIẢI THÍCH FLOW HỆ THỐNG

## 1. Flow 0 (Bắt buộc): Khi mở hệ thống lên, chương trình lần lượt chạy những gì? Đi qua các tầng nào?

### 1.1. Sơ đồ tổng quan khởi động & vòng đời Request (Flow 0)

```mermaid
flowchart TD
    S0["1. Run_Web_Demo.bat<br/>Khởi chạy demo 2 Host"] --> S1["2. Kiểm tra & bật LocalDB<br/>sqllocaldb info/create/start MSSQLLocalDB"]
    S1 --> S2["3. Kiểm tra .NET 10 SDK & nạp biến môi trường<br/>ASPNETCORE_ENVIRONMENT=Development, Backend__BaseUrl"]
    S2 --> S3["4. Dọn tiến trình cũ & Build<br/>dotnet build DONET_Academy.slnx"]
    S3 --> B1["5. Khởi chạy Host 1: Backend API<br/>http://localhost:5129"]
    S3 --> W1["6. Khởi chạy Host 2: Web MVC BFF<br/>http://localhost:5128"]

    subgraph BE["DONET_Academy.Backend (Port 5129)"]
        B1 --> B2["DatabaseProvider:Mode = Auto<br/>Thử SQL Server master (8s) -> Fallback InMemoryDemo 'DONET_TV1'"]
        B2 --> B3["Đăng ký IdentityCore, Tv1Bearer (3h), RateLimiter, SignalR"]
        B3 --> B4["TeamModuleExtensions:<br/>AddTv1Module..AddTv5Module<br/>(gồm SessionAutoCompletionService 15s)"]
        B4 --> B5["Tv1Seed.InitializeAsync:<br/>EnsureCreated / MigrateAsync -> ReferenceDataSeeder -> DevDemoDataSeeder -> Seed Users/Roles"]
        B5 --> B6["Middleware Pipeline:<br/>UseAuthentication -> Check SecurityStamp/TrangThai/donet:user (401) -> UseAuthorization -> MapControllers & MapHub(/hubs/notifications)"]
    end

    subgraph FE["DONET_Academy.Web (Port 5128)"]
        W1 --> W2["HttpClient('Backend') timeout 20s + BackendApiClient / Tv1ApiClient"]
        W2 --> W3["Cookie Auth 'Donet.Frontend.Auth' (3h sliding)<br/>OnValidatePrincipal gọi GET api/auth/me<br/>OnRedirectToLogin trả 401 JSON cho AJAX/SSE"]
        W3 --> W4["Middleware: Session -> Authentication -> Authorization -> LegacyDemoOnly -> Route Areas/Default"]
    end

    subgraph Browser["Trình duyệt người dùng"]
        W4 --> BR1["Tải HomeController.Index -> GET api/public/home -> Render _Layout.cshtml"]
        BR1 --> BR2["site.js: Mascot Capsule, Rigging SVG, Modal Auth, showToast"]
        BR1 --> BR3["Đã đăng nhập: refreshTv1Count() + refreshDonetWallet() + EventSource('/Account/NotificationStream')"]
        BR3 <-->|"SSE <-> SignalR Client"| NS["NotificationStreamController <-> Backend NotificationHub"]
        BR1 --> BR4["Điều hướng tới màn hình TV4:<br/>/Student/Tutors, /Teacher/Schedule, /Teacher/Classrooms,<br/>/Classroom/Room/{id}, /Student/Community, /Admin/Moderation, /Admin/Tutoring/*"]
    end
```

### 1.2. Giải thích từng bước từ lúc bấm chạy đến khi vào màn hình TV4

#### Bước 1 — Script khởi chạy `Run_Web_Demo.bat` (`L1–L115`)
1. **`[1/5]` Chuẩn bị SQL Server LocalDB (`L13–L38`):** Chạy `where sqllocaldb`, kiểm tra `sqllocaldb info MSSQLLocalDB` (chưa có thì `sqllocaldb create MSSQLLocalDB`), rồi `sqllocaldb start MSSQLLocalDB` cho database `DONET_Academy_V2_DB`.
2. **`[2/5]` Kiểm tra `.NET 10 SDK` & đặt biến môi trường (`L41–L58`):** Đặt `ASPNETCORE_ENVIRONMENT=Development`, `Backend__BaseUrl=http://localhost:5129/`, `Tv1__AdminEmail=admin@donet.academy`, `Tv1__AdminPassword=Admin@2026!`, `Tv1__DemoPassword=Demo@2026!`.
3. **`[3/5]` Dọn tiến trình & Build (`L60–L71`):** `taskkill /F /IM DONET_Academy.Backend.exe` và `DONET_Academy.Web.exe`, chạy `dotnet build DONET_Academy.slnx`.
4. **`[4/5]` Mở Host Backend API port `5129` (`L75–L85`):** Chạy `dotnet run --project DONET_Academy.Backend --no-build --no-launch-profile --urls http://localhost:5129`, polling `http://localhost:5129/api/public/home` tối đa 20 giây (40 lần × 500ms).
5. **`[5/5]` Mở Host Web MVC port `5128` (`L87–L115`):** Chạy `dotnet run --project DONET_Academy.Web --no-build --no-launch-profile --urls http://localhost:5128`, polling `http://localhost:5128/` tối đa 15 giây (30 lần × 500ms), rồi tự mở trình duyệt tới `http://localhost:5128`.

#### Bước 2 — Khởi động Host Backend (`DONET_Academy.Backend\Program.cs`, `L1–L121`)
1. **Auto-Detect DB Provider (`L14–L37`):** Đọc `DatabaseProvider:Mode` (ở `appsettings.Development.json` là `"Auto"`, `appsettings.json` là `"SqlServer"`).
   - Nếu `"Auto"` (chỉ Development): thử mở kết nối SQL Server tới `InitialCatalog = "master"` với `ConnectTimeout = 8`. Thành công -> dùng SQL Server (`UseSqlServer(DefaultConnection)`); gặp `SqlException` -> fallback sang EF Core `UseInMemoryDatabase("DONET_TV1")` (`demo = true`).
2. **Identity, Authentication & RateLimit (`L38–L65`):**
   - `AddIdentityCore<ApplicationUser>`: email duy nhất, password >= 8 ký tự, khóa đăng nhập sai 5 lần / 15 phút.
   - `AddAuthentication("Tv1Bearer").AddBearerToken("Tv1Bearer", ...)` với `BearerTokenExpiration = 3 giờ`.
   - `AddRateLimiter`: policy `"auth"` giới hạn `30` request/phút (trả `429`).
   - `AddSignalR()`, `AddControllers()` (`ReferenceHandler.IgnoreCycles`), `AddProblemDetails()`.
3. **Đăng ký DI theo từng thành viên (`TeamModuleExtensions.cs`, `L14–L76`):**
   - `AddTv1Module()`: `ICurrentUserService` -> `CurrentUserService`, `AccountService`, `AccountEmailService`, `IPremiumWalletService` -> `PremiumWalletService`, `PremiumService`, `ITeacherEligibilityService` -> `TeacherEligibilityService`, `INotificationService` -> `NotificationService`.
   - `AddTv2Module()`: `ICombinationService`, `ICourseService`, `IAdminAcademicService`, `IAiTutorService`, `Tv2CourseOptions`, `Tv2AiTutorOptions`, `HttpClient<IAiTextGenerator, Tv2GeminiTextGenerator>` (timeout 17s).
   - `AddTv3Module()`: `IExamActivityService`, `MissionProgressService`, `AttemptCompletion`, `Tv3Transaction`, `ExpiredDraftWorker` (`HostedService`).
   - `AddTv4Module()`:
     - `ITutoringService` -> `TutoringService` (Scoped)
     - `ICancellationService` -> `CancellationService` (Scoped)
     - `ICommunityService` -> `CommunityService` (Scoped)
     - `SessionAutoCompletionService` (`AddHostedService`, chạy ngầm định kỳ **15 giây/lần** sau 10 giây khởi động).
   - `AddTv5Module()`: `IWalletService` -> `WalletService`, `IRevenueReportService` -> `RevenueReportService`.
4. **Seed & Migrate CSDL (`Tv1Seed.InitializeAsync`, `L11–L103`):**
   - Nếu InMemory: `db.Database.EnsureCreatedAsync()`.
   - Nếu SQL Server & `Tv1:CreateSchema == true` (Development): kiểm tra database có bảng cũ không có `__EFMigrationsHistory` hay chưa, rồi gọi `db.Database.MigrateAsync()`.
   - Mở transaction `Serializable` (nếu Relational):
     - `ReferenceDataSeeder.Seed(db)`: seed `KhoiLop` (10, 11, 12), 6 `MonHoc`, `ToHopMon` (A00, B00, D01, A01), `VaiTro` (`HocSinh`, `GiaoVien`, `Admin`), `CapDo`, **`ChinhSachHuy`** mặc định (`"Hủy trước 48 giờ hoàn 100%"`, `48`, `1.0`), **`ChinhSachHoaHong`** mặc định (`"Phí sàn tiêu chuẩn 20%"`, `0.20`), `GoiPremium`, `CauHinhHeThong`, `MauNhiemVu` + `SeedDaily(db)`.
     - Nếu `Development && Tv1:SeedDemo`: chạy `DevDemoDataSeeder.Seed(db)` + tạo 2 gói Premium nếu trống.
     - Tạo tài khoản `Admin` (`admin@donet.academy`) và 2 tài khoản demo (`an.student@donet.academy`, `binh.teacher@donet.academy`) vào ASP.NET Identity kèm `HoSoHocSinh` / `HoSoGiaoVien`.
5. **Middleware Pipeline Backend (`Program.cs`, `L87–L121`):**
   - `UseExceptionHandler()` -> `UseRouting()` -> `UseRateLimiter()` -> `UseAuthentication()`.
   - **Middleware kiểm tra SecurityStamp & Trạng thái tài khoản (`L93–L107`):** Với mọi request đã xác thực Bearer token, truy vấn `ApplicationUser` và `NguoiDung`, kiểm tra `person?.TaiKhoan?.TrangThai == true`, `AspNet.Identity.SecurityStamp == user.SecurityStamp`, và claim `donet:user == person.MaNguoiDung`. Nếu tài khoản vừa bị khóa (ví dụ qua `Moderation/ResolveReport`) hoặc vừa đổi mật khẩu / đăng xuất -> trả ngay `401 Unauthorized`.
   - `UseAuthorization()` -> guard `/api/demo` -> `MapControllers()` -> `MapHub<NotificationHub>("/hubs/notifications")`.

#### Bước 3 — Khởi động Host Web MVC BFF (`DONET_Academy.Web\Program.cs`, `L1–L113`)
1. **HttpClient tới Backend (`L9–L16`):** Đăng ký `HttpClient("Backend")` trỏ tới `Backend:BaseUrl` (`http://localhost:5129/`), timeout `20s`. Đăng ký `BackendApiClient` và `Tv1ApiClient`.
2. **Cookie Authentication & `OnValidatePrincipal` (`L17–L62`):**
   - Cookie `Donet.Frontend.Auth` (`HttpOnly = true`, `SameSite = Lax`, `SlidingExpiration = true`, `ExpireTimeSpan = 3h`) lưu `access_token` (Bearer token của Backend) bên trong AuthenticationProperties (trình duyệt không bao giờ thấy Bearer token!).
   - **`OnValidatePrincipal` (`L27–L41`):** Đọc `access_token`, gọi `GET api/auth/me` sang Backend; nếu lỗi hoặc đổi role / bị thu hồi stamp -> `ctx.RejectPrincipal()` (ép đăng xuất sạch cookie).
   - **`OnRedirectToLogin` (`L42–L51`) & `IsAjaxOrApiRequest` (`L64–L81`):** Với request AJAX (`X-Requested-With: XMLHttpRequest`, `Accept: application/json` / `text/event-stream`) hoặc các endpoint `/Classroom/Status`, `/Classroom/KeepAlive`, `/Classroom/LeaveBeacon`, `/Account/NotificationStream`, `/Account/NotificationCount`, `/Account/WalletBalance`, `/Student/Community/Vote` -> trả `401 JSON { ok: false, error: "..." }` thay vì redirect `302` HTML! Request điều hướng trang thường mới redirect về `/Account/Login` hoặc `/Admin/Account/Login`.
3. **Pipeline Web (`L87–L113`):** `UseStaticFiles()` -> `UseRouting()` -> `UseSession()` -> `UseAuthentication()` -> `UseAuthorization()` -> `LegacyDemoOnly` guard -> `MapAreaControllerRoute` (`admin_root`, `areas`) & `default` (`Home/Index`).

#### Bước 4 — Trình duyệt tải Home, SSE Notification/Wallet & Điều hướng tới màn hình TV4
1. Trình duyệt gửi `GET /` -> `HomeController.Index()` gọi `GET api/public/home` lấy danh sách môn học, khóa học, giáo viên nổi bật -> render `Views/Home/Index.cshtml` bọc trong `Views/Shared/_Layout.cshtml`.
2. Trong `_Layout.cshtml`:
   - `site.js` (`L6–L351`) khởi chạy: chuẩn hóa Modal (`openModal`/`closeModal` chuyển modal lên trực tiếp `<body>` để tránh lỗi backdrop z-index), `showToast()`, lazy-load `/Account/RegistrationOptions` cho popup Đăng ký, điều khiển Mascot Bé Chim Hoàng Anh 2D SVG Rigging (đọc/ghi `sessionStorage` an toàn trong `try/catch`).
   - Nếu đã đăng nhập (`isAuthenticatedUser`):
     - Gọi ngay `refreshTv1Count()` (`GET /Account/NotificationCount`) và `refreshDonetWallet()` (`GET /Account/WalletBalance`), lặp kiểm tra unread mỗi 30 giây.
     - Mở `new EventSource('/Account/NotificationStream')`: `NotificationStreamController` (`L12–L46`) dùng `access_token` mở SignalR `HubConnection` tới `http://localhost:5129/hubs/notifications`. Khi Backend bắn `NotificationReceived`, `NotificationStreamController` đẩy `data: refresh\n\n` qua SSE -> trình duyệt kiểm tra đúng `e?.data === 'refresh'` rồi gọi `refreshTv1Count()`, `refreshDonetWallet()`, và phát sự kiện `window.dispatchEvent(new CustomEvent('donet:notification-refresh'))` (được màn hình Phòng học 1-1 lắng nghe để sync real-time!).
   - Ngoài ra trên `_AdminLayout.cshtml`: tích hợp dropdown `"Đào tạo"` (TV2/TV3) và `"Gia sư 1-1"` (TV4) kèm `navbar-dark` & responsive `1200px–1399.98px`; nếu Admin truy cập giao diện ngoài qua cổng người dùng thì `_Layout.cshtml` giữ menu `"Quản Trị"` / `"Quay lại Quản Trị"`.
3. Người dùng đăng nhập qua `_AuthModal` (`/Account/Login` -> `BackendApiClient.LoginAsync` -> `POST api/auth/login` + `GET api/auth/me` -> lưu `access_token` vào Cookie `Donet.Frontend.Auth`) và điều hướng tới các màn hình TV4:
   - **Học sinh:** `/Student/Tutors` (Tìm gia sư & Đặt lịch), `/Student/Tutors?tab=bookings` (Lịch học 1-1, Hủy, Đánh giá), `/Classroom/Room/{id}` (Phòng học Live), `/Student/Community` (Diễn đàn).
   - **Giáo viên:** `/Teacher/Schedule` (Lịch rảnh), `/Teacher/Classrooms` (Lớp 1-1), `/Classroom/Room/{id}` (Phòng dạy Live), `/Student/Community`.
   - **Admin:** `/Admin/Tutoring/Slots`, `/Admin/Tutoring/Sessions`, `/Admin/Tutoring/Reviews`, `/Admin/Moderation`, `/Classroom/Room/{id}` (`AdminRoom` giám sát).

---

## 2. Toàn bộ Flow chức năng TV4 từ lớn nhất đến nhỏ nhất (Trace từng tầng)

> **Quy ước đường đi xuyên tầng chuẩn trong toàn hệ thống TV4:**  
> **UI (Razor View + JS)** $\rightarrow$ **Web BFF Controller** $\rightarrow$ **`BackendApiClient` (đính Bearer token từ Cookie)** $\rightarrow$ **Backend API Controller** $\rightarrow$ **Infrastructure Service** $\rightarrow$ **DB (`ApplicationDbContext`) / TV1 (`INotificationService`, `ITeacherEligibilityService`) / TV5 (`IWalletService`) / SignalR (`NotificationHub`)**.

---

### NHÓM A — GIÁO VIÊN: LỊCH RẢNH & LỚP 1-1

#### A1. Xem & Lọc lịch rảnh cá nhân
```mermaid
flowchart LR
    UI["Teacher/Schedule/Index.cshtml"] --> BFF["Teacher/ScheduleController.Index"]
    BFF --> API["GET api/tutoring/schedule/my<br/>TutoringScheduleController.GetMySchedule"]
    API --> SVC["TutoringService.GetTeacherScheduleAsync"]
    SVC --> DB[("LichRanhGiaoViens + MonHoc + DatLichs + GiaoVien_MonHocs")]
```
- **Hàm chính:** `TutoringService.GetTeacherScheduleAsync(int maHoSoGiaoVien, CancellationToken ct = default)` (`TutoringService.cs:437-467`).
  - **Nhiệm vụ:** Lấy toàn bộ ca rảnh của giáo viên (cả Trống, Đã đặt, Đang học, Hoàn thành, Đã hủy) kèm tên học sinh đã đặt và danh sách môn học giáo viên được phép dạy **(chỉ lấy môn đang bật `MonHoc.TrangThai == true`)**.
  - **Input & Nguồn Input:** `maHoSoGiaoVien` từ `ICurrentUserService.GetCurrentTeacherId()` (claim `donet:teacher` trong `TutoringScheduleController.GetMySchedule` `L21-23`), gọi từ `Teacher/ScheduleController.Index()` (`L14-21`).
  - **Logic xử lý:**
    1. Truy vấn `LichRanhGiaoViens` (`AsNoTracking`) của `maHoSoGiaoVien`, include `MonHoc`, `HoSoGiaoVien.NguoiDung`, `DatLichs.HoSoHocSinh.NguoiDung`, sắp xếp `ThoiGianBatDau DESC`.
    2. Truy vấn `GiaoVien_MonHocs` có `TrangThaiDuyet == DaDuyet` -> lấy danh sách `LookupDto(MaMonHoc, TenMonHoc)` từ `MonHocs` với điều kiện `m.TrangThai == true`.
    3. Map từng slot sang `SlotDto` qua `MapSlot(s, bookedStudent)`, chuẩn hóa UTC qua `AsUtc` và mã hóa `RowVersion` Base64.
  - **Output & Nơi nhận:** Trả `TeacherSchedulePageDto(Slots, ApprovedSubjects)` về `Teacher/ScheduleController.Index` -> render bảng lịch trong `Areas/Teacher/Views/Schedule/Index.cshtml` (các ca `Trong` đã quá `ThoiGianBatDau` được gắn badge xám `"Đã quá giờ"` và ẩn nút *Sửa*).

#### A2. Mở modal tạo ca & JS đồng bộ Ngày/Tháng/Năm `BatDau -> KetThuc`
- **Hàm chính:** `initScheduleSlotTimeSync()` (`DONET_Academy.Web\wwwroot\js\modules\tv4-tutoring.js`).
  - **Logic cập nhật:** Bổ sung `if (year < 1000) return null;` trong `parseLocalDateTime` để tránh nhảy năm lỗi khi gõ dở vào ô `datetime-local`.

#### A3. Lưu ca mới (`CreateSlot`)
```mermaid
flowchart LR
    UI["#addSlotModal submit"] --> BFF["Teacher/ScheduleController.Create"]
    BFF --> API["POST api/tutoring/schedule<br/>TutoringScheduleController.CreateSlot"]
    API --> SVC["TutoringService.CreateSlotAsync<br/>(Lock TeacherLock + Validate GiaTien nguyên)"]
    SVC --> EL["TV1: ITeacherEligibilityService.CanTeachAsync<br/>(Hồ sơ + Môn duyệt + MonHoc.TrangThai + TaiKhoan)"]
    SVC --> DB[("LichRanhGiaoViens")]
```
- **Hàm chính:** `TutoringService.CreateSlotAsync(int maHoSoGiaoVien, CreateSlotRequest request, CancellationToken ct = default)` (`TutoringService.cs:583-641`).
  - **Logic xử lý:**
    1. Kiểm tra `GiaTien` phải là số nguyên trong `[50.000đ .. 100.000.000đ]` (`400`), chuẩn hóa `NormalizeToUtc`, kiểm tra `start > UtcNow + 10 phút` (`400`), `(end - start).TotalMinutes` trong **`[45, 105]`** (`MinSlotDurationMinutes = 45` phút, `MaxSlotDurationMinutes = 105` phút — 1 giờ 45 phút; ngoài khoảng trả `400`).
    2. **Khóa `TutoringConcurrencyLocks.GetTeacherLock(maHoSoGiaoVien)`:** Gọi `eligibilityService.CanTeachAsync` (`403` nếu môn chưa duyệt hoặc bị Admin ẩn `MonHoc.TrangThai == false`), kiểm tra trùng giờ (`TrangThai != DaHuy && TrangThai != HoanThanh` $\to$ `409`; các ca `HoanThanh` và `DaHuy` không chặn mở ca mới), lưu `LichRanhGiaoVien` (`TrangThai = Trong`).
  - **Output & Nơi nhận:** `201 Created` (`SlotDto`) -> Redirect về `/Teacher/Schedule`.

#### A4. Sửa ca rảnh (`UpdateSlot`)
- **Hàm chính:** `TutoringService.UpdateSlotAsync(int maHoSoGiaoVien, int maLichRanh, UpdateSlotRequest request, CancellationToken ct = default)` (`TutoringService.cs:528-618`).
  - **Logic xử lý:** Validate sớm `GiaTien` và mốc thời gian -> khóa tuần tự **`TeacherLock -> _slotLocks`**, kiểm tra `404`/`403`/`409`, `CanTeachAsync` (kể cả `MonHoc.TrangThai`), `RowVersionBase64`, overlap và cập nhật.

#### A5. Xóa ca rảnh (`DeleteSlot`)
- **Hàm chính:** `TutoringService.DeleteSlotAsync(int maHoSoGiaoVien, int maLichRanh, CancellationToken ct = default)` (`TutoringService.cs:620-654`).
  - **Logic xử lý:** Lock `GetSlotLock(maLichRanh)` -> kiểm tra `404`/`403`/`409` -> `Remove(slot)` + `SaveChangesAsync()`.

#### A6. Xem danh sách lớp 1-1 của Giáo viên
- **Hàm chính:** `TutoringService.GetMySessionsAsync(...)` (`TutoringService.cs:1096-1116`) -> `Teacher/Views/Classrooms/Index.cshtml`.
  - **Cập nhật UI:** Bỏ link phòng trùng lặp trên card; khi `CoViPhamHoacVangMat == true` hiển thị badge theo `NhanTrangThaiDong` (`Đã đóng (GV rời phòng)`, `Đã đóng (HS rời phòng)`, `Đã đóng (cả hai rời phòng)`,...) và link **`"Xem chi tiết đóng ca"`**; khi hoàn thành bình thường hiện *"Xem tóm tắt buổi dạy"*; khi chưa mở phòng hiện *"Mở phòng trước 15 phút"*. Nút *"Hủy buổi dạy (Hoàn 100%)"* chỉ hiển thị khi `UtcNow < ThoiGianKetThuc` (`canTeacherCancel`).

#### A7. Giáo viên hủy ca đã có Học sinh đặt (hoàn 100% trước giờ kết thúc)
```mermaid
flowchart LR
    UI1["Teacher/Classrooms/Index<br/>#cancelTeacherModal"] --> BFF1["Teacher/ClassroomsController.RequestCancel"]
    UI2["TeacherRoom.cshtml<br/>#cancelTeacherRoomModal (chỉ hiện < endUtc)"] --> BFF2["ClassroomController.CancelByTeacher"]
    BFF1 --> API["POST api/tutoring/cancellations<br/>TutoringCancellationsController.RequestCancellation"]
    BFF2 --> API
    API --> SVC["CancellationService.RequestCancellationAsync<br/>(Lock BookingLock + Chặn spam sau -15p)"]
    SVC --> DB[("YeuCauHuyBuoi (ChoDuyet, 100%)")]
    SVC --> NTF["TV1: SafeNotifyAsync -> HS & Tất cả Admin"]
```
- **Hàm chính:** `CancellationService.RequestCancellationAsync(...)` (`CancellationService.cs:169-377`).
  - **Cập nhật Logic:** Khóa `TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`; nếu đã từng bị Admin `TuChoi` mà đã bước vào cửa sổ `-15 phút` trước giờ học -> trả **`409 Conflict`** chống spam; thông báo tới tất cả Admin từ **cả** bảng legacy (`TaiKhoan_VaiTros`) lẫn ASP.NET Identity (`UserRoles`).

---

### NHÓM B — HỌC SINH: TÌM GIA SƯ & ĐẶT LỊCH 1-1

#### B1. Tìm kiếm / Lọc danh sách gia sư & Nút Xóa lọc
```mermaid
flowchart LR
    UI["Student/Tutors/Index.cshtml<br/>Form GET (search, maMonHoc, maxPrice) / Nút Xóa"] --> BFF["Student/TutorsController.Index"]
    BFF --> API1["GET api/tutoring/tutors"]
    BFF --> API2["GET api/tutoring/bookings/my + profiles/options + following + policy"]
    API1 --> SVC["TutoringService.GetApprovedTutorsAsync"]
    SVC --> DB[("HoSoGiaoVien + LichRanhGiaoVien + GiaoVien_MonHoc + DanhGia")]
```
- **Hàm chính:** `TutoringService.GetApprovedTutorsAsync(...)` (`TutoringService.cs:334-435`), gọi từ `Student/TutorsController.Index` (`TutorsController.cs:16-51`, hỗ trợ cả `maMonHoc` & `subjectId` và chuẩn hóa `maxPrice` bằng `CultureInfo.InvariantCulture`).
  - **Cập nhật Logic:** Cả `LichRanhGiaoViens` và `GiaoVien_MonHocs` đều lọc thêm điều kiện **`MonHoc != null && MonHoc.TrangThai == true`** để ẩn ngay môn/ca rảnh của môn bị Admin tạm ngưng; trên `Tutors/Index.cshtml`, nếu gia sư có hơn 4 ca rảnh, các ca còn lại hiển thị trong block **`<details>`** (`"Xem thêm ... khung giờ rảnh khác"`). (Trang chủ `PublicCatalogController.Home` cũng đồng bộ tổng hợp `DanhGiaTB` thực từ `db.DanhGias`, mặc định `0.0` khi 0 đánh giá).

#### B2. Theo dõi / Bỏ theo dõi Giáo viên
- **Hàm chính:** `ProfilesController.Follow` / `Unfollow` (TV1), gọi từ `Student/TutorsController.ToggleFollow` (`TutorsController.cs:105-125`).
  - **Cập nhật:** Form nút Theo dõi gửi kèm hidden filter (`subjectId`, `search`, `maxPrice`) và controller `RedirectToAction(nameof(Index), new { maMonHoc = maMonHoc ?? subjectId, search, maxPrice })` để **giữ nguyên bộ lọc tìm kiếm** sau khi theo dõi/bỏ theo dõi.

#### B3. Mở trang xác nhận đặt ca (`Book`)
- **Hàm chính:** `TutoringService.GetSlotForBookingAsync(int maLichRanh, CancellationToken ct)` (`TutoringService.cs:656-686`), gọi qua `Student/TutorsController.Book(int id)`.
  - **Logic bổ sung:** Chặn ngay `400` nếu `ThoiGianBatDau <= UtcNow`, môn học đã tạm ngưng (`!MonHoc.TrangThai`), hoặc giáo viên hết điều kiện dạy (`!CanTeachAsync`).

#### B4. Xác nhận đặt lịch & Giữ học phí Escrow (`RowVersion`)
```mermaid
flowchart TD
    UI["Book.cshtml: Submit ConfirmBook<br/>(data-donet-submit-once)"] --> BFF["Student/TutorsController.ConfirmBook"]
    BFF --> API["POST api/tutoring/bookings<br/>TutoringBookingsController.BookSlot"]
    API --> SVC["TutoringService.BookSlotAsync"]
    SVC --> LOCK["Khóa StudentLock(maHS) -> _slotLocks(maLichRanh)"]
    LOCK --> CHK["Check Self-booking (400), Trong (409), Past (400),<br/>MonHoc.TrangThai (400), StudentOverlap (409), CanTeach (400), RowVersion (400/409)"]
    CHK --> TX["BeginTransaction (SQL Server)"]
    TX --> DB1["1. Slot.TrangThai = DaDat<br/>2. Tạo DatLich (MaChinhSachHuy, GiaTien, DaDat)"]
    DB1 --> TV5["3. TV5: WalletService.TamGiuTienDatLichAsync<br/>(Lock ViTien: KhaDung -= P, DongBang += P, KhoanTamGiu, GiaoDichVi)"]
    TV5 -->|Fail| RB["Rollback TX / RollbackInMemoryBookingAsync -> 400"]
    TV5 -->|OK| DB2["4. Tạo PhienHoc1V1 (MaPhong='DONET-{id}-{hex}', ChuaDienRa)<br/>Cập nhật LinkPhongHoc='/Classroom/Room/{id}' -> Commit"]
    DB2 --> NTF["5. TV1: SafeNotifyAsync -> HS & GV"]
```
- **Hàm chính:** `TutoringService.BookSlotAsync(...)` (`TutoringService.cs:688-873`) + `WalletService.TamGiuTienDatLichAsync`.
  - **Cập nhật:** Bảo vệ bằng cặp khóa theo thứ tự cố định **`TutoringConcurrencyLocks.GetStudentLock(maHS) -> GetSlotLock(maLichRanh)`** (chống 1 HS bấm đặt 2 ca trùng giờ song song) và kiểm tra `slot.MonHoc != null && slot.MonHoc.TrangThai`.

#### B5. Xem tab "Lịch học 1-1 của tôi"
- **Hàm chính:** `TutoringService.GetMyBookingsAsync` (`TutoringService.cs:1072-1094`) -> `Tutors/Index.cshtml` (Tab 2).
  - **Cập nhật UI:** Khi `CoViPhamHoacVangMat == true` hiển thị nhãn `NhanTrangThaiDong` (`Đã đóng (...)`) + link **`"Xem chi tiết đóng ca"`** (mở card chỉ đọc tại `/Classroom/Room/{id}`); khi `HoanThanh` bình thường hiện *"Xem tóm tắt buổi học"* và chỉ hiện nút đánh giá sao khi `CoTheDanhGia == true`; khi chưa tới `-15p` hiện *"Mở phòng trước giờ học 15 phút"*; nút *"Yêu cầu hủy"* chỉ hiện khi `b.TrangThai == "DaDat"`.

---

### NHÓM C — PHÒNG HỌC LIVE 1-1 (CHI TIẾT TỪNG SỰ KIỆN)

#### C1. Bấm nút "Vào phòng học" / "Vào phòng dạy" (`GET /Classroom/Room/{id}`)
```mermaid
flowchart TD
    Click["Click 'Vào phòng học / Vào phòng dạy'<br/>GET /Classroom/Room/{id}"] --> CC["ClassroomController.Room(id)"]
    CC --> GETS["GET api/tutoring/sessions/{id}<br/>TutoringService.GetSessionByIdAsync"]
    GETS -->|400/403/404| Redir["TempData['Error'] -> RedirectByRole"]
    GETS -->|OK| Role{"Kiểm tra Role"}
    Role -->|Admin thuần| VAdmin["Render AdminRoom.cshtml (KHÔNG gọi /join)"]
    Role -->|HS / GV| CheckState{"DaHoanThanhNghiemThu hoặc<br/>SelfDaRoiPhong?"}
    CheckState -->|Có| VRoom["Render StudentRoom / TeacherRoom (chế độ Tạm rời / Hoàn thành)"]
    CheckState -->|Chưa| CheckTime{"UtcNow >= ThoiGianBatDau - 15p?"}
    CheckTime -->|Chưa tới -15p| VEarly["Render màn hình 'Chưa đến giờ mở phòng'<br/>JS hẹn tự reload tại openJoinUtc + 2s"]
    CheckTime -->|Đã mở| JOIN["POST api/tutoring/sessions/{id}/join<br/>TutoringService.JoinSessionAsync"]
    JOIN -->|"400/403/409 (ví dụ chờ duyệt hủy / quá hạn)"| VErr["ViewData['JoinFailed']=true -> Render lỗi trên Room"]
    JOIN -->|200 OK| VLive["isActiveInRoom=true -> Render Jitsi iframe + LeaveGuard + RealtimeSync"]
```
- **Hàm chính:** `ClassroomController.Room(int id)` (`ClassroomController.cs:16-112`) & `TutoringService.GetSessionByIdAsync(...)` (`TutoringService.cs:1250-1284`).
  - **Logic & Quy tắc mở cửa:**
    1. Gọi `GET api/tutoring/sessions/{id}`: kiểm tra người dùng có thuộc phiên học hoặc là `Admin` (`403`). Cho phép HS/GV xem chỉ đọc các ca đóng do `TrangThai == VangMat && !isAdminManualCancel` (`isViewableClosedAbsence`) để mở link **"Xem chi tiết đóng ca"**; các ca `DaHuy` do hủy thủ công trước giờ vẫn trả `400` cho HS/GV và chuyển hướng về danh sách lịch.
    2. **Admin thuần (`isAdmin && !isTeacher && !isStudent`):** Trả ngay `AdminRoom.cshtml`, tuyệt đối không gọi `/join`.
    3. **HS/GV:** Nếu `DaHoanThanhNghiemThu == true`, `TrangThai == "VangMat"`, `TrangThaiDatLich == "DaHuy"`, `CoViPhamHoacVangMat == true`, hoặc chính user đang ở trạng thái `HocSinhDaRoiPhong`/`GiaoVienDaRoiPhong == true`, KHÔNG gọi `/join`, render thẳng `StudentRoom` / `TeacherRoom` ở chế độ Tạm rời, Hoàn thành, hoặc Card đóng ca chỉ đọc (`isClosedByViolation`).
    4. **Điều kiện mở cửa 15 phút trước giờ học:** Nếu `DateTime.UtcNow < ThoiGianBatDau.AddMinutes(-15)`, Web không gọi `/join`, render màn hình `"Chưa đến giờ mở lớp/phòng"`, đồng thời JS (`initClassroomRealtimeSync`, `tv4-tutoring.js`) đặt timer tự `window.location.replace('/Classroom/Room/' + sessionId)` khi chạm mốc `openJoinUtc + 2s` (tối đa 2 lần thử dùng `sessionStorage['donet:open-reload:{id}']`).
    5. Khi đã vào cửa sổ `>= ThoiGianBatDau - 15m`, Web gọi `POST api/tutoring/sessions/{id}/join`. Nếu API trả `409` (ví dụ đang có `YeuCauHuyBuoi == ChoDuyet`, vừa bị chốt vắng mặt 15p, quá hạn rời phòng 10p, hoặc `BothLeft`) -> Web gọi lại `GET` để đồng bộ dữ liệu mới nhất, gắn `ViewData["JoinFailed"] = true` và render thẻ lỗi/đóng ca (KHÔNG bật Jitsi, KHÔNG gắn `data-classroom-active`).

#### C2. Vào phòng lần đầu -> Nhúng phòng họp + Điểm danh + Nút "Mở phòng học toàn màn hình"
- **Hàm chính:** `TutoringService.JoinSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct)` (`TutoringService.cs:1156-1354`).
  - **Logic xử lý:**
    1. Tra cứu `MaDatLich` và khóa đồng nhất **`TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`**.
    2. Kiểm tra tồn tại (`404`), chưa `DaHuy` (`400`), thuộc buổi học (`403`), chặn Admin thuần (`403`).
    3. **Chống HS gửi hủy sát giờ khóa GV ngoài phòng (`CRITICAL-3`):** Nếu có yêu cầu hủy `ChoDuyet`: chặn `409` đối với Học sinh, **nhưng cho phép Giáo viên vẫn vào phòng dạy** nếu yêu cầu hủy đó là do Học sinh gửi (`allowTeacherJoinDespiteStudentCancel`).
    4. Kiểm tra cửa sổ `[start - 15m, end + 2h]`, chạy `TryPromoteExpiredUnloadAsync` & `EvaluateInitial15MinNoShowForSessionAsync`, cập nhật `GioVaoHocSinh`/`GioVaoGiaoVien`, **`StudentAliveUtc`/`TeacherAliveUtc = now`**, đồng bộ `DangDienRa`/`DangHoc` và `SafeNotifyAsync`.
  - **UI Render (`StudentRoom.cshtml` & `TeacherRoom.cshtml`):**
    - Giao diện đổi nhãn thành `"Phòng học trực tuyến 1-1 DONET"` / `"Phòng dạy trực tuyến 1-1 DONET"` và nút `"Mở phòng học toàn màn hình"` (`target="_blank"`, miễn LeaveGuard).
    - Nếu vào phòng bị lỗi hoặc ca `DaHuy`/`VangMat`, hiển thị nhánh card chuyên biệt và `TeacherRoom` ẩn hoàn toàn card Kết thúc & modal hủy.

#### C3. Ẩn nút "Quay lại" khi đang trong phòng & Bắt mọi hành vi rời trang (`click` / `submit` / `pagehide`)
- **JS LeaveGuard (`initActiveClassroomLeaveGuard()`, `tv4-tutoring.js`):**
  - Miễn LeaveGuard cho các thẻ `target="_blank"`, các form gắn `data-bypass-leave-guard="true"`, và bỏ qua submit nếu `e.defaultPrevented` (`tv4-tutoring.js`).
  - Với mọi click `<a>` hoặc submit `<form>` rời trang khác: gửi `POST /Classroom/LeaveBeacon/{id}?mode=explicit`; với `pagehide`: gửi `navigator.sendBeacon("/Classroom/LeaveBeacon/{id}?mode=unload")`.

#### C4. Sự kiện Chrome Reload (`F5` / `Ctrl+R`) — Cơ chế 6s Grace Window + `KeepAlive` 2.5s dự phòng + `AliveUtc`
```mermaid
sequenceDiagram
    autonumber
    actor User as HS / GV đang trong phòng
    participant JS as Chrome / tv4-tutoring.js
    participant Web as ClassroomController
    participant BE as TutoringService

    User->>JS: Nhấn F5 / Ctrl+R / Reload Chrome
    JS->>Web: [pagehide] sendBeacon(/Classroom/LeaveBeacon/{id}?mode=unload)
    JS->>Web: [Điều hướng] GET /Classroom/Room/{id}
    Web->>BE: POST /join -> 200 OK (ghi _ALIVE=now)
    Note over JS,BE: Ngay khi DOMContentLoaded + sau 2.5s dự phòng + mỗi 45s + pageshow:
    JS->>Web: POST /Classroom/KeepAlive/{id} (keepalive: true)
    Web->>BE: KeepAliveSessionAsync -> Ghi [SYS:HS_ALIVE]/[SYS:GV_ALIVE] & xóa _UNLOAD
    Note over BE: Nếu beacon unload cũ đến muộn (trong <= 2.5s từ _ALIVE) -> LeaveSessionAsync BỎ QUA!
```
- **Các hàm phối hợp:**
  - `tv4-tutoring.js`: gọi `sendKeepAlive()` lúc tải trang, gọi **thêm 1 nhịp dự phòng sau `2500ms` (2.5 giây)** và lặp mỗi `45 giây`.
  - `TutoringService.KeepAliveSessionAsync` (`L1580-1632`): cập nhật `StudentAliveUtc`/`TeacherAliveUtc = now` và xóa `_UNLOAD`.
  - `TutoringService.LeaveSessionAsync(..., isExplicitExit: false)` (`L1419-1420`, `L1483-1484`): nếu `(now - AliveUtc).TotalSeconds <= 2.5` thì bỏ qua tín hiệu unload cũ đến trễ; nếu `>= endUtc` hoặc GV `>= requiredAt` (96%) cũng bỏ qua không ghi `_UNLOAD`.

#### C5. Nút "Rời khỏi phòng" / Rời phòng chờ `< startUtc` (**Quyết định #2**) & Đồng bộ Real-time
- **Hàm chính:** `ClassroomController.Leave` -> `TutoringService.LeaveSessionAsync(..., isExplicitExit: true)` (`TutoringService.cs:1536-1774`).
  - **1. Nếu đang ở phòng chờ TRƯỚC giờ bắt đầu (`now < startUtc` — Quyết định #2):**
    - Tuyệt đối KHÔNG tính `'đã điểm danh'` hay phạt: thu hồi `GioVaoHocSinh = null` / `GioVaoGiaoVien = null`, xóa toàn bộ tag `ROI`/`UNLOAD`/`ALIVE`/`ABSENT`.
    - Nếu cả hai đều `GioVao == null` và đang ở `DangDienRa`: hoàn trả `PhienHoc1V1 = ChuaDienRa`, `ThoiGianVaoThucTe = null`, `DatLich = DaDat`, `LichRanh = DaDat`.
    - Gửi thông báo cho đối phương về việc đã rời phòng chờ trước giờ bắt đầu; `ClassroomController.Leave` redirect ra danh sách lớp/lịch (`RedirectByRole()`) kèm thông báo nhắc vào lại trước giờ học để điểm danh.
  - **2. Nếu `now >= endUtc` (`UX-LOGIC-1`):** Trả `200 OK` không gắn `_ROI` và không phạt.
  - **3. Nếu đã đạt ngưỡng miễn phạt đối xứng `>= requiredAt` (`96%` thời lượng — cả GV và HS):** Xóa `UnloadUtc` và trả `200 OK` miễn phạt hoàn toàn giới hạn 10 phút.
  - **4. Nếu rời trong giờ học (`[startUtc, requiredAt)` cho cả HS lẫn GV):** Gắn `[SYS:HS_ROI=now]` (10 phút) / `[SYS:GV_ROI=now]` (10 phút) và gửi `SafeNotifyAsync`.
- **Đồng bộ Real-time (`tv4-tutoring.js`) & Nhãn đóng phòng (`ResolveClosureInfo`):** Ngoài `daHoanThanhNghiemThu` và `selfLeftNow`, trang HS/GV tự reload ngay khi đổi **`daCoYeuCauHuy`** (`hasCancel`), **`trangThaiYeuCauHuy`** (`cancelStatus`), hoặc nhận diện trạng thái kết thúc thông qua 6 nhãn `NhanTrangThaiDong` (`Đã đóng (vắng mặt đầu giờ)` / `Đã đóng (HS rời phòng)` / `Đã đóng (GV rời phòng)` / `Đã đóng (cả hai rời phòng)` / `Đã đóng (hết thời hạn)` / `Đã hủy`).

#### C6. Nút "Vào lại phòng học" / "Vào lại phòng dạy" (`Reconnect`)
- **Hàm chính:** `ClassroomController.Rejoin(int id)` -> `POST api/tutoring/sessions/{id}/join` -> `TutoringService.JoinSessionAsync(...)` (`TutoringService.cs:1286-1534`).
  - **Logic xử lý (dùng chung `EvaluateLeaveSettlementCandidate`):**
    1. **Kiểm tra trạng thái vi phạm 2 bên trước:** Nếu cả 2 cùng đang có mốc rời phòng hợp lệ trước ngưỡng `96%` và đã quá **10 phút kể từ người rời trước** $\rightarrow$ gọi `AutoCloseBothLeftViolationInternalAsync` (hoàn **100%** học phí cho HS, `DatLich = DaHuy`, `PhienHoc1V1 = VangMat`) & trả `409 Conflict`.
    2. **Nếu là GV quay lại:** Chỉ phạt khi rời **trước ngưỡng `96%`** (`leftBeforeRequired`), **học sinh không rời trước** (`!studentLeftEarlier`), và `(now - TeacherLeaveUtc) >= 10 phút` -> gọi `AutoRefundTeacherLeaveViolationInternalAsync` (hoàn **100%** nếu rời `< 50%` thời lượng, hoặc **85%** cho HS + **15%** còn lại chia GV/Sàn nếu rời `>= 50%` thời lượng) & trả `409 Conflict`. Ngược lại -> xóa tag rời/unload/vắng, cập nhật `TeacherAliveUtc = now`, đặt `hadSignificantLeave = true`.
    3. **Nếu là HS quay lại:** Tính **`effectiveLeaveStart = hsLeftUtc < startUtc ? startUtc : hsLeftUtc`**; chỉ phạt khi HS rời trước `96%`, GV đang ở lại (`!TeacherLeaveUtc && !TeacherAbsent`), **`now >= startUtc + 10 phút`** và `(now - effectiveLeaveStart) >= 10 phút` -> gọi `CompleteSessionInternalAsync(..., markStudentDropped: true)` (gắn `HS_DROPPED=1` để chặn đánh giá sao, chia tiền GV & Sàn!) & trả `409 Conflict`. Ngược lại -> xóa cờ rời/vắng, cập nhật `StudentAliveUtc = now`, đặt `hadSignificantLeave = true`.
    4. Gửi `SafeNotifyAsync` báo đối phương khi `hadSignificantLeave == true`.

#### C7. Đóng trình duyệt (1 phút) HOẶC bấm Đăng xuất (0 giây) + Phòng chờ `< startUtc`
1. **Nhánh Đóng trình duyệt (`Pass 0` — `TryPromoteExpiredUnloadAsync`, `TutoringService.cs:2483-2646`):**
   - Worker quét mỗi **15 giây** với hằng số **`UnloadConfirmationMinutes = 1` (1 phút)**:
     - **Nếu đóng tab từ trước giờ bắt đầu (`UnloadUtc < startUtc` — Quyết định #2):** Sau khi qua `startUtc + 6 giây` HOẶC đóng tab quá **1 phút** trong lúc chờ -> tự động thu hồi điểm danh (`GioVao = null`), xóa tag `UNLOAD/ALIVE/ROI/ABSENT`, hoàn trả `ChuaDienRa`/`DaDat` nếu cả 2 null và thông báo đối phương (KHÔNG gắn `_ABSENT`/`_ROI`).
     - **Nếu `UnloadUtc >= endUtc` hoặc đã đạt `UnloadUtc >= requiredAt (96%)` (áp dụng đối xứng cho cả GV và HS):** CHỈ xóa `UNLOAD`, tuyệt đối không phạt.
     - **Nếu đóng tab trong giờ học (`[startUtc, requiredAt)`) và quá 1 phút không thấy `KeepAlive`:** Promote thành `ABSENT=1` + `LeaveUtc = UnloadUtc`, chính thức kích hoạt bộ đếm **10 phút tạm rời phòng** và gửi `SafeNotifyAsync` kèm số phút đếm ngược thực tế còn lại (`hsRemainMinutes` / `gvRemainMinutes` — `1..10 phút`).
2. **Nhánh Bấm Đăng xuất (`HandleUserLoggedOutAsync`, `TutoringService.cs:1830-2025`):**
   - Khóa `TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`.
   - Nếu `checkNow < startUtc` (**Quyết định #2**): thu hồi điểm danh phòng chờ (`GioVao = null`, xóa flag, hoàn trả `ChuaDienRa`/`DaDat` nếu cả 2 null) và báo đối phương (không phạt vắng).
   - Nếu đã đạt `checkNow >= requiredAt (96%)` (áp dụng đối xứng cho cả GV và HS): chỉ xóa `UnloadUtc`, miễn phạt.
   - Các trường hợp đang trong ca còn lại (`< 96%`): kích hoạt **ngay lập tức (0 giây)** `ABSENT=1`, `LeaveUtc = LeaveUtc ?? checkNow` (bắt đầu tính ngay bộ đếm 10 phút) và báo đối phương.

#### C8. Vắng mặt đầu giờ sau 15 phút từ `ThoiGianBatDau` (3 Trường hợp)
```mermaid
flowchart TD
    T["Mốc now >= ThoiGianBatDau + 15 phút<br/>(Pass 1 Worker mỗi 15s hoặc JoinSessionAsync)"] --> RWAIT["Quét _UNLOAD < startUtc còn sót -> reset GioVao = null"]
    RWAIT --> CHK{"Cả 2 đã từng vào<br/>và chưa bị ABSENT?"}
    CHK -->|Có cả 2| OK["Ghi [SYS:STARTED_OK=1]<br/>Ca học tiếp tục bình thường"]
    CHK -->|Chưa đủ| SW{"Kiểm tra studentPresent & teacherPresent"}
    SW -->|"TH1: HS có, GV vắng"| TH1["AutoRefundNoShowSessionInternalAsync(bothAbsent: false)<br/>YeuCauHuyBuoi(DaDuyet, 100%) -> HoanTienHuyLichAsync<br/>DatLich=DaHuy, LichRanh=DaHuy, PhienHoc=VangMat"]
    SW -->|"TH2: GV có, HS vắng"| TH2["CompleteSessionInternalAsync<br/>QuyetToanBuoiHocAsync (Chia tiền GV/Sàn)<br/>DatLich=HoanThanh, LichRanh=HoanThanh, PhienHoc=DaHoanThanh"]
    SW -->|"TH3: Cả 2 cùng vắng"| TH3["AutoRefundNoShowSessionInternalAsync(bothAbsent: true)<br/>Hoàn 100% HS với lý do 'Cả GV và HS không vào đúng giờ'<br/>DatLich=DaHuy, LichRanh=DaHuy, PhienHoc=VangMat"]
```
- **Hàm chính:** `EvaluateInitial15MinNoShowForSessionAsync` (`TutoringService.cs:2648-2720`) & `AutoRefundNoShowSessionInternalAsync` (`TutoringService.cs:2723-2906`).
  - Quét mọi `StudentUnloadUtc < startUtc` / `TeacherUnloadUtc < startUtc` để reset `GioVao = null` trước khi xét TH1/TH2/TH3 (vào phòng chờ `< startUtc` nhưng rời/tắt tab trước `startUtc` quá 1p hoặc qua `startUtc + 6s` sẽ bị thu hồi điểm danh). Nếu một bên rời sau `startUtc` (nhưng vẫn trước `startUtc + 15p`) và vẫn còn nằm trong hạn 10 phút thì vẫn được coi là `"đang chờ"` cho tới khi kết thúc mốc `10 phút`. Mọi mô tả `HoanTienHuyLichAsync` đều gắn đủ `[DatLich:#...] [YeuCauHuy:#...]`.

#### C9. Rời phòng quá hạn 10 phút (Rời đơn phương vs Cả hai cùng rời)
- **Hàm đánh giá chung:** `EvaluateLeaveSettlementCandidate` & `AutoCloseBothLeftViolationInternalAsync` (`TutoringService.cs:3292-3569`), gọi từ Worker (`Pass 1A/1B` & `Pass 2` ở `AutoCompleteOverdueSessionsAsync`) và `JoinSessionAsync`.
1. **Quy tắc Miễn phạt đối xứng mốc 96% (`GetRequiredCompletionUtc`):** Bất kỳ bên nào (GV hoặc HS) đã có mặt tới mốc **`>= 96%` thời lượng** rồi mới rời đi sẽ **không bị phạt** và không bị tính là vi phạm rời phòng.
2. **Trường hợp Cả hai cùng rời (`BothLeft` — Phương án 1 biến tấu):** Nếu một người rời trước (khi `< 96%`), sau đó người còn lại cũng rời đi trong lúc bộ đếm 10 phút của người thứ nhất chưa kết thúc, và tới khi **hết 10 phút tính từ người rời trước** mà cả hai vẫn không quay lại $\rightarrow$ hệ thống đóng ca ngay (`AutoCloseBothLeftViolationInternalAsync`): hoàn **100%** học phí về ví HS, đặt `PhienHoc = VangMat`, `DatLich = DaHuy`, `LichRanh = DaHuy`, nhãn UI **`"Đã đóng (cả hai rời phòng)"`**. *(Quy tắc phạt/thưởng đơn phương dưới đây chỉ kích hoạt khi đối phương ở lại chờ đủ 10 phút).*
3. **HS rời đơn phương `>= 10 phút` (GV ở lại chờ):** Tính từ `Max(hsLeftUtc, startUtc)` khi `now >= startUtc + 10 phút` và HS rời trước `96%` -> gọi `CompleteSessionInternalAsync(..., markStudentDropped: true)` chốt ca thành công cho GV (chia tiền theo `ChinhSachHoaHong`), gắn **`[SYS:HS_DROPPED=1]`** (chặn HS đánh giá sao), nhãn UI **`"Đã đóng (HS rời phòng)"`**.
4. **GV rời đơn phương `>= 10 phút` (HS ở lại chờ, `AutoRefundTeacherLeaveViolationInternalAsync`, `TutoringService.cs:2908-3100`):**
   - Áp dụng khi GV rời trước `96%`, trước `endUtc`, và HS không rời trước (`hsLeftUtc == null || hsLeftUtc >= 96%`).
   - **Rời trước 50% thời lượng (`(gvLeftUtc - startUtc) < duration * 0.5`):** Hoàn **100%** học phí về ví HS (`HoanTienHuyLichAsync`), đặt `DatLich = DaHuy`, `LichRanh = DaHuy`, `PhienHoc = VangMat`, nhãn UI **`"Đã đóng (GV rời phòng)"`**.
   - **Rời từ đủ 50% thời lượng trở đi (`>= 50%` và `< 96%`):** Hoàn **85%** học phí cho HS, **15%** còn lại (trước phí nền tảng) được quyết toán chia cho GV & Sàn theo `ChinhSachHoaHong`, đặt `DatLich = DaHuy`, `LichRanh = DaHuy`, `PhienHoc = VangMat`, nhãn UI **`"Đã đóng (GV rời phòng)"`**.

#### C10. Nút "Kết thúc buổi dạy — Đóng ca & Nhận tiền" (GV) vs Worker nền 15 giây (+2h Safety Net)
- **Hàm chính:** `CompleteSessionAsync` (`L2027-2090`), `CompleteSessionInternalAsync` (`L2091-2207`), `AutoCompleteOverdueSessionsAsync` (`L2209-2476`).
  - Toàn bộ thao tác dùng chung helper `GetRequiredCompletionUtc` (96%) và khóa `TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`; `CompleteSessionInternalAsync` bảo toàn `StudentAbsent` và lưu thêm `StudentDropped` (`[SYS:HS_DROPPED=1]`).
  - **Pass 2 (`now >= endUtc + 2 giờ` Safety Net):** Trước khi tự động chốt hoàn thành ca quá hạn +2h, Worker kiểm tra lại `EvaluateLeaveSettlementCandidate` để bảo đảm mọi ca từng có `GV_ROI`/`HS_ROI`/`BothLeft` quá hạn nhưng chưa kịp chốt (nếu có) vẫn được quyết toán đúng theo vi phạm rời phòng thay vì bị hoàn thành nhầm.

#### C11. Admin dự thính / giám sát phòng (`AdminRoom.cshtml`)
- **Đường dẫn vào:** Từ `/Admin/Tutoring/Slots` (tab Đặt lịch -> *Giám sát phòng*), `/Admin/Tutoring/Sessions` (*Giám sát phòng*), hoặc `/Admin/Moderation` (*Xem phòng học*).
- **Cập nhật (`AdminRoom.cshtml` & `tv4-tutoring.js`):**
  - Container gắn thêm `data-is-terminal`, `data-has-cancel`, `data-cancel-status`. Nếu đã ở trạng thái terminal (`DaHoanThanhNghiemThu || TrangThai == 'VangMat' || TrangThaiDatLich == 'DaHuy'`) hoặc API trả `403`/`400`/`404`/`409`, JS gọi **`stopAllTimers()`** dừng polling ngay.
  - Hiển thị phân tách 6 nhãn `NhanTrangThaiDong` để Admin biết chính xác ca học đóng bình thường hay đóng do vi phạm/vắng mặt.
  - Khi còn đang diễn ra, `syncStatus()` cập nhật realtime thêm `#adminActualStart`, `#adminActualEnd`, `#adminSessionNotes`, `#adminTeacherLeaveTime`, `#adminStudentLeaveTime` (bên cạnh các badge trạng thái).

#### C12. Bảng Tổng Hợp Toàn Bộ Điều Luật Phòng Học 1-1 (GV vs HS & Hậu Quả Tài Chính)

| Tình huống / Mốc thời gian | Điều kiện kích hoạt | Trạng thái DB (`Phien` / `DatLich` / `Slot`) | Hậu quả tài chính & Đánh giá sao | Nhãn hiển thị UI (`NhanTrangThaiDong`) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Rời phòng chờ trước giờ học (`< startUtc`)** | Bấm Rời phòng / Đăng xuất (0s) / Đóng tab (> 1p hoặc qua `startUtc + 6s`) trước `ThoiGianBatDau` | Thu hồi `GioVao = null`, xóa hết tag hệ thống; hoàn nguyên `ChuaDienRa` / `DaDat` nếu cả 2 trống | Không phạt, không trừ tiền; muốn giữ điểm danh phải vào lại trước hoặc đúng giờ học | Đã rời phòng chờ (nhắc vào lại trước giờ học) |
| **2. Đóng trình duyệt (Tab Close) trong giờ** | `pagehide` gửi `LeaveBeacon(unload)`, không có `KeepAlive` sau **1 phút** (`UnloadConfirmationMinutes = 1`) | Promote thành `ABSENT=1` + `LeaveUtc = UnloadUtc` | Kích hoạt ngay bộ đếm **10 phút tạm rời phòng** | Đối phương thấy `"Tạm rời phòng"` + đồng hồ 10 phút |
| **3. Bấm Đăng xuất trong giờ** | `AuthController.Logout` gọi `HandleUserLoggedOutAsync` (`< 96%`) | Gắn ngay `ABSENT=1` + `LeaveUtc = now` (**0 giây**) | Kích hoạt ngay bộ đếm **10 phút tạm rời phòng** | Đối phương thấy `"Tạm rời phòng"` + đồng hồ 10 phút |
| **4. Vào trễ 15p đầu giờ — TH1 (GV vắng)** | `now >= startUtc + 15p`: HS đã vào & còn giữ điểm danh; GV chưa vào (hoặc mất điểm danh `< startUtc`) | `VangMat` / `DaHuy` / `DaHuy` | **Hoàn 100%** học phí về ví HS (tạo `YeuCauHuyBuoi` tự động) | `Đã đóng (vắng mặt đầu giờ)` |
| **5. Vào trễ 15p đầu giờ — TH2 (HS vắng)** | `now >= startUtc + 15p`: GV đã vào & còn giữ điểm danh; HS chưa vào (hoặc mất điểm danh `< startUtc`) | `DaHoanThanh` / `HoanThanh` / `HoanThanh` | Chia **100%** tiền cho GV & Sàn theo `ChinhSachHoaHong` (ví dụ 80%/20%); HS bị `HS_ABSENT=1` (**cấm đánh giá sao**) | `Đã đóng (HS vắng mặt)` |
| **6. Vào trễ 15p đầu giờ — TH3 (Cả 2 vắng)** | `now >= startUtc + 15p`: Cả GV & HS đều không có điểm danh hợp lệ | `VangMat` / `DaHuy` / `DaHuy` | **Hoàn 100%** học phí về ví HS (*"Cả GV và HS không vào đúng giờ"*) | `Đã đóng (vắng mặt đầu giờ)` |
| **7. Tạm rời trong ca — GV rời `>= 10p` (`< 50%`)** | HS vẫn ở lại chờ; GV rời trước `50%` thời lượng và quá 10 phút không vào lại | `VangMat` / `DaHuy` / `DaHuy` | **Hoàn 100%** học phí cho HS (vi phạm nặng) | `Đã đóng (GV rời phòng)` |
| **8. Tạm rời trong ca — GV rời `>= 10p` (`>= 50%` & `< 96%`)** | HS vẫn ở lại chờ; GV rời từ `50%` đến dưới `96%` thời lượng và quá 10 phút | `VangMat` / `DaHuy` / `DaHuy` | **Hoàn 85%** cho HS; **15%** còn lại (trước phí sàn) chia cho GV & Sàn theo `ChinhSachHoaHong` | `Đã đóng (GV rời phòng)` |
| **9. Tạm rời trong ca — HS rời `>= 10p` (`< 96%`)** | GV vẫn ở lại chờ; `now >= startUtc + 10p` & `(now - Max(hsLeft, start)) >= 10p` | `DaHoanThanh` / `HoanThanh` / `HoanThanh` + `[SYS:HS_DROPPED=1]` | Chia **100%** cho GV & Sàn theo `ChinhSachHoaHong`; HS **cấm đánh giá sao** | `Đã đóng (HS rời phòng)` |
| **10. Cả hai cùng rời phòng (`BothLeft`)** | 1 người rời trước (`< 96%`), người kia rời theo khi bộ đếm 10p chưa hết, và hết 10p từ người rời trước cả 2 đều vắng | `VangMat` / `DaHuy` / `DaHuy` | **Hoàn 100%** học phí về ví HS (hủy ca) | `Đã đóng (cả hai rời phòng)` |
| **11. Rời khi đã đạt `>= 96%` thời lượng** | GV hoặc HS bấm Rời / Đóng tab / Đăng xuất ở mốc `now >= startUtc + 96% * duration` | Không gắn phạt rời phòng; chờ GV bấm Kết thúc hoặc Worker `+2h` | **Miễn phạt đối xứng**; giữ nguyên quyền nghiệm thu & đánh giá (nếu đủ 2 bên) | `Hoàn thành` (khi đóng ca bình thường) |
| **12. Giới hạn mở ca & Trùng lịch** | Tạo/sửa `LichRanhGiaoVien` (`CreateSlotAsync`/`UpdateSlotAsync`) | Độ dài ca **`45..105 phút`**; auto-sync `+90 phút` | Ca `HoanThanh` / `DaHuy` **không** chặn mở ca mới nếu khung giờ hợp lệ trong tương lai | Lịch sạch, không khóa oan sau khi đóng ca |

---

### NHÓM D — HỦY LỊCH & HOÀN TIỀN (CHÍNH SÁCH ĐỘNG)

#### D1. Nút "Yêu cầu hủy" (HS & GV) — Tính đúng hạn động theo `SoGioTruocBuoiHoc` & `TiLeHoanTien`
```mermaid
flowchart LR
    UI["Tutors/Index.cshtml (#cancelBookingModal)<br/>hoặc Teacher/Classrooms (#cancelTeacherModal)"] --> JS["initCancelModal() / initTeacherCancelModal()<br/>Tính hoursLeft từ data-start-utc vs Date.now()"]
    JS --> BFF["Student/TutorsController.RequestCancel<br/>hoặc Teacher/ClassroomsController.RequestCancel"]
    BFF --> API["POST api/tutoring/cancellations<br/>TutoringCancellationsController.RequestCancellation"]
    API --> SVC["CancellationService.RequestCancellationAsync"]
    SVC --> DB[("DatLich + ChinhSachHuy -> YeuCauHuyBuoi(ChoDuyet)")]
    SVC --> NTF["SafeNotifyAsync -> Đối tác & Tất cả Admin"]
```
- **Tầng UI & JS (`Student/Tutors/Index.cshtml`, `tv4-tutoring.js`):**
  - Nút `"Yêu cầu hủy"` trên `Tutors/Index` chỉ hiển thị khi **`b.TrangThai == "DaDat"`** (không còn hiển thị ở `ChoXacNhan`/`DangDienRa`) và `(!DaCoYeuCauHuy || TrangThaiYeuCauHuy == "TuChoi")` và `hoursLeft > 0`.
  - `initCancelModal()` đọc `data-start-utc`, `data-policy-hours`, `data-policy-rate` hiển thị thông báo chính sách hoàn tiền động.
- **Tầng Service (`CancellationService.RequestCancellationAsync`, `CancellationService.cs:169-377`):**
  - Khóa `TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`; chặn `409` nếu đã từng bị `TuChoi` mà đã vào cửa sổ `-15 phút` trước giờ học; thông báo Admin gộp từ cả legacy lẫn Identity; gắn tag `[DatLich:#...] [YeuCauHuy:#...]` qua `WalletService.FormatRefundDescription`.

#### D2. Admin duyệt (`Approve`) / từ chối (`Reject`) hủy trong `Moderation`
- **Hàm chính:** `CancellationService.ReviewCancellationAsync(...)` (`CancellationService.cs:421-683`), gọi từ `Admin/ModerationController.ReviewCancellation`.
  - **Cập nhật Logic:** Khóa `BookingLock` & `ReloadAsync` chống stale entity; khi `Approve == false` vẫn cho phép đóng các `ChoDuyet` treo trên lịch đã tự đóng, và nếu từ chối yêu cầu hủy của GV khi ca đang `DangDienRa` + GV đã điểm danh + chưa tới `endUtc` thì tự gắn `[SYS:GV_ROI=now]` qua `TutoringService.SessionNoteStateHelper.SetTeacherLeaveIfMissing(...)` để buộc GV quay lại dạy (`CRITICAL-3`); câu thông báo chia tiền hiển thị rõ *"trước phí nền tảng"* khi hoàn một phần; mọi `SafeNotifyAsync` thực thi ngoài lock.

#### D3. Bảng Ma Trận Điều Luật Hủy Buổi Học (Hủy Sớm vs Hủy Muộn theo `ChinhSachHuy`)

| Vai trò & Điều kiện | Mốc so sánh thời gian (`ChinhSachHuy`) | Giá trị lưu `YeuCauHuyBuoi` | Hậu quả tài chính khi Admin **Duyệt** | Hậu quả khi Admin **Từ chối** |
| :--- | :--- | :--- | :--- | :--- |
| **1. Học sinh hủy SỚM (Đúng hạn)** | `(ThoiGianBatDau - now).TotalHours >= policy.SoGioTruocBuoiHoc` (ví dụ mặc định `>= 48 giờ`) | `DungHan = true`<br/>`SoTienDuocHoan = Round(GiaTien * policy.TiLeHoanTien)` | Hoàn `policy.TiLeHoanTien` (ví dụ 100%, hoặc hoàn một phần nếu chính sách đặt < 100%) về ví HS. Nếu hoàn một phần (`0 < SoTien < GiaTien`), phần còn lại (**trước phí nền tảng**) chia cho GV & Sàn theo `ChinhSachHoaHong` (`DaHuy` / `VangMat`). | `TrangThai = TuChoi`, giữ nguyên `DatLich` & tiền tạm giữ `KhoanTamGiu`. Nếu sau đó gửi lại yêu cầu mới trong vòng `<= 15 phút` trước giờ học $\rightarrow$ chặn `409 Conflict` (chống spam). |
| **2. Học sinh hủy MUỘN (Trễ hạn)** | `(ThoiGianBatDau - now).TotalHours < policy.SoGioTruocBuoiHoc` | `DungHan = false`<br/>`SoTienDuocHoan = 0` (`tiLeHoan = 0.0`) | Hoàn **0đ** cho HS; gọi `QuyetToanBuoiHocAsync` giải phóng `KhoanTamGiu` để chia **100%** tiền cho **Giáo viên & Sàn** theo `ChinhSachHoaHong` + ghi `HoanTien(SoTienHoan = 0)`. | Giữ nguyên `DatLich` & tiền tạm giữ. Nếu bị từ chối khi còn `<= 15 phút` trước giờ học thì không được gửi lại (`409`). |
| **3. Giáo viên / Admin chủ động hủy** | Không phụ thuộc mốc `SoGioTruocBuoiHoc` (GV chỉ được hủy trước `ThoiGianKetThuc`) | `DungHan = true`<br/>`SoTienDuocHoan = booking.GiaTien` (**100%**) | Hoàn **100%** học phí về ví HS qua `HoanTienHuyLichAsync`, chuyển `DatLich = DaHuy`, `LichRanh = DaHuy`, `PhienHoc = VangMat`. | Nếu Admin từ chối yêu cầu hủy giữa buổi của **GV** (`DatLich == DangDienRa`, đã điểm danh, `< endUtc`) $\rightarrow$ tự gắn `[SYS:GV_ROI=now]` để đếm giờ bắt GV quay lại dạy. |
| **4. Ràng buộc chặn chung** | Cả HS và GV đã điểm danh học (`GioVaoHS != null && GioVaoGV != null`), hoặc đã `HoanThanh`/`DaHuy` | Duyệt trả **`409 Conflict`** | Tuyệt đối không cho duyệt hoàn tiền sai sau khi hai bên đã vào học; `Approve = false` vẫn cho phép dọn các `ChoDuyet` mồ côi khi ca đã tự đóng. | — |

---

### NHÓM E — ĐÁNH GIÁ BUỔI HỌC (1–5 SAO)

#### E1. Học sinh gửi đánh giá buổi học 1-1
- **Hàm chính:** `TutoringService.CreateReviewAsync(int maHoSoHocSinh, CreateReviewRequest request, CancellationToken ct)` (`TutoringService.cs:3102-3240`).
  - **Cập nhật Logic:**
    1. Validate `request.SoSao` thuộc `[1, 5]` (`400`).
    2. Ngoài check `HoanThanh`, `GioVaoGiaoVien != null`, `GioVaoHocSinh != null`: kiểm tra thêm `sessionState.StudentAbsent || sessionState.StudentDropped` (`[SYS:HS_ABSENT=1]` hoặc `[SYS:HS_DROPPED=1]`) -> trả **`400 Bad Request`** để chặn học sinh bỏ dở giữa buổi đánh giá giáo viên (`UX-LOGIC-3`).

---

### NHÓM F — CỘNG ĐỒNG & KIỂM DUYỆT (TỪNG NÚT NHỎ)

#### F1–F6. Tìm kiếm, Tạo/Sửa/Xóa bài, Vote, Bình luận, Báo cáo
- **Cập nhật UI/BFF (`CommunityController` & `Community/Index.cshtml`, `Details.cshtml`):**
  - Thanh bộ lọc `/Student/Community` thêm nút `"Đặt lại"` khi đang tìm kiếm/sắp xếp (`hasFilter`), đồng thời `_EmptyState` hiển thị thông báo + nút reset tương ứng.
  - `CommunityController.Create` kiểm tra an toàn `res.Value == null`; `Delete` đổi thông báo thành `"Đã xóa bài viết thành công."`.
  - Khi **`isAdmin == true`**, giao diện ẩn toàn bộ nút `"Báo cáo"` trên bài viết/bình luận và không render DOM modal `#reportViolationModal`.

#### F7. Admin Tab Kiểm duyệt Báo cáo vi phạm (`Ẩn nội dung / Khóa tài khoản` vs `Bỏ qua`)
```mermaid
flowchart TD
    UI["Admin/Moderation/Index.cshtml (Tab 2)<br/>Cột mới: Thời gian tạo + PendingReportCount chính xác"] --> BFF["Admin/ModerationController.ResolveReport"]
    BFF --> API["PUT api/moderation/reports/{id}/resolve<br/>ModerationController.ResolveReport"]
    API --> SVC["CommunityService.ResolveReportAsync<br/>(Lock BookingLocks SortedSet tăng dần)"]
    SVC --> ACT{"hideContent?"}
    ACT -->|"false (Bỏ qua)"| DIS["Report=TuChoi (CHỈ đóng report này) -> Notify người báo cáo"]
    ACT -->|"true (Xử lý)"| SW{"LoaiDoiTuong?"}
    SW -->|BaiDang| P["BaiDang: DaXoaAn=true, TrangThai=false<br/>Link thông báo về /Student/Community"]
    SW -->|BinhLuan| C["BinhLuan: DaXoaAn=true"]
    SW -->|NguoiDung| U["Khóa TaiKhoan + SecurityStamp<br/>GV: hủy slot Trong & hủy/hoàn 100% booking (bỏ qua ca đã dạy xong qua endUtc)<br/>HS: hủy & hoàn 100% booking DaDat tương lai + báo GV"]
    P --> SYNC["Chỉ khi hideContent=true: đóng đồng bộ ChoXuLy cùng đối tượng"]
    C --> SYNC
    U --> SYNC
```
- **Hàm chính:** `CommunityService.ResolveReportAsync` (`L501-846`) & `CancelAndRefundBookingForBanAsync` (`L848-967`), cùng `Admin/ModerationController.Index` (`L26-98`).
  - **Cập nhật quan trọng:**
    1. Thu thập và khóa trước toàn bộ `MaDatLich` của cả GV và HS theo `SortedSet<int>` tăng dần (`BookingLocks`) chống deadlock.
    2. Khóa GV **bỏ qua** các ca `DangDienRa` đã qua `ThoiGianKetThuc` mà 2 bên đã điểm danh; khóa HS tự động **hủy & hoàn 100% các booking `DaDat` sắp tới (`ThoiGianBatDau > now`)** và thông báo cho GV (`/Teacher/Schedule`).
    3. Tách dùng chung `CancelAndRefundBookingForBanAsync`, gắn đủ `[DatLich:#...][YeuCauHuy:#...]`.
    4. Khi `hideContent == false` ("Bỏ qua"): **không** tự đóng hàng loạt các báo cáo `ChoXuLy` khác; khi bài đăng bị ẩn, `targetLink` thông báo trỏ về `"/Student/Community"` thay vì link bài đã ẩn.
    5. Tab Moderation (`AdminModerationVm`) gọi đếm thực tế `PendingCancelCount` / `PendingReportCount` bất kể Admin đang lọc trạng thái nào, và bảng báo cáo hiển thị thêm cột `THỜI GIAN TẠO`.

#### F8. Admin cập nhật Chính sách hủy
- Giữ nguyên logic append-only `UpdatePolicyAsync`.

---

### NHÓM G — QUẢN TRỊ GIA SƯ 1-1 ADMIN (`/Admin/Tutoring/*`)

#### G1. Quản lý Lịch rảnh & Đặt lịch 1-1 (`/Admin/Tutoring/Slots`)
- **Cập nhật (`Admin/TutoringController.Slots` & `Tutoring/Slots.cshtml`):**
  - Tách bộ lọc `status` đúng enum theo tab (`effectiveSlotStatus` cho `slots`, `effectiveBookingStatus` cho `bookings`); JS `rebuildStatusOptions(tabKey)` tự rebuild `<select id="filterStatus">` mỗi khi chuyển tab.
  - Khi lọc `subjectId` cho một môn đã bị Admin ẩn khỏi `profiles/options`, BFF tự gọi fallback `GET api/admin/academic/subjects` để giữ tên môn trong dropdown & lọc `bookings` chính xác (trống nếu không khớp). Nút tab Booking đổi nhãn thành `"Giám sát phòng"`.

#### G2–G3. Giám sát Phiên học & Đánh giá (`/Admin/Tutoring/Sessions`, `Reviews`)
- Tinh chỉnh lưới cột filter responsive trên mọi kích thước màn hình.

---
# PHẦN II — ĐẶC TẢ USE CASE (UC) TV4 THEO FORM `dacta2` (CẬP NHẬT 100% THEO HỆ THỐNG HIỆN TẠI)

> **Quy ước đối chiếu:** Các mã `UC20`, `UC26`, `UC27`, `UC29`, `UC30`, `UC31`, `UC37`, `UC38` kế thừa trực tiếp từ tài liệu gốc `dacta2`, đồng thời tách nhỏ & bổ sung đầy đủ các Use Case mở rộng của **Phòng học Live 1-1** (`UC31.x`) và **Quản trị Admin TV4** (`UC40`–`UC42`) theo đúng mã nguồn thực tế hiện tại.

---

## A. NHÓM BOOKING 1-1, LỊCH RẢNH & THEO DÕI / ĐÁNH GIÁ GIA SƯ

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC29** | Đăng ký, Sửa & Xóa khung giờ rảnh | Giáo viên | Booking |
| **UC20A** | Tìm kiếm, Lọc & Theo dõi / Bỏ theo dõi Gia sư | Học sinh | Cơ sở |
| **UC30** | Đặt lịch 1-1 & Tạm giữ học phí Escrow (`RowVersion`) | Học sinh | Booking |
| **UC20B** | Đánh giá chất lượng buổi học 1-1 (1–5 sao) | Học sinh | Cơ sở |

### UC29: Đăng ký, Sửa & Xóa khung giờ rảnh
- **Tóm tắt:** Giáo viên mở khung giờ rảnh mới cho môn học đang mở (`MonHoc.TrangThai == true`) và đã được Admin duyệt dạy, đồng thời có thể chỉnh sửa hoặc xóa các khung giờ còn ở trạng thái `Trống` và chưa quá giờ bắt đầu.
- **Tác nhân:** Giáo viên (`Authorize(Roles = "GiaoVien")`).
- **Tiền điều kiện:** Giáo viên đã đăng nhập; hồ sơ giáo viên, môn học chọn (`MonHoc.TrangThai == true`), đăng ký môn và tài khoản đều đang ở trạng thái được duyệt / hoạt động (`ITeacherEligibilityService.CanTeachAsync == true`).
- **Dòng sự kiện chính:**
  1. Giáo viên truy cập `/Teacher/Schedule` xem danh sách khung giờ rảnh (đọc `IsPast` so với `UtcNow`) và danh sách môn được phép dạy.
  2. Giáo viên bấm **`+ Mở Ca Dạy Mới`** mở `#addSlotModal`: JS `initScheduleSlotTimeSync()` tự nạp thời gian bắt đầu mặc định (+30 phút giờ VN) và kết thúc (+90 phút). Khi giáo viên đổi `ThoiGianBatDau` (Ngày/Tháng/Năm/Giờ/Phút; riêng `preview` trong `parseInputUtc` trả `null` nếu `year < 1000`), JS tự động đồng bộ `ThoiGianKetThuc = BatDau + durationMs`.
  3. Giáo viên chọn môn học, nhập giá tiền nguyên (**`50.000đ – 100.000.000đ`**, `GiaTien = Math.Truncate(...)`) và bấm lưu (`POST /Teacher/Schedule/Create` $\rightarrow$ `POST api/tutoring/schedule`).
  4. Backend (`CreateSlotAsync`) khóa `TutoringConcurrencyLocks.GetTeacherLock(maGV)` chống double-submit, chuẩn hóa thời gian VN (UTC+7) sang UTC, kiểm tra quyền giảng dạy (`CanTeachAsync` gồm cả `MonHoc.TrangThai == true`), kiểm tra `ThoiGianBatDau > UtcNow + 10 phút`, thời lượng **`45 phút .. 105 phút` (`1 giờ 45 phút`)** (`< 45` hoặc `> 105` báo `400`), và không trùng lịch với các ca `TrangThai != DaHuy && TrangThai != HoanThanh` của giáo viên (các ca đã hoàn thành / đã hủy không chặn mở ca mới).
  5. Hệ thống tạo bản ghi `LichRanhGiaoVien` (`TrangThai = Trong`, khởi tạo `RowVersion`), trả `201 Created`.
  6. **(Sửa ca):** Chỉ hiển thị nút *Sửa* với ca `Trong` còn ở tương lai (`!slot.IsPast`; ca `Trong` đã quá giờ hiện badge `"Đã quá giờ"`). Khi bấm *Sửa* (`PUT api/tutoring/schedule/{id}` kèm `RowVersionBase64` bắt buộc), hệ thống khóa đồng thời `GetTeacherLock(maGV) -> GetSlotLock(id)`, kiểm tra đồng bộ `RowVersion` và các điều kiện như lúc tạo rồi cập nhật.
  7. **(Xóa ca):** Với ca `Trong` chưa có `DatLich`, giáo viên bấm *Xóa* (`DELETE api/tutoring/schedule/{id}`), hệ thống khóa `GetSlotLock(id)` và xóa bản ghi khỏi `LichRanhGiaoViens`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Chưa duyệt hồ sơ / môn dạy hoặc môn học đã bị Admin ẩn (`MonHoc.TrangThai == false`) $\rightarrow$ `403 Forbidden`.
  - Bắt đầu $\le$ hiện tại + 10 phút, thời lượng `< 45 phút` hoặc `> 105 phút`, hoặc `GiaTien` ngoài `[50.000đ .. 100.000.000đ]` / không nguyên $\rightarrow$ `400 Bad Request`.
  - Trùng khung giờ với ca khác (`TrangThai != DaHuy && TrangThai != HoanThanh`) $\rightarrow$ `409 Conflict`.
  - Khi sửa/xóa ca đã bị học sinh đặt hoặc lệch `RowVersionBase64` $\rightarrow$ `400` / `409 Conflict`.
- **Hậu điều kiện:** Khung giờ rảnh `Trong` sẵn sàng hiển thị cho học sinh tìm kiếm và đặt lịch (hoặc được cập nhật/xóa sạch).

### UC20A: Tìm kiếm, Lọc & Theo dõi / Bỏ theo dõi Gia sư
- **Tóm tắt:** Học sinh tìm kiếm gia sư đã xác minh theo từ khóa, môn học đang mở, mức học phí tối đa, mở rộng các khung giờ rảnh bổ sung và thực hiện theo dõi / bỏ theo dõi gia sư (giữ nguyên bộ lọc).
- **Tác nhân:** Học sinh (`Authorize(Roles = "HocSinh")`; API `GET api/tutoring/tutors` hỗ trợ `AllowAnonymous`).
- **Tiền điều kiện:** Danh sách gia sư có `HoSoGiaoVien.TrangThaiDuyet == DaDuyet` và `TaiKhoan.TrangThai == true`.
- **Dòng sự kiện chính:**
  1. Học sinh mở `/Student/Tutors`, nhập từ khóa (`search`), chọn môn học (`maMonHoc` hoặc alias `subjectId`), mức học phí tối đa (`maxPrice` — `TutorsController.Index` chuẩn hóa chuỗi bằng `CultureInfo.InvariantCulture`) rồi bấm *Lọc* (hoặc bấm *Xóa* để về `/Student/Tutors`).
  2. Hệ thống gọi `GetApprovedTutorsAsync`, chỉ trả môn học có `MonHoc.TrangThai == true`, kèm các ca rảnh `TrangThai == Trong && ThoiGianBatDau > UtcNow && m.TrangThai`, số sao `DanhGiaTB` (`0` nếu chưa có đánh giá) và trạng thái đang theo dõi.
  3. Trên giao diện `Student/Tutors/Index.cshtml`, thẻ gia sư hiển thị trực tiếp tối đa 3 khung giờ rảnh đầu; nếu từ 4 khung giờ trở lên sẽ gom vào `<details>` có nút mở `"Xem thêm (N) khung giờ rảnh khác"`.
  4. Khi học sinh bấm **`+ Theo dõi`** hoặc **`Đang theo dõi ✓`** (`POST /Student/Tutors/ToggleFollow` kèm các trường ẩn `subjectId`, `search`, `maxPrice`), BFF gọi `PUT` hoặc `DELETE api/profiles/following/{teacherId}` để thêm/xóa bản ghi `TheoDoi` rồi redirect về `/Student/Tutors` bảo toàn đúng bộ lọc hiện tại.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Gia sư chưa duyệt hoặc bị khóa tài khoản $\rightarrow$ `404 Not Found` khi theo dõi.
  - Thao tác theo dõi trùng đồng thời $\rightarrow$ `409 Conflict` hoặc idempotent `204 NoContent`.
- **Hậu điều kiện:** Giao diện hiển thị đúng kết quả lọc (bỏ qua môn/ca của môn đã ẩn) và trạng thái bảng `TheoDoi` được cập nhật mà không làm mất bộ lọc của học sinh.

### UC30: Đặt lịch 1-1 & Tạm giữ học phí Escrow (`RowVersion`)
- **Tóm tắt:** Học sinh xem trang xác nhận chính sách đặt ca, xác nhận đặt lịch 1-1 với khóa đồng thời theo thứ tự `StudentLock -> SlotLock` và `RowVersion`, tạm giữ học phí từ số dư khả dụng sang đóng băng và sinh phòng học trực tuyến.
- **Tác nhân:** Học sinh (`Authorize(Roles = "HocSinh")`).
- **Tiền điều kiện:** Học sinh đã đăng nhập, có `ViTien` với `SoDuKhaDung >= GiaTien` của ca rảnh; ca rảnh ở trạng thái `Trong`, ở tương lai (`ThoiGianBatDau > UtcNow`), thuộc môn đang mở (`MonHoc.TrangThai == true`) và gia sư đủ điều kiện giảng dạy (`CanTeachAsync == true`).
- **Dòng sự kiện chính:**
  1. Học sinh chọn ca rảnh và bấm *Đặt ca này* (`GET /Student/Tutors/Book/{slotId}` $\rightarrow$ `GET api/tutoring/bookings/slot/{slotId}`), Backend (`GetSlotForBookingAsync`) kiểm tra ca `Trong`, `ThoiGianBatDau > UtcNow`, `MonHoc.TrangThai == true` và `CanTeachAsync`, trả thông tin ca kèm `ChinhSachHuy` đang hiệu lực (`SoGioTruocBuoiHoc`, `TiLeHoanTien`).
  2. Học sinh bấm *Xác Nhận Đặt Lịch & Tạm Giữ* (`POST /Student/Tutors/ConfirmBook` kèm `maLichRanh` và `rowVersionBase64` $\rightarrow$ `POST api/tutoring/bookings`).
  3. Backend (`BookSlotAsync`) khóa `SemaphoreSlim` theo thứ tự cố định **`TutoringConcurrencyLocks.GetStudentLock(maHS) -> TutoringConcurrencyLocks.GetSlotLock(maLichRanh)`**, kiểm tra: học sinh tồn tại, ca tồn tại, không tự đặt ca của chính mình (`student.MaNguoiDung != teacher.MaNguoiDung`), ca còn `Trong` và chưa có `DatLich`, `ThoiGianBatDau > UtcNow`, không trùng giờ với lịch đặt khác của học sinh (`TrangThai != DaHuy && TrangThai != HoanThanh`), `MonHoc.TrangThai == true`, `CanTeachAsync == true`, và `RowVersionBase64` hợp lệ & khớp phiên bản hiện tại.
  4. Mở Transaction: cập nhật `LichRanhGiaoVien.TrangThai = DaDat` (kiểm tra `OriginalValue = RowVersion` trên SQL Server), tạo `DatLich` gắn `MaChinhSachHuy` đang hiệu lực và `TrangThai = DaDat`.
  5. Gọi `WalletService.TamGiuTienDatLichAsync` (khóa `ViTien` theo `SemaphoreSlim` trong cùng transaction): trừ `SoDuKhaDung`, cộng `SoDuDongBang`, tạo `KhoanTamGiu(DaGiaiPhong = false)` và `GiaoDichVi(TamGiuDatLich)`.
  6. Sinh `MaPhong = DONET-{MaDatLich}-{6_HEX}`, tạo `PhienHoc1V1(TrangThai = ChuaDienRa, DaHoanThanhNghiemThu = false)`, cập nhật `LinkPhongHoc = "/Classroom/Room/{MaPhienHoc}"`, Commit Transaction.
  7. Gửi thông báo (`SafeNotifyAsync`) cho cả Học sinh và Giáo viên.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Tự đặt lịch của chính mình hoặc ca đã quá giờ bắt đầu $\rightarrow$ `400 Bad Request`.
  - Môn học đã bị Admin ẩn hoặc giáo viên mất quyền dạy $\rightarrow$ `400` / `403`.
  - Ca đã có người khác đặt, bị lệch `RowVersion` hoặc trùng khung giờ học sinh đã đặt $\rightarrow$ `409 Conflict`.
  - Thiếu `RowVersionBase64` khi slot có `RowVersion` $\rightarrow$ `400 Bad Request`.
  - Số dư khả dụng không đủ $\rightarrow$ Rollback transaction (hoặc `RollbackInMemoryBookingAsync` hoàn nguyên toàn bộ trạng thái trên InMemory), trả `400 Bad Request`.
- **Hậu điều kiện:** `DatLich` được tạo, học phí được tạm giữ an toàn trong `KhoanTamGiu`, `PhienHoc1V1` sẵn sàng.

### UC20B: Đánh giá chất lượng buổi học 1-1 (1–5 sao)
- **Tóm tắt:** Học sinh đánh giá 1–5 sao và nhận xét cho buổi học 1-1 đã hoàn thành bình thường mà cả giáo viên lẫn học sinh đều tham gia đầy đủ (không vắng mặt đầu giờ và không bỏ ngang giữa buổi quá 10 phút).
- **Tác nhân:** Học sinh (`Authorize(Roles = "HocSinh")`).
- **Tiền điều kiện:** `DatLich.TrangThai == HoanThanh`, `PhienHoc1V1.GioVaoGiaoVien != null`, **`PhienHoc1V1.GioVaoHocSinh != null`**, học sinh không bị đánh dấu vắng mặt/bỏ dở (`!sessionState.StudentAbsent && !sessionState.StudentDropped`, tương ứng **`CoTheDanhGia == true`**), chưa có bản ghi `DanhGia`.
- **Dòng sự kiện chính:**
  1. Tại tab *Lịch Học 1-1 Của Tôi* (`/Student/Tutors?tab=bookings`), nút *Đánh giá buổi học* chỉ hiển thị khi đã tham gia và không bị `StudentAbsent`/`StudentDropped`; bấm mở `#reviewBookingModal`.
  2. Học sinh chọn từ 1 đến 5 sao (`initReviewModal()`), nhập nhận xét tùy chọn và bấm *Gửi đánh giá* (`POST /Student/Tutors/SubmitReview` $\rightarrow$ `POST api/tutoring/reviews`).
  3. Backend (`SubmitReviewAsync`) kiểm tra `SoSao` trong `[1..5]`, quyền sở hữu `DatLich`, trạng thái `HoanThanh`, xác nhận cả `GioVaoGiaoVien != null` và `GioVaoHocSinh != null`, đồng thời parse `SessionSystemState`: chặn nếu `StudentAbsent == true` (`[SYS:HS_ABSENT=1]`) hoặc **`StudentDropped == true` (`[SYS:HS_DROPPED=1]`)**, và kiểm tra chưa từng đánh giá.
  4. Mở Transaction: thêm bản ghi `DanhGia`, tính lại `AverageAsync` cập nhật `HoSoGiaoVien.DanhGiaTB` (có cơ chế retry tối đa 3 lần khi đụng độ `RowVersion`), Commit.
  5. Gửi thông báo cho giáo viên.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - `SoSao` ngoài khoảng `[1..5]` $\rightarrow$ `400 Bad Request`.
  - Học sinh không điểm danh (`GioVaoHocSinh == null`), bị đánh dấu `StudentAbsent`/`StudentDropped`, giáo viên không vào dạy (`GioVaoGiaoVien == null`) hoặc buổi chưa `HoanThanh` $\rightarrow$ `400 Bad Request`.
  - Đã đánh giá trước đó $\rightarrow$ `409 Conflict`.
- **Hậu điều kiện:** Bản ghi `DanhGia` được lưu, `HoSoGiaoVien.DanhGiaTB` được cập nhật chính xác.

---

## B. NHÓM PHÒNG HỌC LIVE 1-1 & NGHIỆM THU (MỞ RỘNG `UC31`)

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC31.1** | Vào phòng học Live, Xem chi tiết đóng ca, Jitsi toàn màn hình & KeepAlive (Reload) | Học sinh / Giáo viên | Booking / Live |
| **UC31.2** | Tạm rời phòng (10p cho cả 2, trước/sau giờ bắt đầu), Vào lại phòng & Đồng bộ Real-time | Học sinh / Giáo viên | Booking / Live |
| **UC31.3** | Xử lý Đóng tab > 1 phút, Đăng xuất giữa ca (0s), Vắng mặt 15p đầu giờ (TH1–3) & Cả hai rời phòng | Hệ thống (Worker 15s) / Auth | Background / Live |
| **UC31.4** | Kết thúc & Nghiệm thu buổi học (GV >= 96% hoặc Worker +2h Safety Net) & Hoa hồng động | Giáo viên / Hệ thống / TV5 | Booking / Tài chính |

### UC31.1: Vào phòng học Live, Xem chi tiết đóng ca, Jitsi toàn màn hình & KeepAlive (Reload)
- **Tóm tắt:** Học sinh và giáo viên mở phòng học trực tuyến 1-1 DONET trong cửa sổ thời gian hợp lệ, điểm danh vào lớp, sử dụng phòng học Jitsi nhúng hoặc mở toàn màn hình, duy trì phiên khi Reload trình duyệt, đồng thời xem được màn hình tóm tắt chi tiết khi ca học đã đóng (kể cả `VangMat`/`DaHuy`/`HoanThanh`).
- **Tác nhân:** Học sinh, Giáo viên (`Authorize`).
- **Tiền điều kiện:** Có `PhienHoc1V1` hợp lệ; với phiên đang diễn ra: `DatLich.TrangThai != DaHuy`, không có `YeuCauHuyBuoi == ChoDuyet` làm chặn phía người gửi (riêng Giáo viên vẫn được vào phòng dù Học sinh vừa gửi `YeuCauHuyBuoi == ChoDuyet` — `CRITICAL-3`), thời điểm hiện tại trong `[ThoiGianBatDau - 15 phút, ThoiGianKetThuc + 2 giờ]`. Riêng phiên đã kết thúc/đóng (`VangMat` / `DaHuy` / `HoanThanh`) luôn mở được ở chế độ **chỉ xem chi tiết đóng ca**.
- **Dòng sự kiện chính:**
  1. Người dùng bấm *Vào phòng học* / *Mở phòng học 1-1* / *Xem chi tiết đóng ca* (`GET /Classroom/Room/{id}`).
  2. `ClassroomController.Room` gọi `GET api/tutoring/sessions/{id}` (`GetSessionByIdAsync`); nếu phiên đã ở trạng thái terminal (`DaHoanThanhNghiemThu`, `TrangThai == VangMat`, hoặc `TrangThaiDatLich == DaHuy`), Controller không gọi `/join` mà trả thẳng chế độ xem chi tiết lịch sử đóng ca kèm 6 nhãn `NhanTrangThaiDong`. Ngược lại, nếu chưa `SelfDaRoiPhong` và `UtcNow >= ThoiGianBatDau - 15 phút`, Controller gọi tiếp `POST api/tutoring/sessions/{id}/join` (`JoinSessionAsync`).
  3. Backend khóa **`TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`**, kiểm tra điều kiện hợp lệ (`allowTeacherJoinDespiteStudentCancel`), xử lý các trạng thái `UNLOAD` hết hạn và kiểm tra vắng mặt 15p đầu giờ; nếu hợp lệ thì ghi `GioVaoHocSinh` / `GioVaoGiaoVien` (lần đầu), ghi nhận nhịp tim **`HS_ALIVE=now` / `GV_ALIVE=now`** (`_ALIVE`), `ThoiGianVaoThucTe ??= now`, chuyển `PhienHoc1V1 = DangDienRa`, `DatLich = DangDienRa`, `LichRanhGiaoVien = DangHoc`, và thông báo đối phương.
  4. View `StudentRoom.cshtml` / `TeacherRoom.cshtml` (`isActiveInRoom == true`): ẩn nút *"← Quay lại..."*, nhúng khung phòng học Jitsi (`#donetJitsiFrame`), hiển thị nút **`Mở phòng học toàn màn hình`** (`target="_blank"` — được miễn trừ LeaveGuard). Ngược lại nếu `joinFailed` hoặc `DaHuy` / `VangMat`, `TeacherRoom` & `StudentRoom` chỉ hiện tóm tắt/chi tiết đóng ca (hoặc lỗi) và ẩn toàn bộ action card + Cancel modal thừa.
  5. `tv4-tutoring.js` kích hoạt `initActiveClassroomLeaveGuard()`: gọi `POST /Classroom/KeepAlive/{id}` ngay khi tải trang, gửi thêm **1 nhịp `KeepAlive` dự phòng sau 2.5 giây** (chống race giữa `pagehide` tab cũ với `load` tab mới khi Reload), lặp mỗi 45 giây và khi khôi phục BFCache (`pageshow`).
  6. **(Khi bấm Reload Chrome F5 / Ctrl+R):** `pagehide` gửi `sendBeacon(/Classroom/LeaveBeacon/{id}?mode=unload)` ghi tạm `[SYS:HS_UNLOAD]`/`[SYS:GV_UNLOAD]`. Backend từ chối ghi `UNLOAD` nếu vừa có `_ALIVE <= 2.5 giây` trước đó, và trong 6 giây Grace Window (`MapSession`) đối phương chưa bị báo mất kết nối. Ngay khi trang reload xong, `KeepAlive` xóa sạch tag `UNLOAD` nên phiên học giữ nguyên trạng thái đang trong phòng.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Chưa tới `ThoiGianBatDau - 15 phút` $\rightarrow$ hiển thị màn hình chờ mở phòng, JS hẹn tự refresh đúng `openJoinUtc + 2s` (tối đa 2 lần).
  - Đang có `YeuCauHuyBuoi == ChoDuyet` chặn phía mình (`409`), đã quá `ThoiGianKetThuc + 2 giờ` (`400`), hoặc phiên đã bị chốt vắng mặt (`409` khi gọi `/join`) $\rightarrow$ render màn hình lỗi `JoinFailed` hoặc màn hình chỉ xem tóm tắt (không bật Jitsi, không gắn LeaveGuard).
  - Bấm link `<a>` hoặc submit `<form>` (không có `data-bypass-leave-guard`) trong khi đang ở phòng $\rightarrow$ LeaveGuard chặn lại, gửi `LeaveBeacon?mode=explicit` trước khi chuyển trang.
- **Hậu điều kiện:** Điểm danh được ghi nhận, phòng học Jitsi hoạt động ổn định, Reload trình duyệt không gây rời phòng oan, và người dùng luôn tra cứu lại được lý do đóng ca từ link *Xem chi tiết đóng ca*.

### UC31.2: Tạm rời phòng (10p cho cả 2, trước/sau giờ bắt đầu), Vào lại phòng & Đồng bộ Real-time
- **Tóm tắt:** Áp dụng quy tắc **Quyết định #2**: nếu rời phòng **trước giờ bắt đầu (`< ThoiGianBatDau`)**, trạng thái `'đã điểm danh'` lập tức bị thu hồi (phải có mặt liên tục qua mốc bắt đầu mới giữ điểm danh); nếu rời phòng **từ giờ bắt đầu trở đi (`>= ThoiGianBatDau`)** và chưa đạt `96%`, người dùng giữ mốc điểm danh ban đầu và có **giới hạn tạm rời đồng nhất là 10 phút cho cả HS và GV**; mọi thay đổi trạng thái (bao gồm `hasCancel`/`cancelStatus`/`NhanTrangThaiDong`) được đồng bộ real-time sang màn hình đối phương.
- **Tác nhân:** Học sinh, Giáo viên.
- **Tiền điều kiện:** Người dùng đã điểm danh vào phòng (`GioVaoHocSinh != null` hoặc `GioVaoGiaoVien != null`), buổi học chưa hoàn thành và chưa bị hủy.
- **Dòng sự kiện chính:**
  1. Người dùng bấm *Rời khỏi phòng học* (`#studentLeaveForm`) hoặc *Tạm rời phòng dạy* (`#teacherLeaveForm`) $\rightarrow$ `POST /Classroom/Leave` $\rightarrow$ `POST api/tutoring/sessions/{id}/leave?mode=explicit`.
  2. Backend (`LeaveSessionAsync`) khóa `GetBookingLock(MaDatLich)`:
     - **Nếu đã quá `ThoiGianKetThuc` (`UX-LOGIC-1`):** Bỏ qua, không phạt rời phòng khi đã hết giờ học.
     - **Nếu đang ở phòng chờ `< ThoiGianBatDau` (Quyết định #2):** Thu hồi `GioVaoHocSinh = null` (hoặc `GioVaoGiaoVien = null`), xóa tag `ROI`/`UNLOAD`/`ABSENT`/`ALIVE`, nếu cả 2 phía cùng `GioVao == null` thì hoàn nguyên trạng thái `PhienHoc1V1 = ChuaDienRa`, `DatLich = DaDat`, `LichRanhGiaoVien = DaDat`; gửi `SafeNotifyAsync` cho đối phương; đồng thời `ClassroomController.Leave` redirect ra danh sách lớp kèm thông báo đã rời phòng chờ (cần vào lại trước giờ học để giữ điểm danh).
     - **Nếu `>= ThoiGianBatDau`:** Nếu người rời (dù **GV hay HS**) đã đạt mốc **>= 96% thời lượng** $\rightarrow$ **miễn phạt đối xứng** (`ROI = null`, giữ nguyên có mặt). Các trường hợp `< 96%` giữ nguyên `GioVao`, ghi `[SYS:HS_ROI=now]` hoặc `[SYS:GV_ROI=now]`, xóa tag `UNLOAD`/`ALIVE` và gửi `SafeNotifyAsync` cho đối phương.
  3. Với trường hợp tạm rời `>= ThoiGianBatDau` (`< 96%`), màn hình người rời chuyển sang giao diện Vàng hiển thị đồng hồ đếm ngược 1 giây (**`10:00` cho cả HS và GV**) và nút *Vào lại phòng*.
  4. Màn hình đối phương nhận sự kiện SSE `donet:notification-refresh` (từ SignalR `NotificationHub` $\rightarrow$ `NotificationStreamController`) kết hợp polling 4 giây `GET /Classroom/Status/{id}`: tự động cập nhật badge sang `"Tạm rời phòng"`, bật `#partnerLiveStatusBanner` + bộ đếm ngược 1 giây, hoặc tự `reload()` nếu phát hiện thay đổi `hasCancel`/`cancelStatus`/`SelfDaRoiPhong` hoặc chuyển sang trạng thái đóng.
  5. Khi người rời bấm *Vào lại phòng* (`POST /Classroom/Rejoin` $\rightarrow$ `POST api/tutoring/sessions/{id}/join`), Backend kiểm tra `EvaluateLeaveSettlementCandidate`: nếu chưa quá hạn phạt -> xóa tag `ROI`/`UNLOAD`/`ABSENT`, ghi lại `_ALIVE=now`, gửi `SafeNotifyAsync` báo đã quay lại, và màn hình đối phương tự động cập nhật lại bình thường.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - **Cả 2 cùng rời quá 10 phút tính từ người rời trước (`BothLeft`):** Khi người vào lại quay trở lại sau mốc 10 phút kể từ người rời trước mà trước đó người còn lại cũng đã rời và chưa quay lại $\rightarrow$ Backend gọi `AutoCloseBothLeftViolationInternalAsync` (hủy ca, hoàn 100% học phí về ví HS, `VangMat`) & trả `409 Conflict`.
  - **HS rời đơn phương quá 10 phút** (GV vẫn chờ ở lại, tính từ **`Max(hsLeftUtc, ThoiGianBatDau)`** ở mốc `now >= ThoiGianBatDau + 10 phút`, `< 96%`): Backend gọi `CompleteSessionInternalAsync(..., markStudentDropped: true)` chốt hoàn thành + gắn `[SYS:HS_DROPPED=1]` (chặn đánh giá sau này) & trả `409 Conflict`.
  - **GV rời đơn phương quá 10 phút** (HS vẫn chờ ở lại, rời `< 96%` và `< ThoiGianKetThuc`): Backend gọi `AutoRefundTeacherLeaveViolationInternalAsync` chốt vi phạm hoàn tiền (**100%** nếu rời `< 50%` thời lượng; **85%** cho HS + **15%** còn lại chia GV & Sàn nếu rời `>= 50%` thời lượng) & trả `409 Conflict`.
- **Hậu điều kiện:** Trạng thái rời/vào lại và quy tắc điểm danh trước/sau giờ bắt đầu được ghi nhận nhất quán, đồng bộ real-time cho cả 2 phía.

### UC31.3: Xử lý Đóng tab > 1 phút, Đăng xuất giữa ca (0s), Vắng mặt 15 phút đầu giờ (TH1–3) & Cả hai rời phòng
- **Tóm tắt:** Hệ thống tự động phát hiện và xử lý đóng trình duyệt không quay lại quá **1 phút** (`UnloadConfirmationMinutes = 1`), đăng xuất tài khoản giữa ca học (**0 giây**), thu hồi điểm danh phòng chờ `< ThoiGianBatDau`, vắng mặt sau 15 phút đầu giờ và rời phòng quá 10 phút (đơn phương hoặc cả hai cùng rời).
- **Tác nhân:** Hệ thống (`SessionAutoCompletionService` chạy mỗi 15 giây; `AuthController.Logout`).
- **Tiền điều kiện:** Phiên học chưa hoàn thành nghiệm thu, không ở trạng thái hủy và không có yêu cầu hủy `ChoDuyet`.
- **Dòng sự kiện chính:**
  1. **Đóng trình duyệt (`TryPromoteExpiredUnloadAsync` & `Pass 0`):** Khi tồn tại `UNLOAD` từ `pagehide`:
     - Nếu `UnloadUtc >= ThoiGianKetThuc` (`UX-LOGIC-1`) hoặc đã đạt `UnloadUtc >= GetRequiredCompletionUtc` (`>= 96%` thời lượng — miễn phạt đối xứng cho cả **GV và HS**): chỉ xóa `UNLOAD` (không phạt).
     - Nếu **`UnloadUtc < ThoiGianBatDau` (Quyết định #2)**: ngay khi đạt `>= ThoiGianBatDau + 6 giây` hoặc đã đóng tab quá **1 phút** (`>= 1m`), Backend **thu hồi `GioVao = null`** & hoàn nguyên trạng thái `ChuaDienRa`/`DaDat` nếu cả 2 trống (coi như rời phòng chờ trước giờ bắt đầu).
     - Nếu `ThoiGianBatDau <= UnloadUtc < requiredAt` và quá **1 phút** chưa có `KeepAlive`: Backend promote `UNLOAD` thành `ABSENT=1` + `LeaveUtc = UnloadUtc` (bắt đầu tính bộ đếm **10 phút**) và thông báo đối phương kèm **số phút đếm ngược còn lại thực tế (`UX-LOGIC-2`)** (`hsRemainMinutes` / `gvRemainMinutes` trong `1..10`).
  2. **Đăng xuất giữa ca (`HandleUserLoggedOutAsync`):** Khi user bấm Đăng xuất (`_Layout.cshtml` có `data-bypass-leave-guard="true"`), `AuthController.Logout` quét các phiên đang diễn ra (`ThoiGianBatDau <= now + 15m` và `ThoiGianKetThuc > now`) mà user đã vào hoặc có `UNLOAD`: nếu đang `< ThoiGianBatDau` thì thu hồi `GioVao = null` + hoàn nguyên trạng thái nếu trống; nếu `>= ThoiGianBatDau` (và chưa đạt 96% cho cả GV/HS) thì kích hoạt ngay (**0 giây**) `ABSENT=1` + `LeaveUtc = now` (bắt đầu tính bộ đếm **10 phút**) và thông báo đối phương.
  3. **Vắng mặt sau 15 phút đầu giờ (`EvaluateInitial15MinNoShowForSessionAsync` / `Pass 1` tại `now >= ThoiGianBatDau + 15m`):**
     - Trước hết dọn sạch mọi `UNLOAD` còn sót có `UnloadUtc < ThoiGianBatDau` (thu hồi `GioVao = null`).
     - Nếu cả 2 có mặt và chưa bị `ABSENT`: gắn `[SYS:STARTED_OK=1]`.
     - **TH1 (HS có mặt, GV vắng):** `AutoRefundNoShowSessionInternalAsync(bothAbsent: false)` tạo `YeuCauHuyBuoi(DaDuyet, 100%)`, hoàn 100% học phí về ví HS (ghi chú `[DatLich:#...] [YeuCauHuy:#...]`), đặt `PhienHoc = VangMat`, `DatLich = DaHuy`, `LichRanh = DaHuy`.
     - **TH2 (GV có mặt, HS vắng):** `CompleteSessionInternalAsync` quyết toán chia tiền cho GV & Sàn theo `ChinhSachHoaHong`, đặt `PhienHoc = DaHoanThanh`, `DatLich = HoanThanh` (HS bị `HS_ABSENT=1`, cấm đánh giá sao).
     - **TH3 (Cả 2 cùng vắng):** `AutoRefundNoShowSessionInternalAsync(bothAbsent: true)` hoàn 100% học phí cho HS với lý do cả hai bên không vào phòng đúng giờ.
  4. **Rời phòng quá hạn 10 phút (`EvaluateLeaveSettlementCandidate` / `Pass 1A–1B`):**
     - **Cả 2 cùng rời phòng (`BothLeft`):** Nếu 1 bên rời trước (`< 96%`) và bên còn lại cũng rời trước khi hết 10 phút của người thứ nhất, rồi tới hết **10 phút tính từ người rời trước** mà cả hai vẫn vắng $\rightarrow$ `AutoCloseBothLeftViolationInternalAsync` đóng ca, hoàn **100%** học phí về ví HS (`VangMat`/`DaHuy`).
     - **HS rời đơn phương >= 10p (`Pass 1B`):** Khi GV vẫn ở lại chờ, tính từ `Max(hsLeftUtc, ThoiGianBatDau)` ở `now >= ThoiGianBatDau + 10p` (`< 96%`); tự động gọi `CompleteSessionInternalAsync(..., markStudentDropped: true)` chốt ca, gắn `[SYS:HS_DROPPED=1]` & chia tiền cho GV.
     - **GV rời đơn phương >= 10p (`Pass 1A`):** Khi HS vẫn ở lại chờ, GV rời trước **96% thời lượng** và trước `ThoiGianKetThuc`; nếu rời **trước 50% thời lượng** $\rightarrow$ hoàn **100%** cho HS; nếu rời **từ đủ 50% thời lượng trở đi** (`>= 50%` và `< 96%`) $\rightarrow$ hoàn **85%** cho HS và tất toán **15% còn lại** (trước phí nền tảng) cho GV & Sàn theo `ChinhSachHoaHong`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - GV hoặc HS vừa Rejoin đúng lúc Pass 1A/1B chạy $\rightarrow$ hàm chốt khóa `GetBookingLock` và tái kiểm tra `EvaluateLeaveSettlementCandidate` sau khi load DB để hủy thao tác phạt nếu người rời đã quay lại kịp.
- **Hậu điều kiện:** Quyền lợi tài chính của học sinh và giáo viên được xử lý công bằng, chống lợi dụng điểm danh phòng chờ và bảo toàn tính nhất quán dưới khóa đồng thời `GetBookingLock`.

### UC31.4: Kết thúc & Nghiệm thu buổi học & Quyết toán hoa hồng động
- **Tóm tắt:** Giáo viên xác nhận hoàn thành khi đạt tối thiểu 96% thời lượng theo helper chuẩn hóa `GetRequiredCompletionUtc` (hoặc Worker tự động xử lý ở mốc quá hạn +2 giờ sau khi kiểm tra lưới an toàn `EvaluateLeaveSettlementCandidate`), giải phóng `KhoanTamGiu` và chia doanh thu theo `ChinhSachHoaHong` hiện hành.
- **Tác nhân:** Giáo viên, Admin, Hệ thống (`SessionAutoCompletionService` Pass 2).
- **Tiền điều kiện:** Buổi học chưa hủy, không có yêu cầu hủy `ChoDuyet`, chưa nghiệm thu, đã đến `ThoiGianBatDau`. Nếu do GV bấm: phải có `GioVaoGiaoVien != null`, không ở trạng thái tạm rời phòng, và thời điểm hiện tại `>= GetRequiredCompletionUtc(slot)` (`ThoiGianBatDau + 96% * duration`).
- **Dòng sự kiện chính:**
  1. GV bấm *Kết thúc buổi dạy — Đóng ca & Nhận tiền* (`POST /Classroom/Complete` hoặc `/Teacher/Classrooms/Complete`), hoặc Worker Pass 2 quét phiên quá `ThoiGianKetThuc + 2 giờ` có `teacherPresent == true`.
  2. Riêng trên nhánh **Pass 2 (`+2 giờ`)**, Worker gọi trước **`EvaluateLeaveSettlementCandidate`** để bảo đảm nếu ca từng rơi vào `BothLeft` hoặc GV/HS rời quá 10 phút chưa chốt thì sẽ quyết toán đúng theo vi phạm thay vì tự hoàn thành nhầm.
  3. Backend khóa **`TutoringConcurrencyLocks.GetBookingLock(MaDatLich)`**, mở Transaction: gọi **trước** `WalletService.QuyetToanBuoiHocAsync(MaDatLich)`.
  4. `WalletService` khóa 2 ví (`Min/Max MaViTien`), đọc `ChinhSachHoaHong` hiệu lực (`HieuLuc && NgayApDung <= now && (HieuLucDen == null || HieuLucDen > now)`), tính `tienSan = Round(SoTien * TiLeSanNhan)`, `tienGiaoVien = SoTien - tienSan`.
  5. Giải phóng `KhoanTamGiu` (`DaGiaiPhong = true`, `studentWallet.SoDuDongBang -= SoTien`), ghi `PhanChiaDoanhThu`, cộng `teacherWallet.SoDuKhaDung += tienGiaoVien` và ghi `GiaoDichVi(QuyetToanDoanhThu)`.
  6. `CompleteSessionInternalAsync` cập nhật `PhienHoc1V1` (`DaHoanThanhNghiemThu = true`, `TrangThai = DaHoanThanh`, `KetThucThucTe = now`, xóa tag `[SYS:...]` nhưng **bảo toàn `HS_ABSENT=1` và bổ sung `HS_DROPPED=1` nếu có**), `DatLich = HoanThanh`, `LichRanhGiaoVien = HoanThanh`, Commit Transaction.
  7. Gửi thông báo cho HS (mời đánh giá nếu không bị `HS_ABSENT`/`HS_DROPPED`) và GV (nhận tiền); SSE kích hoạt `refreshDonetWallet()` trên Navbar.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Học sinh gọi `/complete` $\rightarrow$ `403 Forbidden`.
  - GV chưa đạt `GetRequiredCompletionUtc` (96% thời lượng), chưa vào phòng, hoặc đang tạm rời phòng $\rightarrow$ `400 Bad Request`.
  - Đang có yêu cầu hủy `ChoDuyet` hoặc đã nghiệm thu $\rightarrow$ `409 Conflict`.
  - Pass 2 quá +2h nhưng GV vắng (`!teacherPresent`) $\rightarrow$ tự chuyển sang `AutoRefundNoShowSessionInternalAsync` hoàn 100% cho HS.
- **Hậu điều kiện:** Phiên học hoàn tất, tiền tạm giữ được giải phóng, thu nhập giáo viên và phí nền tảng được hạch toán đầy đủ, bảo toàn trạng thái phục vụ chặn đánh giá khi HS vắng/bỏ dở.

---

## C. NHÓM HỦY LỊCH, CHÍNH SÁCH ĐỘNG & KIỂM DUYỆT HỦY

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC37A** | Gửi yêu cầu hủy buổi học 1-1 (HS theo chính sách động / GV 100%) | Học sinh / Giáo viên | Booking |
| **UC37B** | Admin phê duyệt / từ chối yêu cầu hủy & Hoàn tiền (100% / Một phần / 0%) | Admin | Quản trị / Tài chính |
| **UC38A** | Admin cấu hình Chính sách hủy động & Xem lịch sử phiên bản | Admin | Quản trị |

### UC37A: Gửi yêu cầu hủy buổi học 1-1
- **Tóm tắt:** Học sinh hoặc giáo viên gửi yêu cầu hủy lịch học kèm lý do; hệ thống khóa đồng thời theo booking, chống spam yêu cầu mới sau khi bị từ chối cận giờ, và tính số tiền dự kiến hoàn dựa trên vai trò người hủy và `ChinhSachHuy` gắn với đơn đặt lịch.
- **Tác nhân:** Học sinh, Giáo viên, Admin.
- **Tiền điều kiện:** `DatLich` chưa `HoanThanh` và chưa `DaHuy`, không có `YeuCauHuyBuoi` ở trạng thái `ChoDuyet` hoặc `DaDuyet`. Trên UI, nút *Yêu cầu hủy* của HS chỉ hiển thị khi `DatLich == DaDat` (không hiện khi `ChoXacNhan` hoặc `DangDienRa`); GV chỉ được hủy trước `ThoiGianKetThuc` (ẩn nút khi `>= ThoiGianKetThuc`).
- **Dòng sự kiện chính:**
  1. HS bấm *Yêu cầu hủy* trên `/Student/Tutors?tab=bookings` (`#cancelBookingModal` hiển thị mốc giờ và % hoàn động từ `ChinhSachHuy`), hoặc GV bấm *Hủy buổi dạy* từ `/Teacher/Classrooms` / `TeacherRoom`.
  2. Nhập lý do ($\ge 5$ ký tự) và gửi (`POST api/tutoring/cancellations`).
  3. Backend (`RequestCancellationAsync`) khóa `TutoringConcurrencyLocks.GetBookingLock(bookingId)`, kiểm tra chống spam (`409 Conflict` nếu yêu cầu trước từng bị `TuChoi` và hiện tại `>= slotStart - 15 phút`), xác định tỷ lệ hoàn:
     - Nếu **Giáo viên hoặc Admin** chủ động hủy: `DungHan = true`, hoàn **100%** (`booking.GiaTien`).
     - Nếu **Học sinh** hủy: kiểm tra `policy.DuDieuKienHoan(slotStart, now)` (`>= SoGioTruocBuoiHoc`). Đúng hạn áp dụng `policy.TiLeHoanTien` (`0.0..1.0`); trễ hạn áp dụng `0.0`.
  4. Tạo (hoặc ghi đè nếu bản cũ từng bị `TuChoi`) bản ghi `YeuCauHuyBuoi` ở trạng thái `ChoDuyet`.
  5. Gửi thông báo ngoài lock cho đối tác và toàn bộ Admin (truy vấn hợp nhất cả `TaiKhoan` vai trò Admin và ASP.NET Identity role `"Admin"`).
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Lý do $< 5$ ký tự / quá giờ cho phép $\rightarrow$ `400 Bad Request`.
  - Đã có yêu cầu `ChoDuyet`/`DaDuyet` hoặc gửi lại yêu cầu mới sau khi bị `TuChoi` trong vòng 15 phút trước giờ học (`now >= slotStart - 15 phút`) $\rightarrow$ `409 Conflict`.
- **Hậu điều kiện:** `YeuCauHuyBuoi` ở trạng thái `ChoDuyet`; trong thời gian chờ duyệt, Học sinh tạm bị khóa `/join` & `/complete` (riêng GV vẫn vào phòng bình thường theo `CRITICAL-3` cho tới khi Admin duyệt xong).

### UC37B: Admin phê duyệt / từ chối yêu cầu hủy & Hoàn tiền
- **Tóm tắt:** Admin xem xét yêu cầu hủy trong `/Admin/Moderation`; hệ thống khóa `BookingLock` + `ReloadAsync` chống race với Worker, cho phép từ chối yêu cầu mồ côi đã đóng buổi, hoặc duyệt hoàn tiền (100% / một phần trước phí nền tảng + tất toán phần còn lại / 0đ).
- **Tác nhân:** Admin (`Authorize(Roles = "Admin")`).
- **Tiền điều kiện:** `YeuCauHuyBuoi` ở trạng thái `ChoDuyet`; riêng nhánh Duyệt (`Approve = true`) yêu cầu `DatLich` chưa `HoanThanh`/`DaHuy`.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Moderation` (Tab 1), lọc theo trạng thái (`Tất cả` / `ChoDuyet` / `DaDuyet` / `TuChoi`) và chọn *Duyệt* hoặc *Từ chối* (`PUT api/tutoring/cancellations/admin/{id}/review`).
  2. Backend (`ReviewCancellationAsync`) khóa `TutoringConcurrencyLocks.GetBookingLock(bookingId)`, tải lại dữ liệu mới nhất từ DB (`ReloadAsync`).
  3. **Nhánh Duyệt (`Approve = true`):**
     - Kiểm tra chống duyệt hủy hoàn tiền cho HS nếu cả `GioVaoHocSinh != null && GioVaoGiaoVien != null` (`409`).
     - Mở Transaction: xử lý ví **trước** khi đổi trạng thái:
       - Nếu `SoTienDuocHoan > 0`: gọi `HoanTienHuyLichAsync` hoàn 100% cho HS (nếu bằng giá gốc) hoặc hoàn một phần cho HS + tạo `PhanChiaDoanhThu` & trả phần còn lại (**trước phí nền tảng**) cho GV và Sàn theo `ChinhSachHoaHong` (nếu `0 < SoTienDuocHoan < GiaTien`).
       - Nếu `SoTienDuocHoan == 0`: gọi `QuyetToanBuoiHocAsync` chia tiền GV & Sàn và tạo bản ghi `HoanTien(SoTienHoan = 0)`.
     - Cập nhật `YeuCauHuyBuoi = DaDuyet`, `DatLich = DaHuy`, `LichRanhGiaoVien = DaHuy`, `PhienHoc1V1 = VangMat`, Commit và gửi thông báo (ngoài lock) cho HS & GV.
  4. **Nhánh Từ chối (`Approve = false`):** Cho phép xử lý cả các yêu cầu mồ côi khi buổi học đã đóng `HoanThanh`/`DaHuy`; nếu là từ chối yêu cầu hủy giữa buổi của **Giáo viên** (`DatLich == DangDienRa` và `now < endUtc`), tự động ghi `[SYS:GV_ROI=now]` để đồng bộ trạng thái rời phòng và bắt đầu đếm **10 phút** (`CRITICAL-3`); cập nhật `YeuCauHuyBuoi = TuChoi`, giữ nguyên `DatLich`/`KhoanTamGiu`, gửi thông báo ngoài lock cho người gửi.
- **Dòng sự kiện phụ / Ngoại lệ:** Yêu cầu đã xử lý trước đó hoặc hai bên đã điểm danh học (khi duyệt) $\rightarrow$ `409 Conflict`. Lỗi ví $\rightarrow$ Rollback, `400 Bad Request`.
- **Hậu điều kiện:** Dòng tiền tạm giữ được giải phóng đúng quy định, trạng thái lịch/phòng đồng bộ và không còn yêu cầu `ChoDuyet` bị treo.

### UC38A: Admin cấu hình Chính sách hủy động & Xem lịch sử phiên bản
- **Tóm tắt:** Admin ban hành phiên bản `ChinhSachHuy` mới với số giờ báo trước (`1–720h`) và tỷ lệ hoàn (`0%–100%`) và theo dõi toàn bộ lịch sử các phiên bản trước đó.
- **Tác nhân:** Admin.
- **Tiền điều kiện:** Đã đăng nhập Admin.
- **Dòng sự kiện chính:**
  1. Trên `/Admin/Moderation` (cột phải Tab 1), Admin nhập `TenChinhSach`, `SoGioTruocBuoiHoc` (`1..720`), `TiLeHoanTien` (`0..100%`, có thể bấm nút gợi ý nhanh `100%`, `70%`, `50%`, `0%`), `MoTa` và bấm *Lưu Phiên Bản Chính Sách Mới*.
  2. `Admin/ModerationController.UpdatePolicy` chuyển đổi `%` sang `[0.0..1.0]` và gọi `PUT api/tutoring/cancellations/admin/policy`.
  3. `CancellationService.UpdatePolicyAsync` mở Transaction, đặt `TrangThai = false` cho các bản ghi `ChinhSachHuy` cũ, thêm phiên bản mới (`TrangThai = true`, `HieuLucTu = UtcNow`), Commit.
  4. Bảng *Lịch Sử Phiên Bản Chính Sách Hủy* hiển thị toàn bộ danh sách các phiên bản (`Đang áp dụng` vs `Đã thay thế`).
- **Dòng sự kiện phụ / Ngoại lệ:** Tham số ngoài biên (`< 1` hoặc `> 720` giờ; tỷ lệ `< 0` hoặc `> 100%`; tên `< 3` ký tự) $\rightarrow$ `400 Bad Request`.
- **Hậu điều kiện:** Mọi lượt `DatLich` mới sẽ chốt theo `MaChinhSachHuy` mới; các `DatLich` cũ vẫn giữ nguyên chính sách tại thời điểm đặt.

---

## D. NHÓM TƯƠNG TÁC CỘNG ĐỒNG & KIỂM DUYỆT VI PHẠM (`UC26`, `UC27`, `UC38B`)

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC26** | Xem, Tìm kiếm, Đăng, Sửa, Xóa Bài viết & Bình luận | Học sinh / Giáo viên / Admin | Cơ sở |
| **UC27** | Bầu chọn (Vote +1/-1/Toggle) & Báo cáo vi phạm | Học sinh / Giáo viên / Admin | Cơ sở |
| **UC38B** | Admin xử lý Báo cáo Vi phạm (Ẩn nội dung / Khóa GV & HS hoàn tiền / Bỏ qua) | Admin | Quản trị |

### UC26: Xem, Tìm kiếm, Đăng, Sửa, Xóa Bài viết & Bình luận
- **Tóm tắt:** Người dùng trao đổi trên diễn đàn `/Student/Community`: tìm kiếm/sắp xếp (`newest`, `votes`, `views`), đặt lại bộ lọc, đăng bài, xem chi tiết (tăng `LuotXem`), sửa/xóa bài viết và gửi/xóa bình luận.
- **Tác nhân:** Người dùng đã đăng nhập (`HocSinh`, `GiaoVien`, `Admin`); xem bài & chi tiết hỗ trợ `AllowAnonymous` ở tầng API.
- **Tiền điều kiện:** Bài viết/bình luận có `!DaXoaAn && TrangThai`.
- **Dòng sự kiện chính:**
  1. Người dùng vào `/Student/Community`, lọc theo từ khóa, chọn kiểu sắp xếp (`Mới nhất`, `Điểm bình chọn cao nhất`, `Lượt xem nhiều nhất`) và chuyển trang (`pageSize = 10`). Khi đang có bộ lọc/sắp xếp (`hasFilter == true`), hiển thị nút *Đặt lại* để xóa nhanh bộ lọc.
  2. Bấm `+ Đăng Bài Thảo Luận` (`POST /Student/Community/Create` $\rightarrow$ `POST api/community/posts`): kiểm tra `TieuDe >= 5` và `NoiDung >= 10` ký tự, lưu `BaiDang`, chuyển hướng sang trang chi tiết.
  3. Mở `/Student/Community/Details/{id}`: `GetPostDetailAsync` tăng `LuotXem += 1` và trả chi tiết kèm danh sách bình luận `!DaXoaAn`.
  4. Tác giả hoặc Admin có thể Sửa (`PUT api/community/posts/{id}`) hoặc Xóa (`DELETE api/community/posts/{id}` đặt `DaXoaAn = true; TrangThai = false`).
  5. Người dùng nhập bình luận ($\ge 2$ ký tự) gửi `POST /Student/Community/AddComment` $\rightarrow$ `AddCommentAsync` lưu `BinhLuan` và gửi thông báo có `linkLienKet = "/Student/Community/Details/{id}"` cho tác giả bài viết (nếu khác người bình luận). Chủ bình luận hoặc Admin có thể bấm *Xóa* (`DaXoaAn = true`).
- **Dòng sự kiện phụ / Ngoại lệ:** Không phải tác giả/Admin mà sửa/xóa $\rightarrow$ `403 Forbidden`; bài đã bị ẩn $\rightarrow$ `404 Not Found`.
- **Hậu điều kiện:** Dữ liệu bài viết/bình luận được lưu hoặc ẩn mềm toàn vẹn trong CSDL.

### UC27: Bầu chọn (Vote +1/-1/Toggle) & Báo cáo vi phạm
- **Tóm tắt:** Người dùng bình chọn hữu ích (`+1`) / không hữu ích (`-1`) theo nguyên tắc tối đa 1 phiếu/người/bài viết (có thể đổi chiều hoặc bấm lại để bỏ vote) và gửi báo cáo vi phạm cho bài đăng, bình luận hoặc người dùng (riêng Admin không hiển thị nút/modal Báo cáo).
- **Tác nhân:** Người dùng đã đăng nhập (`HocSinh`, `GiaoVien`; riêng thao tác Báo cáo loại trừ `Admin`).
- **Tiền điều kiện:** Đối tượng không bị ẩn mềm (`!DaXoaAn`); người dùng chưa từng có báo cáo `ChoXuLy` hoặc `DaXuLy` cho cùng đối tượng và không tự báo cáo chính mình.
- **Dòng sự kiện chính:**
  1. **Vote AJAX:** Người dùng bấm `+1` hoặc `-1` $\rightarrow$ `tv4-community.js` (`initVoteButtons()`) khóa 2 nút trong `[data-vote-box]`, gọi `DonetApi.post('/Student/Community/Vote/' + postId, { diemVote })` $\rightarrow$ `POST api/community/posts/{id}/vote`.
  2. `ToggleVoteAsync` dùng `SemaphoreSlim` theo `MaBaiDang` + Transaction: nếu chưa vote thì thêm `Vote`; nếu bấm lại đúng nút đã chọn thì xóa `Vote` (`userVote = 0`); nếu bấm chiều ngược lại thì đổi `DiemVote`. Tính lại tổng `BaiDang.DiemVote` và cập nhật DOM tức thì.
  3. **Báo cáo vi phạm:** Trên `Community/Index` và `Community/Details`, nút *Báo cáo* và `#reportViolationModal` chỉ render khi `!isAdmin`. Người dùng bấm *Báo cáo* mở `#reportViolationModal`, nhập lý do ($\ge 5$ ký tự) và gửi (`POST /Student/Community/Report` $\rightarrow$ `POST api/community/reports`). Backend kiểm tra loại đối tượng (`BaiDang`/`BinhLuan`/`NguoiDung`), chặn tự báo cáo và chặn báo cáo Admin, tạo `BaoCaoViPham(TrangThai = ChoXuLy)`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Hết phiên đăng nhập khi bấm Vote $\rightarrow$ `Program.cs` trả `401 JSON`, JS hiện Toast yêu cầu đăng nhập lại.
  - Đã gửi báo cáo `ChoXuLy` hoặc `DaXuLy` cho cùng đối tượng $\rightarrow$ `409 Conflict`.
  - Tự báo cáo chính mình hoặc báo cáo Admin $\rightarrow$ `400 Bad Request`.
- **Hậu điều kiện:** Điểm bình chọn chính xác; báo cáo vi phạm vào hàng chờ kiểm duyệt Admin.

### UC38B: Admin xử lý Báo cáo Vi phạm (Ẩn nội dung / Khóa tài khoản GV & HS / Bỏ qua)
- **Tóm tắt:** Admin kiểm duyệt danh sách báo cáo vi phạm trên tab *Báo Cáo Vi Phạm Cộng Đồng* của `/Admin/Moderation` (hiển thị badge số chờ thực tế từ `PendingCancelCount`/`PendingReportCount` và cột ngày tạo `NgayTao`), quyết định ẩn bài/bình luận, khóa tài khoản (Giáo viên hoặc Học sinh) kèm dọn lịch/hoàn tiền dưới khóa chống deadlock, hoặc bỏ qua riêng lẻ từng báo cáo.
- **Tác nhân:** Admin (`Authorize(Roles = "Admin")`).
- **Tiền điều kiện:** Báo cáo đang ở trạng thái `ChoXuLy`.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Moderation?tab=reports`, lọc theo `Tất cả` / `ChoXuLy` / `DaXuLy` / `TuChoi`; tiêu đề 2 tab luôn hiển thị số lượng `ChoDuyet` / `ChoXuLy` thực tế (`PendingCancelCount`, `PendingReportCount`) độc lập bộ lọc.
  2. **Nhánh xác nhận vi phạm (`hideContent = true`):**
     - Với `BaiDang`: bấm *Ẩn nội dung* $\rightarrow$ đặt `DaXoaAn = true; TrangThai = false` (thông báo đính kèm link `/Student/Community` để tránh 404).
     - Với `BinhLuan`: bấm *Ẩn nội dung* $\rightarrow$ đặt `DaXoaAn = true`.
     - Với `NguoiDung`: bấm *Khóa tài khoản* $\rightarrow$ khóa tập các `BookingLock` theo thứ tự **`SortedSet<int>`** chống deadlock, đặt `TaiKhoan.TrangThai = false`, `LyDoKhoa`, đổi `ApplicationUser.SecurityStamp` (thu hồi phiên đăng nhập tức thì):
       - Nếu là **Giáo viên**: đóng toàn bộ slot `Trong` thành `DaHuy`, hủy tất cả `DatLich` chưa nghiệm thu (**ngoại trừ** phiên `DangDienRa` đã quá `endUtc` và cả 2 bên đã vào lớp), gọi `CancelAndRefundBookingForBanAsync` (`HoanTienHuyLichAsync`) hoàn **100%** học phí về ví từng học sinh và gửi thông báo.
       - Nếu là **Học sinh**: quét hủy tất cả `DatLich` tương lai còn ở trạng thái `DaDat`, gọi `CancelAndRefundBookingForBanAsync` hoàn **100%** học phí về ví học sinh, mở lại slot nếu thích hợp/ghi chú hủy và gửi thông báo tới giáo viên (`/Teacher/Schedule`).
     - Tự động đóng đồng bộ mọi báo cáo `ChoXuLy` khác cùng đối tượng (`DaXuLy`), gửi thông báo cảnh báo cho đối tượng vi phạm (link `/Student/Community` nếu bài đăng bị ẩn) và kết quả cho người báo cáo.
  3. **Nhánh bỏ qua (`hideContent = false`):** Bấm *Bỏ qua* $\rightarrow$ chỉ cập nhật **duy nhất báo cáo hiện tại** thành `TrangThai = TuChoi`, `DaXuLy = true` (không tự đóng hàng loạt báo cáo `ChoXuLy` khác cùng đối tượng), thông báo người báo cáo.
- **Dòng sự kiện phụ / Ngoại lệ:** Báo cáo đã xử lý trước đó $\rightarrow$ `409 Conflict`; cố tình khóa tài khoản Admin $\rightarrow$ `400 Bad Request`.
- **Hậu điều kiện:** Nội dung vi phạm bị ẩn hoặc tài khoản (GV/HS) bị khóa an toàn không gây treo tiền Escrow hay deadlock.

---

## E. NHÓM QUẢN TRỊ GIA SƯ 1-1 TOÀN HỆ THỐNG (ADMIN TV4 MỚI)

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC40** | Quản trị Lịch rảnh & Đặt lịch 1-1 toàn hệ thống | Admin | Quản trị |
| **UC41** | Giám sát danh sách Phiên học 1-1 & Vào `AdminRoom` chỉ đọc | Admin | Quản trị |
| **UC42** | Tra cứu Đánh giá buổi học 1-1 toàn hệ thống | Admin | Quản trị |

### UC40: Quản trị Lịch rảnh & Đặt lịch 1-1 toàn hệ thống
- **Tóm tắt:** Admin theo dõi toàn bộ `LichRanhGiaoVien` và `DatLich` của tất cả giáo viên và học sinh với bộ lọc đa tiêu chí tách trạng thái theo từng tab và hỗ trợ hiển thị cả môn học đã ẩn.
- **Tác nhân:** Admin (`Authorize(Roles = "Admin")`).
- **Tiền điều kiện:** Đã đăng nhập Admin.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Tutoring/Slots`.
  2. Chọn bộ lọc: `teacherId`, `subjectId`, `status`, `fromDate` / `toDate` (BFF tự chuyển ngày VN sang khoảng UTC `[ToVnDayStartUtc .. ToVnDayEndUtc]`). Bộ lọc trạng thái tách riêng `effectiveSlotStatus` và `effectiveBookingStatus`; JS `rebuildStatusOptions(tabKey)` tự rebuild danh sách `<select id="filterStatus">` đúng enum khi Admin chuyển tab.
  3. Nếu đang lọc theo một môn đã bị ẩn khỏi `profiles/options`, BFF tự gọi fallback `GET api/admin/academic/subjects` để vẫn hiển thị đúng tên môn và lọc `bookings` chính xác (rỗng nếu không khớp).
  4. BFF gọi song song `GET api/tutoring/schedule/admin` và `GET api/tutoring/bookings/admin`.
  5. Admin chuyển đổi giữa 2 tab *Lịch rảnh giáo viên* và *Lịch đã đặt 1-1*; từ tab Đặt lịch có thể bấm **`Giám sát phòng`** (`/Classroom/Room/{MaPhienHoc}`) hoặc *Xem phiên* (`/Admin/Tutoring/Sessions?maDatLich={id}`).
- **Dòng sự kiện phụ / Ngoại lệ:** `fromDate > toDate` $\rightarrow$ BFF hiển thị thông báo lỗi trên `_ErrorBanner`.
- **Hậu điều kiện:** Dữ liệu hiển thị chính xác theo bộ lọc từng tab (kể cả môn ẩn), không làm thay đổi trạng thái CSDL.

### UC41: Giám sát danh sách Phiên học 1-1 & Vào `AdminRoom` chỉ đọc
- **Tóm tắt:** Admin tra cứu tất cả phiên học 1-1 (bao gồm cả các ca đã hủy hoặc vắng mặt để giải quyết khiếu nại) và mở màn hình giám sát real-time `AdminRoom` tự dừng đồng bộ khi kết thúc.
- **Tác nhân:** Admin.
- **Tiền điều kiện:** Đã đăng nhập Admin.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Tutoring/Sessions`, lọc theo `maDatLich`, `status` (`ChuaDienRa`, `DangDienRa`, `DaHoanThanh`, `VangMat`), `fromDate` / `toDate` (`GET api/tutoring/sessions/admin`).
  2. Hệ thống hiển thị `GioVaoHocSinh`, `GioVaoGiaoVien`, `BatDauThucTe`, `KetThucThucTe`, trạng thái Phiên/Lịch/Hủy.
  3. Admin bấm **`Giám sát phòng`** (`GET /Classroom/Room/{id}`): `GetSessionByIdAsync` cho phép Admin đọc kể cả ca `DaHuy`. `ClassroomController.Room` render `AdminRoom.cshtml` (chỉ đọc, không gọi `/join`, gắn `data-is-terminal` khi phiên đã kết thúc).
  4. `tv4-tutoring.js` tự đồng bộ mỗi 4 giây qua `GET /Classroom/Status/{id}` và SSE `donet:notification-refresh`: cập nhật real-time badge điểm danh, tạm rời phòng, tạm mất kết nối, trạng thái hoàn thành và đồng bộ đủ `#adminActualStart`, `#adminActualEnd`, `#adminSessionNotes`, `#adminTeacherLeaveTime`, `#adminStudentLeaveTime`; lập tức **dừng polling** nếu phiên đạt trạng thái terminal (`DaHoanThanh`/`DaHuy`/`VangMat`/`data-is-terminal`) hoặc gặp lỗi terminal (`403`/`400`/`404`/`409`).
- **Dòng sự kiện phụ / Ngoại lệ:** Phiên học không tồn tại $\rightarrow$ `404` / redirect kèm thông báo lỗi; mất quyền hoặc phiên terminal khiến polling dừng ngay mà không spam request.
- **Hậu điều kiện:** Admin nắm bắt đầy đủ bằng chứng điểm danh/thời gian thực tế mà không ảnh hưởng tới luồng học của HS & GV.

### UC42: Tra cứu Đánh giá buổi học 1-1 toàn hệ thống
- **Tóm tắt:** Admin tra cứu toàn bộ đánh giá sao và nhận xét của học sinh theo từng buổi học, giáo viên hoặc khoảng số sao.
- **Tác nhân:** Admin.
- **Tiền điều kiện:** Đã đăng nhập Admin.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Tutoring/Reviews`.
  2. Lọc theo `maDatLich`, `teacherId`, `minStars` (`1..5`), `maxStars` (`1..5`) $\rightarrow$ gọi `GET api/tutoring/reviews/admin`.
  3. Hệ thống hiển thị danh sách đánh giá kèm điểm trung bình theo bộ lọc, liên kết trực tiếp mã buổi đặt `#MaDatLich` sang `/Admin/Tutoring/Sessions?maDatLich={id}`.
- **Dòng sự kiện phụ / Ngoại lệ:** `minStars > maxStars` $\rightarrow$ hiển thị lỗi validate trên giao diện.
- **Hậu điều kiện:** Giữ nguyên trạng thái CSDL; hỗ trợ kiểm soát chất lượng giảng dạy của giáo viên.
