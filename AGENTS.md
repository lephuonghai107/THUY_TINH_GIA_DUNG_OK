# AGENTS.md — quy tắc làm việc với repo thủy tinh gia dụng

Repo này là **gói tri thức ngành** thủy tinh gia dụng Việt Nam – Trung
Quốc – thế giới. Khi được giao phân tích ngành/doanh nghiệp thủy tinh gia
dụng, đọc `README.md`, file này và `docs/xung-dot-so-lieu.md` trước khi
viết; tra `data/chi-tieu-v7.csv` và `knowledge/` trước khi tìm ngoài —
**dữ liệu đã có thì sử dụng lại, chỉ bổ sung phần thiếu** (chốt 30/12/2026).

## Cổng dữ liệu — bắt buộc

1. **Không bịa số liệu.** Mọi con số phải có nguồn, kỳ, phạm vi và đơn vị.
   Số không chắc ghi `[không chắc]` và bị chặn khỏi ấn phẩm phát hành.
2. **Một hệ cho thương mại HS7013:** CEPII BACI release 202601 cho chuỗi
   2017–2024 và cơ cấu 2024 (toàn cầu 10,04 tỷ USD; Trung Quốc 4,95 tỷ,
   49,3%; top 3 khoảng 61,5%; Việt Nam xuất 34,4 / nhập 212,1 / chênh lệch
   cùng hệ 177,7 triệu USD; Trung Quốc 83,7% nhập khẩu Việt Nam). Hệ cũ
   4.700 triệu/46,8%/58,6%/30,8/181,3 chỉ còn giá trị đối chiếu trong sổ
   xung đột, không đưa lên slide/báo cáo mới. Số 2025 của UN Comtrade là
   các nước đã báo cáo trực tiếp, chưa đủ bao phủ: không nối liền mạch với
   BACI, không tính tăng trưởng 2025/2024 từ hai hệ.
3. **Tỷ trọng chỉ tính khi cùng năm, cùng phạm vi, cùng mẫu số.** Không
   trộn HS7013 với glass tableware, daily-use glass, thị trường nội địa
   Trung Quốc, BMI Việt Nam hay toàn bộ thủy tinh và sản phẩm thủy tinh
   (Chương 70) như cùng một thước đo; khác phạm vi phải ghi rõ cạnh số.
4. **Phân biệt thực tế / ước tính / dự báo** trong cả chữ và hình; dự báo
   hãng nghiên cứu ghi tên hãng, phạm vi, năm gốc và CAGR đúng kỳ của hãng.
5. **Công suất không phải sản lượng:** 219 triệu sản phẩm/năm của Việt
   Tiệp là quy đổi công suất 600.000 sản phẩm/ngày × 365, không phải sản
   lượng bán. Lò thiết kế / khả dụng / vận hành thực tế ghi riêng; số
   tấn/ngày của Việt Tiệp còn xung đột (80/120 so với khoảng 100), phải
   xác nhận với doanh nghiệp trước phát hành.

## Sửa lỗi của chủ sở hữu — không quay lại

- Cẩm Đạt và Trường Vinh đã đóng cửa; Việt Tiệp là nhà sản xuất quy mô còn
  lại. Glass Craft Vietnam là thủ công ngách thổi lọ hoa bằng miệng;
  Glass Vico, Warm Home, Gò Vấp, Hùng Ký chủ yếu phân phối. Phân phối
  không đồng nghĩa sản xuất.
- 99% là tỷ lệ đạt chuẩn **tối đa của khuôn nến**; 80% cullet là **tối đa
  của cốc nến Việt Tiệp**. Không khái quát thành tỷ lệ chung của ngành
  hay doanh nghiệp.
- Mạng lưới 60+ nhà phân phối / 700+ điểm bán là quy mô điển hình của
  doanh nghiệp dẫn đầu trong mẫu, không phải của riêng Việt Tiệp.
- Thị trường Việt Nam 285 → 403 triệu USD là 2025E–2032F, CAGR 5,1%;
  7.898 → 13.404 tỷ đồng là hệ BMI 2025E–2030F, CAGR 11,1%. Hai hệ khác
  phạm vi, không đặt cạnh nhau như một chuỗi.
- Không dùng tỷ trọng xuất khẩu Việt Tiệp ">3,2%" (đã loại vì không chứng
  minh được cùng năm/cùng phạm vi).
- Bản đồ Việt Nam phải có quần đảo Hoàng Sa và quần đảo Trường Sa.

## Viết và trình bày

- Tiếng Việt, giọng chuyên viên phân tích: kết luận có số ở đầu, chuỗi
  hiện tượng → nguyên nhân → số liệu → hệ quả → ngưỡng theo dõi; số liệu
  trong phần lớn câu; rủi ro ở phần riêng kèm ngưỡng kích hoạt.
- Mỗi slide lồng ghép Thế giới – Trung Quốc – Việt Nam – Việt Tiệp khi
  chủ đề cho phép; tiêu đề nêu kết luận kèm cơ sở số, không nêu câu hỏi
  hay nhãn chủ đề.
- Không nêu tên công ty chứng khoán khác làm nguồn trên slide. Không đưa
  ghi chú nội bộ, trạng thái duyệt hay bảng lỗi vào ấn phẩm.
- Thuế HS7013 không bảo hộ nhà sản xuất Việt Nam trước hàng Trung Quốc có
  C/O ACFTA hợp lệ (0% phần lớn dòng) — luận điểm cạnh tranh phải dựa trên
  chi phí, kênh và sản phẩm, không dựa trên thuế. Chi tiết:
  `knowledge/06-bo-sung-thue-chinh-sach-soda-ash-niem-yet.md`.

## Cập nhật repo

- Số mới thêm dòng mới trong CSV/knowledge kèm nguồn + ngày truy cập;
  không ghi đè lịch sử. Số bị thay thế ghi vào `docs/xung-dot-so-lieu.md`.
- Sau khi sửa CSV chạy `python scripts/kiem_tra_chi_tieu.py`.
- Không commit PDF gốc, credential, báo cáo tài chính nội bộ chưa công bố
  hay thông tin cá nhân.
