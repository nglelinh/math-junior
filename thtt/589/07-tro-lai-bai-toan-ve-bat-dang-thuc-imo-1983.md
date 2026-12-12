---
layout: thtt_article
title: "Trở lại bài toán về bất đẳng thức trong kỳ thi IMO năm 1983"
slug: "tro-lai-bai-toan-ve-bat-dang-thuc-imo-1983"
section: "Phương pháp giải toán"
author: "Ngô Văn Thái (Hưng Yên)"
issue: 589
month: 7
year: 2026
magazine_pages: "33–36"
pages: "33–36"
lang: vi
permalink: /thtt/589/tro-lai-bai-toan-ve-bat-dang-thuc-imo-1983/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/589/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Kỳ thi Toán học Quốc tế IMO 1983 tại Pháp có một bài toán về bất đẳng thức khó và hay. Dù đã trải qua $43$ năm, nhưng mỗi lần đọc lại bài toán này chúng ta càng khâm phục cách giải đẹp, cô đọng, độc đáo, có một không hai của thí sinh *Bernhard Leeb*. Với cách giải đó, ban giám khảo đã trao cho *Bernhard Leeb* phần thưởng cao nhất của kỳ thi: GIẢI ĐẶC BIỆT.

Tác giả xin giới thiệu lại nội dung bài bất đẳng thức thi IMO 1983 cùng với ba cách giải đẹp, hấp dẫn của ban giám khảo, của *Bernhard Leeb* và của nhà giáo *Trần Phương*. Đồng thời cũng đưa ra một số mở rộng mới cho bài toán, kèm theo các cách giải để bạn đọc tham khảo.

## 1. Bài toán bất đẳng thức trong kỳ thi IMO 1983

*Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0.$$

**Lời giải.**

*Cách 1. Phép thế Ravi, đáp án của ban giám khảo.*  
Vì $a, b, c$ là độ dài ba cạnh của một tam giác nên ta đặt:

$$x = \frac{b + c - a}{2}, \quad y = \frac{c + a - b}{2}, \quad z = \frac{a + b - c}{2}.$$

Khi đó $x, y, z$ là các số dương và $a = y + z, b = z + x, c = x + y$.

Thay $a, b, c$ vào bài toán bất đẳng thức và thực hiện các phép biến đổi, ta được bất đẳng thức tương đương:

$$xy^3 + yz^3 + zx^3 \ge xyz(x + y + z) \quad (1).$$

Theo bất đẳng thức Cauchy – Schwarz ta có:

$$(xy^3 + yz^3 + zx^3)(z + x + y) \ge xyz(x + y + z)^2 \quad (2).$$

Dấu đẳng thức của (2) xảy ra khi và chỉ khi $\frac{xy^3}{z} = \frac{yz^3}{x} = \frac{zx^3}{y}$ hay $x = y = z$. Suy ra dấu "=" của bất đẳng thức đã cho xảy ra khi và chỉ khi $a = b = c$ hay tam giác đã cho là tam giác đều. Bài toán được chứng minh.

*Cách 2. Cách giải của thí sinh Bernhard Leeb.*  
Không mất tính tổng quát, giả sử $a = \max\{a; b; c\}$. Khi đó bất đẳng thức đã cho tương đương với bất đẳng thức:

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) = a(b + c - a)(b - c)^2 + b(a - b)(a - c)(a + b - c) \ge 0.$$

Bất đẳng thức trên luôn đúng, từ đó dẫn đến kết luận của bài toán.

*Cách 3. Cách giải của nhà giáo Trần Phương.*  
Đặt vế trái của bất đẳng thức đã cho là $T$. Ta có:

$$T = \frac{1}{2}\left[(a - b)^2(b + c - a)(b - c + a) + (b - c)^2(c + a - b)(c - a + b) + (c - a)^2(a + b - c)(a - b + c)\right] \ge 0 \quad (\text{luôn đúng}).$$

Từ đây bài toán được chứng minh.

## 2. Một số bài toán mở rộng mới của bài toán về bất đẳng thức trong kỳ thi IMO 1983

**Mở rộng 1.** *Gọi $a, b, c$ là độ dài ba cạnh của một tam giác và $\alpha \ge 2$. Chứng minh rằng:*

$$a^\alpha b(a - b) + b^\alpha c(b - c) + c^\alpha a(c - a) \ge 0.$$

**Lời giải.** Bài toán mở rộng 1 đã đúng trong trường hợp $\alpha = 2$ (chính là bài toán IMO 1983). Tiếp theo ta chứng minh bài toán cũng đúng khi $\alpha > 2$. Bất đẳng thức trong bài toán này không thay đổi khi các biến hoán vị vòng quanh. Không mất tính tổng quát giả sử $a = \max\{a; b; c\}$.
- Nếu $b \ge c \Rightarrow a^{\alpha-2} \ge b^{\alpha-2} \ge c^{\alpha-2} > 0$, $a - b \ge 0, b - c \ge 0, c - a \le 0$. Khi đó ta có:

$$\begin{aligned}
a^{\alpha-2} \cdot a^2 b(a - b) &\ge b^{\alpha-2} a^2 b(a - b) \quad (3), \\
b^{\alpha-2} b^2 c(b - c) &= b^{\alpha-2} b^2 c(b - c) \quad (4), \\
c^{\alpha-2} \cdot c^2 a(c - a) &\ge b^{\alpha-2} c^2 a(c - a) \quad (5).
\end{aligned}$$

Cộng vế với vế của (3), (4), (5) và sử dụng bài toán IMO 1983 sẽ được:

$$a^\alpha b(a - b) + b^\alpha c(b - c) + c^\alpha a(c - a) \ge b^{\alpha-2}\left[a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a)\right] \ge 0.$$

- Nếu $c \ge b \Rightarrow a^{\alpha-2} \ge c^{\alpha-2} \ge b^{\alpha-2} > 0$, $a - b \ge 0, b - c \le 0, c - a \le 0$. Khi đó ta có:

$$\begin{aligned}
a^{\alpha-2} \cdot a^2 b(a - b) &= a^{\alpha-2} a^2 b(a - b) \quad (6), \\
b^{\alpha-2} b^2 c(b - c) &\ge a^{\alpha-2} b^2 c(b - c) \quad (7), \\
c^{\alpha-2} \cdot c^2 a(c - a) &\ge a^{\alpha-2} c^2 a(c - a) \quad (8).
\end{aligned}$$

Cộng vế với vế của (6), (7), (8) và lại sử dụng bài toán IMO 1983 sẽ được:

$$a^\alpha b(a - b) + b^\alpha c(b - c) + c^\alpha a(c - a) \ge a^{\alpha-2}\left[a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a)\right] \ge 0.$$

Đẳng thức của bài toán xảy ra khi và chỉ khi $a = b = c$ hay tam giác đã cho là tam giác đều. Bài toán được chứng minh.

Bài toán về bất đẳng thức IMO 1983 không chỉ đúng khi $a, b, c$ là độ dài ba cạnh của một tam giác mà còn đúng cả trong các trường hợp sau:

**Mở rộng 2.** *Cho $a \ge b \ge c \ge 0$. Chứng minh*

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0 \quad (*).$$

**Lời giải.** Đặt vế trái của (*) là $P$.

*Cách 1.* Ta có $P = (a - b)a(ab - c^2) + (b - c)c(b^2 - ac)$. Giả thiết cho $a \ge b \ge c \ge 0$ nên suy ra $(a - b)a(ab - c^2) \ge 0$ (9). Xét hai trường hợp sau:
- **TH1:** Nếu $(b^2 - ac) \ge 0$ thì $(b - c)c(b^2 - ac) \ge 0$ (10). Từ (9) và (10) ta được $P \ge 0$.
- **TH2:** Nếu $b^2 - ac \le 0$, ta dễ dàng chứng minh được

$$\begin{cases} (a - b)a \ge ac - b^2 \ge 0 \\ ab - c^2 \ge (b - c)c \ge 0 \end{cases}.$$

Từ hệ trên nhân vế với vế của hai bất đẳng thức, ta có $(a - b)a(ab - c^2) \ge (b - c)c(ac - b^2) \ge 0 \Leftrightarrow P \ge 0$.

Dấu đẳng thức của (*) xảy ra khi và chỉ khi $a = b = c$ hoặc $a = b \ne 0, c = 0$ hoặc $a \ne 0, b = c = 0$.

*Cách 2.* Theo bất đẳng thức Cauchy, ta có: $a^3 b + b^3 a \ge 2a^2 b^2$, $b^3 c + c^3 b \ge 2b^2 c^2$, $c^3 a + a^3 c \ge 2a^2 c^2$. Cộng vế với vế của ba bất đẳng thức trên ta được:

$$a^3 b + b^3 c + c^3 a + (a^3 c + b^3 a + c^3 b) \ge 2(a^2 b^2 + b^2 c^2 + c^2 a^2).$$

Mặt khác, từ giả thiết đã cho ta có:

$$(a - b)(b - c)\left[(a^2 + ab + b^2) - (b^2 + bc + c^2)\right] \ge 0 \Leftrightarrow (a^3 - b^3)(b - c) - (b^3 - c^3)(a - b) \ge 0 \Leftrightarrow a^3 b + b^3 c + c^3 a \ge a^3 c + b^3 a + c^3 b.$$

Suy ra $2(a^3 b + b^3 c + c^3 a) \ge 2(a^2 b^2 + b^2 c^2 + c^2 a^2) \Leftrightarrow a^3 b + b^3 c + c^3 a \ge a^2 b^2 + b^2 c^2 + c^2 a^2 \Leftrightarrow a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0$. Vậy $P \ge 0$ (điều phải chứng minh).

*Cách 3.* Nhận thấy $P = a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) = b(a - b)(a - c)(a + b - c) + a(b + c - a)(b - c)^2$. Từ giả thiết ta có $b(a - b)(a - c)(a + b - c) \ge 0$.
- **TH1:** Nếu $(b + c - a) \ge 0$ thì $a(b + c - a)(b - c)^2 \ge 0$, suy ra $P \ge 0$.
- **TH2:** Nếu $(b + c - a) < 0$, ta có:

$$(a - b)(a - c) = a^2 - ab - ac + bc \ge a^2 - ab - ac = a(a - b - c) > 0 \quad (11);$$

$$b(a + b - c) = ab + b^2 - bc \ge b^2 + c^2 - 2bc = (b - c)^2 \ge 0 \quad (12).$$

Nhân vế với vế của (11) và (12) ta được $b(a - b)(a - c)(a + b - c) \ge a(a - b - c)(b - c)^2$. Chuyển vế và rút gọn sẽ được $P \ge 0$.

*Cách 4.* Với giả thiết đã cho dễ thấy $a^2 b \ge ab^2 \Rightarrow a^2 b(a - b) \ge ab^2(a - b)$. Do đó:

$$P \ge ab^2(a - b) + b^2 c(b - c) + c^2 a(c - a) = b^2(a^2 - ab + bc - c^2) - c^2 a(a - c) = (a - c)\left[b^2(a + c - b) - c^2 a\right].$$

Đến đây ta chỉ cần chứng minh $b^2(a + c - b) - c^2 a \ge 0$ là đủ. Thật vậy, ta có:

$$b^2(a + c - b) - c^2 a = a(b^2 - c^2) - b^2(b - c) \ge b(b^2 - c^2) - b^2(b - c) = b^2 c - bc^2 = bc(b - c) \ge 0.$$

Vậy $P \ge 0$.

**Mở rộng 3.** *Cho $a \ge b \ge c > 0$, $\alpha \ge 0$. Chứng minh*

$$\frac{a^2(a - b)}{b^{\alpha-1}} + \frac{b^2(b - c)}{c^{\alpha-1}} + \frac{c^2(c - a)}{a^{\alpha-1}} \ge 0.$$

**Lời giải.**
- Khi $\alpha = 0$, bài toán đã cho trở thành bài toán mở rộng 2.
- Khi $\alpha > 0$, ta đưa bất đẳng thức về dạng:

$$\frac{a^2 b(a - b)}{b^\alpha} + \frac{b^2 c(b - c)}{c^\alpha} + \frac{c^2 a(c - a)}{a^\alpha} \ge 0 \quad (13).$$

Từ $a \ge b \ge c > 0, \alpha > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha > 0$, $a^2 b(a - b) \ge 0, b^2 c(b - c) \ge 0$. Do đó:

$$\text{VT}(13) \ge \frac{a^2 b(a - b)}{a^\alpha} + \frac{b^2 c(b - c)}{a^\alpha} + \frac{c^2 a(c - a)}{a^\alpha} = \frac{1}{a^\alpha}\left[a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a)\right] \ge 0 \quad (**).$$

Bất đẳng thức (**) đúng, do áp dụng mở rộng 2. Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c > 0$.

**Mở rộng 4.** *Cho $a \ge b \ge c \ge 0$, $k \ge 2$. Chứng minh rằng $a^k b(a - b) + b^k c(b - c) + c^k a(c - a) \ge 0$.*

**Lời giải.**

*Cách 1.* Từ giả thiết đã cho dẫn đến $a^{k-2} \ge b^{k-2} \ge c^{k-2} \ge 0$, $(a - b) \ge 0, (b - c) \ge 0, (c - a) \le 0$. Suy ra:

$$\begin{aligned}
a^{k-2} \cdot a^2 b(a - b) &\ge b^{k-2} a^2 b(a - b) \quad (14), \\
b^{k-2} b^2 c(b - c) &= b^{k-2} b^2 c(b - c) \quad (15), \\
c^{k-2} \cdot c^2 a(c - a) &\ge b^{k-2} c^2 a(c - a) \quad (16).
\end{aligned}$$

Cộng vế với vế của (14), (15), (16) và sử dụng bài toán mở rộng 2 sẽ được:

$$a^k b(a - b) + b^k c(b - c) + c^k a(c - a) \ge b^{k-2}\left[a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a)\right] \ge 0.$$

Dấu đẳng thức xảy ra khi $a = b = c$ hoặc $a = b > 0, c = 0$ hoặc $a > 0, b = c = 0$.

*Cách 2 (của bạn Phạm Đức Nam, TP. Hồ Chí Minh).* Với giả thiết đã cho, dễ thấy $a^k b \ge ab^k \Rightarrow a^k b(a - b) \ge ab^k(a - b)$. Do đó ta có:

$$\text{VT} \ge ab^k(a - b) + b^k c(b - c) + c^k a(c - a) = b^k(a^2 - ab + bc - c^2) - c^k a(a - c) = (a - c)\left[b^k(a + c - b) - c^k a\right].$$

Đến đây ta chỉ cần chứng minh $b^k(a + c - b) - c^k a \ge 0$ là đủ. Thật vậy, ta có:

$$b^k(a + c - b) - c^k a = a(b^k - c^k) - b^k(b - c) \ge b(b^k - c^k) - b^k(b - c) = b^k c - bc^k = bc(b^{k-1} - c^{k-1}) \ge 0.$$

Vậy bất đẳng thức được chứng minh.

**Mở rộng 5.** *Cho $a \ge b \ge c > 0$, $k \ge 2$, $\alpha \ge 0$. Chứng minh rằng*

$$\frac{a^k(a - b)}{b^{\alpha-1}} + \frac{b^k(b - c)}{c^{\alpha-1}} + \frac{c^k(c - a)}{a^{\alpha-1}} \ge 0.$$

**Lời giải.**
- Khi $\alpha = 0$, bài toán trở thành bài mở rộng 4.
- Khi $\alpha > 0$, ta đưa bất đẳng thức về dạng:

$$\frac{a^k b(a - b)}{b^\alpha} + \frac{b^k c(b - c)}{c^\alpha} + \frac{c^k a(c - a)}{a^\alpha} \ge 0 \quad (17).$$

Từ $a \ge b \ge c > 0, \alpha > 0 \Rightarrow a^\alpha \ge b^\alpha \ge c^\alpha > 0$, $a^k b(a - b) \ge 0, b^k c(b - c) \ge 0$. Do đó:

$$\text{VT}(17) \ge \frac{a^k b(a - b)}{a^\alpha} + \frac{b^k c(b - c)}{a^\alpha} + \frac{c^k a(c - a)}{a^\alpha} = \frac{1}{a^\alpha}\left[a^k b(a - b) + b^k c(b - c) + c^k a(c - a)\right] \ge 0 \quad (18).$$

Bất đẳng thức (18) đúng là do áp dụng mở rộng 4. Dấu đẳng thức của bài toán xảy ra khi và chỉ khi $a = b = c > 0$.

## Cuối cùng thêm một số bài toán mở rộng để bạn đọc tự giải

1. Cho $a, b, c > 0$ và $\min\{a; b; c\} \ge \frac{1}{4}\max\{a; b; c\}$. Chứng minh rằng

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0.$$

2. Cho $a, b, c > 0$ và $\sqrt{ab}, \sqrt{bc}, \sqrt{ca}$ là độ dài ba cạnh của một tam giác. Chứng minh rằng

$$a^2 b(a - b) + b^2 c(b - c) + c^2 a(c - a) \ge 0.$$

Trở lại bài toán về bất đẳng thức trong kỳ thi IMO 1983 đã cho chúng ta thấy sức sống mãnh liệt của một bài toán bất đẳng thức kinh điển hoán vị vòng quanh không đối xứng. Chúng ta không chỉ thấy lại vẻ đẹp của một lời giải đạt giải đặc biệt từ Bernhard Leeb, mà còn khám phá ra những tầng sâu của tư duy toán học thông qua các phép biến đổi đại số rất nghệ thuật cho những bài toán hình học, bài toán đại số. Việc tổng quát hoá bài toán IMO 1983 với số mũ $\alpha \ge 2$ và các mở rộng khác đã chứng minh rằng một bài toán kinh điển không bao giờ là đứng yên, nó luôn là mảnh đất màu mỡ cho sự sáng tạo. Hy vọng bài viết này sẽ là nguồn cảm hứng nhỏ bé khích lệ các bạn trẻ tiếp tục đào sâu, lật lại những vấn đề cũ để tìm ra những giá trị mới mẻ và ý nghĩa. Chúc các bạn thành công!
