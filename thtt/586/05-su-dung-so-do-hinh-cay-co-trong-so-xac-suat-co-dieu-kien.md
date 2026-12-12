---
layout: thtt_article
title: "Sử dụng sơ đồ hình cây có trọng số để giải bài toán xác suất có điều kiện"
slug: "su-dung-so-do-hinh-cay-co-trong-so-xac-suat-co-dieu-kien"
section: "Diễn đàn Dạy học Toán"
author: "Huỳnh Văn Minh (GV PTDTNT-THPT Sa Thầy, Quảng Ngãi)"
issue: 586
month: 4
year: 2026
magazine_pages: "17–21"
pages: "17–21"
lang: vi
permalink: /thtt/586/su-dung-so-do-hinh-cay-co-trong-so-xac-suat-co-dieu-kien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Trong sách giáo khoa môn Toán của bộ *Kết nối tri thức với cuộc sống*, việc vận dụng kết quả Sơ đồ hình cây (có trọng số) vào giải một số bài toán xác suất có điều kiện là một phát hiện khá thú vị. Nội dung dạng toán này khá mới đối với một số giáo viên và hầu hết các em học sinh đang dạy và học môn Toán theo Chương trình Giáo dục phổ thông năm 2018.

Trong cách giải này, việc đặt ẩn (kí hiệu biến cố) là quan trọng trong quá trình thực hiện. Từ yêu cầu đề bài, đặt ẩn cho các biến cố có trong đề bài. Cách đặt thường là biến cố sau các cụm từ: "biết"; "khi"; "với điều kiện"; "sao cho", ... là biến cố $B$, còn lại đặt là biến cố $A$.

Dưới đây là một số thí dụ minh hoạ cho nhận định mà tác giả đưa ra.

## 1. Dạng thức đánh giá II (Xác suất hợp / xác suất có điều kiện)

*Trong mỗi ý a), b), c), d) ở mỗi thí dụ, chọn đúng hoặc sai.*

**Thí dụ 1** *(Trích đề tham khảo của Bộ GD&ĐT, Kì thi TN THPT năm 2025).* *Trước khi đưa một sản phẩm ra thị trường, người ta đã phỏng vấn ngẫu nhiên $200$ khách hàng về sản phẩm đó. Kết quả thống kê như sau: có $105$ người trả lời "sẽ mua"; có $95$ người trả lời "không mua". Kinh nghiệm cho thấy tỉ lệ khách hàng thực sự sẽ mua sản phẩm tương ứng với những cách trả lời "sẽ mua" và "không mua" lần lượt là $70\%$ và $30\%$. Gọi $A$ là biến cố "Người được phỏng vấn thực sự sẽ mua sản phẩm"; $B$ là biến cố "Người được phỏng vấn trả lời sẽ mua sản phẩm".*

a) *Xác suất $P(B) = \dfrac{21}{40}$ và $P(\overline{B}) = \dfrac{19}{40}$.*

b) *Xác suất có điều kiện $P(A \mid B) = 0{,}3$.*

c) *Xác suất $P(A) = 0{,}51$.*

d) *Trong số những người được phỏng vấn thực sự sẽ mua sản phẩm có $70\%$ người đã trả lời "sẽ mua" khi được phỏng vấn (kết quả tính theo phần trăm được làm tròn đến hàng đơn vị).*

**Lời giải.** a) đúng; b) sai; c) đúng; d) sai.

*Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig01.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 1">
</figure>

*Bước 2:*

a) Xác suất: $P(B) = \dfrac{105}{200} = \dfrac{21}{40};\; P(\overline{B}) = 1 - P(B) = \dfrac{19}{40}$.

b) Ta có:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{70\% \cdot \dfrac{105}{200}}{\dfrac{105}{200}} = 0{,}7.$$

c) Có hai nhánh cây đi tới biến cố $A$, nên xác suất biến cố $A$ được xác định bằng tổng xác suất của biến cố $A$ ở nhánh (1) và nhánh (2). Vậy:

$$P(A) = \frac{105}{200} \cdot 70\% + \frac{95}{200} \cdot 30\% = 0{,}51.$$

d) Tổng số người thực sự sẽ mua sản phẩm là: $200 \cdot 0{,}51 = 102$ (người).

Tỉ lệ người thực sự mua sản phẩm đã trả lời "sẽ mua" khi được phỏng vấn và người thực sự mua sản phẩm nói chung là:

$$\frac{105 \cdot P(A \mid B)}{102} = \frac{105 \cdot 0{,}7}{102} \approx 72\%.$$

**Thí dụ 2** *(Trích đề kiểm tra cuối học kì 2 môn Toán 12 năm 2024–2025, Sở GD&ĐT Bắc Ninh).* *Một hộp có chứa $5$ quả cầu màu xanh và $6$ quả cầu màu đỏ. Bạn Bắc lấy ngẫu nhiên một quả cầu bất kì trong hộp đó (không trả lại). Sau đó bạn Ninh lấy ngẫu nhiên một quả cầu bất kì trong số những quả cầu còn lại trong hộp.*

a) *Tổng số quả cầu trong hộp ban đầu là $11$ quả.*

b) *Xác suất để bạn Bắc lấy được quả cầu màu xanh là $\dfrac{5}{11}$.*

c) *Nếu bạn Bắc lấy được quả cầu màu xanh thì xác suất để bạn Ninh lấy được quả cầu màu đỏ là $\dfrac{6}{11}$.*

d) *Xác suất để bạn Bắc lấy được quả cầu màu xanh và bạn Ninh lấy được quả cầu màu đỏ là $\dfrac{3}{11}$.*

**Lời giải.** a) đúng; b) đúng; c) sai; d) đúng.

*Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig02.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 2">
</figure>

*Bước 2:* Gọi $B$ là biến cố: "Bắc lấy được quả cầu màu xanh" và $A$ là biến cố: "Ninh lấy được quả cầu màu đỏ".

a) Tổng số quả cầu bằng: $5 + 6 = 11$ (quả).

b) Suy ra $P(B) = \dfrac{5}{11}$.

c) Xác suất cần tính là xác suất của biến cố $A$ có điều kiện biến cố $B$ đã xảy ra. Ta tính $P(A \mid B)$.

Ta có: $P(A \cap B) = \dfrac{5}{11} \cdot \dfrac{6}{10} = \dfrac{3}{11}$. Vậy:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{\dfrac{3}{11}}{\dfrac{5}{11}} = \frac{3}{5}.$$

d) Biến cố: "Bạn Bắc lấy được quả cầu màu xanh và bạn Ninh lấy được quả cầu màu đỏ" là $AB$, tương ứng với nhánh (2) của sơ đồ hình cây. Theo công thức nhân xác suất ta có:

$$P(BA) = P(B) \cdot P(A \mid B) = \frac{5}{11} \cdot \frac{3}{5} = \frac{3}{11}.$$

**Thí dụ 3** *(Trích đề thi thử TN THPT năm 2025 môn Toán đợt 2, Sở GD&ĐT Thái Nguyên).* *Có $10$ hộp bi trong đó có $4$ hộp bi loại I và $6$ hộp bi loại II, các viên bi có cùng kích thước và khối lượng. Mỗi hộp bi loại I có $3$ bi trắng và $5$ bi đỏ, mỗi hộp bi loại II có $6$ bi trắng và $2$ bi đỏ. Bạn Việt lấy ngẫu nhiên một hộp bi rồi từ hộp đó lấy ra ngẫu nhiên một viên bi.*

a) *Xác suất để bạn Việt lấy được hộp bi loại I bằng $\dfrac{2}{5}$.*

b) *Biết rằng bạn Việt lấy được hộp bi loại I, xác suất để viên bi lấy ra có màu trắng bằng $\dfrac{3}{5}$.*

c) *Xác suất để bạn Việt lấy được viên bi màu trắng bằng $\dfrac{3}{5}$.*

d) *Khi bạn Việt lấy được một viên bi màu trắng thì xác suất để viên bi đó được lấy ra từ hộp bi loại I bằng $\dfrac{1}{3}$.*

**Lời giải.** a) đúng; b) sai; c) đúng; d) sai.

*Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig03.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 3">
</figure>

*Bước 2:* Gọi $B$ là biến cố: "Bạn Việt lấy được bi màu trắng" và $A$ là biến cố: "Bạn Việt lấy được hộp bi loại I".

a) $P(A) = \dfrac{4}{10} = \dfrac{2}{5}$.

b) Xác suất cần tính là xác suất của biến cố $B$ với điều kiện $A$ đã xảy ra. Do đó ta có: $P(B \mid A) = \dfrac{3}{8}$.

c) Có hai nhánh cây (nhánh (1) và nhánh (2)) đi đến $B$ nên theo công thức xác suất toàn phần ta có:

$$P(B) = \frac{4}{10} \cdot \frac{3}{8} + \frac{6}{10} \cdot \frac{6}{8} = \frac{3}{5}.$$

d) Xác suất cần tính là xác suất có điều kiện ngược, nghĩa là tính xác suất của biến cố $A$ với điều kiện $B$ đã xảy ra. Do đó ta cần tính $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$.

Ta có: $P(B) = \dfrac{3}{5};\; P(A \cap B) = \dfrac{4}{10} \cdot \dfrac{3}{8} = \dfrac{3}{20}$. Suy ra:

$$P(A \mid B) = \frac{\dfrac{3}{20}}{\dfrac{3}{5}} = \frac{1}{4}.$$

**Thí dụ 4** *(Trích dẫn đề cuối kì 2 môn Toán 12 năm 2024–2025, Trường THPT Chế Lan Viên, Quảng Trị).* *Một lớp học có $40$ học sinh, trong đó có $27$ học sinh nam và $13$ học sinh nữ. Thống kê điểm kiểm tra cuối học kì I, lớp có $18$ em đạt điểm trung bình trở lên, trong đó có $8$ học sinh nam và $10$ học sinh nữ. Chọn ngẫu nhiên $1$ học sinh trong lớp.*

a) *Xác suất học sinh được chọn là học sinh nam bằng $0{,}675$.*

b) *Xác suất học sinh được chọn là học sinh nữ bằng $0{,}315$.*

c) *Xác suất học sinh được chọn là học sinh nam và đạt điểm trung bình trở lên bằng $0{,}2$.*

d) *Biết rằng học sinh được chọn là nữ, xác suất học sinh đó không đạt điểm trung bình bằng $\dfrac{19}{27}$.*

**Lời giải.** a) đúng; b) sai; c) đúng; d) sai.

*Bước 1:* Gọi $B$ là biến cố: "Chọn được học sinh nam"; $A$ là biến cố: "Học sinh đạt điểm trung bình trở lên". Từ đó ta có sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig04.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 4">
</figure>

*Bước 2:*

a) $P(B) = \dfrac{27}{40} = 0{,}675$.

b) $P(\overline{B}) = 1 - P(B) = 0{,}325$.

c) $P(B \cap A) = \dfrac{27}{40} \cdot \dfrac{8}{27} = 0{,}2$.

d) Xác suất cần tính là xác suất của biến cố $\overline{A}$ với điều kiện $\overline{B}$ đã xảy ra, ta cần tính $P(\overline{A} \mid \overline{B})$. Vậy:

$$P(\overline{B} \cap \overline{A}) = \frac{13}{40} \cdot \left(1 - \frac{10}{13}\right) = \frac{3}{40}, \quad P(\overline{B}) = \frac{13}{40}.$$

Vậy:

$$P(\overline{A} \mid \overline{B}) = \frac{P(\overline{A} \cap \overline{B})}{P(\overline{B})} = \frac{\dfrac{3}{40}}{\dfrac{13}{40}} = \frac{3}{13}.$$

**Thí dụ 5** *(Trích đề thi thử TN THPT năm 2025, Trường THPT Chuyên KHTN, ĐHQG Hà Nội).* *Khảo sát những người xem bộ phim hoạt hình vừa được phát hành cho thấy $70\%$ người xem là trẻ em và $30\%$ là người lớn. Trong số các trẻ em đến xem phim có $50\%$ yêu thích bộ phim và khẳng định sẽ đi xem tiếp phần 2; $30\%$ yêu thích bộ phim nhưng sẽ không xem tiếp phần 2; $20\%$ còn lại không thích bộ phim và không xem tiếp phần 2. Trong số những người lớn đi xem phim có $20\%$ yêu thích bộ phim và khẳng định sẽ đi xem tiếp phần 2; $10\%$ yêu thích bộ phim nhưng sẽ không xem tiếp phần 2; $70\%$ còn lại không thích bộ phim và không xem tiếp phần 2. Chọn ngẫu nhiên $1$ người đã xem phim.*

a) *Biết người được chọn là trẻ em, xác suất để người đó yêu thích bộ phim là $0{,}56$.*

b) *Xác suất để người đó không xem tiếp phần 2 là $0{,}59$.*

c) *Biết người đó sẽ xem tiếp phần 2 của bộ phim, xác suất để người đó là trẻ em lớn hơn $0{,}85$.*

d) *Biết người đó yêu thích bộ phim, xác suất để người đó không xem tiếp phần 2 là $0{,}37$ (kết quả làm tròn đến hàng phần trăm).*

**Lời giải.** a) sai; b) đúng; c) đúng; d) đúng.

*Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra. Kí hiệu $X$: "Thích và xem tiếp phần 2"; $Y$: "Thích và không xem tiếp phần 2"; $Z$: "Không thích và không xem tiếp phần 2".

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig05.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 5">
</figure>

*Bước 2:* Gọi $B$ là biến cố: "Người được chọn là trẻ em"; $A$ là biến cố: "Người được chọn yêu thích phim"; $C$ là biến cố: "Người được chọn không xem tiếp phần 2".

a) Xác suất cần tìm là $P(A \mid B)$. Có nhánh (1) và (2) đi tới biến cố $A$ với điều kiện $B$ xảy ra, do đó: $P(A \cap B) = 0{,}5 \cdot 0{,}7 + 0{,}3 \cdot 0{,}7 = 0{,}56$.

Ta có $P(B) = 70\% = 0{,}7$. Vậy $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)} = 0{,}8$.

b) Xác suất của biến cố $C$ bằng tổng xác suất ở các nhánh (2), (3), (5) và (6):

$$P(C) = (0{,}3 + 0{,}2) \cdot 0{,}7 + (0{,}1 + 0{,}7) \cdot 0{,}3 = 0{,}59.$$

c) Xác suất cần tìm là xác suất của biến cố $B$ với điều kiện $\overline{C}$ đã xảy ra. Ta cần tính $P(B \mid \overline{C})$.

Ta có: $P(B \cap \overline{C}) = P(B) \cdot P(\overline{C} \mid B) = 0{,}7 \cdot 0{,}5 = 0{,}35$.

Xác suất biến cố $\overline{C}$ là tổng xác suất ở nhánh (1) và nhánh (4). Do đó ta có:

$$P(\overline{C}) = 0{,}7 \cdot 0{,}5 + 0{,}3 \cdot 0{,}2 = 0{,}41.$$

Theo công thức xác suất có điều kiện ta có:

$$P(B \mid \overline{C}) = \frac{P(B \cap \overline{C})}{P(\overline{C})} = \frac{0{,}35}{0{,}41} \approx 0{,}854.$$

d) Xác suất cần tìm là xác suất của biến cố $C$ với điều kiện $A$ đã xảy ra. Ta cần tính $P(C \mid A)$.

Nhánh (2) và (5) cùng đi đến biến cố $C \cap A$ (thích và không xem tiếp phần 2). Do đó ta có:

$$P(C \cap A) = 0{,}7 \cdot 0{,}3 + 0{,}3 \cdot 0{,}1 = 0{,}24.$$

Xác suất biến cố $A$ là tổng xác suất ở nhánh (1), (2), (4) và (5). Vậy:

$$P(A) = (0{,}5 + 0{,}3) \cdot 0{,}7 + (0{,}2 + 0{,}1) \cdot 0{,}3 = 0{,}65.$$

Vậy: $P(C \mid A) = \dfrac{P(C \cap A)}{P(A)} = \dfrac{0{,}24}{0{,}65} \approx 0{,}37$.

## 2. Dạng thức đánh giá III – xác suất ngược (Công thức Bayes / Xác suất toàn phần)

**Thí dụ 6** *(Trích đề tham khảo của Bộ GD&ĐT, Kì thi TN THPT năm 2025).* *Có hai chiếc hộp, hộp I có $6$ quả bóng màu đỏ và $4$ quả bóng màu vàng, hộp II có $7$ quả bóng màu đỏ và $3$ quả bóng màu vàng, các quả bóng có cùng kích thước và khối lượng. Lấy ngẫu nhiên một quả bóng từ hộp I bỏ vào hộp II. Sau đó, lấy ra ngẫu nhiên một quả bóng từ hộp II. Tính xác suất để quả bóng lấy ra từ hộp II là quả bóng được chuyển từ hộp I sang, biết quả bóng đó có màu đỏ (làm tròn đến hàng phần trăm).*

**Lời giải.** *Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig06.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 6">
</figure>

*Bước 2:* Gọi $B$ là biến cố: "Lấy được từ hộp II quả bóng màu đỏ"; $A$ là biến cố: "Quả bóng lấy được từ II và quả bóng đó được chuyển từ hộp I sang".

Áp dụng công thức xác suất có điều kiện (biến cố điều kiện là $B$), ta có: $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$.

Dựa vào sơ đồ cây, ta có: $P(A \cap B) = \dfrac{1}{11} \cdot \dfrac{6}{10} = \dfrac{3}{55}$.

Xác suất biến cố $B$ được xác định bằng tổng xác suất của biến cố $B$ ở nhánh (1) và nhánh (2). Suy ra:

$$P(B) = \frac{6}{10} \cdot \frac{8}{11} + \frac{4}{10} \cdot \frac{7}{11} = \frac{38}{55}.$$

Vậy:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{\dfrac{3}{55}}{\dfrac{38}{55}} = \frac{3}{38} \approx 0{,}08.$$

**Thí dụ 7** *(Trích đề ôn tập cuối kì 2 môn Toán 12, năm 2024–2025, Trường THPT Chuyên Lương Văn Chánh, Phú Yên).* *Trong kì thi TN THPT, trường THPT A có $60\%$ học sinh lựa chọn khối D để xét tuyển đại học. Biết rằng, nếu một học sinh lựa chọn khối D thì xác suất để học sinh đó đỗ đại học là $0{,}7$ còn nếu học sinh không lựa chọn khối D thì xác suất để học sinh đó đỗ đại học là $0{,}8$. Chọn ngẫu nhiên một học sinh của trường THPT A đã tốt nghiệp trong kì thi trên. Tính xác suất học sinh đó chọn khối D biết học sinh này đã đỗ đại học (kết quả làm tròn đến phần mười).*

**Lời giải.** *Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig07.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 7">
</figure>

*Bước 2:* Gọi $B$ là biến cố: "Đỗ đại học" và $A$ là biến cố: "Chọn khối D".

Áp dụng công thức xác suất có điều kiện (ở đây biến cố điều kiện là biến cố $B$), ta tính $P(A \mid B)$.

Căn cứ sơ đồ hình cây có trọng số, ta có:

$$P(A \cap B) = \frac{60}{100} \cdot 0{,}7 = \frac{21}{50}.$$

Xác suất biến cố $B$ được xác định bằng tổng xác suất của biến cố $B$ ở nhánh (1) và nhánh (2). Suy ra:

$$P(B) = \frac{60}{100} \cdot 0{,}7 + \frac{40}{100} \cdot 0{,}8 = \frac{37}{50}.$$

Vậy:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{\dfrac{21}{50}}{\dfrac{37}{50}} = \frac{21}{37} \approx 0{,}6.$$

**Thí dụ 8** *(Trích Đề thi thử TN THPT năm 2025, Trường THPT Chuyên Hùng Vương, Phú Thọ).* *Một chiếc hộp có chứa $50$ viên bi, trong đó có $30$ viên bi màu xanh và $20$ viên bi màu đỏ, các viên bi có kích thước và khối lượng giống nhau. Sau khi kiểm tra, người ta thấy có $70\%$ số viên bi màu xanh được đánh số và $60\%$ số viên bi màu đỏ được đánh số, những viên bi còn lại không đánh số. Lấy ngẫu nhiên một viên bi từ hộp đó. Biết rằng, viên bi lấy ra được đánh số, xác suất để viên bi đó có màu xanh là bao nhiêu (kết quả làm tròn đến hàng phần trăm).*

**Lời giải.** *Bước 1:* Vẽ sơ đồ hình cây có trọng số từ những thông tin đề bài đưa ra.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art05-fig08.svg' | relative_url }}" alt="Sơ đồ hình cây Thí dụ 8">
</figure>

*Bước 2:* Gọi $B$ là biến cố: "Viên bi được đánh số" và $A$ là biến cố: "Viên bi màu xanh".

Áp dụng công thức xác suất có điều kiện (biến cố điều kiện là $B$), ta có $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$.

Căn cứ sơ đồ cây có trọng số, ta có:

$$P(A \cap B) = 70\% \cdot \frac{30}{50} = \frac{21}{50}.$$

Xác suất biến cố $B$ được xác định bằng tổng xác suất của biến cố $B$ ở nhánh (1) và nhánh (2). Suy ra:

$$P(B) = \frac{30}{50} \cdot 70\% + \frac{20}{50} \cdot 60\% = \frac{33}{50}.$$

Vậy:

$$P(A \mid B) = \frac{\dfrac{21}{50}}{\dfrac{33}{50}} = \frac{7}{11} \approx 0{,}64.$$
