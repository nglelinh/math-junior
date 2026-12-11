---
layout: thtt_article
title: "Một chút sáng tạo từ một bài toán"
slug: "01-mot-chut-sang-tao-tu-mot-bai-toan"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Đức Tấn (TP Hồ Chí Minh)"
issue: 228
month: "06"
year: 1996
magazine_pages: "1"
pages: "1"
lang: vi
permalink: /thtt/228/01-mot-chut-sang-tao-tu-mot-bai-toan/
---

Chúng ta bắt đầu từ bài toán rất quen thuộc sau đây:

**Bài toán.** *Chứng minh rằng với mọi số nguyên $n$ thì $n^2 + n + 1$ không chia hết cho $9$.*

Chắc rằng nhiều bạn đã biết các lời giải sau:

### Cách 1

- Xét $n = 3k$ ($k \in \mathbb{Z}$) thì $n^2 + n + 1 = 3k(k + 1) + 1 \not\vdots 3$ nên $n^2 + n + 1 \not\vdots 9$.
- Xét $n = 3k + 1$ ($k \in \mathbb{Z}$) thì $n^2 + n + 1 = 9k(k + 1) + 3 \not\vdots 9$.
- Xét $n = 3k + 2$ ($k \in \mathbb{Z}$) thì $n^2 + n + 1 = 3(3k^2 + 5k + 2) + 1 \not\vdots 3$ nên $n^2 + n + 1 \not\vdots 9$.

Vậy $n^2 + n + 1 \not\vdots 9$ với mọi $n \in \mathbb{Z}$.

### Cách 2

Có $n^2 + n + 1 = (n + 2)(n - 1) + 3$.

Vì $(n + 2) - (n - 1) = 3$ nên $n + 2$ và $n - 1$ đồng thời hoặc không đồng thời chia hết cho $3$:

- $n + 2 \vdots 3$, $n - 1 \vdots 3$ suy ra $(n + 2)(n - 1) \vdots 9$, suy ra $(n + 2)(n - 1) + 3 \not\vdots 9$.
- $n + 2 \not\vdots 3$, $n - 1 \not\vdots 3$ suy ra $(n + 2)(n - 1) \not\vdots 3$, suy ra $(n + 2)(n - 1) + 3 \not\vdots 3 \Rightarrow (n + 2)(n - 1) + 3 \not\vdots 9$.

Vậy $n^2 + n + 1 \not\vdots 9$ với mọi $n \in \mathbb{Z}$.

### Cách 3 (Phản chứng)

Giả sử $n^2 + n + 1 \vdots 9$. Đặt $n^2 + n + 1 = 9m$ ($m \in \mathbb{Z}$), ta có:
$$n^2 + n + 1 - 9m = 0 \quad (*)$$

Biệt thức $\Delta = 36m - 3 = 3(12m - 1) \vdots 3$ nhưng $3(12m - 1) \not\vdots 9$.

Suy ra $\Delta$ là số không chính phương nên $(*)$ không có nghiệm nguyên. Vô lí!

Vậy $n^2 + n + 1 \not\vdots 9$ với mọi $n \in \mathbb{Z}$.

### Cách 4

Ta có:
$$4(n^2 + n + 1) = (2n + 1)^2 + 3.$$

- $2n + 1 \vdots 3 \Rightarrow (2n + 1)^2 \vdots 9$, do đó $(2n + 1)^2 + 3 \not\vdots 9$.
- $2n + 1 \not\vdots 3 \Rightarrow (2n + 1)^2 \not\vdots 3$, do đó $(2n + 1)^2 + 3 \not\vdots 3 \Rightarrow (2n + 1)^2 + 3 \not\vdots 9$.

Vậy $4(n^2 + n + 1) \not\vdots 9 \Rightarrow n^2 + n + 1 \not\vdots 9$ với mọi $n \in \mathbb{Z}$.

---

Với niềm đam mê học toán chắc các bạn có thể tìm thấy nhiều bài toán "họ hàng" với bài toán trên. Chẳng hạn:

**Bài 1.** *Chứng minh rằng với mọi $n \in \mathbb{Z}$:*

a) $n^2 + 11n + 39 \not\vdots 49$;  
b) $n^2 + 3n + 5 \not\vdots 121$;  
c) $n^2 + 5n + 16 \not\vdots 169$.

**Bài 2.** *Chứng minh rằng các phương trình sau không có nghiệm nguyên:*

a) $x^2 + 3x + 4 = 49y$;  
b) $x^2 + 25y^2 - 2x + 6 = 0$.

**Bài 3.** *Tìm $x \in \mathbb{Z}$ để $25x + 46$ là tích của hai số nguyên liên tiếp (Bài T1/201 Đề ra kì này Tạp chí THVTT 3(201) 1994).*

Cả bốn cách giải trên đều có thể giúp ta giải được các bài toán này và nếu ta "mò mẫm" sẽ tìm thêm thật nhiều bài toán hay nữa.

Nhưng... với bài toán sau:

**Bài 4.** *Chứng minh rằng $9n^3 + 9n^2 + 3n - 16$ không chia hết cho $343$ với mọi $n \in \mathbb{Z}$.*

Với các cách giải 1, 2, 3 có lẽ ta phải bó tay; khai thác cách giải 4 (chú ý rằng $343 = 7^3$) ta đến với lời giải thật "dễ thương" sau:
$$3(9n^3 + 9n^2 + 3n - 16) = (3n + 1)^3 - 49.$$

- Nếu $3n + 1 \vdots 7$ thì $(3n + 1)^3 \vdots 7^3$, mà $49 \not\vdots 7^3$ nên $(3n + 1)^3 - 49 \not\vdots 7^3 \Rightarrow 9n^3 + 9n^2 + 3n - 16 \not\vdots 343$.
- Nếu $3n + 1 \not\vdots 7$ thì $(3n + 1)^3 - 49 \not\vdots 7 \Rightarrow (3n + 1)^3 - 49 \not\vdots 7^3 \Rightarrow 9n^3 + 9n^2 + 3n - 16 \not\vdots 343$.

Vậy $9n^3 + 9n^2 + 3n - 16 \not\vdots 343$ với mọi $n \in \mathbb{Z}$.

Suy nghĩ sâu hơn một chút về cách giải 4 sẽ giúp ta đến với bài toán tổng quát:

**Bài toán tổng quát.** *Chứng minh rằng $A(n)$ không chia hết cho $p^k$ với mọi $n$ nguyên, $p$ nguyên tố, $k$ nguyên dương.*

Cách giải là tìm cho được đẳng thức:
$$a \cdot A(n) = [B(n)]^k + p^m$$
với $B(n)$ là đa thức biến $n$, $a \in \mathbb{Z}$ (không chia hết cho $p$), $m$ nguyên dương, $k > m$. Đến đây bài toán xem như đã giải quyết xong.

Tác giả bài báo này muốn nhắn đến các bạn rằng nhiều điều có vẻ thật bình thường, thật quen thuộc, nhưng ở đó có thể còn nhiều điều hấp dẫn đang đón chờ bạn và... sẵn sàng đưa các bạn đến nơi mà các bạn đang cần phải đến.
