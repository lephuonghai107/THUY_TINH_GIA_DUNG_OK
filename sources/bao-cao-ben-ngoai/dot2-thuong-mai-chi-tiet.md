# Đợt 2 — Thương mại HS7013 chi tiết: Eurostat Comext, USITC DataWeb, WITS, ITC Trade Map, hải quan Nhật/Hàn

Ngày truy cập: **30/12/2026**. Phạm vi: chi tiết phân nhóm/đối tác chưa có trong `knowledge/05-du-lieu-hs7013-moi-nhat.md` và `knowledge/07-bao-cao-ben-ngoai.md` của repo `THUY_TINH_GIA_DUNG_OK`.

## Nguyên tắc dùng số

- **Không lặp lại** các số BACI/Comtrade HS7013 toàn mã đã chốt ở knowledge 05/07. File này chỉ bổ sung: (i) phân nhóm 7013.49/7013.99 và đối tác Việt Nam/Trung Quốc tại EU; (ii) dòng HTS hẹp tại Mỹ; (iii) đầu mối truy vấn gốc và trạng thái mở/paywall; (iv) phân nhóm cũ 701329/701339 tại Nhật/Hàn qua WITS.
- **Không nối hệ:** số Comext 12 tháng gần nhất (EUR, provisional), số Comtrade/WITS theo năm (USD), số Census/DataWeb (USD, customs value) và BACI là các hệ khác nhau về định giá, thời điểm ghi nhận, sửa đổi và bao phủ. Không tính tăng trưởng hay thị phần chéo hệ.
- Tỷ trọng chỉ tính khi cùng nguồn, cùng kỳ, cùng mẫu số. Giá đơn vị = kim ngạch ÷ lượng trong cùng một bảng; ghi rõ khi là phép tính của người trích xuất.
- Số qua nguồn thứ cấp gắn nhãn **[thứ cấp]** và không dùng làm số phát hành cho đến khi đối chiếu truy vấn gốc.
- Mã 701329/701339 là phân nhóm theo danh mục HS cũ trong WITS (HS 1988/92, H0); không cộng trực tiếp thành HS7013 hiện hành và không so với 7013.49/7013.99 nếu chưa có bảng chuyển đổi.

## 1. Danh mục nguồn và truy vấn

| Nguồn | Truy vấn/báo cáo | Năm | URL | Phạm vi | Mở/paywall |
|---|---|---|---|---|---|
| Eurostat — tài liệu API Comext | Hướng dẫn API Comext; dataset DS-059322 (EU trade since 2002 by HS2-4-6 and CN8), DS-059332 (Extra-EU imports since 2010 by partner, HS2-4-6/CN8); API base `https://ec.europa.eu/eurostat/api/comext/dissemination` | Tài liệu hiện hành, truy cập 30/12/2026 | https://ec.europa.eu/eurostat/web/user-guides/data-browser/api-data-access/api-getting-started/comext-database | Đầu mối truy vấn gốc EU nhập khẩu theo reporter/partner/product/flow/indicator/time; không tải toàn bộ dataset không lọc vì quá lớn | Mở, miễn phí; cần lọc tham số |
| Eurostat Easy Comext | Cổng truy vấn Comext trực tuyến | Hiện hành | https://ec.europa.eu/eurostat/comext/newxtweb/ | Truy vấn gốc HS/CN8, đối tác, kỳ tháng/năm | Mở, miễn phí |
| Tarifbase [thứ cấp, tổng hợp Eurostat Comext] | HS7013 toàn mã — EU nhập khẩu, 12 tháng gần nhất đến 08/2026 | 12 tháng đến 08/2026, provisional | https://tarifbase.com/en/hs-code/7013-glassware-of-a-kind-used/ | Kim ngạch, biến động, giá nhập bình quân EUR/kg | Mở; số thứ cấp |
| Tarifbase [thứ cấp, tổng hợp Eurostat Comext] | HS7013.99 (CN 70139900) — EU nhập khẩu theo nhà cung cấp | 12 tháng đến 08/2026, provisional | https://tarifbase.com/en/eu-tariff/70139900-glassware-of-a-kind-used | Tổng EU, Trung Quốc, Việt Nam: kim ngạch, thị phần, biến động, giá bình quân | Mở; số thứ cấp |
| Tarifbase [thứ cấp, tổng hợp Eurostat Comext] | HS7013.49 (CN 70134999/70134991) — EU nhập khẩu theo nhà cung cấp | 12 tháng đến 08/2026, provisional | https://tarifbase.com/en/eu-tariff/70134999-glassware-of-a-kind-used | Tổng EU, Trung Quốc; Việt Nam không nằm trong top 8 hiển thị | Mở; số thứ cấp |
| USITC DataWeb | Cổng truy vấn thương mại và thuế Mỹ; giới thiệu chính thức của USITC | Dữ liệu đến 10/2026 theo trang DataWeb tại thời điểm truy cập | https://www.usitc.gov/applications/dataweb/about | Đầu mối gốc: imports for consumption/general imports theo HTS đến 10 số, đối tác, giá trị, lượng; lưu truy vấn cần tài khoản Login.gov | Mở, miễn phí; truy vấn tương tác, chưa trích được bảng HS7013–Việt Nam trong lượt này |
| CheckDutyRates [thứ cấp, ghi nguồn UN Comtrade] | HS7013.99 — Mỹ nhập khẩu theo đối tác | 2025 | https://checkdutyrates.com/hs/701399 | Tổng Mỹ, Trung Quốc, Việt Nam | Mở; số thứ cấp, hệ Comtrade |
| Fromerica [thứ cấp] | HTS 7013.42.30.00 — Mỹ nhập khẩu và thuế theo xuất xứ | 2025 | https://www.fromerica.com/tariffs/7013.42.30.00 | Một dòng HTS hẹp: kim ngạch, thị phần, thuế cơ sở + phụ thu | Mở; số thứ cấp |
| HTS Hero [thứ cấp, ghi nguồn U.S. Census Bureau] | HTS 7013.91.20.00 — Mỹ nhập khẩu general imports | 2025 | https://htshero.com/hts/7013.91.20.00 | Một dòng HTS rất hẹp; không đại diện HS7013 | Mở; số thứ cấp |
| TariffLens [thứ cấp] | HTS 7013.49.20 xuất xứ Việt Nam — cấu phần thuế Mỹ | 2026; trang ghi kiểm chứng 08/12/2026 | https://www.tarifflens.ai/hts/7013.49.20/from/vietnam | Thuế cơ sở Column 1 General + Chapter 99/Section 301 cho một dòng HTS | Mở; số thứ cấp, phải đối chiếu HTSUS/Federal Register |
| WITS TRAINS — thuế Việt Nam áp với Trung Quốc | MFN tariff và applied tariff (UNCTAD TRAINS) | Năm hiển thị theo trang; tải biểu đầy đủ cần đăng nhập | https://wits.worldbank.org/tariff/trains/en/country/VNM/partner/CHN/product/all | Đầu mối thuế MFN/applied theo sản phẩm; applied gồm ưu đãi nếu có | Trang tóm tắt mở; tải toàn bộ biểu thuế/raw data cần đăng nhập |
| WITS TRAINS — thuế Trung Quốc áp với Việt Nam | MFN tariff và applied tariff (UNCTAD TRAINS) | 2018 ở URL đã đọc | https://wits.worldbank.org/tariff/trains/en/country/CHN/year/2018/partner/VNM/product/all/pagenumber/5/pageSize/200 | Đầu mối thuế phía Trung Quốc; không trích được dòng HS7013 trong lượt này | Trang mở; biểu đầy đủ cần đăng nhập |
| WTO Tariff & Trade Data | Cổng dữ liệu thuế bound/MFN applied/preferential và dòng thương mại HS6 | Hiện hành | https://www.wto.org/ENGLISH/TRATOP_E/tariffs_e/tariff_data_e.htm | Đầu mối thay thế cho thuế suất khi WITS không trích được dòng | Mở |
| ITC Trade Map | Trang công khai tìm được: Nhật Bản xuất khẩu mọi sản phẩm theo đối tác (không phải Việt Nam–HS7013) | Năm mặc định của trang | https://www.trademap.org/en/goods/time-series/exports/c/392/c/000/p/ALL/byPartner/year/default/direct/values/USD/table | Chỉ xác nhận dạng URL/truy vấn công khai; không có số Việt Nam–HS7013 trong lượt này | Dữ liệu năm HS6 đăng ký miễn phí theo knowledge 07; chưa đọc được bảng cần thiết |
| WITS/Comtrade — Nhật Bản nhập 701329 | Nhật nhập khẩu mã 701329 (HS cũ) theo đối tác | 2024 | https://wits.worldbank.org/trade/comtrade/en/country/JPN/year/2024/tradeflow/Imports/partner/ALL/product/701329 | Thế giới và Việt Nam: kim ngạch, lượng kg | Mở; hệ Comtrade qua WITS |
| WITS/Comtrade — Nhật Bản nhập 701399 | Nhật nhập khẩu 701399 theo đối tác | 2022 (năm trang hiển thị) | https://wits.worldbank.org/trade/comtrade/en/country/JPN/year/2022/tradeflow/Imports/partner/ALL/product/701399 | Thế giới, Trung Quốc, Việt Nam: kim ngạch, lượng kg | Mở; hệ Comtrade qua WITS |
| Hải quan Nhật Bản — Trade Statistics of Japan | Cổng thống kê thương mại chính thức; ví dụ trang công bố tháng | 2024 ở URL ví dụ | https://www.customs.go.jp/toukei/shinbun/trade-st_e/2024/2024127e.html | Đầu mối gốc Nhật; chưa trích được bảng HS7013–Việt Nam | Mở; truy vấn theo mã/quốc gia |
| WITS/Comtrade — Hàn Quốc nhập 701339 | Hàn Quốc nhập khẩu mã 701339 (HS cũ) theo đối tác | 2024 | https://wits.worldbank.org/trade/comtrade/en/country/KOR/year/2024/tradeflow/Imports/partner/ALL/product/701339 | Thế giới và Việt Nam: kim ngạch, lượng kg | Mở; hệ Comtrade qua WITS |
| WITS/Comtrade — Hàn Quốc nhập 701399 | Hàn Quốc nhập khẩu 701399 theo đối tác | 2022 (năm trang hiển thị) | https://wits.worldbank.org/trade/comtrade/en/country/KOR/year/2022/tradeflow/Imports/partner/ALL/product/701399 | Thế giới và Việt Nam: kim ngạch, lượng kg | Mở; hệ Comtrade qua WITS |
| KOSIS/Korea Customs Service | Hướng dẫn chính thức: thống kê thương mại theo HS code và quốc gia do Korea Customs Service quản lý tại UNI-PASS | Hiện hành | https://kosis.kr/eng/bulletinBoard/qnaView.do?boardIdx=334985 | Đầu mối gốc Hàn Quốc: `https://unipass.customs.go.kr/ets/index_eng.do` theo trang KOSIS; chưa trích được bảng HS7013–Việt Nam | Mở; truy vấn tương tác |

## 2. Chỉ tiêu chi tiết

### 2.1. EU — Eurostat Comext qua Tarifbase [thứ cấp]

Kỳ: **12 tháng gần nhất đến 08/2026, provisional**. Đơn vị EUR. Đây là hệ Comext, không nối với BACI 2024 hay Comtrade 2025. Lưu ý chống lặp: knowledge 07 đã ghi EU nhập 7013.49 khoảng €325 triệu và Trung Quốc 84,2%; phần mới ở đây là giá bình quân, biến động, HS7013 toàn mã và 7013.99/Việt Nam.

| Chỉ tiêu | Kim ngạch | Lượng | Giá đơn vị | Thị phần trong EU | Biến động so với 12 tháng trước | Độ tin cậy |
|---|---:|---:|---:|---:|---:|---|
| EU nhập HS7013 toàn mã | khoảng €1,1 tỷ | Không đọc được | €2,30/kg (giá nhập bình quân trang hiển thị) | 100% (mẫu số EU) | −8,6% | Trung bình–thấp: thứ cấp, provisional, làm tròn €1,1 tỷ |
| EU nhập HS7013.99 | €310,1 triệu | Không đọc được | €2,98/kg | 100% | −14,1% | Trung bình: thứ cấp tổng hợp Comext |
| EU nhập HS7013.99 từ Trung Quốc | €220,8 triệu | Không đọc được | Không tách theo đối tác | 71,2% | −16,4% | Trung bình: thứ cấp |
| EU nhập HS7013.99 từ Việt Nam | €6,2 triệu | Không đọc được | Không tách theo đối tác | 2,0% | +28,9% | Trung bình–thấp: thứ cấp, nền nhỏ nên % tăng nhạy |
| EU nhập HS7013.49 | €325 triệu | Không đọc được | €1,88/kg | 100% | −8,0% | Trung bình: thứ cấp; tổng và thị phần Trung Quốc đã có ở knowledge 07 |
| EU nhập HS7013.49 từ Trung Quốc | €273,8 triệu | Không đọc được | Không tách theo đối tác | 84,2% | −5,4% | Trung bình: thứ cấp |
| EU nhập HS7013.49 từ Việt Nam | Không hiển thị trong top 8 nhà cung cấp | Không đọc được | Không suy ra | Không suy ra | Không suy ra | Không kết luận bằng 0; cần truy vấn Comext gốc theo partner VN |

Thuế EU hiển thị trên cùng nguồn thứ cấp: MFN HS7013 **11%**; thỏa thuận EU–Việt Nam cho 7013.99 hiển thị **Free**. Điểm này **chưa khóa** vì knowledge 06 đang ghi EVFTA khoảng 4,3% năm 2026 → 0% từ 2027 theo nguồn thứ cấp khác. Trước khi báo giá phải đối chiếu TARIC và biểu cam kết EVFTA theo mã CN 8 số và ngày hiệu lực; không dùng nhãn “Free” của trang thứ cấp làm căn cứ pháp lý.

Truy vấn gốc cần chạy để khóa số EU: Eurostat Comext DS-059332, reporter EU/EU27_2020, partner VN và CN, product 7013/701349/701399 (và CN8 tương ứng), flow imports, indicators VALUE_EUR và QUANTITY_IN_100KG, kỳ 2024, 2025 và 12 tháng đến tháng mới nhất. Chỉ ghi số khi đọc được response gốc.

### 2.2. Mỹ — chưa có bảng DataWeb gốc; số thứ cấp theo dòng hẹp

USITC DataWeb là nguồn gốc cần dùng (thống kê chính thức của U.S. Department of Commerce/Census Bureau, truy vấn theo HTS, đối tác, giá trị và lượng). Trong lượt này **chưa trích được** bảng DataWeb cho HS7013 từ Việt Nam, nên không có kim ngạch/lượng/giá đơn vị gốc của Mỹ trong file này. Các số dưới đây chỉ là đầu mối kiểm chứng, không thay DataWeb.

| Chỉ tiêu | Kim ngạch | Lượng | Giá đơn vị USD/kg | Thị phần | Thuế hiển thị | Độ tin cậy |
|---|---:|---:|---:|---:|---|---|
| Mỹ nhập HS7013.99, 2025 [thứ cấp, ghi nguồn UN Comtrade] | 525,6 triệu USD | Không đọc được | Không tính được | 100% | — | Thấp–trung bình: Comtrade qua thứ cấp, không phải DataWeb |
| Mỹ nhập HS7013.99 từ Trung Quốc, 2025 [thứ cấp] | 344,3 triệu USD | Không đọc được | Không tính được | 65,5% (phép tính 344,3 ÷ 525,6) | — | Thấp–trung bình |
| Mỹ nhập HS7013.99 từ Việt Nam, 2025 [thứ cấp] | 16,9 triệu USD | Không đọc được | Không tính được | 3,2% (phép tính 16,9 ÷ 525,6) | — | Thấp–trung bình; cần DataWeb khóa lại |
| Mỹ nhập HTS 7013.42.30.00, 2025 [thứ cấp] | 7,5 triệu USD | Không đọc được | Không tính được | Trung Quốc 90,4%; Việt Nam 3,7%; Séc 1,9% | Thuế cơ sở 11,3% + phụ thu Section 301/note 52 12,5% cho cả Trung Quốc và Việt Nam theo trang | Thấp: một dòng HTS hẹp, thuế cần đối chiếu HTSUS |
| Mỹ nhập HTS 7013.91.20.00, 2025 [thứ cấp, ghi nguồn Census] | khoảng 1 triệu USD; từ Việt Nam 4 nghìn USD | Không đọc được | Không tính được | Việt Nam khoảng 0,4% nếu mẫu số đúng 1 triệu USD — không dùng vì mẫu số làm tròn | Tổng hiển thị 26,5% = cơ sở 14% + 12,5% | Thấp: dòng rất hẹp, không đại diện HS7013 |
| Thuế Mỹ HTS 7013.49.20 xuất xứ Việt Nam, 2026 [thứ cấp] | — | — | — | — | Cơ sở Column 1 General 22,5% + Chapter 99 9903.05.84 cộng 12,5% = 35%; trang ghi hiệu lực phụ thu 24/07/2026 và kiểm chứng 08/12/2026 | Trung bình–thấp: cấu phần rõ nhưng vẫn thứ cấp; khóa bằng HTSUS/CBP/Federal Register theo ngày nhập |

Một trang thứ cấp khác ghi ví dụ HTS 7013.99.90: cơ sở 7,2%, Việt Nam cộng 12,5% thành 19,7%, Trung Quốc cộng 7,5% + 12,5% thành 27,2%. Chưa đưa vào bảng chỉ tiêu chính vì chưa đối chiếu HTSUS/Federal Register và mã 7013.99.90 là dòng hẹp.

Không dùng số vận đơn/bill of lading (Volza, Zauba) làm kim ngạch chính thức; các trang đó chỉ cho thấy có dòng hàng nhưng bao phủ và định giá không tương đương thống kê hải quan.

Truy vấn gốc cần chạy: DataWeb — Imports for Consumption (và đối chiếu General Imports), HTS 7013 và các phân nhóm 7013.41/7013.42/7013.49/7013.91/7013.99, partner Vietnam và China, kỳ 2023–2025 và năm đến tháng mới nhất 2026, measures customs value và quantity; ghi rõ đơn vị lượng theo từng dòng HTS vì không phải dòng nào cũng báo kg.

### 2.3. WITS thuế suất và ITC Trade Map

- **WITS TRAINS:** trang công khai xác nhận dữ liệu MFN/applied tariff từ UNCTAD TRAINS; applied tariff gồm ưu đãi khi có; ô trống có thể do không báo cáo hoặc thuế đặc thù không quy đổi được sang tương đương thuế quan (AVE) theo phương pháp UNCTAD. Tải toàn bộ biểu thuế/raw data và xem preferential beneficiaries cần đăng nhập WITS. Trong lượt này **chưa trích được bảng thuế HS7013** cho các cặp Việt Nam–Trung Quốc, EU–Việt Nam, Mỹ–Việt Nam, Nhật–Việt Nam, Hàn–Việt Nam từ WITS; không suy thuế suất từ trang tóm tắt.
- Thuế đã có ở knowledge 06 (MFN/ACFTA/ATIGA/EVFTA vào Việt Nam; EU MFN) không lặp lại tại đây. Điểm mới cần khóa là chênh lệch nhãn EVFTA “Free” trên Tarifbase so với lộ trình khoảng 4,3% năm 2026 → 0% từ 2027 ở knowledge 06, và phụ thu Mỹ 12,5% theo Chapter 99/note 52 trên các dòng HTS hẹp.
- **ITC Trade Map:** chưa đọc được bảng Việt Nam–HS7013 công khai trong lượt này. Trang công khai tìm được là Nhật Bản xuất khẩu mọi sản phẩm, chỉ dùng để xác nhận dạng truy vấn. Không ghi số Trade Map khi chưa mở được bảng đúng reporter/partner/product.

### 2.4. Nhật Bản — WITS/Comtrade phân nhóm; chưa có bảng hải quan gốc

Hệ: WITS trình bày dữ liệu Comtrade; mã 701329 theo HS cũ. Giá đơn vị và thị phần dưới đây là phép tính từ kim ngạch/lượng cùng bảng.

| Chỉ tiêu | Kim ngạch | Lượng | Giá đơn vị USD/kg | Thị phần giá trị | Độ tin cậy |
|---|---:|---:|---:|---:|---|
| Nhật nhập 701329 từ thế giới, 2024 | 44,04063 triệu USD | 6.572.010 kg | 6,70 | 100% | Trung bình: WITS/Comtrade, mã HS cũ |
| Nhật nhập 701329 từ Việt Nam, 2024 | 0,76247 triệu USD | 105.050 kg | 7,26 | 1,73% | Trung bình: nền nhỏ; giá đơn vị cao hơn bình quân thế giới trong cùng bảng |
| Nhật nhập 701399 từ thế giới, 2022 | 51,49610 triệu USD | 10.090.200 kg | 5,10 | 100% | Trung bình–thấp: năm 2022, WITS/Comtrade |
| Nhật nhập 701399 từ Trung Quốc, 2022 | 31,29784 triệu USD | 6.510.820 kg | 4,81 | 60,8% | Trung bình–thấp |
| Nhật nhập 701399 từ Việt Nam, 2022 | 1,12745 triệu USD | 52.581 kg | 21,44 | 2,19% | Thấp–trung bình: giá đơn vị rất cao so với bình quân, có thể do cơ cấu sản phẩm giá trị cao/mẫu nhỏ; không suy giá bán Việt Tiệp |

Chưa trích được bảng Trade Statistics of Japan gốc cho HS7013/7013.49/7013.99 từ Việt Nam. Khi khóa số Nhật phải truy vấn theo mã HS Nhật 9 số, quốc gia xuất xứ Việt Nam, kỳ năm/tháng, và ghi rõ CIF/FOB theo thống kê Nhật.

### 2.5. Hàn Quốc — WITS/Comtrade phân nhóm; chưa có bảng hải quan gốc

| Chỉ tiêu | Kim ngạch | Lượng | Giá đơn vị USD/kg | Thị phần giá trị | Độ tin cậy |
|---|---:|---:|---:|---:|---|
| Hàn Quốc nhập 701339 từ thế giới, 2024 | 47,19392 triệu USD | 13.946.600 kg | 3,38 | 100% | Trung bình: WITS/Comtrade, mã HS cũ |
| Hàn Quốc nhập 701339 từ Việt Nam, 2024 | 1,50 nghìn USD | 1.925 kg | 0,78 | 0,003% | Thấp: giá đơn vị bất thường thấp, mẫu rất nhỏ; kiểm tra đơn vị/báo cáo trước khi dùng |
| Hàn Quốc nhập 701399 từ thế giới, 2022 | 31,03015 triệu USD | 7.585.280 kg | 4,09 | 100% | Trung bình–thấp: năm 2022 |
| Hàn Quốc nhập 701399 từ Việt Nam, 2022 | 17,83 nghìn USD | 1.953 kg | 9,13 | 0,057% | Thấp: mẫu rất nhỏ, giá đơn vị không đại diện |

Chưa trích được bảng Korea Customs Service/UNI-PASS gốc cho HS7013 từ Việt Nam. KOSIS xác nhận đầu mối chính thức là cổng thống kê thương mại của Korea Customs Service theo HS code và quốc gia; cần truy vấn HSK 10 số khi khóa số.

## 3. Phần chưa lấy được và truy vấn cần chạy tiếp

1. **Eurostat Comext gốc:** chưa có response gốc cho EU nhập 7013/7013.49/7013.99 từ VN/CN theo VALUE_EUR và QUANTITY_IN_100KG. Số EU hiện tại là thứ cấp qua Tarifbase, provisional, thiếu lượng theo đối tác.
2. **USITC DataWeb gốc:** chưa có bảng HS7013 từ Việt Nam. Số Mỹ hiện tại là thứ cấp theo Comtrade/Census/dòng HTS hẹp; thiếu lượng và giá đơn vị USD/kg đáng tin cậy.
3. **WITS thuế HS7013:** chưa trích được dòng thuế; biểu đầy đủ cần đăng nhập. Cần khóa bằng WITS sau đăng nhập hoặc WTO Tariff & Trade Data/TARIC/HTSUS theo mã 8–10 số.
4. **ITC Trade Map Việt Nam–HS7013:** chưa mở được bảng đúng phạm vi; không có số Trade Map trong file này.
5. **Hải quan Nhật/Hàn gốc:** chưa trích được bảng HS7013–Việt Nam; số hiện tại là WITS/Comtrade phân nhóm cũ hoặc năm 2022.

## 4. Hàm ý thận trọng cho Việt Tiệp

- EU 7013.99 là phân nhóm Việt Nam đã có hiện diện đo được qua số thứ cấp: khoảng €6,2 triệu, 2,0% thị phần EU, tăng 28,9% trên nền nhỏ; Trung Quốc vẫn giữ 71,2%. Ở 7013.49, Trung Quốc giữ 84,2% và Việt Nam không nằm trong top 8 hiển thị, nên cửa vào EU gần hơn ở 7013.99 so với 7013.49 nếu sản phẩm của Việt Tiệp thuộc đúng phân nhóm này — phải xác nhận phân loại CN8 trước khi kết luận.
- Giá nhập bình quân EU 7013.99 €2,98/kg cao hơn 7013.49 €1,88/kg trong cùng hệ thứ cấp; chênh lệch này phản ánh cơ cấu sản phẩm của toàn phân nhóm, không phải giá Việt Tiệp có thể đạt. Không quy đổi sang USD/kg nếu chưa ghi tỷ giá và ngày quy đổi.
- Mỹ có dòng Việt Nam ở 7013.99 và một số HTS hẹp, nhưng phụ thu 12,5% theo Chapter 99/note 52 xuất hiện nhất quán trên các trang thứ cấp đã đọc. Khi báo giá Mỹ phải khóa HTS 10 số, thuế cơ sở, Chapter 99 và ngày nhập; không dùng một thuế suất chung cho toàn HS7013.
- Nhật 701329 cho thấy Việt Nam có thị phần 1,73% và giá đơn vị 7,26 USD/kg trong hệ WITS/Comtrade 2024, nhưng mã HS cũ và cơ cấu sản phẩm chưa rõ nên chỉ là đầu mối thị trường, chưa phải bằng chứng giá. Hàn Quốc ở các phân nhóm đã đọc gần như chưa có hiện diện Việt Nam đo được; số 701339 giá đơn vị 0,78 USD/kg phải loại khỏi lập luận giá cho đến khi kiểm tra lại.
- Ưu tiên khóa số trước khi đưa vào báo cáo phát hành: Comext gốc EU theo VN/CN, DataWeb gốc Mỹ theo HTS/partner, TARIC/EVFTA theo CN8, HTSUS/Chapter 99 theo ngày nhập. Các số thứ cấp trong file này dùng để định hướng truy vấn, không dùng làm số chốt.
