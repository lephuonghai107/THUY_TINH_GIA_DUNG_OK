# Nguồn gốc dữ liệu trong repo

## Báo cáo gốc v7.0 (chủ sở hữu cung cấp 30/12/2026)

- Tên file gốc: `ASEANSC_BAO_CAO_NGANH_THUY_TINH_GIA_DUNG_v7_0_b4cq.pdf`
- 43 trang, ASEANSC Research, tháng 11/2026. SHA-256: `c971ea369404196e3cecd75042ae1b23b4f33106006a69e9b56cbe76020ae5cf`
- File PDF không commit vào repo (bản quyền ASEANSC ghi ở trang 43; repo chỉ giữ
  trích xuất chỉ tiêu kèm số trang để đối chiếu).
- Trích xuất từng trang: `sources/trich-xuat-v7/` (đọc trực tiếp ảnh trang,
  giữ nguyên số như in, điểm mờ ghi `[không chắc]`).
- Bảng chỉ tiêu hợp nhất: `data/chi-tieu-v7.csv` (493 dòng).

## Dữ liệu bổ sung

- `knowledge/05-du-lieu-hs7013-moi-nhat.md`: nghiên cứu HS7013 truy cập
  25/12/2026 (BACI release 202601, Comtrade 2025 các nước đã báo cáo,
  hải quan Trung Quốc qua nguồn thứ cấp, giá soda ash 16/12/2026).
- `knowledge/06-bo-sung-thue-chinh-sach-soda-ash-niem-yet.md`: bổ sung
  30/12/2026 (thuế HS7013, EU PPWR/EC 1935/2004, chính sách Việt Nam,
  soda ash, doanh nghiệp niêm yết), mỗi số kèm URL và độ tin cậy.
- `sources/bao-cao-ben-ngoai/` + `knowledge/07-bao-cao-ben-ngoai.md` +
  `data/danh-muc-bao-cao-ben-ngoai.csv`: 78 báo cáo/tài liệu hiệp hội,
  tổ chức quốc tế, phân tích thị trường và doanh nghiệp truy cập
  30/12/2026, mỗi số kèm URL/phạm vi/độ tin cậy; số qua nguồn thứ cấp
  hoặc snippet ghi rõ phải đối chiếu bản gốc trước phát hành.

## Thứ tự ưu tiên khi số lệch nhau

1. Chỉ đạo/sửa lỗi trực tiếp của chủ sở hữu (xem `AGENTS.md`).
2. Nguồn gốc cùng hệ, cùng năm, cùng phạm vi (BACI cho thương mại HS7013).
3. Số in trong v7.0 kèm trang — giữ nguyên để đối chiếu, không tự hợp nhất.
4. Ước tính hãng nghiên cứu thương mại — chỉ tham khảo, ghi rõ hãng/phạm vi.
