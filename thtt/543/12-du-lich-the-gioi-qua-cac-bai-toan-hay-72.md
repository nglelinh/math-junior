---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 72 & Đề bài toán 74"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-72"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 543
month: 9
year: 2022
magazine_pages: "46"
lang: vi
permalink: /thtt/543/12-du-lich-the-gioi-qua-cac-bai-toan-hay-72/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 72 *(USAMTS 2000–2001)*

*Hãy tìm số dư khi chia số $1776^{1492!}$ cho $2000$.*

### Lời giải

**Cách 1.** Ta có:
$$\begin{aligned}
1776^1 &\equiv 1776 \pmod{2000}; \\
1776^2 &\equiv 176 \pmod{2000}; \\
1776^3 &\equiv 576 \pmod{2000}; \\
1776^4 &\equiv 976 \pmod{2000}; \\
1776^5 &\equiv 1376 \pmod{2000}; \\
1776^6 &\equiv 1776 \pmod{2000}; \\
1776^7 &\equiv 176 \pmod{2000};
\end{aligned}$$
và tiếp tục như vậy.

Từ $1776^6 \equiv 1776^1 \pmod{2000}$ ta được $1776^n \equiv 1776^{n - 5} \pmod{2000}$, $\forall n \in \mathbb{N}, n > 5$. Do đó ta sẽ xét phần dư của số mũ khi chia cho $5$. Dễ thấy $1492!$ chia hết cho $5$ nên:
$$1776^{1492!} \equiv 1776^5 \equiv 1376 \pmod{2000}.$$
Vậy số dư khi chia số $1776^{1492!}$ cho $2000$ là $1376$.

**Cách 2.** Trước tiên ta sẽ dùng phương pháp quy nạp để chứng minh bổ đề sau:

*Bổ đề.* Với mọi số nguyên dương $n$ ta có $1376^n \equiv 1376 \pmod{2000}$.

*Chứng minh.* Với $n = 1, n = 2$ ta thấy bổ đề luôn đúng: $1376^1 \equiv 1376 \pmod{2000}$; $1376^2 = 1893376 \equiv 1376 \pmod{2000}$.

Giả sử mệnh đề trên đúng với $n = k$, ta sẽ chứng minh $1376^{k + 1} \equiv 1376 \pmod{2000}$. Từ giả thiết quy nạp $1376^k \equiv 1376 \pmod{2000}$, ta có $1376 \cdot 1376^k \equiv 1376^2 \pmod{2000}$, suy ra $1376^{k + 1} \equiv 1376 \pmod{2000}$. Bổ đề được chứng minh.

Trở lại bài toán, ta có $1776^5 \equiv 1376 \pmod{2000}$. Vì $1492!$ chia hết cho $5$ nên:
$$1776^{1492!} \equiv \left(1776^5\right)^{\frac{1492!}{5}} \equiv 1376^{\frac{1492!}{5}} \pmod{2000}.$$
Áp dụng bổ đề trên ta được $1376^{\frac{1492!}{5}} \equiv 1376 \pmod{2000}$. Vậy số dư khi chia số $1776^{1492!}$ cho $2000$ là $1376$.

**Cách 3.** Ta có $2000 = 125 \cdot 16$. Theo định lý Euler, với mọi $a$ thỏa mãn $(a; 125) = 1$ thì $a^{\varphi(125)} = a^{100} \equiv 1 \pmod{125}$.

Ta có $16 \mid 1776$ nên $1776^{1492!} \equiv 0 \pmod{16}$. Bây giờ xét số dư của $1776^{1492!}$ khi chia cho $125$. Vì $(1776; 125) = 1$ và $100 \mid 1492!$ nên theo định lý Euler ta có $1776^{1492!} \equiv 1 \pmod{125}$. Ta có hệ phương trình đồng dư:
$$\begin{cases} n \equiv 0 \pmod{16} \\ n \equiv 1 \pmod{125}. \end{cases}$$
Giải hệ này ta được nghiệm $1376$. Vậy số dư khi chia $1776^{1492!}$ cho $2000$ là $1376$.

*Nhận xét.* Đây là một bài toán số học hay. Bạn Trần Sĩ Phương (11 Toán 1, THPT chuyên Quốc học Huế, Thừa Thiên Huế) đưa ra lời giải tương tự với cách $1$, bạn Lê Đình Minh Quân (12CT, THPT Gia Định, TP. Hồ Chí Minh) đưa ra lời giải tương tự với cách $2$, bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) có cách giải tương tự với cách $3$. Xin hoan nghênh các bạn.

*NHƯ HOÀNG*

---

## Bài tập đề nghị — Bài toán 74

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.10.2022.*

**BÀI TOÁN 74.** *Cho tam giác $ABC$ và $I$ là tâm đường tròn nội tiếp tam giác. Các đường phân giác trong của các góc $A, B, C$ lần lượt cắt các cạnh đối diện tại $A', B', C'$. Chứng minh rằng*
$$\frac{1}{4} < \frac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} \le \frac{8}{27}.$$

*KHÁNH HỮU (Hà Nội)*
