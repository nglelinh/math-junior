---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 91 – Bài toán 93)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-91-93"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 564
month: 6
year: 2024
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/564/du-lich-the-gioi-qua-cac-bai-toan-hay-91-93/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 91

**BÀI TOÁN 91** *(101 problems in algebra – T. Andreescu & Z. Feng)*. Cho hàm $f : \mathbb{N} \to \mathbb{N}$ thỏa mãn $f(n + 1) > f(n)$ và $f(f(n)) = 3n$ với mọi $n$. Tính $f(2001)$.

### Cách 1

Trước tiên ta cần bổ đề sau:

**Bổ đề.** Với $n = 0, 1, 2, \dots$ ta có:

1. $f(3^n) = 2 \cdot 3^n$;
2. $f(2 \cdot 3^n) = 3^{n + 1}$.

*Chứng minh.* Ta chứng minh bằng quy nạp theo $n$.

Với $n = 0$ thì $f(1) \ne 1$. Thật vậy, nếu $f(1) = 1$ thì $3 = f(f(1)) = f(1) = 1$, mâu thuẫn. Do $f : \mathbb{N} \to \mathbb{N}$ nên $f(1) > 1$. Vì $f(n + 1) > f(n)$ nên $f$ là hàm tăng. Do đó:

$$1 < f(1) < f(f(1)) = 3 \Rightarrow f(1) = 2.$$

Từ đó $f(2) = f(f(1)) = 3$.

Giả sử rằng với số nguyên không âm $n$ nào đó, ta có $f(3^n) = 2 \cdot 3^n$ và $f(2 \cdot 3^n) = 3^{n + 1}$. Ta có:

$$f(3^{n + 1}) = f(f(2 \cdot 3^n)) = 2 \cdot 3^{n + 1}$$

và

$$f(2 \cdot 3^{n + 1}) = f(f(3^{n + 1})) = 3^{n + 2}.$$

Theo nguyên lý quy nạp, bổ đề được chứng minh.

Có $3^n - 1$ số nguyên $m$ sao cho $3^n < m < 2 \cdot 3^n$, và có $3^n - 1$ số nguyên $m'$ sao cho

$$f(3^n) = 2 \cdot 3^n < m' < 3^{n + 1} = f(2 \cdot 3^n).$$

Vì $f$ là hàm tăng nên $f(3^n + m) = 2 \cdot 3^n + m$ với $0 < m \le 3^n$. Do đó:

$$f(2 \cdot 3^n + m) = f(f(3^n + m)) = 3(3^n + m)$$

với $0 < m \le 3^n$.

Vậy:

$$f(2001) = f(2 \cdot 3^6 + 543) = 3(3^6 + 543) = 3816.$$

### Cách 2

Với số nguyên dương $n$, gọi $n_{(3)} = \overline{a_1 a_2 \dots a_l}$ là biểu diễn của $n$ trong hệ cơ số $3$. Dùng phương pháp quy nạp tương tự như cách 1, ta có thể chứng minh rằng:

$$f(n)_{(3)} = \begin{cases} \overline{2 a_2 \dots a_l} & \text{nếu } a_1 = 1 \\ \overline{1 a_2 \dots a_l 0} & \text{nếu } a_1 = 2. \end{cases}$$

Từ $2001_{(3)} = 2202010_{(3)}$ ta có:

$$f(2001)_{(3)} = 12020100_{(3)},$$

hay

$$f(2001) = 1 \cdot 3^2 + 2 \cdot 3^4 + 2 \cdot 3^6 + 1 \cdot 3^7 = 3816.$$

*Nhận xét.* Rất tiếc là không có bạn nào tham gia giải bài này.

*Người phụ trách:* **Như Hoàng**

---

## Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.7.2024.*

**BÀI TOÁN 93.** Cho tam giác $ABC$. Chứng minh rằng điều kiện cần và đủ để trên đoạn $AB$ tồn tại một điểm $D$ sao cho độ dài $CD$ là trung bình nhân của độ dài $AD$ và $BD$ là

$$\sin A \cdot \sin B \le \sin^2\frac{C}{2}.$$

**Khánh Hữu** *(Hà Nội)*
