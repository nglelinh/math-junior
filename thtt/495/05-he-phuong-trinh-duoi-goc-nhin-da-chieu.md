---
layout: thtt_article
title: "Hệ phương trình dưới góc nhìn đa chiều"
slug: 05-he-phuong-trinh-duoi-goc-nhin-da-chieu
section: "Bạn đọc tìm tòi"
author: "Huỳnh Duy Thủy (GV THPT chuyên Chu Văn An, Bình Định)"
issue: 495
month: "09"
year: 2018
magazine_pages: "12–19"
pages: [14, 15, 16, 17, 18, 19, 20, 21]
lang: vi
permalink: /thtt/495/05-he-phuong-trinh-duoi-goc-nhin-da-chieu/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/495/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Mục Bạn đọc tìm tòi">
</figure>

Phương trình – Hệ phương trình là một trong những bài toán cổ xưa của toán học. Vẻ đẹp của nó được thể hiện bởi sự giản dị và sâu sắc. Phương trình – Hệ phương trình hàm chứa một mảng kiến thức trọng tâm trong chương trình toán học phổ thông – một nội dung hấp dẫn người dạy, người học. Chính vì thế, việc khai thác, khám phá, phát hiện và kiến tạo các giải pháp cho mảng kiến thức luôn "thời sự" và quan trọng này là việc làm không có hồi kết.

Trong bài viết này, tác giả chọn lọc và đưa ra 7 đề thi về hệ phương trình trong kỳ thi chọn lọc HSG năm 2017 – 2018 của các tỉnh, thành phố. Mỗi đề, nói chung sẽ có 2 cách giải: Cách 1 là đáp án của Trường hay Sở Giáo dục đề xuất bài toán; cách 2 là cách do tác giả đề xuất. Với bài viết này, tác giả mong muốn góp một chút suy nghĩ trong phương pháp tiếp cận cũng như chia sẻ những ý tưởng giải không trùng lặp với đáp án đã có sẵn. Hy vọng rằng qua bài viết, bạn đọc sẽ nắm rõ hơn bản chất của bài toán giải hệ phương trình, tự tin và hứng thú trong việc học toán, làm toán và luôn giữ vững lòng say mê sáng tạo toán học.

## Đề số 1
*Giải hệ phương trình:*

$$\begin{cases} x - \sqrt{y+2} = \dfrac{3}{2} \\[6pt] y + 2(x-2)\sqrt{x+2} = -\dfrac{7}{4} \end{cases} \quad (x, y \in \mathbb{R}).$$

*(Đề thi Olympic 30/4 năm 2017 – Trường THPT chuyên Trần Đại Nghĩa, TP. Hồ Chí Minh đề nghị).*

**Cách 1.** ĐK: $\begin{cases} x \ge -2 \\ y \ge -2. \end{cases}$

Đặt $\begin{cases} u = \sqrt{x+2} \\ v = \sqrt{y+2} \end{cases}$ với $\begin{cases} u \ge 0 \\ v \ge 0 \end{cases}$ (*). Hệ trở thành:

$$\begin{cases} u^2 - v = \dfrac{7}{2} & (1) \\[6pt] v^2 + 2(u^2-4)u = \dfrac{1}{4}. & (2) \end{cases}$$

Thế (1) vào (2) ta được phương trình:

$$\left(u^2 - \frac{7}{2}\right)^2 + 2u^3 - 8u = \frac{1}{4} \Leftrightarrow u^4 + 2u^3 - 7u^2 - 8u + 12 = 0 \Leftrightarrow (u-1)(u-2)(u^2+5u+6) = 0 \Leftrightarrow \left[\begin{array}{l} u = 1 \\ u = 2 \end{array}\right.$$

(vì $u^2 + 5u + 6 > 0,\ \forall u \ge 0$).

- Với $u = 1$ thay vào (1) ta được $v = -\dfrac{5}{2}$, không thỏa mãn.
- Với $u = 2$ thay vào (1) ta được $v = \dfrac{1}{2}$, thỏa mãn (*). Suy ra $x = 2,\ y = -\dfrac{7}{4}$.

Vậy HPT có nghiệm: $\begin{cases} x = 2 \\ y = -\dfrac{7}{4}. \end{cases}$

**Cách 2.** ĐK: $\begin{cases} x \ge -2 \\ y \ge -2. \end{cases}$ Khi đó, phương trình thứ nhất của hệ tương đương với:

$$x - \frac{3}{2} = \sqrt{y+2} \Leftrightarrow \begin{cases} x \ge \dfrac{3}{2} & (3) \\[6pt] x^2 - 3x + \dfrac{1}{4} = y. \end{cases}$$

Thay $x^2 - 3x + \dfrac{1}{4} = y$ vào phương trình thứ hai của hệ, ta được:

$$(x-2)(x-1) + 2(x-2)\sqrt{x+2} = 0 \Leftrightarrow (x-2)(x-1 + 2\sqrt{x+2}) = 0 \Leftrightarrow (x-2)(\sqrt{x+2}-1)(\sqrt{x+2}+3) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} x = 2 \\ \sqrt{x+2} = 1 \end{array}\right. \Rightarrow \left[\begin{array}{l} x = 2 \\ x = -1. \end{array}\right.$$

Đối chiếu với điều kiện (3), ta có $x = 2$ thỏa mãn. Với $x = 2 \Rightarrow y = -\dfrac{7}{4}$.

Vậy HPT có nghiệm: $\begin{cases} x = 2 \\ y = -\dfrac{7}{4}. \end{cases}$

**Nhận xét.**
- *Về cách 1:* Quan sát hệ phương trình, ta nhận thấy phương trình thứ nhất chứa biểu thức $\sqrt{x+2}$, phương trình thứ hai chứa biểu thức $\sqrt{y+2}$, và điều quan trọng nhất là các số hạng còn lại biểu diễn được qua hai biểu thức chứa dấu căn trên. Chính từ phát hiện này, gợi ý cho ta đưa vào hai ẩn số phụ, đưa hệ về hệ không còn dấu căn "dễ chịu" hơn.
- *Về cách 2:* Khi giải hệ phương trình ta cần tìm quan hệ giữa các ẩn số dưới dạng đơn giản nhất. Từ phương trình thứ nhất của hệ, ta biểu thị được $y = x^2 - 3x + \dfrac{1}{4}$. Đến đây "nút thắt" của bài toán đã được tháo gỡ. Bản chất của cách giải là sử dụng phương pháp thế.

## Đề số 2
*Giải hệ phương trình:*

$$\begin{cases} \dfrac{x - y\sqrt{x^2 - y^2}}{\sqrt{1 - x^2 + y^2}} = \dfrac{\sqrt{3}}{2} \\[10pt] \dfrac{y - x\sqrt{x^2 - y^2}}{\sqrt{1 - x^2 + y^2}} = \dfrac{\sqrt{2}}{2} \end{cases} \quad (x, y \in \mathbb{R}).$$

*(Olympic 30/4 năm 2017 – THPT chuyên Lê Quý Đôn, Bình Định đề nghị).*

**Cách 1.** ĐK: $0 \le x^2 - y^2 < 1$. Hệ phương trình đã cho được viết lại là

$$\begin{cases} \dfrac{x - y\sqrt{(x-y)(x+y)}}{\sqrt{1 - (x-y)(x+y)}} = \dfrac{\sqrt{3}}{2} & (1) \\[10pt] \dfrac{y - x\sqrt{(x-y)(x+y)}}{\sqrt{1 - (x-y)(x+y)}} = \dfrac{\sqrt{2}}{2}. & (2) \end{cases}$$

Đặt $\begin{cases} u = x + y \\ v = x - y, \end{cases}$ khi đó $0 \le x^2 - y^2 = uv < 1;\ x = \dfrac{u+v}{2};\ y = \dfrac{u-v}{2}$. Thay $u, v$ vào hệ (1), (2) rồi cộng và trừ hai phương trình ấy cho nhau ta thu được hệ:

$$\begin{cases} u - u\sqrt{uv} = \dfrac{\sqrt{3}+\sqrt{2}}{2}\sqrt{1-uv} & (3) \\[6pt] v + v\sqrt{uv} = \dfrac{\sqrt{3}-\sqrt{2}}{2}\sqrt{1-uv}. & (4) \end{cases}$$

Nhân hai phương trình (3) và (4) cho nhau ta có: $uv(1-uv) = \dfrac{1}{4}(1-uv)$. Do $uv < 1$ nên $uv = \dfrac{1}{4}$. Thay vào (3), (4) ta được:

$$(u; v) = \left(\frac{3+\sqrt{6}}{2};\ \frac{3-\sqrt{6}}{6}\right).$$

Vậy $(x; y) = \left(\dfrac{6+\sqrt{6}}{6};\ \dfrac{3+2\sqrt{6}}{6}\right)$.

**Cách 2.** ĐK: $0 \le x^2 - y^2 < 1$. Lần lượt thực hiện các phép toán cộng, trừ theo vế hai phương trình của hệ, ta được:

$$\begin{cases} \dfrac{(x+y)(1 - \sqrt{x^2-y^2})}{\sqrt{1-x^2+y^2}} = \dfrac{\sqrt{3}+\sqrt{2}}{2} \\[10pt] \dfrac{(x-y)(1 + \sqrt{x^2-y^2})}{\sqrt{1-x^2+y^2}} = \dfrac{\sqrt{3}-\sqrt{2}}{2}. \end{cases}$$

Suy ra

$$\frac{(x-y)(x+y)(1-\sqrt{x^2-y^2})(1+\sqrt{x^2-y^2})}{\sqrt{1-x^2+y^2}\cdot\sqrt{1-x^2+y^2}} = \frac{(\sqrt{3}+\sqrt{2})(\sqrt{3}-\sqrt{2})}{4}$$

$$\Leftrightarrow \frac{(x^2-y^2)(1-x^2+y^2)}{1-x^2+y^2} = \frac{1}{4} \Leftrightarrow x^2 - y^2 = \frac{1}{4} \Leftrightarrow y^2 = x^2 - \frac{1}{4}.$$

- Trường hợp $y < 0$ ta có $y = -\sqrt{x^2 - \dfrac{1}{4}}$. Khi đó phương trình thứ nhất của hệ trở thành:

$$\frac{x + \sqrt{x^2-\dfrac{1}{4}}\cdot\sqrt{\dfrac{1}{4}}}{\sqrt{1-\dfrac{1}{4}}} = \frac{\sqrt{3}}{2} \Leftrightarrow x + \frac{1}{2}\sqrt{x^2-\frac{1}{4}} = \frac{3}{4} \Leftrightarrow 2\sqrt{x^2-\frac{1}{4}} = 3 - 4x \Rightarrow 12x^2 - 24x + 10 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{6+\sqrt{6}}{6} \\[6pt] x = \dfrac{6-\sqrt{6}}{6}. \end{array}\right.$$

  - Với $x = \dfrac{6+\sqrt{6}}{6} \Rightarrow y = -\dfrac{3+2\sqrt{6}}{6}$; với $x = \dfrac{6-\sqrt{6}}{6} \Rightarrow y = -\dfrac{3-2\sqrt{6}}{6}$. Thử vào hệ phương trình ta thấy các giá trị tìm được không thỏa mãn.
- Trường hợp $y > 0$ ta có $y = \sqrt{x^2 - \dfrac{1}{4}}$. Khi đó phương trình thứ nhất của hệ viết thành:

$$\frac{x - \sqrt{x^2-\dfrac{1}{4}}\cdot\sqrt{\dfrac{1}{4}}}{\sqrt{1-\dfrac{1}{4}}} = \frac{\sqrt{3}}{2} \Leftrightarrow 2\sqrt{x^2-\frac{1}{4}} = 4x - 3 \Rightarrow 12x^2 - 24x + 10 = 0 \Leftrightarrow x = \frac{6+\sqrt{6}}{6};\ x = \frac{6-\sqrt{6}}{6}.$$

  - Với $x = \dfrac{6+\sqrt{6}}{6} \Rightarrow y = \dfrac{3+2\sqrt{6}}{6}$; với $x = \dfrac{6-\sqrt{6}}{6} \Rightarrow y = \dfrac{2\sqrt{6}-3}{6}$.

Thử lại ta thấy HPT có nghiệm: $x = \dfrac{6+\sqrt{6}}{6};\ y = \dfrac{3+2\sqrt{6}}{6}$.

**Nhận xét.** Trong cách 1, khi khai triển hằng đẳng thức chứa trong các dấu căn, ta thấy các đại lượng $(x+y)$ và $(x-y)$ xuất hiện khá nhiều lần nên nghĩ tới việc đặt ẩn phụ. Còn ở cách 2, do mẫu vế trái của hai phương trình giống nhau, việc cộng và trừ theo vế tạo ra các cặp nhân tử gợi ý nhân liên hợp.

## Đề số 3
*Giải hệ phương trình:*

$$\begin{cases} 3x^2 - 2y^2 - xy + 12x - 17y - 15 = 0 & (1) \\ \sqrt{2-x} + \sqrt{6-x-x^2} = y + \sqrt{2y+5} - \sqrt{y+4} & (2) \end{cases}$$

*với $x, y \in \mathbb{R}$. (Đề thi chọn học sinh giỏi lớp 12 tỉnh Hưng Yên năm học 2017 – 2018).*

**Cách giải 1.** ĐK: $\begin{cases} -3 \le x \le 2 \\ y \ge -\dfrac{5}{2} \end{cases}$ (3). Khi đó

$$(1) \Leftrightarrow (x - y - 1)(3x + 2y + 15) = 0 \Leftrightarrow \left[\begin{array}{l} y = x - 1 \\ 3x + 2y + 15 = 0. \end{array}\right.$$

- TH: $3x + 2y + 15 = 0$. Từ ĐK (3) suy ra $3x + 2y + 15 \ge -9 - 5 + 15 > 0$ (loại).
- TH: $y = x - 1$, thay vào phương trình (2) ta được

$$\sqrt{2-x} + \sqrt{6-x-x^2} = x - 1 + \sqrt{2x+3} - \sqrt{x+3} \Leftrightarrow \sqrt{2-x} + \sqrt{x+3} + \sqrt{(2-x)(x+3)} = x - 1 + \sqrt{2x+3}$$

(ĐK: $-\dfrac{3}{2} \le x \le 2$ (4)).

Đặt $\sqrt{2-x} + \sqrt{x+3} = t \Rightarrow \sqrt{(2-x)(x+3)} = \dfrac{t^2-5}{2}$. Phương trình trở thành:

$$t + \frac{t^2-5}{2} = \sqrt{2x+3} + \frac{(2x+3)-5}{2}. \quad (5)$$

Xét hàm số $f(u) = u + \dfrac{u^2-5}{2}$ trên $(0; +\infty)$ có $f'(u) = 1 + u > 0,\ \forall u \in (0; +\infty)$, nên hàm $f(u)$ đồng biến trên $(0; +\infty)$.

PT (5) $\Leftrightarrow f(t) = f(\sqrt{2x+3}) \Leftrightarrow t = \sqrt{2x+3}$. Trở lại phép đặt:

$$\sqrt{2-x} + \sqrt{x+3} = \sqrt{2x+3} \Leftrightarrow \sqrt{6-x-x^2} = x - 1 \Leftrightarrow \begin{cases} x \ge 1 \\ 2x^2 - x - 5 = 0 \end{cases} \Leftrightarrow x = \frac{1+\sqrt{41}}{4} \Rightarrow y = \frac{-3+\sqrt{41}}{4}$$

(thỏa mãn các ĐK). Vậy HPT có nghiệm $(x; y) = \left(\dfrac{1+\sqrt{41}}{4};\ \dfrac{-3+\sqrt{41}}{4}\right)$.

**Cách 2.** ĐK: $\begin{cases} -3 \le x \le 2 \\ y \ge -\dfrac{5}{2}. \end{cases}$ Phương trình thứ nhất của hệ tương đương với $3x^2 + (12-y)x - 2y^2 - 17y - 15 = 0$.

Ta có $\Delta = (12-y)^2 - 4\cdot 3\cdot(-2y^2 - 17y - 15) = 25y^2 + 180y + 324 = (5y+18)^2 > 0$.

Suy ra phương trình có 2 nghiệm phân biệt: $x = \dfrac{y-12+5y+18}{2\cdot 3} = y + 1$ hoặc $x = \dfrac{y-12-5y-18}{2\cdot 3} = \dfrac{-2y}{3} - 5$. Đối chiếu ĐK, ta nhận được $x = y + 1 \Leftrightarrow y = x - 1$.

Thay $y = x - 1$ vào phương trình thứ hai, ta được:

$$\begin{aligned}
\sqrt{2-x} + \sqrt{6-x-x^2} &= x - 1 + \sqrt{2x+3} - \sqrt{x+3} \\
\Leftrightarrow \left[x - 1 - \sqrt{(2-x)(x+3)}\right] &+ \left[\sqrt{2x+3} - (\sqrt{x+3} + \sqrt{2-x})\right] = 0 \\
\Leftrightarrow \left[(x-1) - \sqrt{(2-x)(x+3)}\right] &\left[1 + \frac{2}{\sqrt{2x+3} + \sqrt{x+3} + \sqrt{2-x}}\right] = 0
\end{aligned}$$

$$\Leftrightarrow (x-1) - \sqrt{(2-x)(x+3)} = 0 \Leftrightarrow \begin{cases} x \ge 1 \\ 2x^2 - x - 5 = 0 \end{cases} \Leftrightarrow x = \frac{1+\sqrt{41}}{4} \Rightarrow y = \frac{-3+\sqrt{41}}{4}.$$

Vậy HPT đã cho có nghiệm duy nhất: $(x; y) = \left(\dfrac{1+\sqrt{41}}{4};\ \dfrac{-3+\sqrt{41}}{4}\right)$.

**Nhận xét.** Mấu chốt trong cách 1 là phát hiện nhân tử chung $(x-y-1)$ và đặt ẩn phụ đưa về $f(t) = f(\sqrt{2x+3})$. Ở cách 2, xem phương trình thứ nhất là phương trình bậc hai theo $x$ rồi nhân liên hợp cho phương trình thứ hai.

## Đề số 4
*Giải hệ phương trình:*

$$\begin{cases} x^3 - y^3 - 3(2x^2 - y^2 + 2y) + 15x - 10 = 0 & (1) \\ \sqrt{x^2 + y - 5} + 3\sqrt{y} - \sqrt{3x^2 - 6y + 13} = 0 & (2) \end{cases}$$

*với $x, y \in \mathbb{R}$. (Đề thi chọn học sinh giỏi lớp 12 tỉnh Thái Bình, năm học 2017 – 2018).*

**Cách 1.** ĐK: $\begin{cases} x^2 + y - 5 \ge 0 \\ y \ge 0 \\ 3x^2 - 6y + 13 \ge 0. \end{cases}$ Khi đó

$$(1) \Leftrightarrow (x-2)^3 + 3(x-2) = (y-1)^3 + 3(y-1).$$

Phương trình có dạng $f(x-2) = f(y-1)$ với $f(t) = t^3 + 3t,\ \forall t \in \mathbb{R}$. Ta có $f'(t) = 3t^2 + 3 > 0,\ \forall t \in \mathbb{R}$ nên hàm số $f(t)$ đồng biến trên $\mathbb{R}$. Do đó $f(x-2) = f(y-1) \Leftrightarrow x - 2 = y - 1 \Leftrightarrow y = x - 1$.

Thay $y = x - 1$ vào phương trình (2) ta được:

$$\sqrt{x^2 + x - 6} + 3\sqrt{x-1} - \sqrt{3x^2 - 6x + 19} = 0. \quad (3)$$

ĐK: $x \ge 2$. Khi đó

$$(3) \Leftrightarrow \sqrt{x^2+x-6} + 3\sqrt{x-1} = \sqrt{3x^2-6x+19} \Leftrightarrow 3\sqrt{x-1}\sqrt{x^2+x-6} = x^2 - 8x + 17$$

$$\Leftrightarrow 3\sqrt{x-2}\sqrt{x^2+2x-3} = (x^2+2x-3) - 10(x-2) \Leftrightarrow 10\left(\frac{x-2}{x^2+2x-3}\right) + 3\sqrt{\frac{x-2}{x^2+2x-3}} - 1 = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \sqrt{\dfrac{x-2}{x^2+2x-3}} = \dfrac{1}{5} \\[8pt] \sqrt{\dfrac{x-2}{x^2+2x-3}} = -\dfrac{1}{2} \text{ (vô nghiệm)}. \end{array}\right.$$

Ta có $\sqrt{\dfrac{x-2}{x^2+2x-3}} = \dfrac{1}{5} \Leftrightarrow x^2 - 23x + 47 = 0 \Leftrightarrow \left[\begin{array}{l} x = \dfrac{23+\sqrt{341}}{2} \\[6pt] x = \dfrac{23-\sqrt{341}}{2} \end{array}\right.$ (thỏa mãn các ĐK).

Vậy nghiệm của HPT là: $\begin{cases} x = \dfrac{23+\sqrt{341}}{2} \\[6pt] y = \dfrac{21+\sqrt{341}}{2} \end{cases}$ hoặc $\begin{cases} x = \dfrac{23-\sqrt{341}}{2} \\[6pt] y = \dfrac{21-\sqrt{341}}{2}. \end{cases}$

**Cách 2.** Biến đổi phương trình thứ nhất thành phương trình tích không dùng đạo hàm:

$$(x-2)^3 - (y-1)^3 + 3\left[(x-2)-(y-1)\right] = 0 \Leftrightarrow (x-y-1)\underbrace{\left[(x-2)^2 + (x-2)(y-1) + (y-1)^2 + 3\right]}_{u > 0} = 0 \Leftrightarrow y = x - 1.$$

Thay $y = x - 1$ vào PT (2) rồi giải tương tự Cách 1, ta thu được hai nghiệm trên.

**Nhận xét.** Cách 1 tìm hàm đại diện $f(t) = t^3 + 3t$ nhờ các hằng đẳng thức; cách 2 phân tích thành nhân tử, đặc biệt cần lưu ý kỹ thuật đưa $\sqrt{x^2+x-6} + 3\sqrt{x-1} = \sqrt{3x^2-6x+19}$ về phương trình bậc hai theo $\sqrt{\dfrac{x-2}{x^2+2x-3}}$.

## Đề số 5
*Giải hệ phương trình:*

$$\begin{cases} (\sqrt{x+1}-1)(\sqrt{y^2+1}+y) = \sqrt{x} \\ 2x^3(y^2+1) - (x+1)xy = 2 \end{cases} \quad (x, y \in \mathbb{R}).$$

*(Đề thi học sinh giỏi cấp tỉnh lớp 12 tỉnh Hà Tĩnh, năm học 2017 – 2018).*

**Cách 1.** ĐK: $x \ge 0$. Nhận xét: $x = 0$ không thỏa mãn hệ phương trình. Xét $x > 0$, phương trình thứ nhất tương đương với:

$$(\sqrt{x+1}-1)(\sqrt{x+1}+1)(\sqrt{y^2+1}+y) = (\sqrt{x+1}+1)\sqrt{x} \Leftrightarrow x(\sqrt{y^2+1}+y) = (\sqrt{x+1}+1)\sqrt{x}$$

$$\Leftrightarrow \sqrt{y^2+1} + y = \sqrt{\frac{1}{x}+1} + \frac{1}{\sqrt{x}}. \quad (*)$$

Xét hàm số $f(t) = \sqrt{t^2+1} + t$ trên $\mathbb{R}$. Phương trình (*) có dạng $f(y) = f\!\left(\dfrac{1}{\sqrt{x}}\right)$. Ta có $f'(t) = \dfrac{t + \sqrt{t^2+1}}{\sqrt{t^2+1}} > \dfrac{t + |t|}{\sqrt{t^2+1}} \ge 0,\ \forall t \in \mathbb{R}$, suy ra $f(t)$ đồng biến trên $\mathbb{R}$, do đó $y = \dfrac{1}{\sqrt{x}}$.

Thay $y = \dfrac{1}{\sqrt{x}}$ vào phương trình thứ hai:

$$2x^3\left(\frac{1}{x}+1\right) - (x+1)\sqrt{x} = 2 \Leftrightarrow 2x^3 + 2x^2 - x\sqrt{x} - \sqrt{x} = 2.$$

Đặt $u = \sqrt{x}$ ($u > 0$), phương trình trở thành:

$$2u^6 + 2u^4 - u^3 - u - 2 = 0 \Leftrightarrow (u-1)(2u^5 + 2u^4 + 4u^3 + 3u^2 + 3u + 2) = 0 \Leftrightarrow u = 1 \Rightarrow x = 1 \Rightarrow y = 1.$$

Vậy HPT có nghiệm duy nhất là $(x; y) = (1; 1)$.

**Cách 2.** ĐK: $x \ge 0$. Nhân liên hợp hai lần với phương trình thứ nhất:
- Nhân hai vế với $(\sqrt{x+1}+1)$ được $\sqrt{x}(\sqrt{y^2+1}+y) = \sqrt{x+1} + 1$.
- Nhân hai vế với $(\sqrt{y^2+1}-y)$ được $\sqrt{x+1} - 1 = \sqrt{x}(\sqrt{y^2+1}-y) \Leftrightarrow \sqrt{x+1} + 1 = \sqrt{x}(\sqrt{y^2+1}-y) + 2$.

Suy ra $\sqrt{x}(\sqrt{y^2+1}+y) = \sqrt{x}(\sqrt{y^2+1}-y) + 2 \Leftrightarrow 2y\sqrt{x} = 2 \Leftrightarrow y = \dfrac{1}{\sqrt{x}}$. Thay vào phương trình thứ hai và giải như Cách 1 ta được nghiệm duy nhất $(x; y) = (1; 1)$.

**Nhận xét.** Cách 1 dùng tính đơn điệu của hàm $f(t) = \sqrt{t^2+1}+t$; cách 2 phá vỡ cấu trúc căn bằng hai phép nhân liên hợp rồi cộng $2$ vào hai vế để rút ra $2y\sqrt{x} = 2$.

## Đề số 6
*Giải hệ phương trình:*

$$\begin{cases} 2\sqrt{x + 3y + 2} - 3\sqrt{y} = \sqrt{x+2} \\ \sqrt{y-1} - \sqrt{4-x} + 8 - x^2 = 0 \end{cases} \quad (x, y \in \mathbb{R}).$$

*(Đề thi chọn học sinh giỏi lớp 12 thành phố Hải Phòng, năm học 2017 – 2018).*

**Lời giải.** Đặt $\begin{cases} a = \sqrt{y} \\ b = \sqrt{x+2} \end{cases}$ ($a \ge 0,\ b \ge 0$). Phương trình thứ nhất viết thành:

$$2\sqrt{3a^2 + b^2} - 3a = b \Leftrightarrow (2\sqrt{3a^2+b^2})^2 = (3a+b)^2 \Leftrightarrow 12a^2 + 4b^2 = 9a^2 + 6ab + b^2 \Leftrightarrow a^2 - 2ab + b^2 = 0 \Leftrightarrow (a-b)^2 = 0 \Leftrightarrow a = b.$$

Do đó $\sqrt{y} = \sqrt{x+2} \Leftrightarrow y = x + 2$. Thay $y = x + 2$ vào phương trình thứ hai, ta được $\sqrt{x+1} - \sqrt{4-x} + 8 - x^2 = 0$ (ĐK: $-1 \le x \le 4$).

$$\sqrt{x+1} - 2 + 1 - \sqrt{4-x} + 9 - x^2 = 0 \Leftrightarrow \frac{x-3}{\sqrt{x+1}+2} + \frac{x-3}{1+\sqrt{4-x}} + (3-x)(x+3) = 0$$

$$\Leftrightarrow (x-3)\left(\frac{1}{\sqrt{x+1}+2} + \frac{1}{1+\sqrt{4-x}} - x - 3\right) = 0.$$

Ta có $\dfrac{1}{\sqrt{x+1}+2} + \dfrac{1}{1+\sqrt{4-x}} - x - 3 < 0,\ \forall x \in [-1; 4]$. Do đó $x = 3 \Rightarrow y = 5$. Vậy HPT có nghiệm duy nhất $(x; y) = (3; 5)$.

## Đề số 7
*Giải hệ phương trình:*

$$\begin{cases} x^3 - y^3 + 3x^2 + 6x - 3y + 4 = 0 & (1) \\ (x+1)\sqrt{y+1} + (x+6)\sqrt{y+6} = x^2 + 7x + 12 & (2) \end{cases} \quad (x, y \in \mathbb{R}).$$

*(Đề thi chọn học sinh giỏi lớp 12 tỉnh Hòa Bình, năm học 2017 – 2018).*

**Cách 1.** ĐK: $y \ge -1$. Phương trình (1) tương đương với $(x+1)^3 + 3(x+1) = y^3 + 3y$. Xét hàm số $f(t) = t^3 + 3t$ trên $\mathbb{R}$ có $f'(t) = 3t^2 + 3 > 0,\ \forall t \in \mathbb{R}$ nên đồng biến, suy ra $y = x + 1$.

Thay $y = x + 1$ vào phương trình (2) ta có:

$$(x+1)\sqrt{x+2} + (x+6)\sqrt{x+7} = x^2 + 7x + 12 \Leftrightarrow (x+1)(\sqrt{x+2}-2) + (x+6)(\sqrt{x+7}-3) = x^2 + 2x - 8$$

$$\Leftrightarrow (x-2)\left(\frac{x+1}{\sqrt{x+2}+2} + \frac{x+6}{\sqrt{x+7}+3} - x - 4\right) = 0 \Leftrightarrow \left[\begin{array}{l} x = 2 \\[6pt] \dfrac{x+1}{\sqrt{x+2}+2} + \dfrac{x+6}{\sqrt{x+7}+3} - x - 4 = 0. \quad (*) \end{array}\right.$$

Ta chứng minh phương trình (*) vô nghiệm: Thật vậy,

$$\left(\frac{x+2}{\sqrt{x+2}+2} - \frac{x+2}{2}\right) + \left(\frac{x+6}{\sqrt{x+7}+3} - \frac{x+6}{2}\right) - \frac{1}{\sqrt{x+2}+2} < 0,\ \forall x \ge -2.$$

Do đó HPT có nghiệm là $(x; y) = (2; 3)$.

**Cách 2.** Biến đổi (1) thành phương trình tích không dùng đạo hàm:

$$(x+1)^3 - y^3 + 3(x - y + 1) = 0 \Leftrightarrow (x - y + 1)\left[(x+1)^2 + y(x+1) + y^2 + 3\right] = 0 \Leftrightarrow y = x + 1.$$

Thay vào phương trình (2) và giải tương tự Cách 1, ta được nghiệm $(x; y) = (2; 3)$.

**Nhận xét.** Thao tác tách $-x - 4 = -\dfrac{x+2}{2} - \dfrac{x+6}{2}$ thật sự là điểm nhấn trong việc chứng minh (*) vô nghiệm.

**Kết luận.** Với việc phân tích các hệ phương trình trong kì thi chọn học sinh giỏi năm học 2017 – 2018 của một số tỉnh, thành phố, bài viết đã cố gắng đưa ra cách nhìn nhận bài toán dưới nhiều khía cạnh khác nhau. Việc phát hiện, khai thác được những điểm mấu chốt, những nút thắt ẩn giấu bên trong bài toán chính là cơ sở để giải quyết bài toán. Hy vọng rằng bài viết sẽ phần nào giúp bạn đọc quen, tự tin khi gặp và giải những bài toán về hệ phương trình.
