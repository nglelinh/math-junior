---
layout: thtt_article
title: "Cách giải một số dạng toán cơ bản về xác suất"
slug: "04-cach-giai-mot-so-dang-toan-co-ban-ve-xac-suat"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Lê Hồ Quý (GV trường THPT Duy Tân, Kon Tum)"
issue: 406
month: "04"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/406/04-cach-giai-mot-so-dang-toan-co-ban-ve-xac-suat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Bài viết hệ thống hóa 5 dạng toán cơ bản về xác suất thường gặp trong các kì thi tốt nghiệp THPT và tuyển sinh Đại học, Cao đẳng.

### ✪ DẠNG 1. Tính xác suất của một biến cố theo định nghĩa cổ điển

**Cách giải.** Xác định không gian mẫu $\Omega$ và $n(\Omega)$; xác định tập con $A$ mô tả biến cố và $n(A)$; tính $P(A) = \dfrac{n(A)}{n(\Omega)}$.

**★ Thí dụ 1.** *Một tổ học sinh gồm 9 em, trong đó có 3 nữ, được chia thành 3 nhóm đều nhau. Tính xác suất để mỗi nhóm có 1 nữ.*

**Lời giải.** Gọi $A$ là biến cố "Ở 3 nhóm mỗi nhóm có 1 nữ".
- $n(\Omega) = C_9^3 \cdot C_6^3 \cdot C_3^3 = 1680$.
- Phân 3 nữ vào 3 nhóm có $3!$ cách; phân 6 nam vào 3 nhóm có $C_6^2 \cdot C_4^2 \cdot 1$ cách. Suy ra $n(A) = 3! \, C_6^2 C_4^2 = 540$.
- Do đó $P(A) = \dfrac{540}{1680} = \dfrac{27}{84}$. $\square$

**★ Thí dụ 2.** *Từ các chữ số $0, 1, 2, 3, 4, 5, 6$ viết ngẫu nhiên một số tự nhiên có 5 chữ số đôi một khác nhau. Tính xác suất để các chữ số $1$ và $2$ có mặt trong số viết được.*

**Lời giải.** Gọi $A$ là biến cố cần tính. Số phần tử không gian mẫu: $n(\Omega) = 6 \cdot A_6^4 = 2160$.
- *Trường hợp 1:* Số $\overline{abcde}$ không chứa chữ số $0$ (có mặt $1$ và $2$): có $A_5^2 \cdot A_4^3 = 480$ số.
- *Trường hợp 2:* Số $\overline{abcde}$ có mặt các chữ số $0, 1, 2$: có $4 \cdot A_4^2 \cdot A_4^2 = 576$ số.

Suy ra $n(A) = 480 + 576 = 1056$, và $P(A) = \dfrac{1056}{2160} = \dfrac{22}{45}$. $\square$

### ✪ DẠNG 2. Tính xác suất bằng quy tắc cộng

**Cách giải.** Dùng $P(\bar{A}) = 1 - P(A)$ và $P(A \cup B) = P(A) + P(B)$ khi $A \cap B = \varnothing$.

**★ Thí dụ 3.** *Một hộp đựng 8 viên bi xanh, 4 viên bi đỏ. Lấy ngẫu nhiên 3 viên bi. Tính xác suất để: a) Lấy được 3 viên bi cùng màu; b) Lấy được 3 viên bi khác màu; c) Lấy được ít nhất 2 viên bi xanh.*

**Lời giải.** Gọi $A$: "3 bi xanh", $B$: "3 bi đỏ", $H = A \cup B$: "3 bi cùng màu".
a) $P(A) = \dfrac{C_8^3}{C_{12}^3} = \dfrac{14}{55}$, $P(B) = \dfrac{C_4^3}{C_{12}^3} = \dfrac{1}{55} \Rightarrow P(H) = \dfrac{14}{55} + \dfrac{1}{55} = \dfrac{3}{11}$.
b) $P(\bar{H}) = 1 - \dfrac{3}{11} = \dfrac{8}{11}$.
c) Gọi $C$: "2 bi xanh và 1 bi đỏ", $K = A \cup C$. Ta có $P(C) = \dfrac{C_8^2 C_4^1}{C_{12}^3} = \dfrac{28}{55}$, suy ra $P(K) = \dfrac{14}{55} + \dfrac{28}{55} = \dfrac{42}{55}$. $\square$

### ✪ DẠNG 3. Tính xác suất bằng quy tắc nhân

**Cách giải.** Với hai biến cố độc lập $A, B$: $P(AB) = P(A) \cdot P(B)$.

**★ Thí dụ 4.** *Hộp thứ nhất chứa 3 quả cầu trắng, 7 đỏ, 15 xanh. Hộp thứ hai chứa 10 trắng, 6 đỏ, 9 xanh. Từ mỗi hộp lấy ngẫu nhiên 1 quả cầu. Tính xác suất để hai quả cầu lấy ra cùng màu.*

**Lời giải.** Xác suất hai quả đều trắng là $\dfrac{3}{25} \cdot \dfrac{10}{25} = \dfrac{30}{625}$; đều xanh là $\dfrac{15}{25} \cdot \dfrac{9}{25} = \dfrac{135}{625}$; đều đỏ là $\dfrac{7}{25} \cdot \dfrac{6}{25} = \dfrac{42}{625}$. Theo quy tắc cộng, xác suất cần tìm là

$$\frac{30}{625} + \frac{135}{625} + \frac{42}{625} = \frac{207}{625}. \quad \square$$

### ✪ DẠNG 4. Lập bảng phân bố xác suất của biến ngẫu nhiên rời rạc

**★ Thí dụ 5.** *Một lô hàng gồm 10 sản phẩm trong đó có 3 sản phẩm xấu. Chọn ngẫu nhiên cùng lúc 4 sản phẩm để kiểm tra. Gọi $X$ là số sản phẩm xấu gặp phải. Lập bảng phân bố xác suất của $X$.*

**Lời giải.** $X \in \{0, 1, 2, 3\}$. Ta có:

$$P(X = 0) = \frac{C_7^4}{C_{10}^4} = \frac{35}{210}; \quad P(X = 1) = \frac{C_3^1 C_7^3}{C_{10}^4} = \frac{105}{210}; \quad P(X = 2) = \frac{C_3^2 C_7^2}{C_{10}^4} = \frac{63}{210}; \quad P(X = 3) = \frac{C_3^3 C_7^1}{C_{10}^4} = \frac{7}{210}.$$

| $X$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| $P$ | $\dfrac{35}{210}$ | $\dfrac{105}{210}$ | $\dfrac{63}{210}$ | $\dfrac{7}{210}$ |

### ✪ DẠNG 5. Tính kì vọng, phương sai và độ lệch chuẩn của biến ngẫu nhiên rời rạc

**Công thức:** $E(X) = \sum_{i=1}^n x_i p_i = \mu$; $V(X) = \sum_{i=1}^n (x_i - \mu)^2 p_i = \sum_{i=1}^n x_i^2 p_i - \mu^2$; $\sigma(X) = \sqrt{V(X)}$.

**★ Thí dụ 6.** *Một chiếc hộp đựng 10 tấm thẻ: 4 thẻ ghi số 1, 3 thẻ ghi số 2, 2 thẻ ghi số 3 và 1 thẻ ghi số 4. Chọn ngẫu nhiên 2 tấm thẻ rồi cộng hai số lại, gọi $X$ là tổng thu được. a) Lập bảng phân bố xác suất của $X$; b) Tính kì vọng, phương sai và độ lệch chuẩn của $X$.*

**Lời giải.** a) $X \in \{2, 3, 4, 5, 6, 7\}$:

| $X$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|
| $P$ | $\dfrac{6}{45}$ | $\dfrac{12}{45}$ | $\dfrac{11}{45}$ | $\dfrac{10}{45}$ | $\dfrac{4}{45}$ | $\dfrac{2}{45}$ |

b) $E(X) = 2\cdot\dfrac{6}{45} + 3\cdot\dfrac{12}{45} + 4\cdot\dfrac{11}{45} + 5\cdot\dfrac{10}{45} + 6\cdot\dfrac{4}{45} + 7\cdot\dfrac{2}{45} = 4$;

$$V(X) = 2^2\cdot\frac{6}{45} + 3^2\cdot\frac{12}{45} + 4^2\cdot\frac{11}{45} + 5^2\cdot\frac{10}{45} + 6^2\cdot\frac{4}{45} + 7^2\cdot\frac{2}{45} - 4^2 \approx 1{,}78;$$

$$\sigma(X) = \sqrt{V(X)} = \sqrt{1{,}78} \approx 1{,}33. \quad \square$$

### BÀI TẬP

1. Một hộp đựng 12 quả cầu cùng kích thước: 3 xanh, 4 đen, 5 trắng. Chọn ngẫu nhiên cùng lúc 4 quả cầu. Tính xác suất để được: a) 4 quả cùng màu; b) 2 quả trắng; c) 1 quả trắng, 1 quả đen.
2. Gieo đồng thời 5 đồng xu. Tính xác suất để: a) Được 3 mặt ngửa; b) Có ít nhất 3 mặt ngửa; c) Có ít nhất 1 mặt ngửa.
3. Xác suất để Đào và Mai về thăm nhà vào ngày chủ nhật tương ứng là $0{,}2$ và $0{,}25$. Tính xác suất để vào chủ nhật: a) Cả hai về; b) Cả hai không về; c) Đúng một người về; d) Ít nhất một người về.
4. Một hộp đề thi vấn đáp có 30 câu hỏi, trong đó có 10 câu khó. Học sinh rút ngẫu nhiên 3 câu. Gọi $X$ là số câu khó rút ra. a) Lập bảng phân bố xác suất của $X$; b) Tính xác suất chỉ nhận toàn câu khó; c) Tính xác suất nhận ít nhất 2 câu khó; d) Tính kì vọng, phương sai và độ lệch chuẩn của $X$.
