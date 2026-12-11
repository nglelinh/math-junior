---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 550 & Sao lại thế nhỉ?"
slug: "12-sai-lam-o-dau-sao-lai-the-nhi"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 554
month: 8
year: 2023
magazine_pages: "47"
lang: vi
permalink: /thtt/554/12-sai-lam-o-dau-sao-lai-the-nhi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Sai lầm ở đâu? *(Đề đăng trên TH&TT số 550, tháng 4 năm 2023)*

**Phân tích sai lầm.** Khi tính số phần tử của biến cố bù $\overline{A}$ trường hợp 2: $6$ học sinh thuộc hai khối, lời giải chưa trừ đi số cách chọn có học sinh của một khối (đã xét ở trường hợp 1) do đó bài toán cho kết quả sai.

**Lời giải đúng khi xét trường hợp 2 như sau:**
- Số cách chọn được $6$ học sinh thuộc khối 12 và khối 11 là $C_9^6 - 7$ (trừ $7$ cách chọn được $6$ học sinh cùng khối 11).
- Số cách chọn được $6$ học sinh thuộc khối 12 và khối 10 là $C_8^6 - 1$ (trừ $1$ cách chọn được $6$ học sinh cùng khối 10).
- Số cách chọn được $6$ học sinh thuộc khối 11 và khối 10 là $C_{13}^6 - 8$ (trừ $7$ cách chọn được $6$ học sinh cùng khối 11 và $1$ cách chọn được $6$ học sinh cùng khối 10).

Khi đó số phần tử của $\overline{A}$ là:
$$n(\overline{A}) = 8 + (C_9^6 - 7) + (C_8^6 - 1) + (C_{13}^6 - 8) = 1820.$$
Do đó $P(\overline{A}) = \dfrac{1820}{5005} = \dfrac{364}{1001}$.

Vậy xác suất cần tìm là:
$$P(A) = 1 - P(\overline{A}) = 1 - \frac{364}{1001} = \frac{637}{1001} = \frac{7}{11}.$$

*Nhận xét.* Hai bạn đọc từ Hà Tĩnh và Bình Định đã phát hiện đúng sai lầm và đưa ra lời giải đúng. — *KIHIVI*

### Sao lại thế nhỉ?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/ill-sao-lai-the-nhi.webp' | relative_url }}" alt="Minh họa mục Sao lại thế nhỉ?">
</figure>

Trong đề kiểm tra có bài toán: *Giải phương trình*
$$\sqrt{x^2 + x} + \sqrt{x^2 - 2x} = 2\sqrt{x^2}. \quad (1)$$

**Bạn Hưng giải như sau:**

Điều kiện: $\left[\begin{aligned} x &= 0 \\ x &\ge 2. \end{aligned}\right.$

Nếu $x = 0$ thì $(1)$ luôn đúng.

Nếu $x \ge 2$ thì:
$$\begin{aligned}
(1) &\Leftrightarrow \sqrt{x(x + 1)} + \sqrt{x(x - 2)} = 2\sqrt{x \cdot x} \\
&\Leftrightarrow \sqrt{x + 1} + \sqrt{x - 2} = 2\sqrt{x} \\
&\Leftrightarrow 2x - 1 + 2\sqrt{(x + 1)(x - 2)} = 4x \\
&\Leftrightarrow 2\sqrt{x^2 - x - 2} = 2x + 1 \\
&\Leftrightarrow 4(x^2 - x - 2) = (2x + 1)^2 \\
&\Leftrightarrow x = \frac{-9}{8} \quad (\text{loại}).
\end{aligned}$$
Vậy phương trình có nghiệm $x = 0$.

*Sau khi thầy giáo thu bài, bạn Hà nói với Hưng: $x = \dfrac{-9}{8}$ cũng là nghiệm của phương trình. Hưng thay $x = \dfrac{-9}{8}$ vào phương trình $(1)$ thấy thỏa mãn. Hưng băn khoăn "Sao lại thế nhỉ?".*

*Theo bạn sao lại thế nhỉ?*

*Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*
