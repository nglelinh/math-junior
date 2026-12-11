---
layout: thtt_article
title: "Sử dụng tọa độ vectơ để giải một số bài toán đại số"
slug: "05-su-dung-toa-do-vecto-de-giai-mot-so-bai-toan-dai-so"
section: "Phương pháp giải toán"
author: "Đỗ Thanh Sơn"
issue: 342
month: "12"
year: 2005
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/342/05-su-dung-toa-do-vecto-de-giai-mot-so-bai-toan-dai-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

*Đỗ Thanh Sơn (GV Khối chuyên Toán – Tin, ĐHKHTN – ĐHQG Hà Nội)*

Cho ba vectơ $\vec{u} = (x_1, y_1)$; $\vec{v} = (x_2, y_2)$; $\vec{w} = (x_3, y_3)$ thỏa mãn điều kiện $\vec{u} + \vec{v} + \vec{w} = \vec{0}$ (hoặc $\vec{w} = \vec{u} + \vec{v}$) ($*$). Độ dài các vectơ lần lượt là $u = \sqrt{x_1^2 + y_1^2}, v = \sqrt{x_2^2 + y_2^2}, w = \sqrt{x_3^2 + y_3^2}$. Khi đó $u + v \ge w$, hay:
$$\sqrt{x_1^2 + y_1^2} + \sqrt{x_2^2 + y_2^2} \ge \sqrt{x_3^2 + y_3^2}.$$
Đẳng thức xảy ra khi và chỉ khi $\vec{u} \uparrow\uparrow \vec{v}$, hay $\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2} > 0$.

**Phương pháp:** Khi gặp các bài toán đại số mà mỗi biểu thức dưới dấu căn bậc hai $\sqrt{A}, \sqrt{B}, \dots$ được biểu diễn dưới dạng tổng của hai bình phương $\sqrt{A} = \sqrt{A_1^2 + A_2^2}, \sqrt{B} = \sqrt{B_1^2 + B_2^2}, \dots$, ta thiết lập các vectơ có tọa độ thích hợp trong hệ trục tọa độ Descartes $Oxy$ sao cho độ dài của chúng tương ứng bằng $\sqrt{A}, \sqrt{B}, \dots$, rồi sử dụng bất đẳng thức tam giác hoặc bất đẳng thức về độ dài đường gấp khúc.

### Thí dụ 1
*Chứng minh rằng với mọi số thực $x$ ta có $\sqrt{x^2 + 2x + 2} + \sqrt{x^2 - 2x + 2} \ge 2\sqrt{2}$.*

**Lời giải.** Vế trái viết dưới dạng $\sqrt{(x + 1)^2 + 1} + \sqrt{(1 - x)^2 + 1}$. Chọn $\vec{u} = (x + 1, 1); \vec{v} = (1 - x, 1); \vec{w} = (2, 2) = \vec{u} + \vec{v}$. Khi đó $u = \sqrt{x^2 + 2x + 2}$, $v = \sqrt{x^2 - 2x + 2}$, $w = 2\sqrt{2}$. Từ BĐT tam giác $u + v \ge w$ ta có đpcm. Đẳng thức xảy ra khi $x = 0$.

### Thí dụ 2
*Với $a, b$ là các số thực tùy ý. Chứng minh rằng*
$$\sqrt{2b^2 - 6b + 9} + \sqrt{2b^2 - \frac{10ab}{3} + \frac{13a^2}{9}} + \frac{3}{2}\sqrt{\frac{13a^2}{9} - 4a + 4} \ge \frac{15\sqrt{13}}{13}. \tag{1}$$

**Lời giải.** Biến đổi:
$$\sqrt{2b^2 - 6b + 9} = \sqrt{b^2 + (b - 3)^2}; \qquad \sqrt{2b^2 - \frac{10ab}{3} + \frac{13a^2}{9}} = \sqrt{(b - a)^2 + \left(b - \frac{2a}{3}\right)^2}.$$
Xét các điểm $M\!\left(a, \dfrac{2a}{3}\right)$; $N(b, b)$; $A(0, 3)$; $B(2, 0)$. Khi đó $AN = \sqrt{b^2 + (b - 3)^2}$, $MN = \sqrt{(b - a)^2 + \left(b - \dfrac{2a}{3}\right)^2}$, $BM = \sqrt{\dfrac{13a^2}{9} - 4a + 4}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/342/figures/ppgt-hinh-1-toa-do.svg' | relative_url }}" alt="Hình minh họa Thí dụ 2 trên mặt phẳng tọa độ Oxy">
  <figcaption>Hình minh họa Thí dụ 2</figcaption>
</figure>

Giả sử $M_1$ được xác định bởi $\overrightarrow{BM} = -2\overrightarrow{BM_1}$ (2); $(d)$ là đường thẳng $2x - 3y = 0$ đi qua $M$; $(d') \parallel (d)$ và $(d')$ đi qua $M_1$. Từ (2) ta có $MM_1 = \dfrac{3}{2}BM$ và phương trình của $(d')$ là $2x - 3y - 9 = 0$. Gọi $H$ là giao điểm của $(d')$ với $AB$, ta thấy $AB \perp (d')$ tại $H$ và $AH = \dfrac{15\sqrt{13}}{13}$. Theo BĐT đường gấp khúc:
$$AN + NM + MM_1 \ge AM_1 \ge AH = \frac{15\sqrt{13}}{13}.$$
Đẳng thức xảy ra khi $M$ là giao điểm của $(d)$ với $AB$ và $N$ là giao điểm của $AB$ với $y = x$, tức là $(a, b) = \left(\dfrac{18}{13}, \dfrac{6}{5}\right)$.

### Thí dụ 3
*Tìm giá trị nhỏ nhất của hàm số $F(x) = \sqrt{2}\,|\cos x| + |\sin x + \cos x|$.*

**Lời giải.** Trên mặt phẳng $Oxy$, chọn $A(\cos x, 0); B(0, \cos x); C(-\sin x, 0)$. Ta có $AB = \sqrt{2}|\cos x|; BC = 1; CA = |\sin x + \cos x|$. Theo BĐT tam giác $AB + CA \ge BC$, suy ra $F(x) \ge 1$. Giá trị nhỏ nhất bằng $1$, đạt khi và chỉ khi $\cos x = 0 \iff x = \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$).

### Thí dụ 4
*Giải phương trình $\left|\sqrt{x^2 - 2x + 5} - \sqrt{x^2 - 6x + 10}\right| = \sqrt{5}$.*

**Lời giải.** Viết lại phương trình dưới dạng $\left|\sqrt{(x - 1)^2 + 4} - \sqrt{(x - 3)^2 + 1}\right| = \sqrt{5}$ (1). Lập các vectơ $\vec{u} = (x - 1, 2)$, $\vec{v} = (x - 3, 1)$, suy ra $\vec{w} = \vec{u} - \vec{v} = (2, 1)$ có $w = \sqrt{5}$. Áp dụng BĐT tam giác $|u - v| \le w$, dấu bằng xảy ra khi và chỉ khi $\dfrac{x - 1}{2} = x - 3 \iff x = 5$. Vậy PT có nghiệm duy nhất $x = 5$.

### Thí dụ 5
*Chứng minh $\sqrt{(a - c)^2 + (b - d)^2} \ge \dfrac{1}{2}\left(\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2}\right)$, trong đó $a, b, c, d$ là các số dương thỏa mãn điều kiện $\left|\dfrac{bc - ad}{ac + bd}\right| = \sqrt{3}$.*

**Lời giải.** Điều kiện viết lại là $\left|\dfrac{\frac{b}{a} - \frac{d}{c}}{1 + \frac{b}{a}\cdot \frac{d}{c}}\right| = \sqrt{3}$. Đặt $k_1 = \dfrac{b}{a} > 0, k_2 = \dfrac{d}{c} > 0$. Xét các điểm $A(a, b)$ thuộc tia $y = k_1 x$ ($x > 0$) và $B(c, d)$ thuộc tia $y = k_2 x$ ($x > 0$). Trong $\triangle OAB$ có $\widehat{AOB} = 60^\circ$ ta có $AB \ge \dfrac{1}{2}(OA + OB)$ (do $AB^2 = OA^2 + OB^2 - OA\cdot OB = \frac{1}{4}(OA + OB)^2 + \frac{3}{4}(OA - OB)^2 \ge \frac{1}{4}(OA + OB)^2$), suy ra đpcm. Đẳng thức xảy ra khi $OA = OB \iff a^2 + b^2 = c^2 + d^2$.

---

### Bài tập tự luyện

1. Chứng minh rằng:
   - a) $\sqrt{x^2 + 4} + 2\sqrt{x^2 - 4x + 5} \ge 5$ với mọi $x \le \dfrac{4}{3}$;
   - b) $\sqrt{x^2 + 4} + \dfrac{3}{2}\sqrt{x^2 + 2x + 2} \ge \dfrac{7\sqrt{5}}{6}$ với mọi $x \ge -\dfrac{2}{3}$ *(HD: Chọn $A(0, 2); B(-1, -1); M(x, 0)$ và $\overrightarrow{MB} = 2\overrightarrow{BM_1}$)*;
   - c) $\sqrt{a^2 - 4a + 8} + \sqrt{10b^2 - 18b + 9} + \sqrt{10b^2 - 2ab + a^2} \ge \sqrt{29}$ với mọi $a, b$ *(HD: Chọn $A(0, 3); B(2, -2); M(b, 3b); N(a, 0)$)*;
   - d) $\sqrt{10x^2 - 24x + 16} + \sqrt{13y^2 - 18xy + 10x^2} + \sqrt{13y^2 - 6yz + z^2} + \sqrt{z^2 - 12z + 40} \ge 6\sqrt{2}$ với mọi $x, y, z$ *(HD: Chọn $A(-2, 6); B(4, 0); M(0, z); N(2y, 3y); P(3x, x)$)*;
   - e) $\sqrt{5b^2 - 8b + 4} + \sqrt{5b^2 - 8ab + 5a^2} + 2\sqrt{5a^2 - 4a + 1} \ge \dfrac{6\sqrt{5}}{5}$ với mọi $a, b$.
2. Giải phương trình $\left|\sqrt{x^2 + 4x + 13} - \sqrt{x^2 - 2x + 2}\right| = 5$.
3. Tìm giá trị nhỏ nhất của các biểu thức:
   - a) $P = \sqrt{2}|\sin x| + |\sin x - \cos x|$;
   - b) $Q = \sqrt{x^2 - 4x + 13} + \sqrt{x^2 + 6x + 10}$;
   - c) $R = \sqrt{4a^2 - 2\sqrt{3}a + 1} + \dfrac{4}{3}\sqrt{4a^2 - 2\sqrt{3}a + 3}$ *(HD: Chọn $A(0, 1); B(\sqrt{3}, 0); M(a, \sqrt{3}a)$)*.

---

### Thông tin thêm về kết quả cuộc thi giải Toán – Vật lí trên THTT *(tr. 9)*
Trong số 341 (11/2005), do sơ suất khi xử lí trên máy đã bỏ sót số điểm của bạn **Võ Văn Tuấn**, lớp 8A5, THCS Nguyễn Du, Krông Buk, Đăk Lăk. Tòa soạn thông báo bạn **Võ Văn Tuấn** đạt **Giải Nhất môn Toán** trong cuộc thi này và đã gửi Bằng chứng nhận cùng giải thưởng tới bạn. — *THTT*
