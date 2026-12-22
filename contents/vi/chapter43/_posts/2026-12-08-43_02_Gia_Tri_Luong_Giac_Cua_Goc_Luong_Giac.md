---
layout: post
title: "Giá trị lượng giác của một góc lượng giác"
chapter: '43'
order: 2
lang: vi
categories:
- chapter43
lesson_type: required
excerpt: "Định nghĩa sin, cos, tan, cot trên đường tròn lượng giác đơn vị, dấu theo 4 góc phần tư, hệ thức cơ bản và các cung liên kết."
---

Trên đường tròn lượng giác bán kính $1$ tâm $O$, hoành độ điểm $M$ chính là $\cos\alpha$ và tung độ điểm $M$ chính là $\sin\alpha$. Chỉ cần nhớ đúng **trục $\cos$ nằm ngang, trục $\sin$ thẳng đứng**, ta suy ra được ngay dấu của bốn giá trị lượng giác ở cả bốn góc phần tư và toàn bộ các công thức giá trị lượng giác của các góc liên quan đặc biệt!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ của một góc lượng giác $\alpha$ trên đường tròn lượng giác và xét dấu theo $4$ góc phần tư;
- vận dụng các **hệ thức lượng giác cơ bản** ($\sin^2\alpha + \cos^2\alpha = 1$, $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$,...);
- ghi nhớ và sử dụng quy tắc các góc liên quan đặc biệt (*cos đối, sin bù, phụ chéo, khác pi tan cot*).

</div>

## Bài toán mở đầu

Ở lớp 10, các em đã biết giá trị lượng giác của các góc từ $0^\circ$ đến $180^\circ$ dựa vào nửa đường tròn đơn vị. Nhưng trong thực tế, cánh tay robot hay bánh xe quay trọn $360^\circ$, thậm chí quay theo chiều âm $-60^\circ$. Làm thế nào để định nghĩa $\sin\alpha$ và $\cos\alpha$ cho **mọi** góc lượng giác $\alpha \in \mathbb{R}$, kể cả góc âm và góc lớn hơn $180^\circ$? Và tại sao biết trước $\sin\alpha = \dfrac{3}{5}$ lại có thể tính ra tới hai giá trị khác nhau của $\cos\alpha$?

**Câu hỏi:** Tọa độ $(x; y)$ của điểm biểu diễn $M$ trên đường tròn lượng giác xác định bốn giá trị $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ như thế nào, và vì sao vị trí góc phần tư lại quyết định dấu của chúng?

## Trực giác và Khám phá

Mở rộng từ nửa đường tròn (lớp 10) sang **cả đường tròn lượng giác** bán kính $R = 1$ (lớp 11) cực kì tự nhiên: với mỗi góc lượng giác $\alpha$, ta tìm điểm $M(x_M; y_M)$ tương ứng trên đường tròn đơn vị.

- **Hoành độ là $\cos$, tung độ là $\sin$:** Đặt $\cos\alpha = x_M$ và $\sin\alpha = y_M$. Vì $M$ luôn nằm trên đường tròn tâm $O(0; 0)$ bán kính $1$, nên:
  - Khoảng cách $OM = 1 \implies x_M^2 + y_M^2 = 1$, đó chính là nguồn gốc của hệ thức $\cos^2\alpha + \sin^2\alpha = 1$!
  - Điểm $M$ không thể vượt ra ngoài hình vuông $[-1; 1] \times [-1; 1]$, nên luôn có $-1 \le \cos\alpha \le 1$ và $-1 \le \sin\alpha \le 1$.
- **Quan sát trực tiếp sự đổi dấu:** Khi điểm $M$ chạy qua $4$ góc phần tư I, II, III, IV, hoành độ ($\cos\alpha$) dương ở bên phải trục tung (I, IV) và âm ở bên trái (II, III); tung độ ($\sin\alpha$) dương ở phía trên trục hoành (I, II) và âm ở phía dưới (III, IV).

Hãy quan sát điểm $M$ quay đều quanh đường tròn đơn vị (hoặc kéo thanh trượt góc $\alpha$) trong hình minh hoạ tương tác dưới đây để thấy hình chiếu màu xanh lá ($\cos\alpha$) và màu đỏ ($\sin\alpha$) đổi dấu qua từng góc phần tư:

{% include interactive-frame.html path="interactives/chapter43/unit-circle.html" title="Minh hoạ: Đường tròn lượng giác" description="Quan sát sin α (trục đứng) và cos α (trục ngang) chạy theo điểm M trên đường tròn đơn vị." height="330px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giá trị lượng giác của góc lượng giác).** Trên đường tròn lượng giác, gọi $M(x_0; y_0)$ là điểm biểu diễn của góc lượng giác có số đo $\alpha$. Khi đó:

- Hoành độ $x_0$ của điểm $M$ gọi là **côsin** của $\alpha$, kí hiệu $\cos\alpha = x_0$.
- Tung độ $y_0$ của điểm $M$ gọi là **sin** của $\alpha$, kí hiệu $\sin\alpha = y_0$.
- Nếu $\cos\alpha \neq 0$ (tức $\alpha \neq \dfrac{\pi}{2} + k\pi$), tỉ số $\dfrac{\sin\alpha}{\cos\alpha}$ gọi là **tang** của $\alpha$, kí hiệu $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$.
- Nếu $\sin\alpha \neq 0$ (tức $\alpha \neq k\pi$), tỉ số $\dfrac{\cos\alpha}{\sin\alpha}$ gọi là **côtang** của $\alpha$, kí hiệu $\cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$.
</div>

Bảng dấu của các giá trị lượng giác theo $4$ góc phần tư:

| Góc phần tư | Miền góc $\alpha$ (trong $[0; 2\pi)$) | $\cos\alpha$ ($x_0$) | $\sin\alpha$ ($y_0$) | $\tan\alpha$ | $\cot\alpha$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **I** | $(0; \dfrac{\pi}{2})$ | $+$ | $+$ | $+$ | $+$ |
| **II** | $(\dfrac{\pi}{2}; \pi)$ | $-$ | $+$ | $-$ | $-$ |
| **III** | $(\pi; \dfrac{3\pi}{2})$ | $-$ | $-$ | $+$ | $+$ |
| **IV** | $(\dfrac{3\pi}{2}; 2\pi)$ | $+$ | $-$ | $-$ | $-$ |

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Các hệ thức lượng giác cơ bản).** Với mọi góc $\alpha$ mà các biểu thức đều có nghĩa, ta có:

1. $\sin^2\alpha + \cos^2\alpha = 1$.
2. $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$ ($\alpha \neq \dfrac{\pi}{2} + k\pi$); $\quad \cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$ ($\alpha \neq k\pi$); $\quad \tan\alpha \cdot \cot\alpha = 1$ ($\alpha \neq \dfrac{k\pi}{2}$).
3. $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$ ($\alpha \neq \dfrac{\pi}{2} + k\pi$); $\quad 1 + \cot^2\alpha = \dfrac{1}{\sin^2\alpha}$ ($\alpha \neq k\pi$).
</div>

<div class="textbook-statement" markdown="1">
**Giá trị lượng giác của các góc liên quan đặc biệt.** Mẹo ghi nhớ: *"Cos đối – Sin bù – Phụ chéo – Khác pi tan cot"*:

- **Hai góc đối nhau ($\alpha$ và $-\alpha$):** $\cos(-\alpha) = \cos\alpha$; $\;\sin(-\alpha) = -\sin\alpha$; $\;\tan(-\alpha) = -\tan\alpha$; $\;\cot(-\alpha) = -\cot\alpha$.
- **Hai góc bù nhau ($\alpha$ và $\pi - \alpha$):** $\sin(\pi - \alpha) = \sin\alpha$; $\;\cos(\pi - \alpha) = -\cos\alpha$; $\;\tan(\pi - \alpha) = -\tan\alpha$; $\;\cot(\pi - \alpha) = -\cot\alpha$.
- **Hai góc hơn kém $\pi$ ($\alpha$ và $\alpha + \pi$):** $\tan(\alpha + \pi) = \tan\alpha$; $\;\cot(\alpha + \pi) = \cot\alpha$; $\;\sin(\alpha + \pi) = -\sin\alpha$; $\;\cos(\alpha + \pi) = -\cos\alpha$.
- **Hai góc phụ nhau ($\alpha$ và $\dfrac{\pi}{2} - \alpha$):** $\sin\left(\dfrac{\pi}{2} - \alpha\right) = \cos\alpha$; $\;\cos\left(\dfrac{\pi}{2} - \alpha\right) = \sin\alpha$; $\;\tan\left(\dfrac{\pi}{2} - \alpha\right) = \cot\alpha$; $\;\cot\left(\dfrac{\pi}{2} - \alpha\right) = \tan\alpha$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Quên chọn dấu khi khai căn:** Từ $\cos^2\alpha = \dfrac{16}{25}$ suy ra $\cos\alpha = \pm\dfrac{4}{5}$. Bắt buộc phải kiểm tra góc phần tư chứa $\alpha$ để chọn dấu `+` hoặc `-`, không được mặc định lấy dấu dương!
- **Nhầm $\tan\left(\dfrac{\pi}{2}\right)$ bằng $0$:** Tại $\alpha = \dfrac{\pi}{2}$, ta có $\cos\dfrac{\pi}{2} = 0$, nên $\tan\dfrac{\pi}{2}$ **không xác định** (chỉ có $\cot\dfrac{\pi}{2} = 0$).
- **Nhầm công thức góc hơn kém $\dfrac{\pi}{2}$ ($\alpha + \dfrac{\pi}{2}$):** Muốn tính $\cos\left(\alpha + \dfrac{\pi}{2}\right)$, hãy biến đổi qua góc phụ rồi dùng góc đối, hoặc nhìn vị trí điểm quay thêm $90^\circ$ trên đường tròn: $\sin\left(\alpha + \dfrac{\pi}{2}\right) = \cos\alpha$, còn $\cos\left(\alpha + \dfrac{\pi}{2}\right) = -\sin\alpha$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính các giá trị lượng giác khi biết một giá trị và góc phần tư).** Cho $\cos\alpha = -\dfrac{5}{13}$ với $\pi < \alpha < \dfrac{3\pi}{2}$. Tính $\sin\alpha$, $\tan\alpha$ và $\cot\alpha$.

- Từ $\sin^2\alpha + \cos^2\alpha = 1$:
  $$\sin^2\alpha = 1 - \left(-\dfrac{5}{13}\right)^2 = 1 - \dfrac{25}{169} = \dfrac{144}{169} \implies \sin\alpha = \pm\dfrac{12}{13}.$$
- Vì $\pi < \alpha < \dfrac{3\pi}{2}$ ($\alpha$ thuộc góc phần tư thứ III), nên $\sin\alpha < 0$. Do đó $\sin\alpha = -\dfrac{12}{13}$.
- Suy ra:
  $$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{-12/13}{-5/13} = \dfrac{12}{5}, \qquad \cot\alpha = \dfrac{1}{\tan\alpha} = \dfrac{5}{12}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$ để tính $\cos\alpha$).** Cho $\tan\alpha = -3$ với $\dfrac{\pi}{2} < \alpha < \pi$. Tính $\cos\alpha$ và $\sin\alpha$.

- Áp dụng hệ thức $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$:
  $$\dfrac{1}{\cos^2\alpha} = 1 + (-3)^2 = 10 \implies \cos^2\alpha = \dfrac{1}{10}.$$
- Vì $\dfrac{\pi}{2} < \alpha < \pi$ (góc phần tư II), nên $\cos\alpha < 0 \implies \cos\alpha = -\dfrac{1}{\sqrt{10}} = -\dfrac{\sqrt{10}}{10}$.
- Suy ra $\sin\alpha = \tan\alpha \cdot \cos\alpha = (-3) \cdot \left(-\dfrac{\sqrt{10}}{10}\right) = \dfrac{3\sqrt{10}}{10}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn biểu thức bằng các góc liên quan đặc biệt).** Tính giá trị biểu thức:

$$A = \cos\left(-\dfrac{\pi}{3}\right) + \sin\dfrac{5\pi}{6} + \tan\dfrac{5\pi}{4}.$$

- $\cos\left(-\dfrac{\pi}{3}\right) = \cos\dfrac{\pi}{3} = \dfrac{1}{2}$ (cos đối).
- $\sin\dfrac{5\pi}{6} = \sin\left(\pi - \dfrac{\pi}{6}\right) = \sin\dfrac{\pi}{6} = \dfrac{1}{2}$ (sin bù).
- $\tan\dfrac{5\pi}{4} = \tan\left(\pi + \dfrac{\pi}{4}\right) = \tan\dfrac{\pi}{4} = 1$ (khác $\pi$ tang bằng nhau).
- Vậy $A = \dfrac{1}{2} + \dfrac{1}{2} + 1 = 2$.
</div>

## Ứng dụng

Trong **đồ họa máy tính và phát triển game 2D**, mọi chuyển động xoay tròn hoặc di chuyển theo hướng góc $\alpha$ đều dùng trực tiếp định nghĩa đường tròn lượng giác:

- **Tính tọa độ nhân vật / camera:** Nếu một vệ tinh bay trên quỹ đạo tròn bán kính $R$ quanh Trái Đất và tại thời điểm $t$ ở góc $\alpha(t)$, tọa độ của vệ tinh là $(R\cos\alpha(t); R\sin\alpha(t))$.
- **Tạo hiệu ứng ánh sáng và bóng đổ:** Cường độ ánh sáng chiếu lên một bề mặt nghiêng góc $\alpha$ tỉ lệ với $\cos\alpha$ (định luật Lambert): khi tia sáng chiếu vuông góc ($\alpha = 0^\circ$), $\cos 0^\circ = 1$ cho độ sáng tối đa; khi tia sáng chiếu là là mặt phẳng ($\alpha = 90^\circ$), $\cos 90^\circ = 0$ nên bề mặt tối dần.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa xác định dấu sin và cos theo góc phần tư trên đường tròn lượng giác]({{ site.baseurl }}/public/images/chapter43/ex_43_02_unit_circle_vals.svg)

**Câu 1.** Tính giá trị đúng của $\sin\dfrac{7\pi}{6}$, $\cos\dfrac{3\pi}{4}$ và $\cot\left(-\dfrac{\pi}{4}\right)$.

<details markdown="1">
<summary>Đáp án</summary>

- $\sin\dfrac{7\pi}{6} = \sin\left(\pi + \dfrac{\pi}{6}\right) = -\sin\dfrac{\pi}{6} = -\dfrac{1}{2}$.
- $\cos\dfrac{3\pi}{4} = \cos\left(\pi - \dfrac{\pi}{4}\right) = -\cos\dfrac{\pi}{4} = -\dfrac{\sqrt{2}}{2}$.
- $\cot\left(-\dfrac{\pi}{4}\right) = -\cot\dfrac{\pi}{4} = -1$.

</details>

**Câu 2.** Cho $\cos\alpha = \dfrac{3}{5}$ và $-\dfrac{\pi}{2} < \alpha < 0$. Tính $\sin\alpha$ và $\tan\alpha$.

<details markdown="1">
<summary>Đáp án</summary>

$\sin^2\alpha = 1 - \dfrac{9}{25} = \dfrac{16}{25}$. Vì $-\dfrac{\pi}{2} < \alpha < 0$ (góc phần tư IV) nên $\sin\alpha < 0 \implies \sin\alpha = -\dfrac{4}{5}$.
Suy ra $\tan\alpha = \dfrac{-4/5}{3/5} = -\dfrac{4}{3}$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa miền giá trị [-1; 1] và điều kiện tồn tại góc lượng giác]({{ site.baseurl }}/public/images/chapter43/ex_43_02_sin_cos_bounds.svg)

**Câu 3.** Có tồn tại góc $\alpha$ nào thỏa mãn đồng thời $\sin\alpha = \dfrac{1}{2}$ và $\cos\alpha = \dfrac{1}{2}$ không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

**Không**, vì $\left(\dfrac{1}{2}\right)^2 + \left(\dfrac{1}{2}\right)^2 = \dfrac{1}{4} + \dfrac{1}{4} = \dfrac{1}{2} \neq 1$, vi phạm hệ thức cơ bản $\sin^2\alpha + \cos^2\alpha = 1$.

</details>

**Câu 4.** Nếu biết $\sin\alpha \cdot \cos\alpha < 0$, điểm biểu diễn của góc $\alpha$ có thể nằm ở những góc phần tư nào?

<details markdown="1">
<summary>Đáp án</summary>

Tích $\sin\alpha \cdot \cos\alpha < 0$ nghĩa là $\sin\alpha$ và $\cos\alpha$ **trái dấu** nhau. Điều này xảy ra ở **góc phần tư thứ II** ($\sin > 0, \cos < 0$) và **góc phần tư thứ IV** ($\sin < 0, \cos > 0$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Cho $\sin\alpha + \cos\alpha = \dfrac{1}{2}$. Tính giá trị của $\sin\alpha \cdot \cos\alpha$ và $\sin^3\alpha + \cos^3\alpha$.

<details markdown="1">
<summary>Đáp án</summary>

Bình phương hai vế của $\sin\alpha + \cos\alpha = \dfrac{1}{2}$:
$$\sin^2\alpha + 2\sin\alpha\cos\alpha + \cos^2\alpha = \dfrac{1}{4} \implies 1 + 2\sin\alpha\cos\alpha = \dfrac{1}{4} \implies \sin\alpha\cos\alpha = -\dfrac{3}{8}.$$
Áp dụng hằng đẳng thức $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$:
$$\sin^3\alpha + \cos^3\alpha = \dfrac{1}{2}\left(1 - \left(-\dfrac{3}{8}\right)\right) = \dfrac{1}{2} \cdot \dfrac{11}{8} = \dfrac{11}{16}.$$

</details>

**Câu 6.** Chứng minh đẳng thức lượng giác sau (với $\sin x \neq 0, \cos x \neq 0$):
$$\dfrac{1 + \tan^2 x}{1 + \cot^2 x} = \tan^2 x.$$

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng $1 + \tan^2 x = \dfrac{1}{\cos^2 x}$ và $1 + \cot^2 x = \dfrac{1}{\sin^2 x}$:
$$\text{VT} = \dfrac{1/\cos^2 x}{1/\sin^2 x} = \dfrac{\sin^2 x}{\cos^2 x} = \tan^2 x = \text{VP}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn An giải bài toán: *"Cho $\sin\alpha = \dfrac{4}{5}$, tính $\cos\alpha$."* Bạn An viết: *"Ta có $\cos\alpha = \sqrt{1 - \sin^2\alpha} = \sqrt{1 - \dfrac{16}{25}} = \dfrac{3}{5}$."* Lời giải của bạn An thiếu sót điều gì?

<details markdown="1">
<summary>Đáp án</summary>

Đề bài **không cho góc phần tư** của $\alpha$, nên từ $\cos^2\alpha = \dfrac{9}{25}$ phải kết luận có **hai** khả năng: $\cos\alpha = \dfrac{3}{5}$ (nếu $\alpha$ ở góc phần tư I) hoặc $\cos\alpha = -\dfrac{3}{5}$ (nếu $\alpha$ ở góc phần tư II). Bạn An đã tự ý bỏ mất trường hợp $\cos\alpha = -\dfrac{3}{5}$.

</details>

**Câu 8.** So sánh hai giá trị $\tan\left(\dfrac{\pi}{2} + \alpha\right)$ và $-\cot\alpha$: chúng có luôn bằng nhau với mọi $\alpha \neq k\pi$ không? Hãy kiểm tra bằng cách viết $\tan = \dfrac{\sin}{\cos}$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\sin\left(\dfrac{\pi}{2} + \alpha\right) = \sin\left(\pi - \left(\dfrac{\pi}{2} + \alpha\right)\right) = \sin\left(\dfrac{\pi}{2} - \alpha\right) = \cos\alpha$, và $\cos\left(\dfrac{\pi}{2} + \alpha\right) = -\sin\alpha$.
Do đó:
$$\tan\left(\dfrac{\pi}{2} + \alpha\right) = \dfrac{\cos\alpha}{-\sin\alpha} = -\cot\alpha \quad (\text{với mọi } \alpha \neq k\pi).$$

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Trên đường tròn lượng giác, ngoài trục $\cos$ (nằm ngang) và trục $\sin$ (thẳng đứng), người ta còn vẽ thêm **trục tang** (tiếp tuyến thẳng đứng tại điểm $A(1; 0)$) và **trục côtang** (tiếp tuyến nằm ngang tại điểm $B(0; 1)$). Hãy giải thích bằng tam giác đồng dạng vì sao giao điểm của tia $OM$ với hai tiếp tuyến đó lại có tọa độ đúng bằng $\tan\alpha$ và $\cot\alpha$!

**Câu 10.** Chứng minh rằng với mọi góc $\alpha$, tổng $\sin\alpha + \cos\alpha$ không thể vượt quá $\sqrt{2}$ (gợi ý: bình phương biểu thức hoặc dùng bất đẳng thức $(\sin\alpha - \cos\alpha)^2 \ge 0$).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $\dfrac{\pi}{2} < \alpha < \pi$ (góc phần tư thứ II). Xác định dấu của $\sin\alpha$, $\cos\alpha$, $\tan\alpha$.

<details>
<summary>Đáp án</summary>

Ở góc phần tư II ($x < 0, y > 0$): $\sin\alpha > 0$, $\cos\alpha < 0$, $\tan\alpha < 0$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\sin\alpha = \dfrac{3}{5}$ và $\dfrac{\pi}{2} < \alpha < \pi$. Tính $\cos\alpha$ và $\tan\alpha$.

<details>
<summary>Đáp án</summary>

$\cos^2\alpha = 1 - \dfrac{9}{25} = \dfrac{16}{25}$. Vì $\dfrac{\pi}{2} < \alpha < \pi$ nên $\cos\alpha < 0 \implies \cos\alpha = -\dfrac{4}{5}$.
Suy ra $\tan\alpha = \dfrac{3/5}{-4/5} = -\dfrac{3}{4}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\tan\alpha = 2$. Tính giá trị biểu thức $P = \dfrac{3\sin\alpha - 2\cos\alpha}{\sin\alpha + 4\cos\alpha}$.

<details>
<summary>Đáp án</summary>

Vì $\tan\alpha = 2$ nên $\cos\alpha \neq 0$. Chia cả tử và mẫu cho $\cos\alpha$:
$P = \dfrac{3\tan\alpha - 2}{\tan\alpha + 4} = \dfrac{3 \cdot 2 - 2}{2 + 4} = \dfrac{4}{6} = \dfrac{2}{3}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Trục $\cos$** nằm ngang ($Ox$); **trục $\sin$** thẳng đứng ($Oy$).
- Luôn xét **góc phần tư** để chọn dấu `+` hay `-` khi khai căn $\cos\alpha = \pm\sqrt{1 - \sin^2\alpha}$.
- Quy tắc góc liên quan đặc biệt: *"Cos đối – Sin bù – Phụ chéo – Khác pi tan cot"*.
</div>
