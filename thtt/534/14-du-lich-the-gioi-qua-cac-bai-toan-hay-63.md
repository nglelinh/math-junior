---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 63 & Bài toán 65)"
slug: du-lich-the-gioi-qua-cac-bai-toan-hay-63
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng, Khánh Hữu"
issue: 534
month: 12
year: 2021
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/534/du-lich-the-gioi-qua-cac-bai-toan-hay-63/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/534/photos/sec-du-lich.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 63 (Bài dự tuyển năm 1997, IMO lần thứ 38)

*Tìm tất cả các cặp số nguyên dương $(x; y)$ sao cho $x^{y^2} = y^x \quad (1)$.*

**Lời giải.** Gọi $x, y$ là nghiệm của $(1)$ và $d = (x; y)$. Ta có: $x = du, \; y = dv$ với $u, v \in \mathbb{N}^*, \; (u, v) = 1$. Khi đó $(1)$ trở thành:

$$(du)^{dv^2} = (dv)^u \quad (2).$$

So sánh các số mũ $dv^2$ và $u$ trong $(2)$ ta có các trường hợp:

- **TH1:** $dv^2 = u$. Khi đó $(2) \Leftrightarrow u = v$. Vì $(u; v) = 1$ nên $u = v = 1$ và từ $dv^2 = u$ suy ra $d = 1$. Do đó $x = y = 1$ là một nghiệm của $(1)$.
- **TH2:** $dv^2 > u$. Khi đó $(2) \Leftrightarrow d^{dv^2 - u} u^{dv^2} = v^u \;(3)$. Do đó $v^u \vdots u^{dv^2}$. Vì $(u; v) = 1$ suy ra $u = 1$ và ta có:
  $$d^{dv^2 - 1} = v \quad (4).$$
  Nếu $d = 1$ thì do $(4)$ nên $v = 1$, khi đó BĐT $dv^2 > u$ không đúng. Với $d \ge 2$ ta có:
  $$d^{dv^2 - 1} \ge 2^{dv^2 - 1} \ge 2^{2v - 1} > v \quad \text{với } v = 1, 2, 3, \dots$$
  BĐT cuối có thể chứng minh bằng quy nạp theo $v$. Điều này mâu thuẫn với $(4)$.
- **TH3:** $dv^2 < u$ (như vậy $u > d$). Viết lại $(2)$ như sau:
  $$u^{dv^2} = d^{u - dv^2} \cdot v^u \quad (5).$$
  Do đó $u^{dv^2} \vdots v^u$. Vì $(u; v) = 1$ suy ra $v = 1$ và $(5)$ trở thành:
  $$u^d = d^{u - d} \quad (6).$$
  Do $u > d$ nên từ $(6)$ suy ra $d < u - d$. Do $(6)$ nên mọi ước nguyên tố $p$ của $d$ cũng là ước của $u$. Lấy $\alpha, \beta$ là các số mũ lớn nhất với $p^\alpha \mid u, \; p^\beta \mid d$. Từ $(6)$ suy ra $\alpha d = \beta(u - d)$, điều đó chứng tỏ rằng $\alpha > \beta$. Vậy $u \vdots d$, cho nên $u = kd, \; k \in \mathbb{Z}$. Vì $u > 2d$ nên $k \ge 3$. Thay $u = kd$ vào $(6)$ ta được:
  $$k = d^{k - 2} \quad (7).$$
  Rõ ràng $d$ không thể bằng $1$, vì vậy $d \ge 2$.
  - Nếu $k = 3$ thì do $(7)$ ta có $d = 3$. Suy ra $u = 9, \; x = 27, \; y = 3$.
  - Nếu $k = 4$ thì do $(7)$ ta có $d^2 = 4$. Suy ra $d = 2, \; u = 8, \; x = 16, \; y = 2$.
  - Nếu $k \ge 5$ thì $d^{k - 2} \ge 2^{k - 2} > k$ (dễ thấy theo quy nạp) và $(7)$ không được nghiệm đúng.

Tóm lại phương trình $(1)$ có ba nghiệm $(x; y)$ là: $(1; 1), \; (27; 3), \; (16; 2)$.

*Nhận xét.* Chỉ có một bạn giải đúng bài này là bạn: Phan Trung Kiên (12T1, THPT chuyên Lê Quý Đôn, TP. Vũng Tàu, Bà Rịa – Vũng Tàu). Xin hoan nghênh bạn Kiên. — *Như Hoàng*

## Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.1.2022.*

**Bài toán 65.** Gọi $AB$ và $CD$ là hai dây cung không cắt nhau của một đường tròn, cho $K$ là điểm nằm trên dây $CD$. Chỉ bằng thước và compa, hãy dựng một điểm $P$ trên đường tròn sao cho $K$ là trung điểm của phần đoạn thẳng nằm trong tam giác $ABP$ của dây $CD$.

*Khánh Hữu (Hà Nội)*
