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
   - `AddTv2Module()`: `ICombinationService`, `ICourseService`, `IAiTutorService`, `Tv2AiTutorOptions`, `HttpClient<IAiTextGenerator, Tv2GeminiTextGenerator>` (timeout 17s).
   - `AddTv3Module()`: `MissionProgressService`, `AttemptCompletion`, `Tv3Transaction`, `ExpiredDraftWorker` (`HostedService`).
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
   - `site.js` (`L6–L340`) khởi chạy: chuẩn hóa Modal (`openModal`/`closeModal` chuyển modal lên trực tiếp `<body>` để tránh lỗi backdrop z-index), `showToast()`, lazy-load `/Account/RegistrationOptions` cho popup Đăng ký, điều khiển Mascot Bé Chim Hoàng Anh 2D SVG Rigging (`oriole-body-bounce`, `mascot-waving`, `mascot-shy`, click hero chim bay tới `/Student/AiTutor`).
   - Nếu đã đăng nhập (`isAuthenticatedUser`):
     - Gọi ngay `refreshTv1Count()` (`GET /Account/NotificationCount`) và `refreshDonetWallet()` (`GET /Account/WalletBalance`), lặp kiểm tra unread mỗi 30 giây.
     - Mở `new EventSource('/Account/NotificationStream')`: `NotificationStreamController` (`L12–L46`) dùng `access_token` mở SignalR `HubConnection` tới `http://localhost:5129/hubs/notifications`. Khi Backend bắn `NotificationReceived`, `NotificationStreamController` đẩy `data: refresh\n\n` qua SSE -> trình duyệt gọi `refreshTv1Count()`, `refreshDonetWallet()`, và phát sự kiện `window.dispatchEvent(new CustomEvent('donet:notification-refresh'))` (được màn hình Phòng học 1-1 lắng nghe để sync real-time!).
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
- **Hàm chính:** `TutoringService.GetTeacherScheduleAsync(int maHoSoGiaoVien, CancellationToken ct = default)` (`TutoringService.cs:397-427`).
  - **Nhiệm vụ:** Lấy toàn bộ ca rảnh của giáo viên (cả Trống, Đã đặt, Đang học, Hoàn thành, Đã hủy) kèm tên học sinh đã đặt và danh sách môn học giáo viên được phép dạy.
  - **Input & Nguồn Input:** `maHoSoGiaoVien` từ `ICurrentUserService.GetCurrentTeacherId()` (claim `donet:teacher` trong `TutoringScheduleController.GetMySchedule` `L21-23`), gọi từ `Teacher/ScheduleController.Index()` (`L14-21`).
  - **Logic xử lý:**
    1. Truy vấn `LichRanhGiaoViens` (`AsNoTracking`) của `maHoSoGiaoVien`, include `MonHoc`, `HoSoGiaoVien.NguoiDung`, `DatLichs.HoSoHocSinh.NguoiDung`, sắp xếp `ThoiGianBatDau DESC`.
    2. Truy vấn `GiaoVien_MonHocs` có `TrangThaiDuyet == DaDuyet` -> lấy danh sách `LookupDto(MaMonHoc, TenMonHoc)` từ `MonHocs`.
    3. Map từng slot sang `SlotDto` qua `MapSlot(s, bookedStudent)`, chuẩn hóa UTC qua `AsUtc` và mã hóa `RowVersion` Base64.
  - **Output & Nơi nhận:** Trả `TeacherSchedulePageDto(Slots, ApprovedSubjects)` về `Teacher/ScheduleController.Index` -> render bảng lịch trong `Areas/Teacher/Views/Schedule/Index.cshtml` (hiển thị theo giờ VN nhờ `DisplayFormatHelper`).

#### A2. Mở modal tạo ca & JS đồng bộ Ngày/Tháng/Năm `BatDau -> KetThuc`
- **Hàm chính:** `initScheduleSlotTimeSync()` (`DONET_Academy.Web\wwwroot\js\modules\tv4-tutoring.js:662-835`).
  - **Nhiệm vụ:** Tự động điền giờ mặc định tươi mới (+30p đến +120p theo giờ VN UTC+7) khi mở `#addSlotModal`, đồng bộ `thoiGianKetThuc = thoiGianBatDau + durationMs` mỗi khi thay đổi `thoiGianBatDau` (kể cả đổi Ngày/Tháng/Năm/Giờ/Phút), bảo toàn thời lượng cũ khi sửa `#editSlotModal`, và render chuỗi preview `"Khung giờ: ..."`.
  - **Input & Nguồn Input:** Sự kiện Bootstrap `show.bs.modal` trên `#addSlotModal` / `#editSlotModal`, sự kiện `input` và `change` trên `input[name="thoiGianBatDau"]` và `input[name="thoiGianKetThuc"]` (bỏ `blur`/`keyup` để không ghi đè ngoài ý muốn).
  - **Logic xử lý:**
    1. Khi mở `#addSlotModal`: reset `durationMs = 90 phút`, nếu input có `data-auto-default-start="true"`, tính `freshStart = Date.now() + (420 + timezoneOffset)*60000 + 30m` -> set `startInput` và `endInput = freshStart + 90m`.
    2. Khi mở `#editSlotModal`: đọc `data-start-iso`, `data-end-iso` từ nút *Sửa*, cập nhật `durationMs = endDt - startDt`.
    3. Khi `startInput` phát `input`/`change`: gọi `syncEndTimeFromStart(false)` — chỉ khi giá trị thực sự đổi so với `lastStartValue`, tính `endDt = startDt + durationMs` và ghi `formatIsoLocal(endDt)` vào `endInput` (đồng bộ cả ngày/tháng/năm lẫn giờ/phút!).
    4. Khi `endInput` phát `input`/`change`: cập nhật `durationMs` nếu `endDt > startDt` và cập nhật `[data-slot-sync-preview]`.
  - **Output & Nơi nhận:** Cập nhật trực tiếp DOM giá trị `thoiGianKetThuc` và `[data-slot-sync-preview]` trước khi người dùng bấm *Lưu & Mở Ca*.

#### A3. Lưu ca mới (`CreateSlot`)
```mermaid
flowchart LR
    UI["#addSlotModal submit"] --> BFF["Teacher/ScheduleController.Create"]
    BFF --> API["POST api/tutoring/schedule<br/>TutoringScheduleController.CreateSlot"]
    API --> EL["TV1: ITeacherEligibilityService.CanTeachAsync"]
    API --> SVC["TutoringService.CreateSlotAsync"]
    SVC --> DB[("LichRanhGiaoViens")]
```
- **Hàm chính:** `TutoringService.CreateSlotAsync(int maHoSoGiaoVien, CreateSlotRequest request, CancellationToken ct = default)` (`TutoringService.cs:429-474`).
  - **Input & Nguồn Input:** `CreateSlotRequest(MaMonHoc, ThoiGianBatDau, ThoiGianKetThuc, GiaTien [50k..100M])` từ form `POST /Teacher/Schedule/Create` -> `ScheduleController.Create` (`L24-33`, gắn `DateTimeKind.Unspecified` để Backend coi là giờ VN UTC+7) -> `TutoringScheduleController.CreateSlot` (`L35-40`).
  - **Logic xử lý:**
    1. Gọi `eligibilityService.CanTeachAsync(maHoSoGiaoVien, request.MaMonHoc, ct)` (TV1: kiểm tra môn duyệt + hồ sơ GV duyệt + tài khoản `TrangThai == true`). Fail -> `403`.
    2. `NormalizeToUtc`: trừ 7 giờ nếu `DateTimeKind.Unspecified`.
    3. Kiểm tra `start > UtcNow + 10 phút` (`400`), `end > start + 29 phút` (tối thiểu 30p, `400`), `(end - start).TotalMinutes <= 480` (tối đa 8h, `400`).
    4. Kiểm tra trùng giờ (`TrangThai != DaHuy && ThoiGianBatDau < end && ThoiGianKetThuc > start`) -> trùng trả `409 Conflict`.
    5. Thêm `LichRanhGiaoVien` (`TrangThai = Trong`, `RowVersion` 8 byte nếu InMemory), `SaveChangesAsync()`.
  - **Output & Nơi nhận:** `201 Created` (`SlotDto`) -> `ScheduleController.Create` set `TempData["Success"]` và redirect về `/Teacher/Schedule`.

#### A4. Sửa ca rảnh (`UpdateSlot`)
- **Hàm chính:** `TutoringService.UpdateSlotAsync(int maHoSoGiaoVien, int maLichRanh, UpdateSlotRequest request, CancellationToken ct = default)` (`TutoringService.cs:476-554`).
  - **Input & Nguồn Input:** `id` + `UpdateSlotRequest(..., RowVersionBase64)` từ `#editSlotModal` (nạp bởi `initEditSlotModal()` trong `tv4-tutoring.js:128-145`) -> `POST /Teacher/Schedule/Update` (`ScheduleController.Update`, `L36-45`) -> `PUT api/tutoring/schedule/{id}` (`TutoringScheduleController.UpdateSlot`, `L42-47`).
  - **Logic xử lý:**
    1. Lấy `SemaphoreSlim` theo `maLichRanh` (`GetSlotLock(maLichRanh)`).
    2. Load slot -> kiểm tra tồn tại (`404`), đúng chủ GV (`403`), `TrangThai == Trong` (`409`), `CanTeachAsync` (`403`).
    3. Kiểm tra bắt buộc `RowVersionBase64` khi `slot.RowVersion` có dữ liệu (`400` nếu thiếu hoặc Base64 lỗi, `409` nếu lệch version; set `OriginalValue` trên SQL Server).
    4. Kiểm tra mốc thời gian (+10p, >=30p, <=480p -> `400`) và overlap trừ chính nó (`409`).
    5. Cập nhật `MaMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien`, `SaveChangesAsync()` (bắt `DbUpdateConcurrencyException` -> `409`).
  - **Output & Nơi nhận:** `200 OK` (`SlotDto`) -> Redirect `/Teacher/Schedule` với `TempData["Success"]` / `TempData["Error"]`.

#### A5. Xóa ca rảnh (`DeleteSlot`)
- **Hàm chính:** `TutoringService.DeleteSlotAsync(int maHoSoGiaoVien, int maLichRanh, CancellationToken ct = default)` (`TutoringService.cs:556-590`).
  - **Input & Nguồn Input:** `id` từ form nút *Xóa* (`Schedule/Index.cshtml:87-91`) -> `POST /Teacher/Schedule/Delete` (`ScheduleController.Delete`, `L48-54`) -> `DELETE api/tutoring/schedule/{id}` (`TutoringScheduleController.DeleteSlot`, `L49-54`).
  - **Logic xử lý:** Lock `GetSlotLock(maLichRanh)` -> kiểm tra tồn tại (`404`), đúng GV (`403`), chưa có `DatLich` (`409`), `TrangThai == Trong` (`409`) -> `Remove(slot)` + `SaveChangesAsync()` (bắt `DbUpdateConcurrencyException` / `DbUpdateException` -> `409`).
  - **Output & Nơi nhận:** `200 OK` (`true`) -> Redirect `/Teacher/Schedule`.

#### A6. Xem danh sách lớp 1-1 của Giáo viên
- **Hàm chính:** `TutoringService.GetMySessionsAsync(int maNguoiDung, string role, CancellationToken ct = default)` (`TutoringService.cs:891-911`).
  - **Input & Nguồn Input:** `maNguoiDung` (`donet:user`), `CurrentRole == "GiaoVien"` từ `Teacher/ClassroomsController.Index` (`L14-19`) -> `GET api/tutoring/sessions/my` (`TutoringSessionsController.GetMySessions`, `L19-21`).
  - **Logic xử lý:** Truy vấn `PhienHoc1V1s` (`DatLich.TrangThai != DaHuy` và `HoSoGiaoVien.MaNguoiDung == maNguoiDung`), sắp xếp `ThoiGianBatDau DESC`, lấy `GetActiveCommissionRateAsync` -> map `SessionDto`.
  - **Output & Nơi nhận:** Trả `List<SessionDto>` về `Teacher/Views/Classrooms/Index.cshtml` (hiển thị nút *Mở phòng học 1-1*, *Hủy buổi dạy (Hoàn 100%)*, và *Hoàn thành & Nhận tiền* khi đủ 96% thời lượng + đã vào lớp + không rời phòng + không chờ duyệt hủy).

#### A7. Giáo viên hủy ca đã có Học sinh đặt (hoàn 100% bất kể thời gian)
```mermaid
flowchart LR
    UI1["Teacher/Classrooms/Index<br/>#cancelTeacherModal"] --> BFF1["Teacher/ClassroomsController.RequestCancel"]
    UI2["TeacherRoom.cshtml<br/>#cancelTeacherRoomModal"] --> BFF2["ClassroomController.CancelByTeacher"]
    BFF1 --> API["POST api/tutoring/cancellations<br/>TutoringCancellationsController.RequestCancellation"]
    BFF2 --> API
    API --> SVC["CancellationService.RequestCancellationAsync"]
    SVC --> DB[("YeuCauHuyBuoi (ChoDuyet, 100%)")]
    SVC --> NTF["TV1: SafeNotifyAsync -> HS & Tất cả Admin"]
```
- **Hàm chính:** `CancellationService.RequestCancellationAsync(...)` (`CancellationService.cs:169-334`), gọi qua `Teacher/ClassroomsController.RequestCancel` (`L36-43`) hoặc `ClassroomController.CancelByTeacher` (`L219-234`).
  - **Input & Nguồn Input:** `CreateCancellationRequest(MaDatLich, LyDoHuy)` từ `#cancelTeacherModal` (`initTeacherCancelModal`, `tv4-tutoring.js:162-187`) hoặc `#cancelTeacherRoomModal` (form có `data-bypass-leave-guard="true"`).
  - **Logic xử lý:**
    1. Kiểm tra `LyDoHuy.Length >= 5` (`400`), tìm `DatLich` (`404`), xác nhận GV thuộc lịch (`403`), chưa `HoanThanh`/`DaHuy`/`DaHoanThanhNghiemThu` (`400`).
    2. Nếu đang có `YeuCauHuyBuoi` ở `ChoDuyet`/`DaDuyet` -> `409` (nếu bản cũ bị `TuChoi` thì cho phép ghi đè tái sử dụng!).
    3. Với GV (`isTeacher && role != Admin`): cho phép gửi hủy bất kỳ lúc nào trước `slotEnd <= now` (`400` nếu buổi học đã kết thúc giờ lịch).
    4. Đặt `isTeacherOrAdmin = true` -> `dungHan = true`, `tiLeHoan = 1.0`, `refundAmount = booking.GiaTien` (**hoàn 100% bất kể thời gian**).
    5. Lưu `YeuCauHuyBuoi` ở trạng thái **`ChoDuyet`** (chờ Admin duyệt theo UML).
    6. Gửi `SafeNotifyAsync` tới Học sinh và tất cả Admin.
  - **Output & Nơi nhận:** `201 Created` (`CancellationDto`) -> Redirect về `/Teacher/Classrooms` với thông báo chờ Admin duyệt.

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
- **Hàm chính:** `TutoringService.GetApprovedTutorsAsync(int? maMonHoc, string? search, decimal? maxPrice, CancellationToken ct)` (`TutoringService.cs:297-395`), gọi từ `Student/TutorsController.Index` (`L15-49`) qua `TutoringScheduleController.GetTutors` (`L13-19`).
  - **Input & Nguồn Input:** Query params `maMonHoc`, `search`, `maxPrice` từ form `GET /Student/Tutors`; bấm nút **Xóa** (`<a href="/Student/Tutors">`) gửi request không có query string để reset toàn bộ bộ lọc.
  - **Logic xử lý:**
    1. Lấy `HoSoGiaoViens` đã duyệt (`TrangThaiDuyet == DaDuyet`) và `TaiKhoan.TrangThai == true`, include `LichRanhGiaoViens` thỏa `TrangThai == Trong && ThoiGianBatDau > now`.
    2. Lọc theo `maMonHoc` (GV phải có môn đó ở `GiaoVien_MonHocs` trạng thái `DaDuyet`).
    3. Lọc theo `search` (khớp `HoTen`, `GioiThieu`, hoặc tên môn đã duyệt).
    4. Lọc `availableSlots` theo `maMonHoc` và `GiaTien <= maxPrice`. Nếu có `maxPrice` mà `availableSlots.Count == 0` VÀ không có môn phù hợp nào có `GiaTienMoiGio <= maxPrice` -> loại GV khỏi danh sách.
    5. Tính `reviewCount` từ `DanhGias`; nếu `reviewCount == 0` gán `DanhGiaTB = 0.0` (UI hiện `"Chưa có đánh giá"`). Sắp xếp ưu tiên GV có đánh giá -> `DanhGiaTB DESC` -> `TongDanhGia DESC` -> `SoNamKinhNghiem DESC`.
  - **Output & Nơi nhận:** `200 OK` (`List<TutorListItemDto>`) -> render thẻ gia sư & tối đa 4 ca rảnh sắp tới trên `Student/Views/Tutors/Index.cshtml`.

#### B2. Theo dõi / Bỏ theo dõi Giáo viên
- **Hàm chính:** `ProfilesController.Follow(int teacherId)` (`L107-116`) & `ProfilesController.Unfollow(int teacherId)` (`L117-123`) thuộc module TV1, gọi từ `Student/TutorsController.ToggleFollow(int teacherId, bool currentlyFollowing)` (`TutorsController.cs:102-115`).
  - **Input & Nguồn Input:** Form `POST /Student/Tutors/ToggleFollow` (`teacherId`, `currentlyFollowing`) trên card gia sư trong `Student/Tutors/Index.cshtml:124-131`.
  - **Logic xử lý:**
    - Nếu `currentlyFollowing == true` -> `DELETE api/profiles/following/{teacherId}` -> xóa bản ghi `TheoDoi(MaHoSoHocSinh, teacherId)`.
    - Nếu `false` -> `PUT api/profiles/following/{teacherId}` -> kiểm tra GV đã duyệt & hoạt động (`404`), nếu chưa có trong `TheoDois` thì thêm mới (`204 NoContent`, bắt `DbUpdateException` -> `409`).
  - **Output & Nơi nhận:** Redirect `/Student/Tutors` với `TempData["Success"]` và nút đổi giữa `+ Theo dõi` / `Đang theo dõi ✓`.

#### B3. Mở trang xác nhận đặt ca (`Book`)
- **Hàm chính:** `TutoringService.GetSlotForBookingAsync(int maLichRanh, CancellationToken ct)` (`TutoringService.cs:592-616`), gọi qua `Student/TutorsController.Book(int id)` (`L51-60`) -> `GET api/tutoring/bookings/slot/{slotId}` (`TutoringBookingsController.GetSlotForBooking`, `L33-38`).
  - **Logic xử lý:** Tìm `LichRanhGiaoVien` (`404` nếu không thấy), kiểm tra `TrangThai == Trong` (`409` nếu đã đặt/đóng), nạp `ChinhSachHuy` đang hiệu lực (`TrangThai == true`) mới nhất (fallback 48h / 100%).
  - **Output & Nơi nhận:** `BookingConfirmDto(Slot, Policy)` (kèm `RowVersionBase64`) -> render `Areas/Student/Views/Tutors/Book.cshtml`.

#### B4. Xác nhận đặt lịch & Giữ học phí Escrow (`RowVersion`)
```mermaid
flowchart TD
    UI["Book.cshtml: Submit ConfirmBook<br/>(data-donet-submit-once)"] --> BFF["Student/TutorsController.ConfirmBook"]
    BFF --> API["POST api/tutoring/bookings<br/>TutoringBookingsController.BookSlot"]
    API --> SVC["TutoringService.BookSlotAsync"]
    SVC --> LOCK["GetSlotLock(MaLichRanh).WaitAsync"]
    LOCK --> CHK["Check Self-booking (400), Trong (409),<br/>Past (400), StudentOverlap (409), CanTeach (400), RowVersion (400/409)"]
    CHK --> TX["BeginTransaction (SQL Server)"]
    TX --> DB1["1. Slot.TrangThai = DaDat<br/>2. Tạo DatLich (MaChinhSachHuy, GiaTien, DaDat)"]
    DB1 --> TV5["3. TV5: WalletService.TamGiuTienDatLichAsync<br/>(Lock ViTien: KhaDung -= P, DongBang += P, KhoanTamGiu, GiaoDichVi)"]
    TV5 -->|Fail| RB["Rollback TX / RollbackInMemoryBookingAsync -> 400"]
    TV5 -->|OK| DB2["4. Tạo PhienHoc1V1 (MaPhong='DONET-{id}-{hex}', ChuaDienRa)<br/>Cập nhật LinkPhongHoc='/Classroom/Room/{id}' -> Commit"]
    DB2 --> NTF["5. TV1: SafeNotifyAsync -> HS & GV"]
```
- **Hàm chính:** `TutoringService.BookSlotAsync(int maHoSoHocSinh, CreateBookingRequest request, CancellationToken ct)` (`TutoringService.cs:618-791`) kết hợp `WalletService.TamGiuTienDatLichAsync(...)` (`WalletService.cs:282-352`).
  - **Input & Nguồn Input:** `CreateBookingRequest(MaLichRanh, RowVersionBase64)` từ `Book.cshtml` (`L52-62`) -> `TutorsController.ConfirmBook` (`L62-74`) -> `TutoringBookingsController.BookSlot` (`L40-45`, lấy `maHoSoHocSinh` từ `donet:student`).
  - **Logic xử lý:**
    1. Lấy `SemaphoreSlim` theo `MaLichRanh` (`GetSlotLock`).
    2. Kiểm tra HS (`404`), slot (`404`), **chặn tự đặt lịch chính mình** (`slot.HoSoGiaoVien.MaNguoiDung == student.MaNguoiDung` -> `400`), slot `TrangThai == Trong` và chưa có `DatLich` (`409`), chưa qua `ThoiGianBatDau` (`400`).
    3. **Chặn trùng giờ HS (`L647-654`):** Kiểm tra `DatLichs` khác của HS (`TrangThai != DaHuy`) không giao nhau thời gian (`409`).
    4. `eligibilityService.CanTeachAsync` (`400`), kiểm tra bắt buộc `RowVersionBase64` nếu bản ghi có `RowVersion` (`400` nếu thiếu/lỗi, `409` nếu lệch, set `OriginalValue` trên SQL Server).
    5. Mở Transaction: đổi `slot.TrangThai = DaDat`, chốt `MaChinhSachHuy` đang hiệu lực vào `DatLich`, `SaveChangesAsync()`.
    6. Gọi `walletService.TamGiuTienDatLichAsync` (khóa `ViTien` bằng `SemaphoreSlim`, dùng chung transaction hiện có): trừ `SoDuKhaDung`, cộng `SoDuDongBang`, tạo `KhoanTamGiu(DaGiaiPhong=false)` và `GiaoDichVi(TamGiuDatLich)`. Nếu fail (không đủ số dư...) -> `Rollback` (hoặc `RollbackInMemoryBookingAsync` `L793-865` xóa `DatLich`, `KhoanTamGiu`, `GiaoDichVi` và trả `slot.TrangThai = Trong`) -> `400`.
    7. Sinh `MaPhong = $"DONET-{datLich.MaDatLich}-{6_HEX}"`, tạo `PhienHoc1V1` (`ChuaDienRa`), cập nhật `LinkPhongHoc = $"/Classroom/Room/{session.MaPhienHoc}"`, commit. Bắt `DbUpdateConcurrencyException`/`DbUpdateException` -> `409`.
    8. Gửi `SafeNotifyAsync` tới HS và GV.
  - **Output & Nơi nhận:** `201 Created` (`BookingDto`) -> `ConfirmBook` redirect `/Student/Tutors?tab=bookings`.

#### B5. Xem tab "Lịch học 1-1 của tôi"
- **Hàm chính:** `TutoringService.GetMyBookingsAsync(int maNguoiDung, string role, CancellationToken ct)` (`TutoringService.cs:867-889`).
  - **Input & Nguồn Input:** `maNguoiDung`, `CurrentRole` từ `TutorsController.Index` (`L24`) -> `GET api/tutoring/bookings/my` (`TutoringBookingsController.GetMyBookings`, `L19-21`).
  - **Logic xử lý:** Lọc `DatLichs` theo `HoSoHocSinh.MaNguoiDung == maNguoiDung` (hoặc GV nếu role Teacher; trả `[]` nếu Admin), sắp xếp `ThoiGianDat DESC`, map `BookingDto` (kèm thông tin `PhienHoc1V1`, `YeuCauHuyBuoi`, `DanhGia`, `SoGioBaoTruocHuy`, `TiLeHoanDungHan`).
  - **Output & Nơi nhận:** `ViewBag.MyBookings` trên `Student/Views/Tutors/Index.cshtml` (Tab 2) hiển thị nút *Vào phòng học*, *Yêu cầu hủy*, *Đánh giá buổi học*.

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
    JOIN -->|400/403/409 (ví dụ chờ duyệt hủy / quá hạn)| VErr["ViewData['JoinFailed']=true -> Render lỗi trên Room"]
    JOIN -->|200 OK| VLive["isActiveInRoom=true -> Render Jitsi iframe + LeaveGuard + RealtimeSync"]
```
- **Hàm chính:** `ClassroomController.Room(int id)` (`ClassroomController.cs:16-100`) & `TutoringService.GetSessionByIdAsync(...)` (`TutoringService.cs:1043-1072`).
  - **Logic & Quy tắc mở cửa:**
    1. Gọi `GET api/tutoring/sessions/{id}`: kiểm tra người dùng có thuộc phiên học hoặc là `Admin` (`403`). Nếu `DatLich.TrangThai == DaHuy` và `role != Admin` -> `400` kèm lý do hủy/vắng mặt -> chuyển hướng về danh sách lịch.
    2. **Admin thuần (`isAdmin && !isTeacher && !isStudent`):** Trả ngay `AdminRoom.cshtml`, tuyệt đối không gọi `/join`.
    3. **HS/GV:** Nếu `DaHoanThanhNghiemThu == true` hoặc chính user đang ở trạng thái `HocSinhDaRoiPhong`/`GiaoVienDaRoiPhong == true`, KHÔNG gọi `/join`, render thẳng màn hình Hoàn thành hoặc màn hình Vàng "Tạm rời phòng".
    4. **Điều kiện mở cửa 15 phút trước giờ học:** Nếu `DateTime.UtcNow < ThoiGianBatDau.AddMinutes(-15)`, Web không gọi `/join`, render màn hình `"Chưa đến giờ mở lớp/phòng"`, đồng thời JS (`initClassroomRealtimeSync`, `tv4-tutoring.js:368-390`) đặt timer tự `window.location.replace('/Classroom/Room/' + sessionId)` khi chạm mốc `openJoinUtc + 2s` (tối đa 2 lần thử dùng `sessionStorage['donet:open-reload:{id}']` để tránh vòng lặp reload khi lệch đồng hồ client).
    5. Khi đã vào cửa sổ `>= ThoiGianBatDau - 15m`, Web gọi `POST api/tutoring/sessions/{id}/join`. Nếu API trả `409` (ví dụ đang có `YeuCauHuyBuoi == ChoDuyet`, hoặc vừa bị chốt vắng mặt 15p/rời phòng quá hạn) -> Web gọi lại `GET` để đồng bộ dữ liệu mới nhất, gắn `ViewData["JoinFailed"] = true` và render thẻ lỗi (KHÔNG bật Jitsi, KHÔNG gắn `data-classroom-active`).

#### C2. Vào phòng lần đầu -> Nhúng Jitsi + Điểm danh + Nút "Mở tab Jitsi toàn màn hình"
- **Hàm chính:** `TutoringService.JoinSessionAsync(int maNguoiDung, string role, int maPhienHoc, CancellationToken ct)` (`TutoringService.cs:1074-1240`).
  - **Logic xử lý:**
    1. Lock `GetSessionLock(maPhienHoc)`.
    2. Kiểm tra tồn tại (`404`), chưa `DaHuy` (`400`), thuộc buổi học (`403`), chặn Admin thuần (`403`), **chặn khi có yêu cầu hủy `ChoDuyet` (`409`)**.
    3. Nếu `DaHoanThanhNghiemThu == true` -> trả `200 OK` (chế độ xem lại).
    4. Kiểm tra cửa sổ thời gian: từ `ThoiGianBatDau - 15 phút` (`400`) đến `ThoiGianKetThuc + 2 giờ` (`400`).
    5. Chạy `TryPromoteExpiredUnloadAsync(session, now, ct)` và `EvaluateInitial15MinNoShowForSessionAsync(session, now, ct)` — nếu quá 15p đầu giờ mà vi phạm vắng mặt vừa bị chốt -> trả `409`.
    6. Nếu là lần đầu vào phòng: gán `GioVaoHocSinh = now` (nếu HS) hoặc `GioVaoGiaoVien = now` (nếu GV), `ThoiGianVaoThucTe ??= now`.
    7. Cập nhật đồng bộ 3 bảng: `PhienHoc1V1.TrangThai = DangDienRa`, `DatLich.TrangThai = DangDienRa`, `LichRanhGiaoVien.TrangThai = DangHoc`.
    8. Gửi `SafeNotifyAsync` cho đối phương (`"Học sinh đã vào phòng học 1-1"` / `"Giáo viên đã vào phòng dạy 1-1"`).
  - **UI Render (`StudentRoom.cshtml:9-12, 58-65, 240-247` & `TeacherRoom.cshtml:18-21, 67-74, 154-161`):**
    - Sinh `safeRoomSlug = Regex.Replace(MaPhong, @"[^a-zA-Z0-9\-]", "")`, `jitsiBaseUrl = "https://meet.jit.si/DONET-Academy-" + safeRoomSlug`, nhúng `<iframe id="donetJitsiFrame" src="@jitsiEmbedUrl" allow="camera; microphone; fullscreen; display-capture; autoplay; clipboard-write">`.
    - Hiển thị nút **`Mở tab Jitsi toàn màn hình`** (`<a href="@jitsiBaseUrl" target="_blank" rel="noopener noreferrer">`). Lưu ý trong `initActiveClassroomLeaveGuard` (`tv4-tutoring.js:278`), thẻ `<a>` có `target="_blank"` được **miễn trừ khỏi LeaveGuard** nên mở tab Jitsi toàn màn hình KHÔNG làm kích hoạt rời phòng!

#### C3. Ẩn nút "Quay lại" khi đang trong phòng & Bắt mọi hành vi rời trang (`click` / `submit` / `pagehide`)
- **UI View (`StudentRoom.cshtml:48-51`, `TeacherRoom.cshtml:57-60`):**
  - `@if (!isActiveInRoom)` mới render `<a href="/Student/Tutors?tab=bookings">← Quay lại lịch học 1-1</a>` (hoặc `/Teacher/Classrooms`). Khi đang học (`isActiveInRoom == true`), link quay lại bị **ẩn hoàn toàn**.
- **JS LeaveGuard (`initActiveClassroomLeaveGuard()`, `tv4-tutoring.js:189-338`):**
  - Kích hoạt khi DOM có `[data-classroom-active="true"]` và `data-leave-beacon-url`.
  - **Click bất kỳ thẻ `<a>` khác trên giao diện (`L269-307`):** Bỏ qua nếu không phải chuột trái hoặc giữ Ctrl/Shift/Meta/Alt, hoặc `href` là `#` / `javascript:` / `target="_blank"` / `data-bs-toggle`, hoặc trùng chính URL phòng hiện tại (trừ hash). Còn lại (bấm logo, navbar, menu Ví, Thông báo...): `e.preventDefault()`, bật `__donetBypassLeaveGuard = true`, gọi `sendLeaveFetch('explicit')` (`POST /Classroom/LeaveBeacon/{id}?mode=explicit`, đợi tối đa 500ms), rồi mới chuyển `window.location.href = anchor.href`.
  - **Submit bất kỳ `<form>` khác (`L309-327`):** Nếu form **không** có attribute `data-bypass-leave-guard` và không `target="_blank"`: `e.preventDefault()`, gọi `sendLeaveFetch('explicit')`, rồi gọi `HTMLFormElement.prototype.submit.call(form)`. *(Các form có `data-bypass-leave-guard="true"` gồm: `#studentLeaveForm`, `#teacherLeaveForm`, `#teacherCompleteForm`, `#cancelTeacherRoomForm`, `#studentRejoinForm`, `#teacherRejoinForm`, và form `/Account/Logout` trong `_Layout.cshtml:260`)*.
  - **Sự kiện `pagehide` (`L329-337`):** *(Lưu ý: code dùng `pagehide` chuẩn trình duyệt hiện đại, không dùng `beforeunload`)*. Nếu chưa bị bypass, set `__donetBypassLeaveGuard = true` và gửi `navigator.sendBeacon("/Classroom/LeaveBeacon/{id}?mode=unload", formData)`.

#### C4. Sự kiện Chrome Reload (`F5` / `Ctrl+R`) — Cơ chế 6s Grace Window + `KeepAlive`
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
    Web->>BE: LeaveSessionAsync(isExplicitExit=false)<br/>-> Ghi tạm [SYS:HS_UNLOAD=timestamp] (CHƯA phải ROI!)
    Web->>BE: GET /api/tutoring/sessions/{id} -> HocSinhDaRoiPhong = false
    Web->>BE: POST /join -> 200 OK
    Web-->>User: Render lại màn hình ĐANG TRONG PHÒNG (Jitsi + UI đồng bộ)
    Note over JS,BE: Ngay khi DOMContentLoaded (và khi pageshow BFCache + mỗi 45s):
    JS->>Web: POST /Classroom/KeepAlive/{id} (keepalive: true)
    Web->>BE: POST /api/tutoring/sessions/{id}/keep-alive -> KeepAliveSessionAsync
    BE->>BE: Xóa sạch [SYS:HS_UNLOAD] / [SYS:GV_UNLOAD] (không xóa _ROI thật)
    Note over JS,BE: Trong 6 giây đầu (Grace Window), MapSession giữ TamMatKetNoi = false -> Đối phương không bị nháy cảnh báo!
```
- **Các hàm phối hợp:**
  - `TutoringService.LeaveSessionAsync(..., isExplicitExit: false)` (`L1274-1287`, `L1312-1325`): Khi `mode=unload`, chỉ ghi tag `[SYS:HS_UNLOAD=utc]` hoặc `[SYS:GV_UNLOAD=utc]` (nếu chưa có `LeaveUtc`/`UnloadUtc` và `now < ThoiGianKetThuc`). Không gửi thông báo rời phòng ngay.
  - `MapSession` (`L242-247`): `HocSinhTamMatKetNoi = !StudentLeaveUtc.HasValue && StudentUnloadUtc.HasValue && (now - StudentUnloadUtc.Value).TotalSeconds >= 6` (tương tự cho GV) -> **Grace Window 6 giây**.
  - `initActiveClassroomLeaveGuard` (`tv4-tutoring.js:224-245`): Gọi `sendKeepAlive()` **ngay lập tức** khi trang load xong, lặp mỗi **45 giây**, và gọi lại khi `pageshow` (`event.persisted` BFCache).
  - `ClassroomController.KeepAlive(id)` (`L181-188`) -> `TutoringSessionsController.KeepAliveSession` (`L56-61`) -> `TutoringService.KeepAliveSessionAsync` (`L1352-1391`): Xóa `StudentUnloadUtc` / `TeacherUnloadUtc` (nếu chưa bị tính `LeaveUtc`/`Absent`). Nhờ vậy, bấm F5/Reload bao nhiêu lần cũng giữ nguyên phiên học mượt mà!

#### C5. Nút "Rời khỏi phòng học" (HS) / "Tạm rời phòng dạy" (GV) & Đồng bộ Real-time sang đối phương
- **Hàm chính:** `ClassroomController.Leave(int id)` (`L151-169`) -> `POST api/tutoring/sessions/{id}/leave?mode=explicit` -> `TutoringService.LeaveSessionAsync(..., isExplicitExit: true)` (`L1242-1350`).
  - **Logic Backend:**
    - Kiểm tra HS/GV thuộc buổi học và không kiêm cả 2 vai trò (`403`), chưa nghiệm thu (`409`), chưa `DaHuy` (`400`), đã điểm danh (`GioVaoHocSinh != null` hoặc `GioVaoGiaoVien != null`, nếu chưa -> `400`).
    - Ghi `[SYS:HS_ROI=now]` (HS) hoặc `[SYS:GV_ROI=now]` (GV), đồng thời xóa `UnloadUtc`.
    - Gửi `SafeNotifyAsync` tới đối phương:
      - HS rời: báo GV quy tắc **15 phút** (nếu HS không quay lại -> tự đóng ca & trả học phí cho GV).
      - GV rời: báo HS quy tắc **30 phút** (nếu GV không quay lại -> hoàn 100% nếu trước 50% thời lượng, hoàn 60% nếu từ 50% trở đi).
  - **Render phía người rời:** `Leave` redirect về `/Classroom/Room/{id}` -> hiển thị màn hình Vàng "Tạm rời phòng", đồng hồ đếm ngược 1s (`#studentLeaveCountdown` 15:00 hoặc `#teacherLeaveCountdown` 30:00) + nút *Vào lại phòng*.
  - **Đồng bộ Real-time phía đối phương (`initClassroomRealtimeSync()`, `tv4-tutoring.js:340-660`):**
    1. Backend gửi `SafeNotifyAsync` -> `NotificationService` đẩy SignalR `NotificationReceived` -> `NotificationStreamController` bắn SSE `data: refresh` -> `_Layout.cshtml` phát sự kiện `donet:notification-refresh`.
    2. `initClassroomRealtimeSync` lắng nghe `donet:notification-refresh` + `donet:room-force-sync` **VÀ** chạy polling dự phòng mỗi **4 giây** tới `GET /Classroom/Status/{id}` (`ClassroomController.Status`, `L102-149`, chỉ đọc không gọi `/join`).
    3. Cập nhật DOM ngay lập tức: đổi badge `#studentAttendanceBadge` / `#teacherAttendanceBadge` thành `"Tạm rời phòng"` (hoặc `"Tạm mất kết nối"` nếu là `UNLOAD >= 6s`), hiện `#partnerLiveStatusBanner` kèm bộ đếm ngược **1 giây/lần** (`startPartnerCountdown()`, `L435-459`: `15:00` nếu HS rời / `30:00` nếu GV rời). Khi đếm ngược về `00:00`, tự bắn `syncStatus()` sau 1 giây để chuyển trang nếu ca đã đóng!

#### C6. Nút "Vào lại phòng học" / "Vào lại phòng dạy" (`Reconnect`)
- **Hàm chính:** `ClassroomController.Rejoin(int id)` (`L190-202`) -> `POST api/tutoring/sessions/{id}/join` -> `TutoringService.JoinSessionAsync(...)` (`L1131-1234`).
  - **Logic xử lý:**
    1. **Nếu là GV (`L1131-1159`):** Nếu đang có `TeacherLeaveUtc` và rời trước `ThoiGianKetThuc` và `(now - TeacherLeaveUtc) >= 30 phút` -> gọi ngay `AutoRefundTeacherLeaveViolationAsync` chốt vi phạm & trả **`409 Conflict`**. Ngược lại (còn trong 30p) -> xóa sạch `TeacherLeaveUtc`, `TeacherUnloadUtc`, `TeacherAbsent`, đặt `hadSignificantLeave = true`.
    2. **Nếu là HS (`L1161-1194`):** Nếu đang có `StudentLeaveUtc` và `(now - StudentLeaveUtc) >= 15 phút` và GV đã vào chưa rời phòng -> gọi ngay `CompleteSessionInternalAsync` chốt ca & trả **`409 Conflict`**. Ngược lại (còn trong 15p) -> xóa sạch `StudentLeaveUtc`, `StudentUnloadUtc`, `StudentAbsent`, đặt `hadSignificantLeave = true`.
    3. Nếu `hadSignificantLeave == true`: gửi `SafeNotifyAsync` báo đối phương (`"Học sinh đã quay lại phòng học 1-1"` / `"Giáo viên đã quay lại phòng dạy 1-1"`) -> kích hoạt SSE + polling bên kia ẩn `#partnerLiveStatusBanner` và đổi badge lại thành `"Đã vào ..."`!

#### C7. Rule 4: Đóng trình duyệt > 10 phút không mở lại HOẶC bấm Đăng xuất
1. **Nhánh Đóng trình duyệt > 10 phút (`Pass 0` — `TryPromoteExpiredUnloadAsync`, `TutoringService.cs:1641-1676 & 1886-1952`):**
   - Khi đóng tab/trình duyệt, `pagehide` đã gửi `LeaveBeacon?mode=unload` ghi `[SYS:HS_UNLOAD=t0]` / `[SYS:GV_UNLOAD=t0]`.
   - Worker `SessionAutoCompletionService` quét mỗi **15 giây**:
     - Nếu `t0 >= slot.ThoiGianKetThuc` (đóng tab sau khi đã hết giờ học): **CHỈ xóa `UNLOAD`**, tuyệt đối KHÔNG gắn `ABSENT`/`ROI` (chống phạt oan GV dạy xong quên bấm Kết thúc!).
     - Nếu `t0 < slot.ThoiGianKetThuc` và `(now - t0).TotalMinutes >= 10`: xóa `UNLOAD`, bật **`StudentAbsent = true` / `TeacherAbsent = true`**, và gán **`StudentLeaveUtc = t0` / `TeacherLeaveUtc = t0`** (giữ nguyên mốc đóng tab gốc `t0` để tính đúng mốc 15p/30p và mốc 50% thời lượng!), gửi `SafeNotifyAsync` cho đối phương.
2. **Nhánh Bấm Đăng xuất (`_Layout.cshtml:260` -> `AccountController.Logout` -> `AuthController.Logout` -> `HandleUserLoggedOutAsync`, `TutoringService.cs:1393-1498`):**
   - Form `/Account/Logout` gắn `data-bypass-leave-guard="true"` nên không gửi trùng `LeaveBeacon`.
   - `AccountController.Logout` (`L147-152`) gọi `POST api/auth/logout` -> `AuthController.Logout` (`L84-103`) bọc `try/catch` gọi `tutoring.HandleUserLoggedOutAsync(person.MaNguoiDung, ct)` rồi `UpdateSecurityStampAsync(user)` thu hồi toàn bộ Bearer token.
   - `HandleUserLoggedOutAsync`: Chỉ quét các phiên chưa hoàn thành, trong cửa sổ `ThoiGianBatDau <= now + 15m` và **`ThoiGianKetThuc > now`** (không phạt các ca đã hết giờ). Nếu user đã điểm danh vào phòng hoặc đang có `UnloadUtc` -> đặt ngay `StudentAbsent = true, StudentLeaveUtc ??= checkNow` (hoặc `TeacherAbsent = true, TeacherLeaveUtc ??= checkNow`), xóa `UnloadUtc`, và gửi `SafeNotifyAsync` báo đối phương!

#### C8. Vắng mặt đầu giờ sau 15 phút từ `ThoiGianBatDau` (3 Trường hợp)
```mermaid
flowchart TD
    T["Mốc now >= ThoiGianBatDau + 15 phút<br/>(Pass 1 Worker mỗi 15s hoặc JoinSessionAsync)"] --> CHK{"Cả 2 đã từng vào<br/>và chưa bị ABSENT?"}
    CHK -->|Có cả 2| OK["Ghi [SYS:STARTED_OK=1]<br/>Ca học tiếp tục bình thường"]
    CHK -->|Chưa đủ| SW{"Kiểm tra studentPresent & teacherPresent"}
    SW -->|"TH1: HS có, GV vắng"| TH1["AutoRefundNoShowSessionAsync(bothAbsent: false)<br/>YeuCauHuyBuoi(DaDuyet, 100%) -> HoanTienHuyLichAsync<br/>DatLich=DaHuy, LichRanh=DaHuy, PhienHoc=VangMat"]
    SW -->|"TH2: GV có, HS vắng"| TH2["CompleteSessionInternalAsync<br/>QuyetToanBuoiHocAsync (Chia tiền GV/Sàn)<br/>DatLich=HoanThanh, LichRanh=HoanThanh, PhienHoc=DaHoanThanh"]
    SW -->|"TH3: Cả 2 cùng vắng"| TH3["AutoRefundNoShowSessionAsync(bothAbsent: true)<br/>Hoàn 100% HS với lý do 'Cả GV và HS không vào đúng giờ'<br/>DatLich=DaHuy, LichRanh=DaHuy, PhienHoc=VangMat"]
```
- **Hàm chính:** `TutoringService.EvaluateInitial15MinNoShowForSessionAsync` (`L1954-2005`) & `AutoRefundNoShowSessionAsync` (`L2007-2180`).
  - `studentPresent = GioVaoHocSinh.HasValue && !state.StudentAbsent`
  - `teacherPresent = GioVaoGiaoVien.HasValue && !state.TeacherAbsent`
  - **TH1 (HS chờ, GV vắng):** Hoàn **100%** học phí về ví HS (`HoanTienHuyLichAsync`), tạo `YeuCauHuyBuoi` (`DaDuyet`, `NguoiDuyet = null`), `HoanTien`, `GiaoDichVi`, `PhienHoc = VangMat`, `DatLich = DaHuy`, `LichRanh = DaHuy`. Gửi thông báo HS & GV.
  - **TH2 (GV chờ, HS vắng):** Gọi `CompleteSessionInternalAsync` -> `QuyetToanBuoiHocAsync` chia tiền theo `ChinhSachHoaHong` (ví GV + `PhanChiaDoanhThu`), `PhienHoc = DaHoanThanh`, `DatLich = HoanThanh`. *(Lưu ý: nhờ check `GioVaoHocSinh != null` trong `CreateReviewAsync`, HS vắng ở TH2 bị chặn không cho đánh giá sao!)*.
  - **TH3 (Cả 2 vắng):** Gọi `AutoRefundNoShowSessionAsync(bothAbsent: true)` -> hoàn **100%** về ví HS với lý do riêng `"Cả giáo viên và học sinh đều không vào phòng học đúng giờ."`, không đổ lỗi riêng GV, thông báo cả 2 bên.

#### C9. Rời phòng quá hạn: HS >= 15 phút vs GV >= 30 phút
1. **HS rời phòng >= 15 phút (`Pass 1B`, `TutoringService.cs:1762-1823`):**
   - Điều kiện: `GioVaoGiaoVien != null`, `GioVaoHocSinh != null`, có `[SYS:HS_ROI=...]`, **không** có `[SYS:GV_ROI=...]`, `(now - StudentLeaveUtc).TotalMinutes >= 15`.
   - Hành động: Gọi `CompleteSessionInternalAsync` (`"Tự động kết thúc do học sinh rời phòng quá 15 phút."`) -> quyết toán `QuyetToanBuoiHocAsync` cho GV & Sàn, `DatLich = HoanThanh`, `PhienHoc = DaHoanThanh`.
2. **GV rời phòng >= 30 phút (`Pass 1A`, `L1719-1760` & `AutoRefundTeacherLeaveViolationAsync`, `L2182-2350`):**
   - Điều kiện: `GioVaoGiaoVien != null`, có `[SYS:GV_ROI=...]`, `(now - TeacherLeaveUtc).TotalMinutes >= 30`, và **`AsUtc(TeacherLeaveUtc) < AsUtc(slot.ThoiGianKetThuc)`** (rời trước khi hết giờ lịch). Tái kiểm tra `ParseTeacherLeaveTime` sau khi load DB để chống race condition với Rejoin.
   - **Phân biệt mốc 50% thời lượng (`L2215-2225`):**
     - Tính `halfTime = ThoiGianBatDau + (ThoiGianKetThuc - ThoiGianBatDau) / 2`.
     - **Nếu `gvLeftUtc < halfTime` (rời trước 50% thời lượng):** `refundAmount = booking.GiaTien` (**Hoàn 100%** học phí về ví HS qua `HoanTienHuyLichAsync`).
     - **Nếu `gvLeftUtc >= halfTime` (rời từ 50% thời lượng trở đi):** `refundAmount = Math.Round(booking.GiaTien * 0.60m, 0)` (**Hoàn 60%** về ví HS, và `WalletService.HoanTienHuyLichAsync` `L456-592` tự động giải phóng toàn bộ `KhoanTamGiu` rồi **tất toán 40% còn lại** cho GV & Sàn theo `ChinhSachHoaHong` hiện hành — ghi `HoanTien`, `PhanChiaDoanhThu`, `GiaoDichVi` cho cả HS & GV!).
   - Đóng ca: `YeuCauHuyBuoi = DaDuyet` (`NguoiDuyet = null`), `DatLich = DaHuy`, `LichRanh = DaHuy`, `PhienHoc = VangMat`, thông báo cho HS & GV.

#### C10. Nút "Kết thúc buổi dạy — Đóng ca & Nhận tiền" (GV) vs Worker nền 15 giây & Quyết toán hoa hồng động
```mermaid
flowchart LR
    GV["GV bấm 'Kết thúc buổi dạy'<br/>(>=96% thời lượng, đã vào, không rời, không chờ hủy)<br/>POST /Classroom/Complete"] --> API["POST api/tutoring/sessions/{id}/complete<br/>TutoringService.CompleteSessionAsync"]
    WK["Worker SessionAutoCompletionService (15s/lần)<br/>Pass 2: quá ThoiGianKetThuc + 2h"] --> INT["TutoringService.CompleteSessionInternalAsync"]
    API --> INT
    INT --> WLT["TV5: WalletService.QuyetToanBuoiHocAsync<br/>Đọc ChinhSachHoaHong hiệu lực<br/>Giải phóng KhoanTamGiu (DongBang -= P)<br/>Tạo PhanChiaDoanhThu (GV & Sàn)<br/>Cộng ViTien GV + GiaoDichVi(QuyetToanDoanhThu)"]
    WLT --> DB["PhienHoc=DaHoanThanh (NghiemThu=true)<br/>DatLich=HoanThanh, LichRanh=HoanThanh"]
    DB --> NTF["SafeNotifyAsync -> HS (mời đánh giá) & GV (nhận tiền)<br/>SSE kích hoạt refreshDonetWallet() trên navbar"]
```
- **Nút GV trên UI (`TeacherRoom.cshtml:309-336 & 432-460`, `Teacher/Classrooms/Index.cshtml:70-106`):**
  - Mốc mở khóa: `unlockUtc = ThoiGianBatDau + Ceiling((ThoiGianKetThuc - ThoiGianBatDau) * 0.96)` (**96% thời lượng**). Script trên `TeacherRoom.cshtml` kiểm tra mỗi 5 giây để tự động mở khóa `#teacherCompleteBox` khi tới giờ.
  - Bấm nút -> `ClassroomController.Complete` (`L204-217`) (hoặc `Teacher/ClassroomsController.Complete`, `L28-34`) -> `TutoringService.CompleteSessionAsync` (`L1500-1559`):
    - Cấm Học sinh (`403`), chặn `DaHuy` (`400`), chặn khi có `YeuCauHuyBuoi == ChoDuyet` (`409`), chặn đã nghiệm thu (`409`), chặn cả Admin nếu chưa đến `ThoiGianBatDau` (`400`).
    - Với GV: kiểm tra `GioVaoGiaoVien != null` (`400`), không đang tạm rời phòng (`400`), `UtcNow >= unlockUtc` (`400` nếu `< 96%`).
- **Worker nền `SessionAutoCompletionService` (`L8-41`) -> `AutoCompleteOverdueSessionsAsync` (`L1635-1884`):**
  - Chạy định kỳ mỗi **15 giây**, tạo scope mới lấy `ITutoringService`, thực thi lần lượt **5 Pass**:
    - `Pass 0`: Promote `UNLOAD >= 10p` (nếu đóng trước `ThoiGianKetThuc`), hoặc xóa `UNLOAD` (nếu `>= ThoiGianKetThuc`).
    - `Pass 1`: Kiểm tra vắng mặt 15 phút đầu giờ (TH1 / TH2 / TH3).
    - `Pass 1A`: GV tạm rời `>= 30p` (trước `ThoiGianKetThuc`) -> hoàn 100% (<50%) hoặc 60% (>=50%).
    - `Pass 1B`: HS tạm rời `>= 15p` khi GV đang có mặt -> `CompleteSessionInternalAsync`.
    - `Pass 2`: Quá hạn `ThoiGianKetThuc + 2 giờ`: nếu `teacherPresent` (`GioVaoGiaoVien != null && !TeacherAbsent`) -> `CompleteSessionInternalAsync`; ngược lại -> `AutoRefundNoShowSessionAsync`.
- **Quyết toán hoa hồng động (`WalletService.QuyetToanBuoiHocAsync`, `WalletService.cs:595-717`):**
  - Đọc `ChinhSachHoaHongs` có `HieuLuc && NgayApDung <= now && (HieuLucDen == null || HieuLucDen > now)` (sắp xếp `NgayApDung DESC, MaChinhSachHoaHong DESC`, mặc định `0.20`).
  - Tính `tienSan = Round(SoTien * TiLeSanNhan)`, `tienGiaoVien = SoTien - tienSan`.
  - Trừ `studentWallet.SoDuDongBang -= SoTien`, đặt `escrow.DaGiaiPhong = true`, tạo bản ghi `PhanChiaDoanhThu` (lưu `TienSanNhan` phần doanh thu của Sàn/Admin và `TienGiaoVienNhan`), cộng `teacherWallet.SoDuKhaDung += tienGiaoVien` và ghi `GiaoDichVi(QuyetToanDoanhThu)`. *(Lưu ý: hệ thống không tạo ví `ViTien` riêng cho Admin mà hạch toán phần phí nền tảng trực tiếp vào `PhanChiaDoanhThu.TienSanNhan`)*.
  - Sau khi `CompleteSessionInternalAsync` gửi `SafeNotifyAsync`, SSE `NotificationStream` trên trình duyệt kích hoạt `refreshDonetWallet()` (`_Layout.cshtml:349`) giúp số dư ví trên Navbar GV cập nhật tức thì!

#### C11. Admin dự thính / giám sát phòng (`AdminRoom.cshtml`)
- **Đường dẫn vào:** Từ `/Admin/Tutoring/Slots` (tab Đặt lịch -> *Mở phòng học*), `/Admin/Tutoring/Sessions` (*Giám sát phòng*), hoặc `/Admin/Moderation` (*Xem phòng học*) -> `GET /Classroom/Room/{id}`.
- **Xử lý (`ClassroomController.Room`, `L31-35` & `TutoringService.GetSessionByIdAsync`, `L1043-1072`):**
  - `GetSessionByIdAsync` cho phép `Admin` xem **kể cả buổi đã `DaHuy` hoặc `VangMat`**.
  - `ClassroomController` kiểm tra `isAdmin && !isTeacher && !isStudent` -> render `Views/Classroom/AdminRoom.cshtml` (tuyệt đối không gọi `/join`, không nhúng Jitsi tương tác, chỉ hiển thị banner `"Chế độ chỉ đọc (Giám sát Admin)"`, thông tin buổi học, ghi chú, giờ vào/ra, thời gian thực tế).
  - JS `initClassroomRealtimeSync` (`role = 'admin'`, `tv4-tutoring.js:625-649`) poll `GET /Classroom/Status/{id}` mỗi 4s + nghe `donet:notification-refresh` để cập nhật real-time các badge điểm danh, trạng thái rời phòng/mất kết nối của GV & HS, trạng thái đặt lịch và trạng thái hoàn thành.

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
- **Tầng UI & JS (`Student/Tutors/Index.cshtml:253-268`, `tv4-tutoring.js:41-82`):**
  - Nút `"Yêu cầu hủy"` hiển thị khi `(DaDat || ChoXacNhan || DangDienRa)` và `(!DaCoYeuCauHuy || TrangThaiYeuCauHuy == "TuChoi")` và `hoursLeft > 0`.
  - `initCancelModal()` đọc `data-start-utc`, `data-policy-hours` (`b.SoGioBaoTruocHuy`), `data-policy-rate` (`b.TiLeHoanDungHan * 100`), tính `hoursLeft = (startMs - Date.now()) / 3600000` tại thời điểm mở modal -> hiển thị thông báo động:
    - `hoursLeft >= policyHours && policyRate > 0`: cảnh báo xanh hoàn `policyRateLabel%`.
    - `hoursLeft >= policyHours && policyRate <= 0`: cảnh báo vàng mức hoàn `0%`.
    - `hoursLeft < policyHours`: cảnh báo vàng hủy sát giờ hoàn `0đ`.
- **Tầng BFF & API:** `Student/TutorsController.RequestCancel` (`L76-88`) / `Teacher/ClassroomsController.RequestCancel` (`L36-43`) / `ClassroomController.CancelByTeacher` (`L219-234`) $\rightarrow$ `POST api/tutoring/cancellations` (`TutoringCancellationsController.RequestCancellation`, `L26-31`, dùng `CurrentRole` kiểm tra `Admin > Teacher > Student`).
- **Tầng Service (`CancellationService.RequestCancellationAsync`, `CancellationService.cs:169-334`):**
  - **Logic chi tiết:**
    1. Kiểm tra `LyDoHuy.Trim().Length >= 5` (`400`), tìm `DatLich` (`404`), check quyền (`403`), chặn buổi đã `HoanThanh` / `DaHuy` / `DaHoanThanhNghiemThu` (`400`).
    2. Chặn nếu `YeuCauHuyBuoi` đang `ChoDuyet` hoặc `DaDuyet` (`409`). Nếu bản cũ là `TuChoi` -> tái sử dụng & ghi đè bản ghi đó (vượt qua Unique Index `MaDatLich`).
    3. Nếu là **Học sinh** (`!isTeacher && role != Admin`): chặn nếu `booking.TrangThai == DangDienRa || slotStart <= now` (`400`). Nếu là **Giáo viên** (`isTeacher && role != Admin`): cho phép hủy tới trước `slotEnd <= now` (`400`).
    4. Lấy `policy = booking.ChinhSachHuy ?? activePolicy`:
       - `isTeacherOrAdmin = isTeacher || role == Admin`
       - `dungHan = isTeacherOrAdmin || policy.DuDieuKienHoan(slotStart, now)` (`(slotStart - now).TotalHours >= policy.SoGioTruocBuoiHoc`)
       - `tiLeHoan = isTeacherOrAdmin ? 1.0 : (dungHan ? policy.TiLeHoanTien : 0.0)` (**tỷ lệ động `0.0..1.0`!**)
       - `refundAmount = Math.Round(booking.GiaTien * (decimal)tiLeHoan, 0, MidpointRounding.AwayFromZero)`
    5. Lưu `YeuCauHuyBuoi` ở trạng thái **`ChoDuyet`** (`DaDuyet = false`).
    6. Gửi `SafeNotifyAsync` tới đối tác và toàn bộ `Admin` kèm tóm tắt động theo `policyHours` và `refundPercent%`.

#### D2. Admin duyệt (`Approve`) / từ chối (`Reject`) hủy trong `Moderation`
```mermaid
flowchart TD
    UI["Admin/Moderation/Index.cshtml<br/>Tab Yêu cầu hủy: Bấm Duyệt / Từ chối"] --> BFF["Admin/ModerationController.ReviewCancellation"]
    BFF --> API["PUT api/tutoring/cancellations/admin/{id}/review<br/>TutoringCancellationsController.ReviewCancellation"]
    API --> SVC["CancellationService.ReviewCancellationAsync"]
    SVC --> CHK["Check ChoDuyet (409), chưa HoanThanh/DaHuy (409),<br/>chặn HS hủy nếu 2 bên đã điểm danh (409)"]
    CHK -->|Approve = true| Money{"SoTienDuocHoan > 0?"}
    Money -->|"> 0 (100% hoặc 1 phần)"| W1["TV5: WalletService.HoanTienHuyLichAsync<br/>100%: hoàn HS<br/>1 phần (0 < x < Gia): hoàn HS + tất toán phần còn lại cho GV & Sàn"]
    Money -->|"== 0 (hủy muộn / rate 0%)"| W2["TV5: WalletService.QuyetToanBuoiHocAsync<br/>Chia tiền GV & Sàn + tạo HoanTien(0đ)"]
    W1 --> ST["YeuCauHuy=DaDuyet, DatLich=DaHuy,<br/>LichRanh=DaHuy, PhienHoc=VangMat -> Commit -> Notify HS & GV"]
    W2 --> ST
    CHK -->|Approve = false| REJ["YeuCauHuy=TuChoi -> Commit -> Notify người gửi"]
```
- **Hàm chính:** `CancellationService.ReviewCancellationAsync(int adminUserId, int maYeuCauHuy, ReviewCancellationRequest request, CancellationToken ct)` (`CancellationService.cs:378-573`), gọi từ `Admin/ModerationController.ReviewCancellation` (`L61-73`) -> `PUT api/tutoring/cancellations/admin/{id}/review` (`TutoringCancellationsController.ReviewCancellation`, `L37-42`).
  - **Logic xử lý chi tiết:**
    1. Tìm `YeuCauHuyBuoi` (`404`), kiểm tra `TrangThai == ChoDuyet` (`409`), kiểm tra `DatLich` chưa `HoanThanh`/`DaHuy` và `!DaHoanThanhNghiemThu` (`409`).
    2. **Chống gian lận học xong vẫn được hoàn tiền (`L398-408`):** Nếu `Approve == true` và người gửi là HS và cả `GioVaoHocSinh != null && GioVaoGiaoVien != null` -> trả **`409 Conflict`**.
    3. Mở Transaction (SQL Server) và xử lý ví **TRƯỚC** khi đổi trạng thái bảng:
       - **Nếu `Approve == true` và `SoTienDuocHoan > 0`:** Gọi `walletService.HoanTienHuyLichAsync` (`WalletService.cs:354-593`):
         - Nếu hoàn 100% (`soTienHoan == escrow.SoTien`): trừ `SoDuDongBang`, cộng `SoDuKhaDung` HS, tạo `GiaoDichVi(HoanTienHuyLich)` + `HoanTien`.
         - Nếu hoàn một phần (`0 < soTienHoan < escrow.SoTien`): khóa 2 ví theo `Min/Max MaViTien`, hoàn `soTienHoan` về ví HS + tạo `HoanTien`, phần `remaining = escrow.SoTien - soTienHoan` tạo `PhanChiaDoanhThu` theo `ChinhSachHoaHong` hiện hành & cộng vào ví GV + `GiaoDichVi(QuyetToanDoanhThu)`.
       - **Nếu `Approve == true` và `SoTienDuocHoan == 0`:** Gọi `walletService.QuyetToanBuoiHocAsync` (trả GV & Sàn theo `ChinhSachHoaHong`) và tạo bản ghi audit `HoanTien(SoTienHoan = 0, MaGiaoDichVi = null)`.
       - Cập nhật `YeuCauHuyBuoi = DaDuyet`, `DatLich = DaHuy`, `LichRanhGiaoVien = DaHuy`, `PhienHoc1V1 = VangMat`, commit và gửi thông báo chi tiết theo đúng `policyHours` và tỷ lệ thực tế cho HS & GV.
       - **Nếu `Approve == false`:** Cập nhật `YeuCauHuyBuoi = TuChoi`, `DaDuyet = false`, `NguoiDuyet = adminUserId`, giữ nguyên trạng thái lịch học & tạm giữ, thông báo người yêu cầu hủy.

---

### NHÓM E — ĐÁNH GIÁ BUỔI HỌC (1–5 SAO)

#### E1. Học sinh gửi đánh giá buổi học 1-1
```mermaid
flowchart LR
    UI["Student/Tutors/Index.cshtml (#reviewBookingModal)<br/>initReviewModal() chọn 1-5 sao + nhận xét"] --> BFF["Student/TutorsController.SubmitReview"]
    BFF --> API["POST api/tutoring/reviews<br/>TutoringReviewsController.CreateReview"]
    API --> SVC["TutoringService.CreateReviewAsync"]
    SVC --> CHK["Check HoanThanh (400), GioVaoGV != null (400),<br/>GioVaoHS != null (400), chưa đánh giá (409)"]
    CHK --> TX["Transaction: Thêm DanhGia -> Tính AverageAsync<br/>Cập nhật HoSoGiaoVien.DanhGiaTB (retry 3 lần RowVersion)"]
    TX --> NTF["SafeNotifyAsync -> Giáo viên"]
```
- **Hàm chính:** `TutoringService.CreateReviewAsync(int maHoSoHocSinh, CreateReviewRequest request, CancellationToken ct)` (`TutoringService.cs:2352-2485`).
  - **Input & Nguồn Input:** `CreateReviewRequest(MaDatLich, SoSao [1..5], BinhLuan?)` từ `#reviewBookingModal` (`initReviewModal()`, `tv4-tutoring.js:84-126`) -> `POST /Student/Tutors/SubmitReview` (`TutorsController.SubmitReview`, `L90-100`) -> `POST api/tutoring/reviews` (`TutoringReviewsController.CreateReview`, `L13-18`, lấy `maHoSoHocSinh` từ `donet:student`).
  - **Logic xử lý chi tiết:**
    1. Tìm `DatLich` (`404`), đúng HS sở hữu (`403`), `TrangThai == HoanThanh` (`400`).
    2. **Chống đánh giá khi vắng mặt/chưa học (`L2368-2371`):**
       - `GioVaoGiaoVien == null` -> `400` (*chỉ đánh giá buổi có GV tham gia*).
       - `GioVaoHocSinh == null` -> `400` (*chặn HS vắng mặt 100% ở TH2 đánh giá sao phá uy tín GV!*).
    3. Chống trùng: `booking.DanhGia != null` -> `409 Conflict`.
    4. Mở transaction, tạo `DanhGia`, `SaveChangesAsync()`.
    5. Tính lại `AverageAsync` tất cả `DanhGias` của GV -> gán `HoSoGiaoVien.DanhGiaTB = Math.Round(avg, 2)`, có vòng lặp retry tối đa **3 lần** bắt `DbUpdateConcurrencyException` + `ReloadAsync(teacher)` nếu nhiều HS đánh giá cùng GV đồng thời -> `CommitAsync()`.
    6. Gửi `SafeNotifyAsync` tới GV (`"Bạn nhận được đánh giá {SoSao} sao mới"`).
  - **Output & Nơi nhận:** `201 Created` (`ReviewDto`) -> Redirect `/Student/Tutors?tab=bookings` với `TempData["Success"]`.

---

### NHÓM F — CỘNG ĐỒNG & KIỂM DUYỆT (TỪNG NÚT NHỎ)

#### F1. Xem danh sách bài viết + Tìm kiếm / Sắp xếp / Phân trang
- **Hàm chính:** `CommunityService.GetPostsAsync(int? currentUserId, string? search, string sort, int page, int pageSize, CancellationToken ct)` (`CommunityService.cs:63-121`), gọi từ `Student/CommunityController.Index` (`L15-31`) -> `GET api/community/posts` (`CommunityController.GetPosts`, `L19-26`).
- **Logic:** Chỉ lọc `!DaXoaAn && TrangThai`, tìm `TieuDe.Contains(kw) || NoiDung.Contains(kw)`, sort theo `"votes"` (`Votes.Sum`), `"views"` (`LuotXem`), hoặc `"newest"` (`NgayDang DESC`), phân trang `pageSize = 10` (clamp `1..50`). Trả `PagedResult<PostListItemDto>` render trên `Student/Views/Community/Index.cshtml`.

#### F2. Đăng bài viết mới
- **Hàm chính:** `CommunityService.CreatePostAsync(int maNguoiDung, CreatePostRequest request, CancellationToken ct)` (`CommunityService.cs:175-213`), gọi từ `#createPostModal` -> `POST /Student/Community/Create` (`CommunityController.Create`, `L44-55`) -> `POST api/community/posts` (`L35-40`).
- **Logic:** Validate `TieuDe >= 5` & `NoiDung >= 10` (`400`), kiểm tra `NguoiDung` (`404`), tạo `BaiDang(LuotXem=0, DiemVote=0, DaXoaAn=false, TrangThai=true)` -> `201 Created` -> Redirect sang `/Student/Community/Details/{MaBaiDang}`.

#### F3. Xem chi tiết bài (`LuotXem`), Sửa bài & Xóa ẩn mềm bài
- **Xem chi tiết:** `CommunityService.GetPostDetailAsync` -> `GetPostDetailInternalAsync(..., incrementViews: true)` (`L123-173`) via `Student/CommunityController.Details` (`L33-42`) -> `GET api/community/posts/{id}` (`L28-33`). Tìm bài `!DaXoaAn && TrangThai` (`404`), cộng `post.LuotXem += 1`, trả `PostDetailDto` kèm danh sách bình luận `!DaXoaAn` sắp xếp `NgayBinhLuan ASC`.
- **Sửa bài:** `#editPostModal` -> `POST /Student/Community/Edit` (`L57-64`) -> `PUT api/community/posts/{id}` (`L42-47`) -> `CommunityService.UpdatePostAsync` (`L215-235`): kiểm tra tác giả hoặc `isAdmin` (`403`), cập nhật `TieuDe`, `NoiDung`, trả lại chi tiết (`incrementViews: false`).
- **Xóa ẩn mềm bài:** Nút *Xóa bài* -> `POST /Student/Community/Delete` (`L66-73`) -> `DELETE api/community/posts/{id}` (`L49-54`) -> `CommunityService.SoftDeletePostAsync` (`L237-249`): kiểm tra tác giả hoặc `isAdmin` (`403`), đặt `DaXoaAn = true; TrangThai = false`.

#### F4. Vote `+1` / Vote `-1` / Bỏ vote (Toggle AJAX)
```mermaid
flowchart LR
    UI["Nút +1 / -1 trên Index hoặc Details<br/>tv4-community.js: initVoteButtons()"] --> JS["Khóa 2 nút trong [data-vote-box]<br/>DonetApi.post('/Student/Community/Vote/' + postId)"]
    JS --> BFF["Student/CommunityController.Vote"]
    BFF --> API["POST api/community/posts/{id}/vote<br/>CommunityController.ToggleVote"]
    API --> SVC["CommunityService.ToggleVoteAsync<br/>SemaphoreSlim(_postVoteLocks[maBaiDang]) + Transaction"]
    SVC --> DB[("Votes (PK: MaBaiDang, MaNguoiDung) & BaiDang.DiemVote")]
    DB --> DOM["Cập nhật [data-vote-score], màu nút +1/-1 & pulseScore()"]
```
- **Hàm chính:** `initVoteButtons()` (`tv4-community.js:17-75`), `Student/CommunityController.Vote` (`L93-100`), `CommunityService.ToggleVoteAsync` (`CommunityService.cs:303-355`).
  - **Logic xử lý:**
    1. JS khóa toàn bộ nút trong `[data-vote-box]` (`box.dataset.voting = 'true'`) chống race condition bấm liên tiếp, gọi `DonetApi.post` (tự đính `RequestVerificationToken` từ `#communityAntiforgeryForm`). Nếu `401` (hết phiên) -> hiện toast báo đăng nhập lại.
    2. Backend: kiểm tra `DiemVote` là `1` hoặc `-1` (`400`), lấy lock `SemaphoreSlim` theo `maBaiDang`, mở transaction, tìm `Votes.FindAsync([maBaiDang, maNguoiDung])`:
       - Chưa có -> Thêm `Vote(DiemVote)`.
       - Bấm lại đúng giá trị cũ -> **Xóa `Vote`** (toggle về `0`).
       - Bấm chiều ngược lại -> Cập nhật `existing.DiemVote = DiemVote`.
    3. Tính lại `post.DiemVote = SumAsync(...)`, commit -> trả `VoteResultDto(MaBaiDang, DiemVote, UserVote)` -> JS cập nhật điểm & đổi class nút (`btn-warning`/`btn-danger`/`btn-outline-secondary`).

#### F5. Gửi bình luận & Xóa ẩn bình luận
- **Gửi bình luận:** `AddComment` (`Community/Details.cshtml:77-86`) -> `POST /Student/Community/AddComment` (`L75-82`) -> `POST api/community/posts/{id}/comments` (`L56-61`) -> `CommunityService.AddCommentAsync` (`L251-288`): Validate `>= 2` ký tự, kiểm tra bài tồn tại (`404`), thêm `BinhLuan(DaXoaAn=false)`. Nếu người bình luận khác tác giả bài đăng -> gọi `SafeNotifyAsync` tới tác giả bài với `linkLienKet = "/Student/Community/Details/{maBaiDang}"`.
- **Xóa bình luận:** `DeleteComment` (`L84-91`) -> `DELETE api/community/comments/{id}` (`L63-68`) -> `CommunityService.SoftDeleteCommentAsync` (`L290-301`): kiểm tra chủ bình luận hoặc `isAdmin` (`403`), set `DaXoaAn = true`.

#### F6. Báo cáo vi phạm Bài đăng (`BaiDang`), Bình luận (`BinhLuan`), Người dùng (`NguoiDung`)
- **Hàm chính:** `initReportModal()` (`tv4-community.js:77-92`), `Student/CommunityController.Report` (`L102-112`), `CommunityService.CreateReportAsync` (`CommunityService.cs:357-437`).
  - **Input & Nguồn Input:** Nút *Báo cáo* trên bài đăng (`Index.cshtml:102-110`, `Details.cshtml:58-66`) gắn `data-target-type="BaiDang"`, hoặc nút *Báo cáo* trên bình luận (`Details.cshtml:115-123`) gắn `data-target-type="BinhLuan"` (API cũng hỗ trợ `"NguoiDung"`). Modal `#reportViolationModal` gửi `POST /Student/Community/Report` -> `POST api/community/reports`.
  - **Logic xử lý:**
    1. Validate `LoaiDoiTuong` (`BaiDang` | `BinhLuan` | `NguoiDung`) và `LyDo >= 5` ký tự (`400`).
    2. Kiểm tra đối tượng tồn tại & chưa bị ẩn (`404`); nếu `"NguoiDung"` và đích là `Admin` -> chặn (`400`).
    3. Chặn tự báo cáo chính mình (`targetOwnerId == maNguoiDung` -> `400`).
    4. Chặn trùng nếu user đã có báo cáo `ChoXuLy` hoặc `DaXuLy` cho cùng đối tượng (`409`). *(Nếu báo cáo cũ từng bị `TuChoi` thì vẫn cho gửi lại!)*.
    5. Tạo `BaoCaoViPham(TrangThai = ChoXuLy, DaXuLy = false)` -> `201 Created`.

#### F7. Admin Tab Kiểm duyệt Báo cáo vi phạm (`Ẩn nội dung / Khóa tài khoản` vs `Bỏ qua`)
```mermaid
flowchart TD
    UI["Admin/Moderation/Index.cshtml (Tab 2)<br/>Lọc: Tất cả / ChoXuLy / DaXuLy / TuChoi"] --> BFF["Admin/ModerationController.ResolveReport"]
    BFF --> API["PUT api/moderation/reports/{id}/resolve<br/>ModerationController.ResolveReport"]
    API --> SVC["CommunityService.ResolveReportAsync"]
    SVC --> ACT{"hideContent?"}
    ACT -->|"false (Bỏ qua)"| DIS["Report.TrangThai = TuChoi, DaXuLy = true -> Notify người báo cáo"]
    ACT -->|"true (Xử lý)"| SW{"LoaiDoiTuong?"}
    SW -->|BaiDang| P["BaiDang: DaXoaAn=true, TrangThai=false"]
    SW -->|BinhLuan| C["BinhLuan: DaXoaAn=true"]
    SW -->|NguoiDung| U["Khóa TaiKhoan (TrangThai=false, LyDoKhoa),<br/>xoay SecurityStamp,<br/>nếu là GV: đóng slot Trong=DaHuy,<br/>hủy DatLich đang hoạt động & HoanTienHuyLichAsync 100% cho HS"]
    P --> SYNC["Đóng đồng bộ các BaoCaoViPham ChoXuLy cùng đối tượng -> DaXuLy<br/>Gửi SafeNotifyAsync cảnh báo tác giả + kết quả người báo cáo"]
    C --> SYNC
    U --> SYNC
```
- **Tải danh sách (`Admin/ModerationController.Index` -> `GET api/moderation/reports?status=` -> `CommunityService.GetReportsForAdminAsync`, `L439-498`):** Hỗ trợ lọc `Tất cả`, `ChoXuLy`, `DaXuLy`, `TuChoi`; đính kèm trích dẫn tiêu đề/nội dung hoặc tên người dùng + trạng thái `[Đã ẩn]` / `[Đã khóa]`.
- **Xử lý báo cáo (`ModerationController.ResolveReport`, `L119-135` -> `CommunityService.ResolveReportAsync`, `L500-806`):**
  - Kiểm tra báo cáo tồn tại (`404`) và đang `ChoXuLy` (`409`).
  - **Nút `Ẩn nội dung` / `Khóa tài khoản` (`hideContent = true`):**
    - Nếu `BaiDang`: set `DaXoaAn = true; TrangThai = false`.
    - Nếu `BinhLuan`: set `DaXoaAn = true`.
    - Nếu `NguoiDung`: chặn khóa Admin (`400`); đặt `TaiKhoan.TrangThai = false`, `LyDoKhoa`, đổi `ApplicationUser.SecurityStamp = Guid.NewGuid()` (ép đăng xuất mọi token qua middleware Backend!). Đặc biệt, nếu user có `HoSoGiaoVien`: tự động hủy toàn bộ `LichRanhGiaoVien.TrangThai == Trong` thành `DaHuy`, hủy tất cả `DatLich` (`DaDat`/`DangDienRa`) chưa nghiệm thu, gọi `walletService.HoanTienHuyLichAsync` **hoàn 100%** học phí về ví từng HS, đổi `PhienHoc1V1 = VangMat`, và gửi thông báo tới các HS bị ảnh hưởng!
    - Tự động đóng đồng bộ tất cả các báo cáo `ChoXuLy` khác cùng `(LoaiDoiTuong, MaDoiTuong)` -> `DaXuLy`.
    - Gửi `SafeNotifyAsync` cảnh báo tới tác giả/tài khoản vi phạm và gửi kết quả tới các người đã báo cáo.
  - **Nút `Bỏ qua` (`hideContent = false`):** Đổi `TrangThai = TuChoi`, `DaXuLy = true`, gửi thông báo kết quả tới người báo cáo.

#### F8. Admin cập nhật Chính sách hủy & xem Lịch sử phiên bản (`ChinhSachHuy`)
- **Hàm chính:** `Admin/ModerationController.UpdatePolicy` (`L75-117`) -> `PUT api/tutoring/cancellations/admin/policy` (`TutoringCancellationsController.UpdatePolicy`, `L44-49`) -> `CancellationService.UpdatePolicyAsync` (`L127-167`), cùng `GetPolicyHistoryAsync` (`L115-125`).
  - **UI (`Moderation/Index.cshtml:201-304`):** Form cho phép nhập `tenChinhSach`, `soGioTruocBuoiHoc` (`1..720`), `tiLeHoanTien` (`0..100%`, hỗ trợ nút gợi ý nhanh `100%`, `70%`, `50%`, `0%`), `moTa`, kèm bảng **Lịch Sử Phiên Bản Chính Sách Hủy**.
  - **Logic:** `UpdatePolicy` chuyển đổi `%` -> `0.0..1.0`; `UpdatePolicyAsync` mở transaction tắt `TrangThai = false` toàn bộ chính sách cũ và thêm phiên bản mới `TrangThai = true`, `HieuLucTu = UtcNow` (`201 Created`). Các `DatLich` cũ đã chốt `MaChinhSachHuy` không bị ảnh hưởng.

---

### NHÓM G — QUẢN TRỊ GIA SƯ 1-1 ADMIN (`/Admin/Tutoring/*`)

#### G1. Quản lý Lịch rảnh & Đặt lịch 1-1 (`/Admin/Tutoring/Slots`)
- **Đường đi:** `Admin/Views/Tutoring/Slots.cshtml` -> `Admin/TutoringController.Slots(...)` (`L42-126`) -> gọi song song `GET api/tutoring/schedule/admin` (`TutoringService.GetAdminSlotsAsync`, `L913-954`) + `GET api/tutoring/bookings/admin` (`TutoringService.GetAdminBookingsAsync`, `L956-997`) + `api/profiles/options` + `api/profiles/teachers`.
- **Chi tiết thao tác:**
  - **Bộ lọc:** Giáo viên (`teacherId`), Môn học (`subjectId` — lọc trực tiếp ở backend cho Slots và lọc theo `TenMonHoc` tại BFF cho Bookings), Trạng thái (`Trong`, `DaDat`, `DangHoc`, `HoanThanh`, `DaHuy`, `ChoXacNhan`, `DangDienRa`), Từ ngày / Đến ngày (hàm `ToVnDayStartUtc` / `ToVnDayEndUtc` chuyển ngày VN sang UTC, kiểm tra `fromDate > toDate` báo lỗi). Nút **Đặt lại** giữ đúng `tab` đang chọn (`slots` hoặc `bookings`) nhờ JS nghe `shown.bs.tab` trên `#tutoringSlotsTabs`.
  - **Tab Lịch rảnh giáo viên:** Xem toàn bộ slot của tất cả GV, học phí, tên HS đặt (nếu có), trạng thái.
  - **Tab Lịch đã đặt 1-1:** Xem chi tiết lịch đặt, trạng thái yêu cầu hủy/hoàn thành, kèm nút **Mở phòng học** (`/Classroom/Room/{MaPhienHoc}`) và **Xem phiên #{MaPhienHoc}** (`/Admin/Tutoring/Sessions?maDatLich={MaDatLich}`).

#### G2. Giám sát Phiên học 1-1 (`/Admin/Tutoring/Sessions`)
- **Đường đi:** `Admin/Views/Tutoring/Sessions.cshtml` -> `Admin/TutoringController.Sessions(...)` (`L128-162`) -> `GET api/tutoring/sessions/admin` (`TutoringSessionsController.GetAdminSessions`, `L23-32`) -> `TutoringService.GetAdminSessionsAsync` (`L999-1041`).
- **Chi tiết thao tác:**
  - Lọc theo `maDatLich`, `status` (`ChuaDienRa`, `DangDienRa`, `DaHoanThanh`, `VangMat`), `fromDate` / `toDate` (VN->UTC), nút **Đặt lại**.
  - Hiển thị đầy đủ các ca **kể cả ca đã hủy hoặc vắng mặt**, kèm `GioVaoHocSinh`, `GioVaoGiaoVien`, `BatDauThucTe`, `KetThucThucTe`, trạng thái Phiên, trạng thái Lịch, trạng thái Hủy, và nút **Giám sát phòng** dẫn thẳng vào `/Classroom/Room/{MaPhienHoc}` (`AdminRoom.cshtml`).

#### G3. Tra cứu Đánh giá buổi học (`/Admin/Tutoring/Reviews`)
- **Đường đi:** `Admin/Views/Tutoring/Reviews.cshtml` -> `Admin/TutoringController.Reviews(...)` (`L164-202`) -> `GET api/tutoring/reviews/admin` (`TutoringReviewsController.GetAdminReviews`, `L24-32`) -> `TutoringService.GetAdminReviewsAsync` (`L2501-2532`).
- **Chi tiết thao tác:**
  - Lọc theo `maDatLich`, `teacherId`, khoảng số sao `minStars` (`1..5`) đến `maxStars` (`1..5`, kiểm tra `minStars > maxStars` báo lỗi), nút **Đặt lại**.
  - Hiển thị điểm trung bình theo bộ lọc hiện tại (`Model.Reviews.Average(x => x.SoSao)`), bảng chi tiết `MaDanhGia`, link `#MaDatLich` sang `/Admin/Tutoring/Sessions?maDatLich={id}`, môn học, GV, HS, thời gian buổi học, điểm sao, bình luận, ngày đánh giá.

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
- **Tóm tắt:** Giáo viên mở khung giờ rảnh mới cho môn học đã được Admin duyệt, đồng thời có thể chỉnh sửa hoặc xóa các khung giờ còn ở trạng thái `Trống`.
- **Tác nhân:** Giáo viên (`Authorize(Roles = "GiaoVien")`).
- **Tiền điều kiện:** Giáo viên đã đăng nhập; hồ sơ giáo viên, môn học chọn và tài khoản đều đang ở trạng thái được duyệt / hoạt động (`ITeacherEligibilityService.CanTeachAsync == true`).
- **Dòng sự kiện chính:**
  1. Giáo viên truy cập `/Teacher/Schedule` xem danh sách khung giờ rảnh và môn được phép dạy.
  2. Giáo viên bấm **`+ Mở Ca Dạy Mới`** mở `#addSlotModal`: JS `initScheduleSlotTimeSync()` tự nạp thời gian bắt đầu mặc định (+30 phút giờ VN) và kết thúc (+90 phút). Khi giáo viên đổi `ThoiGianBatDau` (Ngày/Tháng/Năm/Giờ/Phút), JS tự động đồng bộ `ThoiGianKetThuc = BatDau + durationMs`.
  3. Giáo viên chọn môn học, nhập giá tiền (`50.000đ – 100.000.000đ`) và bấm lưu (`POST /Teacher/Schedule/Create` $\rightarrow$ `POST api/tutoring/schedule`).
  4. Backend chuẩn hóa thời gian VN (UTC+7) sang UTC, kiểm tra quyền giảng dạy (`CanTeachAsync`), kiểm tra `ThoiGianBatDau > UtcNow + 10 phút`, thời lượng `30 phút .. 480 phút`, và không trùng lịch với các ca `TrangThai != DaHuy` của giáo viên.
  5. Hệ thống tạo bản ghi `LichRanhGiaoVien` (`TrangThai = Trong`, khởi tạo `RowVersion`), trả `201 Created`.
  6. **(Sửa ca):** Với ca `Trong`, giáo viên bấm *Sửa* (`PUT api/tutoring/schedule/{id}` kèm `RowVersionBase64` bắt buộc), hệ thống khóa `GetSlotLock(id)`, kiểm tra đồng bộ `RowVersion` và các điều kiện như lúc tạo rồi cập nhật.
  7. **(Xóa ca):** Với ca `Trong` chưa có `DatLich`, giáo viên bấm *Xóa* (`DELETE api/tutoring/schedule/{id}`), hệ thống xóa bản ghi khỏi `LichRanhGiaoViens`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Chưa duyệt hồ sơ / môn dạy $\rightarrow$ `403 Forbidden`.
  - Bắt đầu $\le$ hiện tại + 10 phút, thời lượng `< 30 phút` hoặc `> 480 phút` $\rightarrow$ `400 Bad Request`.
  - Trùng khung giờ với ca khác (`TrangThai != DaHuy`) $\rightarrow$ `409 Conflict`.
  - Khi sửa/xóa ca đã bị học sinh đặt hoặc lệch `RowVersionBase64` $\rightarrow$ `400` / `409 Conflict`.
- **Hậu điều kiện:** Khung giờ rảnh `Trong` sẵn sàng hiển thị cho học sinh tìm kiếm và đặt lịch (hoặc được cập nhật/xóa sạch).

### UC20A: Tìm kiếm, Lọc & Theo dõi / Bỏ theo dõi Gia sư
- **Tóm tắt:** Học sinh tìm kiếm gia sư đã xác minh theo từ khóa, môn học, mức học phí tối đa và thực hiện theo dõi / bỏ theo dõi gia sư.
- **Tác nhân:** Học sinh (`Authorize(Roles = "HocSinh")`; API `GET api/tutoring/tutors` hỗ trợ `AllowAnonymous`).
- **Tiền điều kiện:** Danh sách gia sư có `HoSoGiaoVien.TrangThaiDuyet == DaDuyet` và `TaiKhoan.TrangThai == true`.
- **Dòng sự kiện chính:**
  1. Học sinh mở `/Student/Tutors`, nhập từ khóa (tên GV, giới thiệu, tên môn), chọn `maMonHoc`, `maxPrice` rồi bấm *Lọc* (hoặc bấm *Xóa* để về `/Student/Tutors`).
  2. Hệ thống gọi `GetApprovedTutorsAsync`, trả danh sách gia sư kèm các ca rảnh `TrangThai == Trong && ThoiGianBatDau > UtcNow`, số sao `DanhGiaTB` (`0` nếu chưa có đánh giá) và trạng thái đang theo dõi.
  3. Khi học sinh bấm **`+ Theo dõi`** hoặc **`Đang theo dõi ✓`** (`POST /Student/Tutors/ToggleFollow`), BFF gọi `PUT` hoặc `DELETE api/profiles/following/{teacherId}` để thêm/xóa bản ghi `TheoDoi`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Gia sư chưa duyệt hoặc bị khóa tài khoản $\rightarrow$ `404 Not Found` khi theo dõi.
  - Thao tác theo dõi trùng đồng thời $\rightarrow$ `409 Conflict` hoặc idempotent `204 NoContent`.
- **Hậu điều kiện:** Giao diện hiển thị đúng kết quả lọc và trạng thái bảng `TheoDoi` được cập nhật.

### UC30: Đặt lịch 1-1 & Tạm giữ học phí Escrow (`RowVersion`)
- **Tóm tắt:** Học sinh xem trang xác nhận chính sách đặt ca, xác nhận đặt lịch 1-1 với khóa đồng thời `RowVersion`, tạm giữ học phí từ số dư khả dụng sang đóng băng và sinh phòng học trực tuyến.
- **Tác nhân:** Học sinh (`Authorize(Roles = "HocSinh")`).
- **Tiền điều kiện:** Học sinh đã đăng nhập, có `ViTien` với `SoDuKhaDung >= GiaTien` của ca rảnh; ca rảnh ở trạng thái `Trong` và ở tương lai.
- **Dòng sự kiện chính:**
  1. Học sinh chọn ca rảnh và bấm *Đặt ca này* (`GET /Student/Tutors/Book/{slotId}` $\rightarrow$ `GET api/tutoring/bookings/slot/{slotId}`), xem thông tin ca và `ChinhSachHuy` đang hiệu lực (`SoGioTruocBuoiHoc`, `TiLeHoanTien`).
  2. Học sinh bấm *Xác Nhận Đặt Lịch & Tạm Giữ* (`POST /Student/Tutors/ConfirmBook` kèm `maLichRanh` và `rowVersionBase64` $\rightarrow$ `POST api/tutoring/bookings`).
  3. Backend (`BookSlotAsync`) khóa `SemaphoreSlim` theo `MaLichRanh`, kiểm tra: học sinh tồn tại, ca tồn tại, không tự đặt ca của chính mình (`student.MaNguoiDung != teacher.MaNguoiDung`), ca còn `Trong` và chưa có `DatLich`, `ThoiGianBatDau > UtcNow`, không trùng giờ với lịch đặt khác của học sinh (`TrangThai != DaHuy`), `CanTeachAsync == true`, và `RowVersionBase64` hợp lệ & khớp phiên bản hiện tại.
  4. Mở Transaction: cập nhật `LichRanhGiaoVien.TrangThai = DaDat` (kiểm tra `OriginalValue = RowVersion` trên SQL Server), tạo `DatLich` gắn `MaChinhSachHuy` đang hiệu lực và `TrangThai = DaDat`.
  5. Gọi `WalletService.TamGiuTienDatLichAsync` (khóa `ViTien` theo `SemaphoreSlim` trong cùng transaction): trừ `SoDuKhaDung`, cộng `SoDuDongBang`, tạo `KhoanTamGiu(DaGiaiPhong = false)` và `GiaoDichVi(TamGiuDatLich)`.
  6. Sinh `MaPhong = DONET-{MaDatLich}-{6_HEX}`, tạo `PhienHoc1V1(TrangThai = ChuaDienRa, DaHoanThanhNghiemThu = false)`, cập nhật `LinkPhongHoc = "/Classroom/Room/{MaPhienHoc}"`, Commit Transaction.
  7. Gửi thông báo (`SafeNotifyAsync`) cho cả Học sinh và Giáo viên.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Tự đặt lịch của chính mình $\rightarrow$ `400 Bad Request`.
  - Ca đã có người khác đặt, bị lệch `RowVersion` hoặc trùng khung giờ học sinh đã đặt $\rightarrow$ `409 Conflict`.
  - Thiếu `RowVersionBase64` khi slot có `RowVersion` $\rightarrow$ `400 Bad Request`.
  - Số dư khả dụng không đủ $\rightarrow$ Rollback transaction (hoặc `RollbackInMemoryBookingAsync` hoàn nguyên toàn bộ trạng thái trên InMemory), trả `400 Bad Request`.
- **Hậu điều kiện:** `DatLich` được tạo, học phí được tạm giữ an toàn trong `KhoanTamGiu`, `PhienHoc1V1` sẵn sàng.

### UC20B: Đánh giá chất lượng buổi học 1-1 (1–5 sao)
- **Tóm tắt:** Học sinh đánh giá 1–5 sao và nhận xét cho buổi học 1-1 đã hoàn thành mà cả giáo viên lẫn học sinh đều đã tham gia.
- **Tác nhân:** Học sinh (`Authorize(Roles = "HocSinh")`).
- **Tiền điều kiện:** `DatLich.TrangThai == HoanThanh`, `PhienHoc1V1.GioVaoGiaoVien != null`, **`PhienHoc1V1.GioVaoHocSinh != null`**, chưa có bản ghi `DanhGia`.
- **Dòng sự kiện chính:**
  1. Tại tab *Lịch Học 1-1 Của Tôi* (`/Student/Tutors?tab=bookings`), học sinh bấm *Đánh giá buổi học* mở `#reviewBookingModal`.
  2. Học sinh chọn từ 1 đến 5 sao (`initReviewModal()`), nhập nhận xét tùy chọn và bấm *Gửi đánh giá* (`POST /Student/Tutors/SubmitReview` $\rightarrow$ `POST api/tutoring/reviews`).
  3. Backend kiểm tra quyền sở hữu `DatLich`, trạng thái `HoanThanh`, xác nhận cả `GioVaoGiaoVien != null` và `GioVaoHocSinh != null` (chống học sinh vắng mặt 100% ở TH2 gửi đánh giá), và chưa từng đánh giá.
  4. Mở Transaction: thêm bản ghi `DanhGia`, tính lại `AverageAsync` cập nhật `HoSoGiaoVien.DanhGiaTB` (có cơ chế retry tối đa 3 lần khi đụng độ `RowVersion`), Commit.
  5. Gửi thông báo cho giáo viên.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Học sinh không điểm danh (`GioVaoHocSinh == null`) hoặc giáo viên không vào dạy (`GioVaoGiaoVien == null`) hoặc buổi chưa `HoanThanh` $\rightarrow$ `400 Bad Request`.
  - Đã đánh giá trước đó $\rightarrow$ `409 Conflict`.
- **Hậu điều kiện:** Bản ghi `DanhGia` được lưu, `HoSoGiaoVien.DanhGiaTB` được cập nhật chính xác.

---

## B. NHÓM PHÒNG HỌC LIVE 1-1 & NGHIỆM THU (MỞ RỘNG `UC31`)

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC31.1** | Vào phòng học Live, Nhúng Jitsi, Mở tab toàn màn hình & KeepAlive (Reload) | Học sinh / Giáo viên | Booking / Live |
| **UC31.2** | Tạm rời phòng (15p/30p), Vào lại phòng & Đồng bộ Real-time | Học sinh / Giáo viên | Booking / Live |
| **UC31.3** | Xử lý Đóng tab > 10 phút, Đăng xuất giữa ca & Vắng mặt 15 phút đầu giờ (TH1–3) | Hệ thống (Worker 15s) / Auth | Background / Live |
| **UC31.4** | Kết thúc & Nghiệm thu buổi học (GV >= 96% hoặc Worker +2h) & Quyết toán hoa hồng động | Giáo viên / Hệ thống / TV5 | Booking / Tài chính |

### UC31.1: Vào phòng học Live, Nhúng Jitsi, Mở tab toàn màn hình & KeepAlive (Reload)
- **Tóm tắt:** Học sinh và giáo viên mở phòng học trực tuyến 1-1 trong cửa sổ thời gian hợp lệ, điểm danh vào lớp, sử dụng Jitsi nhúng hoặc tab toàn màn hình, đồng thời duy trì phiên khi Reload trình duyệt.
- **Tác nhân:** Học sinh, Giáo viên (`Authorize`).
- **Tiền điều kiện:** Có `PhienHoc1V1` hợp lệ, `DatLich.TrangThai != DaHuy`, không có `YeuCauHuyBuoi == ChoDuyet`, thời điểm hiện tại trong `[ThoiGianBatDau - 15 phút, ThoiGianKetThuc + 2 giờ]`.
- **Dòng sự kiện chính:**
  1. Người dùng bấm *Vào phòng học* / *Mở phòng học 1-1* (`GET /Classroom/Room/{id}`).
  2. `ClassroomController.Room` gọi `GET api/tutoring/sessions/{id}`; nếu chưa `DaHoanThanhNghiemThu`, chưa `SelfDaRoiPhong` và `UtcNow >= ThoiGianBatDau - 15 phút`, gọi tiếp `POST api/tutoring/sessions/{id}/join` (`JoinSessionAsync`).
  3. Backend kiểm tra điều kiện hợp lệ, xử lý các trạng thái `UNLOAD` hết hạn và kiểm tra vắng mặt 15p đầu giờ; nếu hợp lệ thì ghi `GioVaoHocSinh` / `GioVaoGiaoVien` (lần đầu), `ThoiGianVaoThucTe ??= now`, chuyển `PhienHoc1V1 = DangDienRa`, `DatLich = DangDienRa`, `LichRanhGiaoVien = DangHoc`, và thông báo đối phương.
  4. View `StudentRoom.cshtml` / `TeacherRoom.cshtml` (`isActiveInRoom == true`): ẩn nút *"← Quay lại..."*, nhúng Jitsi (`#donetJitsiFrame`), hiển thị nút **`Mở tab Jitsi toàn màn hình`** (`target="_blank"` — được miễn trừ LeaveGuard).
  5. `tv4-tutoring.js` kích hoạt `initActiveClassroomLeaveGuard()`: gọi ngay `POST /Classroom/KeepAlive/{id}` khi tải trang, lặp mỗi 45 giây và khi khôi phục BFCache (`pageshow`).
  6. **(Khi bấm Reload Chrome F5 / Ctrl+R):** `pagehide` gửi `sendBeacon(/Classroom/LeaveBeacon/{id}?mode=unload)` ghi tạm `[SYS:HS_UNLOAD]`/`[SYS:GV_UNLOAD]`. Trong 6 giây Grace Window (`MapSession`), đối phương chưa bị báo mất kết nối. Ngay khi trang reload xong, `KeepAlive` xóa sạch tag `UNLOAD` nên phiên học giữ nguyên trạng thái đang trong phòng.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Chưa tới `ThoiGianBatDau - 15 phút` $\rightarrow$ hiển thị màn hình chờ mở phòng, JS hẹn tự refresh đúng `openJoinUtc + 2s` (tối đa 2 lần).
  - Đang có `YeuCauHuyBuoi == ChoDuyet` (`409`), đã quá `ThoiGianKetThuc + 2 giờ` (`400`), hoặc phiên đã bị chốt vắng mặt (`409`) $\rightarrow$ render màn hình lỗi `JoinFailed` (không bật Jitsi, không gắn LeaveGuard).
  - Bấm link `<a>` hoặc submit `<form>` (không có `data-bypass-leave-guard`) trong khi đang ở phòng $\rightarrow$ LeaveGuard chặn lại, gửi `LeaveBeacon?mode=explicit` trước khi chuyển trang.
- **Hậu điều kiện:** Điểm danh được ghi nhận, Jitsi hoạt động ổn định, Reload trình duyệt không gây rời phòng oan.

### UC31.2: Tạm rời phòng (15p/30p), Vào lại phòng & Đồng bộ Real-time
- **Tóm tắt:** Người học/dạy có thể tạm rời phòng và quay lại trong giới hạn thời gian (15 phút với HS, 30 phút với GV); mọi thay đổi trạng thái được đồng bộ real-time sang màn hình đối phương.
- **Tác nhân:** Học sinh, Giáo viên.
- **Tiền điều kiện:** Người dùng đã điểm danh vào phòng (`GioVaoHocSinh != null` hoặc `GioVaoGiaoVien != null`), buổi học chưa hoàn thành và chưa bị hủy.
- **Dòng sự kiện chính:**
  1. Người dùng bấm *Rời khỏi phòng học* (`#studentLeaveForm`) hoặc *Tạm rời phòng dạy* (`#teacherLeaveForm`) $\rightarrow$ `POST /Classroom/Leave` $\rightarrow$ `POST api/tutoring/sessions/{id}/leave?mode=explicit`.
  2. Backend ghi `[SYS:HS_ROI=now]` hoặc `[SYS:GV_ROI=now]` vào `PhienHoc1V1.GhiChuBuoiHoc`, xóa tag `UNLOAD`, gửi `SafeNotifyAsync` tới đối phương.
  3. Màn hình người rời chuyển sang giao diện Vàng hiển thị đồng hồ đếm ngược 1 giây (`15:00` cho HS, `30:00` cho GV) và nút *Vào lại phòng*.
  4. Màn hình đối phương nhận sự kiện SSE `donet:notification-refresh` (từ SignalR `NotificationHub` $\rightarrow$ `NotificationStreamController`) kết hợp polling 4 giây `GET /Classroom/Status/{id}`: tự động cập nhật badge sang `"Tạm rời phòng"`, bật `#partnerLiveStatusBanner` và bộ đếm ngược 1 giây.
  5. Khi người rời bấm *Vào lại phòng* (`POST /Classroom/Rejoin` $\rightarrow$ `POST api/tutoring/sessions/{id}/join`), Backend xóa tag `ROI`/`UNLOAD`/`ABSENT`, gửi `SafeNotifyAsync` báo đã quay lại, và màn hình đối phương tự động cập nhật lại bình thường.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Học sinh bấm vào lại khi đã quá 15 phút (và giáo viên đang có mặt) $\rightarrow$ Backend chốt hoàn thành buổi học & trả `409 Conflict`.
  - Giáo viên bấm vào lại khi đã quá 30 phút (và rời trước `ThoiGianKetThuc`) $\rightarrow$ Backend chốt vi phạm hoàn tiền (100% hoặc 60%) & trả `409 Conflict`.
- **Hậu điều kiện:** Trạng thái rời/vào lại được ghi nhận nhất quán và hiển thị real-time cho cả 2 phía.

### UC31.3: Xử lý Đóng tab > 10 phút, Đăng xuất giữa ca & Vắng mặt 15 phút đầu giờ (TH1–3)
- **Tóm tắt:** Hệ thống tự động phát hiện và xử lý các tình huống đóng trình duyệt không quay lại quá 10 phút, đăng xuất tài khoản giữa ca học, vắng mặt sau 15 phút đầu giờ và rời phòng quá hạn.
- **Tác nhân:** Hệ thống (`SessionAutoCompletionService` chạy mỗi 15 giây; `AuthController.Logout`).
- **Tiền điều kiện:** Phiên học chưa hoàn thành nghiệm thu, không ở trạng thái hủy và không có yêu cầu hủy `ChoDuyet`.
- **Dòng sự kiện chính:**
  1. **Đóng trình duyệt > 10 phút (`Pass 0`):** Nếu tồn tại `UNLOAD` từ `pagehide`: nếu `UnloadUtc >= ThoiGianKetThuc` thì chỉ xóa `UNLOAD` (không phạt GV sau giờ); nếu `UnloadUtc < ThoiGianKetThuc` và quá 10 phút chưa có `KeepAlive`, Backend promote `UNLOAD` thành `ABSENT` + `LeaveUtc = UnloadUtc` (giữ nguyên mốc đóng tab gốc) và thông báo đối phương.
  2. **Đăng xuất giữa ca (`HandleUserLoggedOutAsync`):** Khi user bấm Đăng xuất (`_Layout.cshtml` có `data-bypass-leave-guard="true"`), `AuthController.Logout` quét các phiên đang diễn ra (`ThoiGianBatDau <= now + 15m` và `ThoiGianKetThuc > now`) mà user đã vào hoặc có `UNLOAD`, đánh dấu ngay `ABSENT` + `LeaveUtc` và thông báo đối phương.
  3. **Vắng mặt sau 15 phút đầu giờ (`Pass 1` tại `now >= ThoiGianBatDau + 15m`):**
     - Nếu cả 2 có mặt và chưa bị `ABSENT`: gắn `[SYS:STARTED_OK=1]`.
     - **TH1 (HS có mặt, GV vắng):** `AutoRefundNoShowSessionAsync(bothAbsent: false)` tạo `YeuCauHuyBuoi(DaDuyet, 100%)`, hoàn 100% học phí về ví HS, đặt `PhienHoc = VangMat`, `DatLich = DaHuy`, `LichRanh = DaHuy`.
     - **TH2 (GV có mặt, HS vắng):** `CompleteSessionInternalAsync` quyết toán chia tiền cho GV & Sàn theo `ChinhSachHoaHong`, đặt `PhienHoc = DaHoanThanh`, `DatLich = HoanThanh`.
     - **TH3 (Cả 2 cùng vắng):** `AutoRefundNoShowSessionAsync(bothAbsent: true)` hoàn 100% học phí cho HS với lý do cả hai bên không vào phòng đúng giờ.
  4. **Rời phòng quá hạn:**
     - **HS rời >= 15p (`Pass 1B`)** khi GV có mặt: tự động gọi `CompleteSessionInternalAsync` chốt ca & chia tiền cho GV.
     - **GV rời >= 30p (`Pass 1A`)** trước `ThoiGianKetThuc`: nếu rời **trước 50% thời lượng** $\rightarrow$ hoàn **100%** cho HS; nếu rời **từ 50% thời lượng trở đi** $\rightarrow$ hoàn **60%** cho HS và tất toán **40% còn lại** cho GV & Sàn theo `ChinhSachHoaHong`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - GV vừa Rejoin đúng lúc Pass 1A chạy $\rightarrow$ hàm `AutoRefundTeacherLeaveViolationAsync` tái kiểm tra `ParseTeacherLeaveTime` sau khi load DB và hủy thao tác phạt.
- **Hậu điều kiện:** Quyền lợi tài chính của học sinh và giáo viên được xử lý công bằng, tự động và minh bạch trên sổ cái.

### UC31.4: Kết thúc & Nghiệm thu buổi học & Quyết toán hoa hồng động
- **Tóm tắt:** Giáo viên xác nhận hoàn thành khi đạt tối thiểu 96% thời lượng (hoặc Worker tự động xử lý ở mốc quá hạn +2 giờ), giải phóng `KhoanTamGiu` và chia doanh thu theo `ChinhSachHoaHong` hiện hành.
- **Tác nhân:** Giáo viên, Admin, Hệ thống (`SessionAutoCompletionService` Pass 2).
- **Tiền điều kiện:** Buổi học chưa hủy, không có yêu cầu hủy `ChoDuyet`, chưa nghiệm thu, đã đến `ThoiGianBatDau`. Nếu do GV bấm: phải có `GioVaoGiaoVien != null`, không ở trạng thái tạm rời phòng, và thời điểm hiện tại `>= ThoiGianBatDau + 96% * duration`.
- **Dòng sự kiện chính:**
  1. GV bấm *Kết thúc buổi dạy — Đóng ca & Nhận tiền* (`POST /Classroom/Complete` hoặc `/Teacher/Classrooms/Complete`), hoặc Worker Pass 2 quét phiên quá `ThoiGianKetThuc + 2 giờ` có `teacherPresent == true`.
  2. Backend khóa `GetSessionLock(id)`, mở Transaction: gọi **trước** `WalletService.QuyetToanBuoiHocAsync(MaDatLich)`.
  3. `WalletService` khóa 2 ví (`Min/Max MaViTien`), đọc `ChinhSachHoaHong` hiệu lực (`HieuLuc && NgayApDung <= now && (HieuLucDen == null || HieuLucDen > now)`), tính `tienSan = Round(SoTien * TiLeSanNhan)`, `tienGiaoVien = SoTien - tienSan`.
  4. Giải phóng `KhoanTamGiu` (`DaGiaiPhong = true`, `studentWallet.SoDuDongBang -= SoTien`), ghi `PhanChiaDoanhThu`, cộng `teacherWallet.SoDuKhaDung += tienGiaoVien` và ghi `GiaoDichVi(QuyetToanDoanhThu)`.
  5. Cập nhật `PhienHoc1V1` (`DaHoanThanhNghiemThu = true`, `TrangThai = DaHoanThanh`, `KetThucThucTe = now`, xóa tag `[SYS:...]`), `DatLich = HoanThanh`, `LichRanhGiaoVien = HoanThanh`, Commit Transaction.
  6. Gửi thông báo cho HS (mời đánh giá) và GV (nhận tiền); SSE kích hoạt `refreshDonetWallet()` trên Navbar.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Học sinh gọi `/complete` $\rightarrow$ `403 Forbidden`.
  - GV chưa đạt 96% thời lượng, chưa vào phòng, hoặc đang tạm rời phòng $\rightarrow$ `400 Bad Request`.
  - Đang có yêu cầu hủy `ChoDuyet` hoặc đã nghiệm thu $\rightarrow$ `409 Conflict`.
  - Pass 2 quá +2h nhưng GV vắng (`!teacherPresent`) $\rightarrow$ tự chuyển sang `AutoRefundNoShowSessionAsync` hoàn 100% cho HS.
- **Hậu điều kiện:** Phiên học hoàn tất, tiền tạm giữ được giải phóng, thu nhập giáo viên và phí nền tảng được hạch toán đầy đủ.

---

## C. NHÓM HỦY LỊCH, CHÍNH SÁCH ĐỘNG & KIỂM DUYỆT HỦY

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC37A** | Gửi yêu cầu hủy buổi học 1-1 (HS theo chính sách động / GV 100%) | Học sinh / Giáo viên | Booking |
| **UC37B** | Admin phê duyệt / từ chối yêu cầu hủy & Hoàn tiền (100% / Một phần / 0%) | Admin | Quản trị / Tài chính |
| **UC38A** | Admin cấu hình Chính sách hủy động & Xem lịch sử phiên bản | Admin | Quản trị |

### UC37A: Gửi yêu cầu hủy buổi học 1-1
- **Tóm tắt:** Học sinh hoặc giáo viên gửi yêu cầu hủy lịch học kèm lý do; hệ thống tính số tiền dự kiến hoàn dựa trên vai trò người hủy và `ChinhSachHuy` gắn với đơn đặt lịch.
- **Tác nhân:** Học sinh, Giáo viên, Admin.
- **Tiền điều kiện:** `DatLich` chưa `HoanThanh` và chưa `DaHuy`, không có `YeuCauHuyBuoi` ở trạng thái `ChoDuyet` hoặc `DaDuyet`. HS chỉ được hủy trước giờ bắt đầu khi lịch chưa `DangDienRa`; GV được hủy trước `ThoiGianKetThuc`.
- **Dòng sự kiện chính:**
  1. HS bấm *Yêu cầu hủy* trên `/Student/Tutors?tab=bookings` (`#cancelBookingModal` hiển thị mốc giờ và % hoàn động từ `ChinhSachHuy`), hoặc GV bấm *Hủy buổi dạy* từ `/Teacher/Classrooms` / `TeacherRoom`.
  2. Nhập lý do ($\ge 5$ ký tự) và gửi (`POST api/tutoring/cancellations`).
  3. Backend (`RequestCancellationAsync`) xác định tỷ lệ hoàn:
     - Nếu **Giáo viên hoặc Admin** chủ động hủy: `DungHan = true`, hoàn **100%** (`booking.GiaTien`).
     - Nếu **Học sinh** hủy: kiểm tra `policy.DuDieuKienHoan(slotStart, now)` (`>= SoGioTruocBuoiHoc`). Đúng hạn áp dụng `policy.TiLeHoanTien` (`0.0..1.0`); trễ hạn áp dụng `0.0`.
  4. Tạo (hoặc ghi đè nếu bản cũ từng bị `TuChoi`) bản ghi `YeuCauHuyBuoi` ở trạng thái `ChoDuyet`.
  5. Gửi thông báo cho đối tác và tất cả Admin.
- **Dòng sự kiện phụ / Ngoại lệ:** Lý do $< 5$ ký tự / quá giờ cho phép $\rightarrow$ `400 Bad Request`; đã có yêu cầu `ChoDuyet`/`DaDuyet` $\rightarrow$ `409 Conflict`.
- **Hậu điều kiện:** `YeuCauHuyBuoi` ở trạng thái `ChoDuyet`; trong thời gian chờ duyệt, phòng học tạm khóa `/join` và `/complete`.

### UC37B: Admin phê duyệt / từ chối yêu cầu hủy & Hoàn tiền
- **Tóm tắt:** Admin xem xét yêu cầu hủy trong `/Admin/Moderation`; nếu duyệt, hệ thống xử lý hoàn tiền (100% hoặc một phần + tất toán phần còn lại) hoặc quyết toán toàn bộ khi hoàn 0đ.
- **Tác nhân:** Admin (`Authorize(Roles = "Admin")`).
- **Tiền điều kiện:** `YeuCauHuyBuoi` ở trạng thái `ChoDuyet`, `DatLich` chưa `HoanThanh`/`DaHuy`.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Moderation` (Tab 1), lọc theo trạng thái (`Tất cả` / `ChoDuyet` / `DaDuyet` / `TuChoi`) và chọn *Duyệt* hoặc *Từ chối* (`PUT api/tutoring/cancellations/admin/{id}/review`).
  2. **Nhánh Duyệt (`Approve = true`):**
     - Kiểm tra chống duyệt hủy hoàn tiền cho HS nếu cả `GioVaoHocSinh != null && GioVaoGiaoVien != null` (`409`).
     - Mở Transaction: xử lý ví **trước** khi đổi trạng thái:
       - Nếu `SoTienDuocHoan > 0`: gọi `HoanTienHuyLichAsync` hoàn 100% cho HS (nếu bằng giá gốc) hoặc hoàn một phần cho HS + tạo `PhanChiaDoanhThu` & trả phần còn lại cho GV và Sàn theo `ChinhSachHoaHong` (nếu `0 < SoTienDuocHoan < GiaTien`).
       - Nếu `SoTienDuocHoan == 0`: gọi `QuyetToanBuoiHocAsync` chia tiền GV & Sàn và tạo bản ghi `HoanTien(SoTienHoan = 0)`.
     - Cập nhật `YeuCauHuyBuoi = DaDuyet`, `DatLich = DaHuy`, `LichRanhGiaoVien = DaHuy`, `PhienHoc1V1 = VangMat`, Commit và thông báo HS & GV.
  3. **Nhánh Từ chối (`Approve = false`):** Cập nhật `YeuCauHuyBuoi = TuChoi`, giữ nguyên `DatLich`/`KhoanTamGiu`, thông báo người gửi.
- **Dòng sự kiện phụ / Ngoại lệ:** Yêu cầu đã xử lý trước đó hoặc hai bên đã điểm danh học $\rightarrow$ `409 Conflict`. Lỗi ví $\rightarrow$ Rollback, `400 Bad Request`.
- **Hậu điều kiện:** Dòng tiền tạm giữ được giải phóng đúng quy định, trạng thái lịch/phòng đồng bộ.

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
| **UC26** | Xem, Tìm kiếm, Đăng, Sửa, Xóa ẩn Bài viết & Bình luận | Học sinh / Giáo viên / Admin | Cơ sở |
| **UC27** | Bầu chọn (Vote +1/-1/Toggle) & Báo cáo vi phạm | Học sinh / Giáo viên / Admin | Cơ sở |
| **UC38B** | Admin xử lý Báo cáo Vi phạm (Ẩn nội dung / Khóa GV hoàn tiền / Bỏ qua) | Admin | Quản trị |

### UC26: Xem, Tìm kiếm, Đăng, Sửa, Xóa ẩn Bài viết & Bình luận
- **Tóm tắt:** Người dùng trao đổi trên diễn đàn `/Student/Community`: tìm kiếm/sắp xếp (`newest`, `votes`, `views`), đăng bài, xem chi tiết (tăng `LuotXem`), sửa/xóa ẩn bài viết và gửi/xóa ẩn bình luận.
- **Tác nhân:** Người dùng đã đăng nhập (`HocSinh`, `GiaoVien`, `Admin`); xem bài & chi tiết hỗ trợ `AllowAnonymous` ở tầng API.
- **Tiền điều kiện:** Bài viết/bình luận có `!DaXoaAn && TrangThai`.
- **Dòng sự kiện chính:**
  1. Người dùng vào `/Student/Community`, lọc theo từ khóa, chọn kiểu sắp xếp (`Mới nhất`, `Điểm bình chọn cao nhất`, `Lượt xem nhiều nhất`) và chuyển trang (`pageSize = 10`).
  2. Bấm `+ Đăng Bài Thảo Luận` (`POST /Student/Community/Create` $\rightarrow$ `POST api/community/posts`): kiểm tra `TieuDe >= 5` và `NoiDung >= 10` ký tự, lưu `BaiDang`, chuyển hướng sang trang chi tiết.
  3. Mở `/Student/Community/Details/{id}`: `GetPostDetailAsync` tăng `LuotXem += 1` và trả chi tiết kèm danh sách bình luận `!DaXoaAn`.
  4. Tác giả hoặc Admin có thể Sửa (`PUT api/community/posts/{id}`) hoặc Xóa ẩn (`DELETE api/community/posts/{id}` đặt `DaXoaAn = true; TrangThai = false`).
  5. Người dùng nhập bình luận ($\ge 2$ ký tự) gửi `POST /Student/Community/AddComment` $\rightarrow$ `AddCommentAsync` lưu `BinhLuan` và gửi thông báo có `linkLienKet = "/Student/Community/Details/{id}"` cho tác giả bài viết (nếu khác người bình luận). Chủ bình luận hoặc Admin có thể xóa ẩn (`DaXoaAn = true`).
- **Dòng sự kiện phụ / Ngoại lệ:** Không phải tác giả/Admin mà sửa/xóa $\rightarrow$ `403 Forbidden`; bài đã bị ẩn $\rightarrow$ `404 Not Found`.
- **Hậu điều kiện:** Dữ liệu bài viết/bình luận được lưu hoặc ẩn mềm toàn vẹn trong CSDL.

### UC27: Bầu chọn (Vote +1/-1/Toggle) & Báo cáo vi phạm
- **Tóm tắt:** Người dùng bình chọn hữu ích (`+1`) / không hữu ích (`-1`) theo nguyên tắc tối đa 1 phiếu/người/bài viết (có thể đổi chiều hoặc bấm lại để bỏ vote) và gửi báo cáo vi phạm cho bài đăng, bình luận hoặc người dùng.
- **Tác nhân:** Người dùng đã đăng nhập.
- **Tiền điều kiện:** Đối tượng không bị ẩn mềm (`!DaXoaAn`); người dùng chưa từng có báo cáo `ChoXuLy` hoặc `DaXuLy` cho cùng đối tượng và không tự báo cáo chính mình.
- **Dòng sự kiện chính:**
  1. **Vote AJAX:** Người dùng bấm `+1` hoặc `-1` $\rightarrow$ `tv4-community.js` (`initVoteButtons()`) khóa 2 nút trong `[data-vote-box]`, gọi `DonetApi.post('/Student/Community/Vote/' + postId, { diemVote })` $\rightarrow$ `POST api/community/posts/{id}/vote`.
  2. `ToggleVoteAsync` dùng `SemaphoreSlim` theo `MaBaiDang` + Transaction: nếu chưa vote thì thêm `Vote`; nếu bấm lại đúng nút đã chọn thì xóa `Vote` (`userVote = 0`); nếu bấm chiều ngược lại thì đổi `DiemVote`. Tính lại tổng `BaiDang.DiemVote` và cập nhật DOM tức thì.
  3. **Báo cáo vi phạm:** Bấm *Báo cáo* mở `#reportViolationModal`, nhập lý do ($\ge 5$ ký tự) và gửi (`POST /Student/Community/Report` $\rightarrow$ `POST api/community/reports`). Backend kiểm tra loại đối tượng (`BaiDang`/`BinhLuan`/`NguoiDung`), chặn tự báo cáo và chặn báo cáo Admin, tạo `BaoCaoViPham(TrangThai = ChoXuLy)`.
- **Dòng sự kiện phụ / Ngoại lệ:**
  - Hết phiên đăng nhập khi bấm Vote $\rightarrow$ `Program.cs` trả `401 JSON`, JS hiện Toast yêu cầu đăng nhập lại.
  - Đã gửi báo cáo `ChoXuLy` hoặc `DaXuLy` cho cùng đối tượng $\rightarrow$ `409 Conflict`.
  - Tự báo cáo chính mình hoặc báo cáo Admin $\rightarrow$ `400 Bad Request`.
- **Hậu điều kiện:** Điểm bình chọn chính xác; báo cáo vi phạm vào hàng chờ kiểm duyệt Admin.

### UC38B: Admin xử lý Báo cáo Vi phạm (Ẩn nội dung / Khóa tài khoản GV / Bỏ qua)
- **Tóm tắt:** Admin kiểm duyệt danh sách báo cáo vi phạm trên tab *Báo Cáo Vi Phạm Cộng Đồng* của `/Admin/Moderation`, quyết định xử lý vi phạm (ẩn bài/bình luận hoặc khóa tài khoản kèm hoàn tiền lịch 1-1) hoặc bỏ qua.
- **Tác nhân:** Admin (`Authorize(Roles = "Admin")`).
- **Tiền điều kiện:** Báo cáo đang ở trạng thái `ChoXuLy`.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Moderation?tab=reports`, lọc theo `Tất cả` / `ChoXuLy` / `DaXuLy` / `TuChoi`.
  2. **Nhánh xác nhận vi phạm (`hideContent = true`):**
     - Với `BaiDang`: bấm *Ẩn nội dung* $\rightarrow$ đặt `DaXoaAn = true; TrangThai = false`.
     - Với `BinhLuan`: bấm *Ẩn nội dung* $\rightarrow$ đặt `DaXoaAn = true`.
     - Với `NguoiDung`: bấm *Khóa tài khoản* $\rightarrow$ đặt `TaiKhoan.TrangThai = false`, `LyDoKhoa`, đổi `ApplicationUser.SecurityStamp` (thu hồi phiên đăng nhập tức thì). Nếu là **Giáo viên**, tự động đóng toàn bộ slot `Trong` thành `DaHuy`, hủy tất cả `DatLich` đang hoạt động chưa nghiệm thu, gọi `HoanTienHuyLichAsync` **hoàn 100%** học phí về ví từng học sinh và gửi thông báo cho học sinh.
     - Tự động đóng đồng bộ mọi báo cáo `ChoXuLy` khác cùng đối tượng (`DaXuLy`), gửi thông báo cảnh báo cho đối tượng vi phạm và kết quả cho người báo cáo.
  3. **Nhánh bỏ qua (`hideContent = false`):** Bấm *Bỏ qua* $\rightarrow$ cập nhật `TrangThai = TuChoi`, `DaXuLy = true`, thông báo người báo cáo.
- **Dòng sự kiện phụ / Ngoại lệ:** Báo cáo đã xử lý trước đó $\rightarrow$ `409 Conflict`; cố tình khóa tài khoản Admin $\rightarrow$ `400 Bad Request`.
- **Hậu điều kiện:** Nội dung vi phạm bị ẩn hoặc tài khoản vi phạm bị khóa an toàn không gây treo tiền Escrow của học sinh.

---

## E. NHÓM QUẢN TRỊ GIA SƯ 1-1 TOÀN HỆ THỐNG (ADMIN TV4 MỚI)

| ID | Tên Use Case | Tác nhân chính | Loại |
| :--- | :--- | :--- | :--- |
| **UC40** | Quản trị Lịch rảnh & Đặt lịch 1-1 toàn hệ thống | Admin | Quản trị |
| **UC41** | Giám sát danh sách Phiên học 1-1 & Vào `AdminRoom` chỉ đọc | Admin | Quản trị |
| **UC42** | Tra cứu Đánh giá buổi học 1-1 toàn hệ thống | Admin | Quản trị |

### UC40: Quản trị Lịch rảnh & Đặt lịch 1-1 toàn hệ thống
- **Tóm tắt:** Admin theo dõi toàn bộ `LichRanhGiaoVien` và `DatLich` của tất cả giáo viên và học sinh với bộ lọc đa tiêu chí.
- **Tác nhân:** Admin (`Authorize(Roles = "Admin")`).
- **Tiền điều kiện:** Đã đăng nhập Admin.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Tutoring/Slots`.
  2. Chọn bộ lọc: `teacherId`, `subjectId`, `status`, `fromDate` / `toDate` (BFF tự chuyển ngày VN sang khoảng UTC `[ToVnDayStartUtc .. ToVnDayEndUtc]`).
  3. BFF gọi song song `GET api/tutoring/schedule/admin` và `GET api/tutoring/bookings/admin`.
  4. Admin chuyển đổi giữa 2 tab *Lịch rảnh giáo viên* và *Lịch đã đặt 1-1*; từ tab Đặt lịch có thể bấm *Mở phòng học* (`/Classroom/Room/{MaPhienHoc}`) hoặc *Xem phiên* (`/Admin/Tutoring/Sessions?maDatLich={id}`).
- **Dòng sự kiện phụ / Ngoại lệ:** `fromDate > toDate` $\rightarrow$ BFF hiển thị thông báo lỗi trên `_ErrorBanner`.
- **Hậu điều kiện:** Dữ liệu hiển thị chính xác theo bộ lọc, không làm thay đổi trạng thái CSDL.

### UC41: Giám sát danh sách Phiên học 1-1 & Vào `AdminRoom` chỉ đọc
- **Tóm tắt:** Admin tra cứu tất cả phiên học 1-1 (bao gồm cả các ca đã hủy hoặc vắng mặt để giải quyết khiếu nại) và mở màn hình giám sát real-time `AdminRoom`.
- **Tác nhân:** Admin.
- **Tiền điều kiện:** Đã đăng nhập Admin.
- **Dòng sự kiện chính:**
  1. Admin mở `/Admin/Tutoring/Sessions`, lọc theo `maDatLich`, `status` (`ChuaDienRa`, `DangDienRa`, `DaHoanThanh`, `VangMat`), `fromDate` / `toDate` (`GET api/tutoring/sessions/admin`).
  2. Hệ thống hiển thị `GioVaoHocSinh`, `GioVaoGiaoVien`, `BatDauThucTe`, `KetThucThucTe`, trạng thái Phiên/Lịch/Hủy.
  3. Admin bấm *Giám sát phòng* (`GET /Classroom/Room/{id}`): `GetSessionByIdAsync` cho phép Admin đọc kể cả ca `DaHuy`. `ClassroomController.Room` render `AdminRoom.cshtml` (chỉ đọc, không gọi `/join`).
  4. `tv4-tutoring.js` tự đồng bộ mỗi 4 giây qua `GET /Classroom/Status/{id}` và SSE `donet:notification-refresh` để cập nhật badge điểm danh, tạm rời phòng, tạm mất kết nối và trạng thái hoàn thành.
- **Dòng sự kiện phụ / Ngoại lệ:** Phiên học không tồn tại $\rightarrow$ `404` / redirect kèm thông báo lỗi.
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
