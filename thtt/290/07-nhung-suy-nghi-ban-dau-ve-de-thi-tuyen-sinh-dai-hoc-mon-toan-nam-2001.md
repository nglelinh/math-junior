---
layout: thtt_article
title: "Những suy nghĩ ban đầu về đề thi tuyển sinh đại học môn toán — năm 2001"
slug: "07-nhung-suy-nghi-ban-dau-ve-de-thi-tuyen-sinh-dai-hoc-mon-toan-nam-2001"
section: "Chuẩn bị thi vào đại học"
author: "Lê Thống Nhất"
issue: 290
month: "08"
year: 2001
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/290/07-nhung-suy-nghi-ban-dau-ve-de-thi-tuyen-sinh-dai-hoc-mon-toan-nam-2001/
---

*Mùa thi tuyển sinh vào đại học năm 2001 vừa khép lại. Đây là mùa thi đầu tiên thực hiện quy định về giảm tải của Bộ Giáo dục và Đào tạo. Tuy nhiên ở một số đề thi chưa thấy sự giảm tải chút nào. Ở đây chỉ xin điểm một vài suy nghĩ ban đầu.*

## 1. Một số bài toán hay

### Thí dụ 1 (Câu $V_2$ – ĐHGT-VT Hà Nội)

*Tìm $a$ để hệ sau có nghiệm:*

$$\begin{cases} x + y \le 2 \\ x + y + \sqrt{2x(y - 1) + a} = 2 \end{cases}$$

**Nhận xét.** Đề bài ra "hơi thừa" bất phương trình $x + y \le 2$. Ta có:

$$x + y + \sqrt{2x(y - 1) + a} = 2 \Leftrightarrow \sqrt{2x(y - 1) + a} = 2 - (x + y)$$

$$\Leftrightarrow \begin{cases} 2 - (x + y) \ge 0 \\ 2x(y - 1) + a = [2 - (x + y)]^2 \end{cases} \Leftrightarrow \begin{cases} x + y \le 2 & (1) \\ (x - 1)^2 + (y - 2)^2 = a + 1 & (2) \end{cases}$$

- Nếu $a + 1 < 0$ thì $(2)$ vô nghiệm nên hệ vô nghiệm.
- Nếu $a + 1 = 0$ thì $(2) \Leftrightarrow x = 1$ và $y = 2$, không thỏa mãn $(1)$ nên hệ vô nghiệm.
- Nếu $a + 1 > 0$ thì các điểm $M(x; y)$ thỏa mãn $(2)$ thuộc đường tròn $(C)$ tâm $I(1; 2)$ bán kính $R = \sqrt{a + 1}$; mặt khác $M(x; y)$ thỏa mãn $(1)$ thuộc nửa mặt phẳng $(P)$. Điều kiện cần và đủ để hệ có nghiệm là $(C)$ có điểm chung với $(P)$:

$$R \ge d(I;\; x + y = 2) \Leftrightarrow \sqrt{a + 1} \ge \frac{\sqrt{2}}{2} \Leftrightarrow a \ge -\frac{1}{2}.$$

### Thí dụ 2 (Câu $II_2$ – ĐH Ngoại thương Hà Nội, khối A)

*Giải và biện luận phương trình:*

$$5^{x^2 + 2mx + 2} - 5^{2x^2 + 4mx + m + 2} = x^2 + 2mx + m$$

*trong đó $m$ là tham số.*

**Nhận xét.** Đặt $\begin{cases} u = 2x^2 + 4mx + m + 2 \\ v = x^2 + 2mx + 2 \end{cases}$ thì $u - v = x^2 + 2mx + m$ nên phương trình có dạng:

$$5^v - 5^u = u - v \Leftrightarrow 5^v + v = 5^u + u.$$

Xét $f(t) = 5^t + t$ hiển nhiên đồng biến trên $\mathbb{R}$ nên $f(v) = f(u) \Leftrightarrow u = v \Leftrightarrow x^2 + 2mx + m = 0$ $(*)$. Bài toán đưa về giải và biện luận phương trình $(*)$ thật dễ dàng.

### Thí dụ 3 (Câu V – ĐHQG Hà Nội – Khối D)

*Biết rằng $a, b, c$ là các số dương. Chứng minh rằng:*

$$\sqrt{\frac{a^3}{b^3}} + \sqrt{\frac{b^3}{c^3}} + \sqrt{\frac{c^3}{a^3}} \ge \frac{a}{b} + \frac{b}{c} + \frac{c}{a}.$$

**Nhận xét.** Ta áp dụng bất đẳng thức Côsi cho 3 số dương thì:

$$\sqrt{\frac{a^3}{b^3}} + \sqrt{\frac{a^3}{b^3}} + 1 \ge 3\frac{a}{b}; \qquad \sqrt{\frac{b^3}{c^3}} + \sqrt{\frac{b^3}{c^3}} + 1 \ge 3\frac{b}{c}; \qquad \sqrt{\frac{c^3}{a^3}} + \sqrt{\frac{c^3}{a^3}} + 1 \ge 3\frac{c}{a}.$$

Từ đó ta có:

$$2\left(\sqrt{\frac{a^3}{b^3}} + \sqrt{\frac{b^3}{c^3}} + \sqrt{\frac{c^3}{a^3}}\right) + 3 \ge 2\left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right) + \left(\frac{a}{b} + \frac{b}{c} + \frac{c}{a}\right).$$

Mặt khác $\dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a} \ge 3$ nên từ đó suy ra điều phải chứng minh.

Với con đường trên ta cũng làm được bài ĐHQG Hà Nội – Khối A – năm 2000 (*"Với $a + b + c = 0$, chứng minh $8^a + 8^b + 8^c \ge 2^a + 2^b + 2^c$"*): áp dụng Côsi cho $8^a + 1 + 1 \ge 3 \cdot 2^a$ (tương tự cho $b, c$) rồi cộng lại và dùng $2^a + 2^b + 2^c \ge 3$.

Câu hỏi đặt ra là: *"Phải chăng với $\alpha > 1$ thì $\left(\dfrac{a}{b}\right)^\alpha + \left(\dfrac{b}{c}\right)^\alpha + \left(\dfrac{c}{a}\right)^\alpha \ge \dfrac{a}{b} + \dfrac{b}{c} + \dfrac{c}{a}$?"*

### Thí dụ 4 (Câu 8 – ĐH Xây dựng, Hà Nội)

*Cho các số $x, y, z$ thay đổi trên $[0; 1]$ và thỏa mãn điều kiện $x + y + z = \dfrac{3}{2}$. Tìm giá trị nhỏ nhất của $A = \cos(x^2 + y^2 + z^2)$.*

**Nhận xét.** Ta thấy ngay $0 < x^2 + y^2 + z^2 \le x + y + z = \dfrac{3}{2} < \dfrac{\pi}{2}$, nên để tìm giá trị nhỏ nhất của $A$ ta đi tìm giá trị lớn nhất của $F = x^2 + y^2 + z^2$.

*Cách đại số:* Vì $x + y + z = \dfrac{3}{2}$ và $x, y, z \in [0; 1]$ nên ít nhất có một trong ba số thuộc $\left[\dfrac{1}{2}; 1\right]$; giả sử đó là $z$. Khi đó $x + y = \dfrac{3}{2} - z$:

$$x^2 + y^2 + 2xy = \frac{9}{4} - 3z + z^2 \Leftrightarrow x^2 + y^2 + z^2 = 2z^2 - 3z + \frac{9}{4} - 2xy \le 2z^2 - 3z + \frac{9}{4} = t(z).$$

Xét $t(z)$ với $z \in \left[\dfrac{1}{2}; 1\right]$ thì $t(z) \le \dfrac{5}{4}$ (đẳng thức xảy ra khi $z = \dfrac{1}{2}$ hoặc $z = 1$). Từ đó $x^2 + y^2 + z^2 \le \dfrac{5}{4}$, đẳng thức xảy ra $\Leftrightarrow \{x, y, z\} = \left\{0;\; \dfrac{1}{2};\; 1\right\}$. Vậy $A$ nhỏ nhất bằng $\cos\dfrac{5}{4}$.

*Cách hình học:* Trong hệ trục tọa độ $Oxyz$, các điểm $M(x; y; z)$ thỏa mãn giả thiết thuộc hình lập phương đơn vị đồng thời thuộc mặt phẳng $x + y + z = \dfrac{3}{2}$, do đó $M$ thuộc thiết diện lục giác đều $ENLQPH$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/thi-du-4-lap-phuong.svg' | relative_url }}" alt="Thiết diện lục giác đều ENLQPH của hình lập phương đơn vị cắt bởi mặt phẳng x+y+z=3/2">
  <figcaption>Thiết diện lục giác đều $ENLQPH$ của hình lập phương cắt bởi mặt phẳng $x + y + z = \frac{3}{2}$</figcaption>
</figure>

Ta có $F = x^2 + y^2 + z^2 = OM^2$ nên $F$ lớn nhất $\Leftrightarrow M \in \{E; N; L; Q; P; H\}$. Khi đó $F = \dfrac{5}{4}$, suy ra giá trị nhỏ nhất của $A$ là $\cos\dfrac{5}{4}$.

*(Kỳ sau: 2. Những tranh luận về đề thi và đáp án.)*
