---
layout: thtt_article
title: "Giải đáp «Sai ở đâu?» (Số 467) & 1 = 0?"
slug: 13-sai-lam-o-dau-1-bang-0
section: "Sai lầm ở đâu?"
author: "Kihivi & Lê Thế Thông (GV THPT Lê Quảng Chí, TX. Kỳ Anh, Hà Tĩnh)"
issue: 471
month: "09"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/471/13-sai-lam-o-dau-1-bang-0/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/header-slod.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu? *(Đề đăng trên TH&amp;TT số 467, tháng 5 năm 2016)*

**Phân tích sai lầm.** Bạn học sinh đã không chú ý đến điều kiện tồn tại của $C_n^3$ là $n \ge 3$, nên khi tìm được $n = 1$ đã lấy kết quả này (đáng lẽ cần loại bỏ vì không thỏa mãn điều kiện $n \ge 3$).

**Lời giải đúng.**

- Với $n = 1$ ta có:

$$P(x) = (2x^2 + 1)^6(x + 1) = \left(C_6^0 + C_6^1 \cdot 2x^2 + C_6^2 \cdot 4x^4 + \dots + C_6^6 \cdot 2^6 x^{12}\right)(x + 1).$$

Hệ số của $x^3$ trong khai triển là: $C_6^1 \cdot 2 = 12$ (thỏa mãn yêu cầu bài toán).

- Với $n = 2$ ta có:

$$P(x) = (2x^2 + 1)^6(x + 1)^2 = \left(C_6^0 + C_6^1 \cdot 2x^2 + C_6^2 \cdot 4x^4 + \dots + C_6^6 \cdot 2^6 x^{12}\right)(x^2 + 2x + 1).$$

Hệ số của $x^3$ trong khai triển là: $C_6^1 \cdot 2 \cdot 2 = 24$ (không thỏa mãn yêu cầu bài toán).

- Với $n \ge 3$ ta có:

$$P(x) = (2x^2 + 1)^6(x + 1)^n = \left(C_6^0 + C_6^1 \cdot 2x^2 + C_6^2 \cdot 4x^4 + \dots + C_6^6 \cdot 2^6 x^{12}\right)\left(C_n^0 + C_n^1 x + C_n^2 x^2 + C_n^3 x^3 + \dots + C_n^n x^n\right).$$

Hệ số của $x^3$ trong khai triển là: $C_6^0 \cdot C_n^3 + C_6^1 \cdot 2 \cdot C_n^1$. Theo bài ra ta có:

$$C_6^0 \cdot C_n^3 + C_6^1 \cdot 2 \cdot C_n^1 = 12 \Leftrightarrow \frac{n(n - 1)(n - 2)}{6} + 12n = 12 \Leftrightarrow (n - 1)(n^2 - 2n + 72) = 0 \Leftrightarrow n = 1$$

(loại vì không thỏa mãn $n \ge 3$).

*Kết luận:* Giá trị $n$ cần tìm là $n = 1$. $\square$

*Nhận xét.* Các bạn tham gia bài này đều phát hiện đúng sai lầm *(nhiều bạn đến từ Hà Giang, Hưng Yên, Hà Tĩnh, Vĩnh Long, Tiền Giang đưa ra lời giải ngắn gọn).*

*KIHIVI*

---

## $1 = 0$?

Trong giờ học Toán, sau khi học xong bài *Giới hạn của dãy số*, một học sinh phát biểu, khẳng định rằng mình có thể chứng minh được $1 = 0$. Được Thầy giáo mời lên bảng, bạn đó trình bày chứng minh đó như sau:

Ta có:

$$1 = \lim 1 = \lim \frac{n}{n} = \lim \left(\frac{1}{n} + \frac{1}{n} + \frac{1}{n} + \dots + \frac{1}{n}\right) = \lim \frac{1}{n} + \lim \frac{1}{n} + \lim \frac{1}{n} + \dots + \lim \frac{1}{n} = 0.$$

Vậy $1 = 0$.

*Thầy giáo khẳng định cách chứng minh trên là sai. Bạn hãy chỉ ra chỗ sai giúp bạn đó nhé!*

*LÊ THẾ THÔNG (GV THPT Lê Quảng Chí, TX. Kỳ Anh, Hà Tĩnh)*
