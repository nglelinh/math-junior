---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 86 – Đề bài toán 88)"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-86"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 557
month: 11
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/557/13-du-lich-the-gioi-qua-cac-bai-toan-hay-86/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## BÀI TOÁN 86 (IMO 1974)

**Đề bài.** *Chứng minh rằng với mọi số tự nhiên $n$, các số $\displaystyle\sum_{k=0}^n C_{2n+1}^{2k+1} 2^{3k}$ đều không chia hết cho $5$.*

**Lời giải.** Ta có:
$$\sum_{k=0}^n C_{2n+1}^{2k+1} 2^{3k} = \sum_{k=0}^n C_{2n+1}^{2k+1} (\sqrt{8})^{2k} = \frac{\sqrt{8}\sum_{k=0}^n C_{2n+1}^{2k+1} (\sqrt{8})^{2k} }{\sqrt{8} } = \frac{\sum_{k=0}^n C_{2n+1}^{2k+1} (\sqrt{8})^{2k+1} }{\sqrt{8} }.$$

Biểu thức ở tử số là tổng các số hạng có lũy thừa bậc lẻ trong khai triển nhị thức $(1 + \sqrt{8})^{2n+1} = A_n + \sqrt{8}B_n$ với $A_n, B_n \in \mathbb{Z}$. Thật vậy, bằng quy nạp: với $n = 1$ thì $(1 + \sqrt{8})^3 = 25 + 11\sqrt{8}$, tức $A_1 = 25,\ B_1 = 11$. Giả sử $(1 + \sqrt{8})^{2k+1} = A_k + \sqrt{8}B_k$, khi đó:
$$(1 + \sqrt{8})^{2k+3} = (A_k + \sqrt{8}B_k)(9 + 2\sqrt{8}) = (9A_k + 16B_k) + \sqrt{8}(2A_k + 9B_k) = A_{k+1} + \sqrt{8}B_{k+1},$$
với $\begin{cases} A_{k+1} = 9A_k + 16B_k \\ B_{k+1} = 2A_k + 9B_k \end{cases} \quad (*)$.

Theo trên thì $B_n = \sum_{k=0}^n C_{2n+1}^{2k+1} 2^{3k}$. Xét đồng dư theo modulo $5$:
$$A_1 = 25 \equiv 0 \pmod{5};\quad B_1 = 11 \equiv 1 \pmod{5};$$
$$A_{k+1} \equiv B_k - A_k \pmod{5};\quad B_{k+1} \equiv 2A_k - B_k \pmod{5}.$$
Tính lần lượt theo modulo $5$:
$$(A_1, B_1) \equiv (0, 1) \Rightarrow (1, -1) \Rightarrow (-2, -2) \Rightarrow (0, -2) \Rightarrow (-2, 2) \Rightarrow (-1, -1)$$
$$\Rightarrow (0, 4) \Rightarrow (-1, 1) \Rightarrow (2, 2) \Rightarrow (0, 2) \Rightarrow (2, 3) \Rightarrow (1, 1) \Rightarrow (A_{13}, B_{13}) \equiv (0, 1).$$
Do đó $A_{i+12} \equiv A_i \pmod{5}$ và $B_{i+12} \equiv B_i \pmod{5}$. Vì trong 12 trường hợp đầu không khi nào $B_i \equiv 0 \pmod{5}$ nên $B_n$ không chia hết cho $5$ với mọi $n$.

*Nhận xét (Như Hoàng):* Cách giải nêu trên là của **Hoàng Lê Minh**, học sinh đã đoạt giải Nhất trong kỳ thi IMO lần thứ 16 năm 1974 tại Cộng hòa Dân chủ Đức.

---

## BÀI TẬP ĐỀ NGHỊ — BÀI TOÁN 88

**BÀI TOÁN 88.** *Trong mặt phẳng cho một tam giác. Hãy chỉ ra cách dựng một điểm $P$ nằm bên trong tam giác đó và thỏa mãn điều kiện: Nếu từ $P$ ta hạ các đường vuông góc xuống các cạnh tam giác thì ba chân đường vuông góc đó tạo thành một tam giác nhận $P$ là trọng tâm.*

*Khánh Hữu (Hà Nội)*
