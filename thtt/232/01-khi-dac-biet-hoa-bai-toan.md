---
layout: thtt_article
title: "Khi đặc biệt hóa bài toán"
slug: "01-khi-dac-biet-hoa-bai-toan"
section: "Dành cho các bạn Trung học cơ sở"
author: "Vũ Hữu Bình (Hà Nội)"
issue: 232
month: "10"
year: 1996
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/232/01-khi-dac-biet-hoa-bai-toan/
---

Chúng ta bắt đầu từ bài toán sau:

### Bài toán 1

*Tính cạnh huyền của một tam giác vuông biết đường cao ứng với cạnh huyền bằng $h$ và bán kính đường tròn nội tiếp bằng $r$.*

**Giải.** Xét $\triangle ABC$ vuông ở $A$ (Hình 1). Gọi $BC = x$. Ta đặt $AC = b$, $AB = c$. Cần tính $x$ theo $h$ và $r$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-01-dac-biet-hoa-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác vuông ABC với đường cao h và đường tròn nội tiếp bán kính r">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có hệ phương trình:
$$\begin{cases}
b^2 + c^2 = x^2 & (1) \\
bc = hx & (2) \\
b + c - x = 2r & (3)
\end{cases}$$

Từ $(3)$: $b + c = x + 2r$.

Bình phương hai vế: $b^2 + c^2 + 2bc = x^2 + 4r^2 + 4xr$.

Do $(1)$ và $(2)$ nên:
$$x^2 + 2hx = x^2 + 4r^2 + 4xr \implies hx = 2r^2 + 2rx \implies x = \frac{2r^2}{h - 2r}.$$

Đặc biệt hóa bài toán 1 với $h = 5$, $r = 2$, ta có:

### Bài toán 2

*Tính cạnh huyền của một tam giác vuông biết đường cao ứng với cạnh huyền bằng $5\,\text{cm}$ và bán kính đường tròn nội tiếp bằng $2\,\text{cm}$.*

Giải như bài toán 1, ta được:
$$x = \frac{2 \cdot 2^2}{5 - 2 \cdot 2} = 8.$$

Cạnh huyền của tam giác vuông bằng $8\,\text{cm}$.

Chớ vội bằng lòng với sự đặc biệt hóa trên. Ta thử phát biểu bài toán 2 dưới một dạng khác, tỉ mỉ hơn:

*Nếu có một tam giác vuông có đường cao ứng với cạnh huyền bằng $5\,\text{cm}$ và bán kính đường tròn nội tiếp bằng $2\,\text{cm}$ thì tam giác đó có cạnh huyền bằng $8\,\text{cm}$.*

Khi diễn đạt bài toán như trên, nảy ra một câu hỏi: Liệu có tồn tại một tam giác vuông như vậy không?

Để trả lời câu hỏi trên, ta hãy tính tiếp các cạnh góc vuông của tam giác vuông đó:

- Từ $(1)$: $b^2 + c^2 = 8^2 = 64$.
- Từ $(2)$: $bc = 5 \cdot 8 = 40$.

Suy ra:
$$(b - c)^2 = b^2 + c^2 - 2bc = 64 - 80 = -16 \; (!)$$

Như vậy không tồn tại tam giác vuông thỏa mãn giả thiết của bài toán 2, tức là không tồn tại tam giác vuông nào có đường cao ứng với cạnh huyền $h = 5\,\text{cm}$ và bán kính đường tròn nội tiếp $r = 2\,\text{cm}$.

Bây giờ chúng ta đi sâu thêm về quan hệ giữa $h$ và $r$ trong tam giác vuông. Ta có:

### Bài toán 3

*Chứng minh rằng trong tam giác vuông có đường cao ứng với cạnh huyền bằng $h$ và bán kính đường tròn nội tiếp bằng $r$, ta có bất đẳng thức:*
$$2 < \frac{h}{r} \le \sqrt{2} + 1. \tag{4}$$

**Giải.** (Hình 2) Xét $\triangle ABC$ vuông ở $A$ có $BC = a$, $AC = b$, $AB = c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-02-dac-biet-hoa-h2.svg' | relative_url }}" alt="Hình 2 — Tam giác vuông ABC với đường cao AH và tâm đường tròn nội tiếp I">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $ah = (a + b + c)r$ (cùng bằng $2S$), suy ra:
$$\frac{h}{r} = \frac{a + b + c}{a} > \frac{a + a}{a} = 2.$$
Vậy $\dfrac{h}{r} > 2$.

Ta lại có $AH \le AI + ID$ ($I$ là tâm đường tròn nội tiếp), suy ra:
$$h \le r\sqrt{2} + r \implies \frac{h}{r} \le \sqrt{2} + 1.$$

Bất đẳng thức $(4)$ được chứng minh.

Ta trở lại bài toán 2: Trong đề bài của bài toán này, ta có
$$\frac{h}{r} = \frac{5}{2} = 2{,}5 > \sqrt{2} + 1,$$
vi phạm quan hệ được nêu trong bất đẳng thức $(4)$.

Như vậy, khi thay các chữ bằng các số để đặc biệt hóa bài toán, cần lưu ý kiểm tra xem các số thay vào có thỏa mãn các quan hệ ràng buộc giữa các chữ trong bài toán hay không, hình được nêu trong bài toán có tồn tại hay không.

Đặc biệt hóa một bài toán đúng là đơn giản hơn nhiều so với tổng quát hóa bài toán đó. Nhưng... hãy thận trọng khi đặc biệt hóa bài toán!
