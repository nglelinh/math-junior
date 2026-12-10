---
layout: thtt_article
title: "Dạy học phát triển phẩm chất, năng lực học sinh qua dạy bài tập sách giáo khoa"
slug: "04-day-hoc-phat-trien-pham-chat-nang-luc-hoc-sinh-qua-bai-tap-sgk"
section: "Diễn đàn dạy học toán"
author: "Võ Hữu Hà (GV THPT Cẩm Xuyên, Hà Tĩnh)"
issue: 496
month: 10
year: 2018
magazine_pages: "12–14"
lang: vi
permalink: /thtt/496/04-day-hoc-phat-trien-pham-chat-nang-luc-hoc-sinh-qua-bai-tap-sgk/
---

<figure class="thtt-fig thtt-emblem">
  <img src="{{ '/public/thtt/496/photos/hdr-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Dạy học phát triển phẩm chất, năng lực học sinh là vấn đề khó, đang thu hút sự tìm tòi nghiên cứu của đội ngũ giáo viên và các nhà nghiên cứu về phương pháp dạy học. Qua kinh nghiệm giảng dạy chúng tôi xin trao đổi một ví dụ về dạy học phát triển phẩm chất năng lực của học sinh; trong khuôn khổ bài viết xin trao đổi cụ thể việc dạy một bài tập sách giáo khoa qua đó phát triển phẩm chất, năng lực cho học sinh; phương pháp giảng dạy này có thể áp dụng để dạy hầu hết các định lý, ví dụ và bài tập trong chương trình toán phổ thông.

Trong sách giáo khoa Đại số 10, phần "Bất đẳng thức và phương pháp chứng minh" có bài toán:

> *Cho các số $a, b$ không âm. Chứng minh rằng*
> $$\frac{a + b}{2} \cdot \frac{a^2 + b^2}{2} \le \frac{a^3 + b^3}{2}. \tag{*}$$

**Lời giải.** Ta có

$$(*) \Leftrightarrow 2(a^3 + b^3) \ge (a^2 + b^2)(a + b) \Leftrightarrow (a^2 - b^2)(a - b) \ge 0 \Leftrightarrow (a + b)(a - b)^2 \ge 0$$

đúng với mọi $a, b$ có tổng không âm.

*Nhận xét 1.* Nếu dừng lại ở đây thì môn toán thật đơn điệu, thật khô khan và khó để tạo hứng thú học tập cho học sinh và lớn hơn là không thể giúp học sinh phát triển phẩm chất, năng lực! Vấn đề đặt ra là cần dạy cho học sinh điều gì qua bài toán cơ bản này? Giải bài toán bằng nhiều phương pháp chăng? Đây là bài toán rất cơ bản, việc giải bài toán theo nhiều phương pháp là không khó, tuy nhiên các phương pháp khác nhau ở đây chủ yếu dựa trên các biến đổi cơ bản nên không đem lại nhiều kiến thức, kỹ năng cũng như tư duy cho học sinh. Từ bất đẳng thức $(*)$ có thể phát triển bài toán theo những hướng nào? Qua lời giải bài toán, ta thấy bất đẳng thức không chỉ đúng với $a, b$ không âm mà còn đúng với mọi $a, b$ có tổng không âm. Từ đó gợi ý chúng ta đi tìm cách tổng quát hóa bài toán.

### Kết quả 1

*Với $m, n$ là các số nguyên dương, ta có*

$$\frac{a^m + b^m}{2} \cdot \frac{a^n + b^n}{2} \le \frac{a^{m+n} + b^{m+n}}{2}. \tag{1}$$

*a) Nếu $m, n$ cùng lẻ thì (1) đúng với mọi $a, b$;*

*b) Nếu $m, n$ cùng chẵn thì (1) đúng với mọi $a, b$ cùng dấu;*

*c) Nếu $m, n$ không cùng chẵn lẻ thì (1) đúng với mọi $a, b$ có tổng không âm.*

**Chứng minh.** Ta có $(1) \Leftrightarrow (a^m - b^m)(a^n - b^n) \ge 0$.

a) Với $m, n$ cùng lẻ, ta có $(a^m - b^m)(a^n - b^n) \ge 0$ đúng.

b) Với $m, n$ cùng chẵn; $a, b$ cùng dấu:
- Giả sử $0 \le a \le b \Rightarrow \begin{cases} a^m \le b^m \\ a^n \le b^n \end{cases} \Rightarrow (a^m - b^m)(a^n - b^n) \ge 0$.
- Giả sử $a \le b \le 0 \Leftrightarrow -a \ge -b \ge 0 \Rightarrow \begin{cases} a^m \ge b^m \\ a^n \ge b^n \end{cases} \Rightarrow (a^m - b^m)(a^n - b^n) \ge 0$.

c) Với $m, n$ không cùng tính chẵn lẻ, giả sử $m = 2m_1$ và $n = 2n_1 + 1$, khi đó

$$\begin{aligned}
&(a^m - b^m)(a^n - b^n) \ge 0 \\
&\Leftrightarrow (a^{m_1} + b^{m_1})(a^{m_1} - b^{m_1})(a^{2n_1+1} - b^{2n_1+1}) \ge 0 \\
&\Leftrightarrow (a^{m_1} + b^{m_1})(a^{m_2} + b^{m_2}) \cdots (a^{m_k} + b^{m_k})(a^{m_k} - b^{m_k})(a^{2n_1+1} - b^{2n_1+1}) \ge 0,
\end{aligned}$$

với $m_i = 2m_{i+1}$.
- Nếu có $i$ với $i = 1, 2, 3, \dots, k$ sao cho $m_i$ lẻ thì bất đẳng thức đúng theo a).
- Nếu $m_i$ chẵn với mọi $i = 1, 2, 3, \dots, k$ thì ta có

$$(a^m - b^m)(a^n - b^n) \ge 0 \Leftrightarrow (a^{m_1} + b^{m_1})(a^{m_2} + b^{m_2}) \cdots (a + b)(a - b)(a^{2n_1+1} - b^{2n_1+1}) \ge 0,$$

bất đẳng thức đúng.

### Kết quả 2

*Cho các số $a, b$ không âm và $n_i\; (i = 1, 2, \dots, k)$ là các số nguyên dương có tổng bằng $n$. Ta có*

$$\frac{a^{n_1} + b^{n_1}}{2} \cdot \frac{a^{n_2} + b^{n_2}}{2} \cdots \frac{a^{n_k} + b^{n_k}}{2} \le \frac{a^n + b^n}{2}. \tag{2}$$

*Nhận xét 2.* Bài toán được tổng quát với biểu thức hai biến là $a, b$, liệu bài toán có thể phát triển thành nhiều biến được không? Trước hết ta phát triển bất đẳng thức cho ba biến $a, b, c$!

### Kết quả 3

*Với $m, n$ là các số nguyên dương, ta có bất đẳng thức*

$$\frac{a^m + b^m + c^m}{3} \cdot \frac{a^n + b^n + c^n}{3} \le \frac{a^{m+n} + b^{m+n} + c^{m+n}}{3}. \tag{3}$$

- *Nếu $m, n$ cùng lẻ thì (3) đúng với mọi $a, b, c$;*
- *Nếu $m, n$ cùng chẵn thì (3) đúng với mọi $a, b, c$ cùng dấu;*
- *Nếu $m, n$ không cùng tính chẵn, lẻ thì (3) đúng với mọi $a, b, c$ thỏa mãn $a + b,\; b + c,\; c + a$ không âm.*

### Kết quả 4

*Cho các số thực $a, b, c$ không âm và $n_i\; (i = 1, 2, \dots, k)$ là các số nguyên dương có tổng bằng $n$. Ta có*

$$\frac{a^{n_1} + b^{n_1} + c^{n_1}}{3} \cdot \frac{a^{n_2} + b^{n_2} + c^{n_2}}{3} \cdots \frac{a^{n_k} + b^{n_k} + c^{n_k}}{3} \le \frac{a^n + b^n + c^n}{3}. \tag{4}$$

Từ bất đẳng thức (4), cho $n_1 = n_2 = \dots = n_k = 1$, ta có bất đẳng thức $\dfrac{a^n + b^n + c^n}{3} \ge \left(\dfrac{a + b + c}{3}\right)^n$, đây là một bất đẳng thức có nhiều ứng dụng trong giải toán. Ta chứng minh được kết quả tổng quát sau đây.

### Kết quả 5

*Cho các số thực $a_1, a_2, \dots, a_m$ không âm và $n_i\; (i = 1, 2, \dots, k)$ là các số nguyên dương có tổng bằng $n$. Ta có*

$$\frac{a_1^{n_1} + a_2^{n_1} + \dots + a_m^{n_1}}{m} \cdot \frac{a_1^{n_2} + a_2^{n_2} + \dots + a_m^{n_2}}{m} \cdots \frac{a_1^{n_k} + a_2^{n_k} + \dots + a_m^{n_k}}{m} \le \frac{a_1^n + a_2^n + \dots + a_m^n}{m}. \tag{5}$$

Từ (5), cho $n_1 = n_2 = \dots = n_k = 1$, ta được bất đẳng thức $\dfrac{a_1^n + a_2^n + \dots + a_m^n}{m} \ge \left(\dfrac{a_1 + a_2 + \dots + a_m}{m}\right)^n$, đây là một bất đẳng thức có nhiều ứng dụng trong giải toán.

*Nhận xét 3.* Trên đây là một số kết quả được phát triển trong trường hợp $m, n$ nguyên dương, liệu có các kết quả tương tự đối với $m, n$ là các số hữu tỷ hay không? Với suy nghĩ đó ta có:

### Kết quả 6

*Cho $a, b \ge 0$; $r, s$ là các số hữu tỷ dương, ta có*

$$\frac{a^r + b^r}{2} \cdot \frac{a^s + b^s}{2} \le \frac{a^{r+s} + b^{r+s}}{2}. \tag{6}$$

**Chứng minh.** Giả sử $r = \dfrac{m}{n},\; s = \dfrac{p}{q}$, ta có

$$(6) \Leftrightarrow \frac{a^{\frac{m}{n}} + b^{\frac{m}{n}}}{2} \cdot \frac{a^{\frac{p}{q}} + b^{\frac{p}{q}}}{2} \le \frac{a^{\frac{m}{n} + \frac{p}{q}} + b^{\frac{m}{n} + \frac{p}{q}}}{2}.$$

Đặt $x = a^{\frac{1}{nq}},\; y = b^{\frac{1}{nq}}$, ta có bất đẳng thức

$$\frac{x^{mq} + y^{mq}}{2} \cdot \frac{x^{np} + y^{np}}{2} \le \frac{x^{mq+np} + y^{mq+np}}{2}$$

đúng theo (1).

*Nhận xét 4.* Chúng ta có thể mở rộng với số mũ thực, tuy nhiên đây là chuyên đề dành cho lớp 10 nên chỉ dừng lại ở số mũ hữu tỷ.

Trở lại bài toán gốc $\dfrac{a + b}{2} \cdot \dfrac{a^2 + b^2}{2} \le \dfrac{a^3 + b^3}{2}$, đây là bài toán đẹp, nhưng liệu đã tối ưu hay chưa, tức là có một bất đẳng thức khác đánh giá mạnh hơn bất đẳng thức đã cho hay không? Để giải quyết câu hỏi này, chúng ta thử "tối ưu hóa" bất đẳng thức gốc!

Từ lời giải bài toán gốc: $\dfrac{a^3 + b^3}{2} \ge \dfrac{a^2 + b^2}{2} \cdot \dfrac{a + b}{2} \Leftrightarrow (a^2 - b^2)(a - b) \ge 0$. Do đó $(1 - \alpha)(a^2 - b^2)(a - b) \ge 0$ với $\alpha \in [0; 1]$ vẫn đúng, từ đó ta có:

### Kết quả 7

*Cho các số thực $a, b$ và $\alpha \in [0; 1]$ và $m, n$ là các số nguyên dương. Ta có*

$$\frac{a^{m+n} + b^{m+n}}{2} \ge \frac{a^m + b^m}{2} \cdot \frac{a^n + b^n}{2} + \frac{\alpha}{4}(a^m - b^m)(a^n - b^n). \tag{7}$$

*a) Nếu $m, n$ cùng lẻ thì (7) đúng với mọi $a, b$;*

*b) Nếu $m, n$ cùng chẵn thì (7) đúng với mọi $a, b$ cùng dấu;*

*c) Nếu $m, n$ không cùng chẵn lẻ thì (7) đúng với mọi $a, b$ có tổng không âm.*

*Nhận xét 5.* Một hướng suy nghĩ khác, chúng ta xem xét mối liên hệ của các bất đẳng thức sau:

$$\frac{a^4 + b^4}{2} \ge \frac{a^3 + b^3}{2} \cdot \frac{a + b}{2} \qquad \text{và} \qquad \frac{a^4 + b^4}{2} \ge \left(\frac{a^2 + b^2}{2}\right)^2.$$

Vậy liên hệ giữa $\dfrac{a^3 + b^3}{2} \cdot \dfrac{a + b}{2}$ và $\left(\dfrac{a^2 + b^2}{2}\right)^2$ là gì? Biểu thức nào lớn hơn? Cần lập một bất đẳng thức giữa hai biểu thức đó!

### Kết quả 8

*Cho các số thực không âm $a, b$. Ta có*

$$\frac{a^3 + b^3}{2} \cdot \frac{a + b}{2} \ge \left(\frac{a^2 + b^2}{2}\right)^2. \tag{8}$$

**Chứng minh.** Bất đẳng thức $\Leftrightarrow a^3 b + ab^3 \ge 2a^2 b^2 \Leftrightarrow a^2 b(a - b) + ab^2(b - a) \ge 0 \Leftrightarrow ab(a - b)^2 \ge 0$.

### Kết quả 9

*Cho các số thực không âm $a, b, c$. Ta có*

$$\frac{a^3 + b^3 + c^3}{3} \cdot \frac{a + b + c}{3} \ge \left(\frac{a^2 + b^2 + c^2}{3}\right)^2. \tag{9}$$

## Bài tập vận dụng

### Bài tập 1

Vận dụng các kết quả thu được, hãy giải các bài toán sau:

1. Chứng minh rằng

$$\frac{a + b}{2} \cdot \frac{a^2 + b^2}{2} \cdots \frac{a^n + b^n}{2} \le \frac{a^{\frac{n(n+1)}{2}} + b^{\frac{n(n+1)}{2}}}{2},$$

với $a, b \ge 0$ và $n$ nguyên dương.

2. Chứng minh

$$\frac{a^5}{b} + \frac{b^5}{c} + \frac{c^5}{a} \ge (a^2 + b^2 + c^2)\left(\frac{a + b + c}{3}\right)^2,$$

với $a, b, c$ là các số dương.

3. Chứng minh rằng

$$\frac{a^3 + b^3}{b + c} + \frac{b^3 + c^3}{c + a} + \frac{c^3 + a^3}{a + b} \ge \frac{(a + b)^2 + (b + c)^2 + (c + a)^2}{4},$$

với $a, b, c$ dương.

4. Cho các số thực dương $a, b, c$. Chứng minh

$$\sqrt{\frac{a^{10} + b^{10}}{a^6 + b^6}} + \sqrt{\frac{b^{10} + c^{10}}{b^6 + c^6}} + \sqrt{\frac{c^{10} + a^{10}}{c^6 + a^6}} \ge a^2 + b^2 + c^2.$$

5. Cho các số thực dương $a, b, c$. Chứng minh rằng

$$\sqrt{\frac{a^2 + b^2 + c^2}{3}} \le \sqrt[3]{\frac{a^3 + b^3 + c^3}{3}}.$$

6. Cho các số thực dương $a, b, c$. Chứng minh rằng

$$\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a} \ge ab + bc + ca + \frac{2017}{2018}\left[\frac{(a^2 - b^2)(a - b)}{b} + \frac{(b^2 - c^2)(b - c)}{c} + \frac{(c^2 - a^2)(c - a)}{a}\right].$$

7. Chứng minh rằng

$$\sqrt{\frac{a}{b + c}} + \sqrt{\frac{b}{c + a}} + \sqrt{\frac{c}{a + b}} \ge \frac{3\sqrt{3}}{\sqrt{a^3 + b^3 + c^3 + 3}},$$

với $a, b, c$ dương, có tích bằng $1$.

8. Cho các số thực không âm $a, b, c$. Chứng minh rằng

$$\sqrt{\frac{2a^5 + b^5}{2a^3 + b^3}} + \sqrt{\frac{2b^5 + c^5}{2b^3 + c^3}} + \sqrt{\frac{2c^5 + a^5}{2c^3 + a^3}} \ge a + b + c.$$

### Bài tập 2

Hãy tư duy theo hướng trên để phát triển các bài toán sau:

1. Với các số thực $a, b$ có tổng không âm. Ta có $a^3 + b^3 \ge a^2 b + ab^2$.
2. Với các số thực dương $a, b$. Ta có $\dfrac{a}{\sqrt{b}} + \dfrac{b}{\sqrt{a}} \ge \sqrt{a} + \sqrt{b}$.
3. Gọi $AM$ là trung tuyến tam giác $ABC$ và $D$ là trung điểm đoạn $AM$. Chứng minh rằng:
   a) $2\overrightarrow{DA} + \overrightarrow{DB} + \overrightarrow{DC} = \vec{0}$.
   b) $2\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 4\overrightarrow{OD}$, với $O$ là điểm tùy ý.
