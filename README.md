# `noxh-channel-skill` — Hệ thống Skill & Dữ liệu cho Kênh Chuyên Nhà Ở Xã Hội (NOXH)

Kho lưu trữ riêng cho kênh chuyên cung cấp thông tin **Nhà ở xã hội (NOXH)** tại Việt Nam: vị trí dự án, quy hoạch, chủ đầu tư (CĐT), giá bán/thuê phê duyệt, tiến độ thực tế, pháp lý & lịch tiếp nhận hồ sơ.

## Cấu trúc thư mục

```text
noxh-channel-skill/
├── README.md
├── install.sh                         # Cài nhanh 2 skill NOXH vào hệ thống
├── channels/
│   └── noxh.yaml                      # Cấu hình định vị, giọng điệu & lịch nội dung kênh NOXH
├── data/
│   └── projects/                      # Kho hồ sơ dự án NOXH chuẩn hóa (YAML) + GeoJSON
├── noxh-data-scout/
│   ├── SKILL.md                       # Skill 1: Săn, kiểm chứng & chuẩn hóa hồ sơ dự án NOXH
│   └── templates/
│       └── project.yaml               # Mẫu hồ sơ dự án NOXH chuẩn
└── noxh-project-video/
    └── SKILL.md                       # Skill 2: Dựng video dọc 9:16 Review Dự án NOXH (kế thừa bds-map-video)
```

## Bộ 4 trụ cột nội dung của kênh NOXH

| Trụ cột | Skill sử dụng | Nội dung chính |
| :--- | :--- | :--- |
| **1. Soi dự án & Vị trí** | `noxh-data-scout` + `noxh-project-video` | Vị trí thực tế, bán kính tiện ích, soi CĐT, giá duyệt/m², tiến độ, lịch nhận hồ sơ |
| **2. Kiến thức & Hồ sơ** | `video-ve-tay` | Điều kiện mua/thuê NOXH, hồ sơ cần gì, bài toán lương & vay ưu đãi |
| **3. Quy hoạch & So sánh khu vực** | `bds-map-video` | Bản đồ vệ tinh + Dark Vector Map, so sánh nhiều dự án NOXH trong cùng quận/tỉnh |
| **4. Tin nóng & Chính sách** | `social-video` | Gói tín dụng ưu đãi, Luật Nhà ở mới, biến động nguồn cung NOXH |

## Cài đặt nhanh

```bash
chmod +x install.sh
./install.sh
```
