---
layout: thtt_article
title: "Một số phương pháp giải một dạng toán tìm GTLN, GTNN"
slug: "mot-so-phuong-phap-giai-toan-tim-gtln-gtnn"
section: "Phương pháp giải toán"
author: "Trần Văn Hạnh (GV Đại học Phạm Văn Đồng, Quảng Ngãi)"
issue: 577
month: 7
year: 2025
magazine_pages: "31–38"
pages: "31–38"
lang: vi
permalink: /thtt/577/mot-so-phuong-phap-giai-toan-tim-gtln-gtnn/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/577/photos/sec-phuongphap.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong các kỳ thi học sinh giỏi, tuyển sinh lớp 10 chuyên Toán và mục *Đề ra kỳ này*, ta thường gặp bài toán: *Cho hai số thực $$x, y$$ thỏa mãn $$Ax^2 + By^2 + Cxy + Dx + Ey + F = 0$$ (*). Tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của biểu thức $$P = f(x, y)$$.* Tùy cấu trúc của (*) và $$f(x, y)$$, ta lựa chọn một trong năm phương pháp dưới đây.

## 1. Phương pháp hình học

Nếu (*) đưa được về phương trình đường tròn $$(x - x_0)^2 + (y - y_0)^2 = R^2$$ và $$P = f(x, y)$$ là phân thức bậc nhất (hoặc biểu thức bậc nhất) theo $$x, y$$, ta quy về điều kiện đường thẳng $$\Delta$$ cắt đường tròn $$(C)$$: $$d(I, \Delta) \le R$$.

**Thí dụ 1.1.** Cho $$x, y \in \mathbb{R}$$ thỏa $$x^2 + 4y^2 - 2x - 8y + 1 = 0$$. Tìm GTLN, GTNN của $$P = \dfrac{-2x + 10y - 14}{x + 2y + 1}$$.

**Lời giải.** Viết lại giả thiết: $$(x - 1)^2 + (2y - 2)^2 = 4$$. Đặt $$X = x - 1$$, $$Y = 2y - 2$$, ta có đường tròn $$(C): X^2 + Y^2 = 4$$ và

$$P = \frac{-2X + 5Y - 6}{X + Y + 4} \Leftrightarrow (P + 2)X + (P - 5)Y + 4P + 6 = 0 \quad (\Delta).$$

Đường thẳng $$\Delta$$ cắt $$(C)$$ khi và chỉ khi

$$\frac{\lvert 4P + 6 \rvert}{\sqrt{(P+2)^2 + (P-5)^2}} \le 2 \Leftrightarrow \lvert 2P + 3 \rvert \le \sqrt{2P^2 - 6P + 29} \Leftrightarrow P^2 + 9P - 10 \le 0 \Leftrightarrow -10 \le P \le 1.$$

- $$\max P = 1$$ khi $$X = -\dfrac{6}{5}, Y = \dfrac{8}{5} \Rightarrow x = -\dfrac{1}{5}, y = \dfrac{9}{5}$$.
- $$\min P = -10$$ khi $$X = \dfrac{16}{17}, Y = -\dfrac{30}{17} \Rightarrow x = \dfrac{33}{17}, y = \dfrac{2}{17}$$.

**Thí dụ 1.2.** Cho $$x, y \in \mathbb{R}$$ thỏa $$5x^2 + 2y^2 + 2xy = 9$$. Tìm GTLN, GTNN của $$P = \dfrac{x - 1}{4x - y + 9}$$.

**Lời giải.** Biến đổi $$(2x + y)^2 + (x - y)^2 = 9$$. Đặt $$X = 2x + y$$, $$Y = x - y$$ (suy ra $$x = \dfrac{X+Y}{3}$$, $$y = \dfrac{X-2Y}{3}$$), ta có $$(C): X^2 + Y^2 = 9$$ và

$$P = \frac{X + Y - 3}{3X + 6Y + 27} \Leftrightarrow (3P - 1)X + (6P - 1)Y + 27P + 3 = 0.$$

*(Theo cách giải trong bài với dấu $$-27$$ ở mẫu: $$d(O, \Delta) \le 3 \Leftrightarrow \lvert 9P - 1 \rvert \le \sqrt{45P^2 - 18P + 2} \Leftrightarrow 36P^2 \le 1 \Leftrightarrow -\dfrac{1}{6} \le P \le \dfrac{1}{6}$$, đạt $$\max P = \dfrac{1}{6}$$ tại $$(x, y) = (-1, -1)$$ và $$\min P = -\dfrac{1}{6}$$ tại $$(x, y) = \left(\dfrac{7}{5}, -1\right)$$).*

**Thí dụ 1.3.** Cho $$x, y \in \mathbb{R}$$ thỏa $$x^2 + y^2 - 2x - 4y + 4 = 0$$. Tìm GTLN, GTNN của $$P = x^2 + y^2 + 4x + 2y$$.

**Lời giải.** Từ giả thiết thay $$x^2 + y^2 = 2x + 4y - 4$$ vào $$P$$ được $$P = 6x + 6y - 4$$, tức $$\Delta: 6x + 6y - 4 - P = 0$$, và $$(C): (x-1)^2 + (y-2)^2 = 1$$ tâm $$I(1; 2)$$, bán kính $$R = 1$$. Điều kiện $$d(I, \Delta) \le 1$$:

$$\frac{\lvert 14 - P \rvert}{\sqrt{6^2 + 6^2}} \le 1 \Leftrightarrow 14 - 6\sqrt{2} \le P \le 14 + 6\sqrt{2}.$$

Đạt $$\max P = 14 + 6\sqrt{2}$$ tại $$\left(1 + \dfrac{1}{\sqrt{2}};\; 2 + \dfrac{1}{\sqrt{2}}\right)$$ và $$\min P = 14 - 6\sqrt{2}$$ tại $$\left(1 - \dfrac{1}{\sqrt{2}};\; 2 - \dfrac{1}{\sqrt{2}}\right)$$.

**Bài tập tương tự:**
1. Cho $$x^2 + y^2 - 2x + 4y = 0$$. Tìm GTLN, GTNN của $$P = (x+1)^2 + (y+1)^2$$.
2. Cho $$2x^2 + 2xy + y^2 = \dfrac{4}{5}$$. Tìm GTLN, GTNN của $$P = \dfrac{7x - 2y - 3}{4x + y + 3}$$ *(T6/569)*.

## 2. Phương pháp dùng điều kiện có nghiệm của phương trình bậc 2

Khi (*) và $$P = f(x, y)$$ đều thuần nhất bậc $$2$$ theo $$x, y$$, ta xét $$y = 0$$ riêng và với $$y \neq 0$$ đặt $$x = ty$$ rồi lấy $$\Delta \ge 0$$.

**Thí dụ 2.1** *(T5/560).* Cho $$2x^2 - 3xy + 4y^2 = 6$$. Tìm GTLN, GTNN của $$P = x^2 + 2y^2$$.

**Lời giải.** Nếu $$y = 0$$ thì $$P = 3$$. Với $$y \neq 0$$, đặt $$x = ty$$:

$$\frac{P}{6} = \frac{t^2 + 2}{2t^2 - 3t + 4} \Leftrightarrow (2P - 6)t^2 - 3Pt + 4P - 12 = 0.$$

Với $$P \neq 3$$, điều kiện $$\Delta = 9P^2 - 4(2P-6)(4P-12) \ge 0 \Leftrightarrow 23P^2 - 192P + 288 \le 0$$ cho

$$\min P = \frac{12\sqrt{2}}{4\sqrt{2} + 3} \quad \left(t = -\sqrt{2}\right), \qquad \max P = \frac{12\sqrt{2}}{4\sqrt{2} - 3} \quad \left(t = \sqrt{2}\right).$$

**Thí dụ 2.2** *(Bài toán 87, Số 567).* Cho $$x^2 - xy + y^2 = 4$$. Tìm GTLN, GTNN của $$P = x^2 + y^2$$.

**Lời giải.** Với $$y \neq 0$$, đặt $$x = ty$$: $$\dfrac{P}{4} = \dfrac{t^2+1}{t^2-t+1} \Leftrightarrow (P-4)t^2 - Pt + P - 4 = 0$$. Điều kiện $$\Delta = P^2 - 4(P-4)^2 \ge 0 \Leftrightarrow 3P^2 - 32P + 64 \le 0 \Leftrightarrow \dfrac{8}{3} \le P \le 8$$. Vậy $$\max P = 8$$ (khi $$x = y = \pm 2$$) và $$\min P = \dfrac{8}{3}$$ (khi $$x = -y = \pm \dfrac{2}{\sqrt{3}}$$).

**Thí dụ 2.3.** Cho $$9x^2 - 3xy + y^2 = 2$$. Tìm GTLN, GTNN của $$P = 9x^2 + 3xy + y^2$$.

**Lời giải.** Đặt $$x = ty$$: $$\dfrac{P}{2} = \dfrac{9t^2+3t+1}{9t^2-3t+1} \Leftrightarrow 9(P-2)t^2 - 3(P+2)t + P - 2 = 0$$. Điều kiện $$\Delta \ge 0 \Leftrightarrow 3P^2 - 20P + 12 \le 0 \Leftrightarrow \dfrac{2}{3} \le P \le 6$$. Vậy $$\max P = 6$$ (khi $$t = \dfrac{1}{3}$$) và $$\min P = \dfrac{2}{3}$$ (khi $$t = -\dfrac{1}{3}$$).

**Bài tập tương tự:**
1. Cho $$3x^2 - 2xy - y^2 = 5$$. Tìm GTLN, GTNN của $$P = x^2 + xy + 2y^2$$.
2. Cho $$x^2 + 2xy + 3y^2 = 2$$. Tìm GTLN, GTNN của $$P = 3x^2 + 10xy + 20y^2$$.

## 3. Phương pháp dùng dấu tam thức bậc hai

Khi (*) biến đổi được thành tam thức bậc hai theo một tổ hợp tuyến tính của $$x, y$$ bị chặn bởi bình phương không dương.

**Thí dụ 3.1.** Cho $$x, y > 0$$ thỏa $$x^2 + y^2 + xy - 3x - 3y + 2 = 0$$. Tìm GTLN của $$P = \dfrac{3x + 2y + 1}{x + y + 6}$$.

**Lời giải.** Nhân $$4$$ vào giả thiết: $$(2x + y)^2 - 6(2x + y) + 5 = -3(y - 1)^2 \le 0 \Rightarrow 1 \le 2x + y \le 5$$. Khi đó

$$P = 1 + \frac{2x + y - 5}{x + y + 6} \le 1.$$

Vậy $$\max P = 1$$ khi $$x = 2, y = 1$$.

**Thí dụ 3.2.** Cho $$x, y \ge 0$$ thỏa $$x^2 + y^2 + 2xy - x - 7y + 12 = 0$$. Tìm GTLN của $$P = x^3 + y^3$$.

**Lời giải.** Ta có $$(x+y)^2 - 7(x+y) + 12 = -6x \le 0 \Leftrightarrow 3 \le x + y \le 4$$. Do $$x, y \ge 0$$: $$P = (x+y)^3 - 3xy(x+y) \le (x+y)^3 \le 64$$. Vậy $$\max P = 64$$ khi $$x = 0, y = 4$$.

**Thí dụ 3.3.** Cho $$x, y > 0$$ thỏa $$3x^2 + 4y^2 + 4xy - 9x - 10y + 8 = 0$$. Tìm GTNN của $$P = \dfrac{7x + 11y + 13}{2x + 3y + 5}$$.

**Lời giải.** Biến đổi giả thiết: $$(x + 2y)^2 - 5(x + 2y) + 6 = -2(x - 1)^2 \le 0 \Leftrightarrow 2 \le x + 2y \le 3$$. Ta có $$P = 3 + \dfrac{x + 2y - 2}{2x + 3y + 5} \ge 3$$. Vậy $$\min P = 3$$ khi $$x = 1, y = \dfrac{1}{2}$$.

**Bài tập tương tự:**
1. Cho $$9x^2 + 21y^2 - 6xy - 18x - 18y + 13 = 0$$. Tìm GTLN, GTNN của $$P = 5(x+y) + 2024$$.
2. Cho $$9x^2 + 18y^2 + 24xy - 10x - 15y + 3 = 0$$. Tìm GTLN, GTNN của $$P = \dfrac{5}{2x + 3y + 5}$$.

## 4. Phương pháp lượng giác hóa

Khi (*) đưa về $$(x - x_0)^2 + (y - y_0)^2 = R^2$$, đặt $$x = x_0 + R\cos\alpha$$, $$y = y_0 + R\sin\alpha$$ ($$\alpha \in [0; 2\pi)$$).

**Thí dụ 4.1** *(Đề TSĐH khối B, 2008).* Cho $$x^2 + y^2 - 1 = 0$$. Tìm GTLN, GTNN của $$P = \dfrac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}$$.

**Lời giải.** Đặt $$x = \cos\alpha, y = \sin\alpha$$, rút gọn bằng công thức nhân đôi:

$$P = \frac{1 + \cos 2\alpha + 6\sin 2\alpha}{2 + \sin 2\alpha - \cos 2\alpha} \Leftrightarrow (1 + P)\cos 2\alpha + (6 - P)\sin 2\alpha = 2P - 1.$$

Phương trình có nghiệm $$\alpha$$ khi $$(1+P)^2 + (6-P)^2 \ge (2P-1)^2 \Leftrightarrow P^2 + 3P - 18 \le 0 \Leftrightarrow -6 \le P \le 3$$. Vậy $$\max P = 3$$ khi $$(x, y) = \pm\left(\dfrac{3}{\sqrt{10}}, \dfrac{1}{\sqrt{10}}\right)$$ và $$\min P = -6$$ khi $$(x, y) = \pm\left(\dfrac{3}{\sqrt{13}}, -\dfrac{2}{\sqrt{13}}\right)$$.

**Thí dụ 4.2.** Cho $$x^2 + y^2 + 2x - 2y + 1 = 0$$. Tìm GTLN, GTNN của $$P = \dfrac{3x + 2y + 4}{x + y + 2}$$.

**Lời giải.** Viết lại $$(x+1)^2 + (y-1)^2 = 1$$, đặt $$x = -1 + \cos\alpha$$, $$y = 1 + \sin\alpha$$. Khi đó

$$(P - 3)\cos\alpha + (P - 2)\sin\alpha = 3 - 2P \Rightarrow (P-3)^2 + (P-2)^2 \ge (3-2P)^2 \Leftrightarrow -1 \le P \le 2.$$

Vậy $$\max P = 2$$ khi $$(x, y) = (0, 1)$$ và $$\min P = -1$$ khi $$(x, y) = \left(-\dfrac{9}{5}, \dfrac{2}{5}\right)$$.

**Thí dụ 4.3.** Cho $$x^2 + y^2 - 4x - 2y - 47 = 0$$. Tìm GTLN, GTNN của $$P = x^2 + y^2 - 8x + 4y + 20$$.

**Lời giải.** Ta có $$(x-2)^2 + (y-1)^2 = 52$$ và $$P = -4x + 6y + 67$$. Đặt $$x = 2 + 2\sqrt{13}\cos\alpha$$, $$y = 1 + 2\sqrt{13}\sin\alpha$$ được $$8\sqrt{13}\cos\alpha - 12\sqrt{13}\sin\alpha = 65 - P$$. Điều kiện có nghiệm $$(65 - P)^2 \le 52^2 \Leftrightarrow 13 \le P \le 117$$. Vậy $$\max P = 117$$ tại $$(-2, 7)$$ và $$\min P = 13$$ tại $$(6, -5)$$.

**Bài tập tương tự:**
1. Cho $$4x^2 + 9y^2 = 16$$. Tìm GTLN, GTNN của $$P = 2x + 3\sqrt{3}\,y + 2$$.
2. Cho $$x^2 + y^2 - 2x + 4y = 0$$. Tìm GTLN, GTNN của $$P = x^2 + y^2 + 2x + 2y + 2$$.

## 5. Phương pháp đạo hàm

Rút một biến theo biến kia hoặc đặt ẩn phụ $$t$$ rồi khảo sát hàm một biến trên miền xác định.

**Thí dụ 5.1.** Cho $$x, y > 0$$ thỏa $$3xy + x + 3y - 3 = 0$$. Tìm GTNN của $$P = x + y$$.

**Lời giải.** Rút $$x = \dfrac{3 - 3y}{3y + 1}$$ ($$0 < y < 1$$), suy ra $$P(y) = \dfrac{3y^2 - 2y + 3}{3y + 1}$$. Có $$P'(y) = \dfrac{9y^2 + 6y - 11}{(3y+1)^2} = 0 \Leftrightarrow y = \dfrac{-1 + 2\sqrt{3}}{3}$$ (vì $$y > 0$$). Lập bảng biến thiên suy ra $$\min P = \dfrac{4\sqrt{3} - 4}{3}$$ tại $$x = \dfrac{2 - \sqrt{3}}{\sqrt{3}}$$, $$y = \dfrac{2\sqrt{3} - 1}{3}$$.

**Thí dụ 5.2.** Cho $$x^2 + y^2 = 2$$. Tìm GTLN, GTNN của $$P = 2(x^3 + y^3) - 3xy$$.

**Lời giải.** Đặt $$t = x + y \in [-2; 2]$$ thì $$xy = \dfrac{t^2 - 2}{2}$$ và $$P(t) = -t^3 - \dfrac{3}{2}t^2 + 6t + 3$$. Có $$P'(t) = -3t^2 - 3t + 6 = 0 \Leftrightarrow t = 1$$ hoặc $$t = -2$$. Tính $$P(-2) = -7$$, $$P(1) = \dfrac{13}{2}$$, $$P(2) = 1$$. Vậy $$\max P = \dfrac{13}{2}$$ và $$\min P = -7$$ (tại $$x = y = -1$$).

**Thí dụ 5.3.** Cho $$x^2 - xy + y^2 = 1$$. Tìm GTLN, GTNN của $$P = \dfrac{x^4 + y^4 + 1}{x^2 + y^2 + 1}$$.

**Lời giải.** Từ $$1 - xy = (x-y)^2 \ge 0$$ và $$1 + 3xy = (x+y)^2 \ge 0$$, đặt $$t = xy \in \left[-\dfrac{1}{3}; 1\right]$$. Khi đó $$x^2 + y^2 = 1 + t$$ và $$x^4 + y^4 = 1 + 2t - t^2$$, nên

$$P(t) = \frac{-t^2 + 2t + 2}{t + 2}, \qquad P'(t) = \frac{-t^2 - 4t + 2}{(t+2)^2}.$$

Nghiệm duy nhất thuộc $$\left[-\dfrac{1}{3}; 1\right]$$ là $$t_2 = -2 + \sqrt{6}$$. Tính $$P\left(-\dfrac{1}{3}\right) = \dfrac{11}{15}$$, $$P(1) = 1$$, $$P(-2 + \sqrt{6}) = 6 - 2\sqrt{6}$$. Vậy $$\max P = 6 - 2\sqrt{6}$$ và $$\min P = \dfrac{11}{15}$$ (khi $$x = -y = \pm \dfrac{1}{\sqrt{3}}$$).

**Bài tập tương tự:**
1. Cho $$x^2 + 2xy + 2y^2 = 1$$. Tìm GTLN, GTNN của $$P = x^4 + y^4 + (x+y)^4$$.
2. Cho $$x^2 + y^2 - xy = 1$$. Tìm GTLN, GTNN của $$P = \dfrac{x^4 + y^4 + x^2 + y^2}{x^2 + y^2 - 3}$$.
