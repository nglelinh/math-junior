---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 9 & Bài dịch số 6"
slug: 13-tieng-anh-qua-cac-bai-toan-bai-so-9
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội) & Hồ Hải (Hà Nội)"
issue: 468
month: "06"
year: 2016
magazine_pages: "38"
pages: [40]
lang: vi
permalink: /thtt/468/13-tieng-anh-qua-cac-bai-toan-bai-so-9/
---

## BÀI SỐ 9

**Problem.** *Find all polynomials $P(x)$ such that $P(0) = 0$ and $P(x^2 + 1) = P(x)^2 + 1$.*

**Solution.** Consider the following sequence:

$$a_0 = 0, \quad \text{and} \quad a_{i+1} = a_i^2 + 1 \text{ for } i \ge 0.$$

We will prove that $P(a_i) = a_i$ for every $i$. From that, we can conclude that $P(x) = x$ since they are equal at infinitely many points. By hypothesis, $P(a_0) = a_0$. Assume that $P(a_i) = a_i$.

Now $P(a_{i+1}) = P(a_i^2 + 1) = P(a_i)^2 + 1 = a_i^2 + 1 = a_{i+1}$. Thus, by induction principle we have $P(a_i) = a_i$ for every $i$. So $P(x) = x$.

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *polynomial* | đa thức |
| *infinitely many points* | vô hạn điểm |
| *since* | do, vì |
| *hypothesis* | giả thiết |
| *induction principle* | nguyên lý qui nạp |

*NGUYỄN PHÚ HOÀNG LÂN (Trường ĐHKHTN, ĐHQG Hà Nội)*

---

## BÀI DỊCH SỐ 6

**Bài toán.** *Cho $f(x) = a_nx^n + a_{n-1}x^{n-1} + \dots + a_0$ là một đa thức với hệ số thực thỏa mãn $a_n \ge a_{n-1} \ge \dots \ge a_0 > 0$. Chứng minh rằng mỗi nghiệm $z \in \mathbb{C}$ của $f$ đều thỏa mãn $|z| \le 1$.*

*Chú ý.* Kết quả trên được gọi là định lý của Enestrom – Kakeya.

**Lời giải.** Giả sử tồn tại nghiệm $z \in \mathbb{C}$ của $f$ sao cho $|z| > 1$. Từ $f(z) = 0$, ta có $f(z)(z - 1) = 0$. Do đó

$$(a_nz^{n+1} + a_{n-1}z^n + \dots + a_0z) - (a_nz^n + a_{n-1}z^{n-1} + \dots + a_0) = 0.$$

Điều này tương đương với

$$a_nz^{n+1} = (a_n - a_{n-1})z^n + (a_{n-1} - a_{n-2})z^{n-1} + \dots + (a_1 - a_0)z + a_0.$$

Vì vậy

$$|a_nz^{n+1}| \le |(a_n - a_{n-1})z^n| + |(a_{n-1} - a_{n-2})z^{n-1}| + \dots + |(a_1 - a_0)z| + |a_0|$$

$$\le \left(|a_n - a_{n-1}| + |a_{n-1} - a_{n-2}| + \dots + |a_1 - a_0| + |a_0|\right)|z^n| = |a_nz^n|$$

(đối với bất đẳng thức thứ hai ta sử dụng giả thiết phản chứng $|z| > 1$ và với đẳng thức cuối ta sử dụng tính chất $a_n \ge a_{n-1} \ge \dots \ge a_0 > 0$). Nhưng bất đẳng thức $|a_nz^{n+1}| \le |a_nz^n|$ không thể xảy ra nếu $|z| > 1$ và $a_n > 0$. Đó là điều mâu thuẫn (đpcm).

*Nhận xét.* Nhiều bạn ở Hà Nội, Bắc Ninh, Hưng Yên, Nghệ An, Vĩnh Long có bài dịch tốt, gửi bài sớm đến Tòa soạn. *(Hồ Hải, Hà Nội)*
