---
name: noxh-infographic-carousel
description: Tạo bộ ảnh Sketchnote / Infographic Carousel (tỷ lệ 3:4, 1080×1440 sắc nét) hướng dẫn chi tiết từng bước quy trình mua Nhà ở xã hội (NOXH), điều kiện, hồ sơ, vay vốn hoặc so sánh dự án — phong cách giấy kem pastel, icon rõ ràng, chữ tiếng Việt chuẩn 100%, tối ưu tỷ lệ Save & Share trên TikTok Photo Mode, Facebook và Zalo.
---
# Skill: `noxh-infographic-carousel` (Bộ ảnh Sketchnote / Infographic 3:4)

Dùng skill này để sản xuất **bộ ảnh hướng dẫn chi tiết 5–6 trang (tỷ lệ 3:4, 1080×1440)** cho kênh Nhà ở xã hội (NOXH).

---

## 1. Phong cách chuẩn (Sketchnote Editorial)

- **Kích thước:** `1080 × 1440 px` (tỷ lệ 3:4 chuẩn TikTok Photo Mode, Facebook, Instagram, Zalo).
- **Bảng màu giấy kem ấm:**
  - Nền giấy kem: `#FBF8F1` (kèm vân giấy nhẹ)
  - Chữ chính (mực xanh đậm): `#1B2A3B`
  - Nhấn đỏ gạch / cảnh báo: `#C85A3A`
  - Nhấn vàng nghệ / highlight: `#F7E3A3` / `#D99B26`
  - Thẻ pastel phân nhóm: Xanh nhạt `#EDF4F8`, Vàng kem `#FDF5E2`, Xanh lá nhạt `#EDF6EE`, Kem trung tính `#F5EFE6`
- **Cấu trúc chuẩn mỗi bộ 5–6 trang:**
  - **Trang 1 (Tổng quan):** Tiêu đề lớn + Bản đồ toàn cảnh 4–5 bước (có mũi tên dòng chảy) + Ô *"Khung tư duy trong 1 câu"* + Ô cảnh báo/lưu ý đỏ gạch + Footer trung lập.
  - **Trang 2–5 (Chi tiết từng bước):** Nhãn `Trang X` góc trên trái + Tiêu đề bước + Chia cột/thẻ pastel có icon rõ ràng + Ô *"Hiểu nhanh trong 1 câu"* ở chân mỗi khối + Mũi tên nối logic.
  - **Trang cuối (Tổng kết & Checklist):** Tổng hợp ví dụ thực tế / checklist tự đối chiếu + CTA lưu bài.

---

## 2. Quy trình thực hiện (3 bước)

### Bước 1 — Chuẩn bị nội dung từ kho dữ liệu chuẩn
- Đọc tài liệu chính sách (`data/policies/*.md`) hoặc hồ sơ dự án (`data/projects/*.yaml`) để đảm bảo **100% số liệu chính xác**.

### Bước 2 — Dựng file HTML đa trang (`carousels/<slug>/index.html`)
- Mỗi trang là 1 thẻ `<section class="page" data-name="01-tong-quan">` có kích thước cố định `1080px × 1440px`, `overflow: hidden`.
- Dùng font Google Fonts hỗ trợ đầy đủ dấu tiếng Việt (`Be Vietnam Pro` / `Plus Jakarta Sans` / `Montserrat` cho tiêu đề + `Be Vietnam Pro` cho nội dung).

### Bước 3 — Xuất PNG sắc nét & Kiểm duyệt trực quan
```bash
python3 noxh-infographic-carousel/scripts/render_pages.py carousels/<slug>/index.html carousels/<slug>/out
```
- Mở xem trực quan tất cả các trang PNG vừa xuất để chắc chắn **không tràn khung, không cắt chữ, không chồng hình**.
- Đẩy lên thư mục Google Drive của kênh NOXH.
