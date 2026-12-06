# BÁO CÁO PHÂN TÍCH CHUYÊN SÂU THÀNH VIÊN 4 (TV4): UML, USE CASE, EVENT BACKEND & CÁC LỖI LUỒNG / LOGIC

**Phiên bản mã nguồn đối chiếu:** Nhánh `integration-review-20261205` — commit `ffabca0` (đã đồng bộ về `D:\CODE programe\DOTNET Pj\DONET_Academy_Project`, build `Release` 0 lỗi).  
**Tài liệu đối chiếu:** [phan_cong_plan.md](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/phan_cong_plan.md) & [uml_summary.txt](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/uml_summary.txt).  
**Mục tiêu báo cáo:** Tổng hợp toàn bộ chức năng, bảng UML, từng Use Case, từng Event/Side-effect Backend theo mọi nhánh điều kiện, và bóc tách các **lỗi luồng & logic thiết kế/triển khai** đang tồn tại trong code TV4 để rà soát trước khi chỉnh sửa.

---

## PHẦN 1. TỔNG QUAN PHẠM VI TV4 THEO UML & PHÂN CÔNG

### 1.1. 5 Module nghiệp vụ TV4 phụ trách
Theo `phan_cong_plan.md`:
1. **Module 5 (`M5`) — Tìm gia sư, Quản lý lịch rảnh & Đặt lịch 1-1 (`LichRanhGiaoVien`, `DatLich`)**
2. **Module 6 (`M6`) — Phòng học trực tuyến 1-1 & Nghiệm thu buổi học (`PhienHoc1V1`)**
3. **Module 7 (`M7`) — Chính sách hủy 48 giờ, Yêu cầu hủy buổi & Hoàn tiền (`ChinhSachHuy`, `YeuCauHuyBuoi`, `HoanTien`)**
4. **Module 8 (`M8`) — Đánh giá chất lượng buổi học 1–5 sao (`DanhGia`)**
5. **Module 16 (`M16`) — Diễn đàn Cộng đồng, Bình luận, Vote 1 phiếu/người & Kiểm duyệt vi phạm (`BaiDang`, `BinhLuan`, `Vote`, `BaoCaoViPham`)**

### 1.2. 11 Thực thể UML của TV4 & Sai khác Schema so với `phan_cong_plan.md`
Toàn bộ 11 bảng đã được cấu hình trong [TutoringEntities.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Core/Entities/TutoringEntities.cs), [GamificationCommunityEntities.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Core/Entities/GamificationCommunityEntities.cs), [Tv4TutoringCommunityConfiguration.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Configurations/Tv4TutoringCommunityConfiguration.cs) và [ApplicationDbContext.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Data/ApplicationDbContext.cs):

| STT | Bảng UML | Cạnh UML liên quan (`uml_summary.txt`) | Khóa chính / Unique Index / Concurrency thực tế | Sai khác đặt tên / thiết kế so với `phan_cong_plan.md` |
|---:|---|---|---|---|
| 1 | `LichRanhGiaoVien` | `edge_a16` (`HoSoGiaoVien ->`), `edge_a17` (`MonHoc ->`), `edge_a20` (`-> DatLich`) | PK `MaLichRanh`; Index `(MaHoSoGiaoVien, ThoiGianBatDau, TrangThai)`; `[Timestamp] RowVersion` (`IsRowVersion()`) | `BatDau/KetThuc` $\to$ `ThoiGianBatDau/ThoiGianKetThuc`; `GiaBuoiVND` $\to$ `GiaTien` |
| 2 | `ChinhSachHuy` | `edge_a21` (`-> DatLich`) | PK `MaChinhSachHuy`; Index `(TrangThai, HieuLucTu)`; Có method `DuDieuKienHoan(start, reqTime)` | `SoGioBaoTruoc` $\to$ `SoGioTruocBuoiHoc`; `TiLeHoanDungHan` $\to$ `TiLeHoanTien` (`1.0` hoặc `0.0`) |
| 3 | `DatLich` | `edge_a18` (`HoSoHocSinh ->`), `edge_a19` (`NguoiDung ->`), `edge_a20` (`LichRanh ->`), `edge_a21` (`CSHuy ->`), `edge_a22/23/27/31` | PK `MaDatLich`; **UQ `MaLichRanh`** (Phương án A); FK `NguoiHuy -> NguoiDung` (Restrict); `[Timestamp] RowVersion` | `GiaChotVND` $\to$ `GiaTien`; `NgayDat` $\to$ `ThoiGianDat`; `MaCSHuy` là `int?` (nullable) |
| 4 | `PhienHoc1V1` | `edge_a22` (`DatLich ->`) | PK `MaPhienHoc`; **UQ `MaDatLich`**; Index `MaPhong` | `BatDauThucTe` $\to$ `ThoiGianVaoThucTe`; thêm `LinkPhongHoc` (`/Classroom/Room/{id}`), `GhiChuBuoiHoc` |
| 5 | `YeuCauHuyBuoi` | `edge_a23` (`DatLich ->`), `edge_a26` (`NguoiDung ->`), `edge_a24` (`-> HoanTien`), `edge_d1` (`«khi hủy» -> KhoanTamGiu`) | PK `MaYeuCauHuy`; **UQ `MaDatLich`**; FK `MaNguoiDungHuy`, `NguoiDuyet -> NguoiDung` (Restrict) | `NgayYeuCau` $\to$ `ThoiGianHuy`; thêm `DaDuyet (bool)` song song `TrangThai` |
| 6 | `HoanTien` | `edge_a24` (`YeuCauHuyBuoi ->`), `edge_a25` (`GiaoDichVi ->`) | PK `MaHoanTien`; **UQ `MaYeuCauHuy`**; **UQ filtered `MaGiaoDichVi IS NOT NULL`** | `SoTienHoanVND` $\to$ `SoTienHoan`; `NgayHoan` $\to$ `NgayHoanTien` |
| 7 | `DanhGia` | `edge_a27` (`DatLich ->`) | PK `MaDanhGia`; **UQ `MaDatLich`**; `[Range(1, 5)] SoSao` | `NhanXet` $\to$ `BinhLuan`; `NgayTao` $\to$ `NgayDanhGia` |
| 8 | `BaiDang` | `edge_a58` (`NguoiDung ->`), `edge_a59` (`-> BinhLuan`), `edge_a61` (`-> Vote`) | PK `MaBaiDang`; Index `(DaXoaAn, NgayDang)` | Thêm cột `TrangThai (bool = true)` song song `DaXoaAn (bool = false)` |
| 9 | `BinhLuan` | `edge_a59` (`BaiDang ->`), `edge_a60` (`NguoiDung ->`) | PK `MaBinhLuan`; Index `(MaBaiDang, DaXoaAn)` | Khớp kế hoạch (`DaXoaAn = true` để ẩn mềm) |
| 10 | `Vote` | `edge_a61` (`BaiDang ->`), `edge_a62` (`NguoiDung ->`) | PK kép `(MaBaiDang, MaNguoiDung)` (chặn 1 phiếu/người ở tầng DB) | `GiaTriVote` $\to$ `DiemVote` (`+1` hoặc `-1`) |
| 11 | `BaoCaoViPham` | `edge_a64` (`NguoiDung ->`) | PK `MaBaoCao`; Index `(TrangThai, NgayTao)` & `(MaNguoiDungBaoCao, LoaiDoiTuong, MaDoiTuong)`; FK `AdminXuLy -> NguoiDung` | `DoiTuongID` $\to$ `MaDoiTuong`; thêm `GhiChuXuLy`, `DaXuLy (bool)` |

### 1.3. Phụ thuộc liên thành viên & Kiến trúc tầng
- **Từ TV1:**
  - [ICurrentUserService.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Core/Interfaces/ICurrentUserService.cs): `GetCurrentUserId()`, `GetCurrentStudentId()`, `GetCurrentTeacherId()` đọc từ claims `donet:user`, `donet:student`, `donet:teacher`.
  - [ITeacherEligibilityService.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Core/Interfaces/ITeacherEligibilityService.cs): `CanTeachAsync(maHoSoGiaoVien, maMonHoc)` kiểm tra đồng thời `GiaoVien_MonHoc.TrangThaiDuyet == DaDuyet`, `HoSoGiaoVien.TrangThaiDuyet == DaDuyet`, `TaiKhoan.TrangThai == true`.
  - [INotificationService.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Core/Interfaces/INotificationService.cs): `TaoThongBaoAsync(maNguoiDung, tieuDe, noiDung)` lưu DB `ThongBao` và bắn SignalR `NotificationReceived` qua `NotificationHub`. (**Lưu ý:** Signature không nhận `LinkLienKet`).
  - [ProfilesController.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/ProfilesController.cs): API `TheoDoi` (`GET/PUT/DELETE /api/profiles/following/{teacherId}`) do TV1 code, FE TV4 (`/Student/Tutors/ToggleFollow`) gọi qua.
- **Từ TV2:** Bảng `MonHoc` (`MaMonHoc`, `TenMonHoc`).
- **Từ TV5 ([IWalletService.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Core/Interfaces/IWalletService.cs) & [WalletService.cs](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/WalletService.cs)):**
  - `TamGiuTienDatLichAsync(maHocSinh, maDatLich, soTien)`: trừ `SoDuKhaDung` $\to$ cộng `SoDuDongBang`, tạo `KhoanTamGiu` + `GiaoDichVi` (`TamGiuDatLich`).
  - `HoanTienHuyLichAsync(maYeuCauHuy, maDatLich, soTienHoan)`: trừ `SoDuDongBang` $\to$ cộng `SoDuKhaDung`, set `KhoanTamGiu.DaGiaiPhong = true`, tạo `GiaoDichVi` (`HoanTienHuyLich`) + `HoanTien` (chỉ khi `soTienHoan > 0`, **yêu cầu `soTienHoan == escrow.SoTien`**).
  - `QuyetToanBuoiHocAsync(maDatLich)`: giải phóng `KhoanTamGiu` (`SoDuDongBang -= escrow.SoTien`, `DaGiaiPhong = true`), tạo `PhanChiaDoanhThu` (mặc định 20% sàn / 80% GV từ `ChinhSachHoaHong`), cộng `SoDuKhaDung` ví GV + tạo `GiaoDichVi` (`QuyetToanDoanhThu`).
- **Đăng ký DI TV4 ([TeamModuleExtensions.cs:L57-L66](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Extensions/TeamModuleExtensions.cs#L57-L66)):**
  - `ITutoringService -> TutoringService` (Scoped)
  - `ICancellationService -> CancellationService` (Scoped)
  - `ICommunityService -> CommunityService` (Scoped)
  - `SessionAutoCompletionService` (`BackgroundService`, chạy sau 1 phút khởi động, lặp mỗi 15 phút).

---

## PHẦN 2. PHÂN TÍCH CHI TIẾT TOÀN BỘ CHỨC NĂNG, USE CASE & EVENT BACKEND

### 2.1. MODULE 5 (`M5`): TÌM GIA SƯ, QUẢN LÝ LỊCH RẢNH & ĐẶT LỊCH 1-1

#### UC-4.1: Xem & Lọc danh sách gia sư đã duyệt + ca rảnh sắp tới
- **Actor:** Khách / Học sinh / Mọi người dùng (`AllowAnonymous`)
- **Backend API:** `GET /api/tutoring/tutors?maMonHoc=&search=&maxPrice=` ([TutoringScheduleController.cs:L13-L19](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs#L13-L19))
- **FE BFF:** `GET /Student/Tutors` ([Student/TutorsController.cs:L15-L49](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Areas/Student/Controllers/TutorsController.cs#L15-L49))
- **Logic & Event Backend (`TutoringService.GetApprovedTutorsAsync`, L112–L197):**
  1. Truy vấn toàn bộ `HoSoGiaoVien` thỏa `TrangThaiDuyet == DaDuyet` và `TaiKhoan.TrangThai == true`, sắp xếp theo `DanhGiaTB DESC, SoNamKinhNghiem DESC`.
  2. Lấy toàn bộ `GiaoVien_MonHoc` đã duyệt (`DaDuyet`) và đếm số `DanhGia` theo từng `MaHoSoGiaoVien`.
  3. Với từng giáo viên:
     - Nếu lọc `maMonHoc`: bỏ qua GV không có môn đó ở trạng thái `DaDuyet`.
     - Nếu lọc `search`: khớp không phân biệt hoa thường trên `HoTen`, `GioiThieu`, hoặc tên các môn đã duyệt.
     - Lọc các `LichRanhGiaoVien` trên bộ nhớ: `TrangThai == Trong && ThoiGianBatDau > UtcNow`, lọc thêm theo `maMonHoc` và `GiaTien <= maxPrice`.
     - Nếu có `maxPrice` và `availableSlots.Count == 0` VÀ không có môn nào trong `approvedSubjects` có `GiaTienMoiGio <= maxPrice` $\to$ bỏ qua GV. *(Xem Lỗi #10 ở Phần 4 về trường hợp lọc chéo môn)*.
- **Output:** `200 OK` trả về `List<TutorListItemDto>` (kèm `RowVersionBase64` của từng `SlotDto`).

#### UC-4.2: Giáo viên xem lịch rảnh & môn được phép dạy của mình
- **Actor:** Giáo viên (`Authorize(Roles = "GiaoVien")`)
- **Backend API:** `GET /api/tutoring/schedule/my` ([TutoringScheduleController.cs:L21-L23](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs#L21-L23))
- **FE BFF:** `GET /Teacher/Schedule`
- **Logic (`TutoringService.GetTeacherScheduleAsync`, L199–L229):**
  - Lấy `MaHoSoGiaoVien` từ claim `donet:teacher`.
  - Trả về tất cả `LichRanhGiaoVien` của GV (sắp xếp `ThoiGianBatDau DESC`), gắn thêm tên học sinh đặt từ `s.DatLichs.FirstOrDefault()?.HoSoHocSinh?.NguoiDung?.HoTen` + danh sách `ApprovedSubjects` (`GiaoVien_MonHoc.TrangThaiDuyet == DaDuyet`).

#### UC-4.3: Giáo viên mở khung giờ rảnh mới (`LichRanhGiaoVien.capNhatLich()`)
- **Actor:** Giáo viên (`Authorize(Roles = "GiaoVien")`)
- **Backend API:** `POST /api/tutoring/schedule` ([TutoringScheduleController.cs:L25-L30](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs#L25-L30))
- **Input:** `CreateSlotRequest(MaMonHoc, ThoiGianBatDau, ThoiGianKetThuc, GiaTien [Range(50000, 100000000)])`
- **Tiền điều kiện & Các nhánh ngoại lệ (`TutoringService.CreateSlotAsync`, L231–L274):**
  1. Gọi `eligibilityService.CanTeachAsync(teacherId, MaMonHoc)`: nếu `false` (hồ sơ chưa duyệt / môn chưa duyệt / tài khoản bị khóa) $\to$ **`403 Forbidden`**.
  2. Chuẩn hóa thời gian qua `NormalizeToUtc`: `Utc` giữ nguyên, `Local` gọi `.ToUniversalTime()`, `Unspecified` trừ 7 giờ (giả định giờ VN UTC+7).
  3. Kiểm tra `start <= DateTime.UtcNow.AddMinutes(10)` $\to$ **`400 Bad Request`** (*phải sau hiện tại ít nhất 10 phút*).
  4. Kiểm tra `end <= start.AddMinutes(29)` $\to$ **`400 Bad Request`** (*tối thiểu 30 phút*).
  5. Kiểm tra trùng lịch trên cùng `MaHoSoGiaoVien` với các ca `TrangThai != DaHuy` (`x.ThoiGianBatDau < end && x.ThoiGianKetThuc > start`) $\to$ nếu trùng trả **`409 Conflict`**.
- **Event Backend (Happy Path):**
  - Tạo `LichRanhGiaoVien` (`TrangThai = Trong`, InMemory tự sinh `RowVersion` 8 byte, SQL Server tự tạo timestamp) $\to$ `SaveChangesAsync()` $\to$ Trả **`201 Created`** (`SlotDto`).

#### UC-4.4: Giáo viên chỉnh sửa khung giờ rảnh trống
- **Actor:** Giáo viên (`Authorize(Roles = "GiaoVien")`)
- **Backend API:** `PUT /api/tutoring/schedule/{id}` ([TutoringScheduleController.cs:L32-L37](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs#L32-L37))
- **Input:** `UpdateSlotRequest(MaMonHoc, ThoiGianBatDau, ThoiGianKetThuc, GiaTien, RowVersionBase64?)`
- **Tiền điều kiện & Ngoại lệ (`TutoringService.UpdateSlotAsync`, L276–L338):**
  1. Không tìm thấy slot $\to$ **`404 Not Found`**.
  2. `slot.MaHoSoGiaoVien != maHoSoGiaoVien` $\to$ **`403 Forbidden`**.
  3. `slot.TrangThai != TrangThaiLichRanh.Trong` (đã đặt / đang học / hoàn thành / hủy) $\to$ **`409 Conflict`**.
  4. `CanTeachAsync == false` $\to$ **`403 Forbidden`**.
  5. Kiểm tra `RowVersionBase64` (CHỈ khi client có gửi chuỗi khác rỗng):
     - Base64 sai định dạng $\to$ **`400 Bad Request`**.
     - Khác `slot.RowVersion` $\to$ **`409 Conflict`**.
     - Gán `OriginalValue` nếu Relational DB để EF kiểm tra khóa lạc quan lúc `UPDATE`.
  6. Kiểm tra `start > Now + 10m` và `end > start + 29m` $\to$ **`400 Bad Request`**.
  7. Kiểm tra overlap trừ chính nó (`x.MaLichRanh != maLichRanh && x.TrangThai != DaHuy`) $\to$ **`409 Conflict`**.
- **Event Backend:** Cập nhật `MaMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien` $\to$ `SaveChangesAsync()` (nếu đụng độ `DbUpdateConcurrencyException` $\to$ **`409 Conflict`**) $\to$ **`200 OK`**.

#### UC-4.5: Giáo viên xóa khung giờ rảnh chưa đặt
- **Actor:** Giáo viên (`Authorize(Roles = "GiaoVien")`)
- **Backend API:** `DELETE /api/tutoring/schedule/{id}` ([TutoringScheduleController.cs:L39-L44](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringScheduleController.cs#L39-L44))
- **Logic (`TutoringService.DeleteSlotAsync`, L340–L352):**
  - Không thấy $\to$ `404`; khác GV $\to$ `403`; `TrangThai != Trong || db.DatLichs.Any(d => d.MaLichRanh == id)` $\to$ `409 Conflict`.
  - `Remove(slot)` khỏi DB (xóa vật lý) $\to$ **`200 OK`**.

#### UC-4.6: Học sinh xem chi tiết xác nhận trước khi đặt lịch
- **Actor:** Học sinh (`Authorize(Roles = "HocSinh")`)
- **Backend API:** `GET /api/tutoring/bookings/slot/{slotId}` ([TutoringBookingsController.cs:L20-L25](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringBookingsController.cs#L20-L25))
- **Logic (`TutoringService.GetSlotForBookingAsync`, L354–L378):**
  - Kiểm tra slot tồn tại (`404`) và `TrangThai == Trong` (`409 Conflict`).
  - Nạp `ChinhSachHuy` đang hiệu lực mới nhất (nếu DB chưa có thì fallback mặc định 48h - 100%).
  - Trả **`200 OK`** (`BookingConfirmDto(Slot, Policy)`).

#### UC-4.7: Học sinh xác nhận đặt lịch 1-1 & Ký quỹ Escrow (`DatLich.xacNhan()`)
- **Actor:** Học sinh (`Authorize(Roles = "HocSinh")`)
- **Backend API:** `POST /api/tutoring/bookings` ([TutoringBookingsController.cs:L27-L32](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringBookingsController.cs#L27-L32))
- **Input:** `CreateBookingRequest(MaLichRanh, RowVersionBase64?)`
- **Tiền điều kiện & Ngoại lệ (`TutoringService.BookSlotAsync`, L380–L519):**
  1. Không thấy `HoSoHocSinh` $\to$ **`404`**.
  2. Không thấy `LichRanhGiaoVien` $\to$ **`404`**.
  3. `slot.TrangThai != Trong || db.DatLichs.Any(d => d.MaLichRanh == slot.MaLichRanh)` $\to$ **`409 Conflict`**.
  4. `slot.ThoiGianBatDau <= DateTime.UtcNow` $\to$ **`400 Bad Request`**.
  5. `!eligibilityService.CanTeachAsync(...)` $\to$ **`400 Bad Request`**.
  6. Nếu có `RowVersionBase64`: sai format (`400`), lệch version (`409`), set `OriginalValue`. *(Nếu null $\to$ bỏ qua check này, xem Lỗi #8)*.
- **Event Backend (Transaction SQL Server hoặc Manual Rollback trên InMemory):**
  1. Đổi `slot.TrangThai = TrangThaiLichRanh.DaDat` (lúc `SaveChangesAsync` sẽ check `RowVersion` trên SQL Server).
  2. Lấy `ChinhSachHuy` đang hiệu lực (`TrangThai == true` mới nhất).
  3. Thêm `DatLich` (`MaHoSoHocSinh`, `MaLichRanh`, `MaChinhSachHuy`, `GiaTien = slot.GiaTien`, `TrangThai = DaDat`) $\to$ `SaveChangesAsync()`.
  4. Gọi `IWalletService.TamGiuTienDatLichAsync(maHoSoHocSinh, datLich.MaDatLich, slot.GiaTien)`:
     - Dùng `SemaphoreSlim` theo `MaViTien`, chạy trong **cùng transaction** hiện có (`_db.Database.CurrentTransaction != null`).
     - Kiểm tra `soTien > 0`, chưa có `KhoanTamGiu` cho `MaDatLich`, `SoDuKhaDung >= soTien`.
     - Nếu lỗi (không đủ tiền...): **Rollback** transaction (hoặc InMemory xóa `DatLich`, trả `slot.TrangThai = Trong`) $\to$ **`400 Bad Request`**.
     - Nếu thành công: `ViTien.SoDuKhaDung -= soTien`, `ViTien.SoDuDongBang += soTien`, tạo `KhoanTamGiu` (`DaGiaiPhong = false`), ghi `GiaoDichVi` (`Loai = TamGiuDatLich`, `TrangThai = ThanhCong`).
  5. Sinh `MaPhong = $"DONET-{datLich.MaDatLich}-{6_CHAR_HEX}"` và tạo `PhienHoc1V1` (`TrangThai = ChuaDienRa`, `DaHoanThanhNghiemThu = false`) $\to$ `SaveChangesAsync()` lần 1 để lấy `MaPhienHoc` $\to$ cập nhật `LinkPhongHoc = $"/Classroom/Room/{session.MaPhienHoc}"` $\to$ `SaveChangesAsync()` lần 2 $\to$ `CommitAsync()`.
  6. Nếu `DbUpdateConcurrencyException` hoặc `DbUpdateException` (vi phạm Unique Index `MaLichRanh`) $\to$ Rollback và trả **`409 Conflict`**.
  7. Gửi `SafeNotifyAsync` tới **Học sinh** (xác nhận đặt lịch + tạm giữ tiền) và **Giáo viên** (có HS mới đặt lịch + mã phòng).
  8. Trả **`201 Created`** (`BookingDto`).

#### UC-4.8: Xem danh sách lịch đặt của tôi
- **Actor:** Học sinh / Giáo viên / Admin (`Authorize`)
- **Backend API:** `GET /api/tutoring/bookings/my` ([TutoringBookingsController.cs:L16-L18](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringBookingsController.cs#L16-L18))
- **Logic (`TutoringService.GetMyBookingsAsync`, L521–L541):**
  - Nếu `role == "HocSinh"`: lọc `x.HoSoHocSinh.MaNguoiDung == maNguoiDung`.
  - Nếu `role == "GiaoVien"`: lọc `x.LichRanhGiaoVien.HoSoGiaoVien.MaNguoiDung == maNguoiDung`.
  - **Lưu ý:** Nếu `role == "Admin"`, không có `else` $\to$ trả toàn bộ `DatLich` hệ thống. Sắp xếp `ThoiGianDat DESC`.

---

### 2.2. MODULE 6 (`M6`): PHÒNG HỌC TRỰC TUYẾN 1-1 & NGHIỆM THU BUỔI HỌC

#### UC-4.9: Xem danh sách phiên học 1-1 của tôi (không gồm lịch đã hủy)
- **Actor:** Học sinh / Giáo viên / Admin (`Authorize`)
- **Backend API:** `GET /api/tutoring/sessions/my` ([TutoringSessionsController.cs:L16-L18](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringSessionsController.cs#L16-L18))
- **Logic (`TutoringService.GetMySessionsAsync`, L543–L559):**
  - Lọc `p.DatLich != null && p.DatLich.TrangThai != TrangThaiDatLich.DaHuy`.
  - Lọc theo `role == HocSinh` hoặc `role == GiaoVien`; nếu `Admin` không lọc. Sắp xếp `ThoiGianBatDau DESC`.

#### UC-4.10: Xem thông tin một phiên học 1-1
- **Actor:** Học sinh của buổi / Giáo viên của buổi / Admin (`Authorize`)
- **Backend API:** `GET /api/tutoring/sessions/{id}` ([TutoringSessionsController.cs:L20-L25](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringSessionsController.cs#L20-L25))
- **Logic (`TutoringService.GetSessionByIdAsync`, L561–L581):**
  - Không thấy $\to$ `404`; `DatLich.TrangThai == DaHuy` $\to$ `400`; không phải HS/GV của phiên và không phải Admin $\to$ `403`. Trả `200 OK` (`SessionDto`).

#### UC-4.11: Vào phòng học 1-1 & Ghi nhận điểm danh
- **Actor:** Học sinh của buổi / Giáo viên của buổi / Admin (`Authorize`)
- **Backend API:** `POST /api/tutoring/sessions/{id}/join` ([TutoringSessionsController.cs:L27-L32](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringSessionsController.cs#L27-L32))
- **FE Trigger:** Được gọi tự động mỗi khi user mở `GET /Classroom/Room/{id}` ([ClassroomController.cs:L18](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Controllers/ClassroomController.cs#L18)).
- **Logic & Event Backend (`TutoringService.JoinSessionAsync`, L583–L619):**
  1. Không thấy $\to$ `404`; `DatLich.TrangThai == DaHuy` $\to$ `400`; không phải HS/GV/Admin $\to$ `403`.
  2. **Không kiểm tra thời gian (sớm/muộn)!** Bất kỳ lúc nào (dù trước giờ học nhiều ngày hay sau giờ học) gọi endpoint này đều thành công.
  3. Ghi nhận điểm danh lần đầu:
     - Nếu `isStudent && GioVaoHocSinh == null` $\to$ `GioVaoHocSinh = UtcNow`.
     - Nếu `isTeacher && GioVaoGiaoVien == null` $\to$ `GioVaoGiaoVien = UtcNow`.
     - `ThoiGianVaoThucTe ??= UtcNow`.
  4. Nếu `!session.DaHoanThanhNghiemThu`:
     - Đổi đồng bộ 3 bảng: `PhienHoc1V1.TrangThai = DangDienRa`, `DatLich.TrangThai = DangDienRa`, `LichRanhGiaoVien.TrangThai = DangHoc`.
  5. `SaveChangesAsync()` $\to$ **`200 OK`** (`SessionDto`).
  - *(Xem Lỗi #2 & #3 ở Phần 4 về việc đổi trạng thái sang `DangDienRa` quá sớm khi mở thử phòng trước giờ hoặc Admin vào xem).*

#### UC-4.12: Nghiệm thu hoàn thành buổi học & Quyết toán 80/20 (`quyetToan()`)
- **Actor:** Học sinh của buổi / Giáo viên của buổi / Admin / Background Worker (`Authorize`)
- **Backend API:** `POST /api/tutoring/sessions/{id}/complete` ([TutoringSessionsController.cs:L34-L39](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringSessionsController.cs#L34-L39))
- **FE Trigger:** `POST /Teacher/Classrooms/Complete` hoặc `POST /Classroom/Complete` (cả HS và GV đều có nút bấm trong `Room.cshtml`).
- **Tiền điều kiện & Ngoại lệ (`TutoringService.CompleteSessionAsync`, L621–L711):**
  1. Không thấy $\to$ `404`.
  2. Không phải GV/HS của buổi và `role != Admin` $\to$ `403`.
  3. `DatLich.TrangThai == DaHuy` $\to$ `400`.
  4. `YeuCauHuyBuoi != null && YeuCauHuyBuoi.TrangThai == ChoDuyet` $\to$ `409 Conflict` (*đang chờ Admin duyệt hủy*).
  5. `session.DaHoanThanhNghiemThu == true` $\to$ `409 Conflict` (*đã quyết toán trước đó*).
  6. Nếu `isTeacher && !isStudent && role != Admin` và `DateTime.UtcNow < slot.ThoiGianBatDau` $\to$ `400 Bad Request` (*chặn GV nghiệm thu trước giờ bắt đầu*). **Lưu ý: Không chặn Học sinh trước giờ bắt đầu, và không chặn GV nếu đã qua `ThoiGianBatDau` nhưng chưa tới `ThoiGianKetThuc` hoặc chưa điểm danh!** *(Xem Lỗi #1 Phần 4)*.
- **Event Backend (Trong Transaction):**
  1. Gọi **TRƯỚC** `IWalletService.QuyetToanBuoiHocAsync(session.MaDatLich)`:
     - Kiểm tra `KhoanTamGiu` tồn tại, `!DaGiaiPhong`, chưa có `PhanChiaDoanhThu`, `studentWallet.SoDuDongBang >= escrow.SoTien`.
     - Lấy `ChinhSachHoaHong` hiệu lực (mặc định `TiLeSanNhan = 0.20`).
     - Tính `tienSan = Round(SoTien * TiLeSanNhan)`, `tienGiaoVien = SoTien - tienSan`.
     - Giải phóng tạm giữ từ ví HS: `studentWallet.SoDuDongBang -= escrow.SoTien`, `escrow.DaGiaiPhong = true`.
     - Ghi bảng `PhanChiaDoanhThu`.
     - Ghi có ví GV: `teacherWallet.SoDuKhaDung += tienGiaoVien` + tạo `GiaoDichVi` (`QuyetToanDoanhThu`).
     - Nếu `walletService` Fail $\to$ Rollback & trả `400`.
  2. Đánh dấu `PhienHoc1V1`: `ThoiGianVaoThucTe ??= now`, `KetThucThucTe = now`, `DaHoanThanhNghiemThu = true`, `TrangThai = DaHoanThanh`, lưu `GhiChuBuoiHoc`.
  3. Đánh dấu `DatLich.TrangThai = HoanThanh` và `LichRanhGiaoVien.TrangThai = HoanThanh`.
  4. `SaveChangesAsync()` $\to$ `CommitAsync()`.
  5. Gửi thông báo cho HS (mời đánh giá) và GV (thông báo quyết toán thu nhập).
  6. Trả **`200 OK`** (`SessionDto`).

#### UC-4.13: Tiến trình nền Tự động nghiệm thu các buổi quá hạn +2 giờ
- **Actor:** Hệ thống (`SessionAutoCompletionService` — mỗi 15 phút)
- **Logic (`TutoringService.AutoCompleteOverdueSessionsAsync`, L713–L735):**
  1. `threshold = DateTime.UtcNow.AddHours(-2)`.
  2. Tìm tất cả `PhienHoc1V1` thỏa:
     - `!p.DaHoanThanhNghiemThu`
     - `DatLich.TrangThai` là `DaDat` hoặc `DangDienRa`
     - `YeuCauHuyBuoi == null || YeuCauHuyBuoi.TrangThai == TuChoi`
     - `LichRanhGiaoVien.ThoiGianKetThuc <= threshold`
  3. Lần lượt gọi `CompleteSessionAsync(0, Tv1Roles.Admin, sessionId, new CompleteSessionRequest("Tự động nghiệm thu sau 2 giờ kết thúc ca học."))`.
  - *(Xem Lỗi #2 Phần 4: Không kiểm tra giáo viên có vào lớp `GioVaoGiaoVien` hay không, nên GV bùng dạy vẫn tự động được chia tiền sau 2 tiếng!)*.

---

### 2.3. MODULE 7 (`M7`): CHÍNH SÁCH HỦY 48H, YÊU CẦU HỦY BUỔI & HOÀN TIỀN

#### UC-4.14: Xem chính sách hủy đang hiệu lực
- **Actor:** Công khai (`AllowAnonymous`)
- **Backend API:** `GET /api/tutoring/cancellations/policy` ([TutoringCancellationsController.cs:L16-L18](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringCancellationsController.cs#L16-L18))
- **Logic (`CancellationService.GetActivePolicyAsync`, L72–L83):** Lấy `ChinhSachHuy` có `TrangThai == true` với `HieuLucTu` mới nhất (fallback 48h / 1.0).

#### UC-4.15: Admin ban hành phiên bản Chính sách hủy mới
- **Actor:** Admin (`Authorize(Roles = "Admin")`)
- **Backend API:** `PUT /api/tutoring/cancellations/admin/policy` ([TutoringCancellationsController.cs:L38-L43](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringCancellationsController.cs#L38-L43))
- **Logic & Event Backend (`CancellationService.UpdatePolicyAsync`, L85–L112):**
  1. Kiểm tra `TenChinhSach.Trim().Length >= 3`, `SoGioTruocBuoiHoc` trong `[1..720]` (DTO), và `TiLeHoanTien` **chỉ được là `0.0` hoặc `1.0`** (vì `WalletService` không hỗ trợ hoàn 1 phần). Nếu không $\to$ `400 Bad Request`.
  2. Tắt `TrangThai = false` tất cả `ChinhSachHuy` cũ (không ảnh hưởng các `DatLich` cũ vốn đã chốt `MaChinhSachHuy`).
  3. Thêm `ChinhSachHuy` mới (`TrangThai = true`, `HieuLucTu = UtcNow`) $\to$ **`201 Created`**.

#### UC-4.16: Gửi yêu cầu hủy buổi học (`YeuCauHuyBuoi.guiYeuCau()` + `ChinhSachHuy.duDieuKienHoan()`)
- **Actor:** Học sinh / Giáo viên của buổi / Admin (`Authorize`)
- **Backend API:** `POST /api/tutoring/cancellations` ([TutoringCancellationsController.cs:L20-L25](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringCancellationsController.cs#L20-L25))
- **Input:** `CreateCancellationRequest(MaDatLich, LyDoHuy [5..500])`
- **Tiền điều kiện & Ngoại lệ (`CancellationService.RequestCancellationAsync`, L114–L218):**
  1. `LyDoHuy.Trim().Length < 5` $\to$ `400`.
  2. Không thấy `DatLich` $\to$ `404`.
  3. Không phải HS/GV của lịch và `role != Admin` $\to$ `403`.
  4. `booking.TrangThai` là `HoanThanh` hoặc `DaHuy` $\to$ `400`. *(Không chặn `DangDienRa`)*.
  5. `booking.YeuCauHuyBuoi != null` $\to$ **`409 Conflict`** (*mỗi `DatLich` chỉ có tối đa 1 `YeuCauHuyBuoi` do Unique Index `MaDatLich`*).
  6. `slotStart <= DateTime.UtcNow` $\to$ `400` (*buổi học đã đến giờ bắt đầu*).
  7. Xác định điều kiện hoàn:
     - Lấy `booking.ChinhSachHuy` (nếu null lấy policy đang active).
     - `bool dungHan = isTeacher || policy.DuDieuKienHoan(slotStart, now)` với `DuDieuKienHoan` kiểm tra `(slotStart - now).TotalHours >= policy.SoGioTruocBuoiHoc` (mặc định 48 giờ).
     - `tiLeHoan = isTeacher ? 1.0 : (dungHan ? policy.TiLeHoanTien : 0.0)`.
     - `refundAmount = Math.Round(booking.GiaTien * (decimal)tiLeHoan, 0, MidpointRounding.AwayFromZero)`.
- **Event Backend:**
  1. Tạo `YeuCauHuyBuoi` ở trạng thái **`ChoDuyet` (`DaDuyet = false`)** (Phương án A theo UML: luôn chờ Admin duyệt). **Không** đổi trạng thái `DatLich` hay `KhoanTamGiu` ngay lúc gửi!
  2. Gửi thông báo tới bên đối tác (nếu HS gửi thì báo GV, ngược lại báo HS) và gửi thông báo cho **tất cả các Admin**.
  3. Trả **`201 Created`** (`CancellationDto`).

#### UC-4.17: Admin xem danh sách yêu cầu hủy buổi
- **Actor:** Admin (`Authorize(Roles = "Admin")`)
- **Backend API:** `GET /api/tutoring/cancellations/admin?status=` ([TutoringCancellationsController.cs:L27-L29](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringCancellationsController.cs#L27-L29))
- **Logic (`CancellationService.GetAllCancellationsAsync`, L220–L238):** Lọc theo `TrangThaiYeuCauHuy` (`ChoDuyet`, `DaDuyet`, `TuChoi`) nếu có, trả danh sách kèm tên người hủy và trạng thái `HoanTien`.

#### UC-4.18: Admin duyệt hoặc từ chối yêu cầu hủy (`DatLich.huyLich()`, `HoanTien.hoanVeVi()`)
- **Actor:** Admin (`Authorize(Roles = "Admin")`)
- **Backend API:** `PUT /api/tutoring/cancellations/admin/{id}/review` ([TutoringCancellationsController.cs:L31-L36](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringCancellationsController.cs#L31-L36))
- **Input:** `ReviewCancellationRequest(Approve, GhiChu?)`
- **Tiền điều kiện (`CancellationService.ReviewCancellationAsync`, L240–L346):**
  1. Không thấy hoặc `DatLich == null` $\to$ `404`.
  2. `yc.TrangThai != TrangThaiYeuCauHuy.ChoDuyet` $\to$ `409 Conflict`.
  3. *(Thiếu check `booking.TrangThai == HoanThanh || DaHuy` và thiếu check `slotStart` tại thời điểm duyệt!)*.
- **Event Backend — Nhánh `Approve == true` (Trong Transaction):**
  - **Nếu `yc.SoTienDuocHoan > 0` (Hủy đúng hạn >= 48h hoặc GV hủy):**
    1. Gọi **TRƯỚC** `IWalletService.HoanTienHuyLichAsync(yc.MaYeuCauHuy, booking.MaDatLich, yc.SoTienDuocHoan)`:
       - Yêu cầu `SoTienDuocHoan == escrow.SoTien`, `studentWallet.SoDuDongBang >= escrow.SoTien`.
       - `escrow.DaGiaiPhong = true`, `studentWallet.SoDuDongBang -= escrow.SoTien`, `studentWallet.SoDuKhaDung += SoTienDuocHoan`.
       - Tạo `GiaoDichVi` (`HoanTienHuyLich`) và **`HoanTien`** (`MaYeuCauHuy`, `MaGiaoDichVi`, `SoTienHoan`, `TrangThai = true`).
  - **Nếu `yc.SoTienDuocHoan == 0` (Hủy muộn < 48h hoàn 0đ):**
    1. Gọi **TRƯỚC** `IWalletService.QuyetToanBuoiHocAsync(booking.MaDatLich)`:
       - Giải phóng `KhoanTamGiu` của HS, tạo `PhanChiaDoanhThu` (80% GV / 20% sàn), cộng tiền ngay vào ví GV + ghi `GiaoDichVi` (`QuyetToanDoanhThu`). **Không** tạo bản ghi `HoanTien`.
  - Nếu xử lý ví lỗi $\to$ Rollback, trả `400`.
  - Đổi trạng thái các bảng:
    - `YeuCauHuyBuoi.TrangThai = DaDuyet`, `DaDuyet = true`, `NguoiDuyet = adminUserId`.
    - `DatLich.TrangThai = DaHuy`, `NguoiHuy = yc.MaNguoiDungHuy`.
    - `LichRanhGiaoVien.TrangThai = DaHuy` *(theo Phương án A chuẩn UML Unique Index `MaLichRanh`)*.
    - `PhienHoc1V1.TrangThai = VangMat`.
  - `SaveChangesAsync()` $\to$ `CommitAsync()` $\to$ Thông báo HS & GV $\to$ `200 OK`.
- **Event Backend — Nhánh `Approve == false` (Từ chối):**
  - `YeuCauHuyBuoi.TrangThai = TuChoi`, `DaDuyet = false`, `NguoiDuyet = adminUserId` (các bảng `DatLich`, `LichRanhGiaoVien`, `PhienHoc1V1`, `KhoanTamGiu` giữ nguyên trạng thái trước đó).
  - Thông báo cho người gửi yêu cầu hủy $\to$ `200 OK`.

---

### 2.4. MODULE 8 (`M8`): ĐÁNH GIÁ CHẤT LƯỢNG BUỔI HỌC (1–5 SAO)

#### UC-4.19: Học sinh gửi đánh giá buổi học 1-1
- **Actor:** Học sinh (`Authorize(Roles = "HocSinh")`)
- **Backend API:** `POST /api/tutoring/reviews` ([TutoringReviewsController.cs:L13-L18](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringReviewsController.cs#L13-L18))
- **Input:** `CreateReviewRequest(MaDatLich, SoSao [1..5], BinhLuan?)`
- **Tiền điều kiện (`TutoringService.CreateReviewAsync`, L737–L792):**
  1. Không thấy `DatLich` $\to$ `404`.
  2. `booking.MaHoSoHocSinh != maHoSoHocSinh` $\to$ `403`.
  3. `booking.TrangThai != TrangThaiDatLich.HoanThanh` $\to$ `400`.
  4. `booking.DanhGia != null` $\to$ **`409 Conflict`** (Unique Index `MaDatLich` trên `DanhGia`).
- **Event Backend:**
  1. Tạo `DanhGia` $\to$ `SaveChangesAsync()` (lần 1).
  2. Tính lại `AverageAsync` toàn bộ `DanhGia` của giáo viên đó $\to$ cập nhật `HoSoGiaoVien.DanhGiaTB = Math.Round(avg, 2)` $\to$ `SaveChangesAsync()` (lần 2). *(Lưu ý: 2 `SaveChangesAsync` tách rời và `HoSoGiaoVien` có `RowVersion`, xem Lỗi #11 Phần 4)*.
  3. Thông báo cho Giáo viên (`SafeNotifyAsync`) $\to$ **`201 Created`**.

#### UC-4.20: Xem danh sách đánh giá của một giáo viên
- **Actor:** Công khai (`AllowAnonymous`)
- **Backend API:** `GET /api/tutoring/reviews/teacher/{teacherId}` ([TutoringReviewsController.cs:L20-L22](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/TutoringReviewsController.cs#L20-L22))
- **Logic:** Truy vấn `DanhGia` thuộc `MaHoSoGiaoVien`, sắp xếp `NgayDanhGia DESC`, trả `List<ReviewDto>`. *(Hiện chưa có màn hình FE gọi trực tiếp endpoint này riêng, mà xem `DanhGiaTB` & `TongDanhGia` qua `/api/tutoring/tutors`)*.

---

### 2.5. MODULE 16 (`M16`): DIỄN ĐÀN CỘNG ĐỒNG, BÌNH LUẬN, VOTE & KIỂM DUYỆT VI PHẠM

#### UC-4.21: Xem danh sách bài viết cộng đồng (Tìm kiếm, Sắp xếp, Phân trang)
- **Actor:** Công khai (`AllowAnonymous`, đọc `donet:user` nếu đã đăng nhập để tính `UserVote` và `LaCuaToi`)
- **Backend API:** `GET /api/community/posts?search=&sort=newest&page=1&pageSize=10` ([CommunityController.cs:L19-L26](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L19-L26))
- **Logic (`CommunityService.GetPostsAsync`, L37–L87):**
  - Chỉ lấy `!b.DaXoaAn && b.TrangThai`.
  - Lọc từ khóa `TieuDe.Contains(kw) || NoiDung.Contains(kw)`.
  - Sắp xếp: `"votes"` $\to$ `b.DiemVote DESC`; `"views"` $\to$ `b.LuotXem DESC`; mặc định $\to$ `b.NgayDang DESC`.
  - Trả về `PagedResult<PostListItemDto>` (`pageSize` clamp `[1..50]`, `SoBinhLuan = b.BinhLuans.Count(c => !c.DaXoaAn)`, `DiemVote = p.Votes.Sum(v => v.DiemVote)`).

#### UC-4.22: Xem chi tiết bài đăng & danh sách bình luận
- **Actor:** Công khai (`AllowAnonymous`)
- **Backend API:** `GET /api/community/posts/{id}` ([CommunityController.cs:L28-L33](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L28-L33))
- **Logic & Event (`CommunityService.GetPostDetailAsync`, L89–L139):**
  - Không thấy hoặc `DaXoaAn || !TrangThai` $\to$ `404`.
  - **Side-effect:** Tự động cộng `post.LuotXem += 1` và `SaveChangesAsync()` mỗi lần gọi `GET` (không phân biệt F5 hay chính tác giả).
  - Trả danh sách bình luận `!c.DaXoaAn` sắp xếp theo `NgayBinhLuan ASC`.

#### UC-4.23: Đăng bài viết mới
- **Actor:** Mọi tài khoản đã đăng nhập (`Authorize`)
- **Backend API:** `POST /api/community/posts` ([CommunityController.cs:L35-L40](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L35-L40))
- **Logic (`CommunityService.CreatePostAsync`, L141–L179):**
  - Trim & kiểm tra `TieuDe >= 5` ký tự (`<= 250`), `NoiDung >= 10` ký tự (`<= 5000`) $\to$ `400`.
  - Kiểm tra `NguoiDung` tồn tại (`404`).
  - Tạo `BaiDang` (`LuotXem = 0`, `DiemVote = 0`, `DaXoaAn = false`, `TrangThai = true`) $\to$ **`201 Created`**.

#### UC-4.24: Sửa bài viết
- **Actor:** Tác giả bài viết hoặc Admin (`Authorize`)
- **Backend API:** `PUT /api/community/posts/{id}` ([CommunityController.cs:L42-L47](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L42-L47))
- **Logic (`CommunityService.UpdatePostAsync`, L181–L201):**
  - Validate độ dài (`400`), tìm bài `!DaXoaAn` (`404`), kiểm tra `post.MaNguoiDung == maNguoiDung || isAdmin` (`403`).
  - Cập nhật `TieuDe`, `NoiDung` $\to$ trả chi tiết không tăng `LuotXem` (`200 OK`).

#### UC-4.25: Xóa ẩn mềm bài viết (`DaXoaAn = true`)
- **Actor:** Tác giả hoặc Admin (`Authorize`)
- **Backend API:** `DELETE /api/community/posts/{id}` ([CommunityController.cs:L49-L54](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L49-L54))
- **Logic (`CommunityService.SoftDeletePostAsync`, L203–L215):**
  - Tìm `!DaXoaAn` (`404`), check tác giả hoặc `isAdmin` (`403`).
  - Set `post.DaXoaAn = true; post.TrangThai = false;` $\to$ **`200 OK`**.

#### UC-4.26: Bình luận bài viết & Xóa ẩn bình luận
- **Actor:** Đã đăng nhập (`Authorize`); Xóa bình luận: Tác giả bình luận hoặc Admin
- **Backend API:**
  - `POST /api/community/posts/{id}/comments` ([CommunityController.cs:L56-L61](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L56-L61))
  - `DELETE /api/community/comments/{id}` ([L63-L68](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L63-L68))
- **Logic & Event (`AddCommentAsync` L217–L253, `SoftDeleteCommentAsync` L255–L266):**
  - `AddCommentAsync`: Validate `NoiDung.Trim().Length >= 2`, kiểm tra bài đăng tồn tại và `!DaXoaAn && TrangThai` (`404`), thêm `BinhLuan`. Nếu người bình luận khác tác giả bài đăng $\to$ gửi `SafeNotifyAsync` tới tác giả bài đăng $\to$ `201 Created`.
  - `SoftDeleteCommentAsync`: Tìm `!DaXoaAn` (`404`), check chủ bình luận hoặc `isAdmin` (`403`), set `DaXoaAn = true` $\to$ `200 OK`.

#### UC-4.27: Bình chọn Vote (+1 / -1, mỗi người 1 phiếu)
- **Actor:** Đã đăng nhập (`Authorize`)
- **Backend API:** `POST /api/community/posts/{id}/vote` ([CommunityController.cs:L70-L75](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L70-L75))
- **Logic & Event (`CommunityService.ToggleVoteAsync`, L268–L304):**
  1. Chỉ nhận `DiemVote == 1` hoặc `-1` (`400`), bài đăng còn hiển thị (`404`).
  2. Tìm khóa kép `Votes.FindAsync([maBaiDang, maNguoiDung])`:
     - Chưa vote $\to$ thêm `Vote(DiemVote)`.
     - Bấm lại đúng giá trị cũ $\to$ **xóa `Vote`** (toggle về `0`).
     - Bấm chiều ngược lại $\to$ cập nhật `existing.DiemVote = DiemVote`.
  3. `SaveChangesAsync()` lần 1 $\to$ `post.DiemVote = SumAsync(...)` $\to$ `SaveChangesAsync()` lần 2 $\to$ **`200 OK`** (`VoteResultDto`).

#### UC-4.28: Gửi báo cáo vi phạm (`BaiDang`, `BinhLuan`, `NguoiDung`)
- **Actor:** Đã đăng nhập (`Authorize`)
- **Backend API:** `POST /api/community/reports` ([CommunityController.cs:L77-L82](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/CommunityController.cs#L77-L82))
- **Logic (`CommunityService.CreateReportAsync`, L306–L366):**
  1. `LoaiDoiTuong` chỉ nhận `"BaiDang"`, `"BinhLuan"`, `"NguoiDung"` (`400`); `LyDo.Trim().Length >= 5` (`400`).
  2. Chặn trùng khi cùng user đang có báo cáo `ChoXuLy` cho cùng `(LoaiDoiTuong, MaDoiTuong)` (`409 Conflict`).
  3. Kiểm tra đối tượng tồn tại trong bảng tương ứng (`404`) *(không lọc `!DaXoaAn`, không chặn tự báo cáo chính mình)*.
  4. Tạo `BaoCaoViPham` (`TrangThai = ChoXuLy`, `DaXuLy = false`) $\to$ **`201 Created`**.

#### UC-4.29: Admin xem danh sách & xử lý báo cáo vi phạm
- **Actor:** Admin (`Authorize(Roles = "Admin")`)
- **Backend API:**
  - `GET /api/moderation/reports?status=` ([ModerationController.cs:L13-L15](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/ModerationController.cs#L13-L15))
  - `PUT /api/moderation/reports/{id}/resolve` ([ModerationController.cs:L17-L22](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/Tv4/ModerationController.cs#L17-L22))
- **Logic & Event (`ResolveReportAsync`, L413–L485):**
  1. Tìm báo cáo (`404`), kiểm tra `TrangThai == ChoXuLy` (`409`).
  2. Nếu `LoaiDoiTuong == "BaiDang"`: lấy bài viết; nếu `HideContent == true` set `DaXoaAn = true; TrangThai = false`.
  3. Nếu `LoaiDoiTuong == "BinhLuan"`: lấy bình luận; nếu `HideContent == true` set `DaXoaAn = true`.
  4. **Nếu `LoaiDoiTuong == "NguoiDung"`: KHÔNG có code xử lý gì cả!** *(Xem Lỗi #12 Phần 4)*.
  5. Cập nhật `TrangThai = HideContent ? DaXuLy : TuChoi`, `DaXuLy = true`, `AdminXuLy = adminUserId`, `GhiChuXuLy`.
  6. Gửi thông báo cho tác giả (nếu `HideContent && targetAuthorId > 0`) và cho người gửi báo cáo $\to$ **`200 OK`**.

---

## PHẦN 3. MA TRẬN CHUYỂN TRẠNG THÁI & DÒNG TIỀN ESCROW

### 3.1. Vòng đời các trạng thái liên kết (`LichRanhGiaoVien` $\leftrightarrow$ `DatLich` $\leftrightarrow$ `PhienHoc1V1` $\leftrightarrow$ `YeuCauHuyBuoi`)

| Sự kiện | `LichRanhGiaoVien.TrangThai` | `DatLich.TrangThai` | `PhienHoc1V1.TrangThai` | `KhoanTamGiu` / Ví tiền |
|---|---|---|---|---|
| 1. GV mở ca rảnh (`CreateSlot`) | `Trong` | *(chưa có)* | *(chưa có)* | — |
| 2. HS đặt lịch (`BookSlot`) | `Trong` $\to$ `DaDat` | Tạo mới: `DaDat` | Tạo mới: `ChuaDienRa` | HS: `KhaDung - P`, `DongBang + P`; tạo `KhoanTamGiu(DaGiaiPhong=false)` |
| 3. HS/GV/Admin mở phòng (`JoinSession`) | `DaDat` $\to$ `DangHoc` | `DaDat` $\to$ `DangDienRa` | `ChuaDienRa` $\to$ `DangDienRa` | Giữ nguyên tạm giữ |
| 4. Nghiệm thu (`CompleteSession`) hoặc Worker +2h | `DaDat`/`DangHoc` $\to$ `HoanThanh` | `DaDat`/`DangDienRa` $\to$ `HoanThanh` | `ChuaDienRa`/`DangDienRa` $\to$ `DaHoanThanh` (`NghiemThu=true`) | `DaGiaiPhong=true`, HS `DongBang - P`; tạo `PhanChiaDoanhThu` (GV +80% P, Sàn 20% P) |
| 5. Gửi yêu cầu hủy (`RequestCancellation`) | *(không đổi)* | *(không đổi)* | *(không đổi)* | *(không đổi)*; tạo `YeuCauHuyBuoi(ChoDuyet)` |
| 6. Admin duyệt hủy **Đúng hạn >=48h / GV hủy** | $\to$ `DaHuy` | $\to$ `DaHuy` (`NguoiHuy`) | $\to$ `VangMat` | `DaGiaiPhong=true`, HS `DongBang - P`, `KhaDung + P`; tạo `HoanTien` + `GiaoDichVi` |
| 7. Admin duyệt hủy **Quá hạn <48h (0đ)** | $\to$ `DaHuy` | $\to$ `DaHuy` (`NguoiHuy`) | $\to$ `VangMat` | `DaGiaiPhong=true`, HS `DongBang - P`; gọi `QuyetToanBuoiHoc` (GV +80% P, Sàn 20% P), **không** tạo `HoanTien` |
| 8. Admin từ chối hủy (`Approve=false`) | *(giữ nguyên)* | *(giữ nguyên)* | *(giữ nguyên)* | *(giữ nguyên)*; `YeuCauHuyBuoi` = `TuChoi` |

---

## PHẦN 4. DANH SÁCH LỖI LUỒNG & LOGIC NGHIỆP VỤ ĐÃ PHÁT HIỆN (TV4 — `ffabca0`)

Dưới đây là toàn bộ các lỗi/lỗ hổng thực tế đọc trực tiếp từ code hiện hành, xếp từ **Nghiêm trọng (Critical/High)** đến **Trung bình/Nhẹ (Medium/Low)**:

### 🔴 NHÓM NGHIÊM TRỌNG (Lệch luồng tiền, nghiệm thu sớm, bùng dạy vẫn nhận tiền)

1. **[CRITICAL] Học sinh có thể tự nghiệm thu TRƯỚC GIỜ HỌC, còn Giáo viên có thể nghiệm thu 1 phía NGAY PHÚT ĐẦU BUỔI HỌC mà chưa dạy**
   - **Vị trí:** [TutoringService.cs:L647-L652](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L647-L652) và [Classroom/Room.cshtml:L135-L145](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Views/Classroom/Room.cshtml#L135-L145).
   - **Chi tiết lỗi:**
     - Điều kiện chặn ở `CompleteSessionAsync` chỉ áp dụng khi `isTeacher && !isStudent && role != Admin && UtcNow < ThoiGianBatDau`.
     - **Trường hợp 1 (Học sinh):** HS vừa đặt lịch cho tuần sau, bấm `Vào phòng học` $\to$ bấm ngay `"Hoàn thành & Nghiệm thu"` $\to$ hệ thống **cho phép quyết toán 80/20 ngay lập tức** dù buổi học chưa từng diễn ra (chưa đến ngày học, không có ai điểm danh). Sau khi bấm xong, HS cũng mất luôn quyền hủy lịch 48h vì `DatLich.TrangThai` đã thành `HoanThanh`.
     - **Trường hợp 2 (Giáo viên):** Ngay tại thời điểm `UtcNow == ThoiGianBatDau` (chưa hết giờ học `ThoiGianKetThuc`, thậm chí HS chưa vào phòng `GioVaoHocSinh == null` và chính GV cũng chưa vào phòng `GioVaoGiaoVien == null`), GV gọi `Complete` từ trang `/Teacher/Classrooms` vẫn **chiếm 80% học phí thành công**, khóa phòng trước khi học sinh kịp học!
   - **Hướng chuẩn:**
     - Học sinh: chỉ cho nghiệm thu xác nhận sau `ThoiGianBatDau` (hoặc sau khi buổi học bắt đầu/GV đã vào lớp);
     - Giáo viên: **không** được tự nghiệm thu đơn phương trước `ThoiGianKetThuc` (hoặc bắt buộc cả 2 đã điểm danh / qua `ThoiGianKetThuc` mới được bấm hoặc chờ HS xác nhận / tự động nghiệm thu +2h).

2. **[CRITICAL] `AutoCompleteOverdueSessionsAsync` (Worker 15 phút) tự động TRẢ 80% TIỀN CHO GIÁO VIÊN KỂ CẢ KHI GIÁO VIÊN BÙNG DẠY (`GioVaoGiaoVien == null`)**
   - **Vị trí:** [TutoringService.cs:L713-L735](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L713-L735) và [SessionAutoCompletionService.cs:L8-L40](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/BackgroundJobs/SessionAutoCompletionService.cs#L8-L40).
   - **Chi tiết lỗi:** Worker quét mọi phiên có `ThoiGianKetThuc <= UtcNow.AddHours(-2)` và `!DaHoanThanhNghiemThu` (trừ khi có yêu cầu hủy `ChoDuyet` hoặc đã `DaHuy`), mà **không kiểm tra** `GioVaoGiaoVien.HasValue`! Nếu GV bỏ tiết không vào dạy (chỉ có HS vào chờ hoặc cả hai không vào), sau 2 tiếng kết thúc ca học, hệ thống tự động gọi `CompleteSessionAsync(0, Admin, ...)` $\to$ **giải phóng 80% tiền học sinh trả cho giáo viên bùng dạy**, đồng thời còn **mở luôn quyền cho HS đánh giá** và tính làm 1 buổi dạy thành công! Giá trị enum `TrangThaiPhienHoc.VangMat` thực tế chưa bao giờ được dùng cho việc GV/HS vắng mặt.
   - **Hướng chuẩn:** Chỉ tự động nghiệm thu & quyết toán nếu GV đã có mặt (`GioVaoGiaoVien != null`), hoặc nếu `GioVaoGiaoVien == null` (GV vắng mặt hoàn toàn) thì chuyển sang `TrangThaiPhienHoc.VangMat` + tự động hoàn 100% tiền về ví HS (hoặc tạo cảnh báo chờ Admin xử lý hoàn tiền).

3. **[HIGH] Mở phòng học sớm (hoặc Admin mở xem phòng) lập tức biến trạng thái thành `DangDienRa` / `DangHoc`**
   - **Vị trí:** [TutoringService.cs:L583-L619](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L583-L619) và [ClassroomController.cs:L18-L25](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Controllers/ClassroomController.cs#L18-L25).
   - **Chi tiết lỗi:**
     - Trên UI `Tutors/Index.cshtml:L215, L224` và `Teacher/Classrooms/Index.cshtml:L70`, nút `Vào phòng học` luôn hiện ngay sau khi đặt lịch (dù còn 3–5 ngày nữa mới học). Khi user bấm thử vào xem giao diện Jitsi, `ClassroomController.Room` lập tức gọi `POST /api/tutoring/sessions/{id}/join`.
     - `JoinSessionAsync` không check cửa sổ thời gian (ví dụ chỉ mở check-in trước 15 phút) nên **đổi luôn `DatLich`, `PhienHoc1V1`, `LichRanhGiaoVien` sang `DangDienRa` / `DangHoc`**, và ghi `GioVaoHocSinh`/`GioVaoGiaoVien` sai thời điểm thực tế (cách ngày học thật vài ngày!).
     - Nghiêm trọng hơn: Sau khi `DatLich.TrangThai` bị đổi thành `DangDienRa`, trên UI Học sinh (`Tutors/Index.cshtml:L227`) điều kiện hiển thị nút `"Yêu cầu hủy"` là `(b.TrangThai == "DaDat" || b.TrangThai == "ChoXacNhan")` $\to$ **nút Yêu cầu hủy trên UI biến mất hoàn toàn** dù còn hơn 48 giờ mới tới giờ học!
     - Tương tự, nếu `Admin` mở `/Classroom/Room/{id}` để kiểm tra thì `JoinSessionAsync` cũng ghi `ThoiGianVaoThucTe = now` và đổi trạng thái phòng thành `DangDienRa`!
   - **Hướng chuẩn:** Chỉ cho phép `join` / đổi sang `DangDienRa` trong cửa sổ thời gian hợp lệ (ví dụ từ `ThoiGianBatDau - 15 phút` đến `ThoiGianKetThuc + 30 phút`), không đổi trạng thái khi `Admin` chỉ xem phòng (`GET`), và giữ nút hủy hiển thị đúng theo logic thời gian.

---

### 🟠 NHÓM CAO (Lỗ hổng quy trình Hủy 48h, Giao diện thiếu nút, Tự đặt trùng lịch & Quyền Cộng đồng)

4. **[HIGH] Giáo viên hoàn toàn KHÔNG CÓ NÚT HỦY BUỔI DẠY trên giao diện Web (FE bị thiếu dù Controller có action)**
   - **Vị trí:** [Teacher/Controllers/ClassroomsController.cs:L37-L43](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Areas/Teacher/Controllers/ClassroomsController.cs#L37-L43) có sẵn `[HttpPost] RequestCancel(int maDatLich, string lyDoHuy)`, nhưng [Teacher/Views/Classrooms/Index.cshtml](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Areas/Teacher/Views/Classrooms/Index.cshtml) và [Teacher/Views/Schedule/Index.cshtml](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Areas/Teacher/Views/Schedule/Index.cshtml) **không có bất kỳ nút hay modal nào** để Giáo viên gửi yêu cầu hủy ca đã đặt.

5. **[HIGH] Lỗ hổng `YeuCauHuyBuoi` Unique Index + thiếu kiểm tra trạng thái khi Admin duyệt hủy**
   - **Vị trí:** [Tv4TutoringCommunityConfiguration.cs:L74](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Configurations/Tv4TutoringCommunityConfiguration.cs#L74), [CancellationService.cs:L139](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/CancellationService.cs#L139) & [L240-L305](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/CancellationService.cs#L240-L305).
   - **Chi tiết 3 lỗ hổng dây chuyền:**
     1. **Chặn hủy 2 chiều khi có yêu cầu bị `TuChoi`:** Vì `YeuCauHuyBuoi.MaDatLich` là Unique Index (`1-1` với `DatLich`), nếu Học sinh từng gửi hủy và bị Admin **Từ chối (`TuChoi`)**, sau đó **Giáo viên bận không dạy được muốn hủy hoàn 100% cho HS**, hàm `RequestCancellationAsync` chặn ở L139 (`if (booking.YeuCauHuyBuoi != null)`) $\to$ cả GV lẫn HS đều bị khóa cứng, không thể tạo yêu cầu hủy nào nữa!
     2. **`ReviewCancellationAsync` không kiểm tra lại `booking.TrangThai` và thời gian khi Admin bấm Duyệt:** Nếu trong lúc yêu cầu hủy đang `ChoDuyet` hoặc vì lý do nào đó buổi học đã `HoanThanh` / `DaHuy`, hoặc buổi học thực tế đã qua giờ diễn ra, `ReviewCancellationAsync` không kiểm tra lại `booking.TrangThai` (`DaDat`/`DangDienRa`) trước khi duyệt/hoàn tiền.
     3. **Admin tự gửi hủy thay HS bị tính như HS hủy muộn:** Tại L153 `bool dungHan = isTeacher || policy.DuDieuKienHoan(slotStart, now);` — nếu `Admin` gửi `RequestCancellationAsync` (cho phép tại L133) ở mốc `< 48h`, `isTeacher` là `false` nên HS mất trắng 100% tiền dù Admin là người hủy!

6. **[HIGH] Lỗi dòng tiền & dữ liệu bảng `HoanTien` khi Hủy sát giờ `< 48h` (hoàn 0đ)**
   - **Vị trí:** [CancellationService.cs:L270-L280](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/CancellationService.cs#L270-L280) và [WalletService.cs:L364-L403](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/WalletService.cs#L364-L403).
   - **Chi tiết:**
     - Khi hủy `< 48h`, Admin bấm duyệt sẽ kích hoạt **ngay lập tức** `QuyetToanBuoiHocAsync` (chuyển 80% tiền cho GV dù chưa tới ngày dạy, còn Sàn thu 20%). Theo UML/kế hoạch, không tạo bản ghi `HoanTien` (0đ), nên `CancellationDto.DaHoanTien = false` mãi mãi ngay cả sau khi yêu cầu hủy đã `DaDuyet`.
     - Đồng thời, `WalletService.HoanTienHuyLichAsync` (L364) ép `soTienHoan == escrow.SoTien` nên mọi tỉ lệ hoàn một phần (vd `0.5` = hoàn 50%) đều thất bại ở `WalletService`. Và trên FE (`tv4-tutoring.js:L39`), thông báo JS vẫn hard-code `"hoàn 100%"` ngay cả khi Admin đã đổi `TiLeHoanTien = 0` trong `ChinhSachHuy`!

7. **[HIGH] Học sinh có thể đặt NHIỀU CA TRÙNG GIỜ NHAU hoặc TỰ ĐẶT LỊCH CỦA CHÍNH MÌNH**
   - **Vị trí:** [TutoringService.cs:L380-L443](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L380-L443) (`BookSlotAsync`).
   - **Chi tiết:**
     - Hệ thống kiểm tra trùng giờ cho Giáo viên khi mở ca (`CreateSlotAsync`), nhưng **hoàn toàn không kiểm tra trùng giờ cho Học sinh khi đặt lịch**! Một học sinh có thể đặt cùng lúc 2–3 gia sư vào cùng khung giờ 19:00–20:30 cùng 1 ngày.
     - Không kiểm tra `student.MaNguoiDung == slot.HoSoGiaoVien.MaNguoiDung` để ngăn tài khoản đa vai trò tự đặt lịch của chính mình (tự học tự trả tiền/cày đánh giá).

8. **[HIGH] Báo cáo vi phạm loại `"NguoiDung"` hoàn toàn VÔ TÁC DỤNG khi Admin xử lý**
   - **Vị trí:** [CommunityService.cs:L380-L399](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/CommunityService.cs#L380-L399) và [L427-L465](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/CommunityService.cs#L427-L465).
   - **Chi tiết:**
     - `CreateReportAsync` nhận 3 loại đối tượng: `"BaiDang"`, `"BinhLuan"`, `"NguoiDung"`.
     - Nhưng ở `GetReportsForAdminAsync`: thiếu truy vấn tên `NguoiDung`, nên Admin chỉ thấy `"Đối tượng #ID"`.
     - Nghiêm trọng hơn ở `ResolveReportAsync`: chỉ xử lý `if (LoaiDoiTuong == "BaiDang")` và `else if (LoaiDoiTuong == "BinhLuan")`. **Hoàn toàn bỏ trống nhánh `"NguoiDung"`!** Khi Admin bấm "Ẩn nội dung / Xử lý vi phạm" (`HideContent = true`) cho báo cáo người dùng, không có tài khoản nào bị khóa/cảnh cáo, không có bài viết nào bị ẩn, thậm chí không gửi thông báo cho người bị báo cáo (`targetAuthorId == null`) — chỉ đổi trạng thái báo cáo thành `DaXuLy` cho có!

---

### 🟡 NHÓM TRUNG BÌNH / NHẸ (Concurrency, Filter, Rating, Moderation & Đồng bộ FE-BE)

9. **[MEDIUM] `RowVersionBase64` có thể bị bỏ qua nếu client truyền `null` / rỗng**
   - **Vị trí:** [TutoringService.cs:L293-L304](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L293-L304) (`UpdateSlotAsync`) và [L405-L416](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L405-L416) (`BookSlotAsync`).
   - **Chi tiết:** Do bọc trong `if (!string.IsNullOrWhiteSpace(request.RowVersionBase64))`, nếu client gọi API trực tiếp không gửi `RowVersionBase64`, hệ thống bỏ qua kiểm tra đồng thời. Nếu GV vừa đổi giá tăng gấp đôi đúng tích tắc HS bấm đặt (trên payload không có `RowVersionBase64`), HS vẫn bị trừ tiền theo giá mới của GV.

10. **[MEDIUM] Khi Admin thu hồi quyền dạy / khóa tài khoản GV, các lịch rảnh `Trong` & lịch đã đặt `DaDat` sắp tới không được xử lý**
    - **Vị trí:** [AdminIdentityController.cs:L43-L110](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Controllers/AdminIdentityController.cs#L43-L110).
    - **Chi tiết:** Khi Admin khóa tài khoản GV hoặc thu hồi hồ sơ/môn dạy (`TrangThaiDuyet = TuChoi`), các `LichRanhGiaoVien` chưa diễn ra đã `DaDat` vẫn nằm lơ lửng (`DaDat`), không thông báo cho HS đã đặt lịch để hủy/hoàn tiền 100%, và các ca `Trong` vẫn tồn tại trong DB (dù bị ẩn khỏi `GetApprovedTutorsAsync`).

11. **[MEDIUM] Lỗi logic lọc `maxPrice` + `maMonHoc` trong `GetApprovedTutorsAsync` & Tải dư dữ liệu về RAM**
    - **Vị trí:** [TutoringService.cs:L115-L182](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L115-L182).
    - **Chi tiết:**
      - Ở L181: `!approvedSubjects.Any(m => m.GiaTienMoiGio <= maxPrice.Value)` không lọc theo `maMonHoc`. Nếu user lọc `maMonHoc = Toán` và `maxPrice = 200k`, GV dạy Toán `300k` nhưng dạy thêm Lý `150k` (không có slot trống) vẫn xuất hiện trong kết quả lọc!
      - Toàn bộ `HoSoGiaoVien` + toàn bộ `LichRanhGiaoVien` mọi thời điểm được load vào RAM trước khi lọc `Trong && ThoiGianBatDau > now`.

12. **[MEDIUM] Cập nhật `HoSoGiaoVien.DanhGiaTB` trong `CreateReviewAsync` chưa có transaction & dễ đụng độ `RowVersion`**
    - **Vị trí:** [TutoringService.cs:L762-L775](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L762-L775).
    - **Chi tiết:** Lưu `DanhGia` xong (`SaveChangesAsync` lần 1) mới tính `AverageAsync` và cập nhật `HoSoGiaoVien.DanhGiaTB` (`SaveChangesAsync` lần 2). Vì `HoSoGiaoVien` có `[Timestamp] RowVersion`, nếu 2 học sinh cùng lúc đánh giá 2 buổi khác nhau của cùng 1 giáo viên, request thứ hai sẽ bị `DbUpdateConcurrencyException` (500) dù bản ghi `DanhGia` đã lưu thành công trước đó! Ngoài ra `HoSoGiaoVien.DanhGiaTB` mặc định khởi tạo `5.0` ngay cả khi `TongDanhGia == 0`.

13. **[MEDIUM] Lỗi Cộng đồng: Tự báo cáo chính mình, spam báo cáo đã bị từ chối, Vote mất đồng bộ `DiemVote` khi chạy song song, và Admin thiếu nút Sửa/Xóa trực tiếp trên UI**
    - **Vị trí:** [CommunityService.cs:L268-L355](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/CommunityService.cs#L268-L355) & [Student/Views/Community/Details.cshtml:L45-L108](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Web/Areas/Student/Views/Community/Details.cshtml#L45-L108).
    - **Chi tiết:**
      - **Race condition khi Vote (`ToggleVoteAsync`, L298-L301):** Lưu bảng `Vote` (`SaveChangesAsync` 1), rồi đếm `SumAsync` gán vào `BaiDang.DiemVote` (`SaveChangesAsync` 2) không có lock/atomic SQL `UPDATE`. Hai request vote đồng thời trên cùng 1 bài có thể ghi đè `BaiDang.DiemVote` bị lệch (trong khi `GetPostsAsync` lại sort theo `BaiDang.DiemVote` ở L57 nhưng hiển thị tổng từ `p.Votes.Sum()` ở L71 $\to$ hiển thị và thứ tự sắp xếp có thể lệch nhau!).
      - **Kiểm duyệt báo cáo:** Không chặn tự báo cáo chính mình; không chặn báo cáo bài/bình luận đã xóa ẩn (`DaXoaAn == true`); cùng 1 user vẫn gửi lại được báo cáo mới sau khi báo cáo cũ bị `TuChoi`; nhiều báo cáo cùng trỏ về 1 bài không được tự động đóng hàng loạt khi Admin ẩn bài ở báo cáo đầu tiên.
      - **FE Admin trên Cộng đồng:** BE cho phép `isAdmin` sửa/xóa mọi bài và bình luận, nhưng View `Community/Details.cshtml` chỉ hiện nút cho `Model.LaCuaToi` / `c.LaCuaToi` nên Admin xem bài không thấy nút Xóa/Ẩn trực tiếp.

14. **[LOW] Chi tiết nhỏ cần lưu ý thêm ở Backend TV4**
    - **`GetMyBookingsAsync` & `GetMySessionsAsync` khi gọi bằng tài khoản `Admin` ([TutoringService.cs:L534-L556](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Infrastructure/Services/TutoringService.cs#L534-L556)):** Không có nhánh cho `Admin` nên trả toàn bộ bản ghi hệ thống qua endpoint `/my`. Ngoài ra các controller TV4 dùng `User.FindFirstValue(ClaimTypes.Role)` nên nếu sau này 1 tài khoản mang 2 role (HS + GV) sẽ chỉ lấy role đầu tiên.
    - **`NotificationService.TaoThongBaoAsync` thiếu `LinkLienKet` ([NotificationService.cs:L13-L26](file:///d:/CODE%20programe/DOTNET%20Pj/DONET_Academy_Project/DONET_Academy.Backend/Services/NotificationService.cs#L13-L26)):** Mọi thông báo TV4 (đặt lịch, nghiệm thu, duyệt hủy, đánh giá, bình luận, xử lý báo cáo) đều lưu `LinkLienKet = null`.
    - **`CreateSlotAsync` / `UpdateSlotAsync` thiếu giới hạn thời lượng tối đa & đối chiếu giá môn:** Không giới hạn thời lượng tối đa của 1 ca học (có thể tạo ca dài nhiều ngày) và không ràng buộc với `GiaoVien_MonHoc.GiaTienMoiGio`.
    - **`GetPostDetailAsync` tăng `LuotXem` không lọc (`L103-L107`):** Mọi lượt `GET /api/community/posts/{id}` (kể cả F5 liên tục, hoặc sau khi thêm bình luận/báo cáo redirect về `Details`) đều tăng `LuotXem += 1`.
    - **Chuẩn DateTime UTC khi serialize JSON (`NormalizeToUtc`, L24-L29):** Các `DateTime` đọc ra từ SQL Server thường có `DateTimeKind.Unspecified` nên nếu API consumer bên ngoài (không tự `.AddHours(7)` như Razor View) đọc JSON sẽ không thấy hậu tố `Z` của UTC.

---

**Ghi chú trạng thái:** Toàn bộ phân tích trên dựa 100% trên mã nguồn `ffabca0` hiện hành. Chưa có file mã nguồn dự án nào bị chỉnh sửa. Vui lòng xem xét và cho biết những lỗi luồng/logic nào bạn muốn ưu tiên xử lý trước.
