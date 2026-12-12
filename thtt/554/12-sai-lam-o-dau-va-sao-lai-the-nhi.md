---
layout: thtt_article
title: "Sai lầm ở đâu? & Sao lại thế nhỉ?"
slug: "12-sai-lam-o-dau-va-sao-lai-the-nhi"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Thanh Giang"
issue: 554
month: 8
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/554/12-sai-lam-o-dau-va-sao-lai-the-nhi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp "Sai lầm ở đâu?" (Số 550, tháng 4/2023)

**Phân tích sai lầm.** Khi tính số phần tử của biến cố bù $\overline{A}$ ở Trường hợp 2 (chọn $6$ học sinh thuộc đúng hai khối), lời giải đã chưa trừ đi số cách chọn có cả $6$ học sinh thuộc cùng một khối (vốn đã được xét ở Trường hợp 1), do đó bài toán cho kết quả sai.

**Lời giải đúng khi xét Trường hợp 2:**
- Số cách chọn được $6$ học sinh thuộc khối $12$ và khối $11$ là $C_9^6 - 7$ (trừ $7$ cách chọn được $6$ học sinh cùng khối $11$).
- Số cách chọn được $6$ học sinh thuộc khối $12$ và khối $10$ là $C_8^6 - 1$ (trừ $1$ cách chọn được $6$ học sinh cùng khối $10$).
- Số cách chọn được $6$ học sinh thuộc khối $11$ và khối $10$ là $C_{13}^6 - 8$ (trừ $7$ cách chọn được $6$ học sinh cùng khối $11$ và $1$ cách chọn được $6$ học sinh cùng khối $10$).

Khi đó số phần tử của $\overline{A}$ là:

$$
n(\overline{A}) = 8 + (C_9^6 - 7) + (C_8^6 - 1) + (C_{13}^6 - 8) = 1820.
$$

Do đó $P(\overline{A}) = \dfrac{1820}{5005} = \dfrac{364}{1001}$. Vậy xác suất cần tìm là:

$$
P(A) = 1 - P(\overline{A}) = 1 - \dfrac{364}{1001} = \dfrac{637}{1001} = \dfrac{7}{11}.
$$

*Nhận xét:* Các bạn Nguyễn Hữu Đức Nam (10A1, THPT Cẩm Xuyên, Hà Tĩnh) và Nguyễn Hùng Cường (TX. An Nhơn, Bình Định) đã phát hiện đúng sai lầm và đưa ra lời giải đúng. Xin hoan nghênh hai bạn.

*Kihivi*

## Sao lại thế nhỉ?

Trong đề kiểm tra có bài toán: *Giải phương trình*

$$
\sqrt{x^2 + x} + \sqrt{x^2 - 2x} = 2\sqrt{x^2} \quad (1).
$$

**Bạn Hưng giải như sau:**

Điều kiện: $\left[\begin{aligned} x &= 0 \\ x &\ge 2. \end{aligned}\right.$

- Nếu $x = 0$ thì $(1)$ luôn đúng.
- Nếu $x \ge 2$ thì:

$$
(1) \iff \sqrt{x(x + 1)} + \sqrt{x(x - 2)} = 2\sqrt{x \cdot x} \iff \sqrt{x + 1} + \sqrt{x - 2} = 2\sqrt{x}
$$

$$
\iff 2x - 1 + 2\sqrt{(x + 1)(x - 2)} = 4x \iff 2\sqrt{x^2 - x - 2} = 2x + 1
$$

$$
\iff 4(x^2 - x - 2) = (2x + 1)^2 \iff x = -\dfrac{9}{8} \quad (\text{loại}).
$$

Vậy phương trình có nghiệm $x = 0$.

Sau khi thầy giáo thu bài, bạn Hà nói với Hưng: *$x = -\dfrac{9}{8}$ cũng là nghiệm của phương trình*. Hưng thay $x = -\dfrac{9}{8}$ vào phương trình $(1)$ thấy thỏa mãn. Hưng băn khoăn *"Sao lại thế nhỉ?"*.

**Theo bạn sao lại thế nhỉ?**

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*
