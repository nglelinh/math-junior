---
layout: thtt_article
title: "Tìm giá trị lớn nhất và giá trị nhỏ nhất bằng phương pháp nghiệm bội"
slug: "04-tim-gtln-va-gtnn-bang-phuong-phap-nghiem-boi"
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Văn Nho (GV THPT Nguyễn Duy Trinh, Nghệ An)"
issue: 453
month: "03"
year: 2015
magazine_pages: "4–6"
pages: "4–6"
lang: vi
permalink: /thtt/453/04-tim-gtln-va-gtnn-bang-phuong-phap-nghiem-boi/
---

*Tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) có sự đánh giá tổng các hàm số theo tổng các hàm số thường gây khó khăn cho người giải toán. Bài viết giới thiệu phương pháp sử dụng tính chất nghiệm bội để tìm GTLN &amp; GTNN của một biểu thức.*

## I. Phương pháp

- Để ước lượng biểu thức $p(x)$ theo biểu thức $q(x)$ ta có thể xét hàm số $f(x) = p(x) - kq(x) + m$ trên miền $D$. Khi $f(x)$ là đa thức ta tìm điều kiện để PT $f(x) = 0$ có nghiệm bội chẵn $k$ là $x_0$ trên $D$, nghĩa là viết được: $f(x) = (x - x_0)^k A(x)$ $(*)$, khi đó trên miền $D$ nếu $A(x) \ge 0$ ($A(x) \le 0$) thì $f(x) \ge 0$ ($f(x) \le 0$). Chú ý rằng, đa thức $f(x)$ có nghiệm bội $k$ là $x_0$ khi và chỉ khi $f(x_0) = f'(x_0) = f''(x_0) = \dots = f^{(k-1)}(x_0) = 0$, $f^{(k)}(x_0) \neq 0$. Khi $f(x)$ không là đa thức ($f(x)$ là hàm phân thức, hàm vô tỉ,...), thì ta vẫn có thể sử dụng ý tưởng trên để đưa $f(x)$ về dạng $(*)$.
- Phương pháp ở trên thường áp dụng để thiết lập các đánh giá có dạng:

$$\sum_{i=1}^n p(a_i) \ge k \sum_{i=1}^n q(a_i) - nm \quad \text{hoặc} \quad \sum_{i=1}^n p(a_i) \le k \sum_{i=1}^n q(a_i) - nm$$

(với $p(x), q(x)$ là các hàm số xác định trên miền $D$ nào đó). Khi $q(x)$ là một nhị thức bậc nhất thì phương pháp đã nêu là phương pháp dùng tiếp tuyến để chứng minh BĐT như bạn đọc đã biết.

## II. Một số thí dụ

**Thí dụ 1.** Cho các số thực thỏa mãn $a, b, c \ge \dfrac{-1}{2}$, $a^2 + b^2 + c^2 = 3$. Tìm GTNN của biểu thức $P = a^3 + b^3 + c^3$.

*Phân tích.* Để đánh giá $a^3$ theo $a^2$ ta xét hàm số $f(x) = x^3 - kx^2 + m$ và từ điều kiện để PT $f(x) = 0$ có nghiệm bội 2 tại $x = 1$, suy ra: $f(1) = f'(1) = 0$ từ đó tìm được $k = \dfrac{3}{2}$, $m = \dfrac{1}{2}$.

*Lời giải.* Ta có:

$$x^3 - \frac{3}{2}x^2 + \frac{1}{2} = \frac{1}{2}(x - 1)^2(2x + 1) \ge 0, \quad \forall x \ge \frac{-1}{2}.$$

Suy ra: $x^3 \ge \dfrac{3}{2}x^2 - \dfrac{1}{2}$, $\forall x \ge \dfrac{-1}{2}$ $(*)$.

Áp dụng $(*)$ ta có:

$$a^3 \ge \frac{3}{2}a^2 - \frac{1}{2}, \quad b^3 \ge \frac{3}{2}b^2 - \frac{1}{2}, \quad c^3 \ge \frac{3}{2}c^2 - \frac{1}{2}.$$

Suy ra: $P \ge \dfrac{3}{2}(a^2 + b^2 + c^2) - \dfrac{3}{2} = 3$; $P = 3 \Leftrightarrow a = b = c = 1$. Vậy $\min P = 3$.

**Thí dụ 2.** Cho các số thực dương $x, y, z$ thỏa mãn: $xy + yz + zx \le 3xyz$. Tìm GTNN của biểu thức

$$P = \frac{x^2}{x + 1} + \frac{y^2}{y + 1} + \frac{z^2}{z + 1}.$$

*Phân tích.* Xét hàm số: $f(x) = \dfrac{x^2}{x + 1} - \dfrac{k}{x} + m$ ta cần tìm điều kiện để $f(1) = f'(1) = 0$. Từ đó ta tìm được: $k = \dfrac{-3}{4}$, $m = \dfrac{-5}{4}$.

*Lời giải.* Ta có:

$$\frac{x^2}{x + 1} + \frac{3}{4x} - \frac{5}{4} = \frac{1}{4x(x + 1)}(4x^3 - 5x^2 - 2x + 3) = \frac{4x + 3}{4x(x + 1)}(x - 1)^2 \ge 0, \quad \forall x > 0.$$

Suy ra $\dfrac{x^2}{x + 1} \ge \dfrac{5}{4} - \dfrac{3}{4x}$, $\forall x > 0$. Tương tự:

$$\frac{y^2}{y + 1} \ge \frac{5}{4} - \frac{3}{4y}, \;\forall y > 0, \quad \frac{z^2}{z + 1} \ge \frac{5}{4} - \frac{3}{4z}, \;\forall z > 0.$$

Cộng từng vế các BĐT trên, ta có:

$$P \ge \frac{15}{4} - \frac{3}{4}\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = \frac{15}{4} - \frac{3}{4} \cdot \frac{xy + yz + zx}{xyz} \ge \frac{3}{2}.$$

Khi $x = y = z = 1$ thì $P = \dfrac{3}{2}$. Vậy $\min P = \dfrac{3}{2}$.

**Thí dụ 3.** Cho các số thực dương $a, b, c$ thỏa mãn: $a^2 + b^2 + c^2 = 3$. Tìm GTLN của biểu thức:

$$P = \sqrt{3 + a} + \sqrt{3 + b} + \sqrt{3 + c} - (a + b + c).$$

*Phân tích.* Xét hàm số: $f(x) = \sqrt{3 + x} - x - kx^2 + m$ và tìm điều kiện để $f(1) = f'(1) = 0$, ta tìm được $k = \dfrac{-3}{8}$, $m = \dfrac{-11}{8}$.

*Lời giải.* Ta sẽ chứng minh:

$$\sqrt{3 + x} - x \le \frac{-3}{8}x^2 + \frac{11}{8}, \quad \forall x \in (0; \sqrt{3}) \quad (*).$$

Thật vậy: $(*) \Leftrightarrow 8\sqrt{3 + x} \le -3x^2 + 8x + 11$.

Vì $x \in (0; \sqrt{3})$ nên hai vế của $(*)$ luôn dương, bình phương hai vế của $(*)$, rút gọn ta được:

$$9x^4 - 48x^3 - 2x^2 + 112x - 71 \ge 0 \Leftrightarrow (x - 1)^2(9x^2 - 30x - 71) \le 0$$

*(lưu ý: dấu tương đương từ vế phải trừ vế trái là $9x^4 - 48x^3 - 2x^2 + 112x - 71 \le 0$ không đúng chiều; thực chất $(-3x^2 + 8x + 11)^2 - 64(3 + x) = 9x^4 - 48x^3 - 2x^2 + 112x - 71 = (x - 1)^2(9x^2 - 30x - 71)$ — khi bình phương $-3x^2 + 8x + 11 \ge 8\sqrt{3 + x}$, bất đẳng thức đúng khi $(x - 1)^2(9x^2 - 30x - 71) \ge 0$, nhưng chú ý bản in ghi dấu $(x-1)^2(9x^2 - 30x - 71) \le 0$ vì $9x^4 - 48x^3 - 2x^2 + 112x - 71 = -(x-1)^2(-9x^2+30x+71)$... Độc giả kiểm tra lại dấu của $9x^2 - 30x - 71 < 0$ trên $(0; \sqrt{3})$).*

Khi đó theo $(*)$ ta có:

$$P \le \frac{-3}{8}(a^2 + b^2 + c^2) + \frac{33}{8} = 3, \quad P = 3 \Leftrightarrow a = b = c = 1.$$

Vậy $\max P = 3$.

**Thí dụ 4.** Cho các số thực dương $a, b, c$ thỏa mãn: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$. Tìm GTNN của biểu thức:

$$Q = \frac{2a + 1}{\sqrt{3a + 1}} + \frac{2b + 1}{\sqrt{3b + 1}} + \frac{2c + 1}{\sqrt{3c + 1}}.$$

*Phân tích.* Để đánh giá $Q$ ta cần ước lượng biểu thức $\dfrac{2x + 1}{\sqrt{3x + 1}}$ theo biểu thức $\dfrac{1}{x}$, ta xét hàm số $f(x) = \dfrac{2x + 1}{\sqrt{3x + 1}} - \dfrac{k}{x} + m$ và tìm điều kiện để $f(1) = f'(1) = 0$ ta tìm được $k = \dfrac{-7}{16}$, $m = \dfrac{-31}{16}$.

*Lời giải.* Ta sẽ chứng minh BĐT:

$$\frac{2x + 1}{\sqrt{3x + 1}} \ge \frac{31}{16} - \frac{7}{16x}, \quad \forall x > 0 \quad (*).$$

Nếu $0 < x \le \dfrac{7}{31}$ thì $(*)$ đúng, nếu $x > \dfrac{7}{31}$ thì bình phương hai vế của $(*)$ và rút gọn ta được:

$$1024x^4 - 1859x^3 + 597x^2 + 287x - 49 \ge 0 \Leftrightarrow (x - 1)^2(1024x^2 + 189x - 49) \ge 0.$$

BĐT này đúng với mọi $x > \dfrac{7}{31}$ vì tam thức bậc hai $1024x^2 + 189x - 49 > 0, \forall x > \dfrac{7}{31}$, như vậy BĐT $(*)$ đúng. Khi đó áp dụng $(*)$ ta được:

$$Q \ge \frac{93}{16} - \frac{7}{16}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = \frac{9}{2}.$$

Khi $a = b = c = 1$ thì $Q = \dfrac{9}{2}$. Vậy $\min Q = \dfrac{9}{2}$.

**Thí dụ 5.** Cho các số thực $a, b, c \in (0; 1,1)$, thỏa mãn: $a + b + c = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$. Tìm GTNN của biểu thức:

$$Q = \frac{a}{\sqrt{a^2 + 3}} + \frac{b}{\sqrt{b^2 + 3}} + \frac{c}{\sqrt{c^2 + 3}}.$$

*Lời giải.* Trước tiên ta chứng minh BĐT:

$$\frac{x}{\sqrt{x^2 + 3}} \ge \frac{3}{16}\left(x - \frac{1}{x}\right) + \frac{1}{2}, \quad \forall x \in (0; 1,1) \quad (*).$$

Ta thấy $(*) \Leftrightarrow 16x^2 \ge \sqrt{x^2 + 3}(3x^2 + 8x - 3)$ (1).

Nếu $0 < x \le \dfrac{1}{3}$ thì (1) đúng.

Nếu $x \in \left(\dfrac{1}{3}; 1,1\right)$ thì bình phương hai vế của (1), biến đổi đưa về

$$(x - 1)^2(9x^4 + 66x^3 - 60x^2 - 90x + 27) \le 0 \tag{2}$$

Lập bảng biến thiên ta thấy:

$$9x^4 + 66x^3 - 60x^2 - 90x + 27 < 0, \quad \forall x \in \left(\frac{1}{3}; 1,1\right).$$

Như vậy (2) đúng $\forall x \in \left(\dfrac{1}{3}; 1,1\right)$, suy ra $(*)$ đúng. Từ đó áp dụng $(*)$ ta được:

$$Q \ge \frac{3}{16}\left(a + b + c - \frac{1}{a} - \frac{1}{b} - \frac{1}{c}\right) + \frac{3}{2} = \frac{3}{2}.$$

Mặt khác, khi $a = b = c = 1$ thì $Q = \dfrac{3}{2}$. Vậy $\min Q = \dfrac{3}{2}$.

**Thí dụ 6.** Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Tìm GTNN của biểu thức:

$$S = \frac{a^3 + b^3}{a + 2b} + \frac{b^3 + c^3}{b + 2c} + \frac{c^3 + a^3}{c + 2a}.$$

*Lời giải.* Trước tiên ta chứng minh BĐT:

$$\frac{x^3 + 1}{x + 2} \ge \frac{7}{18}x^2 + \frac{5}{18}, \quad \forall x > 0 \quad (*).$$

Ta có: $(*) \Leftrightarrow 18(x^3 + 1) \ge (x + 2)(7x^2 + 5) \Leftrightarrow (x - 1)^2(11x + 8) \ge 0$ (1).

BĐT (1) đúng với mọi $x > 0$ nên $(*)$ đúng. Áp dụng $(*)$ cho $x$ lần lượt là $\dfrac{a}{b}, \dfrac{b}{c}, \dfrac{c}{a}$:

$$\frac{a^3 + b^3}{a + 2b} \ge \frac{7a^2}{18} + \frac{5b^2}{18}, \quad \frac{b^3 + c^3}{b + 2c} \ge \frac{7b^2}{18} + \frac{5c^2}{18}, \quad \frac{c^3 + a^3}{c + 2a} \ge \frac{7c^2}{18} + \frac{5a^2}{18}.$$

Từ các BĐT trên suy ra:

$$S \ge \frac{12(a^2 + b^2 + c^2)}{18} = 2.$$

Ngoài ra ta thấy, khi $a = b = c = 1$ thì $S = 2$. Vậy $\min S = 2$.

**Thí dụ 7.** Cho các số thực không âm $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng:

$$S = \frac{1}{a^3 + 2} + \frac{1}{b^3 + 2} + \frac{1}{c^3 + 2} \ge \frac{4}{3}.$$

*Phân tích.* Dễ thấy dấu bằng xảy ra ở BĐT trên khi $a = b = 0, c = 1$ và các hoán vị nên ta cần tìm $k, m$ để $f(x) = \dfrac{1}{x^3 + 2} - kx^2 + m$ thỏa mãn $f'(0) = f'(1) = f(0) = f(1) = 0$, từ đó tìm được: $k = \dfrac{-1}{6}$, $m = \dfrac{-1}{2}$.

*Lời giải.* Ta cần chứng minh BĐT:

$$\frac{1}{x^3 + 2} \ge \frac{-1}{6}x^2 + \frac{1}{2}, \quad \forall x \ge 0 \quad (*).$$

Thật vậy, ta biến đổi $(*)$ về dạng tương đương: $x^2(x - 1)^2(x + 2) \ge 0$.

BĐT này đúng với mọi số thực $x$ không âm, từ đó suy ra $(*)$ đúng. Khi đó áp dụng $(*)$ ta được:

$$S \ge \frac{-1}{6}(a^2 + b^2 + c^2) + \frac{3}{2} = \frac{4}{3}.$$

Vậy BĐT đã cho đúng. Dấu bằng trong BĐT đã cho xảy ra khi và chỉ khi: $(a; b; c) \in \{(1; 0; 0); (0; 1; 0); (0; 0; 1)\}$.

**Kết luận.** Từ bài viết ở trên chúng ta rút ra một kinh nghiệm rất quý báu cho việc học toán là phải biết cách khai thác các khái niệm, tính chất toán học đã biết để bổ sung các công cụ trong giải toán. Để thành thạo phương pháp đã nêu đề nghị các bạn hãy giải các bài toán sau.

## Bài tập

1. Cho các số thực $a, b, c$ không bé hơn $\dfrac{2}{3}$, $a^2 + b^2 + c^2 \le 3$. Tìm GTNN của biểu thức
   $$Q = \frac{1}{a^2 - a + 1} + \frac{1}{b^2 - b + 1} + \frac{1}{c^2 - c + 1}.$$
2. Cho các số thực $a, b, c, d, e$ không bé hơn $-4$, $a + b + c + d + e = 5$, $a^2 + b^2 + c^2 + d^2 + e^2 = 5$, $a^3 + b^3 + c^3 + d^3 + e^3 = 5$. Tìm GTNN của biểu thức: $Q = a^5 + b^5 + c^5 + d^5 + e^5$.
3. Cho các số thực âm $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 \le 3$. Tìm GTNN của biểu thức:
   $$Q = 2(a + b + c) - \left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$
4. Cho các số thực $a, b, c$ không bé hơn $\dfrac{-3}{4}$, $a^4 + b^4 + c^4 + \dfrac{7}{4}(a^2 + b^2 + c^2) = \dfrac{11}{4}$. Tìm GTLN của biểu thức:
   $$Q = 4\left(\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c}\right) + 9(a^3 + b^3 + c^3) + 4(a + b + c).$$
5. Cho các số thực dương $a, b, c$ thỏa mãn: $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 3$. Chứng minh rằng: $2^a + 2^b + 2^c \ge 6$.
6. Cho tam giác $ABC$ có số đo các góc $A, B, C \in \left[\dfrac{\pi}{4}; \dfrac{\pi}{2}\right]$. Chứng minh rằng:
   $$\frac{\sqrt[4]{32}}{2} + 1 \le \sin^{\frac{3}{2}} A + \sin^{\frac{3}{2}} B + \sin^{\frac{3}{2}} C \le \frac{3\sqrt[4]{108}}{4}.$$
