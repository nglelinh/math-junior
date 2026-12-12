---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 29"
issue: 488
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
pages: "35"
permalink: /thtt/488/10-tieng-anh-qua-cac-bai-toan-bai-so-29/
lang: vi
---

## Bài số 29

**Problem.** Find the coordinates expression $x' = ax + by + c$, $y' = dx + ey + f$ of a transformation that maps triangle $ABC$ onto triangle $A'B'C'$, where $A(1; 2)$, $B(2; 2)$, $C(1; 4)$ and $A'(4; 3)$, $B'(6; 3)$, $C'(4; 7)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/488/figures/hinh-10-01.svg' | relative_url }}" alt="Phép vị tự và tịnh tiến biến tam giác ABC thành tam giác A'B'C'">
  <figcaption>Minh họa phép vị tự tâm $O$ tỉ số $2$ kết hợp phép tịnh tiến theo vectơ $\overrightarrow{B''B'} = (2; -1)$.</figcaption>
</figure>

**Solution.** Notice that triangle $ABC$ and triangle $A'B'C'$ are both right triangles with right angles at $A$ and $A'$, respectively, and
$$A'B' = 2 = 2 \cdot AB, \qquad A'C' = 4 = 2 \cdot AC.$$
Moreover, $\overrightarrow{AB} = (1; 0)$, $\overrightarrow{A'B'} = (2; 0)$, $\overrightarrow{AC} = (0; 2)$, $\overrightarrow{A'C'} = (0; 4)$.

Thus we can combine:
1. A dilation centered at the origin $O(0; 0)$ with ratio $k = 2$:
   $$x'' = 2x, \qquad y'' = 2y,$$
   which maps $A(1; 2) \mapsto A''(2; 4)$, $B(2; 2) \mapsto B''(4; 4)$, $C(1; 4) \mapsto C''(2; 8)$.
2. A translation by the vector $\overrightarrow{B''B'} = (6 - 4; 3 - 4) = (2; -1)$:
   $$x' = x'' + 2, \qquad y' = y'' - 1.$$

Combining these two transformations yields the desired coordinates expression:
$$x' = 2x + 2, \qquad y' = 2y - 1.$$

### Từ vựng tiếng Anh toán học

- **Coordinates expression**: biểu thức tọa độ
- **Transformation**: phép biến hình
- **Map** *(v.)*: biến (một hình thành hình khác), ánh xạ
- **Dilation**: phép vị tự
- **Combine**: kết hợp, thực hiện liên tiếp
- **Translate**: tịnh tiến

*Nguyễn Phú Hoàng Lan*

---

## Bài dịch số 26

*(Bài dịch lời giải cho Bài số 26 đăng trên TH&TT số 485)*

**Đề bài.** Cho đường cong $(C)$ là đồ thị hàm số $f(x) = x^4 + 2x^3 + nx^2 + 8x + 16$. Tìm tất cả các giá trị thực của tham số $n$ sao cho tồn tại một đường thẳng cắt đồ thị $(C)$ tại $4$ điểm phân biệt.

**Lời giải.** Một đường thẳng có phương trình $y = ax + b$ cắt $(C)$ tại $4$ điểm phân biệt khi và chỉ khi phương trình
$$x^4 + 2x^3 + nx^2 + (8 - a)x + (16 - b) = 0$$
có $4$ nghiệm thực phân biệt. Do đó, việc thêm hoặc bớt một hàm tuyến tính $px + q$ vào $f(x)$ không làm thay đổi tính chất tồn tại đường thẳng cắt đồ thị tại $4$ điểm phân biệt.

Thực hiện phép đổi biến tịnh tiến $x \mapsto x - \dfrac{1}{2}$ để triệt tiêu hạng tử bậc ba:
$$\begin{aligned}
f\!\left(x - \frac{1}{2}\right) &= \left(x - \frac{1}{2}\right)^4 + 2\left(x - \frac{1}{2}\right)^3 + n\left(x - \frac{1}{2}\right)^2 + 8\left(x - \frac{1}{2}\right) + 16 \\
&= x^4 + \left(n - \frac{3}{2}\right)x^2 + (9 - n)x + \left(\frac{n}{4} + \frac{193}{16}\right).
\end{aligned}$$
Bỏ đi phần tuyến tính $(9 - n)x + \left(\dfrac{n}{4} + \dfrac{193}{16}\right)$, bài toán quy về tìm $n$ sao cho đồ thị hàm số
$$g(x) = x^4 + \left(n - \frac{3}{2}\right)x^2$$
có một đường thẳng cắt tại $4$ điểm phân biệt.

- Nếu $n - \dfrac{3}{2} \ge 0$ thì $g''(x) = 12x^2 + 2\left(n - \dfrac{3}{2}\right) \ge 0$ với mọi $x \in \mathbb{R}$ (chỉ bằng $0$ tại tối đa một điểm), nên $g$ là hàm lồi chặt trên $\mathbb{R}$; khi đó mọi đường thẳng chỉ cắt đồ thị $g$ tại tối đa $2$ điểm.
- Nếu $n - \dfrac{3}{2} < 0$, tức là $n < \dfrac{3}{2}$, thì đồ thị $g(x)$ có dạng chữ $W$ (hai cực tiểu bằng nhau tại $x = \pm\sqrt{\dfrac{3 - 2n}{4}}$ và một cực đại tại $x = 0$), nên các đường thẳng nằm ngang ở giữa giá trị cực tiểu và cực đại sẽ cắt đồ thị tại $4$ điểm phân biệt.

Vậy tất cả các giá trị cần tìm là $n < \dfrac{3}{2}$.

*Hồ Hải*
