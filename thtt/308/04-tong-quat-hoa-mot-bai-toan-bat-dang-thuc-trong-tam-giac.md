---
layout: thtt_article
title: "Tổng quát hóa một bài toán bất đẳng thức trong tam giác"
slug: "04-tong-quat-hoa-mot-bai-toan-bat-dang-thuc-trong-tam-giac"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Mạnh Hùng (GV Toán, Đại học Thủy Lợi, Hà Nội)"
issue: 308
month: "02"
year: 2003
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/308/04-tong-quat-hoa-mot-bai-toan-bat-dang-thuc-trong-tam-giac/
---

Các bài toán về bất đẳng thức (BĐT) trong tam giác thường gặp ở các kì thi học sinh giỏi và thi đại học. Cũng từ các BĐT này có thể giải các bài toán về nhận dạng tam giác nhờ chỉ ra dấu bằng trong BĐT. Trong bài báo này, xuất phát từ một BĐT quen thuộc về độ dài các cạnh và diện tích tam giác là $a^2 + b^2 + c^2 \ge 4\sqrt{3}S$, ta sẽ chứng minh một BĐT tổng quát hơn.

**Bài toán.** *Cho tam giác $ABC$ với $AB = c, BC = a, CA = b$. Gọi $S$ là diện tích tam giác $ABC$ và $m, n, p$ là các số thực sao cho $m + n, n + p, p + m, mn + np + pm$ đều là số dương. Chứng minh rằng:*
$$ma^2 + nb^2 + pc^2 \ge 4\sqrt{mn + np + pm}\,S. \qquad (*)$$
*Đẳng thức xảy ra khi nào?*

**Chứng minh.** Sử dụng định lí hàm số côsin và công thức tính diện tích tam giác ta có:
$$\begin{aligned}
(*) &\iff ma^2 + nb^2 + p(a^2 + b^2 - 2ab\cos C) \ge 2ab\sin C\sqrt{mn + np + pm} \\
&\iff (m + p)\frac{a}{b} + (p + n)\frac{b}{a} \ge 2\left(p\cos C + \sqrt{mn + np + pm}\sin C\right). \qquad (**)
\end{aligned}$$
Sử dụng BĐT Côsi và Bunhiacôpxki ta có:
$$(m + p)\frac{a}{b} + (p + n)\frac{b}{a} \ge 2\sqrt{(m + p)(p + n)}$$
và
$$\left(p\cos C + \sqrt{mn + np + pm}\sin C\right)^2 \le (p^2 + mn + np + pm)(\cos^2 C + \sin^2 C) = (m + p)(p + n).$$
Từ hai bất đẳng thức này ta suy ra bất đẳng thức $(**) \iff (*)$. Đẳng thức ở $(*)$ xảy ra khi:
$$\begin{cases} (m + p)\dfrac{a}{b} = (p + n)\dfrac{b}{a} \\ \dfrac{\cos C}{p} = \dfrac{\sin C}{\sqrt{mn + np + pm}} \end{cases} \iff \begin{cases} \dfrac{a}{\sqrt{p + n}} = \dfrac{b}{\sqrt{m + p}} \\ \dfrac{\cos^2 C}{p^2} = \dfrac{\sin^2 C}{mn + np + pm} = \dfrac{1}{(p + m)(p + n)}. \end{cases}$$
Từ đó thay $\cos C, b$ theo $a, m, n, p$ vào đẳng thức $c^2 = a^2 + b^2 - 2ab\cos C$ ta có:
$$c^2 = a^2 + a^2\frac{m + p}{n + p} - 2a^2\frac{\sqrt{m + p}}{\sqrt{n + p}} \cdot \frac{p}{\sqrt{(p + m)(p + n)}} \iff \left(\frac{c}{a}\right)^2 = 1 + \frac{m + p}{n + p} - 2\frac{p}{n + p}$$
$$\iff \frac{c}{a} = \frac{\sqrt{m + n}}{\sqrt{n + p}} \iff \frac{a}{\sqrt{n + p}} = \frac{c}{\sqrt{m + n}}.$$
Vậy đẳng thức ở $(*)$ xảy ra $\iff \dfrac{a}{\sqrt{n + p}} = \dfrac{b}{\sqrt{p + m}} = \dfrac{c}{\sqrt{m + n}}$.

### Một số hệ quả

Từ BĐT tổng quát này ta suy ra một số BĐT cụ thể mà các bạn có thể gặp trong một số sách tham khảo hoặc đề thi tuyển sinh đại học, cao đẳng:

1) Với $m = n = p$ có $a^2 + b^2 + c^2 \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi $a = b = c$.
2) Với $m = \dfrac{bc}{a^2},\; n = \dfrac{ac}{b^2},\; p = \dfrac{ab}{c^2}$ suy ra $ab + bc + ca \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi $a = b = c$.
3) Với $m = a^2,\; n = b^2,\; p = c^2$ suy ra $a^4 + b^4 + c^4 \ge 16S^2$ (áp dụng BĐT 2 và BĐT Bunhiacôpxki). Đẳng thức xảy ra khi $a = b = c$.
4) Với $m = 9, n = 5, p = -3$ có $9a^2 + 5b^2 - 3c^2 \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi $\dfrac{a}{\sqrt{2}} = \dfrac{b}{\sqrt{6}} = \dfrac{c}{\sqrt{14}}$.
5) Với $m = 3, n = -1, p = 15$ có $3a^2 - b^2 + 15c^2 \ge 12\sqrt{3}S$. Đẳng thức xảy ra khi $\dfrac{a}{\sqrt{7}} = \dfrac{b}{3} = c$.
6) Với $m = n = 3, p = -1$ có $3a^2 + 3b^2 - c^2 \ge 4\sqrt{3}S$. Đẳng thức xảy ra khi $a = b = \dfrac{c}{\sqrt{3}}$.
7) $\dfrac{m}{n + p}a^2 + \dfrac{n}{p + m}b^2 + \dfrac{p}{m + n}c^2 \ge 2\sqrt{3}S$ với $m, n, p$ dương.

Để chứng minh 7) sau khi áp dụng $(*)$ ta phải sử dụng bất đẳng thức trung gian:
$$\frac{mn}{(n + p)(p + m)} + \frac{np}{(p + m)(m + n)} + \frac{pm}{(n + p)(n + m)} \ge \frac{3}{4}$$
$$\iff m^2 n + mn^2 + n^2 p + np^2 + mp^2 + m^2 p \ge 6mnp$$
rồi chia hai vế cho $mnp$.

Để kết thúc mong bạn đọc quan tâm và tổng quát hóa cho bất đẳng thức quen thuộc sau:
$$a^2 + b^2 + c^2 \ge 4S\sqrt{3} + (a - b)^2 + (b - c)^2 + (c - a)^2.$$
