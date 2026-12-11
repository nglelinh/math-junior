---
layout: thtt_article
title: "Một số biện pháp rèn luyện tư duy cho học sinh khi giải bài tập hệ phương trình"
slug: "04-mot-so-bien-phap-ren-luyen-tu-duy-he-phuong-trinh"
section: "Diễn đàn dạy học toán"
author: "Trần Như Ngọc (GV THCS Thuận An, TX. Long Mỹ, Hậu Giang), Mai Hoàn Hảo (GV THPT Long Mỹ, TX. Long Mỹ, Hậu Giang)"
issue: 554
month: 8
year: 2023
magazine_pages: "13–19"
lang: vi
permalink: /thtt/554/04-mot-so-bien-phap-ren-luyen-tu-duy-he-phuong-trinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Dạy học phát triển tư duy cho học sinh (HS) là một trong những mục tiêu của chương trình 2018. Trong thực tế, nội dung dạy học hệ phương trình chứa đựng nhiều tình huống có thể khai thác nhằm phát triển tư duy toán học cho HS. Do đó, giáo viên (GV) cần chú ý thiết kế nội dung và hình thức dạy học thích hợp để vừa hoàn thành mục tiêu về kiến thức, kỹ năng, ... vừa đạt được mục tiêu phát triển tư duy toán học cho các em. Bài viết này giới thiệu với bạn đọc một số biện pháp phát triển tư duy toán học cho HS khi giải bài tập về hệ phương trình.

### 1.1. Biện pháp 1: Quan tâm đúng mức đến việc sử dụng hình học

**Thí dụ 1.** *Giải hệ phương trình*
$$\begin{cases} x^4 - x^3 y + x^2 y^2 = 1 \\ x^3 y - x^2 + xy = 1 \quad (*) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Để hỗ trợ HS định hướng cách giải, GV dùng phần mềm vẽ đồ thị của đường cong $(C_2) : x^3 y - x^2 + xy = 1$ như sau (ở đây chúng tôi sử dụng GeoGebra 5):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-04-h1.svg' | relative_url }}" alt="Đồ thị đường cong (C2): x^3 y - x^2 + xy = 1">
  <figcaption>Đồ thị đường cong $(C_2): x^3 y - x^2 + xy = 1$</figcaption>
</figure>

Điều GV mong muốn là từ đồ thị trên, HS phát hiện được phương trình thứ hai của hệ luôn có dạng hypebol quen thuộc $y = \dfrac{1}{x}$. Tức là, HS nảy sinh suy nghĩ rằng phải chăng $(*)$ luôn có nhân tử chung $xy - 1$?

Sau đó, GV cho HS kiểm tra dự đoán nói trên. Cụ thể:
$$\begin{aligned}
(*) &\Leftrightarrow x^3 y - x^2 + xy = 1 \\
&\Leftrightarrow x^2(xy - 1) + xy - 1 = 0 \\
&\Leftrightarrow (xy - 1)(x^2 + 1) = 0 \\
&\Leftrightarrow xy - 1 = 0 \\
&\Leftrightarrow y = \frac{1}{x}
\end{aligned}$$
(vì $x = y = 0$ không là nghiệm của $(\text{I})$).

Từ đó, thay $y = \dfrac{1}{x}$ vào phương trình thứ nhất của hệ và giải ta được nghiệm $(x; y)$ của $(\text{I})$ là $(\pm 1; \pm 1)$.

Cuối cùng, GV có thể sử dụng phần mềm vẽ đồ thị để minh họa cũng như giúp HS kiểm tra kết quả vừa tìm được:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-04-h2.svg' | relative_url }}" alt="Giao điểm của (C1) và (C2) tại A(-1;-1) và B(1;1)">
  <figcaption>Minh họa giao điểm của $(C_1)$ và $(C_2)$</figcaption>
</figure>

**Thí dụ 2.** *Giải hệ phương trình*
$$\begin{cases} \sqrt{2x + y + 1} - \sqrt{x + y} = 1 \\ 3x + 2y = 4 \quad (*) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Hệ phương trình chứa căn bậc hai nên GV có thể hướng HS nghĩ ngay đến bình phương để làm mất căn. Mặt khác do
$$\left(\sqrt{2x + y + 1}\right)^2 + \left(\sqrt{x + y}\right)^2 = 3x + 2y + 1 \overset{(*)}{=} 4 + 1 = 5$$
nên GV có thể hướng HS đến cách đặt
$$\begin{cases} u = \sqrt{2x + y + 1} \\ v = \sqrt{x + y}. \end{cases}$$
Khi đó, $(\text{I})$ trở thành:
$$\begin{cases} u \ge 0 \\ v \ge 0 \\ u - v = 1 \\ u^2 + v^2 = 5 \end{cases} \quad (\text{II}).$$
Đến đây, GV cho HS vẽ đồ thị của đường thẳng $d : u - v = 1$ và đường tròn $(C) : u^2 + v^2 = 5$ trên cùng mặt phẳng tọa độ $Ouv$ thì sẽ có ngay kết quả $d$ cắt $(C)$ trong góc phần tư thứ nhất tại $A(1; 2)$ (theo trục hoành $v$ và trục tung $u$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-04-h3.svg' | relative_url }}" alt="Đường thẳng d: u - v = 1 cắt đường tròn (C): u^2 + v^2 = 5 tại A và B">
  <figcaption>Đồ thị đường thẳng $d: u - v = 1$ và đường tròn $(C): u^2 + v^2 = 5$</figcaption>
</figure>

Như vậy:
$$(\text{II}) \Leftrightarrow \begin{cases} u = 2 \\ v = 1 \end{cases} \Rightarrow \begin{cases} 2x + y + 1 = 4 \\ x + y = 1 \end{cases} \Leftrightarrow \begin{cases} 2x + y = 3 \\ x + y = 1. \end{cases}$$
Từ đó, ta dễ dàng giải được nghiệm $(x; y)$ của hệ $(\text{I})$ là $(2; -1)$.

### 1.2. Biện pháp 2: Rèn luyện kỹ năng nhận biết điểm đặc biệt ở giả thiết

**Thí dụ 1.** *Giải hệ phương trình*
$$\begin{cases} x(x + y + 1) - 3 = 0 \quad (1) \\ (x + y)^2 - \dfrac{5}{x^2} + 1 = 0 \quad (2) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Phương trình $(2)$ có $x^2$ ở dưới mẫu, đó là điều đặc biệt, cho nên mách bảo ta cần biến đổi $(1)$ theo hướng này (hơn nữa, trong $(1)$ có $x(x + y + 1)$ chứa nhân tử $x$).

Với điều kiện $x \neq 0$, ta có:
$$(\text{I}) \Leftrightarrow \begin{cases} x + y + 1 = \dfrac{3}{x} \\ (x + y)^2 - \dfrac{5}{x^2} + 1 = 0 \end{cases} \quad (\text{II}).$$
Đến đây, HS nhận ra ngay chỉ cần giải theo phương pháp thế thông thường. Thật vậy,
$$(\text{II}) \Leftrightarrow \begin{cases} x + y = \dfrac{3}{x} - 1 \\ (x + y)^2 - \dfrac{5}{x^2} + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x + y = \dfrac{3}{x} - 1 \quad (*) \\ \left(\dfrac{3}{x} - 1\right)^2 - \dfrac{5}{x^2} + 1 = 0 \quad (**). \end{cases}$$
Khai triển $(**)$ và rút gọn cho ta:
$$4\frac{1}{x^2} - 6\frac{1}{x} + 2 = 0 \Leftrightarrow \left[\begin{aligned} \frac{1}{x} &= 1 \\ \frac{1}{x} &= \frac{1}{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= 1 \\ x &= 2. \end{aligned}\right.$$
Thay $x = 1$ vào $(*)$ ta được $y = 1$. Thay $x = 2$ vào $(*)$ ta được $y = -\dfrac{3}{2}$.

Vậy nghiệm $(x; y)$ của $(\text{I})$ là: $(1; 1), \left(2; -\dfrac{3}{2}\right)$.

**Thí dụ 2.** *Giải hệ phương trình*
$$\begin{cases} 2\sqrt{2x + y} = 3 - 2x - y \\ x^2 - 2xy - y^2 = 2 \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Trừ $\sqrt{2x + y}$ ra, các phần còn lại của hệ đều là đa thức thông thường, do đó $\sqrt{2x + y}$ là điểm cần chú ý đồng thời hướng ta vào việc phân tích theo $2x + y$.

Với điều kiện $0 \le 2x + y \le 3$, ta có:
$$(\text{I}) \Leftrightarrow \begin{cases} 2\sqrt{2x + y} = 3 - (2x + y) \\ x^2 - y(2x + y) = 2 \end{cases} \Leftrightarrow \begin{cases} (2x + y) + 2\sqrt{2x + y} - 3 = 0 \quad (1) \\ x^2 - (2x + y)y - 2 = 0 \quad (2) \end{cases} \quad (\text{II}).$$
Đến đây, HS thấy ngay $(1)$ là phương trình bậc hai theo $t = \sqrt{2x + y} \ge 0$. Hơn nữa, chỉ cần giải $(1)$ thì ta có thể tiếp tục giải $(2)$ theo phương pháp thế thông thường. Thật vậy:
$$(1) \Leftrightarrow \left[\begin{aligned} \sqrt{2x + y} &= 1 \ge 0 \\ \sqrt{2x + y} &= -3 < 0. \end{aligned}\right.$$
Vì ta loại $\sqrt{2x + y} = -3 < 0$ cho nên
$$(\text{II}) \Leftrightarrow \begin{cases} 2x + y = 1 \\ x^2 - y - 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x^2 + 2x - 3 = 0 \\ y = x^2 - 2. \end{cases}$$
Từ đấy dễ dàng có được nghiệm $(x; y)$ của $(\text{I})$ là: $(1; -1), (-3; 7)$.

**Thí dụ 3.** *Giải hệ phương trình*
$$\begin{cases} 2x^3 - (y + 2)x^2 + xy = 2 \quad (1) \\ x^2 + x - y = 3 \quad (2) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Nhận thấy ở $(1)$ có thể rút $x$ làm nhân tử chung, đây là điều đặc biệt. Hơn nữa, nếu biến đổi $(1)$ theo hướng này:
$$(1) \Leftrightarrow x\left[2x^2 - (y + 2)x + y\right] = 2$$
thì ta thấy phương trình $2x^2 - (y + 2)x + y = 0$ có $a + b + c = 2 - y - 2 + y = 0$ nên có nghiệm $x_1 = 1$ và $x_2 = \dfrac{y}{2}$.

Tổng hợp các nhận định trên ta được:
$$(1) \Leftrightarrow 2x(x - 1)\left(x - \frac{y}{2}\right) = 2 \Leftrightarrow x(x - 1)(2x - y) = 2.$$
Mặt khác, biến đổi $(2)$ theo những nhân tử thành phần của $(1)$ ta có:
$$(2) \Leftrightarrow x^2 - x + 2x - y = 3 \Leftrightarrow x(x - 1) + (2x - y) = 3.$$
Đến đây, HS nhận ra ngay phương pháp đặt
$$\begin{cases} u = x(x - 1) \\ v = 2x - y \end{cases}$$
để giải hệ đã cho. Khi ấy, $(\text{I})$ trở thành:
$$\begin{cases} uv = 2 \\ u + v = 3 \end{cases} \Leftrightarrow \left[\begin{aligned} &\begin{cases} u = 2 \\ v = 1 \end{cases} \quad (\alpha) \\ &\begin{cases} u = 1 \\ v = 2 \end{cases} \quad (\beta). \end{aligned}\right.$$

- Giải hệ $(\alpha): \begin{cases} u = x^2 - x = 2 \\ v = 2x - y = 1 \end{cases} \Leftrightarrow \begin{cases} x^2 - x - 2 = 0 \\ y = 2x - 1 \end{cases}$ được hai nghiệm $(x; y)$ là $(2; 3), (-1; -3)$.
- Giải hệ $(\beta): \begin{cases} u = x^2 - x = 1 \\ v = 2x - y = 2 \end{cases} \Leftrightarrow \begin{cases} x^2 - x - 1 = 0 \\ y = 2x - 2 \end{cases}$ được hai nghiệm $(x; y)$ là $\left(\dfrac{1 + \sqrt{5}}{2}; -1 + \sqrt{5}\right), \left(\dfrac{1 - \sqrt{5}}{2}; -1 - \sqrt{5}\right)$.

Tóm lại, hệ $(\text{I})$ có bốn nghiệm $(x; y)$ như sau:
$$(2; 3), \quad (-1; -3), \quad \left(\frac{1 + \sqrt{5}}{2}; -1 + \sqrt{5}\right), \quad \left(\frac{1 - \sqrt{5}}{2}; -1 - \sqrt{5}\right).$$

**Thí dụ 4.** *Giải hệ phương trình*
$$\begin{cases} x^2 y = 4 \quad (1) \\ xy(x^2 + y^2) + 2 = (x + y)^2 \quad (2) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Nhận thấy $(2)$ có tính đối xứng, đây là điều đặc biệt mà ta quan tâm để cố gắng phân tích $(2)$ thành nhân tử. Thật vậy, ta có:
$$\begin{aligned}
(2) &\Leftrightarrow xy(x^2 + y^2) + 2 = x^2 + y^2 + 2xy \\
&\Leftrightarrow (x^2 + y^2)(xy - 1) + 2(1 - xy) = 0 \\
&\Leftrightarrow (xy - 1)(x^2 + y^2 - 2) = 0.
\end{aligned}$$
Với $xy = 1$, kết hợp cùng $(1): x^2 y = 4$ ta được nghiệm $(x; y) = \left(4; \dfrac{1}{4}\right)$.

Tuy nhiên, trong trường hợp $x^2 + y^2 = 2$, việc kết hợp với $(1)$ cho ta hệ $\begin{cases} x^2 + y^2 = 2 \\ x^2 y = 4 \end{cases}$ vô nghiệm.

Vậy, hệ $(\text{I})$ đã cho chỉ có nghiệm $(x; y)$ duy nhất là $\left(4; \dfrac{1}{4}\right)$.

### 1.3. Biện pháp 3: Định hướng lời giải trên cơ sở kết nối kiến thức cũ

**Thí dụ 1.** *Giải hệ phương trình*
$$\begin{cases} xy + x + 1 = 7y \quad (1) \\ x^2 y^2 + xy + 1 = 13y^2 \quad (2) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Nhận thấy $(2)$ có vế trái giống hằng đẳng thức bình phương của một tổng nên GV có thể hướng dẫn HS biến đổi theo hướng này, cụ thể:
$$(\text{I}) \Leftrightarrow \begin{cases} xy + 1 + x = 7y \\ x^2 y^2 + 2xy + 1 - xy = 13y^2 \end{cases} \Leftrightarrow \begin{cases} (xy + 1) + x = 7y \quad (*) \\ (xy + 1)^2 - xy = 13y^2 \quad (**) \end{cases} \quad (\text{II}).$$
Vì $(*)$ có $x$ và $(**)$ có $-xy$ nên theo lẽ thường HS sẽ nghĩ cần nhân $(*)$ cho $y$ rồi cộng hai phương trình ấy theo vế để làm mất số hạng $xy$. Hơn nữa, nếu thực hiện như vậy thì vế phải ở $(*)$ sẽ có $7y^2$ là đa thức đồng dạng với vế phải của $(**)$, điều này càng củng cố thêm rằng cách giải này là phù hợp.

Dễ thấy $x = y = 0$ không là nghiệm của $(\text{I})$ nên $y \neq 0$. Khi đó:
$$(\text{II}) \Leftrightarrow \begin{cases} (xy + 1)y + xy = 7y^2 \\ (xy + 1)^2 - xy = 13y^2. \end{cases}$$
Suy ra:
$$(xy + 1)^2 + y(xy + 1) - 20y^2 = 0. \quad (3)$$
GV gợi ý cho HS nhận thấy $(3)$ là phương trình bậc hai theo $t = xy + 1$ và nếu hướng giải trên là hợp lý thì $\Delta$ sẽ là số chính phương. Xét $(3)$, ta có:
$$\Delta = y^2 - 4 \cdot 1 \cdot (-20y^2) = y^2 + 80y^2 = 81y^2 = (9y)^2.$$
Suy ra:
$$(3) \Leftrightarrow \left[\begin{aligned} xy + 1 &= \frac{-y - 9y}{2} = -5y \\ xy + 1 &= \frac{-y + 9y}{2} = 4y. \end{aligned}\right.$$
Kéo theo:
$$(\text{II}) \Leftrightarrow \begin{cases} -x + 7y = xy + 1 \\ \left[\begin{aligned} xy + 1 &= -5y \\ xy + 1 &= 4y \end{aligned}\right. \end{cases} \Leftrightarrow \left[\begin{aligned} &\begin{cases} -x + 7y = -5y \\ xy + 1 = -5y \end{cases} \quad (\alpha) \\ &\begin{cases} -x + 7y = 4y \\ xy + 1 = 4y \end{cases} \quad (\beta). \end{aligned}\right.$$
Hệ $(\alpha) \Leftrightarrow \begin{cases} x = 12y \\ 12y^2 + 5y + 1 = 0 \end{cases}$: vô nghiệm.

Giải hệ $(\beta) \Leftrightarrow \begin{cases} x = 3y \\ 3y^2 - 4y + 1 = 0 \end{cases}$ ta được hai nghiệm $(x; y)$ là $(3; 1), \left(1; \dfrac{1}{3}\right)$. Hơn nữa, đấy cũng chính là hai nghiệm của hệ $(\text{I})$ đã cho.

**Thí dụ 2.** *Giải hệ phương trình*
$$\begin{cases} x^2 + 2xy - 3y^2 = 0 \quad (1) \\ x|x| + y|y| = -2 \quad (2) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Trực giác giúp HS nhận ra ngay $(1)$ có vế trái giống hằng đẳng thức bình phương của một tổng nên GV có thể gợi ý cho HS biến đổi theo hướng này, cụ thể:
$$(1) \Leftrightarrow x^2 + 2xy + y^2 - 4y^2 = 0 \Leftrightarrow (x + y)^2 = 4y^2 \Leftrightarrow \left[\begin{aligned} x + y &= 2y \\ x + y &= -2y \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= y \\ x &= -3y. \end{aligned}\right.$$
Với $x = y$, phương trình $(2)$ trở thành $y|y| = -1 < 0$, điều này kéo theo $y < 0$. Và từ đó,
$$y|y| = -1 \overset{y < 0}{\Leftrightarrow} -y^2 = -1 \Leftrightarrow y^2 = 1 \overset{y < 0}{\Leftrightarrow} y = -1 = x.$$
Tương tự, trong trường hợp $x = -3y$, thay biểu thức này vào $(2)$ rồi giải ta được $y > 0$ mà cụ thể hơn là $y = \dfrac{1}{2}$. Khi đó, $x = -\dfrac{3}{2}$ tương ứng.

Vậy hệ $(\text{I})$ có hai nghiệm $(x; y)$ là: $(-1; -1), \left(-\dfrac{3}{2}; \dfrac{1}{2}\right)$.

### 1.4. Biện pháp 4: Rèn luyện tư duy biện chứng, tư duy phê phán

**Thí dụ 1.** *Giải hệ phương trình*
$$\begin{cases} (x - y)\left(1 - \dfrac{1}{xy}\right) = 1 \\ (x^2 + y^2)\left(1 + \dfrac{1}{x^2 y^2}\right) = 21 \quad (*) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Phương trình $(*)$ của hệ $(\text{I})$ làm cho HS nghĩ đến việc đặt $S = x + y, P = xy$. Hơn nữa, nếu các em dùng ẩn phụ $z = -y$ thì hệ $(\text{I})$ trở thành:
$$\begin{cases} (x + z)\left(1 + \dfrac{1}{xz}\right) = 1 \\ (x^2 + z^2)\left(1 + \dfrac{1}{x^2 z^2}\right) = 21 \end{cases}$$
là dạng quá quen thuộc mà HS thường xuyên giải quyết bằng cách đặt $S' = x + z, P' = xz$.

Tuy nhiên, nếu giải theo cách đặt ẩn phụ tổng, tích như trên thì lời giải có thể sẽ dài. Ở đây, GV cần cho HS thấy đôi khi ta cần những hướng giải khác biệt với định hướng thông thường, rồi từ đó mới có thể tìm được phương án tối ưu. Cụ thể đối với bài tập này, các em nên nhân vào rồi căn cứ tình hình cụ thể mà đặt ẩn phụ cho thích hợp.

Với điều kiện $\begin{cases} x \neq 0 \\ y \neq 0 \end{cases}$, ta có:
$$\begin{aligned}
(\text{I}) &\Leftrightarrow \begin{cases} (x - y) - \dfrac{x - y}{xy} = 1 \\ (x^2 + y^2) + \dfrac{x^2 + y^2}{x^2 y^2} = 21 \end{cases} \Leftrightarrow \begin{cases} x - y - \left(\dfrac{1}{y} - \dfrac{1}{x}\right) = 1 \\ x^2 + y^2 + \dfrac{1}{y^2} + \dfrac{1}{x^2} = 21 \end{cases} \\
&\Leftrightarrow \begin{cases} \left(x + \dfrac{1}{x}\right) - \left(y + \dfrac{1}{y}\right) = 1 \\ \left(x^2 + \dfrac{1}{x^2}\right) + \left(y^2 + \dfrac{1}{y^2}\right) = 21 \end{cases} \quad (\text{II}).
\end{aligned}$$
Đặt $a = x + \dfrac{1}{x} \Rightarrow a^2 = x^2 + \dfrac{1}{x^2} + 2 \Leftrightarrow x^2 + \dfrac{1}{x^2} = a^2 - 2$; và $b = y + \dfrac{1}{y} \Rightarrow y^2 + \dfrac{1}{y^2} = b^2 - 2$.

Khi đó $(\text{II})$ có dạng:
$$\begin{cases} a - b = 1 \\ a^2 - 2 + b^2 - 2 = 21 \end{cases} \Leftrightarrow \begin{cases} b = a - 1 \\ a^2 + b^2 - 25 = 0 \quad (**). \end{cases}$$
Thay $b = a - 1$ vào $(**)$ ta được:
$$a^2 + (a - 1)^2 - 25 = 0 \Leftrightarrow 2a^2 - 2a - 24 = 0 \Leftrightarrow \left[\begin{aligned} a &= 4 \Rightarrow b = 3 \\ a &= -3 \Rightarrow b = -4. \end{aligned}\right.$$

- Trường hợp $\begin{cases} a = 4 \\ b = 3 \end{cases} \Rightarrow \begin{cases} x + \dfrac{1}{x} = 4 \\ y + \dfrac{1}{y} = 3 \end{cases} \Leftrightarrow \begin{cases} x^2 - 4x + 1 = 0 \\ y^2 - 3y + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 2 \pm \sqrt{3} \neq 0 \\ y = \dfrac{3 \pm \sqrt{5}}{2} \neq 0 \end{cases}$
hay $\left(2 + \sqrt{3}; \dfrac{3 \pm \sqrt{5}}{2}\right), \left(2 - \sqrt{3}; \dfrac{3 \pm \sqrt{5}}{2}\right)$ là bốn nghiệm của hệ $(\text{I})$.

- Trường hợp $\begin{cases} a = -3 \\ b = -4 \end{cases} \Rightarrow \begin{cases} x + \dfrac{1}{x} = -3 \\ y + \dfrac{1}{y} = -4 \end{cases} \Leftrightarrow \begin{cases} x^2 + 3x + 1 = 0 \\ y^2 + 4y + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{-3 \pm \sqrt{5}}{2} \neq 0 \\ y = -2 \pm \sqrt{3} \neq 0 \end{cases}$
hay $\left(\dfrac{-3 + \sqrt{5}}{2}; -2 \pm \sqrt{3}\right), \left(\dfrac{-3 - \sqrt{5}}{2}; -2 \pm \sqrt{3}\right)$ là bốn nghiệm của $(\text{I})$.

Vậy hệ $(\text{I})$ có tám nghiệm:
$$\left(2 + \sqrt{3}; \frac{3 \pm \sqrt{5}}{2}\right), \quad \left(2 - \sqrt{3}; \frac{3 \pm \sqrt{5}}{2}\right), \quad \left(\frac{-3 + \sqrt{5}}{2}; -2 \pm \sqrt{3}\right), \quad \left(\frac{-3 - \sqrt{5}}{2}; -2 \pm \sqrt{3}\right).$$

**Thí dụ 2.** *Giải hệ phương trình*
$$\begin{cases} x\left(1 + \dfrac{1}{x^2 + y^2}\right) = 2 \\ y\left(1 - \dfrac{1}{x^2 + y^2}\right) = 3 \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Nhiều HS thấy bài tập này khá giống Thí dụ 1 của mục 1.4 ở trên nên sẽ nhân vào. Song, thực tế không phải vậy, khi nhân vào hệ phương trình càng phức tạp hơn. Tuy nhiên, nếu quan sát tinh một chút, sự xuất hiện của thành phần $1 \pm \dfrac{1}{x^2 + y^2}$ làm ta liên tưởng đến việc giải quyết bằng quy tắc cộng đại số.

Thật vậy, với điều kiện $\begin{cases} x \neq 0 \\ y \neq 0 \end{cases}$, ta có:
$$(\text{I}) \Leftrightarrow \begin{cases} 1 + \dfrac{1}{x^2 + y^2} = \dfrac{2}{x} \quad (1) \\ 1 - \dfrac{1}{x^2 + y^2} = \dfrac{3}{y} \quad (2). \end{cases}$$
Lấy $(1) + (2)$ và $(1) - (2)$ ta được hệ:
$$\begin{cases} \dfrac{2}{x} + \dfrac{3}{y} = 2 \quad (3) \\ \dfrac{2}{x} - \dfrac{3}{y} = \dfrac{2}{x^2 + y^2} \quad (4). \end{cases}$$
Nhân $(3)$ và $(4)$ vế theo vế ta có:
$$\begin{aligned}
\frac{4}{x^2} - \frac{9}{y^2} = \frac{4}{x^2 + y^2} &\Leftrightarrow 4y^2(x^2 + y^2) - 9x^2(x^2 + y^2) = 4x^2 y^2 \\
&\Leftrightarrow 4y^4 - 9x^2 y^2 - 9x^4 = 0 \\
&\overset{x \neq 0}{\Leftrightarrow} 4\left(\frac{y}{x}\right)^4 - 9\left(\frac{y}{x}\right)^2 - 9 = 0 \\
&\Leftrightarrow \left(\frac{y}{x}\right)^2 = 3 \Leftrightarrow y^2 = 3x^2 \Leftrightarrow y = \pm \sqrt{3}x.
\end{aligned}$$
Thay lần lượt $y = \sqrt{3}x, y = -\sqrt{3}x$ vào $(3)$ ta được:
- $\dfrac{2}{x} + \dfrac{3}{\sqrt{3}x} = 2 \Leftrightarrow x = \dfrac{2 + \sqrt{3}}{2} \Rightarrow y = \sqrt{3}x = \dfrac{2\sqrt{3} + 3}{2}$;
- $\dfrac{2}{x} - \dfrac{3}{\sqrt{3}x} = 2 \Leftrightarrow x = \dfrac{2 - \sqrt{3}}{2} \Rightarrow y = -\sqrt{3}x = \dfrac{-2\sqrt{3} + 3}{2}$.

Thử lại, ta nhận $\left(\dfrac{2 + \sqrt{3}}{2}; \dfrac{2\sqrt{3} + 3}{2}\right), \left(\dfrac{2 - \sqrt{3}}{2}; \dfrac{-2\sqrt{3} + 3}{2}\right)$ là hai nghiệm của $(\text{I})$.

**Thí dụ 3.** *Giải hệ phương trình*
$$\begin{cases} x^2 - xy + y = 0 \quad (1) \\ 4x^2 - y^2 - 8x + 4y + 4 = 0 \quad (2) \end{cases} \quad (\text{I}).$$

**Định hướng và lược giải.**

Từ $(1)$ ta có ngay $y = \dfrac{x^2}{x - 1}$. Nhưng nếu để nguyên biểu thức của $y$ như thế mà thay vào $(2)$ thì sau khi rút gọn, ta sẽ thất vọng do nhận được phương trình bậc bốn:
$$3x^4 - 12x^3 + 20x^2 - 16x + 4 = 0$$
mà việc giải nó rất khó khăn. Do đó, muốn giải được hệ $(\text{I})$, ta cần tìm được hướng biến đổi thích hợp.

Dễ thấy $\begin{cases} x = 1 \\ y \in \mathbb{R} \end{cases}$ không là nghiệm của $(\text{I})$. Suy ra $x \neq 1$. Khi đó ta có:
$$(1) \Leftrightarrow y = \frac{x^2}{x - 1} = x + 1 + \frac{1}{x - 1}. \quad (*)$$
Mặt khác:
$$\begin{aligned}
(2) &\Leftrightarrow (4x^2 - 8x + 4) + 4 = y^2 - 4y + 4 \\
&\Leftrightarrow (2x - 2)^2 + 4 = (y - 2)^2 \\
&\overset{(*)}{\Leftrightarrow} (2x - 2)^2 + 4 = \left(x - 1 + \frac{1}{x - 1}\right)^2 \\
&\Leftrightarrow 4(x - 1)^2 + 4 = (x - 1)^2 + 2 + \frac{1}{(x - 1)^2} \\
&\Leftrightarrow 3(x - 1)^2 + 2 - \frac{1}{(x - 1)^2} = 0 \\
&\Leftrightarrow 3(x - 1)^4 + 2(x - 1)^2 - 1 = 0 \\
&\Leftrightarrow (x - 1)^2 = \frac{1}{3} > 0 \\
&\Leftrightarrow x = 1 \pm \frac{\sqrt{3}}{3} = \frac{3 \pm \sqrt{3}}{3}.
\end{aligned}$$
Thay lần lượt $x = \dfrac{3 + \sqrt{3}}{3}, x = \dfrac{3 - \sqrt{3}}{3}$ vào $(*): y = \dfrac{x^2}{x - 1}$ ta được: $y = \dfrac{6 + 4\sqrt{3}}{3}, y = \dfrac{6 - 4\sqrt{3}}{3}$.

Vậy hệ $(\text{I})$ có hai nghiệm $(x; y)$ là:
$$\left(\frac{3 + \sqrt{3}}{3}; \frac{6 + 4\sqrt{3}}{3}\right), \quad \left(\frac{3 - \sqrt{3}}{3}; \frac{6 - 4\sqrt{3}}{3}\right).$$

### Kết luận

Rèn luyện tư duy cho HS là rất quan trọng trong quá trình dạy Toán, GV có thể tạo điều kiện thuận lợi cho các em rèn luyện và phát triển tư duy bằng cách phân chia những bước lớn trong quy trình giải thành những bước nhỏ hơn mà ở những bước đó HS có thể hiểu, rèn luyện được kỹ năng, phát triển được sự sáng tạo của mình. Sau khi được rèn luyện nhiều lần, các em sẽ tích luỹ được kinh nghiệm, có sự nhạy cảm để phát hiện, đề xuất các phương pháp giải phù hợp, vượt qua những thách thức do đề bài đặt ra.
