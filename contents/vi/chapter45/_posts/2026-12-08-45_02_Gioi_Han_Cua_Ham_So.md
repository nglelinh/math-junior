---
layout: post
title: "Giới hạn của hàm số"
chapter: '45'
order: 2
lang: vi
categories:
- chapter45
lesson_type: required
excerpt: "Giới hạn hữu hạn của hàm số tại một điểm, giới hạn một phía, giới hạn ở vô cực và cách khử dạng vô định 0/0."
---

Hàm số $f(x) = \dfrac{x^2 - 1}{x - 1}$ không xác định tại $x = 1$ (vì mẫu bằng $0$). Nhưng khi $x$ tiến càng gần $1$ từ hai phía ($0{,}99$; $0{,}999$ hay $1{,}001$), giá trị $f(x)$ tiến sát về đúng $2$! **Giới hạn của hàm số** cho phép ta khảo sát hành vi của $f(x)$ ngay sát những "lỗ thủng" hay ở tận vô cực.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu ý nghĩa của **giới hạn hữu hạn** $\lim_{x \to x_0} f(x) = L$ và **giới hạn một phía** ($x \to x_0^+$ và $x \to x_0^-$);
- khử dạng vô định $\dfrac{0}{0}$ bằng cách phân tích nhân tử hoặc nhân biểu thức liên hợp;
- tính giới hạn của hàm số khi $x \to \pm\infty$ và nhận biết giới hạn vô cực.

</div>

## Bài toán mở đầu

Một ô tô bắt đầu lăn bánh trên đường thẳng với quãng đường đi được sau $t$ giây là $s(t) = 5t^2\text{ (m)}$. Để tính vận tốc trung bình từ thời điểm $t_0 = 2$ giây đến thời điểm $t$ giây gần đó, ta lấy quãng đường đi thêm chia cho thời gian trôi qua:

$$v_{\text{tb}}(t) = \dfrac{s(t) - s(2)}{t - 2} = \dfrac{5t^2 - 20}{t - 2}.$$

Nếu muốn biết **vận tốc tức thời** ngay tại giây thứ $2$, ta thử thay thẳng $t = 2$ vào công thức thì lập tức gặp phép chia $\dfrac{0}{0}$ vô nghĩa! Thế nhưng nếu cho $t = 2{,}01$; $2{,}001$; $2{,}0001$, giá trị $v_{\text{tb}}(t)$ lại tiến sát về một con số cố định là $20\text{ m/s}$.

**Câu hỏi:** Làm thế nào toán học định nghĩa chính xác giá trị mà $f(x)$ "nhắm tới" khi $x$ tiến sát $x_0$ dù tại chính $x_0$ hàm số có thể không xác định, và làm sao tính được các giới hạn dạng $\dfrac{0}{0}$ hay khi $x \to -\infty$?

## Trực giác và Khám phá

Điểm tinh tế nhất của khái niệm $\lim_{x \to x_0} f(x) = L$ là: **giới hạn chỉ quan tâm đến vùng lân cận quanh $x_0$, hoàn toàn không quan tâm chuyện gì xảy ra tại đúng $x = x_0$**. Ngay cả khi đồ thị bị đục một "lỗ thủng" tại $x = x_0$, miễn là từ cả bên trái ($x < x_0$) và bên phải ($x > x_0$) đi vào đều hội tụ về cùng một độ cao $L$, giới hạn vẫn tồn tại và bằng $L$.

Hãy quan sát điểm màu đỏ trượt lại gần $x = 1$ từ hai phía trong minh hoạ tương tác dưới đây để thấy $f(x) = \dfrac{x^2 - 1}{x - 1}$ tiến sát về $2$ dù tại $x = 1$ có một lỗ thủng:

{% include interactive-frame.html path="interactives/chapter45/limit-zoom.html" title="Minh hoạ: Giới hạn hàm số tại một điểm" description="Quan sát giá trị f(x) tiến về 2 khi x tiến sát về 1 từ cả hai phía." height="450px" %}

Ngược lại, nếu đi từ bên trái lại gần $x_0$ cho kết quả $L_1$, còn đi từ bên phải lại cho kết quả $L_2 \neq L_1$ (như một bậc thang bị gãy), thì **giới hạn hai phía không tồn tại** tại $x_0$.

Khi $x$ chạy ra vô cực ($x \to +\infty$ hoặc $x \to -\infty$), kĩ thuật chia cho luỹ thừa bậc cao nhất giống hệt dãy số, chỉ lưu ý một điểm cực kì quan trọng: khi $x \to -\infty$ thì $x < 0$, nên $\sqrt{x^2} = \lvert x \rvert = -x$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn hữu hạn tại điểm và giới hạn một phía).**
- Cho hàm số $y = f(x)$ xác định trên khoảng $K$ chứa $x_0$ (có thể trừ tại $x_0$). Ta viết $\lim_{x \to x_0} f(x) = L$ nếu với mọi dãy số $(x_n)$ trong $K \setminus \{x_0\}$ mà $x_n \to x_0$, ta đều có $f(x_n) \to L$.
- **Giới hạn bên phải** ($x \to x_0^+$): chỉ xét các dãy $x_n \to x_0$ với $x_n > x_0$.
- **Giới hạn bên trái** ($x \to x_0^-$): chỉ xét các dãy $x_n \to x_0$ với $x_n < x_0$.
- **Điều kiện tồn tại giới hạn:**

  $$\lim_{x \to x_0} f(x) = L \iff \lim_{x \to x_0^+} f(x) = \lim_{x \to x_0^-} f(x) = L.$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giới hạn ở vô cực và giới hạn vô cực).**
- $\lim_{x \to +\infty} f(x) = L$ (hoặc $x \to -\infty$) nếu với mọi dãy $x_n \to +\infty$ (hoặc $-\infty$), ta có $f(x_n) \to L$.
- Các giới hạn cơ bản: $\lim_{x \to \pm\infty} \dfrac{c}{x^k} = 0$ ($k \in \mathbb{N}^*$); $\;\lim_{x \to x_0^+} \dfrac{1}{x - x_0} = +\infty$; $\;\lim_{x \to x_0^-} \dfrac{1}{x - x_0} = -\infty$.
</div>

<div class="textbook-statement" markdown="1">
**Kĩ thuật khử các dạng vô định thường gặp.**
1. **Dạng $\dfrac{0}{0}$ (khi $x \to x_0$):** Phân tích tử và mẫu thành nhân tử để rút gọn nhân tử chung $(x - x_0)$; nếu có căn thức thì nhân cả tử và mẫu với **biểu thức liên hợp**.
2. **Dạng $\dfrac{\infty}{\infty}$ (khi $x \to \pm\infty$):** Chia cả tử và mẫu cho $x^k$ bậc cao nhất. Khi đưa $x$ ra ngoài hoặc vào trong căn bậc hai với $x \to -\infty$, luôn nhớ $\sqrt{x^2} = \lvert x \rvert = -x$.
3. **Dạng $\infty - \infty$ chứa căn:** Nhân và chia với biểu thức liên hợp rồi đưa về dạng $\dfrac{\infty}{\infty}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Quên dấu âm khi $x \to -\infty$:** Viết $\sqrt{x^2 + 1} = x\sqrt{1 + \frac{1}{x^2}}$ khi $x \to -\infty$ là **sai hoàn toàn**! Vì $x < 0$ nên $\sqrt{x^2 + 1} = -x\sqrt{1 + \frac{1}{x^2}}$.
2. **Nhầm giới hạn vô cực hai phía:** Với $\lim_{x \to 1} \dfrac{1}{x - 1}$, bên phải tiến về $+\infty$ còn bên trái tiến về $-\infty$ nên giới hạn hai phía **không tồn tại**. Trong khi đó, $\lim_{x \to 1} \dfrac{1}{(x - 1)^2} = +\infty$ vì cả hai phía đều dương.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giới hạn dạng $\dfrac{0}{0}$ và ở vô cực cơ bản).** Tính các giới hạn sau:
1. $\lim_{x \to 2} \dfrac{x^2 - 4}{x - 2}$; $\qquad$ 2. $\lim_{x \to +\infty} \dfrac{2x - 3}{x + 1}$.

*Lời giải.*
1. Khi $x \to 2$, phân thức có dạng $\dfrac{0}{0}$. Phân tích tử thức thành nhân tử để rút gọn $(x - 2)$:

   $$\lim_{x \to 2} \dfrac{x^2 - 4}{x - 2} = \lim_{x \to 2} \dfrac{(x - 2)(x + 2)}{x - 2} = \lim_{x \to 2} (x + 2) = 4.$$

2. Chia cả tử và mẫu cho $x$:

   $$\lim_{x \to +\infty} \dfrac{2x - 3}{x + 1} = \lim_{x \to +\infty} \dfrac{2 - \dfrac{3}{x}}{1 + \dfrac{1}{x}} = \dfrac{2 - 0}{1 + 0} = 2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khử dạng $\dfrac{0}{0}$ chứa căn thức).** Tính $\lim_{x \to 0} \dfrac{\sqrt{x + 4} - 2}{x}$.

*Lời giải.*
Nhân cả tử và mẫu với biểu thức liên hợp $\sqrt{x + 4} + 2$:

$$\lim_{x \to 0} \dfrac{\sqrt{x + 4} - 2}{x} = \lim_{x \to 0} \dfrac{(x + 4) - 4}{x(\sqrt{x + 4} + 2)} = \lim_{x \to 0} \dfrac{x}{x(\sqrt{x + 4} + 2)} = \lim_{x \to 0} \dfrac{1}{\sqrt{x + 4} + 2} = \dfrac{1}{2 + 2} = \dfrac{1}{4}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Giới hạn một phía của hàm phân nhánh).** Cho hàm số $f(x) = \begin{cases} x^2 + 1 & \text{khi } x \ge 1, \\ 3x - 1 & \text{khi } x < 1. \end{cases}$ Xét sự tồn tại của $\lim_{x \to 1} f(x)$.

*Lời giải.*
- Giới hạn bên phải: $\lim_{x \to 1^+} f(x) = \lim_{x \to 1^+} (x^2 + 1) = 1^2 + 1 = 2$.
- Giới hạn bên trái: $\lim_{x \to 1^-} f(x) = \lim_{x \to 1^-} (3x - 1) = 3 \cdot 1 - 1 = 2$.

Vì $\lim_{x \to 1^+} f(x) = \lim_{x \to 1^-} f(x) = 2$, nên tồn tại $\lim_{x \to 1} f(x) = 2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Khử dạng $\infty - \infty$ khi $x \to -\infty$).** Tính $L = \lim_{x \to -\infty} \left(\sqrt{x^2 + 2x} + x\right)$.

*Lời giải.*
Khi $x \to -\infty$, $\sqrt{x^2 + 2x} \to +\infty$ còn $x \to -\infty$, nên đây là dạng vô định $\infty - \infty$. Nhân liên hợp $\sqrt{x^2 + 2x} - x$:

$$L = \lim_{x \to -\infty} \dfrac{(x^2 + 2x) - x^2}{\sqrt{x^2 + 2x} - x} = \lim_{x \to -\infty} \dfrac{2x}{\sqrt{x^2 + 2x} - x}.$$

Vì $x \to -\infty$ nên $x < 0$, ta có $\sqrt{x^2 + 2x} = -x\sqrt{1 + \dfrac{2}{x}}$. Chia cả tử và mẫu cho $x$:

$$L = \lim_{x \to -\infty} \dfrac{2}{-\sqrt{1 + \dfrac{2}{x}} - 1} = \dfrac{2}{-1 - 1} = -1.$$
</div>

## Ứng dụng

1. **Giải bài toán vận tốc tức thời ở phần mở đầu.** Cho $t \to 2$ trong biểu thức vận tốc trung bình:

   $$v(2) = \lim_{t \to 2} \dfrac{5t^2 - 20}{t - 2} = \lim_{t \to 2} \dfrac{5(t - 2)(t + 2)}{t - 2} = \lim_{t \to 2} 5(t + 2) = 20\text{ m/s}.$$

   Chính phép tính giới hạn $\dfrac{0}{0}$ này là nền tảng trực tiếp để định nghĩa **đạo hàm** mà ta sẽ học ở chương tiếp theo!

2. **Nồng độ bão hòa trong mô hình pha chế.** Giả sử nồng độ thuốc trong máu bệnh nhân theo thời gian $t$ (giờ) khi truyền dịch liên tục được mô hình hóa bởi $C(t) = \dfrac{5t}{t + 10}$ (mg/lít). Khi truyền trong thời gian rất dài ($t \to +\infty$), nồng độ tiến tới giới hạn $\lim_{t \to +\infty} \dfrac{5t}{t + 10} = 5\text{ mg/lít}$ — cho biết mức bão hòa an toàn tối đa.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giới hạn một phía tiến ra vô cực của hàm phân thức]({{ site.baseurl }}/public/images/chapter45/ex_45_02_one_sided_inf.svg)

1. Tính các giới hạn sau:
   a) $\lim_{x \to -3} \dfrac{x^2 - 9}{x + 3}$; $\qquad$ b) $\lim_{x \to 2} \dfrac{x^3 - 8}{x - 2}$; $\qquad$ c) $\lim_{x \to +\infty} \dfrac{3x^2 - x + 2}{x^2 + 5}$.
2. Tính giới hạn một phía: $\lim_{x \to 2^+} \dfrac{x + 1}{x - 2}$ và $\lim_{x \to 2^-} \dfrac{x + 1}{x - 2}$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $\lim_{x \to -3} (x - 3) = -6$.
   b) $\lim_{x \to 2} (x^2 + 2x + 4) = 4 + 4 + 4 = 12$.
   c) Chia tử và mẫu cho $x^2$: $\dfrac{3}{1} = 3$.
2. Khi $x \to 2^+$, tử tiến về $3 > 0$, mẫu $x - 2 \to 0$ và $x - 2 > 0$, nên giới hạn là $+\infty$.
   Khi $x \to 2^-$, tử tiến về $3 > 0$, mẫu $x - 2 \to 0$ và $x - 2 < 0$, nên giới hạn là $-\infty$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa hàm giá trị tuyệt đối nhảy bậc có giới hạn trái khác phải]({{ site.baseurl }}/public/images/chapter45/ex_45_02_abs_jump.svg)

1. Cho hàm số $g(x) = \dfrac{\lvert x - 3 \rvert}{x - 3}$. Tính $\lim_{x \to 3^+} g(x)$ và $\lim_{x \to 3^-} g(x)$. Hàm số có giới hạn tại $x = 3$ không?
2. Nếu biết $\lim_{x \to 1} \dfrac{f(x) - 5}{x - 1} = 3$, hãy tính $\lim_{x \to 1} f(x)$.

<details markdown="1">
<summary>Đáp án</summary>

1. Với $x > 3$, $\lvert x - 3 \rvert = x - 3 \implies \lim_{x \to 3^+} g(x) = 1$.
   Với $x < 3$, $\lvert x - 3 \rvert = -(x - 3) \implies \lim_{x \to 3^-} g(x) = -1$.
   Vì $1 \neq -1$, nên **không tồn tại** $\lim_{x \to 3} g(x)$.
2. Vì mẫu $x - 1 \to 0$ mà tỉ số có giới hạn hữu hạn bằng $3$, tử số bắt buộc phải tiến về $0$: $\lim_{x \to 1} (f(x) - 5) = \lim_{x \to 1} \left[\dfrac{f(x) - 5}{x - 1} \cdot (x - 1)\right] = 3 \cdot 0 = 0 \implies \lim_{x \to 1} f(x) = 5$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Tìm các hằng số $a, b$ biết $\lim_{x \to 1} \dfrac{x^2 + ax + b}{x - 1} = 5$.
2. Tính giới hạn: $M = \lim_{x \to 0} \dfrac{\sqrt{1 + 2x} - \sqrt{1 - 3x}}{x}$.

<details markdown="1">
<summary>Đáp án</summary>

1. Để giới hạn hữu hạn khi mẫu $x - 1 \to 0$, tử thức phải có nghiệm $x = 1$: $1 + a + b = 0 \implies b = -1 - a$.
   Thay vào: $x^2 + ax - a - 1 = (x - 1)(x + a + 1)$.
   Khi đó $\lim_{x \to 1} (x + a + 1) = 2 + a = 5 \implies a = 3$, và $b = -1 - 3 = -4$.
2. Nhân liên hợp $\sqrt{1 + 2x} + \sqrt{1 - 3x}$:

   $$M = \lim_{x \to 0} \dfrac{(1 + 2x) - (1 - 3x)}{x(\sqrt{1 + 2x} + \sqrt{1 - 3x})} = \lim_{x \to 0} \dfrac{5x}{x(\sqrt{1 + 2x} + \sqrt{1 - 3x})} = \dfrac{5}{1 + 1} = \dfrac{5}{2}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Một học sinh tính $\lim_{x \to -\infty} \dfrac{2x + 1}{\sqrt{x^2 + 3}}$ và chia cả tử và mẫu cho $x$ để viết ngay thành $\lim_{x \to -\infty} \dfrac{2 + \frac{1}{x}}{\sqrt{1 + \frac{3}{x^2}}} = 2$. Lời giải này sai ở đâu và kết quả đúng là bao nhiêu?
2. So sánh hai hàm số $f(x) = \dfrac{x^2 - 1}{x - 1}$ và $g(x) = x + 1$: chúng có cùng giới hạn tại $x = 1$ không, và đồ thị của chúng khác nhau ở điểm nào?

<details markdown="1">
<summary>Đáp án</summary>

1. Sai ở mẫu: khi $x < 0$, chia cho $x$ tức là chia cho $-\sqrt{x^2}$, nên $\dfrac{\sqrt{x^2 + 3}}{x} = -\sqrt{1 + \dfrac{3}{x^2}}$. Kết quả đúng phải là $\dfrac{2}{-1} = -2$.
2. Cả hai đều có giới hạn bằng $2$ khi $x \to 1$. Tuy nhiên, đồ thị $g(x) = x + 1$ là đường thẳng liền nét đi qua $(1; 2)$, còn đồ thị $f(x)$ là đường thẳng đó bị **khoét một lỗ thủng** tại đúng điểm $(1; 2)$ vì $f(1)$ không xác định.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu đồ thị hàm số $y = f(x)$ có $\lim_{x \to +\infty} f(x) = 2$ và $\lim_{x \to -\infty} f(x) = -2$, đường cong của hàm số trông như thế nào ở hai đầu rất xa về bên phải và bên trái? (Gợi ý: khái niệm *tiệm cận ngang* ở lớp 12).
2. Thử dùng phương pháp tương tự Bài tập 3 để tìm $\lim_{x \to 0} \dfrac{\sqrt[3]{1 + x} - 1}{x}$ bằng cách dùng hằng đẳng thức $u^3 - v^3 = (u - v)(u^2 + uv + v^2)$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính $\lim_{x \to 3} (2x^2 - 5x + 1)$.

<details>
<summary>Đáp án</summary>

Thay trực tiếp $x = 3$: $2 \cdot 9 - 5 \cdot 3 + 1 = 4$.

</details>

**Bài tập 2 (Thông hiểu).** Tính $\lim_{x \to 1} \dfrac{\sqrt{x + 3} - 2}{x - 1}$.

<details>
<summary>Đáp án</summary>

Nhân tử và mẫu với biểu thức liên hợp $\sqrt{x + 3} + 2$:
$\lim_{x \to 1} \dfrac{(x + 3) - 4}{(x - 1)(\sqrt{x + 3} + 2)} = \lim_{x \to 1} \dfrac{1}{\sqrt{x + 3} + 2} = \dfrac{1}{2 + 2} = \dfrac{1}{4}$.

</details>

**Bài tập 3 (Vận dụng).** Tính $\lim_{x \to -\infty} \dfrac{4x + 1}{\sqrt{x^2 + 1} - x}$.

<details>
<summary>Đáp án</summary>

Chú ý khi $x \to -\infty$ thì $x < 0$, nên $\sqrt{x^2} = \lvert x \rvert = -x$.
Chia cả tử và mẫu cho $x$ (vào trong căn chia cho $x^2$, nhớ đổi dấu `-` ra ngoài căn):
$\sqrt{x^2 + 1} = -x\sqrt{1 + \frac{1}{x^2}}$.
Biểu thức trở thành $\lim_{x \to -\infty} \dfrac{4 + \frac{1}{x}}{-\sqrt{1 + \frac{1}{x^2}} - 1} = \dfrac{4}{-1 - 1} = -2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $\lim_{x \to x_0} f(x) = L \iff \lim_{x \to x_0^+} f(x) = \lim_{x \to x_0^-} f(x) = L$.
- Dạng $\dfrac{0}{0}$: phân tích nhân tử hoặc nhân liên hợp để triệt tiêu nhân tử $(x - x_0)$.
- Khi $x \to -\infty$, luôn nhớ $\sqrt{x^2} = \lvert x \rvert = -x$!
</div>
