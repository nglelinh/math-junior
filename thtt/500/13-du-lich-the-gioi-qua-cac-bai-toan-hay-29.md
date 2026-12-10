---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài 29 (Olympic Moldova 1999) & Bài tập đề nghị (Bài 31)"
slug: "13-du-lich-the-gioi-qua-cac-bai-toan-hay-29"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Hoàng Lê Nhật Tùng"
issue: 500
month: 2
year: 2019
magazine_pages: "46"
lang: vi
permalink: /thtt/500/13-du-lich-the-gioi-qua-cac-bai-toan-hay-29/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

Trong bài kỳ này là lời giải các bài toán được đưa ra trong phần bài tập đề nghị ở TH&TT số 498, T12.2018.

**Bài 29. (Olympic Moldova 1999)** *Cho ba số thực dương $a, b, c$. Chứng minh rằng:*
$$\frac{ab}{c(c+a)} + \frac{bc}{a(a+b)} + \frac{ca}{b(b+c)} \ge \frac{a}{c+a} + \frac{b}{a+b} + \frac{c}{b+c}.$$

**Lời giải.** Để chứng minh bài toán đề ra ta chứng minh bài toán tương đương:
$$D = \frac{a(b-c)}{c(c+a)} + \frac{b(c-a)}{a(a+b)} + \frac{c(a-b)}{b(b+c)} \ge 0.$$

Do vai trò bình đẳng khi hoán vị vòng quanh các biến $a, b, c$ nên không mất tính tổng quát, ta có thể giả sử $a = \max(a, b, c)$.

- Nếu $b \ge c$, khi đó:
$$\frac{a(b-c)}{c(c+a)} \ge \frac{a(b-c)}{a(a+b)}; \quad \frac{c(a-b)}{b(b+c)} \ge \frac{c(a-b)}{a(a+b)}$$
$$\Rightarrow D \ge \frac{a(b-c)}{a(a+b)} + \frac{b(c-a)}{a(a+b)} + \frac{c(a-b)}{a(a+b)} = 0.$$

- Nếu $b \le c$, khi đó:
$$\frac{a(b-c)}{c(c+a)} \ge \frac{a(b-c)}{b(b+c)}; \quad \frac{b(c-a)}{a(a+b)} \ge \frac{b(c-a)}{b(b+c)}$$
$$\Rightarrow D \ge \frac{a(b-c)}{b(b+c)} + \frac{b(c-a)}{b(b+c)} + \frac{c(a-b)}{b(b+c)} = 0.$$

Vậy $D \ge 0$. Đẳng thức xảy ra khi $a = b = c$.

**Nhận xét.**
1) Bài toán trên là một câu trong đề thi Olympic Moldova năm 1999, có lời giải của đáp án khá dài và phải sử dụng nhiều đơn vị kiến thức. Lời giải trên khá ngắn gọn và khác với các lời giải đã có. Hơn nữa với cách giải như trên ta giải được bài toán mở rộng sau:

*Cho ba số thực dương $a, b, c$ và $\alpha, \beta > 0$. Chứng minh rằng:*
$$\frac{a(b^\alpha - c^\alpha)}{c(c^\beta + a^\beta)} + \frac{b(c^\alpha - a^\alpha)}{a(a^\beta + b^\beta)} + \frac{c(a^\alpha - b^\alpha)}{b(b^\beta + c^\beta)} \ge 0.$$

Lời giải và mở rộng bài toán trên của bạn *Lê Văn Thái*, tác giả gửi đề toán tới Tòa soạn.

Dưới đây xin giới thiệu một cách chứng minh khác có sử dụng phép thế.

Bất đẳng thức đã cho tương đương với:
$$\frac{b}{c} \cdot \frac{a}{c+a} + \frac{c}{a} \cdot \frac{b}{a+b} + \frac{a}{b} \cdot \frac{c}{b+c} \ge \frac{a}{c+a} + \frac{b}{a+b} + \frac{c}{b+c}$$
$$\Leftrightarrow \frac{b}{c} \cdot \frac{1}{\frac{c}{a} + 1} + \frac{c}{a} \cdot \frac{1}{\frac{a}{b} + 1} + \frac{a}{b} \cdot \frac{1}{\frac{b}{c} + 1} \ge \frac{1}{\frac{c}{a} + 1} + \frac{1}{\frac{a}{b} + 1} + \frac{1}{\frac{b}{c} + 1}.$$

Đặt $x = \dfrac{a}{b}, y = \dfrac{b}{c}, z = \dfrac{c}{a}$ thì $x, y, z$ dương và $xyz = 1$. Bất đẳng thức trở thành:
$$\frac{x}{y+1} + \frac{y}{z+1} + \frac{z}{x+1} \ge \frac{1}{x+1} + \frac{1}{y+1} + \frac{1}{z+1}$$
$$\Leftrightarrow (x - 1)^2 + (y - 1)^2 + (z - 1)^2 + (x + y + z - 3) + (xy^2 + yz^2 + zx^2 - 3) \ge 0. \quad (1)$$

Theo BĐT Cauchy: $x + y + z \ge 3\sqrt[3]{xyz} = 3$ và $xy^2 + yz^2 + zx^2 \ge 3\sqrt[3]{x^3y^3z^3} = 3$. Do đó $(1)$ luôn đúng. BĐT đã cho được chứng minh.

2) Bài này có thể được giải bằng cách sử dụng các BĐT Bunyakovsky, BĐT Cauchy hay BĐT Schwarz. Tuy nhiên, lời giải của một số bạn theo những cách này vẫn còn dài. Khen ngợi các bạn sau có lời giải đúng:

- **Hà Nội:** *Hoàng Tùng*, 12T, THPT chuyên KHTN, ĐHQG Hà Nội; *Ngô Văn Minh Thắng*, 11 Toán 1, THPT chuyên Nguyễn Huệ.
- **Hải Dương:** *Phạm Thanh Phong*, 9A, THCS Võ Thị Sáu, TP. Hải Dương.
- **Quảng Trị:** *Lê Chí Cường*, 10A8, THPT Cam Lộ, H. Cam Lộ.
- **Quảng Ngãi:** *Trương Quang An*, xã Nghĩa Thắng, huyện Tư Nghĩa.
- **Thừa Thiên Huế:** *Lê Quang Quốc Phú*, 10 Toán 2; *Lê Thị Minh Thùy*, *Nguyễn Đức Phát*, *Hoàng Bảo Minh Châu*, *Nguyễn Ái Huyền Trang*, *Nguyễn Thị Bảo Ngọc*, *Nguyễn Đặng Khánh Toàn*, 10 Toán 1; *Đoàn Thị Kim Anh*, 11 Toán 1, THPT chuyên Quốc học Huế.

*NHƯ HOÀNG (Hà Nội)*

---

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.3.2019.*

### BÀI TẬP ĐỀ NGHỊ

**Bài 31.** *Tìm giới hạn $P = \lim\limits_{n \to +\infty} \left\{ (6 + \sqrt{35})^n \right\}$, $\forall n \in \mathbb{N}^*$, trong đó $\{x\} = x - [x]$ với $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

*HOÀNG LÊ NHẬT TÙNG (SV K61 ngành SP Toán, ĐHQG Hà Nội)*
