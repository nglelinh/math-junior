---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 90 & Bài dịch số 88)"
slug: "10-tieng-anh-qua-cac-bai-toan-90"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 549
month: 3
year: 2023
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/549/10-tieng-anh-qua-cac-bai-toan-90/
---

### Bài số 90

**PROBLEM.** *Consider the set $S$ of all right triangles where two sides making the right angle have lengths of natural numbers. Show that the product of the lengths of the hypothenuses of 2 arbitrary triangles in $S$ is again the length of the hypothenuse of some triangle in $S$ (notice that, we are focusing on the values, not the unit, of the lengths).*

**Solution.** Equivalently, we have to show that for any 4 positive integers $m, n, p, q$, there always exist 2 positive integers $a, b$ so that
$$\sqrt{m^2 + n^2} \times \sqrt{p^2 + q^2} = \sqrt{a^2 + b^2}$$
or
$$(m^2 + n^2)(p^2 + q^2) = a^2 + b^2 \quad (*).$$
Consider the complex numbers $z = m + ni$ and $w = p + qi$. We can prove the following two general facts:
1) $m^2 + n^2 = z \cdot \overline{z}$, where $\overline{z} := m - ni$ is the conjugate of $z$;
2) the conjugate of a product is a product of two conjugates $\overline{z \cdot w} = \overline{z} \cdot \overline{w}$.

Now, denote by $L$ the left-hand side of (*). By (1), we can write $L = (z \cdot \overline{z})(w \cdot \overline{w})$. We can rearrange to get $L = (z \cdot w)(\overline{z} \cdot \overline{w})$. But using (2) we get $L = (z \cdot w)\overline{(z \cdot w)}$.

We compute the product $zw$, and assume that $zw = a + bi$ where $a, b$ are integers. By (1) again, $L = a^2 + b^2$ (q.e.d.).

**Từ vựng:**
- *right triangle*: tam giác vuông
- *hypothenuse*: cạnh huyền
- *unit*: đơn vị đo
- *conjugate*: (số phức) liên hợp

*Translated by Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

---

### Bài dịch số 88

**BÀI TOÁN.** *Cho $S_n$ là tổng của $n$ số lẻ đầu tiên:*
$$S_n = 1 + 3 + \dots + (2n - 1).$$
*Chứng minh rằng $S_{2n} = 4S_n$.*

**Lời giải.** Chúng ta có thể tính trực tiếp $S_n$ và $S_{2n}$ bằng cách sử dụng công thức tính tổng của một cấp số cộng, ta được $S_n = n^2$ và $S_{2n} = (2n)^2 = 4n^2$. Vì vậy ta có đẳng thức cần chứng minh.

Bây giờ ta trình bày một phương pháp mang tính hình ảnh để chứng minh nhận định trên. Trong hình bên, $S_4$ được chia thành 4 phần bằng nhau, mỗi phần chính là $S_2$. Tương tự ta có thể chia $S_{2n}$ thành 4 phần bằng nhau, mỗi phần chính là $S_n$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-10-1.svg' | relative_url }}" alt="Minh họa trực quan S_4 = 4 S_2 bằng tam giác 16 chấm tròn">
</figure>

*Lưu ý:* Bài toán và lời giải trên được sưu tầm trên trang `mathschallenge.net`. *(Hoan nghênh các bạn có bài dịch tốt: Nguyễn Quốc Hoàng Anh – Nghệ An, Trần Thị Thanh Thư – Thừa Thiên Huế, Nguyễn Hùng Cường – Bình Định.)* — **Hồ Hải (Hà Nội)**
