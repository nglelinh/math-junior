---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 58 & Đề bài toán 60"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-58"
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái, Lê Mai, La Đại Cương"
issue: 538
month: 4
year: 2022
magazine_pages: "44–45, 36"
pages: "44–45, 36"
lang: vi
permalink: /thtt/538/11-nhieu-cach-giai-cho-mot-bai-toan-58/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-ncg.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 58

**Bài toán 58.** *Cho $x, y, z$ là ba số thực dương. Chứng minh rằng:*
$$\frac{x^3}{x^2 + xy + y^2} + \frac{y^3}{y^2 + yz + z^2} + \frac{z^3}{z^2 + zx + x^2} \ge \frac{x + y + z}{3}.$$

Đặt $P = \dfrac{x^3}{x^2 + xy + y^2} + \dfrac{y^3}{y^2 + yz + z^2} + \dfrac{z^3}{z^2 + zx + x^2}$. Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

### Cách 1

Đặt $N = \dfrac{x^2 y + xy^2}{x^2 + xy + y^2} + \dfrac{y^2 z + yz^2}{y^2 + yz + z^2} + \dfrac{z^2 x + zx^2}{z^2 + zx + x^2}$. Ta có $P + N = x + y + z\ (1)$. Dùng bất đẳng thức Cauchy đánh giá mẫu của $N$:
$$N \le \frac{xy(x + y)}{3xy} + \frac{yz(y + z)}{3yz} + \frac{zx(z + x)}{3zx} = \frac{2}{3}(x + y + z) \quad (2).$$
Từ $(1)$ và $(2)$ suy ra $P \ge \dfrac{1}{3}(x + y + z)$.

### Cách 2

Đặt $Q = \dfrac{xy^2}{x^2 + xy + y^2} + \dfrac{yz^2}{y^2 + yz + z^2} + \dfrac{zx^2}{z^2 + zx + x^2}$. Khi đó:
$$P + Q = \sum_{\text{cyc}} \frac{x(x^2 + y^2)}{x^2 + xy + y^2} \ge \sum_{\text{cyc}} \frac{x(x^2 + y^2)}{x^2 + \frac{x^2 + y^2}{2} + y^2} = \frac{2}{3}(x + y + z) \quad (3).$$
Mặt khác $Q \le \sum_{\text{cyc}} \dfrac{xy^2}{3xy} = \dfrac{1}{3}(x + y + z)\ (4)$. Từ $(3)$ và $(4)$ suy ra $P \ge \dfrac{1}{3}(x + y + z)$.

### Cách 3

Dùng $xy \le \dfrac{x^2 + y^2}{2}$ ta có $\dfrac{x^3}{x^2 + xy + y^2} \ge \dfrac{2x^3}{3(x^2 + y^2)}$, suy ra $P \ge \dfrac{2}{3}\sum_{\text{cyc}} \dfrac{x^3}{x^2 + y^2}$. Áp dụng kỹ thuật Cauchy ngược dấu:
$$\frac{x^3}{x^2 + y^2} = x - \frac{xy^2}{x^2 + y^2} \ge x - \frac{xy^2}{2xy} = x - \frac{y}{2}.$$
Cộng ba bất đẳng thức tương tự thu được $P \ge \dfrac{2}{3}\left(\dfrac{x + y + z}{2}\right) = \dfrac{x + y + z}{3}$.

### Cách 4

Viết $P = \sum_{\text{cyc}} \dfrac{x^4}{x^3 + x^2 y + xy^2}$. Theo bất đẳng thức Schwarz:
$$P \ge \frac{(x^2 + y^2 + z^2)^2}{\sum_{\text{cyc}} (x^3 + x^2 y + xy^2)}.$$
Do $x^2 + y^2 + z^2 \ge \dfrac{1}{3}(x + y + z)^2$ nên:
$$(x^2 + y^2 + z^2)^2 \ge \frac{1}{3}(x^2 + y^2 + z^2)(x + y + z)^2 = \frac{1}{3}\left(\sum_{\text{cyc}}(x^3 + x^2 y + xy^2)\right)(x + y + z),$$
suy ra $P \ge \dfrac{1}{3}(x + y + z)$.

### Cách 5

Áp dụng trực tiếp kỹ thuật Cauchy ngược dấu:
$$\frac{x^3}{x^2 + xy + y^2} = x - \frac{x^2 y + xy^2}{x^2 + xy + y^2} \ge x - \frac{xy(x + y)}{3xy} = \frac{2x - y}{3}.$$
Cộng ba bất đẳng thức tương tự: $P \ge \dfrac{x + y + z}{3}$.

### Cách 6

Ta có phân tích trực tiếp:
$$\frac{x^3}{x^2 + xy + y^2} - \frac{x}{3} = \frac{2x^3 - x^2 y - xy^2}{3(x^2 + xy + y^2)} = \frac{x - y}{3} + \frac{(x + y)(x - y)^2}{3(x^2 + xy + y^2)} \ge \frac{x - y}{3},$$
suy ra $\dfrac{x^3}{x^2 + xy + y^2} \ge \dfrac{2x - y}{3}$. Cộng theo chu trình thu được điều phải chứng minh.

### Cách 7

Theo bất đẳng thức Cauchy: $(x^2 + y^2)(x + y) \ge 2xy(x + y) \Leftrightarrow 3x^3 \ge (x - y)(x^2 + xy + y^2) + x(x^2 + xy + y^2) \Leftrightarrow \dfrac{x^3}{x^2 + xy + y^2} \ge \dfrac{2x - y}{3}$. Cộng ba bất đẳng thức tương tự được $P \ge \dfrac{x + y + z}{3}$.

*Nhận xét & mở rộng (Ngô Văn Thái — TP. Thái Bình; Lê Mai — Hà Nội):* Bài toán có thể tổng quát cho $\alpha \ge 3,\ k > 0$:
$$\frac{x^\alpha}{x^2 + kxy + y^2} + \frac{y^\alpha}{y^2 + kyz + z^2} + \frac{z^\alpha}{z^2 + kzx + x^2} \ge \frac{x^{\alpha - 2} + y^{\alpha - 2} + z^{\alpha - 2}}{k + 2},$$
và mở ra bài toán thú vị với trường hợp $2 < \alpha < 3,\ k > 0$. Ghi nhận các bạn gửi lời giải tốt: Đào Văn Nam (Hà Nội), Phạm Minh Tuấn (Phú Thọ), Cao Thị Khánh Chi (Nghệ An), Trần Thị Thanh Thư (Thừa Thiên Huế), Lê Ngô Nhật Huy (Bến Tre).

## Đề Bài toán 60

**Bài toán 60.** Giải phương trình:
$$\sqrt{x^2 + 2x + 2} - \sqrt{x^2 - 2x + 2} = \sqrt{5} - 1.$$
*La Đại Cương (GV THPT Cam Lộ, Quảng Trị)* — Hạn gửi lời giải: trước ngày 31/5/2022.
