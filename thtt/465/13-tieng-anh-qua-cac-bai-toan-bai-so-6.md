---
layout: thtt_article
title: "Bài số 6 & Bài dịch số 3"
slug: 13-tieng-anh-qua-cac-bai-toan-bai-so-6
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội), Hồ Hải (Hà Nội)"
issue: 465
month: "03"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/465/13-tieng-anh-qua-cac-bai-toan-bai-so-6/
---

## BÀI SỐ 6

**Problem.** Let $f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_0$ be a polynomial with real coefficients satisfying $a_n \ge a_{n-1} \ge \dots \ge a_0 > 0$. Prove that every solution $z \in \mathbb{C}$ of $f$ satisfies $|z| \le 1$.

**Remark.** The above result is called the Enestrom–Kakeya theorem.

**Solution.** Suppose that there exists a solution $z \in \mathbb{C}$ of $f$ such that $|z| > 1$. Since $f(z) = 0$, we have $f(z)(z - 1) = 0$. Hence

$$(a_n z^{n+1} + a_{n-1} z^n + \dots + a_0 z) - (a_n z^n + a_{n-1} z^{n-1} + \dots + a_0) = 0$$

or equivalently,

$$a_n z^{n+1} = (a_n - a_{n-1}) z^n + (a_{n-1} - a_{n-2}) z^{n-1} + \dots + (a_1 - a_0) z + a_0.$$

Therefore

$$\begin{aligned}
|a_n z^{n+1}| &\le |(a_n - a_{n-1}) z^n| + |(a_{n-1} - a_{n-2}) z^{n-1}| + \dots + |(a_1 - a_0) z| + |a_0| \\
&\le \left(|a_n - a_{n-1}| + |a_{n-1} - a_{n-2}| + \dots + |a_1 - a_0| + |a_0|\right) |z|^n = |a_n z^n|
\end{aligned}$$

(for the second inequality we use the contradiction assumption that $|z| > 1$ and for the last equality we use the fact that $a_n \ge a_{n-1} \ge \dots \ge a_0 > 0$). But the obtained inequality $|a_n z^{n+1}| \le |a_n z^n|$ cannot hold if $|z| > 1$ and $a_n > 0$. This is a contradiction. (q.e.d.)

### Từ vựng

| Từ tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *equivalently* | một cách tương đương |
| *inequality* | bất đẳng thức |
| *equality* | đẳng thức |
| *fact* | tính chất |

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## BÀI DỊCH SỐ 3

**Bài toán.** Cho $n$ là một số tự nhiên lớn hơn $1$. Chứng minh rằng tổng các căn bậc $n$ của đơn vị bằng $0$.

**Lời giải 1.** Gọi $z_1, \dots, z_n$ là tất cả các căn bậc $n$ của đơn vị, nghĩa là $z_1, \dots, z_n$ là các nghiệm phức của phương trình $z^n - 1 = 0$. Vì vậy, ta có thể phân tích thành nhân tử $z^n - 1 = (z - z_1) \cdots (z - z_n)$ $(1)$. Khai triển vế phải của $(1)$ ta thấy hệ số của $z^{n-1}$ ở vế phải của $(1)$ bằng $(-1)(z_1 + \dots + z_n)$. Mặt khác, hệ số của $z^{n-1}$ ở vế trái của $(1)$ bằng $0$. Do đó $z_1 + z_2 + \dots + z_n = 0$ (điều phải chứng minh).

**Lời giải 2.** Giả sử $z_k = \cos\left(\dfrac{2k\pi}{n}\right) + \mathrm{i}\sin\left(\dfrac{2k\pi}{n}\right)$, $k = 1, \dots, n$. Ta biết rằng chúng là tất cả các căn bậc $n$ của đơn vị, lại có $z_1 \cdot z_1 = z_2$, $z_1 \cdot z_2 = z_3, \dots, z_1 \cdot z_{n-1} = z_n$, $z_1 \cdot z_n = z_1$. Từ đó $z_1(z_1 + z_2 + \dots + z_n) = (z_1 + z_2 + \dots + z_n)$. Từ $z_1 \ne 1$ ta có $z_1 + z_2 + \dots + z_n = 0$ (điều phải chứng minh).

*Nhận xét.* Nhiều bạn ở Hà Nội, Lào Cai, Hưng Yên, Nghệ An, Gia Lai có lời dịch tốt và gửi bài sớm về Tòa soạn.

*Hồ Hải (Hà Nội)*
