---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 95 – Bài toán 97)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-95-97"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 567
month: 9
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/567/du-lich-the-gioi-qua-cac-bai-toan-hay-95-97/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## BÀI TOÁN 95 (AMC, 2020)

*Cho các số nguyên $a, b, c$ đều lớn hơn $1$ thỏa mãn*
$$\sqrt[a]{N\sqrt[b]{N\sqrt[c]{N}}} = \sqrt[36]{N^{25}}$$
*với mỗi $N > 1$. Giá trị của $b$ là bao nhiêu?*

**A.** $2$ &emsp; **B.** $3$ &emsp; **C.** $4$ &emsp; **D.** $5$ &emsp; **E.** $6$.

### Lời giải

Viết lại vế trái của phương trình ban đầu:
$$\sqrt[a]{N\sqrt[b]{N\sqrt[c]{N}}} = \left(\left(N^{\frac{1}{c}}\cdot N^1\right)^{\frac{1}{b}}\cdot N^1\right)^{\frac{1}{a}} = \left(\left(N^{\frac{1}{c}+1}\right)^{\frac{1}{b}}\cdot N^1\right)^{\frac{1}{a}} = \left(N^{\frac{1+c+bc}{bc}}\right)^{\frac{1}{a}} = N^{\frac{1+c+bc}{abc}}.$$

Suy ra $N^{\frac{1+c+bc}{abc}} = N^{\frac{25}{36}}$. Do $N > 1$ nên ta có:
$$\frac{1+c+bc}{abc} = \frac{25}{36} \Leftrightarrow \frac{1+c+bc}{bc} = a\cdot\frac{25}{36} \quad (1).$$

Vì $b, c$ là các số nguyên lớn hơn $1$ nên $1 + c + bc < 2bc \Leftrightarrow \dfrac{1+c+bc}{bc} < 2$.
Do đó từ $(1)$ ta suy ra:
$$a\cdot\frac{25}{36} < 2 \Leftrightarrow a < \frac{72}{25} \approx 2{,}8.$$
Vậy $1 < a < 3 \Rightarrow a = 2$.
Với $a = 2$ thì $(1)$ trở thành:
$$18(bc + c + 1) = 25bc \Leftrightarrow 18(c + 1) = 7bc \quad (2).$$
Do $(c, c+1) = 1$ và $(7, 18) = 1$ nên từ $(2)$ suy ra:
$$c \mid 18(c+1) \Rightarrow c \mid 18 \quad (3)$$
và
$$7 \mid 18(c+1) \Rightarrow 7 \mid (c+1) \quad (4).$$
Từ $(3)$ và $(4)$ suy ra $c = 6$.
Thay $a = 2, c = 6$ vào $(1)$ ta được:
$$\frac{1 + 6 + 6b}{6b} = 2\cdot\frac{25}{36} \Leftrightarrow 3(1 + 6 + 6b) = 25b \Leftrightarrow b = 3.$$

*Kết luận:* $b = 3$ (chọn **B**).

*Nhận xét.* Rất tiếc là Tòa soạn không nhận được lời giải nào cho bài toán này. — *NHƯ HOÀNG*.

---

## BÀI TẬP ĐỀ NGHỊ

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/10/2024.*

**BÀI TOÁN 97.** Cho hệ phương trình của các ẩn số $x_1, x_2, \dots, x_n$:
$$\begin{cases} ax_1^2 + bx_1 + c = x_2 \\ ax_2^2 + bx_2 + c = x_3 \\ \dots \\ ax_{n-1}^2 + bx_{n-1} + c = x_n \\ ax_n^2 + bx_n + c = x_1, \end{cases}$$
trong đó $a, b, c$ là những số thực và $a \ne 0$. Chứng minh rằng:
a) Hệ không có nghiệm thực nếu $(b-1)^2 - 4ac < 0$.
b) Hệ có nghiệm thực duy nhất nếu $(b-1)^2 - 4ac = 0$.
c) Hệ có nhiều hơn một nghiệm thực nếu $(b-1)^2 - 4ac > 0$. *(Bản in gốc ghi nhầm câu c là "a) Hệ không có nghiệm thực nếu $(b-1)^2 - 4ac > 0$".)*

*KHÁNH HỮU (Hà Nội)*
