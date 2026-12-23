---
name: noxh-project-video
description: Sản xuất video dọc 9:16 (~3–4 phút) 100% Faceless review chi tiết dự án Nhà ở xã hội (NOXH) gồm bản đồ vệ tinh & bán kính tiện ích thật, hồ sơ dự án, soi chủ đầu tư (CĐT), giá bán phê duyệt, timeline tiến độ & lịch nhận hồ sơ, và đánh giá ưu nhược điểm khách quan.
---
# Skill: `noxh-project-video` (Review Dự án NOXH — 100% Faceless Map-Editorial)

Skill chuyên biệt cho kênh **Nhà ở xã hội (NOXH)**, kế thừa hệ thống bản đồ thật Web Mercator & phong cách báo chí Editorial của `bds-map-video`, bổ sung các bố cục chuyên sâu về **Dự án, Vị trí bán kính tiện ích, Chủ đầu tư (CĐT), Giá duyệt và Lịch nhận hồ sơ**.

---

## 1. Điều kiện đầu vào & Nguyên tắc bắt buộc

1. **Phải có hồ sơ dự án chuẩn hóa trước:**
   - Chạy `noxh-data-scout` để tạo `data/projects/<slug>.yaml` trước khi viết kịch bản hoặc dựng video.
2. **Bản đồ thật 100%:**
   - Tải ảnh vệ tinh Esri + Dark Vector Map bằng `geo_map_builder.py` (từ repo `goc-nhin-da-chieu-skill/social-video/scripts/geo_map_builder.py`), tuyệt đối không dùng bản đồ AI.
   - Ghim đúng tọa độ `[lat, lon]` dự án và vẽ các mốc kết nối (KCN, trung tâm, bệnh viện, trường học, tuyến Metro/Vành đai) theo tọa độ thật.
3. **Trung lập & Minh bạch:**
   - Phân biệt rõ **giá tạm tính** vs **giá đã được Sở Xây dựng thẩm định**.
   - Không kêu gọi mua suất ngoại giao, không đảm bảo đậu hồ sơ.
   - Cuối video luôn có lời nhắc kiểm tra thông báo chính thức trên Cổng thông tin Sở Xây dựng địa phương.

---

## 2. Cấu trúc kịch bản 4 Hồi (180 – 230 giây)

| Hồi | Thời lượng | Thành phần hiển thị chính | Nội dung bắt buộc |
| :--- | :---: | :--- | :--- |
| **1. Hook & Định vị dự án** | `0:00 – 0:25` | `GeoSatelliteMap` + `ProjectSpecCard` | Tên dự án, vị trí, số căn hộ, mức giá/m² gây chú ý & so sánh nhanh với chung cư thương mại quanh đó. |
| **2. Vị trí & Bán kính tiện ích** | `0:25 – 1:15` | `GeoDarkTransitMap` + `LocationRadiusOverlay` | Khoảng cách thật (km / phút di chuyển) tới KCN, trường học, bệnh viện, đường lớn/Vành đai/Metro. |
| **3. Soi CĐT, Quy mô & Tiến độ** | `1:15 – 2:15` | `DeveloperProfileCard` + `EditorialDataTable` + `TimelineMilestone` | CĐT là ai, lịch sử dự án đã bàn giao, cơ cấu diện tích căn, tiến độ xây dựng hiện tại & **lịch tiếp nhận hồ sơ**. |
| **4. Ưu – Nhược điểm & Kết** | `2:15 – 3:20` | `ProsConsVerdict` + `EditorialSubtitle` | 2–3 điểm mạnh thật, 2–3 điểm cần cân nhắc (tỷ lệ chọi, đường vào, xa trung tâm...), ai nên nộp hồ sơ + disclaimer trung lập. |

---

## 3. Quy trình thực hiện (4 bước)

### Bước 1 — Chuẩn bị dữ liệu dự án
- Đọc `data/projects/<slug>.yaml` (tạo bởi `noxh-data-scout`) và cấu hình kênh `channels/noxh.yaml`.
- Xác nhận đủ 5 trụ cột: Vị trí, CĐT, Giá, Tiến độ/Lịch hồ sơ, Ưu/Nhược điểm.

### Bước 2 — Tải bản đồ thật theo tọa độ dự án
```bash
python3 /home/antigravity/Troxai/goc-nhin-da-chieu-skill/social-video/scripts/geo_map_builder.py <lat> <lon> <output_dir>/maps/<slug> 14 3
```
- Zoom `14` (bán kính ~2–3km quanh dự án) để thấy rõ đường tiếp cận và tiện ích lân cận; dùng zoom `12`–`13` nếu cần thể hiện kết nối về trung tâm/KCN xa hơn.

### Bước 3 — Viết kịch bản voice-over & Dựng tập
- Giọng văn: Rõ ràng, đi thẳng vào con số, không hoa mỹ kiểu sale BĐS.
- Với mỗi mốc quan trọng (giá duyệt, thời gian nộp hồ sơ), gắn trích dẫn nguồn báo chính thống / Sở Xây dựng (`EditorialArticleCutout`).
- Dựng bằng Remotion kế thừa `BdsMapEngine.tsx` (bổ sung các thẻ `ProjectSpecCard`, `DeveloperProfileCard`, `TimelineMilestone`, `ProsConsVerdict`).

### Bước 4 — Kiểm duyệt (QC) trước khi xuất bản
- Kiểm tra lại tọa độ ghim dự án khớp ảnh vệ tinh thật.
- Kiểm tra mọi con số giá, diện tích, ngày nhận hồ sơ khớp 100% với `data/projects/<slug>.yaml`.
- Đảm bảo phụ đề nằm trong safe zone 9:16 và có disclaimer trung lập ở cuối video.
