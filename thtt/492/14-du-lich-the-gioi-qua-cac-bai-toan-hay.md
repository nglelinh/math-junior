---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 20 (IMO 1989) & Bài tập đề nghị 23"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng"
issue: 492
month: "06"
year: 2018
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/492/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải các bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 490, T4/2018.

## Bài 20 (IMO 1989)

**Đề bài.** *Chứng minh rằng với mỗi số nguyên dương $n$, ta có thể tìm được một tập gồm $n$ số nguyên liên tiếp sao cho không số nào trong chúng là lũy thừa của một số nguyên tố.*

### Cách 1

Ta chứng minh rằng tập hợp

$$\left\{(2n + 2)! + 2;\ (2n + 2)! + 3;\ \dots;\ (2n + 2)! + n + 1\right\}$$

thỏa mãn yêu cầu của bài toán. Ta thấy rằng

$$(2n + 2)! + 2 = 2\left[1 + \frac{(2n + 2)!}{2}\right].$$

Từ $\dfrac{(2n + 2)!}{2} \equiv 0 \pmod{2}$, suy ra $1 + \dfrac{(2n + 2)!}{2} \equiv 1 \pmod{2}$. Vì vậy $(2n + 2)! + 2$ không thể là lũy thừa của một số nguyên tố vì nó có một ước chẵn và một ước lẻ lớn hơn $1$.

Bây giờ ta xét

$$(2n + 2)! + k = k\left[1 + \frac{(2n + 2)!}{k}\right]$$

với $2 \le k \le n + 1$. Khi đó ta có

$$(2n + 2)! \equiv 0 \pmod{k^2} \Rightarrow \frac{(2n + 2)!}{k} \equiv 0 \pmod{k} \Rightarrow 1 + \frac{(2n + 2)!}{k} \equiv 1 \pmod{k}.$$

Nếu $(2n + 2)! + k$ là lũy thừa của một số nguyên tố thì do $(2n + 2)! + k$ chia hết cho $k$ nên nó là một lũy thừa của $k$ (hay mọi ước nguyên tố của nó đều là ước nguyên tố của $k$). Nhưng điều này không xảy ra vì $1 + \dfrac{(2n + 2)!}{k} > 1$ nguyên tố cùng nhau với $k$. Vậy ta có điều phải chứng minh.

### Cách 2

Đặt $N = 1 + [(n + 1)!]^2$. Ta sẽ chứng minh không có số nào trong $n$ số nguyên liên tiếp $N + 1, N + 2, \dots, N + n$ là lũy thừa của một số nguyên tố.

Giả sử ngược lại, tồn tại $k, m \in \mathbb{Z}$, $k \ge 1$, $1 \le m \le n$ và số nguyên tố $p$ để $N + m = p^k$.

Ta có $(m + 1) \mid (n + 1)!$, suy ra:

$$(m + 1) \mid \left([(n + 1)!]^2 + (m + 1)\right) = N + m = p^k.$$

Do $1 < m + 1 < N + m$ nên ta có $m + 1 = p^r$ với $0 < r < k \Rightarrow p^{r+1} \mid p^k = N + m$.

Mặt khác $p^r = m + 1 \mid (n + 1)! \Rightarrow p^{2r} \mid [(n + 1)!]^2 = N - 1$, nên $p^{r+1} \mid (N - 1)$ (vì $2r \ge r + 1$). Do đó

$$p^{r+1} \mid (N + m) - (N - 1) = m + 1 = p^r.$$

Điều này là không thể. Vậy ta có điều phải chứng minh. $\square$

---

## Bài tập đề nghị

Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31/7/2018.

**Bài 23.** *Tìm tất cả các nghiệm nguyên của phương trình:*

$$x^3 + (x + 1)^3 + (x + 2)^3 + \dots + (x + 7)^3 = y^3.$$

*(Như Hoàng, Hà Nội)*
