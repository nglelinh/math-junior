---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp bài «Phải chăng ... là đúng?» — Ý bạn thế nào?"
slug: "18-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Hồ Công Dũng"
issue: 323
month: "05"
year: 2004
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/323/18-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/323/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: PHẢI CHĂNG … LÀ ĐÚNG?

Trong lời giải bạn đó đã sử dụng khá nhiều bất đẳng thức (BĐT) nhưng chỉ xét dấu đẳng thức xảy ra ở BĐT
$$\frac{x^2}{y^2 + z^2} + \frac{y^2}{x^2 + z^2} + \frac{z^2}{y^2 + x^2} \ge \frac{3}{2}$$
mà không xét dấu đẳng thức xảy ra ở các BĐT còn lại. Theo cách giải đó đẳng thức $M = \dfrac{3}{2(a^2 + b^2)}$ xảy ra chỉ khi $x = y = z = a = b$. Nhưng theo giả thiết $a, b$ là hai số dương tùy ý, nên với $a \ne b$ thì $M > \dfrac{3}{2(a^2 + b^2)}$.

Có thể giải lại bài toán như sau:

Ta có:
$$(ay + bz)(az + by) \le \frac{(ay + bz + az + by)^2}{4} = \frac{(a + b)^2(y + z)^2}{4} \le \frac{(a + b)^2(y^2 + z^2)}{2}$$
suy ra:
$$\frac{x^2}{(ay + bz)(az + by)} \ge \frac{2x^2}{(a + b)^2(y^2 + z^2)}.$$
Tương tự cũng có:
$$\frac{y^2}{(az + bx)(ax + bz)} \ge \frac{2y^2}{(a + b)^2(x^2 + z^2)}, \qquad \frac{z^2}{(ax + by)(ay + bx)} \ge \frac{2z^2}{(a + b)^2(x^2 + y^2)}.$$
Do đó:
$$M \ge \frac{2}{(a + b)^2}\left(\frac{x^2}{y^2 + z^2} + \frac{y^2}{x^2 + z^2} + \frac{z^2}{x^2 + y^2}\right).$$
Mặt khác theo BĐT Na-sơ-bit:
$$\frac{x^2}{y^2 + z^2} + \frac{y^2}{x^2 + z^2} + \frac{z^2}{x^2 + y^2} \ge \frac{3}{2}, \quad \text{suy ra } M \ge \frac{3}{(a + b)^2}.$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z$. Tóm lại giá trị nhỏ nhất của $M$ là $\dfrac{3}{(a + b)^2}$.

Các bạn sau có đáp án tốt, gửi bài về TS sớm hơn cả: *Nguyễn Huy Khôi* (7D, THCS Đào Viên, Quế Võ, **Bắc Ninh**); *Nguyễn Văn Ngọc* (9A, THCS Lãng Công, Lập Thạch, **Vĩnh Phúc**); *Tăng Văn Vương* (9C, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**); *Nguyễn Tý* (10CT, THPT Quốc học Huế, **Huế**); *Vũ Thị Thu Hương* ($6^2$, THCS Cam Nghĩa, Cam Ranh, **Khánh Hòa**).

*NGỌC HIỂN*

---

## Ý BẠN THẾ NÀO?

Một bạn đã thực hiện lời giải bài toán:

> *Tìm $\displaystyle\lim_{x \to \infty}\left(\sqrt{x^2 + 3x + 3} - \sqrt{x^2 + x + 1}\right)$*

như sau:

Ta có:
$$\begin{aligned}
\lim_{x \to \infty}\left(\sqrt{x^2 + 3x + 3} - \sqrt{x^2 + x + 1}\right)
&= \lim_{x \to \infty}\frac{x^2 + 3x + 3 - x^2 - x - 1}{\sqrt{x^2 + 3x + 3} + \sqrt{x^2 + x + 1}} \\
&= \lim_{x \to \infty}\frac{2x + 2}{\sqrt{x^2 + 3x + 3} + \sqrt{x^2 + x + 1}} \\
&= \lim_{x \to \infty}\frac{x\left(2 + \dfrac{2}{x}\right)}{\sqrt{x^2 + 3x + 3} + \sqrt{x^2 + x + 1}} \\
&= \lim_{x \to \infty}\frac{2 + \dfrac{2}{x}}{\left(\sqrt{\dfrac{x^2 + 3x + 3}{x^2}} + \sqrt{\dfrac{x^2 + x + 1}{x^2}}\right)} \\
&= \lim_{x \to \infty}\frac{2 + \dfrac{2}{x}}{\sqrt{1 + \dfrac{3}{x} + \dfrac{3}{x^2}} + \sqrt{1 + \dfrac{1}{x} + \dfrac{1}{x^2}}} = 1.
\end{aligned}$$

Ý bạn thế nào? Có trao đổi gì thêm về lời giải trên không?

*HỒ CÔNG DŨNG (GV THPT chuyên Trần Hưng Đạo, Phan Thiết, Bình Thuận)*
