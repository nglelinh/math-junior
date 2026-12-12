---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 49 & Bài dịch số 46"
issue: 508
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
pages: "42"
permalink: /thtt/508/tieng-anh-qua-cac-bai-toan-bai-so-49/
---

## Bài số 49

**Problem.** A particle is in equilibrium on a smooth horizontal table when acted on by the three horizontal forces shown in the diagram. Find the direction of the force $F$ (i.e. determine the angle $\theta$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-31-tieng-anh-bai-49.svg' | relative_url }}" alt="Sơ đồ ba lực tác dụng lên chất điểm cân bằng" />
  <figcaption>Ba lực $4\text{ N}$, $7\text{ N}$ và $F\text{ N}$ hợp góc $\theta^\circ$ với phương ngang.</figcaption>
</figure>

**Solution.** The particle is in equilibrium position so the resultant force is zero, that means it is $0$ in both $x$-direction and $y$-direction. Therefore we get $F\cos\theta = 7$ and $F\sin\theta = 4$.

Hence:
$$\frac{F\sin\theta}{F\cos\theta} = \frac{4}{7} \quad \text{or} \quad \tan\theta = \frac{4}{7}.$$
Thus $\theta = \tan^{-1}\!\left(\frac{4}{7}\right) = 29.74^\circ$ (2 d.p.).

### Từ vựng

- *particle*: hạt
- *equilibrium*: cân bằng (vị trí cân bằng)
- *diagram*: lược đồ, sơ đồ
- *force*: lực
- *resultant force*: hợp lực
- *d.p. (decimal place)*: chữ số thập phân

*Nguyễn Phú Hoàng Lan (College of Science, Vietnam National University, Hanoi)*

## Bài dịch số 46

**Bài toán.** Một hàm $f: X \to Y$ được gọi là *đơn ánh* nếu $f(x_1) = f(x_2)$ kéo theo $x_1 = x_2$. Hàm $f: X \to Y$ được gọi là *toàn ánh* nếu $\forall y_0 \in Y, \exists x_0 \in X : f(x_0) = y_0$. Hãy chỉ ra rằng trong trường hợp đặc biệt khi $X = Y$ là một tập hữu hạn thì hàm $f: X \to X$ là đơn ánh khi và chỉ khi nó là toàn ánh.

**Lời giải.** Giả sử $X = \{1, 2, \dots, n\}$ với $n$ là số nguyên dương.

Trước hết giả sử $f: X \to X$ là đơn ánh. Theo định nghĩa, tập hợp
$$Z = \{f(1), f(2), \dots, f(n)\}$$
gồm $n$ phần tử phân biệt. Do $Z \subseteq X$ và $|Z| = |X| = n$, suy ra $Z = X$, tức $f: X \to X$ là toàn ánh.

Ngược lại, giả sử $f: X \to X$ là toàn ánh. Khi đó $Z = X$ với $Z = \{f(1), f(2), \dots, f(n)\}$, suy ra $n$ giá trị $f(1), f(2), \dots, f(n)$ đôi một phân biệt. Vậy $f: X \to X$ là đơn ánh.

*Nhận xét.* Các bạn Lê Thị Minh Thùy (11 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) và Lê Ngô Nhật Huy (TP. Bến Tre, Bến Tre) có bài dịch tốt, gửi sớm về Tòa soạn.

*Hồ Hải (Hà Nội)*
