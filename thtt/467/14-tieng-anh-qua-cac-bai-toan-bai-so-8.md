---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 8 & Bài dịch số 5"
slug: 14-tieng-anh-qua-cac-bai-toan-bai-so-8
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 467
month: "05"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/467/14-tieng-anh-qua-cac-bai-toan-bai-so-8/
---

## Bài số 8

**Problem.** Let $m$ and $n$ be positive integers. Consider the set $S = \{am + bn \mid a, b \in \mathbb{N}\}$. Show that $\gcd(m, n) = 1$ iff $\mathbb{N} \setminus S$ has only finite elements.

**Solution.** If $|\mathbb{N} \setminus S|$ is finite, then there exist natural numbers $r, a, b, c,$ and $d$ such that $r = am + bn$ and $r + 1 = cm + dn$. Therefore $(c - a)m + (d - b)n = 1$. Hence $\gcd(m, n) = 1$.

Now, suppose that $\gcd(m, n) = 1$. To prove that $|\mathbb{N} \setminus S|$ is finite, it is enough to show that $S$ contains $m$ or $n$ consecutive natural numbers. Assume that $am + bn = 1$ where $a$ and $b$ are some integers. We might assume that $a < 0$ and $b > 0$. Let $r = n \cdot |a| \cdot m \in S$. We have

$$\begin{aligned}
r + 1 &= n|a|m + am + bn = (n - 1)|a|m + bn \in S, \\
r + 2 &= n|a|m + 2am + 2bn = (n - 2)|a|m + 2bn \in S, \\
&\dots \\
r + (n - 1) &= n|a|m + (n - 1)am + (n - 1)bn = |a|m + (n - 1)bn \in S.
\end{aligned}$$

Thus we have showed that there are $n$ consecutive natural numbers in $S$ and therefore we are done. (q.e.d.)

*Remark.* The method of the proof can be generalized to show a similar statement for any finite number of positive integers, not just $2$ numbers $m$ and $n$.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| --- | --- |
| positive | dương |
| integer | số nguyên |
| gcd (greatest common divisor) | ước chung lớn nhất |
| natural number | số tự nhiên |
| consecutive | liên tiếp |
| generalize | tổng quát hóa |

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## Bài dịch số 5

**Bài toán.** Cho hàm số $f(x)$ liên tục, không âm trên khoảng đóng $[0, 1]$ sao cho $\displaystyle\int_0^1 f(x)\,dx = 0$. Chứng minh rằng $f(x) = 0 \ \forall x \in [0, 1]$.

**Lời giải.** Giả sử tồn tại $c \in [0, 1]$ sao cho $f(c) > 0$. Trước tiên chúng ta xét trường hợp $c \in (0, 1)$.

Do hàm số $f(x)$ liên tục, nên tồn tại một số $\delta > 0$ sao cho $|f(x) - f(c)| < \dfrac{f(c)}{2} \ \forall x \in [c - \delta, c + \delta]$. Ngoài ra, chúng ta có thể chọn $\delta$ đủ bé sao cho $[c - \delta, c + \delta] \subset [0, 1]$.

Đặc biệt, ta có $f(x) > f(c) - \dfrac{f(c)}{2} = \dfrac{f(c)}{2} > 0$, với mỗi $x \in [c - \delta, c + \delta] \subset [0, 1]$. Từ tính không âm của hàm số $f(x)$, ta có

$$\int_0^1 f(x)\,dx \ge \int_{c - \delta}^{c + \delta} \frac{f(c)}{2}\,dx = \delta f(c) > 0.$$

Điều này mâu thuẫn.

Trong trường hợp $c = 0$ và $c = 1$, chúng ta làm tương tự, nhưng thay vì sử dụng lân cận $[c - \delta, c + \delta]$ ta dùng lân cận $[0, \delta]$ và lân cận $[1 - \delta, 1]$ tương ứng (đpcm).

*Nhận xét (Hồ Hải):* Chúc mừng các bạn có lời dịch tốt ở Hà Nội, Hưng Yên, Gia Lai, Đồng Nai và Cà Mau.
