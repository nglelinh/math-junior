---
layout: post
title: "Ứng dụng hình học của tích phân"
chapter: '53'
order: 3
lang: vi
categories:
- chapter53
lesson_type: required
excerpt: "Công thức tính diện tích hình phẳng giới hạn bởi các đường cong, thể tích vật thể theo diện tích thiết diện S(x) và thể tích khối tròn xoay."
---

Hình học cổ điển chỉ cung cấp công thức sẵn cho một số hình quen thuộc như hình tam giác, hình tròn, hình nón hay hình cầu. Nhưng trong thực tế thiết kế công nghiệp — từ diện tích cánh máy bay, mặt cắt thân tàu thủy cho đến thể tích một chiếc bình gốm uốn lượn — các đường biên đều cong phức tạp. Tích phân cho phép ta tính chính xác **diện tích của mọi hình phẳng cong** và **thể tích của mọi vật thể hay khối tròn xoay** chỉ từ phương trình đường biên của chúng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thiết lập và tính **diện tích hình phẳng** giới hạn bởi đồ thị $y = f(x)$, $y = g(x)$ và hai đường thẳng $x = a, x = b$ bằng công thức $S = \int_a^b \lvert f(x) - g(x) \rvert\,dx$;
- tính **thể tích vật thể** khi biết diện tích thiết diện $S(x)$ vuông góc với trục $Ox$: $V = \int_a^b S(x)\,dx$;
- tính **thể tích khối tròn xoay** tạo thành khi quay hình phẳng quanh trục $Ox$: $V = \pi \int_a^b \bigl[f(x)\bigr]^2\,dx$.

</div>

## Bài toán mở đầu

Một nghệ nhân gốm muốn thiết kế một chiếc bình hoa cao $4\text{ dm}$ có mặt cắt dọc theo trục đối xứng tuân theo đường cong $y = \sqrt{x} + 1$ (với $0 \le x \le 4$, đơn vị $\text{dm}$). Khi xoay đường cong này quanh trục $Ox$, chiếc bình hoa hình khối tròn xoay được tạo thành.

Nghệ nhân cần biết chính xác chiếc bình chứa được tối đa bao nhiêu lít nước (tức thể tích bên trong là bao nhiêu $\text{dm}^3$) để ghi thông số lên nhãn sản phẩm. Không có công thức hình nón hay hình trụ nào khớp với đường cong $y = \sqrt{x} + 1$.

**Câu hỏi:** Làm thế nào dùng ý tưởng "cắt lát mỏng" của tích phân để biến một khối tròn xoay uốn lượn bất kỳ thành tổng của vô số đĩa tròn mỏng, từ đó tính ra chính xác thể tích của chiếc bình?

## Trực giác và Khám phá

Mọi công thức ứng dụng hình học của tích phân đều xuất phát từ một nguyên lý duy nhất: **cắt lát mỏng rồi cộng dồn**:

1. **Diện tích hình phẳng giữa hai đường cong $y = f(x)$ và $y = g(x)$:** Tại mỗi hoành độ $x$, một dải chữ nhật đứng siêu mảnh rộng $dx$ sẽ có chiều cao bằng khoảng cách giữa đường nằm trên và đường nằm dưới, tức là $\lvert f(x) - g(x) \rvert$ (luôn không âm!). Cộng dồn tất cả các dải mảnh từ $a$ đến $b$, ta có ngay $S = \int_a^b \lvert f(x) - g(x) \rvert\,dx$.
2. **Thể tích vật thể theo thiết diện $S(x)$:** Tưởng tượng một ổ bánh mì được thái thành vô số lát mỏng vuông góc với trục $Ox$. Mỗi lát tại vị trí $x$ có diện tích mặt cắt là $S(x)$ và độ dày siêu nhỏ $dx$, nên thể tích lát đó là $S(x)\,dx$. Cộng tất cả các lát từ $a$ đến $b$, ta được $V = \int_a^b S(x)\,dx$.
3. **Thể tích khối tròn xoay quanh trục $Ox$:** Khi quay hình phẳng dưới đường $y = f(x)$ quanh trục $Ox$, mỗi lát cắt vuông góc với $Ox$ là một **hình tròn** có bán kính đúng bằng $R = \lvert f(x) \rvert$! Diện tích mặt cắt hình tròn đó là $S(x) = \pi R^2 = \pi \bigl[f(x)\bigr]^2$. Thay vào công thức lát cắt ở trên, ta thu ngay:
   $$V = \pi \int_a^b \bigl[f(x)\bigr]^2\,dx.$$

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5303-integral-geometry.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5303-integral-geometry.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Diện tích hình phẳng).**
1. Diện tích $S$ của hình phẳng giới hạn bởi đồ thị hàm số $y = f(x)$ liên tục trên $[a; b]$, trục hoành ($y = 0$) và hai đường thẳng $x = a, x = b$ là:
   $$S = \int_a^b \lvert f(x) \rvert\,dx.$$
2. Diện tích $S$ của hình phẳng giới hạn bởi đồ thị hai hàm số $y = f(x)$, $y = g(x)$ liên tục trên $[a; b]$ và hai đường thẳng $x = a, x = b$ là:
   $$S = \int_a^b \lvert f(x) - g(x) \rvert\,dx.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Thể tích vật thể và Thể tích khối tròn xoay).**
1. **Thể tích vật thể:** Cắt một vật thể bởi hai mặt phẳng vuông góc với trục $Ox$ tại $x = a$ và $x = b$ ($a < b$). Nếu thiết diện tại $x \in [a; b]$ có diện tích là hàm liên tục $S(x)$, thì thể tích vật thể là:
   $$V = \int_a^b S(x)\,dx.$$
2. **Thể tích khối tròn xoay:** Quay hình phẳng giới hạn bởi đồ thị hàm số $y = f(x)$ liên tục trên $[a; b]$, trục hoành và hai đường thẳng $x = a, x = b$ quanh trục $Ox$, ta thu được khối tròn xoay có thể tích:
   $$V = \pi \int_a^b \bigl[f(x)\bigr]^2\,dx.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Quên dấu trị tuyệt đối khi tính diện tích:** Nếu $f(x)$ và $g(x)$ cắt nhau bên trong $(a; b)$ (chẳng hạn $\sin x$ trên $[0; 2\pi]$), việc bỏ quên dấu $\lvert \cdot \rvert$ sẽ khiến phần dương và phần âm triệt tiêu nhau (ra $0$!). Phải giải $f(x) = g(x)$ tìm mọi giao điểm $c \in (a; b)$, tách cận rồi bỏ trị tuyệt đối trên từng đoạn.
2. **Quên $\pi$ hoặc quên bình phương $[f(x)]^2$ trong khối tròn xoay:** Công thức thể tích tròn xoay quanh $Ox$ luôn là **$\pi \int_a^b [f(x)]^2\,dx$**.
3. **Nhầm công thức thể tích miền giữa hai đường $f(x), g(x)$ cùng phía $Ox$:** Khi quay miền kẹp giữa $y = f(x)$ và $y = g(x)$ (cùng dấu, $\lvert f(x) \rvert \ge \lvert g(x) \rvert$) quanh $Ox$, thể tích là $\pi \int_a^b \bigl\lvert [f(x)]^2 - [g(x)]^2 \bigr\rvert\,dx$ (**hiệu hai bình phương**, không phải $[f(x) - g(x)]^2$!).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Diện tích hình phẳng giới hạn bởi hai đường cong).** Tính diện tích hình phẳng giới hạn bởi parabol $y = x^2$ và đường thẳng $y = 2x$.

**Lời giải.**
- Tìm hoành độ giao điểm của hai đường: $x^2 = 2x \iff x(x - 2) = 0 \iff x = 0$ hoặc $x = 2$.
- Trên đoạn $[0; 2]$, không còn giao điểm nào khác; thử tại $x = 1$: $2(1) = 2 > 1^2 = 1$, nên $2x \ge x^2$ với mọi $x \in [0; 2]$.
- Diện tích hình phẳng là:
  $$S = \int_0^2 \lvert x^2 - 2x \rvert\,dx = \int_0^2 (2x - x^2)\,dx = \left(x^2 - \frac{x^3}{3}\right)\Bigg|_0^2 = 4 - \frac{8}{3} = \frac{4}{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Diện tích có đổi dấu — cần tách cận).** Tính diện tích hình phẳng giới hạn bởi đồ thị $y = x^3 - 4x$, trục hoành và hai đường thẳng $x = -2, x = 2$.

**Lời giải.**
Tìm giao điểm với trục hoành trên $[-2; 2]$: $x^3 - 4x = 0 \iff x(x^2 - 4) = 0 \iff x \in \{-2; 0; 2\}$.
- Trên $[-2; 0]$: thử $x = -1 \implies (-1)^3 - 4(-1) = 3 > 0$, nên $x^3 - 4x \ge 0$.
- Trên $[0; 2]$: thử $x = 1 \implies 1^3 - 4(1) = -3 < 0$, nên $x^3 - 4x \le 0$.

Tách cận tại $x = 0$:

$$\begin{aligned}
S &= \int_{-2}^0 (x^3 - 4x)\,dx + \int_0^2 (4x - x^3)\,dx \\
&= \left(\frac{x^4}{4} - 2x^2\right)\Bigg|_{-2}^0 + \left(2x^2 - \frac{x^4}{4}\right)\Bigg|_0^2 \\
&= \bigl[0 - (4 - 8)\bigr] + \bigl[(8 - 4) - 0\bigr] = 4 + 4 = 8.
\end{aligned}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Thể tích vật thể theo thiết diện $S(x)$).** Tính thể tích của một vật thể nằm giữa hai mặt phẳng $x = 0$ và $x = 3$, biết rằng thiết diện của vật thể bị cắt bởi mặt phẳng vuông góc với trục $Ox$ tại điểm có hoành độ $x$ ($0 \le x \le 3$) là một hình vuông có cạnh bằng $\sqrt{x + 1}$.

**Lời giải.**
Diện tích thiết diện hình vuông tại hoành độ $x$ là:

$$S(x) = (\text{cạnh})^2 = \left(\sqrt{x + 1}\right)^2 = x + 1.$$

Thể tích vật thể cần tìm là:

$$V = \int_0^3 S(x)\,dx = \int_0^3 (x + 1)\,dx = \left(\frac{x^2}{2} + x\right)\Bigg|_0^3 = \frac{9}{2} + 3 = \frac{15}{2} = 7{,}5.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải bài toán bình hoa ở Bài toán mở đầu).** Tính thể tích khối tròn xoay tạo thành khi quay hình phẳng giới hạn bởi $y = \sqrt{x} + 1$, $y = 0$, $x = 0$, $x = 4$ quanh trục $Ox$.

**Lời giải.**
Áp dụng công thức thể tích khối tròn xoay:

$$\begin{aligned}
V &= \pi \int_0^4 \left(\sqrt{x} + 1\right)^2 dx = \pi \int_0^4 \left(x + 2\sqrt{x} + 1\right)dx \\
&= \pi \left(\frac{x^2}{2} + \frac{4}{3}x^{3/2} + x\right)\Bigg|_0^4 \\
&= \pi \left(\frac{16}{2} + \frac{4}{3} \cdot 8 + 4\right) = \pi \left(12 + \frac{32}{3}\right) = \frac{68\pi}{3}\text{ (dm}^3\text{)} \approx 71{,}21\text{ lít}.
\end{aligned}$$
</div>

## Ứng dụng

- **Chứng minh các công thức hình học kinh điển:** Tích phân giúp chứng minh dễ dàng công thức thể tích hình nón $V = \dfrac{1}{3}\pi R^2 h$ (quay đường thẳng $y = \dfrac{R}{h}x$ quanh $Ox$), thể tích hình cầu $V = \dfrac{4}{3}\pi R^3$ và diện tích hình elip $S = \pi a b$.
- **Kỹ thuật cơ khí và Thiết kế sản phẩm (CAD):** Các phần mềm thiết kế $3$D tính khối lượng và thể tích của chai lọ, trục xoay, tua-bin hoặc thân tên lửa bằng cách tích phân các lát cắt thiết diện $S(x)$.
- **Y học (Chẩn đoán hình ảnh CT/MRI):** Máy chụp cắt lớp quét cơ thể theo từng lát cắt mảnh $S(x_i)$ cách đều nhau $\Delta x$. Để ước tính thể tích một khối u hoặc buồng tim, phần mềm y tế cộng tích phân diện tích các lát cắt theo đúng công thức $V = \int_a^b S(x)\,dx$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa diện tích hình phẳng giới hạn bởi hai đường cong]({{ site.baseurl }}/public/images/chapter53/ex_53_03_area_ex_parabola.svg)

**Bài 1.** Tính diện tích hình phẳng giới hạn bởi đồ thị $y = e^x$, trục hoành $y = 0$ và hai đường thẳng $x = 0, x = 2$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $e^x > 0$ với mọi $x$:

$$S = \int_0^2 e^x\,dx = e^x\Big|_0^2 = e^2 - 1.$$

</details>

**Bài 2.** Tính thể tích khối tròn xoay khi quay hình phẳng giới hạn bởi $y = x + 1$, $y = 0$, $x = 0$, $x = 2$ quanh trục $Ox$.

<details markdown="1">
<summary>Đáp án</summary>

$$V = \pi \int_0^2 (x + 1)^2\,dx = \pi \cdot \frac{(x + 1)^3}{3}\Bigg|_0^2 = \pi \left(\frac{27}{3} - \frac{1}{3}\right) = \frac{26\pi}{3}.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa thể tích khối tròn xoay quanh trục Ox]({{ site.baseurl }}/public/images/chapter53/ex_53_03_solid_revolution.svg)

**Bài 3.** Tính diện tích hình phẳng giới hạn bởi hai đường $y = x^2 - 2x$ và $y = x$.

<details markdown="1">
<summary>Đáp án</summary>

Tìm giao điểm: $x^2 - 2x = x \iff x^2 - 3x = 0 \iff x = 0$ hoặc $x = 3$.
Trên $[0; 3]$, $x \ge x^2 - 2x$:

$$S = \int_0^3 \bigl[x - (x^2 - 2x)\bigr]\,dx = \int_0^3 (3x - x^2)\,dx = \left(\frac{3x^2}{2} - \frac{x^3}{3}\right)\Bigg|_0^3 = \frac{27}{2} - 9 = \frac{9}{2}.$$

</details>

**Bài 4.** Một vật thể nằm giữa $x = 0$ và $x = 2$, thiết diện vuông góc với trục $Ox$ tại điểm có hoành độ $x$ là một tam giác đều cạnh $2x$. Tính thể tích của vật thể đó.

<details markdown="1">
<summary>Đáp án</summary>

Diện tích tam giác đều cạnh $a = 2x$ là $S(x) = \dfrac{a^2 \sqrt{3}}{4} = \dfrac{4x^2 \sqrt{3}}{4} = x^2 \sqrt{3}$.
Thể tích:

$$V = \int_0^2 x^2 \sqrt{3}\,dx = \sqrt{3} \cdot \frac{x^3}{3}\Bigg|_0^2 = \frac{8\sqrt{3}}{3}.$$

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho hình phẳng $(H)$ giới hạn bởi hai đường $y = \sqrt{x}$ và $y = x$ trên $[0; 1]$. Tính thể tích khối tròn xoay tạo thành khi quay $(H)$ quanh trục $Ox$.

<details markdown="1">
<summary>Đáp án</summary>

Trên $[0; 1]$, ta có $\sqrt{x} \ge x \ge 0$. Thể tích bằng hiệu thể tích hai khối tròn xoay:

$$V = \pi \int_0^1 \left[(\sqrt{x})^2 - x^2\right]dx = \pi \int_0^1 (x - x^2)\,dx = \pi \left(\frac{x^2}{2} - \frac{x^3}{3}\right)\Bigg|_0^1 = \pi\left(\frac{1}{2} - \frac{1}{3}\right) = \frac{\pi}{6}.$$

</details>

**Bài 6.** Dùng tích phân thể tích khối tròn xoay để chứng minh công thức thể tích hình nón có bán kính đáy $R$ và chiều cao $h$ là $V = \dfrac{1}{3}\pi R^2 h$. *(Gợi ý: quay tam giác giới hạn bởi đường thẳng $y = \dfrac{R}{h}x$, $y = 0$, $x = h$ quanh trục $Ox$.)*

<details markdown="1">
<summary>Đáp án</summary>

$$V = \pi \int_0^h \left(\frac{R}{h}x\right)^2 dx = \pi \frac{R^2}{h^2} \int_0^h x^2\,dx = \pi \frac{R^2}{h^2} \cdot \frac{x^3}{3}\Bigg|_0^h = \pi \frac{R^2}{h^2} \cdot \frac{h^3}{3} = \frac{1}{3}\pi R^2 h.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Cho hình phẳng $(H)$ giới hạn bởi $y = 2x$, $y = x^2$ trên $[0; 2]$. Hai bạn học sinh tính thể tích khi quay $(H)$ quanh trục $Ox$ theo hai công thức khác nhau:
- Bạn An: $V_{\text{An}} = \pi \int_0^2 (2x - x^2)^2\,dx$.
- Bạn Bình: $V_{\text{Bình}} = \pi \int_0^2 \bigl[(2x)^2 - (x^2)^2\bigr]\,dx$.

Hãy điền kết quả tính toán vào bảng dưới đây và giải thích về mặt hình học vì sao chỉ có một công thức đúng:

| Công thức | Biểu thức dưới tích phân | Giá trị thể tích | Đúng hay Sai? |
| :--- | :--- | :--- | :--- |
| Bạn An | $(2x - x^2)^2 = 4x^2 - 4x^3 + x^4$ | $\dots$ | $\dots$ |
| Bạn Bình | $(2x)^2 - (x^2)^2 = 4x^2 - x^4$ | $\dots$ | $\dots$ |

<details markdown="1">
<summary>Đáp án</summary>

- $V_{\text{An}} = \pi\left(\dfrac{4x^3}{3} - x^4 + \dfrac{x^5}{5}\right)\Bigg|_0^2 = \pi\left(\dfrac{32}{3} - 16 + \dfrac{32}{5}\right) = \dfrac{16\pi}{15}$ (**Sai**).
- $V_{\text{Bình}} = \pi\left(\dfrac{4x^3}{3} - \dfrac{x^5}{5}\right)\Bigg|_0^2 = \pi\left(\dfrac{32}{3} - \dfrac{32}{5}\right) = \dfrac{64\pi}{15}$ (**Đúng**).
Về mặt hình học, lát cắt tại $x$ là một **hình vành khuyên** (đĩa lớn bán kính $R = 2x$ khoét bỏ đĩa nhỏ bán kính $r = x^2$), có diện tích $\pi(R^2 - r^2)$, chứ không phải hình tròn có bán kính $R - r$!

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong bài học này ta chỉ xét quay hình phẳng quanh trục hoành $Ox$. Vậy nếu ta lấy hình phẳng giới hạn bởi parabol $y = x^2$, đường thẳng $y = 4$ và trục tung $x = 0$ (nằm ở góc phần tư thứ nhất) rồi đem quay quanh **trục tung $Oy$** thì thể tích thu được bằng bao nhiêu? *(Gợi ý: đổi vai trò của $x$ và $y$, viết $x = \sqrt{y}$ rồi tích phân theo biến $y$ từ $0$ đến $4$!)*

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính diện tích hình phẳng giới hạn bởi đồ thị $y = x^2$, trục hoành $y = 0$ và hai đường thẳng $x = 0, x = 3$.

<details markdown="1">
<summary>Đáp án</summary>

$S = \int_0^3 x^2\,dx = \dfrac{x^3}{3}\Big|_0^3 = 9$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình phẳng giới hạn bởi $y = \sqrt{x}$, $y = 0$, $x = 0$, $x = 4$ quay quanh trục $Ox$. Tính thể tích khối tròn xoay thu được.

<details markdown="1">
<summary>Đáp án</summary>

$V = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx = \pi \cdot \dfrac{x^2}{2}\Big|_0^4 = 8\pi$.

</details>

**Bài tập 3 (Vận dụng).** Dùng tích phân thể tích khối tròn xoay khi quay nửa đường tròn $y = \sqrt{R^2 - x^2}$ ($-R \le x \le R$) quanh trục $Ox$ để chứng minh lại công thức thể tích hình cầu $V = \dfrac{4}{3}\pi R^3$.

<details markdown="1">
<summary>Đáp án</summary>

$V = \pi \int_{-R}^R (R^2 - x^2)\,dx = 2\pi \int_0^R (R^2 - x^2)\,dx = 2\pi \left(R^2 x - \dfrac{x^3}{3}\right)\Bigg|_0^R = 2\pi\left(R^3 - \dfrac{R^3}{3}\right) = \dfrac{4}{3}\pi R^3$!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Diện tích hình phẳng:** $S = \int_a^b \lvert f(x) - g(x) \rvert\,dx$ (nhớ giải $f(x) = g(x)$ để tách cận phá trị tuyệt đối).
- **Thể tích vật thể theo thiết diện $S(x)$:** $V = \int_a^b S(x)\,dx$.
- **Thể tích khối tròn xoay quanh $Ox$:** $V = \pi \int_a^b \bigl[f(x)\bigr]^2\,dx$ (luôn có $\pi$ và bình phương; với miền kẹp giữa hai đường cùng phía $Ox$ thì dùng $\pi \int_a^b \bigl\lvert [f(x)]^2 - [g(x)]^2 \bigr\rvert\,dx$).
</div>
