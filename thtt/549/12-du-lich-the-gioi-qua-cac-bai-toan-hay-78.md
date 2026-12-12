---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Bài toán 78 & Bài toán 80)"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-78"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 549
month: 3
year: 2023
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/549/12-du-lich-the-gioi-qua-cac-bai-toan-hay-78/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

### Giải bài toán 78

**BÀI TOÁN 78 (Vô địch toán Hungary, 1997).** *Tìm tất cả các nghiệm nguyên của phương trình*
$$x^3 + (x + 1)^3 + (x + 2)^3 + \dots + (x + 7)^3 = y^3.$$

**Lời giải.** Đặt $P(x) = x^3 + (x + 1)^3 + (x + 2)^3 + \dots + (x + 7)^3 = 8x^3 + 84x^2 + 420x + 784$.

Nếu $x \ge 0$ thì
$$(2x + 7)^3 = 8x^3 + 84x^2 + 294x + 343 < P(x) < 8x^3 + 120x^2 + 600x + 1000 = (2x + 10)^3,$$
do đó $2x + 7 < y < 2x + 10$. Suy ra $y = 2x + 8$ hoặc $y = 2x + 9$.

Tuy nhiên các phương trình:
$$P(x) - (2x + 8)^3 = -12x^2 + 36x + 272 = 0,$$
$$P(x) - (2x + 9)^3 = -24x^2 - 66x + 55 = 0$$
không thể có bất cứ nghiệm nguyên nào. Vậy nếu $x \ge 0$ thì phương trình đã cho không có nghiệm nguyên.

Ta xét trường hợp $x < 0$.

*Nhận xét:* Vì $P(-x - 7) = -P(x)$ nên $(x; y)$ là một nghiệm của phương trình $\Leftrightarrow (-x - 7; -y)$ cũng là một nghiệm của phương trình.

Do đó phương trình đã cho không có nghiệm nếu $-x - 7 \ge 0$ hay $x \le -7$. Vậy ta chỉ cần xét $-6 \le x \le -1$.

Với $-3 \le x \le -1$ ta có:
- $P(-1) = 440$, không phải là một lập phương;
- $P(-2) = 216 = 6^3$;
- $P(-3) = 64 = 4^3$.

Suy ra $(-2; 6)$ và $(-3; 4)$ là các nghiệm của phương trình đã cho. Theo nhận xét trên thì $(-5; -6)$ và $(-4; -4)$ cũng là các nghiệm thỏa mãn $-6 \le x \le -1$.

Vậy phương trình đã cho có các nghiệm nguyên $(x; y)$ là: $(-2; 6)$, $(-3; 4)$, $(-5; -6)$, $(-4; -4)$.

*Nhận xét:* Hoan nghênh các bạn có lời giải tốt: Nguyễn Minh An (Thanh Hóa), Nguyễn Hải Triều (Nghệ An), Trần Thị Thanh Thư (Thừa Thiên Huế), Nguyễn Hùng Cường (Bình Định). — **Như Hoàng**

---

### Bài tập đề nghị — Bài toán 80

*Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 30.4.2023.*

**BÀI TOÁN 80.** Có bao nhiêu số nguyên dương $n \le 1000$ thỏa mãn
$$\left[\frac{998}{n}\right] + \left[\frac{999}{n}\right] + \left[\frac{1000}{n}\right]$$
không chia hết cho 3?

— **Khánh Hữu (Hà Nội)**
