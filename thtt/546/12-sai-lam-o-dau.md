---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp số 542 & Đề mới: Sai sót ở điểm nào?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi, Trần Minh Vũ"
issue: 546
month: 12
year: 2022
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/546/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/546/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp: Phương trình có bao nhiêu nghiệm? *(Đề đăng trên TH&TT số 542, tháng 8 năm 2022)*

**Phân tích sai lầm.**
- Với $a > 1,\; a \ne 1$ thì $a^u = a^v \iff u = v$.
- Với $p, q$ là các số nguyên tố, và $m, n, u, v$ là các số nguyên dương thì $p^m \cdot q^n = p^u \cdot q^v \iff \begin{cases} m = u \\ n = v \end{cases}$.
- Tuy nhiên, trong trường hợp $a, b, m, n, u, v$ là các số thực thì điều sau đây không đúng: $a^m \cdot b^n = a^u \cdot b^v \iff \begin{cases} m = u \\ n = v \end{cases}$.

Do đó lời giải của bạn Tú là sai.

**Lời giải đúng.** Ta biến đổi:
$$2^{x^2 - 2x - 2} \cdot 3^{x^2 - 2x} = 18 \iff 2^{x^2 - 2x} \cdot 3^{x^2 - 2x} = 72 \iff 6^{x^2 - 2x} = 72 \iff x^2 - 2x = \log_6 72$$
$$\iff (x - 1)^2 = 1 + \log_6 72 \iff x = 1 \pm \sqrt{1 + \log_6 72}.$$
Vậy phương trình ban đầu có $2$ nghiệm. Chọn **C**.

*Nhận xét.* Có thể biến đổi phương trình đã cho về $(1 + \log_2 3)x^2 - (2 + 3\log_2 3)x - 2 - \log_2 18 = 0$, là phương trình bậc hai có hệ số $a, c$ trái dấu nên có hai nghiệm phân biệt. Hoan nghênh các bạn Đặng Quỳnh Bảo Uyên, Nguyễn Thị Nhật Thảo, Trần Thị Thanh Thư (THPT chuyên Quốc học Huế, Thừa Thiên Huế) đã phát hiện đúng sai lầm. — *Kihivi*

## Đề kỳ mới: Sai sót ở điểm nào?

Trong kỳ thi chọn học sinh giỏi cấp tỉnh năm học 2020–2021, có một bài tập sau:

*"Giải phương trình sau trên tập số thực $5x^2 - 10x = 4(x - 1)\sqrt{x^2 - 2x + 2}$."*

**Một học sinh đã giải như sau.**

Đặt $a = \sqrt{x^2 - 2x + 2}$. Vì $x^2 - 2x + 2 = (x - 1)^2 + 1$ nên có điều kiện $a \ge 1$. Và theo cách đặt thì $a = \sqrt{(x - 1)^2 + 1} \iff a^2 - 1 = (x - 1)^2$, cho nên ta được $x - 1 = \sqrt{a^2 - 1}$. Ta biến đổi phương trình đã cho như sau:
$$5x^2 - 10x = 4(x - 1)\sqrt{x^2 - 2x + 2} \iff 5(x^2 - 2x + 2) - 4(x - 1)\sqrt{x^2 - 2x + 2} = 10.$$
Do đó theo cách đặt ta được phương trình:
$$5a^2 - 4\sqrt{a^2 - 1}\cdot a = 10 \iff 4a^2 - 4\sqrt{a^2 - 1}\cdot a + \left(\sqrt{a^2 - 1}\right)^2 = 9$$
$$\iff \left(2a - \sqrt{a^2 - 1}\right)^2 = 9 \iff \left[\begin{array}{l} 2a - \sqrt{a^2 - 1} = 3 \\ 2a - \sqrt{a^2 - 1} = -3 \end{array}\right.$$

- **TH1:** $2a - \sqrt{a^2 - 1} = 3 \iff \sqrt{a^2 - 1} = 2a - 3 \iff \begin{cases} a \ge \dfrac{3}{2} \\ 3a^2 - 12a + 10 = 0 \end{cases} \iff a = \dfrac{6 + \sqrt{6}}{3}$. Khi đó từ $x - 1 = \sqrt{a^2 - 1}$ suy ra $x = \sqrt{\left(\dfrac{6 + \sqrt{6}}{3}\right)^2 - 1} + 1 = \sqrt{\dfrac{(3 + 2\sqrt{6})^2}{9}} + 1 = \dfrac{6 + 2\sqrt{6}}{3}$.
- **TH2:** $2a - \sqrt{a^2 - 1} = -3 \iff \sqrt{a^2 - 1} = 2a + 3 \stackrel{\text{do } a \ge 1}{\iff} a^2 - 1 = (2a + 3)^2 \iff 3a^2 + 12a + 10 = 0 \; (*)$. Phương trình $(*)$ có các nghiệm đều âm nên ta không nhận.

*Kết luận:* Phương trình đã cho có nghiệm $x = \dfrac{6 + 2\sqrt{6}}{3}$.

**Câu hỏi:** Lời giải trên không được điểm tối đa, theo các em thì lời giải đã bị sai sót ở điểm nào? Và lời giải đúng của nó là như thế nào?

*Trần Minh Vũ (GV THPT Trần Cao Vân, Gia Lai)*
