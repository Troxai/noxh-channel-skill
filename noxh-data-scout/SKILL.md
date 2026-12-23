---
name: noxh-data-scout
description: Thu thập, kiểm chứng chéo và chuẩn hóa hồ sơ dự án Nhà ở xã hội (NOXH) gồm vị trí, tọa độ GeoJSON, chủ đầu tư (CĐT), quy mô, giá bán/thuê phê duyệt, tiến độ thực tế, pháp lý và lịch tiếp nhận hồ sơ từ nguồn chính thống.
---
# Skill: `noxh-data-scout` (Săn & Chuẩn hóa Dữ liệu Dự án NOXH)

Dùng skill này trước khi sản xuất bất kỳ video review dự án hoặc so sánh dự án Nhà ở xã hội nào. Mục tiêu là tạo ra **1 file hồ sơ dự án chuẩn hóa** (`data/projects/<slug>.yaml`) có dữ liệu thật, đã kiểm chứng chéo, sẵn sàng cho `noxh-project-video` và `bds-map-video`.

---

## 1. Nguyên tắc kiểm chứng (Bắt buộc)

1. **Nguồn chính thống ưu tiên số 1:**
   - Thông báo công khai trên **Cổng thông tin Sở Xây dựng** tỉnh/thành phố hoặc **Bộ Xây dựng**.
   - Nếu trích từ báo chí, phải đối chiếu **≥ 2 nguồn chính thống** (VnExpress, Báo Đầu Tư, CafeF, VnEconomy, Tiền Phong, Tuổi Trẻ).
2. **Không dùng tin cò mồi / tin đồn:**
   - Tuyệt đối không lấy giá rao "suất ngoại giao", "chênh", hoặc ngày mở bán chưa có thông báo chính thức làm số liệu chính.
   - Thông tin nào chưa công bố phải ghi rõ `null` hoặc `"Chưa công bố chính thức"`, **không tự suy đoán**.
3. **Tọa độ & Vị trí thật 100%:**
   - Luôn xác minh tọa độ `[lat, lon]` thực tế của lô đất dự án và khoảng cách di chuyển thực tế (km) tới các điểm neo: KCN lớn, trung tâm hành chính, bệnh viện, trường học, tuyến Metro/Vành đai.

---

## 2. Quy trình thực hiện (4 bước)

### Bước 1 — Tìm & Đối chiếu thông tin dự án
Tìm kiếm và tổng hợp đầy đủ 6 nhóm thông tin:
1. **Định danh & Vị trí:** Tên chính thức, địa chỉ hành chính, tọa độ `[lat, lon]`, ranh giới lô đất (nếu có), bán kính tiện ích 2km–5km.
2. **Chủ đầu tư (CĐT):** Tên đầy đủ, đơn vị liên danh (nếu có), các dự án đã bàn giao trước đó, đánh giá khách quan về tiến độ/uy tín/phản ánh cư dân (nếu có báo chí ghi nhận).
3. **Quy mô & Sản phẩm:** Tổng diện tích đất, số tòa/tầng, tổng số căn (tách rõ số căn NOXH để bán, NOXH cho thuê/thuê mua, và căn thương mại nếu có), diện tích căn hộ (m²).
4. **Giá bán & Tài chính:** Giá bán/m² và giá thuê/m² (ghi rõ đã bao gồm VAT & phí bảo trì chưa, và ghi rõ là *giá tạm tính* hay *giá đã được Sở Xây dựng thẩm định*), ngân hàng hỗ trợ vay ưu đãi.
5. **Pháp lý & Tiến độ thực tế:** Giấy phép xây dựng, mốc khởi công, hiện trạng thi công mới nhất (đang làm móng / xây đến tầng mấy / cất nóc / hoàn thiện), dự kiến bàn giao.
6. **Lịch tiếp nhận hồ sơ:** Thời gian nhận hồ sơ đợt gần nhất/sắp tới, địa chỉ nộp hồ sơ chính thức, hotline/website của CĐT.

### Bước 2 — Xuất file hồ sơ chuẩn hóa
- Copy cấu trúc từ `noxh-data-scout/templates/project.yaml`.
- Lưu tại `data/projects/<tinh>-<slug>.yaml` (ví dụ: `data/projects/hanoi-rice-city-long-chau.yaml`).
- Ghi đầy đủ mục `sources` kèm URL và ngày cập nhật (`last_verified`).

### Bước 3 — Đánh giá nhanh Ưu / Nhược điểm khách quan
- Tóm tắt 2–3 **điểm mạnh thật** (ví dụ: sát KCN, giá duyệt thấp hơn mặt bằng, CĐT từng bàn giao đúng hạn).
- Tóm tắt 2–3 **điểm cần cân nhắc / rủi ro** (ví dụ: xa trung tâm, hạ tầng đường vào đang làm, tỷ lệ chọi hồ sơ cao, mật độ dân cư dày).

### Bước 4 — Bàn giao cho khâu dựng video
- Thông báo tóm tắt hồ sơ vừa chuẩn hóa kèm danh sách các mục còn thiếu (nếu có).
- Sẵn sàng chuyển thẳng sang skill `noxh-project-video` để tải bản đồ thật (`geo_map_builder.py`) và lên kịch bản 4 hồi.
