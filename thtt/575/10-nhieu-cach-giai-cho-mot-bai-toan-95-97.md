---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 95 – Đề bài toán 97)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-95-97"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh (GV Trường Đại học Phạm Văn Đồng, Quảng Ngãi) – Như Hoàng (Hà Nội) – Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 575
month: 5
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/575/nhieu-cach-giai-cho-mot-bai-toan-95-97/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/575/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 95

**Bài toán 95.** *Cho các số thực dương $x, y$ thỏa mãn $x + y \le 1$. Tìm giá trị nhỏ nhất của biểu thức:*

$$S = \frac{1}{x^2 + y^2} + \frac{7}{4xy} + 4xy.$$

*(Đề thi tuyển sinh lớp 10 THPT năm 2024–2025, Quảng Ngãi)*

**Cách 1. Áp dụng bất đẳng thức $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ ($a, b > 0$).**

Biến đổi $S = \left(\dfrac{1}{x^2 + y^2} + \dfrac{1}{2xy}\right) + \left(\dfrac{1}{4xy} + 4xy\right) + \dfrac{1}{xy}$. Ta có:

$$\frac{1}{x^2 + y^2} + \frac{1}{2xy} \ge \frac{4}{(x + y)^2} \ge 4; \qquad \frac{1}{4xy} + 4xy \ge 2; \qquad \frac{1}{xy} \ge \frac{4}{(x + y)^2} \ge 4.$$

Cộng lại được $S \ge 4 + 2 + 4 = 10$. Dấu "=" xảy ra khi $x = y = \dfrac{1}{2}$.

**Cách 2. Đưa về $\dfrac{1}{(x + y)^2}$.**

Từ $\dfrac{1}{x^2 + y^2} + \dfrac{1}{2xy} \ge \dfrac{4}{(x + y)^2}$ và $\dfrac{1}{xy} \ge \dfrac{4}{(x + y)^2}$ suy ra:

$$S \ge \frac{8}{(x + y)^2} + \frac{1}{4xy} + 4xy \ge 8 + 2 = 10.$$

Dấu "=" xảy ra khi $x = y = \dfrac{1}{2}$.

**Cách 3. Dùng điểm rơi đối với $x^2 + y^2$.**

Biến đổi:

$$S = \left[\frac{1}{x^2 + y^2} + 4(x^2 + y^2)\right] + 3\left(\frac{1}{4xy} + 4xy\right) - 4(x + y)^2 + \frac{1}{xy}.$$

Áp dụng AM-GM: $\dfrac{1}{x^2 + y^2} + 4(x^2 + y^2) \ge 4$, $3\left(\dfrac{1}{4xy} + 4xy\right) \ge 6$, $-4(x + y)^2 \ge -4$, $\dfrac{1}{xy} \ge 4$. Do đó $S \ge 4 + 6 - 4 + 4 = 10$. Dấu "=" khi $x = y = \dfrac{1}{2}$.

**Cách 4. Dùng điểm rơi đối với $1 - 2xy$.**

Do $x^2 + y^2 \le 1 - 2xy$ nên $\dfrac{1}{x^2 + y^2} \ge \dfrac{1}{1 - 2xy}$. Biến đổi:

$$S \ge \left[\frac{1}{1 - 2xy} + 4(1 - 2xy)\right] + 3\left(\frac{1}{4xy} + 4xy\right) + \frac{1}{xy} - 4 \ge 4 + 6 + 4 - 4 = 10.$$

Dấu "=" xảy ra khi $x = y = \dfrac{1}{2}$.

**Cách 5. Dùng đạo hàm.**

Từ $S \ge \dfrac{1}{1 - 2xy} + \dfrac{6}{4xy} + \left(\dfrac{1}{4xy} + 4xy\right)$, ta có $\dfrac{1}{4xy} + 4xy \ge 2$. Xét $F = \dfrac{1}{1 - 2xy} + \dfrac{6}{4xy}$ với $t = 2xy \in \left(0; \dfrac{1}{2}\right]$:

$$F(t) = \frac{1}{1 - t} + \frac{3}{t} = \frac{3 - 2t}{t - t^2}, \qquad F'(t) = \frac{-2t^2 + 6t - 3}{(t - t^2)^2} < 0, \quad \forall t \in \left(0; \frac{1}{2}\right].$$

Do đó $F$ nghịch biến trên $\left(0; \dfrac{1}{2}\right]$, suy ra $F(t) \ge F\left(\dfrac{1}{2}\right) = 8$. Vậy $S \ge 2 + 8 = 10$, đạt tại $x = y = \dfrac{1}{2}$.

*Trần Văn Hạnh (GV Trường Đại học Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét (Như Hoàng):* Hoan nghênh các bạn Nguyễn Phạm Minh Phú, Nguyễn Thái Huy, Dương Phú Tài (TP. Hồ Chí Minh), Phan Trung Hiếu (Thái Bình) và Nguyễn Hoài Nhanh (Kiên Giang) đã đóng góp các cách giải tương tự.

## Đề Bài toán 97

*Mời các bạn gửi lời giải Bài toán 97 về Tòa soạn trước ngày 30/6/2025.*

**Bài toán 97.** *Cho $a, b$ dương thỏa mãn $a^2 + b^2 = 6$. Tìm giá trị lớn nhất của biểu thức:*

$$P = \frac{2ab}{a + b + 1}.$$

*Nguyễn Đức Tấn (TP. Hồ Chí Minh)*
