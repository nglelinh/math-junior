---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/235 – T10/235 và L1/235 – L2/235)"
slug: "03-giai-bai-ky-truoc-235"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 239
month: "05"
year: 1997
magazine_pages: "3–9, 11"
pages: "3–9, 11"
lang: vi
permalink: /thtt/239/03-giai-bai-ky-truoc-235/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 239">
</figure>

## Bài T1/235

**Đề bài.** Tìm số có $8$ chữ số $\overline{a_1a_2a_3\dots a_8}$ sao cho:
$$\begin{cases} \overline{a_1a_2a_3} = \overline{a_7a_8}^2 \\ \overline{a_4a_5a_6a_7a_8} = \overline{a_7a_8}^3 \end{cases}$$

**Lời giải** *(của Nguyễn Đức Thành, 8A, Trường trọng điểm Uông Bí, Quảng Ninh).* Ta có:
$$\begin{cases} \overline{a_1a_2a_3} = \overline{a_7a_8}^2 & (1) \\ \overline{a_4a_5a_6a_7a_8} = \overline{a_7a_8}^3 & (2) \end{cases}$$

Từ (1) và (2) suy ra $22 \le \overline{a_7a_8} \le 31$ (3).

Từ (2) ta có $\overline{a_7a_8}^3 = \overline{a_4a_5a_600} + \overline{a_7a_8}$
$$\Leftrightarrow \overline{a_7a_8}^3 - \overline{a_7a_8} = \overline{a_4a_5a_600}$$
$$\Leftrightarrow (\overline{a_7a_8} - 1)(\overline{a_7a_8})(\overline{a_7a_8} + 1) = \overline{a_4a_5a_6} \times 100.$$

Từ đó suy ra $(\overline{a_7a_8} - 1)(\overline{a_7a_8})(\overline{a_7a_8} + 1) \;\vdots\; 25$.

Vì $(\overline{a_7a_8} - 1)(\overline{a_7a_8})(\overline{a_7a_8} + 1)$ là tích của $3$ số tự nhiên liên tiếp nên trong $3$ số trên phải có một số chia hết cho $25$.

Nhưng do (3) ta suy ra $\overline{a_7a_8} = 24$, $25$ hoặc $26$.
- Với $\overline{a_7a_8} = 24$ ta có: $\overline{a_1a_2a_3a_4a_5a_6a_7a_8} = 57613824$.
- Với $\overline{a_7a_8} = 25$ ta có: $\overline{a_1a_2a_3a_4a_5a_6a_7a_8} = 62515625$.
- Với $\overline{a_7a_8} = 26$ ta thấy không thỏa mãn (2), vậy loại.

Tóm lại ta tìm được $2$ số có $8$ chữ số thỏa mãn điều kiện của đầu bài là: $57613824$ và $62515625$.

**Nhận xét:**
1. Rất nhiều bạn đã phát hiện ra chỗ sai in ấn của đề bài (in nhầm $\overline{a_5a_5a_6a_7a_8}$) và đã sửa như trên để giải đúng. Thành thực xin lỗi bạn đọc về sai sót này.
2. Các bạn có lời giải tốt tiêu biểu: Nguyễn Minh Kiên, Nguyễn Trung Lập, Vũ Văn Phong (Vĩnh Phúc); Phan Hương Thu (Thái Bình); Vũ Việt Tài, Hoàng Tiến (Nam Định); Lưu Ngọc Tuấn, Hà Thị Phương Thảo, Nguyễn Thị Quyên, Tào Hải Nhân (Thanh Hóa); Nguyễn Nhật Tân (Hà Tĩnh); Lê Ánh Dương (Bình Định); Trần Tuấn Anh (Khánh Hòa)...

*Tố Nguyên*

---

## Bài T2/235

**Đề bài.** Cho các số thực $a, b, x, y$ thỏa mãn điều kiện:
$$a + b = 6, \qquad ax + by = 10, \qquad ax^2 + by^2 = 24, \qquad ax^3 + by^3 = 62.$$
Tính giá trị của $ax^4 + by^4$.

**Lời giải.** Ta có:
$$24 = ax^2 + by^2 = (ax + by)(x + y) - (a + b)xy = 10(x + y) - 6xy \tag{1}$$
$$62 = ax^3 + by^3 = (ax^2 + by^2)(x + y) - (ax + by)xy = 24(x + y) - 10xy \tag{2}$$

Từ (1) và (2) rút ra $x + y = 3$, $xy = 1$.

Vậy:
$$ax^4 + by^4 = (ax^3 + by^3)(x + y) - (ax^2 + by^2)xy = 62 \cdot 3 - 24 = 162.$$

**Nhận xét:** Bài này có rất nhiều bạn tham gia giải và hầu hết giải đúng. Các bạn có lời giải tốt tiêu biểu: Nguyễn Công Thành (Nghệ An), Lê Trung Kiên (Thừa Thiên Huế), Nguyễn Thị Bích Hà (Phú Thọ), Nguyễn Hoàng Minh (Tuyên Quang), Nguyễn Viết Tú (Hà Tĩnh), Đàm Mạnh Tuấn (Thanh Hóa), Chu Mạnh Dũng (Bắc Giang), Nguyễn Viết Vi (Quảng Ngãi), Nguyễn Quỳnh Hoa (Hải Dương), Hà Anh Tuấn (Quảng Ninh), Lê Đại Dương (Đà Nẵng), Phan Long Yên Ánh (Phú Yên), Vũ Ngọc Minh (Hải Phòng), Dương Hải Châu (Bình Định)...

*Đặng Hùng Thắng*

---

## Bài T3/235

**Đề bài.** Tìm giá trị của $x$ sao cho thương của phép chia $1996x + 1497$ cho $x^2 + 1$ đạt giá trị bé nhất có thể được.

**Lời giải.**

*Cách 1.* Ta có:
$$A = \frac{1996x + 1497}{x^2 + 1} = \frac{499(x + 2)^2}{x^2 + 1} - 499.$$
Do đó $A \ge -499$ với mọi $x$. Vì $A = -499 \Leftrightarrow x = -2$ nên $A$ đạt giá trị bé nhất là $-499 \Leftrightarrow x = -2$.

*Cách 2.* Tìm miền giá trị của $A = \dfrac{1996x + 1497}{x^2 + 1}$, tức là tìm $A$ để tồn tại $x$:
$$Ax^2 - 1996x + A - 1497 = 0.$$
- Nếu $A = 0$ thì $x = -\dfrac{1497}{1996} = -\dfrac{3}{4}$.
- Nếu $A \ne 0$ thì $x$ tồn tại $\Leftrightarrow \Delta'_x \ge 0 \Leftrightarrow A^2 - 1497A - 998^2 \le 0 \Leftrightarrow (A + 499)(A - 1996) \le 0 \Leftrightarrow -499 \le A \le 1996$.

Tóm lại: Miền giá trị của $A$ là $[-499;\, 1996]$. Do đó $A$ đạt giá trị bé nhất là $-499 \Leftrightarrow x = \dfrac{1996}{2 \times (-499)} = -2$.

**Nhận xét:**
- Nhiều bạn chỉ ra được giá trị lớn nhất của thương là $1996$ đạt được khi và chỉ khi $x = \dfrac{1}{2}$.
- Nhiều bạn giải theo Cách 2 không lưu ý trường hợp $A = 0$!
- Các bạn có lời giải và nhận xét tốt tiêu biểu: Nguyễn Lương Huy (Đà Nẵng), Nguyễn Hoàng Điệp (Yên Bái), Phạm Lan Hương (Đắk Lắk), Nguyễn Tiến Khải (Quảng Ngãi), Phạm Công Phiệt (Nghệ An), Trần Nam Trung (Thanh Hóa), Nguyễn Hữu Hạnh (Hà Nam), Phạm Thu Giang (Nam Định), Trần Anh Vũ (Bà Rịa – Vũng Tàu), Phạm Xuân Tiến (Quảng Bình), Lê Trung Kiên (Thừa Thiên – Huế), Đặng Văn Cảnh (Hà Tĩnh), Lê Nguyễn Thủy Tiên (Vĩnh Long), Trần Đình Học Hải (TP Hồ Chí Minh), Lê Đình Tiến (Hải Dương), Doãn Phương Thảo (Hà Tây), Bùi Bá Hưng (Quảng Ninh), Lê Cường, Đỗ Quang Anh, Phạm Bảo Dương (Hà Nội)...

*Lê Thống Nhất*

---

## Bài T4/235

**Đề bài.** Cho tam giác $ABC$, một điểm $D$ cố định trên tia đối của tia $BC$. Kẻ tia $Dx$ cắt các cạnh $AB, AC$ tại các điểm tương ứng $E, F$. Gọi $M, N$ theo thứ tự là trung điểm của $BF, CE$. Chứng minh rằng đường thẳng $MN$ luôn luôn đi qua một điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-t4-235.svg' | relative_url }}" alt="Hình vẽ giải bài T4/235 — Định lí Ménélaus chứng minh M, N, L thẳng hàng">
  <figcaption>Hình vẽ giải bài T4/235</figcaption>
</figure>

**Lời giải** *(Dựa theo Trần Tất Đạt, 9A1, Chu Văn An, Tây Hồ, Hà Nội).* Gọi $I, J, K, L$ là các trung điểm tương ứng của $AB, BC, CA, AD$. Ta có $L$ cố định. Trong các tam giác $BAF, BCF$ ta có các đường trung bình $MI, MJ$ nên chúng cùng song song với $AC$, suy ra $I, M, J$ thẳng hàng; tương tự, ta cũng có $J, N, K$ thẳng hàng và $L, I, K$ thẳng hàng.

Áp dụng định lí Ménélaus vào tam giác $ABC$, cát tuyến $DEF$, ta có:
$$\frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CF}}{\overline{FA}} \cdot \frac{\overline{AE}}{\overline{EB}} = -1 \quad (*).$$

Mặt khác, do các đường trung bình nêu trên, ta cũng có:
$$\frac{\overline{MJ}}{\overline{MI}} = \frac{\overline{CF}}{\overline{FA}}; \qquad \frac{\overline{KN}}{\overline{NJ}} = \frac{\overline{AE}}{\overline{EB}}; \qquad \frac{\overline{IL}}{\overline{LK}} = \frac{\overline{BD}}{\overline{DC}}.$$

Đem thế vào $(*)$, ta có:
$$\frac{\overline{MJ}}{\overline{MI}} \cdot \frac{\overline{IL}}{\overline{LK}} \cdot \frac{\overline{KN}}{\overline{NJ}} = -1.$$

Áp dụng định lí Ménélaus đảo cho tam giác $IJK$, ta có $N, M, L$ thẳng hàng. Mà $L$ cố định nên ta có điều phải chứng minh.

**Nhận xét:** Có $123$ bài giải, tất cả đều giải đúng, phần lớn dùng phương pháp diện tích, một số bài trình bày còn rườm rà. Các bạn có lời giải tốt tiêu biểu: Trần Tất Đạt, Trần Anh Dũng, Lê Anh Vinh (Hà Nội); Phan Thanh Minh, Nguyễn Viết Cường, Đinh Linh Côn, Chu Viết Tuấn, Trần Thanh Phương (Nghệ An); Nguyễn Thị Quyên, Lưu Văn Minh, Đàm Mạnh Tuấn (Thanh Hóa); Phạm Quang Nhật Minh, Tạ Nguyễn Phương Dũng, Nguyễn Đức Hải (Vĩnh Phúc); Đỗ Thanh Hiền (Hà Tây); Nguyễn Văn Minh (Hà Nam)...

*Đặng Viễn*

---

## Bài T5/235

**Đề bài.** Cho đường tròn $(O, R)$ và một điểm $M$ ở bên trong. Hỏi điểm $M$ phải thỏa mãn điều kiện gì để có thể kẻ dây $AB$ qua $M$ sao cho $MA : MB = 1 : 2$, tại sao?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-t5-235.svg' | relative_url }}" alt="Hình vẽ giải bài T5/235 — Đường tròn (O, R) và hình vành khăn giới hạn vị trí điểm M">
  <figcaption>Hình vẽ giải bài T5/235</figcaption>
</figure>

**Lời giải.** Theo hệ thức Ơle (phương tích của điểm $M$ đối với đường tròn $(O, R)$) ta có:
$$MA \cdot MB = R^2 - OM^2 \Rightarrow 2MA^2 = R^2 - OM^2 \tag{1}$$

Mặt khác: $AB \le 2R$ nên $AM \le \dfrac{2R}{3} \Rightarrow AM^2 \le \dfrac{4}{9}R^2$ (2).

Từ (1) và (2) suy ra:
$$R^2 - OM^2 \le 2 \cdot \frac{4}{9}R^2 \Leftrightarrow OM^2 \ge \frac{R^2}{9} \Leftrightarrow OM \ge \frac{1}{3}R.$$

Vậy $M$ thuộc hình vành khăn được giới hạn bởi $2$ đường tròn $(O, R)$ và $\left(O, \dfrac{R}{3}\right)$ (không tính biên ngoài).

*Đảo lại:* Nếu $M$ thuộc hình vành khăn nói trên thì $OM \ge \dfrac{1}{3}R$. Ta có thể kẻ qua nó dây $AB$ sao cho $MA : MB = 1 : 2$. Thật vậy:

Vẽ đường tròn $\left(M, \dfrac{1}{3}R\right)$ và $\left(O, \dfrac{2}{3}R\right)$. Do $OM \ge \dfrac{1}{3}R = \dfrac{2}{3}R - \dfrac{1}{3}R$ (và $OM < R = \dfrac{2}{3}R + \dfrac{1}{3}R$, tức là $R' - r' \le d < R' + r'$) nên $2$ đường tròn trên giao nhau tại ít nhất $1$ điểm. Gọi $N$ là giao điểm. Kéo dài $ON$ cắt $(O)$ tại $A$, kéo dài $AM$ cắt $(O)$ tại điểm thứ hai là $B$.

Ta có:
$$\frac{NA}{OA} = \frac{R - \dfrac{2}{3}R}{R} = \frac{1}{3} = \frac{MN}{OB}.$$
Theo định lí Ta-lét đảo thì $MN \parallel OB$. Suy ra:
$$\frac{NA}{NO} = \frac{MA}{MB} \Rightarrow MA : MB = 1 : 2.$$

**Nhận xét:** Bài này được rất nhiều bạn giải theo nhiều cách khác nhau. Giải tốt bài này tiêu biểu có các bạn: Bùi Bá Hưng (Quảng Ninh), Nguyễn Xuân Kiện (Yên Bái), Chu Mạnh Dũng (Bắc Giang), Hà Quang Chiến (Phú Thọ), Nguyễn Đức Hải (Vĩnh Phúc), Hoàng Minh Hoàng (Hà Tây), Nguyễn Hoàng Long (Hải Phòng), Vũ Nhật Linh, Lê Cường, Trần Tất Đạt (Hà Nội), Vũ Việt Tài (Nam Định), Tào Hải Nhân (Thanh Hóa), Nguyễn Đình Quân (Nghệ An), Phạm Hồng Đức (Hà Tĩnh), Nguyễn Lương Huy (Đà Nẵng), Trần Tuấn Anh (Khánh Hòa), Chung Nhân Phú (TP HCM), Hoàng Thanh Lâm (An Giang), Nguyễn Hoàng Quân (Vĩnh Long)...

*Vũ Kim Thủy*

---

## Bài T6/235

**Đề bài.** Tìm hằng số $C > 0$ nhỏ nhất sao cho $\forall a_1, a_2, \dots, a_n > 0$ ta đều có:
$$\frac{1}{a_1} + \frac{2}{a_1 + a_2} + \dots + \frac{n}{a_1 + \dots + a_n} < C\left(\frac{1}{a_1} + \frac{1}{a_2} + \dots + \frac{1}{a_n}\right).$$

**Lời giải.** Trước hết ta chứng minh $C \ge 2$. Thật vậy chọn $a_i = i$ ta có:
$$\sum_{i=1}^n \frac{2}{i+1} < C \sum_{i=1}^n \frac{1}{i} \Leftrightarrow \frac{2}{n+1} < C + (C - 2)\sum_{i=2}^n \frac{1}{i}.$$

Nếu $C < 2$ thì khi cho $n \to \infty$ vế phải tiến đến $-\infty$ còn vế trái tiến tới $0$. Mâu thuẫn.

Bây giờ ta chứng minh với $C = 2$ thì bất đẳng thức đúng. Áp dụng bất đẳng thức Bunhiakopxki ta có:
$$\left(\sum_{i=1}^k \frac{i^2}{a_i}\right)\left(\sum_{i=1}^k a_i\right) \ge \left(\sum_{i=1}^k i\right)^2 = \frac{1}{4}k^2(k+1)^2$$
$$\Leftrightarrow \frac{k}{\sum_{i=1}^k a_i} \le \frac{4}{k(k+1)^2}\sum_{i=1}^k \frac{i^2}{a_i}.$$

Vậy:
$$\sum_{k=1}^n \frac{k}{\sum_{i=1}^k a_i} \le \sum_{k=1}^n \frac{4}{k(k+1)^2}\sum_{i=1}^k \frac{i^2}{a_i} = \sum_{k=1}^n \sum_{i=1}^k \frac{4i^2}{k(k+1)^2 a_i} = \sum_{i=1}^n \sum_{k=i}^n \frac{4i^2}{k(k+1)^2 a_i} = \sum_{i=1}^n \frac{1}{a_i}\sum_{k=i}^n \frac{4i^2}{k(k+1)^2}.$$

Ta có:
$$\frac{4}{k(k+1)^2} < \frac{4k + 2}{k^2(k+1)^2} = \frac{2}{k^2} - \frac{2}{(k+1)^2}.$$
Do đó:
$$\sum_{k=i}^n \frac{4i^2}{k(k+1)^2} < i^2\left(\frac{2}{i^2} - \frac{2}{(n+1)^2}\right) < \frac{2i^2}{i^2} = 2.$$

Thành thử:
$$\sum_{k=1}^n \frac{k}{\sum_{i=1}^k a_i} < 2\left(\sum_{i=1}^n \frac{1}{a_i}\right).$$

Vậy số $C$ cần tìm là $C = 2$.

**Nhận xét:** Các bạn có lời giải tương đối tốt: Nguyễn Thịnh, Lê Hồng Hà, Trần Nam Dũng, Đặng Đức Hạnh (Nghệ An); Phạm Hữu Thám, Nguyễn Văn Quang (Thanh Hóa); Nguyễn Ngọc Hải, Nguyễn Văn Dung (Đà Nẵng); Nguyễn Trung Kiên (Quảng Bình); Huỳnh Thế Khanh (Trà Vinh); Hà Duy Hưng (Hải Phòng).

*Đặng Hùng Thắng*

---

## Bài T7/235

**Đề bài.** Tìm giá trị lớn nhất của biểu thức:
$$F = \frac{a}{bcd + 1} + \frac{b}{cda + 1} + \frac{c}{dab + 1} + \frac{d}{abc + 1}$$
với $a, b, c, d \in [0,\, 1]$.

**Lời giải** *(của Trương Xuân Nghiêu, Vũ Hải Đông — Đắk Lắk; Lê Quốc Bảo, Nguyễn Ngọc Hải, Ngô Phong, Trần Quang Sơn, Nguyễn Anh Tuấn — Đà Nẵng; Cao Xuân Sinh, Hoàng Trung Tuyến — Thanh Hóa; Nguyễn Hà Duy — Hà Tây; Cao Thế Thụ — Vĩnh Phúc; Nguyễn Minh Phương — Phú Thọ; Nguyễn Kiên — Yên Bái; Ngô Anh Tuấn — Nghệ An; Nguyễn Hồng Dung — ĐHQG Hà Nội).*

Do $a, b, c, d \in [0,\, 1]$ nên:
$$F \le \frac{a}{abcd + 1} + \frac{b}{abcd + 1} + \frac{c}{abcd + 1} + \frac{d}{abcd + 1} = \frac{a + b + c + d}{abcd + 1} \tag{1}$$

Mặt khác, từ $a, b, c, d \in [0,\, 1]$ ta còn có:
$$a + b \le 1 + ab, \qquad c + d \le 1 + cd, \qquad ab + cd \le 1 + abcd.$$

Cộng ba bất đẳng thức trên, vế theo vế, ta được:
$$a + b + c + d \le 3 + abcd \tag{2}$$

Từ (1) và (2) suy ra:
$$F \le \frac{3 + abcd}{abcd + 1} \le 3 \tag{3}$$

Hơn nữa, với $a = b = c = 1$ và $d = 0$ thì $F = 3$. Kết hợp với (3) ta có $\max F = 3$.

**Nhận xét:**
1. Ngoài các bạn đã nêu tên ở trên, còn nhiều bạn giải tốt tiêu biểu như Lê Thế Tân (Đắk Lắk), Trần Huỳnh Thế Khanh (Trà Vinh), Trần Đình Học Hải, Chung Nhân Phú (TP HCM), Trần Tuấn Anh (Khánh Hòa), Phan Phú Đông (Đà Nẵng), Nguyễn Trần Mạnh Quân (Thừa Thiên Huế), Trần Đức Thuận (Quảng Bình), Nguyễn Đình Quân (Nghệ An), Vũ Đức Nghĩa (Thanh Hóa), Lê Văn Cường (Ninh Bình), Nguyễn Kỳ Nha (Nam Định), Bùi Xuân Hảo (Hà Tây), Phùng Đức Tuấn (Hải Dương), Hoàng Tùng (Bắc Ninh), Nguyễn Thanh Tú (Vĩnh Phúc), Lê Anh Tuấn (Phú Thọ), Nguyễn Quốc Tuấn (Tuyên Quang), Nguyễn Lê Lực (ĐHQG TP HCM), Lê Thanh Bình (ĐHSP Vinh), Bùi Mạnh Hùng, Phạm Quang Vinh (ĐHQG Hà Nội)...
2. Bằng phương pháp của Lời giải nêu trên, cũng như bằng một số phương pháp khá đơn giản khác, nhiều bạn đã giải đúng **Bài toán khái quát** sau:
   *"Xét các số $a_1, a_2, \dots, a_n \in [0,\, 1]$ ($n$ là số nguyên lớn hơn $1$ cho trước). Hãy tìm giá trị lớn nhất của biểu thức:*
   $$F = \frac{a_1}{a_2a_3\dots a_n + 1} + \sum_{i=2}^{n-1} \frac{a_i}{a_1\dots a_{i-1}a_{i+1}\dots a_n + 1} + \frac{a_n}{a_1a_2\dots a_{n-1} + 1}.$$
   *(Đáp số: $\max F = n - 1$.)"*

   Đặc biệt, bạn Phạm Quang Vinh (11B Khối PTCT – Tin ĐHKHTN – ĐHQG Hà Nội) đã đề xuất và, bằng phương pháp của Lời giải nêu trên, đã giải đúng **Bài toán tổng quát hơn** bài toán vừa nêu:
   *"Cho số nguyên $n > 1$ và cho số thực $\alpha > 0$. Xét $n$ số thực $a_1, a_2, \dots, a_n \in [0,\, \alpha]$. Hãy tìm giá trị lớn nhất của biểu thức:*
   $$F = \frac{a_1}{a_2a_3\dots a_n + \alpha^{n-1}} + \sum_{i=2}^{n-1} \frac{a_i}{a_1\dots a_{i-1}a_{i+1}\dots a_n + \alpha^{n-1}} + \frac{a_n}{a_1a_2\dots a_{n-1} + \alpha^{n-1}}."$$
3. Không ít bạn đã sử dụng phương pháp khảo sát hàm số để giải bài đã ra và đồng thời cho lời giải khá rườm rà, phức tạp.
4. Do mắc phải ít nhất một trong hai sai lầm dưới đây mà có $12$ bạn (trong tổng số $102$ bạn gửi Lời giải tới Tòa soạn) giải sai bài đã ra:
   - **Sai lầm 1:** Từ $F(a, b, c, d) \le G(a, b, c, d)$ $(*)$ suy ra: $F$ đạt giá trị lớn nhất khi và chỉ khi ở bất đẳng thức $(*)$ xảy ra dấu "$=$". (!)
   - **Sai lầm 2:** Khi xét các phân thức, không để ý tới điều kiện để các phân thức đó tồn tại. Chẳng hạn, có bạn đã viết lại $F$ dưới dạng $F = \dfrac{x}{bcd(bcd+1)} + \dfrac{x}{cda(cda+1)} + \dfrac{x}{dab(dab+1)} + \dfrac{x}{abc(abc+1)}$ với $x = abcd$, v.v.
5. Ngoài $12$ bạn nói trên, còn một bạn khác cũng giải sai bài toán do bạn đã hiểu $[0,\, 1]$ là tập hợp gồm hai phần tử: $0$ và $1$. (!)

*Nguyễn Khắc Minh*

---

## Bài T8/235

**Đề bài.** Cho hai đa thức với hệ số thực $P(x)$ và $Q(x)$, trong đó $P(x)$ là đa thức bậc $3$ tùy ý, $Q(x)$ là tam thức bậc $2$ không có nghiệm thực. Chứng minh rằng nếu đồ thị hàm số $y = \dfrac{P(x)}{Q(x)}$ có ba điểm uốn thì ba điểm uốn của nó nằm trên một đường thẳng.

**Lời giải** *(Trần Nam Dũng — PBC, Nghệ An; Phùng Đức Tuấn — PTNK Hải Dương; Nguyễn Đức Mạnh — Đông Anh, Hà Nội...).*

Giả sử $Q(x) = ax^2 + bx + c$, $a \ne 0$. Khi đó:
$$[Q'(x)]^2 - 2Q(x)Q''(x) \equiv b^2 - 4ac < 0.$$

Theo giả thiết thì tồn tại các nhị thức bậc nhất $G(x)$ và $R(x)$ sao cho $P(x) = Q(x)G(x) + R(x)$. *(Chú ý: $Q''(x) \equiv 2a$; $R'(x) \equiv \text{const}$.)*

Suy ra:
$$y = G(x) + \frac{R(x)}{Q(x)}, \qquad y'' = \left(\frac{R(x)}{Q(x)}\right)''.$$

Vậy $y''(x) = 0 \Leftrightarrow 2R(x)[Q'(x)]^2 - 2Q(x)Q'(x)R'(x) - Q(x)R(x)Q''(x) = 0$
$$\Leftrightarrow \frac{2R(x)}{Q(x)}\left([Q'(x)]^2 - 2Q(x)Q''(x)\right) = 2Q'(x)R'(x) - 3R(x)Q''(x).$$

Đặt $y_1(x) = \dfrac{R(x)}{Q(x)}$, ta có:
$$2y_1(x)(b^2 - 4ac) = 2Q'(x)R'(x) - 3R(x)Q''(x)$$
$$\Leftrightarrow y_1(x) = \frac{1}{2(b^2 - 4ac)}\left(2Q'(x)R'(x) - 3R(x)Q''(x)\right).$$

Nhận xét rằng bậc của $2Q'(x)R'(x) - 3R(x)Q''(x)$ không vượt quá $1$, nên $2Q'(x)R'(x) - 3R(x)Q''(x) \equiv \alpha x + \beta$.

Vậy khi $y''(x) = 0$ thì:
$$y(x) = G(x) + \frac{1}{2(b^2 - 4ac)}(\alpha x + \beta),$$
là hàm bậc nhất theo $x$, tức là các điểm uốn của đồ thị nằm trên một đường thẳng (đpcm).

*(Chú thích: trong bản in gốc có nhầm dấu $+$ thay cho $-$ trước $3R(x)Q''(x)$ và kí hiệu tắt $y(x)$ thay cho phần phân thức $\frac{R(x)}{Q(x)}$; vì $G(x)$ là hàm bậc nhất nên khi cộng thêm $G(x)$ kết luận vẫn hoàn toàn đúng.)*

**Nhận xét:** Các bạn có lời giải tốt: Lê Văn An (PBC, Nghệ An), Trần Đức Thuận (PTNK, Quảng Bình), Hà Duy Hưng (PTNK Hải Phòng), Hoàng Trung Tuyến (Hà Trung, Thanh Hóa), Trần Huỳnh Thế Khanh (Trà Vinh), Nguyễn Đăng Triển (Cao Lãnh, Đồng Tháp), Lê Hoàng Tuấn (TP HCM).

*Nguyễn Văn Mậu*

---

## Bài T9/235

**Đề bài.** Giả sử $M$ là một điểm bất kỳ nằm trong mặt phẳng của một tam giác đều $ABC$. Gọi $x, y, z$ là khoảng cách từ $M$ đến các đỉnh và $p, q, r$ là khoảng cách từ $M$ đến các cạnh của tam giác. Chứng minh rằng ta luôn có:
$$p^2 + q^2 + r^2 \ge \frac{1}{4}(x^2 + y^2 + z^2) \tag{*}$$
Đồng thời hãy chứng tỏ rằng bất đẳng thức $(*)$ là đặc trưng của các tam giác đều, theo nghĩa: Với mọi tam giác $ABC$ không đều, ta luôn tìm được một điểm $M$ trong mặt phẳng tam giác sao cho $(*)$ không đúng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-t9-235.svg' | relative_url }}" alt="Hình vẽ giải bài T9/235 — Tam giác đều ABC và tam giác hình chiếu A'B'C' của điểm M">
  <figcaption>Hình vẽ giải bài T9/235</figcaption>
</figure>

**Lời giải** *(Dựa theo Vũ Duy Tuấn, 11A, PTTHNK Ngô Sĩ Liên, Bắc Giang).*

a) Nếu điểm $M$ trùng với một trong các đỉnh $A, B, C$ thì dễ thấy $(*)$ đúng. Xét trường hợp $M$ không trùng với bất kỳ đỉnh nào của tam giác. Gọi $A', B', C'$ lần lượt là hình chiếu vuông góc của $M$ trên các đường thẳng chứa các cạnh $BC, CA, AB$ và $G'$ là trọng tâm của hệ ba điểm $\{A', B', C'\}$. Theo công thức Lépnít, ta có:
$$MA'^2 + MB'^2 + MC'^2 = 3MG'^2 + \frac{1}{3}(B'C'^2 + C'A'^2 + A'B'^2) \ge \frac{1}{3}(B'C'^2 + C'A'^2 + A'B'^2) \tag{1}$$

Mặt khác, tam giác $AB'C'$ nội tiếp đường tròn đường kính $MA = x$, có góc $\widehat{B'AC'} = 60^\circ$ hoặc $120^\circ$, nên ta được (định lý hàm sin):
$$B'C' = MA\sin 60^\circ (= MA\sin 120^\circ) = \frac{x\sqrt{3}}{2}, \quad \text{hay là } B'C'^2 = \frac{3x^2}{4}.$$

Chứng minh tương tự:
$$C'A'^2 = \frac{3y^2}{4} \quad \text{và} \quad A'B'^2 = \frac{3z^2}{4} \tag{2}$$

Từ (1) và (2), ta được:
$$p^2 + q^2 + r^2 = \frac{1}{4}(x^2 + y^2 + z^2) + 3MG'^2 \tag{3}$$

Do đó ta thu được bất đẳng thức $(*)$ (đpcm).

Dễ thấy rằng dấu đẳng thức đạt được khi và chỉ khi $M$ là điểm sao cho $M$ trùng với trọng tâm $G'$ của tam giác chiếu $A'B'C'$ của nó trên tam giác $ABC$, và do đó $M \equiv G$, điểm trọng tâm của tam giác đều $ABC$, nghĩa là $M \equiv$ tâm $O$ của tam giác đều $ABC$.

b) Giả sử tam giác $ABC$ không đều. Chọn $M$ là trọng tâm tam giác. Khi đó:
$$\frac{1}{4}x^2 = \left(\frac{1}{2}MA\right)^2 = MA_0^2 \ge MA'^2 = p^2.$$
Tương tự: $\dfrac{1}{4}y^2 \ge q^2$ và $\dfrac{1}{4}z^2 \ge r^2$. Vì tam giác $ABC$ không đều nên trong ba bất đẳng thức trên phải có ít nhất một bất đẳng thức thực sự và do đó ta có:
$$p^2 + q^2 + r^2 < \frac{1}{4}(x^2 + y^2 + z^2),$$
nghĩa là $(*)$ không đúng. Nói khác đi là, bất đẳng thức $(*)$ là đặc trưng cho tam giác đều.

**Nhận xét:**
1. Có thể thiết lập hệ thức sau:
   $$4(p^2 + q^2 + r^2) - (x^2 + y^2 + z^2) = 3OM^2 \quad (\forall M) \tag{**}$$
   trong đó $O$ là tâm của tam giác đều $ABC$. Từ đó suy ra bất đẳng thức $(*)$ cần chứng minh là hệ quả trực tiếp của hệ thức $(**)$ ở trên. Có thể chứng minh $(**)$ từ hệ thức vectơ:
   $$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = \frac{3}{2}\overrightarrow{MO} (= 3\overrightarrow{MG'})$$
   (và do đó trọng tâm $G'$ của hệ ba điểm $\{A', B', C'\}$ là trung điểm của $OM$).
2. Các bạn có lời giải tốt hơn cả, cũng là những bạn đã thiết lập được hệ thức $(**)$ như trên: Nguyễn Minh Phương (Phú Thọ), Nguyễn Quang Lộc (ĐHSP – ĐHQG Hà Nội), Nguyễn Mạnh Hà (ĐHKHTN – ĐHQG Hà Nội).
3. Việc chứng minh phần b) của bài toán, ngoài việc chỉ ra trọng tâm $G$ của một tam giác $ABC$ không đều, nhiều bạn chỉ ra tâm $I$ đường tròn nội tiếp một tam giác $ABC$ không đều cũng là điểm không thỏa mãn bất đẳng thức $(*)$.
4. Bạn Nguyễn Minh Phương và bạn Bùi Minh Thiện (12C, PTTH Chuyên, Trà Vinh) còn đề xuất và giải đúng bài toán tương tự trong không gian đối với tứ diện đều.

*Nguyễn Đăng Phát*

---

## Bài T10/235

**Đề bài.** Giả sử $M$ là một điểm thuộc mặt $BCD$ của một tứ diện $ABCD$. Một mặt phẳng bất kỳ cắt các cạnh $AB, AC, AD$ và đoạn $AM$ theo thứ tự ở $B', C', D'$ và $M'$. Chứng minh rằng:
$$AM + AM' < \max\{AB + AB',\; AC + AC',\; AD + AD'\}.$$

**Lời giải** *(của Ngô Anh Tuấn, 10A, CT, ĐHSP Vinh).* Để giải bài toán này, trước hết ta giải bài toán tương tự trong hình học phẳng:

a) *"Giả sử $M$ là một điểm thuộc cạnh $BC$ của một tam giác $ABC$. Một đường thẳng bất kỳ cắt các cạnh $AB, AC$ và đoạn $AM$ theo thứ tự ở $B', C'$ và $M'$. Thế thì ta có:*
$$AM + AM' < \max\{AB + AB',\; AC + AC'\} \tag{1}"$$

b) Đặc biệt, nếu đường thẳng đi qua $A$ cũng tức là $B', C'$ và $M'$ trùng nhau ở $A$; khi đó ta được:
$$AM < \max\{AB,\; AC\} \tag{2}$$

Thật vậy, nếu $AM \perp BC$ thì $AM < AB$ và $AM < AC$ và ta được (2). Nếu $AM \not\perp BC$ thì trong hai góc $\widehat{AMB}$ và $\widehat{AMC}$ ắt phải có một góc tù, do đó $AM$ nhỏ hơn một trong hai cạnh $AB$ hoặc $AC$ tùy theo góc tù đó đối diện với $AB$ hay $AC$ và ta thu được (2).

Bây giờ ta xét mệnh đề a). Xét hai trường hợp:

1) Nếu $B'C' \parallel BC$, không mất tổng quát, giả sử $AB' = \max\{AB', AC'\}$. Suy ra $AB = \max\{AB, AC\}$ và $AM' < AB'$, $AM < AB$. Do đó:
$$AM + AM' < AB + AB' = \max\{AB + AB',\; AC + AC'\}$$
và ta thu được (1).

2) Nếu $B'C' \not\parallel BC$, không mất tổng quát giả sử giao điểm của các đường thẳng $BC$ và $B'C'$ nằm trên các tia $CB$ và $C'B'$ (xem hình vẽ). Qua $M'$ dựng đường thẳng $PQ \parallel BC$, cắt $AB$ và $AC$ lần lượt ở $P$ và $Q$, ta được:
$$\frac{MB}{MC} = \frac{M'P}{M'Q} = \frac{S(AM'P)}{S(AM'Q)} < \frac{S(AM'B')}{S(AM'C')} = \frac{M'B'}{M'C'}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-t10-235-phang.svg' | relative_url }}" alt="Hình vẽ phẳng giải bài T10/235 — Dựng hình bình hành MBB''D và MCC''E">
  <figcaption>Hình vẽ trường hợp phẳng của bài T10/235</figcaption>
</figure>

Trên các tia $AB$ và $AC$ lần lượt lấy hai điểm $B''$ và $C''$ sao cho $B'B'' = AB$, $C'C'' = AC$ (tức $AB'' = AB + AB'$, $AC'' = AC + AC'$, và $BB'' = AB'$, $CC'' = AC'$). Sau đó dựng hai hình bình hành $MBB''D$ và $MCC''E$, gọi $N = (AM) \cap [DE]$ và $K = B''C'' \cap [DE]$.

Dễ thấy rằng $\triangle MDE = \triangle AB'C'$ và $MN = AM'$, do đó $AN = AM + AM'$. Ta có:
$$\frac{KD}{KE} = \frac{DB''}{EC''} = \frac{MB}{MC} < \frac{M'B'}{M'C'} = \frac{ND}{NE}.$$

Vì $K$ và $N$ đều thuộc đoạn $[DE]$ nên suy ra $KE > NE$ và do đó $N \in [KE]$, cũng tức là điểm $N$ thuộc miền tam giác $AB''C''$ (vì đoạn thẳng $KE$ nằm trong tam giác $AB''C''$). Từ đó ta được:
$$AN < \max\{AB'',\; AC''\}, \quad \text{hay } AM + AM' < \max\{AB + AB',\; AC + AC'\}.$$

Bây giờ ta trở lại bài toán không gian. Gọi $N = (BM) \cap [CD]$, $N' = (B'M') \cap [C'D']$ thế thì $N' \in (AN) = \text{mp}(ABM) \cap \text{mp}(ACD)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-t10-235-khong-gian.svg' | relative_url }}" alt="Hình vẽ không gian giải bài T10/235 — Tứ diện ABCD và mặt phẳng cắt">
  <figcaption>Hình vẽ không gian của bài T10/235</figcaption>
</figure>

Áp dụng mệnh đề a) vào hai tam giác $ABN$ và $ACD$, ta được:
$$AM + AM' < \max\{AB + AB',\; AN + AN'\} \tag{3}$$
$$AN + AN' < \max\{AC + AC',\; AD + AD'\} \tag{4}$$

Từ (3) và (4) suy ra:
$$AM + AM' < \max\{AB + AB',\; AC + AC',\; AD + AD'\} \quad \text{(đpcm)}.$$

**Nhận xét:**
1. Ngoài lời giải thông thường như trên, bạn Lê Hồng Hà (11A, CT ĐHSP Vinh) đã giải đúng và khá gọn bài toán trên bằng phương pháp vectơ: $M \in [BC] \Rightarrow \exists \alpha \in \mathbb{R}\; (0 < \alpha < 1)$ sao cho $\overrightarrow{AM} = \alpha\overrightarrow{AB} + (1 - \alpha)\overrightarrow{AC}$ và do đó $\exists \alpha, \beta \in \mathbb{R}: 0 < \alpha, \beta$ và $0 \le \alpha + \beta \le 1$ sao cho $\overrightarrow{AM'} = (1 - \beta)\overrightarrow{AB'} + \beta\overrightarrow{AC'}$. Từ đó suy ra:
   $$AM + AM' < \frac{1 + \alpha - \beta}{2}(AB + AB') + \frac{1 + \beta - \alpha}{2}(AC + AC') < \max\{AB + AB',\; AC + AC'\}.$$
   Sau cùng, sử dụng kết quả này vào việc giải bài toán trong không gian.
2. Lời giải của nhiều bạn khá dài dòng, không gọn (kể cả sử dụng phương pháp vectơ).

*Nguyễn Đăng Phát*

---

## Bài L1/235

**Đề bài.** Một hệ dao động như hình vẽ. Khung $ABCD$ gồm các thanh nhẹ có thể di động nhờ các khớp ở đỉnh. Ở vị trí cân bằng khung có dạng hình thoi, góc ở đỉnh là $2\alpha_0$. Bóp nhẹ hai đầu $B, D$ rồi thả ra.
1. Chứng minh vật dao động điều hòa.
2. Lập biểu thức tính tần số và chu kì dao động.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-l1-235.svg' | relative_url }}" alt="Hình vẽ giải bài L1/235 — Hệ dao động khung hình thoi ABCD gắn lò xo ngang BD">
  <figcaption>Hình vẽ giải bài L1/235</figcaption>
</figure>

**Hướng dẫn giải.**

1. Chọn trục $Ox$ hướng xuống như hình vẽ, gốc $O$ là vị trí cân bằng. Ở vị trí cân bằng của vật, lò xo bị nén một đoạn $\Delta l_0$, góc ở đỉnh hình thoi là $2\alpha_0$ và:
$$P - 2T_0\cos\alpha_0 = 0, \qquad 2T_0\sin\alpha_0 - F_{\text{đh}0} = 0.$$
Từ đó suy ra:
$$mg - \frac{k\Delta l_0}{\operatorname{tg}\alpha_0} = 0 \quad (\text{vì } F_{\text{đh}0} = k\Delta l_0) \tag{1}$$

Khi bóp nhẹ hai đầu $B, D$, lò xo bị nén thêm một đoạn $x'$, vật có li độ $x$ và góc ở đỉnh hình thoi là $2\alpha$, ta có $x' = \dfrac{x}{\operatorname{tg}\alpha}$. Tương tự như trên:
$$\vec{P} + 2\vec{T} = m\vec{a}, \qquad \vec{F}_{\text{đh}} + 2\vec{T} = \vec{0},$$
suy ra $P - 2T\cos\alpha = ma = mx''$ và $2T\sin\alpha - k(\Delta l_0 + x') = 0$, từ đó:
$$mg - \frac{k(\Delta l_0 + x')}{\operatorname{tg}\alpha} = mx'' \tag{2}$$

Từ (1) và (2) rút ra:
$$mx'' = -\frac{kx'}{\operatorname{tg}\alpha} \tag{3}$$

Vì $x' \ll BD$ nên $\alpha \approx \alpha_0$, ta được:
$$mx'' = -\frac{k}{\operatorname{tg}^2\alpha_0}x \quad \text{hay} \quad x'' + \omega^2 x = 0 \quad \text{với } \omega = \frac{1}{\operatorname{tg}\alpha_0}\sqrt{\frac{k}{m}}.$$
Vậy vật dao động điều hòa với tần số góc $\omega$.

2. Chu kì dao động của vật:
$$T = \frac{2\pi}{\omega} = 2\pi\operatorname{tg}\alpha_0\sqrt{\frac{m}{k}}.$$
Tần số dao động:
$$f = \frac{1}{2\pi\operatorname{tg}\alpha_0}\sqrt{\frac{k}{m}}.$$

**Nhận xét:** Các em có lời giải đúng và tốt tiêu biểu: Trần Hoàng Quân (Đà Nẵng), Hoàng Đức Thịnh (Nam Định), Tạ Thanh Sơn, Phạm Văn Tập (Hải Phòng), Nguyễn Việt Hùng (Tuyên Quang), Nguyễn Quang Trường, Nguyễn Cảnh Nguyên (Nghệ An), Trần Huỳnh Thế Khanh (Trà Vinh), Lê Văn Lịch (Thanh Hóa), Nguyễn Văn Nghĩa (Bắc Ninh), Lê Hoài Ân (Phú Yên), Nguyễn Thành Hưng (Quảng Ngãi), Trần Mai Sơn (Quảng Bình), Nguyễn Phương Dung (Huế), Lê Thanh Long (Tây Ninh).

*Mai Anh*

---

## Bài L2/235

**Đề bài.** Cho tụ điện $AB$ điện dung $C_1 = 2\,\mu\text{F}$ và điện tích $q_1 = 10^{-4}\text{ C}$ (bản $A$ mang điện dương) và tụ điện $DE$ điện dung $C_2 = 3\,\mu\text{F}$ và điện tích $q_2 = 3 \cdot 10^{-4}\text{ C}$ (bản $D$ mang điện dương; *bản in gốc ghi nhầm đơn vị là $\mu\text{F}$*). Hãy xác định hiệu điện thế $U_{AB}$ và $U_{DE}$ của các tụ điện trên và nói rõ bản nào mang điện dương trong các trường hợp sau đây:

a) Các tụ $AB$ và $DE$ để tách riêng (Hình a và b);
b) Bản $B$ nối với bản $D$ bằng dây dẫn (Hình c);
c) $B$ nối với $E$ (Hình d);
d) $A$ nối với $D$ và $B$ nối với $E$ (Hình e);
e) $A$ nối với $E$ và $B$ nối với $D$ (Hình f).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-03-l2-235.svg' | relative_url }}" alt="Sơ đồ nối tụ điện AB và DE trong các trường hợp a, b, c, d, e, f của bài L2/235">
  <figcaption>Các sơ đồ nối hai tụ điện AB và DE (Hình a – f)</figcaption>
</figure>

**Hướng dẫn giải.**

a) $U_{AB} = U_1 = \dfrac{q_1}{C_1} = 50\text{ V}$, bản $A$ mang điện dương.

$U_{DE} = U_2 = \dfrac{q_2}{C_2} = 100\text{ V}$, bản $D$ mang điện dương.

b) Các bản $A$ và $E$ cô lập nên điện tích của bản $A$ vẫn là $q_1$, mà bản $E$ vẫn là $-q_2$. Vậy điện tích của $C_1$ vẫn là $q_1$, của $C_2$ vẫn là $q_2$ nên $U_{AB}$ vẫn bằng $U_1 = 50\text{ V}$ và $U_{DE}$ vẫn bằng $U_2 = 100\text{ V}$. Các bản mang điện dương vẫn là $A$ và $D$; $U_{AE} = U_{AB} + U_{DE} = 150\text{ V}$.

c) Lập luận tương tự như b) ta có $U_{AB} = U_1 = 50\text{ V}$; $U_{DE} = U_2 = 100\text{ V}$. Các bản mang điện dương vẫn là $A$ và $D$; $U_{AD} = U_{AB} + U_{ED} = -50\text{ V}$.

d) Gọi $q'_1$ và $q'_2$ lần lượt là điện tích của các bản $A$ và $D$ sau khi nối $A$ với $D$ và $B$ với $E$. Theo định luật bảo toàn điện tích ta có:
$$q'_1 + q'_2 = q_1 + q_2 \Rightarrow C_1 U + C_2 U = C_1 U_1 + C_2 U_2$$
(với $U = U'_{AB} = U'_{DE}$ sau khi nối dây). Suy ra:
$$U = \frac{C_1 U_1 + C_2 U_2}{C_1 + C_2} = 80\text{ V}.$$
Các bản mang điện dương là $A$ và $D$.

e) Vì $q_2 > q_1$ nên khi nối $A$ với $E$ và $B$ với $D$ thì sau khi trao đổi điện tích với nhau, các bản $B$ và $D$ đều mang điện dương với các giá trị lần lượt là $q'_1$ và $q'_2$, còn các bản $A$ và $E$ đều mang điện âm với các giá trị lần lượt là $-q'_1$ và $-q'_2$. Theo định luật bảo toàn điện tích:
$$q'_2 + q'_1 = q_2 - q_1 \Rightarrow C_2 U + C_1 U = C_2 U_2 - C_1 U_1$$
với $U = U'_{BA} = U'_{DE}$ sau khi nối dây:
$$U = \frac{C_2 U_2 - C_1 U_1}{C_1 + C_2} = 40\text{ V}.$$

**Nhận xét:** Các em có lời giải đầy đủ và đúng: Nguyễn Quang Tường, Phan Văn Đức (Nghệ An); Ngô Đắc Việt, Lê Thanh Minh (Huế); Phạm Văn Tập (Hải Phòng); Trần Huỳnh Thế Khanh (Trà Vinh).

*Mai Anh*
