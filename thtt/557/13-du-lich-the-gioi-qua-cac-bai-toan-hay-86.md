---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 86 (IMO 1974) & Đề bài toán 88"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-86"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 557
month: 11
year: 2023
magazine_pages: "46"
lang: vi
permalink: /thtt/557/13-du-lich-the-gioi-qua-cac-bai-toan-hay-86/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/557/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## GIẢI BÀI TOÁN 86

**BÀI TOÁN 86 (IMO 1974).** *Chứng minh rằng với mọi số tự nhiên $n$, các số $\displaystyle\sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} 2^{3k}$ đều không chia hết cho $5$.*

**Lời giải.** Ta có:
$$\sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} 2^{3k} = \sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} (\sqrt{8})^{2k} = \frac{\sqrt{8}\displaystyle\sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} (\sqrt{8})^{2k}}{\sqrt{8}} = \frac{\displaystyle\sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} (\sqrt{8})^{2k + 1}}{\sqrt{8}}.$$

Biểu thức ở tử số là một loạt các số hạng có lũy thừa bậc lẻ trong khai triển nhị thức $(1 + \sqrt{8})^{2n + 1}$ dưới dạng nhị thức Newton và đó là những số hạng vẫn còn chứa $\sqrt{8}$ sau khi thực hiện phép tính lũy thừa thì nhị thức có dạng:
$$(1 + \sqrt{8})^{2n + 1} = A_n + \sqrt{8}B_n \quad \text{với } A_n \text{ và } B_n \text{ là số nguyên.}$$

Thật vậy, ta chứng minh dễ dàng điều đó bằng quy nạp. Với $n = 1$ thì $(1 + \sqrt{8})^3 = 25 + \sqrt{8}\cdot 11$ (ở đây $A_1 = 25, B_1 = 11$, tức $A_1, B_1 \in \mathbb{Z}$).

Giả sử với $n = k$ thì $(1 + \sqrt{8})^{2k + 1} = A_k + \sqrt{8}B_k$ với $A_k, B_k \in \mathbb{Z}$. Với $n = k + 1$, ta có:
$$\begin{aligned}
(1 + \sqrt{8})^{2k + 3} &= (1 + \sqrt{8})^{2k + 1}(1 + \sqrt{8})^2 \\
&= (A_k + \sqrt{8}B_k)(9 + 2\sqrt{8}) \\
&= (9A_k + 16B_k) + \sqrt{8}(2A_k + 9B_k) = A_{k + 1} + \sqrt{8}B_{k + 1}
\end{aligned}$$
với $\begin{cases} A_{k + 1} = 9A_k + 16B_k \in \mathbb{Z} \\ B_{k + 1} = 2A_k + 9B_k \in \mathbb{Z} \end{cases} \quad (*)$.

Theo trên thì $\sqrt{8}B_n = \displaystyle\sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} (\sqrt{8})^{2k + 1}$.

Suy ra $B_n = \displaystyle\sum_{k = 0}^{n} C_{2n + 1}^{2k + 1} 2^{3k}$. Sử dụng công thức $(*)$ ta sẽ chứng minh $B_n$ không chia hết cho $5$ với mọi $n$. Muốn thế ta chỉ cần xét quan hệ đồng dư theo modulo $5$ sau đây:
$$A_1 = 25 \equiv 0 \pmod{5}; \quad B_1 = 11 \equiv 1 \pmod{5};$$
$$A_{k + 1} = 9A_k + 16B_k \equiv B_k - A_k \pmod{5};$$
$$B_{k + 1} = 2A_k + 9B_k \equiv 2A_k - B_k \pmod{5}.$$

*(Lưu ý: với $n = 0$ thì $B_0 = C_1^1 \cdot 2^0 = 1 \not\equiv 0 \pmod{5}$.)* Từ đó tính theo modulo $5$ ta lần lượt suy ra:
$$\begin{aligned}
\begin{cases} A_1 \equiv 0 \\ B_1 \equiv 1 \end{cases}
&\Rightarrow \begin{cases} A_2 \equiv 1 \\ B_2 \equiv -1 \end{cases}
\Rightarrow \begin{cases} A_3 \equiv -2 \\ B_3 \equiv -2 \end{cases}
\Rightarrow \begin{cases} A_4 \equiv 0 \\ B_4 \equiv -2 \end{cases} \\
&\Rightarrow \begin{cases} A_5 \equiv -2 \\ B_5 \equiv 2 \end{cases}
\Rightarrow \begin{cases} A_6 \equiv -1 \\ B_6 \equiv -1 \end{cases}
\Rightarrow \begin{cases} A_7 \equiv 0 \\ B_7 \equiv 4 \end{cases}
\Rightarrow \begin{cases} A_8 \equiv -1 \\ B_8 \equiv 1 \end{cases} \\
&\Rightarrow \begin{cases} A_9 \equiv 2 \\ B_9 \equiv 2 \end{cases}
\Rightarrow \begin{cases} A_{10} \equiv 0 \\ B_{10} \equiv 2 \end{cases}
\Rightarrow \begin{cases} A_{11} \equiv 2 \\ B_{11} \equiv 3 \end{cases}
\Rightarrow \begin{cases} A_{12} \equiv 1 \\ B_{12} \equiv 1 \end{cases} \\
&\Rightarrow \begin{cases} A_{13} \equiv 0 \\ B_{13} \equiv 1. \end{cases}
\end{aligned}$$

Như vậy ta thấy $A_i \equiv A_{i + 12} \pmod{5}$; $B_i \equiv B_{i + 12} \pmod{5}$ (vì đều tính bằng một công thức trong lớp đồng dư đó). Mà trong $12$ trường hợp đầu thì không khi nào $B_i \equiv 0 \pmod{5}$, nghĩa là $B_n$ không chia hết cho $5$ với mọi $n$.

*Nhận xét (Như Hoàng):* Cách giải nêu trên là của *Hoàng Lê Minh*, học sinh đã đoạt giải Nhất trong kỳ thi IMO lần thứ 16 năm 1974 tại Cộng hòa Dân chủ Đức.

---

## BÀI TẬP ĐỀ NGHỊ

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/12/2023.*

**BÀI TOÁN 88.** *Trong mặt phẳng cho một tam giác. Hãy chỉ ra cách dựng một điểm $P$ nằm bên trong tam giác đó và thỏa mãn điều kiện: Nếu từ $P$ ta hạ các đường vuông góc xuống các cạnh tam giác thì ba chân đường vuông góc đó tạo thành một tam giác nhận $P$ là trọng tâm.*

*Khánh Hữu (Hà Nội)*
