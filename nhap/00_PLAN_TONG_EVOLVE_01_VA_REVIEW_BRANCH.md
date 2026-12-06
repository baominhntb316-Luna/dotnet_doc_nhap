# PLAN TỔNG (EVOLVE_01): KIẾN TRÚC TÁCH RIÊNG BACKEND – FRONTEND & ĐÁNH GIÁ MERGE CÁC NHÁNH GITHUB

**Ngày lập:** 03/12/2026  
**Người thực hiện:** Minh (Thành viên 4) & AI Architect  
**Repository GitHub:** `https://github.com/baominhntb316-Luna/DONET-ACADEMY.git`  
**Trạng thái:** Đang chờ duyệt (Chưa sửa mã nguồn dự án)

---

## PHẦN 1. XÁC NHẬN QUY TẮC GIT 2 LUỒNG (ĐÃ GHI NHỚ VÀO `AGENTS.md` — RULE 41)

Đã thực hiện pull `main` (`21ae1ee`) vào thư mục trung gian và đồng bộ an toàn:

```mermaid
flowchart LR
    GH["GitHub Repo<br/>DONET-ACADEMY"]
    MID["D:\CODE programe\DOTNET Pj\<br/>Main-pull_push-from-github-here<br/>(Kho sạch 100% khớp GitHub)"]
    DEV["D:\CODE programe\DOTNET Pj\<br/>DONET_Academy_Project<br/>(Kho làm việc nội bộ: có AGENTS.md, specs/)"]

    GH -->|"1. git pull / fetch"| MID
    MID -->|"2. Cập nhật có chọn lọc<br/>(KHÔNG ghi đè AGENTS.md, specs/)"| DEV
    DEV -->|"3. Copy ngược chỉ code dự án<br/>(LOẠI TRỪ AGENTS.md, specs/)"| MID
    MID -->|"4. git commit & git push<br/>(chỉ khi có lệnh)"| GH
```

* **Kết quả kiểm tra đồng bộ `main` hiện tại:**
  * `origin/main` có 1 file mới so với bản nội bộ là `phan_cong_plan.md` (đã sao chép bổ sung sang `DONET_Academy_Project`).
  * Toàn bộ mã nguồn C#/Razor/CSS/JS khớp 100% (chỉ khác ký tự xuống dòng CRLF/LF). Không có file tinh chỉnh nội bộ nào bị mất.
  * Quy tắc 2 luồng đã được ghi vĩnh viễn thành **Rule 41 (Mục I)** trong `DONET_Academy_Project\AGENTS.md`.

---

## PHẦN 2. PHÂN TÍCH TÁC ĐỘNG CỦA "EVOLVE_01" (TÁCH RIÊNG HOÀN TOÀN BACKEND & FRONTEND)

### 2.1. Bản chất của `evolve_01`
Theo yêu cầu mới của giảng viên (tương tự môn Công nghệ Phần mềm): **Backend và Frontend phải là 2 ứng dụng (2 host) chạy hoàn toàn độc lập**, giao tiếp qua HTTP/JSON API (và SignalR cho realtime), không gộp chung DbContext vào project Frontend MVC.

```mermaid
flowchart TB
    Browser["Trình duyệt người dùng<br/>(Chrome / Edge)"]

    subgraph HostFE["HOST 2: DONET_Academy.Web (Frontend MVC - Port 5128)"]
        MVC["Controllers (Areas: Student, Teacher, Admin, Public)"]
        Views["Razor Views + Bootstrap 5 + CSS Tokens + Mascot 2D SVG"]
        ApiClient["BackendApiClient (HttpClient + HTTP-only Cookie Bearer)"]
        SSE["NotificationStreamController (SSE Proxy)"]
    end

    subgraph HostBE["HOST 1: DONET_Academy.Backend (Backend Web API - Port 5129)"]
        API["REST API Controllers (/api/auth, /api/tutoring, /api/wallet, ...)"]
        AuthBE["ASP.NET Core Identity + BearerToken + SecurityStamp Middleware"]
        Hub["SignalR Hub (/hubs/notifications)"]
        Jobs["Background Services (Auto-complete PhienHoc1V1)"]
    end

    subgraph Shared["TẦNG DÙNG CHUNG & DỮ LIỆU"]
        Core["DONET_Academy.Core<br/>(55 Entities, Enums, Contracts/DTOs, Shared Interfaces)"]
        Infra["DONET_Academy.Infrastructure<br/>(ApplicationDbContext, Fluent API, Services, Migrations, Seeder)"]
        SQL[("SQL Server / Auto-Fallback InMemory")]
    end

    Browser <-->|"HTML/Razor + Form POST (AntiForgery) + Fetch nội bộ"| MVC
    Browser <-->|"SSE / EventSource"| SSE
    MVC --> ApiClient
    ApiClient <-->|"HTTP JSON + Authorization: Bearer"| API
    SSE <-->|"SignalR Client"| Hub
    API --> Infra
    AuthBE --> Infra
    Hub --> Infra
    Jobs --> Infra
    Infra --> Core
    MVC -.->|"CHỈ dùng DTOs & Enums (KHÔNG dùng DbContext)"| Core
    Infra <--> SQL
```

### 2.2. Đối chiếu ảnh hưởng lên Thiết kế Định hướng Ban đầu (trong Bộ não Dự án)

| Hạng mục trong Thiết kế Gốc | Bị ảnh hưởng bởi `evolve_01`? | Mức độ | Phân tích & Phương án xử lý |
| :--- | :---: | :---: | :--- |
| **Nền tảng .NET 10 + ASP.NET Core MVC** | **Giữ nguyên** | 0% | Cả 2 host đều dùng ASP.NET Core .NET 10. Frontend vẫn là MVC + Razor Views + Areas (`Student`, `Teacher`, `Admin`). |
| **55 Thực thể UML & 72 quan hệ + 8 phụ thuộc** | **Giữ nguyên 100%** | 0% | Toàn bộ 55 Entity POCO vẫn nằm trong `DONET_Academy.Core/Entities/`. |
| **EF Core Code First + SQL Server + `RowVersion`** | **Giữ nguyên 100%** | 0% | Toàn bộ `ApplicationDbContext`, Fluent API, Migrations vẫn nằm trong `DONET_Academy.Infrastructure`, chỉ đổi nơi đăng ký DI từ `Web/Program.cs` sang **`Backend/Program.cs`**. |
| **ASP.NET Core Identity (Khóa `int`)** | **Điều chỉnh cơ chế phiên** | Trung bình | Identity (`UserManager`, `SignInManager`, `RoleManager`) chuyển hẳn sang **Backend** phát hành Bearer Token (có kiểm tra `SecurityStamp`). **Frontend** dùng `CookieAuthentication` (HTTP-only, không lộ token ra JS) lưu giữ token để gọi Backend (mô hình **BFF — Backend-For-Frontend**). |
| **Cấu trúc Solution** | **Nâng cấp 3 $\to$ 4 Projects** | Trung bình | Thêm project **`DONET_Academy.Backend`**. **Cắt bỏ hoàn toàn** `<ProjectReference>` tới `DONET_Academy.Infrastructure` ra khỏi `DONET_Academy.Web.csproj`. |
| **Tầng `DONET_Academy.Core`** | **Mở rộng có kiểm soát** | Nhẹ | Bổ sung 2 thư mục chuẩn: `Contracts/` (chứa DTO Request/Response trao đổi qua JSON giữa BE–FE) và `Interfaces/` (chứa các Service Interface dùng chung giữa 5 thành viên để tránh vòng lặp tham chiếu). |
| **SignalR (Thông báo & Chat)** | **Điều chỉnh luồng** | Nhẹ | Hub chạy ở `Backend` (`/hubs/notifications`). `Web` làm proxy SSE (`/Account/NotificationStream`) hoặc kết nối có xác thực, tránh lộ Bearer Token sang trình duyệt. |
| **Design System (Arial, Vàng Hổ Phách, Trắng Be, Mascot 2D Rigging, Emil Animations)** | **Giữ nguyên 100%** | 0% | Không đổi 1 dòng thiết kế thẩm mỹ hay nhận diện thương hiệu. |
| **Cơ chế Auto-Detect Database (SQL Server / Fallback InMemory)** | **Chuyển sang Backend** | Nhẹ | Đặt logic Auto-Detect trong `DONET_Academy.Backend/Program.cs` và cấu hình `Mode: "Auto"` ở môi trường Development. |

> [!TIP]
> **Kết luận về `evolve_01`:** Kiến trúc gốc của dự án đã phân tầng sẵn (`Core` – `Infrastructure` – `Web`) nên việc tiến hóa lên `evolve_01` **KHÔNG làm gãy thiết kế lõi** (không phải bỏ MVC, không phải chuyển sang React/Angular, không phải bỏ 55 Entity hay SQL Server). Ta chỉ tách `DONET_Academy.Backend` làm API Host độc lập và để `DONET_Academy.Web` làm BFF/MVC Frontend thuần túy!

---

## PHẦN 3. KIỂM TRA & ĐÁNH GIÁ CHI TIẾT HAI NHÁNH: `TuanEm` (TV1) VÀ `Tl-30` (TV5)

### 3.1. Bảng So sánh Pháp y Kỹ thuật (Forensic Audit)

| Tiêu chí đánh giá | Nhánh `origin/TuanEm` (TV1 — 9 commits, 68 files) | Nhánh `origin/Tl-30` (TV5 — 1 commit, 15 files) |
| :--- | :--- | :--- |
| **Phù hợp với `evolve_01`?** | **Đạt ~85% (Đã tách 2 Host BE/FE)** | **Chưa đạt (0% — Vẫn là Monolith 1 Host cũ)** |
| **Cách truy cập Database** | `Web` KHÔNG reference `Infrastructure`, KHÔNG dùng `ApplicationDbContext`. Mọi thao tác qua `Tv1ApiClient` $\to$ `DONET_Academy.Backend`. | `Web` vẫn inject trực tiếp `ApplicationDbContext`, `IWalletService`, `IRevenueReportService` trong MVC Controllers. |
| **Xác thực & Bảo mật** | Đầy đủ: Identity thật, Bearer Token 30p, SecurityStamp middleware, Rate Limiting, AntiForgery, HTTP-only Cookie, Email confirmation/Reset Password, SignalR + SSE. | Đang dùng hàm giả `ResolveStudentUserIdAsync()` lấy học sinh đầu tiên trong DB (`FirstOrDefaultAsync()`). |
| **Chất lượng Nghiệp vụ Domain** | Tốt: Có đủ `ICurrentUserService`, `ITeacherEligibilityService` (`CanTeachAsync` cho TV4), `INotificationService`, `IPremiumWalletService`. | Rất tốt: `WalletService.cs` (716 dòng) & `RevenueReportService.cs` (137 dòng) cài đặt đủ 4 hàm lõi cho TV2 & TV4, có chia 80/20, VietQR, Escrow, Payouts. |
| **Bảo toàn UI/UX gốc DONET** | **KÉM (Điểm trừ lớn):** Đã xóa/rút gọn 5 view đẹp (`Admin/Dashboard`, `Admin/Users`, `Admin/TeacherVerifications`, `Admin/Settings`, `Home/Pricing`) xuống HTML tối giản; thêm hộp floating góc dưới phải lệch tông. | **TỐT:** Giữ nguyên nhận diện DONET, nối JS thật vào modal nạp tiền VietQR & ví giáo viên. |
| **Trải nghiệm chạy 1-click (`Run_Web_Demo.bat`)** | **Có vấn đề:** Bắt nhập biến môi trường mật khẩu tay trên PowerShell mới tạo được tài khoản demo; đổi `Mode` về `InMemoryDemo` thay vì `Auto`. | Hoạt động bình thường theo kiểu 1 host cũ. |
| **Tình trạng Kiểm chứng Build** | Có GitHub Actions `.github/workflows/tv1-build.yml`, nhưng tác giả ghi rõ máy cá nhân không có .NET SDK để test chạy thực tế trên trình duyệt/SQL Server. | Đã code trên cấu trúc cũ; chưa có API host. |

### 3.2. Phân tích Xung đột (Merge Conflicts) giữa `TuanEm` và `Tl-30`

Hai nhánh đụng độ trực tiếp trên **7 file cốt lõi** với triết lý kiến trúc hoàn toàn trái ngược:
1. `DONET_Academy.Web/Program.cs`: `TuanEm` xóa sạch DbContext/Identity khỏi Web và cấu hình Cookie + `HttpClient("Backend")`; `Tl-30` đăng ký `IWalletService` / `IRevenueReportService` ngay trong `Web/Program.cs`.
2. `DONET_Academy.Web/Areas/Student/Controllers/StudentFeatureControllers.cs`: `TuanEm` chuyển toàn bộ sang kế thừa `LegacyDemoController` gọi API; `Tl-30` viết trực tiếp `_db` và `_walletService` trong `WalletController`.
3. `DONET_Academy.Web/Areas/Teacher/Controllers/TeacherControllers.cs`: Tương tự xung đột kiến trúc 2 Host vs 1 Host.
4. `DONET_Academy.Web/Areas/Admin/Controllers/AdminControllers.cs`: Tương tự.
5. `DONET_Academy.Web/Areas/Admin/Views/Dashboard/Index.cshtml`: `TuanEm` rút gọn còn 3 dòng; `Tl-30` giữ layout gốc và gắn số liệu báo cáo doanh thu.
6. `DONET_Academy.Web/Views/Shared/_Layout.cshtml`: `TuanEm` thêm thanh floating + SSE; `Tl-30` cập nhật hiển thị số dư ví trên Navbar.
7. `DONET_Academy.Infrastructure/Data/DemoDataSeeder.cs`: Lệch tỷ lệ hoa hồng (`15%` cũ vs `20%` theo UML 80/20 mới của TV5).

---

## PHẦN 4. KHUYẾN NGHỊ CHIẾN LƯỢC MERGE & PHẢN HỒI CHO TỪNG THÀNH VIÊN

### 4.1. Thứ tự Ưu tiên Merge vào `main`

> [!IMPORTANT]
> **QUYẾT ĐỊNH ƯU TIÊN:**
> 1. **ƯU TIÊN SỐ 1 — GỘP NHÁNH `TuanEm` (TV1) VÀO `main` TRƯỚC** để chốt ngay bộ khung 2-Host `evolve_01` làm nền tảng duy nhất cho cả 5 thành viên.
> 2. **SAU KHI GỘP `TuanEm`**, tiến hành **1 nhịp "Chuẩn hóa Nền tảng `evolve_01`" trên `main`** (sửa 6 điểm yếu của `TuanEm` liệt kê ở mục 4.2, đặc biệt là khôi phục UI Admin/Pricing và di chuyển các Shared Interfaces về `DONET_Academy.Core/Interfaces/`).
> 3. **KHÔNG GỘP `Tl-30` (TV5) LÚC NÀY.** Báo cho TV5 pull `main` mới (sau khi có `evolve_01`), giữ lại nguyên vẹn 2 file Service lõi cực tốt của TV5 (`WalletService.cs`, `RevenueReportService.cs`), rồi bọc thêm API Controllers ở `DONET_Academy.Backend` và chuyển `DONET_Academy.Web` sang gọi API.

### 4.2. Danh sách 6 điểm cần báo / hiệu chỉnh đối với nhánh `TuanEm` (TV1)
1. **Di chuyển 4 Shared Interface sang `DONET_Academy.Core/Interfaces/`:** Hiện `ICurrentUserService`, `INotificationService`, `ITeacherEligibilityService`, `IPremiumWalletService` đang nằm trong `DONET_Academy.Backend/Services/`. Điều này gây **lỗi phụ thuộc vòng (Circular Dependency)** vì `DONET_Academy.Infrastructure` không thể reference `DONET_Academy.Backend` để `WalletService` (TV5) implement `IPremiumWalletService` hoặc `TutoringService` (TV4) gọi `ITeacherEligibilityService` / `INotificationService`!
2. **Khôi phục Giao diện UI chuẩn DONET ở 5 View bị cắt cụt:** `Admin/Dashboard`, `Admin/Users`, `Admin/TeacherVerifications` (khôi phục modal Apple đẹp), `Admin/Settings` (khôi phục tab chính sách hủy 48h, hoa hồng, cấp độ XP, báo cáo vi phạm cho TV3–TV5), và `Home/Pricing`.
3. **Bỏ lời gọi HTTP API đồng bộ bên trong `_AuthModal.cshtml`:** Hiện `@inject Tv1ApiClient` + `await Tv1Api.SendAsync("api/profiles/options")` chạy trên **mọi lần render `_Layout.cshtml`**, gây chậm/treo toàn bộ web nếu Backend chưa bật hoặc tải cao. Phải chuyển sang tải lazy bằng `fetch` khi mở modal hoặc cache `IMemoryCache`.
4. **Hợp nhất thanh trạng thái đăng nhập vào Navbar/Mascot Capsule:** Bỏ khung trắng `position-fixed bottom-0 end-0` thô kệch, đưa Hồ sơ + Chuông thông báo + Đăng xuất gọn gàng lên Top Navbar theo chuẩn nhận diện DONET.
5. **Khôi phục chế độ `Auto` (Auto-Detect SQL Server $\to$ Fallback InMemory) ở Development & hỗ trợ chạy 1-click trong `Run_Web_Demo.bat`:** Ở môi trường Development, cho phép cấu hình mật khẩu demo mặc định trong `appsettings.Development.json` (hoặc script `.bat` tự truyền env cục bộ) để bất kỳ thành viên nào bấm đúp `Run_Web_Demo.bat` là đăng nhập test được ngay mà không bị chặn.
6. **Chạy kiểm chứng thực tế `dotnet build` + `dotnet run` 2 Host trên máy có .NET 10 SDK** và rà soát migration SQL Server trước khi cả nhóm bám vào.

### 4.3. Danh sách 5 điểm cần báo cho nhánh `Tl-30` (TV5 — Thanh Sang) chỉnh sửa theo `evolve_01`
*(Khen ngợi trước: Logic nghiệp vụ trong `WalletService.cs` và `RevenueReportService.cs` viết rất chặt chẽ, giữ lại 90% code trong `Core` và `Infrastructure`!)*
1. **Tách khỏi Monolith:** Sau khi `main` đã gộp `evolve_01`, không được inject `ApplicationDbContext` hay `IWalletService` trực tiếp vào `DONET_Academy.Web` nữa.
2. **Tạo API Controllers mới trong `DONET_Academy.Backend/Controllers/`:**
   * `WalletApiController` (`/api/wallet/*`: số dư, lịch sử, khoản tạm giữ, khởi tạo VietQR, webhook).
   * `PayoutsApiController` (`/api/payouts/*`: quản lý tài khoản ngân hàng, tạo lệnh rút, Admin duyệt/từ chối).
   * `RevenueApiController` (`/api/revenue/teacher`, `/api/revenue/admin`).
3. **Thay hàm lấy user giả (`ResolveStudentUserIdAsync`) bằng `ICurrentUserService`** (của TV1) và gắn `[Authorize(Roles = ...)]` chuẩn.
4. **Sửa 3 chi tiết kỹ thuật quan trọng trong `WalletService.cs` (rất quan trọng để không gây lỗi khi TV4 gọi!):**
   * **Hỗ trợ Nested Transaction:** Trong `ExecuteInTransactionAsync`, bổ sung kiểm tra `if (!_db.Database.IsRelational() || _db.Database.CurrentTransaction != null) return await action();` — nếu không, khi TV4 mở Transaction tạo `DatLich` rồi gọi `TamGiuTienDatLichAsync`, SQL Server sẽ văng lỗi `The connection is already in a transaction`!
   * **Implement thêm `IPremiumWalletService.TruTienMuaPremiumAsync`** (contract của TV1) để luồng mua gói Premium hoạt động thật.
   * **Chuyển `IdempotencyKey` thành cột thật có Unique Index** trong `GiaoDichVi` (khớp UML `IdempotencyKey [UQ]`), thay vì nhét chuỗi `[Key:...]` vào cột `MoTa`, và bắt `DbUpdateConcurrencyException` cho `RowVersion`.
5. **Thống nhất tỷ lệ hoa hồng 80% Giáo viên / 20% Nền tảng** trong `DemoDataSeeder.cs` (sửa chỗ đang là `0.15` sang `0.20` cho khớp UML và code `WalletService`).

---

## PHẦN 5. HỆ THỐNG CÁC BẢN PLAN CHI TIẾT ĐI KÈM TRONG `Temp_bin`

* **`00_PLAN_TONG_EVOLVE_01_VA_REVIEW_BRANCH.md`** *(Tài liệu này)*: Quy tắc 2 luồng Git, phân tích `evolve_01`, kiểm toán nhánh `TuanEm` & `Tl-30`, chiến lược merge và feedback cho thành viên.
* **`01_PLAN_BACKEND_TV4_EVOLVE_01.md`**: Thiết kế chi tiết Backend Thành viên 4 (Minh) — 11 bảng, 5 module, Use Cases, Sequence Diagrams, Business Rules, Concurrency, REST APIs, cấu trúc file code theo `evolve_01`.
* **`02_PLAN_FRONTEND_EVOLVE_01.md`**: Phân tích chuyên sâu Frontend theo `evolve_01`, những gì giữ nguyên vs thay đổi, chiến lược BFF + Typed DTOs + khôi phục 5 view Admin/Pricing + kế hoạch nối Frontend cho TV4 không xung đột.
