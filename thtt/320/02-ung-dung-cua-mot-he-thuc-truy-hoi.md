---
layout: thtt_article
title: "Ứng dụng của một hệ thức truy hồi"
slug: "02-ung-dung-cua-mot-he-thuc-truy-hoi"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Trường (GV THCS Đa Tốn, Gia Lâm, Hà Nội)"
issue: 320
month: "02"
year: 2004
magazine_pages: "tr. 1–2"
pages: "tr. 1–2"
lang: vi
permalink: /thtt/320/02-ung-dung-cua-mot-he-thuc-truy-hoi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-thcs.webp' | relative_url }}" alt="Tiêu mục Dành cho Trung học cơ sở">
</figure>

Bài viết này trình bày cách vận dụng hệ thức truy hồi về tổng hai lũy thừa cùng bậc của hai nghiệm của một phương trình (PT) bậc hai vào giải một số bài toán.

- Ta đã biết phương trình bậc hai
$$x^2 + bx + c = 0 \qquad (1)$$
với $\Delta = b^2 - 4c > 0$ có hai nghiệm là
$$x_1 = -\frac{b}{2} + \frac{\sqrt{\Delta}}{2} \quad \text{và} \quad x_2 = -\frac{b}{2} - \frac{\sqrt{\Delta}}{2}.$$

- Đặt $S_n = x_1^n + x_2^n$ ($n = 1, 2, 3, \dots$) ta có hệ thức sau
$$S_{n+2} + bS_{n+1} + cS_n = 0 \qquad (2)$$
với $S_1 = x_1 + x_2 = -b$, $S_2 = x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1x_2 = b^2 - 2c$.

Thực vậy:
$$(2) \Leftrightarrow x_1^n(x_1^2 + bx_1 + c) + x_2^n(x_2^2 + bx_2 + c) = 0.$$

- Nếu hai số có dạng liên hợp $x_1 = m + n\sqrt{d}$ và $x_2 = m - n\sqrt{d}$ với $n, d$ là số dương thì $x_1 + x_2 = 2m$, $x_1x_2 = m^2 - n^2d$ nên $x_1, x_2$ là hai nghiệm của phương trình bậc hai
$$x^2 - 2mx + m^2 - n^2d = 0 \qquad (3)$$

- Gọi $[x]$ là phần nguyên của số thực $x$, nghĩa là số nguyên lớn nhất không vượt quá $x$, hay $[x] \le x < [x] + 1$.

Nếu $S_n = x_1^n + x_2^n$ nguyên và $0 < x_2 < 1$ thì $x_2^n$ không nguyên $\Rightarrow x_1^n$ không nguyên mà $x_1^n < S_n = x_1^n + x_2^n < x_1^n + 1$ nên $[x_1^n] = S_n - 1$.

Tương tự nếu $S_n = x_1^n + x_2^n$ nguyên và $-1 < x_2 < 0$ thì $x_1^n$ không nguyên mà $x_1^n - 1 < S_n = x_1^n + x_2^n < x_1^n$ nên $[x_1^n] = S_n$.

Dưới đây thông qua một số bài toán chúng tôi muốn chỉ ra rằng khi sử dụng hệ thức truy hồi (2) thì lời giải khá ngắn gọn.

---

**Bài 1.** *Tính giá trị các biểu thức*
$$A = (2 + 3\sqrt{2})^6 + (2 - 3\sqrt{2})^6, \qquad B = \frac{1}{(2 + 3\sqrt{2})^6} + \frac{1}{(2 - 3\sqrt{2})^6}.$$

**Lời giải.** Đặt $x_1 = 2 + 3\sqrt{2}$ và $x_2 = 2 - 3\sqrt{2}$ thì $x_1, x_2$ là hai nghiệm của PT $x^2 - 4x - 14 = 0$. Lúc đó hệ thức (2) có dạng $S_{n+2} = 4S_{n+1} + 14S_n$ ($n = 1, 2, 3, \dots$).

Ta tính được:
- $S_1 = 4$, $S_2 = 44$, $S_3 = 4 \times 44 + 14 \times 4 = 232$,
- $S_4 = 4 \times 232 + 14 \times 44 = 1544$,
- $S_5 = 4 \times 1544 + 14 \times 232 = 9424$,
- $A = S_6 = 4 \times 9424 + 14 \times 1544 = 59312$,
- $B = \dfrac{S_6}{14^6} = \dfrac{59312}{16 \cdot 470596} = \dfrac{3707}{470596}$.

---

**Bài 2.** *Chứng minh rằng phần nguyên của số $(2 + \sqrt{3})^n$ luôn là số lẻ với mọi số tự nhiên $n$.*

**Lời giải.** Đặt $x_1 = 2 + \sqrt{3}$ và $x_2 = 2 - \sqrt{3}$ thì $x_1, x_2$ là hai nghiệm của PT $x^2 - 4x + 1 = 0$. Đặt $S_n = x_1^n + x_2^n$ ta có hệ thức $S_{n+2} = 4S_{n+1} - S_n$. Vì $S_1 = 4$ nên từ hệ thức trên suy ra $S_n$ luôn là số nguyên chẵn, mà $0 < x_2 < 1$ thì $\left[(2 + \sqrt{3})^n\right] = [x_1^n] = S_n - 1$ luôn là số lẻ.

---

**Bài 3.** *Tìm chữ số tận cùng của phần nguyên của số $(5 + 3\sqrt{3})^{2003}$.*

**Lời giải.** Đặt $x_1 = 5 + 3\sqrt{3}$ và $x_2 = 5 - 3\sqrt{3}$ thì $x_1, x_2$ là hai nghiệm của PT $x^2 - 10x - 2 = 0$. Đặt $S_n = x_1^n + x_2^n$ ta có hệ thức $S_{n+2} = 10S_{n+1} + 2S_n$. Vì $S_1 = 10$ nên từ hệ thức trên suy ra $S_n$ luôn chia hết cho 10 với $n$ lẻ, mà $-1 < x_2 < 0$ thì số $\left[(5 + 3\sqrt{3})^{2003}\right] = [x_1^{2003}] = S_{2003}$ luôn có chữ số tận cùng là $0$.

---

**Bài 4.** *Tìm hai chữ số tận cùng của phần nguyên của số $(\sqrt{29} + \sqrt{21})^{2002}$.*

**Lời giải.** Đặt $x_1 = (\sqrt{29} + \sqrt{21})^2 = 50 + 2\sqrt{609}$, $x_2 = (\sqrt{29} - \sqrt{21})^2 = 50 - 2\sqrt{609}$ thì $x_1, x_2$ là hai nghiệm của PT $x^2 - 100x + 64 = 0$. Đặt $S_n = x_1^n + x_2^n$ ta có hệ thức $S_{n+2} = 100S_{n+1} - 64S_n$. Vì $S_1 = 100$ nên từ hệ thức này suy ra $S_n \mathrel{\vdots} 100$ với mọi $n$ lẻ. Vì $0 < x_2 < 1$ nên $\left[(\sqrt{29} + \sqrt{21})^{2002}\right] = [x_1^{1001}] = S_{1001} - 1$, nghĩa là $\left[(\sqrt{29} + \sqrt{21})^{2002}\right]$ có tận cùng là hai chữ số $9$.

---

Các bạn hãy mở rộng hệ thức (2) đối với phương trình bậc ba (xem bài *Sử dụng công thức Vi-ét để giải hệ phương trình* đăng trên THTT số 301 tháng 7 năm 2002).

## Bài tập tự luyện

Xin mời các bạn sử dụng hệ thức truy hồi để giải các bài tập sau:

- **Bài 1.** Tìm phần nguyên của $(4 + \sqrt{15})^8$; $(45 + \sqrt{1999})^{1999}$.
- **Bài 2.** Tìm hai chữ số đứng bên phải và bên trái dấu phẩy của $(\sqrt{3} + \sqrt{2})^{2002}$.
- **Bài 3.** Chứng minh rằng $A = (7 + 4\sqrt{3})^n + (7 - 4\sqrt{3})^n$ nhận giá trị nguyên và không chia hết cho $13$.
- **Bài 4.** Giả sử $x_1, x_2$ là hai nghiệm của PT $x^2 - ax + 1 = 0$ ($a \in \mathbb{Z}$).
  a) Chứng minh $x_1^5 + x_2^5$ nhận giá trị nguyên.
  b) Tìm giá trị nhỏ nhất của $a$ để $x_1^5 + x_2^5$ chia hết cho $25$.
