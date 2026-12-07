# BÁO CÁO ĐỐI CHIẾU, ĐÁNH GIÁ & ĐỀ XUẤT CHỈNH SỬA ĐỒ ÁN DONET ACADEMY (NHÓM 11)

- **Đối tượng kiểm tra:** `BaoCao-Nhom11.docx` (*DONET ACADEMY — Xây dựng hệ thống học tập cho học sinh cấp 3*)
- **Tài liệu chuẩn đối chiếu:**
  1. **Mã nguồn hệ thống hiện hành** tại `D:\CODE programe\DOTNET Pj\DONET_Academy_Project` và nhánh chính thức tạm thời `deploy/render-postgres` (commit mới nhất `02a793d`).
  2. **Báo cáo đồ án mẫu tham khảo của giảng viên:** `BaoCao_DoAn_ClothesStore_MauThamKhao.docx` (*ClothesStore / AURA Techwear*).
  3. **Tiêu chuẩn trình bày báo cáo học thuật & Rubric chấm điểm đồ án môn Công nghệ .NET (Mã HP: 841467, Khoa CNTT — Trường ĐH Sài Gòn).**
- **Ngày lập báo cáo:** 07/12/2026

---

## TÓM TẮT ĐIỀU HÀNH (EXECUTIVE SUMMARY)

Báo cáo hiện tại của Nhóm 11 có nền tảng kỹ thuật tốt (CSDL **66 bảng** vượt xa yêu cầu tối thiểu 25 bảng, kiến trúc tách 2 host ASP.NET Core MVC + Web API gồm **23 API Controller / 175 endpoint**, có mô tả Data Dictionary đầy đủ 66 bảng, 10 truy vấn SQL và phần thiết kế gia sư AI khá chặt chẽ). Tuy nhiên, **báo cáo hiện tại đang chụp ở trạng thái quá cũ (commit `a577c74`, test cũ từ `73a18198`) và tồn tại nhiều lỗi hình thức, thiếu sót nội dung cốt lõi so với báo cáo mẫu của giảng viên**.

### 5 Rủi ro mất điểm nghiêm trọng nhất nếu nộp bản hiện tại

| Mức độ | Rủi ro / Lỗi phát hiện | Ảnh hưởng trực tiếp đến Rubric (10.00đ) |
| :--- | :--- | :--- |
| **Chí mạng (P0)** | **Sai mật khẩu demo chấm điểm (`3.2`):** Báo cáo ghi `Demo@2026` / `Admin@2026`, trong khi `launchSettings.json` cấu hình `Demo@2026!` / `Admin@2026!` (có dấu `!`). Nếu GV mở Visual Studio chạy mặc định và nhập mật khẩu trong báo cáo sẽ **không đăng nhập được**. | Mục 2 (**4.0đ**) & Mục 3 (**2.0đ**) |
| **Chí mạng (P0)** | **Thiếu toàn bộ luồng nghiệp vụ trọng tâm mới của hệ thống (đặc biệt TV4 + TV2 + TV5):** Chưa đặc tả Phòng học 1-1 Jitsi Live (điểm danh 15p trước giờ, rời phòng/vào lại, Worker 15s, quy tắc 96%, phạt GV, Ban cascade), chưa có Khóa AI khi thi tính giờ, Chống tua bài học, VietQR Sandbox trên SQL/Render, PostgreSQL/Docker/Render. | Mục 2 (**4.0đ**) & Mục 4 (**2.0đ** khi vấn đáp) |
| **Chí mạng (P0)** | **Còn nguyên mục nháp nội bộ & lỗi cắt cụt văn bản:** Để nguyên `Phụ lục D – Danh mục cần hoàn thiện trước khi nộp` (ghi "Điền họ tên giảng viên..."), link GitHub lỗi (`/main`), tên file SQL có dấu cách (`DONET_Acade my_...`), nhiều câu bị mất chữ (`"Gemini AI trong mô-đun ;"`), mâu thuẫn nội bộ về `lesson/ai` mission hooks. | Mục 3 (**2.0đ**) & Điểm trừ **-0.5đ** lỗi trình bày |
| **Nghiêm trọng (P0)** | **Sai cấu trúc so với báo cáo mẫu & lỗi bảng/đánh số:** Thiếu mục `1.5 Danh sách các chức năng` (kèm cột `"GV đánh giá các chức năng"`), thiếu khối `"Lưu ý"` & công thức `%CV` sau Biên bản, **bảng điểm cá nhân bị thừa 1 cột rỗng** làm lệch toàn bộ 5 dòng SV, trùng `Chức năng 11`, Mục lục thiếu `2.3.3` & `2.4.3`, nhảy cóc `Hình 2.11 → Hình 2.18` và `Bảng 2.6`. | Mục 3 (**2.0đ**) & Điểm trừ **-0.5đ** lỗi trình bày |
| **Nghiêm trọng (P1)** | **Thiếu trầm trọng ảnh màn hình, Test Case mới, Checklist & Danh sách API:** Chỉ có 12 ảnh giao diện (mẫu có 25 màn hình), thiếu hẳn ảnh Trang chủ, Phòng học 1-1, Cộng đồng, Admin Dashboard/Tutoring/Finance/Moderation; thiếu `Bảng 3.4 Checklist chức năng` và `Bảng 3.5 Danh sách API chính`; nhiều ảnh chụp bị trống dữ liệu. | Mục 2 (**4.0đ**) & Mục 3 (**2.0đ**) |

---

## PHẦN 1. ĐỐI CHIẾU BÁO CÁO NHÓM 11 VỚI HỆ THỐNG HIỆN TẠI (CODEBASE THỰC TẾ)

### 1.1. Lệch mốc phiên bản, nhánh mã nguồn và hạ tầng triển khai

| Hạng mục | Nội dung đang ghi trong Báo cáo Nhóm 11 | Thực tế trong mã nguồn hiện tại |
| :--- | :--- | :--- |
| **Nhánh & Commit** | `integration-review-20261205`, commit `a577c74` (và test `TC01–TC32` cũ từ `73a18198`) | Nhánh chính thức hiện tại: **`deploy/render-postgres`**, commit mới nhất **`02a793d`** (sau `a577c74` đã có thêm nhiều commit lớn: `db8db00`, `4e74e9b`, `da0dfe0`, `fb4bd41`, `9e9bd4e`, `0078bc6`, `8382101`, `8a9b036`, `13828cd`, `02a793d`). |
| **CSDL hỗ trợ** | Chỉ ghi SQL Server + InMemoryDemo | Đã hỗ trợ **3 chế độ**: SQL Server (`Microsoft.EntityFrameworkCore.SqlServer 10.0.14`), **PostgreSQL (`Npgsql.EntityFrameworkCore.PostgreSQL 10.0.3`)** kèm script `scripts/DONET_Academy_FullSchema_Postgres.sql`, và `InMemoryDemo`. |
| **Triển khai (Deploy)** | Ghi *"Chưa có domain/IP hoặc bằng chứng deploy"* (`1.4`, `3.1`, `Phụ lục D`) | Đã có `Dockerfile.backend`, `Dockerfile.web`, `render.yaml` (Render Singapore + PostgreSQL 16) và `docs/POSTGRES_RENDER.md`. Nếu đã có URL Render chạy thật, cần ghi rõ vào mục `1.4`, `3.1`, `3.2`. |
| **CI / GitHub Actions** | Chỉ nêu 1 workflow `tv1-build.yml` (`2.4.1`) | Hiện có **2 workflow**: `.github/workflows/tv1-build.yml` và `.github/workflows/p3-sqlserver.yml`. |
| **Project kiểm thử tự động** | `2.4.1` chỉ liệt kê `tests/TV1.ForeignKeys/` | Hiện có **4 project test**: `tests/P3.SqlServer`, `tests/TV1.ForeignKeys`, `tests/TV3.ExamActivity`, `tests/TV5.Finance` cùng các script `Test-TV1.ps1`, `Test-TV3.mjs`, `Test-TV3-exam-tabs.mjs`, `Test-TV3-learning.mjs`, `Test-TV3-logic.mjs`, `Test-TV5.ps1`, `Test-Integration-Review.mjs`. |

### 1.2. Sai lệch & thiếu sót về Luồng, Chức năng và Use Case theo từng phân hệ

#### A. Phân hệ TV4 — Gia sư 1-1, Phòng học trực tuyến, Hủy lịch, Đánh giá & Cộng đồng (Thiếu nhiều nhất)
Trong mục `2.1.3 Đặc tả luồng thao tác`, mảng TV4 hiện chỉ có 3 đoạn ngắn (2 mục bị đánh trùng số `Chức năng 11` và `Chức năng 15`), **bỏ sót hàng loạt luồng nghiệp vụ thực tế đã hoàn thiện sau đợt đại tu `9e9bd4e`**:

1. **Thiếu hoàn toàn đặc tả Phòng học trực tuyến 1-1 (`ClassroomController` + `TutoringSessionsController` + `TutoringService`):**
   - Nhúng phòng học video **Jitsi Meet** (`meet.jit.si` iframe) theo 3 giao diện chuyên biệt: `Classroom/StudentRoom.cshtml`, `Classroom/TeacherRoom.cshtml`, và `Classroom/AdminRoom.cshtml` (giám sát chỉ đọc).
   - **Cơ chế điểm danh phòng chờ `< ThoiGianBatDau` (quy tắc đã chốt mới nhất):** Phòng mở điểm danh trước giờ bắt đầu **15 phút** (`ThoiGianBatDau - 15p`). Trong khoảng 15 phút trước giờ học, nếu GV hoặc HS bấm *Tạm rời phòng* thì lập tức mất trạng thái "đã điểm danh"; chỉ từ mốc `>= ThoiGianBatDau` trở đi trạng thái "đã điểm danh lúc..." mới cố định ghi nhận sự hiện diện đầu tiên.
   - **Cơ chế Rời phòng / Vào lại phòng & Chống mất kết nối:**
     - HS rời phòng / mất kết nối `>= 15 phút` → hệ thống gắn `[SYS:HS_DROPPED=1]`, tự kết thúc buổi học và chuyển học phí cho GV.
     - GV rời phòng / mất kết nối `>= 30 phút` → phạt GV (chưa đạt ngưỡng hoàn thành hoặc vắng mặt thì hoàn **100%** cho HS; đã dạy một phần thì xử lý theo quy tắc phạt/hoàn tương ứng).
     - Cơ chế **KeepAlive** (`KeepAliveSessionAsync`) + **Unload Grace Window 6 giây** (`UnloadGraceSeconds = 6.0`) phân biệt F5 tải lại trang với đóng tab thật; đóng tab quá 10 phút tự đẩy thành vắng mặt.
     - Đăng xuất giữa buổi học tự động đánh dấu rời phòng.
   - **Tự động hóa bằng Background Worker 15 giây (`SessionAutoCompletionService : BackgroundService`):**
     - Đánh giá vắng mặt 15 phút đầu giờ (`EvaluateInitial15MinNoShowForSessionAsync` — 3 tình huống: cả 2 vắng, GV vắng, HS vắng).
     - Bảo vệ ngưỡng hoàn thành tối thiểu **96% thời lượng** (`GetRequiredCompletionUtc(startUtc, endUtc)`) trước khi cho phép hoàn tất buổi học.
     - Tự động hoàn tất & quyết toán học phí khi quá giờ kết thúc / quá hạn 2 giờ.
2. **Thiếu đặc tả các chức năng TV4 đã có giao diện và API đầy đủ:**
   - **Quản lý lịch rảnh giáo viên** (`/Teacher/Schedule`, `TutoringScheduleController`: tạo, sửa, xóa lịch trống, ràng buộc giá `50.000đ – 100.000.000đ`, chặn môn bị ẩn `MonHoc.TrangThai == false`).
   - **Đánh giá buổi học 1–5 sao** (`TutoringReviewsController`: mỗi `DatLich` hoàn thành chỉ đánh giá 1 lần, tự cập nhật `HoSoGiaoVien.DanhGiaTB`).
   - **Theo dõi / Bỏ theo dõi giáo viên** (đã có TC13–14 nhưng chưa có đặc tả luồng trong `2.1.3`).
   - **Chống spam hủy lịch:** Cooldown **15 phút** sau khi yêu cầu hủy bị `TuChoi`; nếu GV gửi hủy giữa buổi mà Admin từ chối thì gắn cờ rời phòng buộc GV quay lại dạy (`CancellationService.cs` dòng 630–661).
   - **Khóa tài khoản Ban Cascade (cho cả GV và HS):** Khi Admin khóa tài khoản, hệ thống tự động hủy & hoàn tiền an toàn cho các đặt lịch liên quan qua `CancelAndRefundBookingForBanAsync` kết hợp khóa đồng thời `BookingLocks` (`SemaphoreSlim` theo `MaDatLich`, khóa theo thứ tự tránh deadlock).
   - **Chính sách hủy động có phiên bản (`ChinhSachHuy`):** Admin có thể thay đổi số giờ báo trước (mặc định 48h) và tỷ lệ hoàn (mặc định 100%), các booking cũ vẫn giữ nguyên mã chính sách đã gắn lúc đặt.
3. **Sai lệch ở Truy vấn SQL (2) (`2.4.3` — `TutoringService.GetApprovedTutorsAsync`):**
   - Trong báo cáo, SQL (2) chỉ lọc `g.TrangThaiDuyet = 1 AND m.TrangThaiDuyet = 1 AND t.TrangThai = 1 AND m.MaMonHoc = @Mon`.
   - Trong code thực tế (`DONET_Academy.Infrastructure/Services/TutoringService.cs` dòng 340, 356–357), hệ thống **đã bổ sung điều kiện lọc môn học đang hoạt động** (`MonHoc.TrangThai = 1`) để tránh hiển thị gia sư/lịch rảnh thuộc môn đã bị Admin ẩn.

#### B. Phân hệ TV2 — Học thuật, Khóa học & Gia sư AI (Mâu thuẫn nội bộ & thiếu tính năng mới)
1. **Mâu thuẫn nội bộ trực tiếp trong báo cáo về nhiệm vụ `lesson` / `ai`:**
   - Mục `2.1.3 Chức năng 7` ghi: *"sự kiện ai chuyển sang khi tích hợp."*
   - Mục `2.1.3 Chức năng 10` ghi: *"lesson/ai cần đồng bộ."*
   - **Nhưng ngay trong chính Báo cáo ở `2.4.4 Bảng 2.6 Bước 6`** lại ghi: *"ghi nhận hoạt động cho nhiệm vụ 'Hỏi AI'"*!
   - **Thực tế trong code:** Đã tích hợp hoàn chỉnh cả hai!
     - `AiTutorService.cs` dòng 23 & 413 gọi `Tv2Shared.TryRecordMissionAsync(..., Tv2Rules.NhiemVuHoiAi, missionSourceId)`.
     - `CourseService.cs` dòng 24 & 505 gọi `Tv2Shared.TryRecordMissionAsync(..., Tv2Rules.NhiemVuHocBai, maBaiHoc)`.
2. **Bỏ sót 2 cơ chế chống gian lận quan trọng đã có trong code:**
   - **Khóa AI Tutor khi học sinh đang làm bài thi tính giờ** (`AiTutorService.cs` dòng 24 inject `IExamActivityService examActivity` — commit `da0dfe0`).
   - **Kiểm tra thời gian học tối thiểu trước khi đánh dấu hoàn thành bài giảng** (`CourseService.cs` dòng 423–481: `GhiNhanMoBaiAsync` + `Tv2Rules.ThoiGianHocToiThieuGiay(...)` — chặn bấm "Hoàn thành" ngay lập tức khi chưa mở/xem bài).
3. **Thiếu tên Model AI thực tế & lỗi mất chữ ở `1.4`:**
   - Mục `1.4` viết: *"Gemini AI trong mô-đun ; API key quản lý qua user-secrets."* (bị thiếu tên mô-đun trước dấu `;`).
   - Toàn bộ mục `1.4` và `2.4.4` **chưa nêu tên model Gemini** đang dùng trong `Tv2GeminiTextGenerator.cs` dòng 16 & 38: mặc định **`gemini-flash-lite-latest`** gọi qua REST API **`v1beta/models/{Model}:generateContent`**, tự thử lại 1 lần sau ~1,2 giây khi gặp HTTP `429`/`503`.

#### C. Phân hệ TV3 — Thi trực tuyến, Bài tập & Nhiệm vụ XP
- Bỏ sót `ExpiredDraftWorker : BackgroundService` (`DONET_Academy.Backend/BackgroundJobs/ExpiredDraftWorker.cs`) trong bảng công nghệ `1.4`.
- Chưa cập nhật cải tiến giữ dữ liệu đề thi & bài giao khi giáo viên mở nhiều tab (`fb4bd41`) và cung cấp trạng thái lượt thi tính giờ cho TV2 qua `IExamActivityService` (`db8db00`).

#### D. Phân hệ TV5 — Ví, VietQR Sandbox, Tài chính & Kiểm tra dữ liệu
1. **Ghi SAI điều kiện bật Nạp tiền mô phỏng (`2.1.3 Chức năng 13` & `3.2`):**
   - Báo cáo ghi: *"Điều kiện trước: Development + InMemoryDemo"* và *"Nạp/rút demo chỉ dùng Development/InMemoryDemo"*.
   - **Thực tế trong `Tv5FinanceController.cs` dòng 16–19:**
     `DemoEnabled => (env.IsDevelopment() && config.GetValue<bool>("Tv1:SeedDemo")) || config.GetValue<bool>("Tv5:EnableSandboxPayment");`
   - Nghĩa là VietQR Sandbox **chạy được trên cả SQL Server, PostgreSQL lẫn InMemoryDemo** ở môi trường `Development` (khi `Tv1:SeedDemo = true`), và chạy được cả trên **Render Production** khi bật `Tv5__EnableSandboxPayment=true` (commit `02a793d`).
2. **Bỏ sót thư viện & tính năng đã có trong code:**
   - **Sinh mã QR VietQR** bằng thư viện **`QRCoder` 1.6.0** (được khai báo trong `DONET_Academy.Web.csproj`, nhưng hoàn toàn không xuất hiện trong bảng `1.4 Công nghệ sử dụng`).
   - **Cấu hình Chính sách Hoa hồng động (`ChinhSachHoaHong`):** `Tv5FinanceController.cs` dòng 107–163 đã có đủ API xem, thêm mới và bật/tắt (`POST admin/commission`, `POST admin/commission/{id}/toggle`) kèm màn hình `Admin/Views/Finance/Commission.cshtml`. Báo cáo chỉ nói chung chung *"chính sách chia 80/20 theo đặc tả"*.
   - **Chặn dữ liệu nhập sai (SĐT, họ tên, số tài khoản ngân hàng)** đã được vá trong commit `02a793d` — rất có lợi để phản biện trực tiếp tiêu chí trừ 0.5đ *"Không kiểm tra dữ liệu hợp lệ"* trong Rubric!
3. **Thông tin ở mục `Hạn chế` (`Kết luận`) có 1 ý không còn chính xác hoàn toàn:**
   - Báo cáo viết: *"Thông báo cho giáo viên sau hoàn một phần còn hiển thị phần dư trước khi trừ hoa hồng."*
   - Kiểm tra `CancellationService.cs` dòng 607: Nội dung thông báo thực tế đã ghi rõ **`"Phần còn lại ({remainingAmount:N0} đ trước phí nền tảng) đã được quyết toán vào ví của bạn theo chính sách hoa hồng hiện hành."`** — đã có chữ minh bạch `"trước phí nền tảng"` nên không gây hiểu nhầm thành số tiền sau hoa hồng. (Riêng ý `KhoaHocTriThuc.GiaTien` đang là `decimal(18,0)` trong `DONET_Academy_FullSchema_SqlServer.sql` dòng 331 thay vì `bigint` là **chính xác**.)

### 1.3. Sai lệch ở Danh sách Màn hình (`2.2.2`), Ảnh chụp (`2.2.3`) và Hướng dẫn chạy (`3.2`)

1. **Lỗi chí mạng về mật khẩu đăng nhập chấm điểm (`3.2`):**
   - `DONET_Academy.Backend/Properties/launchSettings.json` cấu hình sẵn:
     - `"Tv1__AdminPassword": "Admin@2026!"`
     - `"Tv1__DemoPassword": "Demo@2026!"`
   - Trong khi bảng `3.2` của báo cáo lại ghi **`Demo@2026`** và **`Admin@2026`** (thiếu dấu `!`). Ngoài ra, báo cáo chỉ hướng dẫn chạy bằng CLI ở chế độ `InMemoryDemo` (mất dữ liệu khi restart), chưa trình bày cách mở `DONET_Academy.slnx` bằng **Visual Studio 2022/2026** (Multiple Startup Projects) kết hợp SQL Server LocalDB như thực tế giảng viên hay chấm.
2. **Danh sách màn hình `2.2.2` thiếu nhiều màn hình thực tế của Web MVC:**
   - Mã nguồn `DONET_Academy.Web` hiện có **57 View `.cshtml`** (25 Admin, 11 Student, 4 Teacher, 17 Root/Account/Classroom/Home).
   - Bảng `2.2.2` mới liệt kê **26 mã (`MH01–MH26`)**, bỏ sót các màn hình quan trọng đã có view thật:
     - **Phòng học 1-1 Live:** `/Classroom/Room/{id}` (`StudentRoom`, `TeacherRoom`, `AdminRoom`).
     - **Học sinh:** `/Student/Combinations` (Tổ hợp môn), `/Student/Courses/Details`, `/Student/Courses/Learn`, `/Student/Tutors/Book`, `/Student/Community/Details`.
     - **Giáo viên:** `/Teacher/Dashboard`.
     - **Quản trị viên (Admin):** `/Admin/Courses` (`Index`, `Create`, `Edit`, `Enrollments`), `/Admin/AcademicCatalog`, `/Admin/Combinations` (`Index`, `Students`), `/Admin/AiUsage`, `/Admin/Finance` (`Index`, `Commission`, `Payments`, `Revenue`, `Wallet`), `/Admin/Tutoring` (`Slots`, `Sessions`, `Reviews`), `/Admin/Users/Roles`, `/Admin/Users/Details`.
     - **Tài khoản:** `/Account/ForgotPassword`, `/Account/ResetPassword`, `/Account/ConfirmEmail`.
3. **Thiếu công nghệ truyền tải thời gian thực phía Web:**
   - Hệ thống dùng cả **SignalR** (`NotificationHub`, `Microsoft.AspNetCore.SignalR.Client 10.0.14`) và **Server-Sent Events (SSE — `NotificationStreamController.cs`)** để đẩy thông báo real-time lên trình duyệt, nhưng mục `1.4` mới nhắc sơ *"relay phía Web"*.

---

## PHẦN 2. PHÂN TÍCH BÁO CÁO MẪU (*CLOTHESSTORE*) — BỘ TIÊU CHUẨN CỦA GIẢNG VIÊN

Qua phân tích trực tiếp cấu trúc XML, bố cục và nội dung của `BaoCao_DoAn_ClothesStore_MauThamKhao.docx`, có thể rút ra **bộ tiêu chuẩn kỳ vọng của giảng viên Nguyễn Thanh Sang** cho học phần Công nghệ .NET (841467):

### 2.1. Tiêu chuẩn theo Rubric chấm điểm (10.00 điểm) & Quy định nộp bài

1. **Thang điểm chính thức (có mặt ngay sau trang bìa):**
   - **1.0đ:** Thiết kế CSDL (tối thiểu 25 bảng) + Viết API (bảo mật, phân quyền linh động, mã hóa mật khẩu).
   - **4.0đ:** Đầy đủ các chức năng theo danh sách đăng ký.
   - **2.0đ:** Trình bày báo cáo đầy đủ, hợp lý.
   - **2.0đ:** Slide + Trình bày báo cáo trước lớp, trả lời câu hỏi.
   - **1.0đ:** Làm việc nhóm hiệu quả.
   - **Điểm trừ (tối đa -0.5đ/lỗi):** Hiển thị không tốt trên nhiều màn hình/trình duyệt; Không kiểm tra dữ liệu hợp lệ; Lỗi giao diện, lỗi font; ...
2. **Quy định bắt buộc ngay dưới bảng điểm (mục `Lưu ý:`):**
   - **Nộp kèm:** Quyển báo cáo **bản cứng** + **Slide bản cứng**.
   - **Quy ước tính `%CV`:** Ghi rõ công thức chia đều trung bình (5 người = 20%/người), công thức quy đổi điểm cá nhân `(%CV × Điểm nhóm) / 20`, ngưỡng lệch tối đa 2 điểm, trần 10 điểm, và mức 0 điểm cho thành viên không tham gia.

### 2.2. Tiêu chuẩn về Bố cục & Cấu trúc Nội dung (theo mẫu *ClothesStore*)

| Phần | Yêu cầu bắt buộc rút ra từ Báo cáo Mẫu |
| :--- | :--- |
| **Đầu sách** | Trang bìa chuẩn SGU → Trang Nhận xét GV (nếu có) → **Biên bản đánh giá đồ án cuối kỳ** (đủ 3 bảng: Điểm chấm GV, Điểm cá nhân 6 cột thẳng hàng, Điểm đồ án nhóm 10đ) + **Khối `Lưu ý:`** → **Mục lục tự động** khớp 100% heading. |
| **Chương 1** | `1.1 Bối cảnh` → `1.2 Mục tiêu` (chia rõ End-user / Admin / Kỹ thuật) → `1.3 Phạm vi` (tách rõ **Phần đã làm** có số liệu định lượng cụ thể & **Phần không làm / mô phỏng**) → `1.4 Công nghệ sử dụng` (**Bảng 1.1** 3 cột: Thành phần \| Công nghệ \| Vai trò + đoạn giải thích ngắn) → **`1.5 Danh sách các chức năng`** (**bảng 2 cột**, cột 2 để trống **`GV đánh giá các chức năng`** để thầy chấm trực tiếp khi vấn đáp!) → `1.6 Kế hoạch & phân công` (**Bảng 1.2** Kế hoạch theo tuần + **Bảng 1.3** Phân công chi tiết kèm % đóng góp). |
| **Chương 2 — 2.1** | `2.1.1 Đối tượng sử dụng` (**Bảng 2.1** 3 cột + ghi chú kiểm tra phân quyền) → `2.1.2 Danh sách chức năng` (A. End-user, B. Admin) → `2.1.3 Đặc tả luồng thao tác`: mỗi chức năng trình bày bằng **bảng chuẩn 9 dòng** (`Tên chức năng`, `Mục tiêu`, `Người thực hiện`, `Dữ liệu vào`, `Dữ liệu ra`, `Điều kiện trước`, `Luồng chính` đánh số Bước 1..N kèm HTTP Method + route API, `Luồng lỗi/ngoại lệ` kèm câu thông báo lỗi cụ thể, `Quy tắc/ràng buộc`). |
| **Chương 2 — 2.2** | `2.2.1 Sitemap` (`Hình 2.1`) → `2.2.2 Danh sách màn hình` (**Bảng 2.2**) → `2.2.3 Screenshot giao diện`: chụp **đầy đủ ~20–25 màn hình trọng tâm** (cả End-user lẫn Admin) có **dữ liệu mẫu phong phú** (không để màn hình trống), đánh số liên tục `Hình 2.2..2.26`, dưới mỗi ảnh mô tả ngắn gọn input, nút bấm và kiểm tra hợp lệ. |
| **Chương 2 — 2.3** | `2.3.1 Mô hình ERD` (có **caption `Hình 2.x`**, rõ chữ, kèm tóm tắt các nhóm quan hệ) → `2.3.2 Lược đồ RDM` (ký hiệu gạch chân PK, `#` FK) → `2.3.3 Data Dictionary` (đủ bảng, đủ 5 cột: Cột \| Kiểu \| Khóa \| Null \| Mô tả/ràng buộc/hành vi xóa, có mục Index) → `2.3.4 Quy tắc dữ liệu quan trọng` → `2.3.5 Cài đặt CSDL` (connection string, các bước Migration/Seed/Script-Migration, **Bảng 2.3 Số lượng dữ liệu mẫu chính**). |
| **Chương 2 — 2.4** | `2.4.1 Kiến trúc thư mục & quy ước code` (sơ đồ kiến trúc có caption + **Bảng 2.4** mô tả từng thư mục + phân biệt rõ phần tự viết vs thư viện ngoài) → `2.4.2 Thiết kế module` (**Bảng 2.5** + request lifecycle) → `2.4.3 10 truy vấn SQL tiêu biểu` (Mục đích, Đầu vào, Đầu ra, Đối chiếu code, Khối SQL sạch) → `2.4.4 Thiết kế AI/Chatbot` (**Bảng 2.6** Quy trình xử lý, **Bảng 2.7** Intent/Prompt theo nghiệp vụ, giới hạn/fallback). |
| **Chương 3** | `3.1 Môi trường phát triển & triển khai` (**Bảng 3.1** 3 cột có phiên bản cụ thể) → `3.2 Hướng dẫn cài đặt/chạy để chấm điểm` (**Bảng 3.2** URL + tài khoản đăng nhập chấm điểm + hướng dẫn từng bước bấm chạy + ghi chú **đường dẫn tương đối**) → `3.3 Test cases` (**Bảng 3.3** phủ đều mọi phân hệ, điền đầy đủ cột `KQ thực tế` + tóm tắt các bài test tự động). |
| **Kết luận** | `Kết quả đạt được` (có số liệu định lượng: bao nhiêu Controller, Endpoint, Bảng, Màn hình + **Bảng 3.4 Checklist chức năng** với trạng thái `Hoàn thành` / `Mô phỏng` / `Không thực hiện`) → `Hạn chế` (phân loại rõ theo nhóm: Thời gian, Bảo mật, Hiệu năng, AI, Kiểm thử, Triển khai) → `Hướng phát triển` (gắn trực tiếp với các hạn chế vừa nêu). |
| **Phụ lục & Slide** | `A. Mã nguồn & cây thư mục` → `B. File .sql & dữ liệu mẫu` → `C. Ảnh màn hình` → `D. Bảng phân công` → **`E. Danh sách API chính (Bảng 3.5)`** → `F. Biên bản đánh giá` → `G. Danh sách chức năng đăng ký` → Mục nhắc **`SLIDE POWER POINT`** (tuyệt đối không để bảng TODO nháp). |

### 2.3. Tiêu chuẩn Hình thức Word & Học thuật Hiện hành
- Khổ giấy A4 (`21 × 29.7 cm`), lề trái rộng để đóng gáy (`3.0 cm`), lề trên/dưới/phải chuẩn (`2.0–2.5 cm`). *(Điểm cộng: Báo cáo Nhóm 11 đã dùng đúng khổ A4 `11906×16838 twips`, lề trái 3.0cm, phải 2.3cm, trên 2.3cm, dưới 2.2cm — tốt hơn cả file mẫu đang để khổ Letter!)*
- Font chữ đồng nhất (Times New Roman cỡ 13pt cho nội dung chính, giãn dòng 1.3–1.5, căn đều `Justify`), không trộn font lạ gây lỗi ký tự tiếng Việt.
- **Đánh số `Hình X.Y` và `Bảng X.Y` liên tục, không nhảy số, không để bảng/hình không tên**, có Danh mục Hình ảnh & Danh mục Bảng biểu (nếu muốn tăng điểm chuẩn học thuật).
- Không để Header/Footer hoặc số trang xuất hiện trên Trang bìa; số trang đánh liên tục từ phần nội dung.
- Mục lục tự động (TOC) phải nhấn `Update Entire Table` trước khi xuất PDF/in ấn, không để heading rỗng hay heading thường không gán Style.

---

## PHẦN 3. MA TRẬN ĐỐI CHIẾU CHI TIẾT: BÁO CÁO NHÓM 11 vs BÁO CÁO MẪU & TIÊU CHUẨN

### 3.1. Bảng đối chiếu tổng thể từng hạng mục

| Hạng mục | Báo cáo Mẫu (*ClothesStore*) | Báo cáo Nhóm 11 hiện tại | Đánh giá |
| :--- | :--- | :--- | :--- |
| **Trang bìa** | Đủ thông tin trường/khoa/HP/đề tài/nhóm/ngày tháng | Có đủ thông tin nhưng **dính chữ thiếu khoảng trắng** (`Giảng viên hướng dẫn:Nguyễn Thanh SangNhóm:11`, `3124560057–`), ngày tháng ghi `tháng 11 năm 2026` (hiện là tháng 12/2026). | **Lỗi trình bày** |
| **Biên bản đánh giá & Lưu ý** | Đủ 3 bảng thẳng hàng + khối **`Lưu ý:`** (nộp bản cứng + slide + công thức `%CV`) | Có 3 bảng nhưng: (1) `Nhóm lớp:02` thiếu dấu cách; (2) **Bảng `Điểm cá nhân` có 7 ô dữ liệu trên 6 cột tiêu đề** (thừa 1 ô rỗng giữa MSSV và Họ tên ở cả 5 SV); (3) **Thiếu hoàn toàn khối `Lưu ý:` & công thức `%CV`**. | **Chưa đạt (P0)** |
| **Mục lục (TOC)** | Khớp đầy đủ tất cả mục cấp 1–3 | **Thiếu `2.3.3 Data Dictionary` và `2.4.3 Các truy vấn SQL tiêu biểu`** (vì trong bài 2 mục này không được gán style `Heading3`!). Ngược lại, có 1 dòng **`Heading3` rỗng** ở cuối `3.3` (P773). | **Chưa đạt (P0)** |
| **1.1 – 1.3 Tổng quan & Phạm vi** | Nêu rõ số liệu định lượng (27 controller, 165 endpoint, 38 trang) + tách rõ làm / không làm | Chưa có số liệu định lượng tổng thể (23 API Controller, 175 endpoint, 57 Razor Views, 66 bảng); chỉ ghi nhánh cũ `integration-review-20261205`, commit `a577c74`. | **Đạt một phần** |
| **1.4 Công nghệ sử dụng** | Bảng 1.1 (3 cột) + giải thích khung công nghệ | Bảng không đánh số, chỉ 2 cột; **lỗi câu mất chữ** (`"Gemini AI trong mô-đun ;"`); thiếu **Jitsi Meet**, **QRCoder 1.6.0**, **PostgreSQL/Npgsql**, **Docker/Render**, **SSE**, **BackgroundService Workers**, **Visual Studio**, tên model **`gemini-flash-lite-latest`**. | **Chưa đạt (P0)** |
| **1.5 Danh sách chức năng (kèm cột GV chấm)** | Bảng 2 cột ngay ở Chương 1 (`1.5`), có cột trống **`GV đánh giá các chức năng`** | **Không có ở Chương 1!** Bị đẩy xuống `Phụ lục F` dạng đoạn văn dài và **không có cột GV đánh giá**. | **Thiếu (P0)** |
| **1.6 Kế hoạch & phân công** | Có **2 bảng**: `Bảng 1.2` Kế hoạch theo tuần + `Bảng 1.3` Phân công | Đánh số `1.5`, chỉ có 1 bảng phân công (không đánh số), **thiếu bảng Kế hoạch thực hiện theo giai đoạn/tuần**. | **Đạt một phần** |
| **2.1.1 – 2.1.2 Đối tượng & DS chức năng** | Bảng 2.1 (3 cột) + DS phân nhóm End-user / Admin | Đầy đủ vai trò & chức năng cấp cao, rõ ràng; chỉ cần đánh số bảng (`Bảng 2.1`) và cập nhật thêm phòng học 1-1 / khóa AI khi thi / hoa hồng động. | **Đạt** |
| **2.1.3 Đặc tả luồng thao tác** | **Bảng chuẩn 9 dòng** cho từng chức năng, có HTTP route + bước 1..N + thông báo lỗi rõ ràng | Trình bày dạng văn bản rời (không kẻ bảng), **trùng số `Chức năng 11`** (nhảy bỏ `Chức năng 12`), mất nhãn `Quy tắc/ràng buộc:` ở CN11 thứ 2, **mâu thuẫn nội bộ ở CN7 & CN10** (`lesson/ai`), sai điều kiện ở CN13, và **thiếu toàn bộ luồng Phòng học 1-1 Jitsi, Đánh giá, Lịch rảnh GV, Theo dõi GV, Ban cascade, Khóa AI khi thi**. | **Chưa đạt (P0)** |
| **2.2.1 – 2.2.2 Sitemap & DS màn hình** | Hình 2.1 + Bảng 2.2 đầy đủ các trang thật | Có `Hình 2.1`, bảng `2.2.2` chưa đánh số và mới kê 26/57 màn hình (thiếu Phòng học 1-1, Tổ hợp môn, Teacher Dashboard, loạt trang Admin Học thuật/Tài chính/Gia sư). | **Đạt một phần** |
| **2.2.3 Screenshot giao diện** | **25 màn hình** (30 ảnh tổng cộng), có dữ liệu thật, đánh số `Hình 2.2..2.26`, mô tả input/nút/validation | Chỉ có **12 ảnh chụp giao diện** (16 media tổng cộng), chụp từ bản cũ `a577c74`; **2 hình cuối ghi `"Hình bổ sung"` không đánh số**; thiếu hoàn toàn ảnh Trang chủ, Phòng học 1-1, Cộng đồng, Kiểm duyệt, Admin Dashboard/Tutoring/Finance, Ví GV; một số màn hình chụp bị ít/trống dữ liệu (`MH09`, `MH14`, `Chấm bài`). | **Chưa đạt (P1)** |
| **2.3.1 – 2.3.5 Thiết kế CSDL** | ERD có caption + RDM + Data Dictionary + Quy tắc + Cài đặt + **Bảng 2.3 số lượng dữ liệu mẫu** | Rất mạnh về độ sâu: đủ **66 bảng Data Dictionary**, RDM rõ ràng. Tuy nhiên: **ERD không có caption `Hình 2.x`**, còn ghi chú nháp (`"cần đối chiếu cấu hình , không suy từ UML"`), thiếu bảng số lượng dữ liệu mẫu (`Bảng 2.3`), chưa đề cập PostgreSQL song song SQL Server. | **Đạt một phần** |
| **2.4.1 – 2.4.2 Kiến trúc & Module** | Sơ đồ `Hình 2.28` + `Bảng 2.4` thư mục + `Bảng 2.5` module | Sơ đồ bị **nhảy số thành `Hình 2.18`** (nhảy qua `Hình 2.12–2.17`); bảng module không đánh số; còn câu nháp (`"theo tài liệu "`) và câu nối lỗi ở P646 (`"ghi nhận hoạt động lesson/ai kiểm tra quyền dạy..."`); thiếu 3 project test & 1 workflow CI trong cây thư mục. | **Chưa đạt (P0)** |
| **2.4.3 10 truy vấn SQL tiêu biểu** | 10 truy vấn rõ mục đích, I/O, SQL | Trình bày mạch lạc, đối chiếu rõ tên hàm C#. Chỉ cần sửa **SQL (2)** (thêm `JOIN MonHoc` + `MonHoc.TrangThai = 1`), sửa lỗi trình bày khối SQL (10) (đang là đoạn văn thường P708 thay vì đóng khung bảng như SQL 1–9), và gán lại style `Heading3` để hiện trên Mục lục. | **Đạt một phần** |
| **2.4.4 Thiết kế Gia sư AI** | `Bảng 2.6` + `Bảng 2.7` + đánh giá/metrics | Nội dung tốt, có `Bảng 2.6` & `Bảng 2.7` khớp mẫu. Cần sửa **lỗi thiếu chữ tiêu đề cột 3 `Bảng 2.7`** (`" gia sư được hướng dẫn trả lời"` → `"Cách gia sư được hướng dẫn trả lời"`), bổ sung tên model `gemini-flash-lite-latest` và cơ chế khóa AI khi thi tính giờ. | **Đạt (cần sửa nhỏ)** |
| **3.1 – 3.2 Môi trường & Hướng dẫn chấm điểm** | Bảng 3.1 + Bảng 3.2 rõ ràng + đường dẫn tương đối | **Sai mật khẩu demo (`Demo@2026` vs `Demo@2026!`)**; nhánh/commit cũ; chỉ ưu tiên hướng dẫn `InMemoryDemo` CLI thay vì hướng dẫn chạy chuẩn bằng Visual Studio + SQL Server LocalDB (và đề cập PostgreSQL/Render). | **Chưa đạt (P0)** |
| **3.3 Test cases** | 26 TC thủ công + 18 unit test xUnit | `TC01–TC32` quá cũ (`73a18198`), `TC35` ghi **`"Chưa test SQL"`**, chia rời thành 3 bảng không đánh số, **thiếu toàn bộ TC cho Phòng học 1-1, Đánh giá, Cộng đồng, Kiểm duyệt, Ban cascade, Khóa AI khi thi, Chống tua bài, Validation SĐT/STK**, chưa thống kê 4 project test tự động. | **Chưa đạt (P1)** |
| **Kết luận & Hướng phát triển** | Có **`Bảng 3.4 Checklist chức năng`** + Hạn chế phân nhóm rõ | **Thiếu `Bảng 3.4 Checklist chức năng`**; mục `Hạn chế` ngắn (3 dòng), có 1 điểm lỗi thời về thông báo GV hoàn tiền một phần; chưa phân loại hạn chế theo mảng (Bảo mật, Hiệu năng, AI, Kiểm thử, Triển khai). | **Chưa đạt (P1)** |
| **Phụ lục & Slide** | Đủ A–G (có **`Bảng 3.5 Danh sách API chính`**) + `SLIDE POWER POINT` | **Còn nguyên `Phụ lục D – Danh mục cần hoàn thiện trước khi nộp`** (rất phản cảm khi GV đọc!); **link GitHub sai** (`/main`); **tên file SQL sai chính tả** (`DONET_Acade my_...`); **thiếu `Bảng 3.5 Danh sách API chính`**; **thiếu mục `SLIDE POWER POINT`**; cấp heading phụ lục không đều (`A–D` dùng Heading3, `E–F` dùng Heading2). | **Chưa đạt (P0)** |
| **Định dạng Word (XML)** | Font chưa thật đồng nhất (lẫn Calibri/Times/Arial), khổ Letter | **Điểm cộng:** Đúng khổ A4, lề chuẩn, Normal Times New Roman 13pt, có Header/Footer & số trang. **Điểm trừ:** Đánh số `Hình`/`Bảng` loạn (`Hình 2.11 → 2.18`, chỉ có `Bảng 2.6–2.7`), không dùng `Different First Page` nên Header/Footer có thể dính lên bìa nếu chung 1 Section, lẫn font `Segoe UI Symbol`. | **Cần tinh chỉnh** |

### 3.2. Danh sách các lỗi kỹ thuật/chính tả/nháp cần `Ctrl+F` sửa ngay trong `BaoCao-Nhom11.docx`

1. **Trang bìa (P9–P10, P15):** `Giảng viên hướng dẫn:Nguyễn Thanh SangNhóm:11`, `3124560057– Nguyễn Thế Bảo Minh`, `tháng 11 năm 2026`.
2. **Biên bản (P56 & TBL #3 / P62):** `Nhóm lớp:02 Thứ 2 Tiết 6-10`; bảng `Điểm cá nhân` có **7 cột dữ liệu** (`| 1 | 3124560025 | [ô trống] | Lê Trần Tuấn Em | 20% | | |`) lệch với 6 cột tiêu đề.
3. **Mục `1.4` (TBL #5):** `"Gemini AI trong mô-đun ; API key quản lý qua user-secrets."` → bị khuyết tên mô-đun (phải là `"Gemini AI (model gemini-flash-lite-latest) trong mô-đun AI Tutor (TV2); ..."`).
4. **Mục `2.1.3` (P190 & P217):** `"sự kiện ai chuyển sang khi tích hợp"` và `"lesson/ai cần đồng bộ"` → mâu thuẫn với `Bảng 2.6` và code đã hoàn thành.
5. **Mục `2.1.3` (P218 & P227):** Hai mục trùng tên **`Chức năng 11`** (`Đặt lịch gia sư` và `Hủy lịch và quyết toán`), bỏ qua `Chức năng 12`; dòng P235 bị mất chữ **`Quy tắc/ràng buộc:`**.
6. **Mục `2.2.3` (P326, P328) & `2.3.1` & `2.4.1` (P632):** 2 hình ghi `"Hình bổ sung."` không số, ERD không caption, sơ đồ kiến trúc nhảy vọt lên **`Hình 2.18`**.
7. **Mục `2.3.3` (P337) & `2.4.3` (P647):** Không gán `Heading3` nên **mất hút khỏi Mục lục**; thêm 1 đoạn `Heading3` rỗng ở P773.
8. **Mục `2.3.3` (TBL #621 dòng TV3):** `"cần đối chiếu cấu hình , không suy từ UML"` → thừa khoảng trắng trước dấu phẩy và là ghi chú nháp.
9. **Mục `2.4.2` (TBL #644 & P646):** `"PurchaseAsync, CompleteLessonAsync, AskAsync theo tài liệu "` (ghi chú nháp + dấu cách thừa); `"lấy trạng thái Premium và ghi nhận hoạt động lesson/ai kiểm tra quyền dạy và tạm giữ/quyết toán"` (mất dấu chấm phẩy/ngắt câu).
10. **Mục `2.4.3` (P708):** Truy vấn SQL (10) bị để dạng đoạn văn thường thay vì đặt trong khung bảng 1 ô giống SQL (1)–(9).
11. **Mục `2.4.4` (`Bảng 2.7` cột 3):** `" gia sư được hướng dẫn trả lời"` → thiếu chữ **`Cách`** ở đầu.
12. **Mục `3.2` (P744, P746, TBL #752):** Mật khẩu `Demo@2026` / `Admin@2026` sai so với `launchSettings.json` (`Demo@2026!` / `Admin@2026!`).
13. **Phụ lục A (P795):** `https://github.com/baominhntb316-Luna/DONET-ACADEMY/main` → URL 404 (đúng phải là `https://github.com/baominhntb316-Luna/DONET-ACADEMY` hoặc kèm `/tree/deploy/render-postgres`).
14. **Phụ lục C (P799):** `scripts/DONET_Acade my_FullSchema_SqlServer.sql` → dư dấu cách giữa `Acade` và `my`.
15. **Phụ lục D (P800–801):** Bảng `"Danh mục cần hoàn thiện trước khi nộp"` → **phải xóa bỏ toàn bộ** trước khi nộp!
16. **Phụ lục A–F:** `A, B, C, D` dùng `Heading3`, còn `E, F` lại dùng `Heading2` — cần thống nhất cùng cấp `Heading2`.

---

## PHẦN 4. ĐỀ XUẤT CHỈNH SỬA CỤ THỂ (THEO MỨC ƯU TIÊN P0 → P1 → P2)

### NHÓM P0 — BẮT BUỘC SỬA TRƯỚC KHI NỘP (Ưu tiên tối đa)

#### P0.1. Chuẩn hóa Trang bìa, Biên bản đánh giá & Khối `Lưu ý`
- Sửa trang bìa: thêm dấu cách đầy đủ, căn chỉnh thẳng hàng MSSV – Họ tên, cập nhật **`TP. Hồ Chí Minh, tháng 12 năm 2026`**.
- Sửa bảng `Điểm cá nhân từng thành viên nhóm`: xóa cột trống thừa ở 5 dòng sinh viên để đúng **6 cột** khớp tiêu đề (`STT | MSSV | Họ tên | %CV/100% | Điểm kết thúc HP | Ghi chú`).
- Thêm nguyên văn khối **`Lưu ý:`** ngay sau bảng `Điểm đồ án nhóm` (copy từ báo cáo mẫu *ClothesStore*: quy định nộp bản cứng báo cáo + slide bản cứng, và công thức quy đổi điểm cá nhân theo `%CV` cho nhóm 5 người = 20%/người).

#### P0.2. Tái cấu trúc Mục lục & Di chuyển Danh sách chức năng đăng ký lên mục `1.5`
- Di chuyển nội dung `Phụ lục F (Danh mục chức năng đã đăng ký)` lên **`1.5 Danh sách các chức năng`** ngay trong Chương 1, trình bày dạng **Bảng 2 cột** đúng chuẩn mẫu:
  - Cột 1: `Danh sách chức năng (I. Quản trị viên – 28 mục; II. Người dùng HS & GV – 24 mục)`
  - Cột 2: **`GV đánh giá các chức năng`** (để trống cho giảng viên tích chấm).
- Đổi `1.5 Kế hoạch thực hiện và phân công` hiện tại thành **`1.6 Kế hoạch thực hiện và phân công`**, bổ sung thêm `Bảng 1.2. Kế hoạch thực hiện theo tuần/giai đoạn` trước `Bảng 1.3. Bảng phân công thành viên`.
- Gán lại style `Heading3` cho `2.3.3` và `2.4.3`, xóa đoạn `Heading3` rỗng P773, chuẩn hóa Phụ lục `A–G` cùng `Heading2`, sau đó bấm chuột phải Mục lục → **`Update Field → Update entire table`**.

#### P0.3. Cập nhật mục `1.4 Công nghệ sử dụng` (Mẫu Bảng 1.1 sẵn sàng dùng)

**Bảng 1.1. Công nghệ sử dụng trong hệ thống DONET ACADEMY**

| Thành phần | Công nghệ / Phiên bản | Vai trò trong đồ án |
| :--- | :--- | :--- |
| Ngôn ngữ & nền tảng | C#, .NET 10, ASP.NET Core | Phát triển toàn bộ Backend API, Web MVC, Background Workers và kiểm thử tự động |
| Frontend (Web Host) | ASP.NET Core MVC, Razor View (`.cshtml`), Bootstrap 5, HTML5/CSS3, Modular JS | Giao diện người dùng (57 trang View theo Area Student/Teacher/Admin); MVC Controller gọi `BackendApiClient`, không truy cập trực tiếp `DbContext` |
| Backend (API Host) | ASP.NET Core Web API (23 Controller, 175 Endpoint), Dependency Injection | Cung cấp RESTful API, xử lý nghiệp vụ tập trung theo tầng Service/Repository, DTO và kiểm tra hợp lệ |
| Cơ sở dữ liệu & ORM | Entity Framework Core 10 (Code First), SQL Server / LocalDB, PostgreSQL (`Npgsql 10.0.3`), InMemoryDemo | Quản lý lược đồ 66 bảng, Migration, giao dịch (`Transaction`) và kiểm soát đồng thời (`RowVersion`, `SemaphoreSlim`) |
| Xác thực & phân quyền | ASP.NET Core Identity (`int` key), Bearer Token, Cookie Authentication | Mã hóa mật khẩu băm, phân quyền linh động theo vai trò (`HocSinh`, `GiaoVien`, `Admin`), thu hồi phiên qua `SecurityStamp` |
| Thời gian thực & Video | SignalR (`NotificationHub`), Server-Sent Events (SSE), Jitsi Meet (`meet.jit.si` iframe) | Thông báo tức thời hai chiều và phòng học trực tuyến 1-1 cho Học sinh, Giáo viên và Admin giám sát |
| Trợ lý AI | Google Gemini REST API (`v1beta`, model mặc định `gemini-flash-lite-latest`) | Gia sư AI “Bé Chim Hoàng Anh” hỗ trợ hỏi bài văn bản + tối đa 3 ảnh, quản lý quota ngày theo gói Free/Premium |
| Tác vụ nền & Tiện ích | `IHostedService` / `BackgroundService` (`SessionAutoCompletionService`, `ExpiredDraftWorker`), `QRCoder` 1.6.0 | Tự động đóng phiên học 1-1 mỗi 15 giây (no-show, 96%, rời phòng), thu hồi bài thi quá hạn và tạo mã VietQR Sandbox |
| Quản lý mã nguồn & Triển khai | Git, GitHub, GitHub Actions (2 workflows), Docker (`Dockerfile.backend`/`.web`), Render (Singapore) | Quản lý phiên bản theo nhánh, tự động build/test CI, chạy local (Visual Studio / CLI) và đóng gói triển khai cloud |

#### P0.4. Chuẩn hóa & Bổ sung mục `2.1.3 Đặc tả luồng thao tác` (Dạng Bảng 9 dòng chuẩn mẫu)
1. **Chuyển toàn bộ các chức năng trong `2.1.3` sang dạng bảng 9 dòng** (giống báo cáo mẫu *ClothesStore*): `Tên chức năng | Mục tiêu | Người thực hiện | Dữ liệu vào | Dữ liệu ra | Điều kiện trước | Luồng chính (Bước 1..N kèm route/API) | Luồng lỗi/ngoại lệ | Quy tắc/ràng buộc`.
2. **Sửa lỗi trùng `Chức năng 11`** và cập nhật các luồng bị sai/mâu thuẫn:
   - `Chức năng 6 (Mua khóa học & Học bài)`: bổ sung cơ chế **kiểm tra thời gian học tối thiểu** (`GhiNhanMoBaiAsync` / `ThoiGianHocToiThieuGiay`) và **tự động ghi nhận nhiệm vụ ngày `lesson`**.
   - `Chức năng 7 (Trợ lý AI)`: bổ sung **chặn sử dụng AI khi đang làm bài thi tính giờ** (`IExamActivityService`), nêu rõ model `gemini-flash-lite-latest`, và sửa câu nháp thành **tự động ghi nhận nhiệm vụ ngày `ai`** khi trả lời thành công.
   - `Chức năng 10 (Nhiệm vụ ngày & XP)`: xóa `"lesson/ai cần đồng bộ"`, khẳng định đã đồng bộ đầy đủ cả 4 loại nguồn (`exam`, `assignment`, `lesson`, `ai`).
   - `Chức năng 13 (Nạp ví VietQR Sandbox)`: sửa điều kiện trước thành `Development (Tv1:SeedDemo=true)` (chạy được trên cả SQL Server, PostgreSQL và InMemoryDemo) hoặc `Tv5:EnableSandboxPayment=true`, bổ sung bước sinh mã QR bằng `QRCoder`.
3. **Bổ sung các bảng đặc tả luồng đang bị thiếu (mẫu chuẩn sẵn sàng dán):**

**Mẫu bổ sung A — Chức năng 12: Quản lý lịch rảnh & Tham gia phòng học 1-1 trực tuyến (TV4)**

| Trường | Nội dung đặc tả |
| :--- | :--- |
| **Tên chức năng** | Công bố lịch rảnh và tham gia phiên học trực tuyến 1-1 |
| **Mục tiêu** | Cho phép giáo viên mở ca dạy 1-1 và tổ chức buổi học video trực tuyến có kiểm soát điểm danh, thời lượng và tự động quyết toán học phí. |
| **Người thực hiện** | Giáo viên (GV), Học sinh (HS), Quản trị viên (QTV – chế độ giám sát) |
| **Dữ liệu vào** | Khung giờ dạy (`ThoiGianBatDau`, `ThoiGianKetThuc`, `MaMonHoc`, `GiaTien`); mã phòng/phiên học (`MaPhienHoc`), tín hiệu nhịp tim (`KeepAlive`), thao tác rời/vào lại phòng. |
| **Dữ liệu ra** | Lịch rảnh đã công bố; trạng thái phiên học (`ChoBatDau`, `DangDienRa`, `HoanThanh`, `DaHuy`), thời gian điểm danh, kết quả quyết toán/hoàn tiền tự động. |
| **Điều kiện trước** | GV & môn học đã được duyệt (`DaDuyet`), môn đang mở (`MonHoc.TrangThai = 1`), lịch đã được HS đặt và ký quỹ học phí thành công. |
| **Luồng chính** | **Bước 1:** GV tạo/cập nhật ca rảnh tại `/Teacher/Schedule` (`POST /api/tutoring/schedule`).<br>**Bước 2:** Trước giờ bắt đầu 15 phút (`ThoiGianBatDau - 15p`), HS và GV vào `/Classroom/Room/{id}` (`POST /api/tutoring/sessions/{id}/checkin`) để mở phòng Jitsi Meet.<br>**Bước 3:** Trình duyệt gửi `KeepAlive` định kỳ (`POST /api/tutoring/sessions/{id}/keepalive`) để xác nhận trực tuyến; cho phép bấm *Tạm rời phòng* / *Vào lại phòng*.<br>**Bước 4:** Worker chạy nền mỗi 15 giây (`SessionAutoCompletionService`) kiểm tra no-show 15 phút đầu giờ, thời gian vắng mặt và mốc 96% thời lượng (`GetRequiredCompletionUtc`).<br>**Bước 5:** Khi đạt điều kiện hoàn thành, GV bấm kết thúc hoặc hệ thống tự động kết thúc, giải phóng ký quỹ và chia doanh thu vào ví GV theo `ChinhSachHoaHong`. |
| **Luồng lỗi/ngoại lệ** | - Vào phòng sớm hơn 15 phút → `400`: *"Phòng học chỉ mở điểm danh trước giờ bắt đầu 15 phút."*<br>- Rời phòng trong 15 phút trước `ThoiGianBatDau` → thu hồi trạng thái đã điểm danh; nếu quá 15 phút sau giờ bắt đầu vẫn chưa quay lại → đóng buổi học theo quy tắc no-show.<br>- Đóng tab đột ngột: áp dụng ân hạn 6 giây (`UnloadGraceSeconds`) để phân biệt F5 tải lại trang; quá 10 phút tự ghi nhận vắng mặt.<br>- HS vắng/rời `>= 15 phút` (`[SYS:HS_DROPPED=1]`) → tự hoàn tất và chuyển học phí cho GV; GV vắng/rời `>= 30 phút` → xử lý hoàn tiền cho HS và ghi nhận vi phạm. |
| **Quy tắc/ràng buộc** | Không cho kết thúc sớm trước mốc 96% thời lượng ca học; mọi thay đổi trạng thái/quyết toán đều được bảo vệ bằng khóa đồng thời `BookingLocks` (`SemaphoreSlim`) theo `MaDatLich`; QTV chỉ xem giám sát (`AdminRoom`), không can thiệp điểm danh. |

**Mẫu bổ sung B — Chức năng 13 (mới): Hủy lịch học, Đánh giá buổi học & Khóa tài khoản liên đới (TV4)**

| Trường | Nội dung đặc tả |
| :--- | :--- |
| **Tên chức năng** | Gửi/duyệt yêu cầu hủy lịch, đánh giá buổi học và xử lý Ban Cascade |
| **Mục tiêu** | Áp dụng chính sách hoàn tiền minh bạch theo mốc thời gian, thu thập đánh giá chất lượng gia sư và tự động bảo vệ học phí khi tài khoản bị khóa. |
| **Người thực hiện** | HS, GV, QTV |
| **Dữ liệu vào** | `MaDatLich`, lý do hủy, quyết định duyệt/từ chối của QTV; số sao (1–5) & nhận xét đánh giá; thao tác khóa tài khoản. |
| **Dữ liệu ra** | Yêu cầu hủy & bút toán hoàn tiền/quyết toán; bản ghi `DanhGia` & điểm `DanhGiaTB` mới của GV; thông báo real-time tới các bên. |
| **Điều kiện trước** | Lịch đặt hợp lệ và chưa quyết toán (đối với hủy); buổi học ở trạng thái `HoanThanh` và chưa từng đánh giá (đối với đánh giá). |
| **Luồng chính** | **Bước 1 (Hủy):** HS/GV gửi yêu cầu tại `POST /api/tutoring/cancellations`; hệ thống đối chiếu `ChinhSachHuy` đã gắn với booking (mặc định báo trước 48 giờ hoàn 100%, hủy muộn 0%).<br>**Bước 2 (Duyệt):** QTV duyệt/từ chối (`PUT /api/tutoring/cancellations/{id}/review`). Nếu duyệt → hoàn tiền về ví HS và quyết toán phần dư (nếu có) theo `ChinhSachHoaHong` trong 1 transaction. Nếu từ chối yêu cầu hủy giữa buổi của GV → gắn cờ buộc GV quay lại lớp.<br>**Bước 3 (Đánh giá):** Sau khi hoàn thành, HS chấm 1–5 sao (`POST /api/tutoring/reviews`); server tính lại `HoSoGiaoVien.DanhGiaTB`.<br>**Bước 4 (Ban Cascade):** Khi QTV khóa tài khoản GV hoặc HS, `CancelAndRefundBookingForBanAsync` tự động hủy các lịch chưa hoàn thành và hoàn học phí an toàn. |
| **Luồng lỗi/ngoại lệ** | - Gửi lại yêu cầu hủy trong vòng 15 phút sau khi bị từ chối → bị chặn chống spam.<br>- Duyệt lặp một yêu cầu đã xử lý → `409 Conflict`.<br>- Đánh giá lặp cùng `MaDatLich` → từ chối (tối đa 1 đánh giá/buổi). |
| **Quy tắc/ràng buộc** | Mỗi khoản tạm giữ chỉ quyết toán duy nhất 1 lần; GV/QTV chủ động hủy thì HS được hoàn 100%; khóa tài khoản dùng cơ chế khóa theo thứ tự `MaDatLich` tránh deadlock. |

#### P0.5. Sửa triệt để mục `3.2 Hướng dẫn cài đặt/chạy để chấm điểm`
- Đổi toàn bộ mật khẩu demo sang đúng cấu hình trong `DONET_Academy.Backend/Properties/launchSettings.json`:
  - Học sinh (`an.student@donet.academy`): **`Demo@2026!`**
  - Giáo viên (`binh.teacher@donet.academy`): **`Demo@2026!`**
  - Admin (`admin@donet.academy`): **`Admin@2026!`**
- Cập nhật tên nhánh git từ `integration-review-20261205` sang **`deploy/render-postgres`** (hoặc nhánh nộp chính thức cuối cùng của nhóm).
- Trình bày rõ **2 cách chạy** theo thứ tự thuận tiện nhất cho giảng viên:
  1. **Cách 1 (Khuyên dùng khi chấm — SQL Server LocalDB bền vững bằng Visual Studio hoặc CLI):** Dùng `DONET_Academy.slnx` (Configure Startup Projects: `DONET_Academy.Backend` + `DONET_Academy.Web`), nhấn `F5`; kiểm tra `http://localhost:5129/api/health` trả `SqlServer`, mở `http://localhost:5128` (và `/Admin`). Đính kèm chú thích **đường dẫn tương đối** giống báo cáo mẫu.
  2. **Cách 2 (Chạy nhanh không cần SQL Server — `InMemoryDemo`)** và ghi chú thêm cấu hình **PostgreSQL / Docker / Render** (kèm URL demo công khai nếu nhóm triển khai Render khi bảo vệ).

#### P0.6. Dọn sạch Phụ lục & Chuẩn hóa đánh số Hình/Bảng toàn tài liệu
- **Xóa bỏ hoàn toàn `Phụ lục D (Danh mục cần hoàn thiện trước khi nộp)`**.
- Sửa link GitHub ở Phụ lục A thành `https://github.com/baominhntb316-Luna/DONET-ACADEMY` (ghi rõ nhánh nộp).
- Sửa tên file SQL ở Phụ lục C thành `scripts/DONET_Academy_FullSchema_SqlServer.sql` (và bổ sung `scripts/DONET_Academy_FullSchema_Postgres.sql`).
- Đánh số lại toàn bộ bảng theo đúng thứ tự: `Bảng 1.1`, `Bảng 1.2`, `Bảng 1.3`, `Bảng 2.1`, `Bảng 2.2`, `Bảng 2.3`, `Bảng 2.4`, `Bảng 2.5`, `Bảng 2.6`, `Bảng 2.7`, `Bảng 3.1`, `Bảng 3.2`, `Bảng 3.3`, `Bảng 3.4`, `Bảng 3.5`.
- Đánh số lại toàn bộ hình ảnh liên tục: `Hình 2.1` (Sitemap) → `Hình 2.2..2.N` (Ảnh màn hình — xóa chữ `"Hình bổ sung"`) → `Hình 2.(N+1)` (Mô hình ERD ở `2.3.1`) → `Hình 2.(N+2)` (Kiến trúc hệ thống ở `2.4.1`, thay thế `Hình 2.18` bị nhảy số).

---

### NHÓM P1 — NÊN BỔ SUNG ĐỂ ĐẠT ĐIỂM TỐI ĐA (9.0 – 10.0)

#### P1.1. Bổ sung & chụp lại ảnh màn hình mục `2.2.3` (mục tiêu 20–24 màn hình có dữ liệu thật)
- **Cần chụp bổ sung (các màn hình lớn đang hoàn toàn trống trong báo cáo):**
  1. `MH01` — Trang chủ công khai (`/`)
  2. `MH06` — Dashboard Học sinh (`/Student/Dashboard`)
  3. **Phòng học trực tuyến 1-1** (`/Classroom/Room/{id}` — tối thiểu 1 ảnh giao diện Học sinh/Giáo viên có khung Jitsi + thanh trạng thái điểm danh/rời phòng, và 1 ảnh `AdminRoom` giám sát)
  4. `MH13` — Cộng đồng hỏi đáp (`/Student/Community`)
  5. `MH19` — Ví Giáo viên & Lệnh rút tiền (`/Teacher/Wallet`)
  6. `MH21` — Tổng quan Admin (`/Admin`)
  7. **Admin Giám sát Gia sư 1-1** (`/Admin/Tutoring/Sessions` hoặc `/Admin/Tutoring/Slots`)
  8. **Admin Tài chính & Doanh thu / Hoa hồng** (`/Admin/Finance/Revenue` & `/Admin/Payouts`)
  9. `MH25` — Kiểm duyệt cộng đồng (`/Admin/Moderation`)
  10. **Admin Quản lý Khóa học / Học thuật** (`/Admin/Courses`)
- **Cần chụp lại (do ảnh cũ ở `a577c74` bị ít/trống dữ liệu):** `MH09` (Phòng luyện thi), `MH14` (Ví học sinh — nên thực hiện 1 giao dịch nạp VietQR hoặc mua khóa để lịch sử ví có dữ liệu), `MH18` (Chấm bài tập), và `MH15` (Lịch dạy — chụp khung giờ ban ngày tự nhiên như `19:00 – 20:30` thay vì `02:00 – 03:30`).
- Dưới mỗi ảnh, bổ sung 2–3 gạch đầu dòng ngắn mô tả: **trường nhập liệu / bộ lọc**, **nút thao tác chính**, và **kiểm tra dữ liệu hợp lệ (validation)** (đúng phong cách mẫu *ClothesStore*).

#### P1.2. Cập nhật Truy vấn SQL (2) ở mục `2.4.3` & Đóng khung SQL (10)
Sửa lại SQL (2) cho khớp 100% với `TutoringService.GetApprovedTutorsAsync` hiện tại (đã lọc môn đang mở `mh.TrangThai = 1`):

```sql
DECLARE @Mon int = 1;
SELECT g.MaHoSoGiaoVien, n.HoTen, m.GiaTienMoiGio
FROM HoSoGiaoVien AS g
JOIN NguoiDung AS n ON n.MaNguoiDung = g.MaNguoiDung
JOIN TaiKhoan AS t ON t.MaTaiKhoan = n.MaTaiKhoan
JOIN GiaoVien_MonHoc AS m ON m.MaHoSoGiaoVien = g.MaHoSoGiaoVien
JOIN MonHoc AS mh ON mh.MaMonHoc = m.MaMonHoc
WHERE g.TrangThaiDuyet = 1
  AND m.TrangThaiDuyet = 1
  AND t.TrangThai = 1
  AND mh.TrangThai = 1
  AND m.MaMonHoc = @Mon
ORDER BY g.DanhGiaTB DESC, g.SoNamKinhNghiem DESC;
```
Đồng thời đưa SQL (10) vào bảng 1 ô định dạng code đồng bộ với SQL (1)–(9).

#### P1.3. Mở rộng & cập nhật bảng Test Cases (`3.3`)
- Gộp 3 bảng TC rời thành **1 bảng chuẩn `Bảng 3.3. Test cases`** thống nhất, cập nhật cột `KQ thực tế` theo bản mới nhất (bỏ ghi chú cũ `73a18198` và chạy thật `TC35` trên SQL Server để không còn chữ **`Chưa test SQL`**).
- Bổ sung nhóm test case mới (ví dụ `TC37–TC46`) cho các tính năng trọng điểm mới hoàn thiện:
  - `TC37`: Vào phòng học 1-1 sớm hơn 15p (bị chặn `400`) & đúng khung 15p trước giờ (điểm danh thành công).
  - `TC38`: Rời phòng trong 15p trước giờ bắt đầu → thu hồi trạng thái điểm danh; quá 15p sau giờ bắt đầu không vào lại → Worker đóng buổi (no-show).
  - `TC39`: GV cố kết thúc buổi học trước mốc 96% thời lượng → bị chặn theo quy tắc bảo vệ thời lượng.
  - `TC40`: HS rời phòng quá 15 phút trong buổi học → Worker tự kết thúc (`[SYS:HS_DROPPED=1]`) và quyết toán cho GV.
  - `TC41`: Đánh giá buổi học 1–5 sao sau khi `HoanThanh` & chặn đánh giá lần 2.
  - `TC42`: Admin khóa tài khoản GV/HS có lịch sắp diễn ra → tự động hủy & hoàn học phí (Ban Cascade).
  - `TC43`: HS đang làm bài thi tính giờ gọi AI Tutor → bị khóa (theo `IExamActivityService`).
  - `TC44`: HS bấm hoàn thành bài học ngay khi vừa mở (chưa đủ thời gian học tối thiểu) → bị từ chối `400`.
  - `TC45`: Nạp tiền VietQR Sandbox trên SQL Server/PostgreSQL (tạo mã QR + xác nhận + chống cộng lặp).
  - `TC46`: Nhập SĐT / họ tên / số tài khoản ngân hàng sai định dạng → bị chặn validation (khớp commit `02a793d`).
- Thêm 1 đoạn tổng kết **Kiểm thử tự động** liệt kê rõ 4 project trong `tests/` (`P3.SqlServer`, `TV1.ForeignKeys`, `TV3.ExamActivity`, `TV5.Finance`) và bộ script trong `scripts/`.

#### P1.4. Bổ sung `Bảng 3.4. Checklist chức năng` & Phân nhóm mục `Hạn chế` ở phần Kết luận

**Bảng 3.4. Checklist mức độ hoàn thành chức năng**

| Nhóm | Phân hệ / Chức năng chính | Trạng thái |
| :--- | :--- | :--- |
| End-user | Đăng ký, đăng nhập Identity + Bearer/Cookie, đổi/đặt lại mật khẩu, hồ sơ cá nhân | Hoàn thành |
| End-user | Hồ sơ năng lực GV, đăng ký môn dạy, xem kết quả duyệt / nộp lại hồ sơ | Hoàn thành |
| End-user | Chọn & tự tạo tổ hợp môn (tối đa 5, 3 môn/tổ hợp, 1 tổ hợp chính) | Hoàn thành |
| End-user | Khóa học tri thức, học thử miễn phí, mua bằng ví, tiến độ & chống tua bài học | Hoàn thành |
| End-user | Trợ lý AI “Bé Chim Hoàng Anh” (Gemini `v1beta`, gửi tối đa 3 ảnh, quota 20/100, khóa khi thi) | Hoàn thành |
| End-user | Thi trực tuyến (lưu nháp, tính giờ, chấm server), Bài tập giao/nộp/chấm, Nhiệm vụ ngày & XP | Hoàn thành |
| End-user | Tìm/theo dõi gia sư, công bố lịch rảnh, đặt lịch ký quỹ, Phòng học 1-1 Jitsi (điểm danh, 96%, Worker 15s), Đánh giá 1–5 sao | Hoàn thành |
| End-user | Yêu cầu hủy buổi học & hoàn tiền theo chính sách động (mặc định 48h), chống spam 15p | Hoàn thành |
| End-user | Cộng đồng hỏi đáp (bài đăng, bình luận, vote 1 phiếu/người, báo cáo vi phạm), Thông báo SignalR/SSE | Hoàn thành |
| End-user | Gói Premium (mua, gia hạn, đổi gói, hủy gói), Ví tiền, Sổ cái giao dịch, Báo cáo thu nhập GV | Hoàn thành |
| End-user | Thanh toán nạp ví & chi trả rút tiền ngân hàng (VietQR Sandbox + `QRCoder`) | Mô phỏng (Sandbox) |
| Admin | Cổng `/Admin` tách biệt, Quản lý tài khoản, Vai trò & Phân quyền, Ban Cascade tự động | Hoàn thành |
| Admin | Duyệt/từ chối/thu hồi hồ sơ & môn dạy GV; Quản lý danh mục học thuật, tổ hợp, khóa học, lượt AI | Hoàn thành |
| Admin | Giám sát gia sư (lịch rảnh, đặt lịch, phòng học `AdminRoom`, đánh giá), Duyệt hủy & hoàn tiền, Chính sách hủy | Hoàn thành |
| Admin | Quản lý gói Premium, Tài chính (ví, chính sách hoa hồng động, duyệt rút tiền, báo cáo doanh thu), Kiểm duyệt cộng đồng, Cấu hình hệ thống | Hoàn thành |
| Hệ thống | Gửi email SMTP production & cổng thanh toán ngân hàng thật | Không thực hiện (chạy ở mức demo/sandbox) |

- Viết lại mục **Hạn chế** chia thành 5 gạch đầu dòng rõ ràng (đúng phong cách báo cáo mẫu): **Dữ liệu & Schema** (`KhoaHocTriThuc.GiaTien` đang lưu `decimal(18,0)` thay vì `bigint` như đăng ký ban đầu), **Thanh toán & Dịch vụ ngoài** (nạp/rút dùng VietQR Sandbox, chưa nối cổng thanh toán thật & SMTP production), **AI Tutor** (phụ thuộc hạn mức API Gemini ngoài và chưa lưu lịch sử hội thoại AI xuống CSDL máy chủ), **Kiểm thử** (cần bổ sung kiểm thử giao diện E2E tự động và kiểm thử tải đồng thời cao), **Triển khai** (nếu dùng gói Render Free thì có độ trễ khởi động nguội *cold start*).

#### P1.5. Bổ sung `Bảng 3.5. Danh sách API chính` vào Phụ lục E (đủ 23 Controller / 175 Endpoint thực tế)

**Bảng 3.5. Tổng hợp các nhóm API chính của hệ thống (23 Controller – 175 Endpoint)**

| Nhóm / Controller | Route gốc | Số Endpoint | Quyền truy cập chính |
| :--- | :--- | :---: | :--- |
| `HealthController`, `PublicCatalogController` | `/api/health`, `/api/public` | 2 | Công khai |
| `AuthController` | `/api/auth` | 9 | Công khai (đăng ký/đăng nhập) / Đã đăng nhập |
| `ProfilesController`, `NotificationsController`, `DashboardApiController` | `/api/profiles`, `/api/notifications`, `/api/dashboard` | 18 | Học sinh / Giáo viên (theo phiên) |
| `PremiumController` | `/api/premium` | 6 | Xem: Công khai; Mua/Đổi/Hủy: Học sinh; Quản trị: Admin |
| `AdminIdentityController`, `AdminRolesController` | `/api/admin` | 14 | Admin |
| `AcademicCombinationsController`, `AcademicCoursesController`, `AcademicAiTutorController` | `/api/academic/*` | 16 | Học sinh (khóa AI khi đang thi tính giờ) |
| `AdminAcademicController` | `/api/admin/academic` | 29 | Admin |
| `Tv3Controller` (gồm `Tv3Attempts`, `Tv3Assignments`, `Tv3Missions`) | `/api/tv3` | 25 | Học sinh / Giáo viên / Admin (theo hành động) |
| `TutoringScheduleController`, `TutoringBookingsController`, `TutoringSessionsController`, `TutoringCancellationsController`, `TutoringReviewsController` | `/api/tutoring/*` | 26 | Học sinh / Giáo viên / Admin |
| `CommunityController`, `ModerationController` | `/api/community`, `/api/moderation` | 11 | Học sinh, Giáo viên (Cộng đồng); Admin (Kiểm duyệt) |
| `Tv5FinanceController`, `FinanceDetailsController` | `/api/tv5` | 19 | Học sinh (ví/nạp), Giáo viên (ví/rút/báo cáo), Admin (duyệt rút/hoa hồng/doanh thu) |
| **Tổng cộng** | **23 API Controller** | **175** | **Phân quyền 2 lớp (Web MVC + Backend API)** |

*(Cũng bổ sung thêm `Bảng 2.3. Số lượng dữ liệu mẫu chính` ở mục `2.3.5` giống báo cáo mẫu, và cập nhật cây thư mục `2.4.1` cho đủ `DONET_Academy.Backend/BackgroundJobs`, `tests/P3.SqlServer`, `tests/TV3.ExamActivity`, `tests/TV5.Finance`, `Dockerfile.*`, `render.yaml`, `.github/workflows/p3-sqlserver.yml`.)*

---

### NHÓM P2 — HOÀN THIỆN HÌNH THỨC HỌC THUẬT & CHUẨN BỊ SLIDE THUYẾT TRÌNH

1. **Tinh chỉnh trình bày Word:**
   - Tách Trang bìa (và Biên bản) thành `Section 1` riêng (hoặc bật `Different First Page` kết hợp `Section Break`) để **Header (`DONET ACADEMY | BÁO CÁO ĐỒ ÁN...`) và số trang (`Trang 2`) không xuất hiện trên trang bìa**.
   - Thống nhất font chữ toàn văn bản là **Times New Roman** (nội dung 13pt, bảng 11–12pt, code/SQL dùng `Consolas` 10pt), loại bỏ font `Segoe UI Symbol` lẻ tẻ nếu có nguy cơ hiển thị ô vuông khi in ở tiệm photo.
   - Kiểm tra lặp lại dòng tiêu đề bảng (`Repeat Header Rows`) đối với các bảng dài qua trang như `Bảng 1.5`, `Data Dictionary`, `Bảng 3.3 Test cases`.
2. **Chuẩn bị Slide PowerPoint nộp kèm bản cứng (2.0đ trong Rubric):**
   - Bổ sung mục **`SLIDE POWER POINT`** ở cuối Phụ lục (giống báo cáo mẫu) và thiết kế khoảng **12–15 slide** súc tích:
     1. Bìa đề tài & Danh sách 5 thành viên (`%CV`)
     2. Bối cảnh, Mục tiêu & Phạm vi (66 bảng, 23 Controller / 175 API, 57 View)
     3. Kiến trúc hệ thống (2 host MVC + API, EF Core đa DB SQL Server/PostgreSQL, SignalR/SSE, Jitsi, Gemini)
     4. Sơ đồ ERD tổng quan & các điểm nhấn thiết kế CSDL (Escrow, RowVersion, SecurityStamp)
     5. Demo Luồng 1 (TV1): Phân quyền 3 vai trò, Duyệt GV/môn, Premium & Thông báo realtime
     6. Demo Luồng 2 (TV2): Tổ hợp môn, Khóa học chống tua bài, Gia sư AI (`gemini-flash-lite-latest`, khóa khi thi)
     7. Demo Luồng 3 (TV3): Thi trực tuyến tính giờ/lưu nháp, Bài tập, Nhiệm vụ XP 4 nguồn
     8. Demo Luồng 4 (TV4): Gia sư 1-1, Phòng học Live Jitsi (15p điểm danh, 96%, Worker 15s, Hủy 48h, Ban Cascade), Cộng đồng
     9. Demo Luồng 5 (TV5): Ví tiền, VietQR Sandbox (`QRCoder`), Ký quỹ – Quyết toán 80/20 động, Rút tiền & Doanh thu
     10. Kết quả kiểm thử (Manual TC + 4 project test tự động + CI GitHub Actions)
     11. Kết luận, Hạn chế & Hướng phát triển
     12. Q&A / Cảm ơn

---

## PHẦN 5. CHECKLIST TỰ KIỂM TRA TRƯỚC KHI IN BẢN CỨNG & NỘP BÀI

- [ ] Trang bìa đúng chính tả, không dính chữ, đúng ngày tháng (`tháng 12 năm 2026`), không bị dính Header/số trang.
- [ ] Bảng `Điểm cá nhân từng thành viên nhóm` trong Biên bản đúng **6 cột** (đã xóa ô trống thừa), đã bổ sung đầy đủ khối **`Lưu ý:`** và công thức `%CV`.
- [ ] Đã đưa `Danh sách chức năng đăng ký` lên **`1.5`** dạng bảng 2 cột có cột **`GV đánh giá các chức năng`**.
- [ ] Đã **xóa hoàn toàn `Phụ lục D (Danh mục cần hoàn thiện trước khi nộp)`** và mọi dòng ghi chú nháp trong bài.
- [ ] Mục lục tự động đã `Update entire table`, có đủ `2.3.3`, `2.4.3`, không còn heading rỗng.
- [ ] Toàn bộ `Hình 2.1..2.N` và `Bảng 1.1..3.5` được đánh số liên tục, không nhảy cóc, không có `"Hình bổ sung"`.
- [ ] Đã cập nhật đúng mật khẩu **`Demo@2026!` / `Admin@2026!`** và nhánh **`deploy/render-postgres`** ở mục `3.2` (đã test chạy thử đúng theo đúng lệnh viết trong báo cáo!).
- [ ] Đã bổ sung đầy đủ đặc tả luồng, ảnh chụp có dữ liệu và test case cho Phòng học 1-1 (TV4), Khóa AI khi thi & Chống tua bài (TV2), VietQR Sandbox & Hoa hồng động (TV5).
- [ ] Đã sửa SQL (2) (`MonHoc.TrangThai = 1`), sửa link GitHub, sửa tên file `DONET_Academy_FullSchema_SqlServer.sql`.
- [ ] Đã bổ sung `Bảng 3.4 Checklist chức năng` và `Bảng 3.5 Danh sách API chính`.
- [ ] Đã in kèm **quyển báo cáo bản cứng + Slide PowerPoint bản cứng** đúng quy định giảng viên.
