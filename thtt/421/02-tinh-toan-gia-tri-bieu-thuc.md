---
layout: thtt_article
title: "Tính toán giá trị biểu thức"
slug: "02-tinh-toan-gia-tri-bieu-thuc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Văn Chạy (GV THCS&THPT Bàu Hàm, Trảng Bom, Đồng Nai)"
issue: 421
month: "07"
year: 2012
magazine_pages: "1–2, 11"
pages: "1–2, 11"
lang: vi
permalink: /thtt/421/02-tinh-toan-gia-tri-bieu-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/photos/header-thcs.webp' | relative_url }}" alt="Dành cho Trung học cơ sở">
</figure>

Trong các đề thi học sinh giỏi *giải toán trên máy tính điện tử* (HSG-GTTMTĐT) thường xuất hiện dạng bài **tính toán giá trị biểu thức**. Bài viết này xin giới thiệu một số cách tiếp cận chung cho dạng bài toán đó.

## 1. PHƯƠNG PHÁP GIẢI TOÁN

Đối với các bài toán *yêu cầu tính toán cho kết quả là một số nguyên chính xác mà số chữ số vượt quá độ rộng của màn hình máy tính điện tử* thì ta biểu diễn số cần tính dưới dạng $M = a \cdot 10^n + b$ với $a, b$ là các nhóm chữ số phù hợp để khi thực hiện phép tính thì kết quả hiển thị đầy đủ trên màn hình, sau đó kết hợp tính trên máy tính điện tử và trên giấy nháp để tìm kết quả chính xác.

Đối với các bài toán chỉ cần tìm kết quả gần đúng (dưới dạng số thập phân hữu hạn) thì ta nên chia nhỏ bài toán gốc chứa nhiều phép tính thành các bài toán nhỏ, sau đó kết hợp sử dụng các biến nhớ để tính toán tìm kết quả.

Đối với các bài toán có chứa các giá trị lượng giác thì ta cần biết những kiến thức cơ sở của lượng giác. Trong thực hành thao tác bấm phím cần ghi nhớ công thức $\tan\alpha \cdot \cot\alpha = 1$ để chuyển hàm $\cot\alpha$ về hàm $\tan\alpha$ (do trong máy không có phím chức năng tính trực tiếp $\cot\alpha$).

## 2. CÁC THÍ DỤ MINH HỌA

**Thí dụ 1.** *Tính kết quả đúng của các tích sau*

$$P = 13032006 \times 13032007; \qquad Q = 3333355555 \times 3333377777.$$

*(Đề thi HSG GTTMTĐT cấp Khu vực, 2007–2008)*

**Lời giải.** Đặt $x = 1303$, $y = 2006$ ta có

$$P = (x \cdot 10^4 + y)(x \cdot 10^4 + y + 1) = x^2 \cdot 10^8 + 2xy \cdot 10^4 + x \cdot 10^4 + y^2 + y.$$

Tính trên máy tính, sau đó làm tính trên giấy, ta được

$$\begin{aligned}
x^2 \cdot 10^8 &= 169780900000000 \\
2xy \cdot 10^4 &= \phantom{169}52276360000 \\
x \cdot 10^4 &= \phantom{1697809}13030000 \\
y^2 &= \phantom{16978090}4024036 \\
y &= \phantom{16978090000}2006 \\
\hline
P &= 169833193416042.
\end{aligned}$$

- Đặt $A = 33333$; $B = 55555$; $C = 77777$, ta có

$$Q = (A \cdot 10^5 + B)(A \cdot 10^5 + C) = A^2 \cdot 10^{10} + AB \cdot 10^5 + AC \cdot 10^5 + BC.$$

Tính trên máy rồi làm tính, ta được

$$\begin{aligned}
A^2 \cdot 10^{10} &= 11110888890000000000 \\
AB \cdot 10^5 &= \phantom{11110}185181481500000 \\
AC \cdot 10^5 &= \phantom{11110}259254074100000 \\
B \cdot C &= \phantom{11110888890}4320901235 \\
\hline
Q &= 11111333329876501235. \quad \blacksquare
\end{aligned}$$

**Lưu ý 1.** Nếu tính trực tiếp trên máy tính điện tử thì kết quả vượt quá độ rộng hiển thị của màn hình. Do đó để có kết quả chính xác ta cần tách các chữ số thành các bộ phận có $k$ chữ số ($k$ tùy thuộc vào từng loại máy tính cụ thể, thông thường thì $k$ bằng $\frac{1}{2}$ độ rộng hiển thị các chữ số trên màn hình), bắt đầu từ bên phải và thực hiện tính toán. Sau đó kết hợp tính trên máy tính điện tử và trên giấy nháp để được kết quả chính xác cuối cùng. Có thể đặt các biến cho các nhóm chữ số để thuận tiện trong biến đổi đại số.

**Thí dụ 2.** *Tính tổng sau*

$$S = 1 \cdot 1! + 2 \cdot 2! + \dots + 16 \cdot 16!.$$

*(Đề thi HSG - GTTMTĐT, H. Phú Tân, An Giang, 2011–2012)*

**Lời giải.** Vì $n \cdot n! = (n + 1 - 1) \cdot n! = (n + 1)! - n!$ nên ta biến đổi tổng đã cho đồng thời tính toán trên máy tính điện tử và kết hợp tính trên giấy như sau

$$\begin{aligned}
S &= 1 \cdot 1! + 2 \cdot 2! + \dots + 16 \cdot 16! \\
&= (2! - 1!) + (3! - 2!) + \dots + (17! - 16!) \\
&= 17! - 1! = 13! \cdot 14 \cdot 15 \cdot 16 \cdot 17 - 1 \\
&= 6227020800 \cdot 57120 - 1 \\
&= (6227 \cdot 10^6 + 208 \cdot 10^2) \cdot 5712 \cdot 10 - 1 \\
&= 35568624 \cdot 10^7 + 1188096 \cdot 10^3 - 1 \\
&= 355687428096000 - 1 \\
&= 355687428095999. \quad \blacksquare
\end{aligned}$$

**Lưu ý 2.** Nếu không biến đổi để đơn giản tổng trên thì cũng có thể tính trực tiếp kết quả trên máy kết hợp trên giấy một cách tuần tự từng số hạng rồi cộng lại. Tuy nhiên, cách tính đó sẽ mất nhiều thời gian, có khi nhầm lẫn. Trên một số máy tính điện tử (chẳng hạn Casio fx-570ES), nếu dùng chức năng tính tổng thì sẽ cho kết quả là số thập phân gần đúng vì nó vượt quá độ rộng của màn hình máy tính.

**Thí dụ 3.** *Tính giá trị biểu thức sau*

$$I = \frac{x^2(3y - 5z + 4) + 2x(y^3 z^2 - 4) + 2y^2 + z - 6}{x(x^2 + 5y^2 - 7) + z^4 + 8}$$

*với $x = \dfrac{9}{4}$; $y = \dfrac{7}{2}$; $z = 4$.*

**Lời giải.** Lập công thức tính biểu thức trên với ý tưởng dùng các ô nhớ $X, Y, M$ thay thế ba biến $x, y, z$ theo thứ tự như sau

$$\frac{X^2(3Y - 5M + 4) + 2X(Y^3 M^2 - 4) + 2Y^2 + M - 6}{X(X^2 + 5Y^2 - 7) + M^4 + 8}.$$

Sau đó bấm phím `CALC` để nhập các giá trị $X, Y, M$ là $X = \dfrac{9}{4}$; $Y = \dfrac{7}{2}$; $M = 4$ ta nhận được

$$I = \frac{65358}{8479}. \quad \blacksquare$$

**Lưu ý 3.** Nếu nhập trực tiếp các giá trị của $x, y, z$ để tính giá trị của biểu thức thì rất có thể độ rộng màn hình sẽ không đủ, mặc khác dữ liệu được nhập dễ bị nhầm lẫn. Sử dụng các biến nhớ trên máy tính điện tử để nhập công thức cần tính, sau đó dùng phím chức năng tính toán `CALC` để nhập giá trị của các biến giúp ta tránh sai sót khi nhập các phép tính, đồng thời cho thấy định hướng khai thác các chức năng của máy tính hỗ trợ trong việc tính toán. Trong một số bài toán, nếu biểu thức quá phức tạp, cồng kềnh, chúng ta có thể chia nhỏ thành các phép tính nhỏ và lưu giá trị tính toán vào các biến, sau đó tính biểu thức ban đầu qua các biến đó.

**Thí dụ 4.** *Tính giá trị biểu thức*

$$J = \frac{3\sin^3 x + 4\tan x \cdot \cot y + \cos^3 y}{2\cot^2 x + 3\cos^2 x \cdot \sin^3 y + \tan^2 y \cdot \cot\!\left(\dfrac{x}{3}\right)}$$

*biết rằng* $\begin{cases} 2\sin x + 3\cos y = 2,211 \\ 5\sin x - 7\cos y = 1,946. \end{cases}$

**Lời giải.** Ta có

$$\begin{cases} 2\sin x + 3\cos y = 2,211 \\ 5\sin x - 7\cos y = 1,946 \end{cases} \Leftrightarrow \begin{cases} \sin x = 0,735 \\ \cos y = 0,247 \end{cases} \Leftrightarrow \begin{cases} x = 47^\circ 18' 25'' \\ y = 75^\circ 41' 59''. \end{cases}$$

Khi đó lưu số đo góc $x, y$ vào hai ô nhớ trên máy tính điện tử, lưu ý vì trên máy tính điện tử không có phím tính $\cot\alpha$ nên thay vì nhập $\cot\alpha$ ta thay bởi $\dfrac{1}{\tan\alpha}$, sau đó lập biểu thức cần tính có sử dụng phím `CALC`, ta được $J \approx 0,040227236$. $\blacksquare$

Các thí dụ ở trên có thể được giải theo các cách khác, do đó bạn đọc có thể tìm tòi thêm cho mình những lời giải thú vị khác.

## BÀI TẬP TỰ LUYỆN

Tính giá trị các biểu thức sau:

**1.** $A = \dfrac{2\sqrt{1 + \dfrac{1}{4}\!\left(\sqrt{\dfrac{1}{x}} - \sqrt{x}\right)^2}}{\sqrt{1 + \dfrac{1}{4}\!\left(\sqrt{\dfrac{1}{x}} - \sqrt{x}\right)^2} - \dfrac{1}{2}\!\left(\sqrt{\dfrac{1}{x}} - \sqrt{x}\right)}$ khi $x = 17,102010$.

*(Đề thi HSG-GTTMTĐT, TX. Cao Lãnh, tỉnh Đồng Tháp, 2010–2011)*

**2.** $B = \dfrac{1}{2^3} \times \left(\dfrac{2^2 - \dfrac{2^2}{7} + \dfrac{2^2}{7^2} - \dfrac{2^2}{7^3}}{1 - \dfrac{1}{7} + \dfrac{1}{7^2} - \dfrac{1}{7^3}} : \dfrac{1 + \dfrac{1}{3} + \dfrac{1}{3^2} + \dfrac{1}{3^3}}{2 + \dfrac{2}{3} + \dfrac{2}{3^2} + \dfrac{2}{3^3}}\right) : \dfrac{200820082008}{200920092009}$.

*(Đề thi HSG-GTTMTĐT, tỉnh Phú Yên, 2008–2009)*

**3.** $C = \dfrac{1}{x^2 + x} + \dfrac{1}{x^2 + 3x + 2} + \dfrac{1}{x^2 + 5x + 6} + \dfrac{1}{x^2 + 7x + 12} + \dfrac{1}{x^2 + 9x + 20} + \dfrac{1}{x^2 + 11x + 30}$ khi $x = 3,33$.

*(Đề thi HSG-GTTMTĐT, H. Đức Thọ, tỉnh Hà Tĩnh, 2009–2010)*

**4.** $D = x^{2010} + y^{2010}$ với $x^{670} + y^{670} = 6,912$ và $x^{1340} + y^{1340} = 33,76244$.

*(Đề thi HSG-GTTMTĐT, H. Đức Thọ, tỉnh Hà Tĩnh, 2009–2010)*

**5.** $E = \dfrac{3a^3 + 4a\sqrt{b} + 5b\sqrt{a} + b^3}{2a^5 + 3a^2\sqrt{b^3} + \sqrt{a^3 b^2}}$, biết $\begin{cases} 2a + 3b = 2,211 \\ 5a - 7b = 1,946. \end{cases}$

*(Đề thi HSG-GTTMTĐT, tỉnh Quảng Trị, 2009–2010)*

**6.** $F = \sqrt[3]{3 + \sqrt[4]{4 - \sqrt[5]{5 + \sqrt[6]{6 - \sqrt[7]{7 + \sqrt[8]{8 - \sqrt[9]{9 + \sqrt[10]{10 - \sqrt[11]{11 + \sqrt[12]{12}}}}}}}}}}$.

*(Đề thi HSG-GTTMTĐT, tỉnh Tuyên Quang, 2011–2012)*
