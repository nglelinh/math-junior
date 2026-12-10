---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 46 (π in the sky, issue 15, 2011) & Bài toán 48"
slug: "15-du-lich-the-gioi-qua-cac-bai-toan-hay-46"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 517
month: 7
year: 2020
magazine_pages: "46"
lang: vi
permalink: /thtt/517/15-du-lich-the-gioi-qua-cac-bai-toan-hay-46/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/517/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Bài toán 46 ($\pi$ in the sky, issue 15, 2011)
*Tìm tất cả các đa thức $P(x)$ với hệ số thực sao cho $\sin P(x) = P(\sin x),\; x \in \mathbb{R}$.*

**Lời giải.** Trước tiên ta chú ý rằng $P(x) = 0$ và $P(x) = \pm x$ là các nghiệm của bài toán. Ta chứng minh ngoài các nghiệm đó bài toán không còn nghiệm nào khác.

Nếu $P(x) = ax + b$ ($a \ne 0$) thì từ $\sin(ax + b) = a\sin x + b,\; x \in \mathbb{R}$, thay $x = 0$, $x = \pi$ và $x = \frac{\pi}{2}$ suy ra $a = \pm 1,\; b = 0$, cho $2$ nghiệm kể trên.

Giả sử đa thức $P(x)$ bậc nhỏ nhất là $2$ là một nghiệm. Ta có hai lập luận phản chứng:

1. Do $P(x)$ là đa thức nên chỉ có hữu hạn nghiệm trên $[-1; 1]$, giả sử là $n$ nghiệm. Khi đó trên đoạn $[s; s + 1]$ bất kỳ, $P(\sin x)$ có nhiều nhất $2n$ nghiệm (vì trên đoạn độ dài $1$, $\sin x$ nhận mỗi giá trị tối đa $2$ lần). Mặt khác $\deg P \ge 2 \Rightarrow |P'(x)| \to \infty$ khi $x \to \pm\infty$, nên tồn tại $[s; s + 1]$ mà $|P'(x)| > (2n + 1)\pi$. Theo định lý giá trị trung bình, $|P(s + 1) - P(s)| > (2n + 1)\pi$, nên $P(x)$ lấy ít nhất $2n + 1$ bội của $\pi$ trên $[s; s + 1]$, tức $\sin P(x)$ có ít nhất $2n + 1$ nghiệm trên $[s; s + 1]$, mâu thuẫn.
2. Từ $\sin(P(x + 2\pi)) = \sin(P(x))$, với mỗi $(k; h) \in \mathbb{Z} \times \mathbb{Z}$, đặt
$$A_{(k; h)} = \{x \in \mathbb{R} : P(x + 2\pi) - P(x) = 2k\pi \text{ hoặc } P(x + 2\pi) + P(x) = (2h + 1)\pi\}.$$
Vì $\mathbb{R} = \bigcup_{(k; h) \in \mathbb{Z} \times \mathbb{Z}} A_{(k; h)}$ không đếm được nên phải có ít nhất một $A_{(k; h)}$ vô hạn, kéo theo $P(x + 2\pi) - P(x)$ hoặc $P(x + 2\pi) + P(x)$ là đa thức hằng — vô lý khi $\deg P \ge 2$.

*NHƯ HOÀNG*

---

### Bài tập đề nghị — Bài toán 48
*Chứng minh rằng với mọi số nguyên $n > 6$ thì*
$$\left(\frac{n}{2}\right)^n > n! > \left(\frac{n}{3}\right)^n.$$

*KHÁNH HỮU (Hà Nội)*
