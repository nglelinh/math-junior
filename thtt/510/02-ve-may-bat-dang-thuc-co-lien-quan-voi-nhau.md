---
layout: thtt_article
title: "Về mấy bất đẳng thức có liên quan với nhau"
slug: 02-ve-may-bat-dang-thuc-co-lien-quan-voi-nhau
section: "Bạn đọc trao đổi"
author: "Vũ Tiến Việt (Hội Toán học Hà Nội)"
issue: 510
month: "12"
year: 2019
magazine_pages: "6, 10"
pages: [8, 12]
lang: vi
permalink: /thtt/510/ve-may-bat-dang-thuc-co-lien-quan-voi-nhau/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/510/photos/header-ban-doc-trao-doi.webp' | relative_url }}" alt="Mục Bạn đọc trao đổi">
</figure>

Trong toán học, luôn có những liên hệ nào đó giữa những kết quả mới với những kết quả đã biết hoặc giữa những kết quả đã biết với nhau. Bài viết nhỏ này đưa ra việc xây dựng một số bất đẳng thức mới mà việc chứng minh chúng nhờ sử dụng bất đẳng thức ban đầu. Chúng ta xét bài toán sau.

**Bài toán 1.** *Cho các số $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh bất đẳng thức*

$$1)\;\; \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{25}{1 + 48xyz}.$$

*Xét thêm $0 < \lambda \le 25$, chứng minh bất đẳng thức*

$$2)\;\; \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{25}{1 + (\lambda - 9)xyz}.$$

**Lời giải.** 1) BĐT cần chứng minh tương đương với: $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + 48(xy + yz + zx) \ge 25$.

Vì vai trò của $x, y, z$ là đối xứng, nên ta có thể giả thiết $x + y \le \dfrac{1}{\sqrt[3]{3}}$ (vì nếu ngược lại thì $2(x + y + z) = 2 > \dfrac{3}{\sqrt[3]{3}}$, vô lý). Đặt $f(x, y, z) = \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} + 48(xy + yz + zx)$, ta sẽ chứng minh BĐT:

$$f(x, y, z) \ge f\left(\frac{x + y}{2}, \frac{x + y}{2}, z\right) \ge 25 \quad (*).$$

BĐT thứ nhất của $(*)$ sau khi rút gọn thành: $\dfrac{1}{x} + \dfrac{1}{y} + 48xy \ge \dfrac{4}{x + y} + 12(x + y)^2 \Leftrightarrow (x - y)^2 \ge 12(x - y)^2 xy(x + y)$. Nếu $x = y$ thì BĐT hiển nhiên đúng. Nếu $x \ne y$ thì BĐT tương đương với $1 \ge 12xy(x + y)$, đúng do $2\sqrt{xy} \le x + y \le \dfrac{1}{\sqrt[3]{3}}$.

Gọi $\alpha = \dfrac{x + y}{2}$ thì $z = 1 - 2\alpha$. BĐT thứ hai của $(*)$ sau khi rút gọn thành: $144\alpha^4 - 168\alpha^3 + 73\alpha^2 - 14\alpha + 1 \ge 0 \Leftrightarrow (3\alpha - 1)^2(4\alpha - 1)^2 \ge 0$, BĐT này luôn đúng.

2) Chứng minh BĐT 2) tương tự như với BĐT 1).

Từ bài toán 1 ta có bài toán 2 sau.

**Bài toán 2.** *Cho các số $x, y, z > 0$. Chứng minh bất đẳng thức*

$$\frac{(x + y)(y + z)(z + x)}{24xyz} \ge \frac{x^2 + y^2 + z^2}{(x + y + z)^2}.$$

**Lời giải.** Do BĐT thuần nhất nên có thể giả thiết $x + y + z = 1$. Khi đó BĐT cần chứng minh tương đương với:

$$\frac{xy + yz + zx - xyz}{24xyz} \ge 1 - (xy + yz + zx) \Leftrightarrow \frac{1}{x} + \frac{1}{y} + \frac{1}{z} + 48(xy + yz + zx) \ge 25,$$

là BĐT đã được chứng minh ở bài trên.

Áp dụng bài toán 2 cho BĐT Euler $R \ge 2r$, ta có kết quả mạnh hơn sau:

**Bài toán 3.** *Với mọi tam giác ta có bất đẳng thức*

$$\frac{R}{r} \ge 2 + 8\frac{(a - b)^2 + (b - c)^2 + (c - a)^2}{(a + b + c)^2},$$

*trong đó $a, b, c$ là ba cạnh tam giác, $R$ và $r$ là bán kính các đường tròn ngoại tiếp và nội tiếp của tam giác.*

**Lời giải.** Vì $S = \sqrt{p(p - a)(p - b)(p - c)} = \dfrac{abc}{4R} = pr,\; p = \dfrac{1}{2}(a + b + c)$, nên BĐT cần chứng minh tương đương với:

$$\frac{2abc}{(a + b - c)(b + c - a)(c + a - b)} \ge \frac{18(a^2 + b^2 + c^2) - 12(ab + bc + ca)}{(a + b + c)^2}.$$

Đặt $a = x + y,\; b = y + z,\; c = z + x\; (x, y, z > 0)$ thì $p = x + y + z$. Khi đó BĐT trên được viết thành $\dfrac{(x + y)(y + z)(z + x)}{24xyz} \ge \dfrac{x^2 + y^2 + z^2}{(x + y + z)^2}$, là BĐT đã được chứng minh ở bài toán 2.

## BÀI TẬP

1. Cho các số $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh bất đẳng thức $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \le \dfrac{9}{4} + \dfrac{1}{4xyz}$.
2. Chứng minh rằng với mọi tam giác ta có bất đẳng thức $p^2 \ge 16Rr - 5r^2$, trong đó $R$ và $r$ là bán kính các đường tròn ngoại tiếp và nội tiếp của tam giác, còn $p = \dfrac{1}{2}(a + b + c)$ là nửa chu vi của tam giác.

*Gợi ý.* Bài tập 2 có thể giải dựa vào bài tập 1. Tuy nhiên, ta có thể giải trực tiếp bằng cách chứng minh công thức $IG^2 = \dfrac{1}{9}(p^2 + 5r^2 - 16Rr)$, trong đó $I$ là tâm đường tròn nội tiếp, còn $G$ là trọng tâm của tam giác.
