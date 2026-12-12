---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 80 & Đề bài toán 82)"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-80"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 551
month: 5
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/551/12-du-lich-the-gioi-qua-cac-bai-toan-hay-80/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/551/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 80

**BÀI TOÁN 80 (AMC10, 2020).** *Có bao nhiêu số nguyên dương $n \le 1000$ thỏa mãn*
$$\left[\frac{998}{n}\right] + \left[\frac{999}{n}\right] + \left[\frac{1000}{n}\right]$$
*không chia hết cho $3$?*

**Lời giải.** Trước tiên ta chứng minh bổ đề: với mỗi số tự nhiên $n, N$:
- Nếu $N \;\vdots\; n$ thì $\left[\dfrac{N}{n}\right] = \left[\dfrac{N - 1}{n}\right] + 1$;
- Nếu $N \;\not\vdots\; n$ thì $\left[\dfrac{N}{n}\right] = \left[\dfrac{N - 1}{n}\right]$.

*Chứng minh.* Đặt $N = nk + r$ với $0 \le r \le n - 1$. Nếu $r = 0$ thì $\left[\dfrac{N}{n}\right] = k$ và $\left[\dfrac{N - 1}{n}\right] = k - 1 + \left[\dfrac{n - 1}{n}\right] = k - 1$. Nếu $1 \le r \le n - 1$ thì $\left[\dfrac{N - 1}{n}\right] = k + \left[\dfrac{r - 1}{n}\right] = k = \left[\dfrac{N}{n}\right]$.

Trở lại bài toán, đặt $A = \left[\dfrac{998}{n}\right] + \left[\dfrac{999}{n}\right] + \left[\dfrac{1000}{n}\right]$. Dễ thấy $n = 1$ thì $A \;\vdots\; 3$ (loại). Với $n \ge 2$ ta có bốn trường hợp:
- TH1: $\left[\dfrac{998}{n}\right] + 1 = \left[\dfrac{999}{n}\right] = \left[\dfrac{1000}{n}\right] - 1 \Rightarrow A \;\vdots\; 3$ (loại).
- TH2: $\left[\dfrac{998}{n}\right] = \left[\dfrac{999}{n}\right] = \left[\dfrac{1000}{n}\right] \Rightarrow A \;\vdots\; 3$ (loại).
- TH3: $\left[\dfrac{998}{n}\right] + 1 = \left[\dfrac{999}{n}\right] + 1 = \left[\dfrac{1000}{n}\right] \Leftrightarrow 999 \;\not\vdots\; n$ và $1000 \;\vdots\; n$. Vì $1000 = 2^3\cdot 5^3$ nên số giá trị $n \neq 1$ thỏa mãn là $(3 + 1)(3 + 1) - 1 = 15$.
- TH4: $\left[\dfrac{998}{n}\right] + 1 = \left[\dfrac{999}{n}\right] = \left[\dfrac{1000}{n}\right] \Leftrightarrow 999 \;\vdots\; n$ và $1000 \;\not\vdots\; n$. Vì $999 = 3^3\cdot 37$ nên số giá trị $n \neq 1$ thỏa mãn là $(3 + 1)(1 + 1) - 1 = 7$.

Vậy tổng các giá trị $n$ thỏa mãn bài toán là $15 + 7 = 22$.

*(Như Hoàng — Hoan nghênh lời giải tương tự của các bạn Đào Văn Nam ở Hà Nội, Nguyễn Văn Cảnh ở Long An, Nguyễn Hùng Cường ở Bình Định)*

## Bài tập đề nghị (Bài toán 82)

**BÀI TOÁN 82.** *Cho $P$ là điểm cố định nằm bên trong một hình cầu cho trước. Ba đoạn thẳng $PA, PB, PC$ vuông góc đôi một có ba đầu mút $A, B, C$ nằm trên mặt cầu. Gọi $Q$ là đầu mút thứ hai của đường chéo $PQ$ của hình hộp chữ nhật mà ba cạnh là $PA, PB, PC$. Tìm quỹ tích của điểm $Q$ khi ba điểm $A, B, C$ chạy trên mặt cầu.*

*(Khánh Hữu, Hà Nội — Hạn gửi lời giải: trước ngày 30/6/2023)*
