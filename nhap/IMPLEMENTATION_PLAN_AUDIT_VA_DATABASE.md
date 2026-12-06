# BÁO CÁO KIỂM THỬ TOÀN DIỆN & KẾ HOẠCH TRIỂN KHAI (P1 – P2 – P3)
**Dự án:** DONET ACADEMY (`evolve_01` — Kiến trúc 2-Host tách biệt Backend `:5129` & Frontend MVC `:5128`)  
**Nhánh kiểm thử (mới nhất thay `main`):** `origin/integration-review-20261205` @ commit `7443c27` *(12 commit vượt trên `main` `73a1819` — đã gộp đủ TV1 + TV2 + TV3 + TV4 + TV5)*  
**Ngày cập nhật:** 05/12/2026  
**File PDF ảnh chụp lỗi đi kèm:** `D:\CODE programe\DOTNET Pj\Temp_bin\BAO_CAO_ANH_LOI_FE_UI_DONET.pdf` (10 ảnh chụp thực tế trên Chrome 1366×900 từ nhánh `integration-review-20261205`)

---

# PHẦN 1 (P1): BÁO CÁO RÀ SOÁT & KIỂM THỬ TOÀN DIỆN (`integration-review-20261205` @ `7443c27`)

## 1.1. Tổng quan trạng thái tích hợp 5 thành viên (So với `main` trước đó)

| Thành viên | Trạng thái trên `integration-review-20261205` | Đã hoàn thiện / Đã vá so với `main` | Còn thiếu / Còn lỗi tồn đọng |
|---|---|---|---|
| **TV1 (Tuấn Em)** | **Hoàn thiện lõi** | Identity, Hồ sơ, Duyệt GV, Thông báo SignalR, Premium, 9 FK TV1; `AccountService`/`ProfilesController` đã lọc tổ hợp mặc định TV2 | SMTP tắt mặc định; còn 1 Shadow FK ở `TaiKhoanNhanTien`; `Home/Pricing.cshtml` vẫn ghi chữ cũ *"dự kiến khi TV2 tích hợp"*; chưa có CRUD Admin cho `KhoiLop`/`MonHoc`/`KhoaHoc` |
| **TV2** | **ĐÃ GỘP ĐẦY ĐỦ (31 file)** | Tổ hợp môn (`CombinationService`), Khóa học + Tiến độ (`CourseService` nối `WalletService` TV5), AI Tutor + Quota ngày (`AiTutorService` tự động 20 Free / 100 Premium), `Tv2AcademicConfiguration` **(vá sạch 13/13 Shadow FK TV2!)**, báo nhiệm vụ `"lesson"`/`"ai"` sang TV3 | **Thiếu tính năng Lưu khóa học yêu thích** (đã gỡ nút giả nhưng chưa làm thật); **class `.role-badge` chưa định nghĩa CSS** làm vỡ bộ lọc Khóa học & Tổ hợp; model mặc định `gemini-3.5-flash-lite`; lỗi va chạm `sourceId` nhiệm vụ AI khi hoàn lượt; `/Student/Combinations` chưa gắn link Navbar; không có lịch sử chat AI |
| **TV3** | **ĐÃ GỘP + 3 COMMIT VÁ MỚI** | Ngân hàng câu hỏi, Đề thi, Bài tập, Chấm điểm, Nhiệm vụ (đủ 4 loại `exam`, `assignment`, `lesson`, `ai`), XP/Cấp độ, `CauHoi.Revision`, `NhiemVuNgay.ScheduledName`, `TV3_Upgrade_Logic.sql` | Dữ liệu seed `DemoDataSeeder` vẫn thiếu `PublishedPaper`/`Condition`/`Reward` nên học sinh vào thấy **0 đề / 0 nhiệm vụ**; xung đột cấu hình `GiaoVien_MonHoc` với TV1; `Tv3Assignments.Grade` thiếu kiểm tra `CanTeachAsync` |
| **TV4 (Minh)** | **ĐÃ GỘP + BẢN VÁ `8ebea57`** | Lọc môn `/Student/Tutors` đã hoạt động (7 options); `CancellationService` đã gọi ví trước khi đổi trạng thái; xóa `FallbackWalletServiceAdapter` trùng; khóa tỷ lệ hoàn 0%/100% | **Toàn bộ 9 modal TV4 (gồm Đăng bài Cộng đồng) vẫn kẹt sau `.modal-backdrop`**; phòng 1-1 vẫn trỏ domain giả `meet.donet.academy`; GV vẫn nghiệm thu sớm rút Escrow được trước giờ học; `AutoComplete` bỏ sót lịch bị từ chối hủy; bypass `MinimumLength` bằng khoảng trắng (`"     a"` lưu thành `"a"`, đã kiểm chứng `201`); lệch múi giờ +7; GV bị chặn `403` khỏi Cộng đồng |
| **TV5** | **ĐÃ GỘP** | `WalletService`, `PremiumWalletService`, `RevenueReportService`, `Tv5FinanceController` | **Còn 6 Shadow FK TV5** khiến **`GiaoDichVi` luôn rỗng 0 dòng** dù vừa mua Khóa học #1 bị trừ 299.000đ (`850k → 551k`)!; toàn bộ API nạp/rút ví trả **`503`** khi chạy SQL Server thật; còn lỗi stale-read/race condition & không khóa ví HS khi quyết toán |

> **Kết luận về nhánh thiếu:** Trên `integration-review-20261205`, **không còn thiếu nhánh của thành viên nào** (cả 5 thành viên TV1–TV5 đã có mặt đầy đủ). Tuy nhiên vẫn còn **2 Dashboard đang chạy Demo (`Student/Dashboard`, `Teacher/Dashboard`)**, **0 bảng/API Lưu khóa học yêu thích**, **0 phòng video 1-1 thật**, **8 cột Shadow FK chưa xử lý**, và **chưa có hạ tầng EF Core Migrations để chạy SQL Server thật**.

---

## 1.2. Kết quả kiểm thử thực tế trên 2 Host (`Backend :5129` + `Web :5128` + Chrome 1366×900)

- **Build Release (`DONET_Academy.slnx`):** `0 Error(s)` (8 cảnh báo NuGet tồn tại sẵn `NU1902`/`NU1903` trên `System.Security.Cryptography.Pkcs 9.0.11`).
- **Chạy `tests/TV1.ForeignKeys`:** PASS 9 FK TV1 + SQL Server DDL generation (chưa kiểm tra 8 Shadow FK còn lại của TV1/TV4/TV5).
- **Kiểm thử API sống trên `integration-review-20261205` (`7443c27`):**
  - `GET /api/academic/courses` $\to$ `200 OK` (`3` khóa học, `6` môn); `GET /api/academic/combinations` $\to$ `200 OK` (`4` tổ hợp).
  - `GET /api/academic/ai-tutor/quota` $\to$ `200 OK` (`4 / 20` lượt, `laPremium = false`); `POST /api/academic/ai-tutor/ask` $\to$ `200 OK` (`laTraLoiDuPhong = true`, giữ nguyên `4 / 20`, không trừ lượt khi chưa có Gemini Key).
  - `POST /api/academic/courses/2/purchase` $\to$ `400` (`"Khóa học đang được biên soạn nội dung, chưa mở bán."` — đúng nghiệp vụ chống bán khóa rỗng bài học).
  - `POST /api/academic/courses/1/purchase` $\to$ `200/201` trừ `299.000đ` (`850.000đ → 551.000đ`), **nhưng `GET /api/tv5/student/wallet` vẫn trả về `giaoDichVis_count = 0`** (xác nhận trực tiếp lỗi Shadow FK `ViTienMaViTien`!).
  - `POST /api/community/posts` với `{"tieuDe": "     a", "noiDung": "          b"}` $\to$ **`201 Created`, lưu thẳng `tieuDe = "a"`** (xác nhận lỗ hổng bypass `MinimumLength` do trim sau validation!).
  - `GET /api/tv3/exams` $\to$ `0` đề; `GET /api/tv3/me/missions` $\to$ `0` nhiệm vụ (dữ liệu seed TV3 cũ chưa đồng bộ).
- **Đo đạc DOM trực tiếp trên Chrome 1366×900:**
  - `/Student/Tutors`: dropdown lọc Môn học có đủ **`7` options** (ĐÃ VÁ!), nhưng trang vẫn **tràn ngang `+512 px`** (`scrollW = 1863 / clientW = 1351`), pill Role Switcher hụt **`18.5 px`** (`142.4px` vs `160.9px`).
  - `/Student/Community`: bấm `+ Đăng Bài Thảo Luận` $\to$ `elementCoveringTitleInput = "DIV.modal-backdrop fade show"` (**`isBlockedByBackdrop = true`** — hoàn toàn không gõ/đăng được bài!).
  - `/Student/Courses`: phát hiện `12` thẻ `.role-badge` có `backgroundColor = rgba(0,0,0,0)` và `borderStyle = none`; Navbar không có link `/Student/Combinations` (`hasCombinationsLinkInNavbar = false`).
  - `/Admin/Dashboard`: link `/Admin/Academics` nằm ngoài `<ul>` (`orphanInsideUl = false`) với màu chữ **`rgb(28, 25, 23)`** (đen trên nền đen — tàng hình!).

---

## 1.3. Chi tiết lỗi & xung đột — Đề mục BA / BACKEND

### A. Mức Nghiêm Trọng (Critical)
1. **[BA-CRIT-01] 8 cột Shadow FK còn sót (6 ở TV5, 1 ở TV1/TV5, 1 ở TV4) làm hỏng hoàn toàn lịch sử Ví (`GiaoDichVi = 0 dòng`)**
   - **Vị trí:** `WalletService.cs:47-48`, `FinancialEntities.cs`, `IdentityEntities.cs:154,180`, `Tv4TutoringCommunityConfiguration.cs:21`.
   - **Tác động:** Mọi giao dịch nạp tiền, mua khóa học, ký quỹ Escrow đều chỉ ghi `MaViTien`, để trống cột ẩn `ViTienMaViTien` nên `.Include(v => v.GiaoDichVis)` luôn trả về rỗng.
2. **[BA-CRIT-02] Lỗ hổng nghiệp vụ TV4: Giáo viên có thể nghiệm thu sớm & rút tiền Escrow ngay khi HS vừa đặt lịch**
   - **Vị trí:** `DONET_Academy.Infrastructure/Services/TutoringService.cs:588-645`.
   - **Mô tả:** Không kiểm tra buổi học đã bắt đầu (`ThoiGianBatDau`) hay HS đã vào phòng (`GioVaoHocSinh`) chưa; hơn nữa vẫn `SaveChangesAsync` trạng thái `HoanThanh` (L635) **trước** khi gọi `QuyetToanBuoiHocAsync` (L637) — chưa được vá như `CancellationService` trong `8ebea57`.
3. **[BA-CRIT-03] Lỗi tranh chấp đồng thời (Race Condition / Stale Read) trong `WalletService` TV5**
   - **Vị trí:** `DONET_Academy.Infrastructure/Services/WalletService.cs:211-216, 268-273, 335-352, 418-443, 590-677`.
   - **Mô tả:** Nạp `wallet`/`escrow`/`lenh` trước khi lấy khóa `SemaphoreSlim` và không reload trong transaction; `QuyetToanBuoiHocAsync` chỉ khóa ví GV, bỏ quên khóa ví HS; `YeuCauRutTienAsync` không có khóa/transaction; `DuyetLenhRutTienAsync` dễ trừ đúp tiền ví GV khi 2 Admin duyệt đồng thời; thiếu xử lý `DbUpdateConcurrencyException`.
4. **[BA-CRIT-04] Toàn bộ API Nạp/Rút ví TV5 trả HTTP `503` khi kết nối SQL Server thật**
   - **Vị trí:** `DONET_Academy.Backend/Controllers/Tv5FinanceController.cs:15-16, 29, 35, 64, 75`.
   - **Mô tả:** `DemoEnabled` chặn toàn bộ `student/topup`, `student/demo-confirm`, `teacher/payout`, `admin/payouts/{id}/review` khi `db.Database.IsRelational() == true`.
5. **[BA-CRIT-05] Phòng học 1-1 vẫn trỏ domain giả `https://meet.donet.academy/...`**
   - **Vị trí:** `TutoringService.cs:462`, `TutoringEntities.cs:93`, `DemoDataSeeder.cs:203`.

### B. Mức Cao (High)
6. **[BA-HIGH-01] MỚI — Lỗi va chạm `sourceId` nhiệm vụ AI (`"ai"`) giữa TV2 và TV3 khi có request hoàn lượt đồng thời**
   - **Vị trí:** `DONET_Academy.Infrastructure/Services/AiTutorService.cs:199` vs `MissionProgressService.cs:24-25`.
   - **Mô tả:** `AiTutorService` truyền `sourceId = state.Quota.SoLuotDaDung`. Nếu request A giữ lượt #1 rồi thất bại/hoàn lượt trong khi request B đã xong ở lượt #2, request C tiếp theo nhận lại `SoLuotDaDung = 2` và bị TV3 âm thầm bỏ qua vì `MissionContribution(SourceId=2)` đã tồn tại.
7. **[BA-HIGH-02] MỚI — Model Gemini mặc định `"gemini-3.5-flash-lite"` dễ trả 404 khi cắm API Key thật**
   - **Vị trí:** `DONET_Academy.Backend/Services/Tv2GeminiTextGenerator.cs:16, 19`.
   - **Mô tả:** Nếu người dùng chỉ cấu hình `Tv2:Gemini:ApiKey` mà không override `Tv2:Gemini:Model`, cần đổi mặc định sang model Gemini chính thức đang hoạt động (ví dụ `gemini-2.5-flash` hoặc `gemini-2.0-flash`).
8. **[BA-HIGH-03] Chưa có bảng/API Lưu khóa học yêu thích (`KhoaHocYeuThich`) & thiếu CRUD Admin cho Khóa học/Môn học**
   - **Vị trí:** `AcademicEntities.cs`, `Controllers/Tv2/*`, `Areas/Admin/Controllers/AcademicsController.cs`.
9. **[BA-HIGH-04] Xung đột trùng lặp `IEntityTypeConfiguration<GiaoVien_MonHoc>` giữa TV1 và TV3**
   - **Vị trí:** `Tv1AccountConfiguration.cs:50-64` (`Cascade`/`Restrict`) vs `Tv3Configuration.cs:7-16` (`NoAction`/`NoAction`).
10. **[BA-HIGH-05] `AutoCompleteOverdueSessionsAsync` bỏ sót vĩnh viễn các buổi học có yêu cầu hủy bị Admin từ chối**
    - **Vị trí:** `TutoringService.cs:682` (`p.DatLich.YeuCauHuyBuoi == null` $\to$ cần bổ sung `|| TrangThai == TuChoi`).
11. **[BA-HIGH-06] Dữ liệu seed TV3 trong `DemoDataSeeder.cs:217-265` tàng hình trước API TV3 thật** (`BoDe` thiếu `PublishedPaper`; `MauNhiemVu`/`NhiemVuNgay` thiếu `Condition`, `Reward`, `ScheduledName`).

### C. Mức Trung Bình (Medium)
12. **[BA-MED-01] Lỗ hổng bypass `MinimumLength` bằng khoảng trắng trong TV4** (`CommunityService.cs:144-145, 176-177, 211`; đã kiểm chứng `POST /api/community/posts` với `"     a"` trả `201` lưu `"a"`).
13. **[BA-MED-02] Lệch múi giờ +7 ở TV4 & TV5** (`ScheduleController.cs:28,40` + `TutoringService.cs:229-230` lưu giờ local VN như UTC $\to$ lệch 7 giờ; `RevenueReportService.cs:23-25,99-101` gom tháng theo UTC thay vì UTC+7).
14. **[BA-MED-03] Hạn mức AI Premium chỉ mới phân nhị phân (20/100), chưa theo từng gói `GoiPremium`, và lệch điều kiện kiểm tra với `PremiumService`** (`AiTutorService.cs:51` chỉ kiểm tra `NgayHetHanPremium > UtcNow`, còn `PremiumService.cs:21` kiểm tra cả `MaGoiPremium.HasValue`).
15. **[BA-MED-04] Các lỗi logic rải rác khác:**
    - `ProfilesController.cs:20`, `AccountService.cs:22`, `PublicCatalogController.cs:17`, `Tv3Controller.cs:28` chưa lọc `MonHoc.TrangThai == true`.
    - `CommunityService.cs:180` (sửa bài làm tăng giả `LuotXem`); báo cáo `NguoiDung` không kiểm tra tồn tại & không xử lý (`L297-310, 394-418`); `GetPostsAsync:71` hiển thị sai khi tổng vote về `0`.
    - `WalletService.cs:579-586` (lỗi FK 500 khi xóa tài khoản ngân hàng đã có lệnh rút lịch sử); lệch dấu `GiaoDichVi.SoTien` giữa `PremiumWalletService` (`-soTien`) và `WalletService` (`+soTien`); `RevenueReportService` chưa cộng doanh thu Khóa học & Premium.
    - 9 Demo Controller thừa dưới `Backend/Demo/` chưa gắn `[NonController]`; `Demo/Student/Dashboard` & `Demo/Teacher/Dashboard` vẫn đang phục vụ Web và sẽ chết `503` khi lên SQL Server thật.
    - `Tv3Assignments.cs:15-18, 103-112` (lộ roster cho GV chưa duyệt; `Grade` thiếu `CanTeachAsync` & null check `Comment`).

---

## 1.4. Chi tiết lỗi & xung đột — Đề mục FE / FRONTEND, EVENT & UI

> Đối chiếu trực tiếp với 10 ảnh chụp trong **`D:\CODE programe\DOTNET Pj\Temp_bin\BAO_CAO_ANH_LOI_FE_UI_DONET.pdf`**.

| Mã lỗi | Minh chứng PDF | Vị trí mã nguồn | Hiện tượng & Nguyên nhân gốc trên `integration-review-20261205` | Mức độ |
|---|---|---|---|---|
| **FE-CRIT-01** | **#03** | `_Layout.cshtml:220`, `animations.css:599-624`, 9 modal TV4 | **Không đăng được bài Cộng đồng & liệt toàn bộ 9 modal TV4** (`#createPostModal`, `#reportViolationModal`, `#editPostModal`, `#cancelBookingModal`, `#reviewBookingModal`, `#addSlotModal`, `#editSlotModal`, `#completeSessionModal`): `.page-transition-container` nhốt modal dưới `.modal-backdrop (z-index: 1050)`. | Critical |
| **FE-CRIT-02** | **#04** | `Tutors/Index.cshtml:194,203`, `Classrooms/Index.cshtml:51,70` | **Không vào được phòng 1-1:** Vẫn trỏ domain giả `https://meet.donet.academy/...` và nút `Vào phòng học` chỉ redirect về danh sách. | Critical |
| **FE-CRIT-03** | **#08** | `Student/Wallet/Index.cshtml:59,156`, `_Layout.cshtml:138,158` | **Lịch sử ví luôn rỗng dù vừa trừ 299.000đ mua Khóa #1** (do Shadow FK TV5) + nút `"Yêu cầu hủy"` ở bảng Escrow vẫn là **`showToast` giả** + số dư trên Navbar hardcode `850.000 đ` / `18.500.000 đ`. | Critical |
| **FE-HIGH-01** | **#01, #02** | `_Layout.cshtml:52-208`, `animations.css:135-146` | **Tràn ngang Navbar `+512px` & giao diện chưa full màn:** Cắt cụt cụm Ví/Thông báo/Hồ sơ ở 1366px; trang dùng `.container` hẹp; `<body class="bg-body-tertiary">` đè màu nền kem `#FAF8F5`. *(Ghi nhận: lọc Môn học trên `/Student/Tutors` đã sửa xong — hiện 7 options).* | High |
| **FE-HIGH-02** | **#01, #02, #09** | `_Layout.cshtml:60-68`, `animations.css:78-130` | **Lỗi giãn/lệch ô Role Switcher:** `.role-sliding-pill` rộng cố định `50%` (`142.4px`) hụt `18.5px` so với chữ `Học Sinh THPT` (`160.9px`) và đè lấn chữ khi chuyển sang tab Giáo viên. | High |
| **FE-HIGH-03 (MỚI TV2)** | **#05** | `Courses/Index.cshtml:24-45`, `Combinations/Index.cshtml:70` | **12 bộ lọc Khóa học & chip môn Tổ hợp mất sạch CSS** vì class `.role-badge` không tồn tại trong toàn bộ codebase (`background: transparent, border: none`). Đồng thời `/Student/Combinations` **không có link trên Navbar**, Dashboard hay Profile. | High |
| **FE-HIGH-04** | **#10** | `_AdminLayout.cshtml:101`, `Admin/Dashboard/Index.cshtml:56,96` | **Admin Navbar vỡ 3–5 dòng + link `Khảo thí và nhiệm vụ` TÀNG HÌNH** (nằm ngoài `<ul>`, chữ đen `rgb(28, 25, 23)` trên nền đen); card `"Chờ nối API TV5"` thừa giữa trang. | High |
| **FE-HIGH-05** | **#03** | `Areas/Student/Controllers/CommunityController.cs:12`, `BackendApiClient.cs:128` | Giáo viên bị chặn `403` khỏi Cộng đồng; `Community/Index.cshtml:147` dùng `data-donet-submit-once` nhưng không nạp script `tv4-tutoring.js`; `BackendApiClient` chưa đọc chi tiết `errors` dictionary tiếng Việt. | High |
| **FE-HIGH-06** | **#09** | `Teacher/DashboardController.cs:10`, `Student/DashboardController.cs:9` | **2 Dashboard cuối cùng vẫn chạy Legacy Demo & hardcode dữ liệu giả** (`18.500.000 đ`, `15% phí sàn`, `16 / 20` AI quota, `4/12 bài`, `meet.donet.academy`) — sẽ trả `503` khi bật SQL Server thật! | High |
| **FE-MED-01 (MỚI TV2)** | **#06, #07** | `tv2-ai-tutor.js:77,98`, `Pricing.cshtml:71,123,163`, `_ErrorBanner.cshtml:3` | 1) Nhấn **Enter** trên `#aiInput` vẫn gửi request khi đã hết lượt (`btn.disabled` bị bỏ qua) và lỗi non-429 tự mở khóa lại nút Gửi.<br>2) `Home/Pricing.cshtml` vẫn ghi chữ cũ *"dự kiến khi TV2 tích hợp"*.<br>3) **Lỗi nhân đôi 2 khung báo lỗi đỏ** trên 8 view TV2 & TV4 vì cả `_Layout` và `_ErrorBanner` cùng in `ViewData["Error"]`. | Medium |
| **FE-MED-02** | — | `site.js:72`, `Tutors/Index.cshtml:20,88`, `Moderation/Index.cshtml:75`, 7 file View TV3 cũ | `showToast(..., 'danger')` hiện viền cam thay vì đỏ; thiếu ảnh `avatar_teacher1.png` (404); nhãn `"48h"` hardcode không theo chính sách động; còn 7 View TV3 cũ mồ côi trên đĩa; còn emoji (`🎓👨‍🏫✨💰💼🔒`) trái Rule 11; hiển thị giờ `UTC` thô. | Medium |

---

# PHẦN 2 (P2): KẾ HOẠCH (`/plan`) FIX TOÀN BỘ LỖI & HOÀN THIỆN TÍCH HỢP TRÊN `integration-review-20261205`

> **Điểm xuất phát:** Làm việc trực tiếp trên nhánh mới tách từ **`origin/integration-review-20261205` (`7443c27`)** — **không cần bước merge 3 nhánh cũ nữa** vì nhánh này đã gộp sẵn cả 5 thành viên!

## Phase A — Fix lỗi Backend & Tích hợp liên module (TV1–TV5)
1. **Fix TV2 AI Tutor + TV3 Missions + Premium:**
   - Đổi model mặc định trong `Tv2GeminiTextGenerator.cs:16` sang model Gemini chính thức (`gemini-2.5-flash` hoặc cấu hình trong `appsettings`).
   - Sửa `AiTutorService.cs:199` sinh `sourceId` tăng đơn điệu không va chạm (ví dụ dùng `int` từ bộ đếm tăng hoặc timestamp/sequence theo ngày trong `QuotaAI` thay vì `SoLuotDaDung` có thể bị giảm khi hoàn lượt) $\to$ chạy test `Test-TV3-learning.mjs` (`checkOverlappingAi`) xác nhận PASS.
   - Đồng bộ điều kiện kiểm tra Premium giữa `AiTutorService.cs:51` và `PremiumService.cs:21` (`MaGoiPremium.HasValue && NgayHetHanPremium > UtcNow`); mở rộng thêm cột `SoLuotAiNgay` trên `GoiPremium` (nếu bạn duyệt) để mỗi gói có hạn mức AI riêng.
2. **Bổ sung "Lưu khóa học yêu thích" + nút Theo dõi GV:**
   - Thêm bảng `KhoaHocYeuThich` (`MaHoSoHocSinh`, `MaKhoaHoc`, `NgayLuu`) + API `GET/POST/DELETE api/academic/courses/{id}/favorite` trong TV2 và nối nút thật vào `Courses/Details.cshtml` + lọc `"Yêu thích"` ở `Courses/Index.cshtml`.
   - Gắn nút `"Theo dõi / Đang theo dõi"` gọi API có sẵn `PUT/DELETE api/profiles/following/{teacherId}` (TV1) ngay trên thẻ gia sư ở `Student/Tutors/Index.cshtml`.
3. **Xây Phòng học 1-1 trực tuyến hoạt động thật (thay `meet.donet.academy`):**
   - Tạo Controller & View phòng học 1-1 nội bộ (`/Classroom/Room/{maPhienHoc}` cho cả HS và GV thuộc phiên học) nhúng **Jitsi Meet (`meet.jit.si/DONET-Academy-{MaPhong}`)** (video/audio/share màn hình thật, miễn phí) kèm thanh thông tin buổi học, nút Điểm danh, ghi chú & nút Nghiệm thu.
   - Cập nhật `TutoringService.cs:462` sinh `LinkPhongHoc = $"/Classroom/Room/{session.MaPhienHoc}"` (cập nhật cả `DemoDataSeeder.cs`).
4. **Vá bảo mật, đồng thời & nghiệp vụ Backend (TV4, TV5, TV3, TV1):**
   - **TV4:** Chặn GV gọi `CompleteSessionAsync` khi chưa tới `ThoiGianBatDau` (trừ HS xác nhận hoặc Admin) và đổi thứ tự gọi `QuyetToanBuoiHocAsync` trước khi lưu `HoanThanh`; sửa `AutoCompleteOverdueSessionsAsync` nhận cả `YeuCauHuyBuoi.TrangThai == TuChoi`; re-validate `MinimumLength` sau `.Trim()` trong `CommunityService` & `CancellationService`; chuyển đổi múi giờ VN (`UTC+7`) chuẩn khi tạo/sửa ca dạy; sửa `UpdatePostAsync` không làm tăng `LuotXem` và xử lý báo cáo `NguoiDung`; mở Community Web cho cả Giáo viên.
   - **TV5:** Viết lại vùng lock trong `WalletService.cs` — luôn nạp/reload thực thể `ViTien`/`KhoanTamGiu`/`LenhRutTien` **bên trong** khóa + transaction, khóa theo thứ tự ID tăng dần khi thao tác 2 ví (`QuyetToanBuoiHocAsync`), khóa đầy đủ `YeuCauRutTienAsync`, chặn xóa tài khoản ngân hàng đã có lịch sử rút (trả `409` thân thiện), thống nhất dấu `GiaoDichVi.SoTien`, mở cơ chế nạp/rút VietQR Sandbox hoạt động được ở môi trường `Development` ngay cả khi dùng **SQL Server thật** (không trả `503`), cộng đủ doanh thu Khóa học + Premium vào `RevenueReportService`.
   - **Dashboard thật (xóa hoàn toàn `LegacyDemoController`):** Tạo `GET /api/dashboard/student` và `GET /api/dashboard/teacher` trả dữ liệu thật (số dư ví, lịch 1-1 sắp tới, khóa đang học, quota AI, doanh thu GV) và vô hiệu hóa toàn bộ 10 Demo Controller cũ dưới `Backend/Demo/` bằng `[NonController]`.
   - **TV3 & TV1:** Kiểm tra `CanTeachAsync` + null-safe `Comment` tại `Tv3Assignments.Grade`; lọc `MonHoc.TrangThai == true` ở `ProfilesController`/`AccountService`/`PublicCatalogController`/`Tv3Controller`; nâng cấp `BackendApiClient` trích xuất chi tiết lỗi tiếng Việt từ `errors` dictionary.

## Phase B — Fix toàn bộ lỗi Frontend UI, Full-Màn, Modal, Event Listeners & CSS
1. **Cứu toàn bộ 9 Modal TV4 (fix dứt điểm lỗi không đăng được bài Cộng đồng):**
   - Sửa `wwwroot/css/animations.css:599-613` bỏ `transform` tồn dư trên `.page-transition-container` + thêm global listener `show.bs.modal` trong `wwwroot/js/site.js` tự động đưa mọi modal lên `document.body` trước khi hiển thị.
2. **Fix Navbar tràn ngang `+512px`, giãn ô Role Switcher, Admin Navbar & Layout Full-Màn:**
   - **Role Switcher:** Chuyển `.role-segmented-container` sang `display: inline-grid; grid-template-columns: 1fr 1fr; flex-shrink: 0;` với 2 nhãn gọn `Học Sinh` / `Giáo Viên` (không emoji theo Rule 11) $\to$ pill cam khớp tuyệt đối 100%.
   - **Student/Teacher Navbar:** Gom menu gọn (tích hợp link `/Student/Combinations` và `/Community` cho cả GV), tinh chỉnh spacing sao cho **`overflowPx == 0`** ở `1280px` & `1366px`; thay `850.000 đ` / `18.500.000 đ` hardcode bằng số dư ví thật lấy từ API TV5.
   - **Layout Full-Màn & màu nền chuẩn DONET:** Gỡ `bg-body-tertiary` khỏi `<body>` để khôi phục nền kem `#FAF8F5`; nâng cấp container trang làm việc sang `container-fluid px-3 px-lg-4 px-xxl-5` (`max-width: 1680px`).
   - **Admin Navbar & Dashboard:** Đưa link `Khảo thí & Nhiệm vụ` (`/Admin/Academics`) vào đúng `<li class="nav-item admin-nav-item">` trong `<ul>`, chống xuống dòng vỡ bố cục; xóa card thừa `"Chờ nối API TV5"` và đặt khối doanh thu TV5 vào đúng lưới card Dashboard.
3. **Fix toàn bộ lỗi Frontend TV2, TV4, TV5 & dọn rác:**
   - Định nghĩa chuẩn CSS `.role-badge` (active/hover/pill DONET) trong `wwwroot/css/tokens.css` để sửa ngay 12 bộ lọc trên `/Student/Courses` và chip môn trên `/Student/Combinations`.
   - Fix lỗi nhân đôi 2 banner lỗi đỏ (bỏ `ViewData["Error"]` dư ở `_Layout`/`_AdminLayout` hoặc dùng thống nhất `_ErrorBanner`).
   - Fix `tv2-ai-tutor.js`: kiểm tra `if (btn.disabled) return;` khi bấm Enter, khóa `#aiInput` khi hết lượt, không tự mở lại nút Gửi khi lỗi mạng lúc quota = 0; cập nhật copy `Home/Pricing.cshtml` phản ánh đúng hạn mức AI Premium.
   - Thay nút `"Yêu cầu hủy"` toast giả trên `Student/Wallet/Index.cshtml:59` bằng link/form thật sang `/Student/Tutors?tab=bookings`; sửa `showToast(..., 'danger')` $\to$ `'error'` trong `site.js`; thay `Student/Dashboard` và `Teacher/Dashboard` sang dữ liệu thật; sửa ảnh thiếu `avatar_teacher1.png`; bỏ emoji khỏi UI theo Rule 11; hiển thị giờ VN (`UTC+7`) thân thiện trên toàn bộ TV4; xóa 7 file View TV3 mồ côi.

---

# PHẦN 3 (P3): KẾ HOẠCH VIẾT & TRIỂN KHAI DATABASE SQL SERVER THẬT (CẬP NHẬT THEO `integration-review-20261205`)

> **Thay đổi quan trọng của P3 sau khi kéo `integration-review-20261205`:**  
> Nhánh này đã có sẵn `Tv2AcademicConfiguration.cs` (xử lý xong **13/21 Shadow FK** + thêm **8 index TV2** + **6 cột mới ở `AcademicEntities.cs`** + **2 cột mới ở `ExaminationEntities.cs` & `GamificationCommunityEntities.cs`**). Do đó P3 được tinh gọn và cập nhật chính xác để xử lý dứt điểm **8 Shadow FK còn lại**, giải quyết xung đột `GiaoVien_MonHoc`, thiết lập **EF Core Migrations** thay thế hoàn toàn `EnsureCreatedAsync` (và thay cho các script vá tay rời rạc), và đưa web chạy trên **SQL Server thật**.

## 3.1. Tổng thể Schema SQL Server (65 bảng đầy đủ)
- **7 bảng ASP.NET Core Identity:** `AspNetUsers`, `AspNetRoles`, `AspNetUserRoles`, `AspNetUserClaims`, `AspNetUserLogins`, `AspNetUserTokens`, `AspNetRoleClaims`.
- **55 thực thể UML gốc** (đã cập nhật đầy đủ các cột mới của nhánh `integration-review-20261205`: `MonHoc.NhomMon/TrangThai`, `ToHopMon.Loai/MaNguoiTao/TrangThai`, `ToHop_MonHoc.ThuTu`, `HocSinh_ToHop.LaToHopChinh`, `CauHoi.Revision`, `NhiemVuNgay.ScheduledName`).
- **2 bảng Tracking TV3:** `AssignmentRecipient`, `MissionContribution`.
- **1 bảng bổ sung (nếu bạn duyệt tính năng Yêu thích):** `KhoaHocYeuThich` (`PK(MaHoSoHocSinh, MaKhoaHoc)`, `NgayLuu`).

## 3.2. Triệt tiêu dứt điểm 8 Shadow FK còn lại & Xung đột cấu hình

| # | Công việc cụ thể | File cấu hình | Ghi chú an toàn SQL Server |
|---:|---|---|---|
| 1 | Tạo **`Tv5FinanceConfiguration.cs`** map tường minh **7 FK** (`TaiKhoanNhanTien.MaHoSoGiaoVien`, `GiaoDichVi.MaViTien`, `GiaoDichThanhToan.MaViTien`, `PhanChiaDoanhThu.MaChinhSachHoaHong`, `LenhRutTien.MaHoSoGiaoVien`, `LenhRutTien.MaTaiKhoanNhanTien`, `BaoCaoDoanhThuGiaoVien.MaHoSoGiaoVien`) | `Infrastructure/Configurations/Tv5FinanceConfiguration.cs` [MỚI] | **BẮT BUỘC `DeleteBehavior.Restrict`** cho tất cả 7 FK để chặn đứng **SQL Server `Error 1785`** tại kim cương `HoSoGiaoVien → TaiKhoanNhanTien → LenhRutTien`. Thêm Index `(MaViTien, NgayTao)`, Unique `GiaoDichThanhToan.MaGiaoDichNgoai`, Unique `(Thang, Nam)` & `(MaHoSoGiaoVien, Thang, Nam)`. |
| 2 | Vá dòng 21 trong **`Tv4TutoringCommunityConfiguration.cs`**: đổi `.WithMany()` $\to$ `.WithMany(m => m.LichRanhGiaoViens)` | `Infrastructure/Configurations/Tv4TutoringCommunityConfiguration.cs` | Xóa sạch cột shadow trùng `LichRanhGiaoVien.MonHocMaMonHoc`. Đồng thời thêm FK `Restrict` cho `DatLich.NguoiHuy`, `YeuCauHuyBuoi.MaNguoiDungHuy/NguoiDuyet`, `BaoCaoViPham.AdminXuLy`. |
| 3 | **Gỡ xung đột trùng `GiaoVien_MonHoc`:** Xóa `Tv3GiaoVien_MonHocConfiguration` (`Tv3Configuration.cs:7-16`), giữ duy nhất trong `Tv1AccountConfiguration.cs` với `DeleteBehavior.Restrict` | `Tv1AccountConfiguration.cs` & `Tv3Configuration.cs` | Chấm dứt lỗi ghi đè thứ tự reflection không xác định giữa `Cascade` và `NoAction`. |
| 4 | **Gia cố `ApplicationDbContext.cs` & `RowVersion`:** Đặt `.OnDelete(DeleteBehavior.Restrict)` cho toàn bộ quan hệ 1-1 tài chính/đặt lịch (`ViTien`, `KhoanTamGiu`, `PhanChiaDoanhThu`, `YeuCauHuyBuoi`, `HoanTien`, `PhienHoc1V1`, `DanhGia`); thêm `[Timestamp] RowVersion` cho `KhoanTamGiu`, `LenhRutTien`, `DatLich`, `QuotaAI`; nới `TaiKhoan.TenDangNhap` lên `MaxLength(150)`; thống nhất hoa hồng mặc định **20%**. | `ApplicationDbContext.cs`, `FinancialEntities.cs`, `TutoringEntities.cs`, `IdentityEntities.cs`, `GamificationCommunityEntities.cs` | Bảo vệ tính bất biến của sổ cái kế toán và ngăn double-spend ở mức DB. |
| 5 | **Bổ sung cấu hình `KhoaHocYeuThich`** (nếu duyệt) vào `Tv2AcademicConfiguration.cs` | `Infrastructure/Configurations/Tv2AcademicConfiguration.cs` | Composite PK `(MaHoSoHocSinh, MaKhoaHoc)`, `OnDelete(Restrict)`. |
| 6 | **Nâng cấp `tests/TV1.ForeignKeys` thành kiểm thử toàn mô hình:** Khẳng định `db.Model.GetEntityTypes().SelectMany(e => e.GetProperties()).Where(p => p.IsShadowProperty())` trả về **0 phần tử** trên toàn bộ 65 bảng + kiểm chứng sinh DDL SQL Server sạch không `Error 1785`. | `tests/TV1.ForeignKeys/Program.cs` | Ngăn vĩnh viễn bất kỳ thành viên nào tạo lại Shadow FK về sau. |

## 3.3. Hạ tầng EF Core Code-First Migrations & Cơ chế kết nối SQL Server thật

1. **Thiết lập EF Core Migrations chuẩn:**
   - Thêm gói `Microsoft.EntityFrameworkCore.Design` (`PrivateAssets="all"`) vào `DONET_Academy.Backend.csproj`.
   - Tạo `DONET_Academy.Infrastructure/Data/ApplicationDbContextFactory.cs` (`IDesignTimeDbContextFactory<ApplicationDbContext>`).
   - Tạo Migration đầu tiên chuẩn hóa toàn bộ 65 bảng (`InitialCreate_Full65Tables`) trong `DONET_Academy.Infrastructure/Migrations/` và xuất kèm file `scripts/DONET_Academy_FullSchema_SqlServer.sql` bằng `dotnet ef migrations script --idempotent` cho các thành viên khác dùng với SSMS/SQL Express.
   - Đổi `Tv1Seed.cs:16-17`: khi `db.Database.IsRelational()` thì gọi **`await db.Database.MigrateAsync()`** (chỉ giữ `EnsureCreatedAsync()` khi chạy `InMemoryDemo`).
2. **Sửa lỗi `Auto` mode tự fallback RAM (`DONET_Academy.Backend/Program.cs:16-26`):**
   - Trong chế độ `Auto`, tạo bản sao `SqlConnectionStringBuilder` với **`InitialCatalog = "master"`** và **`ConnectTimeout = 8`** để kiểm tra SQL Server / `(localdb)\mssqllocaldb` có sẵn sàng hay không (không còn chết Error 4060 khi `DONET_Academy_DB` chưa tồn tại!).
   - Khi kết nối được SQL Server $\to$ đặt `demo = false` $\to$ `MigrateAsync()` tự động tạo mới `DONET_Academy_DB` + bảng `__EFMigrationsHistory` + 65 bảng thật!
3. **Tách Seeder chuẩn vận hành thật (Idempotent & Transactional):**
   - **`ReferenceDataSeeder.cs` (Chạy ở cả Production & Development):** Seed idempotent từng bảng danh mục cốt lõi (`VaiTro`/`AspNetRoles`, `KhoiLop`, `MonHoc` kèm `NhomMon/TrangThai`, `ToHopMon` mặc định A00/B00/D01/A01 + `ToHop_MonHoc`, `CapDo`, `GoiPremium`, `ChinhSachHuy` 48h, `ChinhSachHoaHong` 20%, `CauHinhHeThong`, `MauNhiemVu` & `NhiemVuNgay` đủ 4 loại `exam`/`assignment`/`lesson`/`ai` có `Condition` & `Reward > 0`).
   - **`DevDemoDataSeeder.cs` (Chỉ chạy ở `Development` khi `Tv1:SeedDemo = true`):** Gộp gọn `DemoDataSeeder` + `Tv2DemoSeeder` trong transaction an toàn; tạo tài khoản mẫu qua `UserManager<ApplicationUser>` với `TaiKhoan.MatKhauHash = "IDENTITY_MANAGED"` (xóa hash giả `"AQAAAA..."`); sửa cứng `MaTaiKhoanNhanTien = 1` thành ID thực vừa insert; seed `BoDe` có `PublishedPaper` chuẩn TV3 để HS thấy đề thi ngay; không gán tay `RowVersion` trên SQL Server.

## 3.4. Kịch bản Kiểm thử Nghiệm thu Cuối cùng (Verification Plan)
1. `tests/TV1.ForeignKeys` (nâng cấp): **0 Shadow Properties** trên toàn bộ 65 bảng + DDL SQL Server hợp lệ.
2. `dotnet ef database update` thành công trên **`(localdb)\mssqllocaldb`** $\to$ kiểm chứng bằng `sqlcmd` thấy đủ 65 bảng + `__EFMigrationsHistory`.
3. Chạy `Run_Web_Demo.bat` $\to$ Backend in khung xanh **`ĐÃ KẾT NỐI SQL SERVER THÀNH CÔNG!`** (không còn vàng InMemory).
4. Chạy bộ kiểm thử E2E đủ 5 thành viên + **Persistence Test** (tắt hẳn Backend + Web, bật lại, kiểm tra tài khoản mới, số dư ví, lịch sử `GiaoDichVi`, khóa học đã mua + yêu thích, quota AI Premium, bài thi/nhiệm vụ TV3, lịch 1-1 + phòng Jitsi, bài đăng cộng đồng vẫn còn nguyên trong SQL Server).
5. Chạy lại Chrome 1366×900 kiểm chứng: `overflowPx == 0`, Role Switcher khớp khít, 9 modal TV4 nổi trên backdrop, bộ lọc `.role-badge` hiển thị đẹp, Admin Navbar gọn 1 hàng, lịch sử `GiaoDichVi` hiện đầy đủ từng giao dịch.

---

# CÂU HỎI CẦN BẠN DUYỆT TRƯỚC KHI BẮT ĐẦU SỬA CODE & VIẾT DATABASE

Mình dừng tại bước `/plan` chờ bạn xác nhận nhanh **4 điểm chốt** (nhánh xuất phát giờ sẽ là **`integration-review-20261205`** thay cho `main`):

1. **Nhánh làm việc:** Xác nhận mình sẽ tách nhánh mới (ví dụ `feat-full-integration-fix-and-sqldb`) từ **`origin/integration-review-20261205` (`7443c27`)** để triển khai toàn bộ P2 (fix BA + FE) và P3 (Database SQL Server thật)?
2. **Phòng học 1-1 & Tính năng Yêu thích khóa học:**
   - Phòng học 1-1: đồng ý nhúng **Jitsi Meet (`meet.jit.si`)** vào trang phòng học nội bộ DONET (video/mic/share màn hình thật + điểm danh + nghiệm thu)?
   - Khóa học yêu thích: đồng ý thêm bảng **`KhoaHocYeuThich`** + API + nút `"Lưu vào yêu thích"` hoạt động thật trên `Courses/Details` (vì nhánh TV2 mới gỡ nút giả chứ chưa làm tính năng này)?
3. **Nạp/Rút ví TV5 trên SQL Server thật & Model Gemini AI:**
   - Đồng ý mở nút **Xác nhận nạp VietQR Sandbox** & rút tiền (trong `Development`) hoạt động được trên **SQL Server thật** (hiện TV5 đang khóa `503` khi `IsRelational() == true`) để nhóm test/demo luồng tiền thật trên DB SQL?
   - Đồng ý đổi model Gemini mặc định từ `gemini-3.5-flash-lite` sang `gemini-2.5-flash` (vẫn cho phép override qua `user-secrets`) và giữ chế độ fallback an toàn khi chưa nhập API Key?
4. **SQL Server mục tiêu:** Đồng ý tạo Database thật **`DONET_Academy_DB`** qua **EF Core Migrations** trên `(localdb)\mssqllocaldb` của máy bạn (kèm xuất script `.sql` idempotent dự phòng cho các bạn trong nhóm)?
