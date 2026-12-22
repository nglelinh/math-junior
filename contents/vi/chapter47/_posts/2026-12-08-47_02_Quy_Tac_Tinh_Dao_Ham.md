---
layout: post
title: "Các quy tắc tính đạo hàm"
chapter: '47'
order: 2
lang: vi
categories:
- chapter47
lesson_type: required
excerpt: "Bảng đạo hàm các hàm số sơ cấp cơ bản, quy tắc tính đạo hàm tổng, hiệu, tích, thương và đạo hàm của hàm hợp."
---

Tính đạo hàm bằng định nghĩa giới hạn rất tốn công nếu gặp những hàm số dài như $y = (2x^3 - 5x)\sin x$ hay $y = \sqrt{x^2 + 4x + 5}$. Rất may, từ chính định nghĩa giới hạn đó, các nhà toán học đã chứng minh sẵn một bộ **công thức và quy tắc tính đạo hàm** siêu tốc — biến mọi bài toán đạo hàm phức tạp thành vài phép biến đổi đại số gọn nhẹ!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- ghi nhớ và vận dụng bảng đạo hàm của các hàm số sơ cấp cơ bản ($x^n, \sqrt{x}, \sin x, \cos x, \tan x, \cot x, e^x, a^x, \ln x, \log_a x$);
- áp dụng thành thạo quy tắc tính đạo hàm của **tổng, hiệu, tích, thương**;
- vận dụng quy tắc **đạo hàm của hàm hợp** $[f(u(x))]' = f'(u) \cdot u'(x)$ và giải các bài toán tiếp tuyến liên quan.

</div>

## Bài toán mở đầu

Giả sử bạn cần tính hệ số góc tiếp tuyến của đường cong $y = (x^2 + 1)(x^3 - 4x)$ tại điểm $x_0 = 1$. Nếu ngồi khai triển đa thức bậc $5$ rồi tính giới hạn $\lim_{x \to 1} \dfrac{f(x) - f(1)}{x - 1}$ thì rất dài và dễ sai dấu. Liệu có quy tắc nào cho phép tính đạo hàm của tích $u \cdot v$ trực tiếp từ $u'$ và $v'$ không?

**Câu hỏi:** Đạo hàm của tích $(u \cdot v)'$ có bằng $u' \cdot v'$ không? Nếu thử ngay với $u = x$ và $v = x$, ta thấy $(x \cdot x)' = (x^2)' = 2x$, trong khi $u' \cdot v' = 1 \cdot 1 = 1 \neq 2x$! Vậy quy tắc đúng cho $(u \cdot v)'$ và cho hàm hợp $f(u(x))$ phải như thế nào?

## Trực giác và Khám phá

Để hiểu vì sao $(uv)' = u'v + uv'$ chứ không phải $u'v'$, hãy tưởng tượng một hình chữ nhật có chiều dài $u(t)$ và chiều rộng $v(t)$ cùng đang giãn nở theo thời gian $t$:
- Diện tích hình chữ nhật là $S = u \cdot v$.
- Khi thời gian nhích thêm $\Delta t$, chiều dài tăng thêm $\Delta u$ và chiều rộng tăng thêm $\Delta v$. Phần diện tích tăng thêm gồm $3$ mảnh: dải bên phải ($v \cdot \Delta u$), dải phía trên ($u \cdot \Delta v$), và ô góc nhỏ xíu ($\Delta u \cdot \Delta v$).
- Khi chia cho $\Delta t$ và cho $\Delta t \to 0$, ô góc nhỏ $\dfrac{\Delta u \cdot \Delta v}{\Delta t}$ biến mất về $0$, chỉ còn lại đúng **hai dải**: $u'v + uv'$!

Còn với **quy tắc dây chuyền (đạo hàm hàm hợp)** $[f(u(x))]' = f'(u) \cdot u'(x)$, hãy hình dung hệ thống gồm $2$ bánh răng nối tiếp: khi $x$ quay $1$ vòng thì $u$ quay $u'(x)$ vòng; khi $u$ quay $1$ vòng thì $y = f(u)$ quay $f'(u)$ vòng. Do đó khi $x$ quay $1$ vòng, bánh răng cuối $y$ quay tốc độ bằng **tích hai tỉ số truyền**: $f'(u) \cdot u'(x)$!

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo nhớ nhanh công thức thương $\left(\dfrac{u}{v}\right)'$ và hàm hợp:**
- Với thương $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - u v'}{v^2}$: tử số viết **giống hệt quy tắc tích** nhưng thay dấu cộng thành **dấu trừ** (bắt buộc giữ thứ tự $u'v$ trước, $uv'$ sau!).
- Trường hợp đặc biệt hay dùng: đạo hàm hàm bậc nhất trên bậc nhất $\left(\dfrac{ax + b}{cx + d}\right)' = \dfrac{ad - bc}{(cx + d)^2}$ (tính theo định thức chéo $ad - bc$ chỉ mất $2$ giây!).
- Với hàm hợp: *"Đạo hàm lớp ngoài tại $u$, rồi nhân thêm $u'(x)$."*
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Bảng 1 (Đạo hàm của các hàm số sơ cấp và hàm hợp tương ứng).**

| Hàm sơ cấp | Đạo hàm cơ bản | Hàm hợp $u = u(x)$ |
|---|---|---|
| $C$ ($C$ là hằng số) | $C' = 0$ | — |
| $x^n$ ($n \in \mathbb{N}^*$, hoặc $\alpha \in \mathbb{R}$) | $(x^n)' = n x^{n-1}$ | $(u^n)' = n u^{n-1} \cdot u'$ |
| $\sqrt{x}$ ($x > 0$) | $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ | $(\sqrt{u})' = \dfrac{u'}{2\sqrt{u}}$ ($u > 0$) |
| $\dfrac{1}{x}$ ($x \neq 0$) | $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ | $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$ ($u \neq 0$) |
| $\sin x$ | $(\sin x)' = \cos x$ | $(\sin u)' = u'\cos u$ |
| $\cos x$ | $(\cos x)' = -\sin x$ | $(\cos u)' = -u'\sin u$ |
| $\tan x$ ($\cos x \neq 0$) | $(\tan x)' = \dfrac{1}{\cos^2 x}$ | $(\tan u)' = \dfrac{u'}{\cos^2 u}$ |
| $\cot x$ ($\sin x \neq 0$) | $(\cot x)' = -\dfrac{1}{\sin^2 x}$ | $(\cot u)' = -\dfrac{u'}{\sin^2 u}$ |
| $e^x$ | $(e^x)' = e^x$ | $(e^u)' = u' e^u$ |
| $a^x$ ($0 < a \neq 1$) | $(a^x)' = a^x \ln a$ | $(a^u)' = u' a^u \ln a$ |
| $\ln x$ ($x > 0$) | $(\ln x)' = \dfrac{1}{x}$ | $(\ln u)' = \dfrac{u'}{u}$ ($u > 0$) |
| $\log_a x$ ($x > 0, 0 < a \neq 1$) | $(\log_a x)' = \dfrac{1}{x \ln a}$ | $(\log_a u)' = \dfrac{u'}{u \ln a}$ |

</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Các quy tắc tính đạo hàm).** Giả sử các hàm số $u = u(x)$ và $v = v(x)$ có đạo hàm tại điểm $x$:
- **Tổng, hiệu:** $(u \pm v)' = u' \pm v'$; $\quad (k u)' = k u'$ ($k$ là hằng số).
- **Tích:** $(u \cdot v)' = u'v + u v'$.
- **Thương** (với $v(x) \neq 0$): $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - u v'}{v^2}$.
- **Hàm hợp:** Nếu $y = f(u)$ và $u = u(x)$ đều có đạo hàm thì $[f(u(x))]' = f'(u) \cdot u'(x)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Quên nhân $u'(x)$ khi tính đạo hàm hàm hợp:** Chẳng hạn viết $(\sin 3x)' = \cos 3x$ là **sai**; kết quả đúng phải là $3\cos 3x$. Tương tự $(e^{2x})' = 2e^{2x}$, không phải $e^{2x}$!
2. **Nhầm dấu đạo hàm lượng giác:** $(\cos x)' = -\sin x$ (có dấu **trừ**), còn $(\sin x)' = +\cos x$. Tương tự $(\cot x)' = -\dfrac{1}{\sin^2 x}$ có dấu trừ.
3. **Nhầm công thức $(a^x)'$ với $(x^n)'$:** Với $2^x$ (biến $x$ nằm trên **số mũ**), đạo hàm là $2^x \ln 2$, tuyệt đối **không** được dùng công thức luỹ thừa thành $x \cdot 2^{x-1}$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đạo hàm đa thức, lượng giác và phân thức).** Tính đạo hàm của các hàm số sau:
a) $y = x^3 - 4x^2 + 5x - 7$; $\qquad$ b) $y = \sin(3x + 1)$; $\qquad$ c) $y = \dfrac{2x + 1}{x - 1}$ ($x \neq 1$).

**Lời giải.**
a) $y' = (x^3)' - 4(x^2)' + 5(x)' - (7)' = 3x^2 - 8x + 5$.

b) Áp dụng quy tắc hàm hợp $(\sin u)' = u'\cos u$ với $u = 3x + 1$:

$$y' = (3x + 1)'\cos(3x + 1) = 3\cos(3x + 1).$$

c) Áp dụng quy tắc thương $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - u v'}{v^2}$:

$$y' = \dfrac{(2x + 1)'(x - 1) - (2x + 1)(x - 1)'}{(x - 1)^2} = \dfrac{2(x - 1) - (2x + 1)\cdot 1}{(x - 1)^2} = \dfrac{-3}{(x - 1)^2}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đạo hàm của tích hàm đa thức và hàm mũ).** Tính đạo hàm của hàm số $y = x^2 e^{2x}$.

**Lời giải.** Áp dụng quy tắc tích $(uv)' = u'v + uv'$ với $u = x^2$ và $v = e^{2x}$ (chú ý $(e^{2x})' = 2e^{2x}$):

$$y' = (x^2)' e^{2x} + x^2 (e^{2x})' = 2x e^{2x} + x^2 (2 e^{2x}) = 2x(x + 1)e^{2x}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đạo hàm của hàm logarit hợp).** Tính đạo hàm của hàm số $y = \ln(x^2 + 1)$.

**Lời giải.** Vì $x^2 + 1 > 0$ với mọi $x \in \mathbb{R}$, hàm số xác định trên $\mathbb{R}$. Áp dụng $(\ln u)' = \dfrac{u'}{u}$ với $u = x^2 + 1$:

$$y' = \dfrac{(x^2 + 1)'}{x^2 + 1} = \dfrac{2x}{x^2 + 1}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải quyết Bài toán mở đầu — Tiếp tuyến bằng quy tắc tích).** Viết phương trình tiếp tuyến của đồ thị hàm số $y = (x^2 + 1)(x^3 - 4x)$ tại điểm có hoành độ $x_0 = 1$.

**Lời giải.**
- Tung độ tiếp điểm: $y_0 = (1^2 + 1)(1^3 - 4 \cdot 1) = 2 \cdot (-3) = -6$.
- Tính đạo hàm theo quy tắc tích:

$$y' = (x^2 + 1)'(x^3 - 4x) + (x^2 + 1)(x^3 - 4x)' = 2x(x^3 - 4x) + (x^2 + 1)(3x^2 - 4).$$

- Hệ số góc tiếp tuyến tại $x_0 = 1$:

$$y'(1) = 2(1)(1 - 4) + (1 + 1)(3 - 4) = -6 + (-2) = -8.$$

- Phương trình tiếp tuyến tại $(1; -6)$: $y = -8(x - 1) - 6 \iff y = -8x + 2$.
</div>

## Ứng dụng

Bộ quy tắc tính đạo hàm giúp tự động hoá việc phân tích tốc độ thay đổi trong mọi ngành khoa học:

- **Tài chính và Ngân hàng:** Lãi kép liên tục $A(t) = P e^{rt}$ có đạo hàm $A'(t) = r P e^{rt} = r A(t)$, cho biết tốc độ sinh lời tức thời tỉ lệ thuận với số tiền hiện có.
- **Kĩ thuật âm thanh và Điện tử:** Tín hiệu sóng xoay chiều $u(t) = U_0 \sin(\omega t + \varphi)$ có đạo hàm $u'(t) = \omega U_0 \cos(\omega t + \varphi)$ nhờ quy tắc hàm hợp, dùng để tính dòng điện qua tụ điện $i(t) = C u'(t)$.
- **Khoa học máy tính (Autograd / Backpropagation):** Các thư viện học sâu như PyTorch hay TensorFlow thực chất chỉ tự động áp dụng liên tiếp **quy tắc đạo hàm hàm hợp (chain rule)** trên hàng triệu phép tính ghép nối để huấn luyện mạng nơ-ron!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa sơ đồ quy tắc đạo hàm hàm hợp từ ngoài vào trong]({{ site.baseurl }}/public/images/chapter47/ex_47_02_chain_rule.svg)

**Bài 1.** Tính đạo hàm của các hàm số sau:
a) $y = \dfrac{1}{3}x^3 - \dfrac{5}{2}x^2 + 7x - 2026$; $\qquad$ b) $y = 2^x - 3\ln x + \tan x$.

<details markdown="1">
<summary>Đáp án</summary>

a) $y' = x^2 - 5x + 7$.
b) $y' = 2^x \ln 2 - \dfrac{3}{x} + \dfrac{1}{\cos^2 x}$ (với $x > 0$ và $\cos x \neq 0$).

</details>

**Bài 2.** Tính đạo hàm của các hàm số hợp sau:
a) $y = (2x - 5)^4$; $\qquad$ b) $y = \cos(x^2 + 1)$; $\qquad$ c) $y = e^{-3x}$.

<details markdown="1">
<summary>Đáp án</summary>

a) $y' = 4(2x - 5)^3 \cdot (2x - 5)' = 8(2x - 5)^3$.
b) $y' = -(x^2 + 1)' \sin(x^2 + 1) = -2x\sin(x^2 + 1)$.
c) $y' = (-3x)' e^{-3x} = -3e^{-3x}$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tiếp tuyến song song đường thẳng cho trước]({{ site.baseurl }}/public/images/chapter47/ex_47_02_parallel_tangent.svg)

**Bài 3.** Viết phương trình tiếp tuyến của đồ thị hàm số $y = \dfrac{x - 1}{x + 1}$ biết tiếp tuyến đó song song với đường thẳng $d: y = 2x + 5$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $y' = \dfrac{1 \cdot 1 - (-1) \cdot 1}{(x + 1)^2} = \dfrac{2}{(x + 1)^2}$ ($x \neq -1$).
Vì tiếp tuyến song song với $d: y = 2x + 5$ nên hệ số góc tiếp tuyến bằng $2$:

$$\dfrac{2}{(x_0 + 1)^2} = 2 \iff (x_0 + 1)^2 = 1 \iff x_0 = 0 \text{ hoặc } x_0 = -2.$$

- Với $x_0 = 0 \implies y_0 = -1$: tiếp tuyến là $y = 2(x - 0) - 1 \iff y = 2x - 1$ (khác $d$, nhận).
- Với $x_0 = -2 \implies y_0 = 3$: tiếp tuyến là $y = 2(x + 2) + 3 \iff y = 2x + 7$ (khác $d$, nhận).

</details>

**Bài 4.** Cho hàm số $y = \dfrac{x^2 + 3x + 3}{x + 1}$ ($x \neq -1$). Giải bất phương trình $y' \le 0$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng quy tắc thương:

$$y' = \dfrac{(2x + 3)(x + 1) - (x^2 + 3x + 3) \cdot 1}{(x + 1)^2} = \dfrac{2x^2 + 5x + 3 - x^2 - 3x - 3}{(x + 1)^2} = \dfrac{x^2 + 2x}{(x + 1)^2}.$$

Vì $(x + 1)^2 > 0$ với mọi $x \neq -1$, nên $y' \le 0 \iff x^2 + 2x \le 0$ và $x \neq -1$.
Giải ra $-2 \le x \le 0$ và $x \neq -1$, tức $x \in [-2; -1) \cup (-1; 0]$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng với hàm số $y = \dfrac{e^x}{x}$ ($x \neq 0$), ta luôn có hệ thức:

$$x y' + y = e^x.$$

<details markdown="1">
<summary>Đáp án</summary>

Ta có $y' = \dfrac{(e^x)' x - e^x (x)'}{x^2} = \dfrac{x e^x - e^x}{x^2}$.
Thay vào vế trái:

$$x y' + y = x \cdot \dfrac{x e^x - e^x}{x^2} + \dfrac{e^x}{x} = \dfrac{x e^x - e^x + e^x}{x} = \dfrac{x e^x}{x} = e^x.$$

Điều phải chứng minh. *(Cách khác: từ $xy = e^x$, lấy đạo hàm hai vế theo quy tắc tích ta có ngay $x'y + xy' = y + xy' = e^x$.)*

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Để tính đạo hàm của $y = \dfrac{1}{(x^2 + 1)^3}$, bạn Lan dùng quy tắc thương $\left(\dfrac{u}{v}\right)'$, còn bạn Hùng viết lại thành $y = (x^2 + 1)^{-3}$ rồi dùng công thức $(u^\alpha)' = \alpha u^{\alpha - 1} u'$.
a) Hãy tính thử bằng cả hai cách và đối chiếu kết quả.
b) Theo em, khi tử số chỉ là hằng số (như $\dfrac{5}{(2x - 1)^4}$), cách nào nhanh và ít sai dấu hơn?

<details markdown="1">
<summary>Đáp án</summary>

a)
- **Cách của Lan (quy tắc thương):** $y' = \dfrac{0 \cdot (x^2 + 1)^3 - 1 \cdot 3(x^2 + 1)^2 \cdot 2x}{(x^2 + 1)^6} = \dfrac{-6x}{(x^2 + 1)^4}$.
- **Cách của Hùng (luỹ thừa âm):** $y' = -3(x^2 + 1)^{-4} \cdot (2x) = \dfrac{-6x}{(x^2 + 1)^4}$.
Cả hai cách cho kết quả giống hệt nhau.
b) Khi tử số là hằng số, dùng $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$ hoặc viết dưới dạng luỹ thừa âm $u^{-n}$ giúp rút gọn nhanh hơn và tránh phải viết biểu thức bậc cao ở mẫu rồi mới rút gọn.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Cho hàm số $y = \sin^2 x + \cos^2 x$. Nếu tính đạo hàm từng số hạng theo quy tắc hàm hợp, em nhận được $y'$ bằng bao nhiêu? Kết quả đó giải thích điều gì về hàm số $y = \sin^2 x + \cos^2 x$? Tương tự, em hãy tính đạo hàm của $y = \ln(5x)$ và $y = \ln x$ rồi giải thích vì sao chúng lại có đạo hàm **giống hệt nhau**!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính đạo hàm của hàm số $y = 2x^4 - 3\cos x + e^x$.

<details>
<summary>Đáp án</summary>

$y' = 8x^3 + 3\sin x + e^x$ (chú ý $(\cos x)' = -\sin x$, nên $-3(-\sin x) = +3\sin x$).

</details>

**Bài tập 2 (Thông hiểu).** Tính đạo hàm của $y = x \cdot \ln x$ ($x > 0$).

<details>
<summary>Đáp án</summary>

Áp dụng quy tắc tích: $y' = (x)'\ln x + x(\ln x)' = 1\cdot\ln x + x \cdot \dfrac{1}{x} = \ln x + 1$.

</details>

**Bài tập 3 (Vận dụng).** Tính đạo hàm của hàm hợp $y = \sqrt{x^2 + 4x + 5}$.

<details>
<summary>Đáp án</summary>

$y' = \dfrac{(x^2 + 4x + 5)'}{2\sqrt{x^2 + 4x + 5}} = \dfrac{2x + 4}{2\sqrt{x^2 + 4x + 5}} = \dfrac{x + 2}{\sqrt{x^2 + 4x + 5}}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy tắc cơ bản:** $(u \pm v)' = u' \pm v'$; $\;(uv)' = u'v + uv'$; $\;\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$.
- **Hàm hợp:** $[f(u(x))]' = f'(u) \cdot u'(x)$ — luôn nhớ nhân thêm $u'(x)$!
- Ghi nhớ chính xác dấu trừ trong $(\cos x)' = -\sin x$, $(\cot x)' = -\dfrac{1}{\sin^2 x}$ và $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$.
</div>
