---
layout: post
title: "Hàm số lượng giác và đồ thị"
chapter: '43'
order: 4
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Tính chẵn lẻ, tính tuần hoàn và đồ thị hình sin của bốn hàm số lượng giác y = sin x, cos x, tan x, cot x."
---

Sóng âm thanh, dòng điện xoay chiều, nhịp thủy triều lên xuống hay dao động của con lắc đồng hồ đều lặp đi lặp lại đều đặn theo thời gian. Những hiện tượng tuần hoàn đó đều được mô tả bằng **hàm số lượng giác** với đường cong hình sin uốn lượn mềm mại.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định **tập xác định**, **tập giá trị**, tính **chẵn – lẻ** và **chu kì tuần hoàn** của $4$ hàm số $y = \sin x$, $y = \cos x$, $y = \tan x$ và $y = \cot x$;
- nhận biết hình dạng đồ thị và các khoảng đồng biến, nghịch biến trên một chu kì;
- giải bài toán tìm giá trị lớn nhất, giá trị nhỏ nhất của hàm số lượng giác dựa vào miền giá trị $-1 \le \sin x, \cos x \le 1$.

</div>

## Bài toán mở đầu

Mực nước tại một cảng biển lên xuống theo chu kì thủy triều được mô hình hóa bởi công thức $h(t) = 1{,}5\sin\left(\dfrac{\pi}{6}t\right) + 3$ (mét), với $t$ là thời gian tính bằng giờ kể từ $0$ giờ. Quan sát đồ thị mực nước qua nhiều ngày, người ta thấy hình dạng đường cong lặp lại y hệt nhau sau mỗi $12$ giờ, đồng thời mực nước luôn dao động giữa hai ngưỡng cố định là $1{,}5\text{ m}$ và $4{,}5\text{ m}$.

**Câu hỏi:** Những tính chất toán học nào của hàm số $y = \sin x$ tạo nên sự lặp lại đều đặn và giới hạn dao động này, và $4$ hàm số lượng giác cơ bản khác nhau ra sao về tập xác định, tính chẵn lẻ và chu kì?

## Trực giác và Khám phá

Để hình dung đồ thị của hàm số $y = \sin x$ và $y = \cos x$, hãy tưởng tượng điểm $M$ chạy đều trên đường tròn đơn vị theo thời gian $x$:
- Nếu bạn ghi lại **độ cao** ($y_M = \sin x$) của điểm $M$ theo thời gian trên một dải băng giấy trôi ngang, đầu bút sẽ vẽ nên một **đường sóng hình sin** mượt mà dao động từ $-1$ đến $1$.
- Sau mỗi vòng quay trọn vẹn $2\pi$, điểm $M$ quay lại đúng vị trí cũ, nên đường sóng bắt đầu lặp lại y nguyên — đó gọi là **tính tuần hoàn với chu kì $2\pi$**.
- Vì $\cos x = \sin\left(x + \dfrac{\pi}{2}\right)$, đồ thị hàm $y = \cos x$ thực chất chỉ là đường sóng $\sin x$ **trượt sang trái** một đoạn $\dfrac{\pi}{2}$!
- Còn với $y = \tan x = \dfrac{\sin x}{\cos x}$ và $y = \cot x = \dfrac{\cos x}{\sin x}$, mỗi khi mẫu số bằng $0$, đồ thị bị ngắt quãng và dựng đứng sát các **đường tiệm cận đứng**, lặp lại sau mỗi nửa vòng tròn (chu kì $\pi$).

Hãy thay đổi biên độ $A$, tần số góc $\omega$ và pha ban đầu $\varphi$ trong hình minh hoạ tương tác dưới đây để quan sát sóng điều hoà $y = A\sin(\omega x + \varphi)$ chạy mượt mà và thấy chu kì $T = \dfrac{2\pi}{\omega}$ cùng biên độ $[-A; A]$ thay đổi theo:

{% include interactive-frame.html path="interactives/chapter43/sinusoid-sliders.html" title="Minh hoạ: Đồ thị sóng điều hoà" description="Điều chỉnh biên độ A, tần số ω, pha φ để xem đồ thị sóng sin chuyển động." height="310px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm số tuần hoàn và tính chẵn – lẻ).**

- Hàm số $y = f(x)$ có tập xác định $D$ gọi là **hàm số tuần hoàn** nếu tồn tại số $T \neq 0$ sao cho với mọi $x \in D$, ta có $x \pm T \in D$ và $f(x + T) = f(x)$. Số dương $T$ nhỏ nhất (nếu có) thỏa mãn tính chất trên gọi là **chu kì** của hàm số.
- Với tập xác định $D$ đối xứng ($x \in D \implies -x \in D$): hàm số là **chẵn** nếu $f(-x) = f(x)$ (đồ thị đối xứng qua trục $Oy$), và là **lẻ** nếu $f(-x) = -f(x)$ (đồ thị đối xứng qua gốc tọa độ $O$).
</div>

<div class="textbook-statement" markdown="1">
**Bảng tổng hợp tính chất của bốn hàm số lượng giác cơ bản ($k \in \mathbb{Z}$).**

| Hàm số | Tập xác định | Tập giá trị | Chẵn / Lẻ | Chu kì |
| :--- | :--- | :--- | :--- | :--- |
| $y = \sin x$ | $\mathbb{R}$ | $[-1; 1]$ | **Lẻ** | $2\pi$ |
| $y = \cos x$ | $\mathbb{R}$ | $[-1; 1]$ | **Chẵn** | $2\pi$ |
| $y = \tan x$ | $\mathbb{R} \setminus \left\{\dfrac{\pi}{2} + k\pi\right\}$ | $\mathbb{R}$ | **Lẻ** | $\pi$ |
| $y = \cot x$ | $\mathbb{R} \setminus \{k\pi\}$ | $\mathbb{R}$ | **Lẻ** | $\pi$ |

</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Sự biến thiên trên một chu kì).**

- Hàm số $y = \sin x$ **đồng biến** trên mỗi khoảng $\left(-\dfrac{\pi}{2} + k2\pi; \dfrac{\pi}{2} + k2\pi\right)$ và **nghịch biến** trên mỗi khoảng $\left(\dfrac{\pi}{2} + k2\pi; \dfrac{3\pi}{2} + k2\pi\right)$.
- Hàm số $y = \cos x$ **nghịch biến** trên mỗi khoảng $(k2\pi; \pi + k2\pi)$ và **đồng biến** trên mỗi khoảng $(\pi + k2\pi; 2\pi + k2\pi)$.
- Hàm số $y = \tan x$ luôn **đồng biến** trên mỗi khoảng $\left(-\dfrac{\pi}{2} + k\pi; \dfrac{\pi}{2} + k\pi\right)$.
- Hàm số $y = \cot x$ luôn **nghịch biến** trên mỗi khoảng $(k\pi; \pi + k\pi)$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Nhầm chu kì của $\sin(\omega x)$ và $\cos(\omega x)$:** Hàm $y = \sin(\omega x + \varphi)$ ($\omega \neq 0$) có chu kì là $T = \dfrac{2\pi}{\lvert \omega \rvert}$ (chia cho $\lvert \omega \rvert$, không phải nhân!). Tương tự, $y = \tan(\omega x + \varphi)$ có chu kì $T = \dfrac{\pi}{\lvert \omega \rvert}$.
- **Kết luận sai cực trị khi điều kiện đạt dấu "=" không xảy ra:** Với $y = \sin^2 x - 4\sin x + 1$, đặt $t = \sin x \in [-1; 1]$, không được lấy đỉnh parabol $t = 2$ vì $2 \notin [-1; 1]$!
- **Quên kiểm tra tính đối xứng của tập xác định khi xét chẵn – lẻ:** Muốn xét chẵn – lẻ, điều kiện đầu tiên là $\forall x \in D \implies -x \in D$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm tập xác định của hàm số lượng giác).** Tìm tập xác định của các hàm số sau:
a) $y = \dfrac{1 + \sin x}{\cos x}$; \qquad b) $y = \tan\left(2x - \dfrac{\pi}{4}\right)$.

- **Câu a:** Hàm số xác định khi $\cos x \neq 0 \iff x \neq \dfrac{\pi}{2} + k\pi$ ($k \in \mathbb{Z}$).
  Vậy tập xác định là $D = \mathbb{R} \setminus \left\{\dfrac{\pi}{2} + k\pi \mid k \in \mathbb{Z}\right\}$.
- **Câu b:** Hàm tang xác định khi góc khác $\dfrac{\pi}{2} + k\pi$:
  $$2x - \dfrac{\pi}{4} \neq \dfrac{\pi}{2} + k\pi \iff 2x \neq \dfrac{3\pi}{4} + k\pi \iff x \neq \dfrac{3\pi}{8} + \dfrac{k\pi}{2} \quad (k \in \mathbb{Z}).$$
  Vậy tập xác định là $D = \mathbb{R} \setminus \left\{\dfrac{3\pi}{8} + \dfrac{k\pi}{2} \mid k \in \mathbb{Z}\right\}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm giá trị lớn nhất và nhỏ nhất bằng miền giá trị).** Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = 3\sin 2x + 5$.

- Vì $-1 \le \sin 2x \le 1$ với mọi $x \in \mathbb{R}$, nhân cả ba vế với $3$ rồi cộng $5$:
  $$-3 + 5 \le 3\sin 2x + 5 \le 3 + 5 \implies 2 \le y \le 8.$$
- Vậy $y_{\max} = 8$ (đạt được khi $\sin 2x = 1 \iff x = \dfrac{\pi}{4} + k\pi$) và $y_{\min} = 2$ (đạt được khi $\sin 2x = -1 \iff x = -\dfrac{\pi}{4} + k\pi$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm GTLN, GTNN bằng cách đặt ẩn phụ).** Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \cos^2 x + 2\cos x - 1$.

- Đặt $t = \cos x$. Vì $x \in \mathbb{R}$ nên $t \in [-1; 1]$. Hàm số trở thành $f(t) = t^2 + 2t - 1$ trên đoạn $[-1; 1]$.
- Hoành độ đỉnh của parabol là $t_0 = -\dfrac{b}{2a} = -\dfrac{2}{2} = -1 \in [-1; 1]$. Vì hệ số $a = 1 > 0$, hàm số đồng biến trên $[-1; 1]$:
  - $f(-1) = (-1)^2 + 2(-1) - 1 = -2$.
  - $f(1) = 1^2 + 2(1) - 1 = 2$.
- Vậy $y_{\min} = -2$ (khi $\cos x = -1$) và $y_{\max} = 2$ (khi $\cos x = 1$).
</div>

## Ứng dụng

Hàm số dạng $y = A\sin(\omega t + \varphi) + d$ là mô hình chuẩn cho mọi **dao động điều hòa và chu kì tự nhiên**:

- **Quay lại bài toán thủy triều mở đầu:** Với $h(t) = 1{,}5\sin\left(\dfrac{\pi}{6}t\right) + 3$:
  - Chu kì lặp lại của thủy triều là $T = \dfrac{2\pi}{\pi/6} = 12$ giờ.
  - Vì $-1 \le \sin\left(\dfrac{\pi}{6}t\right) \le 1$, mực nước đạt đỉnh cao nhất $h_{\max} = 1{,}5(1) + 3 = 4{,}5\text{ m}$ (triều cường) và xuống thấp nhất $h_{\min} = 1{,}5(-1) + 3 = 1{,}5\text{ m}$ (triều kiệt).
- **Nhiệt độ trung bình theo tháng hoặc vòng quay bánh xe Ferris:** Mọi đại lượng biến thiên tuần hoàn theo mùa trong năm (chu kì $12$ tháng) hoặc độ cao cabin vòng đu quay đều được xấp xỉ cực tốt bằng hàm $\sin$ hoặc $\cos$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tập xác định hàm cot(x + π/3) và các đường tiệm cận đứng]({{ site.baseurl }}/public/images/chapter43/ex_43_04_cot_domain.svg)

**Câu 1.** Tìm tập xác định của hàm số $y = \sqrt{1 - \cos x}$ và hàm số $y = \cot\left(x + \dfrac{\pi}{3}\right)$.

<details markdown="1">
<summary>Đáp án</summary>

- Với $y = \sqrt{1 - \cos x}$: vì $\cos x \le 1$ với mọi $x \in \mathbb{R}$ nên $1 - \cos x \ge 0$ luôn đúng. Tập xác định là **$D = \mathbb{R}$**.
- Với $y = \cot\left(x + \dfrac{\pi}{3}\right)$: điều kiện $\sin\left(x + \dfrac{\pi}{3}\right) \neq 0 \iff x + \dfrac{\pi}{3} \neq k\pi \iff x \neq -\dfrac{\pi}{3} + k\pi$ ($k \in \mathbb{Z}$). Tập xác định $D = \mathbb{R} \setminus \left\{-\dfrac{\pi}{3} + k\pi \mid k \in \mathbb{Z}\right\}$.

</details>

**Câu 2.** Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = 4 - 2\cos 3x$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $-1 \le \cos 3x \le 1 \implies -2 \le -2\cos 3x \le 2 \implies 2 \le 4 - 2\cos 3x \le 6$.
Vậy $y_{\max} = 6$ (khi $\cos 3x = -1$) và $y_{\min} = 2$ (khi $\cos 3x = 1$).

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa đồ thị hàm y = 4 - 2cos(3x) dao động trong [2; 6]]({{ site.baseurl }}/public/images/chapter43/ex_43_04_cos_wave_minmax.svg)

**Câu 3.** Xác định tính chẵn – lẻ của các hàm số sau:
a) $y = \sin x + \tan x$; \qquad b) $y = \cos 2x + x^2$.

<details markdown="1">
<summary>Đáp án</summary>

Cả hai hàm đều có tập xác định đối xứng.
- a) $f(-x) = \sin(-x) + \tan(-x) = -\sin x - \tan x = -f(x) \implies$ **hàm số lẻ**.
- b) $g(-x) = \cos(-2x) + (-x)^2 = \cos 2x + x^2 = g(x) \implies$ **hàm số chẵn**.

</details>

**Câu 4.** Tìm chu kì tuần hoàn của hai hàm số $y = \sin(4x)$ và $y = \tan\left(\dfrac{x}{2}\right)$.

<details markdown="1">
<summary>Đáp án</summary>

- $y = \sin(4x)$ có chu kì $T_1 = \dfrac{2\pi}{4} = \dfrac{\pi}{2}$.
- $y = \tan\left(\dfrac{x}{2}\right)$ có chu kì $T_2 = \dfrac{\pi}{1/2} = 2\pi$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Tìm giá trị lớn nhất và nhỏ nhất của hàm số $y = \sqrt{3}\sin x - \cos x + 2$.

<details markdown="1">
<summary>Đáp án</summary>

Biến đổi $\sqrt{3}\sin x - \cos x = 2\left(\dfrac{\sqrt{3}}{2}\sin x - \dfrac{1}{2}\cos x\right) = 2\sin\left(x - \dfrac{\pi}{6}\right)$.
Do đó $y = 2\sin\left(x - \dfrac{\pi}{6}\right) + 2$.
Vì $-1 \le \sin\left(x - \dfrac{\pi}{6}\right) \le 1$, suy ra $0 \le y \le 4$. Vậy $y_{\max} = 4$ và $y_{\min} = 0$.

</details>

**Câu 6.** Dựa vào đồ thị hoặc tính chất hàm số $y = \cos x$, hãy so sánh $\cos\dfrac{\pi}{5}$ và $\cos\dfrac{2\pi}{5}$; sau đó so sánh $\sin\dfrac{3\pi}{5}$ và $\sin\dfrac{4\pi}{5}$.

<details markdown="1">
<summary>Đáp án</summary>

- Trên khoảng $(0; \pi)$, hàm $y = \cos x$ **nghịch biến**. Vì $0 < \dfrac{\pi}{5} < \dfrac{2\pi}{5} < \pi$ nên $\cos\dfrac{\pi}{5} > \cos\dfrac{2\pi}{5}$.
- Trên khoảng $\left(\dfrac{\pi}{2}; \dfrac{3\pi}{2}\right)$, hàm $y = \sin x$ **nghịch biến**. Vì $\dfrac{\pi}{2} < \dfrac{3\pi}{5} < \dfrac{4\pi}{5} < \dfrac{3\pi}{2}$ nên $\sin\dfrac{3\pi}{5} > \sin\dfrac{4\pi}{5}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn An khẳng định: *"Hàm số $y = \sin x + \cos x$ không phải hàm chẵn cũng không phải hàm lẻ, nhưng vẫn là hàm số tuần hoàn với chu kì $2\pi$."* Nhận xét của bạn An có đúng không? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét của bạn An **hoàn toàn đúng**:
- Thử $x = \dfrac{\pi}{2}$: $f\left(\dfrac{\pi}{2}\right) = 1$, $f\left(-\dfrac{\pi}{2}\right) = -1$ (nên không chẵn). Thử $x = 0$: $f(0) = 1 \neq 0$ (nên không lẻ).
- Mặt khác, $f(x + 2\pi) = \sin(x + 2\pi) + \cos(x + 2\pi) = \sin x + \cos x = f(x)$, và vì $f(x) = \sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right)$ nên chu kì nhỏ nhất chính là $2\pi$.

</details>

**Câu 8.** Tại sao đồ thị của hàm số $y = \sin x$ và $y = \cos x$ là những đường sóng liên tục không bị đứt đoạn, còn đồ thị của $y = \tan x$ và $y = \cot x$ lại bị chia thành từng nhánh rời nhau?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\sin x$ và $\cos x$ xác định với **mọi** $x \in \mathbb{R}$, nên đồ thị liền mạch trên toàn trục số. Ngược lại, $\tan x = \dfrac{\sin x}{\cos x}$ không xác định tại các điểm $\cos x = 0$ ($x = \dfrac{\pi}{2} + k\pi$) và $\cot x = \dfrac{\cos x}{\sin x}$ không xác định tại $\sin x = 0$ ($x = k\pi$); tại các điểm này, đồ thị có tiệm cận đứng chia hàm số thành vô số nhánh rời nhau.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Dùng thanh trượt ở phần minh họa tương tác phía trên: điều chỉnh để vẽ đồng thời hoặc lần lượt hai sóng có tần số khác nhau, rồi thử tìm hiểu xem tổng của hai hàm tuần hoàn $f(x) = \sin(2x) + \cos(3x)$ có còn tuần hoàn không, và nếu có thì chu kì chung nhỏ nhất là bao nhiêu?

**Câu 10.** Theo định lí Fourier trong toán học và xử lí tín hiệu, **mọi** tín hiệu tuần hoàn phức tạp (như sóng vuông trong mạch điện tử hay âm thanh nhạc cụ) đều có thể phân tích thành tổng của các sóng hình sin có tần số $\omega, 2\omega, 3\omega, \dots$! Hãy thử phác thảo hình dạng của tổng $y = \sin x + \dfrac{1}{3}\sin 3x + \dfrac{1}{5}\sin 5x$ bằng công cụ vẽ đồ thị để xem nó giống hình dạng gì!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm tập xác định của hàm số $y = \dfrac{1}{\sin x - 1}$.

<details>
<summary>Đáp án</summary>

Điều kiện $\sin x \neq 1 \iff x \neq \dfrac{\pi}{2} + k2\pi$ ($k \in \mathbb{Z}$).

</details>

**Bài tập 2 (Thông hiểu).** Hàm số $y = x \cdot \cos x$ là hàm số chẵn hay hàm số lẻ?

<details>
<summary>Đáp án</summary>

$f(-x) = (-x)\cos(-x) = -x\cos x = -f(x)$, nên đây là **hàm số lẻ**.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị lớn nhất và nhỏ nhất của $y = 2\cos^2 x - 1$ trên $\mathbb{R}$.

<details>
<summary>Đáp án</summary>

Vì $0 \le \cos^2 x \le 1$ nên $-1 \le 2\cos^2 x - 1 \le 1$ (hoặc nhận ra $2\cos^2 x - 1 = \cos 2x \in [-1; 1]$). Vậy $y_{\max} = 1$, $y_{\min} = -1$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chỉ có **$y = \cos x$ là hàm chẵn** (đồ thị đối xứng qua $Oy$), ba hàm còn lại ($y = \sin x, \tan x, \cot x$) đều là **hàm lẻ**.
- $\sin x, \cos x$ tuần hoàn chu kì $2\pi$ và luôn bị chặn trong $[-1; 1]$; $\tan x, \cot x$ tuần hoàn chu kì $\pi$ và có tập giá trị là $\mathbb{R}$.
</div>
