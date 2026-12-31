# Thủy tinh gia dụng — Việt Nam, Trung Quốc và thế giới

Repo tổng hợp thông tin và chỉ tiêu ngành thủy tinh gia dụng theo bốn tầng
**Thế giới – Trung Quốc – Việt Nam – Việt Tiệp**, nạp từ báo cáo ASEANSC
Research v7.0 (43 trang, tháng 11/2026, chủ sở hữu cung cấp 30/12/2026) và
bổ sung từ nguồn gốc. Dùng làm gói tri thức đầu vào khi phân tích ngành,
doanh nghiệp và xây dựng báo cáo: đọc repo này trước, chỉ tìm thêm phần
chưa có (dữ liệu đã có thì sử dụng lại, không tải/tìm lại).

## Bức tranh chốt trong một đoạn

Xuất khẩu HS7013 toàn cầu đạt 10,04 tỷ USD năm 2024 theo CEPII BACI
release 202601, CAGR khoảng 2,95%/năm giai đoạn 2017–2024; Trung Quốc
chiếm 49,3%, ba nước dẫn đầu khoảng 61,5%. Việt Nam xuất khẩu 34,4 triệu
USD và nhập khẩu 212,1 triệu USD cùng hệ BACI năm 2024, trong đó Trung
Quốc cung cấp 83,7% nhập khẩu — khoảng trống thay thế nhập khẩu là luận
điểm trung tâm, nhưng phải chứng minh bằng đơn hàng, giá bán và biên lợi
nhuận thực tế chứ không suy ra từ chênh lệch thương mại. Ngành Trung Quốc
năm 2025 co lại về sản lượng (21,82 triệu tấn, −7,17%) và doanh thu
(103,72 tỷ NDT, −8,64%) trong khi lợi nhuận tăng 7,22% lên 4,48 tỷ NDT và
28,6% doanh nghiệp thua lỗ: áp lực dư cung và giá vẫn là biến số chi phối
cạnh tranh tại Việt Nam. Việt Tiệp (Lotus Glass) là nhà sản xuất quy mô
còn lại của Việt Nam sau khi Cẩm Đạt và Trường Vinh đóng cửa, xuất khẩu
hơn 30 quốc gia, kênh đại lý + xuất khẩu khoảng 85% doanh thu.

## Cấu trúc

| Thư mục/file | Nội dung |
|---|---|
| `AGENTS.md` | Quy tắc bắt buộc: không bịa số, một hệ BACI, sửa lỗi không quay lại, cổng dữ liệu |
| `knowledge/01-the-gioi.md` | Thương mại HS7013, thị trường, doanh nghiệp thế giới, ma trận cạnh tranh |
| `knowledge/02-trung-quoc.md` | Quy mô, dư cung 2025, lợi thế chi phí, 8 doanh nghiệp, cụm Qixian |
| `knowledge/03-viet-nam.md` | Vị thế, thị trường BMI, xuất nhập khẩu, Porter, SWOT, chính sách, bản đồ doanh nghiệp |
| `knowledge/04-viet-tiep-va-chuoi-gia-tri.md` | Việt Tiệp và kinh tế chuỗi giá trị: nguyên liệu, cullet, lò, khuôn, thành phẩm, tồn kho, kênh |
| `knowledge/05-du-lieu-hs7013-moi-nhat.md` | HS7013 cập nhật 25/12/2026: BACI/Comtrade/hải quan Trung Quốc, giá soda ash, số chưa có |
| `knowledge/06-bo-sung-thue-chinh-sach-soda-ash-niem-yet.md` | Bổ sung 30/12/2026: thuế HS7013, EU PPWR, chính sách Việt Nam, soda ash, niêm yết |
| `knowledge/07-bao-cao-ben-ngoai.md` | Báo cáo bên ngoài nạp 30/12/2026: hiệp hội châu Âu/châu Á, tổ chức quốc tế, phân tích thị trường, BCTN doanh nghiệp, Mỹ/Trung Đông/thương mại |
| `data/chi-tieu-v7.csv` | 493 chỉ tiêu trích từ v7.0: trang, phạm vi, giá trị như in, đơn vị, kỳ, nguồn trên trang, độ tin cậy |
| `knowledge/08-bao-cao-ben-ngoai-dot-2.md` | Đợt 2: phân tích CTCK doanh nghiệp, nguyên liệu soda ash/cát, thương mại HS7013 chi tiết, kênh/phí sàn, công nghệ/tiêu chuẩn |
| `knowledge/09-thi-phan-thi-truong-viet-nam.md` | Bức tranh thị phần VN ba lớp: nhập khẩu theo xuất xứ, doanh nghiệp Trung Quốc, doanh nghiệp nội địa, độ nhạy mẫu số |
| `data/danh-muc-bao-cao-ben-ngoai.csv` | 181 báo cáo/tài liệu bên ngoài (đợt 1: 78, đợt 2: 103): nhóm, tổ chức, báo cáo, năm, URL, phạm vi, truy cập mở/paywall |
| `docs/pham-vi-va-phuong-phap.md` | Định nghĩa phạm vi HS7013/daily-use/tableware/toàn ngành thủy tinh, cách tính tỷ trọng |
| `docs/xung-dot-so-lieu.md` | Sổ xung đột: các hệ số lệch nhau trong v7.0 và hệ nào được dùng |
| `docs/lo-hong-du-lieu.md` | Số còn thiếu để đạt chuẩn phát hành và nguồn cần lấy tiếp |
| `sources/` | Nguồn gốc, SHA-256 file gốc, trích xuất từng trang |
| `scripts/kiem_tra_chi_tieu.py` | Kiểm tra CSV: đủ cột, không trùng khóa, cờ `[không chắc]` |
| `prompts/phan-tich-nganh.md` | Prompt mẫu giao việc phân tích ngành từ repo này |

## Cách dùng

1. Đọc `AGENTS.md`, rồi `docs/xung-dot-so-lieu.md` trước khi trích bất kỳ
   số thương mại HS7013 nào.
2. Tra chỉ tiêu trong `data/chi-tieu-v7.csv` theo phạm vi/kỳ; số cần dùng
   cho phát hành phải đối chiếu lại trang gốc trong `sources/trich-xuat-v7/`.
3. Cập nhật số mới: thêm dòng mới kèm nguồn + ngày truy cập, không ghi đè
   số cũ; số bị thay thế chuyển vào sổ xung đột với lý do.
4. Chạy `python scripts/kiem_tra_chi_tieu.py` sau mỗi lần sửa CSV.

Repo không chứa file PDF gốc, credential, dữ liệu tài chính nội bộ chưa
công bố của doanh nghiệp hay thông tin cá nhân. Số liệu thực địa chưa kiểm
chứng được ghi rõ trạng thái, không dùng như số đã xác nhận.
