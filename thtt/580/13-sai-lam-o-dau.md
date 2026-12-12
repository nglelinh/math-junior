---
layout: thtt_article
title: "Sai lầm ở đâu?"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi & Trần Quốc Luật"
issue: 580
month: 10
year: 2025
magazine_pages: "47, 43"
pages: "47, 43"
lang: vi
permalink: /thtt/580/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Xác suất để 2 robot gặp nhau?

*(Đề đăng trên TH&TT số 576, tháng 6 năm 2025)*

**Phân tích.** Lời giải của bạn Minh chưa đúng: con robot thứ nhất đi từ $$A$$ đến $$B$$ và con thứ hai đi từ $$B$$ đến $$A$$. Bạn Minh chỉ xét con robot thứ nhất đi từ $$A$$ tới điểm gặp $$M(i; 8 - i)$$ mà quên tính số cách đi tiếp từ $$M$$ đến $$B$$ (tương tự với con robot thứ hai đi tiếp từ $$M$$ đến $$A$$).

**Lời giải đúng.** Chọn hệ trục tọa độ $$Oxy$$ sao cho $$A(0; 0)$$, $$B(8; 8)$$; mỗi đỉnh lưới có tọa độ $$(x; y)$$ với $$x, y \in \{0; 1; 2; 3; 4; 5; 6; 7; 8\}$$.

- Con robot thứ nhất có $$C_{16}^8$$ cách đi từ $$A$$ đến $$B$$.
- Con robot thứ hai có $$C_{16}^8$$ cách đi từ $$B$$ đến $$A$$.

Do đó số phần tử không gian mẫu là $$n(\Omega) = (C_{16}^8)^2$$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/figures/art13-fig01.svg' | relative_url }}" alt="Lưới tọa độ 8x8 minh họa vị trí gặp nhau của hai robot">
</figure>

Hai robot gặp nhau tại $$M(i; j)$$ khi và chỉ khi quãng đường đã đi bằng nhau:

$$i + j = (8 - i) + (8 - j) \iff i + j = 8 \qquad (i, j \in \{0; 1; \ldots; 8\}).$$

Vậy chúng chỉ có thể gặp nhau tại một trong 9 điểm $$M(i; 8 - i)$$ ($$i = 0, 1, \ldots, 8$$). Với mỗi $$i$$:
- Robot thứ nhất có $$(C_8^i)^2$$ cách đi từ $$A$$ đến $$M(i; 8 - i)$$ rồi đến $$B$$.
- Robot thứ hai có $$(C_8^i)^2$$ cách đi từ $$B$$ đến $$M(i; 8 - i)$$ rồi đến $$A$$.

Suy ra $$n(X) = \sum_{i=0}^{8} (C_8^i)^4$$. Xác suất cần tìm là:

$$P(X) = \frac{n(X)}{n(\Omega)} = \frac{\sum_{i=0}^{8} (C_8^i)^4}{(C_{16}^8)^2} = \frac{44916498}{165636900} = \frac{75617}{278850}.$$

*(Kihivi)*

## Đề kỳ này: Thật hoàn hảo và ngắn gọn!

Một học sinh nêu lời giải cho bài toán bất đẳng thức như sau:

**Bài toán.** *Cho các số thực không âm $$a, b, c$$ thỏa mãn $$a + b + c = 3$$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức:*

$$P = a^3 + b^3 + c^3 + 2(a^2 + b^2 + c^2) + 3abc.$$

**Lời giải (của học sinh).** Với $$a + b + c = 3$$, ta có:

$$a^2 + b^2 + c^2 = 9 - 2(ab + bc + ca), \qquad a^3 + b^3 + c^3 = 3abc + 3\bigl[9 - 3(ab + bc + ca)\bigr].$$

Do đó $$P = 6abc - 13(ab + bc + ca) + 45$$. Không mất tính tổng quát, giả sử $$a \ge b \ge c \ge 0$$, khi đó $$1 \le a \le 3$$. Xét hàm số bậc nhất theo biến $$a$$ trên đoạn $$[1; 3]$$:

$$f(a) = (6bc - 13b - 13c)a + (45 - 13bc).$$

- Khi $$a = 1$$: $$1 \ge b \ge c \ge 0$$ và $$b + c = 2 \Rightarrow b = c = 1$$, nên $$f(1) = 12$$.
- Khi $$a = 3$$: $$b \ge c \ge 0$$ và $$b + c = 0 \Rightarrow b = c = 0$$, nên $$f(3) = 45$$.

Theo tính chất hàm số bậc nhất: $$12 = \min\{f(1); f(3)\} \le f(a) \le \max\{f(1); f(3)\} = 45$$ với mọi $$a \in [1; 3]$$. Khi $$a = b = c = 1$$ thì $$P = 12$$; khi $$a = 3, b = c = 0$$ thì $$P = 45$$. Vậy GTNN và GTLN của $$P$$ lần lượt là $$12$$ và $$45$$.

*Theo bạn, lời giải trên đã thật sự chính xác chưa? Nếu chưa, sai lầm ở đâu và bạn sẽ giải lại thế nào?*

*(Trần Quốc Luật, GV THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh)*
