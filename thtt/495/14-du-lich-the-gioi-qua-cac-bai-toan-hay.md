---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài 24 & Bài 26)"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Hoàng Lê Nhật Tùng"
issue: 495
month: "09"
year: 2018
magazine_pages: "46"
pages: [48]
lang: vi
permalink: /thtt/495/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-du-lich-the-gioi.webp' | relative_url }}" alt="Mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 493, T7.2018.

**Bài 24** *(Canadian Mathematical Olympiad, 1983)*. *Tìm tất cả các số nguyên dương $w, x, y$ và $z$ sao cho $w! = x! + y! + z!$.*

**Lời giải.** Do tính đối xứng nên ta có thể giả thiết: $x \le y \le z \le w$.

Nếu $y > x$ thì $(x+1)!$ chia hết $y!$, $z!$ và $w!$, vì vậy $(x+1)!$ chia hết $x!$, điều này là vô lý. Vì vậy ta có $x = y$. Bây giờ ta xét hai trường hợp:

- **TH1:** $y < z$. Trong trường hợp này thì $(y+1)!$ chia hết $z!$ và $w!$, vì vậy nó phải chia hết $x! + y! = 2y!$. Điều này kéo theo $(y+1)$ chia hết $2$, và vì vậy $y = 1$. Do vậy $w! = 2 + z!$. Từ đây suy ra $w > z$, và từ $z!$ chia hết $w!$ nên $z!$ chia hết $2$. Kết hợp với $z > y = 1$ suy ra $z = 2$ và $w! = 4$: điều này là không thể. Như vậy trong trường hợp này bài toán không có nghiệm.
- **TH2:** $y = z$. Khi đó ta có $w! = 3x!$. Vì vậy $w > x$ và do đó $(x+1)! \mid w! = 3x! \Rightarrow (x+1) \mid 3$. Do $x \ge 1$ nên $x = 2$, từ đó ta có nghiệm của bài toán là $x = y = z = 2,\ w = 3$.

**Kết luận.** Bài toán có nghiệm duy nhất $(x, y, z, w) = (2, 2, 2, 3)$.

**Nhận xét.** Bài này có thể giải theo cách khác như sau: Rõ ràng $x, y, z < w \Rightarrow x!, y!, z! \le (w-1)!$. Vì vậy ta có $w! = x! + y! + z! \le 3(w-1)! \Rightarrow w \le 3$. Nếu $w \le 2$ thì $x! + y! + z! \ge 3 > 2! \ge w!$ (vô lý). Vậy $w = 3$ và ta có $x = y = z = 2$ thỏa mãn bài toán.

*Như Hoàng (Hà Nội)*

## Bài tập đề nghị

**Bài 26.** *Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca \le 1$. Chứng minh rằng:*

$$a + b + c + \sqrt{3} \ge 8abc\left(\frac{1}{a^2+1} + \frac{1}{b^2+1} + \frac{1}{c^2+1}\right).$$

*(Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.10.2018).*

*Hoàng Lê Nhật Tùng (SV K61 ngành SP Toán, ĐHQG Hà Nội)*

## Math Jokes

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/math-jokes-icon.webp' | relative_url }}" alt="Math Jokes">
</figure>

A visitor to the Royal Tyrrell museum in Alberta asks a museum employee:

*"How old is the skeleton of that T-Rex?"*

*"Precisely 60 million and three years, two months, and 12 days."*

*"How can you know that with such precision?"*

*"That's easy. When I started working here, a sign said that the skeleton was 60 million years old. And that was three years, two months, and 12 days ago..."*
