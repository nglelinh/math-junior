---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 101 – Bài toán 103)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-101-103"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 573
month: 3
year: 2025
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/573/du-lich-the-gioi-qua-cac-bai-toan-hay-101-103/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/573/photos/sec-dulichthegioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Giải bài toán 101 (USSR 1990)

*Cho phương trình bậc ba: $x^3 + \square x^2 + \square x + \square = 0$. Bạn $F$ và bạn $T$ chơi một trò chơi gồm ba lượt, ở mỗi lượt trước tiên bạn $F$ chọn một số thực, sau đó bạn $T$ điền số thực đó vào một trong ba ô trống trong phương trình. Sau ba lượt, trò chơi sẽ kết thúc. Bạn $F$ sẽ là người chiến thắng nếu phương trình cuối có ba nghiệm nguyên phân biệt, nếu không thì bạn $T$ là người chiến thắng. Theo em ai sẽ là người có chiến lược chiến thắng?*

**Lời giải.** Bạn $F$ sẽ là người chiến thắng nếu có chiến lược đúng. Xét các ô trống là $a, b, c$, ta có PT là $x^3 + ax^2 + bx + c = 0$. Bạn $F$ chọn số $0$ trong lần đầu tiên. Ta xét các trường hợp sau:

- **TH1:** Bạn $T$ điền $a = 0$. PT trở thành $x^3 + bx + c = 0$. Sau đó $F$ chọn số $-(mnp)^2$ với $m, n, p$ là các số nguyên dương thỏa mãn $m^2 + n^2 = p^2$.
  - Nếu $T$ điền $b = -(mnp)^2$ thì $F$ chọn $c = 0$. PT trở thành $x(x - mnp)(x + mnp) = 0$.
  - Nếu $T$ điền $c = -(mnp)^2$ thì $F$ chọn $b = m^2 n^2 - n^2 p^2 - p^2 m^2$. PT trở thành $(x + m^2)(x + n^2)(x - p^2) = 0$.
  Như vậy với TH1 này PT luôn có $3$ nghiệm nguyên phân biệt và do đó bạn $F$ thắng.

- **TH2:** Bạn $T$ điền $b = 0$. PT trở thành $x^3 + ax^2 + c = 0$. Sau đó $F$ chọn số $m^2(m + 1)^2(m^2 + m + 1)^3$ với $m$ là số nguyên dương lớn hơn $1$.
  - Nếu $T$ điền $a = m^2(m + 1)^2(m^2 + m + 1)^3$ thì $F$ có thể chọn $c = -m^8(m + 1)^8(m^2 + m + 1)^6$. PT trở thành:
    $$(x - mp)\big[x + (m + 1)p\big]\big[x + m(m + 1)p\big] = 0,$$
    ở đó $p = m^2(m + 1)^2(m^2 + m + 1)^2$.
  - Nếu $T$ điền $c = m^2(m + 1)^2(m^2 + m + 1)^3$ thì $F$ có thể chọn $a = -(m^2 + m + 1)^2$. PT trở thành:
    $$(x + mq)\big[x - (m + 1)q\big]\big[x - m(m + 1)q\big] = 0,$$
    ở đó $q = m^2 + m + 1$.
  Với TH2 này PT cũng luôn có $3$ nghiệm nguyên phân biệt và do đó bạn $F$ thắng.

- **TH3:** Bạn $T$ điền $c = 0$. PT trở thành $x^3 + ax^2 + bx = 0 \Leftrightarrow x(x^2 + ax + b) = 0$. Đến đây, $F$ chỉ cần chọn hai số nguyên $a, b$ thỏa mãn $a, b$ khác $0, 1$ và $a + b = -1$, thì PT trở thành $x(x - 1)(x - a) = 0$ hoặc $x(x - 1)(x - b) = 0$. Với TH3 này PT cũng luôn có $3$ nghiệm phân biệt và do đó bạn $F$ thắng.

Dưới đây là một số ví dụ cụ thể:

| $F$ | $T$ | $F$ | $T$ | $F$ | Nghiệm |
|---|---|---|---|---|---|
| $0$ | $a$ | $-3600$ | $b$ | $0$ | $-60,\ 0,\ 60$ |
| $0$ | $a$ | $-3600$ | $c$ | $-481$ | $-16,\ -9,\ 25$ |
| $0$ | $b$ | $4 \cdot 9 \cdot 7^3$ | $a$ | $-2^8 \cdot 3^8 \cdot 7^6$ | $-8 \cdot 27 \cdot 49,\ -4 \cdot 27 \cdot 49,\ 8 \cdot 9 \cdot 49$ |
| $0$ | $b$ | $4 \cdot 9 \cdot 7^3$ | $c$ | $-49$ | $-14,\ 21,\ 42$ |
| $0$ | $c$ | $2$ | $a$ | $-3$ | $-3,\ 0,\ 1$ |
| $0$ | $c$ | $2$ | $b$ | $-3$ | $0,\ 1,\ 2$ |

*Nhận xét (Như Hoàng):* Rất tiếc là Tòa soạn không nhận được bài giải nào của các bạn cho bài này.

---

### Bài tập đề nghị

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30/4/2025.*

**Bài toán 103.** Cho $\dfrac{3}{4} < a < 1$. Chứng minh rằng phương trình
$$x^3(x + 1) = (x + a)(2x + a)$$
có $4$ nghiệm thực phân biệt và tìm các nghiệm này ở dạng chi tiết.
*Khánh Hữu (Hà Nội)*
