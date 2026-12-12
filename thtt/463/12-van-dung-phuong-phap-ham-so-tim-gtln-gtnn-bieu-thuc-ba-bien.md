---
layout: thtt_article
title: "Vận dụng phương pháp hàm số vào việc tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức chứa ba biến thường gặp"
slug: "12-van-dung-phuong-phap-ham-so-tim-gtln-gtnn-bieu-thuc-ba-bien"
section: "Diễn đàn dạy học Toán"
author: "Phạm Trọng Thư (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 463
month: "01"
year: 2016
magazine_pages: "28–31, tiếp tr. 32"
pages: "28–32"
lang: vi
permalink: /thtt/463/12-van-dung-phuong-phap-ham-so-tim-gtln-gtnn-bieu-thuc-ba-bien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/463/photos/header-diendan-dayhoc.webp' | relative_url }}" alt="Diễn đàn dạy học Toán">
</figure>

Tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) của biểu thức ba biến luôn là bài toán có mặt ở hầu hết trong các đề thi chọn học sinh giỏi (HSG) cấp THPT và tuyển sinh vào Đại học và Cao đẳng. Không những thế nó còn là bài toán hay và khó nhất trong các đề thi.

Trong chương trình giảng dạy và học tập tìm GTLN, GTNN luôn là chủ đề hấp dẫn đối với người dạy lẫn người học. Việc giảng dạy để làm sao học sinh học tốt chủ đề này luôn là một vấn đề khó. Chủ đề này thường dành cho học sinh có học lực khá, giỏi về toán nên các bài toán đưa ra thường hay và khó.

Để tìm GTLN, GTNN của biểu thức ba biến có nhiều phương pháp, tuy nhiên không có phương pháp nào là vạn năng để giải được mọi bài toán về tìm GTLN, GTNN mà chỉ có những phương pháp giải được một nhóm các bài toán mà thôi. Một trong những phương pháp khá hiệu quả là *"Vận dụng phương pháp hàm số vào việc tìm GTLN, GTNN của biểu thức ba biến thường gặp"*. Đường lối chung để giải bài toán trên bằng phương pháp hàm số là đưa biểu thức chứa ba biến số về biểu thức theo một biến số mới $t$ sau đó sử dụng công cụ đạo hàm, thiết lập bảng biến thiên của hàm số $y = f(t)$ trên tập xác định của nó, từ đó suy ra GTLN và GTNN của biểu thức cần tìm. Bài viết này nhằm giúp các bạn học sinh có cái nhìn rộng hơn về phương pháp hàm số trong các bài toán tìm GTLN, GTNN của biểu thức ba biến.

## I. Định nghĩa và một số lưu ý quan trọng

### 1. Định nghĩa
Cho hàm số $y = f(x)$ xác định trên tập hợp $D \subset \mathbb{R}$.

a) Nếu tồn tại một điểm $x_0 \in D$ sao cho $f(x) \le f(x_0)$ với mọi $x \in D$ thì số $M = f(x_0)$ được gọi là GTLN của hàm số $f$ xác định trên tập hợp $D$, kí hiệu là $M = \max\limits_{x \in D} f(x)$.

b) Nếu tồn tại một điểm $x_0 \in D$ sao cho $f(x) \ge f(x_0)$ với mọi $x \in D$ thì số $m = f(x_0)$ được gọi là GTNN của hàm số $f$ xác định trên tập hợp $D$, kí hiệu là $m = \min\limits_{x \in D} f(x)$.

### 2. Một số lưu ý quan trọng
- Cho hàm số $y = f(x)$ xác định trên tập $K$ (với $K$ là một khoảng hoặc một đoạn hoặc nửa khoảng). Hàm số được gọi là:
  - Đồng biến (tăng) trên $K$, nếu $\forall u, v \in K,\; u < v \Rightarrow f(u) < f(v)$;
  - Nghịch biến (giảm) trên $K$, nếu $\forall u, v \in K,\; u < v \Rightarrow f(u) > f(v)$.
  Hàm số đồng biến hoặc nghịch biến trên $K$ được gọi chung là hàm số đơn điệu trên $K$.
- Khi đề cập đến GTLN hay GTNN của hàm số $f$ mà không nói *"trên tập hợp $D$"* thì ta hiểu đó là giá trị lớn nhất hay nhỏ nhất của $f$ trên tập xác định của nó.
- Khi gặp bài toán tìm GTLN và GTNN của hàm số $f$ liên tục trên một đoạn $[a; b]$, có đạo hàm trên khoảng $(a; b)$ có thể trừ một số hữu hạn điểm và $f'(x) = 0$ chỉ tại một số hữu hạn điểm của khoảng $(a; b)$ thì ta không cần lập bảng biến thiên của hàm $f$ trên đoạn đó.
- Điểm mấu chốt trong cách giải bài toán trên bằng phương pháp hàm số là xây dựng cho được hàm số $f(t)$ với $t \in D$. Trường hợp ta không thể xây dựng trực tiếp hàm $f(t), t \in D$ thỏa mãn $P = f(t)$, ta đi tìm hàm số $f(t)$ thỏa mãn $P \ge f(t)$ (đối với bài toán tìm GTNN) hoặc $P \le f(t)$ (đối với bài toán tìm GTLN).

## II. Một số thí dụ minh họa

Một số dạng thường gặp nhất về bài toán tìm GTLN, GTNN của biểu thức ba biến.

### 1. Đổi biến đối xứng
Từ những điều kiện giả thiết của bài toán và kết hợp một số BĐT quen thuộc chúng ta có thể đưa biểu thức ba biến số có chứa các biểu thức đối xứng cơ bản về biểu thức một biến. Khi đó bài toán đã cho có thể giải quyết được bằng xét hàm số.

Các bước giải:
- Phát hiện một biểu thức có thể chọn làm biến mới;
- Đổi biến;
- Tìm điều kiện của biến mới;
- Xét hàm số theo biến mới với điều kiện của biến mới vừa nêu trên, từ đó ta tìm được kết luận cho bài toán.

**Thí dụ 1.** *Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $A = \dfrac{a^2 + b^2 + c^2}{a + b + c} + ab + bc + ca$. Trong đó $a, b, c$ là các số thực không âm thỏa mãn $3(a + b + c)^2 = 12 + 5(ab + bc + ca)$.*

**Lời giải.** Kết hợp với giả thiết, ta có:

$$A = \frac{a^2 + b^2 + c^2}{\sqrt{24 - 5(a^2 + b^2 + c^2)}} + 12 - 3(a^2 + b^2 + c^2).$$

Từ giả thiết có $12 \ge 3(a^2 + b^2 + c^2) \Rightarrow a^2 + b^2 + c^2 \le 4$; $12 \le 3(a^2 + b^2 + c^2) + a^2 + b^2 + c^2 \Rightarrow a^2 + b^2 + c^2 \ge 3$. Suy ra $3 \le a^2 + b^2 + c^2 \le 4$.

Đặt $t = \sqrt{24 - 5(a^2 + b^2 + c^2)}$. Khi đó $t \in [2; 3]$ và $A = \dfrac{1}{5}\left(3t^2 - t + \dfrac{24}{t}\right) - \dfrac{12}{5}$.

Xét hàm số $f(t) = \dfrac{1}{5}\left(3t^2 - t + \dfrac{24}{t}\right) - \dfrac{12}{5}$ với $t \in [2; 3]$; có

$$f'(t) = \frac{1}{5}\left(6t - 1 - \frac{24}{t^2}\right) = \frac{1}{5}\left((t - 1) + \left(5t - \frac{24}{t^2}\right)\right) > 0,\quad \forall t \in [2; 3]$$

nên hàm số $f(t)$ đồng biến trên $[2; 3]$. Suy ra $\max\limits_{t \in [2; 3]} f(t) = f(3) = 4$; $\min\limits_{t \in [2; 3]} f(t) = f(2) = 2$.

Từ đó, $\max A = 4$, đạt được khi $(a; b; c) = (1; 1; 1)$ và $\min A = 2$, đạt được khi $(a; b; c) = (2; 0; 0)$ và các hoán vị. $\blacksquare$

**Thí dụ 2.** *Tìm giá trị lớn nhất của biểu thức $B = 2015 - 2(ab + bc + ca)^3 + 27a^2 b^2 c^2 - 3(a + b + c)^2 + 12(ab + bc + ca)$, trong đó $a, b, c$ là ba số thực không âm thỏa mãn điều kiện $a + b + c = \sqrt{3}$.*

**Lời giải.** Áp dụng BĐT Cauchy ta có $ab + bc + ca \ge 3\sqrt[3]{a^2 b^2 c^2} \Rightarrow 27a^2 b^2 c^2 \le (ab + bc + ca)^3$ $(1)$.

Mặt khác $a^2 + b^2 + c^2 \ge ab + bc + ca \Rightarrow -3(a^2 + b^2 + c^2) \le -3(ab + bc + ca) \Rightarrow -3(a + b + c)^2 \le -9(ab + bc + ca)$ $(2)$.

Từ $(1)$ và $(2)$ cho ta $B \le 2015 - (ab + bc + ca)^3 + 3(ab + bc + ca)$.

Đặt $t = ab + bc + ca$ thì $0 \le t = ab + bc + ca \le \dfrac{(a + b + c)^2}{3} = 1$ và $B \le -t^3 + 3t + 2015$.

Xét hàm số $f(t) = -t^3 + 3t + 2015$ với $t \in [0; 1]$; có $f'(t) = -3t^2 + 3$, $f'(t) = 0 \Leftrightarrow t = 1$.

Lập bảng biến thiên hàm số $f(t)$ trên $[0; 1]$, ta thấy $\max\limits_{t \in [0; 1]} f(t) = f(1) = 2017$. Từ đó, ta có $\max B = 2017$, đạt được khi $a = b = c = \dfrac{1}{\sqrt{3}}$. $\blacksquare$

### 2. Đánh giá kết hợp đổi biến

#### 2.1. Đánh giá ba biến đối xứng

**Thí dụ 3.** *Tìm giá trị nhỏ nhất của biểu thức $C = \dfrac{2}{a + \sqrt{ab} + \sqrt[3]{abc}} - \dfrac{3}{\sqrt{a + b + c}}$, trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Áp dụng BĐT Cauchy ta có:

$$a + \sqrt{ab} + \sqrt[3]{abc} = a + \frac{1}{2}\sqrt{a \cdot 4b} + \frac{1}{4}\sqrt[3]{a \cdot 4b \cdot 16c} \le a + \frac{1}{2}\cdot\frac{a + 4b}{2} + \frac{1}{4}\cdot\frac{a + 4b + 16c}{3} = \frac{4}{3}(a + b + c).$$

Đẳng thức xảy ra khi và chỉ khi $a = 4b = 16c$. Suy ra $C \ge \dfrac{3}{2(a + b + c)} - \dfrac{3}{\sqrt{a + b + c}}$.

Đặt $t = a + b + c$. Khi đó $t > 0$ và $C \ge \dfrac{3}{2t} - \dfrac{3}{\sqrt{t}}$.

Xét hàm số $f(t) = \dfrac{3}{2t} - \dfrac{3}{\sqrt{t}}$ trên $(0; +\infty)$, có $f'(t) = \dfrac{3}{2t\sqrt{t}} - \dfrac{3}{2t^2}$; $f'(t) = 0 \Leftrightarrow t = 1 \in (0; +\infty)$.

Lập bảng biến thiên hàm số $f(t)$ trên $(0; +\infty)$, ta thấy $\min\limits_{t \in (0; +\infty)} f(t) = f(1) = -\dfrac{3}{2}$.

Từ đó, $\min C = -\dfrac{3}{2}$, đạt được khi $\begin{cases} a, b, c > 0 \\ a + b + c = 1 \\ a = 4b = 16c \end{cases} \Leftrightarrow (a; b; c) = \left(\dfrac{16}{21}; \dfrac{4}{21}; \dfrac{1}{21}\right)$. $\blacksquare$

**Thí dụ 4.** *Tìm giá trị lớn nhất của biểu thức $D = \dfrac{2}{3 + ab + bc + ca} + \sqrt[3]{\dfrac{abc}{(1 + a)(1 + b)(1 + c)}}$, trong đó $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 3$.*

**Lời giải.** Áp dụng BĐT $(x + y + z)^2 \ge 3(xy + yz + zx)$ ta có $(ab + bc + ca)^2 \ge 3abc(a + b + c) = 9abc > 0$. Suy ra $ab + bc + ca \ge 3\sqrt{abc}$ $(1)$.

Ta lại có:

$$(1 + a)(1 + b)(1 + c) = 1 + (a + b + c) + (ab + bc + ca) + abc \ge 1 + 3\sqrt[3]{abc} + 3\sqrt[3]{(abc)^2} + 3\sqrt[3]{(abc)^3} \text{ (chính xác là } + abc\text{)} = (1 + \sqrt[3]{abc})^3. \quad (2)$$

Từ $(1)$ và $(2)$ có $D \le \dfrac{2}{3(1 + \sqrt{abc})} + \dfrac{\sqrt[3]{abc}}{1 + \sqrt[3]{abc}}$.

Đặt $t = \sqrt[6]{abc}$ thì $0 < t \le 1$ $\left(\text{do } 0 < abc \le \left(\dfrac{a + b + c}{3}\right)^3 = 1\right)$. Lúc đó $D \le \dfrac{2}{3(1 + t^3)} + \dfrac{t^2}{1 + t^2}$.

Xét hàm số $f(t) = \dfrac{2}{3(1 + t^3)} + \dfrac{t^2}{1 + t^2}$ trên $t \in (0; 1]$; có

$$f'(t) = \frac{2t(t - 1)(t^5 - 1)}{(1 + t^3)^2 (1 + t^2)^2} > 0,\quad \forall t \in (0; 1)$$

nên hàm số $f(t)$ đồng biến trên $(0; 1]$. Suy ra $\max\limits_{t \in (0; 1]} f(t) = f(1) = \dfrac{5}{6}$.

Từ đó $\max D = \dfrac{5}{6}$, đạt được khi $a = b = c = 1$. $\blacksquare$

#### 2.2. Đánh giá hai biến đối xứng
Với mục đích đưa về xét hàm một biến:
- Khi gặp biểu thức ba biến số mà trong đó chứa biểu thức hai biến có vai trò giống nhau thì chúng ta có thể sử dụng các BĐT quen thuộc để đánh giá hai biến đó. Kết hợp với giả thiết ràng buộc giữa các biến, chúng ta đưa được biểu thức đã cho về biểu thức một biến.
- Khi gặp biểu thức ba biến số mà trong đó chưa có biểu thức hai biến vai trò giống nhau, ta phải đặt ẩn phụ chuyển bài toán về cách vừa nêu ở trên.

**Thí dụ 5.** *Tìm giá trị nhỏ nhất của biểu thức $E = \dfrac{a^2}{(1 + a)^2} + \dfrac{4b^2}{(1 + 2b)^2} + \dfrac{36c^3}{(1 + 3c)^3}$, trong đó $a, b, c$ là các số thực dương thỏa mãn $abc = \dfrac{1}{6}$.*

**Lời giải.** Đặt $x = \dfrac{1}{a}, y = \dfrac{1}{2b}, z = \dfrac{1}{3c}$ thì $x, y, z > 0$ và $xyz = 1$. Lúc đó biểu thức

$$E = \frac{1}{(1 + x)^2} + \frac{1}{(1 + y)^2} + \frac{4}{3(1 + z)^3}.$$

Ta thấy trong $E$ có xuất hiện biểu thức hai biến có vai trò giống nhau là $\dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2}$, cho ta nghĩ đến việc sẽ sử dụng BĐT cho biểu thức này.

Ta có BĐT $\dfrac{1}{(1 + x)^2} + \dfrac{1}{(1 + y)^2} \ge \dfrac{1}{1 + xy}$ $(*)$. Đẳng thức trong $(*)$ xảy ra khi và chỉ khi $x = y = 1$. Thật vậy, BĐT $(*) \Leftrightarrow xy(x - y)^2 + (1 - xy)^2 \ge 0$ luôn đúng.

Áp dụng $(*)$, sử dụng $xyz = 1$ có $E \ge \dfrac{1}{1 + xy} + \dfrac{4}{3(1 + z)^3} = \dfrac{z}{1 + z} + \dfrac{4}{3(1 + z)^3}$.

Xét hàm số $f(z) = \dfrac{z}{1 + z} + \dfrac{4}{3(1 + z)^3}$ trên $(0; +\infty)$. Ta có:

$$f'(z) = \frac{1}{(1 + z)^2} - \frac{4}{(1 + z)^4} = \frac{(z - 1)(z + 3)}{(1 + z)^4};\quad f'(z) = 0 \Leftrightarrow z = 1 \in (0; +\infty).$$

Lập bảng biến thiên hàm số $f(z)$ trên $(0; +\infty)$, thấy $\min\limits_{z \in (0; +\infty)} f(z) = f(1) = \dfrac{2}{3}$. Từ đó, $\min E = \dfrac{2}{3}$, đạt được khi $(a; b; c) = \left(1; \dfrac{1}{2}; \dfrac{1}{3}\right)$. $\blacksquare$

**Thí dụ 6.** *Tìm giá trị lớn nhất của biểu thức $F = \dfrac{1}{\sqrt{1 + x^2}} + \dfrac{1}{\sqrt{1 + y^2}} + \dfrac{1}{\sqrt{1 + z}}$, trong đó $x, y, z$ là các số thực thỏa mãn $0 < x \le y \le z \le 4$ và $xyz = 1$.*

**Lời giải.** Ta có $x, y, z > 0$ và $1 \le z \le 4$ suy ra $xy = \dfrac{1}{z} \le 1$. Áp dụng BĐT Bunyakovsky và BĐT $\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \le \dfrac{2}{1 + ab}$ (với $a, b \ge 0; ab \le 1$) (bạn đọc tự chứng minh). Ta có:

$$\left(\frac{1}{\sqrt{1 + x^2}} + \frac{1}{\sqrt{1 + y^2}}\right)^2 \le 2\left(\frac{1}{1 + x^2} + \frac{1}{1 + y^2}\right) \le \frac{4}{1 + xy} \Rightarrow \frac{1}{\sqrt{1 + x^2}} + \frac{1}{\sqrt{1 + y^2}} \le \frac{2}{\sqrt{1 + xy}}.$$

Do đó $F \le \dfrac{2}{\sqrt{1 + xy}} + \dfrac{1}{\sqrt{1 + z}} = \dfrac{2}{\sqrt{1 + \frac{1}{z}}} + \dfrac{1}{\sqrt{1 + z}} = \dfrac{2\sqrt{z} + 1}{\sqrt{1 + z}}$.

Xét hàm số $f(z) = \dfrac{2\sqrt{z} + 1}{\sqrt{1 + z}}$ với $z \in [1; 4]$, có $f'(z) = \dfrac{2 - \sqrt{z}}{2(1 + z)\sqrt{z(1 + z)}}$, $f'(z) = 0 \Leftrightarrow z = 4$.

Lập bảng biến thiên hàm số $f(z)$ trên $[1; 4]$, ta thấy $\max\limits_{z \in [1; 4]} f(z) = f(4) = \sqrt{5}$. Từ đó $\max F = \sqrt{5}$, đạt được khi $(x; y; z) = \left(\dfrac{1}{2}; \dfrac{1}{2}; 4\right)$. $\blacksquare$

#### 2.3. Đánh giá và kết hợp đổi biến cho một số bài toán không có dạng đặc biệt

**Thí dụ 7.** *Tìm giá trị nhỏ nhất của biểu thức $G = \dfrac{x^3 + x^2 + 36}{2(x + 1)} + \dfrac{y^3 + y^2 + 36}{4(y + 1)} + \dfrac{2z^3 + z^2 + 9}{2z + 1}$, trong đó $x, y, z$ là các số thực dương thỏa mãn $(x - 1)^2 + \left(y - \dfrac{3}{2}\right)^2 + z^2 \le \dfrac{9}{4}$.*

**Lời giải.** Ta có:

$$G = \frac{18}{x + 1} + \frac{9}{y + 1} + \frac{9}{2z + 1} + \frac{x^2}{2} + \frac{y^2}{4} + z^2 = 9\left(\frac{2}{x + 1} + \frac{1}{y + 1} + \frac{1}{2z + 1}\right) + \frac{1}{4}(2x^2 + y^2 + 4z^2).$$

Áp dụng BĐT $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ ($a, b > 0$) $(*)$ (đẳng thức xảy ra khi $a = b$). Ta thấy:

$$\frac{2}{x + 1} + \frac{1}{y + 1} + \frac{1}{2z + 1} = \frac{4}{2x + 2} + \left(\frac{1}{y + 1} + \frac{1}{2z + 1}\right) \ge \frac{4}{2x + 2} + \frac{4}{y + 2z + 2} \ge \frac{16}{2x + y + 2z + 4}. \quad (1)$$

Áp dụng BĐT Bunyakovsky ta có $(2 + 1 + 1)(2x^2 + y^2 + 4z^2) \ge (2x + y + 2z)^2 \Rightarrow 2x^2 + y^2 + 4z^2 \ge \dfrac{1}{4}(2x + y + 2z)^2$ $(2)$.

Từ $(1)$ và $(2)$ suy ra $G \ge \dfrac{144}{2x + y + 2z + 4} + \dfrac{1}{16}(2x + y + 2z)^2$.

Từ giả thiết có $2x + 3y \ge x^2 + y^2 + z^2 + 1 = (x^2 + 4) + (y^2 + 4) + (z^2 + 1) - 8 \ge 4x + 4y + 2z - 8$. Suy ra $0 < 2x + y + 2z \le 8$.

Đặt $t = 2x + y + 2z$, khi đó $0 < t \le 8$ và $G \ge \dfrac{144}{t + 4} + \dfrac{t^2}{16}$.

Xét hàm số $f(t) = \dfrac{144}{t + 4} + \dfrac{t^2}{16}$ trên $(0; 8]$; có $f'(t) = \dfrac{t}{8} - \dfrac{144}{(t + 4)^2}$; $f'(t) = 0 \Leftrightarrow t = 8$ và $f'(t) < 0,\; \forall t \in (0; 8)$.

Lập bảng biến thiên hàm số $f(t)$ trên $(0; 8]$, ta thấy $\min\limits_{t \in (0; 8]} f(t) = f(8) = 16$. Từ đó, $\min G = 16$, đạt được khi $(x; y; z) = (2; 2; 1)$. $\blacksquare$

**Thí dụ 8.** *Tìm giá trị lớn nhất của biểu thức $H = 2(6\sqrt[3]{x} + \sqrt{y}) + 3\sqrt{z} + 2015$, trong đó $x, y, z$ là các số thực không âm thỏa mãn $\begin{cases} x + y + 2z \le 25 \\ 3x + y \le 33. \end{cases}$*

**Lời giải.** Từ giả thiết suy ra $0 \le x \le 11$ và $4x + 2(y + z) \le 58 \Rightarrow y + z \le 29 - 2x$.

Áp dụng BĐT Bunyakovsky, ta có:

$$H \le 12\sqrt[3]{x} + \sqrt{13(y + z)} + 2015 \le 12\sqrt[3]{x} + \sqrt{13(29 - 2x)} + 2015.$$

Xét hàm số $f(x) = 12\sqrt[3]{x} + \sqrt{13(29 - 2x)} + 2015$ trên $[0; 11]$, có $f'(x) = \dfrac{4}{\sqrt[3]{x^2}} - \dfrac{13}{\sqrt{13(29 - 2x)}}$,

$$f'(x) = 0 \Leftrightarrow 4\sqrt{13(29 - 2x)} = 13\sqrt[3]{x^2}. \quad (*)$$

Đặt $t = \sqrt[3]{x},\; t \in [0; \sqrt[3]{11}]$. PT $(*)$ trở thành $13t^4 + 32t^3 - 464 = 0 \Leftrightarrow (t - 2)(13t^3 + 58t^2 + 116t + 232) = 0 \Leftrightarrow t = 2$. Lúc đó $x = 8$.

Tính các giá trị của hàm số $f$ tại các điểm $0, 8$ và $11$: $f(0) = 2015 + \sqrt{377}$; $f(8) = 2052$ và $f(11) = 12\sqrt[3]{11} + \sqrt{91} + 2015$.

Từ đó, ta có $\max\limits_{x \in [0; 11]} f(x) = f(8) = 2052$. Suy ra $\max H = 2052$, đạt được khi $(x; y; z) = (8; 4; 9)$. $\blacksquare$

#### 2.4. Đánh giá đại diện

**Thí dụ 9.** *Tìm giá trị lớn nhất của biểu thức $I = \dfrac{x^2 + xy}{5 - z^2} + \dfrac{y^2 + yz}{5 - x^2} + \dfrac{z^2 + zx}{5 - y^2}$, trong đó $x, y, z$ là các số thực dương thỏa mãn $x^2 + y^2 + z^2 = 3$.*

**Lời giải.** Ta có $x + y \le \sqrt{2(x^2 + y^2)} = \sqrt{2(3 - z^2)}$. Suy ra $\dfrac{x^2 + xy}{5 - z^2} = \dfrac{x(x + y)}{5 - z^2} \le \dfrac{x\sqrt{2(3 - z^2)}}{5 - z^2}$.

Xét hàm số $f(t) = \dfrac{3 - t}{(5 - t)^2}$ trên $(0; 3)$; có $f'(t) = \dfrac{1 - t}{(5 - t)^3} > 0 \Leftrightarrow t < 1 \Rightarrow f(t) \le f(1) = \dfrac{1}{8},\; \forall t \in (0; 3)$.

Từ đó có $f(z^2) = \dfrac{3 - z^2}{(5 - z^2)^2} \le \dfrac{1}{8}$. Do đó $\dfrac{x^2 + xy}{5 - z^2} = \dfrac{x\sqrt{2(3 - z^2)}}{5 - z^2} \le \dfrac{x}{2}$ $(1)$.

Tương tự $\dfrac{y^2 + yz}{5 - x^2} \le \dfrac{y}{2}$ $(2)$, $\dfrac{z^2 + zx}{5 - y^2} \le \dfrac{z}{2}$ $(3)$.

Cộng $(1), (2)$ và $(3)$ theo vế ta được:

$$I \le \frac{x + y + z}{2} \le \frac{\sqrt{3(x^2 + y^2 + z^2)}}{2} = \frac{\sqrt{3 \cdot 3}}{2} = \frac{3}{2}. \quad (*)$$

Đẳng thức trong $(*)$ xảy ra $\Leftrightarrow x = y = z = 1$.

Vậy $\max I = \dfrac{3}{2}$, đạt được khi $x = y = z = 1$. $\blacksquare$

## Bài tập

1. Tìm GTLN của biểu thức $A = \dfrac{3\sqrt[3]{xyz} + 4xyz}{1 + 4(x^2 + y^2 + z^2)}$, trong đó $x, y, z$ là các số thực dương thỏa mãn $4\big((x + y + z)^2 + 4xyz\big) = 8(xy + yz + zx) + 1$.
2. Tìm GTNN của biểu thức $B = \dfrac{x}{1 - x} + \dfrac{y}{1 - y} + \dfrac{z^2}{8(\sqrt{z} - 1)}$, trong đó $0 < x, y < 1$, $z > 1$ và $xyz = 1$.
3. Tìm GTNN của biểu thức $C = \dfrac{x}{y + z} + \dfrac{y}{z + x} + \dfrac{z}{xy + z^2}$, trong đó $x, y, z \in (0; 1]$ thỏa mãn $x + y \ge 1 + z$.
4. Tìm GTNN của biểu thức $D = \dfrac{x}{x + 2y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}$, trong đó $x, y, z \in [1; 9]$ thỏa mãn $x \ge y, x \ge z$.
5. Tìm GTNN của biểu thức $E = (x^4 + y^4 + z^4)\left(\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{z^4}\right)$, trong đó $x, y, z$ là các số thực dương thỏa mãn $x + y \le z$.
6. Tìm GTLN của biểu thức $F = \sqrt{2xy} + \sqrt{2yz} + \dfrac{1}{x + y + z + 1}$, trong đó $x, y, z$ là các số thực dương thỏa mãn $x^2 + (y - 1)^2 + z^2 \le 3$.
7. Tìm giá trị nhỏ nhất của biểu thức $G = \dfrac{x^2}{yz + \sqrt{8 + x^3}} + \dfrac{y^2}{zx + \sqrt{8 + y^3}} + \dfrac{z^2}{xy + \sqrt{8 + z^3}}$, trong đó $x, y, z$ là các số thực dương thỏa mãn $x + y + z \ge 0$.
8. Tìm GTLN của biểu thức $H = \dfrac{a^5 - 2a^3 + a}{b^2 + c^2} + \dfrac{b^5 - 2b^3 + b}{c^2 + a^2} + \dfrac{c^5 - 2c^3 + c}{a^2 + b^2}$, trong đó $a, b, c$ là các số thực dương thỏa mãn $a^2 + b^2 + c^2 = 1$.
