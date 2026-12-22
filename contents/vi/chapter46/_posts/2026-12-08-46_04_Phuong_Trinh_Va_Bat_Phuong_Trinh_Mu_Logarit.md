---
layout: post
title: "Phương trình và bất phương trình mũ, logarit"
chapter: '46'
order: 4
lang: vi
categories:
- chapter46
lesson_type: required
excerpt: "Cách giải phương trình và bất phương trình mũ, logarit cơ bản bằng đưa về cùng cơ số hoặc logarit hoá, chú ý chiều bất đẳng thức."
---

Nếu gửi $100$ triệu đồng với lãi suất kép $7\%$/năm, sau bao nhiêu năm số tiền tăng gấp đôi lên $200$ triệu? Phương trình cần giải là $100 \cdot (1{,}07)^n = 200 \iff (1{,}07)^n = 2$. Đáp số chính là $n = \log_{1{,}07} 2 \approx 10{,}24$ năm! Việc giải **phương trình và bất phương trình mũ, logarit** luôn dựa trên hai kĩ năng chính: đưa về **cùng cơ số** và kiểm soát chặt **điều kiện xác định cùng chiều biến thiên**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thành thạo phương trình mũ cơ bản $a^x = b$ và phương trình logarit cơ bản $\log_a x = b$;
- giải các phương trình mũ, logarit bằng phương pháp **đưa về cùng cơ số**, **đặt ẩn phụ** hoặc **logarit hóa**;
- giải bất phương trình mũ và logarit cơ bản với quy tắc **giữ chiều khi $a > 1$**, **đảo chiều khi $0 < a < 1$**;
- nhớ đặt và đối chiếu **điều kiện xác định** ($f(x) > 0$) khi giải phương trình, bất phương trình logarit.

</div>

## Bài toán mở đầu

Một nhà đầu tư gửi $100$ triệu đồng vào ngân hàng với lãi suất kép $7\%$/năm. Muốn số tiền đạt **ít nhất** $200$ triệu đồng, nhà đầu tư cần chờ tối thiểu bao nhiêu năm? Nếu viết bất đẳng thức $100 \cdot (1{,}07)^n \ge 200 \iff (1{,}07)^n \ge 2$, ta không thể chia hai vế cho $1{,}07$ như phương trình bậc nhất vì ẩn $n$ đang nằm trên số mũ!

Để "hạ" ẩn $n$ xuống mặt đất, ta phải dùng phép toán ngược của luỹ thừa là **logarit**. Nhưng khi bỏ luỹ thừa hoặc bỏ logarit ở hai vế của một bất phương trình, dấu "$\ge$" có giữ nguyên hay bị lật ngược thành "$\le$"?

**Câu hỏi:** Điều gì quyết định chiều của bất phương trình khi đưa hai vế về cùng cơ số $a$, và tại sao với bất phương trình logarit như $\log_{0{,}5}(x - 1) > 2$, ta bắt buộc phải chặn thêm điều kiện $x - 1 > 0$?

## Trực giác và Khám phá

Mọi phương pháp giải phương trình và bất phương trình mũ, logarit đều bắt nguồn từ **tính đơn điệu** của hàm số $y = a^x$ và $y = \log_a x$ ở bài trước:

1. **Giải phương trình (dấu "$=$"):** Vì cả $y = a^x$ và $y = \log_a x$ đều đơn điệu ngặt (chỉ đi lên hoặc chỉ đi xuống), một đường nằm ngang cắt đồ thị tại **tối đa một điểm**. Do đó:
   - $a^{f(x)} = a^{g(x)} \iff f(x) = g(x)$.
   - $\log_a f(x) = \log_a g(x) \iff f(x) = g(x)$ (kèm điều kiện $f(x) > 0$).
2. **Giải bất phương trình (dấu "$>, <, \ge, \le$"):** Chiều bất đẳng thức phụ thuộc hoàn toàn vào việc cơ số $a$ lớn hơn $1$ hay nằm giữa $0$ và $1$:
   - Nếu **$a > 1$** (hàm **đồng biến**): $u$ lớn hơn thì $a^u$ (và $\log_a u$) cũng lớn hơn $\implies$ **giữ nguyên chiều**.
   - Nếu **$0 < a < 1$** (hàm **nghịch biến**): $u$ càng lớn thì $a^u$ (và $\log_a u$) càng nhỏ $\implies$ **đảo ngược chiều**!
3. **Bí quyết không bao giờ quên điều kiện ở logarit:** Khi giải $\log_2(x - 1) < 3$, ta được $x - 1 < 8 \implies x < 9$. Nếu quên chặn dưới $x - 1 > 0$, tập nghiệm sẽ chạy tới $-\infty$, làm cho biểu thức ban đầu $\log_2(x - 1)$ trở nên vô nghĩa!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Phương trình mũ và logarit cơ bản, với $0 < a \neq 1$).**
- **Phương trình mũ:** $a^{f(x)} = b$:
  - Nếu $b \le 0$: phương trình **vô nghiệm** (vì $a^{f(x)} > 0$ với mọi $x$).
  - Nếu $b > 0$: $a^{f(x)} = b \iff f(x) = \log_a b$.
- **Phương trình logarit:** $\log_a f(x) = b \iff f(x) = a^b$ (nghiệm tự động thỏa mãn $f(x) = a^b > 0$).
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Bất phương trình mũ và logarit cơ bản, với $0 < a \neq 1$).**
- **Khi $a > 1$ (giữ nguyên chiều):**
  $$a^{f(x)} > a^{g(x)} \iff f(x) > g(x),$$
  $$\log_a f(x) > \log_a g(x) \iff \begin{cases} f(x) > g(x) \\ g(x) > 0. \end{cases}$$
- **Khi $0 < a < 1$ (đảo ngược chiều):**
  $$a^{f(x)} > a^{g(x)} \iff f(x) < g(x),$$
  $$\log_a f(x) > \log_a g(x) \iff \begin{cases} 0 < f(x) < g(x). \end{cases}$$
</div>

Ngoài cách đưa về cùng cơ số, hai kĩ thuật rất thường dùng là:
- **Đặt ẩn phụ:** Đặt $t = a^x$ (**nhớ điều kiện $t > 0$!**) cho phương trình dạng $A \cdot a^{2x} + B \cdot a^x + C = 0$; hoặc đặt $t = \log_a x$ ($t \in \mathbb{R}$).
- **Logarit hóa:** Khi hai vế có cơ số khác nhau (ví dụ $2^x = 3^{x - 1}$), lấy $\log$ (hoặc $\ln$) hai vế để hạ số mũ xuống.

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Quên đổi chiều khi $0 < a < 1$:** Với $\left(\dfrac{1}{2}\right)^x > \left(\dfrac{1}{2}\right)^3$ hoặc $\log_{0{,}5} x > \log_{0{,}5} 3$, cơ số nhỏ hơn $1$ bắt buộc phải **đảo chiều** thành $x < 3$ (và $0 < x < 3$ cho logarit).
- **Quên điều kiện $f(x) > 0$ trong bất phương trình logarit:** Đặc biệt ở dạng $\log_a f(x) < b$ khi $a > 1$ (ra $0 < f(x) < a^b$), hoặc $\log_a f(x) > b$ khi $0 < a < 1$ (ra $0 < f(x) < a^b$).
- **Mất hoặc thừa nghiệm khi gom tổng logarit:** Phương trình $\log_2 x + \log_2(x - 2) = 3$ không tương đương với $\log_2[x(x - 2)] = 3$ nếu thiếu điều kiện $x > 0$ và $x - 2 > 0$ (tức $x > 2$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bất phương trình logarit có cơ số $0 < a < 1$).** Giải bất phương trình: $\log_{0{,}5}(x - 1) \ge -2$.

**Lời giải.**
- Điều kiện xác định: $x - 1 > 0 \iff x > 1$.
- Viết $-2 = \log_{0{,}5}\left(0{,}5^{-2}\right) = \log_{0{,}5} 4$.
- Vì cơ số $0 < 0{,}5 < 1$, ta **đổi chiều** bất đẳng thức:
  $$x - 1 \le 4 \iff x \le 5.$$
- Kết hợp điều kiện $x > 1$, tập nghiệm của bất phương trình là $S = (1; 5]$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phương trình mũ dùng phương pháp đặt ẩn phụ).** Giải phương trình:

$$4^x - 6 \cdot 2^x + 8 = 0.$$

**Lời giải.**
Nhận thấy $4^x = (2^2)^x = (2^x)^2$. Đặt $t = 2^x$ (điều kiện **$t > 0$**), phương trình trở thành:

$$t^2 - 6t + 8 = 0 \iff (t - 2)(t - 4) = 0 \iff \left[\begin{array}{l} t = 2 \text{ (nhận)} \\ t = 4 \text{ (nhận).} \end{array}\right.$$

- Với $t = 2$: $2^x = 2 \iff x = 1$.
- Với $t = 4$: $2^x = 4 = 2^2 \iff x = 2$.
Vậy phương trình có tập nghiệm $S = \{1; 2\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phương trình logarit có tổng hai logarit).** Giải phương trình:

$$\log_2 x + \log_2(x - 2) = 3.$$

**Lời giải.**
- Điều kiện xác định: $\begin{cases} x > 0 \\ x - 2 > 0 \end{cases} \iff x > 2$.
- Với điều kiện $x > 2$, áp dụng quy tắc logarit của tích:
  $$\log_2[x(x - 2)] = 3 \iff x(x - 2) = 2^3 = 8 \iff x^2 - 2x - 8 = 0.$$
- Giải phương trình bậc hai được $x = 4$ hoặc $x = -2$.
- Đối chiếu điều kiện $x > 2$: nhận $x = 4$, loại $x = -2$.
Vậy phương trình có nghiệm duy nhất $x = 4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bất phương trình logarit đặt ẩn phụ).** Giải bất phương trình:

$$\log_2^2 x - 5\log_2 x + 4 > 0.$$

**Lời giải.**
- Điều kiện xác định: $x > 0$.
- Đặt $t = \log_2 x$ ($t \in \mathbb{R}$), bất phương trình trở thành:
  $$t^2 - 5t + 4 > 0 \iff (t - 1)(t - 4) > 0 \iff t < 1 \text{ hoặc } t > 4.$$
- Thay lại $t = \log_2 x$ (cơ số $2 > 1$, giữ nguyên chiều):
  - $\log_2 x < 1 \iff 0 < x < 2^1 = 2$.
  - $\log_2 x > 4 \iff x > 2^4 = 16$.
Vậy tập nghiệm là $S = (0; 2) \cup (16; +\infty)$.
</div>

## Ứng dụng

1. **Thời gian nhân đôi vốn đầu tư (Quy tắc tài chính):** Trở lại bài toán mở đầu, gửi $100$ triệu đồng lãi kép $7\%$/năm, muốn số tiền đạt ít nhất $200$ triệu đồng:
   $$100 \cdot (1{,}07)^n \ge 200 \iff (1{,}07)^n \ge 2 \iff n \ge \log_{1{,}07} 2 = \dfrac{\ln 2}{\ln 1{,}07} \approx 10{,}24\text{ năm}.$$
   Nếu ngân hàng tính lãi theo năm tròn, cần gửi tối thiểu $11$ năm.
2. **Xác định niên đại cổ vật bằng Carbon-14:** Một mẫu xương cổ còn lại $20\%$ lượng Carbon-14 ban đầu (chu kì bán rã $T = 5\,730$ năm). Tuổi $t$ của mẫu xương thỏa mãn phương trình:
   $$\left(\dfrac{1}{2}\right)^{\frac{t}{5730}} = 0{,}20 \iff \dfrac{t}{5730} = \log_{0{,}5}(0{,}20) = \dfrac{\ln(0{,}20)}{\ln(0{,}5)} \implies t \approx 5730 \cdot 2{,}3219 \approx 13\,305\text{ năm}.$$

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giải bất phương trình logarit kết hợp điều kiện xác định]({{ site.baseurl }}/public/images/chapter46/ex_46_04_exp_log_eq.svg)

1. Giải các phương trình sau:
   a) $2^{x^2 - 3x} = 16$ $\qquad$ b) $\log_3(2x - 1) = 2$

<details markdown="1">
<summary>Đáp án</summary>

a) $2^{x^2 - 3x} = 2^4 \iff x^2 - 3x - 4 = 0 \iff x = 4$ hoặc $x = -1$.

b) $2x - 1 = 3^2 = 9 \iff 2x = 10 \iff x = 5$ (thỏa mãn $2x - 1 > 0$).

</details>

2. Giải các bất phương trình sau:
   a) $5^{x - 2} < 25$ $\qquad$ b) $\log_2(3x - 6) \le 3$

<details markdown="1">
<summary>Đáp án</summary>

a) $5^{x - 2} < 5^2$. Vì cơ số $5 > 1$ nên $x - 2 < 2 \iff x < 4$. Tập nghiệm $S = (-\infty; 4)$.

b) Điều kiện $3x - 6 > 0 \iff x > 2$. Vì cơ số $2 > 1$: $3x - 6 \le 2^3 = 8 \iff 3x \le 14 \iff x \le \dfrac{14}{3}$. Kết hợp điều kiện được $S = \left(2; \dfrac{14}{3}\right]$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa phương trình 2^x = -4 vô nghiệm vì đồ thị luôn nằm trên Ox]({{ site.baseurl }}/public/images/chapter46/ex_46_04_exp_trap.svg)

3. Giải phương trình: $2^x = -4$ và $\log_2(x - 1) = -3$. Phương trình nào vô nghiệm, phương trình nào có nghiệm?

<details markdown="1">
<summary>Đáp án</summary>

- $2^x = -4$ **vô nghiệm**, vì hàm mũ $2^x > 0$ với mọi $x \in \mathbb{R}$, không thể nhận giá trị âm.
- $\log_2(x - 1) = -3$ **có nghiệm**: $x - 1 = 2^{-3} = \dfrac{1}{8} \implies x = \dfrac{9}{8}$ (vì giá trị của logarit hoàn toàn có thể là số âm!).

</details>

4. Không cần giải chi tiết ra số thập phân, hãy cho biết tập nghiệm của bất phương trình $\log_{0{,}3}(x + 2) > \log_{0{,}3}(2x - 1)$ bị chặn bởi những điều kiện nào.

<details markdown="1">
<summary>Đáp án</summary>

Vì cơ số $0 < 0{,}3 < 1$ nên bất đẳng thức đổi chiều thành $x + 2 < 2x - 1$, kết hợp điều kiện xác định của biểu thức nhỏ hơn ($2x - 1 > 0$ tự động kéo theo $x + 2 > 0$):
$$\begin{cases} 2x - 1 > 0 \\ x + 2 < 2x - 1 \end{cases} \iff \begin{cases} x > \dfrac{1}{2} \\ x > 3 \end{cases} \iff x > 3.$$

</details>

### Bậc 3: Phân tích và Chứng minh

5. Giải phương trình mũ bằng phương pháp logarit hóa: $2^x = 3^{x - 1}$.

<details markdown="1">
<summary>Đáp án</summary>

Lấy $\log_2$ cả hai vế (hoặc $\ln$ cả hai vế):
$$x = (x - 1)\log_2 3 \iff x(\log_2 3 - 1) = \log_2 3 \iff x = \dfrac{\log_2 3}{\log_2 3 - 1} = \dfrac{\log_2 3}{\log_2(3/2)} = \log_{\frac{3}{2}} 3.$$

</details>

6. Giải phương trình: $9^x - 4 \cdot 3^{x + 1} + 27 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $9^x = (3^x)^2$ và $3^{x + 1} = 3 \cdot 3^x$. Đặt $t = 3^x$ ($t > 0$):
$$t^2 - 12t + 27 = 0 \iff (t - 3)(t - 9) = 0 \iff t = 3 \text{ hoặc } t = 9.$$
Suy ra $3^x = 3 \implies x = 1$, hoặc $3^x = 9 \implies x = 2$. Tập nghiệm $S = \{1; 2\}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Trong Ví dụ 3 ($\log_2 x + \log_2(x - 2) = 3$), nếu một bạn học sinh viết ngay $\log_2[x(x - 2)] = 3 \iff x(x - 2) = 8$ mà **không đặt điều kiện $x > 2$ trước**, rồi chỉ kiểm tra điều kiện $x(x - 2) > 0$ ở cuối bài, bạn ấy sẽ nhận nhầm nghiệm nào? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Bạn ấy sẽ nhận nhầm nghiệm $x = -2$! Vì với $x = -2$, tích $x(x - 2) = (-2)(-4) = 8 > 0$ (thỏa mãn điều kiện của phương trình đã gộp), nhưng hai biểu thức gốc $\log_2 x$ và $\log_2(x - 2)$ đều **vô nghĩa** tại $x = -2$. Do đó luôn phải đặt điều kiện xác định trên **phương trình gốc** trước khi gộp logarit.

</details>

8. Giải phương trình $2^x + 3^x = 5$. Phương trình này không thể đưa về cùng cơ số hoặc đặt ẩn phụ bậc hai. Hãy dùng **tính đơn điệu** của hàm số để chứng minh $x = 1$ là nghiệm **duy nhất** của phương trình!

<details markdown="1">
<summary>Đáp án</summary>

- Thử $x = 1$: $2^1 + 3^1 = 5$ (đúng, $x = 1$ là một nghiệm).
- Xét hàm số $f(x) = 2^x + 3^x$ trên $\mathbb{R}$. Vì $2 > 1$ và $3 > 1$, cả $2^x$ và $3^x$ đều **đồng biến** trên $\mathbb{R}$, nên tổng $f(x)$ cũng đồng biến ngặt trên $\mathbb{R}$.
- Nếu $x > 1$ thì $f(x) > f(1) = 5$; nếu $x < 1$ thì $f(x) < f(1) = 5$. Vậy $x = 1$ là nghiệm **duy nhất**.

</details>

### Bậc 5: Khám phá mở rộng

9. Bất phương trình $(x - 2) \cdot \log_2(x + 1) \ge 0$ có thể giải bằng cách xét hai trường hợp cùng dấu (dùng bảng xét dấu của biểu thức chứa logarit). Hãy thử phác thảo cách lập bảng xét dấu cho $\log_2(x + 1)$ trên tập xác định $x > -1$!

10. Nếu ngân hàng tăng lãi suất từ $7\%$/năm lên $14\%$/năm (gấp đôi lãi suất), thời gian để số tiền tăng gấp đôi có giảm đi đúng một nửa từ $10{,}24$ năm xuống $5{,}12$ năm không? Hãy thử bấm $\log_{1{,}14} 2$ và suy nghĩ về "quy tắc $72$" nổi tiếng trong tài chính ($t \approx \dfrac{72}{r\%}$).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải phương trình: $3^{2x - 1} = 27$.

<details markdown="1">
<summary>Đáp án</summary>

$3^{2x - 1} = 3^3 \iff 2x - 1 = 3 \iff x = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $\log_2(x^2 - 3x) = 2$.

<details markdown="1">
<summary>Đáp án</summary>

$x^2 - 3x = 2^2 = 4 \iff x^2 - 3x - 4 = 0 \implies x = 4$ hoặc $x = -1$.
(Kiểm tra điều kiện $x^2 - 3x > 0$: cả $4$ và $-1$ đều cho $x^2 - 3x = 4 > 0$, nên đều nhận.)

</details>

**Bài tập 3 (Vận dụng).** Giải bất phương trình: $\left(\dfrac{1}{3}\right)^{x^2 - 2x} \ge \dfrac{1}{27}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $\dfrac{1}{27} = \left(\dfrac{1}{3}\right)^3$. Vì cơ số $0 < \dfrac{1}{3} < 1$ nên đổi chiều bất đẳng thức:
$x^2 - 2x \le 3 \iff x^2 - 2x - 3 \le 0 \iff -1 \le x \le 3$. Tập nghiệm $S = [-1; 3]$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phương trình cơ bản ($0 < a \neq 1$): $a^{f(x)} = b \iff f(x) = \log_a b$ ($b > 0$); $\;\log_a f(x) = b \iff f(x) = a^b$.
- Bất phương trình: cơ số **$a > 1$ $\to$ giữ chiều**; cơ số **$0 < a < 1$ $\to$ đổi chiều**.
- Luôn đặt điều kiện **$f(x) > 0$** trên phương trình/bất phương trình logarit gốc trước khi biến đổi, và nhớ **$t = a^x > 0$** khi đặt ẩn phụ.

</div>
