# PLAN FRONTEND (`EVOLVE_01`): PHÂN TÍCH TÁC ĐỘNG, TÁI CẤU TRÚC KHÔNG XUNG ĐỘT & NỐI API CHO TV4

**Phạm vi:** Project `DONET_Academy.Web` (Host Frontend MVC — Port `5128`)  
**Mục tiêu kép:**
1. Đánh giá trung thực xem Frontend hiện tại có phải đổi công nghệ lõi hay viết lại nhiều không khi chuyển sang kiến trúc 2 Host **`evolve_01`**.
2. Thiết kế kiến trúc Frontend **BFF (Backend-For-Frontend)** chuẩn sạch để **cả 5 thành viên (TV1–TV5) cắm Backend vào sau này KHÔNG BAO GIỜ bị xung đột code**, đồng thời bảo toàn 100% thẩm mỹ nhận diện DONET Academy đã chốt.

---

## PHẦN 1. PHÂN TÍCH THẲNG THẮN: FRONTEND CẦN ĐỔI GÌ & GIỮ GÌ KHI SANG `EVOLVE_01`?

### 1.1. Công nghệ lõi & Thẩm mỹ UI: **GIỮ NGUYÊN 100% (KHÔNG ĐẬP ĐI XÂY LẠI)**

| Thành phần | Giữ nguyên hay Đổi? | Lý do kỹ thuật |
| :--- | :---: | :--- |
| **ASP.NET Core MVC + Razor Views + Areas (`Student`, `Teacher`, `Admin`)** | **Giữ nguyên 100%** | Trong mô hình `evolve_01`, `DONET_Academy.Web` đóng vai trò là **Frontend MVC Server (BFF)** chạy ở Port `5128`, hoàn toàn tách biệt với `DONET_Academy.Backend` (Port `5129`). Không cần chuyển sang React/Vue/Angular (không vi phạm Rule 5 `AGENTS.md`). |
| **Bootstrap 5 + `tokens.css` + `animations.css`** | **Giữ nguyên 100%** | Toàn bộ bảng màu Vàng Hổ Phách (`#FCB712` $\to$ `#FA7E0A`), Trắng Be (`#FAF8F5`), Font **Arial**, Logo DA, **2D SVG Rigging Bé Chim Hoàng Anh**, và toàn bộ vi chuyển động Emil/Apple không hề bị ảnh hưởng bởi kiến trúc 2 Host. |
| **Hệ thống Modal Bootstrap 5 (`modal-apple-blur` + Teleport ra `<body>`)** | **Giữ nguyên 100%** | Cơ chế chống stacking context vừa hoàn thiện tiếp tục dùng tốt cho mọi form POST/AJAX mới. |
| **Tách biệt Cổng User & Cổng Admin (`/Admin`)** | **Giữ nguyên 100%** | `_Layout.cshtml` (User) và `_AdminLayout.cshtml` (Admin) vẫn tách biệt hoàn toàn. |

### 1.2. Thứ BẮT BUỘC PHẢI SỬA (~30% tầng kết nối của `DONET_Academy.Web`)

Mặc dù không phải viết lại giao diện CSS/HTML, nhưng để chạy đúng chuẩn `evolve_01` và **không gây xung đột giữa 5 thành viên**, tầng kết nối của Frontend cần **5 nâng cấp kiến trúc bắt buộc**:

1. **Cắt đứt hoàn toàn Database khỏi Frontend:**
   * Xóa `<ProjectReference Include="..\DONET_Academy.Infrastructure\..." />` khỏi `DONET_Academy.Web.csproj`.
   * Không 1 Controller hay View nào trong `DONET_Academy.Web` được phép `using DONET_Academy.Infrastructure` hay inject `ApplicationDbContext`.
2. **Dùng mô hình BFF (Backend-For-Frontend) thay vì để trình duyệt gọi thẳng Backend API:**
   * **Tại sao BFF tốt hơn gọi thẳng `fetch('http://localhost:5129/api/...')` từ JS?**
     * **Bảo mật tuyệt đối:** Bearer Token từ Backend nằm gọn trong **HTTP-only Encrypted Cookie** (`Donet.Frontend.Auth`) của `DONET_Academy.Web`. Trình duyệt / JavaScript không bao giờ chạm được vào token $\to$ chống đánh cắp XSS 100%.
     * **Không bao giờ dính lỗi CORS:** Trình duyệt chỉ gọi về cùng origin `http://localhost:5128` (MVC Action / AJAX Handler), sau đó `DONET_Academy.Web` dùng `BackendApiClient` (`IHttpClientFactory`) gọi sang `http://localhost:5129`.
     * **Giữ nguyên AntiForgeryToken (`@Html.AntiForgeryToken()`)** cho mọi form POST/PUT/DELETE.
3. **Bỏ dần `LegacyDemoController` & Chuyển View từ nhận Raw Entity sang nhận Typed DTO (`Core/Contracts`):**
   * Hiện tại các View cũ đang khai báo `@model List<DONET_Academy.Core.Entities.HoSoGiaoVien>` (trực tiếp EF Core Entity với navigation property vòng tròn `HoSoGiaoVien -> LichRanh -> DatLich -> HoSoHocSinh -> ...`). Khi truyền qua JSON từ Backend sang Frontend rất dễ bị mất dữ liệu vòng lặp (`ReferenceHandler.IgnoreCycles`) hoặc lộ cột nhạy cảm (`MatKhauHash`, `ProviderToken`).
   * **Giải pháp:** Mỗi thành viên chuyển từng View mình phụ trách sang nhận **DTO sạch** từ `DONET_Academy.Core/Contracts/Tv{X}Contracts.cs`.
4. **Chia nhỏ các file Controller "khổng lồ" & file `site.js` để CHỐNG XUNG ĐỘT GIT 100%:**
   * **Vấn đề lớn đang tồn tại trong `main`:**
     * Tất cả 8 Controller Học sinh đang nhét chung vào **1 file duy nhất** `StudentFeatureControllers.cs`.
     * Tất cả 6 Controller Giáo viên đang nhét chung vào **1 file duy nhất** `TeacherControllers.cs`.
     * Tất cả 5 Controller Admin đang nhét chung vào **1 file duy nhất** `AdminControllers.cs`.
     * Mọi JS đang nằm chung trong **1 file** `site.js`.
   * $\Rightarrow$ **Hậu quả đã thấy rõ giữa `TuanEm` và `Tl-30`:** Cứ 2 người cùng sửa nhánh là **chắc chắn conflict 100%** ở 3 file Controller này và `Program.cs`!
   * **Giải pháp triệt để (`evolve_01`):** Tách mỗi Controller ra **1 file riêng đúng tên** (`TutorsController.cs`, `CommunityController.cs`, `WalletController.cs`, `ScheduleController.cs`, `ClassroomsController.cs`, `ModerationController.cs`...) và tách JS ra `wwwroot/js/modules/tv4-tutoring.js`, `tv4-community.js`, `tv5-wallet.js`... Khi đó 5 thành viên sửa code song song **0% xung đột!**
5. **Khắc phục 4 hồi quy (regressions) mà nhánh `TuanEm` đã vô tình tạo ra trên Frontend:**
   * **Hồi quy 1 — Mất giao diện 5 View đẹp:** Phục hồi bố cục, thẻ card, bộ lọc và Apple Modal chuẩn DONET cho `Admin/Dashboard`, `Admin/Users`, `Admin/TeacherVerifications`, `Admin/Settings` (có đủ 4 tab cho TV1/TV3/TV4/TV5), và `Home/Pricing` — nhưng giữ nguyên data binding từ API thật của TV1!
   * **Hồi quy 2 — `_AuthModal.cshtml` gọi HTTP API đồng bộ trên mọi trang:** Bỏ `@inject Tv1ApiClient` + `await SendAsync("api/profiles/options")` ra khỏi Partial View dùng chung trong `_Layout.cshtml`; chuyển sang gọi lazy qua endpoint `/Account/RegistrationOptions` bằng JS khi user bấm mở Modal Đăng ký (kèm `IMemoryCache` 10 phút trên Frontend) $\to$ trang chủ mở tức thì trong 10ms kể cả khi Backend đang khởi động!
   * **Hồi quy 3 — Khung trắng nổi `position-fixed bottom-0 end-0` lệch tông trong `_Layout.cshtml`:** Gỡ bỏ hộp thô này, tích hợp gọn gàng **Hồ sơ + Chuông thông báo có badge số chưa đọc (SSE realtime) + Đăng xuất** vào thanh Navbar / Capsule người dùng đã đăng nhập.
   * **Hồi quy 4 — Middleware chặn `legacy` hard-code trong `Web/Program.cs`:** Thay cách kiểm tra `var tv1 = ...` hard-code bằng thuộc tính chuẩn `[LegacyDemoOnly]` (Custom Attribute) hoặc danh sách cấu hình sạch, để mỗi khi TV2, TV3, TV4, TV5 hoàn thành module thật là gỡ Attribute ở đúng Controller của mình mà **không cần đụng vào `Program.cs` chung**!

---

## PHẦN 2. KIẾN TRÚC FRONTEND CHUẨN `EVOLVE_01` (DÙNG CHUNG CHO CẢ 5 THÀNH VIÊN)

```text
DONET_Academy.Web/
├── Services/
│   ├── BackendApiClient.cs          # Nâng cấp từ Tv1ApiClient: hỗ trợ GET/POST/PUT/DELETE, tự gắn Bearer Cookie, chuẩn hóa lỗi 400/401/403/404/409/503
│   └── LegacyDemoView.cs            # Giữ tạm cho TV2, TV3 chưa chuyển API
├── Views/Shared/
│   ├── _Layout.cshtml               # User Layout (Tích hợp Notification Bell SSE + Profile Menu gọn đẹp)
│   ├── _AuthModal.cshtml            # Lazy-load options khi mở modal (không block render)
│   ├── _MascotOrioleRig.cshtml      # Giữ nguyên 100%
│   ├── _LoadingSkeleton.cshtml      # [NEW] Skeleton chuẩn Rule 13 & 40
│   ├── _EmptyState.cshtml           # [NEW] Trạng thái rỗng chuẩn Rule 13
│   └── _ErrorBanner.cshtml          # [NEW] Hiển thị lỗi API thân thiện (mất kết nối Backend, 409 Conflict...)
├── Areas/
│   ├── Student/Controllers/
│   │   ├── TutorsController.cs      # [TV4 - Tách file riêng]
│   │   ├── CommunityController.cs   # [TV4 - Tách file riêng]
│   │   ├── WalletController.cs      # [TV5 - Tách file riêng]
│   │   └── LegacyStudentControllers.cs # [Tạm giữ cho TV2, TV3]
│   ├── Teacher/Controllers/
│   │   ├── ScheduleController.cs    # [TV4 - Tách file riêng]
│   │   ├── ClassroomsController.cs  # [TV4 - Tách file riêng]
│   │   ├── WalletController.cs      # [TV5 - Tách file riêng]
│   │   └── LegacyTeacherControllers.cs # [Tạm giữ cho TV3]
│   └── Admin/Controllers/
│       ├── Tv1AdminControllers.cs   # [TV1]
│       ├── ModerationController.cs  # [TV4 - Duyệt báo cáo vi phạm & yêu cầu hủy 48h]
│       └── PayoutsController.cs     # [TV5]
└── wwwroot/js/
    ├── site.js                      # Chỉ giữ core: Modal Teleport, Toast, Mascot 2D Rigging
    └── modules/
        ├── tv1-auth-modal.js        # Lazy-load options đăng ký + SSE chuông thông báo
        ├── tv4-tutoring.js          # Đặt lịch, đếm ngược 48h, hủy buổi, đánh giá sao
        └── tv4-community.js         # Đăng bài, bình luận, toggle Vote lạc quan, báo cáo vi phạm
```

---

## PHẦN 3. KẾ HOẠCH NÂNG CẤP GIAO DIỆN CHO CÁC MÀN HÌNH CỦA THÀNH VIÊN 4 (MINH)

Tuân thủ nghiêm ngặt **`AGENTS.md`** (Rule 9–13, Rule 26–28, Rule 36–40 — màu Vàng Hổ Phách, Trắng Be, Font Arial, đủ trạng thái Loading/Empty/Error, Responsive, `prefers-reduced-motion`, chỉ animate `transform` & `opacity`):

| # | Màn hình / Route Frontend | Loại | Thay đổi cụ thể để kết nối Backend TV4 (`evolve_01`) |
| :-: | :--- | :---: | :--- |
| 1 | **`/Student/Tutors`** (`Areas/Student/Views/Tutors/Index.cshtml`) | Nâng cấp | • Nhận `List<TutorListItemDto>` từ `GET /api/tutoring/tutors`.<br/>• Bổ sung thanh lọc theo **Môn học**, **Từ khóa**, **Sắp xếp theo số sao / giá**.<br/>• Thêm tab **"Lịch học 1-1 của tôi"** (hiển thị các buổi đã đặt, nút **Vào phòng học**, nút **Gửi yêu cầu hủy** kèm bộ đếm điều kiện 48h, nút **Đánh giá 1–5 sao** sau khi hoàn thành).<br/>• Đủ 3 trạng thái: Skeleton loading, Empty state khi không có lịch trống, Error banner khi Backend lỗi. |
| 2 | **`/Student/Tutors/Book/{slotId}`** (`Areas/Student/Views/Tutors/Book.cshtml`) | Nâng cấp | • Nhận `BookingConfirmViewModel` (kèm `RowVersion` Base64 và `ChinhSachHuy` đọc thật từ DB).<br/>• Thay nút mock JS bằng Form `POST /Student/Tutors/ConfirmBook` có `@Html.AntiForgeryToken()` + khóa nút bấm (`disabled` + spinner) chống bấm đúp.<br/>• Nếu API trả `409 Conflict` (slot vừa có người đặt) hoặc thiếu số dư $\to$ hiện thông báo rõ kèm nút đi nạp tiền `/Student/Wallet`. |
| 3 | **`/Teacher/Schedule`** (`Areas/Teacher/Views/Schedule/Index.cshtml`) | Nâng cấp | • Nhận lịch dạy thật từ `GET /api/tutoring/schedule/my`.<br/>• Nối Modal **"Mở Ca Dạy 1-1 Mới"** (`addSlotModal`) vào `POST /Teacher/Schedule/Create` (chỉ liệt kê các môn đã được Admin duyệt!).<br/>• Thêm nút **Sửa** / **Xóa** (có modal xác nhận) cho các ca `TrangThai == Trong`, gửi kèm `RowVersion`. |
| 4 | **`/Teacher/Classrooms`** (`Areas/Teacher/Views/Classrooms/Index.cshtml`) | Nâng cấp | • Nhận danh sách phiên học thật từ `GET /api/tutoring/sessions/my`.<br/>• Nút **"Vào Giảng Dạy"** gọi `POST /Teacher/Classrooms/Join` để ghi nhận `GioVaoGiaoVien` rồi mới mở phòng.<br/>• Nút **"Nghiệm Thu Buổi Dạy"** mở Modal nhập `GhiChuBuoiHoc` $\to$ gọi `POST /Teacher/Classrooms/Complete` kích hoạt quyết toán 80/20 thật và hiển thị trạng thái đã quyết toán. |
| 5 | **`/Student/Community`** (`Areas/Student/Views/Community/Index.cshtml` + **`Details.cshtml`** [NEW]) | Nâng cấp + Thêm mới | • Nhận `PagedResult<PostListItemDto>` từ `GET /api/community/posts` (hỗ trợ tìm kiếm, phân trang).<br/>• Nối Modal **"Đặt Câu Hỏi Học Tập Mới"** (`createPostModal`) vào `POST /Student/Community/Create` thật (thay cho mock chèn DOM).<br/>• Nút **Vote (`▲ Hữu ích`)** gọi AJAX về `/Student/Community/Vote` (có phản hồi micro-animation nảy nhẹ `scale` và tô màu active khi user đã vote).<br/>• Thêm trang chi tiết bài viết để xem & gửi **Bình luận (`BinhLuan`)**, sửa/xóa mềm bài của mình, và Modal **Báo cáo vi phạm (`BaoCaoViPham`)**. |
| 6 | **`/Admin/Moderation`** (`Areas/Admin/Views/Moderation/Index.cshtml`) & Tab Chính sách Hủy trong **`/Admin/Settings`** | Thêm mới + Khôi phục | • Gồm 2 tab gọn gàng trên `_AdminLayout`:<br/>  1. **Duyệt Yêu cầu Hủy buổi & Hoàn tiền 48h** (hiển thị rõ badge `Đúng hạn ≥48h — Hoàn 100%` màu xanh vs `Hủy muộn <48h — Hoàn 0%` màu cam, nút Duyệt / Từ chối).<br/>  2. **Kiểm duyệt Báo cáo Vi phạm** (`BaoCaoViPham` — xem nội dung bị tố cáo, nút **Ẩn nội dung (`DaXoaAn`)** hoặc **Bỏ qua**).<br/>• Bổ sung link menu **"Kiểm Duyệt & Hủy Lịch"** lên `_AdminLayout.cshtml`. |

---

## PHẦN 4. LỘ TRÌNH THỰC HIỆN FRONTEND 3 GIAI ĐOẠN (KHÔNG XUNG ĐỘT)

1. **Giai đoạn 1 — Chuẩn hóa Nền tảng Frontend `evolve_01` (Ngay sau khi merge `TuanEm`):**
   * Nâng cấp `Tv1ApiClient` $\to$ `BackendApiClient` dùng chung.
   * Tách 3 file Controller gộp thành các file Controller riêng theo từng module.
   * Khôi phục 5 View bị `TuanEm` cắt cụt (`Admin/Dashboard`, `Admin/Users`, `Admin/TeacherVerifications`, `Admin/Settings`, `Home/Pricing`).
   * Chuyển `_AuthModal.cshtml` sang lazy-load và hợp nhất nút Hồ sơ/Thông báo/Đăng xuất lên Navbar.
   * Tạo 3 Partial View chuẩn trạng thái động (`_LoadingSkeleton`, `_EmptyState`, `_ErrorBanner`).
2. **Giai đoạn 2 — Nối Frontend cho Thành viên 4 (Minh):**
   * Lần lượt hoàn thiện 6 màn hình TV4 (Tutors, Book, Schedule, Classrooms, Community, Admin Moderation) + 2 file JS sạch (`tv4-tutoring.js`, `tv4-community.js`).
   * Xóa các endpoint demo của TV4 khỏi `DONET_Academy.Backend/Demo/*` ngay khi màn hình thật hoạt động xong.
3. **Giai đoạn 3 — Mở đường cho TV2, TV3, TV5 cắm vào không xung đột:**
   * TV5 chỉ việc tạo/sửa `Student/WalletController.cs`, `Teacher/WalletController.cs`, `Admin/PayoutsController.cs` + `tv5-wallet.js` gọi `BackendApiClient` (0% đụng file TV1 và TV4!).
   * TV2 và TV3 làm tương tự trên file Controller & JS riêng của họ.

---

## PHẦN 5. CHECKLIST KIỂM TRA FRONTEND (THEO `AGENTS.md` BƯỚC 3.2)

* [ ] Không còn tham chiếu `DONET_Academy.Infrastructure` hoặc `ApplicationDbContext` trong `DONET_Academy.Web`.
* [ ] 100% form POST/PUT/DELETE có `@Html.AntiForgeryToken()`.
* [ ] Không lộ Bearer Token trong JavaScript, LocalStorage hay DOM.
* [ ] Đủ 3 trạng thái Loading (Skeleton), Empty State, Error Banner khi Backend tắt hoặc trả lỗi `409`/`403`/`503`.
* [ ] Giữ nguyên 100% nhận diện DONET (Arial, `#FCB712` $\to$ `#FA7E0A`, `#FAF8F5`, Logo DA, Bé Chim 2D SVG Rigging góc 3 giờ).
* [ ] Đáp ứng Responsive (Desktop/Tablet/Mobile) và tôn trọng `@media (prefers-reduced-motion: reduce)`.
