---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Giải bài toán 109 – Đề bài toán 111"
slug: "nhieu-cach-giai-cho-mot-bai-toan-109-111"
section: "Nhiều cách giải cho một bài toán"
author: "Ngô Văn Thái – Khánh Bình – Nguyễn Thanh Hải"
issue: 589
month: 7
year: 2026
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/589/nhieu-cach-giai-cho-mot-bai-toan-109-111/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-nhieucachgiai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 109

**BÀI TOÁN 109** *(trên tạp chí in là Bài toán 19)*. *Gọi $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*

$$\frac{a}{b + c - a} + \frac{b}{c + a - b} + \frac{c}{a + b - c} \ge 3.$$

**Lời giải.** Vì $a, b, c$ là độ dài ba cạnh của một tam giác nên $b + c - a > 0, c + a - b > 0, a + b - c > 0$ (*). Do đó $\frac{2a}{b+c-a} > 0, \frac{2b}{c+a-b} > 0, \frac{2c}{a+b-c} > 0$. Tiếp theo ta có các cách giải sau:

*Cách 1.* Hiển nhiên ta có:

$$\begin{aligned}
\left(\frac{2a}{b + c - a} - 2\right)^2 \ge 0 &\Leftrightarrow \left(\frac{2a}{b + c - a}\right)^2 + \left(\frac{2a}{b + c - a}\right) \ge 10\left(\frac{a}{b + c - a}\right) - 4 \\
&\Leftrightarrow \left(\frac{2a}{b + c - a}\right)\left(\frac{2a}{b + c - a} + 1\right) \ge \frac{10a - 4b - 4c + 4a}{b + c - a} \\
&\Leftrightarrow \frac{a}{b + c - a} \ge \frac{7a - 2b - 2c}{a + b + c} \quad (1).
\end{aligned}$$

Tương tự:

$$\frac{b}{c + a - b} \ge \frac{7b - 2c - 2a}{a + b + c} \quad (2), \qquad \frac{c}{a + b - c} \ge \frac{7c - 2a - 2b}{a + b + c} \quad (3).$$

Cộng vế với vế (1), (2), (3) và rút gọn sẽ được:

$$\frac{a}{b + c - a} + \frac{b}{c + a - b} + \frac{c}{a + b - c} \ge 3.$$

Dấu "=" xảy ra khi và chỉ khi $a = b = c$, hay tam giác đã cho đều.

*Cách 2.* Theo BĐT Cauchy đối với hai biến ta có:

$$1 + \frac{b + c - a}{a} \ge 2\sqrt{\frac{b + c - a}{a}} \Leftrightarrow \sqrt{\frac{a}{b + c - a}} \ge \frac{2a}{b + c} \Leftrightarrow \frac{a}{b + c - a} \ge \frac{4a^2}{(b + c)^2}.$$

Mặt khác $2(b^2 + c^2) \ge (b + c)^2$ là bất đẳng thức đúng quen thuộc, suy ra:

$$\frac{a}{b + c - a} \ge \frac{2a^2}{b^2 + c^2} \quad (4), \qquad \frac{b}{c + a - b} \ge \frac{2b^2}{c^2 + a^2} \quad (5), \qquad \frac{c}{a + b - c} \ge \frac{2c^2}{a^2 + b^2} \quad (6).$$

Cộng vế với vế của (4), (5), (6) và áp dụng bất đẳng thức Nesbitt sẽ được:

$$\frac{a}{b + c - a} + \frac{b}{c + a - b} + \frac{c}{a + b - c} \ge 2\left(\frac{a^2}{b^2 + c^2} + \frac{b^2}{c^2 + a^2} + \frac{c^2}{a^2 + b^2}\right) \ge \frac{2 \cdot 3}{2} = 3.$$

*Cách 3.* Theo BĐT Cauchy cho hai biến ta có $4a^2 + (b + c)^2 \ge 4a(b + c) \Leftrightarrow (b + c)^2 \ge 4a(b + c - a) \Leftrightarrow \frac{a}{b + c - a} \ge \frac{4a^2}{(b + c)^2}$. Đến đây tiếp tục làm như cách 2.

*Cách 4.* Bài toán đề ra là BĐT có các biến đối xứng, không mất tính tổng quát giả sử $a \ge b \ge c > 0$, khi đó:

$$\frac{1}{b + c - a} \ge \frac{1}{c + a - b} \ge \frac{1}{a + b - c} > 0 \quad (***).$$

Suy ra $\frac{a - b}{b + c - a} \ge \frac{a - b}{c + a - b} \Leftrightarrow \frac{a}{b + c - a} + \frac{b}{c + a - b} \ge \frac{a}{c + a - b} + \frac{b}{b + c - a}$ (7).

Chứng minh tương tự, có:

$$\frac{a}{b + c - a} + \frac{c}{a + b - c} \ge \frac{a}{a + b - c} + \frac{c}{b + c - a} \quad (8),$$

$$\frac{b}{c + a - b} + \frac{c}{a + b - c} \ge \frac{b}{a + b - c} + \frac{c}{c + a - b} \quad (9).$$

Cộng vế với vế của (7), (8), (9) và đặt vế trái của bài ra là $B$ sẽ được:

$$2B \ge \frac{a + c}{c + a - b} + \frac{c + b}{b + c - a} + \frac{b + a}{a + b - c}$$

$$\Leftrightarrow B \ge \frac{a + c - b}{c + a - b} + \frac{c + b - a}{b + c - a} + \frac{b + a - c}{a + b - c} = 3 \quad (\text{đpcm}).$$

*Cách 5.* BĐT đã cho tương đương với BĐT sau:

$$\frac{a}{b + c - a} - 1 + \frac{b}{c + a - b} - 1 + \frac{c}{a + b - c} - 1 \ge 0 \Leftrightarrow \frac{2a - b - c}{b + c - a} + \frac{2b - c - a}{c + a - b} + \frac{2c - a - b}{a + b - c} \ge 0 \quad (10).$$

Theo (*) và (***) ta có:

$$\frac{2a - b - c}{b + c - a} \ge \frac{2a - b - c}{c + a - b} \quad (11), \qquad \frac{2b - c - a}{c + a - b} = \frac{2b - c - a}{c + a - b} \quad (12), \qquad \frac{2c - a - b}{a + b - c} \ge \frac{2c - a - b}{c + a - b} \quad (13).$$

Cộng theo vế (11), (12), (13) rồi rút gọn lại được BĐT (10), từ đó suy ra điều cần chứng minh.

*Cách 6.* Theo BĐT Cauchy cho ba số sẽ được:

$$\frac{a}{b + c - a} + \frac{b}{c + a - b} + \frac{c}{a + b - c} \ge 3\sqrt[3]{\frac{abc}{(a + b - c)(b + c - a)(c + a - b)}}.$$

Đến đây bài toán được chứng minh nếu ta chứng minh được $abc \ge (a + b - c)(b + c - a)(c + a - b)$. Thật vậy, không mất tính tổng quát, giả sử $a = \max\{a, b, c\}$. Dễ thấy $a^2 \ge a^2 - (b - c)^2 = (a + b - c)(a - b + c)$; tương tự $b^2 \ge (b + c - a)(b - c + a)$ và $c^2 \ge (c + a - b)(c - a + b)$. Nhân vế với vế rồi khai căn bậc hai ta được $abc \ge (a + b - c)(b + c - a)(c + a - b)$, suy ra đpcm.

*Ngô Văn Thái (Hưng Yên)*

*Nhận xét.* Ngoài $6$ cách giải của tác giả, còn có một số cách giải hay của các bạn đọc:

*Cách 7.* Đặt $T = \frac{a}{b+c-a} + \frac{b}{c+a-b} + \frac{c}{a+b-c}$. Áp dụng BĐT Cauchy ta có $a^2 + b^2 + c^2 \ge ab + bc + ca$ (1) và $(a + b + c)^2 \ge 3(ab + bc + ca)$ (2). Áp dụng BĐT Schwarz ta có:

$$T = \frac{a^2}{ab + ac - a^2} + \frac{b^2}{bc + ab - b^2} + \frac{c^2}{ac + bc - c^2} \ge \frac{(a + b + c)^2}{2(ab + bc + ca) - (a^2 + b^2 + c^2)} \ge \frac{(a + b + c)^2}{ab + bc + ca} \ge 3 \quad (\text{đpcm}).$$

*Cách 8 (theo Nguyễn Hoàng Hải và một số bạn).* Đặt $b + c - a = x; c + a - b = y; a + b - c = z$. Suy ra $a = \frac{y + z}{2}; b = \frac{z + x}{2}; c = \frac{x + y}{2}$. Khi đó $2T = \frac{y + z}{x} + \frac{z + x}{y} + \frac{x + y}{z}$, suy ra

$$2T + 3 = (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \ge 3\sqrt[3]{xyz} \cdot 3\sqrt[3]{\frac{1}{xyz}} = 9 \text{ hay } T \ge 3.$$

Hoan nghênh các bạn đóng góp nhiều cách giải: Phùng Quang Minh (Thanh Hóa, 13 cách), Nguyễn Hoàng Hải (6 cách), Lê Hoàng Long (Nghệ An, 8 cách), Vũ Đức Duy (TP. HCM, 5 cách), Đoàn Minh Phúc (Vĩnh Long, 3 cách), Nguyễn Xuân Tùng (TP. HCM, 2 cách), Trần Gia Phú (Hưng Yên), Phan Minh Quân (Quảng Trị), Đào Hữu Thiện (Sóc Trăng).

*Khánh Bình (Hà Nội)*

## Đề bài toán 111

*Mời các bạn gửi lời giải BÀI TOÁN 111 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31/8/2026.*

**BÀI TOÁN 111.** Đội thanh niên tình nguyện của một trường gồm có $2$ học sinh lớp A, $4$ học sinh lớp B và $6$ học sinh lớp C. Trong đợt tham gia tiếp sức mùa thi, họ đứng ngẫu nhiên thành một hàng ngang để chụp ảnh kỷ niệm. Tính xác suất mà đứng giữa hai học sinh lớp A không có học sinh lớp C.

*Nguyễn Thanh Hải (GV THPT Triệu Sơn 4, Thanh Hoá)*
