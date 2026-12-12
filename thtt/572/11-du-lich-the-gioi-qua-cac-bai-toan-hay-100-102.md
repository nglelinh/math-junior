---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 100 – Đề bài toán 102)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-100-102"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 572
month: 2
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/572/du-lich-the-gioi-qua-cac-bai-toan-hay-100-102/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải bài toán 100

**BÀI TOÁN 100** *(Phan Huy Khải, 500 bài toán chọn lọc về bất đẳng thức – NXB Hà Nội).*
*Cho tam giác $ABC$ đều cạnh bằng $1$. Gọi $O$ là tâm của tam giác. $M$ là điểm di động trên $AB$, $MO$ cắt $AC$ tại $N$. Chứng minh:*
$$\frac{\sqrt{3}}{9} \le S_{AMN} \le \frac{\sqrt{3}}{8}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/572/figures/a11-fig1.svg' | relative_url }}" alt="Hình vẽ Bài toán 100">
</figure>

**Lời giải.** Đặt $AM = x, AN = y$. Ta có:
$$S_{AMN} = S_{AMO} + S_{ANO} \Leftrightarrow \frac{1}{2} xy \sin 60^\circ = \frac{1}{2} x \cdot AO \cdot \sin 30^\circ + \frac{1}{2} y \cdot AO \cdot \sin 30^\circ$$
$$\Leftrightarrow \frac{\sqrt{3}}{4} xy = \frac{1}{4} AO(x + y) \Leftrightarrow xy = \frac{1}{\sqrt{3}} AO(x + y).$$
Do $O$ là tâm tam giác đều $ABC$ cạnh bằng $1$ ta có $AO = \dfrac{2}{3} \cdot \dfrac{\sqrt{3}}{2} = \dfrac{\sqrt{3}}{3}$. Do đó:
$$xy = \frac{1}{\sqrt{3}} \cdot \frac{\sqrt{3}}{3}(x + y) = \frac{1}{3}(x + y) \Rightarrow x + y = 3xy \quad (1).$$
Đặt $xy = t$ thì từ (1) ta có $x + y = 3t$. Theo định lý Viète thì $x, y$ là các nghiệm thuộc $[0; 1]$ của phương trình $f(z) = z^2 - 3tz + t = 0$ (2). Để (2) có nghiệm $0 \le z_1 \le z_2 \le 1$ ta phải có:
$$\begin{cases} \Delta \ge 0 \\ f(0) \ge 0 \\ f(1) \ge 0 \\ 0 \le \dfrac{S}{2} \le 1 \end{cases} \Leftrightarrow \begin{cases} 9t^2 - 4t \ge 0 \\ t \ge 0 \\ 1 - 2t \ge 0 \\ 0 \le \dfrac{3t}{2} \le 1 \end{cases} \Leftrightarrow \frac{4}{9} \le t \le \frac{1}{2}.$$
Như vậy ta đã chứng minh được $\dfrac{4}{9} \le xy \le \dfrac{1}{2}$ (3).

Mặt khác ta có $S_{AMN} = \dfrac{1}{2} xy \sin 60^\circ = \dfrac{\sqrt{3}}{4} xy$. Từ (3) suy ra:
$$\frac{4}{9} \cdot \frac{\sqrt{3}}{4} \le \frac{\sqrt{3}}{4} xy \le \frac{1}{2} \cdot \frac{\sqrt{3}}{4} \Leftrightarrow \frac{\sqrt{3}}{9} \le S_{AMN} \le \frac{\sqrt{3}}{8}.$$
- $S_{AMN} = \dfrac{\sqrt{3}}{9}$ khi $x = y = \dfrac{2}{3}$ hay $MN \parallel BC$.
- $S_{AMN} = \dfrac{\sqrt{3}}{8}$ khi $M \equiv B, NA = NC$ hoặc $N \equiv C, MA = MB$.

*Nhận xét.* Hoan nghênh các bạn Trần Quang Minh (TP. Hồ Chí Minh), Đặng Đình Minh Trí (Hải Phòng), Đào Văn Nam (Hà Nội), Nguyễn Hùng Cường (Bình Định) đã có lời giải đúng. — *Như Hoàng*

## Bài tập đề nghị — Bài toán 102

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/3/2025.*

**BÀI TOÁN 102.** Cho tam giác $ABC$ và điểm $F$ nằm trong tam giác thỏa mãn $\widehat{AFB} = \widehat{BFC} = \widehat{CFA}$. Gọi $D, E$ lần lượt là giao điểm của $BF$ với $AC$ và $CF$ với $AB$. Chứng minh $AB + AC \ge 4DE$.

— *Khánh Hữu (Hà Nội)*
