---
layout: thtt_article
title: "Một số bài toán tổ hợp xác suất"
slug: "06-mot-so-bai-toan-to-hop-xac-suat"
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Trần Văn Đức (GV THPT Cẩm Bình, Hà Tĩnh)"
issue: 462
month: "12"
year: 2015
magazine_pages: "10–11, tiếp tr. 30"
pages: "10–11, tiếp tr. 30"
lang: vi
permalink: /thtt/462/06-mot-so-bai-toan-to-hop-xac-suat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/462/photos/header-thpt-qg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

Các bài toán xác suất gắn với kiến thức tổ hợp (đếm không gian mẫu và số kết quả thuận lợi) thường xuyên xuất hiện trong kỳ thi THPT Quốc gia. Bài viết hệ thống hóa lý thuyết cơ bản và ba dạng toán tiêu biểu.

### Kiến thức lý thuyết

- *Không gian mẫu:* Tập hợp tất cả các kết quả có thể xảy ra của phép thử, kí hiệu $\Omega$, số phần tử là $n(\Omega)$.
- *Biến cố:* Mỗi tập con $A \subset \Omega$ gọi là biến cố, số kết quả thuận lợi cho $A$ kí hiệu $n(A)$.
- *Biến cố đối:* $\overline{A}$ là biến cố đối của $A$ nếu $\overline{A} = \Omega \setminus A$.
- Xác suất của biến cố $A$ là $P(A) = \dfrac{n(A)}{n(\Omega)}$, với $0 \le P(A) \le 1$, và $P(\overline{A}) = 1 - P(A)$.

### Dạng 1. Các bài toán tính xác suất đơn giản

Sử dụng trực tiếp định nghĩa xác suất cổ điển $P(A) = \dfrac{n(A)}{n(\Omega)}$ mà không cần quy tắc cộng, quy tắc nhân xác suất.

**Thí dụ 1** *(Đề thi thử THPT Quốc gia của trường THPT Lý Tự Trọng, Hà Tĩnh 2015, lần 1).* *Xét tập hợp các số tự nhiên có $5$ chữ số khác nhau được lập từ các chữ số $\{0; 1; 2; 3; 4; 5; 6; 7\}$. Chọn ngẫu nhiên một phần tử của tập hợp trên. Tính xác suất để phần tử đó là một số chia hết cho $5$.*

**Lời giải.** Gọi $A$ là biến cố: "Lập được số tự nhiên chia hết cho $5$, có $5$ chữ số khác nhau".

Số các số tự nhiên gồm $5$ chữ số khác nhau kể cả số $0$ đứng đầu là $A_8^5$. Số các số có $5$ chữ số khác nhau và có số $0$ đứng đầu là $A_7^4$. Do đó $n(\Omega) = A_8^5 - A_7^4 = 5880$.

Số các số tự nhiên chia hết cho $5$ có $5$ chữ số khác nhau là $A_7^4 + 6A_6^3 = 1560$, suy ra $n(A) = 1560$.

Vậy xác suất của biến cố $A$ là

$$P(A) = \frac{1560}{5880} = \frac{13}{49}.$$

**Thí dụ 2** *(Đề thi thử THPT Quốc gia của THPT Cù Huy Cận, Hà Tĩnh, 2015, lần 4).* *Gọi $A$ là tập hợp các số có $3$ chữ số khác nhau được lập từ các chữ số $2, 3, 4, 5, 6$. Chọn ngẫu nhiên $3$ số từ tập $A$. Tính xác suất để trong $3$ số được chọn có đúng $1$ số có mặt chữ số $5$.*

**Lời giải.** Số phần tử của $A$ là $A_5^3 = 60$. Số các số thuộc $A$ không có chữ số $5$ là $A_4^3 = 24$. Số các số thuộc $A$ có chữ số $5$ là $60 - 24 = 36$.

Chọn $3$ số tự nhiên từ tập $A$, số phần tử của không gian mẫu $n(\Omega) = C_{60}^3$.

Gọi $B$ là biến cố: $3$ số được chọn có đúng $1$ số có mặt chữ số $5$: $n(B) = C_{36}^1\cdot C_{24}^2$. Xác suất của biến cố $B$ là

$$P = \frac{C_{36}^1\cdot C_{24}^2}{C_{60}^3} = \frac{2484}{8555} \approx 0{,}29.$$

**Thí dụ 3** *(ĐH Khối A – 2014).* *Từ một hộp chứa $16$ tấm thẻ đánh số từ $1$ đến $16$. Chọn ngẫu nhiên $4$ tấm thẻ. Tính xác suất để $4$ thẻ được chọn đều được đánh số chẵn.*

**Lời giải.** Rút ngẫu nhiên $4$ tấm thẻ trong $16$ tấm thẻ, ta có $n(\Omega) = C_{16}^4 = 1820$.

Gọi $A$ là biến cố: có đúng $4$ tấm thẻ mang số chẵn. Số kết quả thuận lợi là $n(A) = C_8^4 = 70$.

Vậy $P(A) = \dfrac{70}{1820} = \dfrac{1}{26}$.

**Thí dụ 4.** *Tám người trong đó có $2$ vợ chồng anh $A$ được xếp ngẫu nhiên xung quanh một cái bàn tròn không đánh số chỗ ngồi. Tính xác suất để $2$ vợ chồng anh $A$ ngồi cạnh nhau.*

**Lời giải.** Số cách sắp xếp $8$ người vào $1$ bàn tròn là $7!$.

Xem $2$ vợ chồng anh $A$ ngồi $1$ vị trí. Có $6!$ cách xếp $8$ người trong đó cặp vợ chồng anh $A$ xem như $1$ người, và có $2$ cách đổi chỗ của vợ chồng anh $A$.

Do đó xác suất cần tìm là $\dfrac{2\cdot 6!}{7!} = \dfrac{2}{7}$.

*Chú ý.* Nếu bài toán có đánh số chỗ ngồi thì số cách sắp xếp $8$ người là $8!$.

### Dạng 2. Biến cố đối

**Thí dụ 5** *(Đề thi thử THPT Quốc gia của trường THPT Lê Hồng Phong, Hà Tĩnh, 2015, lần 1).* *Một lớp có $15$ bạn nam và $20$ bạn nữ. Chọn ngẫu nhiên $6$ bạn đi trực nhật. Tính xác suất để trong $6$ bạn được chọn có ít nhất một bạn là nữ.*

**Lời giải.** Gọi $A$ là biến cố: "Trong $6$ bạn được chọn có ít nhất một bạn là nữ", lúc đó biến cố đối $\overline{A}$ là: "$6$ bạn được chọn đều là nam", suy ra $n(\overline{A}) = C_{15}^6$.

Số phần tử của không gian mẫu là $n(\Omega) = C_{35}^6$. Vậy $P(\overline{A}) = \dfrac{C_{15}^6}{C_{35}^6} = \dfrac{13}{4216}$, suy ra

$$P(A) = 1 - P(\overline{A}) = 1 - \frac{13}{4216} = \frac{4203}{4216}.$$

### Dạng 3. Các bài toán sử dụng quy tắc cộng, quy tắc nhân

**Thí dụ 6.** *Trong cuộc thi chọn học sinh giỏi toán quốc gia gồm có $3$ vòng. Vòng $1$ lấy $80\%$ thí sinh dự thi. Vòng $2$ lấy $70\%$ thí sinh dự thi của vòng $1$. Vòng $3$ lấy $80\%$ thí sinh vòng $2$. Tính xác suất để $1$ thí sinh lọt qua $3$ vòng thi.*

**Lời giải.** Gọi $A_1, A_2, A_3$ lần lượt là biến cố thí sinh vượt qua vòng $1$, vòng $2$, vòng $3$, với $P(A_1) = 0{,}8$, $P(A_2) = 0{,}7$, $P(A_3) = 0{,}8$.

Gọi $A$ là biến cố thí sinh vượt qua $3$ vòng thi. Áp dụng quy tắc nhân xác suất:

$$P(A) = P(A_1)\cdot P(A_2)\cdot P(A_3) = 0{,}8 \cdot 0{,}7 \cdot 0{,}8 = 0{,}448.$$

**Thí dụ 7.** *Xác suất bắn trúng hồng tâm của một người bắn cung là $0{,}2$. Tính xác suất để trong ba lần bắn độc lập:*
*a) Người đó bắn trúng hồng tâm đúng một lần.*
*b) Người đó bắn trúng hồng tâm ít nhất một lần.*

**Lời giải.**
a) Gọi $A_i$ là biến cố: "Người đó bắn trúng hồng tâm ở lần thứ $i$" với $i = 1, 2, 3$. Ta có $P(A_i) = 0{,}2$.

Gọi $K$ là biến cố: "Trong $3$ lần bắn độc lập người đó bắn trúng hồng tâm đúng $1$ lần". Khi đó $K = A_1\overline{A_2}\overline{A_3} \cup \overline{A_1}A_2\overline{A_3} \cup \overline{A_1}\overline{A_2}A_3$. Ta có

$$P(K) = P(A_1\overline{A_2}\overline{A_3}) + P(\overline{A_1}A_2\overline{A_3}) + P(\overline{A_1}\overline{A_2}A_3).$$

Mặt khác $P(A_1\overline{A_2}\overline{A_3}) = P(A_1)P(\overline{A_2})P(\overline{A_3}) = 0{,}2 \cdot (1 - 0{,}2)\cdot (1 - 0{,}2) = 0{,}128$. Tương tự $P(\overline{A_1}A_2\overline{A_3}) = P(\overline{A_1}\overline{A_2}A_3) = 0{,}128$. Vậy $P(K) = 3\cdot 0{,}128 = 0{,}384$.

b) Gọi $H$ là biến cố: "Người đó bắn trúng hồng tâm ít nhất một lần". Biến cố đối $\overline{H}$ là: "Cả $3$ lần bắn đều bắn không trúng hồng tâm", tức $\overline{H} = \overline{A_1}\overline{A_2}\overline{A_3}$. Do đó

$$P(\overline{H}) = P(\overline{A_1})P(\overline{A_2})P(\overline{A_3}) = 0{,}8\cdot 0{,}8\cdot 0{,}8 = 0{,}512 \implies P(H) = 1 - 0{,}512 = 0{,}488.$$

### Bài tập tự luyện

1. *(ĐH Khối A – 2013)* Gọi $S$ là tập hợp tất cả các số tự nhiên gồm ba chữ số phân biệt được chọn từ các chữ số: $1; 2; 3; 4; 5; 6; 7$. Xác định số phần tử của $S$. Chọn ngẫu nhiên một số từ $S$, tính xác suất để số được chọn là số chẵn.
2. *(ĐH Khối B – 2013)* Có hai chiếc hộp chứa bi. Hộp thứ nhất có $4$ viên bi đỏ và $3$ viên bi trắng, hộp thứ hai chứa $2$ viên bi đỏ và $4$ viên bi trắng. Lấy ngẫu nhiên từ mỗi hộp một viên bi. Tính xác suất để hai viên bi lấy ra cùng màu.
3. *(ĐH Khối B – 2012)* Trong một lớp học gồm $15$ học sinh nam và $10$ học sinh nữ. Giáo viên gọi ngẫu nhiên $4$ bạn lên bảng giải bài tập. Tính xác suất để $4$ học sinh được gọi có cả nam và nữ.
4. *(Đề thi thử THPT Quốc gia của trường THPT Trần Phú, Hà Tĩnh, 2015, lần 1)* Một hộp đựng $9$ viên bi trong đó có $4$ viên bi màu đỏ, $5$ viên bi màu xanh. Lấy ngẫu nhiên $3$ viên bi. Tính xác suất để trong $3$ viên bi lấy được có ít nhất $2$ viên bi màu xanh.
