# PLAN BACKEND THÀNH VIÊN 4 (MINH) — THEO KIẾN TRÚC `EVOLVE_01`

**Phụ trách:** Minh — Thành viên 4 (TV4)  
**Phạm vi nghiệp vụ:** **11 Thực thể UML** & **5 Phân hệ (Module 5, 6, 7, 8, 16)**  
**Giả định nền tảng:** Nhánh `main` đã gộp nhánh `TuanEm` (TV1) và đã chuẩn hóa bộ khung 2-Host `evolve_01` (`DONET_Academy.Backend` [Port 5129] tách riêng `DONET_Academy.Web` [Port 5128], các Shared Interface đặt trong `DONET_Academy.Core/Interfaces/`).  
**Trạng thái:** Bản thiết kế chi tiết để duyệt trước khi viết code.

---

## PHẦN 1. RÀ SOÁT 11 BẢNG UML & KHOẢNG TRỐNG SCHEMA CẦN CHUẨN HÓA (GAP AUDIT)

Đối chiếu giữa file Entity hiện có (`TutoringEntities.cs`, `GamificationCommunityEntities.cs`, `SystemEnums.cs`) với **Sơ đồ UML gốc (`HocTap_UML_GiongBoCucGoc.drawio`)** và **Đặc tả chức năng**, cần bổ sung/chuẩn hóa các trường và ràng buộc sau trước khi tạo Migration SQL Server:

| # | Thực thể UML | Hiện trạng trong Code | Thiếu / Cần chuẩn hóa theo UML & Đặc tả | Ràng buộc Fluent API (`Tv4Configuration.cs`) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **`LichRanhGiaoVien`** | Đã có `MaLichRanh`, `MaHoSoGiaoVien`, `MaMonHoc`, `ThoiGianBatDau`, `ThoiGianKetThuc`, `GiaTien`, `TrangThai`, `RowVersion`. | Khớp UML. Thêm validation: `ThoiGianKetThuc > ThoiGianBatDau`, không chồng lấn khung giờ cùng giáo viên. | `RowVersion.IsRowVersion()`, `GiaTien (18,0)`, Index `(MaHoSoGiaoVien, ThoiGianBatDau, TrangThai)`. |
| 2 | **`DatLich`** | Đã có `MaDatLich`, `MaHoSoHocSinh`, `MaLichRanh`, `MaChinhSachHuy`, `ThoiGianDat`, `GiaTien`, `TrangThai`. | **Bổ sung `NguoiHuy` (`int?`)** (FK tới `NguoiDung`, theo UML `DatLich.NguoiHuy [FK, NULL]`). | **Unique Constraint `MaLichRanh`** (hoặc Filtered Unique Index `WHERE TrangThai <> 4` nếu cho phép mở lại slot sau khi hủy — chốt ở Phần Câu hỏi mở). `GiaTien (18,0)`. |
| 3 | **`PhienHoc1V1`** | Có `MaPhienHoc`, `MaDatLich`, `LinkPhongHoc`, `ThoiGianVaoThucTe`, `KetThucThucTe`, `DaHoanThanhNghiemThu`, `GhiChuBuoiHoc`. | **Bổ sung 4 trường chuẩn UML:** `MaPhong` (`string`), `GioVaoHocSinh` (`DateTime?`), `GioVaoGiaoVien` (`DateTime?`), `TrangThai` (`TrangThaiPhienHoc`: `ChuaDienRa`, `DangDienRa`, `DaHoanThanh`, `VangMat`). | `1-to-1` với `DatLich` (`MaDatLich` Unique Index). |
| 4 | **`ChinhSachHuy`** | Có `MaChinhSachHuy`, `TenChinhSach`, `SoGioTruocBuoiHoc (=48)`, `TiLeHoanTien (=1.0)`, `MoTa`. | **Bổ sung `HieuLucTu` (`DateTime`), `TrangThai` (`bool` / `DangApDung`)** để hệ thống đọc chính sách đang hiệu lực từ DB, không hard-code 48h. | Index `(TrangThai, HieuLucTu)`. |
| 5 | **`YeuCauHuyBuoi`** | Có `MaYeuCauHuy`, `MaDatLich`, `MaNguoiDungHuy`, `ThoiGianHuy`, `LyDoHuy`, `SoTienDuocHoan`, `DaDuyet`. | **Bổ sung 3 trường chuẩn UML:** `DungHan` (`bool`), `TrangThai` (`TrangThaiYeuCauHuy`: `ChoDuyet`, `DaDuyet`, `TuChoi`), `NguoiDuyet` (`int?` FK $\to$ `NguoiDung`). | `1-to-1` với `DatLich` (`MaDatLich` Unique Index). `SoTienDuocHoan (18,0)`. |
| 6 | **`HoanTien`** | Có `MaHoanTien`, `MaYeuCauHuy`, `MaGiaoDichVi`, `SoTienHoan`, `NgayHoanTien`, `TrangThai`. | Khớp UML. Thêm `TrangThaiHoanTien` rõ ràng (`DangXuLy`, `ThanhCong`, `ThatBai`). | `1-to-1` với `YeuCauHuyBuoi` (`MaYeuCauHuy [UQ]`), `MaGiaoDichVi [UQ]` (filtered `IS NOT NULL`). |
| 7 | **`DanhGia`** | Có `MaDanhGia`, `MaDatLich`, `SoSao (1..5)`, `BinhLuan`, `NgayDanhGia`. | Khớp 100% UML. Chỉ cho phép đánh giá khi `DatLich.TrangThai == HoanThanh`. | `1-to-1` với `DatLich` (`MaDatLich [UQ]`), Check constraint `SoSao BETWEEN 1 AND 5`. |
| 8 | **`BaiDang`** | Có `MaBaiDang`, `MaNguoiDung`, `TieuDe`, `NoiDung`, `NgayDang`, `LuotXem`, `TrangThai`. | **Bổ sung `DiemVote` (`int`)**, **`DaXoaAn` (`bool`)** (xóa mềm theo UML), tùy chọn `MaMonHoc` (`int?`) để lọc câu hỏi theo môn THPT. | Global Query Filter hoặc lọc mặc định `!DaXoaAn` cho người dùng thường; Admin xem được cả bài bị ẩn. |
| 9 | **`BinhLuan`** | Có `MaBinhLuan`, `MaBaiDang`, `MaNguoiDung`, `NoiDung`, `NgayBinhLuan`. | **Bổ sung `DaXoaAn` (`bool`)** (xóa mềm theo UML). | FK Cascade từ `BaiDang`, Restrict từ `NguoiDung`. |
| 10 | **`Vote`** | Có khóa chính kép `(MaBaiDang, MaNguoiDung)`, `DiemVote (+1 / -1)`. | Khớp UML & khắc phục lỗ hổng đặc tả (đảm bảo 1 người tối đa 1 phiếu/bài đăng). | Composite PK `(MaBaiDang, MaNguoiDung)`. Check `DiemVote IN (-1, 1)`. |
| 11 | **`BaoCaoViPham`** | Có `MaBaoCao`, `MaNguoiDungBaoCao`, `LoaiDoiTuong`, `MaDoiTuong`, `LyDo`, `DaXuLy`, `NgayTao`. | **Bổ sung `TrangThai` (`TrangThaiBaoCao`: `ChoXuLy`, `DaXuLy`, `TuChoi`), `AdminXuLy` (`int?` FK $\to$ `NguoiDung`), `GhiChuXuLy` (`string?`)**. | Index `(TrangThai, NgayTao)`. Restrict FK `AdminXuLy`. |

---

## PHẦN 2. DANH MỤC USE CASES (UC) ĐẦY ĐỦ CỦA THÀNH VIÊN 4 (15 USE CASES)

### Nhóm A — Quản lý Lịch rảnh & Đặt lịch 1-1 (Module 5)
* **UC-TV4-01 (Giáo viên) — Tạo / Cập nhật / Xóa Lịch rảnh (`LichRanhGiaoVien.capNhatLich()`):**
  * *Điều kiện tiên quyết:* Đã đăng nhập vai trò `GiaoVien`; gọi `ITeacherEligibilityService.CanTeachAsync(maGV, maMonHoc)` (của TV1) phải trả về `true` (hồ sơ đã duyệt + môn đã duyệt + tài khoản đang hoạt động).
  * *Luồng chính:* GV chọn môn, `ThoiGianBatDau`, `ThoiGianKetThuc` (phải ở tương lai, thời lượng $\ge 30$ phút), `GiaTien` ($\ge 50.000$ VNĐ). Backend kiểm tra không trùng khung giờ với bất kỳ lịch `Trong` / `DaDat` / `DangHoc` nào khác của GV $\to$ lưu DB.
  * *Luồng sửa/xóa:* Chỉ cho phép sửa/xóa khi `TrangThai == Trong`. Nếu học sinh vừa đặt cùng lúc $\to$ `RowVersion` bắt `DbUpdateConcurrencyException` trả về `409 Conflict`.
* **UC-TV4-02 (Học sinh) — Tìm kiếm Gia sư & Xem Lịch rảnh:**
  * Lọc danh sách giáo viên `DaDuyet` theo `MaMonHoc`, khoảng giá, số sao `DanhGiaTB`, từ khóa; chỉ trả về các khung giờ `TrangThai == Trong` và `ThoiGianBatDau > UtcNow`.
* **UC-TV4-03 (Học sinh) — Đặt lịch học 1-1 & Ký quỹ Escrow (`DatLich.xacNhan()`):**
  * *Luồng chính:* Học sinh chọn `MaLichRanh` + gửi kèm `RowVersion` (Base64) từ màn hình xác nhận.
  * Backend mở Transaction (SQL Server `Serializable` hoặc kiểm tra `RowVersion`):
    1. Kiểm tra `LichRanhGiaoVien.TrangThai == Trong` & khớp `RowVersion`.
    2. Kiểm tra `ITeacherEligibilityService.CanTeachAsync(gvId, monHocId) == true`.
    3. Lấy `ChinhSachHuy` đang hiệu lực từ DB (`SoGioTruocBuoiHoc = 48`, `TiLeHoanTien = 1.0`).
    4. Đổi `LichRanhGiaoVien.TrangThai = DaDat`, tạo bản ghi `DatLich` (chốt `GiaTien` tại thời điểm đặt, gắn `MaChinhSachHuy`, `TrangThai = DaDat`).
    5. Gọi `IWalletService.TamGiuTienDatLichAsync(maHocSinh, datLich.MaDatLich, datLich.GiaTien)` (TV5) để trừ số dư khả dụng, cộng số dư đóng băng và tạo `KhoanTamGiu` + bút toán `GiaoDichVi`. Nếu số dư không đủ $\to$ Rollback toàn bộ Transaction, trả `400/409`.
    6. Khởi tạo ngay `PhienHoc1V1` (sinh `MaPhong` duy nhất dạng `DONET-{MaDatLich}-{random}`, `LinkPhongHoc`, `TrangThai = ChuaDienRa`).
    7. Commit Transaction $\to$ Gọi `INotificationService.TaoThongBaoAsync` (TV1) báo cho cả Học sinh và Giáo viên!

### Nhóm B — Phòng học 1-1 & Nghiệm thu Quyết toán (Module 6)
* **UC-TV4-04 (Học sinh & Giáo viên) — Vào Phòng học 1-1 (`PhienHoc1V1`):**
  * Kiểm tra đúng chủ sở hữu buổi học (`MaHoSoHocSinh` hoặc `MaHoSoGiaoVien`).
  * Cho phép mở phòng trước giờ học 15 phút. Ghi nhận `GioVaoHocSinh` / `GioVaoGiaoVien`; khi người đầu tiên vào thì set `BatDauThucTe` và `TrangThai = DangDienRa` (`DatLich.TrangThai = DangDienRa`, `LichRanh.TrangThai = DangHoc`).
* **UC-TV4-05 (Giáo viên / Học sinh) — Nghiệm thu Hoàn thành Buổi học & Kích hoạt Quyết toán:**
  * Giáo viên (hoặc Học sinh xác nhận) bấm **"Hoàn thành & Nghiệm thu"** kèm `GhiChuBuoiHoc`.
  * Kiểm tra buổi học chưa hủy và chưa nghiệm thu (`!DaHoanThanhNghiemThu`), thời gian hiện tại đã qua `ThoiGianBatDau`.
  * Trong 1 Transaction: đặt `DaHoanThanhNghiemThu = true`, `KetThucThucTe = UtcNow`, `PhienHoc.TrangThai = DaHoanThanh`, `DatLich.TrangThai = HoanThanh`, `LichRanh.TrangThai = HoanThanh` $\to$ Gọi `IWalletService.QuyetToanBuoiHocAsync(maDatLich)` (TV5 giải phóng `KhoanTamGiu` $\to$ chia 80% GV / 20% Sàn vào `PhanChiaDoanhThu` $\to$ ghi có ví GV).
  * Gửi thông báo kết quả quyết toán cho GV và nhắc HS vào đánh giá buổi học.
* **UC-TV4-06 (Tiến trình Hệ thống — Background Service) — Tự động Nghiệm thu chống treo tiền:**
  * Chạy định kỳ mỗi 15 phút (`SessionAutoCompletionService : BackgroundService`).
  * Tìm các buổi học có `DatLich.TrangThai IN (DaDat, DangDienRa)`, `LichRanh.ThoiGianKetThuc + 2 giờ < UtcNow`, không có `YeuCauHuyBuoi` đang chờ duyệt và chưa `DaHoanThanhNghiemThu` $\to$ tự động nghiệm thu và gọi `QuyetToanBuoiHocAsync(maDatLich)` (đúng như đã chốt trong Bộ não dự án!).

### Nhóm C — Hủy Buổi học 48 giờ & Hoàn tiền (Module 7)
* **UC-TV4-07 (Học sinh / Giáo viên) — Gửi Yêu cầu Hủy Buổi (`YeuCauHuyBuoi.guiYeuCau()` & `ChinhSachHuy.duDieuKienHoan()`):**
  * Kiểm tra `DatLich.TrangThai IN (ChoXacNhan, DaDat)` và buổi học chưa bắt đầu (`ThoiGianBatDau > UtcNow`), chưa tồn tại `YeuCauHuyBuoi` trước đó (`MaDatLich [UQ]`).
  * Tính tự động trên Server (tuyệt đối không tin client):
    * `hoursBefore = (LichRanh.ThoiGianBatDau - UtcNow).TotalHours`
    * Đọc chính sách đã gắn `ChinhSachHuy` (mặc định `SoGioTruocBuoiHoc = 48`, `TiLeHoanTien = 1.0`).
    * **Trường hợp 1 — Học sinh hủy đúng hạn (`hoursBefore >= 48`) HOẶC Giáo viên là người hủy:** `DungHan = true`, `SoTienDuocHoan = DatLich.GiaTien * (decimal)ChinhSachHuy.TiLeHoanTien` (100%).
    * **Trường hợp 2 — Học sinh hủy muộn (`hoursBefore < 48`):** `DungHan = false`, `SoTienDuocHoan = 0` (tiền tạm giữ sẽ quyết toán bù đắp cho giáo viên theo quy tắc đã chốt!).
  * Lưu `YeuCauHuyBuoi` ở trạng thái `ChoDuyet` (hoặc tự động duyệt nếu hủy đúng hạn $\ge 48h$ — có tùy chọn chốt với Minh ở mục Open Questions) và bắn thông báo cho Admin + bên còn lại.
* **UC-TV4-08 (Quản trị viên) — Duyệt / Từ chối Yêu cầu Hủy & Kích hoạt Hoàn tiền (`HoanTien.hoanVeVi()`):**
  * Admin xem danh sách yêu cầu hủy, thời điểm hủy, trạng thái `DungHan`, lý do.
  * **Nếu Admin Duyệt (`approve = true`):**
    * Mở Transaction: cập nhật `YeuCauHuyBuoi` (`TrangThai = DaDuyet`, `DaDuyet = true`, `NguoiDuyet = adminUserId`), `DatLich` (`TrangThai = DaHuy`, `NguoiHuy = yc.MaNguoiDungHuy`), `LichRanh` (`TrangThai = DaHuy` hoặc `Trong` nếu chưa quá giờ).
    * Nếu `SoTienDuocHoan > 0`: gọi `IWalletService.HoanTienHuyLichAsync(yc.MaYeuCauHuy, yc.MaDatLich, yc.SoTienDuocHoan)` $\to$ TV5 tạo bút toán `HOAN` cộng về ví HS & tạo bản ghi `HoanTien` (`MaGiaoDichVi [UQ]`).
    * Nếu `SoTienDuocHoan == 0` (HS hủy muộn $< 48h$): gọi `IWalletService.QuyetToanBuoiHocAsync(yc.MaDatLich)` để quyết toán đền bù giữ chỗ cho giáo viên!
  * **Nếu Admin Từ chối (`approve = false`):** đặt `TrangThai = TuChoi`, giữ nguyên lịch học và thông báo cho người gửi.
* **UC-TV4-09 (Quản trị viên) — Quản lý Chính sách Hủy (`ChinhSachHuy`):**
  * Xem/tạo bản ghi `ChinhSachHuy` mới (ví dụ đổi số giờ báo trước hoặc tỷ lệ hoàn) — không sửa đè bản ghi cũ đã gắn vào các `DatLich` lịch sử để bảo toàn tính toàn vẹn dữ liệu!

### Nhóm D — Đánh giá Buổi học (Module 8)
* **UC-TV4-10 (Học sinh) — Gửi Đánh giá Buổi học (`DanhGia`):**
  * Chỉ cho phép học sinh chính chủ của `DatLich` có `TrangThai == HoanThanh` và chưa có `DanhGia` (`MaDatLich [UQ]`).
  * Validate `SoSao` từ `1` đến `5`, `BinhLuan` tối đa 1000 ký tự.
  * Sau khi lưu `DanhGia`, **tự động tính lại điểm trung bình `HoSoGiaoVien.DanhGiaTB`** từ toàn bộ đánh giá của giáo viên đó (làm tròn 1 chữ số thập phân) và thông báo cho giáo viên.

### Nhóm E — Cộng đồng Hỏi đáp & Kiểm duyệt Vi phạm (Module 16)
* **UC-TV4-11 (Mọi người dùng đã đăng nhập) — Xem / Tìm kiếm / Đăng câu hỏi (`BaiDang`):**
  * Danh sách phân trang, lọc theo từ khóa / sắp xếp (Mới nhất, Nhiều Vote nhất, Nhiều lượt xem), chỉ hiển thị bài có `!DaXoaAn`.
  * Xem chi tiết bài đăng (tăng `LuotXem`, tải cây `BinhLuan` có `!DaXoaAn`, trả trạng thái `CurrentUserVote` của user đang đăng nhập).
  * Tạo bài đăng mới, sửa bài của chính mình, xóa mềm (`DaXoaAn = true`) bài của chính mình.
* **UC-TV4-12 (Mọi người dùng đã đăng nhập) — Bình luận & Xóa bình luận (`BinhLuan`):**
  * Gửi bình luận vào `BaiDang` chưa bị ẩn $\to$ lưu `BinhLuan` $\to$ gọi `INotificationService.TaoThongBaoAsync` báo cho tác giả bài đăng (nếu khác người bình luận).
  * Tác giả bình luận có thể xóa mềm bình luận của mình (`DaXoaAn = true`).
* **UC-TV4-13 (Mọi người dùng đã đăng nhập) — Bình chọn Hữu ích (`Vote` — Toggle 1 phiếu/người):**
  * Gửi `GiaTriVote` (`+1` hoặc `-1`) cho `MaBaiDang`.
  * Kiểm tra khóa kép `(MaBaiDang, MaNguoiDung)`:
    * Chưa vote $\to$ thêm bản ghi `Vote`.
    * Đã vote cùng giá trị $\to$ gỡ bỏ bản ghi `Vote` (toggle hủy vote).
    * Đã vote ngược giá trị $\to$ đổi `DiemVote`.
  * Tính lại `BaiDang.DiemVote = SUM(Vote.DiemVote)` ngay trong Transaction để đảm bảo đồng bộ tuyệt đối.
* **UC-TV4-14 (Mọi người dùng đã đăng nhập) — Gửi Báo cáo Vi phạm (`BaoCaoViPham`):**
  * Báo cáo `BaiDang`, `BinhLuan`, hoặc `NguoiDung` kèm `LyDo`. Chống spam: 1 người không thể gửi 2 báo cáo `ChoXuLy` trùng cùng `(LoaiDoiTuong, MaDoiTuong)`.
* **UC-TV4-15 (Quản trị viên) — Kiểm duyệt & Xử lý Báo cáo Vi phạm (`Admin/Moderation`):**
  * Xem danh sách `BaoCaoViPham` kèm nội dung gốc (kể cả khi đã bị ẩn mềm).
  * Chọn hành động:
    * **Xử lý & Ẩn nội dung (`Action = HideContent`):** Cập nhật `BaoCaoViPham` (`TrangThai = DaXuLy`, `DaXuLy = true`, `AdminXuLy = adminUserId`) + bật `DaXoaAn = true` cho `BaiDang` hoặc `BinhLuan` tương ứng + bắn thông báo nhắc nhở tác giả.
    * **Bỏ qua báo cáo (`Action = Dismiss`):** Cập nhật `TrangThai = TuChoi`, giữ nguyên nội dung.

---

## PHẦN 3. BIỂU ĐỒ TUẦN TỰ (SEQUENCE DIAGRAMS) CHO 4 LUỒNG CỐT LÕI

### 3.1. Luồng 1: Đặt lịch 1-1 + Chống trùng `RowVersion` + Tạm giữ Escrow (TV4 $\leftrightarrow$ TV1 & TV5)

```mermaid
sequenceDiagram
    actor HS as Học sinh (Browser)
    participant FE as DONET_Academy.Web<br/>(TutorsController)
    participant BE as DONET_Academy.Backend<br/>(BookingsApiController)
    participant TS as TutoringService (TV4)
    participant EL as ITeacherEligibilityService (TV1)
    participant WS as IWalletService (TV5)
    participant NS as INotificationService (TV1)
    participant DB as SQL Server

    HS->>FE: POST /Student/Tutors/Book (MaLichRanh, RowVersion)
    FE->>BE: POST /api/tutoring/bookings (Bearer Token)
    BE->>TS: BookSlotAsync(studentId, request)
    TS->>DB: BeginTransaction()
    TS->>DB: Đọc LichRanhGiaoVien (check TrangThai == Trong & RowVersion)
    alt Slot đã bị đặt hoặc RowVersion lệch
        TS-->>BE: 409 Conflict ("Ca dạy vừa có người đặt trước")
        BE-->>FE: 409 Conflict
        FE-->>HS: Toast cảnh báo + tải lại lịch trống
    end
    TS->>EL: CanTeachAsync(slot.MaHoSoGiaoVien, slot.MaMonHoc)
    alt Giáo viên/Môn chưa duyệt
        TS-->>BE: 400 BadRequest
    end
    TS->>DB: Đọc ChinhSachHuy đang hiệu lực (48h, 100%)
    TS->>DB: Update slot.TrangThai = DaDat + Insert DatLich (chốt GiaTien)
    TS->>WS: TamGiuTienDatLichAsync(studentId, datLichId, giaTien)
    alt Số dư ví không đủ
        WS-->>TS: Fail("Số dư khả dụng không đủ")
        TS->>DB: Rollback()
        TS-->>BE: 400 BadRequest (kèm link nạp tiền)
    else Đủ tiền & đã tạo KhoanTamGiu + GiaoDichVi
        WS-->>TS: Ok(escrowId)
        TS->>DB: Insert PhienHoc1V1 (MaPhong, LinkPhongHoc, ChuaDienRa)
        TS->>DB: Commit()
        TS->>NS: TaoThongBaoAsync(HS & GV: "Đặt lịch 1-1 thành công")
        TS-->>BE: 201 Created (BookingDetailDto)
        BE-->>FE: 201 Created
        FE-->>HS: Chuyển sang trang Lịch học của tôi + Toast thành công
    end
```

### 3.2. Luồng 2: Vào phòng học 1-1, Nghiệm thu & Quyết toán 80/20 + Đánh giá sao

```mermaid
sequenceDiagram
    actor GV as Giáo viên
    actor HS as Học sinh
    participant BE as Backend API (TV4)
    participant TS as TutoringService (TV4)
    participant WS as IWalletService (TV5)
    participant NS as INotificationService (TV1)
    participant DB as SQL Server

    GV->>BE: POST /api/tutoring/sessions/{id}/join
    BE->>TS: JoinSessionAsync(userId, phienId)
    TS->>DB: Ghi GioVaoGiaoVien, BatDauThucTe, TrangThai = DangDienRa
    TS-->>GV: Trả LinkPhongHoc

    HS->>BE: POST /api/tutoring/sessions/{id}/join
    BE->>TS: JoinSessionAsync(userId, phienId)
    TS->>DB: Ghi GioVaoHocSinh

    Note over GV,DB: Sau khi dạy xong (Hoặc Background Job tự chạy sau KetThuc + 2h)
    GV->>BE: POST /api/tutoring/sessions/{id}/complete (GhiChuBuoiHoc)
    BE->>TS: CompleteSessionAsync(teacherId, phienId, note)
    TS->>DB: BeginTransaction()
    TS->>DB: Update PhienHoc (DaHoanThanhNghiemThu=true), DatLich=HoanThanh, LichRanh=HoanThanh
    TS->>WS: QuyetToanBuoiHocAsync(maDatLich)
    WS->>DB: Giải phóng KhoanTamGiu -> PhanChiaDoanhThu (80% GV / 20% Sàn) -> Cộng ViTien GV
    TS->>DB: Commit()
    TS->>NS: Thông báo GV đã nhận tiền & nhắc HS đánh giá 1-5 sao

    HS->>BE: POST /api/tutoring/reviews (MaDatLich, SoSao, BinhLuan)
    BE->>TS: CreateReviewAsync(studentId, dto)
    TS->>DB: Insert DanhGia (Check UQ MaDatLich) + Update HoSoGiaoVien.DanhGiaTB
    TS-->>HS: 201 Created
```

### 3.3. Luồng 3: Hủy Buổi học 48 giờ & Hoàn tiền / Đền bù

```mermaid
sequenceDiagram
    actor User as Học sinh / Giáo viên
    actor Admin as Quản trị viên
    participant BE as Backend API (TV4)
    participant CS as CancellationService (TV4)
    participant WS as IWalletService (TV5)
    participant DB as SQL Server

    User->>BE: POST /api/tutoring/cancellations (MaDatLich, LyDo)
    BE->>CS: RequestCancelAsync(userId, role, dto)
    CS->>DB: Đọc DatLich + LichRanh + ChinhSachHuy
    CS->>CS: Tính hoursBefore = (BatDau - UtcNow).TotalHours
    alt Học sinh hủy & hoursBefore >= ChinhSachHuy.SoGioTruocBuoiHoc (48h) HOẶC GV hủy
        CS->>CS: DungHan = true, SoTienDuocHoan = GiaTien * TiLeHoanTien (100%)
    else Học sinh hủy muộn (< 48h)
        CS->>CS: DungHan = false, SoTienDuocHoan = 0
    end
    CS->>DB: Insert YeuCauHuyBuoi (TrangThai = ChoDuyet)
    CS-->>User: 201 Created (Hiển thị rõ số tiền dự kiến hoàn & trạng thái chờ duyệt)

    Admin->>BE: PUT /api/tutoring/admin/cancellations/{id}/review (Approve, Note)
    BE->>CS: ReviewCancellationAsync(adminUserId, id, approve)
    CS->>DB: BeginTransaction()
    alt Approve == true & SoTienDuocHoan > 0
        CS->>DB: Update YeuCau=DaDuyet, DatLich=DaHuy, LichRanh=DaHuy
        CS->>WS: HoanTienHuyLichAsync(maYeuCau, maDatLich, soTienDuocHoan)
        WS->>DB: Giải phóng Escrow -> Cộng ví HS (HOAN) -> Insert HoanTien
    else Approve == true & SoTienDuocHoan == 0 (Hủy muộn < 48h)
        CS->>DB: Update YeuCau=DaDuyet, DatLich=DaHuy, LichRanh=DaHuy
        CS->>WS: QuyetToanBuoiHocAsync(maDatLich)
        WS->>DB: Quyết toán tiền tạm giữ đền bù cho GV
    else Approve == false
        CS->>DB: Update YeuCau=TuChoi (Giữ nguyên buổi học)
    end
    CS->>DB: Commit()
```

### 3.4. Luồng 4: Cộng đồng Hỏi đáp, Vote 1 phiếu/người & Báo cáo Vi phạm

```mermaid
sequenceDiagram
    actor U as Học sinh / Giáo viên
    actor AD as Admin
    participant BE as Backend API (TV4)
    participant CM as CommunityService (TV4)
    participant NS as INotificationService (TV1)
    participant DB as SQL Server

    U->>BE: POST /api/community/posts/{id}/vote (DiemVote: +1 | -1)
    BE->>CM: ToggleVoteAsync(userId, postId, diemVote)
    CM->>DB: Kiểm tra Vote(postId, userId) -> Insert/Update/Delete -> Recalc BaiDang.DiemVote
    CM-->>U: 200 OK (NewDiemVote, UserVote)

    U->>BE: POST /api/community/reports (LoaiDoiTuong, MaDoiTuong, LyDo)
    BE->>CM: CreateReportAsync(userId, dto)
    CM->>DB: Check chống spam + Insert BaoCaoViPham (ChoXuLy)
    CM-->>U: 201 Created

    AD->>BE: PUT /api/community/admin/reports/{id}/resolve (HideContent, Note)
    BE->>CM: ResolveReportAsync(adminUserId, id, hideContent, note)
    CM->>DB: Update BaoCaoViPham (DaXuLy, AdminXuLy) + Set BaiDang/BinhLuan.DaXoaAn = true
    CM->>NS: Thông báo cho người đăng bài bị ẩn & người báo cáo
```

---

## PHẦN 4. THIẾT KẾ CẤU TRÚC FILE CODE CỦA TV4 THEO `EVOLVE_01`

Mọi file của TV4 được thiết kế tách biệt hoàn toàn để **KHÔNG GÂY GIT CONFLICT** với TV1, TV2, TV3, TV5:

### 4.1. Tầng `DONET_Academy.Core` (Shared Domain & Contracts)
* **[MODIFY] `Entities/TutoringEntities.cs`**: Bổ sung `NguoiHuy` (`DatLich`); `MaPhong`, `GioVaoHocSinh`, `GioVaoGiaoVien`, `TrangThai` (`PhienHoc1V1`); `HieuLucTu`, `TrangThai` (`ChinhSachHuy`); `DungHan`, `TrangThai`, `NguoiDuyet` (`YeuCauHuyBuoi`).
* **[MODIFY] `Entities/GamificationCommunityEntities.cs`**: Bổ sung `DiemVote`, `DaXoaAn` (`BaiDang`); `DaXoaAn` (`BinhLuan`); `TrangThai`, `AdminXuLy`, `GhiChuXuLy` (`BaoCaoViPham`).
* **[MODIFY] `Enums/SystemEnums.cs`**: Thêm `TrangThaiPhienHoc`, `TrangThaiYeuCauHuy`, `TrangThaiBaoCao`.
* **[NEW] `Contracts/Tv4Contracts.cs`**: Toàn bộ DTOs (records/classes sạch, không tham chiếu vòng):
  * *Tutoring:* `TutorListItemDto`, `SlotDto`, `CreateSlotRequest`, `UpdateSlotRequest`, `CreateBookingRequest`, `BookingDto`, `SessionDto`, `CompleteSessionRequest`, `CancelPolicyDto`, `CreateCancellationRequest`, `CancellationDto`, `ReviewCancellationRequest`, `CreateReviewRequest`, `ReviewDto`.
  * *Community:* `PostListItemDto`, `PostDetailDto`, `CreatePostRequest`, `UpdatePostRequest`, `CommentDto`, `CreateCommentRequest`, `VoteRequest`, `VoteResultDto`, `CreateReportRequest`, `ReportDto`, `ResolveReportRequest`, `PagedResult<T>`.
* **[NEW] `Interfaces/ITutoringService.cs`**: Hợp đồng nghiệp vụ Module 5, 6, 7, 8.
* **[NEW] `Interfaces/ICommunityService.cs`**: Hợp đồng nghiệp vụ Module 16.

### 4.2. Tầng `DONET_Academy.Infrastructure` (Data & Business Services)
* **[NEW] `Configurations/Tv4TutoringCommunityConfiguration.cs`**: Cài đặt `IEntityTypeConfiguration<T>` cho cả 11 bảng của TV4 (Unique constraints, Filtered Unique Index cho `MaLichRanh`, `RowVersion`, Check Constraints, DeleteBehavior Restrict để tránh SQL Server multiple cascade paths!).
* **[NEW] `Services/TutoringService.cs`**: Cài đặt lịch rảnh, tìm gia sư, đặt lịch + `RowVersion` + Escrow, vào phòng học, nghiệm thu, đánh giá sao.
* **[NEW] `Services/CancellationService.cs`**: Cài đặt kiểm tra 48h theo `ChinhSachHuy`, gửi yêu cầu hủy, Admin duyệt/từ chối, gọi `HoanTienHuyLichAsync` hoặc `QuyetToanBuoiHocAsync`, quản lý `ChinhSachHuy`.
* **[NEW] `Services/CommunityService.cs`**: Cài đặt bài đăng, tìm kiếm phân trang, bình luận, vote 1 phiếu/người, báo cáo vi phạm, Admin ẩn mềm `DaXoaAn`.
* **[NEW] `Services/FallbackWalletServiceAdapter.cs`** *(Tạm thời nếu TV5 chưa merge lên `evolve_01`)*: Cho phép TV4 phát triển & chạy test toàn bộ luồng đặt lịch/hủy lịch ngay lập tức; ngay khi TV5 đăng ký `WalletService` thật vào DI thì tự động thay thế không cần sửa 1 dòng code TV4!

### 4.3. Tầng `DONET_Academy.Backend` (REST API Host — Port 5129)
* **[NEW] `Controllers/Tv4/TutoringScheduleController.cs`** (`api/tutoring/schedule`)
* **[NEW] `Controllers/Tv4/TutoringBookingsController.cs`** (`api/tutoring/bookings`)
* **[NEW] `Controllers/Tv4/TutoringSessionsController.cs`** (`api/tutoring/sessions`)
* **[NEW] `Controllers/Tv4/TutoringCancellationsController.cs`** (`api/tutoring/cancellations`)
* **[NEW] `Controllers/Tv4/TutoringReviewsController.cs`** (`api/tutoring/reviews`)
* **[NEW] `Controllers/Tv4/CommunityController.cs`** (`api/community`)
* **[NEW] `Controllers/Tv4/ModerationController.cs`** (`api/moderation`)
* **[NEW] `BackgroundJobs/SessionAutoCompletionService.cs`**: Tự động nghiệm thu buổi học quá `KetThuc + 2h`.
* **[MODIFY] `Program.cs`**: Đăng ký DI các service TV4 + `AddHostedService<SessionAutoCompletionService>()`.

---

## PHẦN 5. BẢNG ĐẶC TẢ REST API ENDPOINTS CỦA THÀNH VIÊN 4

| Method | Endpoint | Quyền (`[Authorize]`) | Chức năng & Mã phản hồi chính |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/tutoring/tutors` | `Anonymous` / `HocSinh` | Danh sách gia sư đã duyệt + lịch rảnh tương lai (lọc môn, giá, sao) $\to$ `200` |
| `GET` | `/api/tutoring/schedule/my` | `GiaoVien` | Danh sách toàn bộ lịch rảnh & ca đã đặt của GV hiện tại $\to$ `200` |
| `POST` | `/api/tutoring/schedule` | `GiaoVien` | Mở ca rảnh mới (kiểm tra `CanTeachAsync` + chống trùng giờ) $\to$ `201` / `400` / `403` |
| `PUT` | `/api/tutoring/schedule/{id}` | `GiaoVien` | Sửa khung giờ / giá khi `TrangThai == Trong` (check `RowVersion`) $\to$ `200` / `409` |
| `DELETE` | `/api/tutoring/schedule/{id}` | `GiaoVien` | Xóa ca rảnh khi chưa có học sinh đặt $\to$ `204` / `409` |
| `GET` | `/api/tutoring/bookings/my` | `HocSinh`, `GiaoVien` | Danh sách lịch đã đặt của user hiện tại (kèm trạng thái phòng & hủy) $\to$ `200` |
| `GET` | `/api/tutoring/bookings/slot/{slotId}` | `HocSinh` | Chi tiết slot + chính sách hủy 48h hiệu lực để hiện trang Xác nhận $\to$ `200` / `404` |
| `POST` | `/api/tutoring/bookings` | `HocSinh` | Đặt lịch 1-1 + ký quỹ Escrow + tạo `PhienHoc1V1` $\to$ `201` / `400` / `409` |
| `GET` | `/api/tutoring/sessions/my` | `HocSinh`, `GiaoVien` | Danh sách phòng học 1-1 sắp tới / đang diễn ra / đã xong $\to$ `200` |
| `POST` | `/api/tutoring/sessions/{id}/join` | `HocSinh`, `GiaoVien` | Ghi nhận giờ vào phòng (`GioVaoHocSinh`/`GioVaoGiaoVien`) & trả link phòng $\to$ `200` / `403` |
| `POST` | `/api/tutoring/sessions/{id}/complete` | `GiaoVien`, `HocSinh` | Nghiệm thu buổi học & gọi `QuyetToanBuoiHocAsync` (TV5) $\to$ `200` / `409` |
| `GET` | `/api/tutoring/cancellations/policy` | `Authenticated` | Lấy `ChinhSachHuy` đang hiệu lực (mặc định 48h, hoàn 100%) $\to$ `200` |
| `POST` | `/api/tutoring/cancellations` | `HocSinh`, `GiaoVien` | Gửi yêu cầu hủy buổi + tự tính `DungHan` & `SoTienDuocHoan` $\to$ `201` / `400` / `409` |
| `GET` | `/api/tutoring/cancellations/admin` | `Admin` | Admin xem danh sách yêu cầu hủy chờ duyệt / lịch sử $\to$ `200` |
| `PUT` | `/api/tutoring/cancellations/admin/{id}/review` | `Admin` | Admin duyệt (hoàn 100% hoặc quyết toán bù GV) / từ chối yêu cầu hủy $\to$ `200` / `409` |
| `PUT` | `/api/tutoring/cancellations/admin/policy` | `Admin` | Admin cập nhật chính sách hủy mới (tạo phiên bản mới có `HieuLucTu`) $\to$ `200` |
| `POST` | `/api/tutoring/reviews` | `HocSinh` | Đánh giá 1–5 sao buổi học đã hoàn thành + cập nhật `DanhGiaTB` $\to$ `201` / `409` |
| `GET` | `/api/tutoring/reviews/teacher/{teacherId}` | `Anonymous` | Xem danh sách đánh giá công khai của 1 giáo viên $\to$ `200` |
| `GET` | `/api/community/posts` | `Authenticated` | Danh sách bài đăng phân trang, lọc từ khóa/môn, ẩn bài `DaXoaAn` $\to$ `200` |
| `GET` | `/api/community/posts/{id}` | `Authenticated` | Chi tiết bài đăng + bình luận + trạng thái vote của user $\to$ `200` / `404` |
| `POST` | `/api/community/posts` | `Authenticated` | Đăng câu hỏi mới $\to$ `201` |
| `PUT` / `DELETE` | `/api/community/posts/{id}` | `Authenticated` | Sửa / xóa mềm bài của chính mình (hoặc Admin) $\to$ `200` / `204` / `403` |
| `POST` | `/api/community/posts/{id}/comments` | `Authenticated` | Đăng bình luận + gửi thông báo cho tác giả $\to$ `201` |
| `DELETE` | `/api/community/comments/{id}` | `Authenticated` | Xóa mềm bình luận của chính mình (hoặc Admin) $\to$ `204` / `403` |
| `POST` | `/api/community/posts/{id}/vote` | `Authenticated` | Toggle Vote `+1`/`-1` (1 phiếu/người) & cập nhật `DiemVote` $\to$ `200` |
| `POST` | `/api/community/reports` | `Authenticated` | Gửi báo cáo vi phạm bài đăng / bình luận / người dùng $\to$ `201` / `409` |
| `GET` | `/api/moderation/reports` | `Admin` | Admin xem danh sách báo cáo vi phạm kèm preview nội dung $\to$ `200` |
| `PUT` | `/api/moderation/reports/{id}/resolve` | `Admin` | Admin xử lý (ẩn mềm nội dung vi phạm hoặc bác bỏ báo cáo) $\to$ `200` |

---

## PHẦN 6. KẾ HOẠCH KIỂM THỬ BACKEND TV4 (VERIFICATION PLAN)

1. **Build & Migration Check:** `dotnet build DONET_Academy.slnx` đạt `0 Error(s)` trên cả 4 project; kiểm tra sinh Migration SQL Server không phát sinh lỗi `multiple cascade paths`.
2. **Automated API Smoke Test (`Temp_bin/test_tv4_api.ps1`):**
   * Kịch bản 1 (Happy Path): GV mở ca $\to$ HS đặt lịch $\to$ vào phòng học $\to$ nghiệm thu $\to$ HS đánh giá 5 sao $\to$ kiểm tra `DanhGiaTB` cập nhật.
   * Kịch bản 2 (Concurrency `RowVersion`): 2 request đặt cùng 1 `MaLichRanh` đồng thời $\to$ đúng 1 request trả `201`, request thứ 2 bắt buộc trả `409 Conflict`.
   * Kịch bản 3 (Chính sách hủy 48h):
     * Ca học cách hiện tại 72h $\to$ HS hủy $\to$ `DungHan == true`, `SoTienDuocHoan == 100%`.
     * Ca học cách hiện tại 12h $\to$ HS hủy $\to$ `DungHan == false`, `SoTienDuocHoan == 0`.
   * Kịch bản 4 (Cộng đồng): Đăng bài $\to$ Bình luận $\to$ Vote `+1` (tăng 1) $\to$ Vote `+1` lần nữa (về 0) $\to$ Báo cáo vi phạm $\to$ Admin ẩn mềm $\to$ User thường gọi `GET /api/community/posts/{id}` nhận `404`.
3. **Kiểm tra Bảo mật & Phân quyền:** Học sinh gọi `POST /api/tutoring/schedule` nhận `403`; Học sinh A hủy lịch của Học sinh B nhận `403`; chưa đăng nhập gọi API riêng tư nhận `401`.
