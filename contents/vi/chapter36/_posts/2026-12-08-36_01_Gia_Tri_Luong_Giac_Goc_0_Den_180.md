---
layout: post
title: "Giá trị lượng giác của một góc từ 0° đến 180°"
chapter: '36'
order: 1
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Mở rộng định nghĩa sin, cos, tan, cot cho góc tù trên nửa đường tròn đơn vị và tính chất hai góc bù nhau."
---

Ở lớp 9 ta chỉ mới tính $\sin, \cos$ cho góc nhọn trong tam giác vuông ($0^\circ < \alpha < 90^\circ$). Nhưng một tam giác thường hoàn toàn có thể có góc tù như $120^\circ$ hoặc $150^\circ$! Đặt góc đó lên **nửa đường tròn đơn vị**, ta mở rộng được ngay giá trị lượng giác cho mọi góc từ $0^\circ$ đến $180^\circ$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ theo toạ độ điểm $M(x_0; y_0)$ trên nửa đường tròn đơn vị;
- xác định dấu của giá trị lượng giác góc nhọn, góc vuông và góc tù ($\sin\alpha > 0$, còn $\cos\alpha, \tan\alpha, \cot\alpha < 0$ khi $\alpha$ tù);
- áp dụng tính chất **hai góc bù nhau** ($\alpha$ và $180^\circ - \alpha$) cùng các hệ thức lượng giác cơ bản.

</div>

## Bài toán mở đầu

Một cánh tay robot công nghiệp dài $1\text{ m}$ gắn tại gốc toạ độ $O$ trên mặt phẳng làm việc. Ban đầu cánh tay nằm dọc theo tia $Ox$, sau đó quay ngược chiều kim đồng hồ một góc $\alpha = 120^\circ$.

Ở lớp 9, khi $\alpha$ là góc nhọn (chẳng hạn $30^\circ$ hoặc $60^\circ$), ta dễ dàng vẽ một tam giác vuông có cạnh huyền bằng $1$ để tìm toạ độ đầu cánh tay là $(\cos\alpha;\; \sin\alpha)$. Thế nhưng không thể có một tam giác vuông nào chứa góc $120^\circ$! Vậy đầu cánh tay robot lúc này nằm ở toạ độ nào, và làm sao mở rộng khái niệm $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ cho cả góc vuông ($90^\circ$), góc bẹt ($180^\circ$) và góc tù?

**Câu hỏi:** Nếu thay tỉ số cạnh trong tam giác vuông bằng **toạ độ của điểm trên nửa đường tròn đơn vị**, ta thu được quy tắc nào cho dấu và giá trị lượng giác của hai góc bù nhau?

## Trực giác và Khám phá

Trên mặt phẳng toạ độ $Oxy$, vẽ **nửa đường tròn đơn vị** tâm $O$, bán kính $R = 1$, nằm phía trên trục hoành ($y \ge 0$). Với mỗi góc $\alpha$ từ $0^\circ$ đến $180^\circ$, tia tạo với chiều dương trục $Ox$ góc $\alpha$ cắt nửa đường tròn tại duy nhất một điểm $M(x_0; y_0)$.

- **Khi $\alpha$ nhọn ($0^\circ < \alpha < 90^\circ$):** Điểm $M$ nằm ở góc phần tư thứ I ($x_0 > 0, y_0 > 0$). Hạ $MH \perp Ox$, tam giác vuông $OHM$ có cạnh huyền $OM = 1$, cạnh đối $MH = y_0$, cạnh kề $OH = x_0$. Vậy $\sin\alpha = \dfrac{y_0}{1} = y_0$ và $\cos\alpha = \dfrac{x_0}{1} = x_0$ — khớp hoàn toàn với kiến thức lớp 9!
- **Khi $\alpha$ tù ($90^\circ < \alpha < 180^\circ$):** Điểm $M$ bước sang góc phần tư thứ II. Vì nửa đường tròn vẫn nằm phía trên trục $Ox$, tung độ $y_0 = \sin\alpha$ **vẫn dương**. Nhưng $M$ nằm bên trái trục $Oy$, nên hoành độ $x_0 = \cos\alpha$ **trở nên âm**! Kéo theo tỉ số $\tan\alpha = \dfrac{y_0}{x_0}$ và $\cot\alpha = \dfrac{x_0}{y_0}$ cũng mang dấu âm.
- **Đối xứng hai góc bù nhau:** Hai điểm ứng với góc $\alpha$ và góc bù $180^\circ - \alpha$ đối xứng nhau qua trục tung $Oy$. Do đó chúng có **cùng tung độ** ($\sin(180^\circ - \alpha) = \sin\alpha$) và **hoành độ đối nhau** ($\cos(180^\circ - \alpha) = -\cos\alpha$).

Bảng giá trị lượng giác của các góc đặc biệt từ $0^\circ$ đến $180^\circ$ (kí hiệu $\text{KXĐ}$ là *không xác định*):

| $\alpha$ | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $180^\circ$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\sin\alpha$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |
| $\cos\alpha$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ | $-\dfrac{1}{2}$ | $-\dfrac{\sqrt{2}}{2}$ | $-\dfrac{\sqrt{3}}{2}$ | $-1$ |
| $\tan\alpha$ | $0$ | $\dfrac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | $\text{KXĐ}$ | $-\sqrt{3}$ | $-1$ | $-\dfrac{\sqrt{3}}{3}$ | $0$ |
| $\cot\alpha$ | $\text{KXĐ}$ | $\sqrt{3}$ | $1$ | $\dfrac{\sqrt{3}}{3}$ | $0$ | $-\dfrac{\sqrt{3}}{3}$ | $-1$ | $-\sqrt{3}$ | $\text{KXĐ}$ |

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giá trị lượng giác trên nửa đường tròn đơn vị).** Trên mặt phẳng toạ độ $Oxy$, xét **nửa đường tròn đơn vị** (tâm $O$, bán kính $R = 1$, $y \ge 0$). Với mỗi góc $\alpha$ ($0^\circ \le \alpha \le 180^\circ$), gọi $M(x_0; y_0)$ là điểm trên nửa đường tròn sao cho $\widehat{xOM} = \alpha$. Khi đó:

$$\sin\alpha = y_0, \qquad \cos\alpha = x_0, \qquad \tan\alpha = \dfrac{y_0}{x_0}\; (\alpha \neq 90^\circ), \qquad \cot\alpha = \dfrac{x_0}{y_0}\; (\alpha \neq 0^\circ, 180^\circ).$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter36/36_01_nua_duong_tron_don_vi.svg' | relative_url }}" alt="Nửa đường tròn đơn vị xác định sin và cos" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Hai góc bù nhau).** Với mọi góc $\alpha$ ($0^\circ \le \alpha \le 180^\circ$):

$$\sin(180^\circ - \alpha) = \sin\alpha, \qquad \cos(180^\circ - \alpha) = -\cos\alpha,$$

$$\tan(180^\circ - \alpha) = -\tan\alpha\; (\alpha \neq 90^\circ), \qquad \cot(180^\circ - \alpha) = -\cot\alpha\; (\alpha \neq 0^\circ, 180^\circ).$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Các hệ thức lượng giác cơ bản).** Với mọi góc $\alpha \in [0^\circ; 180^\circ]$ (khi các giá trị đều xác định):
1. $\sin^2\alpha + \cos^2\alpha = 1$;
2. $\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$, $\;\cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$, $\;\tan\alpha \cdot \cot\alpha = 1$;
3. $1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$, $\;1 + \cot^2\alpha = \dfrac{1}{\sin^2\alpha}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Quên xét dấu khi lấy căn:** Từ $\sin^2\alpha + \cos^2\alpha = 1$, nếu biết $\sin\alpha = \dfrac{3}{5}$ thì $\cos\alpha = \pm\dfrac{4}{5}$. Cần căn cứ vào góc $\alpha$ nhọn ($\cos\alpha > 0$) hay tù ($\cos\alpha < 0$) để chọn dấu!
2. **Dùng sai giá trị không xác định:** $\tan 90^\circ$, $\cot 0^\circ$ và $\cot 180^\circ$ **không tồn tại** vì mẫu số tương ứng bằng $0$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính giá trị lượng giác góc tù đặc biệt).** Tính $\sin 150^\circ$, $\cos 120^\circ$, $\tan 135^\circ$, $\cot 150^\circ$.

*Lời giải.*
Áp dụng tính chất hai góc bù nhau:
- $\sin 150^\circ = \sin(180^\circ - 30^\circ) = \sin 30^\circ = \dfrac{1}{2}$.
- $\cos 120^\circ = \cos(180^\circ - 60^\circ) = -\cos 60^\circ = -\dfrac{1}{2}$.
- $\tan 135^\circ = \tan(180^\circ - 45^\circ) = -\tan 45^\circ = -1$.
- $\cot 150^\circ = \cot(180^\circ - 30^\circ) = -\cot 30^\circ = -\sqrt{3}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính các giá trị lượng giác còn lại).** Cho $\sin\alpha = \dfrac{5}{13}$ với $90^\circ < \alpha < 180^\circ$. Tính $\cos\alpha, \tan\alpha, \cot\alpha$.

*Lời giải.*
Từ $\sin^2\alpha + \cos^2\alpha = 1 \implies \cos^2\alpha = 1 - \left(\dfrac{5}{13}\right)^2 = 1 - \dfrac{25}{169} = \dfrac{144}{169}$.
Vì $90^\circ < \alpha < 180^\circ$ ($\alpha$ là góc tù) nên $\cos\alpha < 0$, suy ra $\cos\alpha = -\dfrac{12}{13}$.

Từ đó tính được:

$$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{5/13}{-12/13} = -\dfrac{5}{12}, \qquad \cot\alpha = \dfrac{1}{\tan\alpha} = -\dfrac{12}{5}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính giá trị biểu thức lượng giác đồng bậc).** Cho $\tan\alpha = -2$ ($0^\circ < \alpha < 180^\circ$). Tính giá trị biểu thức:

$$P = \dfrac{2\sin\alpha + 3\cos\alpha}{\sin\alpha - 2\cos\alpha}.$$

*Lời giải.*
Vì $\tan\alpha = -2$ xác định nên $\cos\alpha \neq 0$. Chia cả tử và mẫu của $P$ cho $\cos\alpha$:

$$P = \dfrac{2\cdot\dfrac{\sin\alpha}{\cos\alpha} + 3}{\dfrac{\sin\alpha}{\cos\alpha} - 2} = \dfrac{2\tan\alpha + 3}{\tan\alpha - 2} = \dfrac{2(-2) + 3}{-2 - 2} = \dfrac{-1}{-4} = \dfrac{1}{4}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Rút gọn biểu thức bằng góc phụ và góc bù).** Tính giá trị biểu thức:

$$Q = \sin^2 10^\circ + \sin^2 80^\circ + \cos 35^\circ + \cos 145^\circ.$$

*Lời giải.*
- Vì $80^\circ$ và $10^\circ$ là hai góc phụ nhau ($80^\circ + 10^\circ = 90^\circ$) nên $\sin 80^\circ = \cos 10^\circ$.
- Vì $145^\circ$ và $35^\circ$ là hai góc bù nhau ($145^\circ + 35^\circ = 180^\circ$) nên $\cos 145^\circ = -\cos 35^\circ$.

Thay vào $Q$:

$$Q = \left(\sin^2 10^\circ + \cos^2 10^\circ\right) + \left(\cos 35^\circ - \cos 35^\circ\right) = 1 + 0 = 1.$$
</div>

## Ứng dụng

1. **Giải bài toán cánh tay robot ở phần mở đầu.** Với cánh tay dài $L = 1\text{ m}$ quay góc $\alpha = 120^\circ$, đầu cánh tay nằm tại toạ độ:

   $$M(\cos 120^\circ;\; \sin 120^\circ) = \left(-\dfrac{1}{2};\; \dfrac{\sqrt{3}}{2}\right) \approx (-0{,}5;\; 0{,}866).$$

   Nếu cánh tay dài $L$ mét bất kì, toạ độ đầu cánh tay là $(L\cos\alpha;\; L\sin\alpha)$.

2. **Hệ số góc của đường thẳng.** Trong mặt phẳng $Oxy$, một đường thẳng tạo với chiều dương trục $Ox$ góc $\alpha$ ($\alpha \neq 90^\circ$) có hệ số góc $a = \tan\alpha$. Khi $\alpha$ là góc nhọn ($\tan\alpha > 0$), đường thẳng đi lên từ trái sang phải; khi $\alpha$ là góc tù (ví dụ $\alpha = 135^\circ \implies a = \tan 135^\circ = -1 < 0$), đường thẳng đi xuống từ trái sang phải.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tính giá trị các biểu thức:
   a) $A = \sin 30^\circ + \cos 120^\circ - \tan 135^\circ$; $\qquad$ b) $B = 2\sin 150^\circ - \sqrt{3}\cos 150^\circ$.
2. Cho $\sin\alpha = \dfrac{3}{5}$ và $90^\circ < \alpha < 180^\circ$. Tính $\cos\alpha$ và $\cot\alpha$.

![Minh họa Bậc 1: Góc đặc biệt và góc tù trên nửa đường tròn đơn vị]({{ site.baseurl }}/public/images/chapter36/ex_36_01_b1_unit_semicircle.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. a) $A = \dfrac{1}{2} + \left(-\dfrac{1}{2}\right) - (-1) = 1$.
   b) $B = 2 \cdot \dfrac{1}{2} - \sqrt{3}\left(-\dfrac{\sqrt{3}}{2}\right) = 1 + \dfrac{3}{2} = \dfrac{5}{2}$.
2. Vì $90^\circ < \alpha < 180^\circ$ nên $\cos\alpha < 0 \implies \cos\alpha = -\sqrt{1 - \dfrac{9}{25}} = -\dfrac{4}{5}$.
   Suy ra $\cot\alpha = \dfrac{\cos\alpha}{\sin\alpha} = -\dfrac{4}{3}$.

</details>

### Bậc 2: Hiểu khái niệm

1. Không dùng máy tính, hãy xác định dấu (dương, âm hay bằng $0$) của các giá trị sau:
   $\sin 170^\circ$, $\cos 95^\circ$, $\tan 110^\circ$, $\cot 90^\circ$.
2. Trong $\triangle ABC$, chứng minh rằng $\sin(A + B) = \sin C$ và $\cos(A + B) = -\cos C$.

![Minh họa Bậc 2: Xét dấu góc phần tư II và hai góc bù nhau trong tam giác ABC]({{ site.baseurl }}/public/images/chapter36/ex_36_01_b2_signs_and_triangle.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. $\sin 170^\circ > 0$ (mọi góc trong $(0^\circ; 180^\circ)$ có $\sin > 0$); $\cos 95^\circ < 0$ (góc tù); $\tan 110^\circ < 0$ (góc tù); $\cot 90^\circ = 0$.
2. Trong $\triangle ABC$, $A + B + C = 180^\circ \implies A + B = 180^\circ - C$ (hai góc bù nhau).
   Do đó $\sin(A + B) = \sin(180^\circ - C) = \sin C$ và $\cos(A + B) = \cos(180^\circ - C) = -\cos C$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh đẳng thức: $\sin^4\alpha - \cos^4\alpha = 1 - 2\cos^2\alpha$ với mọi $\alpha \in [0^\circ; 180^\circ]$.
2. Cho $\cos\alpha = -\dfrac{1}{3}$ ($0^\circ < \alpha < 180^\circ$). Tính giá trị biểu thức $M = \dfrac{\sin^2\alpha + 2\cos^2\alpha}{1 + \tan^2\alpha}$.

<details markdown="1">
<summary>Đáp án</summary>

1. Dùng hằng đẳng thức hiệu hai bình phương và $\sin^2\alpha + \cos^2\alpha = 1$:

   $$\sin^4\alpha - \cos^4\alpha = (\sin^2\alpha - \cos^2\alpha)(\sin^2\alpha + \cos^2\alpha) = \sin^2\alpha - \cos^2\alpha = (1 - \cos^2\alpha) - \cos^2\alpha = 1 - 2\cos^2\alpha.$$

2. Ta có $\sin^2\alpha = 1 - \cos^2\alpha = 1 - \dfrac{1}{9} = \dfrac{8}{9}$ và $\dfrac{1}{1 + \tan^2\alpha} = \cos^2\alpha = \dfrac{1}{9}$.
   Do đó:

   $$M = \left(\dfrac{8}{9} + 2\cdot\dfrac{1}{9}\right) \cdot \dfrac{1}{9} = \dfrac{10}{9} \cdot \dfrac{1}{9} = \dfrac{10}{81}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn An giải phương trình $\cos\alpha = -\dfrac{1}{2}$ với $0^\circ \le \alpha \le 180^\circ$ được duy nhất $\alpha = 120^\circ$. Sau đó bạn giải tiếp $\sin\alpha = \dfrac{1}{2}$ và cũng ghi duy nhất $\alpha = 30^\circ$. Bạn An đúng ở câu nào, thiếu ở câu nào? Vì sao?
2. So sánh $\cos 100^\circ$ và $\cos 150^\circ$ mà không dùng máy tính. Khi góc $\alpha$ tăng từ $0^\circ$ lên $180^\circ$, giá trị $\cos\alpha$ tăng hay giảm?

![Minh họa Bậc 4: Hai nghiệm sin α = 1/2 và tính nghịch biến của cos α]({{ site.baseurl }}/public/images/chapter36/ex_36_01_b4_two_solutions.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. Bạn An đúng ở câu $\cos\alpha = -\dfrac{1}{2}$ ($\alpha = 120^\circ$ duy nhất), nhưng **thiếu nghiệm** ở câu $\sin\alpha = \dfrac{1}{2}$! Vì $\sin(180^\circ - \alpha) = \sin\alpha$, nên ngoài $\alpha = 30^\circ$ còn có góc bù $\alpha = 150^\circ$ cũng cho $\sin 150^\circ = \dfrac{1}{2}$.
2. Khi $\alpha$ tăng từ $0^\circ$ đến $180^\circ$, điểm $M(x_0; y_0)$ chạy từ phải sang trái trên nửa đường tròn đơn vị, nên hoành độ $x_0 = \cos\alpha$ **giảm liên tục** từ $1$ xuống $-1$. Vì $100^\circ < 150^\circ$ nên $\cos 100^\circ > \cos 150^\circ$.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta cho điểm $M(x_0; y_0)$ đi hết cả **đường tròn đơn vị** (tức góc $\alpha$ từ $0^\circ$ đến $360^\circ$, đi cả xuống nửa dưới $y_0 < 0$), dấu của $\sin\alpha$ và $\cos\alpha$ ở góc phần tư thứ III ($180^\circ < \alpha < 270^\circ$) và thứ IV ($270^\circ < \alpha < 360^\circ$) sẽ như thế nào?
2. Trong $\triangle ABC$, giá trị của $\sin\left(\dfrac{A + B}{2}\right)$ có liên hệ gì với $\cos\dfrac{C}{2}$? (Gợi ý: $\dfrac{A + B}{2} = 90^\circ - \dfrac{C}{2}$).

![Minh họa Bậc 5 & Luyện tập thêm: Đường tròn đơn vị 360° và các cặp góc bù triệt tiêu]({{ site.baseurl }}/public/images/chapter36/ex_36_01_b5_full_circle.svg)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính $\sin 120^\circ$, $\cos 150^\circ$, $\cos 90^\circ$.

<details>
<summary>Đáp án</summary>

$\sin 120^\circ = \dfrac{\sqrt{3}}{2}$; $\;\cos 150^\circ = -\dfrac{\sqrt{3}}{2}$; $\;\cos 90^\circ = 0$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $\cos\alpha = -\dfrac{3}{5}$ ($0^\circ < \alpha < 180^\circ$). Tính $\sin\alpha$ và $\tan\alpha$.

<details>
<summary>Đáp án</summary>

Vì $0^\circ < \alpha < 180^\circ$ nên $\sin\alpha > 0$.
Từ $\sin^2\alpha + \cos^2\alpha = 1 \implies \sin\alpha = \sqrt{1 - \dfrac{9}{25}} = \dfrac{4}{5}$.
$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = -\dfrac{4}{3}$.

</details>

**Bài tập 3 (Vận dụng).** Tính giá trị biểu thức $A = \cos 20^\circ + \cos 40^\circ + \cos 140^\circ + \cos 160^\circ$.

<details>
<summary>Đáp án</summary>

Vì $\cos 160^\circ = -\cos 20^\circ$ và $\cos 140^\circ = -\cos 40^\circ$ nên $A = (\cos 20^\circ - \cos 20^\circ) + (\cos 40^\circ - \cos 40^\circ) = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trên nửa đường tròn đơn vị, góc $\alpha \in [0^\circ; 180^\circ]$ xác định $M(\cos\alpha;\; \sin\alpha)$.
- Với góc tù $\alpha \in (90^\circ; 180^\circ)$: $\sin\alpha > 0$, còn $\cos\alpha, \tan\alpha, \cot\alpha < 0$.
- **Hai góc bù nhau:** $\sin(180^\circ - \alpha) = \sin\alpha$, còn $\cos, \tan, \cot$ đổi dấu.
- Luôn ghi nhớ $\sin^2\alpha + \cos^2\alpha = 1$ để suy ra giá trị lượng giác còn lại (nhớ xét dấu theo góc nhọn hoặc tù!).
</div>
