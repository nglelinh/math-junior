---
layout: post
title: "Định nghĩa và ý nghĩa của đạo hàm"
chapter: '47'
order: 1
lang: vi
categories:
- chapter47
lesson_type: required
excerpt: "Định nghĩa đạo hàm tại một điểm qua giới hạn, ý nghĩa vật lí (vận tốc tức thời) và ý nghĩa hình học (hệ số góc tiếp tuyến)."
---

Một chiếc ô tô đi $100\text{ km}$ hết $2$ giờ thì vận tốc **trung bình** là $50\text{ km/h}$. Nhưng trên đồng hồ công-tơ-mét ngay tại giây phút đi qua vạch đích, kim chỉ $72\text{ km/h}$ — đó là **vận tốc tức thời**, tốc độ thay đổi trong một khoảng thời gian $\Delta t \to 0$ vô cùng nhỏ! Phép toán tìm tốc độ thay đổi tức thời đó chính là **đạo hàm** — khái niệm nền tảng mở đầu cho toàn bộ Giải tích.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa **đạo hàm của hàm số tại một điểm $x_0$**: $f'(x_0) = \lim_{\Delta x \to 0} \dfrac{f(x_0 + \Delta x) - f(x_0)}{\Delta x}$;
- giải thích được **ý nghĩa vật lí** ($v(t_0) = s'(t_0)$) và **ý nghĩa hình học** ($f'(x_0)$ là hệ số góc của tiếp tuyến);
- viết được **phương trình tiếp tuyến** của đồ thị hàm số $y = f(x)$ tại tiếp điểm $M_0(x_0; f(x_0))$.

</div>

## Bài toán mở đầu

Galileo Galilei phát hiện ra rằng một vật rơi tự do không có vận tốc đầu đi được quãng đường $s(t) = 4{,}9t^2$ (mét) sau $t$ giây. Nếu tính vận tốc trung bình từ $t = 3\text{ s}$ đến $t = 3{,}1\text{ s}$, ta được $\dfrac{s(3{,}1) - s(3)}{0{,}1} = 29{,}89\text{ m/s}$; nếu thu hẹp khoảng thời gian từ $t = 3\text{ s}$ đến $t = 3{,}001\text{ s}$, vận tốc trung bình tiến sát về $29{,}4049\text{ m/s}$.

**Câu hỏi:** Tại sao khi khoảng thời gian $\Delta t$ co lại tiến về $0$, thương số $\dfrac{s(3 + \Delta t) - s(3)}{\Delta t}$ lại tiến tới một con số xác định là $29{,}4\text{ m/s}$? Và con số này có liên hệ gì với độ dốc của đường cong đồ thị $s(t)$ tại đúng điểm $t = 3$?

## Trực giác và Khám phá

Cả Vật lí lẫn Hình học đều dẫn tới cùng một giới hạn:

1. **Từ vận tốc trung bình đến vận tốc tức thời:** Trong khoảng thời gian từ $t_0$ đến $t_0 + \Delta t$, vận tốc trung bình là tỉ số giữa độ biến thiên quãng đường và độ biến thiên thời gian: $\dfrac{\Delta s}{\Delta t} = \dfrac{s(t_0 + \Delta t) - s(t_0)}{\Delta t}$. Khi $\Delta t \to 0$, giới hạn của tỉ số này chính là **vận tốc tức thời** tại đúng khoảnh khắc $t_0$.
2. **Từ cát tuyến đến tiếp tuyến:** Trên đồ thị $(C): y = f(x)$, nối hai điểm $P(x_0; f(x_0))$ và $Q(x_0 + h; f(x_0 + h))$ ta được một **cát tuyến $PQ$** có hệ số góc đúng bằng $\dfrac{f(x_0 + h) - f(x_0)}{h}$. Khi cho $h \to 0$, điểm $Q$ trượt dọc theo đường cong tiến sát về $P$, và cát tuyến $PQ$ xoay dần tới vị trí giới hạn: đó chính là **tiếp tuyến** của đồ thị tại $P$!

Hãy bấm **Tạm dừng / Chạy tự động** hoặc kéo thanh trượt $h$ về $0$ dưới đây để thấy đường cát tuyến đỏ $PQ$ quay dần và trùng khít với đường tiếp tuyến xanh tại $P$:

{% include interactive-frame.html path="interactives/chapter47/secant-tangent.html" title="Minh hoạ: Cát tuyến đến tiếp tuyến" description="Quan sát cát tuyến PQ tiến dần thành tiếp tuyến khi khoảng h tiến về 0." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đạo hàm tại một điểm).** Cho hàm số $y = f(x)$ xác định trên khoảng $(a; b)$ và điểm $x_0 \in (a; b)$. Nếu tồn tại giới hạn hữu hạn:

$$f'(x_0) = \lim_{x \to x_0} \dfrac{f(x) - f(x_0)}{x - x_0} = \lim_{\Delta x \to 0} \dfrac{f(x_0 + \Delta x) - f(x_0)}{\Delta x},$$

thì giới hạn đó được gọi là **đạo hàm của hàm số $f$ tại điểm $x_0$**, kí hiệu là $f'(x_0)$ hoặc $y'(x_0)$.
</div>

<div class="textbook-statement" markdown="1">
**Ý nghĩa vật lí và hình học của đạo hàm:**
- **Ý nghĩa vật lí:** Nếu một chất điểm chuyển động theo phương trình $s = s(t)$ (có đạo hàm), thì đạo hàm $s'(t_0)$ là **vận tốc tức thời** của chuyển động tại thời điểm $t_0$: $v(t_0) = s'(t_0)$. *(Tương tự, đạo hàm biểu diễn tốc độ biến thiên tức thời của bất kì đại lượng nào: cường độ dòng điện $I(t) = Q'(t)$, tốc độ phản ứng hoá học,...)*
- **Ý nghĩa hình học:** Đạo hàm $f'(x_0)$ là **hệ số góc của tiếp tuyến** với đồ thị $(C): y = f(x)$ tại tiếp điểm $M_0(x_0; f(x_0))$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phương trình tiếp tuyến).** Nếu hàm số $y = f(x)$ có đạo hàm tại điểm $x_0$ thì phương trình tiếp tuyến của đồ thị hàm số tại điểm $M_0(x_0; y_0)$ (với $y_0 = f(x_0)$) là:

$$y - y_0 = f'(x_0)(x - x_0) \iff y = f'(x_0)(x - x_0) + y_0.$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Nhầm $f'(x_0)$ với phương trình tiếp tuyến:** $f'(x_0)$ mới chỉ là **hệ số góc** (một con số $k = f'(x_0)$), chưa phải đường thẳng! Phải thay vào công thức $y = f'(x_0)(x - x_0) + f(x_0)$ mới ra phương trình tiếp tuyến.
2. **Thay nhầm $x$ vào $f'(x_0)$:** Trong công thức $y = f'(x_0)(x - x_0) + y_0$, chữ $x_0$ là **hằng số đã biết**, còn chữ $x$ giữ nguyên làm biến số của đường thẳng.
3. **Không khử dạng vô định $\dfrac{0}{0}$ khi tính giới hạn bằng định nghĩa:** Khi tính $\lim_{x \to x_0} \dfrac{f(x) - f(x_0)}{x - x_0}$, tử và mẫu đều tiến về $0$. Phải phân tích nhân tử $(x - x_0)$ hoặc nhân lượng liên hợp để rút gọn với mẫu trước khi thay $x = x_0$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính đạo hàm hàm đa thức bằng định nghĩa và viết tiếp tuyến).** Cho hàm số $f(x) = x^2$.
a) Tính $f'(2)$ bằng định nghĩa.
b) Viết phương trình tiếp tuyến của đồ thị $(P): y = x^2$ tại điểm $M(2; 4)$.

**Lời giải.**
a) Áp dụng định nghĩa đạo hàm tại $x_0 = 2$:

$$f'(2) = \lim_{x \to 2} \dfrac{f(x) - f(2)}{x - 2} = \lim_{x \to 2} \dfrac{x^2 - 4}{x - 2} = \lim_{x \to 2} \dfrac{(x - 2)(x + 2)}{x - 2} = \lim_{x \to 2} (x + 2) = 4.$$

b) Tiếp điểm là $M(2; 4)$ ($x_0 = 2, y_0 = 4$) và hệ số góc tiếp tuyến là $k = f'(2) = 4$.
Phương trình tiếp tuyến tại $M$ là:

$$y = 4(x - 2) + 4 \iff y = 4x - 4.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính đạo hàm hàm phân thức bằng định nghĩa).** Dùng định nghĩa, tính đạo hàm của hàm số $f(x) = \dfrac{1}{x}$ tại $x_0 = 2$ và viết phương trình tiếp tuyến tại điểm có hoành độ $x_0 = 2$.

**Lời giải.**
- Tại $x_0 = 2$, ta có $f(2) = \dfrac{1}{2}$.
- Tính giới hạn:

$$f'(2) = \lim_{x \to 2} \dfrac{\dfrac{1}{x} - \dfrac{1}{2}}{x - 2} = \lim_{x \to 2} \dfrac{\dfrac{2 - x}{2x}}{x - 2} = \lim_{x \to 2} \dfrac{-(x - 2)}{2x(x - 2)} = \lim_{x \to 2} \left(-\dfrac{1}{2x}\right) = -\dfrac{1}{4}.$$

- Phương trình tiếp tuyến tại điểm $\left(2; \dfrac{1}{2}\right)$:

$$y = -\dfrac{1}{4}(x - 2) + \dfrac{1}{2} \iff y = -\dfrac{1}{4}x + 1.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính đạo hàm hàm chứa căn bằng nhân liên hợp).** Dùng định nghĩa, tính đạo hàm của $f(x) = \sqrt{x + 1}$ tại $x_0 = 3$ và viết phương trình tiếp tuyến tại điểm có hoành độ $x_0 = 3$.

**Lời giải.**
- Tại $x_0 = 3$, ta có $f(3) = \sqrt{3 + 1} = 2$.
- Nhân tử và mẫu với biểu thức liên hợp $\sqrt{x + 1} + 2$:

$$f'(3) = \lim_{x \to 3} \dfrac{\sqrt{x + 1} - 2}{x - 3} = \lim_{x \to 3} \dfrac{(\sqrt{x + 1} - 2)(\sqrt{x + 1} + 2)}{(x - 3)(\sqrt{x + 1} + 2)} = \lim_{x \to 3} \dfrac{(x + 1) - 4}{(x - 3)(\sqrt{x + 1} + 2)}$$

$$= \lim_{x \to 3} \dfrac{1}{\sqrt{x + 1} + 2} = \dfrac{1}{\sqrt{4} + 2} = \dfrac{1}{4}.$$

- Phương trình tiếp tuyến tại điểm $(3; 2)$:

$$y = \dfrac{1}{4}(x - 3) + 2 \iff y = \dfrac{1}{4}x + \dfrac{5}{4}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải quyết Bài toán mở đầu — Vận tốc rơi tự do).** Một vật rơi tự do theo phương trình $s(t) = 4{,}9t^2$ (mét). Dùng định nghĩa đạo hàm, tính vận tốc tức thời của vật tại thời điểm $t_0 = 3\text{ s}$.

**Lời giải.** Vận tốc tức thời tại $t_0 = 3$ chính là $s'(3)$:

$$v(3) = s'(3) = \lim_{\Delta t \to 0} \dfrac{4{,}9(3 + \Delta t)^2 - 4{,}9 \cdot 3^2}{\Delta t} = \lim_{\Delta t \to 0} \dfrac{4{,}9(9 + 6\Delta t + \Delta t^2 - 9)}{\Delta t}$$

$$= \lim_{\Delta t \to 0} 4{,}9(6 + \Delta t) = 4{,}9 \cdot 6 = 29{,}4\text{ m/s}.$$

</div>

## Ứng dụng

Khái niệm đạo hàm là công cụ mô tả mọi sự biến đổi trong thế giới thực:

- **Cơ học và Giao thông:** Đồng hồ tốc độ ô tô đo $s'(t)$; cảm biến gia tốc trong túi khí ô tô theo dõi sự thay đổi đột ngột của vận tốc để bung túi khí kịp thời trong vài mili-giây.
- **Kinh tế học (Chi phí biên và Doanh thu biên):** Nếu $C(x)$ là tổng chi phí sản xuất $x$ sản phẩm, thì $C'(x)$ gọi là **chi phí biên** — ước lượng chi phí tăng thêm khi sản xuất thêm $1$ sản phẩm ở mức sản lượng $x$.
- **Trí tuệ nhân tạo (Machine Learning):** Thuật toán **Gradient Descent** (hạ gradient) dùng đạo hàm để biết hàm sai số đang dốc xuống về phía nào, từ đó tự động điều chỉnh tham số giúp mô hình AI học ngày càng chính xác hơn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa ý nghĩa hình học của đạo hàm là hệ số góc tiếp tuyến]({{ site.baseurl }}/public/images/chapter47/ex_47_01_tangent_line.svg)

**Bài 1.** Dùng định nghĩa, tính đạo hàm của hàm số $f(x) = x^2 - 4x + 1$ tại điểm $x_0 = 3$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $f(3) = 9 - 12 + 1 = -2$.

$$f'(3) = \lim_{x \to 3} \dfrac{(x^2 - 4x + 1) - (-2)}{x - 3} = \lim_{x \to 3} \dfrac{x^2 - 4x + 3}{x - 3} = \lim_{x \to 3} \dfrac{(x - 1)(x - 3)}{x - 3} = \lim_{x \to 3} (x - 1) = 2.$$

</details>

**Bài 2.** Viết phương trình tiếp tuyến của đồ thị hàm số $y = x^3 - 2x$ tại điểm $M(2; 4)$, biết $f'(2) = 10$.

<details markdown="1">
<summary>Đáp án</summary>

Phương trình tiếp tuyến tại $M(2; 4)$ với hệ số góc $k = f'(2) = 10$ là:

$$y = 10(x - 2) + 4 \iff y = 10x - 16.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa ý nghĩa vật lí của đạo hàm là vận tốc tức thời]({{ site.baseurl }}/public/images/chapter47/ex_47_01_velocity_deriv.svg)

**Bài 3.** Một chất điểm chuyển động có phương trình $s(t) = 2t^2 + 5t$ ($s$ tính bằng mét, $t$ tính bằng giây).
a) Tính vận tốc trung bình của chất điểm trong khoảng thời gian từ $t = 2\text{ s}$ đến $t = 2{,}5\text{ s}$.
b) Tính vận tốc tức thời của chất điểm tại thời điểm $t = 2\text{ s}$ bằng định nghĩa đạo hàm.

<details markdown="1">
<summary>Đáp án</summary>

a) $s(2) = 2(4) + 10 = 18\text{ m}$; $s(2{,}5) = 2(6{,}25) + 12{,}5 = 25\text{ m}$.
$v_{\text{tb}} = \dfrac{25 - 18}{2{,}5 - 2} = \dfrac{7}{0{,}5} = 14\text{ m/s}$.

b) $v(2) = s'(2) = \lim_{t \to 2} \dfrac{(2t^2 + 5t) - 18}{t - 2} = \lim_{t \to 2} \dfrac{(t - 2)(2t + 9)}{t - 2} = 2(2) + 9 = 13\text{ m/s}$.

</details>

**Bài 4.** Cho đồ thị hàm số $y = f(x)$ có tiếp tuyến tại điểm $A(1; 3)$ đi qua điểm $B(3; 7)$. Tính $f(1)$ và $f'(1)$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $A(1; 3)$ là tiếp điểm nên $f(1) = 3$.
- Tiếp tuyến đi qua hai điểm $A(1; 3)$ và $B(3; 7)$ nên hệ số góc của tiếp tuyến là:

$$f'(1) = \dfrac{y_B - y_A}{x_B - x_A} = \dfrac{7 - 3}{3 - 1} = \dfrac{4}{2} = 2.$$

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Dùng định nghĩa đạo hàm, chứng minh rằng hàm số $f(x) = \lvert x \rvert$ liên tục tại $x_0 = 0$ nhưng **không có đạo hàm** tại $x_0 = 0$. (Gợi ý: xét giới hạn một bên khi $x \to 0^+$ và $x \to 0^-$.)

<details markdown="1">
<summary>Đáp án</summary>

- Tại $x_0 = 0$, $\lim_{x \to 0} \lvert x \rvert = 0 = f(0)$ nên hàm số liên tục tại $x = 0$.
- Xét tỉ số $\dfrac{f(x) - f(0)}{x - 0} = \dfrac{\lvert x \rvert}{x}$:
  - Khi $x \to 0^+$ ($x > 0$): $\lim_{x \to 0^+} \dfrac{x}{x} = 1$.
  - Khi $x \to 0^-$ ($x < 0$): $\lim_{x \to 0^-} \dfrac{-x}{x} = -1$.
Vì hai giới hạn một bên khác nhau ($1 \neq -1$) nên không tồn tại $\lim_{x \to 0} \dfrac{f(x) - f(0)}{x - 0}$. Vậy $f(x) = \lvert x \rvert$ không có đạo hàm tại $x = 0$ (trên đồ thị, tại $O(0; 0)$ có một "góc nhọn", không có tiếp tuyến duy nhất).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Hai bạn tranh luận về tiếp tuyến của một đường cong $(C)$:
- Bạn A khẳng định: *"Tiếp tuyến của đồ thị $(C)$ chỉ có thể cắt $(C)$ tại đúng $1$ điểm duy nhất là tiếp điểm."*
- Bạn B phản đối: *"Không đúng, tiếp tuyến tại một điểm vẫn có thể cắt đồ thị tại điểm khác!"*
Theo em, bạn nào đúng? Hãy kiểm tra bằng ví dụ đường thẳng $y = 0$ (hoặc tiếp tuyến của $y = x^3 - 3x$ tại điểm $M(-1; 2)$ có phương trình $y = 2$).

<details markdown="1">
<summary>Đáp án</summary>

**Bạn B đúng.** Định nghĩa tiếp tuyến của đường tròn ở lớp 9 ("chỉ có $1$ điểm chung") không còn đúng với đường cong tổng quát ở lớp 11! Tiếp tuyến là vị trí giới hạn của cát tuyến tại tiếp điểm $M_0$ (mang tính chất *địa phương* quanh $M_0$), nên ra xa $M_0$ nó vẫn có thể cắt lại đường cong.
Ví dụ kiểm chứng: đường thẳng $y = 2$ là tiếp tuyến của đồ thị $y = x^3 - 3x$ tại $M(-1; 2)$ (hệ số góc $0$), nhưng giải $x^3 - 3x = 2 \iff (x + 1)^2(x - 2) = 0$ cho thấy nó vẫn cắt đồ thị tại điểm $(2; 2)$!

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Hãy tưởng tượng em đang lái xe trên một đoạn đường cong trơn tru. Nếu tại một điểm uốn (nơi tay lái chuyển từ bẻ sang trái sang bẻ sang phải), tiếp tuyến của đường đi tại đúng điểm đó sẽ nằm như thế nào so với đường cong — nó nằm hoàn toàn về một phía của đường cong hay **xuyên qua** đường cong? Hãy thử vẽ đồ thị $y = x^3$ quanh gốc $O(0; 0)$ và tiếp tuyến $y = 0$ để tự kiểm chứng!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một vật chuyển động theo phương trình $s(t) = t^2 + 3t$ (mét, $t$ tính bằng giây). Tính vận tốc trung bình từ $t = 1$ đến $t = 3$.

<details>
<summary>Đáp án</summary>

$v_{\text{tb}} = \dfrac{s(3) - s(1)}{3 - 1} = \dfrac{(9 + 9) - (1 + 3)}{2} = \dfrac{14}{2} = 7\text{ m/s}$.

</details>

**Bài tập 2 (Thông hiểu).** Dùng định nghĩa tính đạo hàm của hàm số $f(x) = 3x^2 - 1$ tại $x_0 = 1$.

<details>
<summary>Đáp án</summary>

$f'(1) = \lim_{x \to 1} \dfrac{(3x^2 - 1) - 2}{x - 1} = \lim_{x \to 1} \dfrac{3(x^2 - 1)}{x - 1} = \lim_{x \to 1} 3(x + 1) = 6$.

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình tiếp tuyến của đồ thị $(P): y = x^2 - 2x + 3$ tại điểm có hoành độ $x_0 = 3$ (biết $f'(3) = 4$).

<details>
<summary>Đáp án</summary>

Tung độ tiếp điểm: $y_0 = 3^2 - 2(3) + 3 = 6$.
Phương trình tiếp tuyến: $y = 4(x - 3) + 6 \iff y = 4x - 6$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đạo hàm tại $x_0$:** $f'(x_0) = \lim_{x \to x_0} \dfrac{f(x) - f(x_0)}{x - x_0} = \lim_{\Delta x \to 0} \dfrac{f(x_0 + \Delta x) - f(x_0)}{\Delta x}$.
- **Ý nghĩa:** $s'(t_0)$ là **vận tốc tức thời** (Vật lí); $f'(x_0)$ là **hệ số góc tiếp tuyến** (Hình học).
- **Phương trình tiếp tuyến** tại $M_0(x_0; f(x_0))$: $y = f'(x_0)(x - x_0) + f(x_0)$.
</div>
