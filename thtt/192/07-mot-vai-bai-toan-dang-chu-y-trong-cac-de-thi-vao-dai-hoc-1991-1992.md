---
layout: thtt_article
title: "Một vài bài toán đáng chú ý trong các đề thi vào đại học năm 1991–1992"
slug: "07-mot-vai-bai-toan-dang-chu-y-trong-cac-de-thi-vao-dai-hoc-1991-1992"
section: "Dành cho các bạn chuẩn bị thi vào đại học"
author: "Trần Tuấn Diệp"
issue: 192
month: "6"
year: 1993
magazine_pages: "13"
lang: vi
permalink: /thtt/192/07-mot-vai-bai-toan-dang-chu-y-trong-cac-de-thi-vao-dai-hoc-1991-1992/
---

Nhằm giúp các bạn đang chuẩn bị thi vào đại học, chúng tôi giới thiệu và phân tích một số câu đáng lưu ý thuộc đề thi vào đại học năm 1991 và 1992 của một số trường.

## Bài 1 *(ĐHBK Hà Nội 1991)*
*Tam giác $ABC$ thỏa mãn hệ thức:*
$$2(l_a + l_b + l_c) = \sqrt{3}(a + b + c) \tag{1}$$
*trong đó $l_a, l_b, l_c$ là độ dài các đường phân giác tương ứng với các góc $A, B, C$. Hỏi $ABC$ là tam giác gì?*

**Giải.** Dùng công thức diện tích để dễ dàng thiết lập được các công thức (xin dành cho bạn đọc):
$$l_a = \frac{2bc}{b + c}\cos\frac{A}{2}, \qquad l_b = \frac{2ac}{a + c}\cos\frac{B}{2}, \qquad l_c = \frac{2ab}{a + b}\cos\frac{C}{2}.$$
Ta hãy ước lượng $l_a$:
$$\begin{aligned}
l_a^2 &= \frac{4(bc)^2}{(b + c)^2}\cos^2\frac{A}{2} = \frac{2(bc)^2}{(b + c)^2}(1 + \cos A) \\
&= \frac{2(bc)^2}{(b + c)^2}\left(1 + \frac{b^2 + c^2 - a^2}{2bc}\right) = \frac{bc}{(b + c)^2}\big[(b + c)^2 - a^2\big] \\
&= \frac{bc}{(b + c)^2}(b + c + a)(b + c - a) = \frac{bc}{(b + c)^2}\cdot 2p(2p - 2a).
\end{aligned}$$
Để ý $(b + c)^2 \ge 4bc$, suy ra:
$$l_a^2 \le \frac{1}{4}\cdot 2p(2p - 2a) = p(p - a).$$
Từ đó $l_a \le \sqrt{p}\cdot\sqrt{p - a}$. Tương tự: $l_b \le \sqrt{p}\cdot\sqrt{p - b}$, $l_c \le \sqrt{p}\cdot\sqrt{p - c}$.

Vậy:
$$\begin{aligned}
2(l_a + l_b + l_c) &\le 2\sqrt{p}(\sqrt{p - a} + \sqrt{p - b} + \sqrt{p - c}) \\
&\le 2\sqrt{p}\cdot\sqrt{3(p - a + p - b + p - c)} \\
&= 2\sqrt{p}\cdot\sqrt{3p} = 2p\sqrt{3} = \sqrt{3}(a + b + c).
\end{aligned}$$
Ta được $2(l_a + l_b + l_c) \le \sqrt{3}(a + b + c)$ với mọi $\triangle ABC$, dấu "$=$" có chỉ khi $a = b = c$ (theo dõi các bước ước lượng trên). Vậy hệ thức (1) chứng tỏ $ABC$ là tam giác đều.

Cái hay của đề ra là không đòi hỏi khối lượng tính toán lớn nhưng kiểm tra được nhiều kiến thức cơ bản về lượng giác và đại số cũng như năng lực ước lượng các bất đẳng thức.

## Bài 2 *(ĐHXD 1992)*
*Giải bất phương trình:*
$$\sqrt{1 - 2x} + \sqrt{1 + 2x} \ge 2 - x^2. \tag{2}$$

**Giải.** Điều kiện cần để $x$ là nghiệm: $-\dfrac{1}{2} \le x \le \dfrac{1}{2}$. Với điều kiện ấy, bất phương trình tương đương:
$$\begin{aligned}
(2) &\iff 2 + 2\sqrt{1 - 4x^2} \ge 4 - 4x^2 + x^4 \\
    &\iff 2\sqrt{1 - 4x^2} \ge 2 - 4x^2 + x^4. \tag{2'}
\end{aligned}$$
Theo bất đẳng thức Côsi:
$$2\sqrt{1 - 4x^2} \le (1 - 4x^2) + 1 = 2 - 4x^2 \le 2 - 4x^2 + x^4.$$
Vậy $\forall x \in \left[-\dfrac{1}{2}, \dfrac{1}{2}\right]$ luôn có:
$$2\sqrt{1 - 4x^2} \le 2 - 4x^2 + x^4. \tag{3}$$
Đối chiếu (3) và (2') ta suy ra:
$$(2) \iff (2') \iff 2\sqrt{1 - 4x^2} = 2 - 4x^2 + x^4.$$
Dấu đẳng thức xảy ra khi và chỉ khi
$$\begin{cases} 1 - 4x^2 = 1 \\ x^4 = 0 \end{cases} \iff x = 0.$$
Vậy bất phương trình đã cho có nghiệm duy nhất $x = 0$.

Cách giải này thật là gọn ghẽ và hợp lý. Tuy nhiên sau khi có (2') nếu không biết vận dụng bất đẳng thức Côsi cho vế trái mà tiếp tục bình phương hai vế thì tất yếu rơi vào ngõ cụt. Điều đó nhắc nhở người làm toán phải phân tích suy xét phát hiện các đặc điểm của bài ra để xử lý thích hợp.

## Bài 3 *(ĐHXD 1992)*
*Giải và biện luận theo tham số $a$ phương trình:*
$$2^{x^2}\cdot \log_2(x^2 + 2) = 4^{|x + a|}\cdot \big[\log_2(1 + |x + a|) + 1\big]. \tag{3}$$

**Giải.** Thay $1 = \log_2 2$ và dùng tính chất của lôgarit ta được phương trình tương đương:
$$2^{x^2}\cdot \log_2(x^2 + 2) = 2^{2|x + a|}\cdot \log_2(2|x + a| + 2). \tag{3'}$$
Nhận thấy hai vế của PT (3') cùng dạng chung $2^t\log_2(t + 2)$. Gọi $f(t) = 2^t\log_2(t + 2)$ ($t \ge 0$).

Hàm $2^t$ và $\log_2(t + 2)$ cùng đơn điệu tăng và dương trên khoảng $t \ge 0$ nên $f(t)$ cũng đơn điệu tăng. Bởi vậy phương trình (3') hay cũng vậy phương trình $f(x^2) = f(2|x + a|)$ tương đương với:
$$x^2 = 2|x + a|. \tag{4}$$

Bài toán quy về bài toán dễ: Giải và biện luận phương trình (4). Phân trục $x$ ra hai phần:

**1) $x \ge -a$:** PT (4) $\iff x^2 - 2x - 2a = 0$, $\Delta' = 1 + 2a$.
- Nếu $\Delta' < 0$ tức $a < -\dfrac{1}{2}$: PT vô nghiệm.
- Nếu $\Delta' = 0$ tức $a = -\dfrac{1}{2}$: PT có nghiệm $x = 1$ (thỏa mãn đk $x \ge -a$).
- Nếu $\Delta' > 0$ tức $a > -\dfrac{1}{2}$: PT có $2$ nghiệm $x_{1,2} = 1 \mp \sqrt{1 + 2a}$.

Cần phải xét các nghiệm này có thỏa mãn đk $x \ge -a$ hay không. Xét bất phương trình:
$$x_1 = 1 - \sqrt{1 + 2a} \ge -a \iff 1 + a \ge \sqrt{1 + 2a} \quad \left(a > -\frac{1}{2}\right)$$
$$\iff 1 + 2a + a^2 \ge 1 + 2a \iff a^2 \ge 0, \quad \text{kết hợp có } a > -\frac{1}{2}.$$
Suy ra $\forall a > -\dfrac{1}{2}$, $x_1$ và do đó $x_2$ đều thích hợp.

**2) $x < -a$:** PT (4) $\iff x^2 + 2x + 2a = 0$, $\Delta'_1 = 1 - 2a$.
- Nếu $\Delta'_1 < 0$ tức $a > \dfrac{1}{2}$: PT vô nghiệm.
- Nếu $\Delta'_1 = 0$ tức $a = \dfrac{1}{2}$: $x = -1$ (thỏa đk $x < -a$).
- Nếu $\Delta'_1 > 0$ tức $a < \dfrac{1}{2}$: $x_{3,4} = -1 \mp \sqrt{1 - 2a}$.

Xét đk $x_3 = -1 - \sqrt{1 - 2a} < -a \iff a - 1 < \sqrt{1 - 2a}$, bất đẳng thức đúng vì $a < \dfrac{1}{2}$ (VT $< 0$, VP $> 0$).
Xét đk $x_4 = -1 + \sqrt{1 - 2a} < -a \iff \sqrt{1 - 2a} < 1 - a \iff 1 - 2a < 1 - 2a + a^2 \iff 0 < a^2$. Kết hợp điều kiện $a < \dfrac{1}{2}$ ta có $0 \neq a < \dfrac{1}{2}$.

**Tổng hợp hai trường hợp ta được kết quả biện luận:**
- Nếu $a < -\dfrac{1}{2}$: PT (3) có $2$ nghiệm $x_{3,4} = -1 \mp \sqrt{1 - 2a}$.
- Nếu $a = -\dfrac{1}{2}$: PT có $3$ nghiệm $x_1 = 1$, $x_{3,4} = -1 \mp \sqrt{2}$.
- Nếu $-\dfrac{1}{2} < a < \dfrac{1}{2}$ và $a \neq 0$: PT có $4$ nghiệm $x_{1,2} = 1 \mp \sqrt{1 + 2a}$, $x_{3,4} = -1 \mp \sqrt{1 - 2a}$.
- Nếu $a = 0$: PT có $3$ nghiệm $x_1 = 0, x_2 = 2, x_3 = -2$.
- Nếu $a = \dfrac{1}{2}$: PT có $3$ nghiệm $x_3 = -1$, $x_{1,2} = 1 \mp \sqrt{2}$.
- Nếu $a > \dfrac{1}{2}$: PT có $2$ nghiệm $x_{1,2} = 1 \mp \sqrt{1 + 2a}$.

Đặc điểm của bài này là sau khi đưa phương trình (3) về (3') cần nhận ra hai vế có cùng cấu trúc về hàm, từ đó dựa trên tính đơn điệu thu được phương trình tương đương (4), tới đó việc giải bài toán được tiến hành thông thường mặc dù khá tỉ mỉ vì vế phải chứa $|x + a|$ nên phải phân $2$ trường hợp rồi tổng hợp kết quả. Nếu không nhận ra điều đó mà cứ tiếp tục biến đổi (3') theo cách khác thì chỉ hoài công vô ích. Thay cho việc biện luận theo phương pháp đại số, có thể biện luận (4) nhờ đồ thị nhưng ít tính minh bạch.
